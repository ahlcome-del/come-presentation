// ============================================================
//  Téléchargement automatisé d'un registre Archives67 (Bas-Rhin)
//  À coller dans la CONSOLE du navigateur, sur la page du registre
//  (F12 → onglet « Console »). Usage personnel / généalogie.
//  Le script lit le manifest IIIF du registre et télécharge
//  les pages images une à une, à rythme doux, dans le dossier
//  « Téléchargements » de ton ordinateur.
// ============================================================
(async () => {
  // ----- Paramètres (modifie ici selon ce qu'il te faut) -----
  const PAGE_DEBUT = 1;     // première page à télécharger (1 = début du registre)
  const PAGE_FIN   = 9999;  // dernière page (9999 = jusqu'à la fin)
  const DELAI_MS   = 700;   // pause entre téléchargements — ne pas trop baisser
  // ------------------------------------------------------------

  const m = location.href.match(/ark:\/78665\/(\d+)/);
  if (!m) {
    alert("Ouvre d'abord la page du registre (adresse contenant /ark:/78665/...) puis relance le script.");
    return;
  }
  const manifestUrl = location.origin + "/ark:/78665/" + m[1] + "/manifest.json";
  console.log("Manifest :", manifestUrl);

  let manifest;
  try {
    const r = await fetch(manifestUrl, { credentials: "include" });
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
    if (!/\.(jpe?g|png|tif)$/i.test(u)) u = u.replace(/\/?$/, "") + "/full/max/0/default.jpg";
    console.log("Page " + i + "/" + fin + " : " + u);
    try {
      const r = await fetch(u, { credentials: "include" });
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
      console.error("Page " + i + " en erreur :", e.message);
    }
    await new Promise(res => setTimeout(res, DELAI_MS));
  }
  console.log("Terminé ! Vérifie ton dossier Téléchargements.");
})();
