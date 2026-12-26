#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Téléchargement d'un registre Archives67 (Bas-Rhin) via son manifest IIIF.
Usage personnel / généalogie uniquement.

Exemples :
  python telecharger-archives67.py --ark 2122512
  python telecharger-archives67.py --ark 2122512 --start 9 --end 40 --out ./lorentzen
  python telecharger-archives67.py --manifest https://archives67.alsace.eu/ark:/78665/2122512/manifest.json

Prérequis : pip install requests
Note : si le site bloque l'accès (anti-robot), utilise plutôt le script
JavaScript dans la console de ton navigateur (telecharger-archives67-console.js),
qui passe par ton navigateur déjà autorisé.
"""
import argparse
import os
import re
import time

import requests


def image_urls(manifest):
    """Extrait la liste des URLs d'images d'un manifest IIIF (v2 ou v3)."""
    canvases = []
    seqs = manifest.get("sequences") or []
    if seqs:
        canvases = seqs[0].get("canvases") or []
    if not canvases:
        canvases = manifest.get("items") or []
    urls = []
    for c in canvases:
        img = None
        try:
            img = c["images"][0]["resource"]["@id"]          # IIIF v2
        except Exception:
            pass
        if not img:
            try:
                img = c["items"][0]["items"][0]["body"]["id"]  # IIIF v3
            except Exception:
                pass
        if img:
            urls.append(img)
    return urls


def full_image_url(u):
    if re.search(r"\.(jpe?g|png|tif)$", u, re.I):
        return u
    return u.rstrip("/") + "/full/max/0/default.jpg"


def main():
    ap = argparse.ArgumentParser(description="Télécharge les pages d'un registre Archives67.")
    ap.add_argument("--ark", help="numéro ARK, ex. 2122512")
    ap.add_argument("--manifest", help="URL complète du manifest.json")
    ap.add_argument("--start", type=int, default=1, help="première page (défaut 1)")
    ap.add_argument("--end", type=int, default=10**9, help="dernière page (défaut : fin)")
    ap.add_argument("--out", default="registre", help="dossier de sortie (défaut ./registre)")
    ap.add_argument("--delay", type=float, default=0.7, help="pause entre pages, en secondes")
    ap.add_argument("--cookies", help="fichier cookies.txt exporté du navigateur (optionnel)")
    args = ap.parse_args()

    if args.manifest:
        url = args.manifest
    elif args.ark:
        url = f"https://archives67.alsace.eu/ark:/78665/{args.ark}/manifest.json"
    else:
        ap.error("Donne --ark OU --manifest")

    s = requests.Session()
    s.headers.update({
        "User-Agent": ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                       "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36")
    })
    if args.cookies:
        from http.cookiejar import MozillaCookieJar
        cj = MozillaCookieJar(args.cookies)
        cj.load()
        s.cookies = cj

    print("Manifest :", url)
    r = s.get(url, timeout=60)
    r.raise_for_status()
    urls = image_urls(r.json())
    print(f"{len(urls)} pages dans le registre.")
    if not urls:
        print("Aucune image trouvée dans le manifest.")
        return

    os.makedirs(args.out, exist_ok=True)
    fin = min(args.end, len(urls))
    for i in range(args.start, fin + 1):
        dest = os.path.join(args.out, f"page_{i:03d}.jpg")
        if os.path.exists(dest):
            print(f"[{i}/{fin}] déjà téléchargée, je saute : {dest}")
            continue
        u = full_image_url(urls[i - 1])
        print(f"[{i}/{fin}] {u}")
        with s.get(u, stream=True, timeout=120) as resp:
            resp.raise_for_status()
            with open(dest, "wb") as fh:
                for chunk in resp.iter_content(65536):
                    fh.write(chunk)
        time.sleep(args.delay)
    print("Terminé →", args.out)


if __name__ == "__main__":
    main()
