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
    u = f"https://gw.geneanet.org/jacquesmarly?lang=fr&n={n}&p={p}"
    if oc is not None:
        u += f"&oc={oc}"
    u += "&type=tree"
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
    facts=["Née à Malancourt ; son frère Victor Blandin est témoin de la naissance de Narcisse (1863). Décédée avant le 27/10/1886 (mention portée au mariage de son fils) ; un index (Ancestry) la donne décédée le 27/06/1878 à Malancourt, fille de Jean François Blandin et Anne Marie Louise Arnould — concordance exacte de nom, dates et lieu, acte de 1839 à lire pour confirmer (§103). Source : arbre jacquesmarly."],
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
    facts=["Né à Cosswiller (Bas-Rhin), déclarant de la naissance de sa fille Louise le 15/04/1868 (témoins Jean Graff, maire Jacques Gasser, Chrétien Bleyer). Fils de Jean Georges Schaefer (dates inconnues) et Barbe Graf (v.1775 Neuvillers-sur-Fave) ; option pour la nationalité française le 30/08/1872 à Saint-Avold. Source : arbre jacquesmarly (fiche vérifiée §103)."],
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
    facts=["Née à Aubusson, fille de Jean Chambaraud (1824-1868) et Anne Bacaud (1824-1870) ; mère d'Adrien (1872, légitimé au mariage du 14/12/1872). Décédée rue Saint-Jean à Aubusson à 33 ans. Source : arbre jacquesmarly (fiche vérifiée §103)."],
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
    facts=["Préposé des douanes sur son acte de mariage (1832), puis tailleur d'habits à Malancourt ; fils de Nicolas Étienne (13/01/1780 Saint-Mihiel – 07/03/1815, « maison de répression » de Saint-Denis) et Anne Marie Bliard (1767 Malancourt) ; époux d'Anne Jouron (08/05/1832), père de Louis (1839) et de huit autres enfants, dont plusieurs morts en bas âge à Malancourt. Source : arbre jacquesmarly (fiche vérifiée §103)."],
    cls="found")
add("anne-jouron", 6, "etienne", "Anne Jouron",
    "Quadrisaïeule maternelle (maternelle de Louis)",
    "1803 – 1878 · Épouse de Denis Étienne",
    facts=["Selon la souche de l'arbre : fille de Jacques Jouron (1768-1814) et Élisabeth Désoudin (1768-) — les deux familles Étienne et Désoudin de Malancourt se croisent à nouveau une génération plus bas. Fiche détaillée à vérifier."],
    cls="found")
add("nicolas-desoudin", 6, "desoudin", "Nicolas Désoudin",
    "Quadrisaïeul maternel (paternel de Jean Hyacinthe)",
    "1803 – 1876 · Époux de Marie Louise Arnould",
    facts=["Barbier sur son acte de mariage (1830), puis moulier et tourneur sur bois à Malancourt — le métier de tourneur se transmet (son fils Jean Hyacinthe Ferdinand, puis Narcisse Camille Étienne par alliance). Fils de Jean Désoudin (1774-1863) et Anne Marie Antoinette Rose Jouron (v.1780-1850) ; époux de Marie Louise Arnould (1804 Paris – 1863). Source : arbre jacquesmarly (fiche vérifiée §103)."],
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
    facts=["Fille de Pierre Feuerstolz (v.1767-1818, Keskastel) et Barbe Langenfeld (v.1774-1824) ; veuve de Jean Pierre Priester en 1824, épouse Philippe Leser le 23/06/1824 (témoins : Jean Kesselring, George Langenfeld oncle maternel, Philippe Leser père de l'époux, George Kessler). Huit enfants, dont Nicolas (1829) et Pierre Alexandre (1844, né à l'hospice civil de Bar-le-Duc). Filière vérifiée fiche par fiche (§103). Source : arbre jacquesmarly."],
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
    facts=["Né à Naives-en-Blois (Meuse), fils de Claude Jean Hutin (1766-1823) et Jeanne Barbe Bouchon (1767-1832) ; teinturier à Bar-le-Duc (recensements 1841, 1846, 1851, 1856) ; père de Madeleine Hutin (1835). Décédé à « l'Asile d'aliénés » de Fains (Meuse) le 26/04/1875, à 70 ans. Source : arbre jacquesmarly (fiche vérifiée §103)."],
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
add("marguerite-bardot", 8, "raulet", "Marguerite Bardot",
    "Hexaïeule maternelle (maternelle de Marie Catherine)",
    "24/10/1777 Rosnes · Épouse de Claude Radouant",
    facts=["Née à Rosnes (Meuse) ; épouse Claude Radouant le 21/07/1801 ; mère de Marie Catherine Radouant (1807). Son oncle maternel Jean Baptiste Bardot est témoin du mariage de sa fille en 1847. Source : arbre jacquesmarly (fiches de Claude Radouant et François Nicolas Raulet, vérifiées §103)."],
    pdoc=doc("radouant", "claude"))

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
    facts=["Fils de Léonard Stauffert et Marie Barbe Ziegler ; pêcheur (noté « pêcheur » sur les actes, « pécheur » sur son acte de décès) rue du Bain-aux-Plantes n°41 à Strasbourg, décédé d'apoplexie le 03/06/1827 ; père de Catherine Marguerite Salomé (1777). Source : arbre jacquesmarly (fiche vérifiée §103)."],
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

# ---------- §103 : générations approfondies (fiches vérifiées une à une) ----------
# Gen 5 : parents de Louise Demangin et de Marie Rouffanche
add("honore-demougin", 5, "malet", "Honoré Pascal Demougin",
    "Trisaïeul maternel (paternel de Louise)",
    "18/05/1842 Amiens · Époux de Sylvie Dupontroncé",
    facts=["Né à l'Hôtel-Dieu d'Amiens (Somme) le 18/05/1842 ; déclaré « son père » à la naissance de sa fille Louise Demangin (1873, Belloy-sur-Somme). L'orthographe fluctue : Demougin (père) / Demangin (fille). Source : arbre jacquesmarly (fiche de Louise Demangin, vérifiée §103)."],
    pdoc=doc("demangin", "louise"))
add("sylvie-dupont", 5, "malet", "Sylvie Victoire Aglaé Dupontroncé",
    "Trisaïeule maternelle (maternelle de Louise)",
    "11/10/1849 Belloy-sur-Somme · Épouse d'Honoré Pascal Demougin",
    facts=["Née à Belloy-sur-Somme (Somme) ; épouse Honoré Pascal Demougin, mère de Louise Demangin (1873) et Julienne Demangin (1878, d'après la souche). Source : arbre jacquesmarly (fiche de Louise Demangin, vérifiée §103)."],
    pdoc=doc("demangin", "louise"))
add("martial-rouffanche", 6, "rouffanche", "Martial Rouffanche",
    "Quadrisaïeul maternel (paternel de Marie)",
    "12/07/1812 Les Grattes (Oradour-sur-Glane) – 26/09/1870 Les Grattes",
    facts=["Cultivateur aux Grattes, Oradour-sur-Glane (Haute-Vienne) ; père de Marie Rouffanche (1854). Source : arbre jacquesmarly (fiche de Marie Rouffanche, vérifiée §103)."],
    pdoc=doc("rouffanche", "marie"))
add("marie-nougier", 6, "rouffanche", "Marie Nougier",
    "Quadrisaïeule maternelle (maternelle de Marie)",
    "01/02/1821 Javerdat · Épouse de Martial Rouffanche",
    facts=["Née à Javerdat (Haute-Vienne) ; épouse Martial Rouffanche, mère de Marie Rouffanche (1854). Source : arbre jacquesmarly (fiche de Marie Rouffanche, vérifiée §103)."],
    pdoc=doc("rouffanche", "marie"))

# Gen 6 : parents de Nicolas Désoudin, Denis Étienne, Louise Sophie Jouron
add("jean-desoudin", 7, "desoudin", "Jean Désoudin",
    "Pentisaïeul maternel (paternel de Nicolas)",
    "13/03/1774 Malancourt – 22/12/1863 Malancourt · Époux d'Anne Marie Jouron",
    facts=["Né et décédé à Malancourt (Meuse) ; père de Nicolas Désoudin (1803-1876). Source : arbre jacquesmarly (fiche de Nicolas Désoudin, vérifiée §103)."],
    pdoc=doc("desoudin", "nicolas"))
add("anne-marie-rose-jouron", 7, "desoudin", "Anne Marie Antoinette Rose Jouron",
    "Pentisaïeule maternelle (maternelle de Nicolas)",
    "vers 1780 Malancourt – 24/06/1850 Malancourt · Épouse de Jean Désoudin",
    facts=["Née vers 1780 à Malancourt ; son frère Antoine Jouron est « oncle maternel » de Nicolas Désoudin au mariage de celui-ci en 1830. Source : arbre jacquesmarly (fiche de Nicolas Désoudin, vérifiée §103)."],
    pdoc=doc("desoudin", "nicolas"))
add("nicolas-etienne", 7, "etienne", "Nicolas Étienne",
    "Pentisaïeul maternel (paternel de Denis)",
    "13/01/1780 Saint-Mihiel – 07/03/1815 Saint-Denis · Époux d'Anne Marie Bliard",
    facts=["Né à Saint-Mihiel (Meuse) ; décédé le 07/03/1815 à la « maison de répression » de Saint-Denis (Seine-Saint-Denis) — fait notable de la branche Étienne. Père de Denis Étienne (1803). Source : arbre jacquesmarly (fiche de Denis Étienne, vérifiée §103)."],
    pdoc=doc("etienne", "denis"),
    notable=True)
add("anne-marie-bliard", 7, "etienne", "Anne Marie Bliard",
    "Pentisaïeule maternelle (maternelle de Denis)",
    "13/05/1767 Malancourt · Épouse de Nicolas Étienne",
    facts=["Née à Malancourt (Meuse) ; épouse Nicolas Étienne, mère de Denis (1803). Source : arbre jacquesmarly (fiche de Denis Étienne, vérifiée §103)."],
    pdoc=doc("etienne", "denis"))
add("jean-baptiste-jouron", 6, "desoudin", "Jean Baptiste Jouron",
    "Quadrisaïeul maternel (paternel de Louise Sophie)",
    "vers 1807 Malancourt – vers 1858 Malancourt · Époux de Lucie Poulain",
    facts=["Né vers 1807 à Malancourt (Meuse) ; déclarant de la naissance de sa fille Louise Sophie (1841). Source : arbre jacquesmarly (fiche de Louise Sophie Jouron, vérifiée §103 ; sources familiales Jean Marie Péridon)."],
    pdoc=doc("jouron", "louise+sophie"))
add("lucie-poulain", 6, "desoudin", "Lucie Poulain",
    "Quadrisaïeule maternelle (maternelle de Louise Sophie)",
    "peut-être 1800 Malancourt – 15/11/1858 Malancourt · Épouse de Jean Baptiste Jouron",
    facts=["Morte à Malancourt en 1858, l'année de la mort de son mari ; son père Louis Auguste Poulain et son frère François Poulain figurent aux actes de sa fille. Source : arbre jacquesmarly (fiche de Louise Sophie Jouron, vérifiée §103)."],
    pdoc=doc("jouron", "louise+sophie"))

add("jean-francois-blandin", 6, "etienne", "Jean François Blandin",
    "Quadrisaïeul maternel (paternel de Thérèse Léontine)",
    "Époux d'Anne Marie Louise Arnould · Dates inconnues",
    facts=["Père de Thérèse Léontine Antoinette Blandin (28/10/1839 Malancourt – 27/06/1878 Malancourt), épouse de Louis Étienne. Filiation donnée par un index concordant (Ancestry) sur la personne exacte — nom complet, dates et lieu identiques à la carte — à confirmer par l'acte de naissance de Malancourt (1839) (§103)."],
    pdoc=doc("blandin", "therese+leontine+antoinette"), cls="found")
add("anne-marie-louise-arnould", 6, "etienne", "Anne Marie Louise Arnould",
    "Quadrisaïeule maternelle (maternelle de Thérèse Léontine)",
    "Épouse de Jean François Blandin · Dates inconnues",
    facts=["Mère de Thérèse Léontine Antoinette Blandin (1839-1878), épouse de Louis Étienne. Filiation donnée par un index concordant (Ancestry) sur la personne exacte — à confirmer par l'acte de naissance de Malancourt (1839) (§103). Les Arnould de Malancourt sont la famille de Marie Louise Arnould (1804), épouse de Nicolas Désoudin : parenté éventuelle entre les deux souches non établie."],
    pdoc=doc("blandin", "therese+leontine+antoinette"), cls="found")

# Gen 7 : parents de Jules Gandy, Marie Chambaraud, François Gendraud, Jean-Claude Malet, Marie-Madeleine Bossus, Élisabeth Leibrock, Georges Schaefer
add("francois-leger-gandy", 7, "gandy", "François Léger Gandy",
    "Pentisaïeul maternel (paternel de Jules Gervais)",
    "10/03/1823 Aubusson · Époux de Marie Bourbon",
    facts=["Tapissier d'Aubusson (Creuse) ; père de Jules Gervais Gandy (1845) et de Léger Gandy (1842). Source : arbre jacquesmarly (fiche de Jules Gervais Gandy, vérifiée §103)."],
    pdoc=doc("gandy", "jules+gervais"))
add("marie-bourbon", 7, "gandy", "Marie Bourbon",
    "Pentisaïeule maternelle (maternelle de Jules Gervais)",
    "28/12/1820 Aubusson · Épouse de François Léger Gandy",
    facts=["Née à Aubusson (Creuse) ; épouse François Léger Gandy, mère de Jules Gervais (1845). Source : arbre jacquesmarly (fiche de Jules Gervais Gandy, vérifiée §103)."],
    pdoc=doc("gandy", "jules+gervais"))
add("jean-chambaraud", 7, "gandy", "Jean Chambaraud",
    "Pentisaïeul maternel (paternel de Marie)",
    "08/01/1824 Aubusson – 21/12/1868 Aubusson · Époux d'Anne Bacaud",
    facts=["Né rue des Méris à Aubusson (Creuse) ; père de Marie Chambaraud (1846) et François Chambaraud (1849). Source : arbre jacquesmarly (fiche de Marie Chambaraud, vérifiée §103)."],
    pdoc=doc("chambaraud", "marie"))
add("anne-bacaud", 7, "gandy", "Anne Bacaud",
    "Pentisaïeule maternelle (maternelle de Marie)",
    "13/04/1824 Aubusson – 11/02/1870 Aubusson · Épouse de Jean Chambaraud",
    facts=["Née rue de la Côte du Mont à Aubusson ; épouse Jean Chambaraud, mère de Marie (1846). Source : arbre jacquesmarly (fiche de Marie Chambaraud, vérifiée §103)."],
    pdoc=doc("chambaraud", "marie"))
add("pierre-gendreau", 7, "jeandrot", "Pierre Gendreau",
    "Pentisaïeul maternel (paternel de François Gendraud)",
    "28/11/1813 Saint-Julien-Puy-Lavèze · Époux de Marie Prunevielle",
    facts=["Né à Saint-Julien-Puy-Lavèze (Puy-de-Dôme) ; père de François Gendraud (1846). Le patronyme fluctue selon les actes : Gendreau / Gendraud / Geandreau — et Jeandrot chez plusieurs enfants. Source : arbre jacquesmarly (fiche de François Gendraud, vérifiée §103)."],
    pdoc=doc("gendraud", "francois"))
add("marie-prunevielle", 7, "jeandrot", "Marie Prunevielle",
    "Pentisaïeule maternelle (maternelle de François)",
    "21/06/1809 Bosjean (Saint-Sulpice) – 03/11/1891 Saint-Julien-Puy-Lavèze · Épouse de Pierre Gendreau",
    facts=["Née à Bosjean (Saint-Sulpice, Puy-de-Dôme) ; épouse Pierre Gendreau, mère de François (1846). Source : arbre jacquesmarly (fiche de François Gendraud, vérifiée §103)."],
    pdoc=doc("gendraud", "francois"))
add("jean-francois-malet", 7, "malet", "Jean François Malet",
    "Pentisaïeul maternel (paternel de Jean-Claude)",
    "vers 1737 Lachaussée-de-Picquigny – 17/08/1793 La Chaussée-Tirancourt · Époux de Marie Anne Vieille",
    facts=["Né vers 1737 à Lachaussée-de-Picquigny (Somme) ; père de Jean-Claude Malet (1787) et Claude Théodore Malet (1786). Source : arbre jacquesmarly (fiche de Jean-Claude Malet, vérifiée §103)."],
    pdoc=doc("malet", "jean+claude"))
add("marie-anne-vieille", 7, "malet", "Marie Anne Louise Vieille",
    "Pentisaïeule maternelle (maternelle de Jean-Claude)",
    "27/03/1754 Molliens-Vidame – 18/11/1832 Lachaussée · Épouse de Jean François Malet",
    facts=["Née à Molliens-Vidame (Somme) ; épouse Jean François Malet, mère de Jean-Claude (1787). Source : arbre jacquesmarly (fiche de Jean-Claude Malet, vérifiée §103)."],
    pdoc=doc("malet", "jean+claude"))
add("jean-claude-bossus", 7, "malet", "Jean-Claude Servais Bossus",
    "Pentisaïeul maternel (paternel de Marie-Madeleine)",
    "peut-être 1734 Houffalize (Belgique) – 28/03/1784 Lachaussée · Époux de Marie-Louise Boullenger",
    facts=["Originaire — sous réserve (« peut-être » dans l'arbre) — de Houffalize (Luxembourg belge), migré dans la Somme picarde ; père de Marie-Madeleine Bossus (1784), né quelques mois avant sa mort. Source : arbre jacquesmarly (fiche de Marie-Madeleine Bossus, vérifiée §103)."],
    pdoc=doc("bossus", "marie+magdeleine"))
add("marie-louise-boullenger", 7, "malet", "Marie-Louise Boullenger",
    "Pentisaïeule maternelle (maternelle de Marie-Madeleine)",
    "vers 1746 – 10/07/1789 La Chaussée-Tirancourt · Épouse de Jean-Claude Servais Bossus",
    facts=["Son frère Martin Boullenger (v.1739) est « oncle de la mariée » au mariage de sa fille en 1807. Source : arbre jacquesmarly (fiche de Marie-Madeleine Bossus, vérifiée §103)."],
    pdoc=doc("bossus", "marie+magdeleine"))
add("mathias-leibrock", 7, "schaeffer", "Mathias Leibrock",
    "Pentisaïeul maternel (paternel d'Élisabeth)",
    "30/07/1790 Romanswiller – 24/07/1867 Romanswiller · Époux d'Élisabeth Messner",
    facts=["Né et décédé à Romanswiller (Bas-Rhin) ; père d'Élisabeth Leibrock (1837). Source : arbre jacquesmarly (fiche d'Élisabeth Leibrock, vérifiée §103)."],
    pdoc=doc("leibrock", "elisabeth"))
add("elisabeth-messner", 7, "schaeffer", "Élisabeth Messner",
    "Pentisaïeule maternelle (maternelle d'Élisabeth)",
    "29/01/1804 Romanswiller · Épouse de Mathias Leibrock",
    facts=["Née à Romanswiller (Bas-Rhin) ; épouse Mathias Leibrock, mère d'Élisabeth (1837). Source : arbre jacquesmarly (fiche d'Élisabeth Leibrock, vérifiée §103)."],
    pdoc=doc("leibrock", "elisabeth"))
add("jean-georges-schaefer-pere", 7, "schaeffer", "Jean Georges Schaefer",
    "Pentisaïeul maternel (paternel de Jean Georges)",
    "Époux de Barbe Graf · Dates inconnues",
    facts=["Père de Jean Georges Schaefer (17/06/1802 Wasselonne – 01/11/1841 Cosswiller) ; l'arbre jacquesmarly ne donne ni dates ni lieu pour lui. À ne pas confondre avec François Antoine Schaeffer (1767-1834) de l'arbre Ahl (Val de Villé) : souches distinctes, aucune identité établie (§103)."],
    pdoc=doc("schaefer", "jean+georges"), cls="mention")
add("barbe-graf", 7, "schaeffer", "Barbe Graf",
    "Pentisaïeule maternelle (maternelle de Jean Georges)",
    "vers 1775 Neuvillers-sur-Fave · Épouse de Jean Georges Schaefer",
    facts=["Née vers 1775 à Neuvillers-sur-Fave (Vosges), résidente à Cosswiller en 1841 ; mère de Jean Georges Schaefer (1802). Source : arbre jacquesmarly (fiche de Barbe Graf, vérifiée §103)."],
    pdoc=doc("graf", "barbe"))

# Gen 8 : parents de Catherine Koellé, Claude Martin Hutin, Marie Joséphine Guion, Marie Sophie Garaudel, François Guéry, François Nicolas Raulet, Anne Marie Feuerstolz
add("george-koelle", 8, "ettel", "George Koellé",
    "Hexaïeul paternel (paternel de Catherine)",
    "14/09/1773 Neuwiller-lès-Saverne – 22/01/1826 Weiterswiller · Époux d'Anne Marguerite Flach",
    facts=["Né à Neuwiller-lès-Saverne (Bas-Rhin), décédé maison n°34 à Weiterswiller ; père de Catherine Koellé (1807). Un autre Georges Koellé (v.1797), frère de Catherine, est témoin de son mariage. Source : arbre jacquesmarly (fiche de Catherine Koellé, vérifiée §103)."],
    pdoc=doc("koelle", "catherine"))
add("anne-marguerite-flach", 8, "ettel", "Anne Marguerite Flach",
    "Hexaïeule paternelle (maternelle de Catherine)",
    "18/04/1776 Weiterswiller – 07/11/1826 Weiterswiller · Épouse de George Koellé",
    facts=["Née et décédée à Weiterswiller (Bas-Rhin, maison n°68 au décès) ; épouse George Koellé, mère de Catherine (1807). Source : arbre jacquesmarly (fiche de Catherine Koellé, vérifiée §103)."],
    pdoc=doc("koelle", "catherine"))
add("claude-jean-hutin", 8, "hutin", "Claude Jean Hutin",
    "Hexaïeul paternel (paternel de Claude Martin)",
    "01/10/1766 Naives-en-Blois – 26/09/1823 Bar-le-Duc · Époux de Jeanne Barbe Bouchon",
    facts=["Déclarant de la naissance de son fils Claude Martin (1805) ; décédé rue Côte-de-l'Horloge à Bar-le-Duc. Source : arbre jacquesmarly (fiche de Claude Martin Hutin, vérifiée §103)."],
    pdoc=doc("hutin", "claude+martin"))
add("jeanne-barbe-bouchon", 8, "hutin", "Jeanne Barbe Bouchon",
    "Hexaïeule paternelle (maternelle de Claude Martin)",
    "02/08/1767 Naives-en-Blois – 17/06/1832 Bar-le-Duc · Épouse de Claude Jean Hutin",
    facts=["Épouse de Claude Jean Hutin, mère de Claude Martin (1805) et Christophe Hutin (v.1798). Source : arbre jacquesmarly (fiche de Claude Martin Hutin, vérifiée §103)."],
    pdoc=doc("hutin", "claude+martin"))
add("jean-pierre-guion", 8, "hutin", "Jean Pierre Guion",
    "Hexaïeul paternel (paternel de Marie Joséphine)",
    "20/11/1780 Racrange (Moselle) – 19/06/1838 Bar-le-Duc · Époux de Jeanne Thérèse Mini",
    facts=["Né à Racrange (Moselle), décédé à l'hospice civil de Bar-le-Duc ; déclarant de la naissance de sa fille Marie Joséphine (1811). Source : arbre jacquesmarly (fiche de Marie Joséphine Guion, vérifiée §103)."],
    pdoc=doc("guion", "marie+josephine"))
add("jeanne-therese-mini", 8, "hutin", "Jeanne Thérèse Mini",
    "Hexaïeule paternelle (maternelle de Marie Joséphine)",
    "10/07/1773 Neufchâteau – 08/04/1849 Bar-le-Duc · Épouse de Jean Pierre Guion",
    facts=["Née à Neufchâteau (Vosges), décédée à l'hospice civil de Bar-le-Duc ; son père Louis Mini (v.1750, écrit aussi Miny) est témoin à la naissance de sa fille en 1811. Source : arbre jacquesmarly (fiche de Marie Joséphine Guion, vérifiée §103)."],
    pdoc=doc("guion", "marie+josephine"))
add("claude-garaudel", 8, "petit", "Claude Garaudel",
    "Hexaïeul paternel (paternel de Marie Sophie)",
    "21/01/1761 Bar-le-Duc – 24/05/1832 Bar-le-Duc · Époux de Marie Catherine Maxe",
    facts=["Mariage le 12/02/1797 à Trémont (Meuse) avec Marie Catherine Maxe ; les deux époux meurent à Bar-le-Duc (elle le 24/05/1832, lui le 24/05/1832 d'après l'arbre — son gendre Joseph Petit est témoin du décès de Marie Catherine). Source : arbre jacquesmarly (fiche de Marie Catherine Maxe, vérifiée §103)."],
    pdoc=doc("maxe", "marie+catherine"))
add("marie-catherine-maxe", 8, "petit", "Marie Catherine Maxe",
    "Hexaïeule paternelle (maternelle de Marie Sophie)",
    "25/04/1772 Trémont – 24/05/1832 Bar-le-Duc · Épouse de Claude Garaudel",
    facts=["Née à Trémont (Meuse) ; recensée rue de Corotte n°11 à Bar-le-Duc en 1831. Joseph Petit, son gendre, est témoin de son décès en 1832. Source : arbre jacquesmarly (fiche de Marie Catherine Maxe, vérifiée §103)."],
    pdoc=doc("maxe", "marie+catherine"))
add("pierre-martin-guery", 8, "guery", "Pierre Martin Guéry",
    "Hexaïeul maternel (paternel de François)",
    "17/03/1781 Combles-en-Barrois – 05/05/1840 Bar-le-Duc · Époux de Marie Anne Michaux",
    facts=["Né à Combles-en-Barrois (Meuse) ; père de François Guéry (1812), émouleur de Rosnes comme ses fils. Source : arbre jacquesmarly (fiche de François Guéry, vérifiée §103)."],
    pdoc=doc("guery", "francois"))
add("marie-anne-michaux", 8, "guery", "Marie Anne Michaux",
    "Hexaïeule maternelle (maternelle de François)",
    "30/11/1777 Combles-en-Barrois · Épouse de Pierre Martin Guéry",
    facts=["Née à Combles-en-Barrois (Meuse) ; épouse Pierre Martin Guéry, mère de François (1812). Plusieurs Michaux sont cousins témoins au mariage de François en 1840. Source : arbre jacquesmarly (fiche de François Guéry, vérifiée §103)."],
    pdoc=doc("guery", "francois"))
add("jean-raulet", 8, "raulet", "Jean Raulet",
    "Hexaïeul maternel (paternel de François Nicolas)",
    "14/09/1764 Longchamps-sur-Aire – 20/05/1832 Longchamps-sur-Aire · Époux de Jeanne Dauxin",
    facts=["Déclarant de la naissance de son fils François Nicolas (1809) ; décédé à Longchamps-sur-Aire (Meuse). Source : arbre jacquesmarly (fiche de François Nicolas Raulet, vérifiée §103)."],
    pdoc=doc("raulet", "francois+nicolas"))
add("jeanne-dauxin", 8, "raulet", "Jeanne Dauxin",
    "Hexaïeule maternelle (maternelle de François Nicolas)",
    "04/03/1771 Longchamps-sur-Aire – 02/02/1832 Longchamps-sur-Aire · Épouse de Jean Raulet",
    facts=["Née et décédée à Longchamps-sur-Aire (Meuse), quelques mois avant son mari ; mère de François Nicolas (1809). Source : arbre jacquesmarly (fiche de François Nicolas Raulet, vérifiée §103)."],
    pdoc=doc("raulet", "francois+nicolas"))
add("pierre-feuerstolz", 8, "lesser", "Pierre Feuerstolz",
    "Hexaïeul paternel (paternel d'Anne Marie)",
    "vers 1767 Keskastel – 09/12/1818 Keskastel · Époux de Barbe Langenfeld",
    facts=["Né vers 1767 à Keskastel (Bas-Rhin) ; père d'Anne Marie Feuerstolz (1802), épouse de Philippe Leser. Source : arbre jacquesmarly (fiche d'Anne Marie Feuerstolz, vérifiée §103)."],
    pdoc=doc("feuerstolz", "anne+marie"))
add("barbe-langenfeld", 8, "lesser", "Barbe Langenfeld",
    "Hexaïeule paternelle (maternelle d'Anne Marie)",
    "vers 1774 Keskastel – 19/04/1824 Keskastel · Épouse de Pierre Feuerstolz",
    facts=["Née vers 1774 à Keskastel ; journalière sur son acte de décès (1824). Son oncle Nicolas Langenfeld est témoin du mariage de sa fille en 1824. Source : arbre jacquesmarly (fiche de Barbe Langenfeld, vérifiée §103)."],
    pdoc=doc("langenfeld", "barbe"))

# Gen 9 : parents de Nicolas Leser (1766), Catherine Gabilion, Marie Catherine Maxe, Barbe Langenfeld, Marie Anne Collin, Claude Radouant
add("n-leser", 9, "lesser", "N. Leser",
    "Heptaïeul paternel (paternel de Nicolas, nom seul)",
    "Époux d'Odile Leser · Dates inconnues",
    facts=["Le père de Nicolas Leser (1766-1818) n'est nommé que « N. Leser » dans l'arbre jacquesmarly ; sa mère est notée Odile/Odilia selon les actes. Carte « mention » en attendant un acte."],
    pdoc=doc("leser", "nicolas"), cls="mention")
add("odile-leser", 9, "lesser", "Odile Leser",
    "Heptaïeule paternelle (maternelle de Nicolas)",
    "23/09/1734 Bettring-Holving – 06/08/1788 Bettring-Holving · Mère de Nicolas Leser (1766)",
    facts=["Née à Bettring-Holving (Moselle) ; mère de Nicolas Leser (1766), né hors mariage de son union avec « N. Leser » ; elle épouse ensuite Marc Balken le 08/07/1778. Son prénom est noté « Odilia » sur l'acte de mariage de Nicolas (1796). Source : arbre jacquesmarly (fiches d'Odile Leser et Nicolas Leser, vérifiées §103)."],
    pdoc=doc("leser", "odile"))
add("augustin-gablion", 9, "lesser", "Augustin Gablion",
    "Heptaïeul paternel (paternel de Catherine)",
    "vers 1740 Landeau (Bavière) · Époux d'Anne Élisabeth Klein",
    facts=["Né vers 1740 à Landeau (Bavière) ; père de Catherine Gabilion (1770), née à Landeau. Le nom fluctue : Gablion / Gabilion / Cavillon (orthographe de 1824). Source : arbre jacquesmarly (fiche de Catherine Gabilion, vérifiée §103)."],
    pdoc=doc("gabilion", "catherine"))
add("anne-elisabeth-klein", 9, "lesser", "Anne Élisabeth Klein",
    "Heptaïeule paternelle (maternelle de Catherine)",
    "vers 1740 Keskastel · Épouse d'Augustin Gablion",
    facts=["Née vers 1740 à Keskastel (Bas-Rhin) ; épouse Augustin Gablion, mère de Catherine (1770). Klein de Keskastel, souche distincte des Klein des arbres Ahl : aucune identité établie (§103). Source : arbre jacquesmarly (fiche de Catherine Gabilion, vérifiée §103)."],
    pdoc=doc("gabilion", "catherine"))
add("jean-maxe", 9, "petit", "Jean Maxe",
    "Heptaïeul paternel (paternel de Marie Catherine)",
    "30/11/1740 Trémont – avant 1797 · Époux de Marianne Busselot",
    facts=["Né à Trémont (Meuse) ; père de Marie Catherine Maxe (1772). Source : arbre jacquesmarly (fiche de Marie Catherine Maxe, vérifiée §103)."],
    pdoc=doc("maxe", "marie+catherine"))
add("marianne-busselot", 9, "petit", "Marianne Busselot",
    "Heptaïeule paternelle (maternelle de Marie Catherine)",
    "10/04/1741 Trémont · Épouse de Jean Maxe",
    facts=["Née à Trémont (Meuse) ; épouse Jean Maxe, mère de Marie Catherine (1772). Source : arbre jacquesmarly (fiche de Marie Catherine Maxe, vérifiée §103)."],
    pdoc=doc("maxe", "marie+catherine"))
add("christophe-langenfeld", 9, "lesser", "Christophe Langenfeld",
    "Heptaïeul paternel (paternel de Barbe)",
    "03/12/1722 Keskastel · Époux de Barbe Schmelzer",
    facts=["Né à Keskastel (Bas-Rhin) ; père de Barbe Langenfeld (v.1774). Source : arbre jacquesmarly (fiche de Barbe Langenfeld, vérifiée §103)."],
    pdoc=doc("langenfeld", "barbe"))
add("barbe-schmelzer", 9, "lesser", "Barbe Schmelzer",
    "Heptaïeule paternelle (maternelle de Barbe)",
    "15/03/1733 Keskastel – 01/12/1809 Keskastel · Épouse de Christophe Langenfeld",
    facts=["Née et décédée à Keskastel (Bas-Rhin) ; épouse Christophe Langenfeld, mère de Barbe (v.1774). Source : arbre jacquesmarly (fiche de Barbe Langenfeld, vérifiée §103)."],
    pdoc=doc("langenfeld", "barbe"))
add("jean-baptiste-collin", 9, "collin", "Jean Baptiste Collin",
    "Heptaïeul maternel (paternel de Marie Anne)",
    "10/03/1769 Bar-le-Duc · Époux de Marie Anne Seroux",
    facts=["Tisserand de Bar-le-Duc ; père de Marie Anne Collin (1796), déclarant de son décès à l'hospice civil en 1837. Son frère André Collin (1765) est « oncle à l'épouse » au mariage de Marie Anne Collin-Coutier en 1818. Source : arbre jacquesmarly (fiches de Marie Anne Collin et André Collin, vérifiées §103)."],
    pdoc=doc("collin", "jean+baptiste"))
add("marie-anne-seroux", 9, "collin", "Marie Anne Seroux",
    "Heptaïeule maternelle (maternelle de Marie Anne)",
    "09/12/1763 Trémont · Épouse de Jean Baptiste Collin",
    facts=["Née à Trémont (Meuse) — même village que les Maxe, parents de Marie Catherine ; épouse Jean Baptiste Collin, mère de Marie Anne (1796). Source : arbre jacquesmarly (fiche de Marie Anne Collin, vérifiée §103)."],
    pdoc=doc("collin", "marie+anne"))
add("pierre-radouant", 9, "raulet", "Pierre Radouant",
    "Heptaïeul maternel (paternel de Claude)",
    "13/02/1745 Rosnes – 05/09/1807 Rosnes · Époux de Marguerite Francher",
    facts=["Né et décédé à Rosnes (Meuse), Grand-rue ; père de Claude Radouant (1770). Source : arbre jacquesmarly (fiche de Claude Radouant, vérifiée §103)."],
    pdoc=doc("radouant", "claude"))
add("marguerite-francher", 9, "raulet", "Marguerite Francher",
    "Heptaïeule maternelle (maternelle de Claude)",
    "11/04/1741 Rosnes – 21/07/1790 Rosnes · Épouse de Pierre Radouant",
    facts=["Née et décédée à Rosnes (Meuse) ; épouse Pierre Radouant, mère de Claude (1770). Source : arbre jacquesmarly (fiche de Claude Radouant, vérifiée §103)."],
    pdoc=doc("radouant", "claude"))

# Gen 10 : parents de Jean Baptiste Collin, Odile Leser, Nicolas Petit (1739), Anne Bouvier, Antoine Joggerts, Anne Lecomte, Jean Michel Nicolas Ettel, Anne Dorothée Fried, Jean Daniel Stauffert, Marie Salomé Menninger
add("andre-collin", 10, "collin", "André Collin",
    "Octaïeul maternel (paternel de Jean Baptiste)",
    "03/01/1734 Bar-le-Duc – avant 1793 · Époux de Marguerite Mercier",
    facts=["Tisserand de Bar-le-Duc (paroisse Notre-Dame) ; deux unions : Marie Blanpoil (1757, † avant 1764) puis Marguerite Mercier (25/09/1764), mère d'André (1765) et Jean Baptiste (1769). Témoin de la naissance de sa petite-nièce Marie Jeanne Collin en 1817. Source : arbre jacquesmarly (fiche d'André Collin, oc=1, vérifiée §103)."],
    pdoc=doc("collin", "andre") + "&oc=1")
add("marguerite-mercier", 10, "collin", "Marguerite Mercier",
    "Octaïeule maternelle (maternelle de Jean Baptiste)",
    "vers 1740 · Épouse d'André Collin",
    facts=["Épouse en secondes noces André Collin le 25/09/1764 à Bar-le-Duc ; mère d'André (1765) et Jean Baptiste (1769). Source : arbre jacquesmarly (fiche d'André Collin, vérifiée §103)."],
    pdoc=doc("collin", "andre") + "&oc=1")
add("leonard-leser", 10, "lesser", "Léonard Leser",
    "Octaïeul paternel (paternel d'Odile)",
    "† 12/01/1743 Bettring-Holving · Époux de Françoise Meyer",
    facts=["Décédé le 12/01/1743 à Bettring-Holving (Moselle) — la fiche de sa mère Catherine le donne aussi « né » ce jour-là : incohérence de source (ses enfants naissent de 1724 à 1738). Père d'Odile Leser (1734). Source : arbre jacquesmarly (fiche de Léonard Leser, vérifiée §103)."],
    pdoc=doc("leser", "leonard"))
add("francoise-meyer", 10, "lesser", "Françoise Meyer",
    "Octaïeule paternelle (maternelle d'Odile)",
    "† avant 1778 · Épouse de Léonard Leser",
    facts=["Épouse de Léonard Leser, mère de Jean (1724), Catherine (1726), Jean Pierre (1729), Jacques (1732), Odile (1734) et Jean Georges (1738, †1753). Meyer de Bettring (Moselle), souche distincte des Meyer d'Ottrott (arbre Ahl) : aucune identité établie (§103). Source : arbre jacquesmarly (fiche de Léonard Leser, vérifiée §103)."],
    pdoc=doc("leser", "leonard"))
add("claude-petit", 10, "petit", "Claude Petit",
    "Octaïeul paternel (paternel de Nicolas 1739)",
    "† avant 1770 · Époux de Françoise Étienne",
    facts=["Père de Nicolas Petit (07/07/1739, baptême Notre-Dame de Bar-le-Duc) ; « avant 1770 » est la borne donnée par l'arbre jacquesmarly. Source : arbre jacquesmarly (fiche de Nicolas Petit 1739, oc=1, vérifiée §103)."],
    pdoc=doc("petit", "nicolas") + "&oc=1", cls="found")
add("francoise-etienne", 10, "petit", "Françoise Étienne",
    "Octaïeule paternelle (maternelle de Nicolas 1739)",
    "Épouse de Claude Petit · Dates inconnues",
    facts=["Épouse de Claude Petit, mère de Nicolas Petit (1739) — Étienne de Bar-le-Duc, à distinguer des Étienne de Malancourt (branche de Denis) : aucune identité établie entre les deux souches. Source : arbre jacquesmarly (fiche de Nicolas Petit 1739, vérifiée §103)."],
    pdoc=doc("petit", "nicolas") + "&oc=1", cls="found")
add("claude-bouvier", 10, "petit", "Claude Bouvier",
    "Octaïeul paternel (paternel d'Anne Bouvier)",
    "† avant 1770 · Époux d'Anne Bajolos",
    facts=["Père d'Anne Bouvier, épouse de Nicolas Petit (1739). Source : arbre jacquesmarly (fiche d'Anne Bouvier, vérifiée §103)."],
    pdoc=doc("bouvier", "anne"), cls="found")
add("anne-bajolos", 10, "petit", "Anne Bajolos",
    "Octaïeule paternelle (maternelle d'Anne Bouvier)",
    "Épouse de Claude Bouvier · Dates inconnues",
    facts=["Épouse de Claude Bouvier, mère d'Anne Bouvier (épouse de Nicolas Petit en 1770). Source : arbre jacquesmarly (fiche d'Anne Bouvier, vérifiée §103)."],
    pdoc=doc("bouvier", "anne"), cls="found")
add("joseph-joggerts", 10, "petit", "Joseph Joggerts",
    "Octaïeul paternel (paternel d'Antoine)",
    "Époux d'Anne Marie Tangeneckert · Dates inconnues",
    facts=["Père d'Antoine Joggerts (tisserand, × Anne Lecomte en 1777 à Bar-le-Duc, résidence 1777 à Urlossen en Alsace). Dates non documentées dans les fiches lues. Source : arbre jacquesmarly (fiche d'Antoine Joggerts, vérifiée §103)."],
    pdoc=doc("joggerts", "antoine"), cls="found")
add("anne-marie-tangeneckert", 10, "petit", "Anne Marie Tangeneckert",
    "Octaïeule paternelle (maternelle d'Antoine)",
    "† avant 1777 · Épouse de Joseph Joggerts",
    facts=["Épouse de Joseph Joggerts, mère d'Antoine Joggerts. Source : arbre jacquesmarly (fiche d'Antoine Joggerts, vérifiée §103)."],
    pdoc=doc("joggerts", "antoine"), cls="found")
add("gerard-lecomte", 10, "petit", "Gérard Lecomte",
    "Octaïeul paternel (paternel d'Anne)",
    "20/07/1724 Bar-le-Duc – 16/04/1804 Bar-le-Duc · Époux d'Anne Gruyer",
    facts=["« Père de l'épouse » et témoin au mariage de sa fille Anne avec Antoine Joggerts en 1777. Source : arbre jacquesmarly (fiche d'Anne Lecomte, vérifiée §103)."],
    pdoc=doc("lecomte", "anne"))
add("anne-gruyer", 10, "petit", "Anne Gruyer",
    "Octaïeule paternelle (maternelle d'Anne)",
    "14/02/1726 Longeville-en-Barrois – 31/07/1799 Bar-le-Duc · Épouse de Gérard Lecomte",
    facts=["Née à Longeville-en-Barrois (Meuse) ; épouse Gérard Lecomte, mère d'Anne (× Joggerts, 1777). Source : arbre jacquesmarly (fiche d'Anne Lecomte, vérifiée §103)."],
    pdoc=doc("lecomte", "anne"))
add("johannes-ettel", 10, "ettel", "Johannes Ettel",
    "Octaïeul paternel (paternel de Jean Michel Nicolas)",
    "Époux d'Anna Elisabetha Keysser · Dates inconnues",
    facts=["Père de Jean Michel Nicolas Ettel (1737, Dörrenbach). Fiche importée de l'arbre Heredis de christian57 (2021) ; aucune date ni lieu pour lui dans l'arbre jacquesmarly. Source : arbre jacquesmarly (fiche de Johannes Ettel, vérifiée §103)."],
    pdoc=doc("ettel", "johannes"), cls="found")
add("anna-elisabeth-keysser", 10, "ettel", "Anna Elisabetha Keysser",
    "Octaïeule paternelle (maternelle de Jean Michel Nicolas)",
    "Épouse de Johannes Ettel · Dates inconnues",
    facts=["Épouse de Johannes Ettel, mère de Jean Michel Nicolas Ettel (1737). Orthographiée Keysser/Keyßer selon les sources. Source : arbre jacquesmarly (fiche de Johannes Ettel, vérifiée §103)."],
    pdoc=doc("ettel", "johannes"), cls="found")
add("jean-martin-fried", 10, "ettel", "Jean Martin Fried",
    "Octaïeul paternel (paternel d'Anne Dorothée)",
    "Époux d'Anne Catherine Silberg · Dates inconnues",
    facts=["Père d'Anne Dorothée Fried (v.1737, épouse de Jean Michel Nicolas Ettel à Dörrenbach). Fried ≠ Freund : les Freund de l'arbre Ahl (Pierre Ahl × Freund) sont une autre famille. Source : arbre jacquesmarly (fiche de Jean Martin Fried, vérifiée §103)."],
    pdoc=doc("fried", "jean+martin"), cls="found")
add("anne-catherine-silberg", 10, "ettel", "Anne Catherine Silberg",
    "Octaïeule paternelle (maternelle d'Anne Dorothée)",
    "Épouse de Jean Martin Fried · Dates inconnues",
    facts=["Épouse de Jean Martin Fried, mère d'Anne Dorothée (v.1737). Source : arbre jacquesmarly (fiche de Jean Martin Fried, vérifiée §103)."],
    pdoc=doc("fried", "jean+martin"), cls="found")
add("leonard-stauffert", 10, "ettel", "Léonard Stauffert",
    "Octaïeul paternel (paternel de Jean Daniel)",
    "Époux de Marie Barbe Ziegler · Dates inconnues",
    facts=["Père de Jean Daniel Stauffert (1750-1827, pêcheur à Strasbourg). Dates non documentées dans les fiches lues. Source : arbre jacquesmarly (fiche de Jean Daniel Stauffert, vérifiée §103)."],
    pdoc=doc("stauffert", "jean+daniel"), cls="found")
add("marie-barbe-ziegler", 10, "ettel", "Marie Barbe Ziegler",
    "Octaïeule paternelle (maternelle de Jean Daniel)",
    "Épouse de Léonard Stauffert · Dates inconnues",
    facts=["Épouse de Léonard Stauffert, mère de Jean Daniel (1750). Source : arbre jacquesmarly (fiche de Jean Daniel Stauffert, vérifiée §103)."],
    pdoc=doc("stauffert", "jean+daniel"), cls="found")
add("georg-heinrich-menninger", 10, "ettel", "Georg Heinrich Menninger",
    "Octaïeul paternel (paternel de Marie Salomé)",
    "08/12/1710 Strasbourg – 23/11/1782 Strasbourg · Époux de Maria Salomé Arnold",
    facts=["Baptisé et décédé à la paroisse protestante Saint-Pierre-le-Vieux (Strasbourg) ; pêcheur, comme son gendre Jean Daniel Stauffert. Mariage le 16/07/1738 avec Maria Salomé Arnold ; père de Marie Salomé Menninger (1749). Source : arbre jacquesmarly (fiche de Georg Heinrich Menninger, vérifiée §103)."],
    pdoc=doc("menninger", "georg+heinrich"))
add("maria-salome-arnold", 10, "ettel", "Maria Salomé Arnold",
    "Octaïeule paternelle (maternelle de Marie Salomé)",
    "01/03/1721 Strasbourg · Épouse de Georg Heinrich Menninger",
    facts=["Née à la paroisse Saint-Pierre-le-Vieux (Strasbourg) ; épouse Georg Heinrich Menninger en 1738, mère de Marie Salomé (1749). Arnold ≠ Arnould (les Arnould de Malancourt, branche Désoudin) : homonymie sans identité établie. Source : arbre jacquesmarly (fiche de Georg Heinrich Menninger, vérifiée §103)."],
    pdoc=doc("menninger", "georg+heinrich"))

# Gen 11 : parents d'André Collin, Léonard Leser, Georg Heinrich Menninger
add("pierre-collin", 11, "collin", "Pierre Collin",
    "Ennéaïeul maternel (paternel d'André)",
    "16/03/1693 Bar-le-Duc – 26/01/1757 Bar-le-Duc · Époux de Claudette Claudin",
    facts=["Baptisé à Bar-le-Duc (Notre-Dame) ; deux unions : Anne Hussenot (1713, †1729) puis Claudette Claudin (31/01/1730), mère d'André Collin (1734). Source : arbre jacquesmarly (fiche de Pierre Collin, vérifiée §103)."],
    pdoc=doc("collin", "pierre"))
add("claudette-claudin", 11, "collin", "Claudette Claudin",
    "Ennéaïeule maternelle (maternelle d'André)",
    "vers 1700 Bar-le-Duc · Épouse de Pierre Collin",
    facts=["Épouse en secondes noces Pierre Collin le 31/01/1730 à Bar-le-Duc ; mère d'André (1734). Source : arbre jacquesmarly (fiches de Pierre Collin et André Collin, vérifiées §103)."],
    pdoc=doc("collin", "pierre"))
add("maurice-leser", 11, "lesser", "Maurice Leser",
    "Ennéaïeul paternel (paternel de Léonard)",
    "1665 Bettring-Holving – 24/12/1716 Bettring-Holving · Époux de Catherine Bolla",
    facts=["Né et décédé à Bettring-Holving (Moselle) ; père de Jacques (v.1697), Anne Marie (1703) et Léonard Leser (†1743). Source : arbre jacquesmarly (fiche de Léonard Leser, vérifiée §103)."],
    pdoc=doc("leser", "leonard"))
add("catherine-bolla", 11, "lesser", "Catherine Bolla",
    "Ennéaïeule paternelle (maternelle de Léonard)",
    "1665 Betting-lès-Saint-Avold – 27/12/1742 Bettring-Holving · Épouse de Maurice Leser",
    facts=["Née à Betting-lès-Saint-Avold (Moselle) ; épouse Maurice Leser avant 1688 ; veuve en 1716, elle meurt en 1742 à Bettring-Holving. Source : arbre jacquesmarly (fiche de Catherine Bolla, vérifiée §103)."],
    pdoc=doc("bolla", "catherine"))
add("johann-georg-menninger", 11, "ettel", "Johann Georg Menninger",
    "Ennéaïeul paternel (paternel de Georg Heinrich)",
    "05/09/1656 Strasbourg – 30/09/1715 Strasbourg · Époux d'Anna Margaretha Gerber",
    facts=["Né et décédé à la paroisse protestante Saint-Pierre-le-Vieux (Strasbourg) ; père de Georg Heinrich Menninger (1710). Source : arbre jacquesmarly (fiche de Georg Heinrich Menninger, vérifiée §103)."],
    pdoc=doc("menninger", "georg+heinrich"))
add("anna-margaretha-gerber", 11, "ettel", "Anna Margaretha Gerber",
    "Ennéaïeule paternelle (maternelle de Georg Heinrich)",
    "vers 1681 – 08/09/1749 Strasbourg · Épouse de Johann Georg Menninger",
    facts=["Épouse de Johann Georg Menninger, mère de Georg Heinrich (1710). Gerber de Strasbourg, souche distincte des Gerber du Val de Villé (arbre Ahl) : aucune identité établie (§103). Source : arbre jacquesmarly (fiche de Georg Heinrich Menninger, vérifiée §103)."],
    pdoc=doc("menninger", "georg+heinrich"))

# Gen 12 : parents de Pierre Collin et Catherine Bolla
add("jean-collin", 12, "collin", "Jean Collin",
    "Décaïeul maternel (paternel de Pierre)",
    "vers 1660 Bar-le-Duc – 07/01/1743 Bar-le-Duc · Époux de Françoise de Paradis",
    facts=["Patriarche de la souche Collin de Bar-le-Duc (Meuse) — à distinguer des Collin du Val de Villé (Dieffenbach-au-Val/Neubois, arbre Ahl : Nicolas Collin v.1685 × Beyer) : contemporains mais souches distinctes, conjoints disjoints, aucune jonction établie (§103). Source : arbre jacquesmarly (fiche de Pierre Collin, vérifiée §103)."],
    pdoc=doc("collin", "pierre"))
add("francoise-de-paradis", 12, "collin", "Françoise de Paradis",
    "Décaïeule maternelle (maternelle de Pierre)",
    "vers 1660 – 21/07/1741 Bar-le-Duc · Épouse de Jean Collin",
    facts=["Épouse de Jean Collin (v.1660), mère de Pierre Collin (1693). Source : arbre jacquesmarly (fiche de Pierre Collin, vérifiée §103)."],
    pdoc=doc("collin", "pierre"))
add("jacques-bolla", 12, "lesser", "Jacques Bolla",
    "Décaïeul paternel (paternel de Catherine)",
    "Bettring-Holving · Époux de Demuth Honnert",
    facts=["Père de Catherine Bolla (1665-1742) ; l'arbre jacquesmarly place un acte du 05/04/1712 à Bettring-Holving et la souche le donne « †1712 » : date prudente, à confirmer par l'acte. Source : arbre jacquesmarly (fiche de Catherine Bolla, vérifiée §103)."],
    pdoc=doc("bolla", "catherine"), cls="found")
add("demuth-honnert", 12, "lesser", "Demuth Honnert",
    "Décaïeule paternelle (maternelle de Catherine)",
    "Épouse de Jacques Bolla · Dates inconnues",
    facts=["Épouse de Jacques Bolla, mère de Catherine Bolla (1665). Source : arbre jacquesmarly (fiche de Catherine Bolla, vérifiée §103)."],
    pdoc=doc("bolla", "catherine"), cls="found")

# ---------- §104 : génération supplémentaire vérifiée fiche par fiche ----------
add("michel-koelle", 9, "ettel", "Michel Koellé",
    "Heptaïeul paternel (paternel de George)",
    "vers 1730 · Époux de Salomé Karcher",
    facts=["Fiche minimale de la souche (dates « vers 1730 » seulement, sans lieu) : George est journalier sur l'acte de naissance de sa fille Catherine (1807), tonnelier sur son acte de décès (Weiterswiller, maison n°34). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §104)."],
    pdoc=doc("koelle","george"), cls="found")
add("salome-karcher", 9, "ettel", "Salomé Karcher",
    "Heptaïeule paternelle (maternelle de George)",
    "vers 1730 · Épouse de Michel Koellé",
    facts=["Fiche minimale de la souche (dates « vers 1730 » seulement, sans lieu) : George est journalier sur l'acte de naissance de sa fille Catherine (1807), tonnelier sur son acte de décès (Weiterswiller, maison n°34). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §104)."],
    pdoc=doc("koelle","george"), cls="found")
add("jean-philippe-flach", 9, "ettel", "Jean Philippe Flach",
    "Heptaïeul paternel (paternel de Anne Marguerite)",
    "vers 1730 – avant 1826 · Époux d'Anne Marie Haehnel",
    facts=["Fiche minimale de la souche (dates « vers 1730 » seulement) ; un Philippe Jacques Haehnel (v.1796) est témoin au décès d'Anne Marguerite en 1826. Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §104)."],
    pdoc=doc("flach","anne+marguerite"), cls="found")
add("anne-marie-haehnel", 9, "ettel", "Anne Marie Haehnel",
    "Heptaïeule paternelle (maternelle de Anne Marguerite)",
    "vers 1730 · Épouse de Jean Philippe Flach",
    facts=["Fiche minimale de la souche (dates « vers 1730 » seulement) ; un Philippe Jacques Haehnel (v.1796) est témoin au décès d'Anne Marguerite en 1826. Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §104)."],
    pdoc=doc("flach","anne+marguerite"), cls="found")
add("antoine-huttin", 9, "hutin", "Antoine Huttin",
    "Heptaïeul paternel (paternel de Claude Jean)",
    "25/04/1740 Broussey-en-Blois – 14/12/1791 Naives-en-Blois · Époux de Marguerite Grosdidier",
    facts=["Présent comme témoin au décès de son père François Huttin en 1791. Claude Jean (bonnetier en 1789, boucher sur son acte de décès) épouse Jeanne Barbe Bouchon le 21/04/1789 à Naives-en-Blois. Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §104)."],
    pdoc=doc("hutin","claude+jean"))
add("marguerite-grosdidier", 9, "hutin", "Marguerite Grosdidier",
    "Heptaïeule paternelle (maternelle de Claude Jean)",
    "20/07/1738 Naives – 07/10/1777 Naives-en-Blois · Épouse d'Antoine Huttin",
    facts=["Un Antoine Grosdidier, « cousin issu de germain » de Claude Jean, est témoin de son mariage en 1789. Claude Jean (bonnetier en 1789, boucher sur son acte de décès) épouse Jeanne Barbe Bouchon le 21/04/1789 à Naives-en-Blois. Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §104)."],
    pdoc=doc("hutin","claude+jean"))
add("claude-bouchon-1725", 9, "hutin", "Claude Bouchon",
    "Heptaïeul paternel (paternel de Jeanne Barbe)",
    "10/12/1725 Naives-en-Blois – 24/05/1799 Naives-en-Blois · Époux de Françoise Jannot",
    facts=["Claude Jean Hutin est « manoeuvre sur acte de décès de son beau-père » en 1799. Jeanne Barbe et Claude Jean Hutin sont confirmés le 30/04/1780 à Void, neuf ans avant leur mariage — fratrie d'église paroissiale documentée. Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §104)."],
    pdoc=doc("bouchon","jeanne+barbe"))
add("francoise-jannot", 9, "hutin", "Françoise Jannot",
    "Heptaïeule paternelle (maternelle de Jeanne Barbe)",
    "vers 1730 Naives-en-Blois – 07/06/1802 Naives-en-Blois · Épouse de Claude Bouchon",
    facts=["Jeanne Barbe et Claude Jean Hutin sont confirmés le 30/04/1780 à Void, neuf ans avant leur mariage — fratrie d'église paroissiale documentée. Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §104)."],
    pdoc=doc("bouchon","jeanne+barbe"))
add("jean-guyon", 9, "hutin", "Jean Guyon",
    "Heptaïeul paternel (paternel de Jean Pierre)",
    "vers 1739 – 02/03/1794 Racrange · Époux de Christine Veis",
    facts=["Orthographe Guyon (père) / Guion (fils) ; Jean Pierre, menuisier à Bar-le-Duc, épouse Jeanne Thérèse Mini le 24/11/1805 à Bar-sur-Ornain. Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §104)."],
    pdoc=doc("guion","jean+pierre"))
add("christine-veis", 9, "hutin", "Christine Veis",
    "Heptaïeule paternelle (maternelle de Jean Pierre)",
    "vers 1746 Bermering – 03/11/1788 Racrange · Épouse de Jean Guyon",
    facts=["Orthographe Guyon (père) / Guion (fils) ; Jean Pierre, menuisier à Bar-le-Duc, épouse Jeanne Thérèse Mini le 24/11/1805 à Bar-sur-Ornain. Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §104)."],
    pdoc=doc("guion","jean+pierre"))
add("louis-miny", 9, "hutin", "Louis Miny",
    "Heptaïeul paternel (paternel de Jeanne Thérèse)",
    "vers 1750 · Époux de Marie Jeanne Desjardin",
    facts=["Son nom s'écrit aussi Mini ; son fils Antoine Miny (v.1783) est « frère de l'épouse » au mariage de 1805. Jeanne Thérèse est baptisée le 11/07/1773 à Neufchâteau (paroisse Saint-Christophe), parrain son oncle Vincent Maggi ; son acte de mariage la dit née à Mouzon (Meuse) — divergence relevée par la souche, à trancher sur les actes. Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §104)."],
    pdoc=doc("mini","jeanne+therese"), cls="found")
add("marie-jeanne-desjardin", 9, "hutin", "Marie Jeanne Desjardin",
    "Heptaïeule paternelle (maternelle de Jeanne Thérèse)",
    "Épouse de Louis Miny · Dates inconnues",
    facts=["La marraine de Jeanne Thérèse en 1773 est sa grand-mère Jeanne Thérèse Maurice — côté maternel ou paternel non précisé par la souche. Jeanne Thérèse est baptisée le 11/07/1773 à Neufchâteau (paroisse Saint-Christophe), parrain son oncle Vincent Maggi ; son acte de mariage la dit née à Mouzon (Meuse) — divergence relevée par la souche, à trancher sur les actes. Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §104)."],
    pdoc=doc("mini","jeanne+therese"), cls="found")
add("hiacinte-garaudel", 9, "petit", "Hiacinte Garaudel",
    "Heptaïeul paternel (paternel de Claude)",
    "23/01/1733 Bar-le-Duc · Époux de Catherine Maginot",
    facts=["Un Hyacinthe Garaudel (v.1770), frère de Claude, est témoin de son mariage de 1797. Claude Garaudel, cordier à Bar-le-Duc, épouse en 1ères noces Marguerite Bardot le 11/08/1789 (homonyme distincte de Marguerite Bardot 1777 de Rosnes, épouse de Claude Radouant : âges incompatibles), puis Marie Catherine Maxe en 1797. Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §104)."],
    pdoc=doc("garaudel","claude"))
add("catherine-maginot", 9, "petit", "Catherine Maginot",
    "Heptaïeule paternelle (maternelle de Claude)",
    "27/09/1732 Bar-le-Duc · Épouse d'Hiacinte Garaudel",
    facts=["Son frère Claude Maginot est parrain de Claude Garaudel en 1761 et « oncle de l'époux » en 1789. Claude Garaudel, cordier à Bar-le-Duc, épouse en 1ères noces Marguerite Bardot le 11/08/1789 (homonyme distincte de Marguerite Bardot 1777 de Rosnes, épouse de Claude Radouant : âges incompatibles), puis Marie Catherine Maxe en 1797. Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §104)."],
    pdoc=doc("garaudel","claude"))
add("pierre-guery-1753", 9, "guery", "Pierre Guéry",
    "Heptaïeul maternel (paternel de Pierre Martin)",
    "06/06/1753 Combles-en-Barrois – 30/12/1809 Combles-en-Barrois · Époux de Catherine Hodot",
    facts=["« Père de l'époux » au mariage de Pierre Martin en 1806 ; veuf, il décède presque un an après sa femme. Pierre Martin Guéry, bûcheron puis voiturier, épouse Marie Anne Michaux le 07/01/1806 à Combles-en-Barrois ; la famille Guéry de Combles est celle des émouleurs (François, puis Jules à Rosnes). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §104)."],
    pdoc=doc("guery","pierre+martin"))
add("catherine-hodot", 9, "guery", "Catherine Hodot",
    "Heptaïeule maternelle (maternelle de Pierre Martin)",
    "25/11/1753 Combles-en-Barrois – 26/12/1813 Combles-en-Barrois · Épouse de Pierre Guéry",
    facts=["Son fils Pierre Martin déclare son décès en 1813, « fils de la défunte, 32 ans ». Pierre Martin Guéry, bûcheron puis voiturier, épouse Marie Anne Michaux le 07/01/1806 à Combles-en-Barrois ; la famille Guéry de Combles est celle des émouleurs (François, puis Jules à Rosnes). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §104)."],
    pdoc=doc("guery","pierre+martin"))
add("francois-michaux", 9, "guery", "François Michaux",
    "Heptaïeul maternel (paternel de Marie Anne)",
    "07/05/1737 Combles-en-Barrois – 10/08/1819 Combles-en-Barrois · Époux de Thérèse Derosne",
    facts=["Témoin au mariage de sa fille Marie Anne en 1806, avec ses fils Antoine (v.1775) et Nicolas Antoine (1771). Marie Anne, baptisée le 30/11/1777 à Combles-en-Barrois, épouse Pierre Martin Guéry en 1806 ; plusieurs Michaux sont cousins témoins au mariage de François Guéry en 1840. Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §104)."],
    pdoc=doc("michaux","marie+anne"))
add("therese-derosne", 9, "guery", "Thérèse Derosne",
    "Heptaïeule maternelle (maternelle de Marie Anne)",
    "18/04/1742 Combles-en-Barrois – 09/09/1818 Combles-en-Barrois · Épouse de François Michaux",
    facts=["Sa sœur Marie Derone/Derose est marraine de Marie Anne en 1777. Marie Anne, baptisée le 30/11/1777 à Combles-en-Barrois, épouse Pierre Martin Guéry en 1806 ; plusieurs Michaux sont cousins témoins au mariage de François Guéry en 1840. Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §104)."],
    pdoc=doc("michaux","marie+anne"))
add("francois-raulet-1734", 9, "raulet", "François Raulet",
    "Heptaïeul maternel (paternel de Jean)",
    "28/08/1734 Courouvre – avant 1798 · Époux de Marie Revigny",
    facts=["Ses frères Nicolas (v.1749) et Joseph (v.1748) sont « oncles » au mariage de Jean en 1798. Raulet de Longchamps-sur-Aire (manoeuvres), à distinguer des Raulet nobles de l'arbre AHL (ligne Glymes, gen. 26) : aucune identité établie. Jean Raulet épouse Jeanne Dauxin le 18/02/1798. Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §104)."],
    pdoc=doc("raulet","jean"))
add("marie-revigny", 9, "raulet", "Marie Revigny",
    "Heptaïeule maternelle (maternelle de Jean)",
    "24/01/1734 Longchamps-sur-Aire – 31/01/1808 Longchamps-sur-Aire · Épouse de François Raulet",
    facts=["Son fils Jean déclare son décès en 1808, « fils à la défunte ». Raulet de Longchamps-sur-Aire (manoeuvres), à distinguer des Raulet nobles de l'arbre AHL (ligne Glymes, gen. 26) : aucune identité établie. Jean Raulet épouse Jeanne Dauxin le 18/02/1798. Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §104)."],
    pdoc=doc("raulet","jean"))
add("nicolas-dauxin-1729", 9, "raulet", "Nicolas Dauxin",
    "Heptaïeul maternel (paternel de Jeanne)",
    "01/10/1729 Courouvre – 06/02/1800 Longchamps-sur-Aire · Époux de Lucie Janvier",
    facts=["Témoin au décès de son gendre... : il assiste au mariage de sa fille Jeanne en 1798 ; un Nicolas Dauxin (1755), frère de Jeanne, est aussi témoin. Jeanne Dauxin, baptisée le 04/03/1771 (son acte de mariage dit « 15 mars 1770 » — écart d'un an relevé par la souche), épouse Jean Raulet en 1798. Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §104)."],
    pdoc=doc("dauxin","jeanne"))
add("lucie-janvier", 9, "raulet", "Lucie Janvier",
    "Heptaïeule maternelle (maternelle de Jeanne)",
    "16/01/1728 Issoncourt – 23/03/1785 Longchamps-sur-Aire · Épouse de Nicolas Dauxin",
    facts=["Jeanne Dauxin, baptisée le 04/03/1771 (son acte de mariage dit « 15 mars 1770 » — écart d'un an relevé par la souche), épouse Jean Raulet en 1798. Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §104)."],
    pdoc=doc("dauxin","jeanne"))
add("jean-feuerstolz", 9, "lesser", "Jean Feuerstolz",
    "Heptaïeul paternel (paternel de Pierre)",
    "vers 1730 · Époux d'Élisabeth Schmitt",
    facts=["Fiche minimale de la souche (dates « vers 1730 » seulement) ; Pierre Feuerstolz, journalier à Keskastel, est père d'Anne Marie (1802). Schmitt de Keskastel, souche distincte des Schmitt (Schmidt) de Hirschland de l'arbre AHL : aucune identité établie. Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §104)."],
    pdoc=doc("feuerstolz","pierre"), cls="found")
add("elisabeth-schmitt", 9, "lesser", "Élisabeth Schmitt",
    "Heptaïeule paternelle (maternelle de Pierre)",
    "vers 1730 – avant 1818 · Épouse de Jean Feuerstolz",
    facts=["Fiche minimale de la souche (dates « vers 1730 » seulement) ; Pierre Feuerstolz, journalier à Keskastel, est père d'Anne Marie (1802). Schmitt de Keskastel, souche distincte des Schmitt (Schmidt) de Hirschland de l'arbre AHL : aucune identité établie. Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §104)."],
    pdoc=doc("feuerstolz","pierre"), cls="found")
add("christophe-bardot", 9, "raulet", "Christophe Bardot",
    "Heptaïeul maternel (paternel de Marguerite)",
    "02/01/1727 Rosnes – 21/11/1783 Rosnes · Époux d'Anne Richard",
    facts=["Décédé six ans avant la naissance de sa fille Marguerite — elle est orpheline de père, sa mère Anne Richard vit jusqu'en 1814. Marguerite Bardot (1777-), baptisée le 25/10/1777 à Rosnes (parrain Claude Bardot v.1750, marraine Marie Jeanne Foury), épouse Claude Radouant le 21/07/1801. À ne pas confondre avec l'homonyme Marguerite Bardot, 1ère épouse de Claude Garaudel en 1789. Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §104)."],
    pdoc=doc("bardot","marguerite"))
add("anne-richard", 9, "raulet", "Anne Richard",
    "Heptaïeule maternelle (maternelle de Marguerite)",
    "28/11/1733 Seigneulles – 14/05/1814 Rosnes · Épouse de Christophe Bardot",
    facts=["Veuve en 1783, elle est encore « résidente à Rosnes » sur l'acte de mariage de sa fille en 1801. Marguerite Bardot (1777-), baptisée le 25/10/1777 à Rosnes (parrain Claude Bardot v.1750, marraine Marie Jeanne Foury), épouse Claude Radouant le 21/07/1801. À ne pas confondre avec l'homonyme Marguerite Bardot, 1ère épouse de Claude Garaudel en 1789. Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §104)."],
    pdoc=doc("bardot","marguerite"))
add("francois-langenfeld", 10, "lesser", "François Langenfeld",
    "Octaïeul paternel (paternel de Christophe)",
    "Époux d'Odile Boppert · Dates inconnues (souche)",
    facts=["Le bandeau de la fiche de Christophe le donne fils de Jean Martin Langenfeld (v.1660-1743) × Marie Appoline Knell — non vérifié fiche par fiche, donc non intégré (§104). Christophe Langenfeld, menuisier à Keskastel (sur l'acte de décès de sa fille Barbe), épouse Barbe Schmelzer le 07/05/1754 à Keskastel. Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §104)."],
    pdoc=doc("langenfeld","christophe"), cls="found")
add("odile-boppert", 10, "lesser", "Odile Boppert",
    "Octaïeule paternelle (maternelle de Christophe)",
    "Épouse de François Langenfeld · Dates inconnues (souche)",
    facts=["Le bandeau de Christophe la donne fille de Charles Boppert (1665-1732) × Marguerite Baumann — non vérifié fiche par fiche, donc non intégré (§104). Christophe Langenfeld, menuisier à Keskastel (sur l'acte de décès de sa fille Barbe), épouse Barbe Schmelzer le 07/05/1754 à Keskastel. Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §104)."],
    pdoc=doc("langenfeld","christophe"), cls="found")
add("adam-schmelzer", 10, "lesser", "Adam Schmelzer",
    "Octaïeul paternel (paternel de Barbe)",
    "14/07/1699 Keskastel – 26/03/1754 Keskastel · Époux d'Ottilia Soulier",
    facts=["Décédé six semaines avant le mariage de sa fille Barbe (07/05/1754). Barbe Schmelzer épouse Christophe Langenfeld le 07/05/1754 à Keskastel, quelques semaines après la mort de ses deux parents. Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §104)."],
    pdoc=doc("schmelzer","barbe"))
add("ottilia-soulier", 10, "lesser", "Ottilia Soulier",
    "Octaïeule paternelle (maternelle de Barbe)",
    "11/06/1711 Keskastel – 01/04/1754 Keskastel · Épouse d'Adam Schmelzer",
    facts=["Décédée un mois avant le mariage de sa fille Barbe. Barbe Schmelzer épouse Christophe Langenfeld le 07/05/1754 à Keskastel, quelques semaines après la mort de ses deux parents. Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §104)."],
    pdoc=doc("schmelzer","barbe"))
add("jean-baptiste-maxe", 10, "petit", "Jean Baptiste Maxe",
    "Octaïeul paternel (paternel de Jean)",
    "vers 1720 – 22/09/1762 Trémont-sur-Saulx · Époux de Françoise Dalichamp",
    facts=["Jean Maxe, scieur de long à Trémont, épouse Marianne Busselot le 29/01/1765 ; son parrain en 1740 est Jean Busselot — déjà un lien Maxe × Busselot une génération avant son mariage. Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §104)."],
    pdoc=doc("maxe","jean"))
add("francoise-dalichamp", 10, "petit", "Françoise Dalichamp",
    "Octaïeule paternelle (maternelle de Jean)",
    "26/01/1710 Trémont – 15/04/1746 Trémont · Épouse de Jean Baptiste Maxe",
    facts=["Décédée alors que son fils Jean a six ans ; le bandeau de la fiche de Jean la donne fille de Simon Dalichamp × Françoise Seroux — non vérifié fiche par fiche, donc non intégré (§104). Jean Maxe, scieur de long à Trémont, épouse Marianne Busselot le 29/01/1765 ; son parrain en 1740 est Jean Busselot — déjà un lien Maxe × Busselot une génération avant son mariage. Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §104)."],
    pdoc=doc("maxe","jean"))
add("francois-busselot-pere", 10, "petit", "François Busselot",
    "Octaïeul paternel (paternel de Marianne)",
    "15/09/1713 Trémont – 09/05/1773 Trémont-sur-Saulx · Époux de Marie Anne Couchot",
    facts=["Marianne Busselot, baptisée le 10/04/1741 à Trémont (parrain Claude Busselot, frère de son père), épouse Jean Maxe en 1765. Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §104)."],
    pdoc=doc("busselot","marianne"))
add("marie-anne-couchot", 10, "petit", "Marie Anne Couchot",
    "Octaïeule paternelle (maternelle de Marianne)",
    "16/02/1711 Trémont – après 08/02/1774 Trémont-sur-Saulx · Épouse de François Busselot",
    facts=["Sa marraine (baptême de Marianne, 1741) est Marie Anne Leclerc (1669-), probable grand-mère maternelle — non tranché par la souche. Marianne Busselot, baptisée le 10/04/1741 à Trémont (parrain Claude Busselot, frère de son père), épouse Jean Maxe en 1765. Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §104)."],
    pdoc=doc("busselot","marianne"))
add("jean-radouant-1714", 10, "raulet", "Jean Radouant",
    "Octaïeul maternel (paternel de Pierre)",
    "07/1714 Rosnes – 13/08/1754 Rosnes · Époux de Marie Larcher",
    facts=["Décédé alors que son fils Pierre a neuf ans. Pierre Radouant, tissier à Rosnes, épouse Marguerite Francher le 03/02/1768, un mois après la mort de sa mère ; son parrain de baptême (1745) est Pierre Larcher, probable parent maternel. Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §104)."],
    pdoc=doc("radouant","pierre"))
add("marie-larcher-1713", 10, "raulet", "Marie Larcher",
    "Octaïeule maternelle (maternelle de Pierre)",
    "07/1713 Rosnes – 23/01/1768 Rosnes · Épouse de Jean Radouant",
    facts=["À ne pas confondre avec sa belle-fille homonyme Marie Larcher (1751-1812), 2nde épouse de Pierre Radouant en 1794. Pierre Radouant, tissier à Rosnes, épouse Marguerite Francher le 03/02/1768, un mois après la mort de sa mère ; son parrain de baptême (1745) est Pierre Larcher, probable parent maternel. Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §104)."],
    pdoc=doc("radouant","pierre"))
add("claude-prancher-1713", 10, "raulet", "Claude Francher (Prancher)",
    "Octaïeul maternel (paternel de Marguerite)",
    "18/02/1713 Rosnes – 08/04/1789 Rosnes · Époux de Marie Marson",
    facts=["Son gendre Pierre Radouant assiste à son décès en 1789, « son époux »... témoin. Le nom fluctue Francher/Prancher. Marguerite Francher/Prancher, baptisée le 11/04/1741 à Rosnes, épouse Pierre Radouant en 1768 ; mère de Claude Radouant (1770). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §104)."],
    pdoc=doc("prancher","marguerite"))
add("marie-marson", 10, "raulet", "Marie Marson",
    "Octaïeule maternelle (maternelle de Marguerite)",
    "01/01/1716 Rosnes – 15/03/1797 Rosnes · Épouse de Claude Francher",
    facts=["François Marson (1709), probable frère, est parrain de sa fille Marguerite en 1741. Marguerite Francher/Prancher, baptisée le 11/04/1741 à Rosnes, épouse Pierre Radouant en 1768 ; mère de Claude Radouant (1770). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §104)."],
    pdoc=doc("prancher","marguerite"))
add("nicolas-seroux", 10, "collin", "Nicolas Seroux",
    "Octaïeul maternel (paternel de Marie Anne)",
    "11/07/1712 Mognéville – 05/02/1770 Trémont · Époux d'Anne Chenu",
    facts=["Marie Anne Seroux, baptisée le 10/12/1763 à Trémont, épouse Jean Baptiste Collin le 10/03/1793 à Bar-sur-Ornain (témoins : André Collin, frère de l'époux) ; les Seroux de Trémont sont voisins des Maxe/Busselot, même paroisse. Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §104)."],
    pdoc=doc("seroux","marie+anne"))
add("anne-chenu", 10, "collin", "Anne Chenu",
    "Octaïeule maternelle (maternelle de Marie Anne)",
    "26/06/1721 Trémont – 15/03/1773 Trémont · Épouse de Nicolas Seroux",
    facts=["Son cousin Nicolas Chenut est parrain de sa fille Marie Anne en 1763. Marie Anne Seroux, baptisée le 10/12/1763 à Trémont, épouse Jean Baptiste Collin le 10/03/1793 à Bar-sur-Ornain (témoins : André Collin, frère de l'époux) ; les Seroux de Trémont sont voisins des Maxe/Busselot, même paroisse. Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §104)."],
    pdoc=doc("seroux","marie+anne"))
add("jean-petit-1672", 11, "petit", "Jean Petit",
    "Ennéaïeul paternel (paternel de Claude)",
    "vers 1672 Haironville · Époux de Catherine Remy",
    facts=["Le bandeau de la fiche de Claude le donne fils de Didier Petit × Catherine Quinarde — non vérifié fiche par fiche, donc non intégré (§104). Claude Petit (tisserand, † avant 1770), père de Nicolas Petit (1739) et Jean Étienne Petit (v.1731) ; Haironville, berceau de la souche Petit de Bar-le-Duc dans cet arbre. Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §104)."],
    pdoc=doc("petit","claude"), cls="found")
add("catherine-remy", 11, "petit", "Catherine Remy",
    "Ennéaïeule paternelle (maternelle de Claude)",
    "Épouse de Jean Petit · Dates inconnues (souche)",
    facts=["Le bandeau de la fiche de Claude la donne fille de Claude Remy × Anne Chambredieu — non vérifié fiche par fiche, donc non intégré (§104). Claude Petit (tisserand, † avant 1770), père de Nicolas Petit (1739) et Jean Étienne Petit (v.1731) ; Haironville, berceau de la souche Petit de Bar-le-Duc dans cet arbre. Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §104)."],
    pdoc=doc("petit","claude"), cls="found")

# ---------- §105 : parents vérifiés fiche par fiche (dont épouses des générations 5-10) ----------
add("jean-jacques-lecompte", 11, "petit", "Jean Jacques Lecompte",
    "Ennéaïeul paternel (paternel de Gérard)",
    "Époux d'Anne Martel · Dates inconnues (souche)",
    facts=["Le patronyme s'écrit aussi Lecompte/Leconte ou Deconte dans la souche ; le bandeau de la fiche de Gérard le donne fils de Gérard Leconte — non vérifié fiche par fiche, donc non intégré (§105). Gérard Lecomte (1724-1804 Bar-le-Duc) épouse Anne Gruyer le 07/01/1749 à Notre-Dame de Bar-le-Duc ; il est « père de l'épouse » au mariage de sa fille Anne avec Antoine Joggerts en 1777. Dates complétées d'après des publications Heredis (jmv37230) citées par la souche. Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §105)."],
    pdoc=doc("lecomte","gerard"))
add("anne-martel", 11, "petit", "Anne Martel",
    "Ennéaïeule paternelle (maternelle de Gérard)",
    "20/01/1679 Combles-en-Barrois · Épouse de Jean Jacques Lecompte",
    facts=["Mère de Gérard (né en 1724, à 45 ans — âge tardif mais compatible avec la souche) ; le bandeau la donne fille de Pierre Martel (1641-1725) — non vérifié fiche par fiche, donc non intégré (§105). Gérard Lecomte (1724-1804 Bar-le-Duc) épouse Anne Gruyer le 07/01/1749 à Notre-Dame de Bar-le-Duc ; il est « père de l'épouse » au mariage de sa fille Anne avec Antoine Joggerts en 1777. Dates complétées d'après des publications Heredis (jmv37230) citées par la souche. Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §105)."],
    pdoc=doc("lecomte","gerard"))
add("nicolas-gruyer", 11, "petit", "Nicolas Gruyer",
    "Ennéaïeul paternel (paternel de Anne)",
    "† avant 1749 · Époux de Marguerite Baudin",
    facts=["Dates inconnues dans la souche ; le bandeau de la fiche d'Anne le donne fils de Simon Gruyer × Anne Goujat — non vérifié fiche par fiche, donc non intégré (§105). Anne Gruyer, née le 14/02/1726 à Longeville-en-Barrois, épouse Gérard Lecomte le 07/01/1749 à Bar-le-Duc ; dates complétées d'après des publications Heredis (benoitrapenne, jmv37230). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §105)."],
    pdoc=doc("gruyer","anne"))
add("marguerite-baudin", 11, "petit", "Marguerite Baudin",
    "Ennéaïeule paternelle (maternelle de Anne)",
    "Épouse de Nicolas Gruyer · Dates inconnues (souche)",
    facts=["Le bandeau la donne fille de Jean Baudin (Jacob Baudin × Marie Blaquemin) — non vérifié fiche par fiche, donc non intégré (§105). Un Pierre Baudin est témoin au mariage d'Anne en 1749. Anne Gruyer, née le 14/02/1726 à Longeville-en-Barrois, épouse Gérard Lecomte le 07/01/1749 à Bar-le-Duc ; dates complétées d'après des publications Heredis (benoitrapenne, jmv37230). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §105)."],
    pdoc=doc("gruyer","anne"))
add("francois-claudin", 12, "collin", "François Claudin",
    "Décaïeul maternel (paternel de Claudette)",
    "Époux de Jeanne Toussine · Dates inconnues (souche)",
    facts=["Claudette Claudin (v.1700-), épouse Pierre Collin le 31/01/1730 à Bar-le-Duc (témoins : Louis Claudin v.1700, probable frère ; Jean Guéry) ; mère d'André Collin (1734). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §105)."],
    pdoc=doc("claudin","claudette"))
add("jeanne-toussine", 12, "collin", "Jeanne Toussine",
    "Décaïeule maternelle (maternelle de Claudette)",
    "Épouse de François Claudin · Dates inconnues (souche)",
    facts=["Le patronyme s'écrit Toussine/Toussaint selon les actes — Toussaint présent dans l'arbre AHL (Anna-Maria Toussaint, gén.12) : homonymie de nom sans aucune identité établie (§105). Claudette Claudin (v.1700-), épouse Pierre Collin le 31/01/1730 à Bar-le-Duc (témoins : Louis Claudin v.1700, probable frère ; Jean Guéry) ; mère d'André Collin (1734). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §105)."],
    pdoc=doc("claudin","claudette"))
add("nicolas-mercier-1691", 11, "collin", "Nicolas Mercier",
    "Ennéaïeul maternel (paternel de Marguerite)",
    "23/04/1691 Bar-le-Duc · Époux d'Agnès Sergent",
    facts=["À ne pas confondre avec son fils homonyme Nicolas Mercier (v.1730), « frère de la fille » et témoin au mariage de Marguerite en 1764 ; le bandeau donne le père fils de Nicolas Mercier (v.1660) × Marie Nachot — non vérifié, non intégré (§105). Marguerite Mercier (v.1740-), épouse André Collin le 25/09/1764 à Bar-le-Duc ; mère d'André (1765) et Jean Baptiste Collin (1769). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §105)."],
    pdoc=doc("mercier","marguerite"))
add("agnes-sergent", 11, "collin", "Agnès Sergent",
    "Ennéaïeule maternelle (maternelle de Marguerite)",
    "Épouse de Nicolas Mercier · Dates inconnues (souche)",
    facts=["Marguerite Mercier (v.1740-), épouse André Collin le 25/09/1764 à Bar-le-Duc ; mère d'André (1765) et Jean Baptiste Collin (1769). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §105)."],
    pdoc=doc("mercier","marguerite"))
add("jacques-jouron-1768", 7, "etienne", "Jacques Jouron",
    "Pentisaïeul maternel (paternel de Anne)",
    "19/09/1768 Malancourt – 12/04/1814 Malancourt · Époux d'Élisabeth Désoudin",
    facts=["Anne Jouron (08/07/1803 Malancourt, couturière), épouse Denis Étienne le 08/05/1832 à Malancourt ; fiche sourcée par les recherches familiales Jean Marie Péridon et le dépouillement Malancourt 1692-1902 (Meuse-Archives). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §105)."],
    pdoc=doc("jouron","anne"))
add("elisabeth-desoudin-1768", 7, "etienne", "Élisabeth Désoudin",
    "Pentisaïeule maternelle (maternelle de Anne)",
    "05/03/1768 Malancourt · Épouse de Jacques Jouron",
    facts=["Second couplage Jouron × Désoudin à Malancourt dans cette génération (avec Jean Désoudin × Anne Marie Rose Jouron, gén.7) : les deux couples sont contemporains et du même village — parenté précise entre les conjoints non établie, aucune fusion. Anne Jouron (08/07/1803 Malancourt, couturière), épouse Denis Étienne le 08/05/1832 à Malancourt ; fiche sourcée par les recherches familiales Jean Marie Péridon et le dépouillement Malancourt 1692-1902 (Meuse-Archives). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §105)."],
    pdoc=doc("jouron","anne"))
add("nicolas-arnould-1760", 7, "desoudin", "Nicolas Arnould",
    "Pentisaïeul maternel (paternel de Marie Louise)",
    "vers 1760 Paris – 27/01/1822 Malancourt · Époux d'Hélène Viard",
    facts=["Parisien installé à Malancourt ; son cousin germain Nicolas Viard (v.1795) est témoin au mariage de sa fille en 1830. Les « Arnould » de l'arbre AHL sont des prénoms médiévaux (Arnould IV de Walhain, v.1200), pas ce patronyme : aucune jonction FL × AHL (§105). Marie Louise Arnould (12/05/1804 Paris, couturière), épouse Nicolas Désoudin le 25/05/1830 à Malancourt ; née à Paris pendant la présence parisienne de ses parents, élevée à Malancourt. Sources familiales Péridon et dépouillement Malancourt. Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §105)."],
    pdoc=doc("arnould","marie+louise"))
add("helene-viard", 7, "desoudin", "Hélène Viard",
    "Pentisaïeule maternelle (maternelle de Marie Louise)",
    "vers 1765 Malancourt – vers 1830 · Épouse de Nicolas Arnould",
    facts=["Originaire de Malancourt (Viard de Malancourt) ; son cousin Jean Nicolas Rambon est « petit cousin du côté maternel » de la mariée en 1830. Marie Louise Arnould (12/05/1804 Paris, couturière), épouse Nicolas Désoudin le 25/05/1830 à Malancourt ; née à Paris pendant la présence parisienne de ses parents, élevée à Malancourt. Sources familiales Péridon et dépouillement Malancourt. Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §105)."],
    pdoc=doc("arnould","marie+louise"))
add("jean-pallaudeau", 7, "jeandrot", "Jean Pallaudeau",
    "Pentisaïeul maternel (paternel de Marie)",
    "12/08/1808 Saint-Médard (Creuse) – 24/05/1882 Empeau, Saint-Médard · Époux de Marguerite Tarrier",
    facts=["Déclarant de la naissance de sa fille Marie en 1838, « son père » ; Pierre Guillon, maire, est témoin de l'acte. Marie Pallaudeau (17/09/1838 Plagne, Saint-Médard, couturière), épouse François Gendraud le 26/10/1871 à Saint-Médard (contrat le 25/10/1871 à Aubusson) ; mère de Marie Louise Jeandrot (1874). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §105)."],
    pdoc=doc("pallaudeau","marie"))
add("marguerite-tarrier", 7, "jeandrot", "Marguerite Tarrier",
    "Pentisaïeule maternelle (maternelle de Marie)",
    "16/03/1810 Plagne, Saint-Médard – 01/07/1840 Empeaux, Saint-Médard · Épouse de Jean Pallaudeau",
    facts=["Décédée alors que sa fille Marie a deux ans ; Marie vit ensuite « chez sa grand-mère et non chez son père » (recensement 1866, Saint-Médard) — grand-mère maternelle ou paternelle non précisée par la souche. Marie Pallaudeau (17/09/1838 Plagne, Saint-Médard, couturière), épouse François Gendraud le 26/10/1871 à Saint-Médard (contrat le 25/10/1871 à Aubusson) ; mère de Marie Louise Jeandrot (1874). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §105)."],
    pdoc=doc("pallaudeau","marie"))

# ---------- §106 : conjoints des générations 5-10 + bandeaux des §§103-105 vérifiés fiche par fiche ----------
add("francois-bacaud-1788", 8, "gandy", "François Bacaud",
    "Hexaïeul maternel (paternel de Anne)",
    "23/03/1788 Aubusson · Époux de Marie Tabard",
    facts=["Déclarant de la naissance de sa fille Anne en 1824, « son père » (rue de la côte du mont, Aubusson) ; témoins de l'acte : Jean Michel Bacaud (1790) et Gabriel Bacaud (v.1758). Anne Bacaud (13/04/1824 Aubusson, lingère puis ouvrière en tapisserie), épouse Jean Chambaraud le 18/09/1845 à Aubusson ; sources familiales Triquet-Fruchart et transcription gendep23 des mariages d'Aubusson. Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §106)."],
    pdoc=doc("bacaud","anne"))
add("marie-tabard", 8, "gandy", "Marie Tabard",
    "Hexaïeule maternelle (maternelle de Anne)",
    "vers 1785 · Épouse de François Bacaud · Dates inconnues (souche)",
    facts=["Anne Bacaud (13/04/1824 Aubusson, lingère puis ouvrière en tapisserie), épouse Jean Chambaraud le 18/09/1845 à Aubusson ; sources familiales Triquet-Fruchart et transcription gendep23 des mariages d'Aubusson. Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §106)."],
    pdoc=doc("bacaud","anne"))
add("gerard-leconte-deconte", 12, "petit", "Gérard Leconte ou Deconte",
    "Décaïeul paternel (paternel de Jean Jacques)",
    "Époux de Claudine Bardin · Dates inconnues (souche)",
    facts=["Le patronyme familial oscille dans la souche : Lecompte / Leconte / Deconte — l'arbre AHL ne contient aucune de ces formes (§106). Le bandeau de la fiche de Jean Jacques le donne fils de Jean Deconte × Marie (inconnue) : non vérifié fiche par fiche, donc non intégré (§106). Jean Jacques Lecompte, époux d'Anne Martel, père de Gérard Lecomte (1724-1804 Bar-le-Duc). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §106)."],
    pdoc=doc("lecompte","jean+jacques"))
add("claudine-bardin", 12, "petit", "Claudine Bardin",
    "Décaïeule paternelle (maternelle de Jean Jacques)",
    "Épouse de Gérard Leconte · Dates inconnues (souche)",
    facts=["Le bandeau la donne fille de Claude Bardin × Marie Raulin : non vérifié fiche par fiche, donc non intégré (§106). Jean Jacques Lecompte, époux d'Anne Martel, père de Gérard Lecomte (1724-1804 Bar-le-Duc). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §106)."],
    pdoc=doc("lecompte","jean+jacques"))
add("pierre-martel-1641", 12, "petit", "Pierre Martel",
    "Décaïeul maternel (paternel de Anne)",
    "04/12/1641 Combles-en-Barrois – 19/02/1725 Combles-en-Barrois · Époux de Françoise Claude",
    facts=["Le bandeau le donne fils de Paul Martel (<1615-1696) × Anne Jeanne Claude (<1620-1685), lui-même fils d'André Martel (1591-<1646) × Jeanne Hurat (1594-1651) : non vérifié fiche par fiche, donc non intégré (§106). Anne Martel, baptisée le 20/01/1679 à Combles-en-Barrois (registre AD Meuse, parrain Pierre Michel), épouse Jean Jacques Lecompte ; mère de Gérard Lecomte (1724). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §106)."],
    pdoc=doc("martel","anne"))
add("francoise-claude", 12, "petit", "Françoise Claude",
    "Décaïeule maternelle (maternelle de Anne)",
    "vers 1642 Combles-en-Barrois – 17/04/1720 Combles-en-Barrois · Épouse de Pierre Martel",
    facts=["Anne Martel, baptisée le 20/01/1679 à Combles-en-Barrois (registre AD Meuse, parrain Pierre Michel), épouse Jean Jacques Lecompte ; mère de Gérard Lecomte (1724). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §106)."],
    pdoc=doc("martel","anne"))
add("simon-gruyer", 12, "petit", "Simon Gruyer",
    "Décaïeul paternel (paternel de Nicolas)",
    "Époux d'Anne Goujat · Dates inconnues (souche)",
    facts=["Nicolas Gruyer épouse Marguerite Baudin le 04/02/1721 à Longeville-en-Barrois (date complétée depuis la publication Heredis criquet92) et décède avant 1749 ; père d'Anne Gruyer (1726). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §106)."],
    pdoc=doc("gruyer","nicolas"))
add("anne-goujat", 12, "petit", "Anne Goujat",
    "Décaïeule paternelle (maternelle de Nicolas)",
    "Épouse de Simon Gruyer · Dates inconnues (souche)",
    facts=["Nicolas Gruyer épouse Marguerite Baudin le 04/02/1721 à Longeville-en-Barrois (date complétée depuis la publication Heredis criquet92) et décède avant 1749 ; père d'Anne Gruyer (1726). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §106)."],
    pdoc=doc("gruyer","nicolas"))
add("jean-baudin", 12, "petit", "Jean Baudin",
    "Décaïeul maternel (paternel de Marguerite)",
    "Époux de Philipine Sorin · Dates inconnues (souche)",
    facts=["Le bandeau le donne fils de Jacob Baudin × Marie Blaquemin : non vérifié fiche par fiche, donc non intégré (§106). Marguerite Baudin épouse Nicolas Gruyer le 04/02/1721 à Longeville-en-Barrois (publication Heredis criquet92) ; mère d'Anne Gruyer (1726), qui épouse Gérard Lecomte en 1749. Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §106)."],
    pdoc=doc("baudin","marguerite"))
add("philipine-sorin", 12, "petit", "Philipine Sorin",
    "Décaïeule maternelle (maternelle de Marguerite)",
    "13/08/1662 Longeville-en-Barrois · Épouse de Jean Baudin",
    facts=["Le bandeau la donne fille de Pierre Sorin (v.1615-1672) × Marie Chevallier : non vérifié fiche par fiche, donc non intégré (§106). Marguerite Baudin épouse Nicolas Gruyer le 04/02/1721 à Longeville-en-Barrois (publication Heredis criquet92) ; mère d'Anne Gruyer (1726), qui épouse Gérard Lecomte en 1749. Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §106)."],
    pdoc=doc("baudin","marguerite"))
add("jean-martin-langenfeld", 11, "lesser", "Jean Martin Langenfeld",
    "Ennéaïeul paternel (paternel de François)",
    "vers 1660 – 31/03/1743 Rech (Sarralbe, Moselle) · Époux de Marie Appoline Knell",
    facts=["François Langenfeld, époux d'Odile Boppert, père de Christophe Langenfeld (03/12/1722 Keskastel) et de Philippe. Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §106)."],
    pdoc=doc("langenfeld","francois"))
add("marie-appoline-knell", 11, "lesser", "Marie Appoline Knell",
    "Ennéaïeule paternelle (maternelle de François)",
    "1659 Rech – 24/07/1703 Rech · Épouse de Jean Martin Langenfeld",
    facts=["Morte en 1703, dix-neuf ans avant la naissance de Christophe Langenfeld (1722) : la souche ne dit pas si elle est la mère de Christophe ou si Jean Martin s'est remarié — rattachement conservé tel quel, à confirmer sur actes (§106). François Langenfeld, époux d'Odile Boppert, père de Christophe Langenfeld (03/12/1722 Keskastel) et de Philippe. Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §106)."],
    pdoc=doc("langenfeld","francois"))
add("charles-boppert", 11, "lesser", "Charles Boppert",
    "Ennéaïeul maternel (paternel de Odile)",
    "1665 Keskastel – 31/12/1732 Keskastel · Époux de Marguerite Baumann",
    facts=["Odile Boppert, épouse de François Langenfeld, mère de Christophe Langenfeld (1722 Keskastel). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §106)."],
    pdoc=doc("boppert","odile"))
add("marguerite-baumann", 11, "lesser", "Marguerite Baumann",
    "Ennéaïeule maternelle (maternelle de Odile)",
    "10/1668 Keskastel – 23/12/1738 Keskastel · Épouse de Charles Boppert",
    facts=["Le bandeau la donne fille de Jean Adam Baumann (v.1624-1706), lui-même fils de Jean Baumann (v.1590) × Catherine Freytag : non vérifié fiche par fiche, donc non intégré (§106). Odile Boppert, épouse de François Langenfeld, mère de Christophe Langenfeld (1722 Keskastel). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §106)."],
    pdoc=doc("boppert","odile"))
add("simon-dalichamp", 11, "petit", "Simon Dalichamp",
    "Ennéaïeul maternel (paternel de Françoise)",
    "07/07/1671 Trémont-sur-Saulx – 10/09/1743 Trémont-sur-Saulx · Époux de Françoise Seroux",
    facts=["Françoise Dalichamp (26/01/1710 Trémont – 15/04/1746), épouse Jean Baptiste Maxe le 24/11/1739 à Trémont ; mère de Jean Maxe (1740). Registres paroissiaux (AD Meuse). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §106)."],
    pdoc=doc("dalichamp","francoise"))
add("francoise-seroux-1684", 11, "petit", "Françoise Seroux",
    "Ennéaïeule maternelle (maternelle de Françoise)",
    "28/03/1684 Trémont – 01/05/1753 Trémont-sur-Saulx · Épouse de Simon Dalichamp",
    facts=["Une autre souche Seroux existe dans cet arbre (Nicolas Seroux 1712 Mognéville, §104) : parenté entre les deux souches Seroux de Meuse non établie, aucune fusion. Le parrain de sa fille en 1710 est Claude Seroux (v.1650), dit « jeune homme à marier » sur l'acte : âge incohérent avec la mention, anomalie de source conservée. Françoise Dalichamp (26/01/1710 Trémont – 15/04/1746), épouse Jean Baptiste Maxe le 24/11/1739 à Trémont ; mère de Jean Maxe (1740). Registres paroissiaux (AD Meuse). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §106)."],
    pdoc=doc("dalichamp","francoise"))
add("nicolas-mercier-1660", 12, "collin", "Nicolas Mercier",
    "Décaïeul paternel (paternel de Nicolas)",
    "vers 1660 · Époux de Marie Nachot · Dates inconnues (souche)",
    facts=["À ne pas confondre avec son fils (1691) ni son petit-fils homonyme (v.1730) : trois Nicolas Mercier se succèdent à Bar-le-Duc. Nicolas Mercier, baptisé le 23/04/1691 à Bar-le-Duc (Notre-Dame, AD Meuse ; parrain Claude Lariche, marraine Anne Fauconnet), épouse Agnès Sergent ; père de Marguerite Mercier (v.1740) et de Nicolas Mercier (v.1730). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §106)."],
    pdoc=doc("mercier","nicolas"))
add("marie-nachot", 12, "collin", "Marie Nachot",
    "Décaïeule paternelle (maternelle de Nicolas)",
    "vers 1660 · Épouse de Nicolas Mercier · Dates inconnues (souche)",
    facts=["Nicolas Mercier, baptisé le 23/04/1691 à Bar-le-Duc (Notre-Dame, AD Meuse ; parrain Claude Lariche, marraine Anne Fauconnet), épouse Agnès Sergent ; père de Marguerite Mercier (v.1740) et de Nicolas Mercier (v.1730). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §106)."],
    pdoc=doc("mercier","nicolas"))
add("pierre-nougier", 7, "rouffanche", "Pierre Nougier",
    "Pentisaïeul maternel (paternel de Marie)",
    "05/05/1786 Javerdat – 21/05/1844 Lascaux, Javerdat · Époux de Françoise Terlaud",
    facts=["Marie Nougier (01/02/1821 Javerdat, servante puis cultivatrice), épouse Martial Rouffanche le 25/01/1853 à Javerdat (témoins : Joseph Rouffanche, frère de l'époux ; Léonard Nougier, frère de l'épouse ; Jean Lecomte, beau-frère de l'épouse) ; mère de Marie Rouffanche (1854). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §106)."],
    pdoc=doc("nougier","marie"))
add("francoise-terlaud", 7, "rouffanche", "Françoise Terlaud",
    "Pentisaïeule maternelle (maternelle de Marie)",
    "07/06/1791 Saint-Junien – 06/05/1851 Javerdat · Épouse de Pierre Nougier",
    facts=["Marie Nougier (01/02/1821 Javerdat, servante puis cultivatrice), épouse Martial Rouffanche le 25/01/1853 à Javerdat (témoins : Joseph Rouffanche, frère de l'époux ; Léonard Nougier, frère de l'épouse ; Jean Lecomte, beau-frère de l'épouse) ; mère de Marie Rouffanche (1854). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §106)."],
    pdoc=doc("nougier","marie"))
add("francois-desoudin-1735", 8, "desoudin", "François Désoudin",
    "Hexaïeul paternel (paternel de Jean)",
    "24/12/1735 Malancourt – 28/01/1791 Malancourt · Époux d'Anne Mélinette",
    facts=["Jean Désoudin (13/03/1774 Malancourt – 22/12/1863), moulier, épouse Anne Marie Rose Jouron le 10/09/1801 à Malancourt ; père de Nicolas Désoudin (1803). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §106)."],
    pdoc=doc("desoudin","jean"))
add("anne-melinette", 8, "desoudin", "Anne Mélinette",
    "Hexaïeule paternelle (maternelle de Jean)",
    "vers 1737 – 30/10/1792 Malancourt · Épouse de François Désoudin",
    facts=["La souche signale elle-même des incohérences de témoins pour cette famille (événements datés avant la naissance des intéressés) : rattachements conservés tels quels, à confirmer sur actes (§106). Un Henry Mélinette est témoin au mariage Désoudin × Arnould de 1830 (« oncle maternel du marié à cause de son épouse ») : parenté Mélinette précise non établie. Jean Désoudin (13/03/1774 Malancourt – 22/12/1863), moulier, épouse Anne Marie Rose Jouron le 10/09/1801 à Malancourt ; père de Nicolas Désoudin (1803). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §106)."],
    pdoc=doc("desoudin","jean"))
add("antoine-etienne-1740", 8, "etienne", "Antoine Étienne",
    "Hexaïeul paternel (paternel de Nicolas)",
    "vers 1740 Saint-Mihiel – avant 1803 Saint-Mihiel · Époux de Marie Françoise Jonveaux",
    facts=["Le bandeau le donne fils de Nicolas Étienne (v.1710) × Christienne Debuisson, lui-même fils de François Étienne (v.1680-v.1729) × Marie Bonmarin : non vérifié fiche par fiche, donc non intégré (§106). Nicolas Étienne (13/01/1780 Saint-Mihiel – 07/03/1815 Saint-Denis, « maison de répression »), marchand, épouse Anne Marie Bliard le 03/12/1803 à Malancourt ; père de Denis Étienne (1803), seul enfant connu de l'union. Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §106)."],
    pdoc=doc("etienne","nicolas"))
add("marie-francoise-jonveaux", 8, "etienne", "Marie Françoise Jonveaux",
    "Hexaïeule paternelle (maternelle de Nicolas)",
    "vers 1740 Saint-Mihiel – vers 1803 Saint-Mihiel · Épouse d'Antoine Étienne",
    facts=["Le bandeau la donne fille de Jean Jonvot (v.1710-<1762) × Lucie Jolicorps : non vérifié fiche par fiche, donc non intégré (§106). Nicolas Étienne (13/01/1780 Saint-Mihiel – 07/03/1815 Saint-Denis, « maison de répression »), marchand, épouse Anne Marie Bliard le 03/12/1803 à Malancourt ; père de Denis Étienne (1803), seul enfant connu de l'union. Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §106)."],
    pdoc=doc("etienne","nicolas"))
add("henri-bliard", 8, "etienne", "Henri Bliard",
    "Hexaïeul maternel (paternel de Anne Marie)",
    "Époux de Jeanne Cohault · Dates inconnues (souche)",
    facts=["Anne Marie Bliard (13/05/1767 Malancourt), épouse successivement Jacques Labbé (1785), Jacques Millet (1794, †1803) puis Nicolas Étienne (03/12/1803) ; mère de Denis Étienne (1803). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §106)."],
    pdoc=doc("bliard","anne+marie"))
add("jeanne-cohault", 8, "etienne", "Jeanne Cohault",
    "Hexaïeule maternelle (maternelle de Anne Marie)",
    "Épouse d'Henri Bliard · Dates inconnues (souche)",
    facts=["Anne Marie Bliard (13/05/1767 Malancourt), épouse successivement Jacques Labbé (1785), Jacques Millet (1794, †1803) puis Nicolas Étienne (03/12/1803) ; mère de Denis Étienne (1803). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §106)."],
    pdoc=doc("bliard","anne+marie"))
add("antoine-jouron-1777", 7, "desoudin", "Antoine Jouron",
    "Pentisaïeul paternel (paternel de Jean Baptiste)",
    "vers 1777 Malancourt – 1847 Malancourt · Époux de Catherine Deforge",
    facts=["Le bandeau de la fiche d'Anne Marie Rose Jouron la montre aux côtés d'Antoine Jouron, probable frère (Jean Jouron v.1749 × Barbe Renouard) : confirmée §109 par la fiche de Jean Jouron (section Children : Antoine et Anne Marie Antoinette Rose), mais le lien PAR n'est pas posé — le générateur impose un groupe-couple par enfant unique (décision §109). Antoine est témoin au mariage Désoudin × Arnould de 1830, dit « oncle maternel du marié à cause de son épouse » : formulation du lien ambiguë, non tranchée. Jean Baptiste Jouron (v.1807 Malancourt, manoeuvre), épouse Lucie Poulain le 19/06/1836 à Malancourt ; père de Louise Sophie Jouron (1841). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §106)."],
    pdoc=doc("jouron","jean+baptiste"))
add("catherine-deforge", 7, "desoudin", "Catherine Deforge",
    "Pentisaïeule paternelle (maternelle de Jean Baptiste)",
    "vers 1777 Malancourt – avant 1836 · Épouse d'Antoine Jouron",
    facts=["Le bandeau la donne fille de Louis Deforge (v.1730-<1797) × Marguerite Nicolas : non vérifié fiche par fiche, donc non intégré (§106). Jean Baptiste Jouron (v.1807 Malancourt, manoeuvre), épouse Lucie Poulain le 19/06/1836 à Malancourt ; père de Louise Sophie Jouron (1841). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §106)."],
    pdoc=doc("jouron","jean+baptiste"))
add("louis-auguste-poulain", 7, "desoudin", "Louis Auguste Poulain",
    "Pentisaïeul maternel (paternel de Lucie)",
    "vers 1778 – 14/09/1854 Malancourt · Époux de Marie Marguerite Mansiaux",
    facts=["Le bandeau le donne fils de Claude Poulain (v.1740) × Marie Jeanne Pingard : non vérifié fiche par fiche, donc non intégré (§106). Lucie Poulain (v.1800 Malancourt, moulière), épouse Jean Baptiste Jouron le 19/06/1836 à Malancourt ; mère de Louise Sophie Jouron (1841). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §106)."],
    pdoc=doc("poulain","lucie"))
add("marie-marguerite-mansiaux", 7, "desoudin", "Marie Marguerite Mansiaux",
    "Pentisaïeule maternelle (maternelle de Lucie)",
    "vers 1772 Malancourt – 28/11/1863 Malancourt · Épouse de Louis Auguste Poulain",
    facts=["Sa fiche (section Parents, vérifiée §110) la donne fille de Jean Manciaux (v.1723) × Marguerite Arnould (v.1727) — le bandeau §106 nommait à tort Reine Désoudin (v.1690) comme mère, qui serait en fait la mère de Jean Manciaux (non vérifiée fiche par fiche). Les Désoudin/Arnould de Malancourt de cet arbre pourraient donc être cousins des Poulain/Mansiaux : aucune identité établie. Lucie Poulain (v.1800 Malancourt, moulière), épouse Jean Baptiste Jouron le 19/06/1836 à Malancourt ; mère de Louise Sophie Jouron (1841). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §106)."],
    pdoc=doc("poulain","lucie"))
add("jean-jouron-1749", 8, "desoudin", "Jean Jouron",
    "Hexaïeul maternel (paternel de Anne Marie Rose)",
    "vers 1749 Malancourt – vers 1797 Malancourt · Époux de Barbe Renouard",
    facts=["Le bandeau le donne fils de Jacques Jouron (v.1695-<1772) × Barbe Perottin (1718-<1772) : non vérifié fiche par fiche, donc non intégré (§106). Anne Marie Antoinette Rose Jouron (v.1780 Malancourt – 24/06/1850), épouse Jean Désoudin le 10/09/1801 à Malancourt ; mère de Nicolas Désoudin (1803) et d'une fratrie de treize enfants. Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §106)."],
    pdoc=doc("jouron","anne+marie+antoinette+rose"))
add("barbe-renouard", 8, "desoudin", "Barbe Renouard",
    "Hexaïeule maternelle (maternelle de Anne Marie Rose)",
    "vers 1740 Malancourt – avant 1797 · Épouse de Jean Jouron",
    facts=["Le bandeau la donne fille de Jean Renouard (v.1730) × Marguerite Wacquant (v.1730) : non vérifié fiche par fiche, donc non intégré (§106). Anne Marie Antoinette Rose Jouron (v.1780 Malancourt – 24/06/1850), épouse Jean Désoudin le 10/09/1801 à Malancourt ; mère de Nicolas Désoudin (1803) et d'une fratrie de treize enfants. Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §106)."],
    pdoc=doc("jouron","anne+marie+antoinette+rose"))
add("leger-gandy-1800", 8, "gandy", "Léger Gandy",
    "Hexaïeul paternel (paternel de François Léger)",
    "24/03/1800 Forest, Moutier-Rozeille (Creuse) · Époux de Marie Kalousset",
    facts=["À ne pas confondre avec son petit-fils homonyme Léger Gandy (06/06/1842 Aubusson) : deux Léger Gandy se succèdent. François Léger Gandy (10/03/1823 Aubusson, tapissier), épouse Marie Bourbon le 08/04/1841 à Aubusson ; père de Jules Gervais Gandy (1845). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §106)."],
    pdoc=doc("gandy","francois+leger"))
add("marie-kalousset", 8, "gandy", "Marie Kalousset",
    "Hexaïeule paternelle (maternelle de François Léger)",
    "24/03/1799 Aubusson – 17/03/1864 Aubusson · Épouse de Léger Gandy",
    facts=["François Léger Gandy (10/03/1823 Aubusson, tapissier), épouse Marie Bourbon le 08/04/1841 à Aubusson ; père de Jules Gervais Gandy (1845). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §106)."],
    pdoc=doc("gandy","francois+leger"))
add("francois-bourbon-1790", 8, "gandy", "François Bourbon",
    "Hexaïeul maternel (paternel de Marie)",
    "20/02/1790 Aubusson – 18/02/1858 Aubusson · Époux de Marie Liron",
    facts=["Le bandeau le donne fils de Thomas Bourbon (†1806) × Louise Bretone : non vérifié fiche par fiche, donc non intégré (§106). Marie Bourbon (28/12/1820 Aubusson), épouse François Léger Gandy le 08/04/1841 à Aubusson ; mère de Jules Gervais Gandy (1845). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §106)."],
    pdoc=doc("bourbon","marie"))
add("marie-liron", 8, "gandy", "Marie Liron",
    "Hexaïeule maternelle (maternelle de Marie)",
    "12/04/1788 Aubusson · Épouse de François Bourbon",
    facts=["Le bandeau la donne fille de Gabriel Liron (v.1760) × Catherine Charrière : non vérifié fiche par fiche, donc non intégré (§106). Marie Bourbon (28/12/1820 Aubusson), épouse François Léger Gandy le 08/04/1841 à Aubusson ; mère de Jules Gervais Gandy (1845). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §106)."],
    pdoc=doc("bourbon","marie"))
add("pierre-chambaraud-1787", 8, "gandy", "Pierre Chambaraud",
    "Hexaïeul paternel (paternel de Jean)",
    "vers 1787 – avant 1868 · Époux de Marie Baron",
    facts=["Déclarant « son père » à la naissance de son fils Jean en 1824 (rue des Méris, Aubusson). Jean Chambaraud (08/01/1824 Aubusson, tailleur de pierre puis tapissier), épouse Anne Bacaud le 18/09/1845 à Aubusson ; père de Marie Chambaraud (1846). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §106)."],
    pdoc=doc("chambaraud","jean"))
add("marie-baron", 8, "gandy", "Marie Baron",
    "Hexaïeule paternelle (maternelle de Jean)",
    "vers 1791 – avant 1868 · Épouse de Pierre Chambaraud",
    facts=["Jean Chambaraud (08/01/1824 Aubusson, tailleur de pierre puis tapissier), épouse Anne Bacaud le 18/09/1845 à Aubusson ; père de Marie Chambaraud (1846). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §106)."],
    pdoc=doc("chambaraud","jean"))
add("claude-mallet-1699", 8, "malet", "Claude Mallet",
    "Hexaïeul paternel (paternel de Jean François)",
    "03/03/1699 Lachaussée-de-Picquigny (Somme) – 06/01/1768 Lachaussée-de-Picquigny · Époux de Geneviève Rousseau",
    facts=["Le patronyme oscille Mallet/Malet dans la souche sommoise. Jean François Malet (v.1737 Lachaussée-de-Picquigny, cabaretier puis laboureur – 17/08/1793 La Chaussée-Tirancourt), épouse Marie Anne Louise Vieille ; père notamment de Jean-Claude Malet (1787) et Charles François Malet (v.1775), les deux lignées Malet de cet arbre. La Vieille de Molliens-Vidame (Somme) n'a aucun rapport avec Lydie Vieille de l'arbre AHL (§106). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §106)."],
    pdoc=doc("malet","jean+francois"))
add("genevieve-rousseau", 8, "malet", "Geneviève Rousseau",
    "Hexaïeule paternelle (maternelle de Jean François)",
    "29/08/1702 Lachaussée-de-Picquigny – 02/07/1766 Lachaussée-de-Picquigny · Épouse de Claude Mallet",
    facts=["Jean François Malet (v.1737 Lachaussée-de-Picquigny, cabaretier puis laboureur – 17/08/1793 La Chaussée-Tirancourt), épouse Marie Anne Louise Vieille ; père notamment de Jean-Claude Malet (1787) et Charles François Malet (v.1775), les deux lignées Malet de cet arbre. La Vieille de Molliens-Vidame (Somme) n'a aucun rapport avec Lydie Vieille de l'arbre AHL (§106). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §106)."],
    pdoc=doc("malet","jean+francois"))

# ---------- §107 : derniers conjoints des générations 6-7 (Blandin/Arnould vérifiés par fiche) ----------
add("charles-messner", 8, "schaeffer", "Charles Messner",
    "Hexaïeul maternel (paternel de Élisabeth)",
    "† avant 1823 · Époux de Catherine Mertz · Dates inconnues (souche)",
    facts=["Décédé avant le mariage de sa fille en 1823 (Romanswiller). Élisabeth Messner (29/01/1804 Romanswiller), épouse Mathias Leibrock le 14/08/1823 à Romanswiller (registres AD Bas-Rhin, site Gérard Savin) ; mère d'Élisabeth Leibrock (1837). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §107)."],
    pdoc=doc("messner","elisabeth"))
add("catherine-mertz", 8, "schaeffer", "Catherine Mertz",
    "Hexaïeule maternelle (maternelle de Élisabeth)",
    "† avant 1823 · Épouse de Charles Messner · Dates inconnues (souche)",
    facts=["Les quatre mentions « Mertz » de l'arbre AHL désignent Robert Mertz, propriétaire de l'arbre Geneanet « romer » cité en source — aucun rapport avec cette Catherine Mertz de Romanswiller (§107). Élisabeth Messner (29/01/1804 Romanswiller), épouse Mathias Leibrock le 14/08/1823 à Romanswiller (registres AD Bas-Rhin, site Gérard Savin) ; mère d'Élisabeth Leibrock (1837). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §107)."],
    pdoc=doc("messner","elisabeth"))
add("jean-georges-schaefer-aine", 8, "schaeffer", "Jean Georges Schaefer",
    "Hexaïeul paternel (paternel de Jean Georges)",
    "Époux de Barbe Graf · Dates inconnues (souche)",
    facts=["Homonyme de son fils (1802-1841) : deux Jean Georges Schaefer se succèdent. Schaefer (sans second « f ») de Wasselonne/Cosswiller ≠ Schaeffer de l'arbre AHL : aucune jonction (§107). Jean Georges Schaefer (17/06/1802 Wasselonne, garçon laboureur puis journalier – 01/11/1841 Cosswiller), épouse Anne Marie Hackmeyer le 27/12/1832 à Cosswiller (registres AD Bas-Rhin). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §107)."],
    pdoc=doc("schaefer","jean+georges"))
add("barbe-graf-1775", 8, "schaeffer", "Barbe Graf",
    "Hexaïeule paternelle (maternelle de Jean Georges)",
    "vers 1775 Neuvillers-sur-Fave (Vosges) · Épouse de Jean Georges Schaefer",
    facts=["La fiche affiche « X Graf × ? ? » comme ses parents : inutilisables, non intégrés. Un George Graf (v.1796) est informant au décès de son fils en 1841 (probable frère, non confirmé). Jean Georges Schaefer (17/06/1802 Wasselonne, garçon laboureur puis journalier – 01/11/1841 Cosswiller), épouse Anne Marie Hackmeyer le 27/12/1832 à Cosswiller (registres AD Bas-Rhin). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §107)."],
    pdoc=doc("schaefer","jean+georges"))
add("mathieu-prunevielle", 8, "jeandrot", "Mathieu Prunevielle",
    "Hexaïeul maternel (paternel de Marie)",
    "vers 1777 · Époux de Jeanne Verdier",
    facts=["Déclarant « son père » à la naissance de sa fille Marie en 1809 (Bosjean, Saint-Sulpice). Marie Prunevielle (21/06/1809 Bosjean – 03/11/1891 Faix), épouse Pierre Gendreau le 20/11/1839 à Bourg-Lastic ; mère de François Gendraud (1846). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §107)."],
    pdoc=doc("prunevielle","marie"))
add("jeanne-verdier", 8, "jeandrot", "Jeanne Verdier",
    "Hexaïeule maternelle (maternelle de Marie)",
    "vers 1781 – 23/02/1815 Bourg-Lastic · Épouse de Mathieu Prunevielle",
    facts=["Marie Prunevielle (21/06/1809 Bosjean – 03/11/1891 Faix), épouse Pierre Gendreau le 20/11/1839 à Bourg-Lastic ; mère de François Gendraud (1846). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §107)."],
    pdoc=doc("prunevielle","marie"))
add("francois-blandin", 7, "etienne", "François Blandin",
    "Pentisaïeul paternel (paternel de Jean François)",
    "Époux de Marie Madeleine Drouet · Dates inconnues (souche)",
    facts=["La fiche de son fils Jean François (mariage du 03/08/1836 à Malancourt) confirme le couple Blandin × Arnould de Thérèse (§107) ; l'acte de naissance de Thérèse à Malancourt (1839) reste à lire pour verrouiller la filiation complète. Jean François Blandin, épouse Anne Marie Louise Arnould le 03/08/1836 à Malancourt ; père de Thérèse Léontine Antoinette Blandin (28/10/1839). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §107)."],
    pdoc=doc("blandin","jean+francois"))
add("marie-madeleine-drouet", 7, "etienne", "Marie Madeleine Drouet",
    "Pentisaïeule paternelle (maternelle de Jean François)",
    "Épouse de François Blandin · Dates inconnues (souche)",
    facts=["Jean François Blandin, épouse Anne Marie Louise Arnould le 03/08/1836 à Malancourt ; père de Thérèse Léontine Antoinette Blandin (28/10/1839). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §107)."],
    pdoc=doc("blandin","jean+francois"))
add("jean-arnould-malancourt", 7, "etienne", "Jean Arnould",
    "Pentisaïeul maternel (paternel de Anne Marie Louise)",
    "Époux de Marie Anne Didier · Dates inconnues (souche)",
    facts=["À ne pas confondre avec Nicolas Arnould (v.1760 Paris – 1822 Malancourt, §105) : Jean (père d'Anne Marie Louise) et Nicolas (père de Marie Louise Arnould, épouse Désoudin) sont deux Arnould de Malancourt de la même génération — parenté entre eux non établie, aucune fusion. Le bandeau de la fiche d'Anne Marie Louise montre Pierre Arnould × Marguerite Saintjevin et une Marie Jeanne Jouron (†<1809) dans les générations supérieures : indices non vérifiés, non intégrés (§107). Anne Marie Louise Arnould, épouse Jean François Blandin le 03/08/1836 à Malancourt ; mère de Thérèse Léontine Antoinette Blandin (1839). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §107)."],
    pdoc=doc("arnould","anne+marie+louise"))
add("marie-anne-didier", 7, "etienne", "Marie Anne Didier",
    "Pentisaïeule maternelle (maternelle de Anne Marie Louise)",
    "Épouse de Jean Arnould · Dates inconnues (souche)",
    facts=["Le bandeau la donne fille d'Henry Didier (†<1809) : non vérifié fiche par fiche, donc non intégré (§107). Anne Marie Louise Arnould, épouse Jean François Blandin le 03/08/1836 à Malancourt ; mère de Thérèse Léontine Antoinette Blandin (1839). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §107)."],
    pdoc=doc("arnould","anne+marie+louise"))
add("jean-vieille", 8, "malet", "Jean Vieille",
    "Hexaïeul maternel (paternel de Marie Anne Louise)",
    "Époux de X Lefèvre · Dates inconnues (souche)",
    facts=["La Vieille de Molliens-Vidame (Somme) n'a aucun rapport avec Lydie Vieille de l'arbre AHL (§§106-107). Marie Anne Louise Vieille (baptisée le 27/03/1754 à Molliens-Vidame, fileuse – 18/11/1832 Lachaussée), épouse Jean François Malet ; mère de Charles François et Jean-Claude Malet. Identité reconstruite par la souche à partir du seul baptême trouvé à l'époque, avec des âges divergents selon les actes (52 ans au mariage d'un fils, 79 ans au décès) : prudence maintenue. Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §107)."],
    pdoc=doc("vieille","marie+anne+louise"))
add("mere-inconnue-vieille", 8, "malet", "Mère inconnue de Marie Anne Louise Vieille",
    "Hexaïeule maternelle (maternelle de Marie Anne Louise)",
    "Née Lefèvre (prénom inconnu dans la souche) · Épouse de Jean Vieille",
    facts=["La fiche affiche « X Lefèvre » comme mère : patronyme connu, prénom non donné — carte d'attente, à remplacer si un acte la nomme. Marie Anne Louise Vieille (baptisée le 27/03/1754 à Molliens-Vidame, fileuse – 18/11/1832 Lachaussée), épouse Jean François Malet ; mère de Charles François et Jean-Claude Malet. Identité reconstruite par la souche à partir du seul baptême trouvé à l'époque, avec des âges divergents selon les actes (52 ans au mariage d'un fils, 79 ans au décès) : prudence maintenue. Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §107)."],
    pdoc=doc("vieille","marie+anne+louise"))

# ---------- §108 : Demougin/Dupontroncé (Somme) + générations 13 Baudin/Sorin/Martel ----------
add("pere-inconnu-demougin", 6, "malet", "Père inconnu d'Honoré Pascal Demougin",
    "Quadrisaïeul maternel (paternel de Honoré Pascal)",
    "Enfant naturel (Hôtel-Dieu d'Amiens, 1842)",
    facts=["Honoré Pascal Demougin est né le 18/05/1842 à l'Hôtel-Dieu d'Amiens, enfant naturel de Marie-Louise Demougin ; il porte aussi le surnom « Adrien Courrier » sur certains actes. Père non nommé dans la souche : carte d'attente (motif « mention », comme les autres inconnus de cet arbre). Honoré Pascal Demougin (18/05/1842 Amiens, domestique puis manouvrier), épouse Eugénie Catel en 1864 puis Sylvie Victoire Aglaé Dupontroncé le 19/01/1871 à Belloy-sur-Somme ; père de Louise Demangin (1873). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §108)."],
    pdoc=doc("demougin","honore+pascal"))
add("marie-louise-demougin-1806", 6, "malet", "Marie-Louise Demougin",
    "Quadrisaïeule maternelle (maternelle de Honoré Pascal)",
    "vers 1806 Paris – 25/04/1863 Rainecourt (Somme) · Mère d'Honoré Pascal Demougin",
    facts=["Honoré Pascal Demougin (18/05/1842 Amiens, domestique puis manouvrier), épouse Eugénie Catel en 1864 puis Sylvie Victoire Aglaé Dupontroncé le 19/01/1871 à Belloy-sur-Somme ; père de Louise Demangin (1873). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §108)."],
    pdoc=doc("demougin","honore+pascal"))
add("eugene-nicolas-dupontrone", 6, "malet", "Eugène Nicolas Dupontroncé",
    "Quadrisaïeul maternel (paternel de Sylvie Victoire Aglaé)",
    "29/06/1827 Belloy-sur-Somme · Époux de Victoire Aglaé Trophine Patte",
    facts=["Déclarant « son père » à la naissance de sa fille Sylvie en 1849. Le patronyme complet est Dupontroncé : nos cartes le tronquaient en « Dupont roné » (§§102-107) — corrigé §108. Sylvie Victoire Aglaé Dupontroncé (11/10/1849 Belloy-sur-Somme, journalière), épouse Honoré Pascal Demougin le 19/01/1871 à Belloy-sur-Somme ; mère de Louise Demangin (1873) et Julienne Demangin (1878). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §108)."],
    pdoc=doc("dupontrone","sylvie+victoire+aglae"))
add("victoire-aglae-patte", 6, "malet", "Victoire Aglaé Trophine Patte",
    "Quadrisaïeule maternelle (maternelle de Sylvie Victoire Aglaé)",
    "18/12/1826 Courcelles-sous-Moyencourt – 07/07/1866 Belloy-sur-Somme · Épouse d'Eugène Nicolas Dupontroncé",
    facts=["Sylvie Victoire Aglaé Dupontroncé (11/10/1849 Belloy-sur-Somme, journalière), épouse Honoré Pascal Demougin le 19/01/1871 à Belloy-sur-Somme ; mère de Louise Demangin (1873) et Julienne Demangin (1878). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §108)."],
    pdoc=doc("dupontrone","sylvie+victoire+aglae"))
add("jacob-baudin", 13, "petit", "Jacob Baudin",
    "Undécaïeul paternel (paternel de Jean)",
    "Époux de Marie Blaquemin · Dates inconnues (souche)",
    facts=["Données importées de la publication Heredis de benoitrapenne (GEDCOM rapen, 2015/2016) : rattachements à confirmer sur les actes de Longeville-en-Barrois (§108). Jean Baudin épouse Philipine Sorin le 13/05/1688 à Longeville-en-Barrois (publication Heredis benoitrapenne) ; père de Marguerite Baudin, épouse de Nicolas Gruyer (1721). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §108)."],
    pdoc=doc("baudin","jean"))
add("marie-blaquemin", 13, "petit", "Marie Blaquemin",
    "Undécaïeule paternelle (maternelle de Jean)",
    "Épouse de Jacob Baudin · Dates inconnues (souche)",
    facts=["Jean Baudin épouse Philipine Sorin le 13/05/1688 à Longeville-en-Barrois (publication Heredis benoitrapenne) ; père de Marguerite Baudin, épouse de Nicolas Gruyer (1721). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §108)."],
    pdoc=doc("baudin","jean"))
add("pierre-sorin", 13, "petit", "Pierre Sorin",
    "Undécaïeul maternel (paternel de Philipine)",
    "Époux de Marie Chevallier · Dates inconnues (souche)",
    facts=["Import GEDCOM benoitrapenne (2015/2016) : aucune date sur la fiche ; le bandeau le donne v.1615-1672, non vérifié fiche par fiche, donc non intégré (§108). Philipine Sorin (13/08/1662 Longeville-en-Barrois), épouse Jean Baudin le 13/05/1688 à Longeville-en-Barrois ; mère de Marguerite Baudin. Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §108)."],
    pdoc=doc("sorin","philipine"))
add("marie-chevallier", 13, "petit", "Marie Chevallier",
    "Undécaïeule maternelle (maternelle de Philipine)",
    "Longeville-en-Barrois · Épouse de Pierre Sorin · Dates inconnues (souche)",
    facts=["Philipine Sorin (13/08/1662 Longeville-en-Barrois), épouse Jean Baudin le 13/05/1688 à Longeville-en-Barrois ; mère de Marguerite Baudin. Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §108)."],
    pdoc=doc("sorin","philipine"))
add("paul-martel", 13, "petit", "Paul Martel",
    "Undécaïeul paternel (paternel de Pierre)",
    "avant 1615 – 12/09/1696 · Époux d'Anne Jeanne Claude",
    facts=["Fiche occurrence 2 de Pierre Martel (oc=2), sourcée par des publications Heredis (perchap, ginou18, ninette, dlavocat). La fiche donne Paul décédé à « Combles, 80360, Somme » — lieu suspect (Combles-en-Barrois, Meuse, attendu) : anomalie conservée. À ne pas confondre avec Pierre Martel (v.1635-1725, × Lucie Arnould, fils de Matthias Martel × Barbe Toussaint), homonyme de Combles dont la fiche porte la même date de décès (19/02/1725) : duplication suspecte de la souche, non fusionnée (§108). Le bandeau donne Paul fils d'André Martel (1591-<1646) × Jeanne Hurat (1594-1651) : non vérifié fiche par fiche, non intégré. Pierre Martel (04/12/1641 Combles-en-Barrois – 19/02/1725), épouse Françoise Claude avant 1665 ; père d'Anne Martel (1679). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §108)."],
    pdoc=doc("martel","pierre",2))
add("anne-jeanne-claude", 13, "petit", "Anne Jeanne Claude",
    "Undécaïeule paternelle (maternelle de Pierre)",
    "avant 1620 – 07/12/1685 · Épouse de Paul Martel",
    facts=["Pierre Martel (04/12/1641 Combles-en-Barrois – 19/02/1725), épouse Françoise Claude avant 1665 ; père d'Anne Martel (1679). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §108)."],
    pdoc=doc("martel","pierre",2))

# ---------- §109 : bandeaux vérifiés fiche par fiche (Bardin, Baumann×2, Étienne, Jonveaux, Jouron, Renouard) ----------
add("claude-bardin", 13, "petit", "Claude Bardin",
    "Undécaïeul maternel (paternel de Claudine)",
    "Époux de Marie Raulin · Dates inconnues (souche)",
    facts=["Import Heredis benoitrapenne (22/10/2021) : fiche de Claudine Bardin sans dates pour les parents ; mariage Claudine × Gérard Leconte le 19/03/1697 à Bar-le-Duc. Claudine Bardin épouse Gérard Leconte (ou Deconte) le 19/03/1697 à Bar-le-Duc ; mère de Jean Jacques Lecompte. La fiche de Gérard Leconte n'a pas pu être lue (§109, échecs leconte/deconte) : ses propres parents restent à vérifier. Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §109)."],
    pdoc=doc("bardin","claudine"))
add("marie-raulin", 13, "petit", "Marie Raulin",
    "Undécaïeule maternelle (maternelle de Claudine)",
    "Épouse de Claude Bardin · Dates inconnues (souche)",
    facts=["Claudine Bardin épouse Gérard Leconte (ou Deconte) le 19/03/1697 à Bar-le-Duc ; mère de Jean Jacques Lecompte. La fiche de Gérard Leconte n'a pas pu être lue (§109, échecs leconte/deconte) : ses propres parents restent à vérifier. Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §109)."],
    pdoc=doc("bardin","claudine"))
add("jean-adam-baumann", 12, "lesser", "Jean Adam Baumann",
    "Décaïeul maternel (paternel de Marguerite)",
    "vers 1624 – 20/03/1706 Keskastel · Époux de Catherine Freytag",
    facts=["Import Heredis bannock/dumontzech (2021) : la fiche de Jean Adam Baumann donne son père Jean Baumann (v.1590) et une mère non nommée (§109). Marguerite Baumann (oct. 1668 Keskastel – 23/12/1738), épouse Charles Boppert le 04/11/1687 à Keskastel ; mère d'Odile Boppert. Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §109)."],
    pdoc=doc("baumann","marguerite"))
add("catherine-freytag", 12, "lesser", "Catherine Freytag",
    "Décaïeule maternelle (maternelle de Marguerite)",
    "vers 1634 – vers 1685 · Épouse de Jean Adam Baumann",
    facts=["Fiche sans section Parents dans la souche : négatif souche (§109). Marguerite Baumann (oct. 1668 Keskastel – 23/12/1738), épouse Charles Boppert le 04/11/1687 à Keskastel ; mère d'Odile Boppert. Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §109)."],
    pdoc=doc("baumann","marguerite"))
add("jean-baumann-1590", 13, "lesser", "Jean Baumann",
    "Undécaïeul paternel (paternel de Jean Adam)",
    "vers 1590 · Époux d'une inconnue · Dates incomplètes (souche)",
    facts=["La fiche de Jean Adam Baumann donne « Jean BAUMANN, about 1590 » pour père et « ? ? » pour mère : à confirmer sur les actes de Keskastel (§109). Jean Adam Baumann (v.1624 – 20/03/1706 Keskastel), épouse Catherine Freytag ; père de Marguerite Baumann (1668). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §109)."],
    pdoc=doc("baumann","jean+adam"))
add("mere-inconnue-jean-adam-baumann", 13, "lesser", "Mère inconnue de Jean Adam Baumann",
    "Undécaïeule paternelle (maternelle de Jean Adam)",
    "Épouse de Jean Baumann (v.1590) · Nom inconnu dans la souche",
    facts=["Père nommé sur la fiche de Jean Adam Baumann, mère affichée « ? ? » : carte d'attente (motif « mention »). Jean Adam Baumann (v.1624 – 20/03/1706 Keskastel), épouse Catherine Freytag ; père de Marguerite Baumann (1668). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §109)."],
    pdoc=doc("baumann","jean+adam"))
add("nicolas-etienne-1710", 9, "etienne", "Nicolas Étienne",
    "Ennéaïeul paternel (paternel de Antoine)",
    "vers 1710 Saint-Mihiel · Époux de Christienne Debuisson",
    facts=["Sources familiales (Jean Marie Péridon) et généalogie.com (UCGL) sur les fiches d'Antoine Étienne et Marie Françoise Jonveaux : dates « possibly/about », à confirmer sur les actes de Saint-Mihiel (§109). Antoine Étienne (poss. 1740 Saint-Mihiel – avant 1803), épouse Marie Françoise Jonveaux le 01/12/1762 à Saint-Mihiel ; père de Nicolas Étienne (1780). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §109)."],
    pdoc=doc("etienne","antoine"))
add("christienne-debuisson", 9, "etienne", "Christienne Debuisson",
    "Ennéaïeule paternelle (maternelle de Antoine)",
    "possiblement 1710 Saint-Mihiel – avant 1762 · Épouse de Nicolas Étienne",
    facts=["Antoine Étienne (poss. 1740 Saint-Mihiel – avant 1803), épouse Marie Françoise Jonveaux le 01/12/1762 à Saint-Mihiel ; père de Nicolas Étienne (1780). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §109)."],
    pdoc=doc("etienne","antoine"))
add("jean-jonvot", 9, "etienne", "Jean Jonvot",
    "Ennéaïeul maternel (paternel de Marie Françoise)",
    "possiblement 1710 Saint-Mihiel – avant 1762 · Époux de Lucie Jolicorps",
    facts=["Patronyme orthographié Jonvot sur la fiche des parents (la fille est Jonveaux) : variante conservée telle quelle (§109). Marie Françoise Jonveaux (v.1740 Saint-Mihiel – v.1803), épouse Antoine Étienne le 01/12/1762 à Saint-Mihiel ; mère de Nicolas Étienne (1780). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §109)."],
    pdoc=doc("jonveaux","marie+francoise"))
add("lucie-jolicorps", 9, "etienne", "Lucie Jolicorps",
    "Ennéaïeule maternelle (maternelle de Marie Françoise)",
    "vers 1710 Saint-Mihiel – vers 1762 · Épouse de Jean Jonvot",
    facts=["Marie Françoise Jonveaux (v.1740 Saint-Mihiel – v.1803), épouse Antoine Étienne le 01/12/1762 à Saint-Mihiel ; mère de Nicolas Étienne (1780). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §109)."],
    pdoc=doc("jonveaux","marie+francoise"))
add("jacques-jouron-1695", 9, "desoudin", "Jacques Jouron",
    "Ennéaïeul paternel (paternel de Jean)",
    "possiblement 1695 Malancourt – avant 1772 · Époux de Barbe Perottin",
    facts=["Homonyme distinct de Jacques Jouron (1768-1814) de la branche Étienne : générations et conjointes diffèrent, non fusionnés (§109). Sources familiales (Jean Marie Péridon). Jean Jouron (v.1749 Malancourt – v.1797, vigneron) épouse Barbe Renouard ; père d'Antoine Jouron (v.1777) et d'Anne Marie Antoinette Rose Jouron (v.1780). La fiche de Jean liste Antoine parmi ses enfants : fratrie confirmée (§109), mais le lien PAR d'Antoine vers Jean × Barbe n'est pas posé car le générateur impose un groupe-couple par enfant unique. Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §109)."],
    pdoc=doc("jouron","jean"))
add("barbe-perottin", 9, "desoudin", "Barbe Perottin",
    "Ennéaïeule paternelle (maternelle de Jean)",
    "possiblement 1718 Malancourt – avant 1772 · Épouse de Jacques Jouron",
    facts=["Jean Jouron (v.1749 Malancourt – v.1797, vigneron) épouse Barbe Renouard ; père d'Antoine Jouron (v.1777) et d'Anne Marie Antoinette Rose Jouron (v.1780). La fiche de Jean liste Antoine parmi ses enfants : fratrie confirmée (§109), mais le lien PAR d'Antoine vers Jean × Barbe n'est pas posé car le générateur impose un groupe-couple par enfant unique. Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §109)."],
    pdoc=doc("jouron","jean"))
add("jean-renouard-1730", 9, "desoudin", "Jean Renouard",
    "Ennéaïeul maternel (paternel de Barbe)",
    "possiblement 1730 · Époux de Marguerite Wacquant",
    facts=["ANOMALIE DE SOURCE : la fiche donne les parents « possibly 1730 » pour une fille née « about 1740 » — Geneanet signale lui-même l'incompatibilité (parents de 10 ans). Filiation conservée mais dates manifestement fausses (estimations Péridon) : rattachement à confirmer sur les actes de Malancourt (§109). Barbe Renouard (v.1740 Malancourt – avant 1797), épouse Jean Jouron ; mère d'Anne Marie Antoinette Rose Jouron (v.1780) et d'Antoine Jouron (v.1777). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §109)."],
    pdoc=doc("renouard","barbe"))
add("marguerite-wacquant", 9, "desoudin", "Marguerite Wacquant",
    "Ennéaïeule maternelle (maternelle de Barbe)",
    "possiblement 1730 · Épouse de Jean Renouard",
    facts=["Même anomalie de dates que sur la carte de Jean Renouard (voir ci-dessus). Barbe Renouard (v.1740 Malancourt – avant 1797), épouse Jean Jouron ; mère d'Anne Marie Antoinette Rose Jouron (v.1780) et d'Antoine Jouron (v.1777). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §109)."],
    pdoc=doc("renouard","barbe"))

# ---------- §110 : bandeaux vérifiés fiche par fiche (Deforge, Poulain, Mansiaux, Bourbon, Liron, Didier, Arnould, Étienne-1710, Jonvot, Rouffanche-1812) ----------
add("louis-deforge-1730", 8, "desoudin", "Louis Deforge",
    "Hexaïeul maternel (paternel de Catherine)",
    "vers 1730 Malancourt – avant 1797 · Époux de Marguerite Nicolas",
    facts=["Sources familiales (Péridon) et table des mariages de Malancourt 1677-1892 (Cercle généalogique de la Meuse) sur la fiche de Catherine Deforge. Le bandeau donne Louis Deforge (v.1700) × Marie Gérard en génération supérieure : non vérifié fiche par fiche, non intégré (§110). Catherine Deforge (v.1777 Malancourt – avant 1836), épouse Antoine Jouron le 12/01/1797 à Malancourt ; mère de Jean Baptiste Jouron (v.1807). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §110)."],
    pdoc=doc("deforge","catherine"))
add("marguerite-nicolas-1736", 8, "desoudin", "Marguerite Nicolas",
    "Hexaïeule maternelle (maternelle de Catherine)",
    "01/06/1736 Malancourt – vers 1797 · Épouse de Louis Deforge",
    facts=["Catherine Deforge (v.1777 Malancourt – avant 1836), épouse Antoine Jouron le 12/01/1797 à Malancourt ; mère de Jean Baptiste Jouron (v.1807). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §110)."],
    pdoc=doc("deforge","catherine"))
add("claude-poulain-1740", 8, "desoudin", "Claude Poulain",
    "Hexaïeul paternel (paternel de Louis Auguste)",
    "vers 1740 Malancourt · Époux de Marie Jeanne Pingard",
    facts=["Sources familiales (Péridon) et table des mariages de Malancourt sur la fiche de Louis Auguste Poulain. Louis Auguste Poulain (v.1778 – 14/09/1854 Malancourt, maçon), épouse Marie Marguerite Mansiaux le 19/05/1799 à Malancourt ; père de Lucie Poulain (v.1800). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §110)."],
    pdoc=doc("poulain","louis+auguste"))
add("marie-jeanne-pingard", 8, "desoudin", "Marie Jeanne Pingard",
    "Hexaïeule paternelle (maternelle de Louis Auguste)",
    "possiblement 1740 Malancourt · Épouse de Claude Poulain",
    facts=["Louis Auguste Poulain (v.1778 – 14/09/1854 Malancourt, maçon), épouse Marie Marguerite Mansiaux le 19/05/1799 à Malancourt ; père de Lucie Poulain (v.1800). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §110)."],
    pdoc=doc("poulain","louis+auguste"))
add("jean-manciaux-1723", 8, "desoudin", "Jean Manciaux",
    "Hexaïeul maternel (paternel de Marie Marguerite)",
    "vers 1723 Malancourt · Époux de Marguerite Arnould",
    facts=["Sources familiales (Péridon) et table des mariages de Malancourt sur la fiche de Marie Marguerite Mansiaux. Le bandeau la donne fils de Jacques Manciaux (v.1702) × Reine Désoudin (v.1690-v.1751) : non vérifié fiche par fiche, non intégré (§110). Marie Marguerite Mansiaux (v.1772 Malancourt – 28/11/1863), épouse Louis Auguste Poulain le 19/05/1799 à Malancourt ; mère de Lucie Poulain (v.1800). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §110)."],
    pdoc=doc("mansiaux","marie+marguerite"))
add("marguerite-arnould-1727", 8, "desoudin", "Marguerite Arnould",
    "Hexaïeule maternelle (maternelle de Marie Marguerite)",
    "vers 1727 Malancourt · Épouse de Jean Manciaux",
    facts=["À ne pas confondre avec les autres branches Arnould de Malancourt (Jean Arnould × Marie Anne Didier, §107/§110) : ici, l'épouse de Jean Manciaux. Sa propre filiation (le bandeau donne Martin Arnould v.1700 × ? ) reste à vérifier sur sa fiche (§110). Marie Marguerite Mansiaux (v.1772 Malancourt – 28/11/1863), épouse Louis Auguste Poulain le 19/05/1799 à Malancourt ; mère de Lucie Poulain (v.1800). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §110)."],
    pdoc=doc("mansiaux","marie+marguerite"))
add("thomas-bourbon", 9, "gandy", "Thomas Bourbon",
    "Ennéaïeul paternel (paternel de François)",
    "Aubusson (Creuse) · – 09/08/1806 · Époux de Louise Breton",
    facts=["Transcription des actes d'Aubusson 1792-1855 (gendep23) sur la fiche de François Bourbon : père « Thomas BOURBON, 09/08/1806 Aubusson » (date de décès présumée, seule date portée). François Bourbon (20/02/1790 Aubusson – 18/02/1858, maçon puis marchand et tapissier), épouse Marie Liron le 12/01/1812 à Aubusson ; père de Marie Bourbon (1820). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §110)."],
    pdoc=doc("bourbon","francois"))
add("louise-breton", 9, "gandy", "Louise Breton",
    "Ennéaïeule paternelle (maternelle de François)",
    "Épouse de Thomas Bourbon · Dates inconnues (souche)",
    facts=["François Bourbon (20/02/1790 Aubusson – 18/02/1858, maçon puis marchand et tapissier), épouse Marie Liron le 12/01/1812 à Aubusson ; père de Marie Bourbon (1820). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §110)."],
    pdoc=doc("bourbon","francois"))
add("gabriel-liron-1760", 9, "gandy", "Gabriel Liron",
    "Ennéaïeul maternel (paternel de Marie)",
    "vers 1760 · Époux de Catherine Charrière",
    facts=["Transcription des actes d'Aubusson (gendep23) sur la fiche de Marie Liron. Le bandeau donne Silvain Liron (†1806) en génération supérieure : non vérifié fiche par fiche, non intégré (§110). Marie Liron (12/04/1788 Aubusson, tapissière puis ouvrière en tapisserie), épouse François Bourbon le 12/01/1812 à Aubusson ; mère de Marie Bourbon (1820). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §110)."],
    pdoc=doc("liron","marie"))
add("catherine-charriere", 9, "gandy", "Catherine Charrière",
    "Ennéaïeule maternelle (maternelle de Marie)",
    "Épouse de Gabriel Liron · Dates inconnues (souche)",
    facts=["Marie Liron (12/04/1788 Aubusson, tapissière puis ouvrière en tapisserie), épouse François Bourbon le 12/01/1812 à Aubusson ; mère de Marie Bourbon (1820). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §110)."],
    pdoc=doc("liron","marie"))
add("henry-didier", 8, "etienne", "Henry Didier",
    "Hexaïeul maternel (paternel de Marie Anne)",
    "Malancourt · – avant 1809 · Époux de Marie Françoise Bracquemart",
    facts=["Fiche de Marie Anne Didier (mariage du 26/07/1809 à Malancourt avec Jean Arnould) : parents sans autres dates affichées. Marie Anne Didier épouse Jean Arnould le 26/07/1809 à Malancourt ; mère d'Anne Marie Louise Arnould. Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §110)."],
    pdoc=doc("didier","marie+anne"))
add("marie-francoise-bracquemart", 8, "etienne", "Marie Françoise Bracquemart",
    "Hexaïeule maternelle (maternelle de Marie Anne)",
    "Pévy (Marne) · Épouse d'Henry Didier · Dates inconnues (souche)",
    facts=["Marie Anne Didier épouse Jean Arnould le 26/07/1809 à Malancourt ; mère d'Anne Marie Louise Arnould. Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §110)."],
    pdoc=doc("didier","marie+anne"))
add("pierre-arnould-malancourt", 8, "etienne", "Pierre Arnould",
    "Hexaïeul paternel (paternel de Jean)",
    "Malancourt · Époux de Marie Jeanne Jouron · Dates inconnues (souche)",
    facts=["Fiche occurrence 1 de Jean Arnould (l'occurrence 0 est un Jean Arnould ancien, × Jeanne d'Harancy, †<1719 : homonyme écarté, §110). Le bandeau donne Pierre fils de Nicolas Arnould (<1719) × Marguerite Saintjevin : non vérifié fiche par fiche, non intégré (§110). Jean Arnould épouse Marie Anne Didier le 26/07/1809 à Malancourt ; père d'Anne Marie Louise Arnould (épouse de Jean François Blandin). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §110)."],
    pdoc=doc("arnould","jean",1))
add("marie-jeanne-jouron", 8, "etienne", "Marie Jeanne Jouron",
    "Hexaïeule paternelle (maternelle de Jean)",
    "Malancourt – avant 1809 · Épouse de Pierre Arnould",
    facts=["Une Jouron de Malancourt : son rattachement exact à la branche Jouron de cet arbre (Jean Jouron v.1749) n'est pas établi (§110). Jean Arnould épouse Marie Anne Didier le 26/07/1809 à Malancourt ; père d'Anne Marie Louise Arnould (épouse de Jean François Blandin). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §110)."],
    pdoc=doc("arnould","jean",1))
add("francois-etienne-1680", 10, "etienne", "François Étienne",
    "Octaïeul paternel (paternel de Nicolas)",
    "vers 1680 – vers 1729 · Époux de Marie Bonmarin",
    facts=["Sources familiales (Jean Marie Péridon). Fiche occurrence 1 de Nicolas Étienne : l'occurrence 0 est son petit-fils Nicolas Étienne (1780-1815, × Anne Marie Bliard), homonyme écarté (§110). Nicolas Étienne (v.1710 Saint-Mihiel), épouse Christienne Debuisson le 18/01/1729 à Saint-Mihiel ; père d'Antoine Étienne (v.1740). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §110)."],
    pdoc=doc("etienne","nicolas",1))
add("marie-bonmarin", 10, "etienne", "Marie Bonmarin",
    "Octaïeule paternelle (maternelle de Nicolas)",
    "vers 1680 – avant 1729 · Épouse de François Étienne",
    facts=["Nicolas Étienne (v.1710 Saint-Mihiel), épouse Christienne Debuisson le 18/01/1729 à Saint-Mihiel ; père d'Antoine Étienne (v.1740). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §110)."],
    pdoc=doc("etienne","nicolas",1))
add("nicolas-jonvot", 10, "etienne", "Nicolas Jonvot",
    "Octaïeul paternel (paternel de Jean)",
    "Saint-Mihiel · Époux de Barbe Husson (mariés le 17/01/1684 à Saint-Mihiel) · Dates inconnues (souche)",
    facts=["Sources familiales (Péridon) sur la fiche de Jean Jonvot. Jean Jonvot (poss. 1710 Saint-Mihiel – avant 1762) épouse Nicole Colliaux le 19/01/1723 puis Lucie Jolicorps le 18/05/1733 à Saint-Mihiel ; père de Marie Françoise Jonveaux (v.1740). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §110)."],
    pdoc=doc("jonvot","jean"))
add("barbe-husson", 10, "etienne", "Barbe Husson",
    "Octaïeule paternelle (maternelle de Jean)",
    "Épouse de Nicolas Jonvot · Dates inconnues (souche)",
    facts=["Jean Jonvot (poss. 1710 Saint-Mihiel – avant 1762) épouse Nicole Colliaux le 19/01/1723 puis Lucie Jolicorps le 18/05/1733 à Saint-Mihiel ; père de Marie Françoise Jonveaux (v.1740). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §110)."],
    pdoc=doc("jonvot","jean"))
add("leonard-rouffanche-1770", 7, "rouffanche", "Léonard Rouffanche",
    "Pentisaïeul paternel (paternel de Martial)",
    "14/04/1770 Les Grattes (Oradour-sur-Glane) – 01/03/1831 · Époux de Marguerite Roby",
    facts=["Registres d'état civil d'Oradour-sur-Glane et Javerdat (AD87) sur la fiche de Martial Rouffanche (occurrence 5, Sosa 26). Les occurrences 0 à 4 du prénom Martial sont des homonymes (1857, 1868, 1883, 1802, 1790) : non fusionnés (§110). Martial Rouffanche (12/07/1812 Les Grattes, Oradour-sur-Glane – 26/09/1870, cultivateur) épouse Marie Maneix le 08/01/1840 à Javerdat puis Marie Nougier le 25/01/1853 à Javerdat ; père de Marie Rouffanche (1854) de la branche Nougier. Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §110)."],
    pdoc=doc("rouffanche","martial",5))
add("marguerite-roby", 7, "rouffanche", "Marguerite Roby",
    "Pentisaïeule paternelle (maternelle de Martial)",
    "vers 1779 Oradour-sur-Glane – 09/08/1844 · Épouse de Léonard Rouffanche",
    facts=["Martial Rouffanche (12/07/1812 Les Grattes, Oradour-sur-Glane – 26/09/1870, cultivateur) épouse Marie Maneix le 08/01/1840 à Javerdat puis Marie Nougier le 25/01/1853 à Javerdat ; père de Marie Rouffanche (1854) de la branche Nougier. Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §110)."],
    pdoc=doc("rouffanche","martial",5))

# ---------- §111 : Deforge-2 (Louis v.1700 × Marie Gérard) ----------
add("louis-deforge-1700", 9, "desoudin", "Louis Deforge",
    "Ennéaïeul paternel (paternel de Louis)",
    "vers 1700 Malancourt – avant 1757 · Époux de Marie Gérard",
    facts=["Sources familiales (Péridon) et table des mariages de Malancourt sur la fiche de Louis Deforge (v.1730). Le bandeau donne Jean Deforge × Marguerite Didier et Jean Gérard × Jeanne Millet en génération supérieure : non vérifiés fiche par fiche, non intégrés (§111). Louis Deforge (v.1730 Malancourt – avant 1797), épouse Marguerite Nicolas le 10/05/1757 à Malancourt ; père de Catherine Deforge (v.1777). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §111)."],
    pdoc=doc("deforge","louis"))
add("marie-gerard", 9, "desoudin", "Marie Gérard",
    "Ennéaïeule paternelle (maternelle de Louis)",
    "Malancourt – avant 1757 · Épouse de Louis Deforge",
    facts=["Louis Deforge (v.1730 Malancourt – avant 1797), épouse Marguerite Nicolas le 10/05/1757 à Malancourt ; père de Catherine Deforge (v.1777). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §111)."],
    pdoc=doc("deforge","louis"))

# ---------- §113 : ratissage souche — Gendreau, Nicolas/Houllier, Deforge, Gérard, Arnould ×2, Manciaux, Bourbon, Liron, Didier, Bracquemart ----------
add("francois-gendreau-1772", 8, "jeandrot", "François Gendreau",
    "Hexaïeul paternel (paternel de Pierre)",
    "15/08/1772 Bajouve (Saint-Julien-Puy-Lavèze) – 29/10/1817 Saint-Julien-Puy-Lavèze · Époux de Françoise Pautry",
    facts=["Registres d'état civil de Saint-Julien-Puy-Lavèze et Bourg-Lastic (AD63) sur la fiche de Pierre Gendreau (occurrence 1 ; l'occurrence 0 est son frère Pierre, né le 02/02/1818 : homonyme fraternel écarté). Sa propre fiche confirme ses parents Mathieu Gendreau (v.1712 Saint-Germain-près-Herment – 07/09/1772 Bajouve, trois semaines après sa naissance) et Jeanne Vazeilles (03/03/1740 – <1813) : intégrés §114. Pierre Gendreau (28/11/1813 Saint-Julien-Puy-Lavèze, cultivateur) épouse Marie Prunevielle le 20/11/1839 à Bourg-Lastic ; père de François Gendraud (1846). Orthographe fluctuante Gendreau/Gendraud/Jandraud chez les enfants. Fiche occurrence 1 retrouvée §113 après les échecs « gendraud » (homonyme de 1783) et « gendrau » (§107). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §113)."],
    pdoc=doc("gendreau","pierre",1))
add("francoise-pautry", 8, "jeandrot", "Françoise Pautry",
    "Hexaïeule paternelle (maternelle de Pierre)",
    "10/08/1787 Saint-Julien-Puy-Lavèze · Épouse de François Gendreau",
    facts=["Sa propre fiche la donne fille de Jean Poty (v.1759–<1813 ; nom orthographié « Poty » sur son acte de naissance) et d'Anne Pelissier (21/04/1770) : intégrés §114. Dates telles que lues sur les fiches (mère née en 1770 pour une fille née en 1787) : à confirmer par les actes. Pierre Gendreau (28/11/1813 Saint-Julien-Puy-Lavèze, cultivateur) épouse Marie Prunevielle le 20/11/1839 à Bourg-Lastic ; père de François Gendraud (1846). Orthographe fluctuante Gendreau/Gendraud/Jandraud chez les enfants. Fiche occurrence 1 retrouvée §113 après les échecs « gendraud » (homonyme de 1783) et « gendrau » (§107). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §113)."],
    pdoc=doc("gendreau","pierre",1))
add("louis-nicolas-1706", 9, "desoudin", "Louis Nicolas",
    "Ennéaïeul maternel (paternel de Marguerite)",
    "1706 Malancourt – 1757 Malancourt · Époux de Marguerite Houllier",
    facts=["Sources familiales (Péridon) et table des mariages de Malancourt sur la fiche de Marguerite Nicolas. Sa propre fiche confirme ses parents Jean Nicolas (1680 – 22/01/1732) et Marguerite Camus (1680–1733) : intégrés §114. À ne pas confondre avec l'autre Jean Nicolas de Malancourt, époux de Jeanne Millet (†<1719), père de Geneviève Nicolas : homonymie documentée, aucun lien entre les deux couples (§114). Marguerite Nicolas (06/01/1736 Malancourt – vers 1797), épouse Louis Deforge le 10/05/1757 à Malancourt ; mère de Catherine Deforge (v.1777). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §113)."],
    pdoc=doc("nicolas","marguerite"))
add("marguerite-houllier", 9, "desoudin", "Marguerite Houllier",
    "Ennéaïeule maternelle (maternelle de Marguerite)",
    "vers 1705 Malancourt – vers 1757 Malancourt · Épouse de Louis Nicolas",
    facts=["Marguerite Nicolas (06/01/1736 Malancourt – vers 1797), épouse Louis Deforge le 10/05/1757 à Malancourt ; mère de Catherine Deforge (v.1777). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §113)."],
    pdoc=doc("nicolas","marguerite"))
add("jean-deforge-malancourt", 10, "desoudin", "Jean Deforge",
    "Octaïeul paternel (paternel de Louis)",
    "Malancourt · Époux de Marguerite Didier · Dates inconnues (souche)",
    facts=["Fiche propre (× Marguerite Didier, père de Louis v.1700) sans section Parents : négatif souche pour sa propre filiation (§113). Louis Deforge (v.1700 Malancourt – avant 1757) épouse Marie Gérard ; père de Louis Deforge (v.1730). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §113)."],
    pdoc=doc("deforge","louis"))
add("marguerite-didier", 10, "desoudin", "Marguerite Didier",
    "Octaïeule paternelle (maternelle de Louis)",
    "Malancourt – avant 1721 · Épouse de Jean Deforge",
    facts=["Patronyme Didier de Malancourt : parenté avec Henry Didier (branche §110) non établie, non fusionnée (§113). Louis Deforge (v.1700 Malancourt – avant 1757) épouse Marie Gérard ; père de Louis Deforge (v.1730). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §113)."],
    pdoc=doc("deforge","louis"))
add("jean-gerard-malancourt", 10, "desoudin", "Jean Gérard",
    "Octaïeul maternel (paternel de Marie)",
    "Malancourt – avant 1721 · Époux de Jeanne Millet",
    facts=["Fiche propre sans section Parents : souche de la branche Gérard de Malancourt (§113). À ne pas confondre avec Marie Schmitt, née Gérard, de l'arbre AHL (§111) : homonymie déjà écartée. Marie Gérard (Malancourt – avant 1757) épouse Louis Deforge (v.1700) ; mère de Louis Deforge (v.1730). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §113)."],
    pdoc=doc("gerard","jean"))
add("jeanne-millet", 10, "desoudin", "Jeanne Millet",
    "Octaïeule maternelle (maternelle de Marie)",
    "Malancourt – avant 1721 · Épouse de Jean Gérard",
    facts=["Marie Gérard (Malancourt – avant 1757) épouse Louis Deforge (v.1700) ; mère de Louis Deforge (v.1730). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §113)."],
    pdoc=doc("gerard","jean"))
add("martin-arnould", 9, "desoudin", "Martin Arnould",
    "Ennéaïeul maternel (paternel de Marguerite)",
    "vers 1700 Malancourt – avant 1751 · Époux de Geneviève Nicolas",
    facts=["Sources familiales (Péridon) et table des mariages de Malancourt sur la fiche de Marguerite Arnould. Sa propre fiche (mariage le 30/01/1719 avec Geneviève Nicolas, maître d'école) confirme ses parents Jean Arnould (†<1719) et Jeanne d'Harancy : intégrés §114. Sa belle-mère Jeanne Millet, épouse de Jean Nicolas, n'est pas confondue avec la Jeanne Millet épouse de Jean Gérard (§113) : identité des deux femmes non établie, aucun lien posé (§114). Marguerite Arnould (v.1727 Malancourt), épouse Jean Manciaux le 16/11/1751 à Malancourt ; mère de Marie Marguerite Mansiaux (1772). Marraine de Marguerite Désoudin en 1745. Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §113)."],
    pdoc=doc("arnould","marguerite"))
add("genevieve-nicolas", 9, "desoudin", "Geneviève Nicolas",
    "Ennéaïeule maternelle (maternelle de Marguerite)",
    "Malancourt – avant 1751 · Épouse de Martin Arnould",
    facts=["Le bandeau la donne fille de Jean Nicolas (†<1719) × Jeanne Millet : non vérifié fiche par fiche, non intégré (§113). Marguerite Arnould (v.1727 Malancourt), épouse Jean Manciaux le 16/11/1751 à Malancourt ; mère de Marie Marguerite Mansiaux (1772). Marraine de Marguerite Désoudin en 1745. Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §113).", "Fiche propre lue §154 : Parents confirmés Jean Nicolas (†<1719) × Jeanne Millet (†<1719). Lien non posé (1 groupe = 1 enfant) : Jeanne Millet déjà en arbre comme épouse de Jean Gérard via Marie Gérard (§113) ; identité des deux Jeanne Millet de la source (× Nicolas †<1719 / × Gérard †<1721) incertaine — fusion non posée."],
    pdoc=doc("arnould","marguerite"))
add("jacques-manciaux-1702", 9, "desoudin", "Jacques Manciaux",
    "Ennéaïeul paternel (paternel de Jean)",
    "vers 1702 Malancourt – 09/09/1742 Malancourt · Époux de Reine Désoudin",
    facts=["Sources familiales (Péridon) et table des mariages de Malancourt sur la fiche de Jean Manciaux (orthographe Manciaux). Le Jean Mansiaux (1777–1857) servi sous l'autre orthographe est un homonyme écarté (§113). La propre fiche de Robert Manciaux (v.1665 – 30/08/1737, marchand huillier) × Jeanne Regnault (v.1660–v.1739) liste Jacques (v.1702) parmi ses enfants : intégrés §114. Jean Manciaux (v.1723 Malancourt) épouse Marguerite Arnould le 16/11/1751 à Malancourt ; père de Marie Marguerite Mansiaux (1772). Orthographe Manciaux (parents) / Mansiaux (fille). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §113)."],
    pdoc=doc("manciaux","jean"))
add("reine-desoudin", 9, "desoudin", "Reine Désoudin",
    "Ennéaïeule paternelle (maternelle de Jean)",
    "vers 1690 Malancourt – vers 1751 Malancourt · Épouse de Jacques Manciaux",
    facts=["Patronyme Désoudin de Malancourt : un lien avec la branche Désoudin de cet arbre (François Désoudin, père de Jean Désoudin) est possible mais non établi — aucune identité posée (§113). Jean Manciaux (v.1723 Malancourt) épouse Marguerite Arnould le 16/11/1751 à Malancourt ; père de Marie Marguerite Mansiaux (1772). Orthographe Manciaux (parents) / Mansiaux (fille). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §113)."],
    pdoc=doc("manciaux","jean"))
add("gilbert-bourbon", 10, "gandy", "Gilbert Bourbon",
    "Octaïeul paternel (paternel de Thomas)",
    "Aubusson (Creuse) · Époux de Valérie Mondeneix · Dates inconnues (souche)",
    facts=["Publication Heredis fagenea (2020) citée sur la fiche de Thomas Bourbon. Sa propre fiche (mariage le 26/02/1728 avec Marguerite Brisebois à Saint-Quentin-la-Chabanne) donne ses parents Jean Bourbon (†<1734) et Anne Couturas (†<1734) et son fils Gilbert : chaîne complète intégrée §114. Thomas Bourbon (Aubusson – 09/08/1806), épouse Louise Breton le 01/12/1781 à Aubusson ; père de François Bourbon (1790). (Date rectifiée §113 : 09/08/1806 lue sur sa propre fiche ; nos cartes lisaient 08/09.) Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §113)."],
    pdoc=doc("bourbon","thomas"))
add("valerie-mondeneix", 10, "gandy", "Valérie Mondeneix",
    "Octaïeule paternelle (maternelle de Thomas)",
    "Épouse de Gilbert Bourbon · Dates inconnues (souche)",
    facts=["Thomas Bourbon (Aubusson – 09/08/1806), épouse Louise Breton le 01/12/1781 à Aubusson ; père de François Bourbon (1790). (Date rectifiée §113 : 09/08/1806 lue sur sa propre fiche ; nos cartes lisaient 08/09.) Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §113)."],
    pdoc=doc("bourbon","thomas"))
add("silvain-liron", 10, "gandy", "Silvain Liron",
    "Octaïeul paternel (paternel de Gabriel)",
    "Aubusson (Creuse) – 25/11/1806 · Époux de Josèphe Soutier",
    facts=["La fiche de Jean-Louis Liron (× Henriette Sommitté) liste Silvain (†1806) parmi ses enfants : couple intégré §114 (sa propre fiche n'affiche aucun parent). Gabriel Liron (v.1760, tapissier à Aubusson), épouse Catherine Charrière ; père de Marie Liron (1788). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §113)."],
    pdoc=doc("liron","gabriel"))
add("josephe-soutier", 10, "gandy", "Josèphe Soutier",
    "Octaïeule paternelle (maternelle de Gabriel)",
    "18/10/1730 Aubusson – 25/08/1803 Aubusson · Épouse de Silvain Liron",
    facts=["Gabriel Liron (v.1760, tapissier à Aubusson), épouse Catherine Charrière ; père de Marie Liron (1788). Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §113)."],
    pdoc=doc("liron","gabriel"))
add("jacques-didier-malancourt", 9, "etienne", "Jacques Didier",
    "Ennéaïeul paternel (paternel de Henry)",
    "Malancourt · Époux de Marie Jeanne François · Dates inconnues (souche)",
    facts=["Sa propre fiche (mariage le 17/02/1746 avec Marie Jeanne François) confirme ses parents Louis Didier et Anne Noël : intégrés §114. Les Noël de l'arbre AHL (Élise Élizabeth Noël, 1827–1915, épouse Pierson, Moselle) sont une souche distincte (§114). Henry Didier (Malancourt – avant 1809) épouse Marie Françoise Bracquemart le 06/02/1775 à Malancourt ; père de Marie Anne Didier. Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §113)."],
    pdoc=doc("didier","henry"))
add("marie-jeanne-francois", 9, "etienne", "Marie Jeanne François",
    "Ennéaïeule paternelle (maternelle de Henry)",
    "Malancourt · Épouse de Jacques Didier · Dates inconnues (souche)",
    facts=["Sa propre fiche confirme ses parents Nicolas François (†<1746) et Hélène Charpentier (†<1746) : intégrés §114. (« Charpentier » dans l'arbre AHL est la profession du bûcheron Georges Bleichner, pas un patronyme : aucun lien.) Henry Didier (Malancourt – avant 1809) épouse Marie Françoise Bracquemart le 06/02/1775 à Malancourt ; père de Marie Anne Didier. Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §113)."],
    pdoc=doc("didier","henry"))
add("nicolas-arnould-1719", 9, "etienne", "Nicolas Arnould",
    "Ennéaïeul paternel (paternel de Pierre)",
    "avant 1719 Malancourt · Époux de Marguerite Saintjevin · Dates incomplètes (souche)",
    facts=["Sa propre fiche (occurrence 1 ; l'occurrence 0 est Nicolas Arnould, v.1760, né à Paris, homonyme écarté) confirme ses parents Pierre Arnould (†<1749) et Jeanne Mouton (†<1719) : intégrés §114. Pierre Arnould (Malancourt) épouse Marie Jeanne Jouron le 12/01/1779 à Malancourt ; père de Jean Arnould. Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §113)."],
    pdoc=doc("arnould","pierre"))
add("marguerite-saintjevin", 9, "etienne", "Marguerite Saintjevin",
    "Ennéaïeule paternelle (maternelle de Pierre)",
    "Malancourt · Épouse de Nicolas Arnould · Dates inconnues (souche)",
    facts=["Pierre Arnould (Malancourt) épouse Marie Jeanne Jouron le 12/01/1779 à Malancourt ; père de Jean Arnould. Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §113)."],
    pdoc=doc("arnould","pierre"))
add("nicolas-bracquemart", 9, "etienne", "Nicolas Bracquemart",
    "Ennéaïeul maternel (paternel de Marie Françoise)",
    "Époux d'Anne Verton · Dates inconnues (souche)",
    facts=["Marie Françoise Bracquemart (Pévy, Marne), épouse Henry Didier le 06/02/1775 à Malancourt ; mère de Marie Anne Didier. Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §113)."],
    pdoc=doc("bracquemart","marie+francoise"))
add("anne-verton", 9, "etienne", "Anne Verton",
    "Ennéaïeule maternelle (maternelle de Marie Françoise)",
    "Épouse de Nicolas Bracquemart · Dates inconnues (souche)",
    facts=["Marie Françoise Bracquemart (Pévy, Marne), épouse Henry Didier le 06/02/1775 à Malancourt ; mère de Marie Anne Didier. Source : arbre jacquesmarly (fiche de l'enfant, section Parents, vérifiée §113)."],
    pdoc=doc("bracquemart","marie+francoise"))

# ---------- §114 : bandeaux amont vérifiés fiche par fiche — Nicolas/Camus, Arnould ×2, Manciaux, Désoudin, Didier, François, Houllier, Gendreau ×2, Bourbon (chaîne), Liron, Depontrené, Deconte ----------
add("jean-nicolas-1680", 10, "desoudin", "Jean Nicolas",
    "Octaïeul (père de Louis Nicolas)",
    "1680 Malancourt – 22/01/1732 Malancourt · Époux de Marguerite Camus",
    facts=["Fiche propre de Louis Nicolas (manouvrier) : section Parents lue §114. À ne pas confondre avec Jean Nicolas (†<1719), époux de Jeanne Millet, père de Geneviève Nicolas : deux Jean Nicolas de Malancourt, homonymie documentée. Louis Nicolas (1706–1757, manouvrier) épouse Marguerite Houllier le 19/02/1732 à Malancourt ; père de Marguerite Nicolas (1736). Source : arbre jacquesmarly (vérifié fiche par fiche §114)."],
    pdoc=doc("nicolas","louis"))
add("marguerite-camus-1680", 10, "desoudin", "Marguerite Camus",
    "Octaïeule (mère de Louis Nicolas)",
    "1680 Malancourt – 1733 Malancourt · Épouse de Jean Nicolas",
    facts=["Louis Nicolas (1706–1757, manouvrier) épouse Marguerite Houllier le 19/02/1732 à Malancourt ; père de Marguerite Nicolas (1736). Source : arbre jacquesmarly (vérifié fiche par fiche §114)."],
    pdoc=doc("nicolas","louis"))
add("jean-arnould-1719", 10, "desoudin", "Jean Arnould",
    "Octaïeul (père de Martin Arnould)",
    "Malancourt – avant 1719 · Époux de Jeanne d'Harancy",
    facts=["Fiche propre de Martin Arnould (maître d'école, mariage le 30/01/1719) : section Parents lue §114. Aucun autre enfant de ce couple n'est intégré (§114). Martin Arnould (v.1700 Malancourt – avant 1751, maître d'école) épouse Geneviève Nicolas le 30/01/1719 à Malancourt ; père de Marguerite Arnould (v.1727). Source : arbre jacquesmarly (vérifié fiche par fiche §114)."],
    pdoc=doc("arnould","martin"))
add("jeanne-dharancy", 10, "desoudin", "Jeanne d'Harancy",
    "Octaïeule (mère de Martin Arnould)",
    "Malancourt · Épouse de Jean Arnould · Dates inconnues (souche)",
    facts=["Martin Arnould (v.1700 Malancourt – avant 1751, maître d'école) épouse Geneviève Nicolas le 30/01/1719 à Malancourt ; père de Marguerite Arnould (v.1727). Source : arbre jacquesmarly (vérifié fiche par fiche §114)."],
    pdoc=doc("arnould","martin"))
add("robert-manciaux-1665", 10, "desoudin", "Robert Manciaux",
    "Octaïeul (père de Jacques Manciaux)",
    "vers 1665 Malancourt – 30/08/1737 Malancourt · Marchand huillier · Époux de Jeanne Regnault",
    facts=["Sources familiales (Péridon) sur sa propre fiche. Jacques Manciaux (v.1702–09/09/1742) épouse Reine Désoudin le 27/04/1723 à Malancourt ; père de Jean Manciaux (v.1723). Source : arbre jacquesmarly (vérifié fiche par fiche §114)."],
    pdoc=doc("manciaux","jacques"))
add("jeanne-regnault-1660", 10, "desoudin", "Jeanne Regnault",
    "Octaïeule (mère de Jacques Manciaux)",
    "vers 1660 Malancourt – vers 1739 Malancourt · Épouse de Robert Manciaux",
    facts=["Jacques Manciaux (v.1702–09/09/1742) épouse Reine Désoudin le 27/04/1723 à Malancourt ; père de Jean Manciaux (v.1723). Source : arbre jacquesmarly (vérifié fiche par fiche §114)."],
    pdoc=doc("manciaux","jacques"))
add("nicolas-desoudin-1670", 10, "desoudin", "Nicolas Désoudin",
    "Octaïeul (père de Reine Désoudin)",
    "vers 1670 Malancourt – avant 1718 Malancourt · Époux de Barbe Blaise",
    facts=["À ne pas confondre avec Nicolas Désoudin (1803–1876), homonyme servi par défaut (§114). Reine Désoudin (v.1690–v.1751) épouse Jacques Manciaux le 27/04/1723 ; mère de Jean Manciaux. Sa fratrie (Nicolas v.1706, François v.1711) figure au bandeau de sa fiche : non intégrée faute de fiche propre lue (§115). Source : arbre jacquesmarly (vérifié fiche par fiche §114)."],
    pdoc=doc("desoudin","reine"))
add("barbe-blaise-1674", 10, "desoudin", "Barbe Blaise",
    "Octaïeule (mère de Reine Désoudin)",
    "vers 1674 Malancourt – 13/08/1723 Malancourt · Épouse de Nicolas Désoudin",
    facts=["Reine Désoudin (v.1690–v.1751) épouse Jacques Manciaux le 27/04/1723 ; mère de Jean Manciaux. Sa fratrie (Nicolas v.1706, François v.1711) figure au bandeau de sa fiche : non intégrée faute de fiche propre lue (§115). Source : arbre jacquesmarly (vérifié fiche par fiche §114)."],
    pdoc=doc("desoudin","reine"))
add("louis-didier-malancourt", 10, "etienne", "Louis Didier",
    "Octaïeul (père de Jacques Didier)",
    "Malancourt · Époux d'Anne Noël · Dates inconnues (souche)",
    facts=["Les Noël de l'arbre AHL (Élise Élizabeth Noël 1827–1915, épouse Pierson ; Nicolas Noël †1845) sont une souche mosellane distincte de cette Anne Noël de Malancourt : croisement §114 négatif. Jacques Didier (Malancourt) épouse Marie Jeanne François le 17/02/1746 à Malancourt ; père de Henry Didier. Source : arbre jacquesmarly (vérifié fiche par fiche §114)."],
    pdoc=doc("didier","jacques"))
add("anne-noel-malancourt", 10, "etienne", "Anne Noël",
    "Octaïeule (mère de Jacques Didier)",
    "Malancourt · Épouse de Louis Didier · Dates inconnues (souche)",
    facts=["Jacques Didier (Malancourt) épouse Marie Jeanne François le 17/02/1746 à Malancourt ; père de Henry Didier. Source : arbre jacquesmarly (vérifié fiche par fiche §114)."],
    pdoc=doc("didier","jacques"))
add("nicolas-francois-malancourt", 10, "etienne", "Nicolas François",
    "Octaïeul (père de Marie Jeanne François)",
    "Malancourt – avant 1746 · Époux d'Hélène Charpentier",
    facts=["« Charpentier » dans l'arbre AHL est la profession (bûcheron et charpentier) de Georges Bleichner, pas un patronyme : aucun lien (§114). Marie Jeanne François (Malancourt) épouse Jacques Didier le 17/02/1746 à Malancourt ; mère de Henry Didier. Source : arbre jacquesmarly (vérifié fiche par fiche §114)."],
    pdoc=doc("francois","marie+jeanne"))
add("helene-charpentier-malancourt", 10, "etienne", "Hélène Charpentier",
    "Octaïeule (mère de Marie Jeanne François)",
    "Malancourt – avant 1746 · Épouse de Nicolas François",
    facts=["Marie Jeanne François (Malancourt) épouse Jacques Didier le 17/02/1746 à Malancourt ; mère de Henry Didier. Source : arbre jacquesmarly (vérifié fiche par fiche §114)."],
    pdoc=doc("francois","marie+jeanne"))
add("louis-houllier-1680", 10, "desoudin", "Louis Houllier",
    "Octaïeul (père de Marguerite Houllier)",
    "vers 1680 Malancourt · Époux de Barbe Saintjevin · Dates incomplètes (souche)",
    facts=["Le bandeau de Marguerite Houllier donne Pierre Houllier en génération supérieure (père de Louis) : non vérifié fiche par fiche, non intégré (§114). Marguerite Houllier (v.1705–v.1757) épouse Louis Nicolas le 19/02/1732 à Malancourt ; mère de Marguerite Nicolas (1736). Source : arbre jacquesmarly (vérifié fiche par fiche §114)."],
    pdoc=doc("houllier","marguerite"))
add("barbe-saintjevin-malancourt", 10, "desoudin", "Barbe Saintjevin",
    "Octaïeule (mère de Marguerite Houllier)",
    "Malancourt – 21/08/1738 Malancourt · Épouse de Louis Houllier",
    facts=["À ne pas confondre avec Marguerite Saintjevin, épouse de Nicolas Arnould (§113) : même patronyme malancourtois, parenté non établie. Marguerite Houllier (v.1705–v.1757) épouse Louis Nicolas le 19/02/1732 à Malancourt ; mère de Marguerite Nicolas (1736). Source : arbre jacquesmarly (vérifié fiche par fiche §114)."],
    pdoc=doc("houllier","marguerite"))
add("pierre-arnould-1749", 10, "etienne", "Pierre Arnould",
    "Octaïeul (père de Nicolas Arnould)",
    "Malancourt – avant 1749 · Époux de Jeanne Mouton",
    facts=["Fiche occurrence 1 de Nicolas Arnould lue §114 (l'occurrence 0, Nicolas v.1760 né à Paris, est un homonyme écarté). Nicolas Arnould (avant 1719 Malancourt) épouse Marguerite Saintjevin le 27/11/1749 à Malancourt ; père de Pierre Arnould. (La fiche écrit « before 1719 » pour sa naissance comme pour celle de sa mère : formulation de la souche conservée.) Source : arbre jacquesmarly (vérifié fiche par fiche §114)."],
    pdoc=doc("arnould","nicolas",1))
add("jeanne-mouton-malancourt", 10, "etienne", "Jeanne Mouton",
    "Octaïeule (mère de Nicolas Arnould)",
    "Malancourt – avant 1719 · Épouse de Pierre Arnould",
    facts=["Nicolas Arnould (avant 1719 Malancourt) épouse Marguerite Saintjevin le 27/11/1749 à Malancourt ; père de Pierre Arnould. (La fiche écrit « before 1719 » pour sa naissance comme pour celle de sa mère : formulation de la souche conservée.) Source : arbre jacquesmarly (vérifié fiche par fiche §114)."],
    pdoc=doc("arnould","nicolas",1))
add("mathieu-gendreau-1712", 9, "jeandrot", "Mathieu Gendreau",
    "Ennéaïeul (père de François Gendreau)",
    "vers 1712 Saint-Germain-près-Herment – 07/09/1772 Bajouve · Époux de Jeanne Vazeilles",
    facts=["Registres AD63 cités sur la fiche de François Gendreau. François Gendreau (15/08/1772 Bajouve – 29/10/1817), cultivateur, épouse Françoise Pautry le 01/03/1813 à Saint-Julien-Puy-Lavèze ; père de Pierre (1813), Pierre (1814) et Pierre (1818) — trois fils prénommés Pierre, aucunement fusionnés. Source : arbre jacquesmarly (vérifié fiche par fiche §114)."],
    pdoc=doc("gendreau","francois"))
add("jeanne-vazeilles-1740", 9, "jeandrot", "Jeanne Vazeilles",
    "Ennéaïeule (mère de François Gendreau)",
    "03/03/1740 Saint-Julien-près-Herment – avant 1813 · Épouse de Mathieu Gendreau",
    facts=["François Gendreau (15/08/1772 Bajouve – 29/10/1817), cultivateur, épouse Françoise Pautry le 01/03/1813 à Saint-Julien-Puy-Lavèze ; père de Pierre (1813), Pierre (1814) et Pierre (1818) — trois fils prénommés Pierre, aucunement fusionnés. Source : arbre jacquesmarly (vérifié fiche par fiche §114)."],
    pdoc=doc("gendreau","francois"))
add("jean-poty-1759", 9, "jeandrot", "Jean Poty",
    "Ennéaïeul (père de Françoise Pautry)",
    "vers 1759 – avant 1813 · Époux d'Anne Pelissier (orthographe Poty sur l'acte de naissance de sa fille)",
    facts=["Registre des baptêmes de Saint-Julien-Puy-Lavèze (AD63) sur la fiche de Françoise Pautry. Françoise Pautry (10/08/1787), cultivatrice, épouse François Gendreau le 01/03/1813 ; mère de Pierre Gendreau (1813). Source : arbre jacquesmarly (vérifié fiche par fiche §114)."],
    pdoc=doc("pautry","francoise"))
add("anne-pelissier-1770", 9, "jeandrot", "Anne Pelissier",
    "Ennéaïeule (mère de Françoise Pautry)",
    "21/04/1770 Saint-Julien-Puy-Lavèze (AD63) · Épouse de Jean Poty",
    facts=["Dates telles que lues sur les fiches (née en 1770, mère d'une fille née en 1787) : à confirmer par les actes (§114). Françoise Pautry (10/08/1787), cultivatrice, épouse François Gendreau le 01/03/1813 ; mère de Pierre Gendreau (1813). Source : arbre jacquesmarly (vérifié fiche par fiche §114)."],
    pdoc=doc("pautry","francoise"))
add("joseph-bourbon-1708", 11, "gandy", "Joseph Bourbon",
    "Ennéaïeul (père de Gilbert Bourbon)",
    "29/07/1708 Aubusson · Époux de Marguerite Brisebois (mariés le 26/02/1728 à Saint-Quentin-la-Chabanne)",
    facts=["Publication Heredis fagenea (2018) sur sa propre fiche. Chaîne intégrée §114 : ses parents Jean Bourbon et Anne Couturas sont ajoutés au même paragraphe. Gilbert Bourbon (Aubusson), fils de Joseph Bourbon et Marguerite Brisebois ; père de Thomas Bourbon. Source : arbre jacquesmarly (vérifié fiche par fiche §114)."],
    pdoc=doc("bourbon","gilbert"))
add("marguerite-brisebois-1710", 11, "gandy", "Marguerite Brisebois",
    "Ennéaïeule (mère de Gilbert Bourbon)",
    "1710 Mérinchal · Épouse de Joseph Bourbon",
    facts=["Gilbert Bourbon (Aubusson), fils de Joseph Bourbon et Marguerite Brisebois ; père de Thomas Bourbon. Source : arbre jacquesmarly (vérifié fiche par fiche §114)."],
    pdoc=doc("bourbon","gilbert"))
add("jean-bourbon-1734", 12, "gandy", "Jean Bourbon",
    "Décaïeul (père de Joseph Bourbon)",
    "Aubusson – avant 1734 · Époux d'Anne Couturas",
    facts=["Section Parents de la fiche de Joseph Bourbon (données fagenea) : lue §114. Joseph Bourbon (29/07/1708 Aubusson) épouse Marguerite Brisebois le 26/02/1728 à Saint-Quentin-la-Chabanne ; père de Gilbert Bourbon. Source : arbre jacquesmarly (vérifié fiche par fiche §114)."],
    pdoc=doc("bourbon","joseph"))
add("anne-couturas", 12, "gandy", "Anne Couturas",
    "Décaïeule (mère de Joseph Bourbon)",
    "Aubusson – avant 1734 · Épouse de Jean Bourbon",
    facts=["Joseph Bourbon (29/07/1708 Aubusson) épouse Marguerite Brisebois le 26/02/1728 à Saint-Quentin-la-Chabanne ; père de Gilbert Bourbon. Source : arbre jacquesmarly (vérifié fiche par fiche §114)."],
    pdoc=doc("bourbon","joseph"))
add("jean-louis-liron", 11, "gandy", "Jean-Louis Liron",
    "Ennéaïeul (père de Silvain Liron)",
    "Aubusson · Époux d'Henriette Sommitté · Dates inconnues (souche)",
    facts=["Publication jacquesd47 (2025) : sa propre fiche liste Silvain (†1806) parmi ses enfants. La fiche de Silvain n'affiche aucun parent : le lien repose sur la fiche du père (§114). Silvain Liron (Aubusson – 25/11/1806, maréchal) épouse Josèphe Soutier ; père de Gabriel Liron (v.1760). Source : arbre jacquesmarly (vérifié fiche par fiche §114)."],
    pdoc=doc("liron","jean+louis"))
add("henriette-sommitte", 11, "gandy", "Henriette Sommitté",
    "Ennéaïeule (mère de Silvain Liron)",
    "Épouse de Jean-Louis Liron · Dates inconnues (souche)",
    facts=["Silvain Liron (Aubusson – 25/11/1806, maréchal) épouse Josèphe Soutier ; père de Gabriel Liron (v.1760). Source : arbre jacquesmarly (vérifié fiche par fiche §114)."],
    pdoc=doc("liron","jean+louis"))
add("jean-baptiste-depontrene-1782", 6, "malet", "Jean Baptiste Depontrené",
    "Quadrisaïeul (père de Joséphine Émilie Depontrené)",
    "11/05/1782 Belloy-sur-Somme – 21/08/1836 Belloy-sur-Somme · Époux de Thérèse Opportune Carbonnier",
    facts=["Fiche propre de Joséphine (tisseuse, déclarée par son père) : section Parents lue §114. Joséphine Émilie Depontrené (12/09/1819 Belloy-sur-Somme – 27/08/1892), tisseuse/fileuse, épouse Charles-François Malet le 14/05/1839 à Belloy-sur-Somme ; mère d'Ulysse Arcade Malet (1856) et de ses frères et sœurs. Source : arbre jacquesmarly (vérifié fiche par fiche §114)."],
    pdoc=doc("depontrene","josephine+emilie"))
add("therese-opportune-carbonnier-1779", 6, "malet", "Thérèse Opportune Carbonnier",
    "Quadrisaïeule (mère de Joséphine Émilie Depontrené)",
    "21/09/1779 Belloy-sur-Somme – 12/11/1821 Belloy-sur-Somme · Épouse de Jean Baptiste Depontrené",
    facts=["Geneanet signale sur la fiche de Joséphine des naissances d'enfants « trop rapprochées » (Zéphir Silvin) : anomalie conservée, non harmonisée (§114). Joséphine Émilie Depontrené (12/09/1819 Belloy-sur-Somme – 27/08/1892), tisseuse/fileuse, épouse Charles-François Malet le 14/05/1839 à Belloy-sur-Somme ; mère d'Ulysse Arcade Malet (1856) et de ses frères et sœurs. Source : arbre jacquesmarly (vérifié fiche par fiche §114)."],
    pdoc=doc("depontrene","josephine+emilie"))
add("jean-deconte", 13, "petit", "Jean Deconte",
    "Undécaïeul (père de Gérard Leconte ou Deconte)",
    "Hollande (lieu tel quel dans la fiche) · Époux de Marie (nom inconnu) · Dates inconnues",
    facts=["Données importées le 22/10/2021 depuis la publication benoitrapenne, sans acte cité : filiation fragile, intégrée avec réserve expresse (§114). Retrouvé §114 sous le nom composé « Leconte ou Deconte », après les échecs sous « leconte » seul. Gérard Leconte ou Deconte épouse Claudine Bardin le 19/03/1697 à Bar-le-Duc ; père de Jean Jacques Lecompte. Source : arbre jacquesmarly (vérifié fiche par fiche §114)."],
    pdoc=doc("leconte+ou+deconte","gerard"))
add("marie-inconnue-deconte", 13, "petit", "Marie (nom inconnu)",
    "Undécaïeule (mère de Gérard Leconte ou Deconte)",
    "Hollande (lieu tel quel) · Épouse de Jean Deconte · Dates inconnues",
    facts=["La fiche écrit « Marie XXXF » : prénom Marie, patronyme inconnu. Carte « nom inconnu » sur le modèle des autres inconnus de cet arbre (§114). Gérard Leconte ou Deconte épouse Claudine Bardin le 19/03/1697 à Bar-le-Duc ; père de Jean Jacques Lecompte. Source : arbre jacquesmarly (vérifié fiche par fiche §114)."],
    pdoc=doc("leconte+ou+deconte","gerard"))

# ---------- §115 : génération 7 ratissée — Désoudin, Houllier, Jouron, Pallaudeau/Tarrier, Roby, Terlaud, Viard, Rouffanche, Nougier ----------
add("nicolas-desoudin-1706", 9, "desoudin", "Nicolas Désoudin",
    "Ennéaïeul (père de François Désoudin)",
    "vers 1706 Malancourt – 28/06/1795 Malancourt · Époux de Nicolle Nicolas",
    facts=["Fiche propre de François Désoudin (24/12/1735, manouvrier/mouillier) : section Parents lue §115. Nicolas (v.1706) est le fils de Nicolas Désoudin (v.1670) × Barbe Blaise, déjà dans l'arbre (§114) — mais leur groupe est lié à Reine Désoudin (contrainte 1 enfant/groupe du générateur) : ce lien n'est pas posé, le fait est consigné ici. François Désoudin (24/12/1735 Malancourt – 28/01/1791), manouvrier puis mouillier, épouse Anne Mélinette le 08/01/1759 à Malancourt ; père de Jean Désoudin (1774) et d'Élisabeth Désoudin (1768, lien non posé : le groupe François × Anne est lié à Jean). Source : arbre jacquesmarly (vérifié fiche par fiche §115).", "Fiche propre oc=1 lue §154 (défaut = homonyme 1803–1876 écarté) : Parents confirmés Nicolas Désoudin (?1670–<1718) × Barbe Blaise — déjà en arbre via Reine Désoudin (§113). Lien non posé (1 groupe = 1 enfant), fratrie documentée."],
    pdoc=doc("desoudin","francois"))
add("nicolle-nicolas-1711", 9, "desoudin", "Nicolle Nicolas",
    "Ennéaïeule (mère de François Désoudin)",
    "1711 Malancourt – avant 1773 Malancourt · Épouse de Nicolas Désoudin",
    facts=["Le bandeau de la fiche de François Désoudin la donne fille de Jean Nicolas (1680–1732) × Marguerite Camus, déjà dans l'arbre (§114) — groupe lié à Louis Nicolas : lien non posé (même contrainte), fait consigné ici. Nicolle Nicolas n'est pas confondue avec Geneviève Nicolas (§114). François Désoudin (24/12/1735 Malancourt – 28/01/1791), manouvrier puis mouillier, épouse Anne Mélinette le 08/01/1759 à Malancourt ; père de Jean Désoudin (1774) et d'Élisabeth Désoudin (1768, lien non posé : le groupe François × Anne est lié à Jean). Source : arbre jacquesmarly (vérifié fiche par fiche §115).", "Fiche propre lue §154 : Parents confirmés Jean Nicolas (1680–1732) × Marguerite Camus (1680–1733) — déjà en arbre via Louis Nicolas (§113). Lien non posé (1 groupe = 1 enfant), fratrie documentée."],
    pdoc=doc("desoudin","francois"))
add("pierre-houllier", 11, "desoudin", "Pierre Houllier",
    "Ennéaïeul (père de Louis Houllier)",
    "Malancourt · Époux de ? (nom inconnu) · Dates inconnues (souche)",
    facts=["Fiche propre de Louis Houllier (manouvrier) : section Parents lue §115 — Pierre Houllier comme père, mère « ? ? ». Le bandeau qui faisait de Barbe Saintjevin la mère de Louis est trompeur : Barbe Saintjevin est l'épouse de Louis (§114), sa mère reste inconnue. Louis Houllier (v.1680 Malancourt, manouvrier) épouse Barbe Saintjevin ; père de Marguerite Houllier (v.1705). Source : arbre jacquesmarly (vérifié fiche par fiche §115)."],
    pdoc=doc("houllier","louis"))
add("mere-inconnue-houllier", 11, "desoudin", "Mère inconnue de Louis Houllier",
    "Ennéaïeule (mère de Louis Houllier)",
    "Dates et nom inconnus (souche)",
    facts=["Carte « nom inconnu » sur le modèle des autres inconnus de cet arbre (§115). Louis Houllier (v.1680 Malancourt, manouvrier) épouse Barbe Saintjevin ; père de Marguerite Houllier (v.1705). Source : arbre jacquesmarly (vérifié fiche par fiche §115)."],
    pdoc=doc("houllier","louis"))
add("jacques-jouron-1743", 8, "etienne", "Jacques Jouron",
    "Hexaïeul (père de Jacques Jouron)",
    "14/07/1743 Malancourt – avant 1802 Malancourt · Époux de Marie Labbé",
    facts=["Fiche propre de Jacques Jouron (19/09/1768, ménetrier) : section Parents lue §115. Le bandeau donne Jacques Jouron (v.1715) × Marguerite Regnauld en génération supérieure : non vérifié fiche par fiche, non intégré (§115). Jacques Jouron (19/09/1768 Malancourt – 12/04/1814, ménetrier) épouse Élisabeth Désoudin le 10/10/1802 à Malancourt ; père d'Anne Jouron (1803). Source : arbre jacquesmarly (vérifié fiche par fiche §115)."],
    pdoc=doc("jouron","jacques"))
add("marie-labbe", 8, "etienne", "Marie Labbé",
    "Hexaïeule (mère de Jacques Jouron)",
    "vers 1740 Malancourt – avant 1787 Malancourt · Épouse de Jacques Jouron",
    facts=["Le bandeau la donne fille de Nicolas Labbé × Anne Lahausse : non vérifié fiche par fiche, non intégré (§115). Jacques Jouron (19/09/1768 Malancourt – 12/04/1814, ménetrier) épouse Élisabeth Désoudin le 10/10/1802 à Malancourt ; père d'Anne Jouron (1803). Source : arbre jacquesmarly (vérifié fiche par fiche §115)."],
    pdoc=doc("jouron","jacques"))
add("etienne-paleaudeau-1769", 8, "jeandrot", "Étienne Paleaudeau",
    "Hexaïeul (père de Jean Pallaudeau)",
    "29/11/1769 Empeau (Saint-Médard) – 06/03/1864 Empeau · Époux d'Anthoinette Maumy",
    facts=["Registres d'état civil de Saint-Médard (AD23) sur la fiche de Jean Pallaudeau. Orthographe Paleaudeau (père) / Pallaudeau (fils) conservée. Geneanet signale sur cette fiche des témoins avant naissance / après décès : anomalies conservées (§115). Jean Pallaudeau (12/08/1808 Saint-Médard – 24/05/1882, maçon puis tailleur de pierre) épouse Marguerite Tarrier (contrat le 14/02/1837 à Aubusson), puis Marguerite Filloux en 1843 ; père de Marie Pallaudeau (1838). Source : arbre jacquesmarly (vérifié fiche par fiche §115)."],
    pdoc=doc("pallaudeau","jean"))
add("anthoinette-maumy-1771", 8, "jeandrot", "Anthoinette Maumy",
    "Hexaïeule (mère de Jean Pallaudeau)",
    "02/11/1771 Empeau (Saint-Médard) – 23/08/1811 Empeau · Épouse d'Étienne Paleaudeau",
    facts=["Jean Pallaudeau (12/08/1808 Saint-Médard – 24/05/1882, maçon puis tailleur de pierre) épouse Marguerite Tarrier (contrat le 14/02/1837 à Aubusson), puis Marguerite Filloux en 1843 ; père de Marie Pallaudeau (1838). Source : arbre jacquesmarly (vérifié fiche par fiche §115)."],
    pdoc=doc("pallaudeau","jean"))
add("pere-inconnu-tarrier", 8, "jeandrot", "Père inconnu de Marguerite Tarrier",
    "Hexaïeul (père de Marguerite Tarrier)",
    "Nom inconnu · Fiche : « ? ? »",
    facts=["Marguerite Tarrier est notée « Enfant naturel » sur sa fiche propre (contrat de mariage du 14/02/1837, Saint-Médard, AD23) : père « ? ? », seule sa mère Marie Tarrier est nommée. Carte « nom inconnu » sur le modèle des autres inconnus de cet arbre (§115). Marguerite Tarrier (16/03/1810 Plagne, Saint-Médard – 01/07/1840 Empeau), enfant naturel de Marie Tarrier, épouse Jean Pallaudeau (contrat 14/02/1837) ; mère de Marie Pallaudeau (1838) et François Pallaudeau (1840). Source : arbre jacquesmarly (vérifié fiche par fiche §115)."],
    pdoc=doc("tarrier","marguerite"))
add("marie-tarrier-1775", 8, "jeandrot", "Marie Tarrier",
    "Hexaïeule (mère de Marguerite Tarrier)",
    "vers 1775 · Mère de Marguerite Tarrier (enfant naturel)",
    facts=["Le bandeau de Marguerite Tarrier donne Marie fille de François Tarrier (v.1746–1796) × Marie Maureau (v.1751–1813) : non vérifié fiche par fiche, non intégré (§116). Marguerite Tarrier (16/03/1810 Plagne, Saint-Médard – 01/07/1840 Empeau), enfant naturel de Marie Tarrier, épouse Jean Pallaudeau (contrat 14/02/1837) ; mère de Marie Pallaudeau (1838) et François Pallaudeau (1840). Source : arbre jacquesmarly (vérifié fiche par fiche §115)."],
    pdoc=doc("tarrier","marguerite"))
add("francois-robit", 8, "rouffanche", "François Robit",
    "Hexaïeul (père de Marguerite Roby)",
    "Oradour-sur-Glane (Haute-Vienne) · Époux de Marguerite Marlieu · Dates inconnues (souche)",
    facts=["Fiche propre de Marguerite Roby : section Parents lue §115 ; François Robit y est « le père de la mariée » sur l'acte de mariage du 21/05/1798. Orthographe Robit/Roby/Robi (sur l'acte de naissance de Martial) conservée. Marguerite Roby/Robit (v.1779 Oradour-sur-Glane – 09/08/1844) épouse Léonard Rouffanche le 21/05/1798 à Oradour-sur-Glane ; mère de Martial Rouffanche (1812). Source : arbre jacquesmarly (vérifié fiche par fiche §115)."],
    pdoc=doc("roby","marguerite"))
add("marguerite-marlieu", 8, "rouffanche", "Marguerite Marlieu",
    "Hexaïeule (mère de Marguerite Roby)",
    "Oradour-sur-Glane – avant 1798 · Épouse de François Robit",
    facts=["Marguerite Roby/Robit (v.1779 Oradour-sur-Glane – 09/08/1844) épouse Léonard Rouffanche le 21/05/1798 à Oradour-sur-Glane ; mère de Martial Rouffanche (1812). Source : arbre jacquesmarly (vérifié fiche par fiche §115)."],
    pdoc=doc("roby","marguerite"))
add("francois-terlaud", 8, "rouffanche", "François Terlaud",
    "Hexaïeul (père de Françoise Terlaud)",
    "Saint-Junien (Haute-Vienne) · Époux de Marie Barathaud · Dates inconnues (souche)",
    facts=["Fiche propre de Françoise Terlaud (07/06/1791 Saint-Junien) : section Parents lue §115. Anomalie à confirmer : sur son acte de mariage (15/09/1807), le même François Terlaud est dit « oncle de l'épouse » — homonymie père/oncle possible dans la souche (§115). Françoise Terlaud (07/06/1791 Saint-Junien – 06/05/1851 Javerdat) épouse Pierre Nougier le 15/09/1807 à Saint-Junien ; mère de Léonard Nougier (v.1817). Source : arbre jacquesmarly (vérifié fiche par fiche §115)."],
    pdoc=doc("terlaud","francoise"))
add("marie-barathaud", 8, "rouffanche", "Marie Barathaud",
    "Hexaïeule (mère de Françoise Terlaud)",
    "Épouse de François Terlaud · Dates inconnues (souche)",
    facts=["Françoise Terlaud (07/06/1791 Saint-Junien – 06/05/1851 Javerdat) épouse Pierre Nougier le 15/09/1807 à Saint-Junien ; mère de Léonard Nougier (v.1817). Source : arbre jacquesmarly (vérifié fiche par fiche §115)."],
    pdoc=doc("terlaud","francoise"))
add("francois-viard-1730", 8, "desoudin", "François Viard",
    "Hexaïeul (père de Hélène Viard)",
    "vers 1730 Malancourt – avant 1797 Malancourt · Époux d'Elisabeth Mathias",
    facts=["Fiche propre d'Hélène Viard (v.1765 Malancourt) : section Parents lue §115. Dates « possibly 1730 » de la souche conservées telles quelles. Le bandeau donne François fils de Nicolas Viard × Anne Ruet : non vérifié fiche par fiche, non intégré (§115). Hélène Viard (v.1765 Malancourt – v.1830), propriétaire, épouse Nicolas Arnould le 23/03/1797 à Malancourt ; mère de Marie Louise Arnould (1804). Source : arbre jacquesmarly (vérifié fiche par fiche §115)."],
    pdoc=doc("viard","helene"))
add("elisabeth-mathias-1730", 8, "desoudin", "Elisabeth Mathias",
    "Hexaïeule (mère de Hélène Viard)",
    "vers 1730 Malancourt · Épouse de François Viard",
    facts=["Elisabeth Mathias (patronyme Mathias) n'est pas confondue avec Mathias Leibrock (§115). Hélène Viard (v.1765 Malancourt – v.1830), propriétaire, épouse Nicolas Arnould le 23/03/1797 à Malancourt ; mère de Marie Louise Arnould (1804). Source : arbre jacquesmarly (vérifié fiche par fiche §115)."],
    pdoc=doc("viard","helene"))
add("anthoine-roufanche", 8, "rouffanche", "Anthoine Roufanche",
    "Hexaïeul (père de Léonard Rouffanche)",
    "Oradour-sur-Glane – avant 1798 · Époux de Marguerite Grand",
    facts=["Fiche occurrence 3 de Léonard Rouffanche lue §115 (occurrences 0, 1, 2 = Léonard 1886, Léonard 1878, Léonard v.1840 : homonymes écartés). Orthographe Roufanche (un seul « f ») sur la fiche du père, conservée. Léonard Rouffanche (14/04/1770 Les Grattes, Oradour-sur-Glane – 01/03/1831, sabotier/propriétaire) épouse Marguerite Roby le 21/05/1798 à Oradour-sur-Glane ; père de Martial Rouffanche (1812). Source : arbre jacquesmarly (vérifié fiche par fiche §115)."],
    pdoc=doc("rouffanche","leonard",3))
add("marguerite-grand", 8, "rouffanche", "Marguerite Grand",
    "Hexaïeule (mère de Léonard Rouffanche)",
    "Épouse d'Anthoine Roufanche · Dates inconnues (souche)",
    facts=["« Grand » dans l'arbre AHL est l'adjectif/prénom usuel, pas ce patronyme haut-viennois : aucun lien (§115). Léonard Rouffanche (14/04/1770 Les Grattes, Oradour-sur-Glane – 01/03/1831, sabotier/propriétaire) épouse Marguerite Roby le 21/05/1798 à Oradour-sur-Glane ; père de Martial Rouffanche (1812). Source : arbre jacquesmarly (vérifié fiche par fiche §115)."],
    pdoc=doc("rouffanche","leonard",3))
add("pierre-nougier-pere", 8, "rouffanche", "Pierre Nougier",
    "Hexaïeul (père de Pierre Nougier)",
    "Javerdat (Haute-Vienne) – avant 1807 · Époux de Marie Boyer",
    facts=["Fiche propre de Pierre Nougier fils (05/05/1786 Javerdat, laboureur) : section Parents lue §115. Homonymie père/fils Pierre Nougier documentée (ids distincts), aucunement fusionnés. Pierre Nougier (05/05/1786 Javerdat – 21/05/1844 Lascaux, laboureur) épouse Françoise Terlaud le 15/09/1807 à Saint-Junien ; père de Léonard Nougier (v.1817). Source : arbre jacquesmarly (vérifié fiche par fiche §115)."],
    pdoc=doc("nougier","pierre"))
add("marie-boyer-1743", 8, "rouffanche", "Marie Boyer",
    "Hexaïeule (mère de Pierre Nougier)",
    "15/11/1743 Veyrac – 24/01/1794 Lascaux (Javerdat) · Épouse de Pierre Nougier",
    facts=["Pierre Nougier (05/05/1786 Javerdat – 21/05/1844 Lascaux, laboureur) épouse Françoise Terlaud le 15/09/1807 à Saint-Junien ; père de Léonard Nougier (v.1817). Source : arbre jacquesmarly (vérifié fiche par fiche §115)."],
    pdoc=doc("nougier","pierre"))

# ---------- §116 : Dupontroné/Patte résolus, Tarrier, Jouron ×2 + Labbé, Viard (chaîne) ----------
add("nicolas-dupontrone-1777", 7, "malet", "Nicolas Dupontroné",
    "Pentisaïeul (père de Eugène Nicolas Dupontroné)",
    "18/07/1777 Belloy-sur-Somme · Époux de Marie Honorine Parfaite Dubois",
    facts=["Fiche propre d'Eugène Nicolas Dupontroné (tisseur, 29/06/1827 Belloy) : section Parents lue §116 (registres AD80, films 1761679/1740921). Orthographe Dupontroné (fiche) / Dupontroncé (nos cartes §108) conservée. Retrouve §116 sous « dupontrone » sans c, après quatre échecs. Eugène Nicolas Dupontroné (29/06/1827 Belloy-sur-Somme, tisseur) épouse Victoire Aglaé Trophine Patte le 26/04/1847 à Courcelles-sous-Moyencourt ; père de Sylvie Victoire Aglaé Dupontroné (1849). Source : arbre jacquesmarly (vérifié fiche par fiche §116)."],
    pdoc=doc("dupontrone","eugene+nicolas"))
add("marie-honorine-dubois-1790", 7, "malet", "Marie Honorine Parfaite Dubois",
    "Pentisaïeule (mère de Eugène Nicolas Dupontroné)",
    "22/02/1790 Belloy-sur-Somme · Épouse de Nicolas Dupontroné",
    facts=["Eugène Nicolas Dupontroné (29/06/1827 Belloy-sur-Somme, tisseur) épouse Victoire Aglaé Trophine Patte le 26/04/1847 à Courcelles-sous-Moyencourt ; père de Sylvie Victoire Aglaé Dupontroné (1849). Source : arbre jacquesmarly (vérifié fiche par fiche §116)."],
    pdoc=doc("dupontrone","eugene+nicolas"))
add("pierre-leonard-patte-1784", 7, "malet", "Pierre Léonard Patte",
    "Pentisaïeul (père de Victoire Aglaé Trophine Patte)",
    "10/04/1784 Courcelles-sous-Moyencourt – avant 1866 Courcelles-sous-Moyencourt · Époux de Marie Anne Cécile Crimont",
    facts=["Fiche propre de Victoire Aglaé Trophine Patte (tisseuse, 18/12/1826) : section Parents lue §116 (registre AD80 1793-1836, film 1740920). Retrouvée sous son nom complet à trois prénoms, après échecs sous « victoire » seul. Victoire Aglaé Trophine Patte (18/12/1826 Courcelles-sous-Moyencourt – 07/07/1866 Belloy-sur-Somme, tisseuse/journalière) épouse Eugène Nicolas Dupontroné le 26/04/1847 ; mère de Sylvie Victoire Aglaé Dupontroné (1849). Source : arbre jacquesmarly (vérifié fiche par fiche §116)."],
    pdoc=doc("patte","victoire+aglae+trophine"))
add("marie-anne-cecile-crimont-1792", 7, "malet", "Marie Anne Cécile Crimont",
    "Pentisaïeule (mère de Victoire Aglaé Trophine Patte)",
    "24/02/1792 Courcelles-sous-Moyencourt – avant 1866 Belloy-sur-Somme · Épouse de Pierre Léonard Patte",
    facts=["Victoire Aglaé Trophine Patte (18/12/1826 Courcelles-sous-Moyencourt – 07/07/1866 Belloy-sur-Somme, tisseuse/journalière) épouse Eugène Nicolas Dupontroné le 26/04/1847 ; mère de Sylvie Victoire Aglaé Dupontroné (1849). Source : arbre jacquesmarly (vérifié fiche par fiche §116)."],
    pdoc=doc("patte","victoire+aglae+trophine"))
add("francois-tarrier-1746", 9, "jeandrot", "François Tarrier",
    "Ennéaïeul (père de Marie Tarrier)",
    "vers 1746 – 20/06/1796 Vallière (Creuse) · Époux de Marie Maureau",
    facts=["Fiche propre de Marie Tarrier (occurrence 1 ; l'occurrence 0 est sa sœur Marie, 1792, épouse Mondon) : section Parents lue §116. Le bandeau donne François fils d'Antoine Tarrier (v.1710) × Marguerite Dutrone : non vérifié fiche par fiche, non intégré (§116). Marie Tarrier (v.1775, servante/ménagère à Plagne, Saint-Médard), non mariée, mère naturelle de Marguerite Tarrier (1810) ; tante (contrat du 14/02/1837) qui l'institue héritière. Source : arbre jacquesmarly (vérifié fiche par fiche §116)."],
    pdoc=doc("tarrier","marie",1))
add("marie-maureau-1751", 9, "jeandrot", "Marie Maureau",
    "Ennéaïeule (mère de Marie Tarrier)",
    "vers 1751 – 29/01/1813 Plagne (Saint-Médard) · Épouse de François Tarrier",
    facts=["Le bandeau la donne fille de Michel Maureau × Marie Verrier : non vérifié fiche par fiche, non intégré (§116). Marie Tarrier (v.1775, servante/ménagère à Plagne, Saint-Médard), non mariée, mère naturelle de Marguerite Tarrier (1810) ; tante (contrat du 14/02/1837) qui l'institue héritière. Source : arbre jacquesmarly (vérifié fiche par fiche §116)."],
    pdoc=doc("tarrier","marie",1))
add("jacques-jouron-1715", 9, "etienne", "Jacques Jouron",
    "Ennéaïeul (père de Jacques Jouron)",
    "vers 1715 Malancourt – vers 1768 Malancourt · Époux de Marguerite Regnauld",
    facts=["Fiche propre de Jacques Jouron (14/07/1743, occurrence 2) : section Parents lue §116. Le bandeau donne Jacques (v.1715) fils de Jean Jouron (v.1680–1736) × Nicole Regnauld : non vérifié fiche par fiche, non intégré (§117). À ne pas confondre avec Jacques Jouron (v.1695), son contemporain malancourtois (§116, couple 5). Jacques Jouron (14/07/1743 Malancourt – avant 1802) épouse Marie Labbé le 11/01/1768, puis Marguerite Foureaux en 1787 ; père de Jacques Jouron (1768). Source : arbre jacquesmarly (vérifié fiche par fiche §116)."],
    pdoc=doc("jouron","jacques",2))
add("marguerite-regnauld-1720", 9, "etienne", "Marguerite Regnauld",
    "Ennéaïeule (mère de Jacques Jouron)",
    "vers 1720 Malancourt – vers 1768 Malancourt · Épouse de Jacques Jouron",
    facts=["Le bandeau la donne fille de Jean Regnauld (v.1695) × Anne Guillaume : non vérifié fiche par fiche, non intégré (§116). Orthographe Regnauld (un seul t) conservée. Jacques Jouron (14/07/1743 Malancourt – avant 1802) épouse Marie Labbé le 11/01/1768, puis Marguerite Foureaux en 1787 ; père de Jacques Jouron (1768). Source : arbre jacquesmarly (vérifié fiche par fiche §116)."],
    pdoc=doc("jouron","jacques",2))
add("pierre-jouron-1675", 10, "desoudin", "Pierre Jouron",
    "Octaïeul (père de Jacques Jouron)",
    "vers 1675 Malancourt – vers 1745 Malancourt · Charpentier · Époux d'Anne Aymée",
    facts=["Fiche propre de Jacques Jouron (v.1695, occurrence 1 ; mariages 18/01/1742 avec Barbe Perottin) : section Parents lue §116. Dates « possibly » de la souche conservées telles quelles. Jacques Jouron (v.1695 Malancourt – avant 1772, charpentier) épouse Barbe Perottin le 18/01/1742 à Malancourt ; père de Jean Jouron (v.1749). Personne distincte de Jacques Jouron (v.1715) : les deux lignes Jouron de Malancourt ne sont pas fusionnées (§116). Source : arbre jacquesmarly (vérifié fiche par fiche §116)."],
    pdoc=doc("jouron","jacques",1))
add("anne-aymee-1675", 10, "desoudin", "Anne Aymée",
    "Octaïeule (mère de Jacques Jouron)",
    "vers 1675 Malancourt – vers 1745 Malancourt · Épouse de Pierre Jouron",
    facts=["Jacques Jouron (v.1695 Malancourt – avant 1772, charpentier) épouse Barbe Perottin le 18/01/1742 à Malancourt ; père de Jean Jouron (v.1749). Personne distincte de Jacques Jouron (v.1715) : les deux lignes Jouron de Malancourt ne sont pas fusionnées (§116). Source : arbre jacquesmarly (vérifié fiche par fiche §116)."],
    pdoc=doc("jouron","jacques",1))
add("nicolas-labbe-1710", 9, "etienne", "Nicolas Labbé",
    "Ennéaïeul (père de Marie Labbé)",
    "vers 1710 Malancourt · Époux d'Anne Lahausse · Dates incomplètes (souche)",
    facts=["Fiche propre de Marie Labbé : section Parents lue §116. Le bandeau donne Nicolas fils d'un Nicolas Labbé (†<1758) × Jeanne Harmand : non vérifié fiche par fiche, non intégré (§116). Marie Labbé (v.1740 Malancourt – avant 1787) épouse Jacques Jouron le 11/01/1768 à Malancourt ; mère de Jacques Jouron (1768). Source : arbre jacquesmarly (vérifié fiche par fiche §116)."],
    pdoc=doc("labbe","marie"))
add("anne-lahausse-1710", 9, "etienne", "Anne Lahausse",
    "Ennéaïeule (mère de Marie Labbé)",
    "vers 1710 Malancourt · Épouse de Nicolas Labbé · Dates incomplètes (souche)",
    facts=["Le bandeau la donne fille de Pierre Lahausse (†<1745) × Hélène Mauchausse : non vérifié fiche par fiche, non intégré (§116). Marie Labbé (v.1740 Malancourt – avant 1787) épouse Jacques Jouron le 11/01/1768 à Malancourt ; mère de Jacques Jouron (1768). Source : arbre jacquesmarly (vérifié fiche par fiche §116)."],
    pdoc=doc("labbe","marie"))
add("nicolas-viard-1690", 9, "desoudin", "Nicolas Viard",
    "Ennéaïeul (père de François Viard)",
    "vers 1690 Malancourt · Époux d'Anne Ruet (mariés le 09/02/1719 à Malancourt) · Dates incomplètes (souche)",
    facts=["Fiche propre de Nicolas Viard : liste François (v.1730) parmi ses enfants, et la fiche d'Hélène Viard le donne comme père de François, époux d'Elisabeth Mathias (§115) : chaîne lue §116. Ses parents Pierre Viard × Madeleine Varin sont intégrés au même paragraphe (§116, couple 8). François Viard (v.1730 Malancourt – avant 1797) épouse Elisabeth Mathias ; père d'Hélène Viard (v.1765). Source : arbre jacquesmarly (vérifié fiche par fiche §116)."],
    pdoc=doc("viard","nicolas"))
add("anne-ruet-1690", 9, "desoudin", "Anne Ruet",
    "Ennéaïeule (mère de François Viard)",
    "vers 1690 Malancourt – avant 1754 Malancourt · Épouse de Nicolas Viard",
    facts=["François Viard (v.1730 Malancourt – avant 1797) épouse Elisabeth Mathias ; père d'Hélène Viard (v.1765). Source : arbre jacquesmarly (vérifié fiche par fiche §116)."],
    pdoc=doc("viard","nicolas"))
add("pierre-viard-malancourt", 10, "desoudin", "Pierre Viard",
    "Octaïeul (père de Nicolas Viard)",
    "Malancourt · Époux de Madeleine Varin · Dates inconnues (souche)",
    facts=["Fiche propre de Nicolas Viard (v.1690) : section Parents lue §116 (sources Péridon, table des mariages de Savonnières AD55). Nicolas Viard (v.1690 Malancourt) épouse Anne Ruet le 09/02/1719 à Malancourt ; père de François Viard (v.1730). Source : arbre jacquesmarly (vérifié fiche par fiche §116)."],
    pdoc=doc("viard","nicolas"))
add("madeleine-varin-malancourt", 10, "desoudin", "Madeleine Varin",
    "Octaïeule (mère de Nicolas Viard)",
    "Malancourt – avant 1719 · Épouse de Pierre Viard",
    facts=["Nicolas Viard (v.1690 Malancourt) épouse Anne Ruet le 09/02/1719 à Malancourt ; père de François Viard (v.1730). Source : arbre jacquesmarly (vérifié fiche par fiche §116)."],
    pdoc=doc("viard","nicolas"))

# ---------- §117 : ratissage génération 8 + bandeaux §116 (Jouron 1680, Regnauld, Perottin, Labbé, Lahausse, Tarrier, Maureau) ----------
add("jean-melinette-1700", 9, "desoudin", "Jean Mélinette",
    "Ennéaïeul (père de Anne Mélinette)",
    "vers 1700 Malancourt – vers 1759 Malancourt · Époux de Marie Charpentier",
    facts=["Fiche propre d'Anne Mélinette (v.1737, épouse de François Désoudin le 08/01/1759) : section Parents lue §117. Le bandeau donne Jean fils d'un Jean Mélinette × Nicole Mauclair : non intégré (§118). Anne Mélinette (v.1737 Malancourt – 30/10/1792 Malancourt) épouse François Désoudin le 08/01/1759 à Malancourt. Source : arbre jacquesmarly (vérifié fiche par fiche §117)."],
    pdoc=doc("melinette","anne"))
add("marie-charpentier-1700", 9, "desoudin", "Marie Charpentier",
    "Ennéaïeule (mère de Anne Mélinette)",
    "vers 1700 Malancourt – vers 1759 Malancourt · Épouse de Jean Mélinette",
    facts=["Le bandeau la donne fille de François Charpentier × Reine Pierson (†<1724) : non intégré (§118). Anne avait une sœur, Marie Méllinette (bandeau). Anne Mélinette (v.1737 Malancourt – 30/10/1792 Malancourt) épouse François Désoudin le 08/01/1759 à Malancourt. Source : arbre jacquesmarly (vérifié fiche par fiche §117)."],
    pdoc=doc("melinette","anne"))
add("michel-bacaud-1764", 9, "gandy", "Michel Bacaud",
    "Ennéaïeul (père de François Bacaud)",
    "01/11/1764 Aubusson (Creuse) · Époux de Marie Langlois",
    facts=["Fiche propre de François Bacaud (cordonnier, 23/03/1788 Aubusson) : section Parents lue §117. François Bacaud (23/03/1788 Aubusson, cordonnier) épouse Marie Tabard le 13/12/1809 à Aubusson ; père d'Anne Bacaud (1824). Source : arbre jacquesmarly (vérifié fiche par fiche §117)."],
    pdoc=doc("bacaud","francois"))
add("marie-langlois", 9, "gandy", "Marie Langlois",
    "Ennéaïeule (mère de François Bacaud)",
    "avant 1802 · Épouse de Michel Bacaud · Dates incomplètes (souche)",
    facts=["François Bacaud (23/03/1788 Aubusson, cordonnier) épouse Marie Tabard le 13/12/1809 à Aubusson ; père d'Anne Bacaud (1824). Source : arbre jacquesmarly (vérifié fiche par fiche §117)."],
    pdoc=doc("bacaud","francois"))
add("leonard-tabard", 9, "gandy", "Léonard Tabard",
    "Ennéaïeul (père de Marie Tabard)",
    "Aubusson (Creuse) – 24/02/1785 Aubusson · Époux d'Antoinette Nadalon",
    facts=["Fiche propre de Marie Tabard (v.1785) : section Parents lue §117. Naissance « vers 1785 » l'année du décès du père (24/02/1785) : enfant posthume possible, dates approximatives conservées telles quelles. Marie Tabard (v.1785 Aubusson) épouse François Bacaud le 13/12/1809 à Aubusson ; mère d'Anne Bacaud (1824). Source : arbre jacquesmarly (vérifié fiche par fiche §117)."],
    pdoc=doc("tabard","marie"))
add("antoinette-nadalon", 9, "gandy", "Antoinette Nadalon",
    "Ennéaïeule (mère de Marie Tabard)",
    "Épouse de Léonard Tabard · Dates inconnues (souche)",
    facts=["Marie Tabard (v.1785 Aubusson) épouse François Bacaud le 13/12/1809 à Aubusson ; mère d'Anne Bacaud (1824). Source : arbre jacquesmarly (vérifié fiche par fiche §117)."],
    pdoc=doc("tabard","marie"))
add("francois-rousseau-lachaussee", 9, "malet", "François Rousseau",
    "Ennéaïeul (père de Geneviève Rousseau)",
    "Lachaussée-de-Picquigny (Somme) · Époux de Marie Françoise Horville · Dates inconnues (souche)",
    facts=["Fiche propre de Geneviève Rousseau (29/08/1702 Lachaussée) : section Parents lue §117 (registre AD80, film 1741396). Geneviève Rousseau (29/08/1702 Lachaussée-de-Picquigny – 02/07/1766 même lieu) épouse Claude Mallet le 24/02/1732. Source : arbre jacquesmarly (vérifié fiche par fiche §117)."],
    pdoc=doc("rousseau","genevieve"))
add("marie-francoise-horville", 9, "malet", "Marie Françoise Horville",
    "Ennéaïeule (mère de Geneviève Rousseau)",
    "vers 1681 Lachaussée-de-Picquigny – 07/10/1713 Lachaussée-de-Picquigny · Épouse de François Rousseau",
    facts=["Geneviève Rousseau (29/08/1702 Lachaussée-de-Picquigny – 02/07/1766 même lieu) épouse Claude Mallet le 24/02/1732. Source : arbre jacquesmarly (vérifié fiche par fiche §117)."],
    pdoc=doc("rousseau","genevieve"))
add("jean-verdier-1755", 9, "jeandrot", "Jean Verdier",
    "Ennéaïeul (père de Jeanne Verdier)",
    "10/08/1755 Bourg-Lastic (Puy-de-Dôme) – 31/07/1830 Bourg-Lastic · Époux de Marie Tronche",
    facts=["Fiche propre de Jeanne Verdier (v.1781, épouse de Mathieu Prunevielle) : section Parents lue §117 (registre AD63, Bourg-Lastic). Jeanne Verdier (v.1781 – 23/02/1815 Bourg-Lastic) épouse Mathieu Prunevielle le 17/02/1806 à Bourg-Lastic ; mère de Marie Prunevielle (1809). Source : arbre jacquesmarly (vérifié fiche par fiche §117)."],
    pdoc=doc("verdier","jeanne"))
add("marie-tronche", 9, "jeandrot", "Marie Tronche",
    "Ennéaïeule (mère de Jeanne Verdier)",
    "vers 30/10/1757 Bourg-Lastic – 08/04/1816 Bourg-Lastic · Épouse de Jean Verdier",
    facts=["Jeanne Verdier (v.1781 – 23/02/1815 Bourg-Lastic) épouse Mathieu Prunevielle le 17/02/1806 à Bourg-Lastic ; mère de Marie Prunevielle (1809). Source : arbre jacquesmarly (vérifié fiche par fiche §117)."],
    pdoc=doc("verdier","jeanne"))
add("francois-kualussek", 9, "gandy", "François Kualussek",
    "Ennéaïeul (père de Marie Kalousset)",
    "Aubusson (Creuse) · Époux d'Anne Marguerite Tanty · Dates inconnues (souche)",
    facts=["Fiche propre de Marie Kalousset (24/03/1799 Aubusson, tailleuse) : section Parents lue §117. Patronyme du père écrit Kualussek sur la fiche ; celui de la fille varie selon les actes (voir la note de sa carte). Marie Kalousset (24/03/1799 Aubusson – 17/03/1864 Aubusson, tailleuse d'habit) épouse Léger Gandy le 23/02/1819 ; orthographes Kallosseck (1825), Kalossek (1833) et KALOSSECK (1841) sur les actes de ses enfants. Source : arbre jacquesmarly (vérifié fiche par fiche §117)."],
    pdoc=doc("kalousset","marie"))
add("anne-marguerite-tanty", 9, "gandy", "Anne Marguerite Tanty",
    "Ennéaïeule (mère de Marie Kalousset)",
    "vers 1766 Aubusson (Creuse) · Épouse de François Kualussek",
    facts=["Marie Kalousset (24/03/1799 Aubusson – 17/03/1864 Aubusson, tailleuse d'habit) épouse Léger Gandy le 23/02/1819 ; orthographes Kallosseck (1825), Kalossek (1833) et KALOSSECK (1841) sur les actes de ses enfants. Source : arbre jacquesmarly (vérifié fiche par fiche §117)."],
    pdoc=doc("kalousset","marie"))
add("gilbert-chambaraud-1766", 9, "gandy", "Gilbert Chambaraud",
    "Ennéaïeul (père de Pierre Chambaraud)",
    "vers 1766 – avant 1798 · Époux d'Antoinette Legros",
    facts=["Fiche propre de Pierre Chambaraud (v.1787, maçon) : section Parents lue §117. Le bandeau donne Gilbert fils d'Étienne Chambaraud × Michelle Ratoury : non intégré (§118). Pierre Chambaraud (v.1787 Aubusson – avant 1868, maçon puis cantonnier) épouse Marie Baron le 24/11/1808 à Aubusson ; père de Jean Chambaraud (1824). Source : arbre jacquesmarly (vérifié fiche par fiche §117)."],
    pdoc=doc("chambaraud","pierre"))
add("antoinette-legros", 9, "gandy", "Antoinette Legros",
    "Ennéaïeule (mère de Pierre Chambaraud)",
    "avant 1793 · Épouse de Gilbert Chambaraud · Dates incomplètes (souche)",
    facts=["Pierre Chambaraud (v.1787 Aubusson – avant 1868, maçon puis cantonnier) épouse Marie Baron le 24/11/1808 à Aubusson ; père de Jean Chambaraud (1824). Source : arbre jacquesmarly (vérifié fiche par fiche §117)."],
    pdoc=doc("chambaraud","pierre"))
add("pierre-gandy-1760", 9, "gandy", "Pierre Gandy",
    "Ennéaïeul (père de Léger Gandy)",
    "06/05/1760 Saint-Pardoux-le-Neuf – 06/06/1815 Aubusson (Creuse) · Époux de Marie Anne Crepiat",
    facts=["Fiche propre de Léger Gandy (24/03/1800 Moutier-Rozeille, occurrence 1 ; tapissier) : section Parents lue §117. À ne pas confondre avec Léger Gandy (06/06/1842, occurrence 0), fils de François Léger Gandy (1823), son neveu. Léger Gandy (24/03/1800 Moutier-Rozeille, tapissier) épouse Marie Kalousset le 23/02/1819 à Aubusson, puis Marie Bonhomme en 1865 ; père de François Léger Gandy (1823). Source : arbre jacquesmarly (vérifié fiche par fiche §117)."],
    pdoc=doc("gandy","leger",1))
add("marie-anne-crepiat", 9, "gandy", "Marie Anne Crepiat",
    "Ennéaïeule (mère de Léger Gandy)",
    "vers 1761 Felletin (Creuse) – 22/12/1840 Aubusson (Creuse) · Épouse de Pierre Gandy",
    facts=["Léger Gandy (24/03/1800 Moutier-Rozeille, tapissier) épouse Marie Kalousset le 23/02/1819 à Aubusson, puis Marie Bonhomme en 1865 ; père de François Léger Gandy (1823). Source : arbre jacquesmarly (vérifié fiche par fiche §117)."],
    pdoc=doc("gandy","leger",1))
add("pierre-mallet-avant1670", 9, "malet", "Pierre Mallet",
    "Ennéaïeul (père de Claude Mallet)",
    "avant 1670 Lachaussée-de-Picquigny – avant 1720 Lachaussée-de-Picquigny · Époux de Marie Lefebure",
    facts=["Fiche propre de Claude Mallet (laboureur, 03/03/1699 Lachaussée) : section Parents lue §117 (registre AD80, film 1741396). Claude Mallet (03/03/1699 Lachaussée-de-Picquigny – 06/01/1768 même lieu, laboureur) épouse Marguerite Saguier en 1720, puis Geneviève Rousseau le 24/02/1732. Source : arbre jacquesmarly (vérifié fiche par fiche §117)."],
    pdoc=doc("mallet","claude"))
add("marie-lefebure", 9, "malet", "Marie Lefebure",
    "Ennéaïeule (mère de Claude Mallet)",
    "vers 1675 – 31/05/1728 Lachaussée-de-Picquigny · Épouse de Pierre Mallet",
    facts=["Claude Mallet (03/03/1699 Lachaussée-de-Picquigny – 06/01/1768 même lieu, laboureur) épouse Marguerite Saguier en 1720, puis Geneviève Rousseau le 24/02/1732. Source : arbre jacquesmarly (vérifié fiche par fiche §117)."],
    pdoc=doc("mallet","claude"))
add("antoine-prunevielle-1745", 9, "jeandrot", "Antoine Prunevielle",
    "Ennéaïeul (père de Mathieu Prunevielle)",
    "vers 1745 – 14/04/1817 Bosjean (Saint-Sulpice, Puy-de-Dôme) · Époux de Marguerite Many",
    facts=["Fiche propre de Mathieu Prunevielle (v.1777) : section Parents lue §117 (registre AD63, Bourg-Lastic). Mathieu Prunevielle (v.1777, cultivateur à Bosjean) épouse Jeanne Verdier le 17/02/1806 à Bourg-Lastic, puis Catherine Prunevielle en 1818 ; père de Marie Prunevielle (1809). Source : arbre jacquesmarly (vérifié fiche par fiche §117)."],
    pdoc=doc("prunevielle","mathieu"))
add("marguerite-many", 9, "jeandrot", "Marguerite Many",
    "Ennéaïeule (mère de Mathieu Prunevielle)",
    "avant 1806 · Épouse d'Antoine Prunevielle · Dates incomplètes (souche)",
    facts=["Mathieu Prunevielle (v.1777, cultivateur à Bosjean) épouse Jeanne Verdier le 17/02/1806 à Bourg-Lastic, puis Catherine Prunevielle en 1818 ; père de Marie Prunevielle (1809). Source : arbre jacquesmarly (vérifié fiche par fiche §117)."],
    pdoc=doc("prunevielle","mathieu"))
add("claude-baron-1809", 9, "gandy", "Claude Baron",
    "Ennéaïeul (père de Marie Baron)",
    "avant 13/04/1809 Aubusson (Creuse) · Cultivateur métayer · Époux de Catherine Michonnet",
    facts=["Fiche propre de Claude Baron (baron/claude) : section liée lue §117. La fiche de sa fille Marie affiche « 13/04/1809 » comme sa naissance : c'est sa date de décès (13/04/1809 à Aubusson), erreur d'affichage Geneanet démasquée §117 — le couple est valide. Marie Baron (v.1791 Aubusson – avant 1868, journalière) épouse Pierre Chambaraud le 24/11/1808 à Aubusson ; mère de Jean Chambaraud (1824). Source : arbre jacquesmarly (vérifié fiche par fiche §117)."],
    pdoc=doc("baron","marie"))
add("catherine-michonnet", 9, "gandy", "Catherine Michonnet",
    "Ennéaïeule (mère de Marie Baron)",
    "Épouse de Claude Baron · Dates inconnues (souche)",
    facts=["Marie Baron (v.1791 Aubusson – avant 1868, journalière) épouse Pierre Chambaraud le 24/11/1808 à Aubusson ; mère de Jean Chambaraud (1824). Source : arbre jacquesmarly (vérifié fiche par fiche §117)."],
    pdoc=doc("baron","marie"))
add("jean-baron", 10, "gandy", "Jean Baron",
    "Octaïeul (père de Claude Baron)",
    "Aubusson (Creuse) · Époux de ? ? · Dates inconnues (souche)",
    facts=["Fiche propre de Claude Baron (†13/04/1809, cultivateur métayer au Marche Dieu, Aubusson) : section Parents lue §117 — père Jean Baron, mère non nommée sur la fiche. Claude Baron (cultivateur métayer au Marche Dieu, †13/04/1809 Aubusson) épouse Catherine Michonnet ; père de Marie Baron (v.1791). Source : arbre jacquesmarly (vérifié fiche par fiche §117)."],
    pdoc=doc("baron","claude"))
add("mere-inconnue-baron", 10, "gandy", "Mère inconnue de Claude Baron",
    "Octaïeule (mère de Claude Baron)",
    "Épouse de Jean Baron · Dates inconnues (souche)",
    facts=["Mère non nommée sur la fiche de Claude Baron (§117) : personne fictive de structure, comme la mère inconnue de Louis Houllier (§115). Claude Baron (cultivateur métayer au Marche Dieu, †13/04/1809 Aubusson) épouse Catherine Michonnet ; père de Marie Baron (v.1791). Source : arbre jacquesmarly (vérifié fiche par fiche §117)."],
    pdoc=doc("baron","claude"))
add("jean-jouron-1680", 10, "etienne", "Jean Jouron",
    "Octaïeul (père de Jacques Jouron)",
    "vers 1680 Malancourt – 1736 · Époux de Nicole Regnauld",
    facts=["Fiche propre de Jean Jouron (v.1680–1736, occurrence 1) : section enfants lue §117. L'occurrence 0 est Jean Jouron (v.1749), fils de Jacques (v.1695) : homonymes distingués. Jacques Jouron (v.1715 Malancourt – v.1768 Malancourt) épouse Marguerite Regnauld ; père de Jacques Jouron (1743). Personne distincte de Jacques Jouron (v.1695) : les deux lignes Jouron de Malancourt ne sont pas fusionnées (§116). Source : arbre jacquesmarly (vérifié fiche par fiche §117)."],
    pdoc=doc("jouron","jean",1))
add("nicole-regnauld", 10, "etienne", "Nicole Regnauld",
    "Octaïeule (mère de Jacques Jouron)",
    "vers 1695 Malancourt – vers 1718 · Épouse de Jean Jouron",
    facts=["Jacques Jouron (v.1715 Malancourt – v.1768 Malancourt) épouse Marguerite Regnauld ; père de Jacques Jouron (1743). Personne distincte de Jacques Jouron (v.1695) : les deux lignes Jouron de Malancourt ne sont pas fusionnées (§116). Source : arbre jacquesmarly (vérifié fiche par fiche §117)."],
    pdoc=doc("jouron","jean",1))
add("jean-regnauld-1695", 10, "etienne", "Jean Regnauld",
    "Octaïeul (père de Marguerite Regnauld)",
    "vers 1695 Malancourt – vers 1740 · Époux d'Anne Guillaume",
    facts=["Fiche propre de Jean Regnauld (v.1695–v.1740) : section Marriages lue §117. La fiche compte aussi une union avec Anne Caillard (sans enfant relevé) ; Marguerite est portée sous l'union avec Anne Guillaume. Marguerite Regnauld (v.1720 Malancourt – v.1768 Malancourt) épouse Jacques Jouron (v.1715) ; mère de Jacques Jouron (1743). Source : arbre jacquesmarly (vérifié fiche par fiche §117)."],
    pdoc=doc("regnauld","jean"))
add("anne-guillaume", 10, "etienne", "Anne Guillaume",
    "Octaïeule (mère de Marguerite Regnauld)",
    "vers 1695 – vers 1740 · Épouse de Jean Regnauld",
    facts=["Marguerite Regnauld (v.1720 Malancourt – v.1768 Malancourt) épouse Jacques Jouron (v.1715) ; mère de Jacques Jouron (1743). Source : arbre jacquesmarly (vérifié fiche par fiche §117)."],
    pdoc=doc("regnauld","jean"))
add("martin-perottin-1690", 10, "desoudin", "Martin Perottin",
    "Octaïeul (père de Barbe Perottin)",
    "vers 1690 Malancourt – vers 1745 Malancourt · Époux de Marie Caillard",
    facts=["Fiche propre de Barbe Perottin (v.1718) : section Parents lue §117 (sources Péridon). Barbe Perottin (v.1718 Malancourt – avant 1772) épouse Jacques Jouron (v.1695) le 18/01/1742 à Malancourt, puis Jean Médard Jouron en 1752 ; mère de Jean Jouron (v.1749). Source : arbre jacquesmarly (vérifié fiche par fiche §117)."],
    pdoc=doc("perottin","barbe"))
add("marie-caillard", 10, "desoudin", "Marie Caillard",
    "Octaïeule (mère de Barbe Perottin)",
    "vers 1690 – avant 1747 Malancourt · Épouse de Martin Perottin",
    facts=["Homonymie Caillard : une Anne Caillard, autre épouse de Jean Regnauld (§117, couple 14), n'est pas confondue avec Marie Caillard. Barbe Perottin (v.1718 Malancourt – avant 1772) épouse Jacques Jouron (v.1695) le 18/01/1742 à Malancourt, puis Jean Médard Jouron en 1752 ; mère de Jean Jouron (v.1749). Source : arbre jacquesmarly (vérifié fiche par fiche §117)."],
    pdoc=doc("perottin","barbe"))
add("nicolas-labbe-avant1758", 10, "etienne", "Nicolas Labbé",
    "Octaïeul (père de Nicolas Labbé)",
    "Malancourt – avant 1758 · Époux de Jeanne Harmand · Dates inconnues (souche)",
    facts=["Fiche propre de Nicolas Labbé (v.1710) : section Parents lue §117. Père et fils homonymes distingués : le père (†<1758), le fils (v.1710, ×1745 Anne Lahausse). Nicolas Labbé (v.1710 Malancourt) épouse Anne Lahausse le 23/02/1745 à Malancourt ; père de Marie Labbé (v.1740). Source : arbre jacquesmarly (vérifié fiche par fiche §117)."],
    pdoc=doc("labbe","nicolas"))
add("jeanne-harmand", 10, "etienne", "Jeanne Harmand",
    "Octaïeule (mère de Nicolas Labbé)",
    "Malancourt · Épouse de Nicolas Labbé · Dates inconnues (souche)",
    facts=["Nicolas Labbé (v.1710 Malancourt) épouse Anne Lahausse le 23/02/1745 à Malancourt ; père de Marie Labbé (v.1740). Source : arbre jacquesmarly (vérifié fiche par fiche §117)."],
    pdoc=doc("labbe","nicolas"))
add("pierre-lahausse-avant1745", 10, "etienne", "Pierre Lahausse",
    "Octaïeul (père de Anne Lahausse)",
    "Malancourt – avant 1745 · Époux d'Hélène Mauchausse · Dates inconnues (souche)",
    facts=["Fiche propre de Pierre Lahausse : section enfants lue §117 — Anne (v.1710) portée comme son enfant avec Hélène Mauchausse. Anne Lahausse (v.1710 Malancourt) épouse Nicolas Labbé le 23/02/1745 ; mère de Marie Labbé (v.1740). Source : arbre jacquesmarly (vérifié fiche par fiche §117)."],
    pdoc=doc("lahausse","pierre"))
add("helene-mauchausse", 10, "etienne", "Hélène Mauchausse",
    "Octaïeule (mère de Anne Lahausse)",
    "Malancourt – avant 1745 · Épouse de Pierre Lahausse · Dates inconnues (souche)",
    facts=["Anne Lahausse (v.1710 Malancourt) épouse Nicolas Labbé le 23/02/1745 ; mère de Marie Labbé (v.1740). Source : arbre jacquesmarly (vérifié fiche par fiche §117)."],
    pdoc=doc("lahausse","pierre"))
add("antoine-tarrier-1710", 10, "jeandrot", "Antoine Tarrier",
    "Octaïeul (père de François Tarrier)",
    "vers 1710 – · Métayer · Époux de Marguerite Dutrone",
    facts=["Fiche propre d'Antoine Tarrier (v.1710, occurrence 1) : section Marriages lue §117. À ne pas confondre avec Antoine Tarrier (v.1750) × Marie Girie, homonyme d'une génération plus bas. La fiche liste aussi Étienne Tarrier (1798) sous la première union alors que Marguerite Dutrone est †<1773 : incohérence Geneanet conservée, enfant non intégré. François Tarrier (v.1746 – 20/06/1796 Vallière, Creuse) épouse Marie Maureau ; père de Marie Tarrier (v.1775). Source : arbre jacquesmarly (vérifié fiche par fiche §117)."],
    pdoc=doc("tarrier","antoine",1))
add("marguerite-dutrone", 10, "jeandrot", "Marguerite Dutrone",
    "Octaïeule (mère de François Tarrier)",
    "vers 1710 – avant 1773 · Épouse d'Antoine Tarrier",
    facts=["Antoine Tarrier veuf se remarie le 20/08/1764 avec Marie Verier (Monteil Rébillon, Saint-Médard). François Tarrier (v.1746 – 20/06/1796 Vallière, Creuse) épouse Marie Maureau ; père de Marie Tarrier (v.1775). Source : arbre jacquesmarly (vérifié fiche par fiche §117)."],
    pdoc=doc("tarrier","antoine",1))
add("michel-maureau", 10, "jeandrot", "Michel Maureau",
    "Octaïeul (père de Marie Maureau)",
    "Époux de Marie Verrier · Dates inconnues (souche)",
    facts=["Fiche propre de Michel Maureau : section enfants lue §117 — Marie (v.1751–1813) portée comme son enfant avec Marie Verrier. Marie Maureau (v.1751 – 29/01/1813 Plagne, Saint-Médard) épouse François Tarrier ; mère de Marie Tarrier (v.1775). Source : arbre jacquesmarly (vérifié fiche par fiche §117)."],
    pdoc=doc("maureau","michel"))
add("marie-verrier", 10, "jeandrot", "Marie Verrier",
    "Octaïeule (mère de Marie Maureau)",
    "Épouse de Michel Maureau · Dates inconnues (souche)",
    facts=["Orthographe Verrier ici, Verier pour la seconde épouse d'Antoine Tarrier (§117, couple 18) : identité éventuelle non prouvée, personnes gardées distinctes. Marie Maureau (v.1751 – 29/01/1813 Plagne, Saint-Médard) épouse François Tarrier ; mère de Marie Tarrier (v.1775). Source : arbre jacquesmarly (vérifié fiche par fiche §117)."],
    pdoc=doc("maureau","michel"))

# ---------- §118 : génération 9 ettel/hutin/petit/guery — Huttin, Grosdidier, Veis, Guyon, Desjardin, Garaudel, Maginot, Guéry, Hodot, Michaux, Derosne ----------
add("francois-huttin-1712", 10, "hutin", "François Huttin",
    "Octaïeul (père de Antoine Huttin)",
    "21/03/1712 Beauvée (Meuse) · Époux de Marie Roussel",
    facts=["Fiche propre d'Antoine Huttin (fouleur de bas, 25/04/1740 Broussey-en-Blois) : section Parents lue §118 (registres AD55). Antoine Huttin (25/04/1740 Broussey-en-Blois – 14/12/1791 Naives-en-Blois, fouleur de bas) épouse Marguerite Grosdidier le 08/05/1764, puis Élisabeth Didellot en 1778 ; père de Claude Jean Hutin (1766). Source : arbre jacquesmarly (vérifié fiche par fiche §118)."],
    pdoc=doc("huttin","antoine"))
add("marie-roussel-1719", 10, "hutin", "Marie Roussel",
    "Octaïeule (mère de Antoine Huttin)",
    "14/12/1719 Broussey-en-Blois (Meuse) · Épouse de François Huttin",
    facts=["Antoine Huttin (25/04/1740 Broussey-en-Blois – 14/12/1791 Naives-en-Blois, fouleur de bas) épouse Marguerite Grosdidier le 08/05/1764, puis Élisabeth Didellot en 1778 ; père de Claude Jean Hutin (1766). Source : arbre jacquesmarly (vérifié fiche par fiche §118)."],
    pdoc=doc("huttin","antoine"))
add("joseph-grosdidier-1697", 10, "hutin", "Joseph Grosdidier",
    "Octaïeul (père de Marguerite Grosdidier)",
    "16/03/1697 – 27/11/1755 Naives-en-Blois (Meuse) · Époux de Marguerite Dufour",
    facts=["Fiche propre de Marguerite Grosdidier (20/07/1738 Naives) : section Parents lue §118 (registres AD55). Homonymie Dufour écartée §118 : l'AHL connaît une Judith Dufour de Fénétrange (XVIIe siècle), sans rapport avec Marguerite Dufour de Naives-en-Blois (1700–1763) — aucun ancêtre commun prouvé. Marguerite Grosdidier (20/07/1738 Naives-en-Blois – 07/10/1777 Naives-en-Blois) épouse Antoine Huttin le 08/05/1764 ; mère de Claude Jean Hutin (1766). Source : arbre jacquesmarly (vérifié fiche par fiche §118)."],
    pdoc=doc("grosdidier","marguerite"))
add("marguerite-dufour-1700", 10, "hutin", "Marguerite Dufour",
    "Octaïeule (mère de Marguerite Grosdidier)",
    "11/09/1700 Naives-en-Blois – 19/07/1763 Naives-en-Blois · Épouse de Joseph Grosdidier",
    facts=["Marguerite Grosdidier (20/07/1738 Naives-en-Blois – 07/10/1777 Naives-en-Blois) épouse Antoine Huttin le 08/05/1764 ; mère de Claude Jean Hutin (1766). Source : arbre jacquesmarly (vérifié fiche par fiche §118)."],
    pdoc=doc("grosdidier","marguerite"))
add("philippe-veis", 10, "hutin", "Philippe Veis",
    "Octaïeul (père de Christine Veis)",
    "Racrange (Moselle) – avant 1766 · Époux de Marie Élisabeth Thisse · Dates incomplètes (souche)",
    facts=["Fiche propre de Christine Veis (v.1746 Bermering) : section Parents lue §118. Christine Veis (v.1746 Bermering – 03/11/1788 Racrange) épouse Jean Guyon le 15/07/1766 à Racrange ; mère de Jean Pierre Guion (1780). Source : arbre jacquesmarly (vérifié fiche par fiche §118)."],
    pdoc=doc("veis","christine"))
add("marie-elisabeth-thisse", 10, "hutin", "Marie Élisabeth Thisse",
    "Octaïeule (mère de Christine Veis)",
    "24/04/1712 Bermering (Moselle) – 10/01/1777 Racrange (Moselle) · Épouse de Philippe Veis",
    facts=["Le bandeau la donne fille de Jean Pierre Thisse × Marie Élisabeth Pulchen : non intégré (§119). Christine Veis (v.1746 Bermering – 03/11/1788 Racrange) épouse Jean Guyon le 15/07/1766 à Racrange ; mère de Jean Pierre Guion (1780). Source : arbre jacquesmarly (vérifié fiche par fiche §118)."],
    pdoc=doc("veis","christine"))
add("jean-denis-guyon-1702", 10, "hutin", "Jean Denis Guyon",
    "Octaïeul (père de Jean Guyon)",
    "12/09/1702 Racrange (Moselle) – 07/04/1756 Racrange · Époux d'Anne Marie Château",
    facts=["Fiche propre de Jean Guyon (v.1739, occurrence 1 ; laboureur) : section Parents lue §118. L'occurrence 0 est un Jean Guyon (v.1710) sans liens avec lui : homonymes distingués. Jean Guyon (v.1739 – 02/03/1794 Racrange, laboureur) épouse Élisabeth Noël en 1759, puis Christine Veis le 15/07/1766 ; père de Jean Pierre Guion (1780). Source : arbre jacquesmarly (vérifié fiche par fiche §118)."],
    pdoc=doc("guyon","jean",1))
add("anne-marie-chateau", 10, "hutin", "Anne Marie Château",
    "Octaïeule (mère de Jean Guyon)",
    "22/07/1701 Bermering (Moselle) – 27/10/1776 Racrange · Épouse de Jean Denis Guyon",
    facts=["Jean Guyon (v.1739 – 02/03/1794 Racrange, laboureur) épouse Élisabeth Noël en 1759, puis Christine Veis le 15/07/1766 ; père de Jean Pierre Guion (1780). Source : arbre jacquesmarly (vérifié fiche par fiche §118)."],
    pdoc=doc("guyon","jean",1))
add("alexis-desjardin", 10, "hutin", "Aléxis Desjardin",
    "Octaïeul (père de Marie Jeanne Desjardin)",
    "Époux de Thérèse Morize · Dates inconnues (souche)",
    facts=["Fiche propre de Marie Jeanne Desjardin : section Parents lue §118. Patronyme aussi écrit Dejardins sur la fiche. Marie Jeanne Desjardin épouse Louis Miny (maître sculpteur, puis peintre) ; mère de Jeanne Thérèse Mini (1773). Source : arbre jacquesmarly (vérifié fiche par fiche §118)."],
    pdoc=doc("desjardin","marie+jeanne"))
add("therese-morize", 10, "hutin", "Thérèse Morize",
    "Octaïeule (mère de Marie Jeanne Desjardin)",
    "Après 1773 · Épouse d'Aléxis Desjardin · Dates incomplètes (souche)",
    facts=["Nom aussi écrit Maurice ou Morice sur la fiche ; prénoms Anne Thérèse entre parenthèses sur la source. Marie Jeanne Desjardin épouse Louis Miny (maître sculpteur, puis peintre) ; mère de Jeanne Thérèse Mini (1773). Source : arbre jacquesmarly (vérifié fiche par fiche §118)."],
    pdoc=doc("desjardin","marie+jeanne"))
add("remi-garaudel", 10, "petit", "Rémi Garaudel",
    "Octaïeul (père de Hiacinte Garaudel)",
    "vers 1700 Bar-le-Duc (Meuse) · Époux de Jeanne Maupas · Dates incomplètes (souche)",
    facts=["Fiche propre d'Hiacinte Garaudel (23/01/1733 Bar-le-Duc) : section Parents lue §118 (registre AD55, Notre-Dame de Bar-le-Duc). Hiacinte Garaudel (23/01/1733 Bar-le-Duc) épouse Catherine Maginot le 09/01/1753 à Bar-le-Duc ; père de Claude Garaudel (1761). Source : arbre jacquesmarly (vérifié fiche par fiche §118)."],
    pdoc=doc("garaudel","hiacinte"))
add("jeanne-maupas", 10, "petit", "Jeanne Maupas",
    "Octaïeule (mère de Hiacinte Garaudel)",
    "vers 1700 · Épouse de Rémi Garaudel · Dates incomplètes (souche)",
    facts=["Hiacinte Garaudel (23/01/1733 Bar-le-Duc) épouse Catherine Maginot le 09/01/1753 à Bar-le-Duc ; père de Claude Garaudel (1761). Source : arbre jacquesmarly (vérifié fiche par fiche §118)."],
    pdoc=doc("garaudel","hiacinte"))
add("jean-maginot-1693", 10, "petit", "Jean Maginot",
    "Octaïeul (père de Catherine Maginot)",
    "06/11/1693 Bar-le-Duc (Notre-Dame) – 22/01/1757 Bar-le-Duc · Époux de Marguerite Pichancourt",
    facts=["Fiche propre de Catherine Maginot (27/09/1732 Bar-le-Duc, occurrence 1) : section Parents lue §118. L'occurrence 0 est une Catherine Maginot (v.1850) × Lang : homonyme écartée. Catherine Maginot (27/09/1732 Bar-le-Duc) épouse Hiacinte Garaudel le 09/01/1753 ; mère de Claude Garaudel (1761). Source : arbre jacquesmarly (vérifié fiche par fiche §118)."],
    pdoc=doc("maginot","catherine",1))
add("marguerite-pichancourt", 10, "petit", "Marguerite Pichancourt",
    "Octaïeule (mère de Catherine Maginot)",
    "10/10/1700 Bar-le-Duc – 30/07/1762 Bar-le-Duc · Épouse de Jean Maginot",
    facts=["Catherine Maginot (27/09/1732 Bar-le-Duc) épouse Hiacinte Garaudel le 09/01/1753 ; mère de Claude Garaudel (1761). Source : arbre jacquesmarly (vérifié fiche par fiche §118)."],
    pdoc=doc("maginot","catherine",1))
add("pierre-guery-1726", 10, "guery", "Pierre Guéry",
    "Octaïeul (père de Pierre Guéry)",
    "30/08/1726 Combles-en-Barrois (Meuse) – 04/02/1803 Combles-en-Barrois · Époux de Barbe Élisabeth Thirion",
    facts=["Fiche propre de Pierre Guéry (le jeune, 06/06/1753 Combles-en-Barrois) : section Parents lue §118 (registres AD55). Père et fils homonymes distingués par leurs dates. Pierre Guéry (06/06/1753 Combles-en-Barrois – 30/12/1809 même lieu, milicien bûcheron) épouse Catherine Hodot le 31/10/1780 (dispense de consanguinité du 4e degré le 16/10/1780) ; père de Pierre Martin Guéry (1781). Source : arbre jacquesmarly (vérifié fiche par fiche §118)."],
    pdoc=doc("guery","pierre"))
add("barbe-elisabeth-thirion", 10, "guery", "Barbe Élisabeth Thirion",
    "Octaïeule (mère de Pierre Guéry)",
    "07/02/1726 Combles-en-Barrois – 06/01/1796 Combles-en-Barrois · Épouse de Pierre Guéry",
    facts=["Thirion des deux côtés du mariage de 1780 : Barbe Élisabeth Thirion (mère de Pierre) et Marie Anne Thirion (mère de Catherine Hodot, §118 couple 9), probablement sœurs. Pierre Guéry (06/06/1753 Combles-en-Barrois – 30/12/1809 même lieu, milicien bûcheron) épouse Catherine Hodot le 31/10/1780 (dispense de consanguinité du 4e degré le 16/10/1780) ; père de Pierre Martin Guéry (1781). Source : arbre jacquesmarly (vérifié fiche par fiche §118)."],
    pdoc=doc("guery","pierre"))
add("claude-hodot-1730", 10, "guery", "Claude Hodot",
    "Octaïeul (père de Catherine Hodot)",
    "28/12/1730 Combles-en-Barrois – 29/10/1801 Combles-en-Barrois · Époux de Marie Anne Thirion",
    facts=["Fiche propre de Catherine Hodot (25/11/1753 Combles-en-Barrois) : section Parents lue §118 (registres AD55). Catherine Hodot (25/11/1753 Combles-en-Barrois – 26/12/1813 même lieu) épouse Pierre Guéry le 31/10/1780 (dispense de consanguinité du 4e degré) ; mère de Pierre Martin Guéry (1781). Source : arbre jacquesmarly (vérifié fiche par fiche §118)."],
    pdoc=doc("hodot","catherine"))
add("marie-anne-thirion", 10, "guery", "Marie Anne Thirion",
    "Octaïeule (mère de Catherine Hodot)",
    "14/03/1734 Combles-en-Barrois – 15/12/1800 Combles-en-Barrois · Épouse de Claude Hodot",
    facts=["Homonymie Thirion écartée §118 : l'AHL connaît une Christine Thirion (épouse Walherr, †1743, côté alsacien), sans rapport avec les Thirion de Combles-en-Barrois. Catherine Hodot (25/11/1753 Combles-en-Barrois – 26/12/1813 même lieu) épouse Pierre Guéry le 31/10/1780 (dispense de consanguinité du 4e degré) ; mère de Pierre Martin Guéry (1781). Source : arbre jacquesmarly (vérifié fiche par fiche §118)."],
    pdoc=doc("hodot","catherine"))
add("joseph-michaux", 10, "guery", "Joseph Michaux",
    "Octaïeul (père de François Michaux)",
    "vers 1699 Laimont (Meuse) – 20/02/1755 Combles-en-Barrois · Époux de Marie Anne Arnould",
    facts=["Fiche propre de François Michaux (07/05/1737 Combles-en-Barrois, laboureur) : section Parents lue §118 (registres AD55). La fiche donne le même jour de décès (20/02/1755) pour les deux époux : conservé tel quel. Arnould de Combles ≠ Arnould de Malancourt, et « Arnould d'Audenaerde » de l'AHL est un seigneur brabançon : aucun lien. François Michaux (07/05/1737 Combles-en-Barrois – 10/08/1819 même lieu, laboureur) épouse Marie Anne Drappier en 1763, puis Thérèse Derosne en 1764 ; père de Marie Anne Michaux (1777). Source : arbre jacquesmarly (vérifié fiche par fiche §118)."],
    pdoc=doc("michaux","francois"))
add("marie-anne-arnould", 10, "guery", "Marie Anne Arnould",
    "Octaïeule (mère de François Michaux)",
    "vers 1700 Combles-en-Barrois – 20/02/1755 Combles-en-Barrois · Épouse de Joseph Michaux",
    facts=["François Michaux (07/05/1737 Combles-en-Barrois – 10/08/1819 même lieu, laboureur) épouse Marie Anne Drappier en 1763, puis Thérèse Derosne en 1764 ; père de Marie Anne Michaux (1777). Source : arbre jacquesmarly (vérifié fiche par fiche §118)."],
    pdoc=doc("michaux","francois"))
add("francois-derosne-1702", 10, "guery", "François Derosne",
    "Octaïeul (père de Thérèse Derosne)",
    "22/05/1702 Combles-en-Barrois – 28/12/1755 Combles-en-Barrois · Époux d'Anne Jussy",
    facts=["Fiche propre de Thérèse Derosne (18/04/1742 Combles-en-Barrois) : section Parents lue §118 (registres AD55). Thérèse Derosne (18/04/1742 Combles-en-Barrois – 09/09/1818 même lieu) épouse François Michaux le 25/06/1764 ; mère de Marie Anne Michaux (1777). Source : arbre jacquesmarly (vérifié fiche par fiche §118)."],
    pdoc=doc("derosne","therese"))
add("anne-jussy", 10, "guery", "Anne Jussy",
    "Octaïeule (mère de Thérèse Derosne)",
    "02/02/1705 Combles-en-Barrois – 05/10/1792 Combles-en-Barrois · Épouse de François Derosne",
    facts=["Thérèse Derosne (18/04/1742 Combles-en-Barrois – 09/09/1818 même lieu) épouse François Michaux le 25/06/1764 ; mère de Marie Anne Michaux (1777). Source : arbre jacquesmarly (vérifié fiche par fiche §118)."],
    pdoc=doc("derosne","therese"))

# ---------- §119 : génération 9 branche raulet — Raulet/Revigny, Dauxin/Janvier, Bardot/Richard ----------
add("jean-raulet-1707", 10, "raulet", "Jean Raulet",
    "Octaïeul (père de François Raulet)",
    "19/04/1707 Courouvre (Meuse) – 23/08/1780 Longchamps-sur-Aire (Meuse) · Époux de Marie Gervaise",
    facts=["Fiche propre de François Raulet (manoeuvre, 28/08/1734 Courouvre) : section Parents lue §119 (registres AD55). Raulet de Longchamps-sur-Aire ≠ Raulet de Jodoigne (nobles de l'arbre AHL) : piège clos (§§112-115). François Raulet (28/08/1734 Courouvre – avant 1798, manoeuvre) épouse Marie Revigny le 21/06/1764 à Longchamps-sur-Aire ; père de Jean Raulet (1764). Source : arbre jacquesmarly (vérifié fiche par fiche §119)."],
    pdoc=doc("raulet","francois"))
add("marie-gervaise", 10, "raulet", "Marie Gervaise",
    "Octaïeule (mère de François Raulet)",
    "22/05/1707 Longchamps-sur-Aire – 15/09/1785 Longchamps-sur-Aire · Épouse de Jean Raulet",
    facts=["François Raulet (28/08/1734 Courouvre – avant 1798, manoeuvre) épouse Marie Revigny le 21/06/1764 à Longchamps-sur-Aire ; père de Jean Raulet (1764). Source : arbre jacquesmarly (vérifié fiche par fiche §119)."],
    pdoc=doc("raulet","francois"))
add("claude-revigny", 10, "raulet", "Claude Revigny",
    "Octaïeul (père de Marie Revigny)",
    "vers 1700 – 02/12/1770 Longchamps-sur-Aire · Époux de Catherine Humblot",
    facts=["Fiche propre de Marie Revigny (24/01/1734 Longchamps-sur-Aire) : section Parents lue §119 (registres AD55). Marie Revigny (24/01/1734 Longchamps-sur-Aire – 31/01/1808 même lieu) épouse François Raulet le 21/06/1764 ; mère de Jean Raulet (1764). Source : arbre jacquesmarly (vérifié fiche par fiche §119)."],
    pdoc=doc("revigny","marie"))
add("catherine-humblot", 10, "raulet", "Catherine Humblot",
    "Octaïeule (mère de Marie Revigny)",
    "23/02/1701 Longchamps-sur-Aire – 13/04/1769 Longchamps-sur-Aire · Épouse de Claude Revigny",
    facts=["Marie Revigny (24/01/1734 Longchamps-sur-Aire – 31/01/1808 même lieu) épouse François Raulet le 21/06/1764 ; mère de Jean Raulet (1764). Source : arbre jacquesmarly (vérifié fiche par fiche §119)."],
    pdoc=doc("revigny","marie"))
add("jean-doxin", 10, "raulet", "Jean Doxin",
    "Octaïeul (père de Nicolas Dauxin)",
    "vers 1693 – 16/01/1776 Longchamps-sur-Aire · Époux de Barbe Collignon",
    facts=["Fiche propre de Nicolas Dauxin (tisserand, 01/10/1729 Courouvre) : section Parents lue §119 (registres AD55). Orthographe Doxin (le père) / Dauxin (le fils) conservée. Nicolas Dauxin (01/10/1729 Courouvre – 06/02/1800 Longchamps-sur-Aire, tisserand) épouse Lucie Janvier le 05/06/1753 ; père de Jeanne Dauxin (1771). Source : arbre jacquesmarly (vérifié fiche par fiche §119)."],
    pdoc=doc("dauxin","nicolas"))
add("barbe-collignon", 10, "raulet", "Barbe Collignon",
    "Octaïeule (mère de Nicolas Dauxin)",
    "22/06/1701 Courouvre – 22/06/1775 Longchamps-sur-Aire · Épouse de Jean Doxin",
    facts=["Nicolas Dauxin (01/10/1729 Courouvre – 06/02/1800 Longchamps-sur-Aire, tisserand) épouse Lucie Janvier le 05/06/1753 ; père de Jeanne Dauxin (1771). Source : arbre jacquesmarly (vérifié fiche par fiche §119)."],
    pdoc=doc("dauxin","nicolas"))
add("nicolas-janvier-1704", 10, "raulet", "Nicolas Janvier",
    "Octaïeul (père de Lucie Janvier)",
    "15/06/1704 Longchamps-sur-Aire – 27/09/1763 Pierrefitte-sur-Aire (Meuse) · Époux de Barbe Bigeard",
    facts=["Fiche propre de Lucie Janvier (16/01/1728 Issoncourt) : section Parents lue §119 (registres AD55). Incohérence de source conservée : l'acte de naissance note le prénom du père « François », la fiche (section Parents) donne Nicolas — identité Nicolas retenue. Lucie Janvier (16/01/1728 Issoncourt – 23/03/1785 Longchamps-sur-Aire) épouse Nicolas Dauxin le 05/06/1753 ; mère de Jeanne Dauxin (1771). Source : arbre jacquesmarly (vérifié fiche par fiche §119)."],
    pdoc=doc("janvier","lucie"))
add("barbe-bigeard", 10, "raulet", "Barbe Bigeard",
    "Octaïeule (mère de Lucie Janvier)",
    "04/07/1700 Issoncourt (Meuse) – 30/07/1732 Mondrecourt (Meuse) · Épouse de Nicolas Janvier",
    facts=["Lucie Janvier (16/01/1728 Issoncourt – 23/03/1785 Longchamps-sur-Aire) épouse Nicolas Dauxin le 05/06/1753 ; mère de Jeanne Dauxin (1771). Source : arbre jacquesmarly (vérifié fiche par fiche §119)."],
    pdoc=doc("janvier","lucie"))
add("nicolas-bardot-1689", 10, "raulet", "Nicolas Bardot",
    "Octaïeul (père de Christophe Bardot)",
    "15/06/1689 Rosnes (Meuse) – 18/04/1743 Rosnes · Époux de Lucie Brichard",
    facts=["Fiche propre de Christophe Bardot (02/01/1727 Rosnes) : section Parents lue §119 (registres AD55). Christophe Bardot (02/01/1727 Rosnes – 21/11/1783 Rosnes) épouse Anne Richard le 21/06/1757 à Seigneulles ; père de Marguerite Bardot (1777). Source : arbre jacquesmarly (vérifié fiche par fiche §119)."],
    pdoc=doc("bardot","christophe"))
add("lucie-brichard", 10, "raulet", "Lucie Brichard",
    "Octaïeule (mère de Christophe Bardot)",
    "04/04/1695 Rosnes – 06/12/1754 Rosnes · Épouse de Nicolas Bardot",
    facts=["Christophe Bardot (02/01/1727 Rosnes – 21/11/1783 Rosnes) épouse Anne Richard le 21/06/1757 à Seigneulles ; père de Marguerite Bardot (1777). Source : arbre jacquesmarly (vérifié fiche par fiche §119)."],
    pdoc=doc("bardot","christophe"))
add("claude-richard-seigneulles", 10, "raulet", "Claude Richard",
    "Octaïeul (père de Anne Richard)",
    "Seigneulles (Meuse) · Époux d'Anne Antoine · Dates inconnues (souche)",
    facts=["Fiche propre d'Anne Richard (28/11/1733 Seigneulles) : section Parents lue §119 (registres AD55). Richard de Seigneulles : aucune jonction avec les Richard patronymiques écartés au cross §112. Anne Richard (28/11/1733 Seigneulles – 14/05/1814 Rosnes) épouse Christophe Bardot le 21/06/1757 à Seigneulles ; mère de Marguerite Bardot (1777). Source : arbre jacquesmarly (vérifié fiche par fiche §119)."],
    pdoc=doc("richard","anne"))
add("anne-antoine-1708", 10, "raulet", "Anne Antoine",
    "Octaïeule (mère de Anne Richard)",
    "05/03/1708 Seigneulles (Meuse) · Épouse de Claude Richard · Dates incomplètes (souche)",
    facts=["Anne Richard (28/11/1733 Seigneulles – 14/05/1814 Rosnes) épouse Christophe Bardot le 21/06/1757 à Seigneulles ; mère de Marguerite Bardot (1777). Source : arbre jacquesmarly (vérifié fiche par fiche §119)."],
    pdoc=doc("richard","anne"))

# ---------- §120 : génération 9 etienne/desoudin/gandy/jeandrot — Debuisson, Jolicorps, Breton, Charrière, Vazeilles, Poty, Pelissier, Ruet ----------
add("pierre-debuisson-1680", 10, "etienne", "Pierre Debuisson",
    "Octaïeul (père de Christienne Debuisson)",
    "possiblement 1680 – avant 1729 · Époux de Jeanne Vignolle",
    facts=["Fiche propre de Christienne Debuisson (possiblement 1710 Saint-Mihiel – avant 1762) : section Parents lue §120. Christienne Debuisson (possiblement 1710 Saint-Mihiel – avant 1762) épouse Nicolas Étienne le 18/01/1729 à Saint-Mihiel ; mère d'Antoine Étienne (possiblement 1740). Source : arbre jacquesmarly (vérifié fiche par fiche §120)."],
    pdoc=doc("debuisson","christienne"))
add("jeanne-vignolle", 10, "etienne", "Jeanne Vignolle",
    "Octaïeule (mère de Christienne Debuisson)",
    "possiblement 1690 – avant 1729 · Épouse de Pierre Debuisson",
    facts=["Christienne Debuisson (possiblement 1710 Saint-Mihiel – avant 1762) épouse Nicolas Étienne le 18/01/1729 à Saint-Mihiel ; mère d'Antoine Étienne (possiblement 1740). Source : arbre jacquesmarly (vérifié fiche par fiche §120)."],
    pdoc=doc("debuisson","christienne"))
add("francois-jolicor", 10, "etienne", "François Jolicor",
    "Octaïeul (père de Lucie Jolicorps)",
    "possiblement 1690 Saint-Mihiel – avant 1733 Saint-Mihiel · Époux de Jeanne Boulanger",
    facts=["Fiche propre de Lucie Jolicorps (vers 1710 Saint-Mihiel – vers 1762) : section Parents lue §120. Orthographe Jolicor (le père) / Jolicorps (la fille) conservée. Lucie Jolicorps (vers 1710 Saint-Mihiel – vers 1762) épouse Jean Jonvot le 18/05/1733 à Saint-Mihiel ; mère de Marie Françoise Jonveaux (vers 1740). Source : arbre jacquesmarly (vérifié fiche par fiche §120)."],
    pdoc=doc("jolicorps","lucie"))
add("jeanne-boulanger", 10, "etienne", "Jeanne Boulanger",
    "Octaïeule (mère de Lucie Jolicorps)",
    "possiblement 1690 – vers 1733 · Épouse de François Jolicor",
    facts=["Lucie Jolicorps (vers 1710 Saint-Mihiel – vers 1762) épouse Jean Jonvot le 18/05/1733 à Saint-Mihiel ; mère de Marie Françoise Jonveaux (vers 1740). Source : arbre jacquesmarly (vérifié fiche par fiche §120)."],
    pdoc=doc("jolicorps","lucie"))
add("etienne-breton-1718", 10, "gandy", "Étienne Breton",
    "Octaïeul (père de Louise Breton)",
    "vers 1718 – 07/09/1790 Saint-Pardoux-le-Neuf (Creuse) · Époux de Marie Barberolle",
    facts=["Fiche propre de Louise Breton : section Parents lue §120. Elle épouse Thomas Bourbon le 01/12/1781 à Aubusson (Creuse) ; mère de François Bourbon (20/02/1790). Louise Breton épouse Thomas Bourbon le 01/12/1781 à Aubusson ; mère de François Bourbon (20/02/1790). Source : arbre jacquesmarly (vérifié fiche par fiche §120)."],
    pdoc=doc("breton","louise"))
add("marie-barberolle", 10, "gandy", "Marie Barberolle",
    "Octaïeule (mère de Louise Breton)",
    "vers 1724 – 12/12/1769 Saint-Pardoux-le-Neuf (Creuse) · Épouse d'Étienne Breton",
    facts=["Louise Breton épouse Thomas Bourbon le 01/12/1781 à Aubusson ; mère de François Bourbon (20/02/1790). Source : arbre jacquesmarly (vérifié fiche par fiche §120)."],
    pdoc=doc("breton","louise"))
add("pierre-charriere", 10, "gandy", "Pierre Charrière",
    "Octaïeul (père de Catherine Charrière)",
    "Époux de Marie Nadalon · Dates inconnues (souche)",
    facts=["Fiche propre de Catherine Charrière : section Parents lue §120. Aucune date portée pour les deux parents. Catherine Charrière épouse Gabriel Liron (vers 1760) ; mère de Marie Liron (12/04/1788 Aubusson). Source : arbre jacquesmarly (vérifié fiche par fiche §120)."],
    pdoc=doc("charriere","catherine"))
add("marie-nadalon", 10, "gandy", "Marie Nadalon",
    "Octaïeule (mère de Catherine Charrière)",
    "Épouse de Pierre Charrière · Dates inconnues (souche)",
    facts=["Catherine Charrière épouse Gabriel Liron (vers 1760) ; mère de Marie Liron (12/04/1788 Aubusson). Source : arbre jacquesmarly (vérifié fiche par fiche §120)."],
    pdoc=doc("charriere","catherine"))
add("ligier-vazeilles", 10, "jeandrot", "Ligier Vazeilles",
    "Octaïeul (père de Jeanne Vazeilles)",
    "vers 1710 – 01/06/1745 Saint-Julien-Près-Herment (Puy-de-Dôme) · Époux de Marie Chassaigne",
    facts=["Fiche propre de Jeanne Vazeilles (03/03/1740 Saint-Julien-Près-Herment – avant 1813) : section Parents lue §120 (registre AD63). Orthographe Chassaigne conservée (distincte de Chassagne, mère de Jean Poty). Jeanne Vazeilles (03/03/1740 Saint-Julien-Près-Herment – avant 1813) épouse Mathieu Gendreau ; mère de François Gendreau (15/08/1772). Source : arbre jacquesmarly (vérifié fiche par fiche §120)."],
    pdoc=doc("vazeilles","jeanne"))
add("marie-chassaigne", 10, "jeandrot", "Marie Chassaigne",
    "Octaïeule (mère de Jeanne Vazeilles)",
    "vers 1710 – 19/03/1751 Saint-Julien-Puy-Lavèze (Puy-de-Dôme) · Épouse de Ligier Vazeilles",
    facts=["Jeanne Vazeilles (03/03/1740 Saint-Julien-Près-Herment – avant 1813) épouse Mathieu Gendreau ; mère de François Gendreau (15/08/1772). Source : arbre jacquesmarly (vérifié fiche par fiche §120)."],
    pdoc=doc("vazeilles","jeanne"))
add("pierre-poty", 10, "jeandrot", "Pierre Poty",
    "Octaïeul (père de Jean Poty)",
    "avant 1787 · Époux de Marie Chassagne · Dates incomplètes (souche)",
    facts=["Fiche propre de Jean Poty (vers 1759 – avant 1813, laboureur sur son acte de mariage de 1787) : section Parents lue §120. Orthographe Chassagne conservée. Jean Poty (vers 1759 – avant 1813) épouse Anne Pelissier le 02/05/1787 à Saint-Julien-Puy-Lavèze ; père de Françoise Pautry (10/08/1787), orthographe Pautry de la fiche de l'enfant (= Poty). Source : arbre jacquesmarly (vérifié fiche par fiche §120)."],
    pdoc=doc("poty","jean"))
add("marie-chassagne", 10, "jeandrot", "Marie Chassagne",
    "Octaïeule (mère de Jean Poty)",
    "avant 1787 · Épouse de Pierre Poty · Dates incomplètes (souche)",
    facts=["Jean Poty (vers 1759 – avant 1813) épouse Anne Pelissier le 02/05/1787 à Saint-Julien-Puy-Lavèze ; père de Françoise Pautry (10/08/1787), orthographe Pautry de la fiche de l'enfant (= Poty). Source : arbre jacquesmarly (vérifié fiche par fiche §120)."],
    pdoc=doc("poty","jean"))
add("jacques-pelissier-1735", 10, "jeandrot", "Jacques Pelissier",
    "Octaïeul (père de Anne Pelissier)",
    "vers 1735 · Époux de Françoise Bonys",
    facts=["Fiche propre d'Anne Pelissier (21/04/1770 Saint-Julien-Puy-Lavèze) : section Parents lue §120 (registre AD63). Le bandeau donne Jacques fils de Michel Pelissier × Halise Viser, non vérifié fiche par fiche, non intégré. Anne Pelissier (21/04/1770 Saint-Julien-Puy-Lavèze) épouse Jean Poty le 02/05/1787 ; mère de Françoise Pautry (10/08/1787). Source : arbre jacquesmarly (vérifié fiche par fiche §120)."],
    pdoc=doc("pelissier","anne"))
add("francoise-bonys", 10, "jeandrot", "Françoise Bonys",
    "Octaïeule (mère de Anne Pelissier)",
    "04/11/1747 Saint-Julien-Près-Herment (Puy-de-Dôme) · Épouse de Jacques Pelissier",
    facts=["Anne Pelissier (21/04/1770 Saint-Julien-Puy-Lavèze) épouse Jean Poty le 02/05/1787 ; mère de Françoise Pautry (10/08/1787). Source : arbre jacquesmarly (vérifié fiche par fiche §120)."],
    pdoc=doc("pelissier","anne"))
add("jacques-ruet", 10, "desoudin", "Jacques Ruet",
    "Octaïeul (père de Anne Ruet)",
    "Malancourt (Meuse) · Époux de Jeanne Genty · Dates inconnues (souche)",
    facts=["Fiche propre d'Anne Ruet (possiblement 1690 Malancourt – avant 1754) : section Parents lue §120. Aucune date portée pour les deux parents. Anne Ruet (possiblement 1690 Malancourt – avant 1754) épouse Nicolas Viard le 09/02/1719 à Malancourt ; mère de François Viard (possiblement 1730). Source : arbre jacquesmarly (vérifié fiche par fiche §120)."],
    pdoc=doc("ruet","anne"))
add("jeanne-genty", 10, "desoudin", "Jeanne Genty",
    "Octaïeule (mère de Anne Ruet)",
    "Malancourt (Meuse) · Épouse de Jacques Ruet · Dates inconnues (souche)",
    facts=["Anne Ruet (possiblement 1690 Malancourt – avant 1754) épouse Nicolas Viard le 09/02/1719 à Malancourt ; mère de François Viard (possiblement 1730). Source : arbre jacquesmarly (vérifié fiche par fiche §120)."],
    pdoc=doc("ruet","anne"))

# ---------- §121 : bandeaux §§117-120 vérifiés — Mélinette/Charpentier, Chambaraud, Thisse, Guyon, Raulet, Jolicor, Vazeilles/Chassaigne, Pelissier/Bonys ----------
add("jean-melinette-pere", 10, "desoudin", "Jean Mélinette",
    "Octaïeul (père de Jean Mélinette)",
    "Malancourt (Meuse) · Époux de Nicole Mauclair · Dates inconnues (souche)",
    facts=["Fiche propre de Jean Mélinette (possiblement 1700 Malancourt – possiblement 1759) : section Parents lue §121 — bandeau §117 vérifié. Homonyme de son père (même prénom Jean), non fusionné. Jean Mélinette (possiblement 1700 Malancourt – possiblement 1759) épouse Marie Charpentier le 17/01/1724 à Malancourt ; père d'Anne Mélinette (vers 1737). Source : arbre jacquesmarly (vérifié fiche par fiche §121)."],
    pdoc=doc("melinette","jean"))
add("nicole-mauclair", 10, "desoudin", "Nicole Mauclair",
    "Octaïeule (mère de Jean Mélinette)",
    "Malancourt (Meuse) · Épouse de Jean Mélinette · Dates inconnues (souche)",
    facts=["Jean Mélinette (possiblement 1700 Malancourt – possiblement 1759) épouse Marie Charpentier le 17/01/1724 à Malancourt ; père d'Anne Mélinette (vers 1737). Source : arbre jacquesmarly (vérifié fiche par fiche §121)."],
    pdoc=doc("melinette","jean"))
add("francois-charpentier-malancourt", 10, "desoudin", "François Charpentier",
    "Octaïeul (père de Marie Charpentier)",
    "Malancourt (Meuse) · Époux de Reine Pierson · Dates inconnues (souche)",
    facts=["Fiche propre de Marie Charpentier (possiblement 1700 Malancourt – possiblement 1759) : section Parents lue §121 — bandeau §117 vérifié. Marie Charpentier (possiblement 1700 Malancourt – possiblement 1759) épouse Jean Mélinette le 17/01/1724 à Malancourt ; mère d'Anne Mélinette (vers 1737). Source : arbre jacquesmarly (vérifié fiche par fiche §121)."],
    pdoc=doc("charpentier","marie"))
add("reine-pierson", 10, "desoudin", "Reine Pierson",
    "Octaïeule (mère de Marie Charpentier)",
    "Malancourt (Meuse) – avant 1724 · Épouse de François Charpentier",
    facts=["Marie Charpentier (possiblement 1700 Malancourt – possiblement 1759) épouse Jean Mélinette le 17/01/1724 à Malancourt ; mère d'Anne Mélinette (vers 1737). Source : arbre jacquesmarly (vérifié fiche par fiche §121)."],
    pdoc=doc("charpentier","marie"))
add("etienne-chambaraud", 10, "gandy", "Étienne Chambaraud",
    "Octaïeul (père de Gilbert Chambaraud)",
    "Époux de Michelle Ratoury · Dates inconnues (souche)",
    facts=["Fiche propre de Gilbert Chambaraud (vers 1766 – avant 1798, tapissier) : section Parents lue §121 — bandeau §117 vérifié. Gilbert Chambaraud (vers 1766 – avant 1798) épouse Antoinette Legros avant 1787 puis Anne Marguerite Tanty le 18/06/1793 à Aubusson ; père de Pierre Chambaraud (vers 1787). Source : arbre jacquesmarly (vérifié fiche par fiche §121)."],
    pdoc=doc("chambaraud","gilbert"))
add("michelle-ratoury", 10, "gandy", "Michelle Ratoury",
    "Octaïeule (mère de Gilbert Chambaraud)",
    "Épouse d'Étienne Chambaraud · Dates inconnues (souche)",
    facts=["Gilbert Chambaraud (vers 1766 – avant 1798) épouse Antoinette Legros avant 1787 puis Anne Marguerite Tanty le 18/06/1793 à Aubusson ; père de Pierre Chambaraud (vers 1787). Source : arbre jacquesmarly (vérifié fiche par fiche §121)."],
    pdoc=doc("chambaraud","gilbert"))
add("jean-pierre-thisse", 11, "hutin", "Jean Pierre Thisse",
    "Ennéaïeul (père de Marie Élisabeth Thisse)",
    "Époux de Marie Élisabeth Pulchen · Dates inconnues (souche)",
    facts=["Fiche propre de Marie Élisabeth Thisse (24/04/1712 Bermering – 10/01/1777 Racrange) : section Parents lue §121 — bandeau §118 vérifié. Marie Élisabeth Thisse (24/04/1712 Bermering – 10/01/1777 Racrange) épouse Philippe Veis le 15/07/1732 à Racrange ; mère de Christine Veis (vers 1746). Source : arbre jacquesmarly (vérifié fiche par fiche §121)."],
    pdoc=doc("thisse","marie+elisabeth"))
add("marie-elisabeth-pulchen", 11, "hutin", "Marie Élisabeth Pulchen",
    "Ennéaïeule (mère de Marie Élisabeth Thisse)",
    "Épouse de Jean Pierre Thisse · Dates inconnues (souche)",
    facts=["Nom porté « Pulchen (Pilgen) » sur la fiche : alias Pilgen conservé. Marie Élisabeth Thisse (24/04/1712 Bermering – 10/01/1777 Racrange) épouse Philippe Veis le 15/07/1732 à Racrange ; mère de Christine Veis (vers 1746). Source : arbre jacquesmarly (vérifié fiche par fiche §121)."],
    pdoc=doc("thisse","marie+elisabeth"))
add("edmond-guyon", 11, "hutin", "Edmond Guyon",
    "Ennéaïeul (père de Jean Denis Guyon)",
    "Racrange et Achain (Moselle) · Époux d'Anne Bonnerose · Dates inconnues (souche)",
    facts=["Fiche propre de Jean Denis Guyon (12/09/1702 Racrange – 07/04/1756 même lieu) : section Parents lue §121 — bandeau §118 vérifié. Jean Denis Guyon (12/09/1702 Racrange – 07/04/1756) épouse Anne Marie Château le 09/12/1724 à Racrange ; père de Jean Guyon (vers 1739). Source : arbre jacquesmarly (vérifié fiche par fiche §121)."],
    pdoc=doc("guyon","jean+denis"))
add("anne-bonnerose", 11, "hutin", "Anne Bonnerose",
    "Ennéaïeule (mère de Jean Denis Guyon)",
    "01/04/1679 Morhange (Moselle) · Épouse d'Edmond Guyon",
    facts=["Jean Denis Guyon (12/09/1702 Racrange – 07/04/1756) épouse Anne Marie Château le 09/12/1724 à Racrange ; père de Jean Guyon (vers 1739). Source : arbre jacquesmarly (vérifié fiche par fiche §121)."],
    pdoc=doc("guyon","jean+denis"))
add("francois-raulet-1665", 11, "raulet", "François Raulet",
    "Ennéaïeul (père de Jean Raulet)",
    "vers 1665 – 06/09/1728 Courouvre (Meuse) · Époux de Marguerite Bisart",
    facts=["Fiche propre de Jean Raulet « le buraliste » (19/04/1707 Courouvre – 23/08/1780 Longchamps-sur-Aire), occurrence 2 lue §121 : section Parents — bandeau §119 vérifié. Homonymes écartés : Jean Raulet 1764 (occurrence 0) et Jean Raulet v.1734 de Bar-le-Duc (occurrence 1) ; François v.1665 ≠ François 1734 (père/fils). Jean Raulet (19/04/1707 Courouvre – 23/08/1780 Longchamps-sur-Aire) épouse Marie Gervaise le 05/02/1731 à Longchamps-sur-Aire ; père de François Raulet (1734). Source : arbre jacquesmarly (vérifié fiche par fiche §121)."],
    pdoc=doc("raulet","jean",2))
add("marguerite-bisart", 11, "raulet", "Marguerite Bisart",
    "Ennéaïeule (mère de Jean Raulet)",
    "Épouse de François Raulet · Dates inconnues (souche)",
    facts=["Jean Raulet (19/04/1707 Courouvre – 23/08/1780 Longchamps-sur-Aire) épouse Marie Gervaise le 05/02/1731 à Longchamps-sur-Aire ; père de François Raulet (1734). Source : arbre jacquesmarly (vérifié fiche par fiche §121)."],
    pdoc=doc("raulet","jean",2))
add("jean-jolicor-ancien", 11, "etienne", "Jean Jolicor",
    "Ennéaïeul (père de François Jolicor)",
    "avant 1705 · Époux de Jeanne Louvent",
    facts=["Fiche propre de François Jolicor (possiblement 1690 – avant 1733 Saint-Mihiel) : section Parents lue §121 — bandeau §120 vérifié. Le bandeau amont (Jean Jolicor †<1665 × Jeanne Vyard ; François Louvent × Marie Hacquin) reste non vérifié, non intégré. François Jolicor (possiblement 1690 – avant 1733 Saint-Mihiel) épouse Jeanne Boulanger le 27/01/1705 à Neuville-en-Verdunois (Meuse) ; père de Lucie Jolicorps (vers 1710). Source : arbre jacquesmarly (vérifié fiche par fiche §121)."],
    pdoc=doc("jolicor","francois"))
add("jeanne-louvent", 11, "etienne", "Jeanne Louvent",
    "Ennéaïeule (mère de François Jolicor)",
    "Épouse de Jean Jolicor · Dates inconnues (souche)",
    facts=["François Jolicor (possiblement 1690 – avant 1733 Saint-Mihiel) épouse Jeanne Boulanger le 27/01/1705 à Neuville-en-Verdunois (Meuse) ; père de Lucie Jolicorps (vers 1710). Source : arbre jacquesmarly (vérifié fiche par fiche §121)."],
    pdoc=doc("jolicor","francois"))
add("francois-vazeille", 11, "jeandrot", "François Vazeille",
    "Ennéaïeul (père de Ligier Vazeilles)",
    "avant 1736 · Époux de Marie Jaby",
    facts=["Fiche propre de Ligier Vazeilles (vers 1710 – 01/06/1745 Bajouve), occurrence 1 lue §121 (l'occurrence 0 est son fils Ligier, né le 02/10/1742) : section Parents — bandeau §120 vérifié. Orthographe Vazeille (le père) conservée. Ligier Vazeilles (vers 1710 – 01/06/1745) épouse Marie Chassaigne le 17/11/1738 à Saint-Julien-Près-Herment ; père de Jeanne Vazeilles (03/03/1740). Source : arbre jacquesmarly (vérifié fiche par fiche §121)."],
    pdoc=doc("vazeilles","ligier",1))
add("marie-jaby", 11, "jeandrot", "Marie Jaby",
    "Ennéaïeule (mère de Ligier Vazeilles)",
    "vers 1680 · Épouse de François Vazeille",
    facts=["Ligier Vazeilles (vers 1710 – 01/06/1745) épouse Marie Chassaigne le 17/11/1738 à Saint-Julien-Près-Herment ; père de Jeanne Vazeilles (03/03/1740). Source : arbre jacquesmarly (vérifié fiche par fiche §121)."],
    pdoc=doc("vazeilles","ligier",1))
add("ligier-chassaigne-1680", 11, "jeandrot", "Ligier Chassaigne",
    "Ennéaïeul (père de Marie Chassaigne)",
    "vers 1680 · Époux d'une inconnue · Dates incomplètes (souche)",
    facts=["Fiche propre de Marie Chassaigne (vers 1710 – 19/03/1751 Saint-Julien-Puy-Lavèze) : section Parents lue §121 — la fiche donne le père Ligier et une mère « ? ? » non nommée. Marie Chassaigne (vers 1710 – 19/03/1751) épouse Ligier Vazeilles le 17/11/1738 à Saint-Julien-Près-Herment ; mère de Jeanne Vazeilles (1740). Opposition au mariage formulée par Antoinette Bru, levée par l'Official (acte de 1738). Source : arbre jacquesmarly (vérifié fiche par fiche §121)."],
    pdoc=doc("chassaigne","marie"))
add("mere-inconnue-chassaigne", 11, "jeandrot", "Mère inconnue de Marie Chassaigne",
    "Ennéaïeule (mère de Marie Chassaigne)",
    "Épouse de Ligier Chassaigne · Dates inconnues (souche)",
    facts=["Marie Chassaigne (vers 1710 – 19/03/1751) épouse Ligier Vazeilles le 17/11/1738 à Saint-Julien-Près-Herment ; mère de Jeanne Vazeilles (1740). Opposition au mariage formulée par Antoinette Bru, levée par l'Official (acte de 1738). Source : arbre jacquesmarly (vérifié fiche par fiche §121)."],
    cls="mention",
    pdoc=doc("chassaigne","marie"))
add("michel-pelissier-pere", 11, "jeandrot", "Michel Pelissier",
    "Ennéaïeul (père de Jacques Pelissier)",
    "avant 1765 · Époux d'Halise Viser",
    facts=["Fiche propre de Jacques Pelissier (vers 1735, laboureur puis cultivateur) : section Parents lue §121 — bandeau §120 vérifié. Le Michel père (†<1765) ≠ Michel fils (21/07/1767 – 23/01/1776), son petit-fils. Jacques Pelissier (vers 1735) épouse Françoise Bonys le 05/02/1765 à Saint-Julien-Puy-Lavèze ; père d'Anne Pelissier (1770). Source : arbre jacquesmarly (vérifié fiche par fiche §121)."],
    pdoc=doc("pelissier","jacques"))
add("halise-viser", 11, "jeandrot", "Halise Viser",
    "Ennéaïeule (mère de Jacques Pelissier)",
    "Épouse de Michel Pelissier · Dates inconnues (souche)",
    facts=["Jacques Pelissier (vers 1735) épouse Françoise Bonys le 05/02/1765 à Saint-Julien-Puy-Lavèze ; père d'Anne Pelissier (1770). Source : arbre jacquesmarly (vérifié fiche par fiche §121)."],
    pdoc=doc("pelissier","jacques"))
add("gilbert-boni", 11, "jeandrot", "Gilbert Boni",
    "Ennéaïeul (père de Françoise Bonys)",
    "vers 1710 · Époux de Marie Gendraud",
    facts=["Fiche propre de Françoise Bonys (04/11/1747 Saint-Julien-Près-Herment) : section Parents lue §121. Orthographe Boni (le père) / Bonys (la fille) conservée. Françoise Bonys (04/11/1747 Saint-Julien-Près-Herment) épouse Jacques Pelissier le 05/02/1765 ; mère d'Anne Pelissier (1770). Source : arbre jacquesmarly (vérifié fiche par fiche §121)."],
    pdoc=doc("bonys","francoise"))
add("marie-gendraud-1708", 11, "jeandrot", "Marie Gendraud",
    "Ennéaïeule (mère de Françoise Bonys)",
    "vers 1708 – 24/03/1784 Saint-Julien-Puy-Lavèze · Épouse de Gilbert Boni",
    facts=["Françoise Bonys (04/11/1747 Saint-Julien-Près-Herment) épouse Jacques Pelissier le 05/02/1765 ; mère d'Anne Pelissier (1770). Source : arbre jacquesmarly (vérifié fiche par fiche §121)."],
    pdoc=doc("bonys","francoise"))

# ---------- §122 : parents des couples §117 (maris) — Bacaud, Kualussek, Gandy, Mallet, Prunevielle, Verdier ----------
add("michel-bacaud-pere", 10, "gandy", "Michel Bacaud",
    "Octaïeul (père de Michel Bacaud)",
    "avant 1802 · Époux de Léonarde Lecour · Dates incomplètes (souche)",
    facts=["Fiche propre de Michel Bacaud (01/11/1764 Aubusson, tapissier puis marchand et débitant de tabacs) : section Parents lue §122. Homonyme de son père (même prénom Michel), non fusionné. Michel Bacaud (01/11/1764 Aubusson) épouse Marie Langlois le 30/10/1786 à Aubusson puis Christine Mauricaud le 12/07/1802 ; père de François Bacaud (23/03/1788). Source : arbre jacquesmarly (vérifié fiche par fiche §122)."],
    pdoc=doc("bacaud","michel"))
add("leonarde-lecour", 10, "gandy", "Léonarde Lecour",
    "Octaïeule (mère de Michel Bacaud)",
    "avant 1802 · Épouse de Michel Bacaud · Dates incomplètes (souche)",
    facts=["Michel Bacaud (01/11/1764 Aubusson) épouse Marie Langlois le 30/10/1786 à Aubusson puis Christine Mauricaud le 12/07/1802 ; père de François Bacaud (23/03/1788). Source : arbre jacquesmarly (vérifié fiche par fiche §122)."],
    pdoc=doc("bacaud","michel"))
add("georges-kualussek", 10, "gandy", "Georges Kualussek",
    "Octaïeul (père de François Kualussek)",
    "Mollvreitz (Bohême) · Époux d'Élisabeth Chorier · Dates inconnues (souche)",
    facts=["Fiche propre de François Kualussek (probablement prisonnier de guerre autrichien au dépôt d'Aubusson en 1798, tailleur d'habit en 1819) : section Parents lue §122. François Kualussek épouse Anne Marguerite Tanty le 14/02/1798 à Aubusson (26 pluviôse an VI) ; père de Marie Kalousset (24/03/1799). Source : arbre jacquesmarly (vérifié fiche par fiche §122)."],
    pdoc=doc("kualussek","francois"))
add("elisabeth-chorier", 10, "gandy", "Élisabeth Chorier",
    "Octaïeule (mère de François Kualussek)",
    "Mollvreitz (Bohême) · Épouse de Georges Kualussek · Dates inconnues (souche)",
    facts=["François Kualussek épouse Anne Marguerite Tanty le 14/02/1798 à Aubusson (26 pluviôse an VI) ; père de Marie Kalousset (24/03/1799). Source : arbre jacquesmarly (vérifié fiche par fiche §122)."],
    pdoc=doc("kualussek","francois"))
add("pierre-gandy-pere", 10, "gandy", "Pierre Gandy",
    "Octaïeul (père de Pierre Gandy)",
    "Époux d'Anne Fradet · Dates inconnues (souche)",
    facts=["Fiche propre de Pierre Gandy (06/05/1760 Saint-Pardoux-le-Neuf – 06/06/1815 Aubusson, journalier), occurrence 1 lue §122 (l'occurrence 0 est Pierre Gandy, né le 31/10/1825, son petit-fils) : section Parents. Homonyme de son père (même prénom Pierre), non fusionné. Pierre Gandy (06/05/1760 – 06/06/1815) épouse Jeanne Francillon le 19/01/1790 à Alleyrat puis Marie Anne Crepiat le 29/03/1799 à Felletin ; père de Léger Gandy (1800) de la seconde union. Source : arbre jacquesmarly (vérifié fiche par fiche §122)."],
    pdoc=doc("gandy","pierre",1))
add("anne-fradet", 10, "gandy", "Anne Fradet",
    "Octaïeule (mère de Pierre Gandy)",
    "Épouse de Pierre Gandy · Dates inconnues (souche)",
    facts=["Pierre Gandy (06/05/1760 – 06/06/1815) épouse Jeanne Francillon le 19/01/1790 à Alleyrat puis Marie Anne Crepiat le 29/03/1799 à Felletin ; père de Léger Gandy (1800) de la seconde union. Source : arbre jacquesmarly (vérifié fiche par fiche §122)."],
    pdoc=doc("gandy","pierre",1))
add("x-mallet-1650", 10, "malet", "X Mallet",
    "Octaïeul (père de Pierre Mallet)",
    "vers 1650 · Époux d'une inconnue · Prénom inconnu (source : « X Mallet »)",
    facts=["Fiche propre de Pierre Mallet (avant 1670 – avant 1720, Lachaussée) : section Parents lue §122 — père porté « X Mallet » (prénom inconnu), frère Guillaume relevé comme témoin au mariage de 1696. Pierre Mallet (avant 1670 – avant 1720) épouse Marie Lefebure le 23/02/1696 à Lachaussée-de-Picquigny (registres AD80) ; père de Claude Mallet (03/03/1699). Source : arbre jacquesmarly (vérifié fiche par fiche §122)."],
    pdoc=doc("mallet","pierre"))
add("mere-inconnue-mallet", 10, "malet", "Mère inconnue de Pierre Mallet",
    "Octaïeule (mère de Pierre Mallet)",
    "Épouse de X Mallet · Dates inconnues (souche)",
    facts=["Pierre Mallet (avant 1670 – avant 1720) épouse Marie Lefebure le 23/02/1696 à Lachaussée-de-Picquigny (registres AD80) ; père de Claude Mallet (03/03/1699). Source : arbre jacquesmarly (vérifié fiche par fiche §122)."],
    cls="mention",
    pdoc=doc("mallet","pierre"))
add("x-prunevielle", 10, "jeandrot", "X Prunevielle",
    "Octaïeul (père de Antoine Prunevielle)",
    "Époux d'une inconnue · Prénom inconnu (source : « X Prunevielle »)",
    facts=["Fiche propre d'Antoine Prunevielle (vers 1745 – 14/04/1817 Bosjean, cultivateur) : section Parents lue §122 — père porté « X Prunevielle » (prénom inconnu). Antoine Prunevielle (vers 1745 – 14/04/1817) épouse Marguerite Many avant 1780 puis Magdeleine Tartry vers 1780 (seconde union relevée §122, non intégrée comme couple) ; père de Mathieu Prunevielle (vers 1777) de la première union. Source : arbre jacquesmarly (vérifié fiche par fiche §122)."],
    pdoc=doc("prunevielle","antoine"))
add("mere-inconnue-prunevielle", 10, "jeandrot", "Mère inconnue d'Antoine Prunevielle",
    "Octaïeule (mère de Antoine Prunevielle)",
    "Épouse de X Prunevielle · Dates inconnues (souche)",
    facts=["Antoine Prunevielle (vers 1745 – 14/04/1817) épouse Marguerite Many avant 1780 puis Magdeleine Tartry vers 1780 (seconde union relevée §122, non intégrée comme couple) ; père de Mathieu Prunevielle (vers 1777) de la première union. Source : arbre jacquesmarly (vérifié fiche par fiche §122)."],
    cls="mention",
    pdoc=doc("prunevielle","antoine"))
add("guillaume-verdier-1730", 10, "jeandrot", "Guillaume Verdier",
    "Octaïeul (père de Jean Verdier)",
    "vers 1730 · Époux d'Anne Roudet",
    facts=["Fiche propre de Jean Verdier (10/08/1755 Bourg-Lastic – 31/07/1830), occurrence 4 lue §122 (occurrences 0 à 3 : Jean Verdier v.1780 fils de Guillaume, †1817 fils de François, v.1770 fils de Jacque, « Moullon » v.1780 × Bourjon — homonymes écartés) : section Parents. Guillaume et Anne sont aussi parents du Jean Verdier v.1780 (fratrie), lien non posé (contrainte 1 groupe = 1 enfant). Jean Verdier (10/08/1755 Bourg-Lastic – 31/07/1830) épouse Marie Tronche le 14/02/1775 à Bourg-Lastic ; père de Jeanne Verdier (vers 1781). Source : arbre jacquesmarly (vérifié fiche par fiche §122)."],
    pdoc=doc("verdier","jean",4))
add("anne-roudet", 10, "jeandrot", "Anne Roudet",
    "Octaïeule (mère de Jean Verdier)",
    "Épouse de Guillaume Verdier · Dates inconnues (souche)",
    facts=["Jean Verdier (10/08/1755 Bourg-Lastic – 31/07/1830) épouse Marie Tronche le 14/02/1775 à Bourg-Lastic ; père de Jeanne Verdier (vers 1781). Source : arbre jacquesmarly (vérifié fiche par fiche §122)."],
    pdoc=doc("verdier","jean",4))

# ---------- §123 : parents des épouses §117 — Langlois, Tronche, Tanty, Crepiat ----------
add("x-langlois", 10, "gandy", "X Langlois",
    "Octaïeul (père de Marie Langlois)",
    "Époux d'une inconnue · Prénom inconnu (source : « X Langlois »)",
    facts=["Fiche propre de Marie Langlois (†avant 1802, épouse Michel Bacaud le 30/10/1786 à Aubusson) : section Parents lue §123 — père porté « X Langlois » (prénom inconnu). Marie Langlois (avant 1802) épouse Michel Bacaud le 30/10/1786 à Aubusson ; mère de François Bacaud (23/03/1788). Source : arbre jacquesmarly (vérifié fiche par fiche §123)."],
    pdoc=doc("langlois","marie"))
add("mere-inconnue-langlois", 10, "gandy", "Mère inconnue de Marie Langlois",
    "Octaïeule (mère de Marie Langlois)",
    "Épouse de X Langlois · Dates inconnues (souche)",
    facts=["Marie Langlois (avant 1802) épouse Michel Bacaud le 30/10/1786 à Aubusson ; mère de François Bacaud (23/03/1788). Source : arbre jacquesmarly (vérifié fiche par fiche §123)."],
    cls="mention",
    pdoc=doc("langlois","marie"))
add("antoine-tronche", 10, "jeandrot", "Antoine Tronche",
    "Octaïeul (père de Marie Tronche)",
    "vers 1734 – avant le 06/02/1769 Bourg-Lastic (Puy-de-Dôme) · Époux de Marguerite Debail",
    facts=["Fiche propre de Marie Tronche (vers le 30/10/1757 Bourg-Lastic – 08/04/1816) : section Parents lue §123. Marie Tronche (vers 1757 – 08/04/1816) épouse Jean Verdier le 14/02/1775 à Bourg-Lastic ; mère de Jeanne Verdier (vers 1781). Source : arbre jacquesmarly (vérifié fiche par fiche §123)."],
    pdoc=doc("tronche","marie"))
add("marguerite-debail", 10, "jeandrot", "Marguerite Debail",
    "Octaïeule (mère de Marie Tronche)",
    "vers 1735 Bourg-Lastic – 21/06/1777 Le Moulin de Chez François, Bourg-Lastic (Puy-de-Dôme) · Épouse d'Antoine Tronche",
    facts=["Nom porté « Debail (Debal) » sur la fiche : alias Debal conservé. Marie Tronche (vers 1757 – 08/04/1816) épouse Jean Verdier le 14/02/1775 à Bourg-Lastic ; mère de Jeanne Verdier (vers 1781). Source : arbre jacquesmarly (vérifié fiche par fiche §123)."],
    pdoc=doc("tronche","marie"))
add("jean-tanty", 10, "gandy", "Jean Tanty",
    "Octaïeul (père de Anne Marguerite Tanty)",
    "Époux de Léonarde Lamarche · Dates inconnues (souche)",
    facts=["Fiche propre d'Anne Marguerite Tanty (vers 1766 Aubusson) : section Parents lue §123. Anne Marguerite Tanty (vers 1766 Aubusson) épouse Gilbert Chambaraud le 18/06/1793 à Aubusson puis François Kualussek le 14/02/1798 ; mère de Marie Kalousset (1799) de la seconde union — identité unique confirmée sur sa fiche, aucun doublon. Source : arbre jacquesmarly (vérifié fiche par fiche §123)."],
    pdoc=doc("tanty","anne+marguerite"))
add("leonarde-lamarche", 10, "gandy", "Léonarde Lamarche",
    "Octaïeule (mère de Anne Marguerite Tanty)",
    "Épouse de Jean Tanty · Dates inconnues (souche)",
    facts=["Anne Marguerite Tanty (vers 1766 Aubusson) épouse Gilbert Chambaraud le 18/06/1793 à Aubusson puis François Kualussek le 14/02/1798 ; mère de Marie Kalousset (1799) de la seconde union — identité unique confirmée sur sa fiche, aucun doublon. Source : arbre jacquesmarly (vérifié fiche par fiche §123)."],
    pdoc=doc("tanty","anne+marguerite"))
add("rene-crepiat", 10, "gandy", "René Crépiat",
    "Octaïeul (père de Marie Anne Crepiat)",
    "vers 1739 – 27/06/1793 Felletin (Creuse) · Époux de Jeanne Bourbon",
    facts=["Fiche propre de Marie Anne Crepiat (vers 1761 Felletin – 22/12/1840 Aubusson, journalière) : section Parents lue §123. Marie Anne Crepiat (vers 1761 Felletin – 22/12/1840 Aubusson) épouse Pierre Gandy le 29/03/1799 à Felletin ; mère de Léger Gandy (1800). Source : arbre jacquesmarly (vérifié fiche par fiche §123)."],
    pdoc=doc("crepiat","marie+anne"))
add("jeanne-bourbon-1752", 10, "gandy", "Jeanne Bourbon",
    "Octaïeule (mère de Marie Anne Crepiat)",
    "vers 1752 – 27/04/1802 Marcelleix, Le Mas-d'Artige (Creuse) · Épouse de René Crépiat",
    facts=["ANOMALIE DE SOURCE : Geneanet signale la mère âgée de 9 ans à la naissance de Marie Anne (v.1752 pour v.1761) — dates approximatives conservées telles quelles, rattachement à confirmer sur les actes de Felletin. Marie Anne Crepiat (vers 1761 Felletin – 22/12/1840 Aubusson) épouse Pierre Gandy le 29/03/1799 à Felletin ; mère de Léger Gandy (1800). Source : arbre jacquesmarly (vérifié fiche par fiche §123)."],
    pdoc=doc("crepiat","marie+anne"))

# ---------- §124 : parents des couples génération 10 raulet (§119) ----------
add("francois-gervaise-1676", 11, "raulet", "François Gervaise",
    "Endécaïeul (père de Marie Gervaise)",
    "31/01/1676 Chaumont-sur-Aire (Meuse) – 25/08/1753 Longchamps-sur-Aire · Époux de Ludivine Colson",
    facts=["Fiche propre de Marie Gervaise (22/05/1707 Longchamps – 15/09/1785) : section Parents lue §124. Marie Gervaise (22/05/1707 – 15/09/1785) épouse Jean Raulet le 05/02/1731 à Longchamps-sur-Aire ; mère de Marie Raulet (vers 1732) — Jean Raulet ici = le Jean de Courouvre (19/04/1707 – 23/08/1780). Source : arbre jacquesmarly (vérifié fiche par fiche §124)."],
    pdoc=doc("gervaise","marie"))
add("ludivine-colson", 11, "raulet", "Ludivine Colson",
    "Endécaïeule (mère de Marie Gervaise)",
    "30/01/1681 Longchamps-sur-Aire – 20/11/1743 Longchamps-sur-Aire · Épouse de François Gervaise",
    facts=["Marie Gervaise (22/05/1707 – 15/09/1785) épouse Jean Raulet le 05/02/1731 à Longchamps-sur-Aire ; mère de Marie Raulet (vers 1732) — Jean Raulet ici = le Jean de Courouvre (19/04/1707 – 23/08/1780). Source : arbre jacquesmarly (vérifié fiche par fiche §124)."],
    pdoc=doc("gervaise","marie"))
add("andre-revigny", 11, "raulet", "André Revigny",
    "Endécaïeul (père de Claude Revigny)",
    "vers 1670 – avant le 23/02/1725 · Époux de Marie Delafaim",
    facts=["Fiche propre de Claude Revigny (vers 1700 – 02/12/1770, « décédé d'une attaque d'apoplexie ») : section Parents lue §124. Claude Revigny (vers 1700 – 02/12/1770) épouse Catherine Humblot le 06/02/1725 à Longchamps-sur-Aire ; père de Marie Revigny (24/01/1734 – 31/01/1808). Source : arbre jacquesmarly (vérifié fiche par fiche §124)."],
    pdoc=doc("revigny","claude"))
add("marie-delafaim", 11, "raulet", "Marie Delafaim",
    "Endécaïeule (mère de Claude Revigny)",
    "vers 1670 . Dates du couple estimées par la source",
    facts=["Épouse d'André Revigny. Claude Revigny (vers 1700 – 02/12/1770) épouse Catherine Humblot le 06/02/1725 à Longchamps-sur-Aire ; père de Marie Revigny (24/01/1734 – 31/01/1808). Source : arbre jacquesmarly (vérifié fiche par fiche §124)."],
    pdoc=doc("revigny","claude"))
add("pere-inconnu-humblot", 11, "raulet", "Père inconnu de Catherine Humblot",
    "Endécaïeul (père de Catherine Humblot)",
    "Père de l'enfant naturel · Identité inconnue (souche)",
    facts=["Catherine Humblot (1701 Longchamps – 1769) épouse Claude Revigny le 06/02/1725 à Longchamps-sur-Aire ; mère de Marie Revigny (1734). Source : arbre jacquesmarly (vérifié fiche par fiche §124)."],
    cls="mention",
    pdoc=doc("humblot","catherine"))
add("marguerite-humblot-1665", 11, "raulet", "Marguerite Humblot",
    "Endécaïeule (mère de Catherine Humblot)",
    "18/04/1665 Longchamps-sur-Aire – avant le 23/02/1725 · Mère de Catherine Humblot",
    facts=["Fiche propre de Catherine Humblot (bapt. 24/02/1701, « Enfant naturel ») : section Parents lue §124 — mère seule nommée, père « ? ? ». Catherine Humblot (1701 Longchamps – 1769) épouse Claude Revigny le 06/02/1725 à Longchamps-sur-Aire ; mère de Marie Revigny (1734). Source : arbre jacquesmarly (vérifié fiche par fiche §124)."],
    pdoc=doc("humblot","catherine"))
add("nicolas-doxin", 11, "raulet", "Nicolas Doxin",
    "Endécaïeul (père de Jean Doxin (vers 1693))",
    "Époux de Nicolle Galhorgne · Dates inconnues (souche)",
    facts=["Fiche propre de Jean Doxin (vers 1693 Longchamps actuel – 16/01/1776), occurrence 1 (celle de l'arbre, épouse Barbe Collignon le 15/01/1726 à Courouvre) : section Parents lue §124 — le défaut sans occurrence est un homonyme postérieur (né en 1753, fils de Nicolas Dauxin × Lucie Janvier, écarté). Jean Doxin (vers 1693 – 16/01/1776) épouse Barbe Collignon le 15/01/1726 à Courouvre ; père de Nicolas Dauxin (01/10/1729 – 06/02/1800) — les variantes Doxin/Dauxin sont conservées comme sur la fiche. Source : arbre jacquesmarly (vérifié fiche par fiche §124)."],
    pdoc=doc("doxin","jean",1))
add("nicolle-galhorgne", 11, "raulet", "Nicolle Galhorgne",
    "Endécaïeule (mère de Jean Doxin (vers 1693))",
    "Épouse de Nicolas Doxin · Dates inconnues (souche)",
    facts=["Jean Doxin (vers 1693 – 16/01/1776) épouse Barbe Collignon le 15/01/1726 à Courouvre ; père de Nicolas Dauxin (01/10/1729 – 06/02/1800) — les variantes Doxin/Dauxin sont conservées comme sur la fiche. Source : arbre jacquesmarly (vérifié fiche par fiche §124)."],
    pdoc=doc("doxin","jean",1))
add("cristophe-collignon", 11, "raulet", "Cristophe Collignon",
    "Endécaïeul (père de Barbe Collignon)",
    "Époux de Barbe Cordier · Dates inconnues (souche)",
    facts=["Fiche propre de Barbe Collignon (22/06/1701 Courouvre – 22/06/1775 Longchamps), occurrence 1 (celle de l'arbre, épouse Jean Doxin en 1726) : section Parents lue §124 — le défaut sans occurrence est une homonyme de Savonnières sans lien, écartée. Prénom « Cristophe » conservé tel que porté. Barbe Collignon (22/06/1701 – 22/06/1775) épouse Jean Doxin le 15/01/1726 à Courouvre ; mère de Nicolas Dauxin (1729). Source : arbre jacquesmarly (vérifié fiche par fiche §124)."],
    pdoc=doc("collignon","barbe",1))
add("barbe-cordier", 11, "raulet", "Barbe Cordier",
    "Endécaïeule (mère de Barbe Collignon)",
    "Épouse de Cristophe Collignon · Dates inconnues (souche)",
    facts=["Barbe Collignon (22/06/1701 – 22/06/1775) épouse Jean Doxin le 15/01/1726 à Courouvre ; mère de Nicolas Dauxin (1729). Source : arbre jacquesmarly (vérifié fiche par fiche §124)."],
    pdoc=doc("collignon","barbe",1))
add("jean-janvier-1665", 11, "raulet", "Jean Janvier",
    "Endécaïeul (père de Nicolas Janvier)",
    "vers 1665 – 06/02/1727 Rignaucourt - Mondrecourt (Meuse) · Époux de Marie Richier",
    facts=["Fiche propre de Nicolas Janvier (15/06/1704 Longchamps – 27/09/1763 Pierrefitte-sur-Aire) : section Parents lue §124 — Jean y est le père (le « François » d'une autre relevée §119 est écarté, Nicolas retenu). Nicolas Janvier (1704 – 1763) épouse Barbe Bigeard le 12/11/1727 à Issoncourt puis Marie Mangeot le 07/01/1733 à Bar-le-Duc ; père de Lucie Janvier (16/01/1728 – 23/03/1785) de la première union. Source : arbre jacquesmarly (vérifié fiche par fiche §124)."],
    pdoc=doc("janvier","nicolas"))
add("marie-richier", 11, "raulet", "Marie Richier",
    "Endécaïeule (mère de Nicolas Janvier)",
    "vers 1657 – 29/11/1733 Belrain (Meuse) · Épouse de Jean Janvier",
    facts=["Nicolas Janvier (1704 – 1763) épouse Barbe Bigeard le 12/11/1727 à Issoncourt puis Marie Mangeot le 07/01/1733 à Bar-le-Duc ; père de Lucie Janvier (16/01/1728 – 23/03/1785) de la première union. Source : arbre jacquesmarly (vérifié fiche par fiche §124)."],
    pdoc=doc("janvier","nicolas"))
add("nicolas-bigeard-1645", 11, "raulet", "Nicolas Bigeard",
    "Endécaïeul (père de Barbe Bigeard)",
    "1645 – avant 1727 Issoncourt (Meuse) · Époux de Marie Legrosdidier",
    facts=["Fiche propre de Barbe Bigeard (bapt. 04/07/1700 Issoncourt – 30/07/1732 Mondrecourt) : section Parents lue §124. Barbe Bigeard (1700 – 1732) épouse Nicolas Janvier le 12/11/1727 à Issoncourt ; mère de Lucie Janvier (1728) — le second mariage de Nicolas (1733, Marie Mangeot) est mentionné sur la fiche de Lucie, sans lien posé. Source : arbre jacquesmarly (vérifié fiche par fiche §124)."],
    pdoc=doc("bigeard","barbe"))
add("marie-legrosdidier", 11, "raulet", "Marie Legrosdidier",
    "Endécaïeule (mère de Barbe Bigeard)",
    "vers 1664 – 01/02/1726 Issoncourt (Meuse) · Épouse de Nicolas Bigeard",
    facts=["Barbe Bigeard (1700 – 1732) épouse Nicolas Janvier le 12/11/1727 à Issoncourt ; mère de Lucie Janvier (1728) — le second mariage de Nicolas (1733, Marie Mangeot) est mentionné sur la fiche de Lucie, sans lien posé. Source : arbre jacquesmarly (vérifié fiche par fiche §124)."],
    pdoc=doc("bigeard","barbe"))
add("noel-bardot-1664", 11, "raulet", "Noël Bardot",
    "Endécaïeul (père de Nicolas Bardot (1689))",
    "08/09/1664 Rosnes (Meuse) – 19/01/1721 Rosnes · Époux de Marguerite Humbert",
    facts=["Fiche propre de Nicolas Bardot (15/06/1689 Rosnes – 18/04/1743 Rosnes), occurrence 11 (celle de l'arbre, épouse Lucie Brichard en 1718) : section Parents lue §124 — les occurrences 1 à 10 sont des homonymes (le né en 1722 par défaut, fils du couple ici inséré ; le né en 1759, descendant écarté). Nicolas Bardot (1689 – 1743) épouse Lucie Brichard le 29/01/1718 à Rosnes ; père de Christophe Bardot (02/01/1727 – 21/11/1783). Source : arbre jacquesmarly (vérifié fiche par fiche §124)."],
    pdoc=doc("bardot","nicolas",11))
add("marguerite-humbert-1665", 11, "raulet", "Marguerite Humbert",
    "Endécaïeule (mère de Nicolas Bardot (1689))",
    "1665 Rosnes – Épouse de Noël Bardot",
    facts=["Nicolas Bardot (1689 – 1743) épouse Lucie Brichard le 29/01/1718 à Rosnes ; père de Christophe Bardot (02/01/1727 – 21/11/1783). Source : arbre jacquesmarly (vérifié fiche par fiche §124)."],
    pdoc=doc("bardot","nicolas",11))
add("jacques-brichard-1652", 11, "raulet", "Jacques Brichard",
    "Endécaïeul (père de Lucie Brichard)",
    "09/06/1652 Rosnes (Meuse) – 17/02/1724 Rosnes · Époux de Jeanne Herbillon",
    facts=["Fiche propre de Lucie Brichard (04/04/1695 Rosnes – 06/12/1754 Rosnes) : section Parents lue §124. Lucie Brichard (1695 – 1754) épouse Nicolas Bardot le 29/01/1718 à Rosnes ; mère de Christophe Bardot (1727). Source : arbre jacquesmarly (vérifié fiche par fiche §124)."],
    pdoc=doc("brichard","lucie"))
add("jeanne-herbillon", 11, "raulet", "Jeanne Herbillon",
    "Endécaïeule (mère de Lucie Brichard)",
    "24/08/1667 Rosnes – 11/05/1738 Raival (Meuse) · Épouse de Jacques Brichard",
    facts=["Lucie Brichard (1695 – 1754) épouse Nicolas Bardot le 29/01/1718 à Rosnes ; mère de Christophe Bardot (1727). Source : arbre jacquesmarly (vérifié fiche par fiche §124)."],
    pdoc=doc("brichard","lucie"))
add("dominique-richard", 11, "raulet", "Dominique Richard",
    "Endécaïeul (père de Claude Richard (de Seigneulles))",
    "12/04/1678 Érize-la-Brûlée (Meuse) – 12/05/1748 Érize-la-Brûlée · Époux d'Anne Brulefer",
    facts=["Fiche propre de Claude Richard (Seigneulles, †avant 1757) : section Parents lue §124. Claude Richard (†avant 1757 Seigneulles) épouse Anne Antoine le 04/02/1733 à Seigneulles ; père d'Anne Richard (28/11/1733 – 14/05/1814). Source : arbre jacquesmarly (vérifié fiche par fiche §124)."],
    pdoc=doc("richard","claude"))
add("anne-brulefer", 11, "raulet", "Anne Brulefer",
    "Endécaïeule (mère de Claude Richard (de Seigneulles))",
    "27/12/1673 Érize-la-Brûlée – 04/12/1742 Érize-la-Brûlée · Épouse de Dominique Richard",
    facts=["Claude Richard (†avant 1757 Seigneulles) épouse Anne Antoine le 04/02/1733 à Seigneulles ; père d'Anne Richard (28/11/1733 – 14/05/1814). Source : arbre jacquesmarly (vérifié fiche par fiche §124)."],
    pdoc=doc("richard","claude"))
add("francois-anthoine-1656", 11, "raulet", "François Anthoine",
    "Endécaïeul (père de Anne Antoine)",
    "vers 1656 Seigneulles – 27/03/1716 Seigneulles · Époux de Lucie Maginot",
    facts=["Fiche propre d'Anne Antoine (05/03/1708 Seigneulles) : section Parents lue §124 — le patronyme est porté « Anthoine » chez le père et « Antoine » chez la fille, graphies conservées. Anne Antoine (05/03/1708 Seigneulles) épouse Claude Richard le 04/02/1733 à Seigneulles ; mère d'Anne Richard (1733). Source : arbre jacquesmarly (vérifié fiche par fiche §124)."],
    pdoc=doc("antoine","anne"))
add("lucie-maginot-1682", 11, "raulet", "Lucie Maginot",
    "Endécaïeule (mère de Anne Antoine)",
    "15/10/1682 Seigneulles – 22/09/1715 Seigneulles · Épouse de François Anthoine",
    facts=["Anne Antoine (05/03/1708 Seigneulles) épouse Claude Richard le 04/02/1733 à Seigneulles ; mère d'Anne Richard (1733). Source : arbre jacquesmarly (vérifié fiche par fiche §124)."],
    pdoc=doc("antoine","anne"))

# ---------- §125 : parents des couples génération 10 hutin (§118) ----------
add("pere-inconnu-huttin-1712", 11, "hutin", "Père inconnu de François Huttin",
    "Endécaïeul (père de François Huttin (1712))",
    "Père de François Huttin (1712) · Identité inconnue (souche)",
    facts=["François Huttin (21/03/1712 Beauvée) épouse Marie Roussel le 01/06/1739 à Broussey-en-Blois ; père d'Antoine Huttin (25/04/1740 – 14/12/1791) — le couple inséré §118 est celui-ci ; sa fiche propre n'affiche aucun parent : souches des deux côtés, cartes « mention » insérées pour rappeler l'absence (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §125)."],
    cls="mention",
    pdoc=doc("huttin","francois"))
add("mere-inconnue-huttin-1712", 11, "hutin", "Mère inconnue de François Huttin",
    "Endécaïeule (mère de François Huttin (1712))",
    "Mère de François Huttin (1712) · Dates inconnues (souche)",
    facts=["François Huttin (21/03/1712 Beauvée) épouse Marie Roussel le 01/06/1739 à Broussey-en-Blois ; père d'Antoine Huttin (25/04/1740 – 14/12/1791) — le couple inséré §118 est celui-ci ; sa fiche propre n'affiche aucun parent : souches des deux côtés, cartes « mention » insérées pour rappeler l'absence (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §125)."],
    cls="mention",
    pdoc=doc("huttin","francois"))
add("germain-roussel", 11, "hutin", "Germain Roussel",
    "Endécaïeul (père de Marie Roussel)",
    "Époux de Marie Collignon · Dates inconnues (souche)",
    facts=["Fiche propre de Marie Roussel (14/12/1719 Broussey-en-Blois) : section Parents lue §125. Marie Roussel (14/12/1719 Broussey-en-Blois) épouse François Huttin le 01/06/1739 à Broussey-en-Blois ; mère d'Antoine Huttin (1740). Source : arbre jacquesmarly (vérifié fiche par fiche §125)."],
    pdoc=doc("roussel","marie"))
add("marie-collignon-1719", 11, "hutin", "Marie Collignon",
    "Endécaïeule (mère de Marie Roussel)",
    "Épouse de Germain Roussel · Dates inconnues (souche)",
    facts=["Ne pas confondre avec Barbe Collignon (§124) ni avec Marie Collignon de Savonnières (homonyme sans lien écartée) : aucune parenté posée. Marie Roussel (14/12/1719 Broussey-en-Blois) épouse François Huttin le 01/06/1739 à Broussey-en-Blois ; mère d'Antoine Huttin (1740). Source : arbre jacquesmarly (vérifié fiche par fiche §125)."],
    pdoc=doc("roussel","marie"))
add("pere-inconnu-grosdidier-1697", 11, "hutin", "Père inconnu de Joseph Grosdidier",
    "Endécaïeul (père de Joseph Grosdidier)",
    "Père de Joseph Grosdidier (1697) · Identité inconnue (souche)",
    facts=["Joseph Grosdidier (16/03/1697 – 27/11/1755 Naives-en-Blois) épouse Marguerite Dufour ; père de Marguerite Grosdidier (1738 – 07/10/1777) — sa fiche propre n'affiche aucun parent : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §125)."],
    cls="mention",
    pdoc=doc("grosdidier","joseph"))
add("mere-inconnue-grosdidier-1697", 11, "hutin", "Mère inconnue de Joseph Grosdidier",
    "Endécaïeule (mère de Joseph Grosdidier)",
    "Mère de Joseph Grosdidier (1697) · Dates inconnues (souche)",
    facts=["Joseph Grosdidier (16/03/1697 – 27/11/1755 Naives-en-Blois) épouse Marguerite Dufour ; père de Marguerite Grosdidier (1738 – 07/10/1777) — sa fiche propre n'affiche aucun parent : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §125)."],
    cls="mention",
    pdoc=doc("grosdidier","joseph"))
add("pere-inconnu-dufour-1700", 11, "hutin", "Père inconnu de Marguerite Dufour",
    "Endécaïeul (père de Marguerite Dufour)",
    "Père de Marguerite Dufour (1700) · Identité inconnue (souche)",
    facts=["Marguerite Dufour (11/09/1700 Naives-en-Blois – 19/07/1763) épouse Joseph Grosdidier ; mère de Marguerite Grosdidier (1738) — sa fiche propre n'affiche aucun parent : souches des deux côtés, cartes « mention » insérées (aucune section Parents). ATTENTION homonymie : Marguerite Dufour de Naives ≠ les Dufour AHL du Bas-Rhin (cross AHL du patronyme = 45 occurrences, aucune de Naives, aucun ancêtre commun prouvé — aucun lien posé). Source : arbre jacquesmarly (vérifié fiche par fiche §125)."],
    cls="mention",
    pdoc=doc("dufour","marguerite"))
add("mere-inconnue-dufour-1700", 11, "hutin", "Mère inconnue de Marguerite Dufour",
    "Endécaïeule (mère de Marguerite Dufour)",
    "Mère de Marguerite Dufour (1700) · Dates inconnues (souche)",
    facts=["Marguerite Dufour (11/09/1700 Naives-en-Blois – 19/07/1763) épouse Joseph Grosdidier ; mère de Marguerite Grosdidier (1738) — sa fiche propre n'affiche aucun parent : souches des deux côtés, cartes « mention » insérées (aucune section Parents). ATTENTION homonymie : Marguerite Dufour de Naives ≠ les Dufour AHL du Bas-Rhin (cross AHL du patronyme = 45 occurrences, aucune de Naives, aucun ancêtre commun prouvé — aucun lien posé). Source : arbre jacquesmarly (vérifié fiche par fiche §125)."],
    cls="mention",
    pdoc=doc("dufour","marguerite"))

# ---------- §126 : parents des couples génération 10 hutin/petit (§118) ----------
add("pere-inconnu-desjardin", 11, "hutin", "Père inconnu d'Aléxis Desjardin",
    "Endécaïeul (père de Aléxis Desjardin)",
    "Père d'Aléxis Desjardin · Identité inconnue (souche)",
    facts=["Aléxis Desjardin (aussi écrit Dejardins) épouse Thérèse Morize ; père de Marie Jeanne Desjardin (épouse Louis Miny, née vers 1750 ; mère de Jeanne Thérèse Mini, 1773) — sa fiche propre n'affiche aucun parent : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §126)."],
    cls="mention",
    pdoc=doc("desjardin","alexis"))
add("mere-inconnue-desjardin", 11, "hutin", "Mère inconnue d'Aléxis Desjardin",
    "Endécaïeule (mère de Aléxis Desjardin)",
    "Mère d'Aléxis Desjardin · Dates inconnues (souche)",
    facts=["Aléxis Desjardin (aussi écrit Dejardins) épouse Thérèse Morize ; père de Marie Jeanne Desjardin (épouse Louis Miny, née vers 1750 ; mère de Jeanne Thérèse Mini, 1773) — sa fiche propre n'affiche aucun parent : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §126)."],
    cls="mention",
    pdoc=doc("desjardin","alexis"))
add("pere-inconnu-morize", 11, "hutin", "Père inconnu de Thérèse Morize",
    "Endécaïeul (père de Thérèse Morize)",
    "Père de Thérèse (Anne Thérèse) Morize · Identité inconnue (souche)",
    facts=["Thérèse (Anne Thérèse) Morize, aussi écrite Maurice ou Morice sur les fiches, épouse Aléxis Desjardin ; mère de Marie Jeanne Desjardin (épouse Louis Miny, vers 1750) — sa fiche propre n'affiche aucun parent : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §126)."],
    cls="mention",
    pdoc=doc("morize","therese"))
add("mere-inconnue-morize", 11, "hutin", "Mère inconnue de Thérèse Morize",
    "Endécaïeule (mère de Thérèse Morize)",
    "Mère de Thérèse (Anne Thérèse) Morize · Dates inconnues (souche)",
    facts=["Thérèse (Anne Thérèse) Morize, aussi écrite Maurice ou Morice sur les fiches, épouse Aléxis Desjardin ; mère de Marie Jeanne Desjardin (épouse Louis Miny, vers 1750) — sa fiche propre n'affiche aucun parent : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §126)."],
    cls="mention",
    pdoc=doc("morize","therese"))
add("didier-garaudel", 11, "petit", "Didier Garaudel",
    "Endécaïeul (père de Rémi Garaudel)",
    "Avant 1732 · Époux d'Anne Maillot",
    facts=["Fiche propre de Rémi Garaudel (vers 1700 Bar-le-Duc) : section Parents lue §126. Rémi Garaudel (vers 1700 Bar-le-Duc) épouse Jeanne Maupas le 29/04/1732 à Bar-le-Duc (Notre-Dame) ; père d'Hiacinte Garaudel (23/01/1733). Source : arbre jacquesmarly (vérifié fiche par fiche §126)."],
    pdoc=doc("garaudel","remi"))
add("anne-maillot", 11, "petit", "Anne Maillot",
    "Endécaïeule (mère de Rémi Garaudel)",
    "Avant 1732 · Épouse de Didier Garaudel",
    facts=["Rémi Garaudel (vers 1700 Bar-le-Duc) épouse Jeanne Maupas le 29/04/1732 à Bar-le-Duc (Notre-Dame) ; père d'Hiacinte Garaudel (23/01/1733). Source : arbre jacquesmarly (vérifié fiche par fiche §126)."],
    pdoc=doc("garaudel","remi"))
add("hyacinthe-maupas", 11, "petit", "Hyacinthe Maupas",
    "Endécaïeul (père de Jeanne Maupas)",
    "Époux de Marie Jacquot · Dates inconnues (souche)",
    facts=["Fiche propre de Jeanne Maupas (vers 1700) : section Parents lue §126. Jeanne Maupas (vers 1700) épouse Rémi Garaudel le 29/04/1732 à Bar-le-Duc ; mère d'Hiacinte Garaudel (1733). Source : arbre jacquesmarly (vérifié fiche par fiche §126)."],
    pdoc=doc("maupas","jeanne"))
add("marie-jacquot", 11, "petit", "Marie Jacquot",
    "Endécaïeule (mère de Jeanne Maupas)",
    "Avant 1732 · Épouse d'Hyacinthe Maupas",
    facts=["Homonymie signalée : Marie Jacquot de Bar-le-Duc ≠ les Jacquot AHL du Bas-Rhin (cross AHL du patronyme = 7 occurrences, aucune de Bar-le-Duc, aucun ancêtre commun prouvé — aucun lien posé). Jeanne Maupas (vers 1700) épouse Rémi Garaudel le 29/04/1732 à Bar-le-Duc ; mère d'Hiacinte Garaudel (1733). Source : arbre jacquesmarly (vérifié fiche par fiche §126)."],
    pdoc=doc("maupas","jeanne"))
add("jean-maginot-1665", 11, "petit", "Jean Maginot",
    "Endécaïeul (père de Jean Maginot (1693))",
    "20/05/1665 – 01/02/1714 Bar-le-Duc · Époux de Jeanne Legendre",
    facts=["Fiche propre de Jean Maginot (06/11/1693 Bar-le-Duc Notre-Dame – 22/01/1757), occurrence 1 (celle de l'arbre, épouse Marguerite Pichancourt en 1723) : section Parents lue §126 — le défaut sans occurrence (≠1825 × Marguerite Collin, père d'une Catherine v.1850) est un homonyme postérieur écarté. Père et fils homonymes distingués par leurs dates. Jean Maginot (1693 – 1757) épouse Marguerite Pichancourt le 26/01/1723 à Bar-le-Duc puis Lucie Anthoine le 12/02/1737 à Seigneulles ; père de Catherine Maginot (27/09/1732) de la première union — le second mariage n'est pas intégré : il est mentionné en texte, sans doublon. Source : arbre jacquesmarly (vérifié fiche par fiche §126)."],
    pdoc=doc("maginot","jean",1))
add("jeanne-legendre", 11, "petit", "Jeanne Legendre",
    "Endécaïeule (mère de Jean Maginot (1693))",
    "vers 1659 – 04/07/1737 Bar-le-Duc · Épouse de Jean Maginot",
    facts=["Jean Maginot (1693 – 1757) épouse Marguerite Pichancourt le 26/01/1723 à Bar-le-Duc puis Lucie Anthoine le 12/02/1737 à Seigneulles ; père de Catherine Maginot (27/09/1732) de la première union — le second mariage n'est pas intégré : il est mentionné en texte, sans doublon. Source : arbre jacquesmarly (vérifié fiche par fiche §126)."],
    pdoc=doc("maginot","jean",1))
add("jean-pichancourt-1660", 11, "petit", "Jean Pichancourt",
    "Endécaïeul (père de Marguerite Pichancourt)",
    "10/01/1660 Bar-le-Duc Notre-Dame – 23/02/1706 Bar-le-Duc · Époux d'Anne Briel",
    facts=["Fiche propre de Marguerite Pichancourt (10/10/1700 – 30/07/1762 Bar-le-Duc) : section Parents lue §126. Marguerite Pichancourt (1700 – 1762) épouse Jean Maginot le 26/01/1723 à Bar-le-Duc ; mère de Catherine Maginot (1732). Source : arbre jacquesmarly (vérifié fiche par fiche §126)."],
    pdoc=doc("pichancourt","marguerite"))
add("anne-briel", 11, "petit", "Anne Briel",
    "Endécaïeule (mère de Marguerite Pichancourt)",
    "21/03/1671 – 27/10/1742 Bar-le-Duc · Épouse de Jean Pichancourt",
    facts=["Marguerite Pichancourt (1700 – 1762) épouse Jean Maginot le 26/01/1723 à Bar-le-Duc ; mère de Catherine Maginot (1732). Source : arbre jacquesmarly (vérifié fiche par fiche §126)."],
    pdoc=doc("pichancourt","marguerite"))

# ---------- §127 : parents des couples génération 10 guery (§118) ----------
add("jean-guery-1698", 11, "guery", "Jean Guéry",
    "Endécaïeul (père de Pierre Guéry (1726))",
    "12/09/1698 Combles-en-Barrois – 26/05/1775 Combles-en-Barrois · Époux d'Anne Arnould",
    facts=["Fiche propre de Pierre Guéry « l'aîné » (30/08/1726 Combles-en-Barrois – 04/02/1803, bûcheron puis manouvrier), occurrence 1 (celle de l'arbre, épouse Barbe Élisabeth Thirion en 1752) : section Parents lue §127 — le défaut sans occurrence (≠1753 « le jeune », fils du couple, épouse Catherine Hodot en 1780) est un homonyme postérieur écarté. Père et fils homonymes distingués par leurs dates. Pierre Guéry (1726 – 04/02/1803) épouse Barbe Élisabeth Thirion le 17/01/1752 à Combles-en-Barrois ; père de Pierre Guéry « le jeune » (06/06/1753 – 30/12/1809). Source : arbre jacquesmarly (vérifié fiche par fiche §127)."],
    pdoc=doc("guery","pierre",1))
add("anne-arnould-1699", 11, "guery", "Anne Arnould",
    "Endécaïeule (mère de Pierre Guéry (1726))",
    "15/01/1699 Combles-en-Barrois – 23/09/1767 Combles-en-Barrois · Épouse de Jean Guéry",
    facts=["Homonymie signalée : Anne Arnould de Combles ≠ Marie Anne Arnould de Combles (épouse Michaux, ci-dessous §127) ni les Arnould AHL (Malancourt/Audenaerde) — aucun lien posé entre les deux Anne/Marie Anne tant que les actes ne parlent pas. Pierre Guéry (1726 – 04/02/1803) épouse Barbe Élisabeth Thirion le 17/01/1752 à Combles-en-Barrois ; père de Pierre Guéry « le jeune » (06/06/1753 – 30/12/1809). Source : arbre jacquesmarly (vérifié fiche par fiche §127)."],
    pdoc=doc("guery","pierre",1))
add("jacques-thirion-1692", 11, "guery", "Jacques Thirion",
    "Endécaïeul (père de Barbe Élisabeth Thirion)",
    "02/10/1692 Ville-sur-Saulx (Meuse) – 25/04/1769 Combles-en-Barrois · Époux de Madeleine Marson",
    facts=["Fiche propre de Barbe Élisabeth Thirion (07/02/1726 Combles-en-Barrois – 06/01/1796) : section Parents lue §127. Barbe Élisabeth Thirion (1726 – 1796) épouse Pierre Guéry le 17/01/1752 à Combles-en-Barrois ; mère de Pierre Guéry « le jeune » (1753). Source : arbre jacquesmarly (vérifié fiche par fiche §127)."],
    pdoc=doc("thirion","barbe+elisabeth"))
add("madeleine-marson", 11, "guery", "Madeleine Marson",
    "Endécaïeule (mère de Barbe Élisabeth Thirion)",
    "16/04/1693 Sommelonne (Meuse) – 14/01/1773 Combles-en-Barrois · Épouse de Jacques Thirion",
    facts=["Barbe Élisabeth Thirion (1726 – 1796) épouse Pierre Guéry le 17/01/1752 à Combles-en-Barrois ; mère de Pierre Guéry « le jeune » (1753). Source : arbre jacquesmarly (vérifié fiche par fiche §127)."],
    pdoc=doc("thirion","barbe+elisabeth"))
add("claude-hodot-1703", 11, "guery", "Claude Hodot",
    "Endécaïeul (père de Claude Hodot (1730))",
    "vers 1703 Combles-en-Barrois – 21/01/1768 Combles-en-Barrois · Époux de Lucie Claude",
    facts=["Fiche propre de Claude Hodot (28/12/1730 Combles-en-Barrois – 29/10/1801, tisserand puis tissier en toile) : section Parents lue §127. Père et fils homonymes distingués par leurs dates. Claude Hodot (1730 – 1801) épouse Marie Anne Thirion le 30/01/1753 à Combles-en-Barrois ; père de Catherine Hodot (25/11/1753 – 26/12/1813). Source : arbre jacquesmarly (vérifié fiche par fiche §127)."],
    pdoc=doc("hodot","claude"))
add("lucie-claude", 11, "guery", "Lucie Claude",
    "Endécaïeule (mère de Claude Hodot (1730))",
    "18/04/1704 Combles-en-Barrois – 08/02/1748 Combles-en-Barrois · Épouse de Claude Hodot",
    facts=["Claude Hodot (1730 – 1801) épouse Marie Anne Thirion le 30/01/1753 à Combles-en-Barrois ; père de Catherine Hodot (25/11/1753 – 26/12/1813). Source : arbre jacquesmarly (vérifié fiche par fiche §127)."],
    pdoc=doc("hodot","claude"))
add("sebastien-thirion", 11, "guery", "Sébastien Thirion",
    "Endécaïeul (père de Marie Anne Thirion)",
    "29/03/1699 Brillon-en-Barrois (Meuse) – 06/07/1777 Combles-en-Barrois · Époux de Jeanne Demange",
    facts=["Fiche propre de Marie Anne Thirion (14/03/1734 Combles-en-Barrois – 15/12/1800) : section Parents lue §127 — son père est Sébastien, et non Jacques (père de Barbe Élisabeth ci-dessus) : les deux Thirion de Combles ne sont donc pas sœurs sur cette lecture, contrairement à l'hypothèse notée §118 — correction conservée telle quelle. Marie Anne Thirion (1734 – 1800) épouse Claude Hodot le 30/01/1753 à Combles-en-Barrois ; mère de Catherine Hodot (1753). Source : arbre jacquesmarly (vérifié fiche par fiche §127)."],
    pdoc=doc("thirion","marie+anne"))
add("jeanne-demange-1708", 11, "guery", "Jeanne Demange",
    "Endécaïeule (mère de Marie Anne Thirion)",
    "22/03/1708 Combles-en-Barrois – 06/12/1742 Combles-en-Barrois · Épouse de Sébastien Thirion",
    facts=["Marie Anne Thirion (1734 – 1800) épouse Claude Hodot le 30/01/1753 à Combles-en-Barrois ; mère de Catherine Hodot (1753). Source : arbre jacquesmarly (vérifié fiche par fiche §127)."],
    pdoc=doc("thirion","marie+anne"))
add("jean-michaux-1667", 11, "guery", "Jean Michaux",
    "Endécaïeul (père de Joseph Michaux)",
    "03/03/1667 Laimont (Meuse) – 14/12/1722 Laimont · Époux de Marie Barnabé",
    facts=["Fiche propre de Joseph Michaux (vers 1699 Laimont – 20/02/1755 Combles-en-Barrois) : section Parents lue §127. Joseph Michaux (v.1699 – 1755) épouse Marie Anne Arnould le 24/11/1722 à Combles-en-Barrois ; père de François Michaux (07/05/1737 – 10/08/1819). Même jour de décès des deux époux (20/02/1755) relevé §118 et conservé. Source : arbre jacquesmarly (vérifié fiche par fiche §127)."],
    pdoc=doc("michaux","joseph"))
add("marie-barnabe", 11, "guery", "Marie Barnabé",
    "Endécaïeule (mère de Joseph Michaux)",
    "30/04/1664 Laimont – 21/01/1748 Combles-en-Barrois · Épouse de Jean Michaux",
    facts=["Joseph Michaux (v.1699 – 1755) épouse Marie Anne Arnould le 24/11/1722 à Combles-en-Barrois ; père de François Michaux (07/05/1737 – 10/08/1819). Même jour de décès des deux époux (20/02/1755) relevé §118 et conservé. Source : arbre jacquesmarly (vérifié fiche par fiche §127)."],
    pdoc=doc("michaux","joseph"))
add("nicolas-arnould-1654", 11, "guery", "Nicolas Arnould",
    "Endécaïeul (père de Marie Anne Arnould)",
    "1654 – 1723 · Époux d'Anne Porson",
    facts=["Fiche propre de Marie Anne Arnould (vers 1700 Combles-en-Barrois – 20/02/1755) : panneau famille lu §127 — les parents affichés sont Nicolas Arnould (1654-1723) × Anne Porson (vers 1650-1730). Marie Anne Arnould (v.1700 – 1755) épouse Joseph Michaux le 24/11/1722 à Combles-en-Barrois ; mère de François Michaux (1737). Source : arbre jacquesmarly (vérifié fiche par fiche §127)."],
    pdoc=doc("arnould","marie+anne"))
add("anne-porson", 11, "guery", "Anne Porson",
    "Endécaïeule (mère de Marie Anne Arnould)",
    "vers 1650 – 1730 · Épouse de Nicolas Arnould",
    facts=["Marie Anne Arnould (v.1700 – 1755) épouse Joseph Michaux le 24/11/1722 à Combles-en-Barrois ; mère de François Michaux (1737). Source : arbre jacquesmarly (vérifié fiche par fiche §127)."],
    pdoc=doc("arnould","marie+anne"))
add("claude-derosne-1665", 11, "guery", "Claude Derosne",
    "Endécaïeul (père de François Derosne)",
    "08/09/1665 Combles-en-Barrois – 19/01/1703 Combles-en-Barrois · Époux de Barbe Cousin",
    facts=["Fiche propre de François Derosne (22/05/1702 Combles-en-Barrois – 28/12/1755), occurrence 1 (celle de l'arbre, épouse Anne Jussy en 1723) : section Parents lue §127 — le défaut sans occurrence (≠1805, commis greffier à Bar-sur-Ornain, témoin « ami de l'époux » sans lien) est un homonyme postérieur écarté. ANOMALIE DE SOURCE signalée par Geneanet : témoin présumé du décès de sa femme en 1792, après le sien — date de décès ou rôle à confirmer sur l'acte. François Derosne (1702 – 1755) épouse Anne Jussy le 22/11/1723 à Combles-en-Barrois ; père de Thérèse Derosne (18/04/1742 – 09/09/1818). Source : arbre jacquesmarly (vérifié fiche par fiche §127)."],
    pdoc=doc("derosne","francois",1))
add("barbe-cousin-1669", 11, "guery", "Barbe Cousin",
    "Endécaïeule (mère de François Derosne)",
    "21/12/1669 Combles-en-Barrois – 09/08/1722 Combles-en-Barrois · Épouse de Claude Derosne",
    facts=["François Derosne (1702 – 1755) épouse Anne Jussy le 22/11/1723 à Combles-en-Barrois ; père de Thérèse Derosne (18/04/1742 – 09/09/1818). Source : arbre jacquesmarly (vérifié fiche par fiche §127)."],
    pdoc=doc("derosne","francois",1))
add("claude-jussy", 11, "guery", "Claude Jussy",
    "Endécaïeul (père de Anne Jussy)",
    "vers 1654 – 29/02/1728 Combles-en-Barrois · Époux de Marguerite Marie Huvat",
    facts=["Fiche propre d'Anne Jussy (02/02/1705 Combles-en-Barrois – 05/10/1792), occurrence 1 (celle de l'arbre, épouse François Derosne en 1723) : parents lus §127 via le panneau famille et la fiche de son père Claude — le défaut sans occurrence (≠vers 1680, marraine à Trémont en 1704) est une homonyme écartée. ANOMALIE signalée : sa mère est née le 30/12/1680 alors que ses parents se marient le 05/07/1689 (elle aurait 8 ans) — dates approximatives conservées telles quelles, rattachement à confirmer sur l'acte de mariage de Combles. Anne Jussy (1705 – 1792) épouse François Derosne le 22/11/1723 à Combles-en-Barrois ; mère de Thérèse Derosne (1742). Source : arbre jacquesmarly (vérifié fiche par fiche §127)."],
    pdoc=doc("jussy","anne",1))
add("marguerite-marie-huvat", 11, "guery", "Marguerite Marie Huvat",
    "Endécaïeule (mère de Anne Jussy)",
    "30/12/1680 Combles-en-Barrois · Épouse de Claude Jussy le 05/07/1689 (voir anomalie d'âge ci-contre)",
    facts=["Anne Jussy (1705 – 1792) épouse François Derosne le 22/11/1723 à Combles-en-Barrois ; mère de Thérèse Derosne (1742). Source : arbre jacquesmarly (vérifié fiche par fiche §127)."],
    pdoc=doc("jussy","anne",1))

# ---------- §128 : parents des couples génération 10 restants (§120) — souches mentionnées ----------
add("pere-inconnu-debuisson", 11, "etienne", "Père inconnu de Pierre Debuisson",
    "Endécaïeul (père de Pierre Debuisson)",
    "Père de Pierre Debuisson · Identité inconnue (souche)",
    facts=["Pierre Debuisson (possiblement 1680 – avant 1729, sources familiales Jean Marie Péridon) épouse Jeanne Vignolle ; père de Christienne Debuisson (possiblement 1710 Saint-Mihiel) — sa fiche propre n'affiche aucun parent : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §128)."],
    cls="mention",
    pdoc=doc("debuisson","pierre"))
add("mere-inconnue-debuisson", 11, "etienne", "Mère inconnue de Pierre Debuisson",
    "Endécaïeule (mère de Pierre Debuisson)",
    "Mère de Pierre Debuisson · Dates inconnues (souche)",
    facts=["Pierre Debuisson (possiblement 1680 – avant 1729, sources familiales Jean Marie Péridon) épouse Jeanne Vignolle ; père de Christienne Debuisson (possiblement 1710 Saint-Mihiel) — sa fiche propre n'affiche aucun parent : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §128)."],
    cls="mention",
    pdoc=doc("debuisson","pierre"))
add("pere-inconnu-vignolle", 11, "etienne", "Père inconnu de Jeanne Vignolle",
    "Endécaïeul (père de Jeanne Vignolle)",
    "Père de Jeanne Vignolle · Identité inconnue (souche)",
    facts=["Jeanne Vignolle (possiblement 1690 – avant 1729) épouse Pierre Debuisson ; mère de Christienne Debuisson (1710 Saint-Mihiel) — sa fiche propre n'affiche aucun parent : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §128)."],
    cls="mention",
    pdoc=doc("vignolle","jeanne"))
add("mere-inconnue-vignolle", 11, "etienne", "Mère inconnue de Jeanne Vignolle",
    "Endécaïeule (mère de Jeanne Vignolle)",
    "Mère de Jeanne Vignolle · Dates inconnues (souche)",
    facts=["Jeanne Vignolle (possiblement 1690 – avant 1729) épouse Pierre Debuisson ; mère de Christienne Debuisson (1710 Saint-Mihiel) — sa fiche propre n'affiche aucun parent : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §128)."],
    cls="mention",
    pdoc=doc("vignolle","jeanne"))
add("pere-inconnu-breton", 11, "gandy", "Père inconnu de Étienne Breton",
    "Endécaïeul (père de Étienne Breton)",
    "Père de Étienne Breton · Identité inconnue (souche)",
    facts=["Étienne Breton (vers 1718 – 07/09/1790 Saint-Pardoux-le-Neuf) épouse Marie Barberolle en 1749 ; père de Louise Breton — sa fiche propre (occurrence 1 ; le défaut sans occurrence est un Étienne Breton témoin en 1810 et 1817 sans dates, homonyme écarté) n'affiche aucun parent : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §128)."],
    cls="mention",
    pdoc=doc("breton","etienne",1))
add("mere-inconnue-breton", 11, "gandy", "Mère inconnue de Étienne Breton",
    "Endécaïeule (mère de Étienne Breton)",
    "Mère de Étienne Breton · Dates inconnues (souche)",
    facts=["Étienne Breton (vers 1718 – 07/09/1790 Saint-Pardoux-le-Neuf) épouse Marie Barberolle en 1749 ; père de Louise Breton — sa fiche propre (occurrence 1 ; le défaut sans occurrence est un Étienne Breton témoin en 1810 et 1817 sans dates, homonyme écarté) n'affiche aucun parent : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §128)."],
    cls="mention",
    pdoc=doc("breton","etienne",1))
add("pere-inconnu-barberolle", 11, "gandy", "Père inconnu de Marie Barberolle",
    "Endécaïeul (père de Marie Barberolle)",
    "Père de Marie Barberolle · Identité inconnue (souche)",
    facts=["Marie Barberolle (vers 1724 – 12/12/1769 Saint-Pardoux-le-Neuf) épouse Étienne Breton en 1749 ; mère de Louise Breton — sa fiche propre n'affiche aucun parent : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §128)."],
    cls="mention",
    pdoc=doc("barberolle","marie"))
add("mere-inconnue-barberolle", 11, "gandy", "Mère inconnue de Marie Barberolle",
    "Endécaïeule (mère de Marie Barberolle)",
    "Mère de Marie Barberolle · Dates inconnues (souche)",
    facts=["Marie Barberolle (vers 1724 – 12/12/1769 Saint-Pardoux-le-Neuf) épouse Étienne Breton en 1749 ; mère de Louise Breton — sa fiche propre n'affiche aucun parent : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §128)."],
    cls="mention",
    pdoc=doc("barberolle","marie"))
add("pere-inconnu-charriere", 11, "gandy", "Père inconnu de Pierre Charrière",
    "Endécaïeul (père de Pierre Charrière)",
    "Père de Pierre Charrière · Identité inconnue (souche)",
    facts=["Pierre Charrière (sans dates affichées) épouse Marie Nadalon ; père de Catherine Charrière — sa fiche propre n'affiche ni dates ni parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §128)."],
    cls="mention",
    pdoc=doc("charriere","pierre"))
add("mere-inconnue-charriere", 11, "gandy", "Mère inconnue de Pierre Charrière",
    "Endécaïeule (mère de Pierre Charrière)",
    "Mère de Pierre Charrière · Dates inconnues (souche)",
    facts=["Pierre Charrière (sans dates affichées) épouse Marie Nadalon ; père de Catherine Charrière — sa fiche propre n'affiche ni dates ni parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §128)."],
    cls="mention",
    pdoc=doc("charriere","pierre"))
add("pere-inconnu-nadalon", 11, "gandy", "Père inconnu de Marie Nadalon",
    "Endécaïeul (père de Marie Nadalon)",
    "Père de Marie Nadalon · Identité inconnue (souche)",
    facts=["Marie Nadalon (sans dates affichées) épouse Pierre Charrière ; mère de Catherine Charrière — sa fiche propre n'affiche ni dates ni parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Marie Nadalon (épouse Charrière) ≠ Antoinette Nadalon (épouse Tabard, §123) : aucune parenté entre les deux relevées. Source : arbre jacquesmarly (vérifié fiche par fiche §128)."],
    cls="mention",
    pdoc=doc("nadalon","marie"))
add("mere-inconnue-nadalon", 11, "gandy", "Mère inconnue de Marie Nadalon",
    "Endécaïeule (mère de Marie Nadalon)",
    "Mère de Marie Nadalon · Dates inconnues (souche)",
    facts=["Marie Nadalon (sans dates affichées) épouse Pierre Charrière ; mère de Catherine Charrière — sa fiche propre n'affiche ni dates ni parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Marie Nadalon (épouse Charrière) ≠ Antoinette Nadalon (épouse Tabard, §123) : aucune parenté entre les deux relevées. Source : arbre jacquesmarly (vérifié fiche par fiche §128)."],
    cls="mention",
    pdoc=doc("nadalon","marie"))
add("pere-inconnu-poty", 11, "jeandrot", "Père inconnu de Pierre Poty",
    "Endécaïeul (père de Pierre Poty)",
    "Père de Pierre Poty · Identité inconnue (souche)",
    facts=["Pierre Poty (mort avant 1787) épouse Marie Chassagne (morte avant 1787) ; père de Jean Poty (vers 1759 – avant 1813) — sa fiche propre n'affiche aucun parent : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §128)."],
    cls="mention",
    pdoc=doc("poty","pierre"))
add("mere-inconnue-poty", 11, "jeandrot", "Mère inconnue de Pierre Poty",
    "Endécaïeule (mère de Pierre Poty)",
    "Mère de Pierre Poty · Dates inconnues (souche)",
    facts=["Pierre Poty (mort avant 1787) épouse Marie Chassagne (morte avant 1787) ; père de Jean Poty (vers 1759 – avant 1813) — sa fiche propre n'affiche aucun parent : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §128)."],
    cls="mention",
    pdoc=doc("poty","pierre"))
add("pere-inconnu-chassagne", 11, "jeandrot", "Père inconnu de Marie Chassagne",
    "Endécaïeul (père de Marie Chassagne)",
    "Père de Marie Chassagne · Identité inconnue (souche)",
    facts=["Marie Chassagne (morte avant 1787) épouse Pierre Poty ; mère de Jean Poty (vers 1759) — sa fiche propre n'affiche aucun parent : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Graphie Chassagne conservée : ≠ Chassaigne (épouse Vazeilles, §120/§121), aucune fusion. Source : arbre jacquesmarly (vérifié fiche par fiche §128)."],
    cls="mention",
    pdoc=doc("chassagne","marie"))
add("mere-inconnue-chassagne", 11, "jeandrot", "Mère inconnue de Marie Chassagne",
    "Endécaïeule (mère de Marie Chassagne)",
    "Mère de Marie Chassagne · Dates inconnues (souche)",
    facts=["Marie Chassagne (morte avant 1787) épouse Pierre Poty ; mère de Jean Poty (vers 1759) — sa fiche propre n'affiche aucun parent : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Graphie Chassagne conservée : ≠ Chassaigne (épouse Vazeilles, §120/§121), aucune fusion. Source : arbre jacquesmarly (vérifié fiche par fiche §128)."],
    cls="mention",
    pdoc=doc("chassagne","marie"))
add("pere-inconnu-ruet", 11, "desoudin", "Père inconnu de Jacques Ruet",
    "Endécaïeul (père de Jacques Ruet)",
    "Père de Jacques Ruet · Identité inconnue (souche)",
    facts=["Jacques Ruet (de Malancourt, sans dates affichées) épouse Jeanne Genty ; père d'Anne Ruet (possiblement 1690 Malancourt – avant 1754) — sa fiche propre n'affiche aucun parent : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §128)."],
    cls="mention",
    pdoc=doc("ruet","jacques"))
add("mere-inconnue-ruet", 11, "desoudin", "Mère inconnue de Jacques Ruet",
    "Endécaïeule (mère de Jacques Ruet)",
    "Mère de Jacques Ruet · Dates inconnues (souche)",
    facts=["Jacques Ruet (de Malancourt, sans dates affichées) épouse Jeanne Genty ; père d'Anne Ruet (possiblement 1690 Malancourt – avant 1754) — sa fiche propre n'affiche aucun parent : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §128)."],
    cls="mention",
    pdoc=doc("ruet","jacques"))
add("pere-inconnu-genty", 11, "desoudin", "Père inconnu de Jeanne Genty",
    "Endécaïeul (père de Jeanne Genty)",
    "Père de Jeanne Genty · Identité inconnue (souche)",
    facts=["Jeanne Genty (de Malancourt, sans dates affichées) épouse Jacques Ruet ; mère d'Anne Ruet (possiblement 1690 Malancourt) — sa fiche propre n'affiche aucun parent : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §128)."],
    cls="mention",
    pdoc=doc("genty","jeanne"))
add("mere-inconnue-genty", 11, "desoudin", "Mère inconnue de Jeanne Genty",
    "Endécaïeule (mère de Jeanne Genty)",
    "Mère de Jeanne Genty · Dates inconnues (souche)",
    facts=["Jeanne Genty (de Malancourt, sans dates affichées) épouse Jacques Ruet ; mère d'Anne Ruet (possiblement 1690 Malancourt) — sa fiche propre n'affiche aucun parent : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §128)."],
    cls="mention",
    pdoc=doc("genty","jeanne"))

# ---------- §129 : bandeaux amont §121 (Jolicor, Guyon, Raulet, Boni) — génération 12 ----------
add("jean-jolicor-ancien-pere", 12, "etienne", "Jean Jolicor",
    "Décaïeul (père de Jean Jolicor (†avant 1705))",
    "Avant 1665 · Époux de Jeanne Vyard",
    facts=["Fiche propre de Jean Jolicor (mort avant 1705, épouse Jeanne Louvent le 03/11/1665 à Neuville-en-Verdunois) : section Parents lue §129. Jean Jolicor (mort avant 1705) épouse Jeanne Louvent le 03/11/1665 à Neuville-en-Verdunois ; père de François Jolicor (possiblement 1690 – avant 1733 Saint-Mihiel). Père et fils homonymes distingués par leurs dates de décès. Source : arbre jacquesmarly (vérifié fiche par fiche §129)."],
    pdoc=doc("jolicor","jean"))
add("jeanne-vyard", 12, "etienne", "Jeanne Vyard",
    "Décaïeule (mère de Jean Jolicor (†avant 1705))",
    "Épouse de Jean Jolicor · Dates inconnues (souche)",
    facts=["Jean Jolicor (mort avant 1705) épouse Jeanne Louvent le 03/11/1665 à Neuville-en-Verdunois ; père de François Jolicor (possiblement 1690 – avant 1733 Saint-Mihiel). Père et fils homonymes distingués par leurs dates de décès. Source : arbre jacquesmarly (vérifié fiche par fiche §129)."],
    pdoc=doc("jolicor","jean"))
add("francois-louvent", 12, "etienne", "François Louvent",
    "Décaïeul (père de Jeanne Louvent)",
    "Avant 1665 · Époux de Marie Hacquin",
    facts=["Fiche propre de Jeanne Louvent (épouse Jean Jolicor le 03/11/1665) : section Parents lue §129. Jeanne Louvent épouse Jean Jolicor le 03/11/1665 à Neuville-en-Verdunois ; mère de François Jolicor (possiblement 1690). Source : arbre jacquesmarly (vérifié fiche par fiche §129)."],
    pdoc=doc("louvent","jeanne"))
add("marie-hacquin", 12, "etienne", "Marie Hacquin",
    "Décaïeule (mère de Jeanne Louvent)",
    "Épouse de François Louvent · Dates inconnues (souche)",
    facts=["Jeanne Louvent épouse Jean Jolicor le 03/11/1665 à Neuville-en-Verdunois ; mère de François Jolicor (possiblement 1690). Source : arbre jacquesmarly (vérifié fiche par fiche §129)."],
    pdoc=doc("louvent","jeanne"))
add("claude-guyon-achain", 12, "hutin", "Claude Guyon",
    "Décaïeul (père de Edmond Guyon)",
    "Achain (Moselle) · Époux de Laurence Mage · Dates inconnues (souche)",
    facts=["Fiche propre d'Edmond Guyon (de Racrange, mort à Achain ; épouse Anne Bonnerose le 24/11/1701 à Morhange) : section Parents lue §129. Edmond Guyon épouse Anne Bonnerose le 24/11/1701 à Morhange ; père de Jean Denis Guyon (12/09/1702 Racrange – 04/07/1756). Source : arbre jacquesmarly (vérifié fiche par fiche §129)."],
    pdoc=doc("guyon","edmond"))
add("laurence-mage", 12, "hutin", "Laurence Mage",
    "Décaïeule (mère de Edmond Guyon)",
    "Épouse de Claude Guyon · Dates inconnues (souche)",
    facts=["Edmond Guyon épouse Anne Bonnerose le 24/11/1701 à Morhange ; père de Jean Denis Guyon (12/09/1702 Racrange – 04/07/1756). Source : arbre jacquesmarly (vérifié fiche par fiche §129)."],
    pdoc=doc("guyon","edmond"))
add("lambert-bonnerose", 12, "hutin", "Lambert Bonnerose",
    "Décaïeul (père de Anne Bonnerose)",
    "Rode-Morhange (Moselle) – 02/02/1705 Rode-Morhange · Époux de Julienne Suisse",
    facts=["Fiche propre d'Anne Bonnerose (01/04/1679 Morhange) : section Parents lue §129. Anne Bonnerose (01/04/1679 Morhange) épouse Edmond Guyon le 24/11/1701 à Morhange ; mère de Jean Denis Guyon (1702). Source : arbre jacquesmarly (vérifié fiche par fiche §129)."],
    pdoc=doc("bonnerose","anne"))
add("julienne-suisse-schweizer", 12, "hutin", "Julienne Suisse (Schweizer)",
    "Décaïeule (mère de Anne Bonnerose)",
    "Rode-Morhange – 13/12/1707 Rode-Morhange · Épouse de Lambert Bonnerose",
    facts=["Nom porté « Suisse, Schweizer » sur la fiche : double graphie conservée. Homonymie écartée : Julienne Suisse de Morhange ≠ les occurrences AHL du mot « Suisse » (pays), aucun lien posé. Anne Bonnerose (01/04/1679 Morhange) épouse Edmond Guyon le 24/11/1701 à Morhange ; mère de Jean Denis Guyon (1702). Source : arbre jacquesmarly (vérifié fiche par fiche §129)."],
    pdoc=doc("bonnerose","anne"))
add("francois-raulet-pere-1665", 12, "raulet", "François Raulet",
    "Décaïeul (père de François Raulet (vers 1665))",
    "Mort en 1705 Courouvre (Meuse) · Époux de Claudine Colot",
    facts=["Fiche propre de François Raulet (vers 1665 Courouvre – 06/09/1728 Courouvre), occurrence 3 (celle de l'arbre, épouse Marguerite Bisart) : section Parents lue §129 — les occurrences 0 (≠1734), 1 (≠1770) et 2 (≠1768) sont des homonymes postérieurs écartés. ANOMALIE mineure : la fiche ne porte qu'une date pour le père (20/10/1705 à Courouvre), lue comme décès — à confirmer sur l'acte. François Raulet (vers 1665 – 06/09/1728 Courouvre) épouse Marguerite Bisart ; père de Jean Raulet « le buraud » (19/04/1707 Courouvre – 23/08/1780 Longchamps-sur-Aire). Père et fils homonymes distingués par leurs dates. Source : arbre jacquesmarly (vérifié fiche par fiche §129)."],
    pdoc=doc("raulet","francois",3))
add("claudine-colot", 12, "raulet", "Claudine Colot",
    "Décaïeule (mère de François Raulet (vers 1665))",
    "Avant 1700 · Épouse de François Raulet",
    facts=["François Raulet (vers 1665 – 06/09/1728 Courouvre) épouse Marguerite Bisart ; père de Jean Raulet « le buraud » (19/04/1707 Courouvre – 23/08/1780 Longchamps-sur-Aire). Père et fils homonymes distingués par leurs dates. Source : arbre jacquesmarly (vérifié fiche par fiche §129)."],
    pdoc=doc("raulet","francois",3))
add("pere-inconnu-bisart", 12, "raulet", "Père inconnu de Marguerite Bisart",
    "Décaïeul (père de Marguerite Bisart)",
    "Père de Marguerite Bisart · Identité inconnue (souche)",
    facts=["Marguerite Bisart (sans dates affichées) épouse François Raulet (vers 1665 – 1728) ; mère de Jean Raulet (1707) — sa fiche propre n'affiche ni dates ni parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §129)."],
    cls="mention",
    pdoc=doc("bisart","marguerite"))
add("mere-inconnue-bisart", 12, "raulet", "Mère inconnue de Marguerite Bisart",
    "Décaïeule (mère de Marguerite Bisart)",
    "Mère de Marguerite Bisart · Dates inconnues (souche)",
    facts=["Marguerite Bisart (sans dates affichées) épouse François Raulet (vers 1665 – 1728) ; mère de Jean Raulet (1707) — sa fiche propre n'affiche ni dates ni parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §129)."],
    cls="mention",
    pdoc=doc("bisart","marguerite"))
add("etienne-bony-1680", 12, "jeandrot", "Étienne Bony",
    "Décaïeul (père de Gilbert Boni)",
    "vers 1680 – 17/04/1747 Saint-Julien-Près-Herment (Puy-de-Dôme) · Époux de Catherine Ramade",
    facts=["Fiche propre de Gilbert Boni (vers 1710 Saint-Julien-Puy-Lavèze, laboureur) : section Parents lue §129. Graphies Boni (père de Françoise Bonys) / Bony (grand-père) conservées telles que portées. Gilbert Boni (vers 1710) épouse Marie Gendraud (vers 1708 – 24/03/1784) ; père de Françoise Bonys (11/04/1747 Saint-Julien-Près-Herment). Source : arbre jacquesmarly (vérifié fiche par fiche §129)."],
    pdoc=doc("boni","gilbert"))
add("catherine-ramade", 12, "jeandrot", "Catherine Ramade",
    "Décaïeule (mère de Gilbert Boni)",
    "vers 1668 – 21/03/1743 Saint-Julien-Près-Herment · Épouse d'Étienne Bony",
    facts=["Gilbert Boni (vers 1710) épouse Marie Gendraud (vers 1708 – 24/03/1784) ; père de Françoise Bonys (11/04/1747 Saint-Julien-Près-Herment). Source : arbre jacquesmarly (vérifié fiche par fiche §129)."],
    pdoc=doc("boni","gilbert"))
add("pere-inconnu-gendraud", 12, "jeandrot", "Père inconnu de Marie Gendraud",
    "Décaïeul (père de Marie Gendraud)",
    "Père de Marie Gendraud (vers 1708) · Identité inconnue (souche)",
    facts=["Marie Gendraud (vers 1708 Saint-Julien-Puy-Lavèze – 24/03/1784) épouse Gilbert Boni ; mère de Françoise Bonys (1747) — sa fiche propre n'a pas été isolée (occurrences Marie Gendraud 0 à 4 = homonymes descendantes écartées : marraine sans dates, °1849, °1740 × Bellot, v.1740 × Descourt, °1770) : parents non lus, souches des deux côtés, cartes « mention » insérées. Attention : le Gilbert Gendraud « Hotec » (v.1710 – 1785) des bandeaux voisins est un homonyme, aucune parenté posée. Source : arbre jacquesmarly (vérifié fiche par fiche §129)."],
    cls="mention",
    pdoc=doc("boni","gilbert"))
add("mere-inconnue-gendraud", 12, "jeandrot", "Mère inconnue de Marie Gendraud",
    "Décaïeule (mère de Marie Gendraud)",
    "Mère de Marie Gendraud (vers 1708) · Dates inconnues (souche)",
    facts=["Marie Gendraud (vers 1708 Saint-Julien-Puy-Lavèze – 24/03/1784) épouse Gilbert Boni ; mère de Françoise Bonys (1747) — sa fiche propre n'a pas été isolée (occurrences Marie Gendraud 0 à 4 = homonymes descendantes écartées : marraine sans dates, °1849, °1740 × Bellot, v.1740 × Descourt, °1770) : parents non lus, souches des deux côtés, cartes « mention » insérées. Attention : le Gilbert Gendraud « Hotec » (v.1710 – 1785) des bandeaux voisins est un homonyme, aucune parenté posée. Source : arbre jacquesmarly (vérifié fiche par fiche §129)."],
    cls="mention",
    pdoc=doc("boni","gilbert"))

# ---------- §130 : bandeaux amont §121 restants — génération 12 en souches mentionnées ----------
add("pere-inconnu-thisse", 12, "hutin", "Père inconnu de Jean Pierre Thisse",
    "Décaïeul (père de Jean Pierre Thisse)",
    "Père de Jean Pierre Thisse · Identité inconnue (souche)",
    facts=["Jean Pierre Thisse épouse Marie Élisabeth Pulchen ; père de Marie Élisabeth Thisse (24/04/1712 Bermering – 01/10/1777 Racrange) — sa fiche propre n'affiche ni dates ni parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §130)."],
    cls="mention",
    pdoc=doc("thisse","jean+pierre"),
    )
add("mere-inconnue-thisse", 12, "hutin", "Mère inconnue de Jean Pierre Thisse",
    "Décaïeule (mère de Jean Pierre Thisse)",
    "Mère de Jean Pierre Thisse · Dates inconnues (souche)",
    facts=["Jean Pierre Thisse épouse Marie Élisabeth Pulchen ; père de Marie Élisabeth Thisse (24/04/1712 Bermering – 01/10/1777 Racrange) — sa fiche propre n'affiche ni dates ni parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §130)."],
    cls="mention",
    pdoc=doc("thisse","jean+pierre"),
    )
add("pere-inconnu-pulchen", 12, "hutin", "Père inconnu de Marie Élisabeth Pulchen",
    "Décaïeul (père de Marie Élisabeth Pulchen)",
    "Père de Marie Élisabeth Pulchen · Identité inconnue (souche)",
    facts=["Marie Élisabeth Pulchen (graphie « Pulchen (Pilgen) » portée sur la fiche) épouse Jean Pierre Thisse ; mère de Marie Élisabeth Thisse (1712) — sa fiche propre est inaccessible aux relevés (§129-130 : trois échecs) : parents non lus, cartes « mention » insérées sans rien affirmer au-delà. Graphie double Pulchen/Pilgen conservée. Parents non lus sur la fiche inaccessible (aucune section Parents visible)."],
    cls="mention",
    )
add("mere-inconnue-pulchen", 12, "hutin", "Mère inconnue de Marie Élisabeth Pulchen",
    "Décaïeule (mère de Marie Élisabeth Pulchen)",
    "Mère de Marie Élisabeth Pulchen · Dates inconnues (souche)",
    facts=["Marie Élisabeth Pulchen (graphie « Pulchen (Pilgen) » portée sur la fiche) épouse Jean Pierre Thisse ; mère de Marie Élisabeth Thisse (1712) — sa fiche propre est inaccessible aux relevés (§129-130 : trois échecs) : parents non lus, cartes « mention » insérées sans rien affirmer au-delà. Graphie double Pulchen/Pilgen conservée. Parents non lus sur la fiche inaccessible (aucune section Parents visible)."],
    cls="mention",
    )
add("pere-inconnu-vazeille", 12, "jeandrot", "Père inconnu de François Vazeille",
    "Décaïeul (père de François Vazeille)",
    "Père de François Vazeille · Identité inconnue (souche)",
    facts=["François Vazeille (mort avant 1736) épouse Marie Jaby (vers 1680) ; père de Ligier Vazeilles (vers 1710 – 01/06/1745 Bajouve) — la fiche propre (occurrence 1 ; défaut = homonyme descendant né le 31/03/1757 écarté) n'affiche pas de parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §130)."],
    cls="mention",
    pdoc=doc("vazeille","francois",1),
    )
add("mere-inconnue-vazeille", 12, "jeandrot", "Mère inconnue de François Vazeille",
    "Décaïeule (mère de François Vazeille)",
    "Mère de François Vazeille · Dates inconnues (souche)",
    facts=["François Vazeille (mort avant 1736) épouse Marie Jaby (vers 1680) ; père de Ligier Vazeilles (vers 1710 – 01/06/1745 Bajouve) — la fiche propre (occurrence 1 ; défaut = homonyme descendant né le 31/03/1757 écarté) n'affiche pas de parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §130)."],
    cls="mention",
    pdoc=doc("vazeille","francois",1),
    )
add("pere-inconnu-jaby", 12, "jeandrot", "Père inconnu de Marie Jaby",
    "Décaïeul (père de Marie Jaby)",
    "Père de Marie Jaby · Identité inconnue (souche)",
    facts=["Marie Jaby (vers 1680) épouse François Vazeille (mort avant 1736) ; mère de Ligier Vazeilles (vers 1710) — sa fiche propre n'affiche pas de parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §130)."],
    cls="mention",
    pdoc=doc("jaby","marie"),
    )
add("mere-inconnue-jaby", 12, "jeandrot", "Mère inconnue de Marie Jaby",
    "Décaïeule (mère de Marie Jaby)",
    "Mère de Marie Jaby · Dates inconnues (souche)",
    facts=["Marie Jaby (vers 1680) épouse François Vazeille (mort avant 1736) ; mère de Ligier Vazeilles (vers 1710) — sa fiche propre n'affiche pas de parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §130)."],
    cls="mention",
    pdoc=doc("jaby","marie"),
    )
add("pere-inconnu-pelissier", 12, "jeandrot", "Père inconnu de Michel Pelissier",
    "Décaïeul (père de Michel Pelissier)",
    "Père de Michel Pelissier · Identité inconnue (souche)",
    facts=["Michel Pelissier (mort avant 1765) épouse Halise Viser ; père de Jacques Pelissier (vers 1735) — son arrière-fils Michel homonyme (1767-1776) écarté ; sa fiche propre n'affiche pas de parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §130)."],
    cls="mention",
    pdoc=doc("pelissier","michel",1),
    )
add("mere-inconnue-pelissier", 12, "jeandrot", "Mère inconnue de Michel Pelissier",
    "Décaïeule (mère de Michel Pelissier)",
    "Mère de Michel Pelissier · Dates inconnues (souche)",
    facts=["Michel Pelissier (mort avant 1765) épouse Halise Viser ; père de Jacques Pelissier (vers 1735) — son arrière-fils Michel homonyme (1767-1776) écarté ; sa fiche propre n'affiche pas de parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §130)."],
    cls="mention",
    pdoc=doc("pelissier","michel",1),
    )
add("pere-inconnu-viser", 12, "jeandrot", "Père inconnu d'Halise Viser",
    "Décaïeul (père de Halise Viser)",
    "Père d'Halise Viser · Identité inconnue (souche)",
    facts=["Halise Viser épouse Michel Pelissier (mort avant 1765) ; mère de Jacques Pelissier (vers 1735) — sa fiche propre n'affiche pas de parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents lue). Source : arbre jacquesmarly (vérifié fiche par fiche §130)."],
    cls="mention",
    pdoc=doc("viser","halise"),
    )
add("mere-inconnue-viser", 12, "jeandrot", "Mère inconnue d'Halise Viser",
    "Décaïeule (mère de Halise Viser)",
    "Mère d'Halise Viser · Dates inconnues (souche)",
    facts=["Halise Viser épouse Michel Pelissier (mort avant 1765) ; mère de Jacques Pelissier (vers 1735) — sa fiche propre n'affiche pas de parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents lue). Source : arbre jacquesmarly (vérifié fiche par fiche §130)."],
    cls="mention",
    pdoc=doc("viser","halise"),
    )
add("pere-inconnu-chassaigne", 12, "jeandrot", "Père inconnu de Ligier Chassaigne",
    "Décaïeul (père de Ligier Chassaigne)",
    "Père de Ligier Chassaigne · Identité inconnue (souche)",
    facts=["Ligier Chassaigne épouse la mère inconnue de Marie Chassaigne (déjà insérée §121 : « ? ? ») ; père de Marie Chassaigne — sa fiche propre n'affiche pas de parents (même verdict que la mère de Marie §121) : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §130)."],
    cls="mention",
    pdoc=doc("chassaigne","ligier"),
    )
add("mere-inconnue-chassaigne-gen12", 12, "jeandrot", "Mère inconnue de Ligier Chassaigne",
    "Décaïeule (mère de Ligier Chassaigne)",
    "Mère de Ligier Chassaigne · Dates inconnues (souche)",
    facts=["Ligier Chassaigne épouse la mère inconnue de Marie Chassaigne (déjà insérée §121 : « ? ? ») ; père de Marie Chassaigne — sa fiche propre n'affiche pas de parents (même verdict que la mère de Marie §121) : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §130)."],
    cls="mention",
    pdoc=doc("chassaigne","ligier"),
    )

# ---------- §131 : bandeaux amont génération 10 §§121-122 — génération 11 (Gandy/Fradet nommés, reste en souches) ----------
add("pere-inconnu-jean-melinette-pere", 11, "desoudin", "Père inconnu",
    "Endécaïeul (père de Jean Mélinette)",
    "Père de Jean Mélinette · Identité inconnue (souche)",
    facts=["Jean Mélinette (père) de Malancourt épouse Nicole Mauclair ; père de Jean Mélinette (possiblement 1700 Malancourt – possiblement 1759, ×Marie Charpentier 1724) — père et fils homonymes distingués ; sa fiche propre (occurrence 1) n'affiche pas de parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Homonymie écartée avec l'occurrence par défaut = Jean fils 1700. Source : arbre jacquesmarly (vérifié fiche par fiche §131)."],
    cls="mention",
    pdoc=doc("melinette","jean",1))
add("mere-inconnue-jean-melinette-pere", 11, "desoudin", "Mère inconnue",
    "Endécaïeule (mère de Jean Mélinette)",
    "Mère de Jean Mélinette · Dates inconnues (souche)",
    facts=["Jean Mélinette (père) de Malancourt épouse Nicole Mauclair ; père de Jean Mélinette (possiblement 1700 Malancourt – possiblement 1759, ×Marie Charpentier 1724) — père et fils homonymes distingués ; sa fiche propre (occurrence 1) n'affiche pas de parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Homonymie écartée avec l'occurrence par défaut = Jean fils 1700. Source : arbre jacquesmarly (vérifié fiche par fiche §131)."],
    cls="mention",
    pdoc=doc("melinette","jean",1))
add("pere-inconnu-nicole-mauclair", 11, "desoudin", "Père inconnu",
    "Endécaïeul (père de Nicole Mauclair)",
    "Père de Nicole Mauclair · Identité inconnue (souche)",
    facts=["Nicole Mauclair de Malancourt épouse Jean Mélinette ; mère de Jean Mélinette (1700) — sa fiche propre n'affiche pas de parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §131)."],
    cls="mention",
    pdoc=doc("mauclair","nicole"))
add("mere-inconnue-nicole-mauclair", 11, "desoudin", "Mère inconnue",
    "Endécaïeule (mère de Nicole Mauclair)",
    "Mère de Nicole Mauclair · Dates inconnues (souche)",
    facts=["Nicole Mauclair de Malancourt épouse Jean Mélinette ; mère de Jean Mélinette (1700) — sa fiche propre n'affiche pas de parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §131)."],
    cls="mention",
    pdoc=doc("mauclair","nicole"))
add("pere-inconnu-francois-charpentier-malancourt", 11, "desoudin", "Père inconnu",
    "Endécaïeul (père de François Charpentier)",
    "Père de François Charpentier · Identité inconnue (souche)",
    facts=["François Charpentier de Malancourt épouse Reine Pierson (morte avant 1724) ; père de Marie Charpentier (1700) — sa fiche propre n'affiche pas de parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Piège documenté : les « Charpentier » de l'arbre AHL sont un nom de métier (Noël Charpentier), sans lien avec les Charpentier de Malancourt — aucun ancêtre commun prouvé. Source : arbre jacquesmarly (vérifié fiche par fiche §131)."],
    cls="mention",
    pdoc=doc("charpentier","francois"))
add("mere-inconnue-francois-charpentier-malancourt", 11, "desoudin", "Mère inconnue",
    "Endécaïeule (mère de François Charpentier)",
    "Mère de François Charpentier · Dates inconnues (souche)",
    facts=["François Charpentier de Malancourt épouse Reine Pierson (morte avant 1724) ; père de Marie Charpentier (1700) — sa fiche propre n'affiche pas de parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Piège documenté : les « Charpentier » de l'arbre AHL sont un nom de métier (Noël Charpentier), sans lien avec les Charpentier de Malancourt — aucun ancêtre commun prouvé. Source : arbre jacquesmarly (vérifié fiche par fiche §131)."],
    cls="mention",
    pdoc=doc("charpentier","francois"))
add("pere-inconnu-reine-pierson", 11, "desoudin", "Père inconnu",
    "Endécaïeul (père de Reine Pierson)",
    "Père de Reine Pierson · Identité inconnue (souche)",
    facts=["Reine Pierson de Malancourt († avant 1724) épouse François Charpentier ; mère de Marie Charpentier (1700) — sa fiche propre n'affiche pas de parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Piège documenté : Reine Pierson de Malancourt ≠ les Pierson du Bas-Rhin dans l'arbre AHL — aucun ancêtre commun prouvé. Source : arbre jacquesmarly (vérifié fiche par fiche §131)."],
    cls="mention",
    pdoc=doc("pierson","reine"))
add("mere-inconnue-reine-pierson", 11, "desoudin", "Mère inconnue",
    "Endécaïeule (mère de Reine Pierson)",
    "Mère de Reine Pierson · Dates inconnues (souche)",
    facts=["Reine Pierson de Malancourt († avant 1724) épouse François Charpentier ; mère de Marie Charpentier (1700) — sa fiche propre n'affiche pas de parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Piège documenté : Reine Pierson de Malancourt ≠ les Pierson du Bas-Rhin dans l'arbre AHL — aucun ancêtre commun prouvé. Source : arbre jacquesmarly (vérifié fiche par fiche §131)."],
    cls="mention",
    pdoc=doc("pierson","reine"))
add("pere-inconnu-etienne-chambaraud", 11, "gandy", "Père inconnu",
    "Endécaïeul (père de Étienne Chambaraud)",
    "Père de Étienne Chambaraud · Identité inconnue (souche)",
    facts=["Étienne Chambaraud épouse Michelle Ratoury ; père de Gilbert Chambaraud (vers 1766 – avant 1798), noté maire sur l'acte de mariage de Gilbert avec Anne Marguerite Tanty en 1793 à Aubusson — sa fiche propre n'affiche pas de parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §131)."],
    cls="mention",
    pdoc=doc("chambaraud","etienne"))
add("mere-inconnue-etienne-chambaraud", 11, "gandy", "Mère inconnue",
    "Endécaïeule (mère de Étienne Chambaraud)",
    "Mère de Étienne Chambaraud · Dates inconnues (souche)",
    facts=["Étienne Chambaraud épouse Michelle Ratoury ; père de Gilbert Chambaraud (vers 1766 – avant 1798), noté maire sur l'acte de mariage de Gilbert avec Anne Marguerite Tanty en 1793 à Aubusson — sa fiche propre n'affiche pas de parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §131)."],
    cls="mention",
    pdoc=doc("chambaraud","etienne"))
add("pere-inconnu-michelle-ratoury", 11, "gandy", "Père inconnu",
    "Endécaïeul (père de Michelle Ratoury)",
    "Père de Michelle Ratoury · Identité inconnue (souche)",
    facts=["Michelle Ratoury épouse Étienne Chambaraud ; mère de Gilbert Chambaraud (vers 1766) — sa fiche propre n'affiche pas de parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §131)."],
    cls="mention",
    pdoc=doc("ratoury","michelle"))
add("mere-inconnue-michelle-ratoury", 11, "gandy", "Mère inconnue",
    "Endécaïeule (mère de Michelle Ratoury)",
    "Mère de Michelle Ratoury · Dates inconnues (souche)",
    facts=["Michelle Ratoury épouse Étienne Chambaraud ; mère de Gilbert Chambaraud (vers 1766) — sa fiche propre n'affiche pas de parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §131)."],
    cls="mention",
    pdoc=doc("ratoury","michelle"))
add("pere-inconnu-michel-bacaud-pere", 11, "gandy", "Père inconnu",
    "Endécaïeul (père de Michel Bacaud)",
    "Père de Michel Bacaud · Identité inconnue (souche)",
    facts=["Michel Bacaud (mort avant 1802, occurrence 1 ; défaut = fils Michel 1764 écarté) épouse Léonarde Lecour ; père de Michel Bacaud (01/11/1764 Aubusson, ×Marie Langlois puis Christine Mauricaud) et de Gabriel/Michel Bacaud — sa fiche propre n'affiche pas de parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §131)."],
    cls="mention",
    pdoc=doc("bacaud","michel",1))
add("mere-inconnue-michel-bacaud-pere", 11, "gandy", "Mère inconnue",
    "Endécaïeule (mère de Michel Bacaud)",
    "Mère de Michel Bacaud · Dates inconnues (souche)",
    facts=["Michel Bacaud (mort avant 1802, occurrence 1 ; défaut = fils Michel 1764 écarté) épouse Léonarde Lecour ; père de Michel Bacaud (01/11/1764 Aubusson, ×Marie Langlois puis Christine Mauricaud) et de Gabriel/Michel Bacaud — sa fiche propre n'affiche pas de parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §131)."],
    cls="mention",
    pdoc=doc("bacaud","michel",1))
add("pere-inconnu-leonarde-lecour", 11, "gandy", "Père inconnu",
    "Endécaïeul (père de Léonarde Lecour)",
    "Père de Léonarde Lecour · Identité inconnue (souche)",
    facts=["Léonarde Lecour (morte avant 1802) épouse Michel Bacaud père ; mère de Michel Bacaud (1764) — sa fiche propre n'affiche pas de parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §131)."],
    cls="mention",
    pdoc=doc("lecour","leonarde"))
add("mere-inconnue-leonarde-lecour", 11, "gandy", "Mère inconnue",
    "Endécaïeule (mère de Léonarde Lecour)",
    "Mère de Léonarde Lecour · Dates inconnues (souche)",
    facts=["Léonarde Lecour (morte avant 1802) épouse Michel Bacaud père ; mère de Michel Bacaud (1764) — sa fiche propre n'affiche pas de parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §131)."],
    cls="mention",
    pdoc=doc("lecour","leonarde"))
add("pere-inconnu-georges-kualussek", 11, "gandy", "Père inconnu",
    "Endécaïeul (père de Georges Kualussek)",
    "Père de Georges Kualussek · Identité inconnue (souche)",
    facts=["Georges Kualussek de Mollvreitz (Bohême) épouse Élisabeth Chorier ; père de François Kualussek — sa fiche propre n'affiche pas de parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §131)."],
    cls="mention",
    pdoc=doc("kualussek","georges"))
add("mere-inconnue-georges-kualussek", 11, "gandy", "Mère inconnue",
    "Endécaïeule (mère de Georges Kualussek)",
    "Mère de Georges Kualussek · Dates inconnues (souche)",
    facts=["Georges Kualussek de Mollvreitz (Bohême) épouse Élisabeth Chorier ; père de François Kualussek — sa fiche propre n'affiche pas de parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §131)."],
    cls="mention",
    pdoc=doc("kualussek","georges"))
add("pere-inconnu-elisabeth-chorier", 11, "gandy", "Père inconnu",
    "Endécaïeul (père de Élisabeth Chorier)",
    "Père de Élisabeth Chorier · Identité inconnue (souche)",
    facts=["Élisabeth Chorier de Mollvreitz (Bohême) épouse Georges Kualussek ; mère de François Kualussek — sa fiche propre n'affiche pas de parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §131)."],
    cls="mention",
    pdoc=doc("chorier","elisabeth"))
add("mere-inconnue-elisabeth-chorier", 11, "gandy", "Mère inconnue",
    "Endécaïeule (mère de Élisabeth Chorier)",
    "Mère de Élisabeth Chorier · Dates inconnues (souche)",
    facts=["Élisabeth Chorier de Mollvreitz (Bohême) épouse Georges Kualussek ; mère de François Kualussek — sa fiche propre n'affiche pas de parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §131)."],
    cls="mention",
    pdoc=doc("chorier","elisabeth"))
add("leonard-gandy-1679", 11, "gandy", "Léonard Gandy",
    "Endécaïeul (père de Pierre Gandy)",
    "vers 1679 – 17/10/1729 Saint-Alpinien (Creuse) · Époux de Gabrielle Deshuillard",
    facts=["Fiche propre de Pierre Gandy père (époux Anne Fradet), occurrence 2 (défaut = Pierre 1825 descendant, oc=1 = Pierre 1760 fils écartés) : section Parents lue §131. Pierre Gandy père épouse Anne Fradet ; père de Pierre Gandy (06/05/1760 Saint-Pardoux-le-Neuf – 06/06/1815 Aubusson, journalier). Trois Pierre Gandy homonymes distingués par générations/dates. Source : arbre jacquesmarly (vérifié fiche par fiche §131)."],
    pdoc=doc("gandy","pierre",2))
add("gabrielle-deshuillard", 11, "gandy", "Gabrielle Deshuillard",
    "Endécaïeule (mère de Pierre Gandy)",
    "vers 1691 – 24/04/1736 Saint-Alpinien · Épouse de Léonard Gandy",
    facts=["Pierre Gandy père épouse Anne Fradet ; père de Pierre Gandy (06/05/1760 Saint-Pardoux-le-Neuf – 06/06/1815 Aubusson, journalier). Trois Pierre Gandy homonymes distingués par générations/dates. Source : arbre jacquesmarly (vérifié fiche par fiche §131)."],
    pdoc=doc("gandy","pierre",2))
add("annet-fradet", 11, "gandy", "Annet Fradet",
    "Endécaïeul (père de Anne Fradet)",
    "vers 1698 – 10/08/1765 Saint-Pardoux-le-Neuf (Creuse) · Époux de Martiale Baniard",
    facts=["Fiche propre d'Anne Fradet (épouse Pierre Gandy père) : section Parents lue §131. Anne Fradet épouse Pierre Gandy père ; mère de Pierre Gandy (1760). Source : arbre jacquesmarly (vérifié fiche par fiche §131)."],
    pdoc=doc("fradet","anne"))
add("martiale-baniard", 11, "gandy", "Martiale Baniard",
    "Endécaïeule (mère de Anne Fradet)",
    "vers 1698 – 13/06/1748 Saint-Pardoux-le-Neuf · Épouse d'Annet Fradet",
    facts=["Anne Fradet épouse Pierre Gandy père ; mère de Pierre Gandy (1760). Source : arbre jacquesmarly (vérifié fiche par fiche §131)."],
    pdoc=doc("fradet","anne"))

# ---------- §132 : amont §123 — génération 11 Tronche/Debail/Crépiat/Bourbon ----------
add("francois-gilbert-tronche", 11, "jeandrot", "François Gilbert Tronche",
    "Endécaïeul (père de Antoine Tronche)",
    "20/04/1708 Bourg-Lastic (Puy-de-Dôme) – après 1754 Bourg-Lastic · Époux d'Antoinette Géraud Giraud",
    facts=["Fiche propre d'Antoine Tronche (vers 1734 – avant le 06/02/1769 Bourg-Lastic) : section Parents lue §132. Nom porté « François, Gilbert Tronche », virgule supprimée. Antoine Tronche (vers 1734, résidant à Préchonnet) épouse Marguerite Debail le 04/07/1754 à Bourg-Lastic (contrat 23/01/1754) ; père de Marie Tronche (vers 1757). Source : arbre jacquesmarly (vérifié fiche par fiche §132)."],
    pdoc=doc("tronche","antoine"),
    )
add("antoinette-gerauld-giraud", 11, "jeandrot", "Antoinette Géraud Giraud",
    "Endécaïeule (mère de Antoine Tronche)",
    "14/05/1708 Bourg-Lastic – avant 1752 · Épouse de François Gilbert Tronche",
    facts=["Nom porté « Antoinette, Géraud Giraud », virgule supprimée. Antoine Tronche (vers 1734, résidant à Préchonnet) épouse Marguerite Debail le 04/07/1754 à Bourg-Lastic (contrat 23/01/1754) ; père de Marie Tronche (vers 1757). Source : arbre jacquesmarly (vérifié fiche par fiche §132)."],
    pdoc=doc("tronche","antoine"),
    )
add("pere-inconnu-debail", 11, "jeandrot", "Père inconnu de Marguerite Debail",
    "Endécaïeul (père de Marguerite Debail)",
    "Père de Marguerite Debail · Identité inconnue (souche)",
    facts=["Marguerite Debail (dite Debal) — vers 1735 Bourg-Lastic – 21/06/1777 Bourg-Lastic — épouse Antoine Tronche le 04/07/1754 ; mère de Marie Tronche (vers 1757) — sa fiche propre est inaccessible aux relevés (3 échecs sous Debail/Debal) : parents non lus, cartes « mention » insérées sans rien affirmer au-delà. Graphie double Debail/Debal conservée. Parents non lus sur la fiche inaccessible."],
    cls="mention",
    )
add("mere-inconnue-debail", 11, "jeandrot", "Mère inconnue de Marguerite Debail",
    "Endécaïeule (mère de Marguerite Debail)",
    "Mère de Marguerite Debail · Dates inconnues (souche)",
    facts=["Marguerite Debail (dite Debal) — vers 1735 Bourg-Lastic – 21/06/1777 Bourg-Lastic — épouse Antoine Tronche le 04/07/1754 ; mère de Marie Tronche (vers 1757) — sa fiche propre est inaccessible aux relevés (3 échecs sous Debail/Debal) : parents non lus, cartes « mention » insérées sans rien affirmer au-delà. Graphie double Debail/Debal conservée. Parents non lus sur la fiche inaccessible."],
    cls="mention",
    )
add("jean-crepiat-pere", 11, "gandy", "Jean Crépiat",
    "Endécaïeul (père de René Crépiat)",
    "Époux de Marie Tournisson · Dates inconnues (souche)",
    facts=["Fiche propre de René Crépiat (vers 1739 – 27/06/1793 Felletin, journalier) : section Parents lue §132. René Crépiat (vers 1739 – 1793 Felletin) épouse Jeanne Bourbon ; père de Marie Anne Crépiat (vers 1761). Source : arbre jacquesmarly (vérifié fiche par fiche §132)."],
    pdoc=doc("crepiat","rene"),
    )
add("marie-tournisson", 11, "gandy", "Marie Tournisson",
    "Endécaïeule (mère de René Crépiat)",
    "Épouse de Jean Crépiat · Dates inconnues (souche)",
    facts=["René Crépiat (vers 1739 – 1793 Felletin) épouse Jeanne Bourbon ; père de Marie Anne Crépiat (vers 1761). Source : arbre jacquesmarly (vérifié fiche par fiche §132)."],
    pdoc=doc("crepiat","rene"),
    )
add("leonard-bourbon", 11, "gandy", "Léonard Bourbon",
    "Endécaïeul (père de Jeanne Bourbon)",
    "Avant 1730 · Époux de ???? Lachaud",
    facts=["Fiche propre de Jeanne Bourbon (vers 1752 – 27/04/1802 Le Mas-d'Artige) : section Parents lue §132. Jeanne Bourbon (vers 1752 – 1802, journalière) épouse René Crépiat ; mère de Marie Anne Crépiat (vers 1761) — ANOMALIE conservée : Jeanne aurait eu 9 ans à la naissance de Marie Anne (dates approximatives des fiches, filiation conservée telle quelle, déjà signalée §123). Source : arbre jacquesmarly (vérifié fiche par fiche §132)."],
    pdoc=doc("bourbon","jeanne"),
    )
add("inconnue-lachaud", 11, "gandy", "???? Lachaud",
    "Endécaïeule (mère de Jeanne Bourbon)",
    "Prénom inconnu · Épouse de Léonard Bourbon",
    facts=["Mère portée « ???? Lachaud » sur la fiche : prénom inconnu, patronyme Lachaud conservé tel que porté. Jeanne Bourbon (vers 1752 – 1802, journalière) épouse René Crépiat ; mère de Marie Anne Crépiat (vers 1761) — ANOMALIE conservée : Jeanne aurait eu 9 ans à la naissance de Marie Anne (dates approximatives des fiches, filiation conservée telle quelle, déjà signalée §123). Source : arbre jacquesmarly (vérifié fiche par fiche §132)."],
    pdoc=doc("bourbon","jeanne"),
    )

# ---------- §133 : amonts §124 (Gervaise, Bardot, Richard) — génération 12 ----------
add("francois-gervaise-pere", 12, "raulet", "François Gervaise",
    "Décaïeul (père de François Gervaise)",
    "Chaumont-sur-Aire (Meuse) · Époux de Marie Lemosle",
    facts=["Fiche propre de François Gervaise (31/01/1676 Chaumont-sur-Aire – 25/08/1753 Longchamps-sur-Aire) : section Parents lue §133. ANOMALIE MAJEURE conservée : la fiche porte pour le père une naissance le 28/02/1720 à Chaumont-sur-Aire, postérieure de 44 ans à celle du fils — date visiblement erronée/agrégée (un témoin François Gervaise « vers 1680 » figure au mariage de 1704) : filiation nominale conservée, dates du père non reprises, à confirmer sur l'acte. Geneanet signale aussi un témoin Denis Gervaise après son propre décès sur cette fiche. François Gervaise (1676 Chaumont-sur-Aire – 1753 Longchamps-sur-Aire) épouse Ludivine Colson le 28/01/1704 à Chaumont-sur-Aire (bans 05/01/1704) ; père de Marie Gervaise (22/05/1707 Longchamps-sur-Aire, épouse Nicolas Bardot). Père et fils homonymes distingués — sous réserve de l'anomalie de date paternelle signalée. Source : arbre jacquesmarly (vérifié fiche par fiche §133)."],
    pdoc=doc("gervaise","francois"))
add("marie-lemosle", 12, "raulet", "Marie Lemosle",
    "Décaïeule (mère de François Gervaise)",
    "vers 1655 Chaumont-sur-Aire – 25/08/1721 Chaumont-sur-Aire · Épouse de François Gervaise",
    facts=["L'âge de la mère (v.1655) est compatible avec la naissance de François (1676), contrairement à la date portée pour le père. François Gervaise (1676 Chaumont-sur-Aire – 1753 Longchamps-sur-Aire) épouse Ludivine Colson le 28/01/1704 à Chaumont-sur-Aire (bans 05/01/1704) ; père de Marie Gervaise (22/05/1707 Longchamps-sur-Aire, épouse Nicolas Bardot). Père et fils homonymes distingués — sous réserve de l'anomalie de date paternelle signalée. Source : arbre jacquesmarly (vérifié fiche par fiche §133)."],
    pdoc=doc("gervaise","francois"))
add("noel-bardot-pere", 12, "raulet", "Noël Bardot",
    "Décaïeul (père de Noël Bardot)",
    "vers 1640 · Époux de Gabrielle Estienne",
    facts=["Lecture du bandeau généalogique de la fiche de Noël Bardot (1664 – 1721 ; section Parents inexploitée par l'outil) : parents lus §133 — Noël père et fils homonymes distingués par leurs dates. Noël Bardot (1664 – 1721) épouse Marguerite Humbert (1665) ; père de Nicolas Bardot (1689 – 1743). Fratrie portée : Marguerite 1661, Nicolas 1662, Jacques 1666, Jean 1668, Anne 1670, Pierre 1675. Source : arbre jacquesmarly (vérifié fiche par fiche §133)."],
    pdoc=doc("bardot","noel"))
add("gabrielle-estienne", 12, "raulet", "Gabrielle Estienne",
    "Décaïeule (mère de Noël Bardot)",
    "vers 1640 · Épouse de Noël Bardot père",
    facts=["Noël Bardot (1664 – 1721) épouse Marguerite Humbert (1665) ; père de Nicolas Bardot (1689 – 1743). Fratrie portée : Marguerite 1661, Nicolas 1662, Jacques 1666, Jean 1668, Anne 1670, Pierre 1675. Source : arbre jacquesmarly (vérifié fiche par fiche §133)."],
    pdoc=doc("bardot","noel"))
add("pere-inconnu-richard-dominique", 12, "raulet", "Père inconnu de Dominique Richard",
    "Décaïeul (père de Dominique Richard)",
    "Père de Dominique Richard · Identité inconnue (souche)",
    facts=["Dominique Richard (12/04/1678 Érize-la-Brûlée – 12/05/1748 Érize-la-Brûlée) épouse Anne Brulefer vers 1699 ; père de Claude Richard (Seigneulles, †avant 1757) — sa fiche propre n'affiche pas de parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Piège documenté : Dominique Richard d'Érize-la-Brûlée ≠ Anne Christine Richard (vers 1641, lignée Leyenberger suisse de l'arbre AHL) — aucun ancêtre commun prouvé. Source : arbre jacquesmarly (vérifié fiche par fiche §133)."],
    cls="mention",
    pdoc=doc("richard","dominique"))
add("mere-inconnue-richard-dominique", 12, "raulet", "Mère inconnue de Dominique Richard",
    "Décaïeule (mère de Dominique Richard)",
    "Mère de Dominique Richard · Dates inconnues (souche)",
    facts=["Dominique Richard (12/04/1678 Érize-la-Brûlée – 12/05/1748 Érize-la-Brûlée) épouse Anne Brulefer vers 1699 ; père de Claude Richard (Seigneulles, †avant 1757) — sa fiche propre n'affiche pas de parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Piège documenté : Dominique Richard d'Érize-la-Brûlée ≠ Anne Christine Richard (vers 1641, lignée Leyenberger suisse de l'arbre AHL) — aucun ancêtre commun prouvé. Source : arbre jacquesmarly (vérifié fiche par fiche §133)."],
    cls="mention",
    pdoc=doc("richard","dominique"))

# ---------- §134 : amonts des épouses §124 — génération 12 ----------
add("hilaire-colson-aine", 12, "raulet", "Hilaire Colson « l'Aîné »",
    "Décaïeul (père de Ludivine Colson)",
    "1625 – 1687 · Époux de Magdelaine Parisot",
    facts=["Lecture du bandeau généalogique de la fiche de Ludivine Colson (30/01/1681 Longchamps-sur-Aire – 20/11/1743) : parents lus §134. Ludivine Colson (1681 – 1743) épouse François Gervaise le 28/01/1704 à Chaumont-sur-Aire ; mère de Marie Gervaise (1707). Source : arbre jacquesmarly (vérifié fiche par fiche §134)."],
    pdoc=doc("colson","ludivine"))
add("magdelaine-parisot", 12, "raulet", "Magdelaine Parisot",
    "Décaïeule (mère de Ludivine Colson)",
    "1651 – 1721 · Épouse d'Hilaire Colson",
    facts=["Graphie « Magdelaine » conservée telle que portée. Ludivine Colson (1681 – 1743) épouse François Gervaise le 28/01/1704 à Chaumont-sur-Aire ; mère de Marie Gervaise (1707). Source : arbre jacquesmarly (vérifié fiche par fiche §134)."],
    pdoc=doc("colson","ludivine"))
add("pere-inconnu-marie-delafaim", 12, "raulet", "Père inconnu",
    "Décaïeul (père de Marie Delafaim)",
    "Père de Marie Delafaim · Identité inconnue (souche)",
    facts=["Marie Delafaim (possiblement 1670) épouse André Revigny (mort avant 1723) ; mère de Claude Revigny (vers 1700 – 1770) — sa fiche propre n'affiche pas de parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §134)."],
    cls="mention",
    pdoc=doc("delafaim","marie"))
add("mere-inconnue-marie-delafaim", 12, "raulet", "Mère inconnue",
    "Décaïeule (mère de Marie Delafaim)",
    "Mère de Marie Delafaim · Dates inconnues (souche)",
    facts=["Marie Delafaim (possiblement 1670) épouse André Revigny (mort avant 1723) ; mère de Claude Revigny (vers 1700 – 1770) — sa fiche propre n'affiche pas de parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §134)."],
    cls="mention",
    pdoc=doc("delafaim","marie"))
add("jacques-humblot-1640", 12, "raulet", "Jacques Humblot",
    "Décaïeul (père de Marguerite Humblot)",
    "vers 1640 Longchamps-sur-Aire – 31/12/1713 Longchamps-sur-Aire · Époux de Marie Psaume",
    facts=["Fiche propre de Marguerite Humblot (baptisée le 18/04/1665 Longchamps-sur-Aire) : section Parents lue §134. Marguerite Humblot (1665 Longchamps-sur-Aire – avant 1725) est la mère (hors mariage, §124) de Catherine Humblot (23/02/1701 Longchamps-sur-Aire), épouse Pierre Langlois ; le père reste le « ? ? » déjà inséré §124. Source : arbre jacquesmarly (vérifié fiche par fiche §134)."],
    pdoc=doc("humblot","marguerite"))
add("marie-psaume", 12, "raulet", "Marie Psaume",
    "Décaïeule (mère de Marguerite Humblot)",
    "vers 1640 Longchamps-sur-Aire – 23/10/1709 Longchamps-sur-Aire · Épouse de Jacques Humblot",
    facts=["Marguerite Humblot (1665 Longchamps-sur-Aire – avant 1725) est la mère (hors mariage, §124) de Catherine Humblot (23/02/1701 Longchamps-sur-Aire), épouse Pierre Langlois ; le père reste le « ? ? » déjà inséré §124. Source : arbre jacquesmarly (vérifié fiche par fiche §134)."],
    pdoc=doc("humblot","marguerite"))
add("pere-inconnu-nicolle-galhorgne", 12, "raulet", "Père inconnu",
    "Décaïeul (père de Nicolle Galhorgne)",
    "Père de Nicolle Galhorgne · Identité inconnue (souche)",
    facts=["Nicolle Galhorgne épouse Nicolas Doxin ; mère de Jean Doxin (vers 1693 – 1776 Longchamps) — sa fiche propre n'affiche pas de parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §134)."],
    cls="mention",
    pdoc=doc("galhorgne","nicolle"))
add("mere-inconnue-nicolle-galhorgne", 12, "raulet", "Mère inconnue",
    "Décaïeule (mère de Nicolle Galhorgne)",
    "Mère de Nicolle Galhorgne · Dates inconnues (souche)",
    facts=["Nicolle Galhorgne épouse Nicolas Doxin ; mère de Jean Doxin (vers 1693 – 1776 Longchamps) — sa fiche propre n'affiche pas de parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §134)."],
    cls="mention",
    pdoc=doc("galhorgne","nicolle"))
add("claude-cordier-1640", 12, "raulet", "Claude Cordier",
    "Décaïeul (père de Barbe Cordier)",
    "1640 Givrauval – avant 1695 Givrauval · Époux de Catherine Saintin",
    facts=["Fiche propre de Barbe Cordier (occurrence 1 ; défaut = homonyme Barbe Cordier ×Jean Blandin vers 1690 écartée) : section Parents lue §134. Barbe Cordier épouse Cristophe Collignon le 26/06/1695 à Courouvre (fiançailles 03/06/1695) ; mère de Barbe Collignon (22/06/1701 Courouvre – 1775 Longchamps). Source : arbre jacquesmarly (vérifié fiche par fiche §134)."],
    pdoc=doc("cordier","barbe",1))
add("catherine-saintin", 12, "raulet", "Catherine Saintin",
    "Décaïeule (mère de Barbe Cordier)",
    "1640 Courouvre – 22/01/1699 Courouvre · Épouse de Claude Cordier",
    facts=["Barbe Cordier épouse Cristophe Collignon le 26/06/1695 à Courouvre (fiançailles 03/06/1695) ; mère de Barbe Collignon (22/06/1701 Courouvre – 1775 Longchamps). Source : arbre jacquesmarly (vérifié fiche par fiche §134)."],
    pdoc=doc("cordier","barbe",1))
add("pere-inconnu-marie-richier", 12, "raulet", "Père inconnu",
    "Décaïeul (père de Marie Richier)",
    "Père de Marie Richier · Identité inconnue (souche)",
    facts=["Marie Richier (vers 1657 – 29/11/1733 Belrain) épouse Jean Janvier le 28/11/1690 à Sorcy-Saint-Martin ; mère de Nicolas Janvier (15/06/1704 Longchamps-sur-Aire) — sa fiche propre n'affiche pas de parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §134)."],
    cls="mention",
    pdoc=doc("richier","marie"))
add("mere-inconnue-marie-richier", 12, "raulet", "Mère inconnue",
    "Décaïeule (mère de Marie Richier)",
    "Mère de Marie Richier · Dates inconnues (souche)",
    facts=["Marie Richier (vers 1657 – 29/11/1733 Belrain) épouse Jean Janvier le 28/11/1690 à Sorcy-Saint-Martin ; mère de Nicolas Janvier (15/06/1704 Longchamps-sur-Aire) — sa fiche propre n'affiche pas de parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §134)."],
    cls="mention",
    pdoc=doc("richier","marie"))
add("jean-legrosdidier-1627", 12, "raulet", "Jean Legrosdidier",
    "Décaïeul (père de Marie Legrosdidier)",
    "1627 – 05/10/1702 Issoncourt (Meuse) · Époux de Catherine Leclerc",
    facts=["Fiche propre de Marie Legrosdidier (vers 1664 – 01/02/1726 Issoncourt) : section Parents lue §134. Marie Legrosdidier (vers 1664 – 1726 Issoncourt) épouse Nicolas Bigeard en 1680 ; mère de Barbe Bigeard (04/07/1700 Issoncourt). Source : arbre jacquesmarly (vérifié fiche par fiche §134)."],
    pdoc=doc("legrosdidier","marie"))
add("catherine-leclerc", 12, "raulet", "Catherine Leclerc",
    "Décaïeule (mère de Marie Legrosdidier)",
    "1620 – 24/10/1716 Issoncourt · Épouse de Jean Legrosdidier",
    facts=["Marie Legrosdidier (vers 1664 – 1726 Issoncourt) épouse Nicolas Bigeard en 1680 ; mère de Barbe Bigeard (04/07/1700 Issoncourt). Source : arbre jacquesmarly (vérifié fiche par fiche §134)."],
    pdoc=doc("legrosdidier","marie"))
add("francois-humbert-1641", 12, "raulet", "François Humbert",
    "Décaïeul (père de Marguerite Humbert)",
    "01/03/1641 Beauzée-sur-Aire – 17/06/1705 Rosnes (Meuse) · Époux de Barbe Marchal",
    facts=["Fiche propre de Marguerite Humbert (baptisée le 23/08/1665 Rosnes) : section Parents lue §134. Marguerite Humbert (1665 Rosnes – 1721) épouse Noël Bardot le 19/01/1687 à Rosnes ; mère de Nicolas Bardot (15/06/1689 Rosnes – 1743). Source : arbre jacquesmarly (vérifié fiche par fiche §134)."],
    pdoc=doc("humbert","marguerite"))
add("barbe-marchal", 12, "raulet", "Barbe Marchal",
    "Décaïeule (mère de Marguerite Humbert)",
    "vers 1640 Rosnes – après le 23/11/1688 Rosnes · Épouse de François Humbert",
    facts=["Piège documenté : Barbe Marchal de Rosnes (vers 1640) ≠ les Marchal de la ligne AHL (Michel Marchal 1702-1771, Hagondange/Talange) — aucun ancêtre commun prouvé. Marguerite Humbert (1665 Rosnes – 1721) épouse Noël Bardot le 19/01/1687 à Rosnes ; mère de Nicolas Bardot (15/06/1689 Rosnes – 1743). Source : arbre jacquesmarly (vérifié fiche par fiche §134)."],
    pdoc=doc("humbert","marguerite"))
add("hubert-herbillon", 12, "raulet", "Hubert Herbillon",
    "Décaïeul (père de Jeanne Herbillon)",
    "vers 1620 – 11/12/1705 Rosnes (Meuse) · Époux de Mengeotte Noël",
    facts=["Fiche propre de Jeanne Herbillon (baptisée le 24/08/1667 Rosnes) : section Parents lue §134. Jeanne Herbillon (1667 Rosnes – 11/05/1738 Raival) épouse Jacques Brichard le 04/06/1691 à Rosnes ; mère de Lucie Brichard (04/04/1695 Rosnes). Source : arbre jacquesmarly (vérifié fiche par fiche §134)."],
    pdoc=doc("herbillon","jeanne"))
add("mengeotte-noel", 12, "raulet", "Mengeotte Noël",
    "Décaïeule (mère de Jeanne Herbillon)",
    "vers 1630 – 31/12/1712 Rosnes · Épouse d'Hubert Herbillon",
    facts=["Prénom « Mengeotte » conservé tel que porté. Jeanne Herbillon (1667 Rosnes – 11/05/1738 Raival) épouse Jacques Brichard le 04/06/1691 à Rosnes ; mère de Lucie Brichard (04/04/1695 Rosnes). Source : arbre jacquesmarly (vérifié fiche par fiche §134)."],
    pdoc=doc("herbillon","jeanne"))
add("pere-inconnu-anne-brulefer", 12, "raulet", "Père inconnu",
    "Décaïeul (père de Anne Brulefer)",
    "Père de Anne Brulefer · Identité inconnue (souche)",
    facts=["Anne Brulefer (27/12/1673 Érize-la-Brûlée – 04/12/1742 Érize-la-Brûlée) épouse Dominique Richard vers 1699 ; mère de Claude Richard (Seigneulles) — sa fiche propre n'affiche pas de parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §134)."],
    cls="mention",
    pdoc=doc("brulefer","anne"))
add("mere-inconnue-anne-brulefer", 12, "raulet", "Mère inconnue",
    "Décaïeule (mère de Anne Brulefer)",
    "Mère de Anne Brulefer · Dates inconnues (souche)",
    facts=["Anne Brulefer (27/12/1673 Érize-la-Brûlée – 04/12/1742 Érize-la-Brûlée) épouse Dominique Richard vers 1699 ; mère de Claude Richard (Seigneulles) — sa fiche propre n'affiche pas de parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §134)."],
    cls="mention",
    pdoc=doc("brulefer","anne"))
add("mengin-maginot", 12, "raulet", "Mengin Maginot",
    "Décaïeul (père de Lucie Maginot)",
    "11/12/1643 Seigneulles (Meuse) – 20/09/1718 Seigneulles · Époux d'Anne Poyart",
    facts=["Fiche propre de Lucie Maginot (baptisée le 15/10/1682 Seigneulles – 22/09/1715) : section Parents lue §134. Prénom « Mengin » conservé tel que porté. Lucie Maginot (1682 Seigneulles – 1715) épouse François Anthoine le 21/07/1705 à Seigneulles ; mère de Marie Anthoine (1706). Distincte de Catherine Maginot de Malancourt (§118) : aucun lien posé entre les deux familles Maginot à ce stade. Source : arbre jacquesmarly (vérifié fiche par fiche §134)."],
    pdoc=doc("maginot","lucie"))
add("anne-poyart", 12, "raulet", "Anne Poyart",
    "Décaïeule (mère de Lucie Maginot)",
    "24/05/1648 Bar-le-Duc – 07/06/1710 Seigneulles · Épouse de Mengin Maginot",
    facts=["Lucie Maginot (1682 Seigneulles – 1715) épouse François Anthoine le 21/07/1705 à Seigneulles ; mère de Marie Anthoine (1706). Distincte de Catherine Maginot de Malancourt (§118) : aucun lien posé entre les deux familles Maginot à ce stade. Source : arbre jacquesmarly (vérifié fiche par fiche §134)."],
    pdoc=doc("maginot","lucie"))

# ---------- §135 : amonts des maris §124 — génération 12 ----------
add("pere-inconnu-andre-revigny", 12, "raulet", "Père inconnu",
    "Décaïeul (père de André Revigny)",
    "Père de André Revigny · Identité inconnue (souche)",
    facts=["André Revigny (possiblement 1670 – avant 1723) épouse Marie Delafaim ; père de Claude Revigny (vers 1700 – 02/12/1770 Longchamps-sur-Aire, « décédé d'une attaque d'apoplexie » §124) — sa fiche propre n'affiche pas de parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §135)."],
    cls="mention",
    pdoc=doc("revigny","andre"))
add("mere-inconnue-andre-revigny", 12, "raulet", "Mère inconnue",
    "Décaïeule (mère de André Revigny)",
    "Mère de André Revigny · Dates inconnues (souche)",
    facts=["André Revigny (possiblement 1670 – avant 1723) épouse Marie Delafaim ; père de Claude Revigny (vers 1700 – 02/12/1770 Longchamps-sur-Aire, « décédé d'une attaque d'apoplexie » §124) — sa fiche propre n'affiche pas de parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §135)."],
    cls="mention",
    pdoc=doc("revigny","andre"))
add("pere-inconnu-nicolas-doxin", 12, "raulet", "Père inconnu",
    "Décaïeul (père de Nicolas Doxin)",
    "Père de Nicolas Doxin · Identité inconnue (souche)",
    facts=["Nicolas Doxin (résidant à Rambluzin en 1726, noté sur l'acte de mariage de son fils) épouse Nicolle Galhorgne ; père de Jean Doxin (vers 1693 – 16/01/1776 Longchamps) — sa fiche propre n'affiche pas de parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Graphie Doxin/Dauxin conservée (§124). Source : arbre jacquesmarly (vérifié fiche par fiche §135)."],
    cls="mention",
    pdoc=doc("doxin","nicolas"))
add("mere-inconnue-nicolas-doxin", 12, "raulet", "Mère inconnue",
    "Décaïeule (mère de Nicolas Doxin)",
    "Mère de Nicolas Doxin · Dates inconnues (souche)",
    facts=["Nicolas Doxin (résidant à Rambluzin en 1726, noté sur l'acte de mariage de son fils) épouse Nicolle Galhorgne ; père de Jean Doxin (vers 1693 – 16/01/1776 Longchamps) — sa fiche propre n'affiche pas de parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Graphie Doxin/Dauxin conservée (§124). Source : arbre jacquesmarly (vérifié fiche par fiche §135)."],
    cls="mention",
    pdoc=doc("doxin","nicolas"))
add("anthoine-collignon", 12, "raulet", "Anthoine Collignon",
    "Décaïeul (père de Cristophe Collignon)",
    "Avant 1695 · Époux de Catherine Venard",
    facts=["Fiche propre de Cristophe Collignon (orthographe « Cristophe » conservée telle que portée) : section Parents lue §135. Cristophe Collignon épouse Barbe Cordier le 26/06/1695 à Courouvre ; père de Barbe Collignon (22/06/1701 – 1775). Source : arbre jacquesmarly (vérifié fiche par fiche §135)."],
    pdoc=doc("collignon","cristophe"))
add("catherine-venard", 12, "raulet", "Catherine Venard",
    "Décaïeule (mère de Cristophe Collignon)",
    "Épouse d'Anthoine Collignon · Dates inconnues (souche)",
    facts=["Cristophe Collignon épouse Barbe Cordier le 26/06/1695 à Courouvre ; père de Barbe Collignon (22/06/1701 – 1775). Source : arbre jacquesmarly (vérifié fiche par fiche §135)."],
    pdoc=doc("collignon","cristophe"))
add("jean-janvier-aine", 12, "raulet", "Jean Janvier « l'Aîné »",
    "Décaïeul (père de Jean Janvier)",
    "vers 1630 – après 1690 · Époux de X Husson",
    facts=["Fiche propre de Jean Janvier (vers 1665 – 06/02/1727 Rignaucourt) : section Parents lue §135. Père et fils homonymes distingués par le surnom « l'Aîné » et les dates. Jean Janvier (vers 1665 – 1727) épouse Marie Richier le 28/11/1690 à Sorcy-Saint-Martin ; père de Nicolas Janvier (15/06/1704 Longchamps-sur-Aire, ×2 dont Marie Mangeot 1733 mentionnée §124 sans doublon). Source : arbre jacquesmarly (vérifié fiche par fiche §135)."],
    pdoc=doc("janvier","jean"))
add("x-husson", 12, "raulet", "X Husson",
    "Décaïeule (mère de Jean Janvier)",
    "Avant 1671 · Épouse de Jean Janvier l'Aîné",
    facts=["Prénom inconnu porté « X Husson » sur la fiche : patronyme conservé tel que porté. Jean Janvier (vers 1665 – 1727) épouse Marie Richier le 28/11/1690 à Sorcy-Saint-Martin ; père de Nicolas Janvier (15/06/1704 Longchamps-sur-Aire, ×2 dont Marie Mangeot 1733 mentionnée §124 sans doublon). Source : arbre jacquesmarly (vérifié fiche par fiche §135)."],
    pdoc=doc("janvier","jean"))
add("pere-inconnu-nicolas-bigeard-1645", 12, "raulet", "Père inconnu",
    "Décaïeul (père de Nicolas Bigeard)",
    "Père de Nicolas Bigeard · Identité inconnue (souche)",
    facts=["Nicolas Bigeard (1645 Issoncourt – avant 1727) épouse Marie Legrosdidier en 1680 ; père de Barbe Bigeard (04/07/1700 Issoncourt) — sa fiche propre n'affiche pas de parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §135)."],
    cls="mention",
    pdoc=doc("bigeard","nicolas"))
add("mere-inconnue-nicolas-bigeard-1645", 12, "raulet", "Mère inconnue",
    "Décaïeule (mère de Nicolas Bigeard)",
    "Mère de Nicolas Bigeard · Dates inconnues (souche)",
    facts=["Nicolas Bigeard (1645 Issoncourt – avant 1727) épouse Marie Legrosdidier en 1680 ; père de Barbe Bigeard (04/07/1700 Issoncourt) — sa fiche propre n'affiche pas de parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §135)."],
    cls="mention",
    pdoc=doc("bigeard","nicolas"))
add("christophe-brichard-1620", 12, "raulet", "Christophe Brichard",
    "Décaïeul (père de Jacques Brichard)",
    "vers 1620 – 27/09/1668 Rosnes (Meuse) · Époux de Catherine Bazin",
    facts=["Fiche propre de Jacques Brichard (09/06/1652 Rosnes – 17/02/1724 Rosnes) : section Parents lue §135. ANOMALIE mineure signalée par Geneanet : Jacques serait parrain en 1651 avant sa naissance de 1652 (date de baptême de Humbert Herbillon) — sans incidence sur la filiation portée. Jacques Brichard (1652 Rosnes – 1724) épouse Jeanne Herbillon le 04/06/1691 à Rosnes ; père de Lucie Brichard (04/04/1695 Rosnes). Père et fils (Christophe 1708) homonymes en bordure distingués. Source : arbre jacquesmarly (vérifié fiche par fiche §135)."],
    pdoc=doc("brichard","jacques"))
add("catherine-bazin", 12, "raulet", "Catherine Bazin",
    "Décaïeule (mère de Jacques Brichard)",
    "vers 1620 – 18/05/1685 Rosnes · Épouse de Christophe Brichard",
    facts=["Jacques Brichard (1652 Rosnes – 1724) épouse Jeanne Herbillon le 04/06/1691 à Rosnes ; père de Lucie Brichard (04/04/1695 Rosnes). Père et fils (Christophe 1708) homonymes en bordure distingués. Source : arbre jacquesmarly (vérifié fiche par fiche §135)."],
    pdoc=doc("brichard","jacques"))
add("didier-anthoine", 12, "raulet", "Didier Anthoine",
    "Décaïeul (père de François Anthoine)",
    "Mort en 1708 Seigneulles (Meuse) · Époux de Marguerite Rinard",
    facts=["Fiche propre de François Anthoine (vers 1656 – 27/03/1716 Seigneulles, « mayeur » de la paroisse sur son acte de décès) : section Parents lue §135. La fiche porte « 11/03/1708 Seigneulles » (lue comme décès 1708 ; bandeau : « † 1708 », fils d'Antoine Anthoine †1679 et Jeanne de Coucy — amont au-delà, non inséré à ce stade ; Jeanne de Coucy du bandeau ≠ les Coucy nobles de l'arbre AHL, aucun lien posé). François Anthoine (vers 1656 – 1716 Seigneulles) épouse Lucie Maginot le 21/07/1705 à Seigneulles ; père de Marie Anthoine (29/05/1706 Seigneulles). Source : arbre jacquesmarly (vérifié fiche par fiche §135)."],
    pdoc=doc("anthoine","francois"))
add("marguerite-rinard", 12, "raulet", "Marguerite Rinard",
    "Décaïeule (mère de François Anthoine)",
    "Morte en 1708 Rembercourt-aux-Pots (Meuse) · Épouse de Didier Anthoine",
    facts=["Date portée « 31/08/1708 » lue comme décès 1708 (même prudence que pour Didier). François Anthoine (vers 1656 – 1716 Seigneulles) épouse Lucie Maginot le 21/07/1705 à Seigneulles ; père de Marie Anthoine (29/05/1706 Seigneulles). Source : arbre jacquesmarly (vérifié fiche par fiche §135)."],
    pdoc=doc("anthoine","francois"))

# ---------- §136 : amonts §126 génération 12 (Garaudel/Maillot, Maupas/Jacquot, Maginot, Pichancourt/Briel) ----------
add("pere-inconnu-didier-garaudel", 12, "petit", "Père inconnu",
    "Décaïeul (père de Didier Garaudel)",
    "Père de Didier Garaudel · Identité inconnue (souche)",
    facts=["Didier Garaudel (mort avant 1732) épouse Anne Maillot (morte avant 1732) ; père de Rémi Garaudel (vers 1700) — sa fiche propre n'affiche pas de parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Attention : le Jean Garaudel par défaut (frère de Claude, 1761) est un homonyme descendant écarté (§126). Source : arbre jacquesmarly (vérifié fiche par fiche §136)."],
    cls="mention",
    pdoc=doc("garaudel","didier"))
add("mere-inconnue-didier-garaudel", 12, "petit", "Mère inconnue",
    "Décaïeule (mère de Didier Garaudel)",
    "Mère de Didier Garaudel · Dates inconnues (souche)",
    facts=["Didier Garaudel (mort avant 1732) épouse Anne Maillot (morte avant 1732) ; père de Rémi Garaudel (vers 1700) — sa fiche propre n'affiche pas de parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Attention : le Jean Garaudel par défaut (frère de Claude, 1761) est un homonyme descendant écarté (§126). Source : arbre jacquesmarly (vérifié fiche par fiche §136)."],
    cls="mention",
    pdoc=doc("garaudel","didier"))
add("pere-inconnu-anne-maillot", 12, "petit", "Père inconnu",
    "Décaïeul (père de Anne Maillot)",
    "Père de Anne Maillot · Identité inconnue (souche)",
    facts=["Anne Maillot (morte avant 1732) épouse Didier Garaudel ; mère de Rémi Garaudel (vers 1700) — sa fiche propre n'affiche pas de parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §136)."],
    cls="mention",
    pdoc=doc("maillot","anne"))
add("mere-inconnue-anne-maillot", 12, "petit", "Mère inconnue",
    "Décaïeule (mère de Anne Maillot)",
    "Mère de Anne Maillot · Dates inconnues (souche)",
    facts=["Anne Maillot (morte avant 1732) épouse Didier Garaudel ; mère de Rémi Garaudel (vers 1700) — sa fiche propre n'affiche pas de parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §136)."],
    cls="mention",
    pdoc=doc("maillot","anne"))
add("pere-inconnu-hyacinthe-maupas", 12, "petit", "Père inconnu",
    "Décaïeul (père de Hyacinthe Maupas)",
    "Père de Hyacinthe Maupas · Identité inconnue (souche)",
    facts=["Hyacinthe Maupas épouse Marie Jacquot (morte avant 1732) ; père de Jeanne Maupas (vers 1700) — sa fiche propre n'affiche pas de parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §136)."],
    cls="mention",
    pdoc=doc("maupas","hyacinthe"))
add("mere-inconnue-hyacinthe-maupas", 12, "petit", "Mère inconnue",
    "Décaïeule (mère de Hyacinthe Maupas)",
    "Mère de Hyacinthe Maupas · Dates inconnues (souche)",
    facts=["Hyacinthe Maupas épouse Marie Jacquot (morte avant 1732) ; père de Jeanne Maupas (vers 1700) — sa fiche propre n'affiche pas de parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §136)."],
    cls="mention",
    pdoc=doc("maupas","hyacinthe"))
add("jean-jacquot-1648", 12, "petit", "Jean Jacquot",
    "Décaïeul (père de Marie Jacquot)",
    "vers 1648 – 18/03/1732 Bar-le-Duc (Meuse) · Époux d'Anne Mitouart",
    facts=["Fiche propre de Marie Jacquot (morte avant 1732) : section Parents lue §136. Piège documenté : Marie Jacquot de Bar-le-Duc ≠ les Jacquot de l'arbre AHL — aucun ancêtre commun prouvé. Marie Jacquot (morte avant 1732) épouse Hyacinthe Maupas ; mère de Jeanne Maupas (vers 1700). Source : arbre jacquesmarly (vérifié fiche par fiche §136)."],
    pdoc=doc("jacquot","marie"))
add("anne-mitouart", 12, "petit", "Anne Mitouart",
    "Décaïeule (mère de Marie Jacquot)",
    "Épouse de Jean Jacquot · Dates inconnues (souche)",
    facts=["Marie Jacquot (morte avant 1732) épouse Hyacinthe Maupas ; mère de Jeanne Maupas (vers 1700). Source : arbre jacquesmarly (vérifié fiche par fiche §136)."],
    pdoc=doc("jacquot","marie"))
add("pere-inconnu-jean-maginot-1665", 12, "petit", "Père inconnu",
    "Décaïeul (père de Jean Maginot)",
    "Père de Jean Maginot · Identité inconnue (souche)",
    facts=["Jean Maginot (20/05/1665 – 01/02/1714 Bar-le-Duc, occurrence 2 ; fils Jean 1693 et homonymes écartés) épouse Jeanne Legendre le 10/01/1690 à Bar-le-Duc ; père de Jean Maginot (06/11/1693 – 1757) — sa fiche propre n'affiche pas de parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §136)."],
    cls="mention",
    pdoc=doc("maginot","jean",2))
add("mere-inconnue-jean-maginot-1665", 12, "petit", "Mère inconnue",
    "Décaïeule (mère de Jean Maginot)",
    "Mère de Jean Maginot · Dates inconnues (souche)",
    facts=["Jean Maginot (20/05/1665 – 01/02/1714 Bar-le-Duc, occurrence 2 ; fils Jean 1693 et homonymes écartés) épouse Jeanne Legendre le 10/01/1690 à Bar-le-Duc ; père de Jean Maginot (06/11/1693 – 1757) — sa fiche propre n'affiche pas de parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §136)."],
    cls="mention",
    pdoc=doc("maginot","jean",2))
add("pere-inconnu-jeanne-legendre", 12, "petit", "Père inconnu",
    "Décaïeul (père de Jeanne Legendre)",
    "Père de Jeanne Legendre · Identité inconnue (souche)",
    facts=["Jeanne Legendre (vers 1659 Bar-le-Duc – 04/07/1737 Bar-le-Duc) épouse Jean Maginot le 10/01/1690 ; mère de Jean Maginot (1693) — sa fiche propre n'affiche pas de parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §136)."],
    cls="mention",
    pdoc=doc("legendre","jeanne"))
add("mere-inconnue-jeanne-legendre", 12, "petit", "Mère inconnue",
    "Décaïeule (mère de Jeanne Legendre)",
    "Mère de Jeanne Legendre · Dates inconnues (souche)",
    facts=["Jeanne Legendre (vers 1659 Bar-le-Duc – 04/07/1737 Bar-le-Duc) épouse Jean Maginot le 10/01/1690 ; mère de Jean Maginot (1693) — sa fiche propre n'affiche pas de parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §136)."],
    cls="mention",
    pdoc=doc("legendre","jeanne"))
add("pere-inconnu-jean-pichancourt-1660", 12, "petit", "Père inconnu",
    "Décaïeul (père de Jean Pichancourt)",
    "Père de Jean Pichancourt · Identité inconnue (souche)",
    facts=["Jean Pichancourt (10/01/1660 Bar-le-Duc – 23/02/1706 Bar-le-Duc) épouse Anne Briel le 20/02/1691 à Bar-le-Duc Notre-Dame ; père de Marguerite Pichancourt (10/10/1700 Bar-le-Duc) — sa fiche propre n'affiche pas de parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §136)."],
    cls="mention",
    pdoc=doc("pichancourt","jean"))
add("mere-inconnue-jean-pichancourt-1660", 12, "petit", "Mère inconnue",
    "Décaïeule (mère de Jean Pichancourt)",
    "Mère de Jean Pichancourt · Dates inconnues (souche)",
    facts=["Jean Pichancourt (10/01/1660 Bar-le-Duc – 23/02/1706 Bar-le-Duc) épouse Anne Briel le 20/02/1691 à Bar-le-Duc Notre-Dame ; père de Marguerite Pichancourt (10/10/1700 Bar-le-Duc) — sa fiche propre n'affiche pas de parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §136)."],
    cls="mention",
    pdoc=doc("pichancourt","jean"))
add("jean-briel-1665", 12, "petit", "Jean Briel",
    "Décaïeul (père de Anne Briel)",
    "14/09/1737 · Époux d'Élisabeth Maginot",
    facts=["Fiche propre d'Anne Briel (21/03/1671 – 27/10/1742 Bar-le-Duc) : section Parents lue §136. ANOMALIE MAJEURE conservée : la fiche porte pour les parents des naissances vers 1665/1664, soit 6-7 ans avant la naissance d'Anne (1671) — dates paternelles/maternelles visiblement erronées (signalées par Geneanet), non reprises ; filiation nominale conservée, à confirmer sur l'acte. Anne Briel (1671 – 1742 Bar-le-Duc) épouse Jean Pichancourt le 20/02/1691 ; mère de Marguerite Pichancourt (1700). Source : arbre jacquesmarly (vérifié fiche par fiche §136)."],
    pdoc=doc("briel","anne"))
add("elisabeth-maginot-briel", 12, "petit", "Élisabeth Maginot",
    "Décaïeule (mère de Anne Briel)",
    "05/06/1714 Bar-le-Duc · Épouse de Jean Briel",
    facts=["Même anomalie de dates que ci-dessus. L'Élisabeth Maginot de Bar-le-Duc n'est pas rattachée à la lignée Maginot de Malancourt (§118) ni à celle de Seigneulles (Mengin Maginot §134) : homonymie de patronyme, aucun lien posé. Anne Briel (1671 – 1742 Bar-le-Duc) épouse Jean Pichancourt le 20/02/1691 ; mère de Marguerite Pichancourt (1700). Source : arbre jacquesmarly (vérifié fiche par fiche §136)."],
    pdoc=doc("briel","anne"))

# ---------- §137 : amont §125 Roussel/Collignon — génération 12 ----------
add("pere-inconnu-roussel", 12, "hutin", "Père inconnu de Germain Roussel",
    "Décaïeul (père de Germain Roussel)",
    "Père de Germain Roussel · Identité inconnue (souche)",
    facts=["Germain Roussel épouse Marie Collignon le 09/04/1709 à Void (Meuse) ; père de Marie Roussel (14/12/1719 Broussey-en-Blois) — sa fiche propre n'affiche pas de parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §137)."],
    cls="mention",
    pdoc=doc("roussel","germain"))
add("mere-inconnue-roussel", 12, "hutin", "Mère inconnue de Germain Roussel",
    "Décaïeule (mère de Germain Roussel)",
    "Mère de Germain Roussel · Dates inconnues (souche)",
    facts=["Germain Roussel épouse Marie Collignon le 09/04/1709 à Void (Meuse) ; père de Marie Roussel (14/12/1719 Broussey-en-Blois) — sa fiche propre n'affiche pas de parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §137)."],
    cls="mention",
    pdoc=doc("roussel","germain"))
add("francois-collignon-void", 12, "hutin", "François Collignon",
    "Décaïeul (père de Marie Collignon)",
    "Époux de Nicole Cousin · Dates inconnues (souche)",
    facts=["Fiche propre de Marie Collignon (épouse Germain Roussel le 09/04/1709 à Void) : section Parents lue §137. Distincte de Barbe Collignon (§124/§135) et de l'homonyme de Savonnières (§125) : aucun lien posé entre ces trois Collignon à ce stade. Marie Collignon épouse Germain Roussel le 09/04/1709 à Void ; mère de Marie Roussel (1719). Source : arbre jacquesmarly (vérifié fiche par fiche §137)."],
    pdoc=doc("collignon","marie"))
add("nicole-cousin", 12, "hutin", "Nicole Cousin",
    "Décaïeule (mère de Marie Collignon)",
    "Épouse de François Collignon · Dates inconnues (souche)",
    facts=["Les 9 occurrences « cousin » de l'arbre AHL sont le mot de parenté (cousin germain, mariage entre cousins), non le patronyme Cousin — aucun ancêtre commun prouvé. Marie Collignon épouse Germain Roussel le 09/04/1709 à Void ; mère de Marie Roussel (1719). Source : arbre jacquesmarly (vérifié fiche par fiche §137)."],
    pdoc=doc("collignon","marie"))

# ---------- §138 : amonts §127 — Guéry/Arnould, Thirion/Marson, Hodot/Claude, Thirion/Demange, génération 12 ----------
add("louis-guery-1663", 12, "guery", "Louis Guéry",
    "Décaïeul (père de Jean Guéry)",
    "07/10/1663 Robert-Espagne (Meuse) – 23/04/1722 Combles-en-Barrois · Époux de Françoise Martel",
    facts=["Fiche propre de Jean Guéry (12/09/1698 Combles – 26/05/1775 Combles, × Anne Arnould 25/01/1723) : section Parents lue §138. Jean Guéry (1698 – 1775 Combles) épouse Anne Arnould le 25/01/1723 ; père de Pierre Guéry (1726). Source : arbre jacquesmarly (vérifié fiche par fiche §138)."],
    pdoc=doc("guery","jean"))
add("francoise-martel", 12, "guery", "Françoise Martel",
    "Décaïeule (mère de Jean Guéry)",
    "06/05/1667 Combles-en-Barrois – 17/09/1719 Combles · Épouse de Louis Guéry",
    facts=["Jean Guéry (1698 – 1775 Combles) épouse Anne Arnould le 25/01/1723 ; père de Pierre Guéry (1726). Source : arbre jacquesmarly (vérifié fiche par fiche §138)."],
    pdoc=doc("guery","jean"))
add("jean-arnould-combles-1658", 12, "guery", "Jean Arnould de Combles",
    "Décaïeul (père de Anne Arnould)",
    "08/04/1658 Combles – avant 1723 · Époux de Janne Lancelot",
    facts=["Fiche propre d'Anne Arnould (15/01/1699 Combles – 23/09/1767 Combles, × Jean Guéry 1723) : section Parents lue §138. Jean Arnould de Combles (1658) est un homonyme distinct des Arnould de Malancourt (§117-118) et de Saint-Mihiel (Nicolas/Anne Porson §127) : aucun lien posé entre ces lignées Arnould. Anne Arnould (1699 – 1767 Combles) épouse Jean Guéry le 25/01/1723 ; mère de Pierre Guéry (1726). Source : arbre jacquesmarly (vérifié fiche par fiche §138)."],
    pdoc=doc("arnould","anne"))
add("janne-lancelot", 12, "guery", "Janne Lancelot",
    "Décaïeule (mère de Anne Arnould)",
    "avant 1723 · Épouse de Jean Arnould",
    facts=["Graphie « Janne » portée par la fiche-source, conservée telle quelle. Anne Arnould (1699 – 1767 Combles) épouse Jean Guéry le 25/01/1723 ; mère de Pierre Guéry (1726). Source : arbre jacquesmarly (vérifié fiche par fiche §138)."],
    pdoc=doc("arnould","anne"))
add("henry-thirion-1660", 12, "guery", "Henry Thirion",
    "Décaïeul (père de Jacques Thirion 1692)",
    "vers 1660 Trémont-sur-Saulx – 14/02/1710 Ville-sur-Saulx · Époux d'Anne Granpierre",
    facts=["Fiche propre de Jacques Thirion (02/10/1692 Ville-sur-Saulx – 25/04/1769 Combles, × Madeleine Marson 1717) : section Parents lue §138. Les frères Jacques (1692) et Sébastien (1699) Thirion relèvent de deux couples paternels distincts (Henry ×Granpierre / Claude ×Martel) : aucun lien fraternel posé sans acte. Jacques Thirion (1692 – 1769 Combles) épouse Madeleine Marson le 25/01/1717 ; père de Barbe Élisabeth Thirion (1726). Source : arbre jacquesmarly (vérifié fiche par fiche §138)."],
    pdoc=doc("thirion","jacques"))
add("anne-granpierre", 12, "guery", "Anne Granpierre",
    "Décaïeule (mère de Jacques Thirion 1692)",
    "06/11/1657 Ville-sur-Saulx – 07/09/1727 Ville-sur-Saulx · Épouse d'Henry Thirion",
    facts=["Le parrain Jacques Grandpierre et la marraine Lucie Arnould du baptême de Jacques (1692) confirment le réseau familial, sans lien Arnould posé avec les lignées de Malancourt/Saint-Mihiel. Jacques Thirion (1692 – 1769 Combles) épouse Madeleine Marson le 25/01/1717 ; père de Barbe Élisabeth Thirion (1726). Source : arbre jacquesmarly (vérifié fiche par fiche §138)."],
    pdoc=doc("thirion","jacques"))
add("ignace-marson", 12, "guery", "Ignace Marson",
    "Décaïeul (père de Madeleine Marson)",
    "vers 1660 – 02/03/1724 Sommelonne · Époux d'Anne Martin",
    facts=["Fiche propre de Madeleine Marson (16/04/1693 Sommelonne – 14/01/1773 Combles, × Jacques Thirion 1717) : section Parents lue §138. Madeleine Marson (1693 – 1773 Combles) épouse Jacques Thirion le 25/01/1717 ; mère de Barbe Élisabeth Thirion (1726). Source : arbre jacquesmarly (vérifié fiche par fiche §138)."],
    pdoc=doc("marson","madeleine"))
add("anne-martin-sommelonne", 12, "guery", "Anne Martin de Sommelonne",
    "Décaïeule (mère de Madeleine Marson)",
    "vers 1660 – 06/12/1727 Sommelonne · Épouse d'Ignace Marson",
    facts=["Les 119 occurrences « martin » de l'arbre AHL relèvent de patronymes alsaciens sans rapport prouvé avec cette Anne Martin de Sommelonne : aucun lien posé. Madeleine Marson (1693 – 1773 Combles) épouse Jacques Thirion le 25/01/1717 ; mère de Barbe Élisabeth Thirion (1726). Source : arbre jacquesmarly (vérifié fiche par fiche §138)."],
    pdoc=doc("marson","madeleine"))
add("claude-haudot-1660", 12, "guery", "Claude Haudot",
    "Décaïeul (père de Claude Hodot 1703)",
    "vers 1660 – avant 1730 · Époux de Marguerite Collinet",
    facts=["Fiche propre de Claude Hodot (vers 1703 – 21/01/1768 Combles, occurrence 1 ; × Lucie Claude 1730 puis Françoise Aubry 1752) : section Parents lue §138. Le père y est porté « Claude Haudot » (graphie Haudot) — homonyme père/fils distingués. L'anomalie Geneanet « témoin après sa mort » du père ne change pas la filiation nominale. Claude Hodot (v.1703 – 1768 Combles) épouse Lucie Claude le 16/01/1730 ; père de Claude Hodot (1730). Source : arbre jacquesmarly (vérifié fiche par fiche §138)."],
    pdoc=doc("hodot","claude",1))
add("marguerite-collinet", 12, "guery", "Marguerite Collinet",
    "Décaïeule (mère de Claude Hodot 1703)",
    "vers 1660 – avant 1730 · Épouse de Claude Haudot",
    facts=["Distincte de Marie Jeanne Collin (§116), souche définitive : aucune fusion. Claude Hodot (v.1703 – 1768 Combles) épouse Lucie Claude le 16/01/1730 ; père de Claude Hodot (1730). Source : arbre jacquesmarly (vérifié fiche par fiche §138)."],
    pdoc=doc("hodot","claude",1))
add("laurent-claude-1643", 12, "guery", "Laurent Claude",
    "Décaïeul (père de Lucie Claude)",
    "vers 1643 – 05/05/1719 Combles · Époux de Marguerite Martel",
    facts=["Fiche propre de Lucie Claude (18/04/1704 Combles – 08/02/1748 Combles, × Claude Hodot 1730) : section Parents lue §138. Lucie Claude (1704 – 1748 Combles) épouse Claude Hodot le 16/01/1730 ; mère de Claude Hodot (1730). Source : arbre jacquesmarly (vérifié fiche par fiche §138)."],
    pdoc=doc("claude","lucie"))
add("marguerite-martel", 12, "guery", "Marguerite Martel",
    "Décaïeule (mère de Lucie Claude)",
    "vers 1660 · Épouse de Laurent Claude",
    facts=["La mère de Lucie Claude porte le patronyme Martel, comme celle de Jean Guéry (Françoise Martel, §138) : parenté entre ces deux femmes non établie, aucun lien posé. Lucie Claude (1704 – 1748 Combles) épouse Claude Hodot le 16/01/1730 ; mère de Claude Hodot (1730). Source : arbre jacquesmarly (vérifié fiche par fiche §138)."],
    pdoc=doc("claude","lucie"))
add("claude-thirion-1663", 12, "guery", "Claude Thirion",
    "Décaïeul (père de Sébastien Thirion)",
    "10/09/1663 Brillon-en-Barrois – 28/03/1737 Combles · Époux de Jeanne Martel",
    facts=["Fiche propre de Sébastien Thirion (29/03/1699 Brillon – 06/07/1777 Combles, × Jeanne Demange 1733) : section Parents lue §138. Ce Claude Thirion est l'oncle (?) témoin du mariage de Jacques Thirion en 1717 ; lien formel entre les deux lignées Thirion non posé (voir la fiche d'Henry Thirion). Sébastien Thirion (1699 – 1777 Combles) épouse Jeanne Demange le 26/05/1733 ; père de Marie Anne Thirion (1734). Source : arbre jacquesmarly (vérifié fiche par fiche §138)."],
    pdoc=doc("thirion","sebastien"))
add("jeanne-martel", 12, "guery", "Jeanne Martel",
    "Décaïeule (mère de Sébastien Thirion)",
    "10/04/1656 Combles – 24/12/1731 Combles · Épouse de Claude Thirion",
    facts=["Troisième Martel de Combles lue en §138 (avec Françoise et Marguerite) : parentés éventuelles entre elles non établies, aucun lien posé. Sébastien Thirion (1699 – 1777 Combles) épouse Jeanne Demange le 26/05/1733 ; père de Marie Anne Thirion (1734). Source : arbre jacquesmarly (vérifié fiche par fiche §138)."],
    pdoc=doc("thirion","sebastien"))
add("francois-demange-1673", 12, "guery", "François Demange",
    "Décaïeul (père de Jeanne Demange)",
    "19/05/1673 Trémont-sur-Saulx – 05/05/1711 Combles · Époux de Marguerite Arnould",
    facts=["Fiche propre de Jeanne Demange (22/03/1708 Combles – 06/12/1742 Combles, × Sébastien Thirion 1733) : section Parents lue §138. Marguerite Arnould de Combles (1678) n'est pas rattachée aux lignées Arnould de Malancourt/Saint-Mihiel : aucun lien posé. Jeanne Demange (1708 – 1742 Combles) épouse Sébastien Thirion le 26/05/1733 ; mère de Marie Anne Thirion (1734). Source : arbre jacquesmarly (vérifié fiche par fiche §138)."],
    pdoc=doc("demange","jeanne"))
add("marguerite-arnould-1678", 12, "guery", "Marguerite Arnould de Combles",
    "Décaïeule (mère de Jeanne Demange)",
    "13/09/1678 Combles · Épouse de François Demange",
    facts=["Jeanne Demange (1708 – 1742 Combles) épouse Sébastien Thirion le 26/05/1733 ; mère de Marie Anne Thirion (1734). Source : arbre jacquesmarly (vérifié fiche par fiche §138)."],
    pdoc=doc("demange","jeanne"))

# ---------- §139 : amonts §127 (II) — Michaux/Barnabé, Arnould/Porson, Derosne/Cousin, Jussy/Huvat, génération 12 ----------
add("pierre-michaux-1645", 12, "guery", "Pierre Michaux",
    "Décaïeul (père de Jean Michaux)",
    "08/04/1645 Laimont (Meuse) · Époux de Nicole Maillard",
    facts=["Fiche propre de Jean Michaux (03/03/1667 Laimont – 14/12/1722 Laimont, occurrence 1 ; × Marie Barnabé 21/11/1684) : section Parents lue §139. Le bandeau de la fiche nomme aussi un grand-père paternel Nicolas Michaux (1620) et un grand-père maternel François Maillard (1610-1672) — génération 13, non insérés. Jean Michaux (1667 – 1722 Laimont) épouse Marie Barnabé le 21/11/1684 ; père de Joseph Michaux (v.1699). Source : arbre jacquesmarly (vérifié fiche par fiche §139)."],
    pdoc=doc("michaux","jean",1))
add("nicole-maillard", 12, "guery", "Nicole Maillard",
    "Décaïeule (mère de Jean Michaux)",
    "vers 1649 · Épouse de Pierre Michaux",
    facts=["Jean Michaux (1667 – 1722 Laimont) épouse Marie Barnabé le 21/11/1684 ; père de Joseph Michaux (v.1699). Source : arbre jacquesmarly (vérifié fiche par fiche §139)."],
    pdoc=doc("michaux","jean",1))
add("nicolas-barnabe-1637", 12, "guery", "Nicolas Barnabé",
    "Décaïeul (père de Marie Barnabé)",
    "16/11/1637 Laimont – 26/01/1682 Laimont · Époux de Claudine Barnabé",
    facts=["Fiche propre de Marie Barnabé (30/04/1664 Laimont – 21/01/1748 Combles, × Jean Michaux 1684) : section Parents lue §139. Les deux parents portent le même patronyme Barnabé : cousinage éventuel non établi sans acte, aucun lien posé au-delà de la filiation nominale. Le bandeau nomme un grand-père paternel Girard Barnabé (v.1604) — génération 13, non inséré. Marie Barnabé (1664 – 1748 Combles) épouse Jean Michaux le 21/11/1684 ; mère de Joseph Michaux (v.1699). Source : arbre jacquesmarly (vérifié fiche par fiche §139)."],
    pdoc=doc("barnabe","marie"))
add("claudine-barnabe", 12, "guery", "Claudine Barnabé",
    "Décaïeule (mère de Marie Barnabé)",
    "vers 1646 – 05/04/1681 Laimont · Épouse de Nicolas Barnabé",
    facts=["Marie Barnabé (1664 – 1748 Combles) épouse Jean Michaux le 21/11/1684 ; mère de Joseph Michaux (v.1699). Source : arbre jacquesmarly (vérifié fiche par fiche §139)."],
    pdoc=doc("barnabe","marie"))
add("claude-arnould-1623", 12, "guery", "Claude Arnould de Combles",
    "Décaïeul (père de Nicolas Arnould 1654)",
    "vers 1623 Combles – 06/05/1662 Combles · Époux de Lucie Derosne",
    facts=["Fiche propre de Nicolas Arnould (13/10/1654 Combles – 24/01/1723 Combles, occurrence 4 isolée après écart des homonymes 1684/1713/1760/1834 ; × Anne Porson 14/05/1675) : section Parents lue §139. L'acte de 1681 qualifie Jean Arnould (1658, déjà inséré §138 comme père d'Anne Arnould) de « son frère » : fratrie documentée, aucun second lien posé. Le témoin Claude Arnould « frère au Nicolas » de l'acte de 1675 est un homonyme frère du père (décédé en 1662) : prudence notée. Nicolas Arnould (1654 – 1723 Combles) épouse Anne Porson le 14/05/1675 ; père de Marie Anne Arnould (v.1700). Source : arbre jacquesmarly (vérifié fiche par fiche §139)."],
    pdoc=doc("arnould","nicolas",4))
add("lucie-derosne", 12, "guery", "Lucie Derosne",
    "Décaïeule (mère de Nicolas Arnould 1654)",
    "1611 – 19/05/1708 Bar-le-Duc · Épouse de Claude Arnould",
    facts=["Réseau Derosne de Combles (§139 : Claude Derosne 1665, Margueritte Derosne) : parenté précise avec Lucie Derosne non établie, aucun lien posé. Nicolas Arnould (1654 – 1723 Combles) épouse Anne Porson le 14/05/1675 ; père de Marie Anne Arnould (v.1700). Source : arbre jacquesmarly (vérifié fiche par fiche §139)."],
    pdoc=doc("arnould","nicolas",4))
add("claude-porson-1631", 12, "guery", "Claude Porson",
    "Décaïeul (père de Anne Porson)",
    "vers 1631 Combles – 07/09/1696 Combles · Époux de Françoise Robinot",
    facts=["Fiche propre d'Anne Porson (vers 1650 Combles – 05/02/1730 Combles, × Nicolas Arnould 1675) : section Parents lue §139. Anne Porson (v.1650 – 1730 Combles) épouse Nicolas Arnould le 14/05/1675 ; mère de Marie Anne Arnould (v.1700). Source : arbre jacquesmarly (vérifié fiche par fiche §139)."],
    pdoc=doc("porson","anne"))
add("francoise-robinot", 12, "guery", "Françoise Robinot",
    "Décaïeule (mère de Anne Porson)",
    "04/11/1632 Bar-le-Duc – 03/10/1685 Combles · Épouse de Claude Porson",
    facts=["Anne Porson (v.1650 – 1730 Combles) épouse Nicolas Arnould le 14/05/1675 ; mère de Marie Anne Arnould (v.1700). Source : arbre jacquesmarly (vérifié fiche par fiche §139)."],
    pdoc=doc("porson","anne"))
add("claude-derosne-pere", 12, "guery", "Claude Derosne père",
    "Décaïeul (père de Claude Derosne 1665)",
    "avant 1627 – 10/08/1679 Combles · Époux de Catherine Milot",
    facts=["Fiche propre de Claude Derosne (08/09/1665 Combles – 19/01/1703 Combles, × Barbe Cousin 20/02/1691) : section Parents lue §139. Homonymes père (avant 1627) et fils (1665) distingués des autres Claude Derosne/Derone de Combles. Claude Derosne (1665 – 1703 Combles) épouse Barbe Cousin le 20/02/1691 ; père de François Derosne (1702). Source : arbre jacquesmarly (vérifié fiche par fiche §139)."],
    pdoc=doc("derosne","claude"))
add("catherine-milot", 12, "guery", "Catherine Milot",
    "Décaïeule (mère de Claude Derosne 1665)",
    "avant 1632 – 29/03/1692 Combles · Épouse de Claude Derosne père",
    facts=["Claude Derosne (1665 – 1703 Combles) épouse Barbe Cousin le 20/02/1691 ; père de François Derosne (1702). Source : arbre jacquesmarly (vérifié fiche par fiche §139)."],
    pdoc=doc("derosne","claude"))
add("antoine-cousin-1653", 12, "guery", "Antoine Cousin",
    "Décaïeul (père de Barbe Cousin)",
    "avant 1653 – 26/04/1688 Combles · Époux de Jeanne Martel",
    facts=["Fiche propre de Barbe Cousin (21/12/1669 Combles – 09/08/1722 Combles, × Claude Derosne 1691) : section Parents lue §139. Patronyme Cousin réel ici, mais les 9 occurrences « cousin » de l'arbre AHL restent le mot de parenté : aucun ancêtre commun prouvé. Barbe Cousin (1669 – 1722 Combles) épouse Claude Derosne le 20/02/1691 ; mère de François Derosne (1702). Source : arbre jacquesmarly (vérifié fiche par fiche §139)."],
    pdoc=doc("cousin","barbe"))
add("jeanne-martel-cousin", 12, "guery", "Jeanne Martel (épouse Cousin)",
    "Décaïeule (mère de Barbe Cousin)",
    "avant 1653 – après 1667 · Épouse d'Antoine Cousin",
    facts=["Quatrième Martel de Combles relevée (§138-139 : Françoise ×Louis Guéry, Marguerite ×Laurent Claude, Jeanne ×Claude Thirion, Jeanne ×Antoine Cousin) : parentés éventuelles entre elles non établies, aucun lien posé. Barbe Cousin (1669 – 1722 Combles) épouse Claude Derosne le 20/02/1691 ; mère de François Derosne (1702). Source : arbre jacquesmarly (vérifié fiche par fiche §139)."],
    pdoc=doc("cousin","barbe"))
add("jean-jussy", 12, "guery", "Jean Jussy",
    "Décaïeul (père de Claude Jussy)",
    "Dates inconnues (souche nominale) · Époux de Claudine",
    facts=["Fiche propre de Claude Jussy (vers 1654 – 29/02/1728 Combles, × Marguerite Marie Huvat 05/07/1689) : section Parents lue §139, sans dates pour les deux parents. Jean Jussy est qualifié « père » aux témoins de l'acte de mariage de 1689. Claude Jussy (v.1654 – 1728 Combles) épouse Marguerite Marie Huvat le 05/07/1689 ; père d'Anne Jussy (1705). Source : arbre jacquesmarly (vérifié fiche par fiche §139)."],
    pdoc=doc("jussy","claude"))
add("claudine-cl", 12, "guery", "Claudine « CL… »",
    "Décaïeule (mère de Claude Jussy)",
    "Dates inconnues · Épouse de Jean Jussy",
    facts=["Le nom de famille de la mère est tronqué « CL… » sur la fiche-source : porté tel quel, sans reconstitution. Claude Jussy (v.1654 – 1728 Combles) épouse Marguerite Marie Huvat le 05/07/1689 ; père d'Anne Jussy (1705). Source : arbre jacquesmarly (vérifié fiche par fiche §139)."],
    pdoc=doc("jussy","claude"))
add("claude-huvat", 12, "guery", "Claude Huvat",
    "Décaïeul (père de Marguerite Marie Huvat)",
    "Dates inconnues (souche nominale) · Époux de Margueritte Derosne",
    facts=["Fiche propre de Marguerite Marie Huvat (30/12/1680 Combles, × Claude Jussy 05/07/1689) : section Parents lue §139, sans dates pour les deux parents. Claude Huvat est qualifié « père » aux témoins de l'acte de mariage de 1689. Marguerite Marie Huvat (née 1680 Combles) épouse Claude Jussy le 05/07/1689 ; mère d'Anne Jussy (1705). Source : arbre jacquesmarly (vérifié fiche par fiche §139)."],
    pdoc=doc("huvat","marguerite+marie"))
add("margueritte-derosne", 12, "guery", "Margueritte Derosne",
    "Décaïeule (mère de Marguerite Marie Huvat)",
    "Dates inconnues · Épouse de Claude Huvat",
    facts=["Graphie « Margueritte » portée par la fiche-source, conservée telle quelle. ANOMALIE conservée : naissance 1680 et mariage 1689 donnent une épouse de 8 ans (signalée par Geneanet, déjà relevée §127) — date de naissance ou de mariage à confirmer sur l'acte ; filiation nominale conservée. Marguerite Marie Huvat (née 1680 Combles) épouse Claude Jussy le 05/07/1689 ; mère d'Anne Jussy (1705). Source : arbre jacquesmarly (vérifié fiche par fiche §139)."],
    pdoc=doc("huvat","marguerite+marie"))

# ---------- §140 : amonts génération 9 lesser — génération 10, 5 souches (Leser, Gablion, Klein, Feuerstolz, Schmitt) ----------
add("pere-inconnu-n-leser", 10, "lesser", "Père inconnu",
    "Octaïeul (père de N. Leser)",
    "Père de N. Leser · Identité inconnue (souche)",
    facts=["« N. Leser », père de Nicolas Leser (1766-1818), n'est nommé que par son initiale dans l'arbre jacquesmarly : aucun prénom, aucune date, aucune fiche propre — ses parents sont inconnus, souches des deux côtés, cartes « mention » insérées. Sujet acte primaire : baptême de Nicolas Leser (1766) à identifier pour lever l'initiale. Source : arbre jacquesmarly (vérifié fiche par fiche §140 ; §104 pour Feuerstolz/Schmitt)."],
    cls="mention",
    pdoc=doc("leser","nicolas"))
add("mere-inconnue-n-leser", 10, "lesser", "Mère inconnue",
    "Octaïeule (mère de N. Leser)",
    "Mère de N. Leser · Dates inconnues (souche)",
    facts=["« N. Leser », père de Nicolas Leser (1766-1818), n'est nommé que par son initiale dans l'arbre jacquesmarly : aucun prénom, aucune date, aucune fiche propre — ses parents sont inconnus, souches des deux côtés, cartes « mention » insérées. Sujet acte primaire : baptême de Nicolas Leser (1766) à identifier pour lever l'initiale. Source : arbre jacquesmarly (vérifié fiche par fiche §140 ; §104 pour Feuerstolz/Schmitt)."],
    cls="mention",
    pdoc=doc("leser","nicolas"))
add("pere-inconnu-augustin-gablion", 10, "lesser", "Père inconnu",
    "Octaïeul (père de Augustin Gablion)",
    "Père de Augustin Gablion · Identité inconnue (souche)",
    facts=["Augustin Gablion (vers 1740 Landeau, Bavière, tisserand ; × Anne Élisabeth Klein) ; père de Catherine Gabilion (28/10/1770 Landeau – 08/10/1847 Keskastel) — sa fiche propre, lue §140, n'affiche pas de parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §140 ; §104 pour Feuerstolz/Schmitt)."],
    cls="mention",
    pdoc=doc("gablion","augustin"))
add("mere-inconnue-augustin-gablion", 10, "lesser", "Mère inconnue",
    "Octaïeule (mère de Augustin Gablion)",
    "Mère de Augustin Gablion · Dates inconnues (souche)",
    facts=["Augustin Gablion (vers 1740 Landeau, Bavière, tisserand ; × Anne Élisabeth Klein) ; père de Catherine Gabilion (28/10/1770 Landeau – 08/10/1847 Keskastel) — sa fiche propre, lue §140, n'affiche pas de parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §140 ; §104 pour Feuerstolz/Schmitt)."],
    cls="mention",
    pdoc=doc("gablion","augustin"))
add("pere-inconnu-anne-elisabeth-klein", 10, "lesser", "Père inconnu",
    "Octaïeul (père de Anne Élisabeth Klein)",
    "Père de Anne Élisabeth Klein · Identité inconnue (souche)",
    facts=["Anne Élisabeth Klein (vers 1740 Keskastel, résidence Landeau ; × Augustin Gablion) ; mère de Catherine Gabilion (1770) — sa fiche propre, lue §140, n'affiche pas de parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Klein de Keskastel, souche distincte des Klein des arbres Ahl : aucune identité établie (§103). Source : arbre jacquesmarly (vérifié fiche par fiche §140 ; §104 pour Feuerstolz/Schmitt)."],
    cls="mention",
    pdoc=doc("klein","anne+elisabeth"))
add("mere-inconnue-anne-elisabeth-klein", 10, "lesser", "Mère inconnue",
    "Octaïeule (mère de Anne Élisabeth Klein)",
    "Mère de Anne Élisabeth Klein · Dates inconnues (souche)",
    facts=["Anne Élisabeth Klein (vers 1740 Keskastel, résidence Landeau ; × Augustin Gablion) ; mère de Catherine Gabilion (1770) — sa fiche propre, lue §140, n'affiche pas de parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Klein de Keskastel, souche distincte des Klein des arbres Ahl : aucune identité établie (§103). Source : arbre jacquesmarly (vérifié fiche par fiche §140 ; §104 pour Feuerstolz/Schmitt)."],
    cls="mention",
    pdoc=doc("klein","anne+elisabeth"))
add("pere-inconnu-jean-feuerstolz", 10, "lesser", "Père inconnu",
    "Octaïeul (père de Jean Feuerstolz)",
    "Père de Jean Feuerstolz · Identité inconnue (souche)",
    facts=["Jean Feuerstolz (vers 1730 ; × Élisabeth Schmitt) ; père de Pierre Feuerstolz, journalier à Keskastel — sa fiche minimale, lue §104, n'affiche pas de parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §140 ; §104 pour Feuerstolz/Schmitt)."],
    cls="mention",
    pdoc=doc("feuerstolz","pierre"))
add("mere-inconnue-jean-feuerstolz", 10, "lesser", "Mère inconnue",
    "Octaïeule (mère de Jean Feuerstolz)",
    "Mère de Jean Feuerstolz · Dates inconnues (souche)",
    facts=["Jean Feuerstolz (vers 1730 ; × Élisabeth Schmitt) ; père de Pierre Feuerstolz, journalier à Keskastel — sa fiche minimale, lue §104, n'affiche pas de parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §140 ; §104 pour Feuerstolz/Schmitt)."],
    cls="mention",
    pdoc=doc("feuerstolz","pierre"))
add("pere-inconnu-elisabeth-schmitt", 10, "lesser", "Père inconnu",
    "Octaïeul (père de Élisabeth Schmitt)",
    "Père de Élisabeth Schmitt · Identité inconnue (souche)",
    facts=["Élisabeth Schmitt (vers 1730 – avant 1818 ; × Jean Feuerstolz) ; mère de Pierre Feuerstolz — sa fiche minimale, lue §104, n'affiche pas de parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Schmitt de Keskastel, souche distincte des Schmitt (Schmidt) de Hirschland de l'arbre AHL : aucune identité établie (§104). Source : arbre jacquesmarly (vérifié fiche par fiche §140 ; §104 pour Feuerstolz/Schmitt)."],
    cls="mention",
    pdoc=doc("feuerstolz","pierre"))
add("mere-inconnue-elisabeth-schmitt", 10, "lesser", "Mère inconnue",
    "Octaïeule (mère de Élisabeth Schmitt)",
    "Mère de Élisabeth Schmitt · Dates inconnues (souche)",
    facts=["Élisabeth Schmitt (vers 1730 – avant 1818 ; × Jean Feuerstolz) ; mère de Pierre Feuerstolz — sa fiche minimale, lue §104, n'affiche pas de parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Schmitt de Keskastel, souche distincte des Schmitt (Schmidt) de Hirschland de l'arbre AHL : aucune identité établie (§104). Source : arbre jacquesmarly (vérifié fiche par fiche §140 ; §104 pour Feuerstolz/Schmitt)."],
    cls="mention",
    pdoc=doc("feuerstolz","pierre"))

# ---------- §141 : amonts génération 8 §115 — génération 9 (8 nommés/mixtes, 13 souches) ----------
add("antoine-palleaudeau", 9, "jeandrot", "Antoine Palleaudeau",
    "Heptaïeul (père de Étienne Paleaudeau)",
    "vers 1739 – 29/09/1771 Empeau (Saint-Médard, Creuse) · Époux de Marie Le Grand",
    facts=["Fiche propre d'Étienne Paleaudeau (29/11/1769 Empeau – 06/03/1864 Empeau, × Anthoinette Maumy 1796) : section Parents lue §141. Graphies Paleaudeau (fils) / Palleaudeau (père) conservées. Les anomalies Geneanet de témoins avant naissance sont conservées (§115). Étienne Paleaudeau (1769 – 1864 Saint-Médard, cultivateur/maçon) épouse Anthoinette Maumy le 25/06/1796 ; père de Jean Pallaudeau (1808). Source : arbre jacquesmarly (vérifié fiche par fiche §141)."],
    pdoc=doc("paleaudeau","etienne"))
add("marie-le-grand", 9, "jeandrot", "Marie Le Grand",
    "Heptaïeule (mère de Étienne Paleaudeau)",
    "Épouse d'Antoine Palleaudeau · Dates inconnues (souche)",
    facts=["Étienne Paleaudeau (1769 – 1864 Saint-Médard, cultivateur/maçon) épouse Anthoinette Maumy le 25/06/1796 ; père de Jean Pallaudeau (1808). Source : arbre jacquesmarly (vérifié fiche par fiche §141)."],
    pdoc=doc("paleaudeau","etienne"))
add("jean-maumy-1719", 9, "jeandrot", "Jean Maumy",
    "Heptaïeul (père de Anthoinette Maumy)",
    "vers 1719 · Époux de Marie Martinot",
    facts=["Fiche propre d'Anthoinette Maumy (02/11/1771 Empeau – 23/08/1811 Empeaux, × Étienne Paleaudeau 1796) : section Parents lue §141. Jean Maumy, 77 ans, est témoin au mariage de sa fille en 1796 — cohérent disposée avec la naissance vers 1719 portée. Anthoinette Maumy (1771 – 1811 Empeaux) épouse Étienne Paleaudeau le 25/06/1796 ; mère de Jean Pallaudeau (1808). Source : arbre jacquesmarly (vérifié fiche par fiche §141)."],
    pdoc=doc("maumy","anthoinette"))
add("marie-martinot", 9, "jeandrot", "Marie Martinot",
    "Heptaïeule (mère de Anthoinette Maumy)",
    "Épouse de Jean Maumy · Dates inconnues (souche)",
    facts=["Anthoinette Maumy (1771 – 1811 Empeaux) épouse Étienne Paleaudeau le 25/06/1796 ; mère de Jean Pallaudeau (1808). Source : arbre jacquesmarly (vérifié fiche par fiche §141)."],
    pdoc=doc("maumy","anthoinette"))
add("jean-roufanche-1698", 9, "rouffanche", "Jean Roufanche",
    "Heptaïeul (père de Anthoine Roufanche)",
    "vers 1698 – 22/10/1743 Les Grattes (Oradour-sur-Glane) · Époux de Catherine Dupuy",
    facts=["Fiche propre d'Anthoine Roufanche (journalier, × Marguerite Grand le 18/01/1763 aux Grattes, †<1798) : section Parents lue §141. Orthographe Roufanche (père) / Rouffanche (Léonard fils) conservée sur nos cartes (§115). Anthoine Roufanche (†<1798 Oradour) épouse Marguerite Grand le 18/01/1763 ; père de Léonard Rouffanche (1770). Source : arbre jacquesmarly (vérifié fiche par fiche §141)."],
    pdoc=doc("roufanche","anthoine"))
add("catherine-dupuy-1697", 9, "rouffanche", "Catherine Dupuy",
    "Heptaïeule (mère de Anthoine Roufanche)",
    "vers 1697 – 20/06/1747 Les Grattes · Épouse de Jean Roufanche",
    facts=["Anthoine Roufanche (†<1798 Oradour) épouse Marguerite Grand le 18/01/1763 ; père de Léonard Rouffanche (1770). Source : arbre jacquesmarly (vérifié fiche par fiche §141)."],
    pdoc=doc("roufanche","anthoine"))
add("pierre-grand-1692", 9, "rouffanche", "Pierre Grand",
    "Heptaïeul (père de Marguerite Grand)",
    "vers 1692 – 06/10/1762 Oradour-sur-Glane · Époux de Marguerite Gautier",
    facts=["Fiche propre de Marguerite Grand (× Anthoine Roufanche 1763) : section Parents lue §141. « Grand », patronyme haut-viennois, est sans rapport avec l'adjectif/prénom usuel des arbres AHL (§115) : aucun lien. Marguerite Grand épouse Anthoine Roufanche le 18/01/1763 ; mère de Léonard Rouffanche (1770). Source : arbre jacquesmarly (vérifié fiche par fiche §141)."],
    pdoc=doc("grand","marguerite"))
add("marguerite-gautier-1709", 9, "rouffanche", "Marguerite Gautier",
    "Heptaïeule (mère de Marguerite Grand)",
    "vers 1709 – 26/09/1788 Oradour-sur-Glane · Épouse de Pierre Grand",
    facts=["Marguerite Grand épouse Anthoine Roufanche le 18/01/1763 ; mère de Léonard Rouffanche (1770). Source : arbre jacquesmarly (vérifié fiche par fiche §141)."],
    pdoc=doc("grand","marguerite"))
add("leonard-boyer-la-rose", 9, "rouffanche", "Léonard Boyer La Rose",
    "Heptaïeul (père de Marie Boyer)",
    "26/03/1755 Veyrac (date portée, non reprise) · Époux de Jeanne Pacaille",
    facts=["Fiche propre de Marie Boyer (15/11/1743 Veyrac – 24/01/1794 Lascaux, occurrence 1 ; ×1 Pierre Hyvernaud 1759, ×2 Pierre Nougier) : section Parents lue §141. ANOMALIE MAJEURE conservée : le père est porté né le 26/03/1755, douze ans APRÈS sa fille (1743) — date paternelle visiblement erronée, non reprise ; filiation nominale conservée, à confirmer sur l'acte. Patronyme composé « Boyer La Rose » porté tel quel. Marie Boyer (1743 – 1794 Lascaux) épouse Pierre Nougier (2e union, après Pierre Hyvernaud †1763 mentionné sans lien) ; mère de Pierre Nougier (1786). Source : arbre jacquesmarly (vérifié fiche par fiche §141)."],
    pdoc=doc("boyer","marie",1))
add("jeanne-pacaille", 9, "rouffanche", "Jeanne Pacaille",
    "Heptaïeule (mère de Marie Boyer)",
    "vers 1702 – 05/06/1752 Veyrac · Épouse de Léonard Boyer La Rose",
    facts=["Marie Boyer (1743 – 1794 Lascaux) épouse Pierre Nougier (2e union, après Pierre Hyvernaud †1763 mentionné sans lien) ; mère de Pierre Nougier (1786). Source : arbre jacquesmarly (vérifié fiche par fiche §141)."],
    pdoc=doc("boyer","marie",1))
add("jean-medard-jouron", 9, "etienne", "Jean Médard Jouron",
    "Heptaïeul (père de Marie Jeanne Jouron)",
    "Malancourt (Meuse) · Époux de Barbe Perottin",
    facts=["Fiche propre de Marie Jeanne Jouron (Malancourt, × Pierre Arnould le 12/01/1779 à Malancourt, †<1809) : section Parents lue §141, père sans dates portées. Le bandeau nomme un grand-père paternel Pierre Jouron (†<1762) × Barbe Beauchot — génération 10, non inséré. Le rattachement de cette lignée Jouron de Malancourt à celle de Jean Jouron v.1749 reste non établi (§110) : aucun lien posé. Marie Jeanne Jouron (†<1809 Malancourt) épouse Pierre Arnould le 12/01/1779. Source : arbre jacquesmarly (vérifié fiche par fiche §141).", "Fiche propre lue §155 : Parents confirmés Pierre Jouron (†<1762) × Barbe Beauchot — couple ≠ Pierre Jouron poss.1675 × Anne Aymée (§154), non encore porté en arbre. Lien non posé (1 groupe = 1 enfant) ; Barbe Perottin est sa seconde épouse (m. 10/02/1752, après Jacques Jouron le 18/01/1742). La question du mari de Barbe Perottin portée aux cartes (§109 Jacques / §141 Jean Médard) reste ouverte et relève des actes primaires de Malancourt."],
    pdoc=doc("jouron","marie+jeanne"))
add("barbe-perottin-medard", 9, "etienne", "Barbe Perottin (épouse Médard)",
    "Heptaïeule (mère de Marie Jeanne Jouron)",
    "vers 1718 Malancourt – avant 1772 · Épouse de Jean Médard Jouron",
    facts=["CONFLIT DE FICHES conservé : une carte homonyme « Barbe Perottin » (~1718 Malancourt – <1772, épouse de Jacques Jouron, mère de Jean Jouron v.1749) existe déjà en génération 9 (§109) — mêmes dates et lieu, époux différemment nommés (Jacques vs Jean Médard Jouron). Fusion non posée : à trancher sur les actes de Malancourt ; les deux fiches-source sont conservées telles quelles. Marie Jeanne Jouron (†<1809 Malancourt) épouse Pierre Arnould le 12/01/1779. Source : arbre jacquesmarly (vérifié fiche par fiche §141).", "Fiche propre lue §155 : Parents confirmés Martin Perottin (?1690–?1745) × Marie Caillard (?1690–<1747) — déjà en arbre (§154) via le groupe Barbe Perottin poss.1718 (Barbe × 1 Jacques Jouron en 1742, × 2 Jean Médard Jouron en 1752). Lien non posé (1 groupe = 1 enfant) ; la question du mari de Barbe Perottin portée aux deux cartes (Jacques §109 vs Jean Médard §141) reste ouverte et relève des actes primaires de Malancourt."],
    pdoc=doc("jouron","marie+jeanne"))
add("alexandre-mathias-1700", 9, "desoudin", "Alexandre Mathias",
    "Heptaïeul (père de Élisabeth Mathias)",
    "vers 1700 Malancourt · Époux de Lucie Toussaint",
    facts=["Fiche propre d'Élisabeth Mathias (vers 1730 Malancourt, × François Viard le 02/09/1754) : section Parents lue §141, dates « possibly 1700 » portées en prudence. Les 137 occurrences « mathias » de l'arbre AHL relèvent surtout du prénom usuel alsacien : aucun lien avec ce patronyme de Malancourt (≠ Mathias Leibrock §115). Élisabeth Mathias (v.1730 Malancourt) épouse François Viard le 02/09/1754 ; mère d'Hélène Viard (v.1765). Source : arbre jacquesmarly (vérifié fiche par fiche §141)."],
    pdoc=doc("mathias","elisabeth"))
add("lucie-toussaint-malancourt", 9, "desoudin", "Lucie Toussaint de Malancourt",
    "Heptaïeule (mère de Élisabeth Mathias)",
    "vers 1700 Malancourt · Épouse d'Alexandre Mathias",
    facts=["Les 47 occurrences « toussaint » de l'arbre AHL sont alsaciennes/badoises sans rapport prouvé avec cette Lucie Toussaint de Malancourt : homonymie, aucun lien posé. Élisabeth Mathias (v.1730 Malancourt) épouse François Viard le 02/09/1754 ; mère d'Hélène Viard (v.1765). Source : arbre jacquesmarly (vérifié fiche par fiche §141)."],
    pdoc=doc("mathias","elisabeth"))
add("francois-robit-pere", 9, "rouffanche", "François Robit père",
    "Heptaïeul (père de François Robit)",
    "Dates inconnues (souche nominale) · Époux de Marguerite Marlieu",
    facts=["Bandeau et section Parents de la fiche de François Robit fils (v.1772, × Jeanne Roufanche 1798) lus §141 : le père y est porté « François Robit » sans dates et la mère « ?? » inconnue. Homonymes père/fils distingués ; notre carte génération 8 est le père de Marguerite Roby, qualifié « père de la mariée » à son mariage de 1798 (§115). François Robit père épouse Marguerite Marlieu ; père de Marguerite Roby (v.1779) et de François Robit fils (v.1772, mentionné sans lien). Source : arbre jacquesmarly (vérifié fiche par fiche §141)."],
    pdoc=doc("robit","francois"))
add("mere-inconnue-robit", 9, "rouffanche", "Mère inconnue de François Robit",
    "Heptaïeule (mère de François Robit)",
    "Mère de François Robit père · Identité inconnue (souche)",
    facts=["François Robit père épouse Marguerite Marlieu ; père de Marguerite Roby (v.1779) et de François Robit fils (v.1772, mentionné sans lien). Source : arbre jacquesmarly (vérifié fiche par fiche §141)."],
    cls="mention",
    pdoc=doc("robit","francois"))
add("pere-inconnu-marguerite-marlieu", 9, "rouffanche", "Père inconnu",
    "Heptaïeul (père de Marguerite Marlieu)",
    "Père de Marguerite Marlieu · Identité inconnue (souche)",
    facts=["Marguerite Marlieu (†<1798, × François Robit père) ; mère de Marguerite Roby (v.1779) — sa fiche propre, lue §141, n'affiche pas de parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §141)."],
    cls="mention",
    pdoc=doc("marlieu","marguerite"))
add("mere-inconnue-marguerite-marlieu", 9, "rouffanche", "Mère inconnue",
    "Heptaïeule (mère de Marguerite Marlieu)",
    "Mère de Marguerite Marlieu · Dates inconnues (souche)",
    facts=["Marguerite Marlieu (†<1798, × François Robit père) ; mère de Marguerite Roby (v.1779) — sa fiche propre, lue §141, n'affiche pas de parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §141)."],
    cls="mention",
    pdoc=doc("marlieu","marguerite"))
add("pere-inconnu-francois-terlaud", 9, "rouffanche", "Père inconnu",
    "Heptaïeul (père de François Terlaud)",
    "Père de François Terlaud · Identité inconnue (souche)",
    facts=["François Terlaud (cultivateur à Saint-Junien, × Marie Barathaud) ; père de Françoise Terlaud (1791) — sa fiche propre, lue §141, porte des parents « X Terlaud » × « ? ? » inutilisables : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §141)."],
    cls="mention",
    pdoc=doc("terlaud","francois"))
add("mere-inconnue-francois-terlaud", 9, "rouffanche", "Mère inconnue",
    "Heptaïeule (mère de François Terlaud)",
    "Mère de François Terlaud · Dates inconnues (souche)",
    facts=["François Terlaud (cultivateur à Saint-Junien, × Marie Barathaud) ; père de Françoise Terlaud (1791) — sa fiche propre, lue §141, porte des parents « X Terlaud » × « ? ? » inutilisables : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §141)."],
    cls="mention",
    pdoc=doc("terlaud","francois"))
add("pere-inconnu-marie-barathaud", 9, "rouffanche", "Père inconnu",
    "Heptaïeul (père de Marie Barathaud)",
    "Père de Marie Barathaud · Identité inconnue (souche)",
    facts=["Marie Barathaud (× François Terlaud) ; mère de Françoise Terlaud (1791) — sa fiche propre, lue §141, n'affiche pas de parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §141)."],
    cls="mention",
    pdoc=doc("barathaud","marie"))
add("mere-inconnue-marie-barathaud", 9, "rouffanche", "Mère inconnue",
    "Heptaïeule (mère de Marie Barathaud)",
    "Mère de Marie Barathaud · Dates inconnues (souche)",
    facts=["Marie Barathaud (× François Terlaud) ; mère de Françoise Terlaud (1791) — sa fiche propre, lue §141, n'affiche pas de parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §141)."],
    cls="mention",
    pdoc=doc("barathaud","marie"))
add("pere-inconnu-pierre-nougier-pere", 9, "rouffanche", "Père inconnu",
    "Heptaïeul (père de Pierre Nougier père)",
    "Père de Pierre Nougier père · Identité inconnue (souche)",
    facts=["Pierre Nougier père (†<1807, × Marie Boyer) ; père de Pierre Nougier (05/05/1786 Javerdat) — sa fiche propre (occurrence 2, isolée après écart des homonymes 1786 et v.1797), lue §141, n'affiche pas de parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Homonyme fils distingué (§115). Source : arbre jacquesmarly (vérifié fiche par fiche §141)."],
    cls="mention",
    pdoc=doc("nougier","pierre",2))
add("mere-inconnue-pierre-nougier-pere", 9, "rouffanche", "Mère inconnue",
    "Heptaïeule (mère de Pierre Nougier père)",
    "Mère de Pierre Nougier père · Dates inconnues (souche)",
    facts=["Pierre Nougier père (†<1807, × Marie Boyer) ; père de Pierre Nougier (05/05/1786 Javerdat) — sa fiche propre (occurrence 2, isolée après écart des homonymes 1786 et v.1797), lue §141, n'affiche pas de parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Homonyme fils distingué (§115). Source : arbre jacquesmarly (vérifié fiche par fiche §141)."],
    cls="mention",
    pdoc=doc("nougier","pierre",2))
add("pere-inconnu-henri-bliard", 9, "etienne", "Père inconnu",
    "Heptaïeul (père de Henri Bliard)",
    "Père de Henri Bliard · Identité inconnue (souche)",
    facts=["Henri Bliard (× Jeanne Cohault) ; père d'Anne Marie Bliard (1767) — fiche lue §§117-120 sans parents : souches des deux côtés, cartes « mention » insérées (souche définitive, ne pas réinterroger). Source : arbre jacquesmarly (vérifié fiche par fiche §141)."],
    cls="mention",
    pdoc=doc("bliard","anne+marie"))
add("mere-inconnue-henri-bliard", 9, "etienne", "Mère inconnue",
    "Heptaïeule (mère de Henri Bliard)",
    "Mère de Henri Bliard · Dates inconnues (souche)",
    facts=["Henri Bliard (× Jeanne Cohault) ; père d'Anne Marie Bliard (1767) — fiche lue §§117-120 sans parents : souches des deux côtés, cartes « mention » insérées (souche définitive, ne pas réinterroger). Source : arbre jacquesmarly (vérifié fiche par fiche §141)."],
    cls="mention",
    pdoc=doc("bliard","anne+marie"))
add("pere-inconnu-jeanne-cohault", 9, "etienne", "Père inconnu",
    "Heptaïeul (père de Jeanne Cohault)",
    "Père de Jeanne Cohault · Identité inconnue (souche)",
    facts=["Jeanne Cohault (× Henri Bliard) ; mère d'Anne Marie Bliard (1767) — souche définitive §§117-120 : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §141)."],
    cls="mention",
    pdoc=doc("bliard","anne+marie"))
add("mere-inconnue-jeanne-cohault", 9, "etienne", "Mère inconnue",
    "Heptaïeule (mère de Jeanne Cohault)",
    "Mère de Jeanne Cohault · Dates inconnues (souche)",
    facts=["Jeanne Cohault (× Henri Bliard) ; mère d'Anne Marie Bliard (1767) — souche définitive §§117-120 : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §141)."],
    cls="mention",
    pdoc=doc("bliard","anne+marie"))
add("pere-inconnu-charles-messner", 9, "schaeffer", "Père inconnu",
    "Heptaïeul (père de Charles Messner)",
    "Père de Charles Messner · Identité inconnue (souche)",
    facts=["Charles Messner (× Catherine Mertz, †<1823 Romanswiller) ; père d'Élisabeth Messner (1804) — souche définitive §§117-120 : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §141)."],
    cls="mention",
    pdoc=doc("messner","elisabeth"))
add("mere-inconnue-charles-messner", 9, "schaeffer", "Mère inconnue",
    "Heptaïeule (mère de Charles Messner)",
    "Mère de Charles Messner · Dates inconnues (souche)",
    facts=["Charles Messner (× Catherine Mertz, †<1823 Romanswiller) ; père d'Élisabeth Messner (1804) — souche définitive §§117-120 : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §141)."],
    cls="mention",
    pdoc=doc("messner","elisabeth"))
add("pere-inconnu-catherine-mertz", 9, "schaeffer", "Père inconnu",
    "Heptaïeul (père de Catherine Mertz)",
    "Père de Catherine Mertz · Identité inconnue (souche)",
    facts=["Catherine Mertz (× Charles Messner) ; mère d'Élisabeth Messner (1804) — les « Mertz » AHL désignent l'arbre Geneanet « romer » cité en source, aucun rapport : souches des deux côtés, cartes « mention » insérées (souche définitive §§117-120). Source : arbre jacquesmarly (vérifié fiche par fiche §141)."],
    cls="mention",
    pdoc=doc("messner","elisabeth"))
add("mere-inconnue-catherine-mertz", 9, "schaeffer", "Mère inconnue",
    "Heptaïeule (mère de Catherine Mertz)",
    "Mère de Catherine Mertz · Dates inconnues (souche)",
    facts=["Catherine Mertz (× Charles Messner) ; mère d'Élisabeth Messner (1804) — les « Mertz » AHL désignent l'arbre Geneanet « romer » cité en source, aucun rapport : souches des deux côtés, cartes « mention » insérées (souche définitive §§117-120). Source : arbre jacquesmarly (vérifié fiche par fiche §141)."],
    cls="mention",
    pdoc=doc("messner","elisabeth"))
add("pere-inconnu-jean-georges-schaefer-aine", 9, "schaeffer", "Père inconnu",
    "Heptaïeul (père de Jean Georges Schaefer l'Aîné)",
    "Père de Jean Georges Schaefer l'Aîné · Identité inconnue (souche)",
    facts=["Jean Georges Schaefer l'Aîné (× Barbe Graf) ; père de Jean Georges Schaefer (1802-1841) — homonymes père/fils distingués : souches des deux côtés, cartes « mention » insérées (souche définitive §§117-120 ; Schaefer sans second « f » ≠ Schaeffer AHL). Source : arbre jacquesmarly (vérifié fiche par fiche §141)."],
    cls="mention",
    pdoc=doc("schaefer","jean+georges"))
add("mere-inconnue-jean-georges-schaefer-aine", 9, "schaeffer", "Mère inconnue",
    "Heptaïeule (mère de Jean Georges Schaefer l'Aîné)",
    "Mère de Jean Georges Schaefer l'Aîné · Dates inconnues (souche)",
    facts=["Jean Georges Schaefer l'Aîné (× Barbe Graf) ; père de Jean Georges Schaefer (1802-1841) — homonymes père/fils distingués : souches des deux côtés, cartes « mention » insérées (souche définitive §§117-120 ; Schaefer sans second « f » ≠ Schaeffer AHL). Source : arbre jacquesmarly (vérifié fiche par fiche §141)."],
    cls="mention",
    pdoc=doc("schaefer","jean+georges"))
add("pere-inconnu-barbe-graf-1775", 9, "schaeffer", "Père inconnu",
    "Heptaïeul (père de Barbe Graf)",
    "Père de Barbe Graf · Identité inconnue (souche)",
    facts=["Barbe Graf (v.1775 Neuvillers-sur-Fave, × Jean Georges Schaefer l'Aîné) ; mère de Jean Georges Schaefer (1802) — la fiche affiche « X Graf × ? ? » comme ses parents, inutilisables : souches des deux côtés, cartes « mention » insérées (souche définitive §§117-120). Source : arbre jacquesmarly (vérifié fiche par fiche §141)."],
    cls="mention",
    pdoc=doc("schaefer","jean+georges"))
add("mere-inconnue-barbe-graf-1775", 9, "schaeffer", "Mère inconnue",
    "Heptaïeule (mère de Barbe Graf)",
    "Mère de Barbe Graf · Dates inconnues (souche)",
    facts=["Barbe Graf (v.1775 Neuvillers-sur-Fave, × Jean Georges Schaefer l'Aîné) ; mère de Jean Georges Schaefer (1802) — la fiche affiche « X Graf × ? ? » comme ses parents, inutilisables : souches des deux côtés, cartes « mention » insérées (souche définitive §§117-120). Source : arbre jacquesmarly (vérifié fiche par fiche §141)."],
    cls="mention",
    pdoc=doc("schaefer","jean+georges"))
add("pere-inconnu-jean-vieille", 9, "malet", "Père inconnu",
    "Heptaïeul (père de Jean Vieille)",
    "Père de Jean Vieille · Identité inconnue (souche)",
    facts=["Jean Vieille (× épouse inconnue déjà portée en carte « mention » génération 8) ; père de Marie Anne Louise Vieille (1754 Molliens-Vidame) — souche définitive §§117-120 (La Vieille de Molliens-Vidame ≠ Lydie Vieille AHL) : souches des deux côtés pour ses propres parents, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §141)."],
    cls="mention",
    pdoc=doc("vieille","marie+anne+louise"))
add("mere-inconnue-jean-vieille", 9, "malet", "Mère inconnue",
    "Heptaïeule (mère de Jean Vieille)",
    "Mère de Jean Vieille · Dates inconnues (souche)",
    facts=["Jean Vieille (× épouse inconnue déjà portée en carte « mention » génération 8) ; père de Marie Anne Louise Vieille (1754 Molliens-Vidame) — souche définitive §§117-120 (La Vieille de Molliens-Vidame ≠ Lydie Vieille AHL) : souches des deux côtés pour ses propres parents, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §141)."],
    cls="mention",
    pdoc=doc("vieille","marie+anne+louise"))
add("pere-inconnu-claude-poulain-1740", 9, "desoudin", "Père inconnu",
    "Heptaïeul (père de Claude Poulain)",
    "Père de Claude Poulain · Identité inconnue (souche)",
    facts=["Claude Poulain (v.1740) ; père de Louis Auguste Poulain (v.1778 Malancourt) — souche définitive §119 (sources familiales Péridon) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §141)."],
    cls="mention",
    pdoc=doc("poulain","louis+auguste"))
add("mere-inconnue-claude-poulain-1740", 9, "desoudin", "Mère inconnue",
    "Heptaïeule (mère de Claude Poulain)",
    "Mère de Claude Poulain · Dates inconnues (souche)",
    facts=["Claude Poulain (v.1740) ; père de Louis Auguste Poulain (v.1778 Malancourt) — souche définitive §119 (sources familiales Péridon) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §141)."],
    cls="mention",
    pdoc=doc("poulain","louis+auguste"))
add("pere-inconnu-marie-jeanne-pingard", 9, "desoudin", "Père inconnu",
    "Heptaïeul (père de Marie Jeanne Pingard)",
    "Père de Marie Jeanne Pingard · Identité inconnue (souche)",
    facts=["Marie Jeanne Pingard ; mère de Louis Auguste Poulain (v.1778) — souche définitive §119 : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §141)."],
    cls="mention",
    pdoc=doc("poulain","louis+auguste"))
add("mere-inconnue-marie-jeanne-pingard", 9, "desoudin", "Mère inconnue",
    "Heptaïeule (mère de Marie Jeanne Pingard)",
    "Mère de Marie Jeanne Pingard · Dates inconnues (souche)",
    facts=["Marie Jeanne Pingard ; mère de Louis Auguste Poulain (v.1778) — souche définitive §119 : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §141)."],
    cls="mention",
    pdoc=doc("poulain","louis+auguste"))

# ---------- §142 : seniors génération 7 §116 — génération 8 (4 nommés, 7 souches) ----------
add("jean-baptiste-dupontrone-1740", 8, "malet", "Jean Baptiste Dupontroné",
    "Hexaïeul (père de Nicolas Dupontroné)",
    "09/03/1740 Belloy-sur-Somme – 18/04/1783 Belloy · Époux de Marie Agnès Holleville",
    facts=["Fiche propre de Nicolas Dupontroné (18/07/1777 Belloy, ménager, × Marie Honorine Parfaite Dubois 19/10/1810) : section Parents lue §142 (registres AD80, déjà mobilisés §116). Orthographe Dupontroné (fiche) conservée. Nicolas est « informant, son fils » au décès de sa mère en 1804 : cohérence vérifiée. Nicolas Dupontroné (1777 Belloy) épouse Marie Honorine Parfaite Dubois le 19/10/1810 ; père d'Eugène Nicolas Dupontroné (1827). Source : arbre jacquesmarly (vérifié fiche par fiche §142)."],
    pdoc=doc("dupontrone","nicolas"))
add("marie-agnes-holleville", 8, "malet", "Marie Agnès Holleville",
    "Hexaïeule (mère de Nicolas Dupontroné)",
    "18/06/1740 Belloy-sur-Somme – 20/01/1804 Belloy · Épouse de Jean Baptiste Dupontroné",
    facts=["Nicolas Dupontroné (1777 Belloy) épouse Marie Honorine Parfaite Dubois le 19/10/1810 ; père d'Eugène Nicolas Dupontroné (1827). Source : arbre jacquesmarly (vérifié fiche par fiche §142)."],
    pdoc=doc("dupontrone","nicolas"))
add("jean-baptiste-dubois-1761", 8, "malet", "Jean Baptiste Dubois",
    "Hexaïeul (père de Marie Honorine Dubois)",
    "04/01/1761 Belloy-sur-Somme – 13/10/1835 Belloy · Époux de Geneviève Boistel",
    facts=["Fiche propre de Marie Honorine Parfaite Dubois (22/02/1790 Belloy, × Nicolas Dupontroné 1810) : section Parents lue §142. Jean Baptiste Dubois est « son gendre » déclarant au décès de Geneviève Boistel (1841) : cohérence vérifiée. Marie Honorine Parfaite Dubois (1790 Belloy) épouse Nicolas Dupontroné le 19/10/1810 ; mère d'Eugène Nicolas Dupontroné (1827). Source : arbre jacquesmarly (vérifié fiche par fiche §142)."],
    pdoc=doc("dubois","marie+honorine+parfaite"))
add("genevieve-boistel", 8, "malet", "Geneviève Boistel",
    "Hexaïeule (mère de Marie Honorine Dubois)",
    "14/04/1761 Belloy-sur-Somme – 25/01/1841 Belloy · Épouse de Jean Baptiste Dubois",
    facts=["Graphie Boistel (fiche) conservée ; le bandeau porte aussi « BOITEL » pour les ascendants — génération 9, non insérés. Marie Honorine Parfaite Dubois (1790 Belloy) épouse Nicolas Dupontroné le 19/10/1810 ; mère d'Eugène Nicolas Dupontroné (1827). Source : arbre jacquesmarly (vérifié fiche par fiche §142)."],
    pdoc=doc("dubois","marie+honorine+parfaite"))
add("victor-patrice-patte", 8, "malet", "Victor Patrice Patte",
    "Hexaïeul (père de Pierre Léonard Patte)",
    "21/01/1751 Courcelles-sous-Moyencourt – 04/03/1805 Courcelles · Époux de Marie Françoise Pétronille Petit",
    facts=["Fiche propre de Pierre Léonard Patte (10/04/1784 Courcelles, tonnelier, × Marie Anne Cécile Crimont 1819) : section Parents lue §142 (registre AD80 film 1740920, déjà mobilisé §116). Pierre Léonard Patte (1784 – <1866 Courcelles) épouse Marie Anne Cécile Crimont le 19/01/1819 ; père de Victoire Aglaé Trophine Patte (1826). Source : arbre jacquesmarly (vérifié fiche par fiche §142)."],
    pdoc=doc("patte","pierre+leonard"))
add("marie-francoise-petronille-petit", 8, "malet", "Marie Françoise Pétronille Petit",
    "Hexaïeule (mère de Pierre Léonard Patte)",
    "22/05/1758 Courcelles-sous-Moyencourt · Épouse de Victor Patrice Patte",
    facts=["Les 10 occurrences « petit » de l'arbre AHL relèvent de l'adjectif/prénom usuel : aucun lien avec ce patronyme picard, homonymie documentée. Pierre Léonard Patte (1784 – <1866 Courcelles) épouse Marie Anne Cécile Crimont le 19/01/1819 ; père de Victoire Aglaé Trophine Patte (1826). Source : arbre jacquesmarly (vérifié fiche par fiche §142)."],
    pdoc=doc("patte","pierre+leonard"))
add("antoine-michel-crimont", 8, "malet", "Antoine Michel Crimont",
    "Hexaïeul (père de Marie Anne Cécile Crimont)",
    "29/09/1762 Courcelles-sous-Moyencourt · Époux de Geneviève Bachimont",
    facts=["Fiche propre de Marie Anne Cécile Crimont (24/02/1792 Courcelles, × Pierre Léonard Patte 1819) : section Parents lue §142. Antoine Michel est « son père » témoin au mariage de 1819 ; le grand-père Maurice Crimont (1738) y est aussi témoin — génération 9, non inséré. Marie Anne Cécile Crimont (1792 – <1866 Belloy) épouse Pierre Léonard Patte le 19/01/1819 ; mère de Victoire Aglaé Trophine Patte (1826). Source : arbre jacquesmarly (vérifié fiche par fiche §142)."],
    pdoc=doc("crimont","marie+anne+cecile"))
add("genevieve-bachimont", 8, "malet", "Geneviève Bachimont",
    "Hexaïeule (mère de Marie Anne Cécile Crimont)",
    "avant 1760 · Épouse d'Antoine Michel Crimont",
    facts=["Sans autres dates portées sur la fiche. Marie Anne Cécile Crimont (1792 – <1866 Belloy) épouse Pierre Léonard Patte le 19/01/1819 ; mère de Victoire Aglaé Trophine Patte (1826). Source : arbre jacquesmarly (vérifié fiche par fiche §142)."],
    pdoc=doc("crimont","marie+anne+cecile"))
add("pere-inconnu-jean-claude-bossus", 8, "malet", "Père inconnu",
    "Hexaïeul (père de Jean-Claude Servais Bossus)",
    "Père de Jean-Claude Servais Bossus · Identité inconnue (souche)",
    facts=["Jean-Claude Servais Bossus Bochus (vers 1734 Houffalize — origine « peut-être » au §103, réserve conservée — manœuvre, †28/03/1784 Lachaussée ; × Marie-Louise Boullenger) ; père de Marie-Madeleine Bossus (1784) — sa fiche propre, lue §142, n'affiche pas de parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Patronyme double Bossus Bochus porté par la fiche-source. Source : arbre jacquesmarly (vérifié fiche par fiche §142)."],
    cls="mention",
    pdoc=doc("bossus","jean+claude+servais"))
add("mere-inconnue-jean-claude-bossus", 8, "malet", "Mère inconnue",
    "Hexaïeule (mère de Jean-Claude Servais Bossus)",
    "Mère de Jean-Claude Servais Bossus · Dates inconnues (souche)",
    facts=["Jean-Claude Servais Bossus Bochus (vers 1734 Houffalize — origine « peut-être » au §103, réserve conservée — manœuvre, †28/03/1784 Lachaussée ; × Marie-Louise Boullenger) ; père de Marie-Madeleine Bossus (1784) — sa fiche propre, lue §142, n'affiche pas de parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Patronyme double Bossus Bochus porté par la fiche-source. Source : arbre jacquesmarly (vérifié fiche par fiche §142)."],
    cls="mention",
    pdoc=doc("bossus","jean+claude+servais"))
add("pere-inconnu-marie-louise-boullenger", 8, "malet", "Père inconnu",
    "Hexaïeul (père de Marie-Louise Boullenger)",
    "Père de Marie-Louise Boullenger · Identité inconnue (souche)",
    facts=["Marie-Louise Boullenger (v.1746 – 10/07/1789 La Chaussée-Tirancourt ; × Jean-Claude Bossus) ; mère de Marie-Madeleine Bossus (1784) — sa fiche propre, lue §142, n'affiche pas de parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Son frère Martin Boullenger (v.1739) est « oncle de la mariée » en 1807 (§103). Source : arbre jacquesmarly (vérifié fiche par fiche §142)."],
    cls="mention",
    pdoc=doc("boullenger","marie+louise"))
add("mere-inconnue-marie-louise-boullenger", 8, "malet", "Mère inconnue",
    "Hexaïeule (mère de Marie-Louise Boullenger)",
    "Mère de Marie-Louise Boullenger · Dates inconnues (souche)",
    facts=["Marie-Louise Boullenger (v.1746 – 10/07/1789 La Chaussée-Tirancourt ; × Jean-Claude Bossus) ; mère de Marie-Madeleine Bossus (1784) — sa fiche propre, lue §142, n'affiche pas de parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Son frère Martin Boullenger (v.1739) est « oncle de la mariée » en 1807 (§103). Source : arbre jacquesmarly (vérifié fiche par fiche §142)."],
    cls="mention",
    pdoc=doc("boullenger","marie+louise"))
add("pere-inconnu-mathias-leibrock", 8, "schaeffer", "Père inconnu",
    "Hexaïeul (père de Mathias Leibrock)",
    "Père de Mathias Leibrock · Identité inconnue (souche)",
    facts=["Mathias Leibrock (Romanswiller, × Élisabeth Messner) ; père d'Élisabeth Leibrock (1837) — les parents affichés sur sa fiche sont impossibles pour une naissance vers 1790 (documenté §103) : souches des deux côtés, cartes « mention » insérées, sauf acte primaire Romanswiller 1790. Source : arbre jacquesmarly (vérifié fiche par fiche §142)."],
    cls="mention",
    pdoc=doc("leibrock","elisabeth"))
add("mere-inconnue-mathias-leibrock", 8, "schaeffer", "Mère inconnue",
    "Hexaïeule (mère de Mathias Leibrock)",
    "Mère de Mathias Leibrock · Dates inconnues (souche)",
    facts=["Mathias Leibrock (Romanswiller, × Élisabeth Messner) ; père d'Élisabeth Leibrock (1837) — les parents affichés sur sa fiche sont impossibles pour une naissance vers 1790 (documenté §103) : souches des deux côtés, cartes « mention » insérées, sauf acte primaire Romanswiller 1790. Source : arbre jacquesmarly (vérifié fiche par fiche §142)."],
    cls="mention",
    pdoc=doc("leibrock","elisabeth"))
add("pere-inconnu-barbe-graf", 8, "schaeffer", "Père inconnu",
    "Hexaïeul (père de Barbe Graf)",
    "Père de Barbe Graf · Identité inconnue (souche)",
    facts=["Barbe Graf (v.1775 Neuvillers-sur-Fave, × Jean Georges Schaefer l'Aîné) ; mère de Jean Georges Schaefer (1802) — la fiche lue §103 affiche « X Graf × ? ? » comme ses parents, inutilisables : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §142)."],
    cls="mention",
    pdoc=doc("graf","barbe"))
add("mere-inconnue-barbe-graf", 8, "schaeffer", "Mère inconnue",
    "Hexaïeule (mère de Barbe Graf)",
    "Mère de Barbe Graf · Dates inconnues (souche)",
    facts=["Barbe Graf (v.1775 Neuvillers-sur-Fave, × Jean Georges Schaefer l'Aîné) ; mère de Jean Georges Schaefer (1802) — la fiche lue §103 affiche « X Graf × ? ? » comme ses parents, inutilisables : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §142)."],
    cls="mention",
    pdoc=doc("graf","barbe"))
add("pere-inconnu-francois-blandin", 8, "etienne", "Père inconnu",
    "Hexaïeul (père de François Blandin)",
    "Père de François Blandin · Identité inconnue (souche)",
    facts=["François Blandin (× Marie Madeleine Drouet) ; père de Jean François Blandin (mariage 03/08/1836 Malancourt) — souche définitive §117 : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §142)."],
    cls="mention",
    pdoc=doc("blandin","jean+francois"))
add("mere-inconnue-francois-blandin", 8, "etienne", "Mère inconnue",
    "Hexaïeule (mère de François Blandin)",
    "Mère de François Blandin · Dates inconnues (souche)",
    facts=["François Blandin (× Marie Madeleine Drouet) ; père de Jean François Blandin (mariage 03/08/1836 Malancourt) — souche définitive §117 : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §142)."],
    cls="mention",
    pdoc=doc("blandin","jean+francois"))
add("pere-inconnu-marie-madeleine-drouet", 8, "etienne", "Père inconnu",
    "Hexaïeul (père de Marie Madeleine Drouet)",
    "Père de Marie Madeleine Drouet · Identité inconnue (souche)",
    facts=["Marie Madeleine Drouet (× François Blandin) ; mère de Jean François Blandin — souche définitive §117 : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §142)."],
    cls="mention",
    pdoc=doc("blandin","jean+francois"))
add("mere-inconnue-marie-madeleine-drouet", 8, "etienne", "Mère inconnue",
    "Hexaïeule (mère de Marie Madeleine Drouet)",
    "Mère de Marie Madeleine Drouet · Dates inconnues (souche)",
    facts=["Marie Madeleine Drouet (× François Blandin) ; mère de Jean François Blandin — souche définitive §117 : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §142)."],
    cls="mention",
    pdoc=doc("blandin","jean+francois"))
add("pere-inconnu-nicolas-arnould-1760", 8, "desoudin", "Père inconnu",
    "Hexaïeul (père de Nicolas Arnould 1760)",
    "Père de Nicolas Arnould 1760 · Identité inconnue (souche)",
    facts=["Nicolas Arnould (vers 1760 Paris, × Hélène Viard le 23/03/1797 à Malancourt) ; père de Marie Louise Arnould (1804) — sa fiche propre, lue §139, n'affiche pas de parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Ne pas confondre avec les homonymes Nicolas Arnould 1654/1684/1713/1834 (§§138-139). Source : arbre jacquesmarly (vérifié fiche par fiche §142)."],
    cls="mention",
    pdoc=doc("arnould","nicolas"))
add("mere-inconnue-nicolas-arnould-1760", 8, "desoudin", "Mère inconnue",
    "Hexaïeule (mère de Nicolas Arnould 1760)",
    "Mère de Nicolas Arnould 1760 · Dates inconnues (souche)",
    facts=["Nicolas Arnould (vers 1760 Paris, × Hélène Viard le 23/03/1797 à Malancourt) ; père de Marie Louise Arnould (1804) — sa fiche propre, lue §139, n'affiche pas de parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Ne pas confondre avec les homonymes Nicolas Arnould 1654/1684/1713/1834 (§§138-139). Source : arbre jacquesmarly (vérifié fiche par fiche §142)."],
    cls="mention",
    pdoc=doc("arnould","nicolas"))

# ---------- §143 : branche ettel sans PAR (générations 9-11) — 13 souches ----------
add("pere-inconnu-michel-koelle", 10, "ettel", "Père inconnu",
    "Octaïeul (père de Michel Koellé)",
    "Père de Michel Koellé · Identité inconnue (souche)",
    facts=["Michel Koellé (vers 1730, dates minimales sans lieu) ; père de George Koellé — fiche minimale de la souche lue §103, sans parents portés : souches des deux côtés, cartes « mention » insérées (souche définitive, ne pas réinterroger). Source : arbre jacquesmarly (vérifié fiche par fiche §143)."],
    cls="mention",
    pdoc=doc("koelle","michel"))
add("mere-inconnue-michel-koelle", 10, "ettel", "Mère inconnue",
    "Octaïeule (mère de Michel Koellé)",
    "Mère de Michel Koellé · Dates inconnues (souche)",
    facts=["Michel Koellé (vers 1730, dates minimales sans lieu) ; père de George Koellé — fiche minimale de la souche lue §103, sans parents portés : souches des deux côtés, cartes « mention » insérées (souche définitive, ne pas réinterroger). Source : arbre jacquesmarly (vérifié fiche par fiche §143)."],
    cls="mention",
    pdoc=doc("koelle","michel"))
add("pere-inconnu-salome-karcher", 10, "ettel", "Père inconnu",
    "Octaïeul (père de Salomé Karcher)",
    "Père de Salomé Karcher · Identité inconnue (souche)",
    facts=["Salomé Karcher (vers 1730, dates minimales sans lieu) ; mère de George Koellé — fiche minimale de la souche lue §103, sans parents portés : souches des deux côtés, cartes « mention » insérées (souche définitive). Source : arbre jacquesmarly (vérifié fiche par fiche §143)."],
    cls="mention",
    pdoc=doc("karcher","salome"))
add("mere-inconnue-salome-karcher", 10, "ettel", "Mère inconnue",
    "Octaïeule (mère de Salomé Karcher)",
    "Mère de Salomé Karcher · Dates inconnues (souche)",
    facts=["Salomé Karcher (vers 1730, dates minimales sans lieu) ; mère de George Koellé — fiche minimale de la souche lue §103, sans parents portés : souches des deux côtés, cartes « mention » insérées (souche définitive). Source : arbre jacquesmarly (vérifié fiche par fiche §143)."],
    cls="mention",
    pdoc=doc("karcher","salome"))
add("pere-inconnu-jean-philippe-flach", 10, "ettel", "Père inconnu",
    "Octaïeul (père de Jean Philippe Flach)",
    "Père de Jean Philippe Flach · Identité inconnue (souche)",
    facts=["Jean Philippe Flach (vers 1730, dates minimales) ; père d'Anne Marguerite Flach — fiche minimale de la souche lue §103, sans parents portés : souches des deux côtés, cartes « mention » insérées (souche définitive). Source : arbre jacquesmarly (vérifié fiche par fiche §143)."],
    cls="mention",
    pdoc=doc("flach","jean+philippe"))
add("mere-inconnue-jean-philippe-flach", 10, "ettel", "Mère inconnue",
    "Octaïeule (mère de Jean Philippe Flach)",
    "Mère de Jean Philippe Flach · Dates inconnues (souche)",
    facts=["Jean Philippe Flach (vers 1730, dates minimales) ; père d'Anne Marguerite Flach — fiche minimale de la souche lue §103, sans parents portés : souches des deux côtés, cartes « mention » insérées (souche définitive). Source : arbre jacquesmarly (vérifié fiche par fiche §143)."],
    cls="mention",
    pdoc=doc("flach","jean+philippe"))
add("pere-inconnu-anne-marie-haehnel", 10, "ettel", "Père inconnu",
    "Octaïeul (père de Anne Marie Haehnel)",
    "Père de Anne Marie Haehnel · Identité inconnue (souche)",
    facts=["Anne Marie Haehnel (vers 1730, dates minimales) ; mère d'Anne Marguerite Flach — fiche minimale de la souche lue §103, sans parents portés : souches des deux côtés, cartes « mention » insérées (souche définitive). Source : arbre jacquesmarly (vérifié fiche par fiche §143)."],
    cls="mention",
    pdoc=doc("haehnel","anne+marie"))
add("mere-inconnue-anne-marie-haehnel", 10, "ettel", "Mère inconnue",
    "Octaïeule (mère de Anne Marie Haehnel)",
    "Mère de Anne Marie Haehnel · Dates inconnues (souche)",
    facts=["Anne Marie Haehnel (vers 1730, dates minimales) ; mère d'Anne Marguerite Flach — fiche minimale de la souche lue §103, sans parents portés : souches des deux côtés, cartes « mention » insérées (souche définitive). Source : arbre jacquesmarly (vérifié fiche par fiche §143)."],
    cls="mention",
    pdoc=doc("haehnel","anne+marie"))
add("pere-inconnu-johannes-ettel", 11, "ettel", "Père inconnu",
    "Endécaïeul (père de Johannes Ettel)",
    "Père de Johannes Ettel · Identité inconnue (souche)",
    facts=["Johannes Ettel (× Anna Elisabetha Keysser, import christian57 2021) ; père de Jean Michel Nicolas Ettel (1737 Dörrenbach) — sa fiche propre, lue §143, n'affiche ni dates ni parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §143)."],
    cls="mention",
    pdoc=doc("ettel","johannes"))
add("mere-inconnue-johannes-ettel", 11, "ettel", "Mère inconnue",
    "Endécaïeule (mère de Johannes Ettel)",
    "Mère de Johannes Ettel · Dates inconnues (souche)",
    facts=["Johannes Ettel (× Anna Elisabetha Keysser, import christian57 2021) ; père de Jean Michel Nicolas Ettel (1737 Dörrenbach) — sa fiche propre, lue §143, n'affiche ni dates ni parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §143)."],
    cls="mention",
    pdoc=doc("ettel","johannes"))
add("pere-inconnu-anna-elisabeth-keysser", 11, "ettel", "Père inconnu",
    "Endécaïeul (père de Anna Elisabetha Keysser)",
    "Père de Anna Elisabetha Keysser · Identité inconnue (souche)",
    facts=["Anna Elisabetha Keysser/Keyßer (× Johannes Ettel) ; mère de Jean Michel Nicolas Ettel (1737) — sa fiche propre, lue §143, n'affiche ni dates ni parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §143)."],
    cls="mention",
    pdoc=doc("keysser","anna+elisabetha"))
add("mere-inconnue-anna-elisabeth-keysser", 11, "ettel", "Mère inconnue",
    "Endécaïeule (mère de Anna Elisabetha Keysser)",
    "Mère de Anna Elisabetha Keysser · Dates inconnues (souche)",
    facts=["Anna Elisabetha Keysser/Keyßer (× Johannes Ettel) ; mère de Jean Michel Nicolas Ettel (1737) — sa fiche propre, lue §143, n'affiche ni dates ni parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §143)."],
    cls="mention",
    pdoc=doc("keysser","anna+elisabetha"))
add("pere-inconnu-jean-martin-fried", 11, "ettel", "Père inconnu",
    "Endécaïeul (père de Jean Martin Fried)",
    "Père de Jean Martin Fried · Identité inconnue (souche)",
    facts=["Jean Martin Fried (× Anne Catherine Silberg, import christian57 2021) ; père d'Anne Dorothée Fried (v.1737) — sa fiche propre, lue §143, n'affiche ni dates ni parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Fried ≠ Freund de l'arbre Ahl (§103). Source : arbre jacquesmarly (vérifié fiche par fiche §143)."],
    cls="mention",
    pdoc=doc("fried","jean+martin"))
add("mere-inconnue-jean-martin-fried", 11, "ettel", "Mère inconnue",
    "Endécaïeule (mère de Jean Martin Fried)",
    "Mère de Jean Martin Fried · Dates inconnues (souche)",
    facts=["Jean Martin Fried (× Anne Catherine Silberg, import christian57 2021) ; père d'Anne Dorothée Fried (v.1737) — sa fiche propre, lue §143, n'affiche ni dates ni parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Fried ≠ Freund de l'arbre Ahl (§103). Source : arbre jacquesmarly (vérifié fiche par fiche §143)."],
    cls="mention",
    pdoc=doc("fried","jean+martin"))
add("pere-inconnu-anne-catherine-silberg", 11, "ettel", "Père inconnu",
    "Endécaïeul (père de Anne Catherine Silberg)",
    "Père de Anne Catherine Silberg · Identité inconnue (souche)",
    facts=["Anne Catherine Silberg (× Jean Martin Fried) ; mère d'Anne Dorothée Fried (v.1737) — aucun parent porté sur les fiches lues (§103) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §143)."],
    cls="mention",
    pdoc=doc("fried","jean+martin"))
add("mere-inconnue-anne-catherine-silberg", 11, "ettel", "Mère inconnue",
    "Endécaïeule (mère de Anne Catherine Silberg)",
    "Mère de Anne Catherine Silberg · Dates inconnues (souche)",
    facts=["Anne Catherine Silberg (× Jean Martin Fried) ; mère d'Anne Dorothée Fried (v.1737) — aucun parent porté sur les fiches lues (§103) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §143)."],
    cls="mention",
    pdoc=doc("fried","jean+martin"))
add("pere-inconnu-leonard-stauffert", 11, "ettel", "Père inconnu",
    "Endécaïeul (père de Léonard Stauffert)",
    "Père de Léonard Stauffert · Identité inconnue (souche)",
    facts=["Léonard Stauffert (pêcheur à Strasbourg, × Marie Barbe Ziegler) ; père de Jean Daniel Stauffert (1750) — sa fiche propre, lue §143, n'affiche ni dates ni parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §143)."],
    cls="mention",
    pdoc=doc("stauffert","leonard"))
add("mere-inconnue-leonard-stauffert", 11, "ettel", "Mère inconnue",
    "Endécaïeule (mère de Léonard Stauffert)",
    "Mère de Léonard Stauffert · Dates inconnues (souche)",
    facts=["Léonard Stauffert (pêcheur à Strasbourg, × Marie Barbe Ziegler) ; père de Jean Daniel Stauffert (1750) — sa fiche propre, lue §143, n'affiche ni dates ni parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §143)."],
    cls="mention",
    pdoc=doc("stauffert","leonard"))
add("pere-inconnu-marie-barbe-ziegler", 11, "ettel", "Père inconnu",
    "Endécaïeul (père de Marie Barbe Ziegler)",
    "Père de Marie Barbe Ziegler · Identité inconnue (souche)",
    facts=["Marie Barbe Ziegler (× Léonard Stauffert) ; mère de Jean Daniel Stauffert (1750) — aucun parent porté sur les fiches lues (§103) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §143)."],
    cls="mention",
    pdoc=doc("stauffert","leonard"))
add("mere-inconnue-marie-barbe-ziegler", 11, "ettel", "Mère inconnue",
    "Endécaïeule (mère de Marie Barbe Ziegler)",
    "Mère de Marie Barbe Ziegler · Dates inconnues (souche)",
    facts=["Marie Barbe Ziegler (× Léonard Stauffert) ; mère de Jean Daniel Stauffert (1750) — aucun parent porté sur les fiches lues (§103) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §143)."],
    cls="mention",
    pdoc=doc("stauffert","leonard"))
add("pere-inconnu-maria-salome-arnold", 11, "ettel", "Père inconnu",
    "Endécaïeul (père de Maria Salomé Arnold)",
    "Père de Maria Salomé Arnold · Identité inconnue (souche)",
    facts=["Maria Salomé Arnold (bapt. 01/03/1721 Strasbourg Saint-Pierre-le-Vieux, × Georg Heinrich Menninger 1738) ; mère de Marie Salomé Menninger (1749) — sa fiche propre, lue §143, n'affiche pas de parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Arnold ≠ Arnould des Malancourt/Combles (§103). Source : arbre jacquesmarly (vérifié fiche par fiche §143)."],
    cls="mention",
    pdoc=doc("arnold","maria+salome"))
add("mere-inconnue-maria-salome-arnold", 11, "ettel", "Mère inconnue",
    "Endécaïeule (mère de Maria Salomé Arnold)",
    "Mère de Maria Salomé Arnold · Dates inconnues (souche)",
    facts=["Maria Salomé Arnold (bapt. 01/03/1721 Strasbourg Saint-Pierre-le-Vieux, × Georg Heinrich Menninger 1738) ; mère de Marie Salomé Menninger (1749) — sa fiche propre, lue §143, n'affiche pas de parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Arnold ≠ Arnould des Malancourt/Combles (§103). Source : arbre jacquesmarly (vérifié fiche par fiche §143)."],
    cls="mention",
    pdoc=doc("arnold","maria+salome"))
add("pere-inconnu-johann-georg-menninger", 12, "ettel", "Père inconnu",
    "Décaïeul (père de Johann Georg Menninger)",
    "Père de Johann Georg Menninger · Identité inconnue (souche)",
    facts=["Johann Georg Menninger (bapt. 05/09/1656 – †30/09/1715 Strasbourg Saint-Pierre-le-Vieux, pêcheur ; × Anna Margaretha Gerber) ; père de Georg Heinrich Menninger (1710) — sa fiche propre, lue §143, n'affiche pas de parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §143)."],
    cls="mention",
    pdoc=doc("menninger","johann+georg"))
add("mere-inconnue-johann-georg-menninger", 12, "ettel", "Mère inconnue",
    "Décaïeule (mère de Johann Georg Menninger)",
    "Mère de Johann Georg Menninger · Dates inconnues (souche)",
    facts=["Johann Georg Menninger (bapt. 05/09/1656 – †30/09/1715 Strasbourg Saint-Pierre-le-Vieux, pêcheur ; × Anna Margaretha Gerber) ; père de Georg Heinrich Menninger (1710) — sa fiche propre, lue §143, n'affiche pas de parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §143)."],
    cls="mention",
    pdoc=doc("menninger","johann+georg"))
add("pere-inconnu-anna-margaretha-gerber", 12, "ettel", "Père inconnu",
    "Décaïeul (père de Anna Margaretha Gerber)",
    "Père de Anna Margaretha Gerber · Identité inconnue (souche)",
    facts=["Anna Margaretha Gerber (v.1681 – 08/09/1749 Strasbourg ; × Johann Georg Menninger) ; mère de Georg Heinrich Menninger (1710) — aucun parent porté sur les fiches lues (§103) : souches des deux côtés, cartes « mention » insérées. Gerber de Strasbourg, souche distincte des Gerber du Val de Villé (arbre Ahl). Source : arbre jacquesmarly (vérifié fiche par fiche §143)."],
    cls="mention",
    pdoc=doc("menninger","johann+georg"))
add("mere-inconnue-anna-margaretha-gerber", 12, "ettel", "Mère inconnue",
    "Décaïeule (mère de Anna Margaretha Gerber)",
    "Mère de Anna Margaretha Gerber · Dates inconnues (souche)",
    facts=["Anna Margaretha Gerber (v.1681 – 08/09/1749 Strasbourg ; × Johann Georg Menninger) ; mère de Georg Heinrich Menninger (1710) — aucun parent porté sur les fiches lues (§103) : souches des deux côtés, cartes « mention » insérées. Gerber de Strasbourg, souche distincte des Gerber du Val de Villé (arbre Ahl). Source : arbre jacquesmarly (vérifié fiche par fiche §143)."],
    cls="mention",
    pdoc=doc("menninger","johann+georg"))

# ---------- §144 : seniors génération 8 (§142) génération 9 — 8 couples nommés ----------
add("jean-baptiste-dupontrone-1700", 9, "malet", "Jean Baptiste Dupontroné",
    "Heptaïeul (père de Jean Baptiste Dupontroné)",
    "02/12/1700 Belloy-sur-Somme – 06/01/1772 Belloy-sur-Somme ; masson",
    facts=["Fiche propre oc=1 lue §144 (défaut = le fils homonyme v.1772, frère de Nicolas, non inséré) : section Parents. Jean Baptiste Dupontroné masson (09/03/1740 Belloy – 18/04/1783 Belloy) × Marie Agnès Holleville <1771 ; son père est « présent » à son décès de 1772. Source : arbre jacquesmarly (vérifié fiche par fiche §144)."],
    pdoc=doc("dupontrone","jean+baptiste",1))
add("antoinette-quint", 9, "malet", "Antoinette Quint",
    "Heptaïeule (mère de Jean Baptiste Dupontroné)",
    "v.1712 – 06/03/1760 Belloy-sur-Somme",
    facts=["Fiche propre oc=1 lue §144 (défaut = le fils homonyme v.1772, frère de Nicolas, non inséré) : section Parents. Jean Baptiste Dupontroné masson (09/03/1740 Belloy – 18/04/1783 Belloy) × Marie Agnès Holleville <1771 ; son père est « présent » à son décès de 1772. Source : arbre jacquesmarly (vérifié fiche par fiche §144)."],
    pdoc=doc("dupontrone","jean+baptiste",1))
add("germain-holleville", 9, "malet", "Germain Holleville",
    "Heptaïeul (père de Marie Agnès Holleville)",
    "<1715",
    facts=["Fiche propre lue §144 : section Parents. Marie Agnès Holleville (18/06/1740 Belloy – 20/01/1804 Belloy) × Jean Baptiste Dupontroné <1771 ; Nicolas « informant, son fils » en 1804. Source : arbre jacquesmarly (vérifié fiche par fiche §144)."],
    pdoc=doc("holleville","marie+agnes"))
add("marie-jeanne-therese-foure", 9, "malet", "Marie Jeanne Thérèse Fouré",
    "Heptaïeule (mère de Marie Agnès Holleville)",
    "<1720",
    facts=["Fiche propre lue §144 : section Parents. Marie Agnès Holleville (18/06/1740 Belloy – 20/01/1804 Belloy) × Jean Baptiste Dupontroné <1771 ; Nicolas « informant, son fils » en 1804. Source : arbre jacquesmarly (vérifié fiche par fiche §144)."],
    pdoc=doc("holleville","marie+agnes"))
add("honore-dubois", 9, "malet", "Honoré Dubois",
    "Heptaïeul (père de Jean Baptiste Dubois)",
    "v.1723",
    facts=["Fiche propre lue §144 : section Parents. Jean Baptiste Dubois masson (04/01/1761 Belloy – 13/10/1835 Belloy) × Geneviève Boistel <1789 ; Nicolas Dupontroné « son gendre » informant en 1835. Source : arbre jacquesmarly (vérifié fiche par fiche §144)."],
    pdoc=doc("dubois","jean+baptiste"))
add("veronique-trencart", 9, "malet", "Véronique Trencart",
    "Heptaïeule (mère de Jean Baptiste Dubois)",
    "<1740",
    facts=["Fiche propre lue §144 : section Parents. Jean Baptiste Dubois masson (04/01/1761 Belloy – 13/10/1835 Belloy) × Geneviève Boistel <1789 ; Nicolas Dupontroné « son gendre » informant en 1835. Source : arbre jacquesmarly (vérifié fiche par fiche §144)."],
    pdoc=doc("dubois","jean+baptiste"))
add("jacques-boitel", 9, "malet", "Jacques Boitel",
    "Heptaïeul (père de Geneviève Boistel)",
    "v.1733",
    facts=["Fiche propre lue §144 : section Parents — le père est porté BOITEL, la fille BOISTEL (graphies conservées). Geneviève Boistel (14/04/1761 Belloy – 25/01/1841 Belloy) × Jean Baptiste Dubois <1789. Source : arbre jacquesmarly (vérifié fiche par fiche §144)."],
    pdoc=doc("boistel","genevieve"))
add("marie-boisbergue", 9, "malet", "Marie Boisbergue",
    "Heptaïeule (mère de Geneviève Boistel)",
    "v.1735",
    facts=["Fiche propre lue §144 : section Parents — le père est porté BOITEL, la fille BOISTEL (graphies conservées). Geneviève Boistel (14/04/1761 Belloy – 25/01/1841 Belloy) × Jean Baptiste Dubois <1789. Source : arbre jacquesmarly (vérifié fiche par fiche §144)."],
    pdoc=doc("boistel","genevieve"))
add("jean-baptiste-patte-1714", 9, "malet", "Jean Baptiste Patte",
    "Heptaïeul (père de Victor Patrice Patte)",
    "v.1714 Talmas – 24/06/1800 Courcelles-sous-Moyencourt",
    facts=["Fiche propre lue §144 : section Parents (registres AD80 film 1740920). Victor Patrice Patte (21/01/1751 Courcelles – 04/03/1805 Courcelles) × Marie Françoise Pétronille Petit 15/02/1779 ; son père Jean Baptiste est « présent » au décès d'un fils en 1800. Source : arbre jacquesmarly (vérifié fiche par fiche §144)."],
    pdoc=doc("patte","victor+patrice"))
add("genevieve-robaut", 9, "malet", "Geneviève Robaut",
    "Heptaïeule (mère de Victor Patrice Patte)",
    "10/09/1713 Courcelles-sous-Moyencourt – <1779",
    facts=["Fiche propre lue §144 : section Parents (registres AD80 film 1740920). Victor Patrice Patte (21/01/1751 Courcelles – 04/03/1805 Courcelles) × Marie Françoise Pétronille Petit 15/02/1779 ; son père Jean Baptiste est « présent » au décès d'un fils en 1800. Source : arbre jacquesmarly (vérifié fiche par fiche §144)."],
    pdoc=doc("patte","victor+patrice"))
add("firmin-petit", 9, "malet", "Firmin Petit",
    "Heptaïeul (père de Marie Françoise Pétronille Petit)",
    "17/01/1711 Courcelles-sous-Moyencourt",
    facts=["Fiche propre lue §144 : section Parents (AD80 film 1740920). Marie Françoise Pétronille Petit (22/05/1758 Courcelles) × Victor Patrice Patte 15/02/1779. Bachimont de Courcelles aussi côté Crimont (§144) : familles distinctes documentées, aucune fusion posée. Source : arbre jacquesmarly (vérifié fiche par fiche §144)."],
    pdoc=doc("petit","marie+francoise+petronille"))
add("marie-jeanne-bachimont", 9, "malet", "Marie Jeanne Bachimont",
    "Heptaïeule (mère de Marie Françoise Pétronille Petit)",
    "30/09/1718 Courcelles-sous-Moyencourt",
    facts=["Fiche propre lue §144 : section Parents (AD80 film 1740920). Marie Françoise Pétronille Petit (22/05/1758 Courcelles) × Victor Patrice Patte 15/02/1779. Bachimont de Courcelles aussi côté Crimont (§144) : familles distinctes documentées, aucune fusion posée. Source : arbre jacquesmarly (vérifié fiche par fiche §144)."],
    pdoc=doc("petit","marie+francoise+petronille"))
add("maurice-crimont-1738", 9, "malet", "Maurice Crimont",
    "Heptaïeul (père de Antoine Michel Crimont)",
    "27/03/1738 Courcelles-sous-Moyencourt",
    facts=["Fiche propre lue §144 : section Parents (AD80 film 1740920) — Maurice Crimont, grand-père témoin au mariage de 1819 (§142), inséré ici à sa génération. Antoine Michel Crimont ménager (29/09/1762 Courcelles) × Geneviève Bachimont 16/02/1790, avec dispense de consanguinité au 3e degré (lettre épiscopale 15/02/1790). Source : arbre jacquesmarly (vérifié fiche par fiche §144)."],
    pdoc=doc("crimont","antoine+michel"))
add("marie-louise-dubois-crimont", 9, "malet", "Marie Louise Dubois",
    "Heptaïeule (mère de Antoine Michel Crimont)",
    "27/05/1731 – 10/10/1791 Courcelles-sous-Moyencourt",
    facts=["Fiche propre lue §144 : section Parents (AD80 film 1740920) — Maurice Crimont, grand-père témoin au mariage de 1819 (§142), inséré ici à sa génération. Antoine Michel Crimont ménager (29/09/1762 Courcelles) × Geneviève Bachimont 16/02/1790, avec dispense de consanguinité au 3e degré (lettre épiscopale 15/02/1790). Source : arbre jacquesmarly (vérifié fiche par fiche §144)."],
    pdoc=doc("crimont","antoine+michel"))
add("bruno-bachimont", 9, "malet", "Bruno Bachimont",
    "Heptaïeul (père de Geneviève Bachimont)",
    "14/11/1716 Courcelles-sous-Moyencourt",
    facts=["Fiche propre lue §144 : section Parents (AD80 film 1740920). Geneviève Bachimont (<1760) × Antoine Michel Crimont 16/02/1790 (dispense de consanguinité au 3e degré) ; marraine dès 1769 à Courcelles. Source : arbre jacquesmarly (vérifié fiche par fiche §144)."],
    pdoc=doc("bachimont","genevieve"))
add("marianne-gosset", 9, "malet", "Marianne Gosset",
    "Heptaïeule (mère de Geneviève Bachimont)",
    "30/03/1718 – 03/07/1788 Courcelles-sous-Moyencourt",
    facts=["Fiche propre lue §144 : section Parents (AD80 film 1740920). Geneviève Bachimont (<1760) × Antoine Michel Crimont 16/02/1790 (dispense de consanguinité au 3e degré) ; marraine dès 1769 à Courcelles. Source : arbre jacquesmarly (vérifié fiche par fiche §144)."],
    pdoc=doc("bachimont","genevieve"))

# ---------- §145 : génération 9 (§144) génération 10 — 12 couples nommés, 3 souches ----------
add("jacque-dupontrone", 10, "malet", "Jacque Dupontroné",
    "Octaïeul (père de Jean Baptiste Dupontroné)",
    "<1670 – <1739 Belloy-sur-Somme",
    facts=["Fiche propre oc=4 lue §145 (oc=0 fils v.1772, oc=1 masson 1740, oc=2 et oc=3 deux fiches « ca 1720 » sans parents) : section Parents. Jean Baptiste Dupontroné (02/12/1700 Belloy – 06/01/1772 Belloy) × Antoinette Quint ; graphie « Jacque » conservée. Source : arbre jacquesmarly (vérifié fiche par fiche §145)."],
    pdoc=doc("dupontrone","jean+baptiste",4))
add("jeanne-quin", 10, "malet", "Jeanne Quin",
    "Octaïeule (mère de Jean Baptiste Dupontroné)",
    "?1671 – 27/11/1739 Belloy-sur-Somme",
    facts=["Fiche propre oc=4 lue §145 (oc=0 fils v.1772, oc=1 masson 1740, oc=2 et oc=3 deux fiches « ca 1720 » sans parents) : section Parents. Jean Baptiste Dupontroné (02/12/1700 Belloy – 06/01/1772 Belloy) × Antoinette Quint ; graphie « Jacque » conservée. Source : arbre jacquesmarly (vérifié fiche par fiche §145)."],
    pdoc=doc("dupontrone","jean+baptiste",4))
add("francois-dubois-belloy", 10, "malet", "François Dubois",
    "Octaïeul (père de Honoré Dubois)",
    "<1700 Belloy-sur-Somme",
    facts=["Fiche propre lue §145 : section Parents ; François Dubois « du marié, son père » témoin au mariage d'Honoré avec Véronique Trencart le 05/08/1758 Belloy. CONFLIT non tranché : une Marguerite Dupontroné née le 30/10/1701 est aussi portée épouse d'Adrien Boisbergue (§145, mère de Marie Boisbergue) — les deux maris sont témoins vivants en 1758 ; cartes distinctes, fusion non posée. Source : arbre jacquesmarly (vérifié fiche par fiche §145)."],
    pdoc=doc("dubois","honore"))
add("marguerite-dupontrone-dubois", 10, "malet", "Marguerite Dupontroné",
    "Octaïeule (mère de Honoré Dubois)",
    "30/10/1701 Belloy-sur-Somme",
    facts=["Fiche propre lue §145 : section Parents ; François Dubois « du marié, son père » témoin au mariage d'Honoré avec Véronique Trencart le 05/08/1758 Belloy. CONFLIT non tranché : une Marguerite Dupontroné née le 30/10/1701 est aussi portée épouse d'Adrien Boisbergue (§145, mère de Marie Boisbergue) — les deux maris sont témoins vivants en 1758 ; cartes distinctes, fusion non posée. Source : arbre jacquesmarly (vérifié fiche par fiche §145)."],
    pdoc=doc("dubois","honore"))
add("claude-trencart-1699", 10, "malet", "Claude Trencart",
    "Octaïeul (père de Véronique Trencart)",
    "06/04/1699 Belloy-sur-Somme – <1758",
    facts=["Fiche propre lue §145 : section Parents. Véronique Trencart (<1740) × Honoré Dubois 05/08/1758 Belloy ; Jean Carat, « oncle maternel » de la mariée, témoin. Source : arbre jacquesmarly (vérifié fiche par fiche §145)."],
    pdoc=doc("trencart","veronique"))
add("marie-carat", 10, "malet", "Marie Carat",
    "Octaïeule (mère de Véronique Trencart)",
    "<1700",
    facts=["Fiche propre lue §145 : section Parents. Véronique Trencart (<1740) × Honoré Dubois 05/08/1758 Belloy ; Jean Carat, « oncle maternel » de la mariée, témoin. Source : arbre jacquesmarly (vérifié fiche par fiche §145)."],
    pdoc=doc("trencart","veronique"))
add("nicolas-jean-boitel", 10, "malet", "Nicolas, Jean Boitel",
    "Octaïeul (père de Jacques Boitel)",
    "11/08/1738 Belloy-sur-Somme (date unique portée)",
    facts=["Fiche propre lue §145 : section Parents, reprise telle quelle avec ANOMALIE signalée : le père « Nicolas, Jean Boitel » ne porte que la date unique du 11/08/1738 (bandeau : †1738) — si s'agit d'une naissance, la filiation est impossible pour Jacques (v.1733) ; acte à vérifier. Jacques Boitel × Marie Boisbergue 07/01/1758 Belloy. Source : arbre jacquesmarly (vérifié fiche par fiche §145)."],
    pdoc=doc("boitel","jacques"))
add("marguerite-du-corroy", 10, "malet", "Marguerite Du Corroy",
    "Octaïeule (mère de Jacques Boitel)",
    "27/06/1692 Belloy-sur-Somme",
    facts=["Fiche propre lue §145 : section Parents, reprise telle quelle avec ANOMALIE signalée : le père « Nicolas, Jean Boitel » ne porte que la date unique du 11/08/1738 (bandeau : †1738) — si s'agit d'une naissance, la filiation est impossible pour Jacques (v.1733) ; acte à vérifier. Jacques Boitel × Marie Boisbergue 07/01/1758 Belloy. Source : arbre jacquesmarly (vérifié fiche par fiche §145)."],
    pdoc=doc("boitel","jacques"))
add("adrien-boisbergue", 10, "malet", "Adrien Boisbergue",
    "Octaïeul (père de Marie Boisbergue)",
    "18/12/1700 Belloy-sur-Somme",
    facts=["Fiche propre lue §145 : section Parents ; Adrien Boisbergue « de la mariée, son père » témoin au mariage avec Jacques Boitel le 07/01/1758 Belloy. CONFLIT non tranché : même Marguerite Dupontroné (30/10/1701) portée épouse de François Dubois (§145) — cartes distinctes, fusion non posée. Source : arbre jacquesmarly (vérifié fiche par fiche §145)."],
    pdoc=doc("boisbergue","marie"))
add("marguerite-dupontrone-boisbergue", 10, "malet", "Marguerite Dupontroné",
    "Octaïeule (mère de Marie Boisbergue)",
    "30/10/1701 Belloy-sur-Somme",
    facts=["Fiche propre lue §145 : section Parents ; Adrien Boisbergue « de la mariée, son père » témoin au mariage avec Jacques Boitel le 07/01/1758 Belloy. CONFLIT non tranché : même Marguerite Dupontroné (30/10/1701) portée épouse de François Dubois (§145) — cartes distinctes, fusion non posée. Source : arbre jacquesmarly (vérifié fiche par fiche §145)."],
    pdoc=doc("boisbergue","marie"))
add("jean-philippe-patte", 10, "malet", "Jean Philippe Patte",
    "Octaïeul (père de Jean Baptiste Patte)",
    "v.1680 Talmas",
    facts=["Fiche propre oc=1 lue §145 : section Parents ; Jean Philippe Patte « du marié, son père » témoin au mariage de Jean Baptiste Patte cabaretier (v.1714 Talmas – 24/06/1800 Courcelles) avec Geneviève Robaut le 20/02/1740 Courcelles. Source : arbre jacquesmarly (vérifié fiche par fiche §145)."],
    pdoc=doc("patte","jean+baptiste",1))
add("marie-andrieux", 10, "malet", "Marie Andrieux",
    "Octaïeule (mère de Jean Baptiste Patte)",
    "v.1686",
    facts=["Fiche propre oc=1 lue §145 : section Parents ; Jean Philippe Patte « du marié, son père » témoin au mariage de Jean Baptiste Patte cabaretier (v.1714 Talmas – 24/06/1800 Courcelles) avec Geneviève Robaut le 20/02/1740 Courcelles. Source : arbre jacquesmarly (vérifié fiche par fiche §145)."],
    pdoc=doc("patte","jean+baptiste",1))
add("alexandre-robaut", 10, "malet", "Alexandre Robaut",
    "Octaïeul (père de Geneviève Robaut)",
    "22/03/1673 – 25/01/1738 Courcelles-sous-Moyencourt",
    facts=["Fiche propre lue §145 : section Parents (AD80 film 1740920). Geneviève Robaut (10/09/1713 Courcelles – <1779) × Jean Baptiste Patte 20/02/1740. Source : arbre jacquesmarly (vérifié fiche par fiche §145)."],
    pdoc=doc("robaut","genevieve"))
add("marie-vesier", 10, "malet", "Marie Vesier",
    "Octaïeule (mère de Geneviève Robaut)",
    "14/11/1674 Courcelles-sous-Moyencourt",
    facts=["Fiche propre lue §145 : section Parents (AD80 film 1740920). Geneviève Robaut (10/09/1713 Courcelles – <1779) × Jean Baptiste Patte 20/02/1740. Source : arbre jacquesmarly (vérifié fiche par fiche §145)."],
    pdoc=doc("robaut","genevieve"))
add("charles-petit-1674", 10, "malet", "Charles Petit",
    "Octaïeul (père de Firmin Petit)",
    "v.1674 Courcelles-sous-Moyencourt – 19/01/1768 Courcelles",
    facts=["Fiche propre lue §145 : section Parents (AD80 film 1740920) ; Charles Petit « présent » au décès de 1768 (« son fils » = Firmin). Firmin Petit (17/01/1711 Courcelles) × Marie Jeanne Bachimont 24/11/1744 (dispense de consanguinité 4e degré). Source : arbre jacquesmarly (vérifié fiche par fiche §145)."],
    pdoc=doc("petit","firmin"))
add("catherine-gosset-1677", 10, "malet", "Catherine Gosset",
    "Octaïeule (mère de Firmin Petit)",
    "v.1677 – 19/02/1714 Courcelles-sous-Moyencourt",
    facts=["Fiche propre lue §145 : section Parents (AD80 film 1740920) ; Charles Petit « présent » au décès de 1768 (« son fils » = Firmin). Firmin Petit (17/01/1711 Courcelles) × Marie Jeanne Bachimont 24/11/1744 (dispense de consanguinité 4e degré). Source : arbre jacquesmarly (vérifié fiche par fiche §145)."],
    pdoc=doc("petit","firmin"))
add("pierre-crimont-1696", 10, "malet", "Pierre Crimont",
    "Octaïeul (père de Maurice Crimont)",
    "v.1696 Courcelles-sous-Moyencourt",
    facts=["Fiche propre lue §145 : section Parents (AD80 film 1740920). Maurice Crimont ménager/marchand de laine (bapt. 27/02/1738 — naissance portée au 27/03/1738, inversion relevée par la source) × Marie Louise Dubois 05/11/1760 (dispense 3e degré) ; grand-père témoin au mariage de 1819. Source : arbre jacquesmarly (vérifié fiche par fiche §145)."],
    pdoc=doc("crimont","maurice"))
add("charlotte-bachimont", 10, "malet", "Charlotte Bachimont",
    "Octaïeule (mère de Maurice Crimont)",
    "v.1696 Courcelles-sous-Moyencourt",
    facts=["Fiche propre lue §145 : section Parents (AD80 film 1740920). Maurice Crimont ménager/marchand de laine (bapt. 27/02/1738 — naissance portée au 27/03/1738, inversion relevée par la source) × Marie Louise Dubois 05/11/1760 (dispense 3e degré) ; grand-père témoin au mariage de 1819. Source : arbre jacquesmarly (vérifié fiche par fiche §145)."],
    pdoc=doc("crimont","maurice"))
add("francois-dubois-1695-courcelles", 10, "malet", "François Dubois",
    "Octaïeul (père de Marie Louise Dubois)",
    "v.1695 – 04/03/1733 Courcelles-sous-Moyencourt",
    facts=["Fiche propre lue §145 : section Parents (AD80) — François Dubois de Courcelles (†1733), distinct du François Dubois de Belloy (<1700) père d'Honoré (§145) : aucune fusion posée. Marie Louise Dubois (27/05/1731 Courcelles – 10/10/1791), veuve de Louis Demarcy (†1757), × Maurice Crimont 05/11/1760. Graphie Rohaut ≠ Robaut (§145, Geneviève Robaut). Source : arbre jacquesmarly (vérifié fiche par fiche §145)."],
    pdoc=doc("dubois","marie+louise"))
add("marie-jeanne-rohaut", 10, "malet", "Marie Jeanne Rohaut",
    "Octaïeule (mère de Marie Louise Dubois)",
    "01/05/1703 Courcelles-sous-Moyencourt",
    facts=["Fiche propre lue §145 : section Parents (AD80) — François Dubois de Courcelles (†1733), distinct du François Dubois de Belloy (<1700) père d'Honoré (§145) : aucune fusion posée. Marie Louise Dubois (27/05/1731 Courcelles – 10/10/1791), veuve de Louis Demarcy (†1757), × Maurice Crimont 05/11/1760. Graphie Rohaut ≠ Robaut (§145, Geneviève Robaut). Source : arbre jacquesmarly (vérifié fiche par fiche §145)."],
    pdoc=doc("dubois","marie+louise"))
add("joseph-bachimont-1688", 10, "malet", "Joseph Bachimont",
    "Octaïeul (père de Bruno Bachimont)",
    "v.1688 – 10/01/1728 Courcelles-sous-Moyencourt",
    facts=["Fiche propre lue §145 : section Parents (AD80 film 1740920). Bruno Bachimont (14/11/1716 Courcelles) × Marianne Gosset 20/02/1748 (dispense 3e degré). MÊME COUPLE parents de Marie Jeanne Bachimont (sa sœur, épouse Firmin Petit) : 1 groupe = 1 enfant — PAR posé pour Bruno, lien de Marie Jeanne non posé, documenté au journal §145. Source : arbre jacquesmarly (vérifié fiche par fiche §145)."],
    pdoc=doc("bachimont","bruno"))
add("marie-morel", 10, "malet", "Marie Morel",
    "Octaïeule (mère de Bruno Bachimont)",
    "v.1688 Courcelles-sous-Moyencourt",
    facts=["Fiche propre lue §145 : section Parents (AD80 film 1740920). Bruno Bachimont (14/11/1716 Courcelles) × Marianne Gosset 20/02/1748 (dispense 3e degré). MÊME COUPLE parents de Marie Jeanne Bachimont (sa sœur, épouse Firmin Petit) : 1 groupe = 1 enfant — PAR posé pour Bruno, lien de Marie Jeanne non posé, documenté au journal §145. Source : arbre jacquesmarly (vérifié fiche par fiche §145)."],
    pdoc=doc("bachimont","bruno"))
add("francois-gosset-1679", 10, "malet", "François Gosset",
    "Octaïeul (père de Marianne Gosset)",
    "v.1679 – 03/10/1760 Courcelles-sous-Moyencourt",
    facts=["Fiche propre lue §145 : section Parents (AD80 film 1740920). Marianne Gosset (30/03/1718 Courcelles – 03/07/1788) × Bruno Bachimont 20/02/1748 (dispense 3e degré) ; sa mère est une Bachimont de Courcelles — famille distincte documentée, aucune fusion posée. Source : arbre jacquesmarly (vérifié fiche par fiche §145)."],
    pdoc=doc("gosset","marianne"))
add("louise-catherine-bachimont", 10, "malet", "Louise Catherine Bachimont",
    "Octaïeule (mère de Marianne Gosset)",
    "v.1686 – <1748 Courcelles-sous-Moyencourt",
    facts=["Fiche propre lue §145 : section Parents (AD80 film 1740920). Marianne Gosset (30/03/1718 Courcelles – 03/07/1788) × Bruno Bachimont 20/02/1748 (dispense 3e degré) ; sa mère est une Bachimont de Courcelles — famille distincte documentée, aucune fusion posée. Source : arbre jacquesmarly (vérifié fiche par fiche §145)."],
    pdoc=doc("gosset","marianne"))
add("pere-inconnu-antoinette-quint", 10, "malet", "Père inconnu",
    "Octaïeul (père de Antoinette Quint)",
    "Père de Antoinette Quint · Identité inconnue (souche)",
    facts=[" Antoinette Quint (v.1712 – 06/03/1760 Belloy, « 48 ans » au décès) ; épouse de Jean Baptiste Dupontroné (1700) — sa fiche propre, lue §145, n'affiche aucune section Parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §145)."],
    cls="mention",
    pdoc=doc("quint","antoinette"))
add("mere-inconnue-antoinette-quint", 10, "malet", "Mère inconnue",
    "Octaïeule (mère de Antoinette Quint)",
    "Mère de Antoinette Quint · Dates inconnues (souche)",
    facts=[" Antoinette Quint (v.1712 – 06/03/1760 Belloy, « 48 ans » au décès) ; épouse de Jean Baptiste Dupontroné (1700) — sa fiche propre, lue §145, n'affiche aucune section Parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §145)."],
    cls="mention",
    pdoc=doc("quint","antoinette"))
add("pere-inconnu-germain-holleville", 10, "malet", "Père inconnu",
    "Octaïeul (père de Germain Holleville)",
    "Père de Germain Holleville · Identité inconnue (souche)",
    facts=[" Germain Holleville (<1715) × Marie Jeanne Thérèse Fouré ; père de Marie Agnès Holleville (1740) et de 5 autres enfants portés — sa fiche propre, lue §145, n'affiche aucune section Parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §145)."],
    cls="mention",
    pdoc=doc("holleville","germain"))
add("mere-inconnue-germain-holleville", 10, "malet", "Mère inconnue",
    "Octaïeule (mère de Germain Holleville)",
    "Mère de Germain Holleville · Dates inconnues (souche)",
    facts=[" Germain Holleville (<1715) × Marie Jeanne Thérèse Fouré ; père de Marie Agnès Holleville (1740) et de 5 autres enfants portés — sa fiche propre, lue §145, n'affiche aucune section Parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §145)."],
    cls="mention",
    pdoc=doc("holleville","germain"))
add("pere-inconnu-marie-jeanne-therese-foure", 10, "malet", "Père inconnu",
    "Octaïeul (père de Marie Jeanne Thérèse Fouré)",
    "Père de Marie Jeanne Thérèse Fouré · Identité inconnue (souche)",
    facts=[" Marie Jeanne Thérèse Fouré (<1720) × Germain Holleville ; mère de Marie Agnès Holleville (1740) — sa fiche propre, lue §145, n'affiche aucune section Parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §145)."],
    cls="mention",
    pdoc=doc("foure","marie+jeanne+therese"))
add("mere-inconnue-marie-jeanne-therese-foure", 10, "malet", "Mère inconnue",
    "Octaïeule (mère de Marie Jeanne Thérèse Fouré)",
    "Mère de Marie Jeanne Thérèse Fouré · Dates inconnues (souche)",
    facts=[" Marie Jeanne Thérèse Fouré (<1720) × Germain Holleville ; mère de Marie Agnès Holleville (1740) — sa fiche propre, lue §145, n'affiche aucune section Parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §145)."],
    cls="mention",
    pdoc=doc("foure","marie+jeanne+therese"))

# ---------- §146 : génération 10 (1re moitié §145) génération 11 — 5 couples nommés, 1 mixte Carat, 3 souches ----------
add("baltazar-dupontrone", 11, "malet", "Baltazar Dupontroné",
    "Endécaïeul (père de Jacque Dupontroné)",
    "<1645",
    facts=["Fiche propre lue §146 : section Parents. Jacque Dupontroné baltazar, manouvrier (<1670 – <1739 Belloy) × Jeanne Quin ; la source le montre témoin en 1744 et 1771 après son décès porté <1739 (homonymie fils Jacque °1704 probable, non tranchée). Source : arbre jacquesmarly (vérifié fiche par fiche §146)."],
    pdoc=doc("dupontrone","jacque"))
add("francoise-belettre", 11, "malet", "Françoise Belettre",
    "Endécaïeule (mère de Jacque Dupontroné)",
    "<1645",
    facts=["Fiche propre lue §146 : section Parents. Jacque Dupontroné baltazar, manouvrier (<1670 – <1739 Belloy) × Jeanne Quin ; la source le montre témoin en 1744 et 1771 après son décès porté <1739 (homonymie fils Jacque °1704 probable, non tranchée). Source : arbre jacquesmarly (vérifié fiche par fiche §146)."],
    pdoc=doc("dupontrone","jacque"))
add("adrien-dupontrone-avant1675", 11, "malet", "Adrien Dupontroné",
    "Endécaïeul (père de Marguerite Dupontroné)",
    "<1675 Belloy-sur-Somme",
    facts=["Fiche propre lue §146 : section Parents. CONFIRMATION du conflit §145 : la fiche unique de Marguerite Dupontroné (30/10/1701 Belloy) porte TROIS unions — François Dubois (Honoré v.1723), Adrien Boisbergue (Marie v.1735), Jacques de Vérité (Thérèse ?1737) — avec les deux maris témoins vivants en 1758 ; cartes distinctes conservées, fusion non posée, acte primaire Belloy à faire. Mêmes parents portés pour la carte « boisbergue » : 1 groupe = 1 enfant, PAR posé ici (Dubois), lien boisbergue non posé (§146). Source : arbre jacquesmarly (vérifié fiche par fiche §146)."],
    pdoc=doc("dupontrone","marguerite"))
add("marguerite-ambeza", 11, "malet", "Marguerite Ambeza",
    "Endécaïeule (mère de Marguerite Dupontroné)",
    "<1680",
    facts=["Fiche propre lue §146 : section Parents. CONFIRMATION du conflit §145 : la fiche unique de Marguerite Dupontroné (30/10/1701 Belloy) porte TROIS unions — François Dubois (Honoré v.1723), Adrien Boisbergue (Marie v.1735), Jacques de Vérité (Thérèse ?1737) — avec les deux maris témoins vivants en 1758 ; cartes distinctes conservées, fusion non posée, acte primaire Belloy à faire. Mêmes parents portés pour la carte « boisbergue » : 1 groupe = 1 enfant, PAR posé ici (Dubois), lien boisbergue non posé (§146). Source : arbre jacquesmarly (vérifié fiche par fiche §146)."],
    pdoc=doc("dupontrone","marguerite"))
add("charle-trencart", 11, "malet", "Charle Trencart",
    "Endécaïeul (père de Claude Trencart)",
    "<1665 – 17/04/1705 Belloy-sur-Somme",
    facts=["Fiche propre lue §146 : section Parents. Claude Trencart (06/04/1699 Belloy – <1758) × Marie Carat ; graphie « Charle » conservée. Catherine Mortier ≠ Marguerite Mortier (§146, mère de Marguerite Du Corroy) : homonymie documentée, aucune fusion posée. Source : arbre jacquesmarly (vérifié fiche par fiche §146)."],
    pdoc=doc("trencart","claude"))
add("catherine-mortier-trencart", 11, "malet", "Catherine Mortier",
    "Endécaïeule (mère de Claude Trencart)",
    "<1670",
    facts=["Fiche propre lue §146 : section Parents. Claude Trencart (06/04/1699 Belloy – <1758) × Marie Carat ; graphie « Charle » conservée. Catherine Mortier ≠ Marguerite Mortier (§146, mère de Marguerite Du Corroy) : homonymie documentée, aucune fusion posée. Source : arbre jacquesmarly (vérifié fiche par fiche §146)."],
    pdoc=doc("trencart","claude"))
add("pierre-du-corroy", 11, "malet", "Pierre Du Corroy",
    "Endécaïeul (père de Marguerite Du Corroy)",
    "<1665",
    facts=["Fiche propre lue §146 : section Parents. Marguerite Du Corroy (27/06/1692 Belloy) × « Nicolas, Jean » Boitel ; enfants Agnès v.1728, Jacques v.1733, Marie Thérèse 1739. Marguerite Mortier ≠ Catherine Mortier (§146) : homonymie documentée. Source : arbre jacquesmarly (vérifié fiche par fiche §146)."],
    pdoc=doc("du+corroy","marguerite"))
add("marguerite-mortier-du-corroy", 11, "malet", "Marguerite Mortier",
    "Endécaïeule (mère de Marguerite Du Corroy)",
    "<1670",
    facts=["Fiche propre lue §146 : section Parents. Marguerite Du Corroy (27/06/1692 Belloy) × « Nicolas, Jean » Boitel ; enfants Agnès v.1728, Jacques v.1733, Marie Thérèse 1739. Marguerite Mortier ≠ Catherine Mortier (§146) : homonymie documentée. Source : arbre jacquesmarly (vérifié fiche par fiche §146)."],
    pdoc=doc("du+corroy","marguerite"))
add("jacques-boisbergue-1660", 11, "malet", "Jacques Boisbergue",
    "Endécaïeul (père de Adrien Boisbergue)",
    "v.1660 Belloy-sur-Somme",
    facts=["Fiche propre lue §146 : section Parents. Adrien Boisbergue (18/12/1700 Belloy) × Marguerite Dupontroné ; « de la mariée, son père » témoin au mariage de Marie Boisbergue avec Jacques Boitel en 1758. Source : arbre jacquesmarly (vérifié fiche par fiche §146)."],
    pdoc=doc("boisbergue","adrien"))
add("marguerite-corbin", 11, "malet", "Marguerite Corbin",
    "Endécaïeule (mère de Adrien Boisbergue)",
    "<1660",
    facts=["Fiche propre lue §146 : section Parents. Adrien Boisbergue (18/12/1700 Belloy) × Marguerite Dupontroné ; « de la mariée, son père » témoin au mariage de Marie Boisbergue avec Jacques Boitel en 1758. Source : arbre jacquesmarly (vérifié fiche par fiche §146)."],
    pdoc=doc("boisbergue","adrien"))
add("xxxxx-carat", 11, "malet", "Xxxxxx Carat",
    "Endécaïeul (père de Marie Carat)",
    "<1675 · nom porté tel quel dans la fiche source",
    facts=["Fiche propre lue §146 : section Parents à placeholders (« Xxxxxx CARAT » × « ? ? ») — reprise telle quelle, cartes « mention ». Marie Carat (<1700) × Claude Trencart ; Jean Carat « oncle maternel » de Véronique Trencart au mariage de 1758 (fiche Honoré Dubois §145) — lien éventuel non prouvé, non inséré. Source : arbre jacquesmarly (vérifié fiche par fiche §146)."],
    cls="mention",
    pdoc=doc("carat","marie"))
add("mere-inconnue-marie-carat", 11, "malet", "Mère inconnue",
    "Endécaïeule (mère de Marie Carat)",
    "Mère de Marie Carat · « ? ? » dans la fiche source (souche)",
    facts=["Fiche propre lue §146 : section Parents à placeholders (« Xxxxxx CARAT » × « ? ? ») — reprise telle quelle, cartes « mention ». Marie Carat (<1700) × Claude Trencart ; Jean Carat « oncle maternel » de Véronique Trencart au mariage de 1758 (fiche Honoré Dubois §145) — lien éventuel non prouvé, non inséré. Source : arbre jacquesmarly (vérifié fiche par fiche §146)."],
    cls="mention",
    pdoc=doc("carat","marie"))
add("pere-inconnu-jeanne-quin", 11, "malet", "Père inconnu",
    "Endécaïeul (père de Jeanne Quin)",
    "Père de Jeanne Quin · Identité inconnue (souche)",
    facts=[" Jeanne Quin (?1671 – 27/11/1739 Belloy) × Jacque Dupontroné ; mère de Jean Baptiste Dupontroné (1700) — sa fiche propre, lue §146, n'affiche aucune section Parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §146)."],
    cls="mention",
    pdoc=doc("quin","jeanne"))
add("mere-inconnue-jeanne-quin", 11, "malet", "Mère inconnue",
    "Endécaïeule (mère de Jeanne Quin)",
    "Mère de Jeanne Quin · Dates inconnues (souche)",
    facts=[" Jeanne Quin (?1671 – 27/11/1739 Belloy) × Jacque Dupontroné ; mère de Jean Baptiste Dupontroné (1700) — sa fiche propre, lue §146, n'affiche aucune section Parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §146)."],
    cls="mention",
    pdoc=doc("quin","jeanne"))
add("pere-inconnu-francois-dubois-belloy", 11, "malet", "Père inconnu",
    "Endécaïeul (père de François Dubois)",
    "Père de François Dubois · Identité inconnue (souche)",
    facts=[" François Dubois (<1700, Belloy) × Marguerite Dupontroné ; père d'Honoré Dubois (v.1723) — sa fiche propre, lue §146, n'affiche aucune section Parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Distinct du François Dubois de Courcelles (v.1695-1733) du §145. Source : arbre jacquesmarly (vérifié fiche par fiche §146)."],
    cls="mention",
    pdoc=doc("dubois","francois"))
add("mere-inconnue-francois-dubois-belloy", 11, "malet", "Mère inconnue",
    "Endécaïeule (mère de François Dubois)",
    "Mère de François Dubois · Dates inconnues (souche)",
    facts=[" François Dubois (<1700, Belloy) × Marguerite Dupontroné ; père d'Honoré Dubois (v.1723) — sa fiche propre, lue §146, n'affiche aucune section Parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Distinct du François Dubois de Courcelles (v.1695-1733) du §145. Source : arbre jacquesmarly (vérifié fiche par fiche §146)."],
    cls="mention",
    pdoc=doc("dubois","francois"))
add("pere-inconnu-nicolas-jean-boitel", 11, "malet", "Père inconnu",
    "Endécaïeul (père de « Nicolas, Jean » Boitel)",
    "Père de « Nicolas, Jean » Boitel · Identité inconnue (souche)",
    facts=[" « Nicolas, Jean » Boitel (†08/11/1738 Belloy — la date unique portée « 11/08/1738 » des autres fiches est son DÉCÈS, ce qui lève l'anomalie §145) × Marguerite Du Corroy ; père de Jacques Boitel (v.1733) — sa fiche propre, lue §146, n'affiche aucune section Parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §146)."],
    cls="mention",
    pdoc=doc("boitel","nicolas+jean"))
add("mere-inconnue-nicolas-jean-boitel", 11, "malet", "Mère inconnue",
    "Endécaïeule (mère de « Nicolas, Jean » Boitel)",
    "Mère de « Nicolas, Jean » Boitel · Dates inconnues (souche)",
    facts=[" « Nicolas, Jean » Boitel (†08/11/1738 Belloy — la date unique portée « 11/08/1738 » des autres fiches est son DÉCÈS, ce qui lève l'anomalie §145) × Marguerite Du Corroy ; père de Jacques Boitel (v.1733) — sa fiche propre, lue §146, n'affiche aucune section Parents : souches des deux côtés, cartes « mention » insérées (aucune section Parents). Source : arbre jacquesmarly (vérifié fiche par fiche §146)."],
    cls="mention",
    pdoc=doc("boitel","nicolas+jean"))

# ---------- §147 : génération 10 (2e moitié §145) génération 11 — 13 couples nommés ----------
add("firmin-patte", 11, "malet", "Firmin Patte",
    "Endécaïeul (père de Jean Philippe Patte)",
    "<1713 (Talmas)",
    facts=["Fiche propre lue §147 : section Parents. Jean Philippe Patte (v.1680 Talmas) × Marie Andrieux 21/01/1713 Talmas ; « du marié, son père » témoin au mariage de Jean Baptiste Patte en 1740 (fiche §145). Source : arbre jacquesmarly (vérifié fiche par fiche §147)."],
    pdoc=doc("patte","jean+philippe"))
add("jeanne-rameaux", 11, "malet", "Jeanne Rameaux",
    "Endécaïeule (mère de Jean Philippe Patte)",
    "v.1650 – <1713",
    facts=["Fiche propre lue §147 : section Parents. Jean Philippe Patte (v.1680 Talmas) × Marie Andrieux 21/01/1713 Talmas ; « du marié, son père » témoin au mariage de Jean Baptiste Patte en 1740 (fiche §145). Source : arbre jacquesmarly (vérifié fiche par fiche §147)."],
    pdoc=doc("patte","jean+philippe"))
add("nicolas-andrieux", 11, "malet", "Nicolas Andrieux",
    "Endécaïeul (père de Marie Andrieux)",
    "v.1650",
    facts=["Fiche propre lue §147 : section Parents. Marie Andrieux (v.1686, « 27 ans » au mariage) × Jean Philippe Patte 21/01/1713 Talmas (AD80 film 1957789). Source : arbre jacquesmarly (vérifié fiche par fiche §147)."],
    pdoc=doc("andrieux","marie"))
add("marie-boucher", 11, "malet", "Marie Boucher",
    "Endécaïeule (mère de Marie Andrieux)",
    "v.1650 – <1740",
    facts=["Fiche propre lue §147 : section Parents. Marie Andrieux (v.1686, « 27 ans » au mariage) × Jean Philippe Patte 21/01/1713 Talmas (AD80 film 1957789). Source : arbre jacquesmarly (vérifié fiche par fiche §147)."],
    pdoc=doc("andrieux","marie"))
add("adrien-rohaut", 11, "malet", "Adrien Rohaut",
    "Endécaïeul (père de Alexandre Robaut)",
    "<1705 Courcelles-sous-Moyencourt",
    facts=["Fiche propre lue §147 : section Parents (AD80 film 1740920). Alexandre Robaut (bapt. 22/03/1673 Courcelles – 25/01/1738) × Marie Vesier 28/07/1705 ; père ROHAUT, fils ROBAUT (graphies conservées). Source : arbre jacquesmarly (vérifié fiche par fiche §147)."],
    pdoc=doc("robaut","alexandre"))
add("benoite-marie-corrier", 11, "malet", "Benoite Marie Corrier",
    "Endécaïeule (mère de Alexandre Robaut)",
    "?1630 – 04/05/1710 Courcelles-sous-Moyencourt",
    facts=["Fiche propre lue §147 : section Parents (AD80 film 1740920). Alexandre Robaut (bapt. 22/03/1673 Courcelles – 25/01/1738) × Marie Vesier 28/07/1705 ; père ROHAUT, fils ROBAUT (graphies conservées). Source : arbre jacquesmarly (vérifié fiche par fiche §147)."],
    pdoc=doc("robaut","alexandre"))
add("lucien-adrien-vesier", 11, "malet", "Lucien Adrien Vesier",
    "Endécaïeul (père de Marie Vesier)",
    "v.1650 – <1705",
    facts=["Fiche propre lue §147 : section Parents (AD80 film 1740920). Marie Vesier (bapt. 14/11/1674 Courcelles) × Alexandre Robaut 28/07/1705. Source : arbre jacquesmarly (vérifié fiche par fiche §147)."],
    pdoc=doc("vesier","marie"))
add("marguerite-roussel", 11, "malet", "Marguerite Roussel",
    "Endécaïeule (mère de Marie Vesier)",
    "v.1650 – <1705",
    facts=["Fiche propre lue §147 : section Parents (AD80 film 1740920). Marie Vesier (bapt. 14/11/1674 Courcelles) × Alexandre Robaut 28/07/1705. Source : arbre jacquesmarly (vérifié fiche par fiche §147)."],
    pdoc=doc("vesier","marie"))
add("anthoine-petit", 11, "malet", "Anthoine Petit",
    "Endécaïeul (père de Charles Petit)",
    "v.1630 – <1701 Courcelles-sous-Moyencourt",
    facts=["Fiche propre lue §147 : section Parents (AD80 film 1740920) ; graphies Anthoine/Anthoinette conservées. Charles Petit (bapt. 20/05/1672 — naissance portée « vers 1674 », inversion relevée par la source — †19/01/1768) × Catherine Gosset 10/12/1703 (dispense 4e degré). Source : arbre jacquesmarly (vérifié fiche par fiche §147)."],
    pdoc=doc("petit","charles"))
add("anthoinette-caron", 11, "malet", "Anthoinette Caron",
    "Endécaïeule (mère de Charles Petit)",
    "?1633 – 24/11/1709 Courcelles-sous-Moyencourt",
    facts=["Fiche propre lue §147 : section Parents (AD80 film 1740920) ; graphies Anthoine/Anthoinette conservées. Charles Petit (bapt. 20/05/1672 — naissance portée « vers 1674 », inversion relevée par la source — †19/01/1768) × Catherine Gosset 10/12/1703 (dispense 4e degré). Source : arbre jacquesmarly (vérifié fiche par fiche §147)."],
    pdoc=doc("petit","charles"))
add("geoffroy-gosset", 11, "malet", "Geoffroy Gosset",
    "Endécaïeul (père de Catherine Gosset)",
    "?1642 – 03/12/1714 Courcelles-sous-Moyencourt",
    facts=["Fiche propre lue §147 : section Parents (AD80 film 1740920) ; Geoffroy Gosset « de la mariée, son père » témoin au mariage avec Charles Petit le 10/12/1703. Catherine Gosset (bapt. 17/03/1677 – 19/02/1714). Source : arbre jacquesmarly (vérifié fiche par fiche §147)."],
    pdoc=doc("gosset","catherine"))
add("francoise-delboulle", 11, "malet", "Françoise Delboulle",
    "Endécaïeule (mère de Catherine Gosset)",
    "?1647 – 17/01/1707 Courcelles-sous-Moyencourt",
    facts=["Fiche propre lue §147 : section Parents (AD80 film 1740920) ; Geoffroy Gosset « de la mariée, son père » témoin au mariage avec Charles Petit le 10/12/1703. Catherine Gosset (bapt. 17/03/1677 – 19/02/1714). Source : arbre jacquesmarly (vérifié fiche par fiche §147)."],
    pdoc=doc("gosset","catherine"))
add("jean-crimont-1671", 11, "malet", "Jean Crimont",
    "Endécaïeul (père de Pierre Crimont)",
    "08/05/1671 – 31/12/1735 Courcelles-sous-Moyencourt",
    facts=["Fiche propre de Pierre Crimont quasi vide lue §147 (aucune section Parents affichée) : parents établis par la fiche de son épouse Charlotte Bachimont — Jean Crimont « du marié, son père » et Jeanne Petit « du marié, sa mère » témoins au mariage Crimont × Bachimont du 12/01/1735 Courcelles (dispense 4e degré), corroborés par le bandeau de la fiche Pierre. Source : arbre jacquesmarly (vérifié fiche par fiche §147)."],
    pdoc=doc("crimont","pierre"))
add("jeanne-petit-crimont", 11, "malet", "Jeanne Petit",
    "Endécaïeule (mère de Pierre Crimont)",
    "<1675",
    facts=["Fiche propre de Pierre Crimont quasi vide lue §147 (aucune section Parents affichée) : parents établis par la fiche de son épouse Charlotte Bachimont — Jean Crimont « du marié, son père » et Jeanne Petit « du marié, sa mère » témoins au mariage Crimont × Bachimont du 12/01/1735 Courcelles (dispense 4e degré), corroborés par le bandeau de la fiche Pierre. Source : arbre jacquesmarly (vérifié fiche par fiche §147)."],
    pdoc=doc("crimont","pierre"))
add("louis-bachimont", 11, "malet", "Louis Bachimont",
    "Endécaïeul (père de Charlotte Bachimont)",
    "sans dates portées",
    facts=["Fiche propre lue §147 : section Parents (AD80 film 1740920). Charlotte Bachimont (v.1696, bapt. 21/04/1696 Courcelles) × Pierre Crimont 12/01/1735 (dispense 4e degré) ; son père Louis est « de la mariée, son père » à son mariage de 1717 (§145). MÊME COUPLE parents de Louise Catherine Bachimont (sa sœur) : 1 groupe = 1 enfant — PAR posé pour Charlotte, lien de Louise Catherine non posé (§147). Source : arbre jacquesmarly (vérifié fiche par fiche §147)."],
    pdoc=doc("bachimont","charlotte"))
add("catherine-boulanger", 11, "malet", "Catherine Boulanger",
    "Endécaïeule (mère de Charlotte Bachimont)",
    "†17/05/1711 Courcelles-sous-Moyencourt (date unique portée)",
    facts=["Fiche propre lue §147 : section Parents (AD80 film 1740920). Charlotte Bachimont (v.1696, bapt. 21/04/1696 Courcelles) × Pierre Crimont 12/01/1735 (dispense 4e degré) ; son père Louis est « de la mariée, son père » à son mariage de 1717 (§145). MÊME COUPLE parents de Louise Catherine Bachimont (sa sœur) : 1 groupe = 1 enfant — PAR posé pour Charlotte, lien de Louise Catherine non posé (§147). Source : arbre jacquesmarly (vérifié fiche par fiche §147)."],
    pdoc=doc("bachimont","charlotte"))
add("francois-dubois-1669", 11, "malet", "François Dubois",
    "Endécaïeul (père de François Dubois)",
    "v.1669 Courcelles-sous-Moyencourt – 06/03/1733 Courcelles",
    facts=["Fiche propre oc=2 lue §147 (oc=0 Belloy <1700 §146, oc=1 = le père ca1669) : section Parents (AD80 film 1740920). François Dubois (v.1695 – 04/03/1733 Courcelles) × Marie Jeanne Rohaut 22/02/1724 (dispense de parenté 4e degré) ; père et fils décèdent à deux jours d'intervalle en mars 1733. Source : arbre jacquesmarly (vérifié fiche par fiche §147)."],
    pdoc=doc("dubois","francois",2))
add("helene-boulanger", 11, "malet", "Hélène Boulanger",
    "Endécaïeule (mère de François Dubois)",
    "v.1669 Courcelles-sous-Moyencourt",
    facts=["Fiche propre oc=2 lue §147 (oc=0 Belloy <1700 §146, oc=1 = le père ca1669) : section Parents (AD80 film 1740920). François Dubois (v.1695 – 04/03/1733 Courcelles) × Marie Jeanne Rohaut 22/02/1724 (dispense de parenté 4e degré) ; père et fils décèdent à deux jours d'intervalle en mars 1733. Source : arbre jacquesmarly (vérifié fiche par fiche §147)."],
    pdoc=doc("dubois","francois",2))
add("louis-robaut-1650", 11, "malet", "Louis Robaut",
    "Endécaïeul (père de Marie Jeanne Rohaut)",
    "v.1650",
    facts=["Fiche propre lue §147 : section Parents (AD80 film 1740920) — père ROBAUT, fille ROHAUT (graphies conservées ; ≠ Robaut du §147 Alexandre). Marie Jeanne Rohaut (01/05/1703 Courcelles) × François Dubois 22/02/1724. Source : arbre jacquesmarly (vérifié fiche par fiche §147)."],
    pdoc=doc("rohaut","marie+jeanne"))
add("louise-damade", 11, "malet", "Louise d'Amade",
    "Endécaïeule (mère de Marie Jeanne Rohaut)",
    "23/12/1667 Courcelles-sous-Moyencourt",
    facts=["Fiche propre lue §147 : section Parents (AD80 film 1740920) — père ROBAUT, fille ROHAUT (graphies conservées ; ≠ Robaut du §147 Alexandre). Marie Jeanne Rohaut (01/05/1703 Courcelles) × François Dubois 22/02/1724. Source : arbre jacquesmarly (vérifié fiche par fiche §147)."],
    pdoc=doc("rohaut","marie+jeanne"))
add("firmin-bachimont-1643", 11, "malet", "Firmin Bachimont",
    "Endécaïeul (père de Joseph Bachimont)",
    "?1643 – 15/03/1716 Courcelles-sous-Moyencourt",
    facts=["Fiche propre lue §147 : section Parents (AD80 film 1740920) ; Firmin Bachimont « du marié, son père » témoin au mariage de Joseph avec Marie Morel le 30/04/1714. Joseph Bachimont (v.1688 – 10/01/1728) — naissance portée après le baptême du 17/11/1687, inversion relevée par la source. Source : arbre jacquesmarly (vérifié fiche par fiche §147)."],
    pdoc=doc("bachimont","joseph"))
add("jacqueline-petit-bachimont", 11, "malet", "Jacqueline Petit",
    "Endécaïeule (mère de Joseph Bachimont)",
    "?1645 – 08/02/1703 Courcelles-sous-Moyencourt",
    facts=["Fiche propre lue §147 : section Parents (AD80 film 1740920) ; Firmin Bachimont « du marié, son père » témoin au mariage de Joseph avec Marie Morel le 30/04/1714. Joseph Bachimont (v.1688 – 10/01/1728) — naissance portée après le baptême du 17/11/1687, inversion relevée par la source. Source : arbre jacquesmarly (vérifié fiche par fiche §147)."],
    pdoc=doc("bachimont","joseph"))
add("francois-morel-1665", 11, "malet", "François Morel",
    "Endécaïeul (père de Marie Morel)",
    "v.1665",
    facts=["Fiche propre oc=1 lue §147 (défaut = Marie Morel v.1650 × Jean Thuillier, homonyme écartée) : section Parents. Marie Morel (v.1688, × Joseph Bachimont 30/04/1714, dispenses 3e et 4e degrés) ; le père François Morel (v.1665) ≠ son fils homonyme François (bapt. 1695), frère de la mariée. Source : arbre jacquesmarly (vérifié fiche par fiche §147)."],
    pdoc=doc("morel","marie",1))
add("francoise-decamps", 11, "malet", "Françoise Decamps",
    "Endécaïeule (mère de Marie Morel)",
    "v.1665",
    facts=["Fiche propre oc=1 lue §147 (défaut = Marie Morel v.1650 × Jean Thuillier, homonyme écartée) : section Parents. Marie Morel (v.1688, × Joseph Bachimont 30/04/1714, dispenses 3e et 4e degrés) ; le père François Morel (v.1665) ≠ son fils homonyme François (bapt. 1695), frère de la mariée. Source : arbre jacquesmarly (vérifié fiche par fiche §147)."],
    pdoc=doc("morel","marie",1))
add("firmin-gosset", 11, "malet", "Firmin Gosset",
    "Endécaïeul (père de François Gosset)",
    "<1660",
    facts=["Fiche propre oc=2 lue §147 (oc=0 François †1724 × Charlotte Bachimont, oc=1 le fils bapt. 1720 : homonymes écartés) : section Parents (AD80 film 1740920). François Gosset (v.1679, bapt. 20/06/1679 – 03/10/1760 Courcelles) × Louise Catherine Bachimont 01/02/1717. Source : arbre jacquesmarly (vérifié fiche par fiche §147)."],
    pdoc=doc("gosset","francois",2))
add("jeanne-lecointe", 11, "malet", "Jeanne Lecointe",
    "Endécaïeule (mère de François Gosset)",
    "v.1660",
    facts=["Fiche propre oc=2 lue §147 (oc=0 François †1724 × Charlotte Bachimont, oc=1 le fils bapt. 1720 : homonymes écartés) : section Parents (AD80 film 1740920). François Gosset (v.1679, bapt. 20/06/1679 – 03/10/1760 Courcelles) × Louise Catherine Bachimont 01/02/1717. Source : arbre jacquesmarly (vérifié fiche par fiche §147)."],
    pdoc=doc("gosset","francois",2))

# ---------- §148 : génération 11 (§146) génération 12 — 3 couples nommés, 1 mixte, 1 placeholders, 6 souches ----------
add("???dup-dupontrone", 12, "malet", "???Dup Dupontroné",
    "Décaïeul (père de Baltazar Dupontroné)",
    "v.1600 · nom porté tel quel dans la fiche source (souche)",
    facts=["Fiche propre de Baltazar Dupontroné lue §148 : section Parents à placeholders (« ???Dup DUPONTRONÉ » v.1600 × « ? ? ») — reprise telle quelle, cartes « mention ». Baltazar (<1645) × Françoise Belettre ; « du marié, son père » au mariage de Nicolas Dupontroné en 1701 et d'Augustin en 1705. Source : arbre jacquesmarly (vérifié fiche par fiche §148)."],
    cls="mention",
    pdoc=doc("dupontrone","baltazar"))
add("mere-inconnue-baltazar-dupontrone", 12, "malet", "Mère inconnue",
    "Décaïeule (mère de Baltazar Dupontroné)",
    "Mère de Baltazar Dupontroné · « ? ? » dans la fiche source (souche)",
    facts=["Fiche propre de Baltazar Dupontroné lue §148 : section Parents à placeholders (« ???Dup DUPONTRONÉ » v.1600 × « ? ? ») — reprise telle quelle, cartes « mention ». Baltazar (<1645) × Françoise Belettre ; « du marié, son père » au mariage de Nicolas Dupontroné en 1701 et d'Augustin en 1705. Source : arbre jacquesmarly (vérifié fiche par fiche §148)."],
    cls="mention",
    pdoc=doc("dupontrone","baltazar"))
add("pere-inconnu-francoise-belettre", 12, "malet", "Père inconnu",
    "Décaïeul (père de Françoise Belettre)",
    "Père de Françoise Belettre · Identité inconnue (souche)",
    facts=["Fiche propre de Françoise Belettre lue §148 : aucune section Parents affichée (fiche réduite à son union avec Baltazar Dupontroné) : souches des deux côtés, cartes « mention » insérées. Françoise Belettre (<1645) × Baltazar Dupontroné ; mère de Jacque Dupontroné (§146). Source : arbre jacquesmarly (vérifié fiche par fiche §148)."],
    cls="mention",
    pdoc=doc("belettre","francoise"))
add("mere-inconnue-francoise-belettre", 12, "malet", "Mère inconnue",
    "Décaïeule (mère de Françoise Belettre)",
    "Mère de Françoise Belettre · Dates inconnues (souche)",
    facts=["Fiche propre de Françoise Belettre lue §148 : aucune section Parents affichée (fiche réduite à son union avec Baltazar Dupontroné) : souches des deux côtés, cartes « mention » insérées. Françoise Belettre (<1645) × Baltazar Dupontroné ; mère de Jacque Dupontroné (§146). Source : arbre jacquesmarly (vérifié fiche par fiche §148)."],
    cls="mention",
    pdoc=doc("belettre","francoise"))
add("palquier-dupontrone", 12, "malet", "Palquier Dupontroné",
    "Décaïeul (père de Adrien Dupontroné)",
    "?1628 – 16/10/1696 Belloy-sur-Somme",
    facts=["Fiche propre oc=4 lue §148 (« Adrien DUPONTRONÉ palquier » ; oc=0 = v.1706 × Marie Boistel, oc=1 = v.1722 × Agnès Boitel, oc=2 = « lagravie » vide, oc=3 = °1750 : homonymes écartés) : section Parents. Adrien (<1675) × Marguerite Ambeza ; informant du décès de son père Palquier en 1696 ; « de la mariée, son frère » au mariage de Françoise Boucher en 1701. Source : arbre jacquesmarly (vérifié fiche par fiche §148)."],
    pdoc=doc("dupontrone","adrien",4))
add("marie-depont-rene", 12, "malet", "Marie Depont rené",
    "Décaïeule (mère de Adrien Dupontroné)",
    "†<1701",
    facts=["Fiche propre oc=4 lue §148 (« Adrien DUPONTRONÉ palquier » ; oc=0 = v.1706 × Marie Boistel, oc=1 = v.1722 × Agnès Boitel, oc=2 = « lagravie » vide, oc=3 = °1750 : homonymes écartés) : section Parents. Adrien (<1675) × Marguerite Ambeza ; informant du décès de son père Palquier en 1696 ; « de la mariée, son frère » au mariage de Françoise Boucher en 1701. Source : arbre jacquesmarly (vérifié fiche par fiche §148)."],
    pdoc=doc("dupontrone","adrien",4))
add("pere-inconnu-marguerite-ambeza", 12, "malet", "Père inconnu",
    "Décaïeul (père de Marguerite Ambeza)",
    "Père de Marguerite Ambeza · Identité inconnue (souche)",
    facts=["Fiche propre de Marguerite Ambeza lue §148 : aucune section Parents affichée (union avec Adrien Dupontroné, enfants 1693-1701) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §148)."],
    cls="mention",
    pdoc=doc("ambeza","marguerite"))
add("mere-inconnue-marguerite-ambeza", 12, "malet", "Mère inconnue",
    "Décaïeule (mère de Marguerite Ambeza)",
    "Mère de Marguerite Ambeza · Dates inconnues (souche)",
    facts=["Fiche propre de Marguerite Ambeza lue §148 : aucune section Parents affichée (union avec Adrien Dupontroné, enfants 1693-1701) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §148)."],
    cls="mention",
    pdoc=doc("ambeza","marguerite"))
add("pere-inconnu-charle-trencart", 12, "malet", "Père inconnu",
    "Décaïeul (père de Charle Trencart)",
    "Père de Charle Trencart · Identité inconnue (souche)",
    facts=["Fiche propre de Charle Trencart lue §148 : aucune section Parents affichée (union avec Catherine Mortier ; décès 17/04/1705 et inhumation 18/05/1705 à Belloy, Nicolas Mortier « son beau frère » présent) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §148)."],
    cls="mention",
    pdoc=doc("trencart","charle"))
add("mere-inconnue-charle-trencart", 12, "malet", "Mère inconnue",
    "Décaïeule (mère de Charle Trencart)",
    "Mère de Charle Trencart · Dates inconnues (souche)",
    facts=["Fiche propre de Charle Trencart lue §148 : aucune section Parents affichée (union avec Catherine Mortier ; décès 17/04/1705 et inhumation 18/05/1705 à Belloy, Nicolas Mortier « son beau frère » présent) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §148)."],
    cls="mention",
    pdoc=doc("trencart","charle"))
add("anthonin-mortier", 12, "malet", "Anthonin Mortier",
    "Décaïeul (père de Catherine Mortier)",
    "<1650",
    facts=["Fiche propre oc=1 de Catherine Mortier lue §148 (défaut = homonyme <1735 écartée) : section Parents — père nommé, mère « ? ? » reprise en carte « mention ». Catherine (<1670) × Charle Trencart ; mère de Claude Trencart (1699). Source : arbre jacquesmarly (vérifié fiche par fiche §148)."],
    pdoc=doc("mortier","catherine",1))
add("mere-inconnue-catherine-mortier", 12, "malet", "Mère inconnue",
    "Décaïeule (mère de Catherine Mortier)",
    "Mère de Catherine Mortier · « ? ? » dans la fiche source (souche)",
    facts=["Fiche propre oc=1 de Catherine Mortier lue §148 (défaut = homonyme <1735 écartée) : section Parents — père nommé, mère « ? ? » reprise en carte « mention ». Catherine (<1670) × Charle Trencart ; mère de Claude Trencart (1699). Source : arbre jacquesmarly (vérifié fiche par fiche §148)."],
    cls="mention",
    pdoc=doc("mortier","catherine",1))
add("francois-du-corroy-1637", 12, "malet", "François Du Corroy",
    "Décaïeul (père de Pierre Du Corroy)",
    "?1637 – 07/12/1692 Belloy-sur-Somme",
    facts=["Fiche propre de Pierre Du Corroy lue §148 : aucune section Parents affichée, mais le bandeau de sa fiche donne ses parents — François Du Corroy (?1637 – 1692) × Louise Dupontroné (<1660), frère Anthoine — couple porté tel quel, provenance « bandeau » signalée. Pierre (<1665) × Marguerite Mortier ; père de Marguerite Du Corroy (1692). Source : arbre jacquesmarly (vérifié fiche par fiche §148)."],
    pdoc=doc("du+corroy","pierre"))
add("louise-dupontrone-du-corroy", 12, "malet", "Louise Dupontrone",
    "Décaïeule (mère de Pierre Du Corroy)",
    "<1660 · patronyme porté au bandeau de la fiche source",
    facts=["Fiche propre de Pierre Du Corroy lue §148 : aucune section Parents affichée, mais le bandeau de sa fiche donne ses parents — François Du Corroy (?1637 – 1692) × Louise Dupontroné (<1660), frère Anthoine — couple porté tel quel, provenance « bandeau » signalée. Pierre (<1665) × Marguerite Mortier ; père de Marguerite Du Corroy (1692). Source : arbre jacquesmarly (vérifié fiche par fiche §148)."],
    pdoc=doc("du+corroy","pierre"))
add("pere-inconnu-marguerite-mortier-du-corroy", 12, "malet", "Père inconnu",
    "Décaïeul (père de Marguerite Mortier)",
    "Père de Marguerite Mortier · Identité inconnue (souche)",
    facts=["Fiche propre oc=2 de Marguerite Mortier lue §148 (défaut = homonyme <1675 × Jean Baptiste Dupontrone 1705, fille de François Mortier × Marguerite Maniable ; oc=1 = <1625 × Marin Dupontroné 1644 : écartées) : aucune section Parents affichée : souches des deux côtés, cartes « mention » insérées. Marguerite (<1670) × Pierre Du Corroy ; mère de Marguerite Du Corroy (1692). ≠ Catherine Mortier (§146). Source : arbre jacquesmarly (vérifié fiche par fiche §148)."],
    cls="mention",
    pdoc=doc("mortier","marguerite",2))
add("mere-inconnue-marguerite-mortier-du-corroy", 12, "malet", "Mère inconnue",
    "Décaïeule (mère de Marguerite Mortier)",
    "Mère de Marguerite Mortier · Dates inconnues (souche)",
    facts=["Fiche propre oc=2 de Marguerite Mortier lue §148 (défaut = homonyme <1675 × Jean Baptiste Dupontrone 1705, fille de François Mortier × Marguerite Maniable ; oc=1 = <1625 × Marin Dupontroné 1644 : écartées) : aucune section Parents affichée : souches des deux côtés, cartes « mention » insérées. Marguerite (<1670) × Pierre Du Corroy ; mère de Marguerite Du Corroy (1692). ≠ Catherine Mortier (§146). Source : arbre jacquesmarly (vérifié fiche par fiche §148)."],
    cls="mention",
    pdoc=doc("mortier","marguerite",2))
add("louis-boisbergue", 12, "malet", "Louis Boisbergue",
    "Décaïeul (père de Jacques Boisbergue)",
    "†<1699",
    facts=["Fiche propre de Jacques Boisbergue lue §148 : section Parents (Louis Boisbergue †<1699 × Marguerite Thuillier ?1649-1699). ANOMALIE conservée : mère portée née ?1649 pour un fils ca1660, et la fiche le montre témoin à la naissance de sa mère en 1649 (« son fils ») — la source signale elle-même l'incohérence ; parents portés tels quels, acte primaire Belloy souhaitable. Jacques (ca1660) × Marguerite Corbin ; père d'Adrien Boisbergue (1700). Source : arbre jacquesmarly (vérifié fiche par fiche §148)."],
    pdoc=doc("boisbergue","jacques"))
add("marguerite-thuillier-boisbergue", 12, "malet", "Marguerite Thuillier",
    "Décaïeule (mère de Jacques Boisbergue)",
    "?1649 – 25/11/1699 Belloy-sur-Somme",
    facts=["Fiche propre de Jacques Boisbergue lue §148 : section Parents (Louis Boisbergue †<1699 × Marguerite Thuillier ?1649-1699). ANOMALIE conservée : mère portée née ?1649 pour un fils ca1660, et la fiche le montre témoin à la naissance de sa mère en 1649 (« son fils ») — la source signale elle-même l'incohérence ; parents portés tels quels, acte primaire Belloy souhaitable. Jacques (ca1660) × Marguerite Corbin ; père d'Adrien Boisbergue (1700). Source : arbre jacquesmarly (vérifié fiche par fiche §148)."],
    pdoc=doc("boisbergue","jacques"))
add("pere-inconnu-marguerite-corbin", 12, "malet", "Père inconnu",
    "Décaïeul (père de Marguerite Corbin)",
    "Père de Marguerite Corbin · Identité inconnue (souche)",
    facts=["Fiche propre de Marguerite Corbin lue §148 : aucune section Parents affichée (union avec Jacques Boisbergue, enfants 1694-1700) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §148)."],
    cls="mention",
    pdoc=doc("corbin","marguerite"))
add("mere-inconnue-marguerite-corbin", 12, "malet", "Mère inconnue",
    "Décaïeule (mère de Marguerite Corbin)",
    "Mère de Marguerite Corbin · Dates inconnues (souche)",
    facts=["Fiche propre de Marguerite Corbin lue §148 : aucune section Parents affichée (union avec Jacques Boisbergue, enfants 1694-1700) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §148)."],
    cls="mention",
    pdoc=doc("corbin","marguerite"))
add("pere-inconnu-xxxxx-carat", 12, "malet", "Père inconnu",
    "Décaïeul (père de Xxxxxx Carat)",
    "Père de Xxxxxx Carat · Identité inconnue (souche)",
    facts=["Fiche propre de Xxxxxx Carat lue §148 : aucune section Parents affichée (union « ? ? », enfants Marie et Jean Carat) : souches des deux côtés, cartes « mention » insérées — ascendance au-dessus du placeholder §146 close faute d'élément nouveau. Source : arbre jacquesmarly (vérifié fiche par fiche §148)."],
    cls="mention",
    pdoc=doc("carat","xxxxxx"))
add("mere-inconnue-xxxxx-carat", 12, "malet", "Mère inconnue",
    "Décaïeule (mère de Xxxxxx Carat)",
    "Mère de Xxxxxx Carat · Dates inconnues (souche)",
    facts=["Fiche propre de Xxxxxx Carat lue §148 : aucune section Parents affichée (union « ? ? », enfants Marie et Jean Carat) : souches des deux côtés, cartes « mention » insérées — ascendance au-dessus du placeholder §146 close faute d'élément nouveau. Source : arbre jacquesmarly (vérifié fiche par fiche §148)."],
    cls="mention",
    pdoc=doc("carat","xxxxxx"))

# ---------- §149 : génération 11 (§147) génération 12 — 4 couples nommés, 2 placeholders, 20 souches ----------
add("pere-inconnu-firmin-patte", 12, "malet", "Père inconnu",
    "Décaïeul (père de Firmin Patte)",
    "Père de Firmin Patte · Identité inconnue (souche)",
    facts=["Fiche propre de Firmin Patte lue §149 : aucune section Parents affichée (union avec Jeanne Rameaux, fils Jean Philippe) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §149)."],
    cls="mention",
    pdoc=doc("patte","firmin"))
add("mere-inconnue-firmin-patte", 12, "malet", "Mère inconnue",
    "Décaïeule (mère de Firmin Patte)",
    "Mère de Firmin Patte · Dates inconnues (souche)",
    facts=["Fiche propre de Firmin Patte lue §149 : aucune section Parents affichée (union avec Jeanne Rameaux, fils Jean Philippe) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §149)."],
    cls="mention",
    pdoc=doc("patte","firmin"))
add("pere-inconnu-jeanne-rameaux", 12, "malet", "Père inconnu",
    "Décaïeul (père de Jeanne Rameaux)",
    "Père de Jeanne Rameaux · Identité inconnue (souche)",
    facts=["Fiche propre de Jeanne Rameaux lue §149 : aucune section Parents affichée (union avec Firmin Patte) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §149)."],
    cls="mention",
    pdoc=doc("rameaux","jeanne"))
add("mere-inconnue-jeanne-rameaux", 12, "malet", "Mère inconnue",
    "Décaïeule (mère de Jeanne Rameaux)",
    "Mère de Jeanne Rameaux · Dates inconnues (souche)",
    facts=["Fiche propre de Jeanne Rameaux lue §149 : aucune section Parents affichée (union avec Firmin Patte) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §149)."],
    cls="mention",
    pdoc=doc("rameaux","jeanne"))
add("pere-inconnu-nicolas-andrieux", 12, "malet", "Père inconnu",
    "Décaïeul (père de Nicolas Andrieux)",
    "Père de Nicolas Andrieux · Identité inconnue (souche)",
    facts=["Fiche propre de Nicolas Andrieux lue §149 : aucune section Parents affichée (union avec Marie Boucher, fille Marie) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §149)."],
    cls="mention",
    pdoc=doc("andrieux","nicolas"))
add("mere-inconnue-nicolas-andrieux", 12, "malet", "Mère inconnue",
    "Décaïeule (mère de Nicolas Andrieux)",
    "Mère de Nicolas Andrieux · Dates inconnues (souche)",
    facts=["Fiche propre de Nicolas Andrieux lue §149 : aucune section Parents affichée (union avec Marie Boucher, fille Marie) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §149)."],
    cls="mention",
    pdoc=doc("andrieux","nicolas"))
add("pere-inconnu-marie-boucher", 12, "malet", "Père inconnu",
    "Décaïeul (père de Marie Boucher)",
    "Père de Marie Boucher · Identité inconnue (souche)",
    facts=["Fiche propre oc=1 de Marie Boucher lue §149 (défaut = homonyme ca1650-<1695 × Louis de Vérité écartée) : aucune section Parents affichée : souches des deux côtés, cartes « mention » insérées. Marie Boucher (oc=1) (v.1650 – <1740) × Nicolas Andrieux ; mère de Marie Andrieux. Source : arbre jacquesmarly (vérifié fiche par fiche §149)."],
    cls="mention",
    pdoc=doc("boucher","marie",1))
add("mere-inconnue-marie-boucher", 12, "malet", "Mère inconnue",
    "Décaïeule (mère de Marie Boucher)",
    "Mère de Marie Boucher · Dates inconnues (souche)",
    facts=["Fiche propre oc=1 de Marie Boucher lue §149 (défaut = homonyme ca1650-<1695 × Louis de Vérité écartée) : aucune section Parents affichée : souches des deux côtés, cartes « mention » insérées. Marie Boucher (oc=1) (v.1650 – <1740) × Nicolas Andrieux ; mère de Marie Andrieux. Source : arbre jacquesmarly (vérifié fiche par fiche §149)."],
    cls="mention",
    pdoc=doc("boucher","marie",1))
add("pere-inconnu-adrien-rohaut", 12, "malet", "Père inconnu",
    "Décaïeul (père de Adrien Rohaut)",
    "Père de Adrien Rohaut · Identité inconnue (souche)",
    facts=["Fiche propre d'Adrien Rohaut lue §149 : aucune section Parents affichée (union avec Benoite Marie Corrier, enfants 1670-1679 dont Alexandre) : souches des deux côtés, cartes « mention » insérées. ≠ Adrien Robaut ca1620 inséré ci-dessous (§149, père de Louis) : homonymes, fusion non posée. Source : arbre jacquesmarly (vérifié fiche par fiche §149)."],
    cls="mention",
    pdoc=doc("rohaut","adrien"))
add("mere-inconnue-adrien-rohaut", 12, "malet", "Mère inconnue",
    "Décaïeule (mère de Adrien Rohaut)",
    "Mère de Adrien Rohaut · Dates inconnues (souche)",
    facts=["Fiche propre d'Adrien Rohaut lue §149 : aucune section Parents affichée (union avec Benoite Marie Corrier, enfants 1670-1679 dont Alexandre) : souches des deux côtés, cartes « mention » insérées. ≠ Adrien Robaut ca1620 inséré ci-dessous (§149, père de Louis) : homonymes, fusion non posée. Source : arbre jacquesmarly (vérifié fiche par fiche §149)."],
    cls="mention",
    pdoc=doc("rohaut","adrien"))
add("pere-inconnu-benoite-marie-corrier", 12, "malet", "Père inconnu",
    "Décaïeul (père de Benoite Marie Corrier)",
    "Père de Benoite Marie Corrier · Identité inconnue (souche)",
    facts=["Fiche propre de Benoite Marie Corrier lue §149 (p=benoite seul en échec, p=benoite+marie OK) : aucune section Parents affichée (décès 04/05/1710 Courcelles, AD80 film 1740920) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §149)."],
    cls="mention",
    pdoc=doc("corrier","benoite+marie"))
add("mere-inconnue-benoite-marie-corrier", 12, "malet", "Mère inconnue",
    "Décaïeule (mère de Benoite Marie Corrier)",
    "Mère de Benoite Marie Corrier · Dates inconnues (souche)",
    facts=["Fiche propre de Benoite Marie Corrier lue §149 (p=benoite seul en échec, p=benoite+marie OK) : aucune section Parents affichée (décès 04/05/1710 Courcelles, AD80 film 1740920) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §149)."],
    cls="mention",
    pdoc=doc("corrier","benoite+marie"))
add("pere-inconnu-lucien-adrien-vesier", 12, "malet", "Père inconnu",
    "Décaïeul (père de Lucien Adrien Vesier)",
    "Père de Lucien Adrien Vesier · Identité inconnue (souche)",
    facts=["Fiche propre de Lucien Adrien Vesier lue §149 : aucune section Parents affichée (union avec Marguerite Roussel, enfants 1669-1683) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §149)."],
    cls="mention",
    pdoc=doc("vesier","lucien+adrien"))
add("mere-inconnue-lucien-adrien-vesier", 12, "malet", "Mère inconnue",
    "Décaïeule (mère de Lucien Adrien Vesier)",
    "Mère de Lucien Adrien Vesier · Dates inconnues (souche)",
    facts=["Fiche propre de Lucien Adrien Vesier lue §149 : aucune section Parents affichée (union avec Marguerite Roussel, enfants 1669-1683) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §149)."],
    cls="mention",
    pdoc=doc("vesier","lucien+adrien"))
add("pere-inconnu-marguerite-roussel", 12, "malet", "Père inconnu",
    "Décaïeul (père de Marguerite Roussel)",
    "Père de Marguerite Roussel · Identité inconnue (souche)",
    facts=["Fiche propre de Marguerite Roussel lue §149 : aucune section Parents affichée (union avec Lucien Adrien Vesier) : souches des deux côtés, cartes « mention » insérées. ≠ Marguerite Mortier (§148), ≠ Marie Roussel du §125 (autre branche). Source : arbre jacquesmarly (vérifié fiche par fiche §149)."],
    cls="mention",
    pdoc=doc("roussel","marguerite"))
add("mere-inconnue-marguerite-roussel", 12, "malet", "Mère inconnue",
    "Décaïeule (mère de Marguerite Roussel)",
    "Mère de Marguerite Roussel · Dates inconnues (souche)",
    facts=["Fiche propre de Marguerite Roussel lue §149 : aucune section Parents affichée (union avec Lucien Adrien Vesier) : souches des deux côtés, cartes « mention » insérées. ≠ Marguerite Mortier (§148), ≠ Marie Roussel du §125 (autre branche). Source : arbre jacquesmarly (vérifié fiche par fiche §149)."],
    cls="mention",
    pdoc=doc("roussel","marguerite"))
add("pere-inconnu-anthoine-petit", 12, "malet", "Père inconnu",
    "Décaïeul (père de Anthoine Petit)",
    "Père de Anthoine Petit · Identité inconnue (souche)",
    facts=["Fiche propre oc=2 d'Anthoine Petit lue §149 (défaut = homonyme ca1640 × Françoise Domont ; oc=1 = son fils ca1665 : écartés) : aucune section Parents affichée : souches des deux côtés, cartes « mention » insérées. ANOMALIE conservée : la fiche le montre témoin en 1790 et 1809 alors qu'il décède <1701 (« décédé lors du mariage de sa fille Françoise ») — homonymie descendant probable, liens non tranchés. Source : arbre jacquesmarly (vérifié fiche par fiche §149)."],
    cls="mention",
    pdoc=doc("petit","anthoine",2))
add("mere-inconnue-anthoine-petit", 12, "malet", "Mère inconnue",
    "Décaïeule (mère de Anthoine Petit)",
    "Mère de Anthoine Petit · Dates inconnues (souche)",
    facts=["Fiche propre oc=2 d'Anthoine Petit lue §149 (défaut = homonyme ca1640 × Françoise Domont ; oc=1 = son fils ca1665 : écartés) : aucune section Parents affichée : souches des deux côtés, cartes « mention » insérées. ANOMALIE conservée : la fiche le montre témoin en 1790 et 1809 alors qu'il décède <1701 (« décédé lors du mariage de sa fille Françoise ») — homonymie descendant probable, liens non tranchés. Source : arbre jacquesmarly (vérifié fiche par fiche §149)."],
    cls="mention",
    pdoc=doc("petit","anthoine",2))
add("pere-inconnu-anthoinette-caron", 12, "malet", "Père inconnu",
    "Décaïeul (père de Anthoinette Caron)",
    "Père de Anthoinette Caron · Identité inconnue (souche)",
    facts=["Fiche propre d'Anthoinette Caron lue §149 : aucune section Parents affichée (union avec Anthoine Petit oc=2, enfants 1656-1676) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §149)."],
    cls="mention",
    pdoc=doc("caron","anthoinette"))
add("mere-inconnue-anthoinette-caron", 12, "malet", "Mère inconnue",
    "Décaïeule (mère de Anthoinette Caron)",
    "Mère de Anthoinette Caron · Dates inconnues (souche)",
    facts=["Fiche propre d'Anthoinette Caron lue §149 : aucune section Parents affichée (union avec Anthoine Petit oc=2, enfants 1656-1676) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §149)."],
    cls="mention",
    pdoc=doc("caron","anthoinette"))
add("pere-inconnu-geoffroy-gosset", 12, "malet", "Père inconnu",
    "Décaïeul (père de Geoffroy Gosset)",
    "Père de Geoffroy Gosset · Identité inconnue (souche)",
    facts=["Fiche propre de Geoffroy Gosset lue §149 : aucune section Parents affichée (union avec Françoise Delboulle ; « de la mariée, son père » au mariage de Catherine Gosset avec Charles Petit en 1703) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §149)."],
    cls="mention",
    pdoc=doc("gosset","geoffroy"))
add("mere-inconnue-geoffroy-gosset", 12, "malet", "Mère inconnue",
    "Décaïeule (mère de Geoffroy Gosset)",
    "Mère de Geoffroy Gosset · Dates inconnues (souche)",
    facts=["Fiche propre de Geoffroy Gosset lue §149 : aucune section Parents affichée (union avec Françoise Delboulle ; « de la mariée, son père » au mariage de Catherine Gosset avec Charles Petit en 1703) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §149)."],
    cls="mention",
    pdoc=doc("gosset","geoffroy"))
add("pere-inconnu-francoise-delboulle", 12, "malet", "Père inconnu",
    "Décaïeul (père de Françoise Delboulle)",
    "Père de Françoise Delboulle · Identité inconnue (souche)",
    facts=["Fiche propre de Françoise Delboulle lue §149 : aucune section Parents affichée (union avec Geoffroy Gosset) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §149)."],
    cls="mention",
    pdoc=doc("delboulle","francoise"))
add("mere-inconnue-francoise-delboulle", 12, "malet", "Mère inconnue",
    "Décaïeule (mère de Françoise Delboulle)",
    "Mère de Françoise Delboulle · Dates inconnues (souche)",
    facts=["Fiche propre de Françoise Delboulle lue §149 : aucune section Parents affichée (union avec Geoffroy Gosset) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §149)."],
    cls="mention",
    pdoc=doc("delboulle","francoise"))
add("louis-crimont", 12, "malet", "Louis Crimont",
    "Décaïeul (père de Jean Crimont)",
    "<1693",
    facts=["Fiche propre de Jean Crimont lue §149 : section Parents. Jean Crimont (bapt. 08/05/1671 – 31/12/1735 Courcelles) × 1) Françoise Dubois 1693, × 2) Jeanne Petit 16/05/1695 ; « du marié, son père » au mariage de Pierre Crimont en 1735. Source : arbre jacquesmarly (vérifié fiche par fiche §149)."],
    pdoc=doc("crimont","jean"))
add("jeanne-decamps-crimont", 12, "malet", "Jeanne Decamps",
    "Décaïeule (mère de Jean Crimont)",
    "<1693",
    facts=["Fiche propre de Jean Crimont lue §149 : section Parents. Jean Crimont (bapt. 08/05/1671 – 31/12/1735 Courcelles) × 1) Françoise Dubois 1693, × 2) Jeanne Petit 16/05/1695 ; « du marié, son père » au mariage de Pierre Crimont en 1735. Source : arbre jacquesmarly (vérifié fiche par fiche §149)."],
    pdoc=doc("crimont","jean"))
add("pere-inconnu-jeanne-petit-crimont", 12, "malet", "Père inconnu",
    "Décaïeul (père de Jeanne Petit)",
    "Père de Jeanne Petit · Identité inconnue (souche)",
    facts=["Fiche propre oc=1 de Jeanne Petit lue §149 (défaut = homonyme ca1680 × Jacques Bachimont écartée) : aucune section Parents affichée : souches des deux côtés, cartes « mention » insérées. Jeanne Petit (<1675) × Jean Crimont 1695 (prénommée Françoise sur l'acte) ; « du marié, sa mère » en 1735. Source : arbre jacquesmarly (vérifié fiche par fiche §149)."],
    cls="mention",
    pdoc=doc("petit","jeanne",1))
add("mere-inconnue-jeanne-petit-crimont", 12, "malet", "Mère inconnue",
    "Décaïeule (mère de Jeanne Petit)",
    "Mère de Jeanne Petit · Dates inconnues (souche)",
    facts=["Fiche propre oc=1 de Jeanne Petit lue §149 (défaut = homonyme ca1680 × Jacques Bachimont écartée) : aucune section Parents affichée : souches des deux côtés, cartes « mention » insérées. Jeanne Petit (<1675) × Jean Crimont 1695 (prénommée Françoise sur l'acte) ; « du marié, sa mère » en 1735. Source : arbre jacquesmarly (vérifié fiche par fiche §149)."],
    cls="mention",
    pdoc=doc("petit","jeanne",1))
add("x-bachimont-louis", 12, "malet", "X Bachimont",
    "Décaïeul (père de Louis Bachimont)",
    "Sans dates portées · nom porté tel quel dans la fiche source (souche)",
    facts=["Fiche propre oc=1 de Louis Bachimont lue §149 (défaut = homonyme ca1773 écarté) : section Parents à placeholders (« X BACHIMONT » × « ? ? ») — reprise telle quelle, cartes « mention ». Louis (sans dates) × Catherine Boulanger ; « de la mariée, son père » aux mariages de ses filles en 1700, 1705 et 1717. Le même « X Bachimont » est porté père de Firmin (§149) : cartes distinctes par groupe, fusion non posée. Source : arbre jacquesmarly (vérifié fiche par fiche §149)."],
    cls="mention",
    pdoc=doc("bachimont","louis",1))
add("mere-inconnue-louis-bachimont", 12, "malet", "Mère inconnue",
    "Décaïeule (mère de Louis Bachimont)",
    "Mère de Louis Bachimont · « ? ? » dans la fiche source (souche)",
    facts=["Fiche propre oc=1 de Louis Bachimont lue §149 (défaut = homonyme ca1773 écarté) : section Parents à placeholders (« X BACHIMONT » × « ? ? ») — reprise telle quelle, cartes « mention ». Louis (sans dates) × Catherine Boulanger ; « de la mariée, son père » aux mariages de ses filles en 1700, 1705 et 1717. Le même « X Bachimont » est porté père de Firmin (§149) : cartes distinctes par groupe, fusion non posée. Source : arbre jacquesmarly (vérifié fiche par fiche §149)."],
    cls="mention",
    pdoc=doc("bachimont","louis",1))
add("pere-inconnu-catherine-boulanger", 12, "malet", "Père inconnu",
    "Décaïeul (père de Catherine Boulanger)",
    "Père de Catherine Boulanger · Identité inconnue (souche)",
    facts=["Fiche propre de Catherine Boulanger lue §149 : aucune section Parents affichée : souches des deux côtés, cartes « mention » insérées. Sa date unique 17/05/1711 est son DÉCÈS (Courcelles, AD80 film 1740920) — anomalie §147 levée ; mère de Charlotte et Louise Catherine Bachimont (PAR Charlotte seulement, §147). Source : arbre jacquesmarly (vérifié fiche par fiche §149)."],
    cls="mention",
    pdoc=doc("boulanger","catherine"))
add("mere-inconnue-catherine-boulanger", 12, "malet", "Mère inconnue",
    "Décaïeule (mère de Catherine Boulanger)",
    "Mère de Catherine Boulanger · Dates inconnues (souche)",
    facts=["Fiche propre de Catherine Boulanger lue §149 : aucune section Parents affichée : souches des deux côtés, cartes « mention » insérées. Sa date unique 17/05/1711 est son DÉCÈS (Courcelles, AD80 film 1740920) — anomalie §147 levée ; mère de Charlotte et Louise Catherine Bachimont (PAR Charlotte seulement, §147). Source : arbre jacquesmarly (vérifié fiche par fiche §149)."],
    cls="mention",
    pdoc=doc("boulanger","catherine"))
add("vincent-dubois-1640", 12, "malet", "Vincent Dubois",
    "Décaïeul (père de François Dubois)",
    "v.1640 – 20/04/1693 Courcelles-sous-Moyencourt",
    facts=["Fiche propre oc=1 de François Dubois lue §149 : section Parents (AD80 film 1740920). François Dubois (v.1669, bapt. 10/10/1672 Courcelles – 06/03/1733) × Hélène Boulanger 17/02/1699 ; père de François Dubois de Courcelles (v.1695) du §147, décédé deux jours après son fils. Source : arbre jacquesmarly (vérifié fiche par fiche §149)."],
    pdoc=doc("dubois","francois",1))
add("marie-delattre-dubois", 12, "malet", "Marie Delattre",
    "Décaïeule (mère de François Dubois)",
    "v.1640 Courcelles-sous-Moyencourt",
    facts=["Fiche propre oc=1 de François Dubois lue §149 : section Parents (AD80 film 1740920). François Dubois (v.1669, bapt. 10/10/1672 Courcelles – 06/03/1733) × Hélène Boulanger 17/02/1699 ; père de François Dubois de Courcelles (v.1695) du §147, décédé deux jours après son fils. Source : arbre jacquesmarly (vérifié fiche par fiche §149)."],
    pdoc=doc("dubois","francois",1))
add("anthoine-boulanger-1640", 12, "malet", "Anthoine Boulanger",
    "Décaïeul (père de Hélène Boulanger)",
    "v.1640 Courcelles-sous-Moyencourt",
    facts=["Fiche propre d'Hélène Boulanger lue §149 : section Parents ; Anthoine Boulanger « de la mariée, son père » au mariage avec François Dubois le 17/02/1699. Hélène (v.1669) × François Dubois oc=1. Anthoine Boulanger ≠ Anthoine Petit (oc=2) : homonymie de prénom documentée. Source : arbre jacquesmarly (vérifié fiche par fiche §149)."],
    pdoc=doc("boulanger","helene"))
add("marie-petit-boulanger", 12, "malet", "Marie Petit",
    "Décaïeule (mère de Hélène Boulanger)",
    "v.1640 Courcelles-sous-Moyencourt",
    facts=["Fiche propre d'Hélène Boulanger lue §149 : section Parents ; Anthoine Boulanger « de la mariée, son père » au mariage avec François Dubois le 17/02/1699. Hélène (v.1669) × François Dubois oc=1. Anthoine Boulanger ≠ Anthoine Petit (oc=2) : homonymie de prénom documentée. Source : arbre jacquesmarly (vérifié fiche par fiche §149)."],
    pdoc=doc("boulanger","helene"))
add("adrien-robaut-1620", 12, "malet", "Adrien Robaut",
    "Décaïeul (père de Louis Robaut)",
    "v.1620 Courcelles-sous-Moyencourt",
    facts=["Fiche propre de Louis Robaut lue §149 : section Parents (père ROBAUT, mère « ??ROHAUT » portée telle quelle). Louis Robaut (v.1650) × Louise d'Amade ; père de Marie Jeanne Rohaut (1703). Adrien Robaut ca1620 ≠ Adrien Rohaut <1705 du §147 : cartes distinctes, fusion non posée. Source : arbre jacquesmarly (vérifié fiche par fiche §149)."],
    pdoc=doc("robaut","louis"))
add("marie-rohaut-louis", 12, "malet", "Marie ??Robaut",
    "Décaïeule (mère de Louis Robaut)",
    "†30/03/1702 Courcelles-sous-Moyencourt · « ?? » devant le patronyme dans la fiche source",
    facts=["Fiche propre de Louis Robaut lue §149 : section Parents (père ROBAUT, mère « ??ROHAUT » portée telle quelle). Louis Robaut (v.1650) × Louise d'Amade ; père de Marie Jeanne Rohaut (1703). Adrien Robaut ca1620 ≠ Adrien Rohaut <1705 du §147 : cartes distinctes, fusion non posée. Source : arbre jacquesmarly (vérifié fiche par fiche §149)."],
    pdoc=doc("robaut","louis"))
add("pere-inconnu-louise-damade", 12, "malet", "Père inconnu",
    "Décaïeul (père de Louise d'Amade)",
    "Père de Louise d'Amade · Identité inconnue (souche)",
    facts=["Fiche propre de Louise d'Amade INACCESSIBLE lue §149 : échec de récupération sur 3 variantes (n=amade ×2, n=de+amade) — souches des deux côtés, cartes « mention » en attendant un accès : ne pas réinterroger sans élément nouveau. Louise d'Amade (date unique 23/12/1667 portée, §147) × Louis Robaut ; mère de Marie Jeanne Rohaut (1703). Source : arbre jacquesmarly (vérifié fiche par fiche §149)."],
    cls="mention",
    pdoc=doc("amade","louise"))
add("mere-inconnue-louise-damade", 12, "malet", "Mère inconnue",
    "Décaïeule (mère de Louise d'Amade)",
    "Mère de Louise d'Amade · Dates inconnues (souche)",
    facts=["Fiche propre de Louise d'Amade INACCESSIBLE lue §149 : échec de récupération sur 3 variantes (n=amade ×2, n=de+amade) — souches des deux côtés, cartes « mention » en attendant un accès : ne pas réinterroger sans élément nouveau. Louise d'Amade (date unique 23/12/1667 portée, §147) × Louis Robaut ; mère de Marie Jeanne Rohaut (1703). Source : arbre jacquesmarly (vérifié fiche par fiche §149)."],
    cls="mention",
    pdoc=doc("amade","louise"))
add("x-bachimont-firmin", 12, "malet", "X Bachimont",
    "Décaïeul (père de Firmin Bachimont)",
    "Sans dates portées · nom porté tel quel dans la fiche source (souche)",
    facts=["Fiche propre oc=2 de Firmin Bachimont lue §149 (défaut = fils ca1690 × Picard ; oc=1 = petit-fils 1718 : écartés) : section Parents à placeholders (« X BACHIMONT » × « ? ? ») — reprise telle quelle, cartes « mention ». Firmin (?1643 – 15/03/1716) × Jacqueline Petit ; maréchal, « du marié, son père » en 1714. Même « X Bachimont » que pour Louis (§149) : cartes distinctes, fusion non posée. Source : arbre jacquesmarly (vérifié fiche par fiche §149)."],
    cls="mention",
    pdoc=doc("bachimont","firmin",2))
add("mere-inconnue-firmin-bachimont", 12, "malet", "Mère inconnue",
    "Décaïeule (mère de Firmin Bachimont)",
    "Mère de Firmin Bachimont · « ? ? » dans la fiche source (souche)",
    facts=["Fiche propre oc=2 de Firmin Bachimont lue §149 (défaut = fils ca1690 × Picard ; oc=1 = petit-fils 1718 : écartés) : section Parents à placeholders (« X BACHIMONT » × « ? ? ») — reprise telle quelle, cartes « mention ». Firmin (?1643 – 15/03/1716) × Jacqueline Petit ; maréchal, « du marié, son père » en 1714. Même « X Bachimont » que pour Louis (§149) : cartes distinctes, fusion non posée. Source : arbre jacquesmarly (vérifié fiche par fiche §149)."],
    cls="mention",
    pdoc=doc("bachimont","firmin",2))
add("pere-inconnu-jacqueline-petit-bachimont", 12, "malet", "Père inconnu",
    "Décaïeul (père de Jacqueline Petit)",
    "Père de Jacqueline Petit · Identité inconnue (souche)",
    facts=["Fiche propre oc=1 de Jacqueline Petit lue §149 (défaut = homonyme °1707, fille de Geoffroy Petit × Jacqueline Henry, écartée) : aucune section Parents affichée : souches des deux côtés, cartes « mention » insérées. Jacqueline (?1645 – 08/02/1703) × Firmin Bachimont oc=2 ; mère de Joseph Bachimont (1688). Source : arbre jacquesmarly (vérifié fiche par fiche §149)."],
    cls="mention",
    pdoc=doc("petit","jacqueline",1))
add("mere-inconnue-jacqueline-petit-bachimont", 12, "malet", "Mère inconnue",
    "Décaïeule (mère de Jacqueline Petit)",
    "Mère de Jacqueline Petit · Dates inconnues (souche)",
    facts=["Fiche propre oc=1 de Jacqueline Petit lue §149 (défaut = homonyme °1707, fille de Geoffroy Petit × Jacqueline Henry, écartée) : aucune section Parents affichée : souches des deux côtés, cartes « mention » insérées. Jacqueline (?1645 – 08/02/1703) × Firmin Bachimont oc=2 ; mère de Joseph Bachimont (1688). Source : arbre jacquesmarly (vérifié fiche par fiche §149)."],
    cls="mention",
    pdoc=doc("petit","jacqueline",1))
add("pere-inconnu-francois-morel-1665", 12, "malet", "Père inconnu",
    "Décaïeul (père de François Morel)",
    "Père de François Morel · Identité inconnue (souche)",
    facts=["Fiche propre oc=2 de François Morel lue §149 (défaut = homonyme <1730 ; oc=1 = son fils bapt. 1695 : écartés) : aucune section Parents affichée : souches des deux côtés, cartes « mention » insérées. François Morel (v.1665) × Françoise Decamps 23/09/1681 ; « de la mariée, son père » au mariage de Marie Morel en 1714. Source : arbre jacquesmarly (vérifié fiche par fiche §149)."],
    cls="mention",
    pdoc=doc("morel","francois",2))
add("mere-inconnue-francois-morel-1665", 12, "malet", "Mère inconnue",
    "Décaïeule (mère de François Morel)",
    "Mère de François Morel · Dates inconnues (souche)",
    facts=["Fiche propre oc=2 de François Morel lue §149 (défaut = homonyme <1730 ; oc=1 = son fils bapt. 1695 : écartés) : aucune section Parents affichée : souches des deux côtés, cartes « mention » insérées. François Morel (v.1665) × Françoise Decamps 23/09/1681 ; « de la mariée, son père » au mariage de Marie Morel en 1714. Source : arbre jacquesmarly (vérifié fiche par fiche §149)."],
    cls="mention",
    pdoc=doc("morel","francois",2))
add("pere-inconnu-francoise-decamps", 12, "malet", "Père inconnu",
    "Décaïeul (père de Françoise Decamps)",
    "Père de Françoise Decamps · Identité inconnue (souche)",
    facts=["Fiche propre de Françoise Decamps lue §149 : aucune section Parents affichée (mariage 23/09/1681 avec François Morel oc=2, AD80 film 1740920) : souches des deux côtés, cartes « mention » insérées. Marraine de Jeanne Lecointe en 1673 — lien éventuel non prouvé, non inséré. Source : arbre jacquesmarly (vérifié fiche par fiche §149)."],
    cls="mention",
    pdoc=doc("decamps","francoise"))
add("mere-inconnue-francoise-decamps", 12, "malet", "Mère inconnue",
    "Décaïeule (mère de Françoise Decamps)",
    "Mère de Françoise Decamps · Dates inconnues (souche)",
    facts=["Fiche propre de Françoise Decamps lue §149 : aucune section Parents affichée (mariage 23/09/1681 avec François Morel oc=2, AD80 film 1740920) : souches des deux côtés, cartes « mention » insérées. Marraine de Jeanne Lecointe en 1673 — lien éventuel non prouvé, non inséré. Source : arbre jacquesmarly (vérifié fiche par fiche §149)."],
    cls="mention",
    pdoc=doc("decamps","francoise"))
add("pere-inconnu-firmin-gosset", 12, "malet", "Père inconnu",
    "Décaïeul (père de Firmin Gosset)",
    "Père de Firmin Gosset · Identité inconnue (souche)",
    facts=["Fiche propre oc=3 de Firmin Gosset lue §149 (défaut = homonyme ca1767 ; oc=1 = °1721 ; oc=2 = ca1690 vide : écartés) : aucune section Parents affichée : souches des deux côtés, cartes « mention » insérées. Firmin Gosset (<1660) × Jeanne Lecointe ; « du marié, son grand oncle » au mariage Gosset × Bachimont de 1697. Source : arbre jacquesmarly (vérifié fiche par fiche §149)."],
    cls="mention",
    pdoc=doc("gosset","firmin",3))
add("mere-inconnue-firmin-gosset", 12, "malet", "Mère inconnue",
    "Décaïeule (mère de Firmin Gosset)",
    "Mère de Firmin Gosset · Dates inconnues (souche)",
    facts=["Fiche propre oc=3 de Firmin Gosset lue §149 (défaut = homonyme ca1767 ; oc=1 = °1721 ; oc=2 = ca1690 vide : écartés) : aucune section Parents affichée : souches des deux côtés, cartes « mention » insérées. Firmin Gosset (<1660) × Jeanne Lecointe ; « du marié, son grand oncle » au mariage Gosset × Bachimont de 1697. Source : arbre jacquesmarly (vérifié fiche par fiche §149)."],
    cls="mention",
    pdoc=doc("gosset","firmin",3))
add("pere-inconnu-jeanne-lecointe", 12, "malet", "Père inconnu",
    "Décaïeul (père de Jeanne Lecointe)",
    "Père de Jeanne Lecointe · Identité inconnue (souche)",
    facts=["Fiche propre oc=1 de Jeanne Lecointe lue §149 (défaut = homonyme bapt. 21/09/1690, fille de Charles Lecointe × Firmine Bachimont, écartée) : aucune section Parents affichée : souches des deux côtés, cartes « mention » insérées. ANOMALIE conservée : fils Charles Gosset porté né ca1668 pour une mère ca1660 (8 ans, signalée par la source). Jeanne (v.1660) × Firmin Gosset ; mère de François Gosset ca1679. Source : arbre jacquesmarly (vérifié fiche par fiche §149)."],
    cls="mention",
    pdoc=doc("lecointe","jeanne",1))
add("mere-inconnue-jeanne-lecointe", 12, "malet", "Mère inconnue",
    "Décaïeule (mère de Jeanne Lecointe)",
    "Mère de Jeanne Lecointe · Dates inconnues (souche)",
    facts=["Fiche propre oc=1 de Jeanne Lecointe lue §149 (défaut = homonyme bapt. 21/09/1690, fille de Charles Lecointe × Firmine Bachimont, écartée) : aucune section Parents affichée : souches des deux côtés, cartes « mention » insérées. ANOMALIE conservée : fils Charles Gosset porté né ca1668 pour une mère ca1660 (8 ans, signalée par la source). Jeanne (v.1660) × Firmin Gosset ; mère de François Gosset ca1679. Source : arbre jacquesmarly (vérifié fiche par fiche §149)."],
    cls="mention",
    pdoc=doc("lecointe","jeanne",1))

# ---------- §150 : génération 12 (§148) génération 13 — 1 placeholders, 6 souches ----------
add("??????-dupontrone", 13, "malet", "?????? Dupontroné",
    "Undécaïeul (père de Palquier Dupontroné)",
    "<1600 · nom porté tel quel dans la fiche source (souche)",
    facts=["Fiche propre de Palquier Dupontroné lue §150 : section Parents à placeholders (« ?????? DUPONTRONÉ » <1600 × « ? ? ») — reprise telle quelle, cartes « mention ». Palquier (?1628 – 16/10/1696 Belloy) × Marie Depont rené ; « du marié, son père » en 1695, informé par ses fils Adrien et Jean à son décès. Source : arbre jacquesmarly (vérifié fiche par fiche §150)."],
    cls="mention",
    pdoc=doc("dupontrone","palquier"))
add("mere-inconnue-palquier-dupontrone", 13, "malet", "Mère inconnue",
    "Undécaïeule (mère de Palquier Dupontroné)",
    "Mère de Palquier Dupontroné · « ? ? » dans la fiche source (souche)",
    facts=["Fiche propre de Palquier Dupontroné lue §150 : section Parents à placeholders (« ?????? DUPONTRONÉ » <1600 × « ? ? ») — reprise telle quelle, cartes « mention ». Palquier (?1628 – 16/10/1696 Belloy) × Marie Depont rené ; « du marié, son père » en 1695, informé par ses fils Adrien et Jean à son décès. Source : arbre jacquesmarly (vérifié fiche par fiche §150)."],
    cls="mention",
    pdoc=doc("dupontrone","palquier"))
add("pere-inconnu-marie-depont-rene", 13, "malet", "Père inconnu",
    "Undécaïeul (père de Marie Depont rené)",
    "Père de Marie Depont rené · Identité inconnue (souche)",
    facts=["Fiche propre de Marie Depont rené lue §150 : aucune section Parents affichée (union avant 1665 avec Palquier Dupontroné, †<1701) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §150)."],
    cls="mention",
    pdoc=doc("depontrene","marie"))
add("mere-inconnue-marie-depont-rene", 13, "malet", "Mère inconnue",
    "Undécaïeule (mère de Marie Depont rené)",
    "Mère de Marie Depont rené · Dates inconnues (souche)",
    facts=["Fiche propre de Marie Depont rené lue §150 : aucune section Parents affichée (union avant 1665 avec Palquier Dupontroné, †<1701) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §150)."],
    cls="mention",
    pdoc=doc("depontrene","marie"))
add("pere-inconnu-anthonin-mortier", 13, "malet", "Père inconnu",
    "Undécaïeul (père de Anthonin Mortier)",
    "Père de Anthonin Mortier · Identité inconnue (souche)",
    facts=["Fiche propre d'Anthonin Mortier lue §150 : aucune section Parents affichée (union « ? ? », enfants Catherine et Anthoinette) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §150)."],
    cls="mention",
    pdoc=doc("mortier","anthonin"))
add("mere-inconnue-anthonin-mortier", 13, "malet", "Mère inconnue",
    "Undécaïeule (mère de Anthonin Mortier)",
    "Mère de Anthonin Mortier · Dates inconnues (souche)",
    facts=["Fiche propre d'Anthonin Mortier lue §150 : aucune section Parents affichée (union « ? ? », enfants Catherine et Anthoinette) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §150)."],
    cls="mention",
    pdoc=doc("mortier","anthonin"))
add("pere-inconnu-francois-du-corroy-1637", 13, "malet", "Père inconnu",
    "Undécaïeul (père de François Du Corroy)",
    "Père de François Du Corroy · Identité inconnue (souche)",
    facts=["Fiche propre de François Du Corroy lue §148 (§150 : toujours sans section Parents — corps de fiche vide, seuls le bandeau et l'union avec Louise Dupontroné « larcher » sont portés) : souches des deux côtés, cartes « mention » insérées. François (?1637 – 07/12/1692 Belloy) × Louise Dupontroné ; père de Pierre Du Corroy. Source : arbre jacquesmarly (vérifié fiche par fiche §150)."],
    cls="mention",
    pdoc=doc("du+corroy","francois"))
add("mere-inconnue-francois-du-corroy-1637", 13, "malet", "Mère inconnue",
    "Undécaïeule (mère de François Du Corroy)",
    "Mère de François Du Corroy · Dates inconnues (souche)",
    facts=["Fiche propre de François Du Corroy lue §148 (§150 : toujours sans section Parents — corps de fiche vide, seuls le bandeau et l'union avec Louise Dupontroné « larcher » sont portés) : souches des deux côtés, cartes « mention » insérées. François (?1637 – 07/12/1692 Belloy) × Louise Dupontroné ; père de Pierre Du Corroy. Source : arbre jacquesmarly (vérifié fiche par fiche §150)."],
    cls="mention",
    pdoc=doc("du+corroy","francois"))
add("pere-inconnu-louise-dupontrone-du-corroy", 13, "malet", "Père inconnu",
    "Undécaïeul (père de Louise Dupontrone)",
    "Père de Louise Dupontrone · Identité inconnue (souche)",
    facts=["Fiche propre oc=2 de Louise Dupontroné lue §150 (« Louise DUPONTRONÉ larcher » <1660 × François Du Corroy — le « lar... » tronqué du bandeau §148 ; défaut = homonyme ?1664-1694 × Pierre Letitre, oc=1 = ca1680 × Nicolas Galet, fille de Baltazar : écartées) : aucune section Parents affichée : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §150)."],
    cls="mention",
    pdoc=doc("dupontrone","louise",2))
add("mere-inconnue-louise-dupontrone-du-corroy", 13, "malet", "Mère inconnue",
    "Undécaïeule (mère de Louise Dupontrone)",
    "Mère de Louise Dupontrone · Dates inconnues (souche)",
    facts=["Fiche propre oc=2 de Louise Dupontroné lue §150 (« Louise DUPONTRONÉ larcher » <1660 × François Du Corroy — le « lar... » tronqué du bandeau §148 ; défaut = homonyme ?1664-1694 × Pierre Letitre, oc=1 = ca1680 × Nicolas Galet, fille de Baltazar : écartées) : aucune section Parents affichée : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §150)."],
    cls="mention",
    pdoc=doc("dupontrone","louise",2))
add("pere-inconnu-louis-boisbergue", 13, "malet", "Père inconnu",
    "Undécaïeul (père de Louis Boisbergue)",
    "Père de Louis Boisbergue · Identité inconnue (souche)",
    facts=["Fiche propre de Louis Boisbergue lue §150 : aucune section Parents affichée (union avec Marguerite Thuillier, †<1699 ; « son mari » présent à la naissance portée ?1649 de Marguerite — libellés de la source, anomalie déjà signalée §148) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §150)."],
    cls="mention",
    pdoc=doc("boisbergue","louis"))
add("mere-inconnue-louis-boisbergue", 13, "malet", "Mère inconnue",
    "Undécaïeule (mère de Louis Boisbergue)",
    "Mère de Louis Boisbergue · Dates inconnues (souche)",
    facts=["Fiche propre de Louis Boisbergue lue §150 : aucune section Parents affichée (union avec Marguerite Thuillier, †<1699 ; « son mari » présent à la naissance portée ?1649 de Marguerite — libellés de la source, anomalie déjà signalée §148) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §150)."],
    cls="mention",
    pdoc=doc("boisbergue","louis"))
add("pere-inconnu-marguerite-thuillier-boisbergue", 13, "malet", "Père inconnu",
    "Undécaïeul (père de Marguerite Thuillier)",
    "Père de Marguerite Thuillier · Identité inconnue (souche)",
    facts=["Fiche propre de Marguerite Thuillier lue §150 : aucune section Parents affichée (union avec Louis Boisbergue ; Jacques Thuillier prêtre officiant à sa naissance ?1649 — parenté non portée, non insérée) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §150)."],
    cls="mention",
    pdoc=doc("thuillier","marguerite"))
add("mere-inconnue-marguerite-thuillier-boisbergue", 13, "malet", "Mère inconnue",
    "Undécaïeule (mère de Marguerite Thuillier)",
    "Mère de Marguerite Thuillier · Dates inconnues (souche)",
    facts=["Fiche propre de Marguerite Thuillier lue §150 : aucune section Parents affichée (union avec Louis Boisbergue ; Jacques Thuillier prêtre officiant à sa naissance ?1649 — parenté non portée, non insérée) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §150)."],
    cls="mention",
    pdoc=doc("thuillier","marguerite"))

# ---------- §151 : génération 12 (§149) génération 13 — 8 souches ----------
add("pere-inconnu-louis-crimont", 13, "malet", "Père inconnu",
    "Undécaïeul (père de Louis Crimont)",
    "Père de Louis Crimont · Identité inconnue (souche)",
    facts=["Fiche propre de Louis Crimont lue §151 : aucune section Parents affichée (union avec Jeanne Decamps, †<1693 ; enfants Jean en 1671 et Pierre porté « CRIMON » en 1673 — graphie source) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §151)."],
    cls="mention",
    pdoc=doc("crimont","louis"))
add("mere-inconnue-louis-crimont", 13, "malet", "Mère inconnue",
    "Undécaïeule (mère de Louis Crimont)",
    "Mère de Louis Crimont · Dates inconnues (souche)",
    facts=["Fiche propre de Louis Crimont lue §151 : aucune section Parents affichée (union avec Jeanne Decamps, †<1693 ; enfants Jean en 1671 et Pierre porté « CRIMON » en 1673 — graphie source) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §151)."],
    cls="mention",
    pdoc=doc("crimont","louis"))
add("pere-inconnu-jeanne-decamps-crimont", 13, "malet", "Père inconnu",
    "Undécaïeul (père de Jeanne Decamps)",
    "Père de Jeanne Decamps · Identité inconnue (souche)",
    facts=["Fiche propre oc=1 de Jeanne Decamps lue §151 (défaut = homonyme †<1697 × Gérard Gosset ?1629-1709, enfants Claude 1669 et François ?1678-1724 : écartée) : aucune section Parents affichée (union avec Louis Crimont, †<1693) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §151)."],
    cls="mention",
    pdoc=doc("decamps","jeanne",1))
add("mere-inconnue-jeanne-decamps-crimont", 13, "malet", "Mère inconnue",
    "Undécaïeule (mère de Jeanne Decamps)",
    "Mère de Jeanne Decamps · Dates inconnues (souche)",
    facts=["Fiche propre oc=1 de Jeanne Decamps lue §151 (défaut = homonyme †<1697 × Gérard Gosset ?1629-1709, enfants Claude 1669 et François ?1678-1724 : écartée) : aucune section Parents affichée (union avec Louis Crimont, †<1693) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §151)."],
    cls="mention",
    pdoc=doc("decamps","jeanne",1))
add("pere-inconnu-vincent-dubois-1640", 13, "malet", "Père inconnu",
    "Undécaïeul (père de Vincent Dubois)",
    "Père de Vincent Dubois · Identité inconnue (souche)",
    facts=["Fiche propre de Vincent Dubois lue §151 : aucune section Parents affichée (union avec Marie Delattre ; décès 20/04/1693 Courcelles sourcé au registre AD80) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §151)."],
    cls="mention",
    pdoc=doc("dubois","vincent"))
add("mere-inconnue-vincent-dubois-1640", 13, "malet", "Mère inconnue",
    "Undécaïeule (mère de Vincent Dubois)",
    "Mère de Vincent Dubois · Dates inconnues (souche)",
    facts=["Fiche propre de Vincent Dubois lue §151 : aucune section Parents affichée (union avec Marie Delattre ; décès 20/04/1693 Courcelles sourcé au registre AD80) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §151)."],
    cls="mention",
    pdoc=doc("dubois","vincent"))
add("pere-inconnu-marie-delattre-dubois", 13, "malet", "Père inconnu",
    "Undécaïeul (père de Marie Delattre)",
    "Père de Marie Delattre · Identité inconnue (souche)",
    facts=["Fiche propre de Marie Delattre lue §151 : aucune section Parents affichée (union avec Vincent Dubois ; marraine en 1668) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §151)."],
    cls="mention",
    pdoc=doc("delattre","marie"))
add("mere-inconnue-marie-delattre-dubois", 13, "malet", "Mère inconnue",
    "Undécaïeule (mère de Marie Delattre)",
    "Mère de Marie Delattre · Dates inconnues (souche)",
    facts=["Fiche propre de Marie Delattre lue §151 : aucune section Parents affichée (union avec Vincent Dubois ; marraine en 1668) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §151)."],
    cls="mention",
    pdoc=doc("delattre","marie"))
add("pere-inconnu-anthoine-boulanger-1640", 13, "malet", "Père inconnu",
    "Undécaïeul (père de Anthoine Boulanger)",
    "Père de Anthoine Boulanger · Identité inconnue (souche)",
    facts=["Fiche propre d'Anthoine Boulanger lue §151 : aucune section Parents affichée (union avec Marie Petit ; parrain 1679/1680, « de la mariée, son père » en 1699) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §151)."],
    cls="mention",
    pdoc=doc("boulanger","anthoine"))
add("mere-inconnue-anthoine-boulanger-1640", 13, "malet", "Mère inconnue",
    "Undécaïeule (mère de Anthoine Boulanger)",
    "Mère de Anthoine Boulanger · Dates inconnues (souche)",
    facts=["Fiche propre d'Anthoine Boulanger lue §151 : aucune section Parents affichée (union avec Marie Petit ; parrain 1679/1680, « de la mariée, son père » en 1699) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §151)."],
    cls="mention",
    pdoc=doc("boulanger","anthoine"))
add("pere-inconnu-marie-petit-boulanger", 13, "malet", "Père inconnu",
    "Undécaïeul (père de Marie Petit)",
    "Père de Marie Petit · Identité inconnue (souche)",
    facts=["Fiche propre oc=1 de Marie Petit lue §151 (défaut = homonyme 1704-1714, fille de Geoffroy Petit × Jacqueline Henry : écartée) : aucune section Parents affichée (union avec Anthoine Boulanger ; marraine 1682/1683) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §151)."],
    cls="mention",
    pdoc=doc("petit","marie",1))
add("mere-inconnue-marie-petit-boulanger", 13, "malet", "Mère inconnue",
    "Undécaïeule (mère de Marie Petit)",
    "Mère de Marie Petit · Dates inconnues (souche)",
    facts=["Fiche propre oc=1 de Marie Petit lue §151 (défaut = homonyme 1704-1714, fille de Geoffroy Petit × Jacqueline Henry : écartée) : aucune section Parents affichée (union avec Anthoine Boulanger ; marraine 1682/1683) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §151)."],
    cls="mention",
    pdoc=doc("petit","marie",1))
add("pere-inconnu-adrien-robaut-1620", 13, "malet", "Père inconnu",
    "Undécaïeul (père de Adrien Robaut)",
    "Père de Adrien Robaut · Identité inconnue (souche)",
    facts=["Fiche propre d'Adrien Robaut lue §151 : aucune section Parents affichée (union avec Marie ??ROHAUT ; « du marié, son père » au mariage de Pierre Rohaut en 1701 ; enfants portés Louis ca1650, Pierre ca1653 et Françoise ca1688, cette dernière incompatible avec sa naissance ca1620 — anomalie conservée) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §151)."],
    cls="mention",
    pdoc=doc("robaut","adrien"))
add("mere-inconnue-adrien-robaut-1620", 13, "malet", "Mère inconnue",
    "Undécaïeule (mère de Adrien Robaut)",
    "Mère de Adrien Robaut · Dates inconnues (souche)",
    facts=["Fiche propre d'Adrien Robaut lue §151 : aucune section Parents affichée (union avec Marie ??ROHAUT ; « du marié, son père » au mariage de Pierre Rohaut en 1701 ; enfants portés Louis ca1650, Pierre ca1653 et Françoise ca1688, cette dernière incompatible avec sa naissance ca1620 — anomalie conservée) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §151)."],
    cls="mention",
    pdoc=doc("robaut","adrien"))
add("pere-inconnu-marie-rohaut-louis", 13, "malet", "Père inconnu",
    "Undécaïeul (père de Marie ??Robaut)",
    "Père de Marie ??Robaut · Identité inconnue (souche)",
    facts=["Fiche propre de Marie ??ROHAUT lue §151 via la variante rohaut&p=marie (robaut&p=marie = carte fautive ca1680 × Charles Leroy : écartée) : aucune section Parents affichée (union avec Adrien Robaut ; décès 30/03/1702 Courcelles sourcé au registre AD80) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §151)."],
    cls="mention",
    pdoc=doc("rohaut","marie"))
add("mere-inconnue-marie-rohaut-louis", 13, "malet", "Mère inconnue",
    "Undécaïeule (mère de Marie ??Robaut)",
    "Mère de Marie ??Robaut · Dates inconnues (souche)",
    facts=["Fiche propre de Marie ??ROHAUT lue §151 via la variante rohaut&p=marie (robaut&p=marie = carte fautive ca1680 × Charles Leroy : écartée) : aucune section Parents affichée (union avec Adrien Robaut ; décès 30/03/1702 Courcelles sourcé au registre AD80) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §151)."],
    cls="mention",
    pdoc=doc("rohaut","marie"))

# ---------- §152 : génération 12 guery génération 13 — 16 nommés, 3 mixtes, 1 placeholders, 8 souches ----------
add("jean-guery-pere", 13, "guery", "Jean Guéry",
    "Undécaïeul (père de Louis Guéry)",
    "Dates inconnues · Époux de Prudente Longchamps",
    facts=["Fiche propre de Louis Guéry lue §152 : section Parents. Louis (07/10/1663 Robert-Espagne – 23/04/1722 Combles) × Françoise Martel le 24/06/1691 ; prénom du fils noté « Jean » sur l'acte de mariage de son fils Jean en 1723 (note de la fiche source). Source : arbre jacquesmarly (vérifié fiche par fiche §152)."],
    pdoc=doc("guery","louis"))
add("prudente-longchamps", 13, "guery", "Prudente Longchamps",
    "Undécaïeule (mère de Louis Guéry)",
    "Dates inconnues · Épouse de Jean Guéry",
    facts=["Fiche propre de Louis Guéry lue §152 : section Parents. Louis (07/10/1663 Robert-Espagne – 23/04/1722 Combles) × Françoise Martel le 24/06/1691 ; prénom du fils noté « Jean » sur l'acte de mariage de son fils Jean en 1723 (note de la fiche source). Source : arbre jacquesmarly (vérifié fiche par fiche §152)."],
    pdoc=doc("guery","louis"))
add("claude-lancelot", 13, "guery", "Claude Lancelot",
    "Undécaïeul (père de Janne Lancelot)",
    "1620 Combles-en-Barrois – 30/11/1682 Combles-en-Barrois · Époux de Claudine Thirion",
    facts=["Fiche propre de Janne Lancelot lue §152 : section Parents. Janne × Jean Arnould le 28/01/1681 à Combles ; son père Claude y est témoin (« père de la dite Jeanne ») et ses frères Claude et Nicolas Arnould témoins du marié. Source : arbre jacquesmarly (vérifié fiche par fiche §152)."],
    pdoc=doc("lancelot","janne"))
add("claudine-thirion-lancelot", 13, "guery", "Claudine Thirion",
    "Undécaïeule (mère de Janne Lancelot)",
    "1635 Brillon-en-Barrois – 1682 Brillon-en-Barrois · Épouse de Claude Lancelot",
    facts=["Fiche propre de Janne Lancelot lue §152 : section Parents. Janne × Jean Arnould le 28/01/1681 à Combles ; son père Claude y est témoin (« père de la dite Jeanne ») et ses frères Claude et Nicolas Arnould témoins du marié. Source : arbre jacquesmarly (vérifié fiche par fiche §152)."],
    pdoc=doc("lancelot","janne"))
add("henry-thirion-pere", 13, "guery", "Henry Thirion",
    "Undécaïeul (père de Henry Thirion)",
    "avant 1642 Brillon-en-Barrois – avant 1682 Trémont-sur-Saulx · Époux de Barbe Heuillon",
    facts=["Fiche propre d'Henry Thirion lue §152 : section Parents. Père et fils homonymes : cartes distinctes (le père <1642–<1682, le fils vers 1660–1710 × Anne Granpierre en 1684). Source : arbre jacquesmarly (vérifié fiche par fiche §152)."],
    pdoc=doc("thirion","henry"))
add("barbe-heuillon", 13, "guery", "Barbe Heuillon",
    "Undécaïeule (mère de Henry Thirion)",
    "avant 1647 Brillon-en-Barrois – 30/10/1692 Brillon-en-Barrois · Épouse de Henry Thirion",
    facts=["Fiche propre d'Henry Thirion lue §152 : section Parents. Père et fils homonymes : cartes distinctes (le père <1642–<1682, le fils vers 1660–1710 × Anne Granpierre en 1684). Source : arbre jacquesmarly (vérifié fiche par fiche §152)."],
    pdoc=doc("thirion","henry"))
add("edmond-granpierre", 13, "guery", "Edmond Granpierre",
    "Undécaïeul (père de Anne Granpierre)",
    "† avant 1682 · Époux de Marguerite Allier",
    facts=["Fiche propre d'Anne Granpierre lue §152 : section Parents. Anne (06/11/1657 Ville-sur-Saulx – 07/09/1727 Ville-sur-Saulx) × Henry Thirion en 1684. Source : arbre jacquesmarly (vérifié fiche par fiche §152)."],
    pdoc=doc("granpierre","anne"))
add("marguerite-allier", 13, "guery", "Marguerite Allier",
    "Undécaïeule (mère de Anne Granpierre)",
    "Dates inconnues · Épouse d'Edmond Granpierre",
    facts=["Fiche propre d'Anne Granpierre lue §152 : section Parents. Anne (06/11/1657 Ville-sur-Saulx – 07/09/1727 Ville-sur-Saulx) × Henry Thirion en 1684. Source : arbre jacquesmarly (vérifié fiche par fiche §152)."],
    pdoc=doc("granpierre","anne"))
add("nicolas-marson-sommelonne", 13, "guery", "Nicolas Marson",
    "Undécaïeul (père de Ignace Marson)",
    "Sommelonne · date unique portée 30/10/1669 (voir note) · Époux d'Ane Joanes",
    facts=["Fiche propre d'Ignace Marson lue §152 : section Parents. Ignace (vers 1660 – 02/03/1724 Sommelonne) × Anne Martin en 1682. Anomalie conservée : la fiche ne porte qu'une date pour Nicolas Marson (30/10/1669 Sommelonne), non qualifiée — lue naissance elle serait impossible (fils vers 1660), donc présentée sans qualificatif. Source : arbre jacquesmarly (vérifié fiche par fiche §152)."],
    pdoc=doc("marson","ignace"))
add("ane-joanes", 13, "guery", "Ane Joanes",
    "Undécaïeule (mère de Ignace Marson)",
    "Dates inconnues · Épouse de Nicolas Marson",
    facts=["Fiche propre d'Ignace Marson lue §152 : section Parents. Ignace (vers 1660 – 02/03/1724 Sommelonne) × Anne Martin en 1682. Anomalie conservée : la fiche ne porte qu'une date pour Nicolas Marson (30/10/1669 Sommelonne), non qualifiée — lue naissance elle serait impossible (fils vers 1660), donc présentée sans qualificatif. Source : arbre jacquesmarly (vérifié fiche par fiche §152)."],
    pdoc=doc("marson","ignace"))
add("jean-martin-sommelonne", 13, "guery", "Jean Martin",
    "Undécaïeul (père de Anne Martin)",
    "avant 1649 Sommelonne · dates source incohérentes · Époux d'Anne Barbier",
    facts=["Fiche propre d'Anne Martin lue §152 : section Parents avec dates incohérentes dans la source (père porté †13/09/1843 à Bouy, mère portée °26/07/1765 alors que la fille est née vers 1660 — signalé par Geneanet) : seuls les noms sont repris. Anne (vers 1660 – 06/12/1727 Sommelonne) × Ignace Marson en 1682. Source : arbre jacquesmarly (vérifié fiche par fiche §152)."],
    pdoc=doc("martin","anne"))
add("anne-barbier-martin", 13, "guery", "Anne Barbier",
    "Undécaïeule (mère de Anne Martin)",
    "Dates source incohérentes (voir note) · Épouse de Jean Martin",
    facts=["Fiche propre d'Anne Martin lue §152 : section Parents avec dates incohérentes dans la source (père porté †13/09/1843 à Bouy, mère portée °26/07/1765 alors que la fille est née vers 1660 — signalé par Geneanet) : seuls les noms sont repris. Anne (vers 1660 – 06/12/1727 Sommelonne) × Ignace Marson en 1682. Source : arbre jacquesmarly (vérifié fiche par fiche §152)."],
    pdoc=doc("martin","anne"))
add("jean-claude-1639", 13, "guery", "Jean Claude",
    "Undécaïeul (père de Laurent Claude)",
    "avant 1639 – 28/01/1688 Combles-en-Barrois · Époux d'Anne Chateaux",
    facts=["Fiche propre de Laurent Claude lue §152 : section Parents. Laurent (vers 1643 – 05/05/1719 Combles) × Marguerite Martel le 13/06/1684 ; son père Jean y est témoin (« père du marié »). Source : arbre jacquesmarly (vérifié fiche par fiche §152)."],
    pdoc=doc("claude","laurent"))
add("anne-chateaux", 13, "guery", "Anne Chateaux",
    "Undécaïeule (mère de Laurent Claude)",
    "avant 1644 · Épouse de Jean Claude",
    facts=["Fiche propre de Laurent Claude lue §152 : section Parents. Laurent (vers 1643 – 05/05/1719 Combles) × Marguerite Martel le 13/06/1684 ; son père Jean y est témoin (« père du marié »). Source : arbre jacquesmarly (vérifié fiche par fiche §152)."],
    pdoc=doc("claude","laurent"))
add("andre-martel", 13, "guery", "André Martel",
    "Undécaïeul (père de Marguerite Martel)",
    "avant 1684 · Époux de Didiere P.",
    facts=["Fiche propre de Marguerite Martel lue §152 : section Parents (mère portée « Didiere P. », patronyme réduit à l'initiale dans la source, repris tel quel). Marguerite (vers 1660) × Laurent Claude en 1684, puis Jean Picard en 1728. Anomalie signalée : au mariage de 1684, Claude Martel est témoin « grand père de la mariée », ce qui contredit André Martel comme père — section Parents suivie, contradiction conservée. Source : arbre jacquesmarly (vérifié fiche par fiche §152)."],
    pdoc=doc("martel","marguerite"))
add("didiere-p", 13, "guery", "Didiere P.",
    "Undécaïeule (mère de Marguerite Martel)",
    "Initiale « P. » dans la fiche source · Épouse d'André Martel",
    facts=["Fiche propre de Marguerite Martel lue §152 : section Parents (mère portée « Didiere P. », patronyme réduit à l'initiale dans la source, repris tel quel). Marguerite (vers 1660) × Laurent Claude en 1684, puis Jean Picard en 1728. Anomalie signalée : au mariage de 1684, Claude Martel est témoin « grand père de la mariée », ce qui contredit André Martel comme père — section Parents suivie, contradiction conservée. Source : arbre jacquesmarly (vérifié fiche par fiche §152)."],
    pdoc=doc("martel","marguerite"))
add("nicolas-thirion-1643", 13, "guery", "Nicolas Thirion",
    "Undécaïeul (père de Claude Thirion)",
    "vers 1643 Brillon-en-Barrois – 12/10/1703 Brillon-en-Barrois · Époux de Marguerite Oudinot",
    facts=["Fiche propre de Claude Thirion lue §152 : section Parents. Claude (bapt. 10/09/1663 Brillon – 28/03/1737 Combles) × Jeanne Martel en 1684. Source : arbre jacquesmarly (vérifié fiche par fiche §152)."],
    pdoc=doc("thirion","claude"))
add("marguerite-oudinot", 13, "guery", "Marguerite Oudinot",
    "Undécaïeule (mère de Claude Thirion)",
    "vers 1643 Brillon-en-Barrois – vers 1671 Combles-en-Barrois · Épouse de Nicolas Thirion",
    facts=["Fiche propre de Claude Thirion lue §152 : section Parents. Claude (bapt. 10/09/1663 Brillon – 28/03/1737 Combles) × Jeanne Martel en 1684. Source : arbre jacquesmarly (vérifié fiche par fiche §152)."],
    pdoc=doc("thirion","claude"))
add("claude-demange-pere", 13, "guery", "Claude Demange",
    "Undécaïeul (père de François Demange)",
    "avant 1655 · Époux de Marie Leroux",
    facts=["Fiche propre de François Demange lue §152 : section Parents. François (19/05/1673 Trémont-sur-Saulx – 05/05/1711 Combles) × Marguerite Arnould en 1701. Source : arbre jacquesmarly (vérifié fiche par fiche §152)."],
    pdoc=doc("demange","francois"))
add("marie-leroux", 13, "guery", "Marie Leroux",
    "Undécaïeule (mère de François Demange)",
    "avant 1660 · Épouse de Claude Demange",
    facts=["Fiche propre de François Demange lue §152 : section Parents. François (19/05/1673 Trémont-sur-Saulx – 05/05/1711 Combles) × Marguerite Arnould en 1701. Source : arbre jacquesmarly (vérifié fiche par fiche §152)."],
    pdoc=doc("demange","francois"))
add("francois-maillard-1610", 13, "guery", "François Maillard",
    "Undécaïeul (père de Nicole Maillard)",
    "1610 Laimont – 04/06/1672 Laimont · Époux de l'épouse « Indetermine »",
    facts=["Fiche propre de Nicole Maillard lue §152 : section Parents mixte (mère = placeholder « Indetermine (Maillard François) YI - SOSA » repris tel quel en carte « mention »). Nicole (vers 1649) × Pierre Michaux en 1664 ; François Maillard est le grand-père maternel déjà signalé au bandeau de Jean Michaux (§139). Source : arbre jacquesmarly (vérifié fiche par fiche §152)."],
    pdoc=doc("maillard","nicole"))
add("mere-inconnue-nicole-maillard", 13, "guery", "Indetermine (Maillard François) YI - SOSA",
    "Undécaïeule (mère de Nicole Maillard)",
    "1615 Laimont · nom porté tel quel dans la fiche source (souche)",
    facts=["Fiche propre de Nicole Maillard lue §152 : section Parents mixte (mère = placeholder « Indetermine (Maillard François) YI - SOSA » repris tel quel en carte « mention »). Nicole (vers 1649) × Pierre Michaux en 1664 ; François Maillard est le grand-père maternel déjà signalé au bandeau de Jean Michaux (§139). Source : arbre jacquesmarly (vérifié fiche par fiche §152)."],
    cls="mention",
    pdoc=doc("maillard","nicole"))
add("nicolas-porson", 13, "guery", "Nicolas Porson",
    "Undécaïeul (père de Claude Porson)",
    "avant 1611 – 11/07/1647 Combles-en-Barrois · Époux d'Anne Martel",
    facts=["Fiche propre de Claude Porson lue §152 : section Parents. Claude (vers 1631 Combles – 07/09/1696 Combles) × Françoise Robinot en 1654. Source : arbre jacquesmarly (vérifié fiche par fiche §152)."],
    pdoc=doc("porson","claude"))
add("anne-martel-porson", 13, "guery", "Anne Martel",
    "Undécaïeule (mère de Claude Porson)",
    "avant 1616 – 05/02/1653 Combles-en-Barrois · Épouse de Nicolas Porson",
    facts=["Fiche propre de Claude Porson lue §152 : section Parents. Claude (vers 1631 Combles – 07/09/1696 Combles) × Françoise Robinot en 1654. Source : arbre jacquesmarly (vérifié fiche par fiche §152)."],
    pdoc=doc("porson","claude"))
add("francois-robinot", 13, "guery", "François Robinot",
    "Undécaïeul (père de Françoise Robinot)",
    "Dates inconnues · Époux de Morisotte Maginot",
    facts=["Fiche propre de Françoise Robinot lue §152 : section Parents sans dates pour les deux parents. Françoise (04/11/1632 Bar-le-Duc – 03/10/1685 Combles) × Claude Porson en 1654. Source : arbre jacquesmarly (vérifié fiche par fiche §152)."],
    pdoc=doc("robinot","francoise"))
add("morisotte-maginot", 13, "guery", "Morisotte Maginot",
    "Undécaïeule (mère de Françoise Robinot)",
    "Dates inconnues · Épouse de François Robinot",
    facts=["Fiche propre de Françoise Robinot lue §152 : section Parents sans dates pour les deux parents. Françoise (04/11/1632 Bar-le-Duc – 03/10/1685 Combles) × Claude Porson en 1654. Source : arbre jacquesmarly (vérifié fiche par fiche §152)."],
    pdoc=doc("robinot","francoise"))
add("claude-derosne-1612", 13, "guery", "Claude Derosne",
    "Undécaïeul (père de Lucie Derosne)",
    "vers 1612 Combles-en-Barrois – 31/05/1667 Combles-en-Barrois · Époux de Sébastienne Lamoussotte",
    facts=["Fiche propre de Lucie Derosne lue §152 : section Parents. Lucie (1611 – 19/05/1708 Bar-le-Duc) × Claude Arnould avant 1648. Anomalie conservée : dates impossibles dans la source (père porté vers 1612 pour une fille née en 1611 — signalé par Geneanet). Ce Claude Derosne (1612–1667 × Sébastienne Lamoussotte) est tenu distinct de Claude Derosne père (<1627–1679 × Catherine Milot) déjà en arbre : confusion possible dans la source, fusion non posée. Source : arbre jacquesmarly (vérifié fiche par fiche §152)."],
    pdoc=doc("derosne","lucie"))
add("sebastienne-lamoussotte", 13, "guery", "Sébastienne Lamoussotte",
    "Undécaïeule (mère de Lucie Derosne)",
    "avant 1596 Combles-en-Barrois – 09/04/1657 Combles-en-Barrois · Épouse de Claude Derosne",
    facts=["Fiche propre de Lucie Derosne lue §152 : section Parents. Lucie (1611 – 19/05/1708 Bar-le-Duc) × Claude Arnould avant 1648. Anomalie conservée : dates impossibles dans la source (père porté vers 1612 pour une fille née en 1611 — signalé par Geneanet). Ce Claude Derosne (1612–1667 × Sébastienne Lamoussotte) est tenu distinct de Claude Derosne père (<1627–1679 × Catherine Milot) déjà en arbre : confusion possible dans la source, fusion non posée. Source : arbre jacquesmarly (vérifié fiche par fiche §152)."],
    pdoc=doc("derosne","lucie"))
add("jean-derosne-lannoy", 13, "guery", "Jean Derosne",
    "Undécaïeul (père de Claude Derosne)",
    "Dates inconnues · Époux de Barbe Lannoy",
    facts=["Fiche propre oc=1 de Claude Derosne lue §152 (défaut = fils homonyme 1665–1703 × Barbe Cousin : écarté) : section Parents sans dates. Claude (<1627 – 10/08/1679 Combles) × Catherine Milot vers 1646 ; père de Claude Derosne 1665. Source : arbre jacquesmarly (vérifié fiche par fiche §152)."],
    pdoc=doc("derosne","claude",1))
add("barbe-lannoy", 13, "guery", "Barbe Lannoy",
    "Undécaïeule (mère de Claude Derosne)",
    "Dates inconnues · Épouse de Jean Derosne",
    facts=["Fiche propre oc=1 de Claude Derosne lue §152 (défaut = fils homonyme 1665–1703 × Barbe Cousin : écarté) : section Parents sans dates. Claude (<1627 – 10/08/1679 Combles) × Catherine Milot vers 1646 ; père de Claude Derosne 1665. Source : arbre jacquesmarly (vérifié fiche par fiche §152)."],
    pdoc=doc("derosne","claude",1))
add("alexandre-cousin", 13, "guery", "Alexandre Cousin",
    "Undécaïeul (père de Antoine Cousin)",
    "vers 1616 – 31/10/1691 Combles-en-Barrois · Époux de Chatrine Michaux",
    facts=["Fiche propre d'Antoine Cousin lue §152 : section Parents (mère portée « Chatrine MICHAUX? » avec point d'interrogation dans la source, repris tel quel). Antoine (<1653 – 26/04/1688 Combles) × Jeanne Martel le 18/01/1667. Source : arbre jacquesmarly (vérifié fiche par fiche §152)."],
    pdoc=doc("cousin","antoine"))
add("chatrine-michaux", 13, "guery", "Chatrine Michaux?",
    "Undécaïeule (mère de Antoine Cousin)",
    "avant 1639 – avant 1667 · Épouse d'Alexandre Cousin",
    facts=["Fiche propre d'Antoine Cousin lue §152 : section Parents (mère portée « Chatrine MICHAUX? » avec point d'interrogation dans la source, repris tel quel). Antoine (<1653 – 26/04/1688 Combles) × Jeanne Martel le 18/01/1667. Source : arbre jacquesmarly (vérifié fiche par fiche §152)."],
    pdoc=doc("cousin","antoine"))
add("matthias-martel", 13, "guery", "Matthias Martel",
    "Undécaïeul (père de Jeanne Martel)",
    "Dates inconnues · Époux de Barbe Toussaint",
    facts=["Fiche propre oc=1 de Jeanne Martel lue §152 (défaut = homonyme 1656–1731 × Claude Thirion : écartée) : section Parents sans dates. Jeanne (<1653 – >1667) × Antoine Cousin en 1667. Source : arbre jacquesmarly (vérifié fiche par fiche §152)."],
    pdoc=doc("martel","jeanne",1))
add("barbe-toussaint", 13, "guery", "Barbe Toussaint",
    "Undécaïeule (mère de Jeanne Martel)",
    "Dates inconnues · Épouse de Matthias Martel",
    facts=["Fiche propre oc=1 de Jeanne Martel lue §152 (défaut = homonyme 1656–1731 × Claude Thirion : écartée) : section Parents sans dates. Jeanne (<1653 – >1667) × Antoine Cousin en 1667. Source : arbre jacquesmarly (vérifié fiche par fiche §152)."],
    pdoc=doc("martel","jeanne",1))
add("nicolas-michaux-1620", 13, "guery", "Nicolas Michaux",
    "Undécaïeul (père de Pierre Michaux)",
    "05/10/1620 Fains-les-Sources · Époux de « X ?? »",
    facts=["Fiche propre de Pierre Michaux lue §152 : section Parents mixte (mère « X ?? » reprise telle quelle en carte « mention »). Pierre (04/08/1645 Laimont) × Nicole Maillard en 1664 ; Nicolas Michaux est le grand-père paternel déjà signalé au bandeau de Jean Michaux (§139). Source : arbre jacquesmarly (vérifié fiche par fiche §152)."],
    pdoc=doc("michaux","pierre"))
add("x-michaux-pierre", 13, "guery", "X ??",
    "Undécaïeule (mère de Pierre Michaux)",
    "Nom porté tel quel dans la fiche source (souche)",
    facts=["Fiche propre de Pierre Michaux lue §152 : section Parents mixte (mère « X ?? » reprise telle quelle en carte « mention »). Pierre (04/08/1645 Laimont) × Nicole Maillard en 1664 ; Nicolas Michaux est le grand-père paternel déjà signalé au bandeau de Jean Michaux (§139). Source : arbre jacquesmarly (vérifié fiche par fiche §152)."],
    cls="mention",
    pdoc=doc("michaux","pierre"))
add("girard-barnabe", 13, "guery", "Girard Barnabé",
    "Undécaïeul (père de Nicolas Barnabé)",
    "vers 1604 Laimont · Époux de l'épouse « Indetermine »",
    facts=["Fiche propre de Nicolas Barnabé lue §152 : section Parents mixte (mère = placeholder « Indetermine (Barnabe Girard) YI - SOSA » repris tel quel en carte « mention »). Nicolas (16/11/1637 Laimont – 26/01/1682 Laimont) × Claudine Barnabé en 1666. Source : arbre jacquesmarly (vérifié fiche par fiche §152)."],
    pdoc=doc("barnabe","nicolas"))
add("mere-inconnue-nicolas-barnabe", 13, "guery", "Indetermine (Barnabe Girard) YI - SOSA",
    "Undécaïeule (mère de Nicolas Barnabé)",
    "1609 Laimont · nom porté tel quel dans la fiche source (souche)",
    facts=["Fiche propre de Nicolas Barnabé lue §152 : section Parents mixte (mère = placeholder « Indetermine (Barnabe Girard) YI - SOSA » repris tel quel en carte « mention »). Nicolas (16/11/1637 Laimont – 26/01/1682 Laimont) × Claudine Barnabé en 1666. Source : arbre jacquesmarly (vérifié fiche par fiche §152)."],
    cls="mention",
    pdoc=doc("barnabe","nicolas"))
add("x-arnould-claude", 13, "guery", "X Arnould",
    "Undécaïeul (père de Claude Arnould)",
    "Nom porté tel quel dans la fiche source (souche)",
    facts=["Fiche propre oc=1 de Claude Arnould lue §152 (défaut = homonyme de Malancourt × Marie Regnauld : écarté) : section Parents à placeholders (« X ARNOULD × ? ? ») reprise telle quelle en cartes « mention ». Claude (vers 1623 Combles – 06/05/1662 Combles) × Lucie Derosne avant 1648. Source : arbre jacquesmarly (vérifié fiche par fiche §152)."],
    cls="mention",
    pdoc=doc("arnould","claude",1))
add("mere-inconnue-claude-arnould", 13, "guery", "? ?",
    "Undécaïeule (mère de Claude Arnould)",
    "« ? ? » dans la fiche source (souche)",
    facts=["Fiche propre oc=1 de Claude Arnould lue §152 (défaut = homonyme de Malancourt × Marie Regnauld : écarté) : section Parents à placeholders (« X ARNOULD × ? ? ») reprise telle quelle en cartes « mention ». Claude (vers 1623 Combles – 06/05/1662 Combles) × Lucie Derosne avant 1648. Source : arbre jacquesmarly (vérifié fiche par fiche §152)."],
    cls="mention",
    pdoc=doc("arnould","claude",1))
add("pere-inconnu-claude-haudot-1660", 13, "guery", "Père inconnu",
    "Undécaïeul (père de Claude Haudot)",
    "Père de Claude Haudot · Identité inconnue (souche)",
    facts=["Fiche propre de Claude Haudot lue §152 : aucune section Parents affichée (union avec Marguerite Collinet, †<1730 ; témoin « oncle du défunt » en 1768 alors qu'il est †<1730 — anomalie déjà signalée §139) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §152)."],
    cls="mention",
    pdoc=doc("haudot","claude"))
add("mere-inconnue-claude-haudot-1660", 13, "guery", "Mère inconnue",
    "Undécaïeule (mère de Claude Haudot)",
    "Mère de Claude Haudot · Dates inconnues (souche)",
    facts=["Fiche propre de Claude Haudot lue §152 : aucune section Parents affichée (union avec Marguerite Collinet, †<1730 ; témoin « oncle du défunt » en 1768 alors qu'il est †<1730 — anomalie déjà signalée §139) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §152)."],
    cls="mention",
    pdoc=doc("haudot","claude"))
add("pere-inconnu-marguerite-collinet", 13, "guery", "Père inconnu",
    "Undécaïeul (père de Marguerite Collinet)",
    "Père de Marguerite Collinet · Identité inconnue (souche)",
    facts=["Fiche propre de Marguerite Collinet lue §152 : aucune section Parents affichée (union avec Claude Haudot, puis veuve remariée à Jean Picard avant 1727) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §152)."],
    cls="mention",
    pdoc=doc("collinet","marguerite"))
add("mere-inconnue-marguerite-collinet", 13, "guery", "Mère inconnue",
    "Undécaïeule (mère de Marguerite Collinet)",
    "Mère de Marguerite Collinet · Dates inconnues (souche)",
    facts=["Fiche propre de Marguerite Collinet lue §152 : aucune section Parents affichée (union avec Claude Haudot, puis veuve remariée à Jean Picard avant 1727) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §152)."],
    cls="mention",
    pdoc=doc("collinet","marguerite"))
add("pere-inconnu-catherine-milot", 13, "guery", "Père inconnu",
    "Undécaïeul (père de Catherine Milot)",
    "Père de Catherine Milot · Identité inconnue (souche)",
    facts=["Fiche propre de Catherine Milot lue §152 : aucune section Parents affichée (union avec Claude Derosne père vers 1646 ; la source signale deux fils Jean et Nicolas tous deux portés en 1669, écart trop court) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §152)."],
    cls="mention",
    pdoc=doc("milot","catherine"))
add("mere-inconnue-catherine-milot", 13, "guery", "Mère inconnue",
    "Undécaïeule (mère de Catherine Milot)",
    "Mère de Catherine Milot · Dates inconnues (souche)",
    facts=["Fiche propre de Catherine Milot lue §152 : aucune section Parents affichée (union avec Claude Derosne père vers 1646 ; la source signale deux fils Jean et Nicolas tous deux portés en 1669, écart trop court) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §152)."],
    cls="mention",
    pdoc=doc("milot","catherine"))
add("pere-inconnu-claudine-barnabe", 13, "guery", "Père inconnu",
    "Undécaïeul (père de Claudine Barnabé)",
    "Père de Claudine Barnabé · Identité inconnue (souche)",
    facts=["Fiche propre de Claudine Barnabé lue §152 : aucune section Parents affichée (union en 1666 avec Nicolas Barnabé, même patronyme) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §152)."],
    cls="mention",
    pdoc=doc("barnabe","claudine"))
add("mere-inconnue-claudine-barnabe", 13, "guery", "Mère inconnue",
    "Undécaïeule (mère de Claudine Barnabé)",
    "Mère de Claudine Barnabé · Dates inconnues (souche)",
    facts=["Fiche propre de Claudine Barnabé lue §152 : aucune section Parents affichée (union en 1666 avec Nicolas Barnabé, même patronyme) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §152)."],
    cls="mention",
    pdoc=doc("barnabe","claudine"))
add("pere-inconnu-jean-jussy", 13, "guery", "Père inconnu",
    "Undécaïeul (père de Jean Jussy)",
    "Père de Jean Jussy · Identité inconnue (souche)",
    facts=["Fiche propre oc=1 de Jean Jussy lue §152 (défaut = homonyme ca1676–1740 × Lucie Arnoul : écarté ; résidence Robert-Espagne, union avec Claudine CL…, père de Claude Jussy vers 1654) : aucune section Parents affichée : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §152)."],
    cls="mention",
    pdoc=doc("jussy","jean",1))
add("mere-inconnue-jean-jussy", 13, "guery", "Mère inconnue",
    "Undécaïeule (mère de Jean Jussy)",
    "Mère de Jean Jussy · Dates inconnues (souche)",
    facts=["Fiche propre oc=1 de Jean Jussy lue §152 (défaut = homonyme ca1676–1740 × Lucie Arnoul : écarté ; résidence Robert-Espagne, union avec Claudine CL…, père de Claude Jussy vers 1654) : aucune section Parents affichée : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §152)."],
    cls="mention",
    pdoc=doc("jussy","jean",1))
add("pere-inconnu-claudine-cl", 13, "guery", "Père inconnu",
    "Undécaïeul (père de Claudine « CL… »)",
    "Père de Claudine « CL… » · Identité inconnue (souche)",
    facts=["Fiche propre de Claudine CL… lue §152 via le patronyme tronqué source (n=cl...) : aucune section Parents affichée (union avec Jean Jussy, mère de Claude Jussy vers 1654) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §152)."],
    cls="mention",
    pdoc=doc("cl...","claudine"))
add("mere-inconnue-claudine-cl", 13, "guery", "Mère inconnue",
    "Undécaïeule (mère de Claudine « CL… »)",
    "Mère de Claudine « CL… » · Dates inconnues (souche)",
    facts=["Fiche propre de Claudine CL… lue §152 via le patronyme tronqué source (n=cl...) : aucune section Parents affichée (union avec Jean Jussy, mère de Claude Jussy vers 1654) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §152)."],
    cls="mention",
    pdoc=doc("cl...","claudine"))
add("pere-inconnu-claude-huvat", 13, "guery", "Père inconnu",
    "Undécaïeul (père de Claude Huvat)",
    "Père de Claude Huvat · Identité inconnue (souche)",
    facts=["Fiche propre de Claude Huvat lue §152 : aucune section Parents affichée (union avec Margueritte Derosne ; « père » aux témoins du mariage de sa fille Marguerite Marie en 1689) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §152)."],
    cls="mention",
    pdoc=doc("huvat","claude"))
add("mere-inconnue-claude-huvat", 13, "guery", "Mère inconnue",
    "Undécaïeule (mère de Claude Huvat)",
    "Mère de Claude Huvat · Dates inconnues (souche)",
    facts=["Fiche propre de Claude Huvat lue §152 : aucune section Parents affichée (union avec Margueritte Derosne ; « père » aux témoins du mariage de sa fille Marguerite Marie en 1689) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §152)."],
    cls="mention",
    pdoc=doc("huvat","claude"))
add("pere-inconnu-margueritte-derosne", 13, "guery", "Père inconnu",
    "Undécaïeul (père de Margueritte Derosne)",
    "Père de Margueritte Derosne · Identité inconnue (souche)",
    facts=["Fiche propre oc=1 de Margueritte Derosne lue §152 (défaut = homonyme 1748, et variante marguerite = homonyme 1724, toutes deux filles de François Derosne × Anne Jussy : écartées) : aucune section Parents affichée (union avec Claude Huvat, enfants 1667–1680) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §152)."],
    cls="mention",
    pdoc=doc("derosne","margueritte",1))
add("mere-inconnue-margueritte-derosne", 13, "guery", "Mère inconnue",
    "Undécaïeule (mère de Margueritte Derosne)",
    "Mère de Margueritte Derosne · Dates inconnues (souche)",
    facts=["Fiche propre oc=1 de Margueritte Derosne lue §152 (défaut = homonyme 1748, et variante marguerite = homonyme 1724, toutes deux filles de François Derosne × Anne Jussy : écartées) : aucune section Parents affichée (union avec Claude Huvat, enfants 1667–1680) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §152)."],
    cls="mention",
    pdoc=doc("derosne","margueritte",1))

# ---------- §153 : génération 12 raulet génération 13 — 8 nommés, 1 mixte, 19 souches ----------
add("pere-inconnu-francois-raulet-pere-1665", 13, "raulet", "Père inconnu",
    "Undécaïeul (père de François Raulet père)",
    "Père de François Raulet père · Identité inconnue (souche)",
    facts=["Fiche propre oc=3 de François Raulet lue §153 (défaut = 1734 × Revigny, oc=1 = 1770, oc=2 = 1768 : fils homonymes écartés) : aucune section Parents affichée (ca1665–06/09/1728 Courouvre, × Marguerite Bisart ; témoin au décès de son père en 1705) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §153)."],
    cls="mention",
    pdoc=doc("raulet","francois",3))
add("mere-inconnue-francois-raulet-pere-1665", 13, "raulet", "Mère inconnue",
    "Undécaïeule (mère de François Raulet père)",
    "Mère de François Raulet père · Dates inconnues (souche)",
    facts=["Fiche propre oc=3 de François Raulet lue §153 (défaut = 1734 × Revigny, oc=1 = 1770, oc=2 = 1768 : fils homonymes écartés) : aucune section Parents affichée (ca1665–06/09/1728 Courouvre, × Marguerite Bisart ; témoin au décès de son père en 1705) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §153)."],
    cls="mention",
    pdoc=doc("raulet","francois",3))
add("pere-inconnu-claudine-colot", 13, "raulet", "Père inconnu",
    "Undécaïeul (père de Claudine Colot)",
    "Père de Claudine Colot · Identité inconnue (souche)",
    facts=["Fiche propre de Claudine Colot lue §153 : aucune section Parents affichée (†<1700, × François Raulet père ; enfants Jean ca1664, François ca1665, Denys ca1667, Gaspard ca1668) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §153)."],
    cls="mention",
    pdoc=doc("colot","claudine"))
add("mere-inconnue-claudine-colot", 13, "raulet", "Mère inconnue",
    "Undécaïeule (mère de Claudine Colot)",
    "Mère de Claudine Colot · Dates inconnues (souche)",
    facts=["Fiche propre de Claudine Colot lue §153 : aucune section Parents affichée (†<1700, × François Raulet père ; enfants Jean ca1664, François ca1665, Denys ca1667, Gaspard ca1668) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §153)."],
    cls="mention",
    pdoc=doc("colot","claudine"))
add("francois-gervaise-1617", 13, "raulet", "François Gervaise",
    "Undécaïeul (père de François Gervaise père)",
    "24/04/1617 Chaumont-sur-Aire – 1676 · Époux de Frémine NX",
    facts=["Fiche propre oc=4 de François Gervaise lue §153 (défaut = 1676 × Ludivine Colson, oc=1 = 1711, oc=2 = 1716, oc=3 = témoin ca1680 : fils homonymes écartés) : section Parents (mère « Frémine NX » reprise telle quelle en carte « mention »). François (†28/02/1720 Chaumont) × Marie Lemosle en 1674 ; note source « Fils de François ». Source : arbre jacquesmarly (vérifié fiche par fiche §153)."],
    pdoc=doc("gervaise","francois",4))
add("fremine-nx", 13, "raulet", "Frémine NX",
    "Undécaïeule (mère de François Gervaise père)",
    "Nom porté tel quel (« NX » = patronyme inconnu) dans la fiche source · Épouse de François Gervaise",
    facts=["Fiche propre oc=4 de François Gervaise lue §153 (défaut = 1676 × Ludivine Colson, oc=1 = 1711, oc=2 = 1716, oc=3 = témoin ca1680 : fils homonymes écartés) : section Parents (mère « Frémine NX » reprise telle quelle en carte « mention »). François (†28/02/1720 Chaumont) × Marie Lemosle en 1674 ; note source « Fils de François ». Source : arbre jacquesmarly (vérifié fiche par fiche §153)."],
    cls="mention",
    pdoc=doc("gervaise","francois",4))
add("nicolas-lemosle-1627", 13, "raulet", "Nicolas Lemosle",
    "Undécaïeul (père de Marie Lemosle)",
    "28/12/1627 Chaumont-sur-Aire – 30/09/1691 · Époux de Marie Psaulme",
    facts=["Fiche propre de Marie Lemosle lue §153 : section Parents. Marie (vers 1655 – 25/08/1721 Chaumont) × François Gervaise père en 1674. Graphie « Psaulme » conservée (≠ Marie Psaume, épouse de Jacques Humblot). Source : arbre jacquesmarly (vérifié fiche par fiche §153)."],
    pdoc=doc("lemosle","marie"))
add("marie-psaulme-lemosle", 13, "raulet", "Marie Psaulme",
    "Undécaïeule (mère de Marie Lemosle)",
    "vers 1635 – 08/10/1691 Chaumont-sur-Aire · Épouse de Nicolas Lemosle",
    facts=["Fiche propre de Marie Lemosle lue §153 : section Parents. Marie (vers 1655 – 25/08/1721 Chaumont) × François Gervaise père en 1674. Graphie « Psaulme » conservée (≠ Marie Psaume, épouse de Jacques Humblot). Source : arbre jacquesmarly (vérifié fiche par fiche §153)."],
    pdoc=doc("lemosle","marie"))
add("pere-inconnu-noel-bardot-pere", 13, "raulet", "Père inconnu",
    "Undécaïeul (père de Noël Bardot père)",
    "Père de Noël Bardot père · Identité inconnue (souche)",
    facts=["Fiche propre oc=1 de Noël Bardot lue §153 (défaut = fils bapt. 08/09/1664 × Marguerite Humbert : écarté comme homonyme) : aucune section Parents affichée (vers 1640, × Gabrielle Estienne ; enfants 1661–1675 dont Noël 1664) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §153)."],
    cls="mention",
    pdoc=doc("bardot","noel",1))
add("mere-inconnue-noel-bardot-pere", 13, "raulet", "Mère inconnue",
    "Undécaïeule (mère de Noël Bardot père)",
    "Mère de Noël Bardot père · Dates inconnues (souche)",
    facts=["Fiche propre oc=1 de Noël Bardot lue §153 (défaut = fils bapt. 08/09/1664 × Marguerite Humbert : écarté comme homonyme) : aucune section Parents affichée (vers 1640, × Gabrielle Estienne ; enfants 1661–1675 dont Noël 1664) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §153)."],
    cls="mention",
    pdoc=doc("bardot","noel",1))
add("pere-inconnu-gabrielle-estienne", 13, "raulet", "Père inconnu",
    "Undécaïeul (père de Gabrielle Estienne)",
    "Père de Gabrielle Estienne · Identité inconnue (souche)",
    facts=["Fiche propre de Gabrielle Estienne lue §153 : aucune section Parents affichée (vers 1640, × Noël Bardot père) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §153)."],
    cls="mention",
    pdoc=doc("estienne","gabrielle"))
add("mere-inconnue-gabrielle-estienne", 13, "raulet", "Mère inconnue",
    "Undécaïeule (mère de Gabrielle Estienne)",
    "Mère de Gabrielle Estienne · Dates inconnues (souche)",
    facts=["Fiche propre de Gabrielle Estienne lue §153 : aucune section Parents affichée (vers 1640, × Noël Bardot père) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §153)."],
    cls="mention",
    pdoc=doc("estienne","gabrielle"))
add("pere-inconnu-hilaire-colson-aine", 13, "raulet", "Père inconnu",
    "Undécaïeul (père de Hilaire Colson « l'Aîné »)",
    "Père de Hilaire Colson « l'Aîné » · Identité inconnue (souche)",
    facts=["Fiche d'Hilaire Colson « l'Aîné » illisible §153 : 5 échecs de lecture (p=hilaire ×2, oc=1, oc=2, oc=3) — souche « inaccessible » comme Louise d'Amade (§149), à ne pas réinterroger sans élément nouveau. Le bandeau des fiches voisines suggère un père « Dormonge ? Colson » (ca1610–1692) et une mère « ?? », non retenus faute de fiche propre lisible. Hilaire (1625–1687) × Magdelaine Parisot en 1670 : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §153)."],
    cls="mention",
    pdoc=doc("colson","hilaire",1))
add("mere-inconnue-hilaire-colson-aine", 13, "raulet", "Mère inconnue",
    "Undécaïeule (mère de Hilaire Colson « l'Aîné »)",
    "Mère de Hilaire Colson « l'Aîné » · Dates inconnues (souche)",
    facts=["Fiche d'Hilaire Colson « l'Aîné » illisible §153 : 5 échecs de lecture (p=hilaire ×2, oc=1, oc=2, oc=3) — souche « inaccessible » comme Louise d'Amade (§149), à ne pas réinterroger sans élément nouveau. Le bandeau des fiches voisines suggère un père « Dormonge ? Colson » (ca1610–1692) et une mère « ?? », non retenus faute de fiche propre lisible. Hilaire (1625–1687) × Magdelaine Parisot en 1670 : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §153)."],
    cls="mention",
    pdoc=doc("colson","hilaire",1))
add("nicolas-parisot-magdelaine", 13, "raulet", "Nicolas Parisot",
    "Undécaïeul (père de Magdelaine Parisot)",
    "Dates inconnues · Époux de Quentine Liébaux",
    facts=["Fiche propre de Magdelaine Parisot lue §153 : section Parents sans dates pour les deux parents. Magdelaine (1651 Longchamps – 04/02/1721) × Hilaire Colson « l'Aîné » en 1670. Source : arbre jacquesmarly (vérifié fiche par fiche §153)."],
    pdoc=doc("parisot","magdelaine"))
add("quentine-liebaux", 13, "raulet", "Quentine Liébaux",
    "Undécaïeule (mère de Magdelaine Parisot)",
    "Dates inconnues · Épouse de Nicolas Parisot",
    facts=["Fiche propre de Magdelaine Parisot lue §153 : section Parents sans dates pour les deux parents. Magdelaine (1651 Longchamps – 04/02/1721) × Hilaire Colson « l'Aîné » en 1670. Source : arbre jacquesmarly (vérifié fiche par fiche §153)."],
    pdoc=doc("parisot","magdelaine"))
add("nicolas-humblot-1611", 13, "raulet", "Nicolas Humblot",
    "Undécaïeul (père de Jacques Humblot)",
    "02/02/1611 Longchamps-sur-Aire – 11/08/1679 · Époux de Catherine Kyrie",
    facts=["Fiche propre oc=2 de Jacques Humblot lue §153 (défaut = homonyme 1742 de Liffol-le-Petit, autre branche ; oc=1 = témoin ca1700 sans Parents : écartés) : section Parents. Jacques (vers 1640 – 31/12/1713) × Marie Psaume en 1649. Anomalie source conservée : mariage porté à 9 ans pour les deux époux (dates ca1640 incohérentes avec 1649). Source : arbre jacquesmarly (vérifié fiche par fiche §153)."],
    pdoc=doc("humblot","jacques",2))
add("catherine-kyrie", 13, "raulet", "Catherine Kyrie",
    "Undécaïeule (mère de Jacques Humblot)",
    "1614 Longchamps-sur-Aire – 12/11/1678 · Épouse de Nicolas Humblot",
    facts=["Fiche propre oc=2 de Jacques Humblot lue §153 (défaut = homonyme 1742 de Liffol-le-Petit, autre branche ; oc=1 = témoin ca1700 sans Parents : écartés) : section Parents. Jacques (vers 1640 – 31/12/1713) × Marie Psaume en 1649. Anomalie source conservée : mariage porté à 9 ans pour les deux époux (dates ca1640 incohérentes avec 1649). Source : arbre jacquesmarly (vérifié fiche par fiche §153)."],
    pdoc=doc("humblot","jacques",2))
add("pere-inconnu-marie-psaume", 13, "raulet", "Père inconnu",
    "Undécaïeul (père de Marie Psaume)",
    "Père de Marie Psaume · Identité inconnue (souche)",
    facts=["Fiche propre de Marie Psaume lue §153 : section Parents affichée mais impossible (père Pierre Psaume porté né vers 1666 et mère Marie Larcher †1751, pour une fille née vers 1640 — incohérences signalées par la source ; lectures oc=1 et oc=2 en échec) : parents non repris, souches des deux côtés, cartes « mention » insérées. Marie (vers 1640 – 23/10/1709) × Jacques Humblot en 1649. Source : arbre jacquesmarly (vérifié fiche par fiche §153)."],
    cls="mention",
    pdoc=doc("psaume","marie"))
add("mere-inconnue-marie-psaume", 13, "raulet", "Mère inconnue",
    "Undécaïeule (mère de Marie Psaume)",
    "Mère de Marie Psaume · Dates inconnues (souche)",
    facts=["Fiche propre de Marie Psaume lue §153 : section Parents affichée mais impossible (père Pierre Psaume porté né vers 1666 et mère Marie Larcher †1751, pour une fille née vers 1640 — incohérences signalées par la source ; lectures oc=1 et oc=2 en échec) : parents non repris, souches des deux côtés, cartes « mention » insérées. Marie (vers 1640 – 23/10/1709) × Jacques Humblot en 1649. Source : arbre jacquesmarly (vérifié fiche par fiche §153)."],
    cls="mention",
    pdoc=doc("psaume","marie"))
add("pere-inconnu-claude-cordier-1640", 13, "raulet", "Père inconnu",
    "Undécaïeul (père de Claude Cordier)",
    "Père de Claude Cordier · Identité inconnue (souche)",
    facts=["Fiche propre de Claude Cordier lue §153 : aucune section Parents affichée (1640 – <1695 Givrauval, × Catherine Saintin en 1665) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §153)."],
    cls="mention",
    pdoc=doc("cordier","claude"))
add("mere-inconnue-claude-cordier-1640", 13, "raulet", "Mère inconnue",
    "Undécaïeule (mère de Claude Cordier)",
    "Mère de Claude Cordier · Dates inconnues (souche)",
    facts=["Fiche propre de Claude Cordier lue §153 : aucune section Parents affichée (1640 – <1695 Givrauval, × Catherine Saintin en 1665) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §153)."],
    cls="mention",
    pdoc=doc("cordier","claude"))
add("pere-inconnu-catherine-saintin", 13, "raulet", "Père inconnu",
    "Undécaïeul (père de Catherine Saintin)",
    "Père de Catherine Saintin · Identité inconnue (souche)",
    facts=["Fiche propre de Catherine Saintin lue §153 : aucune section Parents affichée (1640 Courouvre – 22/01/1699, × Claude Cordier en 1665) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §153)."],
    cls="mention",
    pdoc=doc("saintin","catherine"))
add("mere-inconnue-catherine-saintin", 13, "raulet", "Mère inconnue",
    "Undécaïeule (mère de Catherine Saintin)",
    "Mère de Catherine Saintin · Dates inconnues (souche)",
    facts=["Fiche propre de Catherine Saintin lue §153 : aucune section Parents affichée (1640 Courouvre – 22/01/1699, × Claude Cordier en 1665) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §153)."],
    cls="mention",
    pdoc=doc("saintin","catherine"))
add("pere-inconnu-hubert-herbillon", 13, "raulet", "Père inconnu",
    "Undécaïeul (père de Hubert Herbillon)",
    "Père de Hubert Herbillon · Identité inconnue (souche)",
    facts=["Fiche propre d'Hubert Herbillon lue §153 : aucune section Parents affichée (vers 1620 – 11/12/1705 Rosnes, × Mengeotte Noël vers 1663) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §153)."],
    cls="mention",
    pdoc=doc("herbillon","hubert"))
add("mere-inconnue-hubert-herbillon", 13, "raulet", "Mère inconnue",
    "Undécaïeule (mère de Hubert Herbillon)",
    "Mère de Hubert Herbillon · Dates inconnues (souche)",
    facts=["Fiche propre d'Hubert Herbillon lue §153 : aucune section Parents affichée (vers 1620 – 11/12/1705 Rosnes, × Mengeotte Noël vers 1663) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §153)."],
    cls="mention",
    pdoc=doc("herbillon","hubert"))
add("pere-inconnu-mengeotte-noel", 13, "raulet", "Père inconnu",
    "Undécaïeul (père de Mengeotte Noël)",
    "Père de Mengeotte Noël · Identité inconnue (souche)",
    facts=["Fiche propre de Mengeotte Noël lue §153 : aucune section Parents affichée (vers 1630 – 31/12/1712 Rosnes, × Hubert Herbillon vers 1663) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §153)."],
    cls="mention",
    pdoc=doc("noel","mengeotte"))
add("mere-inconnue-mengeotte-noel", 13, "raulet", "Mère inconnue",
    "Undécaïeule (mère de Mengeotte Noël)",
    "Mère de Mengeotte Noël · Dates inconnues (souche)",
    facts=["Fiche propre de Mengeotte Noël lue §153 : aucune section Parents affichée (vers 1630 – 31/12/1712 Rosnes, × Hubert Herbillon vers 1663) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §153)."],
    cls="mention",
    pdoc=doc("noel","mengeotte"))
add("mengin-maginot-pere", 13, "raulet", "Mengin Maginot père",
    "Undécaïeul (père de Mengin Maginot)",
    "vers 1610 · Époux d'Anette Contant",
    facts=["Fiche propre de Mengin Maginot « le jeune » lue §153 : section Parents. Mengin (bapt. 11/12/1643 Seigneulles – 20/09/1718, « ancien notaire ») × Anne Poyart en 1670 ; père et fils homonymes, cartes distinctes. Source : arbre jacquesmarly (vérifié fiche par fiche §153)."],
    pdoc=doc("maginot","mengin"))
add("anette-contant", 13, "raulet", "Anette Contant",
    "Undécaïeule (mère de Mengin Maginot)",
    "vers 1620 · Épouse de Mengin Maginot père",
    facts=["Fiche propre de Mengin Maginot « le jeune » lue §153 : section Parents. Mengin (bapt. 11/12/1643 Seigneulles – 20/09/1718, « ancien notaire ») × Anne Poyart en 1670 ; père et fils homonymes, cartes distinctes. Source : arbre jacquesmarly (vérifié fiche par fiche §153)."],
    pdoc=doc("maginot","mengin"))
add("pierre-poyart-1620", 13, "raulet", "Pierre Poyart",
    "Undécaïeul (père de Anne Poyart)",
    "avant 1620 Bar-le-Duc – 17/10/1678 Belrain · Époux d'Anne Berthelet",
    facts=["Fiche propre d'Anne Poyart lue §153 : section Parents. Anne (24/05/1648 Bar-le-Duc – 07/06/1710 Seigneulles) × Mengin Maginot « le jeune » en 1670. Source : arbre jacquesmarly (vérifié fiche par fiche §153)."],
    pdoc=doc("poyart","anne"))
add("anne-bertelhet-poyart", 13, "raulet", "Anne Berthelet",
    "Undécaïeule (mère de Anne Poyart)",
    "vers 1610 – 13/02/1664 Belrain · Épouse de Pierre Poyart",
    facts=["Fiche propre d'Anne Poyart lue §153 : section Parents. Anne (24/05/1648 Bar-le-Duc – 07/06/1710 Seigneulles) × Mengin Maginot « le jeune » en 1670. Source : arbre jacquesmarly (vérifié fiche par fiche §153)."],
    pdoc=doc("poyart","anne"))
add("pere-inconnu-anthoine-collignon", 13, "raulet", "Père inconnu",
    "Undécaïeul (père de Anthoine Collignon)",
    "Père de Anthoine Collignon · Identité inconnue (souche)",
    facts=["Fiche propre d'Anthoine Collignon lue §153 : aucune section Parents affichée (†<1695, × Catherine Venard ; père de Cristophe Collignon) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §153)."],
    cls="mention",
    pdoc=doc("collignon","anthoine"))
add("mere-inconnue-anthoine-collignon", 13, "raulet", "Mère inconnue",
    "Undécaïeule (mère de Anthoine Collignon)",
    "Mère de Anthoine Collignon · Dates inconnues (souche)",
    facts=["Fiche propre d'Anthoine Collignon lue §153 : aucune section Parents affichée (†<1695, × Catherine Venard ; père de Cristophe Collignon) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §153)."],
    cls="mention",
    pdoc=doc("collignon","anthoine"))
add("pere-inconnu-catherine-venard", 13, "raulet", "Père inconnu",
    "Undécaïeul (père de Catherine Venard)",
    "Père de Catherine Venard · Identité inconnue (souche)",
    facts=["Fiche propre de Catherine Venard lue §153 : aucune section Parents affichée (× Anthoine Collignon, mère de Cristophe Collignon) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §153)."],
    cls="mention",
    pdoc=doc("venard","catherine"))
add("mere-inconnue-catherine-venard", 13, "raulet", "Mère inconnue",
    "Undécaïeule (mère de Catherine Venard)",
    "Mère de Catherine Venard · Dates inconnues (souche)",
    facts=["Fiche propre de Catherine Venard lue §153 : aucune section Parents affichée (× Anthoine Collignon, mère de Cristophe Collignon) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §153)."],
    cls="mention",
    pdoc=doc("venard","catherine"))
add("pere-inconnu-jean-janvier-aine", 13, "raulet", "Père inconnu",
    "Undécaïeul (père de Jean Janvier « l'Aîné »)",
    "Père de Jean Janvier « l'Aîné » · Identité inconnue (souche)",
    facts=["Fiche de Jean Janvier « l'Aîné » illisible §153 : lectures oc=1, oc=2 et oc=3 en échec (défaut = fils Jean ca1665 × Marie Richier, dont les Parents confirment « Jean L'Aîné JANVIER ca1630–>1690 × X HUSSON †<1671 ») — souche « inaccessible » comme Louise d'Amade (§149), à ne pas réinterroger sans élément nouveau : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §153)."],
    cls="mention",
    pdoc=doc("janvier","jean",1))
add("mere-inconnue-jean-janvier-aine", 13, "raulet", "Mère inconnue",
    "Undécaïeule (mère de Jean Janvier « l'Aîné »)",
    "Mère de Jean Janvier « l'Aîné » · Dates inconnues (souche)",
    facts=["Fiche de Jean Janvier « l'Aîné » illisible §153 : lectures oc=1, oc=2 et oc=3 en échec (défaut = fils Jean ca1665 × Marie Richier, dont les Parents confirment « Jean L'Aîné JANVIER ca1630–>1690 × X HUSSON †<1671 ») — souche « inaccessible » comme Louise d'Amade (§149), à ne pas réinterroger sans élément nouveau : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §153)."],
    cls="mention",
    pdoc=doc("janvier","jean",1))
add("pere-inconnu-x-husson", 13, "raulet", "Père inconnu",
    "Undécaïeul (père de X Husson)",
    "Père de X Husson · Identité inconnue (souche)",
    facts=["Fiche propre de « X » Husson lue §153 (n=husson&p=x) : aucune section Parents affichée (× Jean Janvier « l'Aîné » vers 1660, †<1671) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §153)."],
    cls="mention",
    pdoc=doc("husson","x"))
add("mere-inconnue-x-husson", 13, "raulet", "Mère inconnue",
    "Undécaïeule (mère de X Husson)",
    "Mère de X Husson · Dates inconnues (souche)",
    facts=["Fiche propre de « X » Husson lue §153 (n=husson&p=x) : aucune section Parents affichée (× Jean Janvier « l'Aîné » vers 1660, †<1671) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §153)."],
    cls="mention",
    pdoc=doc("husson","x"))
add("pere-inconnu-christophe-brichard-1620", 13, "raulet", "Père inconnu",
    "Undécaïeul (père de Christophe Brichard)",
    "Père de Christophe Brichard · Identité inconnue (souche)",
    facts=["Fiche propre oc=1 de Christophe Brichard lue §153 (défaut = homonyme 1708 × Magedeleine Larcher, fils de Jacques : écarté) : aucune section Parents affichée (vers 1620 – 27/09/1668 Rosnes, × Catherine Bazin ; enfants 1652–1666, dont deux Jacques portés — doublon source signalé) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §153)."],
    cls="mention",
    pdoc=doc("brichard","christophe",1))
add("mere-inconnue-christophe-brichard-1620", 13, "raulet", "Mère inconnue",
    "Undécaïeule (mère de Christophe Brichard)",
    "Mère de Christophe Brichard · Dates inconnues (souche)",
    facts=["Fiche propre oc=1 de Christophe Brichard lue §153 (défaut = homonyme 1708 × Magedeleine Larcher, fils de Jacques : écarté) : aucune section Parents affichée (vers 1620 – 27/09/1668 Rosnes, × Catherine Bazin ; enfants 1652–1666, dont deux Jacques portés — doublon source signalé) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §153)."],
    cls="mention",
    pdoc=doc("brichard","christophe",1))
add("pere-inconnu-catherine-bazin", 13, "raulet", "Père inconnu",
    "Undécaïeul (père de Catherine Bazin)",
    "Père de Catherine Bazin · Identité inconnue (souche)",
    facts=["Fiche propre de Catherine Bazin lue §153 : corps de fiche vide, aucune section Parents (vers 1620 – 18/05/1685 Rosnes, × Christophe Brichard) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §153)."],
    cls="mention",
    pdoc=doc("bazin","catherine"))
add("mere-inconnue-catherine-bazin", 13, "raulet", "Mère inconnue",
    "Undécaïeule (mère de Catherine Bazin)",
    "Mère de Catherine Bazin · Dates inconnues (souche)",
    facts=["Fiche propre de Catherine Bazin lue §153 : corps de fiche vide, aucune section Parents (vers 1620 – 18/05/1685 Rosnes, × Christophe Brichard) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §153)."],
    cls="mention",
    pdoc=doc("bazin","catherine"))
add("antoine-anthoine-1679", 13, "raulet", "Antoine Anthoine",
    "Undécaïeul (père de Didier Anthoine)",
    "† décembre 1679 Seigneulles · Époux de Jeanne de Coucy",
    facts=["Fiche propre de Didier Anthoine lue §153 : section Parents (père †1679). Didier (†11/03/1708 Seigneulles) × Marguerite Rinard ; père de François Anthoine (ca1656). Jeanne de Coucy de cette branche ≠ Coucy nobles côté AHL. Source : arbre jacquesmarly (vérifié fiche par fiche §153)."],
    pdoc=doc("anthoine","didier"))
add("jeanne-de-coucy", 13, "raulet", "Jeanne de Coucy",
    "Undécaïeule (mère de Didier Anthoine)",
    "Dates inconnues · Épouse d'Antoine Anthoine",
    facts=["Fiche propre de Didier Anthoine lue §153 : section Parents (père †1679). Didier (†11/03/1708 Seigneulles) × Marguerite Rinard ; père de François Anthoine (ca1656). Jeanne de Coucy de cette branche ≠ Coucy nobles côté AHL. Source : arbre jacquesmarly (vérifié fiche par fiche §153)."],
    pdoc=doc("anthoine","didier"))
add("pere-inconnu-marguerite-rinard", 13, "raulet", "Père inconnu",
    "Undécaïeul (père de Marguerite Rinard)",
    "Père de Marguerite Rinard · Identité inconnue (souche)",
    facts=["Fiche propre de Marguerite Rinard lue §153 : aucune section Parents affichée (†31/08/1708 Rembercourt-aux-Pots, × Didier Anthoine) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §153)."],
    cls="mention",
    pdoc=doc("rinard","marguerite"))
add("mere-inconnue-marguerite-rinard", 13, "raulet", "Mère inconnue",
    "Undécaïeule (mère de Marguerite Rinard)",
    "Mère de Marguerite Rinard · Dates inconnues (souche)",
    facts=["Fiche propre de Marguerite Rinard lue §153 : aucune section Parents affichée (†31/08/1708 Rembercourt-aux-Pots, × Didier Anthoine) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §153)."],
    cls="mention",
    pdoc=doc("rinard","marguerite"))
add("pere-inconnu-jean-legrosdidier-1627", 13, "raulet", "Père inconnu",
    "Undécaïeul (père de Jean Legrosdidier)",
    "Père de Jean Legrosdidier · Identité inconnue (souche)",
    facts=["Fiche propre de Jean Legrosdidier lue §153 : aucune section Parents affichée (1627 – 05/10/1702 Issoncourt, laboureur, × Catherine Leclerc en 1650) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §153)."],
    cls="mention",
    pdoc=doc("legrosdidier","jean"))
add("mere-inconnue-jean-legrosdidier-1627", 13, "raulet", "Mère inconnue",
    "Undécaïeule (mère de Jean Legrosdidier)",
    "Mère de Jean Legrosdidier · Dates inconnues (souche)",
    facts=["Fiche propre de Jean Legrosdidier lue §153 : aucune section Parents affichée (1627 – 05/10/1702 Issoncourt, laboureur, × Catherine Leclerc en 1650) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §153)."],
    cls="mention",
    pdoc=doc("legrosdidier","jean"))
add("pere-inconnu-catherine-leclerc", 13, "raulet", "Père inconnu",
    "Undécaïeul (père de Catherine Leclerc)",
    "Père de Catherine Leclerc · Identité inconnue (souche)",
    facts=["Fiche propre de Catherine Leclerc lue §153 : corps de fiche vide, aucune section Parents (1620 – 24/10/1716 Issoncourt, × Jean Legrosdidier en 1650) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §153)."],
    cls="mention",
    pdoc=doc("leclerc","catherine"))
add("mere-inconnue-catherine-leclerc", 13, "raulet", "Mère inconnue",
    "Undécaïeule (mère de Catherine Leclerc)",
    "Mère de Catherine Leclerc · Dates inconnues (souche)",
    facts=["Fiche propre de Catherine Leclerc lue §153 : corps de fiche vide, aucune section Parents (1620 – 24/10/1716 Issoncourt, × Jean Legrosdidier en 1650) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §153)."],
    cls="mention",
    pdoc=doc("leclerc","catherine"))
add("estienne-humbert", 13, "raulet", "Estienne Humbert",
    "Undécaïeul (père de François Humbert)",
    "vers 1600 – après le 14/01/1663 Beauzée-sur-Aire · Époux de Françoise Viard",
    facts=["Fiche propre de François Humbert lue §153 : section Parents (les deux parents « après 1663 » : date unique du mariage du fils portée comme terminus, conservée). François (01/03/1641 Beauzée – 17/06/1705 Rosnes) × Barbe Marchal en 1663. Source : arbre jacquesmarly (vérifié fiche par fiche §153)."],
    pdoc=doc("humbert","francois"))
add("francoise-viard", 13, "raulet", "Françoise Viard",
    "Undécaïeule (mère de François Humbert)",
    "vers 1600 – après le 14/01/1663 · Épouse d'Estienne Humbert",
    facts=["Fiche propre de François Humbert lue §153 : section Parents (les deux parents « après 1663 » : date unique du mariage du fils portée comme terminus, conservée). François (01/03/1641 Beauzée – 17/06/1705 Rosnes) × Barbe Marchal en 1663. Source : arbre jacquesmarly (vérifié fiche par fiche §153)."],
    pdoc=doc("humbert","francois"))
add("guillaume-marchal", 13, "raulet", "Guillaume Marchal",
    "Undécaïeul (père de Barbe Marchal)",
    "vers 1600 · Époux de Margueritte Minsuy",
    facts=["Fiche propre de Barbe Marchal lue §153 : corps de fiche vide mais bandeau portant les parents (Guillaume Marchal × Margueritte Minsuy, vers 1600) — bandeau retenu comme au §147 (Pierre Crimont). Barbe (vers 1640 – >23/11/1688) × François Humbert en 1663. Source : arbre jacquesmarly (vérifié fiche par fiche §153)."],
    pdoc=doc("marchal","barbe"))
add("margueritte-minsuy", 13, "raulet", "Margueritte Minsuy",
    "Undécaïeule (mère de Barbe Marchal)",
    "vers 1600 · Épouse de Guillaume Marchal",
    facts=["Fiche propre de Barbe Marchal lue §153 : corps de fiche vide mais bandeau portant les parents (Guillaume Marchal × Margueritte Minsuy, vers 1600) — bandeau retenu comme au §147 (Pierre Crimont). Barbe (vers 1640 – >23/11/1688) × François Humbert en 1663. Source : arbre jacquesmarly (vérifié fiche par fiche §153)."],
    pdoc=doc("marchal","barbe"))

# ---------- §154 : branches desoudin générations 9-10 générations 10-11 — 23 souches ----------
add("pere-inconnu-alexandre-mathias-1700", 10, "desoudin", "Père inconnu",
    "Octaïeul (père de Alexandre Mathias)",
    "Père de Alexandre Mathias · Identité inconnue (souche)",
    facts=["Fiche propre d'Alexandre Mathias lue §154 : aucune section Parents affichée (poss. 1700 Malancourt, × Lucie Toussaint) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §154)."],
    cls="mention",
    pdoc=doc("mathias","alexandre"))
add("mere-inconnue-alexandre-mathias-1700", 10, "desoudin", "Mère inconnue",
    "Octaïeule (mère de Alexandre Mathias)",
    "Mère de Alexandre Mathias · Dates inconnues (souche)",
    facts=["Fiche propre d'Alexandre Mathias lue §154 : aucune section Parents affichée (poss. 1700 Malancourt, × Lucie Toussaint) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §154)."],
    cls="mention",
    pdoc=doc("mathias","alexandre"))
add("pere-inconnu-lucie-toussaint-malancourt", 10, "desoudin", "Père inconnu",
    "Octaïeul (père de Lucie Toussaint de Malancourt)",
    "Père de Lucie Toussaint de Malancourt · Identité inconnue (souche)",
    facts=["Fiche propre de Lucie Toussaint lue §154 : aucune section Parents affichée (poss. 1700 Malancourt, × Alexandre Mathias) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §154)."],
    cls="mention",
    pdoc=doc("toussaint","lucie"))
add("mere-inconnue-lucie-toussaint-malancourt", 10, "desoudin", "Mère inconnue",
    "Octaïeule (mère de Lucie Toussaint de Malancourt)",
    "Mère de Lucie Toussaint de Malancourt · Dates inconnues (souche)",
    facts=["Fiche propre de Lucie Toussaint lue §154 : aucune section Parents affichée (poss. 1700 Malancourt, × Alexandre Mathias) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §154)."],
    cls="mention",
    pdoc=doc("toussaint","lucie"))
add("pere-inconnu-jean-renouard-1730", 10, "desoudin", "Père inconnu",
    "Octaïeul (père de Jean Renouard)",
    "Père de Jean Renouard · Identité inconnue (souche)",
    facts=["Fiche propre de Jean Renouard vérifiée §120 (non réinterrogée) : sans parents, souche — l'anomalie des dates (parents de 10 ans pour Barbe Renouard née v.1740, signalée par Geneanet) reste consignée sur sa carte (§109), rattachement à confirmer sur les actes de Malancourt : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §154)."],
    cls="mention",
    pdoc=doc("renouard","jean"))
add("mere-inconnue-jean-renouard-1730", 10, "desoudin", "Mère inconnue",
    "Octaïeule (mère de Jean Renouard)",
    "Mère de Jean Renouard · Dates inconnues (souche)",
    facts=["Fiche propre de Jean Renouard vérifiée §120 (non réinterrogée) : sans parents, souche — l'anomalie des dates (parents de 10 ans pour Barbe Renouard née v.1740, signalée par Geneanet) reste consignée sur sa carte (§109), rattachement à confirmer sur les actes de Malancourt : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §154)."],
    cls="mention",
    pdoc=doc("renouard","jean"))
add("pere-inconnu-marguerite-wacquant", 10, "desoudin", "Père inconnu",
    "Octaïeul (père de Marguerite Wacquant)",
    "Père de Marguerite Wacquant · Identité inconnue (souche)",
    facts=["Fiche propre de Marguerite Wacquant vérifiée §120 (non réinterrogée) : sans parents, souche — même anomalie de dates que Jean Renouard (§109/§120) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §154)."],
    cls="mention",
    pdoc=doc("wacquant","marguerite"))
add("mere-inconnue-marguerite-wacquant", 10, "desoudin", "Mère inconnue",
    "Octaïeule (mère de Marguerite Wacquant)",
    "Mère de Marguerite Wacquant · Dates inconnues (souche)",
    facts=["Fiche propre de Marguerite Wacquant vérifiée §120 (non réinterrogée) : sans parents, souche — même anomalie de dates que Jean Renouard (§109/§120) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §154)."],
    cls="mention",
    pdoc=doc("wacquant","marguerite"))
add("pere-inconnu-anne-aymee-1675", 11, "desoudin", "Père inconnu",
    "Endécaïeul (père de Anne Aymée)",
    "Père de Anne Aymée · Identité inconnue (souche)",
    facts=["Fiche propre d'Anne Aymée lue §154 : aucune section Parents affichée (poss. 1675 – poss. 1745 Malancourt, × Pierre Jouron) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §154)."],
    cls="mention",
    pdoc=doc("aymee","anne"))
add("mere-inconnue-anne-aymee-1675", 11, "desoudin", "Mère inconnue",
    "Endécaïeule (mère de Anne Aymée)",
    "Mère de Anne Aymée · Dates inconnues (souche)",
    facts=["Fiche propre d'Anne Aymée lue §154 : aucune section Parents affichée (poss. 1675 – poss. 1745 Malancourt, × Pierre Jouron) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §154)."],
    cls="mention",
    pdoc=doc("aymee","anne"))
add("pere-inconnu-barbe-blaise-1674", 11, "desoudin", "Père inconnu",
    "Endécaïeul (père de Barbe Blaise)",
    "Père de Barbe Blaise · Identité inconnue (souche)",
    facts=["Fiche propre de Barbe Blaise lue §154 : aucune section Parents affichée (v.1674 – 13/08/1723 Malancourt, × Nicolas Désoudin 1670 avant 1690, puis François Regnault en 1719) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §154)."],
    cls="mention",
    pdoc=doc("blaise","barbe"))
add("mere-inconnue-barbe-blaise-1674", 11, "desoudin", "Mère inconnue",
    "Endécaïeule (mère de Barbe Blaise)",
    "Mère de Barbe Blaise · Dates inconnues (souche)",
    facts=["Fiche propre de Barbe Blaise lue §154 : aucune section Parents affichée (v.1674 – 13/08/1723 Malancourt, × Nicolas Désoudin 1670 avant 1690, puis François Regnault en 1719) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §154)."],
    cls="mention",
    pdoc=doc("blaise","barbe"))
add("pere-inconnu-barbe-saintjevin-malancourt", 11, "desoudin", "Père inconnu",
    "Endécaïeul (père de Barbe Saintjevin)",
    "Père de Barbe Saintjevin · Identité inconnue (souche)",
    facts=["Fiche propre de Barbe Saintjevin lue §154 : aucune section Parents affichée (†21/08/1738 Malancourt, × Louis Houllier ; ≠ Marguerite Saintjevin, épouse de Nicolas Arnould, souche §120) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §154)."],
    cls="mention",
    pdoc=doc("saintjevin","barbe"))
add("mere-inconnue-barbe-saintjevin-malancourt", 11, "desoudin", "Mère inconnue",
    "Endécaïeule (mère de Barbe Saintjevin)",
    "Mère de Barbe Saintjevin · Dates inconnues (souche)",
    facts=["Fiche propre de Barbe Saintjevin lue §154 : aucune section Parents affichée (†21/08/1738 Malancourt, × Louis Houllier ; ≠ Marguerite Saintjevin, épouse de Nicolas Arnould, souche §120) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §154)."],
    cls="mention",
    pdoc=doc("saintjevin","barbe"))
add("pere-inconnu-jean-arnould-1719", 11, "desoudin", "Père inconnu",
    "Endécaïeul (père de Jean Arnould)",
    "Père de Jean Arnould · Identité inconnue (souche)",
    facts=["Fiche propre (défaut) de Jean Arnould de Malancourt lue §154 : Jean (†<1719) × Jeanne d'Harancy, père de Martin Arnould (× Geneviève Nicolas le 30/01/1719) — distinct de Jean Arnould de Combles (oc=2, §152) : aucune section Parents affichée, souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §154)."],
    cls="mention",
    pdoc=doc("arnould","jean"))
add("mere-inconnue-jean-arnould-1719", 11, "desoudin", "Mère inconnue",
    "Endécaïeule (mère de Jean Arnould)",
    "Mère de Jean Arnould · Dates inconnues (souche)",
    facts=["Fiche propre (défaut) de Jean Arnould de Malancourt lue §154 : Jean (†<1719) × Jeanne d'Harancy, père de Martin Arnould (× Geneviève Nicolas le 30/01/1719) — distinct de Jean Arnould de Combles (oc=2, §152) : aucune section Parents affichée, souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §154)."],
    cls="mention",
    pdoc=doc("arnould","jean"))
add("pere-inconnu-jean-deforge-malancourt", 11, "desoudin", "Père inconnu",
    "Endécaïeul (père de Jean Deforge)",
    "Père de Jean Deforge · Identité inconnue (souche)",
    facts=["Fiche propre de Jean Deforge lue §154 : aucune section Parents affichée (× Marguerite Didier, père de Louis Deforge v.1700) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §154)."],
    cls="mention",
    pdoc=doc("deforge","jean"))
add("mere-inconnue-jean-deforge-malancourt", 11, "desoudin", "Mère inconnue",
    "Endécaïeule (mère de Jean Deforge)",
    "Mère de Jean Deforge · Dates inconnues (souche)",
    facts=["Fiche propre de Jean Deforge lue §154 : aucune section Parents affichée (× Marguerite Didier, père de Louis Deforge v.1700) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §154)."],
    cls="mention",
    pdoc=doc("deforge","jean"))
add("pere-inconnu-jean-gerard-malancourt", 11, "desoudin", "Père inconnu",
    "Endécaïeul (père de Jean Gérard)",
    "Père de Jean Gérard · Identité inconnue (souche)",
    facts=["Fiche propre de Jean Gérard lue §154 : aucune section Parents affichée (†<1721 Malancourt, × Jeanne Millet, père de Marie Gérard) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §154)."],
    cls="mention",
    pdoc=doc("gerard","jean"))
add("mere-inconnue-jean-gerard-malancourt", 11, "desoudin", "Mère inconnue",
    "Endécaïeule (mère de Jean Gérard)",
    "Mère de Jean Gérard · Dates inconnues (souche)",
    facts=["Fiche propre de Jean Gérard lue §154 : aucune section Parents affichée (†<1721 Malancourt, × Jeanne Millet, père de Marie Gérard) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §154)."],
    cls="mention",
    pdoc=doc("gerard","jean"))
add("pere-inconnu-jean-nicolas-1680", 11, "desoudin", "Père inconnu",
    "Endécaïeul (père de Jean Nicolas)",
    "Père de Jean Nicolas · Identité inconnue (souche)",
    facts=["Fiche propre (défaut) de Jean Nicolas lue §154 : l'épouse portée Marguerite Camus identifie le mari de Camus (1680–1732 de l'arbre, §113) — fiche source sparse sans dates ni Parents : souches des deux côtés, cartes « mention » insérées. Homonyme distinct : Jean Nicolas †<1719 × Jeanne Millet (père de Geneviève). Source : arbre jacquesmarly (vérifié fiche par fiche §154)."],
    cls="mention",
    pdoc=doc("nicolas","jean"))
add("mere-inconnue-jean-nicolas-1680", 11, "desoudin", "Mère inconnue",
    "Endécaïeule (mère de Jean Nicolas)",
    "Mère de Jean Nicolas · Dates inconnues (souche)",
    facts=["Fiche propre (défaut) de Jean Nicolas lue §154 : l'épouse portée Marguerite Camus identifie le mari de Camus (1680–1732 de l'arbre, §113) — fiche source sparse sans dates ni Parents : souches des deux côtés, cartes « mention » insérées. Homonyme distinct : Jean Nicolas †<1719 × Jeanne Millet (père de Geneviève). Source : arbre jacquesmarly (vérifié fiche par fiche §154)."],
    cls="mention",
    pdoc=doc("nicolas","jean"))
add("pere-inconnu-jeanne-dharancy", 11, "desoudin", "Père inconnu",
    "Endécaïeul (père de Jeanne d'Harancy)",
    "Père de Jeanne d'Harancy · Identité inconnue (souche)",
    facts=["Fiche de Jeanne d'Harancy illisible §154 : 3 échecs de lecture (n=harancy, n=dharancy, n=harancy&oc=1) — souche « inaccessible » comme Louise d'Amade (§149), à ne pas réinterroger sans élément nouveau. Jeanne (Malancourt), × Jean Arnould, mère de Martin Arnould : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §154)."],
    cls="mention",
    pdoc=doc("harancy","jeanne"))
add("mere-inconnue-jeanne-dharancy", 11, "desoudin", "Mère inconnue",
    "Endécaïeule (mère de Jeanne d'Harancy)",
    "Mère de Jeanne d'Harancy · Dates inconnues (souche)",
    facts=["Fiche de Jeanne d'Harancy illisible §154 : 3 échecs de lecture (n=harancy, n=dharancy, n=harancy&oc=1) — souche « inaccessible » comme Louise d'Amade (§149), à ne pas réinterroger sans élément nouveau. Jeanne (Malancourt), × Jean Arnould, mère de Martin Arnould : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §154)."],
    cls="mention",
    pdoc=doc("harancy","jeanne"))
add("pere-inconnu-jeanne-millet", 11, "desoudin", "Père inconnu",
    "Endécaïeul (père de Jeanne Millet)",
    "Père de Jeanne Millet · Identité inconnue (souche)",
    facts=["Fiche propre de Jeanne Millet lue §154 : aucune section Parents affichée (†<1719 Malancourt) ; sa fiche la montre épouse de Jean Nicolas †<1719 (mère de Geneviève), tandis que l'arbre la porte épouse de Jean Gérard (mère de Marie Gérard, §113) — les deux Jeanne Millet de la source (× Nicolas †<1719 / × Gérard †<1721) sont-elles une seule personne remariée ? Identité non tranchée, fusion non posée : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §154)."],
    cls="mention",
    pdoc=doc("millet","jeanne"))
add("mere-inconnue-jeanne-millet", 11, "desoudin", "Mère inconnue",
    "Endécaïeule (mère de Jeanne Millet)",
    "Mère de Jeanne Millet · Dates inconnues (souche)",
    facts=["Fiche propre de Jeanne Millet lue §154 : aucune section Parents affichée (†<1719 Malancourt) ; sa fiche la montre épouse de Jean Nicolas †<1719 (mère de Geneviève), tandis que l'arbre la porte épouse de Jean Gérard (mère de Marie Gérard, §113) — les deux Jeanne Millet de la source (× Nicolas †<1719 / × Gérard †<1721) sont-elles une seule personne remariée ? Identité non tranchée, fusion non posée : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §154)."],
    cls="mention",
    pdoc=doc("millet","jeanne"))
add("pere-inconnu-jeanne-regnault-1660", 11, "desoudin", "Père inconnu",
    "Endécaïeul (père de Jeanne Regnault)",
    "Père de Jeanne Regnault · Identité inconnue (souche)",
    facts=["Fiche propre de Jeanne Regnault lue §154 : aucune section Parents affichée (v.1660 – v.1739 Malancourt, × Robert Manciaux ; graphie aussi « Regnauld ») : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §154)."],
    cls="mention",
    pdoc=doc("regnault","jeanne"))
add("mere-inconnue-jeanne-regnault-1660", 11, "desoudin", "Mère inconnue",
    "Endécaïeule (mère de Jeanne Regnault)",
    "Mère de Jeanne Regnault · Dates inconnues (souche)",
    facts=["Fiche propre de Jeanne Regnault lue §154 : aucune section Parents affichée (v.1660 – v.1739 Malancourt, × Robert Manciaux ; graphie aussi « Regnauld ») : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §154)."],
    cls="mention",
    pdoc=doc("regnault","jeanne"))
add("pere-inconnu-madeleine-varin-malancourt", 11, "desoudin", "Père inconnu",
    "Endécaïeul (père de Madeleine Varin)",
    "Père de Madeleine Varin · Identité inconnue (souche)",
    facts=["Fiche propre de Madeleine Varin lue §154 : aucune section Parents affichée (†<1719 Malancourt, × Pierre Viard) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §154)."],
    cls="mention",
    pdoc=doc("varin","madeleine"))
add("mere-inconnue-madeleine-varin-malancourt", 11, "desoudin", "Mère inconnue",
    "Endécaïeule (mère de Madeleine Varin)",
    "Mère de Madeleine Varin · Dates inconnues (souche)",
    facts=["Fiche propre de Madeleine Varin lue §154 : aucune section Parents affichée (†<1719 Malancourt, × Pierre Viard) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §154)."],
    cls="mention",
    pdoc=doc("varin","madeleine"))
add("pere-inconnu-marguerite-camus-1680", 11, "desoudin", "Père inconnu",
    "Endécaïeul (père de Marguerite Camus)",
    "Père de Marguerite Camus · Identité inconnue (souche)",
    facts=["Fiche propre de Marguerite Camus lue §154 : aucune section Parents affichée (Malancourt, × Jean Nicolas) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §154)."],
    cls="mention",
    pdoc=doc("camus","marguerite"))
add("mere-inconnue-marguerite-camus-1680", 11, "desoudin", "Mère inconnue",
    "Endécaïeule (mère de Marguerite Camus)",
    "Mère de Marguerite Camus · Dates inconnues (souche)",
    facts=["Fiche propre de Marguerite Camus lue §154 : aucune section Parents affichée (Malancourt, × Jean Nicolas) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §154)."],
    cls="mention",
    pdoc=doc("camus","marguerite"))
add("pere-inconnu-marguerite-didier", 11, "desoudin", "Père inconnu",
    "Endécaïeul (père de Marguerite Didier)",
    "Père de Marguerite Didier · Identité inconnue (souche)",
    facts=["Fiche propre de Marguerite Didier lue §154 : aucune section Parents affichée (†<1721 Malancourt, × Jean Deforge) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §154)."],
    cls="mention",
    pdoc=doc("didier","marguerite"))
add("mere-inconnue-marguerite-didier", 11, "desoudin", "Mère inconnue",
    "Endécaïeule (mère de Marguerite Didier)",
    "Mère de Marguerite Didier · Dates inconnues (souche)",
    facts=["Fiche propre de Marguerite Didier lue §154 : aucune section Parents affichée (†<1721 Malancourt, × Jean Deforge) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §154)."],
    cls="mention",
    pdoc=doc("didier","marguerite"))
add("pere-inconnu-marie-caillard", 11, "desoudin", "Père inconnu",
    "Endécaïeul (père de Marie Caillard)",
    "Père de Marie Caillard · Identité inconnue (souche)",
    facts=["Fiche propre de Marie Caillard lue §154 : aucune section Parents affichée (poss. 1690 – <1747 Malancourt, × Martin Perottin) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §154)."],
    cls="mention",
    pdoc=doc("caillard","marie"))
add("mere-inconnue-marie-caillard", 11, "desoudin", "Mère inconnue",
    "Endécaïeule (mère de Marie Caillard)",
    "Mère de Marie Caillard · Dates inconnues (souche)",
    facts=["Fiche propre de Marie Caillard lue §154 : aucune section Parents affichée (poss. 1690 – <1747 Malancourt, × Martin Perottin) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §154)."],
    cls="mention",
    pdoc=doc("caillard","marie"))
add("pere-inconnu-martin-perottin-1690", 11, "desoudin", "Père inconnu",
    "Endécaïeul (père de Martin Perottin)",
    "Père de Martin Perottin · Identité inconnue (souche)",
    facts=["Fiche propre de Martin Perottin lue §154 : aucune section Parents affichée (poss. 1690 – poss. 1745 Malancourt, laboureur, × Marie Caillard). Anomalie source conservée : second mariage porté le 02/12/1747 avec Claudine Poulain alors qu'il est †poss. 1745 (incohérence signalée par Geneanet) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §154)."],
    cls="mention",
    pdoc=doc("perottin","martin"))
add("mere-inconnue-martin-perottin-1690", 11, "desoudin", "Mère inconnue",
    "Endécaïeule (mère de Martin Perottin)",
    "Mère de Martin Perottin · Dates inconnues (souche)",
    facts=["Fiche propre de Martin Perottin lue §154 : aucune section Parents affichée (poss. 1690 – poss. 1745 Malancourt, laboureur, × Marie Caillard). Anomalie source conservée : second mariage porté le 02/12/1747 avec Claudine Poulain alors qu'il est †poss. 1745 (incohérence signalée par Geneanet) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §154)."],
    cls="mention",
    pdoc=doc("perottin","martin"))
add("pere-inconnu-nicolas-desoudin-1670", 11, "desoudin", "Père inconnu",
    "Endécaïeul (père de Nicolas Désoudin)",
    "Père de Nicolas Désoudin · Identité inconnue (souche)",
    facts=["Fiche propre oc=2 de Nicolas Désoudin lue §154 (défaut = homonyme 1803–1876, oc=1 = fils homonyme ca1706 : écartés) : aucune section Parents affichée (poss. 1670 – <1718 Malancourt, × Barbe Blaise avant 1690) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §154)."],
    cls="mention",
    pdoc=doc("desoudin","nicolas",2))
add("mere-inconnue-nicolas-desoudin-1670", 11, "desoudin", "Mère inconnue",
    "Endécaïeule (mère de Nicolas Désoudin)",
    "Mère de Nicolas Désoudin · Dates inconnues (souche)",
    facts=["Fiche propre oc=2 de Nicolas Désoudin lue §154 (défaut = homonyme 1803–1876, oc=1 = fils homonyme ca1706 : écartés) : aucune section Parents affichée (poss. 1670 – <1718 Malancourt, × Barbe Blaise avant 1690) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §154)."],
    cls="mention",
    pdoc=doc("desoudin","nicolas",2))
add("pere-inconnu-pierre-jouron-1675", 11, "desoudin", "Père inconnu",
    "Endécaïeul (père de Pierre Jouron)",
    "Père de Pierre Jouron · Identité inconnue (souche)",
    facts=["Fiche propre oc=4 de Pierre Jouron lue §154 (défaut = Pierre × Barbe Beauchot père de Jean Médard ; oc=1 = 1832 Didiot ; oc=2 = 1855 Rogie ; oc=3 = 1816 Labbé : trois homonymes écartés) : aucune section Parents affichée (poss. 1675 – poss. 1745 Malancourt, charpentier, × Anne Aymée) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §154)."],
    cls="mention",
    pdoc=doc("jouron","pierre",4))
add("mere-inconnue-pierre-jouron-1675", 11, "desoudin", "Mère inconnue",
    "Endécaïeule (mère de Pierre Jouron)",
    "Mère de Pierre Jouron · Dates inconnues (souche)",
    facts=["Fiche propre oc=4 de Pierre Jouron lue §154 (défaut = Pierre × Barbe Beauchot père de Jean Médard ; oc=1 = 1832 Didiot ; oc=2 = 1855 Rogie ; oc=3 = 1816 Labbé : trois homonymes écartés) : aucune section Parents affichée (poss. 1675 – poss. 1745 Malancourt, charpentier, × Anne Aymée) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §154)."],
    cls="mention",
    pdoc=doc("jouron","pierre",4))
add("pere-inconnu-pierre-viard-malancourt", 11, "desoudin", "Père inconnu",
    "Endécaïeul (père de Pierre Viard)",
    "Père de Pierre Viard · Identité inconnue (souche)",
    facts=["Fiche propre de Pierre Viard lue §154 : aucune section Parents affichée (Malancourt, × Madeleine Varin, père de Nicolas Viard poss. 1690) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §154)."],
    cls="mention",
    pdoc=doc("viard","pierre"))
add("mere-inconnue-pierre-viard-malancourt", 11, "desoudin", "Mère inconnue",
    "Endécaïeule (mère de Pierre Viard)",
    "Mère de Pierre Viard · Dates inconnues (souche)",
    facts=["Fiche propre de Pierre Viard lue §154 : aucune section Parents affichée (Malancourt, × Madeleine Varin, père de Nicolas Viard poss. 1690) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §154)."],
    cls="mention",
    pdoc=doc("viard","pierre"))
add("pere-inconnu-robert-manciaux-1665", 11, "desoudin", "Père inconnu",
    "Endécaïeul (père de Robert Manciaux)",
    "Père de Robert Manciaux · Identité inconnue (souche)",
    facts=["Fiche propre de Robert Manciaux lue §154 : aucune section Parents affichée (v.1665 – 30/08/1737 Malancourt, marchand huillier, × Jeanne Regnault) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §154)."],
    cls="mention",
    pdoc=doc("manciaux","robert"))
add("mere-inconnue-robert-manciaux-1665", 11, "desoudin", "Mère inconnue",
    "Endécaïeule (mère de Robert Manciaux)",
    "Mère de Robert Manciaux · Dates inconnues (souche)",
    facts=["Fiche propre de Robert Manciaux lue §154 : aucune section Parents affichée (v.1665 – 30/08/1737 Malancourt, marchand huillier, × Jeanne Regnault) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §154)."],
    cls="mention",
    pdoc=doc("manciaux","robert"))

# ---------- §155 : branches etienne générations 9-10 générations 10-11 + gen12—groupe gen13 — 26 souches ----------
add("pere-inconnu-nicolas-bracquemart", 10, "etienne", "Père inconnu",
    "Octaïeul (père de Nicolas Bracquemart)",
    "Père de Nicolas Bracquemart · Identité inconnue (souche)",
    facts=["Fiche propre de Nicolas Bracquemart vérifiée §120 (non réinterrogée) : sans Parents affichés (× Anne Verton) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §155)."],
    cls="mention",
    pdoc=doc("bracquemart","nicolas"))
add("mere-inconnue-nicolas-bracquemart", 10, "etienne", "Mère inconnue",
    "Octaïeule (mère de Nicolas Bracquemart)",
    "Mère de Nicolas Bracquemart · Dates inconnues (souche)",
    facts=["Fiche propre de Nicolas Bracquemart vérifiée §120 (non réinterrogée) : sans Parents affichés (× Anne Verton) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §155)."],
    cls="mention",
    pdoc=doc("bracquemart","nicolas"))
add("pere-inconnu-anne-verton", 10, "etienne", "Père inconnu",
    "Octaïeul (père de Anne Verton)",
    "Père de Anne Verton · Identité inconnue (souche)",
    facts=["Fiche propre d'Anne Verton vérifiée §120 (non réinterrogée) : sans Parents affichés (× Nicolas Bracquemart) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §155)."],
    cls="mention",
    pdoc=doc("verton","anne"))
add("mere-inconnue-anne-verton", 10, "etienne", "Mère inconnue",
    "Octaïeule (mère de Anne Verton)",
    "Mère de Anne Verton · Dates inconnues (souche)",
    facts=["Fiche propre d'Anne Verton vérifiée §120 (non réinterrogée) : sans Parents affichés (× Nicolas Bracquemart) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §155)."],
    cls="mention",
    pdoc=doc("verton","anne"))
add("pere-inconnu-marguerite-saintjevin", 10, "etienne", "Père inconnu",
    "Octaïeul (père de Marguerite Saintjevin)",
    "Père de Marguerite Saintjevin · Identité inconnue (souche)",
    facts=["Fiche propre (Parents) de Marguerite Saintjevin vérifiée §120 (non réinterrogée) : sans Parents affichés (× Nicolas Arnould) : souches des deux côtés, cartes « mention » insérées. ≠ Barbe Saintjevin, épouse Louis Houllier (§154). Source : arbre jacquesmarly (vérifié fiche par fiche §155)."],
    cls="mention",
    pdoc=doc("saintjevin","marguerite"))
add("mere-inconnue-marguerite-saintjevin", 10, "etienne", "Mère inconnue",
    "Octaïeule (mère de Marguerite Saintjevin)",
    "Mère de Marguerite Saintjevin · Dates inconnues (souche)",
    facts=["Fiche propre (Parents) de Marguerite Saintjevin vérifiée §120 (non réinterrogée) : sans Parents affichés (× Nicolas Arnould) : souches des deux côtés, cartes « mention » insérées. ≠ Barbe Saintjevin, épouse Louis Houllier (§154). Source : arbre jacquesmarly (vérifié fiche par fiche §155)."],
    cls="mention",
    pdoc=doc("saintjevin","marguerite"))
add("pere-inconnu-anne-guillaume", 11, "etienne", "Père inconnu",
    "Endécaïeul (père de Anne Guillaume)",
    "Père de Anne Guillaume · Identité inconnue (souche)",
    facts=["Fiche propre d'Anne Guillaume lue §155 : aucune section Parents affichée (v.1695 – v.1740, × Jean Regnauld) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §155)."],
    cls="mention",
    pdoc=doc("guillaume","anne"))
add("mere-inconnue-anne-guillaume", 11, "etienne", "Mère inconnue",
    "Endécaïeule (mère de Anne Guillaume)",
    "Mère de Anne Guillaume · Dates inconnues (souche)",
    facts=["Fiche propre d'Anne Guillaume lue §155 : aucune section Parents affichée (v.1695 – v.1740, × Jean Regnauld) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §155)."],
    cls="mention",
    pdoc=doc("guillaume","anne"))
add("pere-inconnu-anne-noel-malancourt", 11, "etienne", "Père inconnu",
    "Endécaïeul (père de Anne Noël)",
    "Père de Anne Noël · Identité inconnue (souche)",
    facts=["Fiche propre d'Anne Noël lue §155 : aucune section Parents affichée (Malancourt, × Louis Didier) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §155)."],
    cls="mention",
    pdoc=doc("noel","anne"))
add("mere-inconnue-anne-noel-malancourt", 11, "etienne", "Mère inconnue",
    "Endécaïeule (mère de Anne Noël)",
    "Mère de Anne Noël · Dates inconnues (souche)",
    facts=["Fiche propre d'Anne Noël lue §155 : aucune section Parents affichée (Malancourt, × Louis Didier) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §155)."],
    cls="mention",
    pdoc=doc("noel","anne"))
add("pere-inconnu-barbe-husson", 11, "etienne", "Père inconnu",
    "Endécaïeul (père de Barbe Husson)",
    "Père de Barbe Husson · Identité inconnue (souche)",
    facts=["Fiche propre de Barbe Husson lue §155 : aucune section Parents affichée (× Nicolas Jonvot le 17/01/1684 à Saint-Mihiel) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §155)."],
    cls="mention",
    pdoc=doc("husson","barbe"))
add("mere-inconnue-barbe-husson", 11, "etienne", "Mère inconnue",
    "Endécaïeule (mère de Barbe Husson)",
    "Mère de Barbe Husson · Dates inconnues (souche)",
    facts=["Fiche propre de Barbe Husson lue §155 : aucune section Parents affichée (× Nicolas Jonvot le 17/01/1684 à Saint-Mihiel) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §155)."],
    cls="mention",
    pdoc=doc("husson","barbe"))
add("pere-inconnu-francois-etienne-1680", 11, "etienne", "Père inconnu",
    "Endécaïeul (père de François Étienne)",
    "Père de François Étienne · Identité inconnue (souche)",
    facts=["Fiche propre de François Étienne de Saint-Mihiel lue §155 : aucune section Parents affichée (v.1680 – v.1729, × Marie Bonmarin) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §155)."],
    cls="mention",
    pdoc=doc("etienne","francois"))
add("mere-inconnue-francois-etienne-1680", 11, "etienne", "Mère inconnue",
    "Endécaïeule (mère de François Étienne)",
    "Mère de François Étienne · Dates inconnues (souche)",
    facts=["Fiche propre de François Étienne de Saint-Mihiel lue §155 : aucune section Parents affichée (v.1680 – v.1729, × Marie Bonmarin) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §155)."],
    cls="mention",
    pdoc=doc("etienne","francois"))
add("pere-inconnu-helene-charpentier-malancourt", 11, "etienne", "Père inconnu",
    "Endécaïeul (père de Hélène Charpentier)",
    "Père de Hélène Charpentier · Identité inconnue (souche)",
    facts=["Fiche propre d'Hélène Charpentier lue §155 : aucune section Parents affichée (Malancourt – <1746, × Nicolas François) : souches des deux côtés, cartes « mention » insérées. « Charpentier » est ici un patronyme et non le métier de l'unique occurrence AHL (§131) : aucun ancêtre commun prouvé. Source : arbre jacquesmarly (vérifié fiche par fiche §155)."],
    cls="mention",
    pdoc=doc("charpentier","helene"))
add("mere-inconnue-helene-charpentier-malancourt", 11, "etienne", "Mère inconnue",
    "Endécaïeule (mère de Hélène Charpentier)",
    "Mère de Hélène Charpentier · Dates inconnues (souche)",
    facts=["Fiche propre d'Hélène Charpentier lue §155 : aucune section Parents affichée (Malancourt – <1746, × Nicolas François) : souches des deux côtés, cartes « mention » insérées. « Charpentier » est ici un patronyme et non le métier de l'unique occurrence AHL (§131) : aucun ancêtre commun prouvé. Source : arbre jacquesmarly (vérifié fiche par fiche §155)."],
    cls="mention",
    pdoc=doc("charpentier","helene"))
add("pere-inconnu-helene-mauchausse", 11, "etienne", "Père inconnu",
    "Endécaïeul (père de Hélène Mauchausse)",
    "Père de Hélène Mauchausse · Identité inconnue (souche)",
    facts=["Fiche propre d'Hélène Mauchausse lue §155 : aucune section Parents affichée (Malancourt – <1745, × Pierre Lahausse) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §155)."],
    cls="mention",
    pdoc=doc("mauchausse","helene"))
add("mere-inconnue-helene-mauchausse", 11, "etienne", "Mère inconnue",
    "Endécaïeule (mère de Hélène Mauchausse)",
    "Mère de Hélène Mauchausse · Dates inconnues (souche)",
    facts=["Fiche propre d'Hélène Mauchausse lue §155 : aucune section Parents affichée (Malancourt – <1745, × Pierre Lahausse) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §155)."],
    cls="mention",
    pdoc=doc("mauchausse","helene"))
add("pere-inconnu-jean-jouron-1680", 11, "etienne", "Père inconnu",
    "Endécaïeul (père de Jean Jouron)",
    "Père de Jean Jouron · Identité inconnue (souche)",
    facts=["Fiche propre oc=1 de Jean Jouron lue §155 (défaut = Jean Jouron v.1749 × Barbe Renouard, son petit-fils, écarté) : aucune section Parents affichée (v.1680 Malancourt – 1736, × Nicole Regnauld) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §155)."],
    cls="mention",
    pdoc=doc("jouron","jean",1))
add("mere-inconnue-jean-jouron-1680", 11, "etienne", "Mère inconnue",
    "Endécaïeule (mère de Jean Jouron)",
    "Mère de Jean Jouron · Dates inconnues (souche)",
    facts=["Fiche propre oc=1 de Jean Jouron lue §155 (défaut = Jean Jouron v.1749 × Barbe Renouard, son petit-fils, écarté) : aucune section Parents affichée (v.1680 Malancourt – 1736, × Nicole Regnauld) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §155)."],
    cls="mention",
    pdoc=doc("jouron","jean",1))
add("pere-inconnu-jean-regnauld-1695", 11, "etienne", "Père inconnu",
    "Endécaïeul (père de Jean Regnauld)",
    "Père de Jean Regnauld · Identité inconnue (souche)",
    facts=["Fiche propre de Jean Regnauld lue §155 : aucune section Parents affichée (v.1695 Malancourt – v.1740, × Anne Guillaume, puis Anne Caillard portée sur sa fiche) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §155)."],
    cls="mention",
    pdoc=doc("regnauld","jean"))
add("mere-inconnue-jean-regnauld-1695", 11, "etienne", "Mère inconnue",
    "Endécaïeule (mère de Jean Regnauld)",
    "Mère de Jean Regnauld · Dates inconnues (souche)",
    facts=["Fiche propre de Jean Regnauld lue §155 : aucune section Parents affichée (v.1695 Malancourt – v.1740, × Anne Guillaume, puis Anne Caillard portée sur sa fiche) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §155)."],
    cls="mention",
    pdoc=doc("regnauld","jean"))
add("pere-inconnu-jeanne-boulanger", 11, "etienne", "Père inconnu",
    "Endécaïeul (père de Jeanne Boulanger)",
    "Père de Jeanne Boulanger · Identité inconnue (souche)",
    facts=["Fiche propre de Jeanne Boulanger lue §155 : aucune section Parents affichée (poss. 1690 – v.1733, × François Jolicor le 27/01/1705) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §155)."],
    cls="mention",
    pdoc=doc("boulanger","jeanne"))
add("mere-inconnue-jeanne-boulanger", 11, "etienne", "Mère inconnue",
    "Endécaïeule (mère de Jeanne Boulanger)",
    "Mère de Jeanne Boulanger · Dates inconnues (souche)",
    facts=["Fiche propre de Jeanne Boulanger lue §155 : aucune section Parents affichée (poss. 1690 – v.1733, × François Jolicor le 27/01/1705) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §155)."],
    cls="mention",
    pdoc=doc("boulanger","jeanne"))
add("pere-inconnu-jeanne-harmand", 11, "etienne", "Père inconnu",
    "Endécaïeul (père de Jeanne Harmand)",
    "Père de Jeanne Harmand · Identité inconnue (souche)",
    facts=["Fiche propre de Jeanne Harmand lue §155 : aucune section Parents affichée (Malancourt, × Nicolas Labbé père) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §155)."],
    cls="mention",
    pdoc=doc("harmand","jeanne"))
add("mere-inconnue-jeanne-harmand", 11, "etienne", "Mère inconnue",
    "Endécaïeule (mère de Jeanne Harmand)",
    "Mère de Jeanne Harmand · Dates inconnues (souche)",
    facts=["Fiche propre de Jeanne Harmand lue §155 : aucune section Parents affichée (Malancourt, × Nicolas Labbé père) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §155)."],
    cls="mention",
    pdoc=doc("harmand","jeanne"))
add("pere-inconnu-jeanne-mouton-malancourt", 11, "etienne", "Père inconnu",
    "Endécaïeul (père de Jeanne Mouton)",
    "Père de Jeanne Mouton · Identité inconnue (souche)",
    facts=["Fiche propre de Jeanne Mouton lue §155 : aucune section Parents affichée (Malancourt – <1719, × Pierre Arnould) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §155)."],
    cls="mention",
    pdoc=doc("mouton","jeanne"))
add("mere-inconnue-jeanne-mouton-malancourt", 11, "etienne", "Mère inconnue",
    "Endécaïeule (mère de Jeanne Mouton)",
    "Mère de Jeanne Mouton · Dates inconnues (souche)",
    facts=["Fiche propre de Jeanne Mouton lue §155 : aucune section Parents affichée (Malancourt – <1719, × Pierre Arnould) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §155)."],
    cls="mention",
    pdoc=doc("mouton","jeanne"))
add("pere-inconnu-louis-didier-malancourt", 11, "etienne", "Père inconnu",
    "Endécaïeul (père de Louis Didier)",
    "Père de Louis Didier · Identité inconnue (souche)",
    facts=["Fiche propre de Louis Didier lue §155 : aucune section Parents affichée (Malancourt, × Anne Noël) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §155)."],
    cls="mention",
    pdoc=doc("didier","louis"))
add("mere-inconnue-louis-didier-malancourt", 11, "etienne", "Mère inconnue",
    "Endécaïeule (mère de Louis Didier)",
    "Mère de Louis Didier · Dates inconnues (souche)",
    facts=["Fiche propre de Louis Didier lue §155 : aucune section Parents affichée (Malancourt, × Anne Noël) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §155)."],
    cls="mention",
    pdoc=doc("didier","louis"))
add("pere-inconnu-marie-bonmarin", 11, "etienne", "Père inconnu",
    "Endécaïeul (père de Marie Bonmarin)",
    "Père de Marie Bonmarin · Identité inconnue (souche)",
    facts=["Fiche propre de Marie Bonmarin lue §155 : aucune section Parents affichée (v.1680 – <1729, × François Étienne) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §155)."],
    cls="mention",
    pdoc=doc("bonmarin","marie"))
add("mere-inconnue-marie-bonmarin", 11, "etienne", "Mère inconnue",
    "Endécaïeule (mère de Marie Bonmarin)",
    "Mère de Marie Bonmarin · Dates inconnues (souche)",
    facts=["Fiche propre de Marie Bonmarin lue §155 : aucune section Parents affichée (v.1680 – <1729, × François Étienne) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §155)."],
    cls="mention",
    pdoc=doc("bonmarin","marie"))
add("pere-inconnu-nicolas-francois-malancourt", 11, "etienne", "Père inconnu",
    "Endécaïeul (père de Nicolas François)",
    "Père de Nicolas François · Identité inconnue (souche)",
    facts=["Fiche propre de Nicolas François lue §155 : aucune section Parents affichée (Malancourt – <1746, × Hélène Charpentier) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §155)."],
    cls="mention",
    pdoc=doc("francois","nicolas"))
add("mere-inconnue-nicolas-francois-malancourt", 11, "etienne", "Mère inconnue",
    "Endécaïeule (mère de Nicolas François)",
    "Mère de Nicolas François · Dates inconnues (souche)",
    facts=["Fiche propre de Nicolas François lue §155 : aucune section Parents affichée (Malancourt – <1746, × Hélène Charpentier) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §155)."],
    cls="mention",
    pdoc=doc("francois","nicolas"))
add("pere-inconnu-nicolas-jonvot", 11, "etienne", "Père inconnu",
    "Endécaïeul (père de Nicolas Jonvot)",
    "Père de Nicolas Jonvot · Identité inconnue (souche)",
    facts=["Fiche propre de Nicolas Jonvot lue §155 : aucune section Parents affichée (× Barbe Husson le 17/01/1684 à Saint-Mihiel) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §155)."],
    cls="mention",
    pdoc=doc("jonvot","nicolas"))
add("mere-inconnue-nicolas-jonvot", 11, "etienne", "Mère inconnue",
    "Endécaïeule (mère de Nicolas Jonvot)",
    "Mère de Nicolas Jonvot · Dates inconnues (souche)",
    facts=["Fiche propre de Nicolas Jonvot lue §155 : aucune section Parents affichée (× Barbe Husson le 17/01/1684 à Saint-Mihiel) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §155)."],
    cls="mention",
    pdoc=doc("jonvot","nicolas"))
add("pere-inconnu-nicolas-labbe-avant1758", 11, "etienne", "Père inconnu",
    "Endécaïeul (père de Nicolas Labbé)",
    "Père de Nicolas Labbé · Identité inconnue (souche)",
    facts=["Fiche propre de Nicolas Labbé père lue §155 (défaut = homonyme homonyme junior, fils du couple, dont la fiche porte les Parents Nicolas père × Jeanne Harmand) : aucune section Parents affichée (Malancourt – <1758, × Jeanne Harmand) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §155)."],
    cls="mention",
    pdoc=doc("labbe","nicolas"))
add("mere-inconnue-nicolas-labbe-avant1758", 11, "etienne", "Mère inconnue",
    "Endécaïeule (mère de Nicolas Labbé)",
    "Mère de Nicolas Labbé · Dates inconnues (souche)",
    facts=["Fiche propre de Nicolas Labbé père lue §155 (défaut = homonyme homonyme junior, fils du couple, dont la fiche porte les Parents Nicolas père × Jeanne Harmand) : aucune section Parents affichée (Malancourt – <1758, × Jeanne Harmand) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §155)."],
    cls="mention",
    pdoc=doc("labbe","nicolas"))
add("pere-inconnu-nicole-regnauld", 11, "etienne", "Père inconnu",
    "Endécaïeul (père de Nicole Regnauld)",
    "Père de Nicole Regnauld · Identité inconnue (souche)",
    facts=["Fiche propre de Nicole Regnauld lue §155 : aucune section Parents affichée (v.1695 Malancourt – v.1718, × Jean Jouron) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §155)."],
    cls="mention",
    pdoc=doc("regnauld","nicole"))
add("mere-inconnue-nicole-regnauld", 11, "etienne", "Mère inconnue",
    "Endécaïeule (mère de Nicole Regnauld)",
    "Mère de Nicole Regnauld · Dates inconnues (souche)",
    facts=["Fiche propre de Nicole Regnauld lue §155 : aucune section Parents affichée (v.1695 Malancourt – v.1718, × Jean Jouron) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §155)."],
    cls="mention",
    pdoc=doc("regnauld","nicole"))
add("pere-inconnu-pierre-arnould-1749", 11, "etienne", "Père inconnu",
    "Endécaïeul (père de Pierre Arnould)",
    "Père de Pierre Arnould · Identité inconnue (souche)",
    facts=["Fiche propre de Pierre Arnould lue §155 : Pierre †<1749 × Jeanne Mouton, père de Nicolas — fiche par défaut de ce prénom = son fils homonyme Pierre Arnould (× Marie Jeanne Jouron le 12/01/1779, dont Parents Nicolas Arnould × Marguerite Saintjevin déjà en arbre via Pierre Arnould lui-même, §112), homonyme écarté pour cette fiche. Aucune section Parents affichée (Malancourt – <1749) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §155)."],
    cls="mention",
    pdoc=doc("arnould","pierre"))
add("mere-inconnue-pierre-arnould-1749", 11, "etienne", "Mère inconnue",
    "Endécaïeule (mère de Pierre Arnould)",
    "Mère de Pierre Arnould · Dates inconnues (souche)",
    facts=["Fiche propre de Pierre Arnould lue §155 : Pierre †<1749 × Jeanne Mouton, père de Nicolas — fiche par défaut de ce prénom = son fils homonyme Pierre Arnould (× Marie Jeanne Jouron le 12/01/1779, dont Parents Nicolas Arnould × Marguerite Saintjevin déjà en arbre via Pierre Arnould lui-même, §112), homonyme écarté pour cette fiche. Aucune section Parents affichée (Malancourt – <1749) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §155)."],
    cls="mention",
    pdoc=doc("arnould","pierre"))
add("pere-inconnu-pierre-lahausse-avant1745", 11, "etienne", "Père inconnu",
    "Endécaïeul (père de Pierre Lahausse)",
    "Père de Pierre Lahausse · Identité inconnue (souche)",
    facts=["Fiche propre de Pierre Lahausse lue §155 : aucune section Parents affichée (Malancourt – <1745, × Hélène Mauchausse) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §155)."],
    cls="mention",
    pdoc=doc("lahausse","pierre"))
add("mere-inconnue-pierre-lahausse-avant1745", 11, "etienne", "Mère inconnue",
    "Endécaïeule (mère de Pierre Lahausse)",
    "Mère de Pierre Lahausse · Dates inconnues (souche)",
    facts=["Fiche propre de Pierre Lahausse lue §155 : aucune section Parents affichée (Malancourt – <1745, × Hélène Mauchausse) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §155)."],
    cls="mention",
    pdoc=doc("lahausse","pierre"))
add("pere-inconnu-francois-louvent", 13, "etienne", "Père inconnu",
    "Undécaïeul (père de François Louvent)",
    "Père de François Louvent · Identité inconnue (souche)",
    facts=["Fiche propre de François Louvent lue §155 : aucune section Parents affichée (†<1665, × Marie Hacquin, père de Jeanne Louvent ; couple inséré §129, amont non lu jusqu'ici) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §155)."],
    cls="mention",
    pdoc=doc("louvent","francois"))
add("mere-inconnue-francois-louvent", 13, "etienne", "Mère inconnue",
    "Undécaïeule (mère de François Louvent)",
    "Mère de François Louvent · Dates inconnues (souche)",
    facts=["Fiche propre de François Louvent lue §155 : aucune section Parents affichée (†<1665, × Marie Hacquin, père de Jeanne Louvent ; couple inséré §129, amont non lu jusqu'ici) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §155)."],
    cls="mention",
    pdoc=doc("louvent","francois"))
add("pere-inconnu-jeanne-vyard", 13, "etienne", "Père inconnu",
    "Undécaïeul (père de Jeanne Vyard)",
    "Père de Jeanne Vyard · Identité inconnue (souche)",
    facts=["Fiche propre de Jeanne Vyard lue §155 : aucune section Parents affichée (× Jean Jolicor le 24/06/1642 à Neuville-en-Verdunois ; couple inséré §129) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §155)."],
    cls="mention",
    pdoc=doc("vyard","jeanne"))
add("mere-inconnue-jeanne-vyard", 13, "etienne", "Mère inconnue",
    "Undécaïeule (mère de Jeanne Vyard)",
    "Mère de Jeanne Vyard · Dates inconnues (souche)",
    facts=["Fiche propre de Jeanne Vyard lue §155 : aucune section Parents affichée (× Jean Jolicor le 24/06/1642 à Neuville-en-Verdunois ; couple inséré §129) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §155)."],
    cls="mention",
    pdoc=doc("vyard","jeanne"))
add("pere-inconnu-marie-hacquin", 13, "etienne", "Père inconnu",
    "Undécaïeul (père de Marie Hacquin)",
    "Père de Marie Hacquin · Identité inconnue (souche)",
    facts=["Fiche propre de Marie Hacquin lue §155 : aucune section Parents affichée (× François Louvent, mère de Jeanne Louvent ; couple inséré §129) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §155)."],
    cls="mention",
    pdoc=doc("hacquin","marie"))
add("mere-inconnue-marie-hacquin", 13, "etienne", "Mère inconnue",
    "Undécaïeule (mère de Marie Hacquin)",
    "Mère de Marie Hacquin · Dates inconnues (souche)",
    facts=["Fiche propre de Marie Hacquin lue §155 : aucune section Parents affichée (× François Louvent, mère de Jeanne Louvent ; couple inséré §129) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §155)."],
    cls="mention",
    pdoc=doc("hacquin","marie"))
add("pere-inconnu-jean-jolicor-ancien-pere", 13, "etienne", "Père inconnu",
    "Undécaïeul (père de Jean Jolicor)",
    "Père de Jean Jolicor · Identité inconnue (souche)",
    facts=["Fiche propre de Jean Jolicor l'ancien lue §155 (défaut = son fils Jean Jolicor †<1705, dont Parents Jean père × Jeanne Vyard = ce couple (§129) ; le fils est écarté pour cette fiche) : aucune section Parents affichée (†<1665, × Jeanne Vyard le 24/06/1642 à Neuville-en-Verdunois) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §155)."],
    cls="mention",
    pdoc=doc("jolicor","jean"))
add("mere-inconnue-jean-jolicor-ancien-pere", 13, "etienne", "Mère inconnue",
    "Undécaïeule (mère de Jean Jolicor)",
    "Mère de Jean Jolicor · Dates inconnues (souche)",
    facts=["Fiche propre de Jean Jolicor l'ancien lue §155 (défaut = son fils Jean Jolicor †<1705, dont Parents Jean père × Jeanne Vyard = ce couple (§129) ; le fils est écarté pour cette fiche) : aucune section Parents affichée (†<1665, × Jeanne Vyard le 24/06/1642 à Neuville-en-Verdunois) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §155)."],
    cls="mention",
    pdoc=doc("jolicor","jean"))

# ---------- §156 : branches gandy générations 9-10 générations 10-11 + gen11—groupe gen12 — 18 souches, 3 nommés ----------
add("pere-inconnu-antoinette-legros", 10, "gandy", "Père inconnu",
    "Octaïeul (père de Antoinette Legros)",
    "Père de Antoinette Legros · Identité inconnue (souche)",
    facts=["Fiche propre d'Antoinette Legros lue §156 : aucune section Parents affichée (<1787 × Gilbert Chambaraud – <1793) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §156)."],
    cls="mention",
    pdoc=doc("legros","antoinette"))
add("mere-inconnue-antoinette-legros", 10, "gandy", "Mère inconnue",
    "Octaïeule (mère de Antoinette Legros)",
    "Mère de Antoinette Legros · Dates inconnues (souche)",
    facts=["Fiche propre d'Antoinette Legros lue §156 : aucune section Parents affichée (<1787 × Gilbert Chambaraud – <1793) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §156)."],
    cls="mention",
    pdoc=doc("legros","antoinette"))
add("pere-inconnu-antoinette-nadalon", 10, "gandy", "Père inconnu",
    "Octaïeul (père de Antoinette Nadalon)",
    "Père de Antoinette Nadalon · Identité inconnue (souche)",
    facts=["Fiche propre d'Antoinette Nadalon lue §156 : aucune section Parents affichée (× Léonard Tabard) : souches des deux côtés, cartes « mention » insérées. ≠ Marie Nadalon, épouse Pierre Charrière (§120) : aucune parenté posée. Source : arbre jacquesmarly (vérifié fiche par fiche §156)."],
    cls="mention",
    pdoc=doc("nadalon","antoinette"))
add("mere-inconnue-antoinette-nadalon", 10, "gandy", "Mère inconnue",
    "Octaïeule (mère de Antoinette Nadalon)",
    "Mère de Antoinette Nadalon · Dates inconnues (souche)",
    facts=["Fiche propre d'Antoinette Nadalon lue §156 : aucune section Parents affichée (× Léonard Tabard) : souches des deux côtés, cartes « mention » insérées. ≠ Marie Nadalon, épouse Pierre Charrière (§120) : aucune parenté posée. Source : arbre jacquesmarly (vérifié fiche par fiche §156)."],
    cls="mention",
    pdoc=doc("nadalon","antoinette"))
add("pere-inconnu-catherine-michonnet", 10, "gandy", "Père inconnu",
    "Octaïeul (père de Catherine Michonnet)",
    "Père de Catherine Michonnet · Identité inconnue (souche)",
    facts=["Fiche propre de Catherine Michonnet lue §156 : aucune section Parents affichée (× Claude Baron) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §156)."],
    cls="mention",
    pdoc=doc("michonnet","catherine"))
add("mere-inconnue-catherine-michonnet", 10, "gandy", "Mère inconnue",
    "Octaïeule (mère de Catherine Michonnet)",
    "Mère de Catherine Michonnet · Dates inconnues (souche)",
    facts=["Fiche propre de Catherine Michonnet lue §156 : aucune section Parents affichée (× Claude Baron) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §156)."],
    cls="mention",
    pdoc=doc("michonnet","catherine"))
add("pere-inconnu-leonard-tabard", 10, "gandy", "Père inconnu",
    "Octaïeul (père de Léonard Tabard)",
    "Père de Léonard Tabard · Identité inconnue (souche)",
    facts=["Fiche propre de Léonard Tabard lue §156 : aucune section Parents affichée (Aubusson – 24/02/1785 Aubusson, × Antoinette Nadalon ; naissance complétée le 10/11/2016 depuis une publication Heredis) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §156)."],
    cls="mention",
    pdoc=doc("tabard","leonard"))
add("mere-inconnue-leonard-tabard", 10, "gandy", "Mère inconnue",
    "Octaïeule (mère de Léonard Tabard)",
    "Mère de Léonard Tabard · Dates inconnues (souche)",
    facts=["Fiche propre de Léonard Tabard lue §156 : aucune section Parents affichée (Aubusson – 24/02/1785 Aubusson, × Antoinette Nadalon ; naissance complétée le 10/11/2016 depuis une publication Heredis) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §156)."],
    cls="mention",
    pdoc=doc("tabard","leonard"))
add("pere-inconnu-jean-baron", 11, "gandy", "Père inconnu",
    "Endécaïeul (père de Jean Baron)",
    "Père de Jean Baron · Identité inconnue (souche)",
    facts=["Fiche propre de Jean Baron lue §156 : aucune section Parents affichée ; son épouse est portée « ? ? » sur la fiche — la mère de Claude reste inconnue (l'anomalie de dates de Claude relevée §117 : le « 13/04/1809 » affiché est sa date de décès) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §156)."],
    cls="mention",
    pdoc=doc("baron","jean"))
add("mere-inconnue-jean-baron", 11, "gandy", "Mère inconnue",
    "Endécaïeule (mère de Jean Baron)",
    "Mère de Jean Baron · « ? ? » sur la fiche source (souche)",
    facts=["Fiche propre de Jean Baron lue §156 : aucune section Parents affichée ; son épouse est portée « ? ? » sur la fiche — la mère de Claude reste inconnue (l'anomalie de dates de Claude relevée §117 : le « 13/04/1809 » affiché est sa date de décès) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §156)."],
    cls="mention",
    pdoc=doc("baron","jean"))
add("jacques-tanty-156", 11, "gandy", "Jacques Tanty",
    "Endécaïeul (père de Jean Tanty)",
    "Aubusson (Creuse) · Dates inconnues (souche)",
    facts=["Fiche propre de Jacques Tanty lue §156 : Parents non affichés ; maçon relevé sur l'acte de mariage de la fille de Jean (1793, Saint-Alpinien)."],
    pdoc=doc("tanty","jacques"))
add("therese-michonnet-156", 11, "gandy", "Thérèse Michonnet",
    "Endécaïeule (mère de Jean Tanty)",
    "Épouse de Jacques Tanty · Dates inconnues (souche)",
    facts=["Fiche propre de Thérèse Michonnet lue §156 : Parents non affichés."],
    pdoc=doc("michonnet","therese"))
add("pere-inconnu-josephe-soutier", 11, "gandy", "Père inconnu",
    "Endécaïeul (père de Josèphe Soutier)",
    "Père de Josèphe Soutier · Identité inconnue (souche)",
    facts=["Fiche propre de Josèphe Soutier lue §156 : aucune section Parents affichée (18/10/1730 – 25/08/1803 Aubusson, × Silvain Liron le 07/02/1752) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §156)."],
    cls="mention",
    pdoc=doc("soutier","josephe"))
add("mere-inconnue-josephe-soutier", 11, "gandy", "Mère inconnue",
    "Endécaïeule (mère de Josèphe Soutier)",
    "Mère de Josèphe Soutier · Dates inconnues (souche)",
    facts=["Fiche propre de Josèphe Soutier lue §156 : aucune section Parents affichée (18/10/1730 – 25/08/1803 Aubusson, × Silvain Liron le 07/02/1752) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §156)."],
    cls="mention",
    pdoc=doc("soutier","josephe"))
add("jean-lamarche-156", 11, "gandy", "Jean Lamarche",
    "Endécaïeul (père de Léonarde Lamarche)",
    "Dates inconnues (souche)",
    facts=["Fiche propre de Jean Lamarche lue §156 : Parents non affichés."],
    pdoc=doc("lamarche","jean"))
add("anne-richon-156", 11, "gandy", "Anne Richon",
    "Endécaïeule (mère de Léonarde Lamarche)",
    "Épouse de Jean Lamarche · Dates inconnues (souche)",
    facts=["Fiche propre d'Anne Richon lue §156 : Parents non affichés."],
    pdoc=doc("richon","anne"))
add("pere-inconnu-valerie-mondeneix", 11, "gandy", "Père inconnu",
    "Endécaïeul (père de Valérie Mondeneix)",
    "Père de Valérie Mondeneix · Identité inconnue (souche)",
    facts=["Fiche propre de Valérie Mondeneix lue §156 : aucune section Parents affichée (× Gilbert Bourbon) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §156)."],
    cls="mention",
    pdoc=doc("mondeneix","valerie"))
add("mere-inconnue-valerie-mondeneix", 11, "gandy", "Mère inconnue",
    "Endécaïeule (mère de Valérie Mondeneix)",
    "Mère de Valérie Mondeneix · Dates inconnues (souche)",
    facts=["Fiche propre de Valérie Mondeneix lue §156 : aucune section Parents affichée (× Gilbert Bourbon) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §156)."],
    cls="mention",
    pdoc=doc("mondeneix","valerie"))
add("pere-inconnu-annet-fradet", 12, "gandy", "Père inconnu",
    "Décaïeul (père de Annet Fradet)",
    "Père de Annet Fradet · Identité inconnue (souche)",
    facts=["Fiche propre d'Annet Fradet lue §156 : aucune section Parents affichée (v.1698 – 10/08/1765 Saint-Pardoux-le-Neuf, × Martiale Baniard) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §156)."],
    cls="mention",
    pdoc=doc("fradet","annet"))
add("mere-inconnue-annet-fradet", 12, "gandy", "Mère inconnue",
    "Décaïeule (mère de Annet Fradet)",
    "Mère de Annet Fradet · Dates inconnues (souche)",
    facts=["Fiche propre d'Annet Fradet lue §156 : aucune section Parents affichée (v.1698 – 10/08/1765 Saint-Pardoux-le-Neuf, × Martiale Baniard) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §156)."],
    cls="mention",
    pdoc=doc("fradet","annet"))
add("pere-inconnu-gabrielle-deshuillard", 12, "gandy", "Père inconnu",
    "Décaïeul (père de Gabrielle Deshuillard)",
    "Père de Gabrielle Deshuillard · Identité inconnue (souche)",
    facts=["Fiche propre de Gabrielle Deshuillard lue §156 : aucune section Parents affichée (v.1691 – 24/04/1736 Saint-Alpinien, × Léonard Gandy) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §156)."],
    cls="mention",
    pdoc=doc("deshuillard","gabrielle"))
add("mere-inconnue-gabrielle-deshuillard", 12, "gandy", "Mère inconnue",
    "Décaïeule (mère de Gabrielle Deshuillard)",
    "Mère de Gabrielle Deshuillard · Dates inconnues (souche)",
    facts=["Fiche propre de Gabrielle Deshuillard lue §156 : aucune section Parents affichée (v.1691 – 24/04/1736 Saint-Alpinien, × Léonard Gandy) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §156)."],
    cls="mention",
    pdoc=doc("deshuillard","gabrielle"))
add("pere-inconnu-henriette-sommitte", 12, "gandy", "Père inconnu",
    "Décaïeul (père de Henriette Sommitté)",
    "Père de Henriette Sommitté · Identité inconnue (souche)",
    facts=["Fiche propre d'Henriette Sommitté lue §156 : aucune section Parents affichée (× Jean-Louis Liron) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §156)."],
    cls="mention",
    pdoc=doc("sommitte","henriette"))
add("mere-inconnue-henriette-sommitte", 12, "gandy", "Mère inconnue",
    "Décaïeule (mère de Henriette Sommitté)",
    "Mère de Henriette Sommitté · Dates inconnues (souche)",
    facts=["Fiche propre d'Henriette Sommitté lue §156 : aucune section Parents affichée (× Jean-Louis Liron) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §156)."],
    cls="mention",
    pdoc=doc("sommitte","henriette"))
add("pere-inconnu-jean-crepiat-pere", 12, "gandy", "Père inconnu",
    "Décaïeul (père de Jean Crépiat)",
    "Père de Jean Crépiat · Identité inconnue (souche)",
    facts=["Fiche propre oc=1 de Jean Crépiat lue §156 (défaut = son fils homonyme Jean, journalier sur l'acte de décès de René en 1793 et dont les Parents René × Jeanne Bourbon = ce couple ; le fils est écarté pour cette fiche) : aucune section Parents affichée (× Marie Tournisson) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §156)."],
    cls="mention",
    pdoc=doc("crepiat","jean",1))
add("mere-inconnue-jean-crepiat-pere", 12, "gandy", "Mère inconnue",
    "Décaïeule (mère de Jean Crépiat)",
    "Mère de Jean Crépiat · Dates inconnues (souche)",
    facts=["Fiche propre oc=1 de Jean Crépiat lue §156 (défaut = son fils homonyme Jean, journalier sur l'acte de décès de René en 1793 et dont les Parents René × Jeanne Bourbon = ce couple ; le fils est écarté pour cette fiche) : aucune section Parents affichée (× Marie Tournisson) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §156)."],
    cls="mention",
    pdoc=doc("crepiat","jean",1))
add("pere-inconnu-jean-louis-liron", 12, "gandy", "Père inconnu",
    "Décaïeul (père de Jean-Louis Liron)",
    "Père de Jean-Louis Liron · Identité inconnue (souche)",
    facts=["Fiche propre de Jean-Louis Liron lue §156 : aucune section Parents affichée (Aubusson, × Henriette Sommitté) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §156)."],
    cls="mention",
    pdoc=doc("liron","jean + louis"))
add("mere-inconnue-jean-louis-liron", 12, "gandy", "Mère inconnue",
    "Décaïeule (mère de Jean-Louis Liron)",
    "Mère de Jean-Louis Liron · Dates inconnues (souche)",
    facts=["Fiche propre de Jean-Louis Liron lue §156 : aucune section Parents affichée (Aubusson, × Henriette Sommitté) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §156)."],
    cls="mention",
    pdoc=doc("liron","jean + louis"))
add("pere-inconnu-leonard-bourbon", 12, "gandy", "Père inconnu",
    "Décaïeul (père de Léonard Bourbon)",
    "Père de Léonard Bourbon · Identité inconnue (souche)",
    facts=["Fiche propre oc=1 de Léonard Bourbon lue §156 (défaut = homonyme (« Léonard, » avec virgule) × Jeanne Durand, père de Madeleine, écarté) : aucune section Parents affichée (<1730, × ???? Lachaud, père de Jeanne Bourbon) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §156)."],
    cls="mention",
    pdoc=doc("bourbon","leonard",1))
add("mere-inconnue-leonard-bourbon", 12, "gandy", "Mère inconnue",
    "Décaïeule (mère de Léonard Bourbon)",
    "Mère de Léonard Bourbon · Dates inconnues (souche)",
    facts=["Fiche propre oc=1 de Léonard Bourbon lue §156 (défaut = homonyme (« Léonard, » avec virgule) × Jeanne Durand, père de Madeleine, écarté) : aucune section Parents affichée (<1730, × ???? Lachaud, père de Jeanne Bourbon) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §156)."],
    cls="mention",
    pdoc=doc("bourbon","leonard",1))
add("pere-inconnu-leonard-gandy-1679", 12, "gandy", "Père inconnu",
    "Décaïeul (père de Léonard Gandy)",
    "Père de Léonard Gandy · Identité inconnue (souche)",
    facts=["Fiche propre de Léonard Gandy lue §156 : aucune section Parents affichée (v.1679 – 17/10/1729 Saint-Alpinien, × Gabrielle Deshuillard) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §156)."],
    cls="mention",
    pdoc=doc("gandy","leonard"))
add("mere-inconnue-leonard-gandy-1679", 12, "gandy", "Mère inconnue",
    "Décaïeule (mère de Léonard Gandy)",
    "Mère de Léonard Gandy · Dates inconnues (souche)",
    facts=["Fiche propre de Léonard Gandy lue §156 : aucune section Parents affichée (v.1679 – 17/10/1729 Saint-Alpinien, × Gabrielle Deshuillard) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §156)."],
    cls="mention",
    pdoc=doc("gandy","leonard"))
add("antoine-brisebois-156", 12, "gandy", "Antoine Brisebois",
    "Décaïeul (père de Marguerite Brisebois)",
    "Mérinchal (?) · après 02/1729 (souche)",
    facts=["Fiche propre d'Antoine Brisebois lue §156 : Parents non affichés (la piste généalogique de la fiche monte au XVIe s. mais la section Parents portée est celle-ci ; nous ne remontons pas au-delà faute de fiches lues des ancêtres amont)."],
    pdoc=doc("brisebois","antoine"))
add("isabeau-soligna-156", 12, "gandy", "Isabeau Soligna",
    "Décaïeule (mère de Marguerite Brisebois)",
    "Épouse d'Antoine Brisebois · après 1734 (souche)",
    facts=["Fiche propre d'Isabeau Soligna lue §156 : Parents non affichés."],
    pdoc=doc("soligna","isabeau"))
add("pere-inconnu-marie-tournisson", 12, "gandy", "Père inconnu",
    "Décaïeul (père de Marie Tournisson)",
    "Père de Marie Tournisson · Identité inconnue (souche)",
    facts=["Fiche propre de Marie Tournisson lue §156 : aucune section Parents affichée (× Jean Crépiat) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §156)."],
    cls="mention",
    pdoc=doc("tournisson","marie"))
add("mere-inconnue-marie-tournisson", 12, "gandy", "Mère inconnue",
    "Décaïeule (mère de Marie Tournisson)",
    "Mère de Marie Tournisson · Dates inconnues (souche)",
    facts=["Fiche propre de Marie Tournisson lue §156 : aucune section Parents affichée (× Jean Crépiat) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §156)."],
    cls="mention",
    pdoc=doc("tournisson","marie"))
add("pere-inconnu-martiale-baniard", 12, "gandy", "Père inconnu",
    "Décaïeul (père de Martiale Baniard)",
    "Père de Martiale Baniard · Identité inconnue (souche)",
    facts=["Fiche propre de Martiale Baniard lue §156 : aucune section Parents affichée (v.1698 – 13/06/1748 Saint-Pardoux-le-Neuf, × Annet Fradet) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §156)."],
    cls="mention",
    pdoc=doc("baniard","martiale"))
add("mere-inconnue-martiale-baniard", 12, "gandy", "Mère inconnue",
    "Décaïeule (mère de Martiale Baniard)",
    "Mère de Martiale Baniard · Dates inconnues (souche)",
    facts=["Fiche propre de Martiale Baniard lue §156 : aucune section Parents affichée (v.1698 – 13/06/1748 Saint-Pardoux-le-Neuf, × Annet Fradet) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §156)."],
    cls="mention",
    pdoc=doc("baniard","martiale"))

# ---------- §157 : branche petit gen10-11 (8), gen11-12 (4), gen12-13 (7), gen13-14 (10) — 7 nommés, 1 mixte, 21 souches ----------
add("pere-inconnu-anne-bajolos", 11, "petit", "Père inconnu",
    "Endécaïeul (père de Anne Bajolos)",
    "Père de Anne Bajolos · Identité inconnue (souche)",
    facts=["Fiche propre d'Anne Bajolos lue §157 : aucune section Parents affichée (× Claude Bouvier <1770, mère d'Anne Bouvier) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §157)."],
    cls="mention",
    pdoc=doc("bajolos","anne"))
add("mere-inconnue-anne-bajolos", 11, "petit", "Mère inconnue",
    "Endécaïeule (mère de Anne Bajolos)",
    "Mère de Anne Bajolos · Dates inconnues (souche)",
    facts=["Fiche propre d'Anne Bajolos lue §157 : aucune section Parents affichée (× Claude Bouvier <1770, mère d'Anne Bouvier) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §157)."],
    cls="mention",
    pdoc=doc("bajolos","anne"))
add("pere-inconnu-anne-marie-tangeneckert", 11, "petit", "Père inconnu",
    "Endécaïeul (père de Anne Marie Tangeneckert)",
    "Père de Anne Marie Tangeneckert · Identité inconnue (souche)",
    facts=["Fiche propre d'Anne Marie Tangeneckert lue §157 : aucune section Parents affichée (†<1777, × Joseph Joggerts, mère d'Antoine Joggerts <1801) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §157)."],
    cls="mention",
    pdoc=doc("tangeneckert","anne + marie"))
add("mere-inconnue-anne-marie-tangeneckert", 11, "petit", "Mère inconnue",
    "Endécaïeule (mère de Anne Marie Tangeneckert)",
    "Mère de Anne Marie Tangeneckert · Dates inconnues (souche)",
    facts=["Fiche propre d'Anne Marie Tangeneckert lue §157 : aucune section Parents affichée (†<1777, × Joseph Joggerts, mère d'Antoine Joggerts <1801) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §157)."],
    cls="mention",
    pdoc=doc("tangeneckert","anne + marie"))
add("pere-inconnu-claude-bouvier", 11, "petit", "Père inconnu",
    "Endécaïeul (père de Claude Bouvier)",
    "Père de Claude Bouvier · « X BOUVIER » sur la fiche source (souche)",
    facts=["Fiche propre de Claude Bouvier lue §157 : Parents portés « X BOUVIER × ?? » (†<1770, × Anne Bajolos, père d'Anne Bouvier) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §157)."],
    cls="mention",
    pdoc=doc("bouvier","claude"))
add("mere-inconnue-claude-bouvier", 11, "petit", "Mère inconnue",
    "Endécaïeule (mère de Claude Bouvier)",
    "Mère de Claude Bouvier · « ?? » sur la fiche source (souche)",
    facts=["Fiche propre de Claude Bouvier lue §157 : Parents portés « X BOUVIER × ?? » (†<1770, × Anne Bajolos, père d'Anne Bouvier) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §157)."],
    cls="mention",
    pdoc=doc("bouvier","claude"))
add("francois-busselot-157", 11, "petit", "François Busselot",
    "Endécaïeul (père de François Busselot)",
    "v.1675 – 04/04/1754 Trémont-sur-Saulx (souche)",
    facts=["Fiche propre de François Busselot (père) lue §157 : Parents non affichés ; « marguillier » relevé en 1726 sur la fiche du fils."],
    pdoc=doc("busselot","francois"))
add("anne-hance-157", 11, "petit", "Anne Hance",
    "Endécaïeule (mère de François Busselot)",
    "18/01/1677 – 18/07/1754 · Épouse de François Busselot (souche)",
    facts=["Fiche propre d'Anne Hance lue §157 : Parents non affichés."],
    pdoc=doc("hance","anne"))
add("pere-inconnu-francoise-etienne", 11, "petit", "Père inconnu",
    "Endécaïeul (père de Françoise Étienne)",
    "Père de Françoise Étienne · Identité inconnue (souche)",
    facts=["Fiche propre oc=1 de Françoise Étienne lue §157 : aucune section Parents affichée (× Claude Petit <1770 ; mère de Jean Étienne Petit v.1731 et de Nicolas Petit, °07/07/1739 Bar-le-Duc – †<1801) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §157)."],
    cls="mention",
    pdoc=doc("etienne","francoise",1))
add("mere-inconnue-francoise-etienne", 11, "petit", "Mère inconnue",
    "Endécaïeule (mère de Françoise Étienne)",
    "Mère de Françoise Étienne · Dates inconnues (souche)",
    facts=["Fiche propre oc=1 de Françoise Étienne lue §157 : aucune section Parents affichée (× Claude Petit <1770 ; mère de Jean Étienne Petit v.1731 et de Nicolas Petit, °07/07/1739 Bar-le-Duc – †<1801) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §157)."],
    cls="mention",
    pdoc=doc("etienne","francoise",1))
add("martin-maxe-157", 11, "petit", "Martin Maxe",
    "Endécaïeul (père de Jean Baptiste Maxe)",
    "Dates inconnues (souche)",
    facts=["Fiche propre de Martin Maxe lue §157 : Parents non affichés."],
    pdoc=doc("maxe","martin"))
add("francoise-baltazard-157", 11, "petit", "Françoise Baltazard",
    "Endécaïeule (mère de Jean Baptiste Maxe)",
    "Épouse de Martin Maxe · Dates inconnues (souche)",
    facts=["Fiche propre de Françoise Baltazard lue §157 : Parents non affichés."],
    pdoc=doc("baltazard","francoise"))
add("pere-inconnu-joseph-joggerts", 11, "petit", "Père inconnu",
    "Endécaïeul (père de Joseph Joggerts)",
    "Père de Joseph Joggerts · Identité inconnue (souche)",
    facts=["Fiche propre de Joseph Joggerts lue §157 : aucune section Parents affichée (× Anne Marie Tangeneckert <1777, père d'Antoine Joggerts <1801) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §157)."],
    cls="mention",
    pdoc=doc("joggerts","joseph"))
add("mere-inconnue-joseph-joggerts", 11, "petit", "Mère inconnue",
    "Endécaïeule (mère de Joseph Joggerts)",
    "Mère de Joseph Joggerts · Dates inconnues (souche)",
    facts=["Fiche propre de Joseph Joggerts lue §157 : aucune section Parents affichée (× Anne Marie Tangeneckert <1777, père d'Antoine Joggerts <1801) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §157)."],
    cls="mention",
    pdoc=doc("joggerts","joseph"))
add("charles-couchot-157", 11, "petit", "Charles Couchot",
    "Endécaïeul (père de Marie Anne Couchot)",
    "21/03/1669 (souche)",
    facts=["Fiche propre de Charles Couchot lue §157 : Parents non affichés."],
    pdoc=doc("couchot","charles"))
add("marie-anne-leclerc-157", 11, "petit", "Marie Anne Leclerc",
    "Endécaïeule (mère de Marie Anne Couchot)",
    "15/08/1669 · Épouse de Charles Couchot (souche)",
    facts=["Fiche propre de Marie Anne Leclerc lue §157 : Parents non affichés."],
    pdoc=doc("leclerc","marie + anne"))
add("claude-remy-157", 12, "petit", "Claude Remy",
    "Décaïeul (père de Catherine Remy)",
    "Dates inconnues (souche)",
    facts=["Fiche propre de Claude Remy lue §157 : Parents non affichés."],
    pdoc=doc("remy","claude"))
add("anne-chambredieu-157", 12, "petit", "Anne Chambredieu",
    "Décaïeule (mère de Catherine Remy)",
    "Épouse de Claude Remy · Dates inconnues (souche)",
    facts=["Fiche propre d'Anne Chambredieu lue §157 : Parents non affichés."],
    pdoc=doc("chambredieu","anne"))
add("claude-seroux-157", 12, "petit", "Claude Seroux",
    "Décaïeul (père de Françoise Seroux)",
    "v.1650 (souche)",
    facts=["Fiche propre de Claude Seroux lue §157 : Parents non affichés."],
    pdoc=doc("seroux","claude"))
add("marie-jacquet-157", 12, "petit", "Marie Jacquet",
    "Décaïeule (mère de Françoise Seroux)",
    "v.1660 · Épouse de Claude Seroux (souche)",
    facts=["Fiche propre de Marie Jacquet lue §157 : Parents non affichés."],
    pdoc=doc("jacquet","marie"))
add("pere-inconnu-jean-petit-1672", 12, "petit", "Père inconnu",
    "Décaïeul (père de Jean Petit)",
    "Père de Jean Petit · Identité inconnue (souche)",
    facts=["Fiche propre de Jean Petit (v.1672 Haironville, × Catherine Remy le 16/05/1702 Bar-le-Duc) introuvable §157 : défaut et oc=1 à 7 lus et écartés (défaut : Jean Petit de Belloy-sur-Somme, †1699 ; oc=1 °1707 et oc=2 bapt.1673 à Courcelles-sous-Moyencourt, Picardie ; oc=3 ca1650 Picardie ; oc=4 ca1790, oc=5 « Jean, » ca1789, oc=6 « Jean, » ca1788 tapissier, oc=7 « Jean, » ca1786, Aubusson) — souches des deux côtés, cartes « mention » insérées pointant sur la fiche de Catherine Remy (oc=1) qui le porte ; le bandeau relevé §104 (Jean Petit fils de Didier Petit × Catherine Quinarde, vu sur la fiche du fils Claude) reste non vérifié fiche par fiche, non intégré. Source : arbre jacquesmarly (vérifié fiche par fiche §157)."],
    cls="mention",
    pdoc=doc("remy","catherine",1))
add("mere-inconnue-jean-petit-1672", 12, "petit", "Mère inconnue",
    "Décaïeule (mère de Jean Petit)",
    "Mère de Jean Petit · Dates inconnues (souche)",
    facts=["Fiche propre de Jean Petit (v.1672 Haironville, × Catherine Remy le 16/05/1702 Bar-le-Duc) introuvable §157 : défaut et oc=1 à 7 lus et écartés (défaut : Jean Petit de Belloy-sur-Somme, †1699 ; oc=1 °1707 et oc=2 bapt.1673 à Courcelles-sous-Moyencourt, Picardie ; oc=3 ca1650 Picardie ; oc=4 ca1790, oc=5 « Jean, » ca1789, oc=6 « Jean, » ca1788 tapissier, oc=7 « Jean, » ca1786, Aubusson) — souches des deux côtés, cartes « mention » insérées pointant sur la fiche de Catherine Remy (oc=1) qui le porte ; le bandeau relevé §104 (Jean Petit fils de Didier Petit × Catherine Quinarde, vu sur la fiche du fils Claude) reste non vérifié fiche par fiche, non intégré. Source : arbre jacquesmarly (vérifié fiche par fiche §157)."],
    cls="mention",
    pdoc=doc("remy","catherine",1))
add("francois-dalichamps-157", 12, "petit", "François Dalichamps",
    "Décaïeul (père de Simon Dalichamp)",
    "v.1639 – 16/10/1705 (souche)",
    facts=["Fiche propre de François Dalichamps lue §157 : Parents non affichés."],
    pdoc=doc("dalichamps","francois"))
add("anne-morel-157", 12, "petit", "Anne Morel",
    "Décaïeule (mère de Simon Dalichamp)",
    "v.1641 – 08/07/1716 · Épouse de François Dalichamps (souche)",
    facts=["Fiche propre d'Anne Morel lue §157 : Parents non affichés."],
    pdoc=doc("morel","anne"))
add("pere-inconnu-anne-goujat", 13, "petit", "Père inconnu",
    "Undécaïeul (père de Anne Goujat)",
    "Père de Anne Goujat · Identité inconnue (souche)",
    facts=["Fiche propre d'Anne Goujat lue §157 : aucune section Parents affichée (× Simon Gruyer, mère de Nicolas Gruyer †<1749 ; import CRIQUET92 du 12/12/2016, sans dates) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §157)."],
    cls="mention",
    pdoc=doc("goujat","anne"))
add("mere-inconnue-anne-goujat", 13, "petit", "Mère inconnue",
    "Undécaïeule (mère de Anne Goujat)",
    "Mère de Anne Goujat · Dates inconnues (souche)",
    facts=["Fiche propre d'Anne Goujat lue §157 : aucune section Parents affichée (× Simon Gruyer, mère de Nicolas Gruyer †<1749 ; import CRIQUET92 du 12/12/2016, sans dates) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §157)."],
    cls="mention",
    pdoc=doc("goujat","anne"))
add("pere-inconnu-anne-mitouart", 13, "petit", "Père inconnu",
    "Undécaïeul (père de Anne Mitouart)",
    "Père de Anne Mitouart · Identité inconnue (souche)",
    facts=["Fiche propre d'Anne Mitouart lue §157 : aucune section Parents affichée († sans date affichée, × Jean Jacquot, mère de Marie Jacquot †<1732) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §157)."],
    cls="mention",
    pdoc=doc("mitouart","anne"))
add("mere-inconnue-anne-mitouart", 13, "petit", "Mère inconnue",
    "Undécaïeule (mère de Anne Mitouart)",
    "Mère de Anne Mitouart · Dates inconnues (souche)",
    facts=["Fiche propre d'Anne Mitouart lue §157 : aucune section Parents affichée († sans date affichée, × Jean Jacquot, mère de Marie Jacquot †<1732) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §157)."],
    cls="mention",
    pdoc=doc("mitouart","anne"))
add("pere-inconnu-elisabeth-maginot-briel", 13, "petit", "Père inconnu",
    "Undécaïeul (père de Élisabeth Maginot)",
    "Père de Élisabeth Maginot · Identité inconnue (souche)",
    facts=["Fiche propre d'Élisabeth Maginot lue §157 : aucune section Parents affichée (v.1664 – 05/06/1714 Bar-le-Duc Notre-Dame, × Jean Briel le 07/06/1689 ; mère d'Anne Briel °21/03/1671 – anomalie conservée des dates source : parents âgés de 6-7 ans à la naissance, dates telles quelles) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §157)."],
    cls="mention",
    pdoc=doc("maginot","elisabeth"))
add("mere-inconnue-elisabeth-maginot-briel", 13, "petit", "Mère inconnue",
    "Undécaïeule (mère de Élisabeth Maginot)",
    "Mère de Élisabeth Maginot · Dates inconnues (souche)",
    facts=["Fiche propre d'Élisabeth Maginot lue §157 : aucune section Parents affichée (v.1664 – 05/06/1714 Bar-le-Duc Notre-Dame, × Jean Briel le 07/06/1689 ; mère d'Anne Briel °21/03/1671 – anomalie conservée des dates source : parents âgés de 6-7 ans à la naissance, dates telles quelles) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §157)."],
    cls="mention",
    pdoc=doc("maginot","elisabeth"))
add("pere-inconnu-francoise-claude", 13, "petit", "Père inconnu",
    "Undécaïeul (père de Françoise Claude)",
    "Père de Françoise Claude · Identité inconnue (souche)",
    facts=["Fiche propre de Françoise Claude lue §157 : aucune section Parents affichée (v.1642 Combles-en-Barrois – 17/04/1720 Combles-en-Barrois, × Pierre Martel avant 1665 ; mère de Françoise (1667), Pierre (1669), Anne (1679) et Nicolle Martel (1684)) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §157)."],
    cls="mention",
    pdoc=doc("claude","francoise"))
add("mere-inconnue-francoise-claude", 13, "petit", "Mère inconnue",
    "Undécaïeule (mère de Françoise Claude)",
    "Mère de Françoise Claude · Dates inconnues (souche)",
    facts=["Fiche propre de Françoise Claude lue §157 : aucune section Parents affichée (v.1642 Combles-en-Barrois – 17/04/1720 Combles-en-Barrois, × Pierre Martel avant 1665 ; mère de Françoise (1667), Pierre (1669), Anne (1679) et Nicolle Martel (1684)) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §157)."],
    cls="mention",
    pdoc=doc("claude","francoise"))
add("pere-inconnu-jean-briel-1665", 13, "petit", "Père inconnu",
    "Undécaïeul (père de Jean Briel)",
    "Père de Jean Briel · Identité inconnue (souche)",
    facts=["Fiche propre de Jean Briel lue §157 : aucune section Parents affichée (v.1665 – 14/09/1737, × Élisabeth Maginot le 07/06/1689 Bar-le-Duc Notre-Dame ; père d'Anne Briel °1671 — anomalie conservée des dates source) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §157)."],
    cls="mention",
    pdoc=doc("briel","jean"))
add("mere-inconnue-jean-briel-1665", 13, "petit", "Mère inconnue",
    "Undécaïeule (mère de Jean Briel)",
    "Mère de Jean Briel · Dates inconnues (souche)",
    facts=["Fiche propre de Jean Briel lue §157 : aucune section Parents affichée (v.1665 – 14/09/1737, × Élisabeth Maginot le 07/06/1689 Bar-le-Duc Notre-Dame ; père d'Anne Briel °1671 — anomalie conservée des dates source) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §157)."],
    cls="mention",
    pdoc=doc("briel","jean"))
add("pere-inconnu-jean-jacquot-1648", 13, "petit", "Père inconnu",
    "Undécaïeul (père de Jean Jacquot)",
    "Père de Jean Jacquot · Identité inconnue (souche)",
    facts=["Fiche propre oc=1 de Jean Jacquot lue §157 (défaut = Jean Jacquot, prêtre de Combles-en-Barrois, écarté) : aucune section Parents affichée (v.1648 – 18/03/1732 Bar-le-Duc Notre-Dame, × Anne Mitouart le 16/07/1675, père de Marie Jacquot †<1732) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §157)."],
    cls="mention",
    pdoc=doc("jacquot","jean",1))
add("mere-inconnue-jean-jacquot-1648", 13, "petit", "Mère inconnue",
    "Undécaïeule (mère de Jean Jacquot)",
    "Mère de Jean Jacquot · Dates inconnues (souche)",
    facts=["Fiche propre oc=1 de Jean Jacquot lue §157 (défaut = Jean Jacquot, prêtre de Combles-en-Barrois, écarté) : aucune section Parents affichée (v.1648 – 18/03/1732 Bar-le-Duc Notre-Dame, × Anne Mitouart le 16/07/1675, père de Marie Jacquot †<1732) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §157)."],
    cls="mention",
    pdoc=doc("jacquot","jean",1))
add("pere-inconnu-simon-gruyer", 13, "petit", "Père inconnu",
    "Undécaïeul (père de Simon Gruyer)",
    "Père de Simon Gruyer · Identité inconnue (souche)",
    facts=["Fiche propre de Simon Gruyer lue §157 : aucune section Parents affichée (× Anne Goujat, père de Nicolas Gruyer †<1749 ; sans dates) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §157)."],
    cls="mention",
    pdoc=doc("gruyer","simon"))
add("mere-inconnue-simon-gruyer", 13, "petit", "Mère inconnue",
    "Undécaïeule (mère de Simon Gruyer)",
    "Mère de Simon Gruyer · Dates inconnues (souche)",
    facts=["Fiche propre de Simon Gruyer lue §157 : aucune section Parents affichée (× Anne Goujat, père de Nicolas Gruyer †<1749 ; sans dates) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §157)."],
    cls="mention",
    pdoc=doc("gruyer","simon"))
add("pere-inconnu-anne-jeanne-claude", 14, "petit", "Père inconnu",
    "Duodécaïeul (père de Anne Jeanne Claude)",
    "Père de Anne Jeanne Claude · Identité inconnue (souche)",
    facts=["Fiche propre d'Anne Jeanne Claude lue §157 : aucune section Parents affichée (<1620 – 07/12/1685, × Paul Martel v.1634 Combles-en-Barrois, mère de Pierre Martel °04/12/1641) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §157)."],
    cls="mention",
    pdoc=doc("claude","anne + jeanne"))
add("mere-inconnue-anne-jeanne-claude", 14, "petit", "Mère inconnue",
    "Duodécaïeule (mère de Anne Jeanne Claude)",
    "Mère de Anne Jeanne Claude · Dates inconnues (souche)",
    facts=["Fiche propre d'Anne Jeanne Claude lue §157 : aucune section Parents affichée (<1620 – 07/12/1685, × Paul Martel v.1634 Combles-en-Barrois, mère de Pierre Martel °04/12/1641) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §157)."],
    cls="mention",
    pdoc=doc("claude","anne + jeanne"))
add("pere-inconnu-claude-bardin", 14, "petit", "Père inconnu",
    "Duodécaïeul (père de Claude Bardin)",
    "Père de Claude Bardin · Identité inconnue (souche)",
    facts=["Fiche propre de Claude Bardin lue §157 : aucune section Parents affichée (× Marie Raulin, père de Claudine Bardin ; sans dates ; import benoitrapenne du 05/11/2021) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §157)."],
    cls="mention",
    pdoc=doc("bardin","claude"))
add("mere-inconnue-claude-bardin", 14, "petit", "Mère inconnue",
    "Duodécaïeule (mère de Claude Bardin)",
    "Mère de Claude Bardin · Dates inconnues (souche)",
    facts=["Fiche propre de Claude Bardin lue §157 : aucune section Parents affichée (× Marie Raulin, père de Claudine Bardin ; sans dates ; import benoitrapenne du 05/11/2021) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §157)."],
    cls="mention",
    pdoc=doc("bardin","claude"))
add("pere-inconnu-jacob-baudin", 14, "petit", "Père inconnu",
    "Duodécaïeul (père de Jacob Baudin)",
    "Père de Jacob Baudin · Identité inconnue (souche)",
    facts=["Fiche propre de Jacob Baudin lue §157 : aucune section Parents affichée (× Marie Blaquemin, père de Jean Baudin ; sans dates) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §157)."],
    cls="mention",
    pdoc=doc("baudin","jacob"))
add("mere-inconnue-jacob-baudin", 14, "petit", "Mère inconnue",
    "Duodécaïeule (mère de Jacob Baudin)",
    "Mère de Jacob Baudin · Dates inconnues (souche)",
    facts=["Fiche propre de Jacob Baudin lue §157 : aucune section Parents affichée (× Marie Blaquemin, père de Jean Baudin ; sans dates) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §157)."],
    cls="mention",
    pdoc=doc("baudin","jacob"))
add("pere-inconnu-jean-deconte", 14, "petit", "Père inconnu",
    "Duodécaïeul (père de Jean Deconte)",
    "Père de Jean Deconte · Identité inconnue (souche)",
    facts=["Fiche propre de Jean Deconte lue §157 : aucune section Parents affichée (« Xx, XX, Hollande », × Marie XXXF, père de Gérard Leconte ou Deconte) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §157)."],
    cls="mention",
    pdoc=doc("deconte","jean"))
add("mere-inconnue-jean-deconte", 14, "petit", "Mère inconnue",
    "Duodécaïeule (mère de Jean Deconte)",
    "Mère de Jean Deconte · Dates inconnues (souche)",
    facts=["Fiche propre de Jean Deconte lue §157 : aucune section Parents affichée (« Xx, XX, Hollande », × Marie XXXF, père de Gérard Leconte ou Deconte) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §157)."],
    cls="mention",
    pdoc=doc("deconte","jean"))
add("pere-inconnu-marie-blaquemin", 14, "petit", "Père inconnu",
    "Duodécaïeul (père de Marie Blaquemin)",
    "Père de Marie Blaquemin · Identité inconnue (souche)",
    facts=["Fiche propre de Marie Blaquemin lue §157 : aucune section Parents affichée (× Jacob Baudin, mère de Jean Baudin ; sans dates) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §157)."],
    cls="mention",
    pdoc=doc("blaquemin","marie"))
add("mere-inconnue-marie-blaquemin", 14, "petit", "Mère inconnue",
    "Duodécaïeule (mère de Marie Blaquemin)",
    "Mère de Marie Blaquemin · Dates inconnues (souche)",
    facts=["Fiche propre de Marie Blaquemin lue §157 : aucune section Parents affichée (× Jacob Baudin, mère de Jean Baudin ; sans dates) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §157)."],
    cls="mention",
    pdoc=doc("blaquemin","marie"))
add("pere-inconnu-marie-chevallier", 14, "petit", "Père inconnu",
    "Duodécaïeul (père de Marie Chevallier)",
    "Père de Marie Chevallier · Identité inconnue (souche)",
    facts=["Fiche propre de Marie Chevallier lue §157 : aucune section Parents affichée (Longeville-en-Barrois, × Pierre Sorin, mère de Philipine Sorin °13/08/1662 Longeville-en-Barrois) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §157)."],
    cls="mention",
    pdoc=doc("chevallier","marie"))
add("mere-inconnue-marie-chevallier", 14, "petit", "Mère inconnue",
    "Duodécaïeule (mère de Marie Chevallier)",
    "Mère de Marie Chevallier · Dates inconnues (souche)",
    facts=["Fiche propre de Marie Chevallier lue §157 : aucune section Parents affichée (Longeville-en-Barrois, × Pierre Sorin, mère de Philipine Sorin °13/08/1662 Longeville-en-Barrois) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §157)."],
    cls="mention",
    pdoc=doc("chevallier","marie"))
add("pere-inconnu-marie-inconnue-deconte", 14, "petit", "Père inconnu",
    "Duodécaïeul (père de Marie (nom inconnu))",
    "Père de Marie (nom inconnu) · Identité inconnue (souche)",
    facts=["Fiche propre « Marie XXXF » lue §157 : aucune section Parents affichée (« Xx, XX, Hollande », × Jean Deconte, mère de Gérard Leconte ou Deconte) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §157)."],
    cls="mention",
    pdoc=doc("xxxf","marie"))
add("mere-inconnue-marie-inconnue-deconte", 14, "petit", "Mère inconnue",
    "Duodécaïeule (mère de Marie (nom inconnu))",
    "Mère de Marie (nom inconnu) · Dates inconnues (souche)",
    facts=["Fiche propre « Marie XXXF » lue §157 : aucune section Parents affichée (« Xx, XX, Hollande », × Jean Deconte, mère de Gérard Leconte ou Deconte) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §157)."],
    cls="mention",
    pdoc=doc("xxxf","marie"))
add("pere-inconnu-marie-raulin", 14, "petit", "Père inconnu",
    "Duodécaïeul (père de Marie Raulin)",
    "Père de Marie Raulin · Identité inconnue (souche)",
    facts=["Fiche propre de Marie Raulin lue §157 : aucune section Parents affichée (× Claude Bardin, mère de Claudine Bardin ; sans dates) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §157)."],
    cls="mention",
    pdoc=doc("raulin","marie"))
add("mere-inconnue-marie-raulin", 14, "petit", "Mère inconnue",
    "Duodécaïeule (mère de Marie Raulin)",
    "Mère de Marie Raulin · Dates inconnues (souche)",
    facts=["Fiche propre de Marie Raulin lue §157 : aucune section Parents affichée (× Claude Bardin, mère de Claudine Bardin ; sans dates) : souches des deux côtés, cartes « mention » insérées. Source : arbre jacquesmarly (vérifié fiche par fiche §157)."],
    cls="mention",
    pdoc=doc("raulin","marie"))
add("andre-martel-157", 14, "petit", "André Martel",
    "Duodécaïeul (père de Paul Martel)",
    "1591 – <1646 (souche)",
    facts=["Fiche propre d'André Martel lue §157 : Parents non affichés."],
    pdoc=doc("martel","andre"))
add("jeanne-hurat-157", 14, "petit", "Jeanne Hurat",
    "Duodécaïeule (mère de Paul Martel)",
    "1594 – 28/09/1651 Combles-en-Barrois · Épouse d'André Martel (souche)",
    facts=["Fiche propre de Jeanne Hurat lue §157 : Parents non affichés."],
    pdoc=doc("hurat","jeanne"))
add("pierre-sorin-157", 14, "petit", "Pierre Sorin",
    "Duodécaïeul (père de Pierre Sorin)",
    "v.1615 Longeville-en-Barrois – 23/02/1672 Longeville-en-Barrois, « l'aîné » (souche)",
    facts=["Fiche propre oc=1 de Pierre Sorin (père) lue §157 : Parents non affichés ; épouse portée « ? ? » — ≠ son fils homonyme Pierre Sorin (× Marie Chevallier), aucune confusion posée."],
    pdoc=doc("sorin","pierre",1))
add("mere-inconnue-pierre-sorin", 14, "petit", "Mère inconnue",
    "Duodécaïeule (mère de Pierre Sorin)",
    "Mère de Pierre Sorin · « ? ? » sur la fiche source (souche)",
    facts=["Fiche propre de Pierre Sorin (fils) lue §157 : Parents Pierre Sorin v.1615–1672 × « ? ? » (× Marie Chevallier, père de Philipine Sorin °1662) : père nommé, mère inconnue, carte « mention » insérée pour la mère. Source : arbre jacquesmarly (vérifié fiche par fiche §157)."],
    cls="mention",
    pdoc=doc("sorin","pierre"))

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
    ("g8-radouant", 8, ["claude-radouant", "marguerite-bardot"]),
    ("g9-ettel-a", 9, ["jean-michel-nicolas-ettel", "anne-dorothee-fried"]),
    ("g9-stauffert", 9, ["jean-daniel-stauffert", "marie-salome-menninger"]),
    ("g9-petit", 9, ["nicolas-petit-1739", "anne-bouvier"]),
    ("g9-jogrecht", 9, ["antoine-joggerts", "anne-lecomte"]),
    ("g5-demangin-gp", 5, ["honore-demougin", "sylvie-dupont"]),
    ("g6-rouffanche-gp", 6, ["martial-rouffanche", "marie-nougier"]),
    ("g6-jouron-gp", 6, ["jean-baptiste-jouron", "lucie-poulain"]),
    ("g6-blandin-gp", 6, ["jean-francois-blandin", "anne-marie-louise-arnould"]),
    ("g7-desoudin-gp", 7, ["jean-desoudin", "anne-marie-rose-jouron"]),
    ("g7-etienne-gp", 7, ["nicolas-etienne", "anne-marie-bliard"]),
    ("g7-gandy-gp", 7, ["francois-leger-gandy", "marie-bourbon"]),
    ("g7-chambaraud-gp", 7, ["jean-chambaraud", "anne-bacaud"]),
    ("g7-gendraud-gp", 7, ["pierre-gendreau", "marie-prunevielle"]),
    ("g7-malet-gp", 7, ["jean-francois-malet", "marie-anne-vieille"]),
    ("g7-bossus-gp", 7, ["jean-claude-bossus", "marie-louise-boullenger"]),
    ("g7-leibrock-gp", 7, ["mathias-leibrock", "elisabeth-messner"]),
    ("g7-schaefer-gp", 7, ["jean-georges-schaefer-pere", "barbe-graf"]),
    ("g8-koelle-gp", 8, ["george-koelle", "anne-marguerite-flach"]),
    ("g8-hutin-gp", 8, ["claude-jean-hutin", "jeanne-barbe-bouchon"]),
    ("g8-guion-gp", 8, ["jean-pierre-guion", "jeanne-therese-mini"]),
    ("g8-garaudel-gp", 8, ["claude-garaudel", "marie-catherine-maxe"]),
    ("g8-guery-gp", 8, ["pierre-martin-guery", "marie-anne-michaux"]),
    ("g8-raulet-gp", 8, ["jean-raulet", "jeanne-dauxin"]),
    ("g8-feuerstolz-gp", 8, ["pierre-feuerstolz", "barbe-langenfeld"]),
    ("g9-leser-gp", 9, ["n-leser", "odile-leser"]),
    ("g9-gabilion-gp", 9, ["augustin-gablion", "anne-elisabeth-klein"]),
    ("g9-maxe-gp", 9, ["jean-maxe", "marianne-busselot"]),
    ("g9-langenfeld-gp", 9, ["christophe-langenfeld", "barbe-schmelzer"]),
    ("g9-collin-gp", 9, ["jean-baptiste-collin", "marie-anne-seroux"]),
    ("g9-radouant-gp", 9, ["pierre-radouant", "marguerite-francher"]),
    ("g10-collin-gp", 10, ["andre-collin", "marguerite-mercier"]),
    ("g10-leser-gp", 10, ["leonard-leser", "francoise-meyer"]),
    ("g10-petit-gp", 10, ["claude-petit", "francoise-etienne"]),
    ("g10-bouvier-gp", 10, ["claude-bouvier", "anne-bajolos"]),
    ("g10-joggerts-gp", 10, ["joseph-joggerts", "anne-marie-tangeneckert"]),
    ("g10-lecomte-gp", 10, ["gerard-lecomte", "anne-gruyer"]),
    ("g10-ettel-gp", 10, ["johannes-ettel", "anna-elisabeth-keysser"]),
    ("g10-fried-gp", 10, ["jean-martin-fried", "anne-catherine-silberg"]),
    ("g10-stauffert-gp", 10, ["leonard-stauffert", "marie-barbe-ziegler"]),
    ("g10-menninger-gp", 10, ["georg-heinrich-menninger", "maria-salome-arnold"]),
    ("g11-collin-gp", 11, ["pierre-collin", "claudette-claudin"]),
    ("g11-leser-gp", 11, ["maurice-leser", "catherine-bolla"]),
    ("g11-menninger-gp", 11, ["johann-georg-menninger", "anna-margaretha-gerber"]),
    ("g12-collin-gp", 12, ["jean-collin", "francoise-de-paradis"]),
    ("g12-bolla-gp", 12, ["jacques-bolla", "demuth-honnert"]),
    ("g9-s104-1", 9, ["michel-koelle", "salome-karcher"]),
    ("g9-s104-2", 9, ["jean-philippe-flach", "anne-marie-haehnel"]),
    ("g9-s104-3", 9, ["antoine-huttin", "marguerite-grosdidier"]),
    ("g9-s104-4", 9, ["claude-bouchon-1725", "francoise-jannot"]),
    ("g9-s104-5", 9, ["jean-guyon", "christine-veis"]),
    ("g9-s104-6", 9, ["louis-miny", "marie-jeanne-desjardin"]),
    ("g9-s104-7", 9, ["hiacinte-garaudel", "catherine-maginot"]),
    ("g9-s104-8", 9, ["pierre-guery-1753", "catherine-hodot"]),
    ("g9-s104-9", 9, ["francois-michaux", "therese-derosne"]),
    ("g9-s104-10", 9, ["francois-raulet-1734", "marie-revigny"]),
    ("g9-s104-11", 9, ["nicolas-dauxin-1729", "lucie-janvier"]),
    ("g9-s104-12", 9, ["jean-feuerstolz", "elisabeth-schmitt"]),
    ("g9-s104-13", 9, ["christophe-bardot", "anne-richard"]),
    ("g10-s104-14", 10, ["francois-langenfeld", "odile-boppert"]),
    ("g10-s104-15", 10, ["adam-schmelzer", "ottilia-soulier"]),
    ("g10-s104-16", 10, ["jean-baptiste-maxe", "francoise-dalichamp"]),
    ("g10-s104-17", 10, ["francois-busselot-pere", "marie-anne-couchot"]),
    ("g10-s104-18", 10, ["jean-radouant-1714", "marie-larcher-1713"]),
    ("g10-s104-19", 10, ["claude-prancher-1713", "marie-marson"]),
    ("g10-s104-20", 10, ["nicolas-seroux", "anne-chenu"]),
    ("g11-s104-21", 11, ["jean-petit-1672", "catherine-remy"]),
    ("g11-s105-1", 11, ["jean-jacques-lecompte", "anne-martel"]),
    ("g11-s105-2", 11, ["nicolas-gruyer", "marguerite-baudin"]),
    ("g12-s105-3", 12, ["francois-claudin", "jeanne-toussine"]),
    ("g11-s105-4", 11, ["nicolas-mercier-1691", "agnes-sergent"]),
    ("g7-s105-5", 7, ["jacques-jouron-1768", "elisabeth-desoudin-1768"]),
    ("g7-s105-6", 7, ["nicolas-arnould-1760", "helene-viard"]),
    ("g7-s105-7", 7, ["jean-pallaudeau", "marguerite-tarrier"]),
    ("g8-s106-1", 8, ["francois-bacaud-1788", "marie-tabard"]),
    ("g12-s106-2", 12, ["gerard-leconte-deconte", "claudine-bardin"]),
    ("g12-s106-3", 12, ["pierre-martel-1641", "francoise-claude"]),
    ("g12-s106-4", 12, ["simon-gruyer", "anne-goujat"]),
    ("g12-s106-5", 12, ["jean-baudin", "philipine-sorin"]),
    ("g11-s106-6", 11, ["jean-martin-langenfeld", "marie-appoline-knell"]),
    ("g11-s106-7", 11, ["charles-boppert", "marguerite-baumann"]),
    ("g11-s106-8", 11, ["simon-dalichamp", "francoise-seroux-1684"]),
    ("g12-s106-9", 12, ["nicolas-mercier-1660", "marie-nachot"]),
    ("g7-s106-10", 7, ["pierre-nougier", "francoise-terlaud"]),
    ("g8-s106-11", 8, ["francois-desoudin-1735", "anne-melinette"]),
    ("g8-s106-12", 8, ["antoine-etienne-1740", "marie-francoise-jonveaux"]),
    ("g8-s106-13", 8, ["henri-bliard", "jeanne-cohault"]),
    ("g7-s106-14", 7, ["antoine-jouron-1777", "catherine-deforge"]),
    ("g7-s106-15", 7, ["louis-auguste-poulain", "marie-marguerite-mansiaux"]),
    ("g8-s106-16", 8, ["jean-jouron-1749", "barbe-renouard"]),
    ("g8-s106-17", 8, ["leger-gandy-1800", "marie-kalousset"]),
    ("g8-s106-18", 8, ["francois-bourbon-1790", "marie-liron"]),
    ("g8-s106-19", 8, ["pierre-chambaraud-1787", "marie-baron"]),
    ("g8-s106-20", 8, ["claude-mallet-1699", "genevieve-rousseau"]),
    ("g8-s107-1", 8, ["charles-messner", "catherine-mertz"]),
    ("g8-s107-2", 8, ["jean-georges-schaefer-aine", "barbe-graf-1775"]),
    ("g8-s107-3", 8, ["mathieu-prunevielle", "jeanne-verdier"]),
    ("g7-s107-4", 7, ["francois-blandin", "marie-madeleine-drouet"]),
    ("g7-s107-5", 7, ["jean-arnould-malancourt", "marie-anne-didier"]),
    ("g8-s107-6", 8, ["jean-vieille", "mere-inconnue-vieille"]),
    ("g6-s108-1", 6, ["pere-inconnu-demougin", "marie-louise-demougin-1806"]),
    ("g6-s108-2", 6, ["eugene-nicolas-dupontrone", "victoire-aglae-patte"]),
    ("g13-s108-3", 13, ["jacob-baudin", "marie-blaquemin"]),
    ("g13-s108-4", 13, ["pierre-sorin", "marie-chevallier"]),
    ("g13-s108-5", 13, ["paul-martel", "anne-jeanne-claude"]),
    ("g13-s109-1", 13, ["claude-bardin", "marie-raulin"]),
    ("g12-s109-2", 12, ["jean-adam-baumann", "catherine-freytag"]),
    ("g13-s109-3", 13, ["jean-baumann-1590", "mere-inconnue-jean-adam-baumann"]),
    ("g9-s109-4", 9, ["nicolas-etienne-1710", "christienne-debuisson"]),
    ("g9-s109-5", 9, ["jean-jonvot", "lucie-jolicorps"]),
    ("g9-s109-6", 9, ["jacques-jouron-1695", "barbe-perottin"]),
    ("g9-s109-7", 9, ["jean-renouard-1730", "marguerite-wacquant"]),
    ("g8-s110-1", 8, ["louis-deforge-1730", "marguerite-nicolas-1736"]),
    ("g8-s110-2", 8, ["claude-poulain-1740", "marie-jeanne-pingard"]),
    ("g8-s110-3", 8, ["jean-manciaux-1723", "marguerite-arnould-1727"]),
    ("g9-s110-4", 9, ["thomas-bourbon", "louise-breton"]),
    ("g9-s110-5", 9, ["gabriel-liron-1760", "catherine-charriere"]),
    ("g8-s110-6", 8, ["henry-didier", "marie-francoise-bracquemart"]),
    ("g8-s110-7", 8, ["pierre-arnould-malancourt", "marie-jeanne-jouron"]),
    ("g10-s110-8", 10, ["francois-etienne-1680", "marie-bonmarin"]),
    ("g10-s110-9", 10, ["nicolas-jonvot", "barbe-husson"]),
    ("g7-s110-10", 7, ["leonard-rouffanche-1770", "marguerite-roby"]),
    ("g9-s111-1", 9, ["louis-deforge-1700", "marie-gerard"]),
    ("g8-s113-1", 8, ["francois-gendreau-1772", "francoise-pautry"]),
    ("g9-s113-2", 9, ["louis-nicolas-1706", "marguerite-houllier"]),
    ("g10-s113-3", 10, ["jean-deforge-malancourt", "marguerite-didier"]),
    ("g10-s113-4", 10, ["jean-gerard-malancourt", "jeanne-millet"]),
    ("g9-s113-5", 9, ["martin-arnould", "genevieve-nicolas"]),
    ("g9-s113-6", 9, ["jacques-manciaux-1702", "reine-desoudin"]),
    ("g10-s113-7", 10, ["gilbert-bourbon", "valerie-mondeneix"]),
    ("g10-s113-8", 10, ["silvain-liron", "josephe-soutier"]),
    ("g9-s113-9", 9, ["jacques-didier-malancourt", "marie-jeanne-francois"]),
    ("g9-s113-10", 9, ["nicolas-arnould-1719", "marguerite-saintjevin"]),
    ("g9-s113-11", 9, ["nicolas-bracquemart", "anne-verton"]),
    ("g10-s114-1", 10, ["jean-nicolas-1680", "marguerite-camus-1680"]),
    ("g10-s114-2", 10, ["jean-arnould-1719", "jeanne-dharancy"]),
    ("g10-s114-3", 10, ["robert-manciaux-1665", "jeanne-regnault-1660"]),
    ("g10-s114-4", 10, ["nicolas-desoudin-1670", "barbe-blaise-1674"]),
    ("g10-s114-5", 10, ["louis-didier-malancourt", "anne-noel-malancourt"]),
    ("g10-s114-6", 10, ["nicolas-francois-malancourt", "helene-charpentier-malancourt"]),
    ("g10-s114-7", 10, ["louis-houllier-1680", "barbe-saintjevin-malancourt"]),
    ("g10-s114-8", 10, ["pierre-arnould-1749", "jeanne-mouton-malancourt"]),
    ("g9-s114-9", 9, ["mathieu-gendreau-1712", "jeanne-vazeilles-1740"]),
    ("g9-s114-10", 9, ["jean-poty-1759", "anne-pelissier-1770"]),
    ("g11-s114-11", 11, ["joseph-bourbon-1708", "marguerite-brisebois-1710"]),
    ("g12-s114-12", 12, ["jean-bourbon-1734", "anne-couturas"]),
    ("g11-s114-13", 11, ["jean-louis-liron", "henriette-sommitte"]),
    ("g6-s114-14", 6, ["jean-baptiste-depontrene-1782", "therese-opportune-carbonnier-1779"]),
    ("g13-s114-15", 13, ["jean-deconte", "marie-inconnue-deconte"]),
    ("g9-s115-1", 9, ["nicolas-desoudin-1706", "nicolle-nicolas-1711"]),
    ("g11-s115-2", 11, ["pierre-houllier", "mere-inconnue-houllier"]),
    ("g8-s115-3", 8, ["jacques-jouron-1743", "marie-labbe"]),
    ("g8-s115-4", 8, ["etienne-paleaudeau-1769", "anthoinette-maumy-1771"]),
    ("g8-s115-5", 8, ["pere-inconnu-tarrier", "marie-tarrier-1775"]),
    ("g8-s115-6", 8, ["francois-robit", "marguerite-marlieu"]),
    ("g8-s115-7", 8, ["francois-terlaud", "marie-barathaud"]),
    ("g8-s115-8", 8, ["francois-viard-1730", "elisabeth-mathias-1730"]),
    ("g8-s115-9", 8, ["anthoine-roufanche", "marguerite-grand"]),
    ("g8-s115-10", 8, ["pierre-nougier-pere", "marie-boyer-1743"]),
    ("g7-s116-1", 7, ["nicolas-dupontrone-1777", "marie-honorine-dubois-1790"]),
    ("g7-s116-2", 7, ["pierre-leonard-patte-1784", "marie-anne-cecile-crimont-1792"]),
    ("g9-s116-3", 9, ["francois-tarrier-1746", "marie-maureau-1751"]),
    ("g9-s116-4", 9, ["jacques-jouron-1715", "marguerite-regnauld-1720"]),
    ("g10-s116-5", 10, ["pierre-jouron-1675", "anne-aymee-1675"]),
    ("g9-s116-6", 9, ["nicolas-labbe-1710", "anne-lahausse-1710"]),
    ("g9-s116-7", 9, ["nicolas-viard-1690", "anne-ruet-1690"]),
    ("g10-s116-8", 10, ["pierre-viard-malancourt", "madeleine-varin-malancourt"]),
    ("g9-s117-1", 9, ["jean-melinette-1700", "marie-charpentier-1700"]),
    ("g9-s117-2", 9, ["michel-bacaud-1764", "marie-langlois"]),
    ("g9-s117-3", 9, ["leonard-tabard", "antoinette-nadalon"]),
    ("g9-s117-4", 9, ["francois-rousseau-lachaussee", "marie-francoise-horville"]),
    ("g9-s117-5", 9, ["jean-verdier-1755", "marie-tronche"]),
    ("g9-s117-6", 9, ["francois-kualussek", "anne-marguerite-tanty"]),
    ("g9-s117-7", 9, ["gilbert-chambaraud-1766", "antoinette-legros"]),
    ("g9-s117-8", 9, ["pierre-gandy-1760", "marie-anne-crepiat"]),
    ("g9-s117-9", 9, ["pierre-mallet-avant1670", "marie-lefebure"]),
    ("g9-s117-10", 9, ["antoine-prunevielle-1745", "marguerite-many"]),
    ("g9-s117-11", 9, ["claude-baron-1809", "catherine-michonnet"]),
    ("g10-s117-12", 10, ["jean-baron", "mere-inconnue-baron"]),
    ("g10-s117-13", 10, ["jean-jouron-1680", "nicole-regnauld"]),
    ("g10-s117-14", 10, ["jean-regnauld-1695", "anne-guillaume"]),
    ("g10-s117-15", 10, ["martin-perottin-1690", "marie-caillard"]),
    ("g10-s117-16", 10, ["nicolas-labbe-avant1758", "jeanne-harmand"]),
    ("g10-s117-17", 10, ["pierre-lahausse-avant1745", "helene-mauchausse"]),
    ("g10-s117-18", 10, ["antoine-tarrier-1710", "marguerite-dutrone"]),
    ("g10-s117-19", 10, ["michel-maureau", "marie-verrier"]),
    ("g10-s118-1", 10, ["francois-huttin-1712", "marie-roussel-1719"]),
    ("g10-s118-2", 10, ["joseph-grosdidier-1697", "marguerite-dufour-1700"]),
    ("g10-s118-3", 10, ["philippe-veis", "marie-elisabeth-thisse"]),
    ("g10-s118-4", 10, ["jean-denis-guyon-1702", "anne-marie-chateau"]),
    ("g10-s118-5", 10, ["alexis-desjardin", "therese-morize"]),
    ("g10-s118-6", 10, ["remi-garaudel", "jeanne-maupas"]),
    ("g10-s118-7", 10, ["jean-maginot-1693", "marguerite-pichancourt"]),
    ("g10-s118-8", 10, ["pierre-guery-1726", "barbe-elisabeth-thirion"]),
    ("g10-s118-9", 10, ["claude-hodot-1730", "marie-anne-thirion"]),
    ("g10-s118-10", 10, ["joseph-michaux", "marie-anne-arnould"]),
    ("g10-s118-11", 10, ["francois-derosne-1702", "anne-jussy"]),
    ("g10-s119-1", 10, ["jean-raulet-1707", "marie-gervaise"]),
    ("g10-s119-2", 10, ["claude-revigny", "catherine-humblot"]),
    ("g10-s119-3", 10, ["jean-doxin", "barbe-collignon"]),
    ("g10-s119-4", 10, ["nicolas-janvier-1704", "barbe-bigeard"]),
    ("g10-s119-5", 10, ["nicolas-bardot-1689", "lucie-brichard"]),
    ("g10-s119-6", 10, ["claude-richard-seigneulles", "anne-antoine-1708"]),
    ("g10-s120-1", 10, ["pierre-debuisson-1680", "jeanne-vignolle"]),
    ("g10-s120-2", 10, ["francois-jolicor", "jeanne-boulanger"]),
    ("g10-s120-3", 10, ["etienne-breton-1718", "marie-barberolle"]),
    ("g10-s120-4", 10, ["pierre-charriere", "marie-nadalon"]),
    ("g10-s120-5", 10, ["ligier-vazeilles", "marie-chassaigne"]),
    ("g10-s120-6", 10, ["pierre-poty", "marie-chassagne"]),
    ("g10-s120-7", 10, ["jacques-pelissier-1735", "francoise-bonys"]),
    ("g10-s120-8", 10, ["jacques-ruet", "jeanne-genty"]),
    ("g10-s121-1", 10, ["jean-melinette-pere", "nicole-mauclair"]),
    ("g10-s121-2", 10, ["francois-charpentier-malancourt", "reine-pierson"]),
    ("g10-s121-3", 10, ["etienne-chambaraud", "michelle-ratoury"]),
    ("g11-s121-4", 11, ["jean-pierre-thisse", "marie-elisabeth-pulchen"]),
    ("g11-s121-5", 11, ["edmond-guyon", "anne-bonnerose"]),
    ("g11-s121-6", 11, ["francois-raulet-1665", "marguerite-bisart"]),
    ("g11-s121-7", 11, ["jean-jolicor-ancien", "jeanne-louvent"]),
    ("g11-s121-8", 11, ["francois-vazeille", "marie-jaby"]),
    ("g11-s121-9", 11, ["ligier-chassaigne-1680", "mere-inconnue-chassaigne"]),
    ("g11-s121-10", 11, ["michel-pelissier-pere", "halise-viser"]),
    ("g11-s121-11", 11, ["gilbert-boni", "marie-gendraud-1708"]),
    ("g10-s122-1", 10, ["michel-bacaud-pere", "leonarde-lecour"]),
    ("g10-s122-2", 10, ["georges-kualussek", "elisabeth-chorier"]),
    ("g10-s122-3", 10, ["pierre-gandy-pere", "anne-fradet"]),
    ("g10-s122-4", 10, ["x-mallet-1650", "mere-inconnue-mallet"]),
    ("g10-s122-5", 10, ["x-prunevielle", "mere-inconnue-prunevielle"]),
    ("g10-s122-6", 10, ["guillaume-verdier-1730", "anne-roudet"]),
    ("g10-s123-1", 10, ["x-langlois", "mere-inconnue-langlois"]),
    ("g10-s123-2", 10, ["antoine-tronche", "marguerite-debail"]),
    ("g10-s123-3", 10, ["jean-tanty", "leonarde-lamarche"]),
    ("g10-s123-4", 10, ["rene-crepiat", "jeanne-bourbon-1752"]),
    ("g11-s124-1", 11, ["francois-gervaise-1676", "ludivine-colson"]),
    ("g11-s124-2", 11, ["andre-revigny", "marie-delafaim"]),
    ("g11-s124-3", 11, ["pere-inconnu-humblot", "marguerite-humblot-1665"]),
    ("g11-s124-4", 11, ["nicolas-doxin", "nicolle-galhorgne"]),
    ("g11-s124-5", 11, ["cristophe-collignon", "barbe-cordier"]),
    ("g11-s124-6", 11, ["jean-janvier-1665", "marie-richier"]),
    ("g11-s124-7", 11, ["nicolas-bigeard-1645", "marie-legrosdidier"]),
    ("g11-s124-8", 11, ["noel-bardot-1664", "marguerite-humbert-1665"]),
    ("g11-s124-9", 11, ["jacques-brichard-1652", "jeanne-herbillon"]),
    ("g11-s124-10", 11, ["dominique-richard", "anne-brulefer"]),
    ("g11-s124-11", 11, ["francois-anthoine-1656", "lucie-maginot-1682"]),
    ("g11-s125-1", 11, ["pere-inconnu-huttin-1712", "mere-inconnue-huttin-1712"]),
    ("g11-s125-2", 11, ["germain-roussel", "marie-collignon-1719"]),
    ("g11-s125-3", 11, ["pere-inconnu-grosdidier-1697", "mere-inconnue-grosdidier-1697"]),
    ("g11-s125-4", 11, ["pere-inconnu-dufour-1700", "mere-inconnue-dufour-1700"]),
    ("g11-s126-1", 11, ["pere-inconnu-desjardin", "mere-inconnue-desjardin"]),
    ("g11-s126-2", 11, ["pere-inconnu-morize", "mere-inconnue-morize"]),
    ("g11-s126-3", 11, ["didier-garaudel", "anne-maillot"]),
    ("g11-s126-4", 11, ["hyacinthe-maupas", "marie-jacquot"]),
    ("g11-s126-5", 11, ["jean-maginot-1665", "jeanne-legendre"]),
    ("g11-s126-6", 11, ["jean-pichancourt-1660", "anne-briel"]),
    ("g11-s127-1", 11, ["jean-guery-1698", "anne-arnould-1699"]),
    ("g11-s127-2", 11, ["jacques-thirion-1692", "madeleine-marson"]),
    ("g11-s127-3", 11, ["claude-hodot-1703", "lucie-claude"]),
    ("g11-s127-4", 11, ["sebastien-thirion", "jeanne-demange-1708"]),
    ("g11-s127-5", 11, ["jean-michaux-1667", "marie-barnabe"]),
    ("g11-s127-6", 11, ["nicolas-arnould-1654", "anne-porson"]),
    ("g11-s127-7", 11, ["claude-derosne-1665", "barbe-cousin-1669"]),
    ("g11-s127-8", 11, ["claude-jussy", "marguerite-marie-huvat"]),
    ("g11-s128-1", 11, ["pere-inconnu-debuisson", "mere-inconnue-debuisson"]),
    ("g11-s128-2", 11, ["pere-inconnu-vignolle", "mere-inconnue-vignolle"]),
    ("g11-s128-3", 11, ["pere-inconnu-breton", "mere-inconnue-breton"]),
    ("g11-s128-4", 11, ["pere-inconnu-barberolle", "mere-inconnue-barberolle"]),
    ("g11-s128-5", 11, ["pere-inconnu-charriere", "mere-inconnue-charriere"]),
    ("g11-s128-6", 11, ["pere-inconnu-nadalon", "mere-inconnue-nadalon"]),
    ("g11-s128-7", 11, ["pere-inconnu-poty", "mere-inconnue-poty"]),
    ("g11-s128-8", 11, ["pere-inconnu-chassagne", "mere-inconnue-chassagne"]),
    ("g11-s128-9", 11, ["pere-inconnu-ruet", "mere-inconnue-ruet"]),
    ("g11-s128-10", 11, ["pere-inconnu-genty", "mere-inconnue-genty"]),
    ("g12-s129-1", 12, ["jean-jolicor-ancien-pere", "jeanne-vyard"]),
    ("g12-s129-2", 12, ["francois-louvent", "marie-hacquin"]),
    ("g12-s129-3", 12, ["claude-guyon-achain", "laurence-mage"]),
    ("g12-s129-4", 12, ["lambert-bonnerose", "julienne-suisse-schweizer"]),
    ("g12-s129-5", 12, ["francois-raulet-pere-1665", "claudine-colot"]),
    ("g12-s129-6", 12, ["pere-inconnu-bisart", "mere-inconnue-bisart"]),
    ("g12-s129-7", 12, ["etienne-bony-1680", "catherine-ramade"]),
    ("g12-s129-8", 12, ["pere-inconnu-gendraud", "mere-inconnue-gendraud"]),
    ("g12-s130-1", 12, ["pere-inconnu-thisse", "mere-inconnue-thisse"]),
    ("g12-s130-2", 12, ["pere-inconnu-pulchen", "mere-inconnue-pulchen"]),
    ("g12-s130-3", 12, ["pere-inconnu-vazeille", "mere-inconnue-vazeille"]),
    ("g12-s130-4", 12, ["pere-inconnu-jaby", "mere-inconnue-jaby"]),
    ("g12-s130-5", 12, ["pere-inconnu-pelissier", "mere-inconnue-pelissier"]),
    ("g12-s130-6", 12, ["pere-inconnu-viser", "mere-inconnue-viser"]),
    ("g12-s130-7", 12, ["pere-inconnu-chassaigne", "mere-inconnue-chassaigne-gen12"]),
    ("g11-s131-1", 11, ["pere-inconnu-jean-melinette-pere", "mere-inconnue-jean-melinette-pere"]),
    ("g11-s131-2", 11, ["pere-inconnu-nicole-mauclair", "mere-inconnue-nicole-mauclair"]),
    ("g11-s131-3", 11, ["pere-inconnu-francois-charpentier-malancourt", "mere-inconnue-francois-charpentier-malancourt"]),
    ("g11-s131-4", 11, ["pere-inconnu-reine-pierson", "mere-inconnue-reine-pierson"]),
    ("g11-s131-5", 11, ["pere-inconnu-etienne-chambaraud", "mere-inconnue-etienne-chambaraud"]),
    ("g11-s131-6", 11, ["pere-inconnu-michelle-ratoury", "mere-inconnue-michelle-ratoury"]),
    ("g11-s131-7", 11, ["pere-inconnu-michel-bacaud-pere", "mere-inconnue-michel-bacaud-pere"]),
    ("g11-s131-8", 11, ["pere-inconnu-leonarde-lecour", "mere-inconnue-leonarde-lecour"]),
    ("g11-s131-9", 11, ["pere-inconnu-georges-kualussek", "mere-inconnue-georges-kualussek"]),
    ("g11-s131-10", 11, ["pere-inconnu-elisabeth-chorier", "mere-inconnue-elisabeth-chorier"]),
    ("g11-s131-11", 11, ["leonard-gandy-1679", "gabrielle-deshuillard"]),
    ("g11-s131-12", 11, ["annet-fradet", "martiale-baniard"]),
    ("g11-s132-1", 11, ["francois-gilbert-tronche", "antoinette-gerauld-giraud"]),
    ("g11-s132-2", 11, ["pere-inconnu-debail", "mere-inconnue-debail"]),
    ("g11-s132-3", 11, ["jean-crepiat-pere", "marie-tournisson"]),
    ("g11-s132-4", 11, ["leonard-bourbon", "inconnue-lachaud"]),
    ("g12-s133-1", 12, ["francois-gervaise-pere", "marie-lemosle"]),
    ("g12-s133-2", 12, ["noel-bardot-pere", "gabrielle-estienne"]),
    ("g12-s133-3", 12, ["pere-inconnu-richard-dominique", "mere-inconnue-richard-dominique"]),
    ("g12-s134-1", 12, ["hilaire-colson-aine", "magdelaine-parisot"]),
    ("g12-s134-2", 12, ["pere-inconnu-marie-delafaim", "mere-inconnue-marie-delafaim"]),
    ("g12-s134-3", 12, ["jacques-humblot-1640", "marie-psaume"]),
    ("g12-s134-4", 12, ["pere-inconnu-nicolle-galhorgne", "mere-inconnue-nicolle-galhorgne"]),
    ("g12-s134-5", 12, ["claude-cordier-1640", "catherine-saintin"]),
    ("g12-s134-6", 12, ["pere-inconnu-marie-richier", "mere-inconnue-marie-richier"]),
    ("g12-s134-7", 12, ["jean-legrosdidier-1627", "catherine-leclerc"]),
    ("g12-s134-8", 12, ["francois-humbert-1641", "barbe-marchal"]),
    ("g12-s134-9", 12, ["hubert-herbillon", "mengeotte-noel"]),
    ("g12-s134-10", 12, ["pere-inconnu-anne-brulefer", "mere-inconnue-anne-brulefer"]),
    ("g12-s134-11", 12, ["mengin-maginot", "anne-poyart"]),
    ("g12-s135-1", 12, ["pere-inconnu-andre-revigny", "mere-inconnue-andre-revigny"]),
    ("g12-s135-2", 12, ["pere-inconnu-nicolas-doxin", "mere-inconnue-nicolas-doxin"]),
    ("g12-s135-3", 12, ["anthoine-collignon", "catherine-venard"]),
    ("g12-s135-4", 12, ["jean-janvier-aine", "x-husson"]),
    ("g12-s135-5", 12, ["pere-inconnu-nicolas-bigeard-1645", "mere-inconnue-nicolas-bigeard-1645"]),
    ("g12-s135-6", 12, ["christophe-brichard-1620", "catherine-bazin"]),
    ("g12-s135-7", 12, ["didier-anthoine", "marguerite-rinard"]),
    ("g12-s136-1", 12, ["pere-inconnu-didier-garaudel", "mere-inconnue-didier-garaudel"]),
    ("g12-s136-2", 12, ["pere-inconnu-anne-maillot", "mere-inconnue-anne-maillot"]),
    ("g12-s136-3", 12, ["pere-inconnu-hyacinthe-maupas", "mere-inconnue-hyacinthe-maupas"]),
    ("g12-s136-4", 12, ["jean-jacquot-1648", "anne-mitouart"]),
    ("g12-s136-5", 12, ["pere-inconnu-jean-maginot-1665", "mere-inconnue-jean-maginot-1665"]),
    ("g12-s136-6", 12, ["pere-inconnu-jeanne-legendre", "mere-inconnue-jeanne-legendre"]),
    ("g12-s136-7", 12, ["pere-inconnu-jean-pichancourt-1660", "mere-inconnue-jean-pichancourt-1660"]),
    ("g12-s136-8", 12, ["jean-briel-1665", "elisabeth-maginot-briel"]),
    ("g12-s137-1", 12, ["pere-inconnu-roussel", "mere-inconnue-roussel"]),
    ("g12-s137-2", 12, ["francois-collignon-void", "nicole-cousin"]),
    ("g12-s138-1", 12, ["louis-guery-1663", "francoise-martel"]),
    ("g12-s138-2", 12, ["jean-arnould-combles-1658", "janne-lancelot"]),
    ("g12-s138-3", 12, ["henry-thirion-1660", "anne-granpierre"]),
    ("g12-s138-4", 12, ["ignace-marson", "anne-martin-sommelonne"]),
    ("g12-s138-5", 12, ["claude-haudot-1660", "marguerite-collinet"]),
    ("g12-s138-6", 12, ["laurent-claude-1643", "marguerite-martel"]),
    ("g12-s138-7", 12, ["claude-thirion-1663", "jeanne-martel"]),
    ("g12-s138-8", 12, ["francois-demange-1673", "marguerite-arnould-1678"]),
    ("g12-s139-1", 12, ["pierre-michaux-1645", "nicole-maillard"]),
    ("g12-s139-2", 12, ["nicolas-barnabe-1637", "claudine-barnabe"]),
    ("g12-s139-3", 12, ["claude-arnould-1623", "lucie-derosne"]),
    ("g12-s139-4", 12, ["claude-porson-1631", "francoise-robinot"]),
    ("g12-s139-5", 12, ["claude-derosne-pere", "catherine-milot"]),
    ("g12-s139-6", 12, ["antoine-cousin-1653", "jeanne-martel-cousin"]),
    ("g12-s139-7", 12, ["jean-jussy", "claudine-cl"]),
    ("g12-s139-8", 12, ["claude-huvat", "margueritte-derosne"]),
    ("g10-s140-1", 10, ["pere-inconnu-n-leser", "mere-inconnue-n-leser"]),
    ("g10-s140-2", 10, ["pere-inconnu-augustin-gablion", "mere-inconnue-augustin-gablion"]),
    ("g10-s140-3", 10, ["pere-inconnu-anne-elisabeth-klein", "mere-inconnue-anne-elisabeth-klein"]),
    ("g10-s140-4", 10, ["pere-inconnu-jean-feuerstolz", "mere-inconnue-jean-feuerstolz"]),
    ("g10-s140-5", 10, ["pere-inconnu-elisabeth-schmitt", "mere-inconnue-elisabeth-schmitt"]),
    ("g9-s141-1", 9, ["antoine-palleaudeau", "marie-le-grand"]),
    ("g9-s141-2", 9, ["jean-maumy-1719", "marie-martinot"]),
    ("g9-s141-3", 9, ["jean-roufanche-1698", "catherine-dupuy-1697"]),
    ("g9-s141-4", 9, ["pierre-grand-1692", "marguerite-gautier-1709"]),
    ("g9-s141-5", 9, ["leonard-boyer-la-rose", "jeanne-pacaille"]),
    ("g9-s141-6", 9, ["jean-medard-jouron", "barbe-perottin-medard"]),
    ("g9-s141-7", 9, ["alexandre-mathias-1700", "lucie-toussaint-malancourt"]),
    ("g9-s141-8", 9, ["francois-robit-pere", "mere-inconnue-robit"]),
    ("g9-s141-9", 9, ["pere-inconnu-marguerite-marlieu", "mere-inconnue-marguerite-marlieu"]),
    ("g9-s141-10", 9, ["pere-inconnu-francois-terlaud", "mere-inconnue-francois-terlaud"]),
    ("g9-s141-11", 9, ["pere-inconnu-marie-barathaud", "mere-inconnue-marie-barathaud"]),
    ("g9-s141-12", 9, ["pere-inconnu-pierre-nougier-pere", "mere-inconnue-pierre-nougier-pere"]),
    ("g9-s141-13", 9, ["pere-inconnu-henri-bliard", "mere-inconnue-henri-bliard"]),
    ("g9-s141-14", 9, ["pere-inconnu-jeanne-cohault", "mere-inconnue-jeanne-cohault"]),
    ("g9-s141-15", 9, ["pere-inconnu-charles-messner", "mere-inconnue-charles-messner"]),
    ("g9-s141-16", 9, ["pere-inconnu-catherine-mertz", "mere-inconnue-catherine-mertz"]),
    ("g9-s141-17", 9, ["pere-inconnu-jean-georges-schaefer-aine", "mere-inconnue-jean-georges-schaefer-aine"]),
    ("g9-s141-18", 9, ["pere-inconnu-barbe-graf-1775", "mere-inconnue-barbe-graf-1775"]),
    ("g9-s141-19", 9, ["pere-inconnu-jean-vieille", "mere-inconnue-jean-vieille"]),
    ("g9-s141-20", 9, ["pere-inconnu-claude-poulain-1740", "mere-inconnue-claude-poulain-1740"]),
    ("g9-s141-21", 9, ["pere-inconnu-marie-jeanne-pingard", "mere-inconnue-marie-jeanne-pingard"]),
    ("g8-s142-1", 8, ["jean-baptiste-dupontrone-1740", "marie-agnes-holleville"]),
    ("g8-s142-2", 8, ["jean-baptiste-dubois-1761", "genevieve-boistel"]),
    ("g8-s142-3", 8, ["victor-patrice-patte", "marie-francoise-petronille-petit"]),
    ("g8-s142-4", 8, ["antoine-michel-crimont", "genevieve-bachimont"]),
    ("g8-s142-5", 8, ["pere-inconnu-jean-claude-bossus", "mere-inconnue-jean-claude-bossus"]),
    ("g8-s142-6", 8, ["pere-inconnu-marie-louise-boullenger", "mere-inconnue-marie-louise-boullenger"]),
    ("g8-s142-7", 8, ["pere-inconnu-mathias-leibrock", "mere-inconnue-mathias-leibrock"]),
    ("g8-s142-8", 8, ["pere-inconnu-barbe-graf", "mere-inconnue-barbe-graf"]),
    ("g8-s142-9", 8, ["pere-inconnu-francois-blandin", "mere-inconnue-francois-blandin"]),
    ("g8-s142-10", 8, ["pere-inconnu-marie-madeleine-drouet", "mere-inconnue-marie-madeleine-drouet"]),
    ("g8-s142-11", 8, ["pere-inconnu-nicolas-arnould-1760", "mere-inconnue-nicolas-arnould-1760"]),
    ("g10-s143-1", 10, ["pere-inconnu-michel-koelle", "mere-inconnue-michel-koelle"]),
    ("g10-s143-2", 10, ["pere-inconnu-salome-karcher", "mere-inconnue-salome-karcher"]),
    ("g10-s143-3", 10, ["pere-inconnu-jean-philippe-flach", "mere-inconnue-jean-philippe-flach"]),
    ("g10-s143-4", 10, ["pere-inconnu-anne-marie-haehnel", "mere-inconnue-anne-marie-haehnel"]),
    ("g11-s143-5", 11, ["pere-inconnu-johannes-ettel", "mere-inconnue-johannes-ettel"]),
    ("g11-s143-6", 11, ["pere-inconnu-anna-elisabeth-keysser", "mere-inconnue-anna-elisabeth-keysser"]),
    ("g11-s143-7", 11, ["pere-inconnu-jean-martin-fried", "mere-inconnue-jean-martin-fried"]),
    ("g11-s143-8", 11, ["pere-inconnu-anne-catherine-silberg", "mere-inconnue-anne-catherine-silberg"]),
    ("g11-s143-9", 11, ["pere-inconnu-leonard-stauffert", "mere-inconnue-leonard-stauffert"]),
    ("g11-s143-10", 11, ["pere-inconnu-marie-barbe-ziegler", "mere-inconnue-marie-barbe-ziegler"]),
    ("g11-s143-11", 11, ["pere-inconnu-maria-salome-arnold", "mere-inconnue-maria-salome-arnold"]),
    ("g12-s143-12", 12, ["pere-inconnu-johann-georg-menninger", "mere-inconnue-johann-georg-menninger"]),
    ("g12-s143-13", 12, ["pere-inconnu-anna-margaretha-gerber", "mere-inconnue-anna-margaretha-gerber"]),
    ("g9-s144-1", 9, ["jean-baptiste-dupontrone-1700", "antoinette-quint"]),
    ("g9-s144-2", 9, ["germain-holleville", "marie-jeanne-therese-foure"]),
    ("g9-s144-3", 9, ["honore-dubois", "veronique-trencart"]),
    ("g9-s144-4", 9, ["jacques-boitel", "marie-boisbergue"]),
    ("g9-s144-5", 9, ["jean-baptiste-patte-1714", "genevieve-robaut"]),
    ("g9-s144-6", 9, ["firmin-petit", "marie-jeanne-bachimont"]),
    ("g9-s144-7", 9, ["maurice-crimont-1738", "marie-louise-dubois-crimont"]),
    ("g9-s144-8", 9, ["bruno-bachimont", "marianne-gosset"]),
    ("g10-s145-1", 10, ["jacque-dupontrone", "jeanne-quin"]),
    ("g10-s145-2", 10, ["francois-dubois-belloy", "marguerite-dupontrone-dubois"]),
    ("g10-s145-3", 10, ["claude-trencart-1699", "marie-carat"]),
    ("g10-s145-4", 10, ["nicolas-jean-boitel", "marguerite-du-corroy"]),
    ("g10-s145-5", 10, ["adrien-boisbergue", "marguerite-dupontrone-boisbergue"]),
    ("g10-s145-6", 10, ["jean-philippe-patte", "marie-andrieux"]),
    ("g10-s145-7", 10, ["alexandre-robaut", "marie-vesier"]),
    ("g10-s145-8", 10, ["charles-petit-1674", "catherine-gosset-1677"]),
    ("g10-s145-9", 10, ["pierre-crimont-1696", "charlotte-bachimont"]),
    ("g10-s145-10", 10, ["francois-dubois-1695-courcelles", "marie-jeanne-rohaut"]),
    ("g10-s145-11", 10, ["joseph-bachimont-1688", "marie-morel"]),
    ("g10-s145-12", 10, ["francois-gosset-1679", "louise-catherine-bachimont"]),
    ("g10-s145-13", 10, ["pere-inconnu-antoinette-quint", "mere-inconnue-antoinette-quint"]),
    ("g10-s145-14", 10, ["pere-inconnu-germain-holleville", "mere-inconnue-germain-holleville"]),
    ("g10-s145-15", 10, ["pere-inconnu-marie-jeanne-therese-foure", "mere-inconnue-marie-jeanne-therese-foure"]),
    ("g11-s146-1", 11, ["baltazar-dupontrone", "francoise-belettre"]),
    ("g11-s146-2", 11, ["adrien-dupontrone-avant1675", "marguerite-ambeza"]),
    ("g11-s146-3", 11, ["charle-trencart", "catherine-mortier-trencart"]),
    ("g11-s146-4", 11, ["pierre-du-corroy", "marguerite-mortier-du-corroy"]),
    ("g11-s146-5", 11, ["jacques-boisbergue-1660", "marguerite-corbin"]),
    ("g11-s146-6", 11, ["xxxxx-carat", "mere-inconnue-marie-carat"]),
    ("g11-s146-7", 11, ["pere-inconnu-jeanne-quin", "mere-inconnue-jeanne-quin"]),
    ("g11-s146-8", 11, ["pere-inconnu-francois-dubois-belloy", "mere-inconnue-francois-dubois-belloy"]),
    ("g11-s146-9", 11, ["pere-inconnu-nicolas-jean-boitel", "mere-inconnue-nicolas-jean-boitel"]),
    ("g11-s147-1", 11, ["firmin-patte", "jeanne-rameaux"]),
    ("g11-s147-2", 11, ["nicolas-andrieux", "marie-boucher"]),
    ("g11-s147-3", 11, ["adrien-rohaut", "benoite-marie-corrier"]),
    ("g11-s147-4", 11, ["lucien-adrien-vesier", "marguerite-roussel"]),
    ("g11-s147-5", 11, ["anthoine-petit", "anthoinette-caron"]),
    ("g11-s147-6", 11, ["geoffroy-gosset", "francoise-delboulle"]),
    ("g11-s147-7", 11, ["jean-crimont-1671", "jeanne-petit-crimont"]),
    ("g11-s147-8", 11, ["louis-bachimont", "catherine-boulanger"]),
    ("g11-s147-9", 11, ["francois-dubois-1669", "helene-boulanger"]),
    ("g11-s147-10", 11, ["louis-robaut-1650", "louise-damade"]),
    ("g11-s147-11", 11, ["firmin-bachimont-1643", "jacqueline-petit-bachimont"]),
    ("g11-s147-12", 11, ["francois-morel-1665", "francoise-decamps"]),
    ("g11-s147-13", 11, ["firmin-gosset", "jeanne-lecointe"]),
    ("g12-s148-1", 12, ["???dup-dupontrone", "mere-inconnue-baltazar-dupontrone"]),
    ("g12-s148-2", 12, ["pere-inconnu-francoise-belettre", "mere-inconnue-francoise-belettre"]),
    ("g12-s148-3", 12, ["palquier-dupontrone", "marie-depont-rene"]),
    ("g12-s148-4", 12, ["pere-inconnu-marguerite-ambeza", "mere-inconnue-marguerite-ambeza"]),
    ("g12-s148-5", 12, ["pere-inconnu-charle-trencart", "mere-inconnue-charle-trencart"]),
    ("g12-s148-6", 12, ["anthonin-mortier", "mere-inconnue-catherine-mortier"]),
    ("g12-s148-7", 12, ["francois-du-corroy-1637", "louise-dupontrone-du-corroy"]),
    ("g12-s148-8", 12, ["pere-inconnu-marguerite-mortier-du-corroy", "mere-inconnue-marguerite-mortier-du-corroy"]),
    ("g12-s148-9", 12, ["louis-boisbergue", "marguerite-thuillier-boisbergue"]),
    ("g12-s148-10", 12, ["pere-inconnu-marguerite-corbin", "mere-inconnue-marguerite-corbin"]),
    ("g12-s148-11", 12, ["pere-inconnu-xxxxx-carat", "mere-inconnue-xxxxx-carat"]),
    ("g12-s149-1", 12, ["pere-inconnu-firmin-patte", "mere-inconnue-firmin-patte"]),
    ("g12-s149-2", 12, ["pere-inconnu-jeanne-rameaux", "mere-inconnue-jeanne-rameaux"]),
    ("g12-s149-3", 12, ["pere-inconnu-nicolas-andrieux", "mere-inconnue-nicolas-andrieux"]),
    ("g12-s149-4", 12, ["pere-inconnu-marie-boucher", "mere-inconnue-marie-boucher"]),
    ("g12-s149-5", 12, ["pere-inconnu-adrien-rohaut", "mere-inconnue-adrien-rohaut"]),
    ("g12-s149-6", 12, ["pere-inconnu-benoite-marie-corrier", "mere-inconnue-benoite-marie-corrier"]),
    ("g12-s149-7", 12, ["pere-inconnu-lucien-adrien-vesier", "mere-inconnue-lucien-adrien-vesier"]),
    ("g12-s149-8", 12, ["pere-inconnu-marguerite-roussel", "mere-inconnue-marguerite-roussel"]),
    ("g12-s149-9", 12, ["pere-inconnu-anthoine-petit", "mere-inconnue-anthoine-petit"]),
    ("g12-s149-10", 12, ["pere-inconnu-anthoinette-caron", "mere-inconnue-anthoinette-caron"]),
    ("g12-s149-11", 12, ["pere-inconnu-geoffroy-gosset", "mere-inconnue-geoffroy-gosset"]),
    ("g12-s149-12", 12, ["pere-inconnu-francoise-delboulle", "mere-inconnue-francoise-delboulle"]),
    ("g12-s149-13", 12, ["louis-crimont", "jeanne-decamps-crimont"]),
    ("g12-s149-14", 12, ["pere-inconnu-jeanne-petit-crimont", "mere-inconnue-jeanne-petit-crimont"]),
    ("g12-s149-15", 12, ["x-bachimont-louis", "mere-inconnue-louis-bachimont"]),
    ("g12-s149-16", 12, ["pere-inconnu-catherine-boulanger", "mere-inconnue-catherine-boulanger"]),
    ("g12-s149-17", 12, ["vincent-dubois-1640", "marie-delattre-dubois"]),
    ("g12-s149-18", 12, ["anthoine-boulanger-1640", "marie-petit-boulanger"]),
    ("g12-s149-19", 12, ["adrien-robaut-1620", "marie-rohaut-louis"]),
    ("g12-s149-20", 12, ["pere-inconnu-louise-damade", "mere-inconnue-louise-damade"]),
    ("g12-s149-21", 12, ["x-bachimont-firmin", "mere-inconnue-firmin-bachimont"]),
    ("g12-s149-22", 12, ["pere-inconnu-jacqueline-petit-bachimont", "mere-inconnue-jacqueline-petit-bachimont"]),
    ("g12-s149-23", 12, ["pere-inconnu-francois-morel-1665", "mere-inconnue-francois-morel-1665"]),
    ("g12-s149-24", 12, ["pere-inconnu-francoise-decamps", "mere-inconnue-francoise-decamps"]),
    ("g12-s149-25", 12, ["pere-inconnu-firmin-gosset", "mere-inconnue-firmin-gosset"]),
    ("g12-s149-26", 12, ["pere-inconnu-jeanne-lecointe", "mere-inconnue-jeanne-lecointe"]),
    ("g13-s150-1", 13, ["??????-dupontrone", "mere-inconnue-palquier-dupontrone"]),
    ("g13-s150-2", 13, ["pere-inconnu-marie-depont-rene", "mere-inconnue-marie-depont-rene"]),
    ("g13-s150-3", 13, ["pere-inconnu-anthonin-mortier", "mere-inconnue-anthonin-mortier"]),
    ("g13-s150-4", 13, ["pere-inconnu-francois-du-corroy-1637", "mere-inconnue-francois-du-corroy-1637"]),
    ("g13-s150-5", 13, ["pere-inconnu-louise-dupontrone-du-corroy", "mere-inconnue-louise-dupontrone-du-corroy"]),
    ("g13-s150-6", 13, ["pere-inconnu-louis-boisbergue", "mere-inconnue-louis-boisbergue"]),
    ("g13-s150-7", 13, ["pere-inconnu-marguerite-thuillier-boisbergue", "mere-inconnue-marguerite-thuillier-boisbergue"]),
    ("g13-s151-1", 13, ["pere-inconnu-louis-crimont", "mere-inconnue-louis-crimont"]),
    ("g13-s151-2", 13, ["pere-inconnu-jeanne-decamps-crimont", "mere-inconnue-jeanne-decamps-crimont"]),
    ("g13-s151-3", 13, ["pere-inconnu-vincent-dubois-1640", "mere-inconnue-vincent-dubois-1640"]),
    ("g13-s151-4", 13, ["pere-inconnu-marie-delattre-dubois", "mere-inconnue-marie-delattre-dubois"]),
    ("g13-s151-5", 13, ["pere-inconnu-anthoine-boulanger-1640", "mere-inconnue-anthoine-boulanger-1640"]),
    ("g13-s151-6", 13, ["pere-inconnu-marie-petit-boulanger", "mere-inconnue-marie-petit-boulanger"]),
    ("g13-s151-7", 13, ["pere-inconnu-adrien-robaut-1620", "mere-inconnue-adrien-robaut-1620"]),
    ("g13-s151-8", 13, ["pere-inconnu-marie-rohaut-louis", "mere-inconnue-marie-rohaut-louis"]),
    ("g13-s152-1", 13, ["jean-guery-pere", "prudente-longchamps"]),
    ("g13-s152-2", 13, ["claude-lancelot", "claudine-thirion-lancelot"]),
    ("g13-s152-3", 13, ["henry-thirion-pere", "barbe-heuillon"]),
    ("g13-s152-4", 13, ["edmond-granpierre", "marguerite-allier"]),
    ("g13-s152-5", 13, ["nicolas-marson-sommelonne", "ane-joanes"]),
    ("g13-s152-6", 13, ["jean-martin-sommelonne", "anne-barbier-martin"]),
    ("g13-s152-7", 13, ["jean-claude-1639", "anne-chateaux"]),
    ("g13-s152-8", 13, ["andre-martel", "didiere-p"]),
    ("g13-s152-9", 13, ["nicolas-thirion-1643", "marguerite-oudinot"]),
    ("g13-s152-10", 13, ["claude-demange-pere", "marie-leroux"]),
    ("g13-s152-11", 13, ["francois-maillard-1610", "mere-inconnue-nicole-maillard"]),
    ("g13-s152-12", 13, ["nicolas-porson", "anne-martel-porson"]),
    ("g13-s152-13", 13, ["francois-robinot", "morisotte-maginot"]),
    ("g13-s152-14", 13, ["claude-derosne-1612", "sebastienne-lamoussotte"]),
    ("g13-s152-15", 13, ["jean-derosne-lannoy", "barbe-lannoy"]),
    ("g13-s152-16", 13, ["alexandre-cousin", "chatrine-michaux"]),
    ("g13-s152-17", 13, ["matthias-martel", "barbe-toussaint"]),
    ("g13-s152-18", 13, ["nicolas-michaux-1620", "x-michaux-pierre"]),
    ("g13-s152-19", 13, ["girard-barnabe", "mere-inconnue-nicolas-barnabe"]),
    ("g13-s152-20", 13, ["x-arnould-claude", "mere-inconnue-claude-arnould"]),
    ("g13-s152-21", 13, ["pere-inconnu-claude-haudot-1660", "mere-inconnue-claude-haudot-1660"]),
    ("g13-s152-22", 13, ["pere-inconnu-marguerite-collinet", "mere-inconnue-marguerite-collinet"]),
    ("g13-s152-23", 13, ["pere-inconnu-catherine-milot", "mere-inconnue-catherine-milot"]),
    ("g13-s152-24", 13, ["pere-inconnu-claudine-barnabe", "mere-inconnue-claudine-barnabe"]),
    ("g13-s152-25", 13, ["pere-inconnu-jean-jussy", "mere-inconnue-jean-jussy"]),
    ("g13-s152-26", 13, ["pere-inconnu-claudine-cl", "mere-inconnue-claudine-cl"]),
    ("g13-s152-27", 13, ["pere-inconnu-claude-huvat", "mere-inconnue-claude-huvat"]),
    ("g13-s152-28", 13, ["pere-inconnu-margueritte-derosne", "mere-inconnue-margueritte-derosne"]),
    ("g13-s153-1", 13, ["pere-inconnu-francois-raulet-pere-1665", "mere-inconnue-francois-raulet-pere-1665"]),
    ("g13-s153-2", 13, ["pere-inconnu-claudine-colot", "mere-inconnue-claudine-colot"]),
    ("g13-s153-3", 13, ["francois-gervaise-1617", "fremine-nx"]),
    ("g13-s153-4", 13, ["nicolas-lemosle-1627", "marie-psaulme-lemosle"]),
    ("g13-s153-5", 13, ["pere-inconnu-noel-bardot-pere", "mere-inconnue-noel-bardot-pere"]),
    ("g13-s153-6", 13, ["pere-inconnu-gabrielle-estienne", "mere-inconnue-gabrielle-estienne"]),
    ("g13-s153-7", 13, ["pere-inconnu-hilaire-colson-aine", "mere-inconnue-hilaire-colson-aine"]),
    ("g13-s153-8", 13, ["nicolas-parisot-magdelaine", "quentine-liebaux"]),
    ("g13-s153-9", 13, ["nicolas-humblot-1611", "catherine-kyrie"]),
    ("g13-s153-10", 13, ["pere-inconnu-marie-psaume", "mere-inconnue-marie-psaume"]),
    ("g13-s153-11", 13, ["pere-inconnu-claude-cordier-1640", "mere-inconnue-claude-cordier-1640"]),
    ("g13-s153-12", 13, ["pere-inconnu-catherine-saintin", "mere-inconnue-catherine-saintin"]),
    ("g13-s153-13", 13, ["pere-inconnu-hubert-herbillon", "mere-inconnue-hubert-herbillon"]),
    ("g13-s153-14", 13, ["pere-inconnu-mengeotte-noel", "mere-inconnue-mengeotte-noel"]),
    ("g13-s153-15", 13, ["mengin-maginot-pere", "anette-contant"]),
    ("g13-s153-16", 13, ["pierre-poyart-1620", "anne-bertelhet-poyart"]),
    ("g13-s153-17", 13, ["pere-inconnu-anthoine-collignon", "mere-inconnue-anthoine-collignon"]),
    ("g13-s153-18", 13, ["pere-inconnu-catherine-venard", "mere-inconnue-catherine-venard"]),
    ("g13-s153-19", 13, ["pere-inconnu-jean-janvier-aine", "mere-inconnue-jean-janvier-aine"]),
    ("g13-s153-20", 13, ["pere-inconnu-x-husson", "mere-inconnue-x-husson"]),
    ("g13-s153-21", 13, ["pere-inconnu-christophe-brichard-1620", "mere-inconnue-christophe-brichard-1620"]),
    ("g13-s153-22", 13, ["pere-inconnu-catherine-bazin", "mere-inconnue-catherine-bazin"]),
    ("g13-s153-23", 13, ["antoine-anthoine-1679", "jeanne-de-coucy"]),
    ("g13-s153-24", 13, ["pere-inconnu-marguerite-rinard", "mere-inconnue-marguerite-rinard"]),
    ("g13-s153-25", 13, ["pere-inconnu-jean-legrosdidier-1627", "mere-inconnue-jean-legrosdidier-1627"]),
    ("g13-s153-26", 13, ["pere-inconnu-catherine-leclerc", "mere-inconnue-catherine-leclerc"]),
    ("g13-s153-27", 13, ["estienne-humbert", "francoise-viard"]),
    ("g13-s153-28", 13, ["guillaume-marchal", "margueritte-minsuy"]),
    ("g10-s154-1", 10, ["pere-inconnu-alexandre-mathias-1700", "mere-inconnue-alexandre-mathias-1700"]),
    ("g10-s154-2", 10, ["pere-inconnu-lucie-toussaint-malancourt", "mere-inconnue-lucie-toussaint-malancourt"]),
    ("g10-s154-3", 10, ["pere-inconnu-jean-renouard-1730", "mere-inconnue-jean-renouard-1730"]),
    ("g10-s154-4", 10, ["pere-inconnu-marguerite-wacquant", "mere-inconnue-marguerite-wacquant"]),
    ("g11-s154-1", 11, ["pere-inconnu-anne-aymee-1675", "mere-inconnue-anne-aymee-1675"]),
    ("g11-s154-2", 11, ["pere-inconnu-barbe-blaise-1674", "mere-inconnue-barbe-blaise-1674"]),
    ("g11-s154-3", 11, ["pere-inconnu-barbe-saintjevin-malancourt", "mere-inconnue-barbe-saintjevin-malancourt"]),
    ("g11-s154-4", 11, ["pere-inconnu-jean-arnould-1719", "mere-inconnue-jean-arnould-1719"]),
    ("g11-s154-5", 11, ["pere-inconnu-jean-deforge-malancourt", "mere-inconnue-jean-deforge-malancourt"]),
    ("g11-s154-6", 11, ["pere-inconnu-jean-gerard-malancourt", "mere-inconnue-jean-gerard-malancourt"]),
    ("g11-s154-7", 11, ["pere-inconnu-jean-nicolas-1680", "mere-inconnue-jean-nicolas-1680"]),
    ("g11-s154-8", 11, ["pere-inconnu-jeanne-dharancy", "mere-inconnue-jeanne-dharancy"]),
    ("g11-s154-9", 11, ["pere-inconnu-jeanne-millet", "mere-inconnue-jeanne-millet"]),
    ("g11-s154-10", 11, ["pere-inconnu-jeanne-regnault-1660", "mere-inconnue-jeanne-regnault-1660"]),
    ("g11-s154-11", 11, ["pere-inconnu-madeleine-varin-malancourt", "mere-inconnue-madeleine-varin-malancourt"]),
    ("g11-s154-12", 11, ["pere-inconnu-marguerite-camus-1680", "mere-inconnue-marguerite-camus-1680"]),
    ("g11-s154-13", 11, ["pere-inconnu-marguerite-didier", "mere-inconnue-marguerite-didier"]),
    ("g11-s154-14", 11, ["pere-inconnu-marie-caillard", "mere-inconnue-marie-caillard"]),
    ("g11-s154-15", 11, ["pere-inconnu-martin-perottin-1690", "mere-inconnue-martin-perottin-1690"]),
    ("g11-s154-16", 11, ["pere-inconnu-nicolas-desoudin-1670", "mere-inconnue-nicolas-desoudin-1670"]),
    ("g11-s154-17", 11, ["pere-inconnu-pierre-jouron-1675", "mere-inconnue-pierre-jouron-1675"]),
    ("g11-s154-18", 11, ["pere-inconnu-pierre-viard-malancourt", "mere-inconnue-pierre-viard-malancourt"]),
    ("g11-s154-19", 11, ["pere-inconnu-robert-manciaux-1665", "mere-inconnue-robert-manciaux-1665"]),
    ("g10-s155-1", 10, ["pere-inconnu-nicolas-bracquemart", "mere-inconnue-nicolas-bracquemart"]),
    ("g10-s155-2", 10, ["pere-inconnu-anne-verton", "mere-inconnue-anne-verton"]),
    ("g10-s155-3", 10, ["pere-inconnu-marguerite-saintjevin", "mere-inconnue-marguerite-saintjevin"]),
    ("g11-s155-1", 11, ["pere-inconnu-anne-guillaume", "mere-inconnue-anne-guillaume"]),
    ("g11-s155-2", 11, ["pere-inconnu-anne-noel-malancourt", "mere-inconnue-anne-noel-malancourt"]),
    ("g11-s155-3", 11, ["pere-inconnu-barbe-husson", "mere-inconnue-barbe-husson"]),
    ("g11-s155-4", 11, ["pere-inconnu-francois-etienne-1680", "mere-inconnue-francois-etienne-1680"]),
    ("g11-s155-5", 11, ["pere-inconnu-helene-charpentier-malancourt", "mere-inconnue-helene-charpentier-malancourt"]),
    ("g11-s155-6", 11, ["pere-inconnu-helene-mauchausse", "mere-inconnue-helene-mauchausse"]),
    ("g11-s155-7", 11, ["pere-inconnu-jean-jouron-1680", "mere-inconnue-jean-jouron-1680"]),
    ("g11-s155-8", 11, ["pere-inconnu-jean-regnauld-1695", "mere-inconnue-jean-regnauld-1695"]),
    ("g11-s155-9", 11, ["pere-inconnu-jeanne-boulanger", "mere-inconnue-jeanne-boulanger"]),
    ("g11-s155-10", 11, ["pere-inconnu-jeanne-harmand", "mere-inconnue-jeanne-harmand"]),
    ("g11-s155-11", 11, ["pere-inconnu-jeanne-mouton-malancourt", "mere-inconnue-jeanne-mouton-malancourt"]),
    ("g11-s155-12", 11, ["pere-inconnu-louis-didier-malancourt", "mere-inconnue-louis-didier-malancourt"]),
    ("g11-s155-13", 11, ["pere-inconnu-marie-bonmarin", "mere-inconnue-marie-bonmarin"]),
    ("g11-s155-14", 11, ["pere-inconnu-nicolas-francois-malancourt", "mere-inconnue-nicolas-francois-malancourt"]),
    ("g11-s155-15", 11, ["pere-inconnu-nicolas-jonvot", "mere-inconnue-nicolas-jonvot"]),
    ("g11-s155-16", 11, ["pere-inconnu-nicolas-labbe-avant1758", "mere-inconnue-nicolas-labbe-avant1758"]),
    ("g11-s155-17", 11, ["pere-inconnu-nicole-regnauld", "mere-inconnue-nicole-regnauld"]),
    ("g11-s155-18", 11, ["pere-inconnu-pierre-arnould-1749", "mere-inconnue-pierre-arnould-1749"]),
    ("g11-s155-19", 11, ["pere-inconnu-pierre-lahausse-avant1745", "mere-inconnue-pierre-lahausse-avant1745"]),
    ("g13-s155-1", 13, ["pere-inconnu-francois-louvent", "mere-inconnue-francois-louvent"]),
    ("g13-s155-2", 13, ["pere-inconnu-jeanne-vyard", "mere-inconnue-jeanne-vyard"]),
    ("g13-s155-3", 13, ["pere-inconnu-marie-hacquin", "mere-inconnue-marie-hacquin"]),
    ("g13-s155-4", 13, ["pere-inconnu-jean-jolicor-ancien-pere", "mere-inconnue-jean-jolicor-ancien-pere"]),
    ("g10-s156-1", 10, ["pere-inconnu-antoinette-legros", "mere-inconnue-antoinette-legros"]),
    ("g10-s156-2", 10, ["pere-inconnu-antoinette-nadalon", "mere-inconnue-antoinette-nadalon"]),
    ("g10-s156-3", 10, ["pere-inconnu-catherine-michonnet", "mere-inconnue-catherine-michonnet"]),
    ("g10-s156-4", 10, ["pere-inconnu-leonard-tabard", "mere-inconnue-leonard-tabard"]),
    ("g11-s156-1", 11, ["pere-inconnu-jean-baron", "mere-inconnue-jean-baron"]),
    ("g11-s156-2", 11, ["jacques-tanty-156", "therese-michonnet-156"]),
    ("g11-s156-3", 11, ["pere-inconnu-josephe-soutier", "mere-inconnue-josephe-soutier"]),
    ("g11-s156-4", 11, ["jean-lamarche-156", "anne-richon-156"]),
    ("g11-s156-5", 11, ["pere-inconnu-valerie-mondeneix", "mere-inconnue-valerie-mondeneix"]),
    ("g12-s156-1", 12, ["pere-inconnu-annet-fradet", "mere-inconnue-annet-fradet"]),
    ("g12-s156-2", 12, ["pere-inconnu-gabrielle-deshuillard", "mere-inconnue-gabrielle-deshuillard"]),
    ("g12-s156-3", 12, ["pere-inconnu-henriette-sommitte", "mere-inconnue-henriette-sommitte"]),
    ("g12-s156-4", 12, ["pere-inconnu-jean-crepiat-pere", "mere-inconnue-jean-crepiat-pere"]),
    ("g12-s156-5", 12, ["pere-inconnu-jean-louis-liron", "mere-inconnue-jean-louis-liron"]),
    ("g12-s156-6", 12, ["pere-inconnu-leonard-bourbon", "mere-inconnue-leonard-bourbon"]),
    ("g12-s156-7", 12, ["pere-inconnu-leonard-gandy-1679", "mere-inconnue-leonard-gandy-1679"]),
    ("g12-s156-8", 12, ["antoine-brisebois-156", "isabeau-soligna-156"]),
    ("g12-s156-9", 12, ["pere-inconnu-marie-tournisson", "mere-inconnue-marie-tournisson"]),
    ("g12-s156-10", 12, ["pere-inconnu-martiale-baniard", "mere-inconnue-martiale-baniard"]),
    ("g11-s157-1", 11, ["pere-inconnu-anne-bajolos", "mere-inconnue-anne-bajolos"]),
    ("g11-s157-2", 11, ["pere-inconnu-anne-marie-tangeneckert", "mere-inconnue-anne-marie-tangeneckert"]),
    ("g11-s157-3", 11, ["pere-inconnu-claude-bouvier", "mere-inconnue-claude-bouvier"]),
    ("g11-s157-4", 11, ["francois-busselot-157", "anne-hance-157"]),
    ("g11-s157-5", 11, ["pere-inconnu-francoise-etienne", "mere-inconnue-francoise-etienne"]),
    ("g11-s157-6", 11, ["martin-maxe-157", "francoise-baltazard-157"]),
    ("g11-s157-7", 11, ["pere-inconnu-joseph-joggerts", "mere-inconnue-joseph-joggerts"]),
    ("g11-s157-8", 11, ["charles-couchot-157", "marie-anne-leclerc-157"]),
    ("g12-s157-1", 12, ["claude-remy-157", "anne-chambredieu-157"]),
    ("g12-s157-2", 12, ["claude-seroux-157", "marie-jacquet-157"]),
    ("g12-s157-3", 12, ["pere-inconnu-jean-petit-1672", "mere-inconnue-jean-petit-1672"]),
    ("g12-s157-4", 12, ["francois-dalichamps-157", "anne-morel-157"]),
    ("g13-s157-1", 13, ["pere-inconnu-anne-goujat", "mere-inconnue-anne-goujat"]),
    ("g13-s157-2", 13, ["pere-inconnu-anne-mitouart", "mere-inconnue-anne-mitouart"]),
    ("g13-s157-3", 13, ["pere-inconnu-elisabeth-maginot-briel", "mere-inconnue-elisabeth-maginot-briel"]),
    ("g13-s157-4", 13, ["pere-inconnu-francoise-claude", "mere-inconnue-francoise-claude"]),
    ("g13-s157-5", 13, ["pere-inconnu-jean-briel-1665", "mere-inconnue-jean-briel-1665"]),
    ("g13-s157-6", 13, ["pere-inconnu-jean-jacquot-1648", "mere-inconnue-jean-jacquot-1648"]),
    ("g13-s157-7", 13, ["pere-inconnu-simon-gruyer", "mere-inconnue-simon-gruyer"]),
    ("g14-s157-1", 14, ["pere-inconnu-anne-jeanne-claude", "mere-inconnue-anne-jeanne-claude"]),
    ("g14-s157-2", 14, ["pere-inconnu-claude-bardin", "mere-inconnue-claude-bardin"]),
    ("g14-s157-3", 14, ["pere-inconnu-jacob-baudin", "mere-inconnue-jacob-baudin"]),
    ("g14-s157-4", 14, ["pere-inconnu-jean-deconte", "mere-inconnue-jean-deconte"]),
    ("g14-s157-5", 14, ["pere-inconnu-marie-blaquemin", "mere-inconnue-marie-blaquemin"]),
    ("g14-s157-6", 14, ["pere-inconnu-marie-chevallier", "mere-inconnue-marie-chevallier"]),
    ("g14-s157-7", 14, ["pere-inconnu-marie-inconnue-deconte", "mere-inconnue-marie-inconnue-deconte"]),
    ("g14-s157-8", 14, ["pere-inconnu-marie-raulin", "mere-inconnue-marie-raulin"]),
    ("g14-s157-9", 14, ["andre-martel-157", "jeanne-hurat-157"]),
    ("g14-s157-10", 14, ["pierre-sorin-157", "mere-inconnue-pierre-sorin"]),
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
    "jules-guery": ["g7-guery", "francois-guery", "marie-jeanne-collin"],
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
    "marie-catherine-radouant": ["g8-radouant", "claude-radouant", "marguerite-bardot"],
    "jean-jacques-ettel": ["g9-ettel-a", "jean-michel-nicolas-ettel", "anne-dorothee-fried"],
    "catherine-stauffert": ["g9-stauffert", "jean-daniel-stauffert", "marie-salome-menninger"],
    "nicolas-petit-1780": ["g9-petit", "nicolas-petit-1739", "anne-bouvier"],
    "anne-jogrecht": ["g9-jogrecht", "antoine-joggerts", "anne-lecomte"],
    "louise-demangin": ["g5-demangin-gp", "honore-demougin", "sylvie-dupont"],
    "marie-rouffanche": ["g6-rouffanche-gp", "martial-rouffanche", "marie-nougier"],
    "louise-sophie-jouron": ["g6-jouron-gp", "jean-baptiste-jouron", "lucie-poulain"],
    "therese-blandin": ["g6-blandin-gp", "jean-francois-blandin", "anne-marie-louise-arnould"],
    "nicolas-desoudin": ["g7-desoudin-gp", "jean-desoudin", "anne-marie-rose-jouron"],
    "denis-etienne": ["g7-etienne-gp", "nicolas-etienne", "anne-marie-bliard"],
    "jules-gandy": ["g7-gandy-gp", "francois-leger-gandy", "marie-bourbon"],
    "marie-chambaraud": ["g7-chambaraud-gp", "jean-chambaraud", "anne-bacaud"],
    "francois-gendraud": ["g7-gendraud-gp", "pierre-gendreau", "marie-prunevielle"],
    "jean-claude-malet": ["g7-malet-gp", "jean-francois-malet", "marie-anne-vieille"],
    "marie-madeleine-bossus": ["g7-bossus-gp", "jean-claude-bossus", "marie-louise-boullenger"],
    "elisabeth-leibrock": ["g7-leibrock-gp", "mathias-leibrock", "elisabeth-messner"],
    "georges-schaefer": ["g7-schaefer-gp", "jean-georges-schaefer-pere", "barbe-graf"],
    "catherine-koelle": ["g8-koelle-gp", "george-koelle", "anne-marguerite-flach"],
    "claude-martin-hutin": ["g8-hutin-gp", "claude-jean-hutin", "jeanne-barbe-bouchon"],
    "marie-josephine-guion": ["g8-guion-gp", "jean-pierre-guion", "jeanne-therese-mini"],
    "marie-sophie-garaudel": ["g8-garaudel-gp", "claude-garaudel", "marie-catherine-maxe"],
    "francois-guery": ["g8-guery-gp", "pierre-martin-guery", "marie-anne-michaux"],
    "francois-nicolas-raulet": ["g8-raulet-gp", "jean-raulet", "jeanne-dauxin"],
    "anne-marie-feuerstolz": ["g8-feuerstolz-gp", "pierre-feuerstolz", "barbe-langenfeld"],
    "nicolas-leser-1766": ["g9-leser-gp", "n-leser", "odile-leser"],
    "catherine-gabilion": ["g9-gabilion-gp", "augustin-gablion", "anne-elisabeth-klein"],
    "marie-catherine-maxe": ["g9-maxe-gp", "jean-maxe", "marianne-busselot"],
    "barbe-langenfeld": ["g9-langenfeld-gp", "christophe-langenfeld", "barbe-schmelzer"],
    "marie-anne-collin": ["g9-collin-gp", "jean-baptiste-collin", "marie-anne-seroux"],
    "claude-radouant": ["g9-radouant-gp", "pierre-radouant", "marguerite-francher"],
    "jean-baptiste-collin": ["g10-collin-gp", "andre-collin", "marguerite-mercier"],
    "odile-leser": ["g10-leser-gp", "leonard-leser", "francoise-meyer"],
    "nicolas-petit-1739": ["g10-petit-gp", "claude-petit", "francoise-etienne"],
    "anne-bouvier": ["g10-bouvier-gp", "claude-bouvier", "anne-bajolos"],
    "antoine-joggerts": ["g10-joggerts-gp", "joseph-joggerts", "anne-marie-tangeneckert"],
    "anne-lecomte": ["g10-lecomte-gp", "gerard-lecomte", "anne-gruyer"],
    "jean-michel-nicolas-ettel": ["g10-ettel-gp", "johannes-ettel", "anna-elisabeth-keysser"],
    "anne-dorothee-fried": ["g10-fried-gp", "jean-martin-fried", "anne-catherine-silberg"],
    "jean-daniel-stauffert": ["g10-stauffert-gp", "leonard-stauffert", "marie-barbe-ziegler"],
    "marie-salome-menninger": ["g10-menninger-gp", "georg-heinrich-menninger", "maria-salome-arnold"],
    "andre-collin": ["g11-collin-gp", "pierre-collin", "claudette-claudin"],
    "leonard-leser": ["g11-leser-gp", "maurice-leser", "catherine-bolla"],
    "georg-heinrich-menninger": ["g11-menninger-gp", "johann-georg-menninger", "anna-margaretha-gerber"],
    "pierre-collin": ["g12-collin-gp", "jean-collin", "francoise-de-paradis"],
    "catherine-bolla": ["g12-bolla-gp", "jacques-bolla", "demuth-honnert"],
    "george-koelle": ["g9-s104-1", "michel-koelle", "salome-karcher"],
    "anne-marguerite-flach": ["g9-s104-2", "jean-philippe-flach", "anne-marie-haehnel"],
    "claude-jean-hutin": ["g9-s104-3", "antoine-huttin", "marguerite-grosdidier"],
    "jeanne-barbe-bouchon": ["g9-s104-4", "claude-bouchon-1725", "francoise-jannot"],
    "jean-pierre-guion": ["g9-s104-5", "jean-guyon", "christine-veis"],
    "jeanne-therese-mini": ["g9-s104-6", "louis-miny", "marie-jeanne-desjardin"],
    "claude-garaudel": ["g9-s104-7", "hiacinte-garaudel", "catherine-maginot"],
    "pierre-martin-guery": ["g9-s104-8", "pierre-guery-1753", "catherine-hodot"],
    "marie-anne-michaux": ["g9-s104-9", "francois-michaux", "therese-derosne"],
    "jean-raulet": ["g9-s104-10", "francois-raulet-1734", "marie-revigny"],
    "jeanne-dauxin": ["g9-s104-11", "nicolas-dauxin-1729", "lucie-janvier"],
    "pierre-feuerstolz": ["g9-s104-12", "jean-feuerstolz", "elisabeth-schmitt"],
    "marguerite-bardot": ["g9-s104-13", "christophe-bardot", "anne-richard"],
    "christophe-langenfeld": ["g10-s104-14", "francois-langenfeld", "odile-boppert"],
    "barbe-schmelzer": ["g10-s104-15", "adam-schmelzer", "ottilia-soulier"],
    "jean-maxe": ["g10-s104-16", "jean-baptiste-maxe", "francoise-dalichamp"],
    "marianne-busselot": ["g10-s104-17", "francois-busselot-pere", "marie-anne-couchot"],
    "pierre-radouant": ["g10-s104-18", "jean-radouant-1714", "marie-larcher-1713"],
    "marguerite-francher": ["g10-s104-19", "claude-prancher-1713", "marie-marson"],
    "marie-anne-seroux": ["g10-s104-20", "nicolas-seroux", "anne-chenu"],
    "claude-petit": ["g11-s104-21", "jean-petit-1672", "catherine-remy"],
    "gerard-lecomte": ["g11-s105-1", "jean-jacques-lecompte", "anne-martel"],
    "anne-gruyer": ["g11-s105-2", "nicolas-gruyer", "marguerite-baudin"],
    "claudette-claudin": ["g12-s105-3", "francois-claudin", "jeanne-toussine"],
    "marguerite-mercier": ["g11-s105-4", "nicolas-mercier-1691", "agnes-sergent"],
    "anne-jouron": ["g7-s105-5", "jacques-jouron-1768", "elisabeth-desoudin-1768"],
    "marie-louise-arnould": ["g7-s105-6", "nicolas-arnould-1760", "helene-viard"],
    "marie-pallaudeau": ["g7-s105-7", "jean-pallaudeau", "marguerite-tarrier"],
    "anne-bacaud": ["g8-s106-1", "francois-bacaud-1788", "marie-tabard"],
    "jean-jacques-lecompte": ["g12-s106-2", "gerard-leconte-deconte", "claudine-bardin"],
    "anne-martel": ["g12-s106-3", "pierre-martel-1641", "francoise-claude"],
    "nicolas-gruyer": ["g12-s106-4", "simon-gruyer", "anne-goujat"],
    "marguerite-baudin": ["g12-s106-5", "jean-baudin", "philipine-sorin"],
    "francois-langenfeld": ["g11-s106-6", "jean-martin-langenfeld", "marie-appoline-knell"],
    "odile-boppert": ["g11-s106-7", "charles-boppert", "marguerite-baumann"],
    "francoise-dalichamp": ["g11-s106-8", "simon-dalichamp", "francoise-seroux-1684"],
    "nicolas-mercier-1691": ["g12-s106-9", "nicolas-mercier-1660", "marie-nachot"],
    "marie-nougier": ["g7-s106-10", "pierre-nougier", "francoise-terlaud"],
    "jean-desoudin": ["g8-s106-11", "francois-desoudin-1735", "anne-melinette"],
    "nicolas-etienne": ["g8-s106-12", "antoine-etienne-1740", "marie-francoise-jonveaux"],
    "anne-marie-bliard": ["g8-s106-13", "henri-bliard", "jeanne-cohault"],
    "jean-baptiste-jouron": ["g7-s106-14", "antoine-jouron-1777", "catherine-deforge"],
    "lucie-poulain": ["g7-s106-15", "louis-auguste-poulain", "marie-marguerite-mansiaux"],
    "anne-marie-rose-jouron": ["g8-s106-16", "jean-jouron-1749", "barbe-renouard"],
    "francois-leger-gandy": ["g8-s106-17", "leger-gandy-1800", "marie-kalousset"],
    "marie-bourbon": ["g8-s106-18", "francois-bourbon-1790", "marie-liron"],
    "jean-chambaraud": ["g8-s106-19", "pierre-chambaraud-1787", "marie-baron"],
    "jean-francois-malet": ["g8-s106-20", "claude-mallet-1699", "genevieve-rousseau"],
    "elisabeth-messner": ["g8-s107-1", "charles-messner", "catherine-mertz"],
    "jean-georges-schaefer-pere": ["g8-s107-2", "jean-georges-schaefer-aine", "barbe-graf-1775"],
    "marie-prunevielle": ["g8-s107-3", "mathieu-prunevielle", "jeanne-verdier"],
    "jean-francois-blandin": ["g7-s107-4", "francois-blandin", "marie-madeleine-drouet"],
    "anne-marie-louise-arnould": ["g7-s107-5", "jean-arnould-malancourt", "marie-anne-didier"],
    "marie-anne-vieille": ["g8-s107-6", "jean-vieille", "mere-inconnue-vieille"],
    "honore-demougin": ["g6-s108-1", "pere-inconnu-demougin", "marie-louise-demougin-1806"],
    "sylvie-dupont": ["g6-s108-2", "eugene-nicolas-dupontrone", "victoire-aglae-patte"],
    "jean-baudin": ["g13-s108-3", "jacob-baudin", "marie-blaquemin"],
    "philipine-sorin": ["g13-s108-4", "pierre-sorin", "marie-chevallier"],
    "pierre-martel-1641": ["g13-s108-5", "paul-martel", "anne-jeanne-claude"],
    "claudine-bardin": ["g13-s109-1", "claude-bardin", "marie-raulin"],
    "marguerite-baumann": ["g12-s109-2", "jean-adam-baumann", "catherine-freytag"],
    "jean-adam-baumann": ["g13-s109-3", "jean-baumann-1590", "mere-inconnue-jean-adam-baumann"],
    "antoine-etienne-1740": ["g9-s109-4", "nicolas-etienne-1710", "christienne-debuisson"],
    "marie-francoise-jonveaux": ["g9-s109-5", "jean-jonvot", "lucie-jolicorps"],
    "jean-jouron-1749": ["g9-s109-6", "jacques-jouron-1695", "barbe-perottin"],
    "barbe-renouard": ["g9-s109-7", "jean-renouard-1730", "marguerite-wacquant"],
    "catherine-deforge": ["g8-s110-1", "louis-deforge-1730", "marguerite-nicolas-1736"],
    "louis-auguste-poulain": ["g8-s110-2", "claude-poulain-1740", "marie-jeanne-pingard"],
    "marie-marguerite-mansiaux": ["g8-s110-3", "jean-manciaux-1723", "marguerite-arnould-1727"],
    "francois-bourbon-1790": ["g9-s110-4", "thomas-bourbon", "louise-breton"],
    "marie-liron": ["g9-s110-5", "gabriel-liron-1760", "catherine-charriere"],
    "marie-anne-didier": ["g8-s110-6", "henry-didier", "marie-francoise-bracquemart"],
    "jean-arnould-malancourt": ["g8-s110-7", "pierre-arnould-malancourt", "marie-jeanne-jouron"],
    "nicolas-etienne-1710": ["g10-s110-8", "francois-etienne-1680", "marie-bonmarin"],
    "jean-jonvot": ["g10-s110-9", "nicolas-jonvot", "barbe-husson"],
    "martial-rouffanche": ["g7-s110-10", "leonard-rouffanche-1770", "marguerite-roby"],
    "louis-deforge-1730": ["g9-s111-1", "louis-deforge-1700", "marie-gerard"],
    "pierre-gendreau": ["g8-s113-1", "francois-gendreau-1772", "francoise-pautry"],
    "marguerite-nicolas-1736": ["g9-s113-2", "louis-nicolas-1706", "marguerite-houllier"],
    "louis-deforge-1700": ["g10-s113-3", "jean-deforge-malancourt", "marguerite-didier"],
    "marie-gerard": ["g10-s113-4", "jean-gerard-malancourt", "jeanne-millet"],
    "marguerite-arnould-1727": ["g9-s113-5", "martin-arnould", "genevieve-nicolas"],
    "jean-manciaux-1723": ["g9-s113-6", "jacques-manciaux-1702", "reine-desoudin"],
    "thomas-bourbon": ["g10-s113-7", "gilbert-bourbon", "valerie-mondeneix"],
    "gabriel-liron-1760": ["g10-s113-8", "silvain-liron", "josephe-soutier"],
    "henry-didier": ["g9-s113-9", "jacques-didier-malancourt", "marie-jeanne-francois"],
    "pierre-arnould-malancourt": ["g9-s113-10", "nicolas-arnould-1719", "marguerite-saintjevin"],
    "marie-francoise-bracquemart": ["g9-s113-11", "nicolas-bracquemart", "anne-verton"],
    "louis-nicolas-1706": ["g10-s114-1", "jean-nicolas-1680", "marguerite-camus-1680"],
    "martin-arnould": ["g10-s114-2", "jean-arnould-1719", "jeanne-dharancy"],
    "jacques-manciaux-1702": ["g10-s114-3", "robert-manciaux-1665", "jeanne-regnault-1660"],
    "reine-desoudin": ["g10-s114-4", "nicolas-desoudin-1670", "barbe-blaise-1674"],
    "jacques-didier-malancourt": ["g10-s114-5", "louis-didier-malancourt", "anne-noel-malancourt"],
    "marie-jeanne-francois": ["g10-s114-6", "nicolas-francois-malancourt", "helene-charpentier-malancourt"],
    "marguerite-houllier": ["g10-s114-7", "louis-houllier-1680", "barbe-saintjevin-malancourt"],
    "nicolas-arnould-1719": ["g10-s114-8", "pierre-arnould-1749", "jeanne-mouton-malancourt"],
    "francois-gendreau-1772": ["g9-s114-9", "mathieu-gendreau-1712", "jeanne-vazeilles-1740"],
    "francoise-pautry": ["g9-s114-10", "jean-poty-1759", "anne-pelissier-1770"],
    "gilbert-bourbon": ["g11-s114-11", "joseph-bourbon-1708", "marguerite-brisebois-1710"],
    "joseph-bourbon-1708": ["g12-s114-12", "jean-bourbon-1734", "anne-couturas"],
    "silvain-liron": ["g11-s114-13", "jean-louis-liron", "henriette-sommitte"],
    "josephine-emilie-depontrene": ["g6-s114-14", "jean-baptiste-depontrene-1782", "therese-opportune-carbonnier-1779"],
    "gerard-leconte-deconte": ["g13-s114-15", "jean-deconte", "marie-inconnue-deconte"],
    "francois-desoudin-1735": ["g9-s115-1", "nicolas-desoudin-1706", "nicolle-nicolas-1711"],
    "louis-houllier-1680": ["g11-s115-2", "pierre-houllier", "mere-inconnue-houllier"],
    "jacques-jouron-1768": ["g8-s115-3", "jacques-jouron-1743", "marie-labbe"],
    "jean-pallaudeau": ["g8-s115-4", "etienne-paleaudeau-1769", "anthoinette-maumy-1771"],
    "marguerite-tarrier": ["g8-s115-5", "pere-inconnu-tarrier", "marie-tarrier-1775"],
    "marguerite-roby": ["g8-s115-6", "francois-robit", "marguerite-marlieu"],
    "francoise-terlaud": ["g8-s115-7", "francois-terlaud", "marie-barathaud"],
    "helene-viard": ["g8-s115-8", "francois-viard-1730", "elisabeth-mathias-1730"],
    "leonard-rouffanche-1770": ["g8-s115-9", "anthoine-roufanche", "marguerite-grand"],
    "pierre-nougier": ["g8-s115-10", "pierre-nougier-pere", "marie-boyer-1743"],
    "eugene-nicolas-dupontrone": ["g7-s116-1", "nicolas-dupontrone-1777", "marie-honorine-dubois-1790"],
    "victoire-aglae-patte": ["g7-s116-2", "pierre-leonard-patte-1784", "marie-anne-cecile-crimont-1792"],
    "marie-tarrier-1775": ["g9-s116-3", "francois-tarrier-1746", "marie-maureau-1751"],
    "jacques-jouron-1743": ["g9-s116-4", "jacques-jouron-1715", "marguerite-regnauld-1720"],
    "jacques-jouron-1695": ["g10-s116-5", "pierre-jouron-1675", "anne-aymee-1675"],
    "marie-labbe": ["g9-s116-6", "nicolas-labbe-1710", "anne-lahausse-1710"],
    "francois-viard-1730": ["g9-s116-7", "nicolas-viard-1690", "anne-ruet-1690"],
    "nicolas-viard-1690": ["g10-s116-8", "pierre-viard-malancourt", "madeleine-varin-malancourt"],
    "anne-melinette": ["g9-s117-1", "jean-melinette-1700", "marie-charpentier-1700"],
    "francois-bacaud-1788": ["g9-s117-2", "michel-bacaud-1764", "marie-langlois"],
    "marie-tabard": ["g9-s117-3", "leonard-tabard", "antoinette-nadalon"],
    "genevieve-rousseau": ["g9-s117-4", "francois-rousseau-lachaussee", "marie-francoise-horville"],
    "jeanne-verdier": ["g9-s117-5", "jean-verdier-1755", "marie-tronche"],
    "marie-kalousset": ["g9-s117-6", "francois-kualussek", "anne-marguerite-tanty"],
    "pierre-chambaraud-1787": ["g9-s117-7", "gilbert-chambaraud-1766", "antoinette-legros"],
    "leger-gandy-1800": ["g9-s117-8", "pierre-gandy-1760", "marie-anne-crepiat"],
    "claude-mallet-1699": ["g9-s117-9", "pierre-mallet-avant1670", "marie-lefebure"],
    "mathieu-prunevielle": ["g9-s117-10", "antoine-prunevielle-1745", "marguerite-many"],
    "marie-baron": ["g9-s117-11", "claude-baron-1809", "catherine-michonnet"],
    "claude-baron-1809": ["g10-s117-12", "jean-baron", "mere-inconnue-baron"],
    "jacques-jouron-1715": ["g10-s117-13", "jean-jouron-1680", "nicole-regnauld"],
    "marguerite-regnauld-1720": ["g10-s117-14", "jean-regnauld-1695", "anne-guillaume"],
    "barbe-perottin": ["g10-s117-15", "martin-perottin-1690", "marie-caillard"],
    "nicolas-labbe-1710": ["g10-s117-16", "nicolas-labbe-avant1758", "jeanne-harmand"],
    "anne-lahausse-1710": ["g10-s117-17", "pierre-lahausse-avant1745", "helene-mauchausse"],
    "francois-tarrier-1746": ["g10-s117-18", "antoine-tarrier-1710", "marguerite-dutrone"],
    "marie-maureau-1751": ["g10-s117-19", "michel-maureau", "marie-verrier"],
    "antoine-huttin": ["g10-s118-1", "francois-huttin-1712", "marie-roussel-1719"],
    "marguerite-grosdidier": ["g10-s118-2", "joseph-grosdidier-1697", "marguerite-dufour-1700"],
    "christine-veis": ["g10-s118-3", "philippe-veis", "marie-elisabeth-thisse"],
    "jean-guyon": ["g10-s118-4", "jean-denis-guyon-1702", "anne-marie-chateau"],
    "marie-jeanne-desjardin": ["g10-s118-5", "alexis-desjardin", "therese-morize"],
    "hiacinte-garaudel": ["g10-s118-6", "remi-garaudel", "jeanne-maupas"],
    "catherine-maginot": ["g10-s118-7", "jean-maginot-1693", "marguerite-pichancourt"],
    "pierre-guery-1753": ["g10-s118-8", "pierre-guery-1726", "barbe-elisabeth-thirion"],
    "catherine-hodot": ["g10-s118-9", "claude-hodot-1730", "marie-anne-thirion"],
    "francois-michaux": ["g10-s118-10", "joseph-michaux", "marie-anne-arnould"],
    "therese-derosne": ["g10-s118-11", "francois-derosne-1702", "anne-jussy"],
    "francois-raulet-1734": ["g10-s119-1", "jean-raulet-1707", "marie-gervaise"],
    "marie-revigny": ["g10-s119-2", "claude-revigny", "catherine-humblot"],
    "nicolas-dauxin-1729": ["g10-s119-3", "jean-doxin", "barbe-collignon"],
    "lucie-janvier": ["g10-s119-4", "nicolas-janvier-1704", "barbe-bigeard"],
    "christophe-bardot": ["g10-s119-5", "nicolas-bardot-1689", "lucie-brichard"],
    "anne-richard": ["g10-s119-6", "claude-richard-seigneulles", "anne-antoine-1708"],
    "christienne-debuisson": ["g10-s120-1", "pierre-debuisson-1680", "jeanne-vignolle"],
    "lucie-jolicorps": ["g10-s120-2", "francois-jolicor", "jeanne-boulanger"],
    "louise-breton": ["g10-s120-3", "etienne-breton-1718", "marie-barberolle"],
    "catherine-charriere": ["g10-s120-4", "pierre-charriere", "marie-nadalon"],
    "jeanne-vazeilles-1740": ["g10-s120-5", "ligier-vazeilles", "marie-chassaigne"],
    "jean-poty-1759": ["g10-s120-6", "pierre-poty", "marie-chassagne"],
    "anne-pelissier-1770": ["g10-s120-7", "jacques-pelissier-1735", "francoise-bonys"],
    "anne-ruet-1690": ["g10-s120-8", "jacques-ruet", "jeanne-genty"],
    "jean-melinette-1700": ["g10-s121-1", "jean-melinette-pere", "nicole-mauclair"],
    "marie-charpentier-1700": ["g10-s121-2", "francois-charpentier-malancourt", "reine-pierson"],
    "gilbert-chambaraud-1766": ["g10-s121-3", "etienne-chambaraud", "michelle-ratoury"],
    "marie-elisabeth-thisse": ["g11-s121-4", "jean-pierre-thisse", "marie-elisabeth-pulchen"],
    "jean-denis-guyon-1702": ["g11-s121-5", "edmond-guyon", "anne-bonnerose"],
    "jean-raulet-1707": ["g11-s121-6", "francois-raulet-1665", "marguerite-bisart"],
    "francois-jolicor": ["g11-s121-7", "jean-jolicor-ancien", "jeanne-louvent"],
    "ligier-vazeilles": ["g11-s121-8", "francois-vazeille", "marie-jaby"],
    "marie-chassaigne": ["g11-s121-9", "ligier-chassaigne-1680", "mere-inconnue-chassaigne"],
    "jacques-pelissier-1735": ["g11-s121-10", "michel-pelissier-pere", "halise-viser"],
    "francoise-bonys": ["g11-s121-11", "gilbert-boni", "marie-gendraud-1708"],
    "michel-bacaud-1764": ["g10-s122-1", "michel-bacaud-pere", "leonarde-lecour"],
    "francois-kualussek": ["g10-s122-2", "georges-kualussek", "elisabeth-chorier"],
    "pierre-gandy-1760": ["g10-s122-3", "pierre-gandy-pere", "anne-fradet"],
    "pierre-mallet-avant1670": ["g10-s122-4", "x-mallet-1650", "mere-inconnue-mallet"],
    "antoine-prunevielle-1745": ["g10-s122-5", "x-prunevielle", "mere-inconnue-prunevielle"],
    "jean-verdier-1755": ["g10-s122-6", "guillaume-verdier-1730", "anne-roudet"],
    "marie-langlois": ["g10-s123-1", "x-langlois", "mere-inconnue-langlois"],
    "marie-tronche": ["g10-s123-2", "antoine-tronche", "marguerite-debail"],
    "anne-marguerite-tanty": ["g10-s123-3", "jean-tanty", "leonarde-lamarche"],
    "marie-anne-crepiat": ["g10-s123-4", "rene-crepiat", "jeanne-bourbon-1752"],
    "marie-gervaise": ["g11-s124-1", "francois-gervaise-1676", "ludivine-colson"],
    "claude-revigny": ["g11-s124-2", "andre-revigny", "marie-delafaim"],
    "catherine-humblot": ["g11-s124-3", "pere-inconnu-humblot", "marguerite-humblot-1665"],
    "jean-doxin": ["g11-s124-4", "nicolas-doxin", "nicolle-galhorgne"],
    "barbe-collignon": ["g11-s124-5", "cristophe-collignon", "barbe-cordier"],
    "nicolas-janvier-1704": ["g11-s124-6", "jean-janvier-1665", "marie-richier"],
    "barbe-bigeard": ["g11-s124-7", "nicolas-bigeard-1645", "marie-legrosdidier"],
    "nicolas-bardot-1689": ["g11-s124-8", "noel-bardot-1664", "marguerite-humbert-1665"],
    "lucie-brichard": ["g11-s124-9", "jacques-brichard-1652", "jeanne-herbillon"],
    "claude-richard-seigneulles": ["g11-s124-10", "dominique-richard", "anne-brulefer"],
    "anne-antoine-1708": ["g11-s124-11", "francois-anthoine-1656", "lucie-maginot-1682"],
    "francois-huttin-1712": ["g11-s125-1", "pere-inconnu-huttin-1712", "mere-inconnue-huttin-1712"],
    "marie-roussel-1719": ["g11-s125-2", "germain-roussel", "marie-collignon-1719"],
    "joseph-grosdidier-1697": ["g11-s125-3", "pere-inconnu-grosdidier-1697", "mere-inconnue-grosdidier-1697"],
    "marguerite-dufour-1700": ["g11-s125-4", "pere-inconnu-dufour-1700", "mere-inconnue-dufour-1700"],
    "alexis-desjardin": ["g11-s126-1", "pere-inconnu-desjardin", "mere-inconnue-desjardin"],
    "therese-morize": ["g11-s126-2", "pere-inconnu-morize", "mere-inconnue-morize"],
    "remi-garaudel": ["g11-s126-3", "didier-garaudel", "anne-maillot"],
    "jeanne-maupas": ["g11-s126-4", "hyacinthe-maupas", "marie-jacquot"],
    "jean-maginot-1693": ["g11-s126-5", "jean-maginot-1665", "jeanne-legendre"],
    "marguerite-pichancourt": ["g11-s126-6", "jean-pichancourt-1660", "anne-briel"],
    "pierre-guery-1726": ["g11-s127-1", "jean-guery-1698", "anne-arnould-1699"],
    "barbe-elisabeth-thirion": ["g11-s127-2", "jacques-thirion-1692", "madeleine-marson"],
    "claude-hodot-1730": ["g11-s127-3", "claude-hodot-1703", "lucie-claude"],
    "marie-anne-thirion": ["g11-s127-4", "sebastien-thirion", "jeanne-demange-1708"],
    "joseph-michaux": ["g11-s127-5", "jean-michaux-1667", "marie-barnabe"],
    "marie-anne-arnould": ["g11-s127-6", "nicolas-arnould-1654", "anne-porson"],
    "francois-derosne-1702": ["g11-s127-7", "claude-derosne-1665", "barbe-cousin-1669"],
    "anne-jussy": ["g11-s127-8", "claude-jussy", "marguerite-marie-huvat"],
    "pierre-debuisson-1680": ["g11-s128-1", "pere-inconnu-debuisson", "mere-inconnue-debuisson"],
    "jeanne-vignolle": ["g11-s128-2", "pere-inconnu-vignolle", "mere-inconnue-vignolle"],
    "etienne-breton-1718": ["g11-s128-3", "pere-inconnu-breton", "mere-inconnue-breton"],
    "marie-barberolle": ["g11-s128-4", "pere-inconnu-barberolle", "mere-inconnue-barberolle"],
    "pierre-charriere": ["g11-s128-5", "pere-inconnu-charriere", "mere-inconnue-charriere"],
    "marie-nadalon": ["g11-s128-6", "pere-inconnu-nadalon", "mere-inconnue-nadalon"],
    "pierre-poty": ["g11-s128-7", "pere-inconnu-poty", "mere-inconnue-poty"],
    "marie-chassagne": ["g11-s128-8", "pere-inconnu-chassagne", "mere-inconnue-chassagne"],
    "jacques-ruet": ["g11-s128-9", "pere-inconnu-ruet", "mere-inconnue-ruet"],
    "jeanne-genty": ["g11-s128-10", "pere-inconnu-genty", "mere-inconnue-genty"],
    "jean-jolicor-ancien": ["g12-s129-1", "jean-jolicor-ancien-pere", "jeanne-vyard"],
    "jeanne-louvent": ["g12-s129-2", "francois-louvent", "marie-hacquin"],
    "edmond-guyon": ["g12-s129-3", "claude-guyon-achain", "laurence-mage"],
    "anne-bonnerose": ["g12-s129-4", "lambert-bonnerose", "julienne-suisse-schweizer"],
    "francois-raulet-1665": ["g12-s129-5", "francois-raulet-pere-1665", "claudine-colot"],
    "marguerite-bisart": ["g12-s129-6", "pere-inconnu-bisart", "mere-inconnue-bisart"],
    "gilbert-boni": ["g12-s129-7", "etienne-bony-1680", "catherine-ramade"],
    "marie-gendraud-1708": ["g12-s129-8", "pere-inconnu-gendraud", "mere-inconnue-gendraud"],
    "jean-pierre-thisse": ["g12-s130-1", "pere-inconnu-thisse", "mere-inconnue-thisse"],
    "marie-elisabeth-pulchen": ["g12-s130-2", "pere-inconnu-pulchen", "mere-inconnue-pulchen"],
    "francois-vazeille": ["g12-s130-3", "pere-inconnu-vazeille", "mere-inconnue-vazeille"],
    "marie-jaby": ["g12-s130-4", "pere-inconnu-jaby", "mere-inconnue-jaby"],
    "michel-pelissier-pere": ["g12-s130-5", "pere-inconnu-pelissier", "mere-inconnue-pelissier"],
    "halise-viser": ["g12-s130-6", "pere-inconnu-viser", "mere-inconnue-viser"],
    "ligier-chassaigne-1680": ["g12-s130-7", "pere-inconnu-chassaigne", "mere-inconnue-chassaigne-gen12"],
    "jean-melinette-pere": ["g11-s131-1", "pere-inconnu-jean-melinette-pere", "mere-inconnue-jean-melinette-pere"],
    "nicole-mauclair": ["g11-s131-2", "pere-inconnu-nicole-mauclair", "mere-inconnue-nicole-mauclair"],
    "francois-charpentier-malancourt": ["g11-s131-3", "pere-inconnu-francois-charpentier-malancourt", "mere-inconnue-francois-charpentier-malancourt"],
    "reine-pierson": ["g11-s131-4", "pere-inconnu-reine-pierson", "mere-inconnue-reine-pierson"],
    "etienne-chambaraud": ["g11-s131-5", "pere-inconnu-etienne-chambaraud", "mere-inconnue-etienne-chambaraud"],
    "michelle-ratoury": ["g11-s131-6", "pere-inconnu-michelle-ratoury", "mere-inconnue-michelle-ratoury"],
    "michel-bacaud-pere": ["g11-s131-7", "pere-inconnu-michel-bacaud-pere", "mere-inconnue-michel-bacaud-pere"],
    "leonarde-lecour": ["g11-s131-8", "pere-inconnu-leonarde-lecour", "mere-inconnue-leonarde-lecour"],
    "georges-kualussek": ["g11-s131-9", "pere-inconnu-georges-kualussek", "mere-inconnue-georges-kualussek"],
    "elisabeth-chorier": ["g11-s131-10", "pere-inconnu-elisabeth-chorier", "mere-inconnue-elisabeth-chorier"],
    "pierre-gandy-pere": ["g11-s131-11", "leonard-gandy-1679", "gabrielle-deshuillard"],
    "anne-fradet": ["g11-s131-12", "annet-fradet", "martiale-baniard"],
    "antoine-tronche": ["g11-s132-1", "francois-gilbert-tronche", "antoinette-gerauld-giraud"],
    "marguerite-debail": ["g11-s132-2", "pere-inconnu-debail", "mere-inconnue-debail"],
    "rene-crepiat": ["g11-s132-3", "jean-crepiat-pere", "marie-tournisson"],
    "jeanne-bourbon-1752": ["g11-s132-4", "leonard-bourbon", "inconnue-lachaud"],
    "francois-gervaise-1676": ["g12-s133-1", "francois-gervaise-pere", "marie-lemosle"],
    "noel-bardot-1664": ["g12-s133-2", "noel-bardot-pere", "gabrielle-estienne"],
    "dominique-richard": ["g12-s133-3", "pere-inconnu-richard-dominique", "mere-inconnue-richard-dominique"],
    "ludivine-colson": ["g12-s134-1", "hilaire-colson-aine", "magdelaine-parisot"],
    "marie-delafaim": ["g12-s134-2", "pere-inconnu-marie-delafaim", "mere-inconnue-marie-delafaim"],
    "marguerite-humblot-1665": ["g12-s134-3", "jacques-humblot-1640", "marie-psaume"],
    "nicolle-galhorgne": ["g12-s134-4", "pere-inconnu-nicolle-galhorgne", "mere-inconnue-nicolle-galhorgne"],
    "barbe-cordier": ["g12-s134-5", "claude-cordier-1640", "catherine-saintin"],
    "marie-richier": ["g12-s134-6", "pere-inconnu-marie-richier", "mere-inconnue-marie-richier"],
    "marie-legrosdidier": ["g12-s134-7", "jean-legrosdidier-1627", "catherine-leclerc"],
    "marguerite-humbert-1665": ["g12-s134-8", "francois-humbert-1641", "barbe-marchal"],
    "jeanne-herbillon": ["g12-s134-9", "hubert-herbillon", "mengeotte-noel"],
    "anne-brulefer": ["g12-s134-10", "pere-inconnu-anne-brulefer", "mere-inconnue-anne-brulefer"],
    "lucie-maginot-1682": ["g12-s134-11", "mengin-maginot", "anne-poyart"],
    "andre-revigny": ["g12-s135-1", "pere-inconnu-andre-revigny", "mere-inconnue-andre-revigny"],
    "nicolas-doxin": ["g12-s135-2", "pere-inconnu-nicolas-doxin", "mere-inconnue-nicolas-doxin"],
    "cristophe-collignon": ["g12-s135-3", "anthoine-collignon", "catherine-venard"],
    "jean-janvier-1665": ["g12-s135-4", "jean-janvier-aine", "x-husson"],
    "nicolas-bigeard-1645": ["g12-s135-5", "pere-inconnu-nicolas-bigeard-1645", "mere-inconnue-nicolas-bigeard-1645"],
    "jacques-brichard-1652": ["g12-s135-6", "christophe-brichard-1620", "catherine-bazin"],
    "francois-anthoine-1656": ["g12-s135-7", "didier-anthoine", "marguerite-rinard"],
    "didier-garaudel": ["g12-s136-1", "pere-inconnu-didier-garaudel", "mere-inconnue-didier-garaudel"],
    "anne-maillot": ["g12-s136-2", "pere-inconnu-anne-maillot", "mere-inconnue-anne-maillot"],
    "hyacinthe-maupas": ["g12-s136-3", "pere-inconnu-hyacinthe-maupas", "mere-inconnue-hyacinthe-maupas"],
    "marie-jacquot": ["g12-s136-4", "jean-jacquot-1648", "anne-mitouart"],
    "jean-maginot-1665": ["g12-s136-5", "pere-inconnu-jean-maginot-1665", "mere-inconnue-jean-maginot-1665"],
    "jeanne-legendre": ["g12-s136-6", "pere-inconnu-jeanne-legendre", "mere-inconnue-jeanne-legendre"],
    "jean-pichancourt-1660": ["g12-s136-7", "pere-inconnu-jean-pichancourt-1660", "mere-inconnue-jean-pichancourt-1660"],
    "anne-briel": ["g12-s136-8", "jean-briel-1665", "elisabeth-maginot-briel"],
    "germain-roussel": ["g12-s137-1", "pere-inconnu-roussel", "mere-inconnue-roussel"],
    "marie-collignon-1719": ["g12-s137-2", "francois-collignon-void", "nicole-cousin"],
    "jean-guery-1698": ["g12-s138-1", "louis-guery-1663", "francoise-martel"],
    "anne-arnould-1699": ["g12-s138-2", "jean-arnould-combles-1658", "janne-lancelot"],
    "jacques-thirion-1692": ["g12-s138-3", "henry-thirion-1660", "anne-granpierre"],
    "madeleine-marson": ["g12-s138-4", "ignace-marson", "anne-martin-sommelonne"],
    "claude-hodot-1703": ["g12-s138-5", "claude-haudot-1660", "marguerite-collinet"],
    "lucie-claude": ["g12-s138-6", "laurent-claude-1643", "marguerite-martel"],
    "sebastien-thirion": ["g12-s138-7", "claude-thirion-1663", "jeanne-martel"],
    "jeanne-demange-1708": ["g12-s138-8", "francois-demange-1673", "marguerite-arnould-1678"],
    "jean-michaux-1667": ["g12-s139-1", "pierre-michaux-1645", "nicole-maillard"],
    "marie-barnabe": ["g12-s139-2", "nicolas-barnabe-1637", "claudine-barnabe"],
    "nicolas-arnould-1654": ["g12-s139-3", "claude-arnould-1623", "lucie-derosne"],
    "anne-porson": ["g12-s139-4", "claude-porson-1631", "francoise-robinot"],
    "claude-derosne-1665": ["g12-s139-5", "claude-derosne-pere", "catherine-milot"],
    "barbe-cousin-1669": ["g12-s139-6", "antoine-cousin-1653", "jeanne-martel-cousin"],
    "claude-jussy": ["g12-s139-7", "jean-jussy", "claudine-cl"],
    "marguerite-marie-huvat": ["g12-s139-8", "claude-huvat", "margueritte-derosne"],
    "n-leser": ["g10-s140-1", "pere-inconnu-n-leser", "mere-inconnue-n-leser"],
    "augustin-gablion": ["g10-s140-2", "pere-inconnu-augustin-gablion", "mere-inconnue-augustin-gablion"],
    "anne-elisabeth-klein": ["g10-s140-3", "pere-inconnu-anne-elisabeth-klein", "mere-inconnue-anne-elisabeth-klein"],
    "jean-feuerstolz": ["g10-s140-4", "pere-inconnu-jean-feuerstolz", "mere-inconnue-jean-feuerstolz"],
    "elisabeth-schmitt": ["g10-s140-5", "pere-inconnu-elisabeth-schmitt", "mere-inconnue-elisabeth-schmitt"],
    "etienne-paleaudeau-1769": ["g9-s141-1", "antoine-palleaudeau", "marie-le-grand"],
    "anthoinette-maumy-1771": ["g9-s141-2", "jean-maumy-1719", "marie-martinot"],
    "anthoine-roufanche": ["g9-s141-3", "jean-roufanche-1698", "catherine-dupuy-1697"],
    "marguerite-grand": ["g9-s141-4", "pierre-grand-1692", "marguerite-gautier-1709"],
    "marie-boyer-1743": ["g9-s141-5", "leonard-boyer-la-rose", "jeanne-pacaille"],
    "marie-jeanne-jouron": ["g9-s141-6", "jean-medard-jouron", "barbe-perottin-medard"],
    "elisabeth-mathias-1730": ["g9-s141-7", "alexandre-mathias-1700", "lucie-toussaint-malancourt"],
    "francois-robit": ["g9-s141-8", "francois-robit-pere", "mere-inconnue-robit"],
    "marguerite-marlieu": ["g9-s141-9", "pere-inconnu-marguerite-marlieu", "mere-inconnue-marguerite-marlieu"],
    "francois-terlaud": ["g9-s141-10", "pere-inconnu-francois-terlaud", "mere-inconnue-francois-terlaud"],
    "marie-barathaud": ["g9-s141-11", "pere-inconnu-marie-barathaud", "mere-inconnue-marie-barathaud"],
    "pierre-nougier-pere": ["g9-s141-12", "pere-inconnu-pierre-nougier-pere", "mere-inconnue-pierre-nougier-pere"],
    "henri-bliard": ["g9-s141-13", "pere-inconnu-henri-bliard", "mere-inconnue-henri-bliard"],
    "jeanne-cohault": ["g9-s141-14", "pere-inconnu-jeanne-cohault", "mere-inconnue-jeanne-cohault"],
    "charles-messner": ["g9-s141-15", "pere-inconnu-charles-messner", "mere-inconnue-charles-messner"],
    "catherine-mertz": ["g9-s141-16", "pere-inconnu-catherine-mertz", "mere-inconnue-catherine-mertz"],
    "jean-georges-schaefer-aine": ["g9-s141-17", "pere-inconnu-jean-georges-schaefer-aine", "mere-inconnue-jean-georges-schaefer-aine"],
    "barbe-graf-1775": ["g9-s141-18", "pere-inconnu-barbe-graf-1775", "mere-inconnue-barbe-graf-1775"],
    "jean-vieille": ["g9-s141-19", "pere-inconnu-jean-vieille", "mere-inconnue-jean-vieille"],
    "claude-poulain-1740": ["g9-s141-20", "pere-inconnu-claude-poulain-1740", "mere-inconnue-claude-poulain-1740"],
    "marie-jeanne-pingard": ["g9-s141-21", "pere-inconnu-marie-jeanne-pingard", "mere-inconnue-marie-jeanne-pingard"],
    "nicolas-dupontrone-1777": ["g8-s142-1", "jean-baptiste-dupontrone-1740", "marie-agnes-holleville"],
    "marie-honorine-dubois-1790": ["g8-s142-2", "jean-baptiste-dubois-1761", "genevieve-boistel"],
    "pierre-leonard-patte-1784": ["g8-s142-3", "victor-patrice-patte", "marie-francoise-petronille-petit"],
    "marie-anne-cecile-crimont-1792": ["g8-s142-4", "antoine-michel-crimont", "genevieve-bachimont"],
    "jean-claude-bossus": ["g8-s142-5", "pere-inconnu-jean-claude-bossus", "mere-inconnue-jean-claude-bossus"],
    "marie-louise-boullenger": ["g8-s142-6", "pere-inconnu-marie-louise-boullenger", "mere-inconnue-marie-louise-boullenger"],
    "mathias-leibrock": ["g8-s142-7", "pere-inconnu-mathias-leibrock", "mere-inconnue-mathias-leibrock"],
    "barbe-graf": ["g8-s142-8", "pere-inconnu-barbe-graf", "mere-inconnue-barbe-graf"],
    "francois-blandin": ["g8-s142-9", "pere-inconnu-francois-blandin", "mere-inconnue-francois-blandin"],
    "marie-madeleine-drouet": ["g8-s142-10", "pere-inconnu-marie-madeleine-drouet", "mere-inconnue-marie-madeleine-drouet"],
    "nicolas-arnould-1760": ["g8-s142-11", "pere-inconnu-nicolas-arnould-1760", "mere-inconnue-nicolas-arnould-1760"],
    "michel-koelle": ["g10-s143-1", "pere-inconnu-michel-koelle", "mere-inconnue-michel-koelle"],
    "salome-karcher": ["g10-s143-2", "pere-inconnu-salome-karcher", "mere-inconnue-salome-karcher"],
    "jean-philippe-flach": ["g10-s143-3", "pere-inconnu-jean-philippe-flach", "mere-inconnue-jean-philippe-flach"],
    "anne-marie-haehnel": ["g10-s143-4", "pere-inconnu-anne-marie-haehnel", "mere-inconnue-anne-marie-haehnel"],
    "johannes-ettel": ["g11-s143-5", "pere-inconnu-johannes-ettel", "mere-inconnue-johannes-ettel"],
    "anna-elisabeth-keysser": ["g11-s143-6", "pere-inconnu-anna-elisabeth-keysser", "mere-inconnue-anna-elisabeth-keysser"],
    "jean-martin-fried": ["g11-s143-7", "pere-inconnu-jean-martin-fried", "mere-inconnue-jean-martin-fried"],
    "anne-catherine-silberg": ["g11-s143-8", "pere-inconnu-anne-catherine-silberg", "mere-inconnue-anne-catherine-silberg"],
    "leonard-stauffert": ["g11-s143-9", "pere-inconnu-leonard-stauffert", "mere-inconnue-leonard-stauffert"],
    "marie-barbe-ziegler": ["g11-s143-10", "pere-inconnu-marie-barbe-ziegler", "mere-inconnue-marie-barbe-ziegler"],
    "maria-salome-arnold": ["g11-s143-11", "pere-inconnu-maria-salome-arnold", "mere-inconnue-maria-salome-arnold"],
    "johann-georg-menninger": ["g12-s143-12", "pere-inconnu-johann-georg-menninger", "mere-inconnue-johann-georg-menninger"],
    "anna-margaretha-gerber": ["g12-s143-13", "pere-inconnu-anna-margaretha-gerber", "mere-inconnue-anna-margaretha-gerber"],
    "jean-baptiste-dupontrone-1740": ["g9-s144-1", "jean-baptiste-dupontrone-1700", "antoinette-quint"],
    "marie-agnes-holleville": ["g9-s144-2", "germain-holleville", "marie-jeanne-therese-foure"],
    "jean-baptiste-dubois-1761": ["g9-s144-3", "honore-dubois", "veronique-trencart"],
    "genevieve-boistel": ["g9-s144-4", "jacques-boitel", "marie-boisbergue"],
    "victor-patrice-patte": ["g9-s144-5", "jean-baptiste-patte-1714", "genevieve-robaut"],
    "marie-francoise-petronille-petit": ["g9-s144-6", "firmin-petit", "marie-jeanne-bachimont"],
    "antoine-michel-crimont": ["g9-s144-7", "maurice-crimont-1738", "marie-louise-dubois-crimont"],
    "genevieve-bachimont": ["g9-s144-8", "bruno-bachimont", "marianne-gosset"],
    "jean-baptiste-dupontrone-1700": ["g10-s145-1", "jacque-dupontrone", "jeanne-quin"],
    "honore-dubois": ["g10-s145-2", "francois-dubois-belloy", "marguerite-dupontrone-dubois"],
    "veronique-trencart": ["g10-s145-3", "claude-trencart-1699", "marie-carat"],
    "jacques-boitel": ["g10-s145-4", "nicolas-jean-boitel", "marguerite-du-corroy"],
    "marie-boisbergue": ["g10-s145-5", "adrien-boisbergue", "marguerite-dupontrone-boisbergue"],
    "jean-baptiste-patte-1714": ["g10-s145-6", "jean-philippe-patte", "marie-andrieux"],
    "genevieve-robaut": ["g10-s145-7", "alexandre-robaut", "marie-vesier"],
    "firmin-petit": ["g10-s145-8", "charles-petit-1674", "catherine-gosset-1677"],
    "maurice-crimont-1738": ["g10-s145-9", "pierre-crimont-1696", "charlotte-bachimont"],
    "marie-louise-dubois-crimont": ["g10-s145-10", "francois-dubois-1695-courcelles", "marie-jeanne-rohaut"],
    "bruno-bachimont": ["g10-s145-11", "joseph-bachimont-1688", "marie-morel"],
    "marianne-gosset": ["g10-s145-12", "francois-gosset-1679", "louise-catherine-bachimont"],
    "antoinette-quint": ["g10-s145-13", "pere-inconnu-antoinette-quint", "mere-inconnue-antoinette-quint"],
    "germain-holleville": ["g10-s145-14", "pere-inconnu-germain-holleville", "mere-inconnue-germain-holleville"],
    "marie-jeanne-therese-foure": ["g10-s145-15", "pere-inconnu-marie-jeanne-therese-foure", "mere-inconnue-marie-jeanne-therese-foure"],
    "jacque-dupontrone": ["g11-s146-1", "baltazar-dupontrone", "francoise-belettre"],
    "marguerite-dupontrone-dubois": ["g11-s146-2", "adrien-dupontrone-avant1675", "marguerite-ambeza"],
    "claude-trencart-1699": ["g11-s146-3", "charle-trencart", "catherine-mortier-trencart"],
    "marguerite-du-corroy": ["g11-s146-4", "pierre-du-corroy", "marguerite-mortier-du-corroy"],
    "adrien-boisbergue": ["g11-s146-5", "jacques-boisbergue-1660", "marguerite-corbin"],
    "marie-carat": ["g11-s146-6", "xxxxx-carat", "mere-inconnue-marie-carat"],
    "jeanne-quin": ["g11-s146-7", "pere-inconnu-jeanne-quin", "mere-inconnue-jeanne-quin"],
    "francois-dubois-belloy": ["g11-s146-8", "pere-inconnu-francois-dubois-belloy", "mere-inconnue-francois-dubois-belloy"],
    "nicolas-jean-boitel": ["g11-s146-9", "pere-inconnu-nicolas-jean-boitel", "mere-inconnue-nicolas-jean-boitel"],
    "jean-philippe-patte": ["g11-s147-1", "firmin-patte", "jeanne-rameaux"],
    "marie-andrieux": ["g11-s147-2", "nicolas-andrieux", "marie-boucher"],
    "alexandre-robaut": ["g11-s147-3", "adrien-rohaut", "benoite-marie-corrier"],
    "marie-vesier": ["g11-s147-4", "lucien-adrien-vesier", "marguerite-roussel"],
    "charles-petit-1674": ["g11-s147-5", "anthoine-petit", "anthoinette-caron"],
    "catherine-gosset-1677": ["g11-s147-6", "geoffroy-gosset", "francoise-delboulle"],
    "pierre-crimont-1696": ["g11-s147-7", "jean-crimont-1671", "jeanne-petit-crimont"],
    "charlotte-bachimont": ["g11-s147-8", "louis-bachimont", "catherine-boulanger"],
    "francois-dubois-1695-courcelles": ["g11-s147-9", "francois-dubois-1669", "helene-boulanger"],
    "marie-jeanne-rohaut": ["g11-s147-10", "louis-robaut-1650", "louise-damade"],
    "joseph-bachimont-1688": ["g11-s147-11", "firmin-bachimont-1643", "jacqueline-petit-bachimont"],
    "marie-morel": ["g11-s147-12", "francois-morel-1665", "francoise-decamps"],
    "francois-gosset-1679": ["g11-s147-13", "firmin-gosset", "jeanne-lecointe"],
    "baltazar-dupontrone": ["g12-s148-1", "???dup-dupontrone", "mere-inconnue-baltazar-dupontrone"],
    "francoise-belettre": ["g12-s148-2", "pere-inconnu-francoise-belettre", "mere-inconnue-francoise-belettre"],
    "adrien-dupontrone-avant1675": ["g12-s148-3", "palquier-dupontrone", "marie-depont-rene"],
    "marguerite-ambeza": ["g12-s148-4", "pere-inconnu-marguerite-ambeza", "mere-inconnue-marguerite-ambeza"],
    "charle-trencart": ["g12-s148-5", "pere-inconnu-charle-trencart", "mere-inconnue-charle-trencart"],
    "catherine-mortier-trencart": ["g12-s148-6", "anthonin-mortier", "mere-inconnue-catherine-mortier"],
    "pierre-du-corroy": ["g12-s148-7", "francois-du-corroy-1637", "louise-dupontrone-du-corroy"],
    "marguerite-mortier-du-corroy": ["g12-s148-8", "pere-inconnu-marguerite-mortier-du-corroy", "mere-inconnue-marguerite-mortier-du-corroy"],
    "jacques-boisbergue-1660": ["g12-s148-9", "louis-boisbergue", "marguerite-thuillier-boisbergue"],
    "marguerite-corbin": ["g12-s148-10", "pere-inconnu-marguerite-corbin", "mere-inconnue-marguerite-corbin"],
    "xxxxx-carat": ["g12-s148-11", "pere-inconnu-xxxxx-carat", "mere-inconnue-xxxxx-carat"],
    "firmin-patte": ["g12-s149-1", "pere-inconnu-firmin-patte", "mere-inconnue-firmin-patte"],
    "jeanne-rameaux": ["g12-s149-2", "pere-inconnu-jeanne-rameaux", "mere-inconnue-jeanne-rameaux"],
    "nicolas-andrieux": ["g12-s149-3", "pere-inconnu-nicolas-andrieux", "mere-inconnue-nicolas-andrieux"],
    "marie-boucher": ["g12-s149-4", "pere-inconnu-marie-boucher", "mere-inconnue-marie-boucher"],
    "adrien-rohaut": ["g12-s149-5", "pere-inconnu-adrien-rohaut", "mere-inconnue-adrien-rohaut"],
    "benoite-marie-corrier": ["g12-s149-6", "pere-inconnu-benoite-marie-corrier", "mere-inconnue-benoite-marie-corrier"],
    "lucien-adrien-vesier": ["g12-s149-7", "pere-inconnu-lucien-adrien-vesier", "mere-inconnue-lucien-adrien-vesier"],
    "marguerite-roussel": ["g12-s149-8", "pere-inconnu-marguerite-roussel", "mere-inconnue-marguerite-roussel"],
    "anthoine-petit": ["g12-s149-9", "pere-inconnu-anthoine-petit", "mere-inconnue-anthoine-petit"],
    "anthoinette-caron": ["g12-s149-10", "pere-inconnu-anthoinette-caron", "mere-inconnue-anthoinette-caron"],
    "geoffroy-gosset": ["g12-s149-11", "pere-inconnu-geoffroy-gosset", "mere-inconnue-geoffroy-gosset"],
    "francoise-delboulle": ["g12-s149-12", "pere-inconnu-francoise-delboulle", "mere-inconnue-francoise-delboulle"],
    "jean-crimont-1671": ["g12-s149-13", "louis-crimont", "jeanne-decamps-crimont"],
    "jeanne-petit-crimont": ["g12-s149-14", "pere-inconnu-jeanne-petit-crimont", "mere-inconnue-jeanne-petit-crimont"],
    "louis-bachimont": ["g12-s149-15", "x-bachimont-louis", "mere-inconnue-louis-bachimont"],
    "catherine-boulanger": ["g12-s149-16", "pere-inconnu-catherine-boulanger", "mere-inconnue-catherine-boulanger"],
    "francois-dubois-1669": ["g12-s149-17", "vincent-dubois-1640", "marie-delattre-dubois"],
    "helene-boulanger": ["g12-s149-18", "anthoine-boulanger-1640", "marie-petit-boulanger"],
    "louis-robaut-1650": ["g12-s149-19", "adrien-robaut-1620", "marie-rohaut-louis"],
    "louise-damade": ["g12-s149-20", "pere-inconnu-louise-damade", "mere-inconnue-louise-damade"],
    "firmin-bachimont-1643": ["g12-s149-21", "x-bachimont-firmin", "mere-inconnue-firmin-bachimont"],
    "jacqueline-petit-bachimont": ["g12-s149-22", "pere-inconnu-jacqueline-petit-bachimont", "mere-inconnue-jacqueline-petit-bachimont"],
    "francois-morel-1665": ["g12-s149-23", "pere-inconnu-francois-morel-1665", "mere-inconnue-francois-morel-1665"],
    "francoise-decamps": ["g12-s149-24", "pere-inconnu-francoise-decamps", "mere-inconnue-francoise-decamps"],
    "firmin-gosset": ["g12-s149-25", "pere-inconnu-firmin-gosset", "mere-inconnue-firmin-gosset"],
    "jeanne-lecointe": ["g12-s149-26", "pere-inconnu-jeanne-lecointe", "mere-inconnue-jeanne-lecointe"],
    "palquier-dupontrone": ["g13-s150-1", "??????-dupontrone", "mere-inconnue-palquier-dupontrone"],
    "marie-depont-rene": ["g13-s150-2", "pere-inconnu-marie-depont-rene", "mere-inconnue-marie-depont-rene"],
    "anthonin-mortier": ["g13-s150-3", "pere-inconnu-anthonin-mortier", "mere-inconnue-anthonin-mortier"],
    "francois-du-corroy-1637": ["g13-s150-4", "pere-inconnu-francois-du-corroy-1637", "mere-inconnue-francois-du-corroy-1637"],
    "louise-dupontrone-du-corroy": ["g13-s150-5", "pere-inconnu-louise-dupontrone-du-corroy", "mere-inconnue-louise-dupontrone-du-corroy"],
    "louis-boisbergue": ["g13-s150-6", "pere-inconnu-louis-boisbergue", "mere-inconnue-louis-boisbergue"],
    "marguerite-thuillier-boisbergue": ["g13-s150-7", "pere-inconnu-marguerite-thuillier-boisbergue", "mere-inconnue-marguerite-thuillier-boisbergue"],
    "louis-crimont": ["g13-s151-1", "pere-inconnu-louis-crimont", "mere-inconnue-louis-crimont"],
    "jeanne-decamps-crimont": ["g13-s151-2", "pere-inconnu-jeanne-decamps-crimont", "mere-inconnue-jeanne-decamps-crimont"],
    "vincent-dubois-1640": ["g13-s151-3", "pere-inconnu-vincent-dubois-1640", "mere-inconnue-vincent-dubois-1640"],
    "marie-delattre-dubois": ["g13-s151-4", "pere-inconnu-marie-delattre-dubois", "mere-inconnue-marie-delattre-dubois"],
    "anthoine-boulanger-1640": ["g13-s151-5", "pere-inconnu-anthoine-boulanger-1640", "mere-inconnue-anthoine-boulanger-1640"],
    "marie-petit-boulanger": ["g13-s151-6", "pere-inconnu-marie-petit-boulanger", "mere-inconnue-marie-petit-boulanger"],
    "adrien-robaut-1620": ["g13-s151-7", "pere-inconnu-adrien-robaut-1620", "mere-inconnue-adrien-robaut-1620"],
    "marie-rohaut-louis": ["g13-s151-8", "pere-inconnu-marie-rohaut-louis", "mere-inconnue-marie-rohaut-louis"],
    "louis-guery-1663": ["g13-s152-1", "jean-guery-pere", "prudente-longchamps"],
    "janne-lancelot": ["g13-s152-2", "claude-lancelot", "claudine-thirion-lancelot"],
    "henry-thirion-1660": ["g13-s152-3", "henry-thirion-pere", "barbe-heuillon"],
    "anne-granpierre": ["g13-s152-4", "edmond-granpierre", "marguerite-allier"],
    "ignace-marson": ["g13-s152-5", "nicolas-marson-sommelonne", "ane-joanes"],
    "anne-martin-sommelonne": ["g13-s152-6", "jean-martin-sommelonne", "anne-barbier-martin"],
    "laurent-claude-1643": ["g13-s152-7", "jean-claude-1639", "anne-chateaux"],
    "marguerite-martel": ["g13-s152-8", "andre-martel", "didiere-p"],
    "claude-thirion-1663": ["g13-s152-9", "nicolas-thirion-1643", "marguerite-oudinot"],
    "francois-demange-1673": ["g13-s152-10", "claude-demange-pere", "marie-leroux"],
    "nicole-maillard": ["g13-s152-11", "francois-maillard-1610", "mere-inconnue-nicole-maillard"],
    "claude-porson-1631": ["g13-s152-12", "nicolas-porson", "anne-martel-porson"],
    "francoise-robinot": ["g13-s152-13", "francois-robinot", "morisotte-maginot"],
    "lucie-derosne": ["g13-s152-14", "claude-derosne-1612", "sebastienne-lamoussotte"],
    "claude-derosne-pere": ["g13-s152-15", "jean-derosne-lannoy", "barbe-lannoy"],
    "antoine-cousin-1653": ["g13-s152-16", "alexandre-cousin", "chatrine-michaux"],
    "jeanne-martel-cousin": ["g13-s152-17", "matthias-martel", "barbe-toussaint"],
    "pierre-michaux-1645": ["g13-s152-18", "nicolas-michaux-1620", "x-michaux-pierre"],
    "nicolas-barnabe-1637": ["g13-s152-19", "girard-barnabe", "mere-inconnue-nicolas-barnabe"],
    "claude-arnould-1623": ["g13-s152-20", "x-arnould-claude", "mere-inconnue-claude-arnould"],
    "claude-haudot-1660": ["g13-s152-21", "pere-inconnu-claude-haudot-1660", "mere-inconnue-claude-haudot-1660"],
    "marguerite-collinet": ["g13-s152-22", "pere-inconnu-marguerite-collinet", "mere-inconnue-marguerite-collinet"],
    "catherine-milot": ["g13-s152-23", "pere-inconnu-catherine-milot", "mere-inconnue-catherine-milot"],
    "claudine-barnabe": ["g13-s152-24", "pere-inconnu-claudine-barnabe", "mere-inconnue-claudine-barnabe"],
    "jean-jussy": ["g13-s152-25", "pere-inconnu-jean-jussy", "mere-inconnue-jean-jussy"],
    "claudine-cl": ["g13-s152-26", "pere-inconnu-claudine-cl", "mere-inconnue-claudine-cl"],
    "claude-huvat": ["g13-s152-27", "pere-inconnu-claude-huvat", "mere-inconnue-claude-huvat"],
    "margueritte-derosne": ["g13-s152-28", "pere-inconnu-margueritte-derosne", "mere-inconnue-margueritte-derosne"],
    "francois-raulet-pere-1665": ["g13-s153-1", "pere-inconnu-francois-raulet-pere-1665", "mere-inconnue-francois-raulet-pere-1665"],
    "claudine-colot": ["g13-s153-2", "pere-inconnu-claudine-colot", "mere-inconnue-claudine-colot"],
    "francois-gervaise-pere": ["g13-s153-3", "francois-gervaise-1617", "fremine-nx"],
    "marie-lemosle": ["g13-s153-4", "nicolas-lemosle-1627", "marie-psaulme-lemosle"],
    "noel-bardot-pere": ["g13-s153-5", "pere-inconnu-noel-bardot-pere", "mere-inconnue-noel-bardot-pere"],
    "gabrielle-estienne": ["g13-s153-6", "pere-inconnu-gabrielle-estienne", "mere-inconnue-gabrielle-estienne"],
    "hilaire-colson-aine": ["g13-s153-7", "pere-inconnu-hilaire-colson-aine", "mere-inconnue-hilaire-colson-aine"],
    "magdelaine-parisot": ["g13-s153-8", "nicolas-parisot-magdelaine", "quentine-liebaux"],
    "jacques-humblot-1640": ["g13-s153-9", "nicolas-humblot-1611", "catherine-kyrie"],
    "marie-psaume": ["g13-s153-10", "pere-inconnu-marie-psaume", "mere-inconnue-marie-psaume"],
    "claude-cordier-1640": ["g13-s153-11", "pere-inconnu-claude-cordier-1640", "mere-inconnue-claude-cordier-1640"],
    "catherine-saintin": ["g13-s153-12", "pere-inconnu-catherine-saintin", "mere-inconnue-catherine-saintin"],
    "hubert-herbillon": ["g13-s153-13", "pere-inconnu-hubert-herbillon", "mere-inconnue-hubert-herbillon"],
    "mengeotte-noel": ["g13-s153-14", "pere-inconnu-mengeotte-noel", "mere-inconnue-mengeotte-noel"],
    "mengin-maginot": ["g13-s153-15", "mengin-maginot-pere", "anette-contant"],
    "anne-poyart": ["g13-s153-16", "pierre-poyart-1620", "anne-bertelhet-poyart"],
    "anthoine-collignon": ["g13-s153-17", "pere-inconnu-anthoine-collignon", "mere-inconnue-anthoine-collignon"],
    "catherine-venard": ["g13-s153-18", "pere-inconnu-catherine-venard", "mere-inconnue-catherine-venard"],
    "jean-janvier-aine": ["g13-s153-19", "pere-inconnu-jean-janvier-aine", "mere-inconnue-jean-janvier-aine"],
    "x-husson": ["g13-s153-20", "pere-inconnu-x-husson", "mere-inconnue-x-husson"],
    "christophe-brichard-1620": ["g13-s153-21", "pere-inconnu-christophe-brichard-1620", "mere-inconnue-christophe-brichard-1620"],
    "catherine-bazin": ["g13-s153-22", "pere-inconnu-catherine-bazin", "mere-inconnue-catherine-bazin"],
    "didier-anthoine": ["g13-s153-23", "antoine-anthoine-1679", "jeanne-de-coucy"],
    "marguerite-rinard": ["g13-s153-24", "pere-inconnu-marguerite-rinard", "mere-inconnue-marguerite-rinard"],
    "jean-legrosdidier-1627": ["g13-s153-25", "pere-inconnu-jean-legrosdidier-1627", "mere-inconnue-jean-legrosdidier-1627"],
    "catherine-leclerc": ["g13-s153-26", "pere-inconnu-catherine-leclerc", "mere-inconnue-catherine-leclerc"],
    "francois-humbert-1641": ["g13-s153-27", "estienne-humbert", "francoise-viard"],
    "barbe-marchal": ["g13-s153-28", "guillaume-marchal", "margueritte-minsuy"],
    "alexandre-mathias-1700": ["g10-s154-1", "pere-inconnu-alexandre-mathias-1700", "mere-inconnue-alexandre-mathias-1700"],
    "lucie-toussaint-malancourt": ["g10-s154-2", "pere-inconnu-lucie-toussaint-malancourt", "mere-inconnue-lucie-toussaint-malancourt"],
    "jean-renouard-1730": ["g10-s154-3", "pere-inconnu-jean-renouard-1730", "mere-inconnue-jean-renouard-1730"],
    "marguerite-wacquant": ["g10-s154-4", "pere-inconnu-marguerite-wacquant", "mere-inconnue-marguerite-wacquant"],
    "anne-aymee-1675": ["g11-s154-1", "pere-inconnu-anne-aymee-1675", "mere-inconnue-anne-aymee-1675"],
    "barbe-blaise-1674": ["g11-s154-2", "pere-inconnu-barbe-blaise-1674", "mere-inconnue-barbe-blaise-1674"],
    "barbe-saintjevin-malancourt": ["g11-s154-3", "pere-inconnu-barbe-saintjevin-malancourt", "mere-inconnue-barbe-saintjevin-malancourt"],
    "jean-arnould-1719": ["g11-s154-4", "pere-inconnu-jean-arnould-1719", "mere-inconnue-jean-arnould-1719"],
    "jean-deforge-malancourt": ["g11-s154-5", "pere-inconnu-jean-deforge-malancourt", "mere-inconnue-jean-deforge-malancourt"],
    "jean-gerard-malancourt": ["g11-s154-6", "pere-inconnu-jean-gerard-malancourt", "mere-inconnue-jean-gerard-malancourt"],
    "jean-nicolas-1680": ["g11-s154-7", "pere-inconnu-jean-nicolas-1680", "mere-inconnue-jean-nicolas-1680"],
    "jeanne-dharancy": ["g11-s154-8", "pere-inconnu-jeanne-dharancy", "mere-inconnue-jeanne-dharancy"],
    "jeanne-millet": ["g11-s154-9", "pere-inconnu-jeanne-millet", "mere-inconnue-jeanne-millet"],
    "jeanne-regnault-1660": ["g11-s154-10", "pere-inconnu-jeanne-regnault-1660", "mere-inconnue-jeanne-regnault-1660"],
    "madeleine-varin-malancourt": ["g11-s154-11", "pere-inconnu-madeleine-varin-malancourt", "mere-inconnue-madeleine-varin-malancourt"],
    "marguerite-camus-1680": ["g11-s154-12", "pere-inconnu-marguerite-camus-1680", "mere-inconnue-marguerite-camus-1680"],
    "marguerite-didier": ["g11-s154-13", "pere-inconnu-marguerite-didier", "mere-inconnue-marguerite-didier"],
    "marie-caillard": ["g11-s154-14", "pere-inconnu-marie-caillard", "mere-inconnue-marie-caillard"],
    "martin-perottin-1690": ["g11-s154-15", "pere-inconnu-martin-perottin-1690", "mere-inconnue-martin-perottin-1690"],
    "nicolas-desoudin-1670": ["g11-s154-16", "pere-inconnu-nicolas-desoudin-1670", "mere-inconnue-nicolas-desoudin-1670"],
    "pierre-jouron-1675": ["g11-s154-17", "pere-inconnu-pierre-jouron-1675", "mere-inconnue-pierre-jouron-1675"],
    "pierre-viard-malancourt": ["g11-s154-18", "pere-inconnu-pierre-viard-malancourt", "mere-inconnue-pierre-viard-malancourt"],
    "robert-manciaux-1665": ["g11-s154-19", "pere-inconnu-robert-manciaux-1665", "mere-inconnue-robert-manciaux-1665"],
    "nicolas-bracquemart": ["g10-s155-1", "pere-inconnu-nicolas-bracquemart", "mere-inconnue-nicolas-bracquemart"],
    "anne-verton": ["g10-s155-2", "pere-inconnu-anne-verton", "mere-inconnue-anne-verton"],
    "marguerite-saintjevin": ["g10-s155-3", "pere-inconnu-marguerite-saintjevin", "mere-inconnue-marguerite-saintjevin"],
    "anne-guillaume": ["g11-s155-1", "pere-inconnu-anne-guillaume", "mere-inconnue-anne-guillaume"],
    "anne-noel-malancourt": ["g11-s155-2", "pere-inconnu-anne-noel-malancourt", "mere-inconnue-anne-noel-malancourt"],
    "barbe-husson": ["g11-s155-3", "pere-inconnu-barbe-husson", "mere-inconnue-barbe-husson"],
    "francois-etienne-1680": ["g11-s155-4", "pere-inconnu-francois-etienne-1680", "mere-inconnue-francois-etienne-1680"],
    "helene-charpentier-malancourt": ["g11-s155-5", "pere-inconnu-helene-charpentier-malancourt", "mere-inconnue-helene-charpentier-malancourt"],
    "helene-mauchausse": ["g11-s155-6", "pere-inconnu-helene-mauchausse", "mere-inconnue-helene-mauchausse"],
    "jean-jouron-1680": ["g11-s155-7", "pere-inconnu-jean-jouron-1680", "mere-inconnue-jean-jouron-1680"],
    "jean-regnauld-1695": ["g11-s155-8", "pere-inconnu-jean-regnauld-1695", "mere-inconnue-jean-regnauld-1695"],
    "jeanne-boulanger": ["g11-s155-9", "pere-inconnu-jeanne-boulanger", "mere-inconnue-jeanne-boulanger"],
    "jeanne-harmand": ["g11-s155-10", "pere-inconnu-jeanne-harmand", "mere-inconnue-jeanne-harmand"],
    "jeanne-mouton-malancourt": ["g11-s155-11", "pere-inconnu-jeanne-mouton-malancourt", "mere-inconnue-jeanne-mouton-malancourt"],
    "louis-didier-malancourt": ["g11-s155-12", "pere-inconnu-louis-didier-malancourt", "mere-inconnue-louis-didier-malancourt"],
    "marie-bonmarin": ["g11-s155-13", "pere-inconnu-marie-bonmarin", "mere-inconnue-marie-bonmarin"],
    "nicolas-francois-malancourt": ["g11-s155-14", "pere-inconnu-nicolas-francois-malancourt", "mere-inconnue-nicolas-francois-malancourt"],
    "nicolas-jonvot": ["g11-s155-15", "pere-inconnu-nicolas-jonvot", "mere-inconnue-nicolas-jonvot"],
    "nicolas-labbe-avant1758": ["g11-s155-16", "pere-inconnu-nicolas-labbe-avant1758", "mere-inconnue-nicolas-labbe-avant1758"],
    "nicole-regnauld": ["g11-s155-17", "pere-inconnu-nicole-regnauld", "mere-inconnue-nicole-regnauld"],
    "pierre-arnould-1749": ["g11-s155-18", "pere-inconnu-pierre-arnould-1749", "mere-inconnue-pierre-arnould-1749"],
    "pierre-lahausse-avant1745": ["g11-s155-19", "pere-inconnu-pierre-lahausse-avant1745", "mere-inconnue-pierre-lahausse-avant1745"],
    "francois-louvent": ["g13-s155-1", "pere-inconnu-francois-louvent", "mere-inconnue-francois-louvent"],
    "jeanne-vyard": ["g13-s155-2", "pere-inconnu-jeanne-vyard", "mere-inconnue-jeanne-vyard"],
    "marie-hacquin": ["g13-s155-3", "pere-inconnu-marie-hacquin", "mere-inconnue-marie-hacquin"],
    "jean-jolicor-ancien-pere": ["g13-s155-4", "pere-inconnu-jean-jolicor-ancien-pere", "mere-inconnue-jean-jolicor-ancien-pere"],
    "antoinette-legros": ["g10-s156-1", "pere-inconnu-antoinette-legros", "mere-inconnue-antoinette-legros"],
    "antoinette-nadalon": ["g10-s156-2", "pere-inconnu-antoinette-nadalon", "mere-inconnue-antoinette-nadalon"],
    "catherine-michonnet": ["g10-s156-3", "pere-inconnu-catherine-michonnet", "mere-inconnue-catherine-michonnet"],
    "leonard-tabard": ["g10-s156-4", "pere-inconnu-leonard-tabard", "mere-inconnue-leonard-tabard"],
    "jean-baron": ["g11-s156-1", "pere-inconnu-jean-baron", "mere-inconnue-jean-baron"],
    "jean-tanty": ["g11-s156-2", "jacques-tanty-156", "therese-michonnet-156"],
    "josephe-soutier": ["g11-s156-3", "pere-inconnu-josephe-soutier", "mere-inconnue-josephe-soutier"],
    "leonarde-lamarche": ["g11-s156-4", "jean-lamarche-156", "anne-richon-156"],
    "valerie-mondeneix": ["g11-s156-5", "pere-inconnu-valerie-mondeneix", "mere-inconnue-valerie-mondeneix"],
    "annet-fradet": ["g12-s156-1", "pere-inconnu-annet-fradet", "mere-inconnue-annet-fradet"],
    "gabrielle-deshuillard": ["g12-s156-2", "pere-inconnu-gabrielle-deshuillard", "mere-inconnue-gabrielle-deshuillard"],
    "henriette-sommitte": ["g12-s156-3", "pere-inconnu-henriette-sommitte", "mere-inconnue-henriette-sommitte"],
    "jean-crepiat-pere": ["g12-s156-4", "pere-inconnu-jean-crepiat-pere", "mere-inconnue-jean-crepiat-pere"],
    "jean-louis-liron": ["g12-s156-5", "pere-inconnu-jean-louis-liron", "mere-inconnue-jean-louis-liron"],
    "leonard-bourbon": ["g12-s156-6", "pere-inconnu-leonard-bourbon", "mere-inconnue-leonard-bourbon"],
    "leonard-gandy-1679": ["g12-s156-7", "pere-inconnu-leonard-gandy-1679", "mere-inconnue-leonard-gandy-1679"],
    "marguerite-brisebois-1710": ["g12-s156-8", "antoine-brisebois-156", "isabeau-soligna-156"],
    "marie-tournisson": ["g12-s156-9", "pere-inconnu-marie-tournisson", "mere-inconnue-marie-tournisson"],
    "martiale-baniard": ["g12-s156-10", "pere-inconnu-martiale-baniard", "mere-inconnue-martiale-baniard"],
    "anne-bajolos": ["g11-s157-1", "pere-inconnu-anne-bajolos", "mere-inconnue-anne-bajolos"],
    "anne-marie-tangeneckert": ["g11-s157-2", "pere-inconnu-anne-marie-tangeneckert", "mere-inconnue-anne-marie-tangeneckert"],
    "claude-bouvier": ["g11-s157-3", "pere-inconnu-claude-bouvier", "mere-inconnue-claude-bouvier"],
    "francois-busselot-pere": ["g11-s157-4", "francois-busselot-157", "anne-hance-157"],
    "francoise-etienne": ["g11-s157-5", "pere-inconnu-francoise-etienne", "mere-inconnue-francoise-etienne"],
    "jean-baptiste-maxe": ["g11-s157-6", "martin-maxe-157", "francoise-baltazard-157"],
    "joseph-joggerts": ["g11-s157-7", "pere-inconnu-joseph-joggerts", "mere-inconnue-joseph-joggerts"],
    "marie-anne-couchot": ["g11-s157-8", "charles-couchot-157", "marie-anne-leclerc-157"],
    "catherine-remy": ["g12-s157-1", "claude-remy-157", "anne-chambredieu-157"],
    "francoise-seroux-1684": ["g12-s157-2", "claude-seroux-157", "marie-jacquet-157"],
    "jean-petit-1672": ["g12-s157-3", "pere-inconnu-jean-petit-1672", "mere-inconnue-jean-petit-1672"],
    "simon-dalichamp": ["g12-s157-4", "francois-dalichamps-157", "anne-morel-157"],
    "anne-goujat": ["g13-s157-1", "pere-inconnu-anne-goujat", "mere-inconnue-anne-goujat"],
    "anne-mitouart": ["g13-s157-2", "pere-inconnu-anne-mitouart", "mere-inconnue-anne-mitouart"],
    "elisabeth-maginot-briel": ["g13-s157-3", "pere-inconnu-elisabeth-maginot-briel", "mere-inconnue-elisabeth-maginot-briel"],
    "francoise-claude": ["g13-s157-4", "pere-inconnu-francoise-claude", "mere-inconnue-francoise-claude"],
    "jean-briel-1665": ["g13-s157-5", "pere-inconnu-jean-briel-1665", "mere-inconnue-jean-briel-1665"],
    "jean-jacquot-1648": ["g13-s157-6", "pere-inconnu-jean-jacquot-1648", "mere-inconnue-jean-jacquot-1648"],
    "simon-gruyer": ["g13-s157-7", "pere-inconnu-simon-gruyer", "mere-inconnue-simon-gruyer"],
    "anne-jeanne-claude": ["g14-s157-1", "pere-inconnu-anne-jeanne-claude", "mere-inconnue-anne-jeanne-claude"],
    "claude-bardin": ["g14-s157-2", "pere-inconnu-claude-bardin", "mere-inconnue-claude-bardin"],
    "jacob-baudin": ["g14-s157-3", "pere-inconnu-jacob-baudin", "mere-inconnue-jacob-baudin"],
    "jean-deconte": ["g14-s157-4", "pere-inconnu-jean-deconte", "mere-inconnue-jean-deconte"],
    "marie-blaquemin": ["g14-s157-5", "pere-inconnu-marie-blaquemin", "mere-inconnue-marie-blaquemin"],
    "marie-chevallier": ["g14-s157-6", "pere-inconnu-marie-chevallier", "mere-inconnue-marie-chevallier"],
    "marie-inconnue-deconte": ["g14-s157-7", "pere-inconnu-marie-inconnue-deconte", "mere-inconnue-marie-inconnue-deconte"],
    "marie-raulin": ["g14-s157-8", "pere-inconnu-marie-raulin", "mere-inconnue-marie-raulin"],
    "paul-martel": ["g14-s157-9", "andre-martel-157", "jeanne-hurat-157"],
    "pierre-sorin": ["g14-s157-10", "pierre-sorin-157", "mere-inconnue-pierre-sorin"],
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
