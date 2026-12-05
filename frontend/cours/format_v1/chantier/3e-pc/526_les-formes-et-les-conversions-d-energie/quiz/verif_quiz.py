# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Les formes et les conversions d'énergie » (physique-chimie 3e, notion 526).

Chaque clé est recalculée : forme d'énergie d'un objet, conversion kWh → J, sources renouvelables (relues dans le
cours), énergie utile d'un appareil, conservation (E reçue = E utile + E perdue), rendement, conversion pendant une
chute, Epp = m g h (rangement, calculs), centrale hydraulique (masse d'eau, Epp, énergie électrique, énergie perdue),
masse d'eau retrouvée à partir d'un rendement, chaîne énergétique. Réalisme : bouilloire, moteur de scooter à 25 %,
plongeoir de 5 m, petite centrale de 45 m, vélo à assistance électrique (batterie de 600 Wh).
Structure, parties, niveaux, vrai-faux, schémas d'énoncé sans vert et sans réponse, barres d'énergie à l'échelle,
largeurs, données absentes du cours, des exercices et de la fiche.

    python verif_quiz.py
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, MF = V.Q, V.FIGM
FIG = MF.FIGURES
EXO = V.QUIZ["quiz"][3]
DOSSIER = Path(__file__).resolve().parents[1]


def norm(t):
    return t.replace(" ", " ").replace(" ", " ")


COURS = norm((DOSSIER / "cours_528.txt").read_text(encoding="utf-8"))
SOURCES = norm("".join((DOSSIER / n).read_text(encoding="utf-8") for n in ("cours_528.txt", "exercices.txt", "fiche_466.txt")))


def absent(tok):
    """Donnée absente des sources (un nombre n'est pas confondu avec un autre : 92 ≠ 1 092, 1,3 ≠ 1,35)."""
    motif = re.escape(tok)
    if tok[0].isdigit():
        motif = r"(?<![0-9}{])(?<!\\,)(?<!\{,\})" + motif
    if tok[-1].isdigit():
        motif += r"(?![0-9]|\{,\}[0-9]|\\,[0-9])"
    return re.search(motif, SOURCES) is None


def dans_cours(*morceaux):
    return all(norm(m) in COURS for m in morceaux)


def fr(x, nd=1):
    return f"{x:.{nd}f}".replace(".", "{,}")


def pos(x):
    return f"{x:.3f}"


def mill(n):
    """Écriture d'un entier avec espace fine des milliers ($573\\,300$)."""
    s = str(int(round(n)))
    out = ""
    while len(s) > 3:
        out = "\\," + s[-3:] + out
        s = s[:-3]
    return s + out


def nb(x):
    """2 → « 2 », 0,5 → « 0{,}5 » (écriture des énoncés)."""
    return str(int(x)) if x == int(x) else fr(x)


def barres_ok(nom, valeurs, k, x_lab, h=0.32, pas=0.5):
    """Barres d'énergie à l'échelle : longueur = valeur × k, la première en haut."""
    n = len(valeurs)
    return all(f"({pos(x_lab)},{pos(pas * (n - 1 - i) - h / 2)}) rectangle ({pos(x_lab + v * k)},{pos(pas * (n - 1 - i) + h / 2)})" in FIG[nom]
               for i, v in enumerate(valeurs))


ENONCES = {"b5", "c5"}
g = MF.G

V.titre("Structure")
V.structure()
PP = V.QUIZ["parties"]
V.ok([b["parties"] for b in V.QUIZ["quiz"][:3]] == [PP[0:2], PP[2:4], PP[4:6]], "quiz 1 : I-II ; quiz 2 : III-IV ; quiz 3 : V-VI")
V.ok(all({q["partie"] for q in b["questions"]} == set(b["parties"]) for b in V.QUIZ["quiz"][:3]), "chaque quiz couvre exactement ses parties")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(EXO["parties"] == PP and [q["partie"] for q in EXO["questions"]] == [PP[0], PP[1], PP[2], PP[3], PP[4], PP[4], PP[5], PP[5]],
     "épreuve : les six parties dans l'ordre")
V.ok(EXO["duree"] <= 30 and EXO.get("contexte_figure") == "x_contexte", "épreuve : 30 minutes au plus, schéma de contexte")
ROM = ("I", "II", "III", "IV", "V", "VI")
V.ok(len(PP) == 6 and all(f"## {r}. {p}\n" in COURS for r, p in zip(ROM, PP)), "parties = titres des six sections du cours")
V.ok(all("::: attention Erreur fréquente" in q["explication"] and re.search(r"^1\. \*\*.*\n2\. \*\*.*\n3\. \*\*", q["explication"], re.M)
         for q in V.QUESTIONS), "chaque correction : 3 étapes numérotées, un résultat et une erreur fréquente")
V.ok(all("(figure)" in q["explication"].split("\n")[0] for q in V.QUESTIONS), "chaque correction renvoie à son schéma dès l'étape 1")
V.ok(all(q.get("figure_corrige") == q["id"] + "_corrige" and q["id"] + "_corrige" in FIG for q in V.QUESTIONS), "un schéma par correction")
V.ok({q["id"] for q in V.QUESTIONS if q.get("figure")} == ENONCES, f"schémas d'énoncé seulement là où il y a quelque chose à lire : {sorted(ENONCES)}")
V.ok(all(q["figure"] == q["id"] + "_enonce" and "(figure)" in q["enonce"] for q in V.QUESTIONS if q.get("figure")), "chaque énoncé à schéma y renvoie")
V.ok(not any("(figure)" in q["enonce"] for q in V.QUESTIONS if not q.get("figure")), "aucun énoncé sans schéma n'y renvoie")
V.ok(all("otGreen" not in FIG[q["figure"]] and "green" not in FIG[q["figure"]] for q in V.QUESTIONS if q.get("figure")),
     "schémas d'énoncé sans vert (aucune réponse)")
V.ok("(figure)" in EXO["contexte"] and "otGreen" not in FIG["x_contexte"] and "green" not in FIG["x_contexte"], "contexte : renvoie au schéma, sans vert")
V.ok(all("otGreen" in FIG[q["id"] + "_corrige"] for q in V.QUESTIONS), "chaque schéma de correction porte la réponse en vert")
V.ok(not any("green" in c for c in MF.COUL.values()) and len(set(MF.COUL.values())) == len(MF.COUL), "une couleur par forme d'énergie, jamais de vert")
V.ok(sum(1 for q in V.QUESTIONS if q["type"] == "vf" and q["reponse"]) == 2
     and sum(1 for q in V.QUESTIONS if q["type"] == "vf" and not q["reponse"]) == 2, "vrai-faux : 2 vrais, 2 faux")
V.ok({q["type"] for q in V.QUESTIONS} == {"qcm", "vf", "saisie", "multi", "associer", "ordre"}, "les six types de questions")
for q in V.QUESTIONS:
    if q["type"] == "multi":
        V.ok(re.search(r"::: resultat\nVraies : ", q["explication"]) is not None, f"{q['id']} : résultat « Vraies : … »")
V.ok(not any("brevet" in q["enonce"] for q in V.QUESTIONS), "aucun énoncé ne parle du brevet")
V.ok(not any(re.search(r"(premi|deuxi|troisi|derni)[eè]re? (proposition|réponse|affirmation)", q["explication"]) for q in V.QUESTIONS),
     "aucune correction ne désigne un choix par sa place")

V.titre("Largeurs (téléphone)")
from PIL import Image  # noqa: E402
IMG = Path(__file__).resolve().parent / "figures" / "images"
larg = {n: Image.open(IMG / (n + ".png")).size[0] for n in FIG}
V.ok(max(larg.values()) <= 730, f"les {len(FIG)} images font au plus 730 px de large (max {max(larg.values())} px)")

V.titre("Données")
for mot in ("skateboard", "lave-linge", "bûche", "rocher", "bouillotte", "phare", "ventilateur", "grille-pain", "perceuse", "bouilloire",
            "scooter", "pomme de pin", "livre", "pot de", "plongeoir", "plongeur", "Malik", "assistance électrique", "aliments stockent",
            "0{,}9", "3{,}24", "750", "525", "225", "160\\,000", "148\\,800", "11\\,200", "93", "2\\,400", "1\\,800", "25",
            "29{,}4", "39{,}2", "49", "58{,}8", "55", "2\\,695", "1{,}3", "1\\,300", "45", "18", "82", "573\\,300", "470\\,106", "103\\,194",
            "92", "120", "96\\,000", "72\\,000", "24\\,000", "75", "108\\,192", "11\\,040", "250", "88", "2{,}156", "2{,}45", "2\\,450"):
    V.ok(absent(mot), f"donnée « {mot} » absente du cours, des exercices et de la fiche")
V.ok(not absent("1\\,000") and not absent("3{,}92") and not absent("trottinette"), "contrôle du balayage : « 1 000 », « 3,92 », « trottinette » bien trouvés")
V.ok(dans_cours("$1$ kWh $= 3{,}6 \\times 10^{6}$ J", "$$E_{pp} = m \\times g \\times h$$") and g == 9.8, "cours : 1 kWh = 3,6 × 10⁶ J ; Epp = m g h ; g = 9,8 N/kg")

# ================================================================== quiz 1
V.titre("Quiz 1 : formes et sources d'énergie")
V.ok(dans_cours("**cinétique** : énergie d’un objet en mouvement"), "cours : cinétique = mouvement")
V.cle(Q["a1"], [c == "L’énergie cinétique." for c in Q["a1"]["choix"]])
V.ok("énergie cinétique" in FIG["a1_corrige"] and "il roule" in FIG["a1_corrige"], "a1 : schéma, le skateboard roule")
REN = re.search(r"Une source est \*\*renouvelable\*\* si[^\n]*", COURS).group(0)
NON = re.search(r"Une source est \*\*non renouvelable\*\* si[^\n]*", COURS).group(0)
V.ok("gaz naturel" in NON and "gaz naturel" not in REN, "cours : le gaz naturel est non renouvelable")
V.vf(Q["a2"], "gaz naturel" in REN)
V.ok("{gaz naturel}" in FIG["a2_corrige"] and "{non}" in FIG["a2_corrige"], "a2 : tableau du schéma")
FORMES_A3 = {"bûche": "chimique", "rocher": "de position", "bouillotte": "thermique", "phare": "lumineuse"}
V.ok(dans_cours("**chimique** : énergie stockée dans les piles, les carburants, les aliments, le bois", "**de position** (ou potentielle de pesanteur) : énergie d’un objet en hauteur",
                "**thermique** : énergie liée à la température", "**lumineuse** : énergie transportée par la lumière"), "cours : les quatre formes")
att = ["Énergie " + next(v for k, v in FORMES_A3.items() if k in gch) for gch in Q["a3"]["gauche"]]
V.ok(att == Q["a3"]["droite"] and len(set(att)) == 4, f"a3 : associations recalculées {att}")
V.ok(all(f"{{{v}}}" in FIG["a3_corrige"] for v in FORMES_A3.values()), "a3 : les quatre formes sur le schéma")
J4 = MF.A4["kwh"] * 3.6e6
V.ok(f"${fr(MF.A4['kwh'])}$ kWh" in Q["a4"]["enonce"], "a4 : 0,9 kWh dans l'énoncé")
V.saisies(Q["a4"], J4 / 1e6, tol=1e-9)
V.ok(abs(float(Q["a4"]["refusees"][0].replace(",", ".")) - MF.A4["kwh"] / 3.6) < 1e-9, "a4 : refusée, division par 3,6")
V.ok(0.5 <= MF.A4["kwh"] <= 2, "réalisme : un lavage consomme environ 1 kWh")
CHX5 = {"géothermique": "chaleur de la Terre (géothermie)", "charbon": "charbon", "bois": "bois (s’il est replanté)", "uranium": "uranium", "marées": "marées"}
ver5 = []
for c in Q["a5"]["choix"]:
    cle_ = next(k for k in CHX5 if k in c)
    ver5.append(CHX5[cle_] in REN)
V.cle(Q["a5"], ver5)
V.ok(all(m in FIG["a5_corrige"] for m in ("géothermie", "bois replanté", "marées", "charbon", "uranium")), "a5 : classement sur le schéma")

# ================================================================== quiz 2
V.titre("Quiz 2 : conversions, conservation, rendement")
V.ok(dans_cours("Identifier l’énergie **utile** (ce pour quoi on utilise l’appareil"), "cours : énergie utile = ce pour quoi on utilise l'appareil")
UT = "{\\color{otGreenDark}(utile)}"
V.cle(Q["b1"], [c == "L’énergie cinétique." for c in Q["b1"]["choix"]])
V.ok(f"cinétique\\\\{UT}" in FIG["b1_corrige"] and "thermique\\\\(perdue)" in FIG["b1_corrige"], "b1 : électrique → cinétique (utile) + thermique (perdue)")
V.vf(Q["b2"], f"thermique\\\\{UT}" in FIG["b2_corrige"])
V.ok("lumineuse\\\\(perdue)" in FIG["b2_corrige"], "b2 : la lumière des résistances est perdue")
V.ok(dans_cours("$$E_{\\text{reçue}} = E_{\\text{utile}} + E_{\\text{perdue}}$$", "$$\\eta = \\dfrac{E_{\\text{utile}}}{E_{\\text{reçue}}}$$"), "cours : conservation et rendement")
r3, u3 = MF.B3["recu"], MF.B3["utile"]
V.ok(f"${r3}$ J" in Q["b3"]["enonce"] and f"${u3}$ J" in Q["b3"]["enonce"], "b3 : 750 J et 525 J dans l'énoncé")
V.saisies(Q["b3"], r3 - u3)
V.ok(str(r3 + u3) in Q["b3"]["refusees"] and str(round(100 * u3 / r3)) in Q["b3"]["refusees"], "b3 : refusées, somme et rendement")
V.ok(f"${r3 - u3}$ J" in FIG["b3_corrige"] and f"= {r3 - u3}$ J" in FIG["b3_corrige"], "b3 : 225 J sur le schéma")
r4, u4 = MF.B4["recu"], MF.B4["utile"]
e4 = u4 / r4
V.ok(f"${mill(r4)}$ J" in Q["b4"]["enonce"] and f"${mill(u4)}$ J" in Q["b4"]["enonce"], "b4 : données dans l'énoncé")
V.cle(Q["b4"], [c == f"${round(100 * e4)}\\ \\%$" for c in Q["b4"]["choix"]])
V.ok({f"${round(100 - 100 * e4)}\\ \\%$", f"${round(100 * r4 / u4)}\\ \\%$", f"${fr(e4, 2)}\\ \\%$"} == set(Q["b4"]["choix"][1:]),
     "b4 : distracteurs (part perdue, quotient inversé, oubli du ×100)")
V.ok(barres_ok("b4_corrige", [r4, u4, r4 - u4], 4.0 / r4, 1.1), "b4 : barres à l'échelle (reçue = utile + perdue)")
V.ok(mill(r4 - u4) in Q["b4"]["explication"] and 140000 <= u4 <= 170000, "b4 : 11 200 J perdus ; réalisme, environ 0,5 L d'eau chauffée de 70 °C")
r5, u5 = MF.B5["recu"], MF.B5["utile"]
V.ok(dans_cours("ne se crée jamais") and dans_cours("Le moteur thermique reçoit l’énergie chimique du carburant"), "cours : l'énergie ne se crée pas ; carburant = chimique")
c5b = Q["b5"]["choix"]
V.cle(Q["b5"], ["chimique" in c5b[0], f"${round(100 * u5 / r5)}\\ \\%$" in c5b[1], r5 - u5 == r5, False,
                f"${mill(r5)}$ J $= {u5}$ J $+ {mill(r5 - u5)}$ J" in c5b[4] and r5 == u5 + (r5 - u5)])
V.ok(f"${mill(r5)}$ J" in c5b[2] and r5 - u5 != r5 and "crée" in c5b[3], "b5 : distracteurs (perdue = reçue ; « crée »)")
V.ok(not any(f in FIG["b5_enonce"] for f in ("chimique", "cinétique", "thermique")) and "essence" in FIG["b5_enonce"]
     and f"${mill(u5)}$ J" in FIG["b5_enonce"] and f"${mill(r5 - u5)}$ J" in FIG["b5_enonce"], "b5 : l'énoncé donne les valeurs, aucune forme d'énergie")
V.ok(f"{mill(r5)} = {mill(u5)} + {mill(r5 - u5)}" in FIG["b5_corrige"] and "= 25\\ \\%" in FIG["b5_corrige"], "b5 : conservation et rendement sur le schéma")
V.ok(0.2 <= u5 / r5 <= 0.35, "réalisme : rendement d'un petit moteur à essence")

# ================================================================== quiz 3
V.titre("Quiz 3 : énergie de position, centrale hydraulique")
V.ok(dans_cours("l’énergie de position est **convertie** en énergie cinétique"), "cours : chute = position → cinétique")
V.cle(Q["c1"], [c == "De l’énergie de position en énergie cinétique." for c in Q["c1"]["choix"]])
V.ok(all(s_ in FIG["c1_corrige"] for s_ in ("(3.900,2.960) rectangle (5.500,3.180)", "(3.900,0.510) rectangle (4.060,0.730)", "(3.900,0.170) rectangle (5.340,0.390)")),
     "c1 : barres, position en A = position + cinétique en B (1,6 = 0,16 + 1,44)")
E2 = {n: m * g * h for n, m, h, _ in MF.C2}
rang = sorted(E2, key=E2.get)
V.ok(rang == Q["c2"]["etapes"], f"c2 : ordre recalculé {[round(E2[n], 1) for n in rang]} J")
V.ok([n for n, *_ in sorted(MF.C2, key=lambda t: t[1])] != rang and [n for n, *_ in sorted(MF.C2, key=lambda t: t[2])] != rang,
     "c2 : piège, ni l'ordre des masses ni celui des hauteurs")
for n, m, h, _ in MF.C2:
    V.ok(f"${nb(m)}$ kg à ${nb(h)}$ m" in Q["c2"]["enonce"] and fr(m * g * h) .replace("{,}0", "") in Q["c2"]["explication"], f"c2 : {n.lower()} ({round(m * g * h, 1)} J)")
ordre_en = [t[0] for t in sorted(MF.C2, key=lambda t: Q["c2"]["enonce"].index(f"${nb(t[1])}$ kg à ${nb(t[2])}$ m"))]
V.ok(ordre_en not in (rang, rang[::-1]), "c2 : l'énoncé ne cite les objets ni dans l'ordre ni dans l'ordre inverse")
V.ok(barres_ok("c2_corrige", [E2[n] for n in rang], 0.055, 2.6), "c2 : barres à l'échelle")
m3, h3 = MF.C3["m"], MF.C3["h"]
V.ok(f"${m3}$ kg" in Q["c3"]["enonce"] and f"${fr(h3)}$ m" in Q["c3"]["enonce"], "c3 : 55 kg, 5,0 m dans l'énoncé")
V.saisies(Q["c3"], round(m3 * g * h3))
V.ok(str(round(m3 * h3)) in Q["c3"]["refusees"] and str(round(m3 * g)) in Q["c3"]["refusees"], "c3 : refusées, oubli de g, oubli de h")
V.ok(mill(m3 * g * h3) in FIG["c3_corrige"] and h3 in (3.0, 5.0, 7.5, 10.0), "c3 : 2 695 J sur le schéma ; réalisme, plongeoir de 5 m")
V.ok(dans_cours("La turbine entraîne un alternateur, qui produit de l’énergie électrique"), "cours : l'alternateur produit l'énergie électrique")
V.vf(Q["c4"], True)
V.ok("{alternateur}" in FIG["c4_corrige"] and "énergie électrique" in FIG["c4_corrige"], "c4 : chaîne lac → conduite → turbine → alternateur")
V.ok(dans_cours("$h$ est la hauteur de chute de l’eau (du lac jusqu’à la turbine)"), "cours : h = hauteur de chute")
C5 = MF.C5
m5 = C5["V"] * 1000
E5 = m5 * g * C5["h"]
El5 = C5["eta"] * E5
c5c = Q["c5"]["choix"]
V.ok(round(m5) == 1300 and round(E5) == 573300 and round(El5) == 470106 and round(E5 - El5) == 103194, "c5 : 1 300 kg ; 573 300 J ; 470 106 J ; 103 194 J perdus")
V.cle(Q["c5"], [f"${mill(E5)}$ J" in c5c[0] and abs(El5 - E5) < 1, f"${mill(m5)}$ kg" in c5c[1], f"${mill(E5)}$ J" in c5c[2],
                f"$h = {C5['prof']}$ m" in c5c[3] and C5["prof"] == C5["h"], abs((E5 - El5) - 103000) < 1000 and "$103\\,000$ J" in c5c[4]])
V.ok(f"${fr(C5['V'])}$ m$^3$" in Q["c5"]["enonce"] and f"${round(100 * C5['eta'])}\\ \\%$" in Q["c5"]["enonce"], "c5 : 1,3 m³ et 82 % dans l'énoncé")
V.ok(f"${C5['h']}$ m" in FIG["c5_enonce"] and f"${C5['prof']}$ m" in FIG["c5_enonce"] and "573" not in FIG["c5_enonce"], "c5 : l'énoncé donne la chute et la profondeur, aucun résultat")
V.ok(f"= {mill(El5)}$ J" in FIG["c5_corrige"] and f"= {mill(E5 - El5)}$ J" in FIG["c5_corrige"], "c5 : calculs du schéma")
V.ok(0.7 <= C5["eta"] <= 0.95, "réalisme : rendement d'une centrale hydraulique")

# ================================================================== épreuve
V.titre("Épreuve : le vélo à assistance électrique")
X = MF.X
V.ok(f"${X['h']}$ m" in EXO["contexte"] and f"${X['m']}$ kg" in EXO["contexte"] and f"${X['h']}$ m" in FIG["x_contexte"], "contexte : 120 m et 92 kg")
V.ok(dans_cours("Nos muscles convertissent l’énergie chimique des aliments"), "cours : les aliments stockent de l'énergie chimique")
V.cle(Q["x1"], [c == "Sous forme d’énergie chimique." for c in Q["x1"]["choix"]])
V.ok("de l’énergie chimique" in FIG["x1_corrige"], "x1 : schéma aliments → muscles")
V.ok("eau des rivières et des barrages" in REN, "cours : l'eau des barrages est renouvelable")
V.vf(Q["x2"], "barrages" in NON)
CONV = {"moteur": "Moteur électrique : électrique → cinétique (utile) + thermique (perdue).",
        "pile": "Pile : chimique → électrique (utile) + thermique (perdue).",
        "alternateur": "Alternateur (dynamo) : cinétique → électrique (utile) + thermique (perdue)."}
V.ok(dans_cours(*CONV.values()), "cours : diagrammes du moteur, de la pile, de l'alternateur")
V.cle(Q["x3"], [c[0].lower() + c[1:] == CONV["moteur"].split(" : ")[1] for c in Q["x3"]["choix"]])
V.ok({c[0].lower() + c[1:] for c in Q["x3"]["choix"][1:3]} == {CONV["pile"].split(" : ")[1], CONV["alternateur"].split(" : ")[1]}, "x3 : distracteurs, la pile et l'alternateur")
V.ok(f"cinétique\\\\{UT}" in FIG["x3_corrige"], "x3 : schéma du moteur")
e4x = X["utile"] / X["recu"]
V.ok(f"${mill(X['recu'])}$ J" in Q["x4"]["enonce"] and f"${mill(X['utile'])}$ J" in Q["x4"]["enonce"], "x4 : données dans l'énoncé")
V.saisies(Q["x4"], 100 * e4x, tol=1e-9)
V.ok(str(round(100 / e4x)) in Q["x4"]["refusees"] and str(X["recu"] - X["utile"]) in Q["x4"]["refusees"], "x4 : refusées, quotient inversé, énergie perdue")
V.ok(barres_ok("x4_corrige", [X["recu"], X["utile"], X["recu"] - X["utile"]], 4.0 / X["recu"], 1.1), "x4 : barres à l'échelle")
E5x = X["m"] * g * X["h"]
V.saisies(Q["x5"], round(E5x))
V.ok(str(X["m"] * X["h"]) in Q["x5"]["refusees"] and fr(X["m"] * g).replace("{,}", ",") in Q["x5"]["refusees"], "x5 : refusées, oubli de g, oubli de h")
V.ok(mill(E5x) in FIG["x5_corrige"] and X["utile"] < E5x, "x5 : 108 192 J sur le schéma ; le moteur fournit moins, Malik pédale aussi")
V.ok(60 <= X["m"] <= 120 and 50 <= X["h"] <= 300, "réalisme : cycliste et vélo de 92 kg, côte de 120 m")
c6 = Q["x6"]["choix"]
V.cle(Q["x6"], [False, True, f"${mill(E5x)}$ J" in c6[2] and E5x > E5x, True, True])
V.ok("disparaît" in c6[0] and "plus de" in c6[2] and "plus petite" in c6[3], "x6 : les deux pièges (énergie qui disparaît ; plus que l'énergie de position perdue)")
hc, ec, me = X["h_c"], X["eta_c"], X["m_eau"]
Eel = ec * me * g * hc
V.ok(f"${fr(Eel / 1e6, 3)} \\times 10^{{6}}$ J" in Q["x7"]["enonce"] and f"${hc}$ m" in Q["x7"]["enonce"] and f"${round(100 * ec)}\\ \\%$" in Q["x7"]["enonce"],
     "x7 : données de l'énoncé")
m7 = Eel / ec / (g * hc)
V.saisies(Q["x7"], round(m7))
V.ok(abs(m7 - me) < 1e-6 and str(round(Eel / (g * hc))) in Q["x7"]["refusees"] and fr(Eel / (g * hc) * ec).replace("{,}", ",") in Q["x7"]["refusees"],
     "x7 : 1 000 kg ; refusées, oubli du rendement (880 kg), rendement multiplié (774,4 kg)")
V.ok(400 <= Eel / 3600 <= 800, f"réalisme : batterie de {Eel / 3600:.0f} Wh")
V.ok(f"{fr(Eel / 1e6, 3)} \\times 10^{{6}}" in FIG["x7_corrige"] and f"$m = {mill(me)}$ kg" in FIG["x7_corrige"], "x7 : calculs du schéma")
CHAINE = ["de position", "cinétique", "électrique", "chimique", "électrique", "cinétique"]
bonne8 = " → ".join(CHAINE)
V.cle(Q["x8"], [c[0].lower() + c[1:-1] == bonne8 for c in Q["x8"]["choix"]])
V.ok("de position → cinétique → électrique →" in FIG["x8_corrige"] and "chimique → électrique → cinétique" in FIG["x8_corrige"], "x8 : chaîne du schéma")
V.ok(all(f"{{{f_}}}" in FIG["x8_corrige"] for f_ in set(CHAINE)), "x8 : les six étapes en boîtes")

V.fin()
