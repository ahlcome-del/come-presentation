# Télécharger automatiquement un registre Archives67 (Bas-Rhin)

Deux scripts sont fournis. **La méthode n°1 (navigateur) est la plus simple et la plus fiable** :
elle tourne dans ton navigateur, là où le site t'autorise déjà. La méthode n°2 (Python)
demande une petite installation.

> Usage personnel / généalogie. Les images sont celles du registre que tu consultes déjà
> dans la visionneuse — le script les enregistre juste en série, à rythme doux, pour ne pas
> déranger le serveur. Ne descends pas le délai en dessous de ~0,5 s/page.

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
modifie les 3 paramètres en haut du script avant de le coller :

```js
const PAGE_DEBUT = 1;     // première page
const PAGE_FIN   = 9999;  // dernière page (9999 = jusqu'à la fin)
const DELAI_MS   = 700;   // pause entre pages (ms)
```

⚠️ **Attention aux numéros** : `PAGE_DEBUT` compte les **pages du registre** (1, 2, 3…),
pas les numéros de fichier des Archives (`_001`, `_020`…). Pour les pages manquantes de
Lorentzen (1694-1708, images `_009` à `_019`), tu peux par exemple mettre `PAGE_DEBUT = 9`
et `PAGE_FIN = 35` selon le nombre de pages que tu veux — la console t'affichera le total
des pages du registre pour te repérer.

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

Options : `--start`, `--end`, `--out`, `--delay`, `--cookies cookies.txt`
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
