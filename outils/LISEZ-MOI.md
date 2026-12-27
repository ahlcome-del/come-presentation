# Télécharger automatiquement un registre Archives67 (Bas-Rhin)

Deux scripts sont fournis. **La méthode n°1 (navigateur) est la plus simple et la plus fiable** :
elle tourne dans ton navigateur, là où le site t'autorise déjà. La méthode n°2 (Python)
demande une petite installation.

> Usage personnel / généalogie. Les images sont celles du registre que tu consultes déjà
> dans la visionneuse — le script les enregistre juste en série, à rythme doux, pour ne pas
> déranger le serveur.

⚠️ **HTTP 429 « Too Many Requests »** : le serveur Archives67 proteste si on lui demande
les pages trop vite. La version actuelle des scripts met donc une **pause de 3 secondes**
entre chaque page et, en cas de HTTP 429/503, **attend puis réessaie automatiquement**
(attente croissante, en respectant le délai demandé par le serveur s'il est fourni).
Règles à respecter :
- ne lance **qu'un seul registre à la fois** (pas de téléchargements en parallèle) ;
- **ne descends pas** le paramètre de délai sous 3 s (2 s grand minimum) ;
- si le script finit quand même par abandonner une page (HTTP 429 persistant), attends
  quelques minutes, remonte le délai à 5 s (`DELAI_MS = 5000`), efface les pages déjà
  téléchargées de la plage relancée ou ajuste `PAGE_DEBUT`, et relance.

---

## Méthode n°1 — Script dans la console du navigateur (recommandée)

1. Ouvre le registre voulu dans **Chrome, Edge ou Firefox** (page dont l'adresse contient
   `/ark:/78665/…`), comme tu le fais déjà pour Weyer et Lorentzen.
2. Appuie sur **F12** (ou `Ctrl+Maj+J`), puis onglet **« Console »**.
3. Si Chrome te demande de taper **`allow pasting`**, tape-le et appuie sur Entrée
   (c'est une protection anti-arnaque standard des consoles).
4. Ouvre le fichier **`telecharger-archives67-console.js`**, copie **tout** son contenu,
   colle-le dans la console, puis Entrée.
5. Si le navigateur demande l'autorisation pour **plusieurs téléchargements**, accepte.
6. Les pages arrivent une à une dans ton dossier **Téléchargements**
   (`page_001.jpg`, `page_002.jpg`, …). La console affiche la progression.

**Pour ne télécharger qu'une partie du registre** (utile pour les pages manquantes),
modifie les paramètres en haut du script avant de le coller :

```js
const PAGE_DEBUT = 1;     // première page
const PAGE_FIN   = 9999;  // dernière page (9999 = jusqu'à la fin)
const DELAI_MS   = 3000;  // pause entre pages (ms) — ne pas descendre sous 2000
const LARGEUR    = 2500;  // largeur d'image en pixels (0 = taille maximale)
```

⚠️ **Attention aux numéros** : `PAGE_DEBUT` compte les **pages du registre** (1, 2, 3…),
pas les numéros de fichier des Archives (`_001`, `_020`…). Pour les pages manquantes de
Lorentzen (1694-1708, images `_009` à `_019`), mets par exemple `PAGE_DEBUT = 9` et
`PAGE_FIN = 35` selon le nombre de pages que tu veux — la console t'affichera le total
des pages du registre pour te repérer. Teste d'abord sur une petite plage (5-10 pages)
pour vérifier que tout passe.

**En cas d'erreur** : le script affiche un message dans la console (et une fenêtre).
Recopie-moi ce message tel quel dans la conversation, je corrigerai.

---

## Méthode n°2 — Script Python (si tu es à l'aise)

Prérequis : **Python 3** installé, puis une fois :

```
pip install requests
```

Exemples d'utilisation (dans un terminal, dossier `outils/`) :

```
python telecharger-archives67.py --ark 2122512
python telecharger-archives67.py --ark 2122512 --start 9 --end 35 --out ./lorentzen
```

Options : `--start`, `--end`, `--out`, `--delay` (défaut 3.0 s), `--width`
(largeur d'image, défaut 2500, 0 = maximale), `--cookies cookies.txt`
(export de cookies du navigateur, seulement si le site bloque l'accès direct —
dans ce cas, préfère quand même la méthode n°1).

> Note : le site Archives67 protège ses pages par un anti-robot (Anubis).
> Si Python se fait bloquer, ce n'est pas un bug du script : utilise la méthode n°1.

---

## Registres concernés par notre recherche (maillon Côme → Louis VI)

| Registre | ARK / identifiant | État |
|---|---|---|
| Weyer, BMS 1680-1720 (3 E 528/1) | `2122512` | ✅ dépouillé (aucun Aal) |
| Lorentzen (protestant, annexes Berg…) | 0098NUM274… | ⏳ 1686-1693 + 1709-1713 lus ; **1694-1708 à récupérer** |
