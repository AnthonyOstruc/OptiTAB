# -*- coding: utf-8 -*-
r"""Vérifications du quiz « L'Univers et le système solaire » (physique-chimie 4e, notion 539).

Chaque conversion est recalculée (UA ↔ km, durée du trajet de la lumière, al ↔ km, notation scientifique, écarts de
puissances de dix) ; les positions des schémas à l'échelle sont relues (axes en UA et en millions d'al, Voie lactée,
échelles de puissances de dix). Structure, parties, niveaux, vrai-faux, contexte sans vert ni réponse, réponses non
dévoilées avant leur question, largeurs, données absentes du cours, des exercices et de la fiche.

    python verif_quiz.py
"""
import math
import re
import sys
from fractions import Fraction as Fr
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, MF = V.Q, V.FIGM
FIG = MF.FIGURES
EXO = V.QUIZ["quiz"][3]
DOSSIER = Path(__file__).resolve().parents[1]
COURS = (DOSSIER / "cours_541.txt").read_text(encoding="utf-8").replace(" ", " ")
SOURCES = "".join((DOSSIER / n).read_text(encoding="utf-8") for n in ("cours_541.txt", "exercices.txt", "fiche_479.txt")).replace(" ", " ")
UA, C, AL = 150, 300000, 9.46e12                    # millions de km ; km/s ; km


def absent(tok):
    motif = re.escape(tok)
    if tok[0].isdigit():
        motif = r"(?<![0-9}~])" + motif
    elif tok[0].isalpha():
        motif = r"(?<!\w)" + motif
    if tok[-1].isdigit():
        motif += r"(?![0-9]|\{,\}[0-9]|~[0-9])"
    elif tok[-1].isalpha():
        motif += r"(?!\w)"
    return re.search(motif, SOURCES, re.I) is None


def dans_cours(*morceaux):
    return all(m in COURS for m in morceaux)


def texte(*ids):
    return "".join(Q[i]["explication"] + FIG[i + "_corrige"] for i in ids)


def nombre(t, n):
    """Le nombre n (écrit en LaTeX : 1~350, 2{,}7) figure-t-il dans t, isolé ?"""
    return re.search(r"(?<![0-9}~,.!])" + re.escape(n) + r"(?![0-9.]|\{,\}[0-9]|~[0-9])", t) is not None


V.titre("Structure")
V.structure()
PP = V.QUIZ["parties"]
V.ok(PP == ["Le système solaire", "Les distances dans le système solaire", "La vitesse de la lumière et l’année-lumière",
            "Étoiles, galaxies et Univers", "Ordres de grandeur et puissances de dix", "Voir loin, c’est voir dans le passé"]
     and all(f"## {r}. {p}" in COURS for r, p in zip(("I", "II", "III", "IV", "V", "VI"), PP)),
     "parties = les six sections de contenu du cours (I à VI), dans l'ordre")
V.ok("## VII. Les erreurs à éviter" in COURS, "la section VII récapitule les pièges, repris dans les erreurs fréquentes")
B = V.QUIZ["quiz"]
V.ok(B[0]["parties"] == PP[0:2] and B[1]["parties"] == PP[2:4] and B[2]["parties"] == PP[4:6], "découpage 6 parties : [0:2], [2:4], [4:6]")
NIV = {"Découverte": "D", "Entraînement": "E", "Approfondissement": "A"}
V.ok(["".join(NIV[q["niveau"]] for q in b["questions"]) for b in B[:3]] == ["DDEEA", "DEEEA", "DEEEA"], "niveaux : DDEEA, DEEEA, DEEEA")
V.ok("".join(NIV[q["niveau"]] for q in EXO["questions"]) == "DDEEEAAA" and EXO["duree"] == 25, "épreuve : 8 questions DDEEEAAA, 25 min")
rangs = [PP.index(q["partie"]) for q in EXO["questions"]]
V.ok(rangs == sorted(rangs) and set(rangs) == set(range(6)), f"épreuve : parties dans l'ordre du cours, toutes présentes ({rangs})")
V.ok(sum(1 for q in V.QUESTIONS if q["type"] == "vf" and q["reponse"]) == 2
     and sum(1 for q in V.QUESTIONS if q["type"] == "vf" and not q["reponse"]) == 2, "vrai-faux : 2 vrais (b3, c4), 2 faux (a2, x2)")
