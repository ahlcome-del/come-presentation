#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Téléchargement d'un registre Archives67 (Bas-Rhin) via son manifest IIIF.
Usage personnel / généalogie uniquement.

Exemples :
  python telecharger-archives67.py --ark 2122512
  python telecharger-archives67.py --ark 2122512 --start 9 --end 35 --out ./lorentzen
  python telecharger-archives67.py --manifest https://archives67.alsace.eu/ark:/78665/2122512/manifest.json

Prérequis : pip install requests
Note : si le site bloque l'accès (anti-robot), utilise plutôt le script
JavaScript dans la console de ton navigateur (telecharger-archives67-console.js),
qui passe par ton navigateur déjà autorisé.
Le serveur proteste si on va trop vite (HTTP 429) : pause de 3 s par défaut
et réessais automatiques avec attente progressive.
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


def full_image_url(u, width):
    if re.search(r"\.(jpe?g|png|tif)$", u, re.I):
        return u
    if width and width > 0:
        return u.rstrip("/") + f"/full/{width},/0/default.jpg"
    return u.rstrip("/") + "/full/max/0/default.jpg"


def get_with_retry(s, url, label, stream=False):
    """GET avec réessais automatiques en cas de HTTP 429/503 (pause progressive)."""
    attente = 5.0
    for essai in range(1, 7):
        r = s.get(url, stream=stream, timeout=120)
        if r.status_code in (429, 503):
            ra = r.headers.get("Retry-After", "")
            try:
                att = float(ra)
            except ValueError:
                att = attente
            print(f"{label} : HTTP {r.status_code}, pause {att:.0f}s, réessai {essai}/6…")
            r.close()
            time.sleep(att)
            attente *= 2
            continue
        r.raise_for_status()
        return r
    raise RuntimeError("HTTP 429 persistant malgré les réessais "
                       "(attends quelques minutes puis relance)")


def main():
    ap = argparse.ArgumentParser(description="Télécharge les pages d'un registre Archives67.")
    ap.add_argument("--ark", help="numéro ARK, ex. 2122512")
    ap.add_argument("--manifest", help="URL complète du manifest.json")
    ap.add_argument("--start", type=int, default=1, help="première page (défaut 1)")
    ap.add_argument("--end", type=int, default=10**9, help="dernière page (défaut : fin)")
    ap.add_argument("--out", default="registre", help="dossier de sortie (défaut ./registre)")
    ap.add_argument("--delay", type=float, default=3.0,
                    help="pause entre pages, en secondes (défaut 3.0 — ne pas trop baisser)")
    ap.add_argument("--width", type=int, default=2500,
                    help="largeur d'image en pixels, 0 = maximale (défaut 2500)")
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
    urls = image_urls(get_with_retry(s, url, "Manifest").json())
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
        u = full_image_url(urls[i - 1], args.width)
        print(f"[{i}/{fin}] {u}")
        with get_with_retry(s, u, f"Page {i}", stream=True) as resp:
            with open(dest, "wb") as fh:
                for chunk in resp.iter_content(65536):
                    fh.write(chunk)
        time.sleep(args.delay)
    print("Terminé →", args.out)


if __name__ == "__main__":
    main()
