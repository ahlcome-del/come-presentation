// ============================================================
//  Téléchargement automatisé d'un registre Archives67 (Bas-Rhin)
//  À coller dans la CONSOLE du navigateur, sur la page du registre
//  (F12 → onglet « Console »). Usage personnel / généalogie.
//  Le script lit le manifest IIIF du registre et télécharge
//  les pages images une à une, à rythme doux, dans le dossier
//  « Téléchargements » de ton ordinateur.
//
//  v2 : le serveur proteste si on va trop vite (HTTP 429).
//  → pause de 3 s entre pages + attente et réessais automatiques
//    en cas de HTTP 429/503. Ne lance qu'un registre à la fois.
// ============================================================
(async () => {
  // ----- Paramètres (modifie ici selon ce qu'il te faut) -----
  const PAGE_DEBUT = 1;     // première page à télécharger (1 = début du registre)
  const PAGE_FIN   = 9999;  // dernière page (9999 = jusqu'à la fin)
  const DELAI_MS   = 3000;  // pause entre pages — NE PAS descendre en dessous
  const LARGEUR    = 2500;  // largeur d'image en pixels (0 = taille maximale)
  const MAX_RETRIES = 6;    // réessais automatiques si le serveur proteste (429)
  // ------------------------------------------------------------

  const pause = ms => new Promise(r => setTimeout(r, ms));

  async function fetchRetry(url, label) {
    let attente = 5000;
    for (let essai = 1; essai <= MAX_RETRIES; essai++) {
      const r = await fetch(url, { credentials: "include" });
      if (r.status === 429 || r.status === 503) {
        const ra = parseInt(r.headers.get("Retry-After") || "", 10);
        const att = isFinite(ra) ? ra * 1000 : attente;
        console.warn(label + " : serveur surchargé (HTTP " + r.status + "), pause de " +
          Math.round(att / 1000) + " s puis réessai " + essai + "/" + MAX_RETRIES + "…");
        await pause(att);
        attente *= 2;
        continue;
      }
      return r;
    }
    throw new Error("HTTP 429 persistant malgré les réessais (attends quelques minutes puis relance)");
  }

  const m = location.href.match(/ark:\/78665\/(\d+)/);
  if (!m) {
    alert("Ouvre d'abord la page du registre (adresse contenant /ark:/78665/...) puis relance le script.");
    return;
  }
  const manifestUrl = location.origin + "/ark:/78665/" + m[1] + "/manifest.json";
  console.log("Manifest :", manifestUrl);

  let manifest;
  try {
    const r = await fetchRetry(manifestUrl, "Manifest");
    if (!r.ok) throw new Error("HTTP " + r.status);
    manifest = await r.json();
  } catch (e) {
    console.error("Impossible de lire le manifest :", e);
    alert("Erreur manifest : " + e.message + "\nRecopie-moi ce message dans la conversation.");
    return;
  }

  // Liste des images (compatible IIIF v2 et v3)
  let urls = [];
  const canvases =
    (manifest.sequences && manifest.sequences[0] && manifest.sequences[0].canvases) ||
    manifest.items || [];
  for (const c of canvases) {
    let id = null;
    try { id = c.images[0].resource["@id"]; } catch (e) {}
    if (!id && c.items) { try { id = c.items[0].items[0].body.id; } catch (e) {} }
    if (id) urls.push(id);
  }
  console.log("Pages dans le registre :", urls.length);
  if (!urls.length) { alert("Aucune image trouvée dans le manifest."); return; }

  const fin = Math.min(PAGE_FIN, urls.length);
  for (let i = PAGE_DEBUT; i <= fin; i++) {
    let u = urls[i - 1];
    if (!/\.(jpe?g|png|tif)$/i.test(u)) {
      u = u.replace(/\/?$/, "") + (LARGEUR > 0 ? "/full/" + LARGEUR + ",/0/default.jpg" : "/full/max/0/default.jpg");
    }
    console.log("Page " + i + "/" + fin + " : " + u);
    try {
      const r = await fetchRetry(u, "Page " + i);
      if (!r.ok) throw new Error("HTTP " + r.status);
      const blob = await r.blob();
      const a = document.createElement("a");
      a.href = URL.createObjectURL(blob);
      a.download = "page_" + String(i).padStart(3, "0") + ".jpg";
      document.body.appendChild(a);
      a.click();
      a.remove();
      setTimeout(() => URL.revokeObjectURL(a.href), 4000);
    } catch (e) {
      console.error("Page " + i + " abandonnée :", e.message);
    }
    await pause(DELAI_MS);
  }
  console.log("Terminé ! Vérifie ton dossier Téléchargements.");
})();