for q in V.QUESTIONS:
    if q["type"] == "multi":
        V.ok(re.search(r"::: resultat\nVraies : ", q["explication"]) is not None, f"{q['id']} : résultat « Vraies : … »")
    V.ok(re.search(r"^1\. \*\*.+\n2\. \*\*.+\n3\. \*\*.+\n\n::: resultat\n.+\n:::\n\n::: attention Erreur fréquente\n.+\n:::$",
                   q["explication"]) is not None, f"{q['id']} : correction 1-2-3, résultat, erreur fréquente")
    V.ok("(figure)" in q["explication"].split("\n")[0], f"{q['id']} : la première étape renvoie au schéma")
grilles = [tuple(sorted(q["bonnes"])) for q in V.QUESTIONS if q["type"] == "multi"]
V.ok(len(set(grilles)) == len(grilles), f"grilles des multi toutes différentes ({grilles})")
V.ok(not any(re.search(r"(premi|deuxi|troisi|quatri|cinqui)[eè]m?e? (réponse|choix|proposition)", q["explication"]) for q in V.QUESTIONS),
     "aucune correction ne désigne un choix par sa place")
V.ok(not any("brevet" in (q["enonce"] + q["explication"]).lower() for q in V.QUESTIONS), "jamais le mot « brevet »")

V.titre("Rien n'est dévoilé avant d'être demandé")
V.ok(not nombre(texte("a1", "a2", "a3"), "420"), "quiz 1 : 420 millions de km (a4) absent des corrections précédentes")
V.ok(not re.search(r"\$5\$ min", texte("b1")), "quiz 2 : 5 min (b2) absent de b1")
V.ok(not nombre(texte("c1", "c2"), "14"), "quiz 3 : 14 puissances de dix (c3) absent de c1 et c2")
V.ok(not re.search(r"(?<![0-9}~,])9(?![0-9]|\{,\}|~)\$? UA", texte("x1", "x2")), "épreuve : 9 UA (x3) absent de x1 et x2")
V.ok(not nombre(texte("x1", "x2", "x3"), "75"), "épreuve : 75 min (x4) absent de x1 à x3")
V.ok(not nombre(texte("x1", "x2", "x3", "x4", "x5"), "20") and "10^{20}" not in texte("x1", "x2", "x3", "x4", "x5"),
     "épreuve : 10^20 km (x6) absent de x1 à x5")
V.ok("M81" not in texte("x7") and "millions d’années" not in texte("x1", "x2", "x3", "x4", "x5", "x6", "x7"),
     "épreuve : « il y a 12 millions d'années » (x8) absent de x1 à x7")
V.ok("étoile de notre galaxie" not in texte("x1", "x2", "x3", "x4") and "autre galaxie" not in texte("x1", "x2", "x3", "x4"),
     "épreuve : la réponse de x5 n'apparaît pas avant x5")
CTX = FIG["x_contexte"]
V.ok("otGreenDark" not in CTX and all(m in CTX for m in ("Saturne", "Titan", "Arcturus", "M81", "Inès")), "contexte : sans vert, les quatre astres et Inès")
V.ok(not any(m in CTX for m in ("UA", "min", "produit", "renvoie", "lumière", "étoile", "autre galaxie")),
     "contexte : aucune réponse (ni UA, ni durée, ni « produit / renvoie », ni nature des astres)")
V.ok(CTX.count("arc[start angle=180,end angle=360") == 1 and CTX.index("ellipse") < CTX.index("ball color=yellow!45!brown!35")
     < CTX.index("arc[start angle=180,end angle=360"), "contexte : anneau de Saturne derrière (ellipse avant la planète) et devant (demi-ellipse après)")

V.titre("Largeurs (téléphone)")
from PIL import Image  # noqa: E402
IMG = Path(__file__).resolve().parent / "figures" / "images"
larg = {n: Image.open(IMG / (n + ".png")).size[0] for n in FIG}
V.ok(max(larg.values()) <= 730, f"les {len(FIG)} images font au plus 730 px de large (max {max(larg.values())} px : {max(larg, key=larg.get)})")

V.titre("Données")
for mot in ("Sirius", "Altaïr", "Arcturus", "M81", "Titan", "Cérès", "Éris", "Magellan", "pollen", "virus", "fourmi", "Everest", "Inès",
            "Triangle", "robot", "1~350", "420", "8{,}6", "16{,}7", "2{,}7", "2{,}8", "160~000", "6{,}8", "6~800~000", "37", "75",
            "10~200", "8{,}1", "8~849", "1~350~000~000"):
    V.ok(absent(mot), f"donnée « {mot} » absente du cours, des exercices et de la fiche")
V.ok(not absent("Proxima") and not absent("4{,}2") and not absent("26~000"), "contrôle du balayage : « Proxima », « 4,2 », « 26 000 » sont trouvés")

