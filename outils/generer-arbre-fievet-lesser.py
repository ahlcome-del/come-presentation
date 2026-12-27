#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Génère arbre-fievet-lesser.html (arbre séparé Thomas Lesser x Sabrina Fievet),
sur le modèle visuel de arbre-genealogique-AHL.html (même CSS, mêmes cartes),
avec un moteur de positionnement adapté (contour/placeTree + liens SVG).

Source principale des fiches : arbre Geneanet « jacquesmarly » (Jacques Lesser),
lu fiche par fiche ; les fiches citent les registres d'état civil (AD55, AD67,
AD23, AD80...) et les recensements. Les mentions « stub » = arbre seulement.
Lancer : python3 outils/generer-arbre-fievet-lesser.py
"""
import html, json, sys, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AHL = os.path.join(ROOT, "arbre-genealogique-AHL.html")
OUT = os.path.join(ROOT, "arbre-fievet-lesser.html")

def doc(n, p, oc=None):
    u = f"https://gw.geneanet.org/jacquesmarly?lang=fr&n={n}&p={p}&type=tree"
    return u

# branche -> couleur du haut de carte
BRANCHCOL = {
    "lesser": "#7a5c2e", "fievet": "#b03a48", "malet": "#2471a3",
    "rouffanche": "#117a65", "ettel": "#935116", "guery": "#7d3c98",
    "hutin": "#b9770e", "petit": "#229954", "gandy": "#c2185b",
    "etienne": "#2f6fb0", "schaeffer": "#8a6d3b", "raulet": "#5d6d7e",
    "collin": "#884ea0", "desoudin": "#1a5276", "jeandrot": "#935116",
    "autre": "#707b7c",
}
BRANCHLABEL = {
    "lesser": "Lesser", "fievet": "Fievet", "malet": "Malet",
    "rouffanche": "Rouffanche", "ettel": "Ettel", "guery": "Guéry",
    "hutin": "Hutin", "petit": "Petit", "gandy": "Gandy",
    "etienne": "Étienne", "schaeffer": "Schaeffer", "jeandrot": "Jeandrot/Gendraud",
}

# Personnes : id, gen, branche, nom affiché, descriptif de rôle, détails,
# profession (opt), faits (liste), classes CSS (opt), doc (url ou liste)
P = []
def add(pid, gen, br, name, role, details, occ=None, facts=None, cls="", pdoc=None, notable=False):
    P.append(dict(id=pid, gen=gen, br=br, name=name, role=role, details=details,
                  occ=occ, facts=facts or [], cls=cls, doc=pdoc, notable=notable))

# ---------- Génération 1 ----------
add("thomas-lesser", 1, "lesser", "Thomas Jean-Marie Joseph Lesser",
    "Racine de l'arbre · fils de Jacques Lesser",
    "Époux de Sabrina Fievet",
    facts=["Fils de Jacques Lesser et d'Agnès Malet ; frères Matthieu Damien et Gauthier Philippe. Marié à Sabrina Fievet, fille de Michel Fievet et Nicole Leroy. Source : arbre Geneanet jacquesmarly."],
    cls="root", pdoc=doc("lesser", "thomas+jean+marie+joseph"))
add("sabrina-fievet", 1, "fievet", "Sabrina Fievet",
    "Épouse de Thomas Lesser",
    "Fille de Michel Fievet et Nicole Leroy",
    facts=["Fille de Michel Fievet (1956-2021) et Nicole Leroy ; sœur de Céline Fievet (épouse Stéphane Rynders). Source : arbre Geneanet jacquesmarly ; avis de décès de Michel Fievet (Libra Memoria, La Voix du Nord, janv. 2021)."],
    pdoc=doc("fievet", "sabrina"))

# ---------- Génération 2 ----------
add("jacques-lesser", 2, "lesser", "Jacques Lesser",
    "Père de Thomas Lesser",
    "Époux d'Agnès Marie Armandine Jeanne Malet",
    occ="",
    facts=["Né vers 1948 (son père est chaudronnier aux chemins de fer sur son acte de naissance, Bar-le-Duc). Auteur de l'arbre Geneanet « jacquesmarly » dont sont tirées la plupart des fiches de cet arbre séparé."],
    pdoc=doc("lesser", "jacques"))
add("agnes-malet", 2, "malet", "Agnès Marie Armandine Jeanne Malet",
    "Mère de Thomas Lesser",
    "Épouse de Jacques Lesser",
    facts=["Fille d'Émile Édouard Jean Malet et Marguerite Clémentine Étienne. Fratrie : Michel Louis Joseph, Jean, Joseph, Bernard, Monique, François. Source : arbre jacquesmarly."],
    pdoc=doc("malet", "agnes"))
add("michel-fievet", 2, "fievet", "Michel Fievet",
    "Père de Sabrina Fievet",
    "02/06/1956 Valenciennes – 13/01/2021 Lille · Époux de Nicole Leroy",
    occ="Courtier, puis production tubes acier (Vallourec) ; conseiller municipal",
    facts=["Né le 2 juin 1956 à Valenciennes (INSEE, acte de décès Lille n°156) au sein d'une « famille bruaysienne » ; entré à 17 ans comme courtier chez Vallourec à Anzin, puis production de tubes d'acier, muté à Saint-Saulve en 1984 (opérateur, magasin général) ; conseiller municipal à Bruay-sur-l'Escaut, où il résidait rue Molière. Décédé à Lille le 13/01/2021 ; funérailles en l'église Sainte-Pharaïlde de Bruay-sur-l'Escaut. Sources : La Voix du Nord (16/01/2021), Libra Memoria, INSEE/GeneaFrance.",
           "Parents inconnus à ce jour : les candidats bruaysiens Charles Émile Fievet (19/03/1925-18/06/1995, acte décès Bruay n°47) et Alice Angele Nathalie Fievet (28/06/1924-20/09/2010, acte n°95) sont des homonymes non rattachés — aucun document ne les donne parents de Michel. Actes décisifs à demander : naissance Michel à Valenciennes (1956) et décès Lille n°156 (13/01/2021). Ne pas confondre avec le footballeur Michel Fiévet (†16/12/2022 à Mazingarbe, 84 ans), homonyme distinct."],
    pdoc=[doc("fievet", "michel"),
          "https://www.geneafrance.com/deces/36071284/michel-fievet"],
    notable=True)
add("nicole-leroy", 2, "fievet", "Nicole Leroy",
    "Mère de Sabrina Fievet",
    "Épouse de Michel Fievet",
    occ="",
    facts=["Épouse de Michel Fievet ; mère de Sabrina (épouse Thomas Lesser) et Céline (épouse Stéphane Rynders) ; grand-mère d'Hector, Armance et Léandre. Parents non documentés dans l'arbre jacquesmarly. (À ne pas confondre avec Marie Leroy, 1740-, ancêtre lointaine côté Malet.) Source : arbre jacquesmarly ; avis Libra Memoria."],
    pdoc=doc("leroy", "nicole"))

# ---------- Génération 3 ----------
add("michel-jacques-lesser", 3, "lesser", "Michel Jacques Lesser",
    "Grand-père paternel de Thomas",
    "02/10/1921 Bar-le-Duc – 07/01/1991 Bar-le-Duc · Époux de Marie-Louise Rouffanche",
    occ="Banque Varin-Bernier (apprenti employé), puis SNCF (ouvrier, chaudronnier)",
    facts=["Né rue du Bourg n°7 à Bar-le-Duc (07h00) ; témoin grand-père Louis Eugène Guéry, cordonnier. Apprenti employé de banque chez Varin-Bernier et Cie (1934-1937), employé (1937-1938), puis apprenti SNCF au dépôt de Bar-le-Duc (1938-1941) et ouvrier SNCF jusqu'au 03/10/1976 — 35 ans de cheminot, comme son père et son grand-père. Mariage le 22/04/1946 à Savonnières-Devant-Bar. Décédé à l'hôpital municipal de Bar-le-Duc, inhumé à Savonnières-Devant-Bar. Source : arbre jacquesmarly (fiches citant actes et recensements)."],
    pdoc=doc("lesser", "michel+jacques"))
add("marie-louise-denise-rouffanche", 3, "rouffanche", "Marie-Louise « Denise » Rouffanche",
    "Grand-mère paternelle de Thomas",
    "22/05/1923 Savigny-sur-Ardres – 19/10/2014 Metz · Épouse de Michel Jacques Lesser",
    occ="Employée de banque au Crédit Lyonnais (1940-1980)",
    facts=["Née rue de l'Église à Savigny-sur-Ardres (Marne), déclarant son grand-père Adrien Gandy. Embauchée aux écritures au Crédit Lyonnais de Bar-le-Duc le 12/02/1940, employée de banque jusqu'au 29/02/1980 — quarante ans au même établissement. Première communion 1934 à Savonnières, confirmation à Notre-Dame de Bar-le-Duc. Décédée 114 rue Saint-Pierre à Metz, inhumée à Savonnières-Devant-Bar. Source : arbre jacquesmarly."],
    pdoc=doc("rouffanche", "marie+louise+denise"))
add("emile-malet", 3, "malet", "Émile Édouard Jean Malet",
    "Grand-père maternel de Thomas",
    "26/09/1898 Belloy-sur-Somme – 22/04/1943 Ligny-en-Barrois · Époux de Marguerite Étienne",
    occ="Jardinier",
    facts=["Né à Belloy-sur-Somme (Somme) ; jardinier sur son registre militaire (1917), jardinier « chez Tonin » au recensement de 1931 à Savonnières-Devant-Bar (rue Basse n°10), avec sa femme Marguerite et leurs fils Michel, Jean, Joseph, Bernard. Mariage le 18/04/1922 à Commercy. Décédé rue des Tanneries à Ligny-en-Barrois, inhumé sur place. Source : arbre jacquesmarly."],
    pdoc=doc("malet", "emile+edouard+jean"))
add("marguerite-etienne", 3, "etienne", "Marguerite Clémentine Étienne",
    "Grand-mère maternelle de Thomas",
    "21/02/1898 Malancourt – 26/12/1990 Ligny-en-Barrois · Épouse d'Émile Malet",
    occ="Ouvrière d'usine",
    facts=["Née à Malancourt (Meuse) — village du secteur de Verdun détruit pendant la bataille de 1916, après l'évacuation de ses habitants ; c'est à Malancourt qu'eut lieu le 26/02/1915 la première utilisation de lance-flammes. Fille de Narcisse Camille Étienne, tourneur sur bois. Source : arbre jacquesmarly ; contexte : presse/histoire locale."],
    pdoc=doc("etienne", "marguerite+clementine"))
add("pere-inconnu-fievet", 3, "fievet", "Père inconnu",
    "Père de Michel Fievet (à identifier)",
    "Non documenté",
    facts=["Aucun document ne nomme encore les parents de Michel Fievet (né 02/06/1956 à Valenciennes, famille bruaysienne). Candidats bruaysiens non rattachés : Charles Émile Fievet (1925-1995) — voir la carte de Michel. Actes à demander : naissance Valenciennes 1956, décès Lille n°156 (13/01/2021)."],
    cls="mention")
add("mere-inconnue-fievet", 3, "fievet", "Mère inconnue",
    "Mère de Michel Fievet (à identifier)",
    "Non documentée",
    facts=["Aucun document ne nomme encore les parents de Michel Fievet. Candidate bruaysienne non rattachée : Alice Angele Nathalie Fievet (28/06/1924-20/09/2010, acte décès Bruay n°95) — aucun lien établi avec Michel."],
    cls="mention")

# ---------- Génération 4 ----------
add("andre-lucien-lesser", 4, "lesser", "André Lucien Lesser",
    "Arrière-grand-père paternel",
    "12/05/1893 Bar-le-Duc – 11/01/1928 Nancy · Époux d'Émilie Guéry",
    occ="Employé de banque (Varin-Bernier), puis Compagnie de l'Est (cheminot)",
    facts=["Né rue de la Couronne n°19 à Bar-le-Duc (23h00). Employé de banque chez Varin-Bernier au recensement de 1906 (rue Jean Errard n°7) ; service militaire dès le 27/11/1913, employé au Dépôt de la Compagnie de l'Est sur son registre matricule ; hospitalisé à l'hôpital-école navale de Bordeaux entre septembre 1915 et mars 1916 (service militaire à Saint-Hilaire-le-Grand). Mariage le 04/08/1917 à Bar-le-Duc, en pleine guerre. Employé à la Compagnie de l'Est à Longuyon (1926, 746 rue Pasteur) ; décédé à l'hôpital central de Nancy, inhumé à Bar-le-Duc. Source : arbre jacquesmarly (actes, matricule, recensements)."],
    pdoc=doc("lesser", "andre+lucien"))
add("emilie-lucie-guery", 4, "guery", "Émilie « Lucie » Guéry",
    "Arrière-grand-mère paternelle",
    "09/02/1893 Bar-le-Duc – 11/12/1988 Reims · Épouse d'André Lucien Lesser",
    facts=["Née rue du Coq n°2 à Bar-le-Duc, déclarant son père Louis Eugène Guéry. Épouse André Lucien Lesser le 04/08/1917 ; enfants Maurice Jean et Robert Lucien (jumeaux, 28/09/1919) et Michel Jacques (1921). Veuve à 34 ans (1928), elle vivra jusqu'à 95 ans, décédée à Reims. Source : arbre jacquesmarly."],
    pdoc=doc("guery", "emilie"))
add("jean-rouffanche", 4, "rouffanche", "Jean Rouffanche",
    "Arrière-grand-père maternel (paternel de Denise)",
    "30/03/1897 Oradour-sur-Glane – 05/05/1932 Saint-Médard · Époux de Marie-Louise Gandy",
    occ="Militaire, maréchal-ferrant",
    facts=["Enfant naturel de Marie Rouffanche, né à La Valade (Oradour-sur-Glane, Haute-Vienne) — le village martyr de juin 1944, bien après sa mort. Brigadier maréchal au 106e régiment d'artillerie lourde (1920) ; brevet de Maître Maréchal-Ferrant à l'École d'Application de Cavalerie de Saumur le 10/11/1925, brigadier au 94e régiment d'infanterie ; admis dans le Corps des Sous-Officiers de Carrière (maréchal des logis, 1928). Mis en invalidité le 18/07/1931 (carte d'invalidité) ; décédé à 35 ans à La Seillade (Saint-Médard, Creuse), inhumé à Saint-Médard. Source : arbre jacquesmarly (livret de famille, brevet, carte d'invalidité)."],
    pdoc=doc("rouffanche", "jean"), notable=True)
add("marie-louise-gandy", 4, "gandy", "Marie-Louise Lucie Gustavine Gandy",
    "Arrière-grand-mère maternelle (maternelle de Denise)",
    "17/09/1900 Saint-Médard – 24/06/1983 Reims · Épouse de Jean Rouffanche",
    occ="Couturière ; employée au Centre de mobilisation n°62 (1935-1939)",
    facts=["Née à La Sillade (Saint-Médard, Creuse), baptisée à Puy-Malsignat (parrain Jean François Dominique Jeandrot, marraine Lucie Brunaud). Couturière ; veuve à 31 ans (1932), employée temporaire au Centre de Mobilisation d'infanterie n°62 (casernes Exelmans et Oudinot, Bar-le-Duc) entre 1935 et 1939, puis femme de ménage, lavandière, repasseuse et « nounou » chez sa fille Denise Lesser (1948-1968). Décédée à Reims, inhumée à Savonnières-Devant-Bar. Source : arbre jacquesmarly."],
    pdoc=doc("gandy", "marie+louise+lucie+gustavine"))
add("ulysse-malet", 4, "malet", "Ulysse Arcade Malet",
    "Arrière-grand-père maternel",
    "29/06/1856 Belloy-sur-Somme – 1939 Saint-Gratien · Époux de Louise Demangin",
    occ="Tisserand ; ouvrier jardinier chez la Comtesse de La Rochefoucauld (1911)",
    facts=["Né à Belloy-sur-Somme (Somme), déclarant son père Charles-François. Tisserand ; au recensement de 1911 (rue aux Vaches n°18, Belloy), « ouvrier jardinier chez la Comtesse de la Rochefoucauld ». Mariage le 22/12/1892 à Belloy-sur-Somme ; six enfants dont Émile (1898). Décédé à Saint-Gratien (Somme). Source : arbre jacquesmarly."],
    pdoc=doc("malet", "ulysse+arcade"))
add("louise-demangin", 4, "malet", "Louise Demangin",
    "Arrière-grand-mère maternelle",
    "29/12/1873 Belloy-sur-Somme – 1955 Saint-Gratien · Épouse d'Ulysse Malet",
    facts=["Famille Demangin/Demougin de Belloy-sur-Somme ; parents non vérifiés fiche par fiche (branche en cours). Épouse Ulysse Arcade Malet le 22/12/1892 ; mère de Maurice (1893-1900), Moïse (1894-1962), Marie Louise (1897-1991), Émile (1898-1943), Maurice (1911-1982) et Isabelle (1915-1994). Source : arbre jacquesmarly."],
    pdoc=doc("demangin", "louise"))
add("narcisse-etienne", 4, "etienne", "Narcisse Camille Étienne",
    "Arrière-grand-père maternel",
    "26/10/1863 Malancourt – 1943 Ligny-en-Barrois · Époux de Marie Joséphine Désoudin",
    occ="Tourneur sur bois",
    facts=["Né à Malancourt (Meuse), déclarant son père Louis Étienne (24 ans). Tourneur sur bois sur l'acte de naissance de sa fille Marguerite (1898) ; adresse rue de la Corvée à Malancourt. Une note manuscrite familiale (citée dans l'arbre) raconte le périple de la famille Désoudin lors de l'évacuation de 1914-1918 : Malancourt, au nord-ouest de Verdun, fut détruite pendant la bataille de 1916. Narcisse décède en 1943 à Ligny-en-Barrois, inhumé à Malancourt. Source : arbre jacquesmarly."],
    pdoc=doc("etienne", "narcisse+camille"))
add("marie-josephine-desoudin", 4, "desoudin", "Marie Joséphine Louise Désoudin",
    "Arrière-grand-mère maternelle",
    "20/10/1865 Malancourt – 24/12/1929 Malancourt · Épouse de Narcisse Étienne",
    facts=["Fille de Jean Hyacinthe Désoudin et Louise Sophie Jouron (selon l'arbre). Épouse Narcisse Camille Étienne le 27/10/1886 à Malancourt ; enfants Désiré Victor Clément (1889), Désiré Paul Louis (1892-1955), Charles (v.1896) et Marguerite Clémentine (1898-1990). Décédée à Malancourt, village alors en pleine reconstruction après la Grande Guerre. Source : arbre jacquesmarly."],
    pdoc=doc("desoudin", "marie+josephine+louise"))

# ---------- Génération 5 ----------
add("ferdinand-lesser", 5, "lesser", "Ferdinand Lesser",
    "Trisaïeul paternel",
    "09/08/1859 Bar-le-Duc – 1935 Bar-le-Duc · Époux de Marie Catherine Ettel",
    occ="Tailleur d'habits",
    facts=["Né rue Oudinot n°4 à Bar-le-Duc (03h00), déclarant son père Nicolas, tailleur. Employé de commerce sur son matricule militaire (1879, Paris) ; tailleur d'habits sur son acte de mariage (1882, domicilié de fait rue du Four n°15 à Paris, de droit à Bar-le-Duc) — aller-retour Paris/Bar-le-Duc typique des artisans lorrains. Famille rue de la Couronne n°19 dès 1891. Perte de son fils Robert Maurice, mort le 21/07/1918 à Villemontoire (Aisne) pendant la Grande Guerre. Source : arbre jacquesmarly (actes, matricule, 8 recensements)."],
    pdoc=doc("lesser", "ferdinand"))
add("marie-catherine-ettel", 5, "ettel", "Marie Catherine Ettel",
    "Trisaïeule paternelle",
    "29/06/1862 Bar-le-Duc – 02/02/1947 Bar-le-Duc · Épouse de Ferdinand Lesser",
    occ="Couturière ; ouvrière en corset",
    facts=["Fille du chaudronnier strasbourgeois Charles Frédéric Ettel et de Catherine Adélaïde Petit. Couturière (recensement 1881), « ouvrière en corset » sur son acte de mariage (09/09/1882, Bar-le-Duc), puis couturière sur les naissances de ses enfants. Sept enfants à la rue de la Couronne : Maurice Nicolas (†1884), Jean Émile Ferdinand (1885-1959, Paris), Clémentine Marie Augustine (1891-1974), André Lucien (1893-1928), Robert Maurice (1896-1918, mort pour la France), Marie Thérèse (1899-1972, Marseille) et Armandine Renée Gabrielle (1901-). Veuve vers 1935, décédée à 84 ans. Source : arbre jacquesmarly."],
    pdoc=doc("ettel", "marie+catherine"))
add("louis-eugene-guery", 5, "guery", "Louis Eugène Guéry",
    "Trisaïeul maternel (paternel de Lucie)",
    "16/10/1867 Rosnes – 29/09/1930 Bar-le-Duc · Époux de Louise Schaeffer",
    occ="Cordonnier",
    facts=["Né à Rosnes (Meuse) à 20h00, déclarant son père Jules Guéry, émouleur. Cordonnier sur son acte de mariage (21/05/1892, Bar-le-Duc) et jusqu'à l'acte de naissance de son petit-fils Michel Jacques Lesser (1921), où il est témoin comme « grand-père de l'enfant ». Famille rue du Coq n°2 (1896-1901), rue Jean Errard n°27/29 (1906), rue du Bourg n°7 (1911-1921) : le même n°7 où naîtra Michel en 1921. Source : arbre jacquesmarly."],
    pdoc=doc("guery", "louis+eugene"))
add("louise-schaeffer", 5, "schaeffer", "Louise Schaeffer",
    "Trisaïeule maternelle (maternelle de Lucie)",
    "15/04/1868 Cosswiller – 06/05/1926 Bar-le-Duc · Épouse de Louis Eugène Guéry",
    occ="Cuisinière",
    facts=["Née à Cosswiller (Bas-Rhin) à 05h00, déclarant son père Georges Schaefer ; témoins Jean Graff et Chrétien Bleyer, maire Jacques Gasser. « Cuisinière » sur son acte de mariage à Bar-le-Duc (1892) : migration alsacienne vers la Meuse, comme les Ettel et les Lesser. Mère d'Émilie « Lucie » (1893-1988) et Suzanne (1894-1974). Source : arbre jacquesmarly (EC Cosswiller et Bar-le-Duc)."],
    pdoc=doc("schaeffer", "louise"))
add("pere-inconnu-rouffanche", 5, "rouffanche", "Père inconnu",
    "Père de Jean Rouffanche (non nommé dans l'acte)",
    "Non documenté",
    facts=["Jean Rouffanche est né « enfant naturel » le 30/03/1897 à La Valade (Oradour-sur-Glane), déclaré par sa grand-mère Marie Rama selon l'arbre ; son père n'est pas nommé. Sa mère Marie Rouffanche (1854-1937) le reconnaîtra dans l'arbre comme son fils."],
    cls="mention")
add("marie-rouffanche", 5, "rouffanche", "Marie Rouffanche",
    "Trisaïeule maternelle (maternelle de Jean)",
    "07/01/1854 Oradour-sur-Glane – 27/11/1937 Oradour-sur-Glane",
    facts=["Née aux Grattes (Oradour-sur-Glane, Haute-Vienne) ; mère de Jean Rouffanche (1897), né enfant naturel à La Valade. Décédée à La Valade en 1937 — sept ans avant le martyr du village (10 juin 1944). Source : arbre jacquesmarly."],
    pdoc=doc("rouffanche", "marie"))
add("adrien-gandy", 5, "gandy", "Adrien « François » Jules Gandy",
    "Trisaïeul maternel (paternel de Marie-Louise Gandy)",
    "14/02/1872 Aubusson – 17/12/1954 Savonnières-Devant-Bar · Époux de Marie Louise Jeandrot",
    occ="Jardinier, tuilier, ouvrier agricole, maçon",
    facts=["Enfant naturel légitimé le 14/12/1872 par le mariage de ses parents Jules Gervais Gandy et Marie Chambaraud. Parcours d'artisan creusois : jardinier (1897), tuilier (1902), ouvrier agricole à La Sillade (1911), puis migration vers la Meuse — maçon à Savigny-sur-Ardres sur la naissance de sa petite-fille Denise (1923), manœuvre de chantier à Savonnières-Devant-Bar (1931). Il suit sa fille Marie-Louise et meurt chez les Rouffanche/Lesser à 82 ans. Source : arbre jacquesmarly (nombreux bans et contrat de mariage de déc. 1897)."],
    pdoc=doc("gandy", "adrien+francois+jules"))
add("marie-louise-jeandrot", 5, "jeandrot", "Marie Louise Jeandrot",
    "Trisaïeule maternelle (maternelle de Marie-Louise Gandy)",
    "26/04/1874 Lavaveix-les-Mines – 06/07/1964 Savonnières-Devant-Bar · Épouse d'Adrien Gandy",
    occ="Couturière",
    facts=["Née rue Sainte-Barbe à Lavaveix-les-Mines (Creuse), fille de François Gendraud (1846-1913, né à Saint-Julien-Puy-Lavèze, Puy-de-Dôme) et Marie Pallaudeau (1838-1920). Couturière ; bans publiés à Puy-Malsignat et Saint-Médard, contrat le 13/12/1897 à Aubusson, mariage le 27/12/1897 à Saint-Médard — même jour de l'année que sa fille Marie-Louise, 23 ans plus tard (27/12/1920). Décédée à 90 ans à Savonnières-Devant-Bar. Source : arbre jacquesmarly."],
    pdoc=doc("jeandrot", "marie+louise"))
add("charles-francois-malet", 5, "malet", "Charles-François Malet",
    "Trisaïeul maternel",
    "11/11/1810 La Chaussée-Tirancourt – 12/03/1888 Belloy-sur-Somme · Époux de Joséphine Émilie Depont rené",
    facts=["Né à La Chaussée-Tirancourt (Somme) ; déclarant de la naissance de son fils Ulysse en 1856 à Belloy-sur-Somme. Famille Malet tisserande de Belloy. Source : arbre jacquesmarly."],
    pdoc=doc("malet", "charles+francois"))
add("josephine-emilie-depontrene", 5, "malet", "Joséphine Émilie Depont... ",
    "Trisaïeule maternelle",
    "12/09/1819 Belloy-sur-Somme – 27/08/1892 Belloy-sur-Somme · Épouse de Charles-François Malet",
    facts=["Familles Depont.../Dupont... de Belloy-sur-Somme ; épousa Charles-François Malet, mère d'Ulysse Arcade (1856) et de ses frères et sœurs. Source : arbre jacquesmarly."],
    pdoc=doc("depontrene", "josephine+emilie"))
add("louis-etienne", 5, "etienne", "Louis Étienne",
    "Trisaïeul maternel",
    "06/04/1839 Malancourt · Époux de Thérèse Léontine Blandin",
    facts=["Né à Malancourt (Meuse) ; déclarant de la naissance de son fils Narcisse en 1863, « père, 24 ans », témoins Victor Blandin (beau-frère) et Étienne Didier. Source : arbre jacquesmarly."],
    pdoc=doc("etienne", "louis"), cls="found")
add("therese-blandin", 5, "etienne", "Thérèse Léontine Antoinette Blandin",
    "Trisaïeule maternelle",
    "28/10/1839 Malancourt – avant 1886 · Épouse de Louis Étienne",
    facts=["Née à Malancourt ; son frère Victor Blandin est témoin de la naissance de Narcisse (1863). Décédée avant le 27/10/1886 (mention portée au mariage de son fils). Source : arbre jacquesmarly."],
    pdoc=doc("blandin", "therese+leontine+antoinette"), cls="found")
add("jean-hyacinthe-desoudin", 5, "desoudin", "Jean Hyacinthe Désoudin",
    "Trisaïeul maternel",
    "1839 – 1907 · Époux de Louise Sophie Jouron",
    facts=["Selon l'arbre jacquesmarly : fils de Nicolas Désoudin (1803-1876) et Marie Louise Arnould (1804-1863) ; époux de Louise Sophie Jouron (1841-1909), père de Marie Joséphine (1865). Fiche détaillée en cours de vérification ligne par ligne."],
    cls="found")
add("louise-sophie-jouron", 5, "desoudin", "Louise Sophie Jouron",
    "Trisaïeule maternelle",
    "1841 – 1909 · Épouse de Jean Hyacinthe Désoudin",
    facts=["Selon l'arbre jacquesmarly : fille de Jean Baptiste Jouron (ca 1807-ca 1858) et Lucie Poulain (d'après la souche de l'arbre) ; épouse Jean Hyacinthe Désoudin. Fiche détaillée en cours de vérification."],
    cls="found")

# ---------- Génération 6 ----------
add("nicolas-lesser-1829", 6, "lesser", "Nicolas Lesser",
    "Quadrisaïeul paternel",
    "10/05/1829 Keskastel – 04/08/1901 Bar-le-Duc · Époux de Madeleine Hutin",
    occ="Tailleur d'habits",
    facts=["Né à Keskastel (Bas-Rhin, alors en Moselle annexée... en Alsace), fils de Philippe Leser, journalier devenu tailleur. « Option pour la nationalité française » le 17/04/1872 à Keskastel : né Français, il choisit de rester français après l'annexion allemande de l'Alsace-Moselle (1871), puis s'installe durablement à Bar-le-Duc comme tailleur d'habits — adresse rue de l'Horloge n°5 de 1866 à sa mort en 1901. Mariage le 30/10/1852 à Bar-le-Duc avec Madeleine Hutin, « dévideuse ». Huit enfants, dont Ferdinand (1859). Source : arbre jacquesmarly (« Nicolas Lesser (1) », oc=1)."],
    pdoc=doc("lesser", "nicolas") + "&oc=1", notable=True)
add("madeleine-hutin", 6, "hutin", "Madeleine Hutin",
    "Quadrisaïeule paternelle",
    "21/03/1835 Bar-le-Duc · Épouse de Nicolas Lesser",
    occ="Dévideuse, bobineuse",
    facts=["Née à Bar-le-Duc, fille de Claude Martin Hutin et Marie Joséphine Guion. « Dévideuse » sur son acte de mariage (1852), « bobineuse » au recensement de 1856 : métiers du textile barisien (dévidage et bobinage de fils). Témoins de son mariage : Pierre Adolphe Marchal (premier conseiller municipal), François Guion et Charles Louis Benjamin Boinet (oncles), Jean Hutin, Pierre Nicolas Pilson (beau-frère). Source : arbre jacquesmarly."],
    pdoc=doc("hutin", "madeleine"))
add("charles-frederic-ettel", 6, "ettel", "Charles Frédéric Ettel",
    "Quadrisaïeul paternel (paternel de Marie Catherine)",
    "01/07/1839 Strasbourg – 02/12/1865 Bar-le-Duc · Époux de Catherine Petit",
    occ="Chaudronnier",
    facts=["Né à Strasbourg (faubourg national n°9), chaudronnier sur son acte de mariage. Fils du cordonnier Jean Auguste Ettel, mort à 34 ans à Strasbourg (1847) ; Charles Frédéric remonte la Meuse et épouse Catherine Adélaïde Petit le 29/03/1862 à Bar-le-Duc. Il meurt à 26 ans, laissant sa veuve avec Marie Catherine (3 ans) et Émile Charles (1 an) — Émile Charles mourra à Kourou (Guyane) le 19/12/1915. Source : arbre jacquesmarly."],
    pdoc=doc("ettel", "charles+frederic"))
add("catherine-adelaide-petit", 6, "petit", "Catherine Adélaïde Petit",
    "Quadrisaïeule paternelle (maternelle de Marie Catherine)",
    "02/12/1834 Bar-le-Duc · Épouse de Charles Frédéric Ettel, puis Pierre Adolphe Thiébaut",
    occ="Corsetière, ouvrière en corset",
    facts=["Née place Nazareth à Bar-le-Duc à midi, déclarant son père Joseph Petit, plafonneur. Corsetière au recensement de 1861 (rue des Ducs de Bar n°57), « ouvrière en corset » à son mariage (1862) — le métier de corsetière est une spécialité barisienne, transmise à sa fille Marie Catherine. Veuve à 30 ans, remariée le 22/07/1872 à Pierre Adolphe Thiébaut (1837-), trois autres enfants (Clémentine 1873, Jeanne 1876-1959 Belgique, Albert v.1896 — l'arbre signale une anomalie d'âge pour ce dernier). Source : arbre jacquesmarly."],
    pdoc=doc("petit", "catherine+adelaide"))
add("georges-schaefer", 6, "schaeffer", "Georges Schaefer",
    "Quadrisaïeul maternel (paternel de Louise)",
    "01/04/1835 Cosswiller · Époux d'Élisabeth Leibrock",
    facts=["Né à Cosswiller (Bas-Rhin), déclarant de la naissance de sa fille Louise le 15/04/1868 (témoins Jean Graff, maire Jacques Gasser, Chrétien Bleyer). Source : arbre jacquesmarly."],
    pdoc=doc("schaefer", "georges"))
add("elisabeth-leibrock", 6, "schaeffer", "Élisabeth Leibrock",
    "Quadrisaïeule maternelle (maternelle de Louise)",
    "08/12/1837 Romanswiller · Épouse de Georges Schaefer",
    facts=["Née à Romanswiller (Bas-Rhin) ; épouse Georges Schaefer, mère de Louise (1868). Source : arbre jacquesmarly."],
    pdoc=doc("leibrock", "elisabeth"))
add("jules-guery", 6, "guery", "Jules Guéry",
    "Quadrisaïeul maternel (paternel de Louis Eugène)",
    "04/10/1845 Rosnes – 24/11/1902 Rosnes · Époux de Marie Victorine Raulet",
    occ="Émouleur, journalier, coquetier, manouvrier, cultivateur",
    facts=["Né et mort à Rosnes (Meuse). Polyvalent comme beaucoup d'artisans ruraux : émouleur (1867, 1874), « émouleur ambulant » (1875), journalier (1872), coquetier — marchand de menus comestibles — (1880-1881), manouvrier (1884), cultivateur sur les mariages de ses enfants (1892-1896), « sans profession » à son décès (1902). Dix enfants. Source : arbre jacquesmarly."],
    pdoc=doc("guery", "jules"))
add("marie-victorine-raulet", 6, "raulet", "Marie Victorine Raulet",
    "Quadrisaïeule maternelle (maternelle de Louis Eugène)",
    "12/08/1847 Rosnes – après le 20/06/1910 · Épouse de Jules Guéry, puis Nicolas Wilheim",
    occ="Journalière",
    facts=["Née à Rosnes à 19h00 (« 19 ans sur relevé de mariage »), fille de François Nicolas Raulet (1809-1885, né à Longchamps-sur-Aire) et Marie Catherine Radouant (1807-). Veuve de Jules Guéry (1902), remariée le 20/06/1910 à Condé (Meuse) avec Nicolas Wilheim. Source : arbre jacquesmarly."],
    pdoc=doc("raulet", "marie+victorine"))
add("jules-gandy", 6, "gandy", "Jules Gervais Gandy",
    "Quadrisaïeul maternel (paternel d'Adrien)",
    "19/06/1845 Aubusson – 30/10/1906 Aubusson · Époux de Marie Chambaraud",
    facts=["Né rue des Méris à Aubusson (Creuse) ; son fils Adrien, né enfant naturel en 1872, est légitimé par son mariage avec Marie Chambaraud le 14/12/1872. Décédé à Aubusson. Source : arbre jacquesmarly."],
    pdoc=doc("gandy", "jules+gervais"))
add("marie-chambaraud", 6, "gandy", "Marie Chambaraud",
    "Quadrisaïeule maternelle (maternelle d'Adrien)",
    "11/09/1846 Aubusson – 08/01/1880 Aubusson · Épouse de Jules Gervais Gandy",
    facts=["Née à Aubusson ; mère d'Adrien (1872, légitimé au mariage du 14/12/1872). Décédée rue Saint-Jean à Aubusson à 33 ans. Source : arbre jacquesmarly."],
    pdoc=doc("chambaraud", "marie"))
add("francois-gendraud", 6, "jeandrot", "François Gendraud",
    "Quadrisaïeul maternel (paternel de Marie Louise Jeandrot)",
    "22/09/1846 Saint-Julien-Puy-Lavèze – 06/11/1913 Néoux · Époux de Marie Pallaudeau",
    facts=["Né au Bourg (Saint-Julien-Puy-Lavèze, Puy-de-Dôme), venu en Creuse ; « grand-père maternel » et témoin à la naissance de Marie-Louise Gandy (1900). Décédé à La Bregère (Néoux, Creuse). Le nom s'écrit aussi Geandreau/Jeandrot dans les actes. Source : arbre jacquesmarly."],
    pdoc=doc("gendraud", "francois"))
add("marie-pallaudeau", 6, "jeandrot", "Marie Pallaudeau",
    "Quadrisaïeule maternelle (maternelle de Marie Louise Jeandrot)",
    "17/09/1838 Saint-Médard – 02/06/1920 Savigny-sur-Ardres · Épouse de François Gendraud",
    facts=["Née à Plagne (Saint-Médard, Creuse) ; suit la famille en Meuse et meurt à Savigny-sur-Ardres à 81 ans, dans la maison des Rouffanche. Source : arbre jacquesmarly."],
    pdoc=doc("pallaudeau", "marie"))
add("jean-claude-malet", 6, "malet", "Jean-Claude Malet",
    "Quadrisaïeul maternel",
    "1787 – 1829 · Époux de Marie-Madeleine Bossus",
    facts=["Selon la souche de l'arbre jacquesmarly : père de Charles-François Malet (1810-1888), fils de Jean François Malet (ca 1737-1793) et Marie Anne Vieille (1754-1832). Fiche détaillée à vérifier ligne par ligne."],
    cls="found")
add("marie-madeleine-bossus", 6, "malet", "Marie-Madeleine Bossus",
    "Quadrisaïeule maternelle",
    "1784- · Épouse de Jean-Claude Malet",
    facts=["Selon la souche de l'arbre : fille de Jean-Claude Bossus/Bochus (? 1734-1784) et Marie-Louise Boullenger (ca 1746-1789) ; épouse Jean-Claude Malet en premières... (orthographe Bossus/Bochus incertaine). Fiche détaillée à vérifier."],
    cls="found")
add("denis-etienne", 6, "etienne", "Denis Étienne",
    "Quadrisaïeul maternel (paternel de Louis)",
    "1803 – 1868 · Époux d'Anne Jouron",
    facts=["Selon la souche de l'arbre jacquesmarly : fils de Nicolas Étienne (1780-1815) et Anne Marie Bliard (1767-?1832) ; époux d'Anne Jouron (1803-1878), père de Louis (1839). Fiche détaillée à vérifier ligne par ligne."],
    cls="found")
add("anne-jouron", 6, "etienne", "Anne Jouron",
    "Quadrisaïeule maternelle (maternelle de Louis)",
    "1803 – 1878 · Épouse de Denis Étienne",
    facts=["Selon la souche de l'arbre : fille de Jacques Jouron (1768-1814) et Élisabeth Désoudin (1768-) — les deux familles Étienne et Désoudin de Malancourt se croisent à nouveau une génération plus bas. Fiche détaillée à vérifier."],
    cls="found")
add("nicolas-desoudin", 6, "desoudin", "Nicolas Désoudin",
    "Quadrisaïeul maternel (paternel de Jean Hyacinthe)",
    "1803 – 1876 · Époux de Marie Louise Arnould",
    facts=["Selon la souche de l'arbre jacquesmarly : fils de Jean Désoudin (1774-1863) et Anne Marie Jouron (ca 1780-1850) ; époux de Marie Louise Arnould (1804-1863). Fiche détaillée à vérifier."],
    cls="found")
add("marie-louise-arnould", 6, "desoudin", "Marie Louise Arnould",
    "Quadrisaïeule maternelle (maternelle de Jean Hyacinthe)",
    "1804 – 1863 · Épouse de Nicolas Désoudin",
    facts=["Selon la souche de l'arbre : fille de Nicolas Arnould (ca 1760-1822) et Hélène Viard (ca 1765-ca 18..). Fiche détaillée à vérifier."],
    cls="found")

# ---------- Génération 7 ----------
add("philippe-leser", 7, "lesser", "Philippe Leser",
    "Pentisaïeul paternel",
    "16/09/1797 Keskastel – 03/03/1861 Keskastel · Époux d'Anne Marie Feuerstolz",
    occ="Journalier, puis tailleur d'habits",
    facts=["Né à Keskastel (Bas-Rhin), fils de Nicolas Leser (1766-1818, né à Bettring-Holving en Moselle) et Catherine Gabilion (1770-1847, née à Landeau en Bavière). Journalier sur son acte de mariage (1824), puis tailleur d'habits sur les actes de ses enfants : la famille Leser passe du journalier au tailleur, métier transmis à Nicolas puis Ferdinand. Installation à Bar-le-Duc (rue de Savonnières n°61, 1844-1856) avant un retour/retraite à Keskastel où il meurt en 1861. L'orthographe « Leser » devient « Lesser » à Bar-le-Duc. Source : arbre jacquesmarly."],
    pdoc=doc("leser", "philippe"))
add("anne-marie-feuerstolz", 7, "lesser", "Anne Marie Feuerstolz",
    "Pentisaïeule paternelle",
    "24/11/1802 Keskastel – 22/10/1855 Bar-le-Duc · Épouse de Philippe Leser",
    facts=["Née à Keskastel ; épouse Philippe Leser le 25/06/1824. Huit enfants, dont Nicolas (1829) et Pierre Alexandre (1844, né à l'hospice civil de Bar-le-Duc). Décédée rue de Savonnières n°61 à Bar-le-Duc, son mari déclarant. Source : arbre jacquesmarly."],
    pdoc=doc("feuerstolz", "anne+marie"))
add("jean-auguste-ettel", 7, "ettel", "Jean Auguste Ettel",
    "Pentisaïeul paternel (paternel de Charles Frédéric)",
    "14/08/1813 Strasbourg – 23/12/1847 Strasbourg · Époux de Catherine Koellé",
    occ="Cordonnier",
    facts=["Né à Strasbourg, fils du cordonnier Jean Jacques Ettel (1762, Dörrenbach) et Catherine Marguerite Salomé Stauffert. Cordonnier en 1835 ; mariage le 22/08/1835 à Strasbourg (témoins : Georges Stauffert, Georges Koellé frère de l'épouse, Jonathan Hoffmann, Jean Jacques Ettel frère de l'époux). Mort à 34 ans, laissant Catherine Koellé veuve avec Charles Frédéric (8 ans). Source : arbre jacquesmarly (EC Strasbourg)."],
    pdoc=doc("ettel", "jean+auguste"))
add("catherine-koelle", 7, "ettel", "Catherine Koellé",
    "Pentisaïeule paternelle (maternelle de Charles Frédéric)",
    "08/09/1807 Neuwiller – 30/09/1855 Strasbourg · Épouse de Jean Auguste Ettel",
    facts=["Née à Neuwiller (Haut-Rhin) ; son frère Georges Koellé (v.1797) est témoin de son mariage (1835). Veuve à 40 ans (1847), décédée à Strasbourg en 1855. Source : arbre jacquesmarly."],
    pdoc=doc("koelle", "catherine"))
add("joseph-petit", 7, "petit", "Joseph Petit",
    "Pentisaïeul paternel (paternel de Catherine Adélaïde)",
    "17/09/1802 Bar-sur-Ornain – 05/11/1871 Bar-le-Duc · Époux de Marie Sophie Garaudel",
    occ="Plafonneur, peintre en bâtiment",
    facts=["Né à Bar-sur-Ornain (aujourd'hui rattaché à Bar-le-Duc) ; « plafonneur » sur la naissance de sa fille Catherine (1834) et le mariage de celle-ci (1862), « peintre en bâtiment » sur son acte de décès. Bans publiés les 23 et 30/10/1831, mariage le 02/11/1831 à Bar-le-Duc. Dix enfants (1833-1850). Adresses suivies par recensements : rue de Corotte n°14 (1836), place Nazareth n°1 (1841-1846), impasse de la Grande Rue n°63 (1851), rue des Ducs de Bar n°57 (1856-1866), n°36 à son décès. Source : arbre jacquesmarly."],
    pdoc=doc("petit", "joseph"))
add("marie-sophie-garaudel", 7, "petit", "Marie Sophie Garaudel",
    "Pentisaïeule paternelle (maternelle de Catherine Adélaïde)",
    "05/06/1811 Bar-sur-Ornain · Épouse de Joseph Petit",
    facts=["Née à Bar-sur-Ornain, fille de Claude Garaudel (1761-1832) et Marie Catherine Maxe (1772-1832) — ses deux parents décèdent le même jour, 24/05/1832, à Bar-le-Duc (Joseph Petit est témoin du décès de son beau-père). Épouse Joseph Petit le 02/11/1831. Source : arbre jacquesmarly."],
    pdoc=doc("garaudel", "marie+sophie"))
add("claude-martin-hutin", 7, "hutin", "Claude Martin Hutin",
    "Pentisaïeul paternel (paternel de Madeleine)",
    "02/04/1805 Naives-en-Blois – 26/04/1875 Fains · Époux de Marie Joséphine Guion",
    facts=["Né à Naives-en-Blois (Meuse) ; père de Madeleine Hutin (1835). Décédé à « l'Asile d'aliénés » de Fains (Meuse) le 26/04/1875, à 70 ans. Source : arbre jacquesmarly."],
    pdoc=doc("hutin", "claude+martin"))
add("marie-josephine-guion", 7, "hutin", "Marie Joséphine Guion",
    "Pentisaïeule paternelle (maternelle de Madeleine)",
    "08/06/1811 Bar-le-Duc – 08/08/1854 Bar-le-Duc · Épouse de Claude Martin Hutin",
    facts=["Née à Bar-le-Duc ; épouse Claude Martin Hutin, mère de Madeleine (1835). Décédée rue de Véel n°92 à Bar-le-Duc ; son gendre Nicolas Lesser déclare le décès de sa belle-mère (1854, témoin aussi au décès... ). Son oncle François Guion est témoin du mariage de Madeleine en 1852. Source : arbre jacquesmarly."],
    pdoc=doc("guion", "marie+josephine"))
add("francois-guery", 7, "guery", "François Guéry",
    "Pentisaïeul maternel (paternel de Jules)",
    "16/02/1812 Combles-en-Barrois – 21/07/1873 Rosnes · Époux de Marie Jeanne Collin",
    facts=["Né à Combles-en-Barrois (Meuse) ; épouse Marie Jeanne Collin le 07/01/1840 à Bar-le-Duc (témoins : Nicolas Guéry, Jean et Jean Baptiste Michaux cousins de l'époux, Antoine Raulet). Quatre enfants à Rosnes : Nicolas Pol (1841-1870), Jules (1845-1902), Charles (1848-1851), Eugène (1855-1858). Parents non documentés dans l'arbre. Source : arbre jacquesmarly."],
    pdoc=doc("guery", "francois"))
add("marie-jeanne-collin", 7, "collin", "Marie Jeanne Collin",
    "Pentisaïeule maternelle (maternelle de Jules)",
    "22/01/1817 Bar-le-Duc · Épouse de François Guéry, puis Jean Étienne Larcher",
    occ="Vigneronne, ménagère",
    facts=["Née rue du Four à Bar-le-Duc (19h00), déclarante Marie Dornois, sage-femme ; témoin André Collin (1765-) — probablement un parent. « Enfant naturel » : sa mère Marie Anne Collin (1796-1837, décédée à l'hospice civil de Bar-le-Duc) n'est pas mariée et le père n'est pas nommé (« noté en marge de son acte de mariage »). Vigneronne sur son acte de mariage (1840) — les coteaux de Bar-le-Duc. Veuve, remariée le 04/07/1874 à Jean Étienne Larcher (1803-). Source : arbre jacquesmarly."],
    pdoc=doc("collin", "marie+jeanne"))
add("francois-nicolas-raulet", 7, "raulet", "François Nicolas Raulet",
    "Pentisaïeul maternel (paternel de Marie Victorine)",
    "30/04/1809 Longchamps-sur-Aire – 11/02/1885 Rosnes · Époux de Marie Catherine Radouant",
    facts=["Né à Longchamps-sur-Aire (Meuse) ; épouse Marie Catherine Radouant, père de Marie Victorine (1847). Son gendre Jules Guéry déclare son décès à Rosnes en 1885. Parents non documentés dans l'arbre. Source : arbre jacquesmarly."],
    pdoc=doc("raulet", "francois+nicolas"))
add("marie-catherine-radouant", 7, "raulet", "Marie Catherine Radouant",
    "Pentisaïeule maternelle (maternelle de Marie Victorine)",
    "26/05/1807 Rosnes – après 1885 · Épouse de François Nicolas Raulet",
    facts=["Née à Rosnes, fille de Claude Radouant (1770-1857) ; témoin à sa naissance : Joseph Fromont. Épouse François Nicolas Raulet ; mère de Marie Victorine (1847). Source : arbre jacquesmarly."],
    pdoc=doc("radouant", "marie+catherine"))

# ---------- Génération 8 ----------
add("nicolas-leser-1766", 8, "lesser", "Nicolas Leser",
    "Hexaïeul paternel",
    "07/12/1766 Bettring-Holving – 11/05/1818 Keskastel · Époux de Catherine Gabilion",
    facts=["Né à Bettring (Holving, Moselle) ; installé à Keskastel (Bas-Rhin) où il meurt en 1818. Père de Philippe (1797). Source : arbre jacquesmarly."],
    pdoc=doc("leser", "nicolas"))
add("catherine-gabilion", 8, "lesser", "Catherine Gabilion",
    "Hexaïeule paternelle",
    "28/10/1770 Landeau (Bavière) – 10/08/1847 Keskastel · Épouse de Nicolas Leser",
    facts=["Née à Landeau en Bavière (Allemagne) — migration palatine vers la Moselle alsacienne, comme les Ettel de Dörrenbach une génération plus tard. Veuve en 1818, elle meurt à Keskastel en 1847 à 76 ans. Source : arbre jacquesmarly."],
    pdoc=doc("gabilion", "catherine"))
add("jean-jacques-ettel", 8, "ettel", "Jean Jacques Ettel",
    "Hexaïeul paternel (paternel de Jean Auguste)",
    "23/09/1762 Dörrenbach – 29/10/1833 Strasbourg · Époux de Catherine Stauffert",
    occ="Cordonnier",
    facts=["Né à Dörrenbach (Palatinat, Allemagne), fils de Jean Michel Nicolas Ettel (1737) et Anne Dorothée Fried. Cordonnier à Strasbourg (rue des Dentelles n°4, puis rue du Bain-aux-Plantes). Triple parcours matrimonial remarquable : 1) mariage avant 1790 avec Marie Salomé Koehler (fils Jean Philippe, 1794) ; 2) mariage le 27/12/1794 avec Éve Barbe Liedert (1764-), DIVORCE le 19/12/1796 — rare sous la Révolution, Jean Jacques est « noté cordonnier sur son acte de divorce » ; 3) mariage le 04/02/1797 (16 pluviôse an V) avec Catherine Marguerite Salomé Stauffert, union dont naîtra Jean Auguste (1813). Source : arbre jacquesmarly (EC Strasbourg)."],
    pdoc=doc("ettel", "jean+jacques"), notable=True)
add("catherine-stauffert", 8, "ettel", "Catherine Marguerite Salomé Stauffert",
    "Hexaïeule paternelle (maternelle de Jean Auguste)",
    "13/07/1777 Strasbourg – 17/06/1848 Strasbourg · Épouse de Jean Jacques Ettel",
    facts=["Famille protestante strasbourgeoise (paroisse Saint-Pierre-le-Vieux) : fille de Jean Daniel Stauffert (1750-1827) et Marie Salomé Menninger (1749-1829). Mariage le 04/02/1797 à Strasbourg (oncles Geofroi et Jean Léonard Stauffert témoins). Décédée « d'apoplexie » (mention en marge) place de l'Hôpital Civil n°14 à 21h00, déclarant Daniel Loesling, voisin. Source : arbre jacquesmarly."],
    pdoc=doc("stauffert", "catherine+marguerite+salome"))
add("nicolas-petit-1780", 8, "petit", "Nicolas Petit",
    "Hexaïeul paternel (paternel de Joseph)",
    "01/11/1780 Bar-le-Duc – 28/12/1861 Bar-le-Duc · Époux d'Anne Jogrecht",
    occ="Bâttier, plafonneur, vigneron",
    facts=["Baptisé le 01/11/1780 en l'église Notre-Dame de Bar-le-Duc (parrain Nicolas Trompette, marraine Lucie Petit), fils de Nicolas Petit (1739-) et Anne Bouvier. « Bâttier » sur la naissance de Joseph (1802), « plafonneur » ensuite, « ancien plafonneur » et « vigneron » en 1861 (rue de Véel n°147) — longévité remarquable : 81 ans. Mariage le 01/03/1801 (10 ventôse an IX) à Bar-sur-Ornain. Source : arbre jacquesmarly (registres paroissiaux puis EC)."],
    pdoc=doc("petit", "nicolas"))
add("anne-jogrecht", 8, "petit", "Anne Jogrecht",
    "Hexaïeule paternelle (maternelle de Joseph)",
    "11/05/1779 Bar-le-Duc – 29/07/1864 Bar-le-Duc · Épouse de Nicolas Petit",
    facts=["Née à Bar-le-Duc, baptisée le 12/05/1779 en l'église Saint-Pierre (parrain Jean Lecomte, marraine Anne Sauvage) — famille protestante ? (orthographes Jogrecht/Joggerts/Yoggerts selon les actes). Fille d'Antoine Joggerts et Anne Lecomte. Mariage le 01/03/1801 ; dernière années à l'hospice civil de Bar-le-Duc, décédée à 85 ans. Source : arbre jacquesmarly."],
    pdoc=doc("jogrecht", "anne"))
add("pere-inconnu-collin", 8, "collin", "Père inconnu",
    "Père de Marie Jeanne Collin (non nommé)",
    "Non documenté",
    facts=["Marie Jeanne Collin (1817) est née enfant naturel de Marie Anne Collin (1796-1837) ; le père n'est pas nommé dans l'acte (mention en marge au mariage de 1840)."],
    cls="mention")
add("marie-anne-collin", 8, "collin", "Marie Anne Collin",
    "Hexaïeule maternelle (maternelle de Marie Jeanne)",
    "14/01/1796 Bar-le-Duc – 16/10/1837 Bar-le-Duc",
    facts=["Née à Bar-le-Duc ; mère de Marie Jeanne Collin (1817, enfant naturel). Décédée à l'hospice civil de Bar-le-Duc à 41 ans. Source : arbre jacquesmarly."],
    pdoc=doc("collin", "marie+anne"))
add("claude-radouant", 8, "raulet", "Claude Radouant",
    "Hexaïeul maternel (paternel de Marie Catherine)",
    "10/07/1770 Rosnes – 31/12/1857 Vavincourt",
    facts=["Né à Rosnes (Meuse) ; père de Marie Catherine Radouant (1807). Décédé à Vavincourt à 87 ans. Source : arbre jacquesmarly."],
    pdoc=doc("radouant", "claude"))
add("mere-inconnue-radouant", 8, "raulet", "Mère inconnue",
    "Mère de Marie Catherine Radouant (non documentée)",
    "Non documentée",
    facts=["L'épouse de Claude Radouant n'est pas identifiée dans les fiches lues de l'arbre jacquesmarly."],
    cls="mention")

# ---------- Génération 9 ----------
add("jean-michel-nicolas-ettel", 9, "ettel", "Jean Michel Nicolas Ettel",
    "Heptaïeul paternel",
    "1737 Dörrenbach – avant 1802 · Époux d'Anne Dorothée Fried",
    facts=["Selon la souche de l'arbre : fils de Johannes Ettel et Anna Elisabeth Keyßer, de Dörrenbach (Palatinat) ; père de Jean Jacques Ettel (1762). Fiche détaillée à vérifier."],
    cls="found")
add("anne-dorothee-fried", 9, "ettel", "Anne Dorothée Fried",
    "Heptaïeule paternelle",
    "vers 1737 – avant 1802 · Épouse de Jean Michel Nicolas Ettel",
    facts=["Selon la souche de l'arbre : fille de Jean Martin Fried et Anne Catherine Silberg ; épouse Jean Michel Nicolas Ettel à Dörrenbach. Fiche détaillée à vérifier."],
    cls="found")
add("jean-daniel-stauffert", 9, "ettel", "Jean Daniel Stauffert",
    "Heptaïeul paternel (paternel de Catherine)",
    "19/08/1750 Strasbourg – 03/06/1827 Strasbourg · Époux de Marie Salomé Menninger",
    facts=["Né à la paroisse protestante Saint-Pierre-le-Vieux (Strasbourg) ; père de Catherine Marguerite Salomé (1777). Décédé rue du Bain-aux-Plantes n°41. Source : arbre jacquesmarly."],
    pdoc=doc("stauffert", "jean+daniel"))
add("marie-salome-menninger", 9, "ettel", "Marie Salomé Menninger",
    "Heptaïeule paternelle (maternelle de Catherine)",
    "05/02/1749 Strasbourg – 19/03/1829 Strasbourg · Épouse de Jean Daniel Stauffert",
    facts=["Baptisée à la paroisse protestante Saint-Pierre-le-Vieux de Strasbourg ; mère de Catherine (1777) ; décédée rue du Bain-aux-Plantes n°41, dans la même rue que la famille Ettel cordonniers. Source : arbre jacquesmarly."],
    pdoc=doc("menninger", "marie+salome"))
add("nicolas-petit-1739", 9, "petit", "Nicolas Petit",
    "Heptaïeul paternel",
    "07/07/1739 Bar-le-Duc – avant 1801 · Époux d'Anne Bouvier",
    facts=["Né à Bar-le-Duc ; père de Nicolas Petit (1780). Son beau-frère (?) Jean Étienne Petit (v.1731) et sa femme Anne Bouvier sont témoins du mariage de leur fils en 1801 — Anne Bouvier y est dite « mère de l'époux », Nicolas (1739) déjà décédé (« avant 1801 »). Source : arbre jacquesmarly."],
    pdoc=doc("petit", "nicolas") + "&oc=1")
add("anne-bouvier", 9, "petit", "Anne Bouvier",
    "Heptaïeule paternelle",
    "Épouse de Nicolas Petit (1739)",
    facts=["Épouse de Nicolas Petit (1739-), mère de Nicolas (1780) ; témoin du mariage de son fils le 01/03/1801 à Bar-sur-Ornain, dite « mère de l'époux ». Dates non documentées dans les fiches lues. Source : arbre jacquesmarly."],
    pdoc=doc("bouvier", "anne"))
add("antoine-joggerts", 9, "petit", "Antoine Joggerts",
    "Heptaïeul paternel (paternel d'Anne)",
    "avant 1801 · Époux d'Anne Lecomte",
    facts=["Père d'Anne Jogrecht (1779). Orthographe du nom instable : Joggerts / Jogrecht / Yoggerts selon les actes. Source : arbre jacquesmarly."],
    pdoc=doc("joggerts", "antoine"), cls="found")
add("anne-lecomte", 9, "petit", "Anne Lecomte",
    "Heptaïeule paternelle (maternelle d'Anne)",
    "Épouse d'Antoine Joggerts",
    facts=["Ses frères Jean Lecomte (v.1756) et Claude Lecomte (v.1750), dits « oncles à l'épouse », sont témoins du mariage de sa fille Anne avec Nicolas Petit en 1801 ; Jean Lecomte est aussi parrain d'Anne en 1779. Source : arbre jacquesmarly."],
    pdoc=doc("lecomte", "anne"), cls="found")

# ---------- Groupes (ordre d'affichage dans chaque rangée) ----------
# (id groupe, génération, [membres]) ; couple = [père, mère]
GROUPS = [
    ("g1-couple", 1, ["thomas-lesser", "sabrina-fievet"]),
    ("g2-lesser", 2, ["jacques-lesser", "agnes-malet"]),
    ("g2-fievet", 2, ["michel-fievet", "nicole-leroy"]),
    ("g3-lesser", 3, ["michel-jacques-lesser", "marie-louise-denise-rouffanche"]),
    ("g3-malet", 3, ["emile-malet", "marguerite-etienne"]),
    ("g3-fievet-parents", 3, ["pere-inconnu-fievet", "mere-inconnue-fievet"]),
    ("g4-lesser", 4, ["andre-lucien-lesser", "emilie-lucie-guery"]),
    ("g4-rouffanche", 4, ["jean-rouffanche", "marie-louise-gandy"]),
    ("g4-malet", 4, ["ulysse-malet", "louise-demangin"]),
    ("g4-etienne", 4, ["narcisse-etienne", "marie-josephine-desoudin"]),
    ("g5-lesser", 5, ["ferdinand-lesser", "marie-catherine-ettel"]),
    ("g5-guery", 5, ["louis-eugene-guery", "louise-schaeffer"]),
    ("g5-rouffanche-parents", 5, ["pere-inconnu-rouffanche", "marie-rouffanche"]),
    ("g5-gandy", 5, ["adrien-gandy", "marie-louise-jeandrot"]),
    ("g5-malet", 5, ["charles-francois-malet", "josephine-emilie-depontrene"]),
    ("g5-etienne", 5, ["louis-etienne", "therese-blandin"]),
    ("g5-desoudin", 5, ["jean-hyacinthe-desoudin", "louise-sophie-jouron"]),
    ("g6-lesser", 6, ["nicolas-lesser-1829", "madeleine-hutin"]),
    ("g6-ettel", 6, ["charles-frederic-ettel", "catherine-adelaide-petit"]),
    ("g6-schaeffer", 6, ["georges-schaefer", "elisabeth-leibrock"]),
    ("g6-guery", 6, ["jules-guery", "marie-victorine-raulet"]),
    ("g6-gandy", 6, ["jules-gandy", "marie-chambaraud"]),
    ("g6-gendraud", 6, ["francois-gendraud", "marie-pallaudeau"]),
    ("g6-malet", 6, ["jean-claude-malet", "marie-madeleine-bossus"]),
    ("g6-etienne", 6, ["denis-etienne", "anne-jouron"]),
    ("g6-desoudin", 6, ["nicolas-desoudin", "marie-louise-arnould"]),
    ("g7-leser", 7, ["philippe-leser", "anne-marie-feuerstolz"]),
    ("g7-ettel", 7, ["jean-auguste-ettel", "catherine-koelle"]),
    ("g7-petit", 7, ["joseph-petit", "marie-sophie-garaudel"]),
    ("g7-hutin", 7, ["claude-martin-hutin", "marie-josephine-guion"]),
    ("g7-guery", 7, ["francois-guery", "marie-jeanne-collin"]),
    ("g7-raulet", 7, ["francois-nicolas-raulet", "marie-catherine-radouant"]),
    ("g8-leser", 8, ["nicolas-leser-1766", "catherine-gabilion"]),
    ("g8-ettel", 8, ["jean-jacques-ettel", "catherine-stauffert"]),
    ("g8-petit", 8, ["nicolas-petit-1780", "anne-jogrecht"]),
    ("g8-collin", 8, ["pere-inconnu-collin", "marie-anne-collin"]),
    ("g8-radouant", 8, ["claude-radouant", "mere-inconnue-radouant"]),
    ("g9-ettel-a", 9, ["jean-michel-nicolas-ettel", "anne-dorothee-fried"]),
    ("g9-stauffert", 9, ["jean-daniel-stauffert", "marie-salome-menninger"]),
    ("g9-petit", 9, ["nicolas-petit-1739", "anne-bouvier"]),
    ("g9-jogrecht", 9, ["antoine-joggerts", "anne-lecomte"]),
]

# Parenté : enfant -> [groupe des parents, père, mère]
PAR = {
    "thomas-lesser": ["g2-lesser", "jacques-lesser", "agnes-malet"],
    "sabrina-fievet": ["g2-fievet", "michel-fievet", "nicole-leroy"],
    "jacques-lesser": ["g3-lesser", "michel-jacques-lesser", "marie-louise-denise-rouffanche"],
    "agnes-malet": ["g3-malet", "emile-malet", "marguerite-etienne"],
    "michel-fievet": ["g3-fievet-parents", "pere-inconnu-fievet", "mere-inconnue-fievet"],
    "michel-jacques-lesser": ["g4-lesser", "andre-lucien-lesser", "emilie-lucie-guery"],
    "marie-louise-denise-rouffanche": ["g4-rouffanche", "jean-rouffanche", "marie-louise-gandy"],
    "emile-malet": ["g4-malet", "ulysse-malet", "louise-demangin"],
    "marguerite-etienne": ["g4-etienne", "narcisse-etienne", "marie-josephine-desoudin"],
    "andre-lucien-lesser": ["g5-lesser", "ferdinand-lesser", "marie-catherine-ettel"],
    "emilie-lucie-guery": ["g5-guery", "louis-eugene-guery", "louise-schaeffer"],
    "jean-rouffanche": ["g5-rouffanche-parents", "pere-inconnu-rouffanche", "marie-rouffanche"],
    "marie-louise-gandy": ["g5-gandy", "adrien-gandy", "marie-louise-jeandrot"],
    "ulysse-malet": ["g5-malet", "charles-francois-malet", "josephine-emilie-depontrene"],
    "narcisse-etienne": ["g5-etienne", "louis-etienne", "therese-blandin"],
    "marie-josephine-desoudin": ["g5-desoudin", "jean-hyacinthe-desoudin", "louise-sophie-jouron"],
    "ferdinand-lesser": ["g6-lesser", "nicolas-lesser-1829", "madeleine-hutin"],
    "marie-catherine-ettel": ["g6-ettel", "charles-frederic-ettel", "catherine-adelaide-petit"],
    "louis-eugene-guery": ["g6-guery", "jules-guery", "marie-victorine-raulet"],
    "louise-schaeffer": ["g6-schaeffer", "georges-schaefer", "elisabeth-leibrock"],
    "adrien-gandy": ["g6-gandy", "jules-gandy", "marie-chambaraud"],
    "marie-louise-jeandrot": ["g6-gendraud", "francois-gendraud", "marie-pallaudeau"],
    "charles-francois-malet": ["g6-malet", "jean-claude-malet", "marie-madeleine-bossus"],
    "louis-etienne": ["g6-etienne", "denis-etienne", "anne-jouron"],
    "jean-hyacinthe-desoudin": ["g6-desoudin", "nicolas-desoudin", "marie-louise-arnould"],
    "nicolas-lesser-1829": ["g7-leser", "philippe-leser", "anne-marie-feuerstolz"],
    "madeleine-hutin": ["g7-hutin", "claude-martin-hutin", "marie-josephine-guion"],
    "charles-frederic-ettel": ["g7-ettel", "jean-auguste-ettel", "catherine-koelle"],
    "catherine-adelaide-petit": ["g7-petit", "joseph-petit", "marie-sophie-garaudel"],
    "marie-victorine-raulet": ["g7-raulet", "francois-nicolas-raulet", "marie-catherine-radouant"],
    "philippe-leser": ["g8-leser", "nicolas-leser-1766", "catherine-gabilion"],
    "jean-auguste-ettel": ["g8-ettel", "jean-jacques-ettel", "catherine-stauffert"],
    "joseph-petit": ["g8-petit", "nicolas-petit-1780", "anne-jogrecht"],
    "marie-jeanne-collin": ["g8-collin", "pere-inconnu-collin", "marie-anne-collin"],
    "marie-catherine-radouant": ["g8-radouant", "claude-radouant", "mere-inconnue-radouant"],
    "jean-jacques-ettel": ["g9-ettel-a", "jean-michel-nicolas-ettel", "anne-dorothee-fried"],
    "catherine-stauffert": ["g9-stauffert", "jean-daniel-stauffert", "marie-salome-menninger"],
    "nicolas-petit-1780": ["g9-petit", "nicolas-petit-1739", "anne-bouvier"],
    "anne-jogrecht": ["g9-jogrecht", "antoine-joggerts", "anne-lecomte"],
}

byid = {p["id"]: p for p in P}
assert len(byid) == len(P), "doublon d'id"
grpof = {}
for gid, gen, members in GROUPS:
    for m in members:
        assert m in byid, f"membre inconnu {m}"
        assert byid[m]["gen"] == gen, f"génération incohérente {m}"
        assert m not in grpof, f"deux groupes pour {m}"
        grpof[m] = gid
for p in P:
    assert p["id"] in grpof, f"personne sans groupe: {p['id']}"
for child, (gid, f, m) in PAR.items():
    assert child in byid and f in byid and m in byid, f"PAR réf inconnue {child}"
    assert grpof[f] == gid and grpof[m] == gid, f"PAR groupe faux {child}"
    assert byid[f]["gen"] == byid[child]["gen"] + 1, f"PAR génération {child}"
    assert byid[m]["gen"] == byid[child]["gen"] + 1, f"PAR génération {child}"
# chaque groupe couple = parents d'au plus un enfant de l'arbre
seen = {}
for child, (gid, f, m) in PAR.items():
    assert gid not in seen, f"groupe réutilisé {gid}"
    seen[gid] = child

def esc(s):
    return html.escape(s, quote=False)

def card(p):
    cls = ("node " + p["cls"]).strip()
    if p["notable"]:
        cls += " fluo"
    col = BRANCHCOL.get(p["br"], BRANCHCOL["autre"])
    badges = []
    if p["cls"] == "root":
        badges.append('<span class="badge badge-root">★ Racine</span>')
    if "found" in p["cls"]:
        badges.append('<span class="badge badge-found">Trouvé en ligne</span>')
    if "mention" in p["cls"]:
        badges.append('<span class="badge badge-mention">Citée (fratrie)</span>')
    if p["notable"]:
        badges.append('<span class="badge badge-notable">★ Notable / fait marquant</span>')
    if p["doc"]:
        badges.append('<span class="badge badge-doc">📄 Document</span>')
    out = [f'<div class="{cls}" data-gen="{p["gen"]}" data-branch="{p["br"]}" id="{p["id"]}" '
           f'style="border-top:4px solid {col}">']
    out.append(f'<div class="role">Gén. {p["gen"]} · {esc(p["role"])}</div>')
    out.append(f'<div class="name">{esc(p["name"])}</div>')
    out.append(f'<div class="details">{esc(p["details"])}</div>')
    if p["occ"]:
        out.append(f'<div class="occ">{esc(p["occ"])}</div>')
    for fct in p["facts"]:
        out.append(f'<div class="fact">{esc(fct)}</div>')
    if badges:
        out.append('<div class="badges">' + "".join(badges) + "</div>")
    out.append("</div>")
    return "".join(out)

rows_html = []
maxgen = max(p["gen"] for p in P)
for g in range(1, maxgen + 1):
    gs = [x for x in GROUPS if x[1] == g]
    label = {1: "Thomas & Sabrina et leur génération", 2: "Parents"}.get(g, "")
    glabel = f"Génération {g}" + (f" — {label}" if label else "")
    parts = [f'<div class="grow" data-row="{g}"><div class="glabel">{esc(glabel)}</div><div class="gitems">']
    for gid, gen, members in gs:
        ccls = "grp couple" if len(members) == 2 else "grp"
        parts.append(f'<div class="{ccls}" data-grp="{gid}">')
        for m in members:
            parts.append(card(byid[m]))
        parts.append("</div>")
    parts.append("</div></div>")
    rows_html.append("".join(parts))

person_docs = {p["id"]: p["doc"] for p in P if p["doc"]}
branch_root = {}
for p in P:
    branch_root["thomas-lesser"] = "lesser"
    branch_root["sabrina-fievet"] = "fievet"

# ----- CSS : réutiliser l'en-tête de l'arbre AHL (mêmes styles) -----
ahl = open(AHL, encoding="utf-8").read()
head = ahl[:ahl.find("</head>")]
head = head.replace("<title>Arbre généalogique — Branche paternelle AHL (famille de Côme Ahl)</title>",
                    "<title>Arbre généalogique séparé — Lesser × Fievet (Thomas Lesser et Sabrina Fievet)</title>")
extra_css = """
    .legend-branches { flex-wrap:wrap; }
    .badge-root { background:#3d5a45; color:#fff; border-color:#2c4233; }
    .badge-notable { background:#f2ff1c; color:#1c2200; border-color:#b8c900; }
    .node.search-hit { outline:3px solid #b03a48; outline-offset:1px; }
    .node.dimmed, .grp.dimmed { opacity:.18; }
    .modal-backdrop { position:fixed; inset:0; background:rgba(30,25,18,.45); z-index:60; display:none; }
    .modal-backdrop.open { display:block; }
    .modal-box { position:absolute; left:50%; top:50%; transform:translate(-50%,-50%); width:min(680px,92vw); max-height:88vh; overflow:auto; background:#fff; border:1px solid var(--border); border-radius:12px; box-shadow:0 18px 50px rgba(0,0,0,.25); padding:20px 24px; }
    .modal-box h2 { margin:0 30px 2px 0; font-size:1.25rem; color:var(--accent); }
    .modal-box .m-role { color:var(--muted); font-size:.85rem; margin-bottom:10px; }
    .modal-box .m-block { margin:10px 0; }
    .modal-box .m-block h3 { margin:0 0 4px; font-size:.9rem; color:var(--accent); }
    .modal-box a { color:#2471a3; }
    .modal-close { position:absolute; top:10px; right:14px; border:1px solid var(--border); background:#fff; border-radius:8px; cursor:pointer; font-size:1rem; padding:2px 9px; }
    .modal-box .famlink { cursor:pointer; color:#2471a3; text-decoration:underline; }
"""

legend_branches = "".join(
    f'<span class="lbr"><span class="swatch swatch-br" style="background:{BRANCHCOL[k]}"></span>{esc(v)}</span>'
    for k, v in BRANCHLABEL.items())

branch_options = "".join(f'<option value="{k}">{esc(v)}</option>' for k, v in BRANCHLABEL.items())

header_html = f"""<header id="siteHeader">
<h1>Arbre généalogique séparé — Lesser × Fievet</h1>
<p class="subtitle">{len(P)} personnes · {maxgen} générations · racine : Thomas Jean-Marie Joseph Lesser × Sabrina Fievet</p>
<p style="font-size:.82rem;margin-top:4px">Arbre autonome construit sur le même modèle que l'arbre AHL (mêmes cartes, surbrillance fluo des notables). Sources : arbre Geneanet « jacquesmarly » lu fiche par fiche (actes d'état civil cités dans les fiches), INSEE/GeneaFrance et avis de presse pour Michel Fievet. Les parents de Michel Fievet restent inconnus — voir sa carte.</p>
<div class="legend legend-light" id="legend">
<span class="legend-item"><span class="swatch swatch-root"></span> ★ Racine</span>
<span class="legend-item"><span class="swatch swatch-found"></span> Trouvée en ligne</span>
<span class="legend-item"><span class="swatch swatch-mention"></span> Citée (fratrie / inconnu)</span>
<span class="legend-item"><span class="badge badge-doc">📄 Document</span> Clic = fiche + liens</span>
<span class="legend-item"><span class="badge badge-notable">★ Notable</span> Surbrillance fluo = personne ou fait remarquable relié à la lignée</span>
<span class="legend-item legend-branches" title="Couleur du haut de la carte = famille de la personne">{legend_branches}</span>
</div>
<div class="toolbar">
<button id="btnZoomIn" title="Zoom avant">＋ Zoom</button>
<button id="btnZoomOut" title="Zoom arrière">－ Dézoom</button>
<span class="zoom-readout" id="zoomReadout">100%</span>
<button id="btnFit" title="Voir tout l'arbre">Ajuster à l'écran</button>
<button id="btnToggleLegend" type="button" title="Masquer la légende pour agrandir l'arbre" aria-expanded="true" aria-controls="legend">Masquer la légende</button>
<button id="btnFullscreen" type="button" title="Masquer l'entête et afficher l'arbre en plein écran (Échap pour quitter)" aria-pressed="false">⛶ Plein écran</button>
<span class="tip" style="font-size:0.78rem;color:#665f55;margin-left:6px;">Clic personne = fiche · Glisser = déplacer · Molette/pincer = zoomer</span>
</div>
<div class="search-bar" id="searchBar">
<input type="search" id="searchInput" placeholder="Rechercher un nom, un prénom, un lieu, un métier… (ex. tailleur)" autocomplete="off" aria-label="Rechercher une personne">
<label>Famille / branche <select id="filterBranch" aria-label="Filtrer par famille ou branche">
<option value="">Toutes</option>{branch_options}
</select></label>
<label>Critère <select id="filterCrit" aria-label="Filtrer par critère">
<option value="">Tous</option>
<option value="doc">Avec document lié</option>
<option value="found">Trouvée en ligne</option>
<option value="mention">Citée (fratrie / inconnu)</option>
<option value="notable">Notables (surbrillance fluo)</option>
</select></label>
<button type="button" id="filterReset">Réinitialiser</button>
<button type="button" id="goMatch" title="Centrer l'arbre sur le résultat suivant (ou touche Entrée dans la recherche)">Résultat suivant</button>
<span class="filter-count" id="filterCount" aria-live="polite"></span>
</div>
</header>
"""

JS = r"""
(function(){
  const inv = document.getElementById('inv');
  const stage = document.getElementById('stage');
  const viewport = document.getElementById('viewport');
  const node = id => document.getElementById(id);
  const G = {};
  inv.querySelectorAll('.grp').forEach(g => { G[g.dataset.grp] = g; });
  const SGAP = 40;
  const nw = id => node(id).offsetWidth;
  const rowOf = id => +node(id).closest('.grow').dataset.row;

  // contour(p) : étendue [min,max] par rangée de la personne p et de ses ancêtres,
  // relative au centre de p. Même principe que l'arbre AHL.
  const memo = {}, SEP = {};
  function contour(p){
    if (memo[p]) return memo[p];
    const c = {};
    c[rowOf(p)] = [-nw(p)/2, nw(p)/2];
    if (PAR[p]){
      const f = PAR[p][1], m = PAR[p][2];
      const cf = contour(f), cm = contour(m);
      let D = nw(f)/2 + 14 + nw(m)/2;
      Object.keys(cf).forEach(r => { if (cm[r]) D = Math.max(D, cf[r][1] - cm[r][0] + SGAP); });
      SEP[p] = D;
      [[cf,-D/2],[cm,D/2]].forEach(([src,off])=>{
        Object.keys(src).forEach(r=>{
          const a = src[r][0]+off, b = src[r][1]+off;
          if (c[r]) c[r] = [Math.min(c[r][0],a), Math.max(c[r][1],b)]; else c[r] = [a,b];
        });
      });
    }
    memo[p] = c;
    return c;
  }
  const CX = {};
  function placeTree(p, cx){
    CX[p] = cx;
    if (!PAR[p]) return;
    const f = PAR[p][1], m = PAR[p][2], D = SEP[p];
    placeTree(f, cx - D/2);
    placeTree(m, cx + D/2);
  }
  // Deux racines de génération 1 (couple) : écart D1 couvrant les deux sous-arbres.
  const ct = contour('thomas-lesser'), cs = contour('sabrina-fievet');
  let D1 = nw('thomas-lesser')/2 + 14 + nw('sabrina-fievet')/2;
  Object.keys(ct).forEach(r => { if (cs[r]) D1 = Math.max(D1, ct[r][1] - cs[r][0] + SGAP); });
  placeTree('thomas-lesser', -D1/2);
  placeTree('sabrina-fievet', D1/2);

  function layout(){
    inv.querySelectorAll('.grp').forEach(g => { g.style.gap = ''; g.style.left = '0px'; });
    inv.querySelectorAll('.grp').forEach(g => {
      const ns = [...g.querySelectorAll('.node')];
      const first = ns[0];
      if (ns.length === 2 && g.classList.contains('couple')){
        const a = ns[0], b = ns[1];
        const gap = (CX[b.id] - nw(b.id)/2) - (CX[a.id] + nw(a.id)/2);
        g.style.gap = Math.max(14, gap) + 'px';
      }
      g.style.left = (CX[first.id] - nw(first.id)/2) + 'px';
    });
    let minL = Infinity;
    inv.querySelectorAll('.grp').forEach(q => { minL = Math.min(minL, parseFloat(q.style.left||0)); });
    if (Math.abs(minL) > 0.5){
      inv.querySelectorAll('.grp').forEach(q => { q.style.left = (parseFloat(q.style.left||0) - minL) + 'px'; });
      Object.keys(CX).forEach(k => { CX[k] -= minL; });
    }
    let total = 0;
    inv.querySelectorAll('.grp').forEach(q => { total = Math.max(total, parseFloat(q.style.left||0) + q.offsetWidth); });
    inv.querySelectorAll('.gitems').forEach(g => {
      g.style.width = total + 'px'; g.style.minWidth = total + 'px';
      let h = 0;
      g.querySelectorAll('.grp').forEach(q => { h = Math.max(h, q.offsetHeight); });
      g.style.height = h + 'px';
    });
    return total;
  }
  const totalW = layout();

  // ----- liens SVG : enfant -> barre horizontale -> centre du couple des parents -----
  function rel(el){
    const ir = inv.getBoundingClientRect(), r = el.getBoundingClientRect();
    const z = scale;
    return { x:(r.left-ir.left)/z, y:(r.top-ir.top)/z, w:r.width/z, h:r.height/z,
             cx:(r.left-ir.left)/z + r.width/z/2, cy:(r.top-ir.top)/z + r.height/z/2 };
  }
  function drawLinks(){
    const svg = document.getElementById('links');
    const rows = {};
    inv.querySelectorAll('.grow').forEach(rw => { rows[+rw.dataset.row] = rw; });
    const f1 = v => Math.round(v*10)/10;
    let out = '';
    Object.keys(PAR).forEach(child=>{
      const grp = G[PAR[child][0]];
      const kids = [...grp.querySelectorAll('.node')];
      const a = rel(node(child));
      const f = rel(kids[0]), m = rel(kids[kids.length-1]);
      const pcx = (f.x + (m.x + m.w))/2;
      const top = a.y + a.h;
      const bot = f.y;
      const mid = top + Math.max(8, (bot-top)/2);
      const d = `M ${f1(a.cx)} ${f1(top)} V ${f1(mid)} H ${f1(pcx)} V ${f1(bot)}`;
      out += `<path class="link" d="${d}"></path>`;
      if (kids.length > 1){
        const fcx = f.cx, mcx = m.cx;
        out += `<path class="link couple-link" d="M ${f1(fcx)} ${f1(bot)} H ${f1(mcx)}"></path>`;
      }
    });
    svg.setAttribute('viewBox', `0 0 ${totalW} ${inv.offsetHeight}`);
    svg.setAttribute('width', totalW); svg.setAttribute('height', inv.offsetHeight);
    svg.innerHTML = out;
  }

  // ----- pan / zoom -----
  let scale = 1, tx = 0, ty = 0;
  const readout = document.getElementById('zoomReadout');
  function apply(){
    stage.style.transform = `translate(${tx}px,${ty}px) scale(${scale})`;
    readout.textContent = Math.round(scale*100) + '%';
  }
  function fit(){
    const vw = viewport.clientWidth, vh = viewport.clientHeight;
    const w = totalW, h = inv.offsetHeight;
    scale = Math.min(vw/w, vh/h) * 0.98;
    tx = (vw - w*scale)/2; ty = 10;
    apply();
  }
  function zoomAt(cx, cy, factor){
    const ns = Math.min(3, Math.max(0.02, scale*factor));
    tx = cx - (cx - tx) * (ns/scale);
    ty = cy - (cy - ty) * (ns/scale);
    scale = ns; apply();
  }
  document.getElementById('btnZoomIn').onclick = e => { const r = viewport.getBoundingClientRect(); zoomAt(r.width/2, r.height/2, 1.25); };
  document.getElementById('btnZoomOut').onclick = e => { const r = viewport.getBoundingClientRect(); zoomAt(r.width/2, r.height/2, 0.8); };
  document.getElementById('btnFit').onclick = fit;
  const ff = document.getElementById('btnFitFloat'); if (ff) ff.onclick = fit;
  viewport.addEventListener('wheel', e => {
    e.preventDefault();
    const r = viewport.getBoundingClientRect();
    zoomAt(e.clientX - r.left, e.clientY - r.top, e.deltaY < 0 ? 1.12 : 0.89);
  }, {passive:false});

  let drag = null, moved = false;
  viewport.addEventListener('pointerdown', e => {
    if (e.target.closest('.node') || e.target.closest('button')) return;
    drag = {x:e.clientX, y:e.clientY, tx, ty}; moved = false;
    viewport.setPointerCapture(e.pointerId);
    viewport.classList.add('grabbing');
  });
  viewport.addEventListener('pointermove', e => {
    if (!drag) return;
    const dx = e.clientX - drag.x, dy = e.clientY - drag.y;
    if (Math.abs(dx)+Math.abs(dy) > 4) moved = true;
    tx = drag.tx + dx; ty = drag.ty + dy; apply();
  });
  viewport.addEventListener('pointerup', e => { drag = null; viewport.classList.remove('grabbing'); });
  // pincement (touch pinch)
  const pointers = new Map(); let pinchD = 0;
  viewport.addEventListener('pointerdown', e => { pointers.set(e.pointerId, [e.clientX, e.clientY]); });
  viewport.addEventListener('pointermove', e => {
    if (!pointers.has(e.pointerId)) return;
    pointers.set(e.pointerId, [e.clientX, e.clientY]);
    if (pointers.size === 2){
      const v = [...pointers.values()];
      const d = Math.hypot(v[0][0]-v[1][0], v[0][1]-v[1][1]);
      if (pinchD) { const r = viewport.getBoundingClientRect(); zoomAt((v[0][0]+v[1][0])/2 - r.left, (v[0][1]+v[1][1])/2 - r.top, d/pinchD); }
      pinchD = d;
    }
  });
  const endP = e => { pointers.delete(e.pointerId); if (pointers.size < 2) pinchD = 0; };
  viewport.addEventListener('pointerup', endP); viewport.addEventListener('pointercancel', endP);

  // légende / plein écran
  const header = document.getElementById('siteHeader');
  const btnLeg = document.getElementById('btnToggleLegend');
  btnLeg.onclick = () => {
    const leg = document.getElementById('legend');
    const hidden = leg.style.display === 'none';
    leg.style.display = hidden ? '' : 'none';
    btnLeg.textContent = hidden ? 'Masquer la légende' : 'Afficher la légende';
    btnLeg.setAttribute('aria-expanded', hidden ? 'true' : 'false');
    requestAnimationFrame(() => { drawLinks(); });
  };
  const btnFs = document.getElementById('btnFullscreen');
  const floatBar = document.getElementById('treeFloatBar');
  function setFs(on){
    document.body.classList.toggle('tree-fullscreen', on);
    header.style.display = on ? 'none' : '';
    if (floatBar) floatBar.hidden = !on;
    btnFs.setAttribute('aria-pressed', on ? 'true' : 'false');
    btnFs.textContent = on ? '⛶ Quitter plein écran' : '⛶ Plein écran';
    requestAnimationFrame(() => { drawLinks(); fit(); });
  }
  btnFs.onclick = () => setFs(!document.body.classList.contains('tree-fullscreen'));
  const exitFs = document.getElementById('btnExitTreeFloat');
  if (exitFs) exitFs.onclick = () => setFs(false);
  document.addEventListener('keydown', e => { if (e.key === 'Escape' && document.body.classList.contains('tree-fullscreen')) setFs(false); });

  // ----- recherche / filtres -----
  const searchInput = document.getElementById('searchInput');
  const fBranch = document.getElementById('filterBranch');
  const fCrit = document.getElementById('filterCrit');
  const fCount = document.getElementById('filterCount');
  let hits = [], hitIdx = -1;
  const norm = s => (s||'').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g,'');
  function applyFilters(centerFirst){
    const q = norm(searchInput.value.trim());
    const br = fBranch.value, cr = fCrit.value;
    hits = [];
    document.querySelectorAll('.node').forEach(n => {
      const txt = norm(n.textContent);
      let ok = true;
      if (q && !txt.includes(q)) ok = false;
      if (br && n.dataset.branch !== br) ok = false;
      if (cr === 'doc' && !PERSON_DOCS[n.id]) ok = false;
      if (cr === 'found' && !n.classList.contains('found')) ok = false;
      if (cr === 'mention' && !n.classList.contains('mention')) ok = false;
      if (cr === 'notable' && !n.classList.contains('fluo')) ok = false;
      n.classList.toggle('dimmed', !ok);
      n.classList.remove('search-hit');
      if (ok && (q || br || cr)) hits.push(n.id);
      if (ok && q) n.classList.add('search-hit');
    });
    if (q && hits.length){
      hits = hits.filter(id => norm(node(id).textContent).includes(q));
      hits.sort((a,b)=>{
        const na = norm(node(a).querySelector('.name').textContent).includes(q) ? 0 : 1;
        const nb = norm(node(b).querySelector('.name').textContent).includes(q) ? 0 : 1;
        return na - nb;
      });
    }
    hitIdx = -1;
    fCount.textContent = (q||br||cr) ? hits.length + ' résultat(s)' : '';
    if (centerFirst && hits.length) centerOn(hits[0]);
  }
  function centerOn(id){
    const n = node(id); if (!n) return;
    const c = rel(n);
    const vw = viewport.clientWidth, vh = viewport.clientHeight;
    const target = Math.max(scale, 0.9);
    scale = target;
    tx = vw/2 - c.cx*scale; ty = vh/2 - c.cy*scale;
    apply();
  }
  function nextHit(){
    if (!hits.length) applyFilters(false);
    if (!hits.length) return;
    hitIdx = (hitIdx + 1) % hits.length;
    centerOn(hits[hitIdx]);
    fCount.textContent = (hitIdx+1) + ' / ' + hits.length + ' résultat(s)';
  }
  searchInput.addEventListener('input', () => applyFilters(false));
  searchInput.addEventListener('keydown', e => { if (e.key === 'Enter'){ e.preventDefault(); nextHit(); } });
  fBranch.addEventListener('change', () => applyFilters(false));
  fCrit.addEventListener('change', () => applyFilters(false));
  document.getElementById('goMatch').onclick = nextHit;
  document.getElementById('filterReset').onclick = () => {
    searchInput.value = ''; fBranch.value = ''; fCrit.value = '';
    applyFilters(false);
  };

  // ----- fiche détail (clic sur une carte) -----
  const childOf = {};
  Object.keys(PAR).forEach(c => { childOf[PAR[c][1]] = c; childOf[PAR[c][2]] = c; });
  const coupleOf = {};
  inv.querySelectorAll('.grp.couple').forEach(g => {
    const ns = [...g.querySelectorAll('.node')];
    if (ns.length === 2){ coupleOf[ns[0].id] = ns[1].id; coupleOf[ns[1].id] = ns[0].id; }
  });
  const backdrop = document.getElementById('personModal');
  const box = document.getElementById('personModalBox');
  function openPerson(id){
    const n = node(id); if (!n) return;
    const name = n.querySelector('.name').textContent;
    const role = n.querySelector('.role').textContent;
    const details = n.querySelector('.details') ? n.querySelector('.details').textContent : '';
    const occ = n.querySelector('.occ') ? n.querySelector('.occ').textContent : '';
    const facts = [...n.querySelectorAll('.fact')].map(x => x.textContent);
    const fam = [];
    if (PAR[id]) fam.push(['Père', PAR[id][1]], ['Mère', PAR[id][2]]);
    if (coupleOf[id]) fam.push(['Conjoint·e', coupleOf[id]]);
    if (childOf[id]) fam.push(['Enfant de la lignée', childOf[id]]);
    let h = `<button class="modal-close" id="modalClose" aria-label="Fermer">✕</button>`;
    h += `<h2>${name}</h2><div class="m-role">${role}</div>`;
    if (details) h += `<div class="m-block">${details}</div>`;
    if (occ) h += `<div class="m-block"><b>${occ}</b></div>`;
    facts.forEach(f => { h += `<div class="m-block">${f}</div>`; });
    if (fam.length){
      h += `<div class="m-block"><h3>Famille dans l'arbre</h3>`;
      fam.forEach(([lab, fid]) => { h += `<div>${lab} : <span class="famlink" data-goto="${fid}">${node(fid).querySelector('.name').textContent}</span></div>`; });
      h += `</div>`;
    }
    const docs = PERSON_DOCS[id];
    if (docs){
      const arr = Array.isArray(docs) ? docs : [docs];
      h += `<div class="m-block"><h3>Sources / documents</h3>`;
      arr.forEach((u,i) => { h += `<div><a href="${u}" target="_blank" rel="noopener">Document ${arr.length>1 ? (i+1) : ''} — ${u.replace(/^https?:\/\//,'')}</a></div>`; });
      h += `</div>`;
    }
    box.innerHTML = h;
    backdrop.classList.add('open');
    document.getElementById('modalClose').onclick = closePerson;
    box.querySelectorAll('[data-goto]').forEach(el => { el.onclick = () => openPerson(el.dataset.goto); });
  }
  function closePerson(){ backdrop.classList.remove('open'); }
  backdrop.addEventListener('click', e => { if (e.target === backdrop) closePerson(); });
  document.addEventListener('keydown', e => { if (e.key === 'Escape') closePerson(); });
  inv.querySelectorAll('.node').forEach(n => {
    n.addEventListener('click', e => { if (!moved) openPerson(n.id); });
  });

  // ----- init -----
  drawLinks();
  fit();
  window.addEventListener('resize', () => { drawLinks(); });
})();
"""

out = []
out.append(head)
out.append("<style>" + extra_css + "</style>\n</head>\n<body>\n")
out.append(header_html)
out.append('<div class="tree-viewport" id="viewport">\n')
out.append('<div id="treeFloatBar" hidden>\n<button id="btnFitFloat" type="button" title="Ajuster tout l\'arbre à l\'écran">Ajuster à l\'écran</button>\n<button id="btnExitTreeFloat" type="button" title="Quitter le plein écran (Échap)">⛶ Quitter plein écran</button>\n</div>\n')
out.append('<div class="tree-stage" id="stage">\n<div class="inv" id="inv"><svg class="links" id="links" xmlns="http://www.w3.org/2000/svg"></svg>\n')
out.append("\n".join(rows_html))
out.append("\n</div>\n</div>\n</div>\n")
# notes de bas de page
out.append("""<section class="notes-card" style="max-width:980px;margin:26px auto;padding:18px 22px;background:#fff;border:1px solid var(--border);border-radius:12px;">
<h2 style="color:var(--accent);margin-top:0">Notes de lecture — arbre séparé Lesser × Fievet</h2>
<p><b>Construction.</b> Cet arbre est totalement séparé de l'arbre généalogique AHL : il ne modifie pas la branche paternelle AHL et ne contient aucun rattachement à elle. Il reprend le même modèle visuel (cartes par génération, surbrillance fluo pour les notables, badge document).</p>
<p><b>Sources.</b> L'essentiel provient de l'arbre Geneanet <i>jacquesmarly</i> (Jacques Lesser), lu fiche par fiche en décembre 2026 ; les fiches citent les registres d'état civil et paroissiaux (Archives départementales de la Meuse, du Bas-Rhin, de la Creuse, de la Somme…), les recensements et les registres matricules. Les cartes « Trouvée en ligne » reposent seulement sur la souche de l'arbre et restent à vérifier ligne par ligne.</p>
<p><b>Point ouvert principal.</b> Les parents de Michel Fievet (né le 02/06/1956 à Valenciennes, décédé le 13/01/2021 à Lille, acte n°156) ne sont pas encore documentés. Les candidats bruaysiens Charles Émile Fievet (1925-1995, acte Bruay n°47) et Alice Angele Nathalie Fievet (1924-2010, acte Bruay n°95) ne sont <b>pas</b> rattachés : aucun document ne les donne parents de Michel. Seuls les actes de naissance (Valenciennes, 1956) et de décès (Lille n°156) trancheront.</p>
<p><b>Faits marquants relevés dans la lignée.</b> Option pour la nationalité française de Nicolas Lesser en Alsace annexée (1872) ; brevet de maître maréchal-ferrant de Jean Rouffanche à Saumur (1925) puis mise en invalidité (1931) ; divorce de Jean Jacques Ettel à Strasbourg (1796) ; mort pour la France de Robert Maurice Lesser (21/07/1918, Villemontoire) et décès à Kourou d'Émile Charles Ettel (1915) — cités sur les cartes de leurs parents ; apprentissage de Michel Jacques Lesser à la Banque Varin-Bernier de Bar-le-Duc (1934), banque fondée en 1812 dont le château de Marbeaumont (1903-1905) est décrit comme le dernier château construit en France ; évacuation de Malancourt (Meuse) en 1914-1918, village des Étienne/Désoudin, premier lance-flammes du 26/02/1915.</p>
</section>
""")
out.append('<div class="modal-backdrop" id="personModal"><div class="modal-box" id="personModalBox"></div></div>\n')
out.append("<script>\nconst PERSON_DOCS = " + json.dumps(person_docs, ensure_ascii=False) + ";\n")
out.append("const PAR = " + json.dumps(PAR, ensure_ascii=False) + ";\n")
out.append(JS)
out.append("\n</script>\n</body>\n</html>\n")

html_text = "".join(out)
with open(OUT, "w", encoding="utf-8") as f:
    f.write(html_text)
print(f"OK {OUT}: {len(P)} personnes, {len(GROUPS)} groupes, {len(PAR)} liens PAR, {len(html_text)} caractères")
