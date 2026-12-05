# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Les transformations chimiques » (physique-chimie 4e, notion 536).

Chaque clé est justifiée : définition, réactifs et produits lus dans le bilan, tests du programme, physique ou
chimique, conservation de la masse (récipient fermé, ouvert, réactif pris à l'air), conditions de la rouille.
Masses recalculées (et contrôlées par les masses molaires : C 12, H 1, O 16, Mg 24, Fe 56). Structure, parties,
niveaux, vrai-faux, figures d'énoncé et de contexte sans vert ni réponse, réponses non dévoilées par une correction
antérieure, largeurs, données absentes du cours, des exercices et de la fiche.

    python verif_quiz.py
"""
import re
import sys
from fractions import Fraction as Fr
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, MF = V.Q, V.FIGM
FIG = MF.FIGURES
D = MF.DONNEES
EXO = V.QUIZ["quiz"][3]
DOSSIER = Path(__file__).resolve().parents[1]
COURS = (DOSSIER / "cours_538.txt").read_text(encoding="utf-8").replace(" ", " ")
SOURCES = "".join((DOSSIER / n).read_text(encoding="utf-8") for n in ("cours_538.txt", "exercices.txt", "fiche_476.txt")).replace(" ", " ")
M = {"C": 12, "H": 1, "O": 16, "Mg": 24, "Fe": 56}


def absent(tok):
    motif = re.escape(tok)
    if tok[0].isdigit():
        motif = r"(?<![0-9}])" + motif
    elif tok[0].isalpha():
        motif = r"(?<!\w)" + motif
    if tok[-1].isdigit():
        motif += r"(?![0-9]|\{,\}[0-9])"
    elif tok[-1].isalpha():
        motif += r"(?!\w)"
    return re.search(motif, SOURCES, re.I) is None


def dans_cours(*morceaux):
    return all(m in COURS for m in morceaux)


def texte(*ids):
    return "".join(Q[i]["explication"] + FIG[i + "_corrige"] for i in ids)


V.titre("Structure")
V.structure()
PP = V.QUIZ["parties"]
V.ok([b["parties"] for b in V.QUIZ["quiz"][:3]] == [PP[0:2], PP[2:4], PP[4:6]], "quiz 1 : parties I-II ; quiz 2 : III-IV ; quiz 3 : V-VI")
V.ok(all({q["partie"] for q in b["questions"]} == set(b["parties"]) for b in V.QUIZ["quiz"][:3]), "chaque quiz couvre exactement ses parties")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(EXO["parties"] == PP and [q["partie"] for q in EXO["questions"]] == [PP[0], PP[1], PP[2], PP[2], PP[3], PP[4], PP[4], PP[5]],
     "épreuve : les six parties dans l'ordre")
V.ok(EXO["duree"] == 25 and EXO.get("contexte_figure") == "x_contexte", "épreuve : 25 minutes, réchaud en figure de contexte")
ROM = ("I", "II", "III", "IV", "V", "VI")
V.ok(len(PP) == 6 and all(f"## {r}. {p}\n" in COURS for r, p in zip(ROM, PP)), "parties = titres des six sections de contenu du cours")
V.ok("## VII. Les erreurs à éviter" in COURS, "section VII = récapitulatif des pièges, repris dans les erreurs fréquentes")
V.ok(all("::: attention Erreur fréquente" in q["explication"] and re.search(r"^1\. \*\*.*\n2\. \*\*.*\n3\. \*\*", q["explication"], re.M)
         and "::: resultat\n" in q["explication"] for q in V.QUESTIONS), "chaque correction : 3 étapes numérotées, un résultat et une erreur fréquente")
V.ok(all("(figure)" in q["explication"] for q in V.QUESTIONS), "chaque correction renvoie à son schéma « (figure) »")
V.ok(all(q.get("figure_corrige") == q["id"] + "_corrige" and q["id"] + "_corrige" in FIG for q in V.QUESTIONS), "un schéma par correction")
ENONCES = {"c2"}
V.ok({q["id"] for q in V.QUESTIONS if q.get("figure")} == ENONCES and Q["c2"]["figure"] == "c2_enonce", "figure d'énoncé : c2 seulement")
V.ok("(figure)" in Q["c2"]["enonce"] and not any("figure" in q["enonce"] for q in V.QUESTIONS if q["id"] not in ENONCES),
     "les énoncés renvoient à leur figure, et seulement s'il y en a une")
V.ok("(figure)" in EXO["contexte"] and "otGreen" not in FIG["x_contexte"] and "green" not in FIG["x_contexte"].lower(),
     "contexte : renvoie au réchaud, dessin sans vert")
V.ok("otGreen" not in FIG["c2_enonce"] and "1{,}1" not in FIG["c2_enonce"] and "s’échappe" not in FIG["c2_enonce"],
     "c2 : figure d'énoncé sans vert, sans la masse cherchée")
V.ok(sum(1 for q in V.QUESTIONS if q["type"] == "vf" and q["reponse"]) == 2
     and sum(1 for q in V.QUESTIONS if q["type"] == "vf" and not q["reponse"]) == 2, "vrai-faux : 2 vrais (b3, x2), 2 faux (a2, c3)")
for q in V.QUESTIONS:
    if q["type"] == "multi":
        V.ok(re.search(r"::: resultat\nVraies : ", q["explication"]) is not None, f"{q['id']} : résultat « Vraies : … »")
grilles = [tuple(sorted(q["bonnes"])) for q in V.QUESTIONS if q["type"] == "multi"]
V.ok(len(set(grilles)) == len(grilles), f"grilles des multi toutes différentes ({grilles})")
V.ok(not any(re.search(r"(premi|deuxi|troisi|quatri|cinqui)[eè]m?e? (réponse|choix|proposition)", q["explication"]) for q in V.QUESTIONS),
     "aucune correction ne désigne un choix par sa place")
V.ok(not any("brevet" in (q["enonce"] + q["explication"]).lower() for q in V.QUESTIONS), "jamais le mot « brevet »")
V.ok(all(re.search(r"[0-9]", q["enonce"]) is None or "$" in q["enonce"] for q in V.QUESTIONS), "nombres des énoncés en mode mathématique")

V.titre("Rien n'est dévoilé avant d'être demandé")
V.ok("dioxyde de carbone" not in texte("x1", "x2", "x3") and "dioxyde de carbone" not in FIG["x_contexte"] + EXO["contexte"],
     "x1-x3 et contexte : le dioxyde de carbone (produit identifié en x4) n'est pas nommé comme produit")
V.ok("à identifier" in FIG["x2_corrige"] and "dioxyde" not in FIG["x2_corrige"] and "$+$ eau" not in FIG["x2_corrige"],
     "x2 : les produits restent « à identifier »")
V.ok("142" not in texte("x1", "x2", "x3", "x4", "x5", "x6") and "1{,}6" not in texte("x1", "x2", "x3", "x4", "x5", "x6", "x7"),
     "épreuve : 142 g (x7) et 1,60 g (x8) n'apparaissent pas avant leur question")
V.ok("dioxyde de carbone" not in texte("b1", "b2") and "trouble" not in FIG["b1_corrige"], "b1, b2 : ne disent pas ce qu'identifie l'eau de chaux (b3)")
V.ok("1{,}1" not in texte("c1") and "0{,}24" not in texte("c1", "c2"), "c1, c2 : ne donnent pas les réponses de c2, c3")

V.titre("Largeurs (téléphone)")
from PIL import Image  # noqa: E402
IMG = Path(__file__).resolve().parent / "figures" / "images"
larg = {n: Image.open(IMG / (n + ".png")).size[0] for n in FIG}
V.ok(max(larg.values()) <= 730, f"les {len(FIG)} images font au plus 730 px de large (max {max(larg.values())} px)")

V.titre("Données")
for mot in ("Tom", "réchaud", "éthanol", "butane", "briquet", "charbon", "magnésium", "soufre", "fil de cuivre", "oxyde de cuivre",
            "glace carbonique", "café", "craie", "citron", "vin", "eau oxygénée", "pomme de terre", "plante aquatique", "beurre",
            "pomme", "artifice", "paille", "expiré", "eau gazeuse", "vélo", "vis", "gamelle", "bocal", "camp", "pluie", "tiroir",
            "sous vide", "236{,}8", "184{,}7", "183{,}6", "1{,}1", "0{,}36", "0{,}60", "0{,}24", "46", "96", "142", "88", "54",
            "1{,}12", "0{,}48", "1{,}60"):
    V.ok(absent(mot), f"donnée « {mot} » absente du cours, des exercices et de la fiche")
V.ok(not absent("Lina") and not absent("Lavoisier") and not absent("312{,}4"), "contrôle du balayage : « Lina », « Lavoisier », « 312,4 » sont trouvés")

# ================================================================== quiz 1
V.titre("Quiz 1 : reconnaître, réactifs et produits")
V.ok(dans_cours("des espèces chimiques disparaissent et de **nouvelles espèces chimiques** apparaissent"), "cours : définition")
V.cle(Q["a1"], [c.startswith("Des espèces chimiques disparaissent et de nouvelles") for c in Q["a1"]["choix"]])
V.ok("éthanol" in FIG["a1_corrige"] and "acide acétique" in FIG["a1_corrige"], "a1 : le vin (éthanol) devient vinaigre (acide acétique)")
V.ok(dans_cours("Dans une **transformation physique** (changement d’état, dissolution, mélange), les espèces chimiques restent les mêmes."),
     "cours : transformation physique = mêmes espèces")
V.vf(Q["a2"], False)
V.ok("déjà" in Q["a2"]["explication"] and "dissous" in FIG["a2_corrige"], "a2 : le gaz était déjà dissous : rien de nouveau")
V.ok(dans_cours("Les **réactifs** sont les espèces chimiques qui disparaissent", "Les **produits** sont les espèces chimiques qui apparaissent"),
     "cours : réactifs et produits")
gauche, droite = Q["a3"]["enonce"].split(r"$\rightarrow$")
prod = [p.strip(" .?") for p in droite.split("Quels")[0].split("$+$")]
V.ok(prod == ["dioxyde de carbone", "eau"] and "butane" in gauche and "dioxygène" in gauche, "a3 : produits lus à droite de la flèche")
V.cle(Q["a3"], [c == "Le dioxyde de carbone et l’eau." for c in Q["a3"]["choix"]])
V.ok([d.replace("\\\\", " ") for _, d in MF.A4] == Q["a4"]["droite"]
     and all(g.split("\\\\")[0].split()[-1] in q for (g, _), q in zip(MF.A4, Q["a4"]["gauche"])),
     "a4 : lignes du tableau = paires de l'énoncé, dans l'ordre")
cles = (("charbon", "carbone $+$ dioxygène"), ("eau oxygénée", "eau oxygénée $\\rightarrow$"), ("cuivre", "cuivre $+$ dioxygène"),
        ("soufre", "soufre $+$ dioxygène"))
V.ok(all(a in g and b in d for (a, b), g, d in zip(cles, Q["a4"]["gauche"], Q["a4"]["droite"])), "a4 : chaque bilan part du réactif de la situation")
V.ok("dioxyde de soufre" in Q["a4"]["droite"][3] and "piquante" in Q["a4"]["gauche"][3] and "noircit" in Q["a4"]["gauche"][2]
     and "mousse" in Q["a4"]["gauche"][1], "a4 : indices observables (odeur piquante, noircit, mousse de dioxygène)")
a5 = Q["a5"]["choix"]
V.cle(Q["a5"], ["oxyde de magnésium" in a5[0], "magnésium et le dioxygène" in a5[1],
                a5[2].split(r"$\rightarrow$")[1].strip(" .") == "oxyde de magnésium", False, False])
V.ok("lumière" in a5[3] and "réactif" in a5[4], "a5 : la lumière n'est pas une espèce ; l'oxyde est à droite de la flèche (produit)")

# ================================================================== quiz 2
V.titre("Quiz 2 : les tests, physique ou chimique")
V.ok(dans_cours("| eau | sulfate de cuivre anhydre | blanc → bleu |", "| dioxyde de carbone | eau de chaux | elle se trouble |",
                "| dioxygène | bûchette incandescente | elle se rallume |"), "cours : les trois tests")
V.cle(Q["b1"], [c.startswith("Le sulfate de cuivre anhydre") for c in Q["b1"]["choix"]])
V.ok(f"fill={MF.SULF_BLEU}" in FIG["b1_corrige"] and f"fill={MF.SULF_BLANC}" in FIG["b1_corrige"],"b1 : la coupelle devient bleue sur le schéma")
E2 = Q["b2"]["etapes"]
V.ok(E2[0].startswith("Allumer") and E2[1].startswith("Souffler") and E2[2].startswith("Introduire") and E2[3].startswith("Observer"),
     "b2 : allumer, souffler, introduire, observer (méthode du cours)")
V.ok(dans_cours("1. Allumer une bûchette, puis souffler la flamme", "2. Introduire la bûchette incandescente"), "cours : test du dioxygène")
V.ok("plante aquatique" in Q["b2"]["enonce"], "b2 : gaz d'une plante aquatique éclairée (du dioxygène)")
V.vf(Q["b3"], True)
V.ok("trouble" in Q["b3"]["enonce"] and "eau de chaux" in Q["b3"]["enonce"], "b3 : eau de chaux troublée = dioxyde de carbone")
V.cle(Q["b4"], [c.startswith("Le beurre fond") for c in Q["b4"]["choix"]])
V.ok(all(m in FIG["b4_corrige"] for m in ("le beurre fond", "une pomme brunit", "un feu d’artifice", "le magnésium brûle")),
     "b4 : les quatre situations dans le tableau")
V.cle(Q["b5"], [True, False, True, False, True])
V.ok("solide" in Q["b5"]["choix"][2] and "gazeux" in Q["b5"]["choix"][2] and "déjà" in Q["b5"]["choix"][4] and "solide" in Q["b5"]["enonce"],
     "b5 : glace carbonique = dioxyde de carbone solide ; changement d'état")

# ================================================================== quiz 3
V.titre("Quiz 3 : la masse se conserve, la rouille")
V.ok(dans_cours("**la masse totale se conserve** : la masse des réactifs consommés est égale à la masse des produits formés"),
     "cours : conservation de la masse")
V.cle(Q["c1"], [c == "Elle reste la même." for c in Q["c1"]["choix"]])
V.ok(FIG["c1_corrige"].count(f"${MF.fr(D['c1'])}$ g") == 2 and "236{,}8" in Q["c1"]["explication"], "c1 : 236,8 g avant et après, flacon fermé")
m0, m1 = (Fr(str(x)) for x in D["c2"])
V.saisies(Q["c2"], m0 - m1)
V.ok(m0 + m1 == Fr("368.3") and set(Q["c2"]["refusees"]) == {"368,3", "183,6", "184,7"}, "c2 : refusées 368,3 (somme), 183,6, 184,7")
V.ok("184{,}7" in Q["c2"]["enonce"] and "183{,}6" in Q["c2"]["enonce"] and "184{,}7" in FIG["c2_enonce"] and "183{,}6" in FIG["c2_enonce"],
     "c2 : masses de l'énoncé = masses du schéma")
mg, ox = (Fr(str(x)) for x in D["c3"])
o2 = ox - mg
V.ok(o2 == Fr("0.24") and mg + o2 == ox and "0{,}24" in FIG["c3_corrige"], "c3 : 0,60 − 0,36 = 0,24 g de dioxygène ; 0,36 + 0,24 = 0,60")
V.ok(mg / M["Mg"] == o2 / M["O"] and mg / M["Mg"] * (M["Mg"] + M["O"]) == ox, "c3 : masses molaires (Mg 24, O 16) : 0,015 mol, MgO 0,60 g")
V.vf(Q["c3"], mg + o2 != ox)
V.ok(dans_cours("le fer a besoin à la fois d’eau et du dioxygène"), "cours : il faut de l'eau et du dioxygène")
V.cle(Q["c4"], [c.startswith("Dehors, sous la pluie") for c in Q["c4"]["choix"]])
V.ok(dans_cours("on isole le fer de l’air et de l’eau : peinture, graisse"), "cours : protéger le fer")
V.cle(Q["c5"], [False, True, True, False, True])
V.ok("apporte le dioxygène" in Q["c5"]["choix"][0] and "perd de la masse" in Q["c5"]["choix"][3], "c5 : affirmations fausses : graisse, perte de masse")

# ================================================================== épreuve
V.titre("Épreuve : le réchaud du camp")
V.cle(Q["x1"], [c.startswith("Une flamme et un fort dégagement de chaleur") for c in Q["x1"]["choix"]])
V.vf(Q["x2"], True)
V.ok("à identifier" in FIG["x2_corrige"] and "dioxygène de l’air" in FIG["x2_corrige"], "x2 : réactifs éthanol et dioxygène ; produits à identifier")
V.cle(Q["x3"], [c.startswith("Le déposer sur du sulfate de cuivre anhydre") for c in Q["x3"]["choix"]])
E4 = Q["x4"]["etapes"]
V.ok(E4[0].startswith("Tenir un bocal") and E4[1].startswith("Retirer le bocal et le boucher") and E4[2].startswith("Verser un peu d’eau de chaux")
     and E4[3].startswith("Observer"), "x4 : recueillir, boucher, eau de chaux et agiter, observer")
V.cle(Q["x5"], [c.startswith("Non : le café se dissout") for c in Q["x5"]["choix"]])
e, o, co2, h2o = D["x7"]
V.ok(e == 2 * M["C"] + 6 * M["H"] + M["O"] and o == 3 * 2 * M["O"] and co2 == 2 * (M["C"] + 2 * M["O"]) and h2o == 3 * (2 * M["H"] + M["O"]),
     "x7 : C2H6O + 3 O2 → 2 CO2 + 3 H2O : 46 + 96 = 88 + 54 (masses molaires)")
V.cle(Q["x6"], ["quitté le réchaud" in Q["x6"]["choix"][0], False, e + o > e, "récipient fermé" in Q["x6"]["choix"][3], o == 0])
V.ok("$46$" in Q["x6"]["enonce"], "x6 : le réchaud perd 46 g (l'éthanol brûlé)")
V.saisies(Q["x7"], Fr(e + o))
V.ok(e + o == co2 + h2o == 142 and abs(o - e) == 50 and set(Q["x7"]["refusees"]) == {"50", "46", "96"}, "x7 : 142 g ; refusées 50 (96 − 46), 46, 96")
fe, ox8 = (Fr(str(x)) for x in D["x8"])
V.saisies(Q["x8"], fe + ox8)
V.ok(fe / M["Fe"] == Fr(2, 100) and ox8 == fe / M["Fe"] * Fr(3, 4) * 2 * M["O"] and fe / M["Fe"] / 2 * (2 * M["Fe"] + 3 * M["O"]) == fe + ox8,
     "x8 : 4 Fe + 3 O2 → 2 Fe2O3 : 0,02 mol de fer, 0,48 g de dioxygène, 1,60 g de rouille")
V.ok(fe - ox8 == Fr("0.64") and "0,64" in Q["x8"]["refusees"], "x8 : refusée 0,64 (soustraction)")
V.fin()