# ================================================================== quiz 1
V.titre("Quiz 1 : le système solaire et ses distances")
ORDRE = ["Mercure", "Vénus", "Terre", "Mars", "Jupiter", "Saturne", "Uranus", "Neptune"]
V.ok(dans_cours("Dans l’ordre à partir du Soleil : Mercure, Vénus, Terre, Mars, Jupiter, Saturne, Uranus, Neptune. Les quatre premières sont des **planètes rocheuses**"),
     "cours : ordre des planètes, quatre rocheuses puis quatre gazeuses")
V.cle(Q["a1"], [ORDRE.index(c.rstrip(".")) >= 4 for c in Q["a1"]["choix"]])
V.ok(dans_cours("Jupiter, la plus grosse planète"), "cours : Jupiter est la plus grosse planète")
V.vf(Q["a2"], False)
V.ok([ORDRE.index(e) for e in Q["a3"]["etapes"]] == sorted(ORDRE.index(e) for e in Q["a3"]["etapes"]), "a3 : Vénus, Mars, Saturne, Uranus dans l'ordre")
V.ok(all(f"${ORDRE.index(e) + 1}$" in FIG["a3_corrige"] for e in Q["a3"]["etapes"]), "a3 : rangs 2, 4, 6, 7 du tableau")
d = {p[0]: p[1] for p in MF._c.PLANETES}
V.ok(all(_c in FIG["a3_corrige"] for _c in ("$0{,}72$", "$1{,}52$", "$9{,}5$", "$19{,}2$")) and d["Vénus"] < d["Mars"] < d["Saturne"] < d["Uranus"],
     "a3 : distances au Soleil du cours (0,72 ; 1,52 ; 9,5 ; 19,2 UA)")
V.saisies(Q["a4"], Fr("2.8") * UA)
V.ok({"152,8", "42", "4200"} == set(Q["a4"]["refusees"]) and float(Fr("2.8") + UA) == 152.8, "a4 : refusées 152,8 (somme), 42, 4200 (virgule)")
V.ok(abs(MF.POS["a4"]["Cérès"] / MF.POS["a4"]["Terre"] - 2.8) < 1e-9, "a4 : Cérès à 2,8 fois la distance Terre-Soleil sur l'axe")
e = Fr(10200) / UA
V.ok(e == 68, "a5 : 10 200 ÷ 150 = 68 UA")
V.cle(Q["a5"], [e == 68, False, e > 30, False, True])
V.ok(abs(MF.POS["a5"]["Éris"] / MF.POS["a5"]["Neptune"] - 68 / 30) < 1e-9, "a5 : Éris et Neptune à l'échelle sur l'axe (68 et 30 UA)")

# ================================================================== quiz 2
V.titre("Quiz 2 : la lumière, les étoiles et les galaxies")
V.ok(dans_cours("L’**année-lumière** (symbole **al**) est la **distance** parcourue par la lumière dans le vide en une année"), "cours : définition de l'année-lumière")
V.cle(Q["b1"], [c.startswith("La distance parcourue") for c in Q["b1"]["choix"]])
t = Fr(90 * 10**6, C)
V.ok(t == 300 and t / 60 == 5, "b2 : 90 000 000 ÷ 300 000 = 300 s = 5 min")
V.saisies(Q["b2"], t / 60)
V.ok(set(Q["b2"]["refusees"]) == {"300", "3", "30"}, "b2 : refusées 300 (secondes), 3, 30")
V.ok(dans_cours("elle mesure environ $100~000$ al de diamètre, et le Soleil se trouve à environ $26~000$ al de son centre"),
     "cours : Voie lactée de 100 000 al, Soleil à 26 000 al du centre")
V.vf(Q["b3"], 160000 > 100000)
P3 = MF.POS["b3"]
V.ok(abs(P3["R"] / 50000 - P3["soleil"] / 26000) < 1e-12 and abs((P3["lmc"] - P3["soleil"]) / 160000 - P3["R"] / 50000) < 1e-12,
     "b3 : Voie lactée, Soleil et Grand Nuage de Magellan à la même échelle")
B4 = dict(zip(Q["b4"]["gauche"], Q["b4"]["droite"]))
V.ok(B4["Une étoile comme Sirius"].startswith("Une boule de gaz") and B4["Le système solaire"].startswith("Le Soleil, huit")
     and "$100$ milliards" in B4["La Voie lactée"] and "galaxies" in B4["L’Univers"], "b4 : chaque ensemble et sa description")
V.ok(dans_cours("L’Univers contient des centaines de milliards de galaxies", "contient plus de $100$ milliards d’étoiles"), "cours : Voie lactée et Univers")
km = 8.6 * AL
V.ok(abs(km / 1e13 - 8.1) < 0.05 and abs(8.6 / 4.2 - 2) < 0.1, f"b5 : 8,6 al ≈ {km:.3g} km ≈ 8,1 × 10^13 km ; 8,6 ÷ 4,2 ≈ {8.6 / 4.2:.2f}")
V.cle(Q["b5"], [False, abs(km / 1e13 - 8.1) < 0.05, abs(8.6 / 4.2 - 2) < 0.1, False, True])
V.ok(dans_cours("Proxima du Centaure, est à $4{,}2$ al"), "cours : Proxima du Centaure à 4,2 al")

# ================================================================== quiz 3
V.titre("Quiz 3 : puissances de dix et voir dans le passé")
V.ok(6.8 * 10**6 == 6800000, "c1 : 6 800 000 = 6,8 × 10^6")
V.cle(Q["c1"], [c.startswith("$6{,}8 \\times 10^{6}$") for c in Q["c1"]["choix"]])
V.ok(68 * 10**5 == 6800000 and Fr("0.68") * 10**7 == 6800000 and Fr("6.8") * 10**5 != 6800000, "c1 : 68 × 10^5 et 0,68 × 10^7 égaux mais pas en notation scientifique ; 6,8 × 10^5 faux")
V.ok(FIG["c1_corrige"].count("to[out=120,in=60]") == 6, "c1 : la virgule recule de 6 rangs (6 sauts dessinés)")
L = [1e-7, 3e-5, 0.005, 8849]
V.ok(L == sorted(L) and [n for n, _ in MF.C2] == ["virus", "pollen", "fourmi", "Everest"], "c2 : virus < pollen < fourmi < Everest")
V.ok([x for x in MF.POS["c2"].values()] == sorted(MF.POS["c2"].values()), "c2 : positions sur l'échelle logarithmique dans l'ordre")
V.ok(all(m in Q["c2"]["etapes"][i] for i, m in enumerate(("virus", "pollen", "fourmi", "Everest"))), "c2 : ordre attendu")
V.saisies(Q["c3"], Fr(7 - (-7)))
V.ok(abs(MF.POS["c3"]["Mars"] - MF.POS["c3"]["virus"] - 14 * 0.38) < 1e-9, "c3 : 14 graduations entre le virus et Mars")
V.ok(dans_cours("Si elle avait disparu depuis $500$ ans, on continuerait de la voir pendant encore $500$ ans"), "cours : étoile disparue encore visible")
V.vf(Q["c4"], True)
V.cle(Q["c5"], [True, False, 2.7 - 1 > 0, 2.7 > 2.5, False])
V.ok(dans_cours("la galaxie d’Andromède, est à environ $2{,}5$ millions d’années-lumière"), "cours : Andromède à 2,5 millions d'al")
P5 = MF.POS["c5"]
V.ok(abs(P5["Triangle"] / P5["Andromède"] - 2.7 / 2.5) < 1e-9 and abs(P5["front"] / P5["Triangle"] - 1.7 / 2.7) < 1e-9,
     "c5 : Andromède, Triangle et lumière émise il y a 1 million d'années (à 1,7 million d'al) à l'échelle")

# ================================================================== épreuve
V.titre("Épreuve : une soirée au club d’astronomie")
V.cle(Q["x1"], [c == "Arcturus." for c in Q["x1"]["choix"]])
V.vf(Q["x2"], False)
V.saisies(Q["x3"], Fr(1350, UA))
V.ok(1350 * UA == 202500 and 1350 + UA == 1500 and 1350 - UA == 1200, "x3 : refusées 202 500 (×), 1 500 (+), 1 200 (−)")
s4 = Fr(1350 * 10**6, C)
V.ok(s4 == 4500, "x4 : 1 350 000 000 ÷ 300 000 = 4 500 s")
V.saisies(Q["x4"], s4 / 60)
V.cle(Q["x5"], [c.startswith("Arcturus est une étoile de notre galaxie") for c in Q["x5"]["choix"]])
V.ok(37 < 100000 < 12e6, "x5 : 37 al < 100 000 al < 12 millions d'al")
km6 = 1.2e7 * AL
V.ok(abs(km6 / 1e19 - 11.4) < 0.05 and round(math.log10(km6)) == 20, f"x6 : 1,2 × 10^7 × 9,46 × 10^12 ≈ {km6:.3g} km : ordre de grandeur 10^20")
V.saisies(Q["x6"], Fr(20))
V.ok({"7", "19", "13"} == set(Q["x6"]["refusees"]), "x6 : refusées 7 (en al), 19 (11,4 × 10^19), 13")
V.cle(Q["x7"], [True, s4 / 60 == 75, False, True, False])
V.cle(Q["x8"], [c.startswith("Il y a environ $12$ millions") for c in Q["x8"]["choix"]])
V.fin()
