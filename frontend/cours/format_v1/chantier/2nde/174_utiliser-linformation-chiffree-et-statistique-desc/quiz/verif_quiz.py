# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Utiliser l'information chiffrée et statistique descriptive » (mathématiques Seconde, notion 174).

Tout est recalculé en valeurs exactes (fractions) : proportions et proportions de proportions, taux d'évolution,
coefficients multiplicateurs, évolutions successives et réciproques, moyenne pondérée et linéarité, médiane et
quartiles par la méthode du cours (rangs, effectifs cumulés), écart type, séries en classes (centres, fréquences
cumulées, médiane par proportionnalité), tableaux croisés (marges, fréquences marginales et conditionnelles),
intervalle [x̄ − 2σ ; x̄ + 2σ] ; valeurs des figures relues dans POINTS ; graduations du repère ; énoncés sans vert
ni réponse ; données absentes du cours, des exercices et de la fiche.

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
Q, FIG, POINTS = V.Q, V.FIG, V.FIGM.POINTS
EXO = V.QUIZ["quiz"][3]
FM = V.FIGM


def proche(a, b, e=1e-9):
    return abs(float(a) - float(b)) < e


def pct(t):
    """Texte « 12{,}5\\,\\% » → Fraction 0,125."""
    return Fr(t.replace("{,}", ".")) / 100


def serie(valeurs_effectifs):
    vals = []
    for v, n in valeurs_effectifs:
        vals += [Fr(v)] * n
    return sorted(vals)


def moyenne(vals):
    return sum(vals) / len(vals)


def mediane(vals):
    n = len(vals)
    return vals[n // 2] if n % 2 else (vals[n // 2 - 1] + vals[n // 2]) / 2


def quartiles(vals):
    n = len(vals)
    return vals[math.ceil(Fr(n, 4)) - 1], vals[math.ceil(Fr(3 * n, 4)) - 1]


def variance(vals):
    m = moyenne(vals)
    return sum((v - m) ** 2 for v in vals) / len(vals)


# ================================================================ structure
V.titre("Structure")
V.structure()
V.ok(all("::: attention Erreur fréquente" in q["explication"] for q in V.QUESTIONS), "chaque question signale une erreur fréquente")
V.ok(all("::: resultat" in q["explication"] for q in V.QUESTIONS), "chaque corrigé se termine par un résultat encadré")
V.ok(all(re.search(r"^1\. \*\*", q["explication"]) and "\n2. **" in q["explication"] and "\n3. **" in q["explication"]
         for q in V.QUESTIONS), "chaque corrigé est rédigé en étapes numérotées (au moins trois)")
V.ok(all("(figure" in q["explication"] for q in V.QUESTIONS), "chaque corrigé renvoie à son schéma")
V.ok(all(q.get("figure_corrige") in FIG for q in V.QUESTIONS), f"un schéma compilé dans chacun des {len(V.QUESTIONS)} corrigés")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_219.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_144.txt").read_text(encoding="utf-8")
tout = cours + exos + fiche
romains = ("I", "II", "III", "IV", "V", "VI", "VII")
P7 = V.QUIZ["parties"]
V.ok(len(P7) == 7 and all(f"## {r}. {p}" in cours for r, p in zip(romains, P7)) and "## VIII." not in cours,
     "parties = titres du cours (I à VII)")
QZ = V.QUIZ["quiz"][:3]
V.ok([b["parties"] for b in QZ] == [P7[0:2], P7[2:4], P7[4:7]], "les trois quiz se partagent les sept parties (2 + 2 + 3)")
V.ok(all({q["partie"] for q in b["questions"]} == set(b["parties"]) for b in QZ), "chaque partie d'un quiz a au moins une question")
for b in QZ:
    types = [q["type"] for q in b["questions"]]
    V.ok(len(types) == 5 and {"qcm", "vf", "saisie", "multi"} <= set(types) and ({"associer", "ordre"} & set(types)),
         f"« {b['titre']} » : 5 questions, qcm, vf, saisie, multi et associer ou ordre")
    niv = [q["niveau"][0] for q in b["questions"]]
    V.ok(niv == sorted(niv, key="DEA".index) and set(niv) == set("DEA"), f"« {b['titre']} » : Découverte → Entraînement → Approfondissement")
V.ok({q["type"] for q in V.QUESTIONS} == {"qcm", "vf", "saisie", "associer", "multi", "ordre"}, "les six types de question sont présents")
V.ok(set(EXO["parties"]) <= set(P7) and len(EXO["parties"]) == 6, "l'épreuve porte sur six parties du cours")
V.ok({q["partie"] for q in EXO["questions"]} == set(EXO["parties"]) and len(EXO["questions"]) == 8,
     "l'épreuve a au moins une question dans chacune de ses parties (8 questions)")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(EXO["duree"] <= 30, "épreuve : 30 min au plus")
V.ok(not any("```" in q["enonce"] for q in V.QUESTIONS), "aucun programme dans les énoncés (rien à couper sur téléphone)")

# --- données absentes des sources
BS = chr(92)


def norm(t):
    t = t.replace("−", "-").replace(BS + "dfrac", BS + "frac").replace("$", "")
    t = re.sub(re.escape(BS) + r"lt(?![a-z])", "<", t)
    t = re.sub(re.escape(BS) + r"gt(?![a-z])", ">", t)
    return re.sub(r"\s+", "", t)


enonces = " ".join(q["enonce"] + " " + " ".join(q.get("choix", []) + q.get("gauche", []) + q.get("droite", []) + q.get("etapes", []))
                   for q in V.QUESTIONS) + " " + EXO["contexte"]
DONNEES = ["$350$ adhérents", "$60$ € à $75$ €", "$60\\,\\%$ des salariés", "$35\\,\\%$ travaillent de nuit", "$0{,}92$",
           "$4\\,\\%$, puis de $6\\,\\%$", "$1{,}1024$", "$7{,}5$ km", "$4$ € de prise en charge", "$6$ ; $9$ ; $10$ ; $13$ ; $17$",
           "moyenne $52$ m", "écart type $1{,}5$ m", "$50$ colis", "$200$ parties", "$150$ filles", "$90$ danseurs",
           "$400$ participants", "$1\\,600$ inscrits", "$1\\,840$", "$43{,}75\\,\\%$"]
absentes = [d for d in DONNEES if norm(d) not in norm(enonces)]
V.ok(not absentes, f"les {len(DONNEES)} données contrôlées figurent bien dans les énoncés {absentes}")
reprises = [d for d in DONNEES if norm(d) in norm(tout)]
V.ok(not reprises, f"aucune des {len(DONNEES)} données des énoncés n'est reprise des sources {reprises}")
for mot in ("médiathèque", "javelot", "taxi", "colis", "loyer", "danse"):
    V.ok(mot not in tout.lower(), f"« {mot} » absent du cours, des exercices et de la fiche")

# --- figures d'énoncé : ni vert, ni orange, ni réponse
ENONCES = ("a3_enonce", "b3_enonce", "c1_enonce", "c3_enonce", "c4_enonce", "ex_enonce")
for nom in ENONCES:
    V.ok("otGreen" not in FIG[nom] and "otOrange" not in FIG[nom], f"{nom} : énoncé sans vert ni orange")


def textes(code):
    return [t.replace("\\strut ", "") for t in re.findall(r"\] at \([-0-9.,]+\) \{(.*)\};", code)]


ta3 = " ".join(textes(FIG["a3_enonce"]))
V.ok("21" not in ta3 and "60\\,\\%" in ta3 and "35\\,\\%" in ta3, "a3_enonce : 60 % et 35 % de l'usine, sans le résultat 21 %")
tb3 = textes(FIG["b3_enonce"])
V.ok(not any("Q" in t or "cumul" in t or "23" in t for t in tb3) and sorted(t for t in tb3 if t in ("$6$", "$11$", "$7$", "$4$", "$2$")) ==
     sorted(["$6$", "$11$", "$7$", "$4$", "$2$", "$4$", "$2$"]), f"b3_enonce : bâtons et effectifs, ni rangs ni quartile {tb3}")
tc1 = " ".join(textes(FIG["c1_enonce"]))
V.ok("times" not in tc1 and "3{,}2" not in tc1 and "160" not in tc1, "c1_enonce : histogramme sans centres ni calcul")
for nom in ("c3_enonce", "c4_enonce", "ex_enonce"):
    t = " ".join(textes(FIG[nom]))
    V.ok("0{,}" not in t and "35" not in t.replace("$35$", "") and "%" not in t, f"{nom} : effectifs seulement (aucune fréquence)")

# --- graduations du repère (polygone des fréquences cumulées)
graduees = [n for n, c in FIG.items() if "-{Stealth[length=1.6mm]}] (" in c and "otRule" in c]


def etiquettes_axes(code):
    return re.findall(r"legG,fill=white,anchor=([a-z ]+)\] at \(([-0-9.]+),([-0-9.]+)\) \{(\$[^$]*\$)\}", code)


def segments(code):
    segs = []
    for st, chemin in re.findall(r"\\draw\[([^\]]*)\] ((?:\([-0-9.]+,[-0-9.]+\)(?: -- )?)+);", code):
        if not re.match(r"(otNavy|otGreenDark|otOrange|otRed|otMuted|otInk!80)", st):
            continue
        pts = [(float(a), float(b)) for a, b in re.findall(r"\(([-0-9.]+),([-0-9.]+)\)", chemin)]
        segs += list(zip(pts, pts[1:]))
    return segs


probleme = []
for nom in graduees:
    sg = segments(FIG[nom])
    for anc, sx, sy, t in etiquettes_axes(FIG[nom]):
        w = 0.38 if t == "$O$" else FM._largeur(t)[0]
        b = FM._boite(float(sx), float(sy), w, 0.36, anc)
        if t != "$(40\\,;0{,}6)$" and any(FM._coupe(p, q, b, 0.03) for p, q in sg):
            probleme.append((nom, t))
V.ok(graduees == ["c3_corrige"] and not probleme, f"repère de c3 : les graduations ne touchent aucun trait {graduees} {probleme}")
gc3 = [t for *_, t in etiquettes_axes(FIG["c3_corrige"])]
V.ok({"$20$", "$1$", "$80$", "$0{,}2$"} <= set(gc3) and not any(t.startswith("$-") for t in gc3), f"c3 : graduations 20, 80, 1 et 0,2 {gc3}")

# ================================================================ quiz 1
V.titre("Quiz 1 : proportions et évolutions")
n_tennis = Fr(18, 100) * 350
V.cle(Q["a1"], [n_tennis == 63, n_tennis == 287, n_tennis == Fr(350, 18), n_tennis == 18])
V.ok(n_tennis == 63 and Fr(350, 18) > 19 and round(float(Fr(350, 18)), 1) == 19.4 and Fr(63, 350) == Fr(18, 100),
     "a1 : 0,18 × 350 = 63 ; 350 ÷ 18 ≈ 19,4 (distracteur) ; contrôle 63/350 = 0,18")
V.ok(proche(POINTS["a1"]["n"], 63) and proche(POINTS["a1"]["reste"], 287), "a1_corrige : 63 et 287 adhérents")

t2 = Fr(75 - 60, 60)
V.vf(Q["a2"], t2 == Fr(20, 100))
V.ok(t2 == Fr(1, 4) and Fr(15, 75) == Fr(1, 5) and proche(POINTS["a2"]["t"], 0.25), "a2 : t = 15/60 = 0,25 ; 15/75 = 0,2 est le piège")

p3 = Fr(35, 100) * Fr(60, 100)
V.ok(p3 == Fr(21, 100) and proche(POINTS["a3"]["p"], 0.21), "a3 : 0,35 × 0,6 = 0,21")
V.saisies(Q["a3"], 21, 0)

CM4 = {"Hausse de $8\\,\\%$": Fr(108, 100), "Baisse de $8\\,\\%$": Fr(92, 100), "Hausse de $80\\,\\%$": Fr(180, 100),
       "Baisse de $80\\,\\%$": Fr(20, 100)}
V.ok([CM4[g] for g in Q["a4"]["gauche"]] == [Fr(d.strip("$").replace("{,}", ".")) for d in Q["a4"]["droite"]],
     "a4 : chaque évolution est associée à CM = 1 + t")
V.ok(len(set(CM4.values())) == 4 and sorted(POINTS["a4"].values()) == [0.2, 0.92, 1.08, 1.8], "a4_corrige : les quatre coefficients placés")

cm5 = Fr(104, 100) * Fr(106, 100)
ret5 = 1 / cm5
V.cle(Q["a5"], [cm5 == Fr(11024, 10000), cm5 - 1 == Fr(10, 100), cm5 - 1 == Fr(1024, 10000), ret5 == 1 - Fr(1024, 10000),
                round(float(1 - ret5) * 100, 1) == 9.3])
V.ok(round(float(cm5 * (1 - Fr(1024, 10000))), 2) == 0.99 and proche(POINTS["a5"]["cm"], 1.1024) and round(POINTS["a5"]["retour"], 3) == 0.907,
     "a5 : 1,1024 × 0,8976 ≈ 0,99 ; coefficient réciproque ≈ 0,907")

# ================================================================ quiz 2
V.titre("Quiz 2 : moyenne, médiane, quartiles et écart type")
d1 = [Fr(3), Fr(6), Fr(15, 2), Fr(9), Fr(12)]
d1 = [v + (Fr(15, 2) - moyenne(d1)) for v in d1]
prix1 = [2 * v + 4 for v in d1]
V.ok(moyenne(d1) == Fr(15, 2) and moyenne(prix1) == 19, "b1 : sur une série de distances de moyenne 7,5, le prix moyen vaut 19 (linéarité)")
V.cle(Q["b1"], [moyenne(prix1) == Fr(c.strip("$").split("$")[0].replace("{,}", ".")) for c in Q["b1"]["choix"]])
V.ok(2 * Fr(15, 2) == 15 and Fr(15, 2) + 4 == Fr(23, 2) and 2 * (Fr(15, 2) + 4) == 23 and POINTS["b1"]["moy"] == 19,
     "b1 : distracteurs 15, 11,5 et 23")

loy = [Fr(v) for v in (480, 520, 550, 600, 1850)]
V.vf(Q["b2"], sum(v <= moyenne(loy) for v in loy) == len(loy) / 2)
V.ok(moyenne(loy) == 800 and mediane(sorted(loy)) == 550 and sum(v < 800 for v in loy) == 4 and POINTS["b2"]["dessous"] == 4,
     "b2 : moyenne 800, médiane 550, 4 loyers sur 5 sous la moyenne")

s3 = serie([(0, 6), (1, 11), (2, 7), (3, 4), (4, 2)])
q1_3, q3_3 = quartiles(s3)
V.ok(len(s3) == 30 and q3_3 == 2 and math.ceil(Fr(90, 4)) == 23 and POINTS["b3"]["cum"] == [6, 17, 24, 28, 30],
     "b3 : N = 30, rang 23, effectifs cumulés 6, 17, 24, 28, 30 : Q3 = 2")
V.saisies(Q["b3"], q3_3, 0)

s4 = [Fr(v) for v in (6, 9, 10, 13, 17)]
et4 = Q["b4"]["etapes"]
V.ok(moyenne(s4) == 11 and [v - 11 for v in s4] == [-5, -2, -1, 2, 6] and sum((v - 11) ** 2 for v in s4) == 70 and variance(s4) == 14,
     "b4 : moyenne 11, écarts −5 ; −2 ; −1 ; 2 ; 6, somme des carrés 70, variance 14")
V.ok(round(math.sqrt(14), 2) == 3.74 and "11" in et4[0] and "-5" in et4[1] and "70" in et4[2] and "14" in et4[3] and "3{,}74" in et4[4],
     "b4 : σ = √14 ≈ 3,74 ; étapes dans l'ordre")
V.ok(POINTS["b4"]["var"] == 14 and sum(POINTS["b4"]["ecarts"]) == 0, "b4_corrige : écarts de somme nulle, variance 14")

mA, sA, mB, sB = 52, Fr(3, 2), 54, 6
V.cle(Q["b5"], [mB > mA, sA < sB, False, sA == sB, True])
V.ok(POINTS["b5"] == {"A": (50.5, 53.5), "B": (48, 60)}, "b5_corrige : barres [x̄ − σ ; x̄ + σ] de A et de B")

# ================================================================ quiz 3
V.titre("Quiz 3 : classes, tableaux croisés et réflexes")
C1 = [(0, 2, 10), (2, 4, 25), (4, 6, 15)]
m1 = sum(Fr(a + b, 2) * n for a, b, n in C1) / 50
V.cle(Q["c1"], [m1 == Fr(32, 10), m1 == 3, m1 == Fr(22, 10), m1 == Fr(42, 10)])
V.ok(sum(n for *_, n in C1) == 50 and m1 == Fr(16, 5) and sum(Fr(a + b, 2) for a, b, _ in C1) / 3 == 3
     and sum(a * n for a, b, n in C1) / Fr(50) == Fr(22, 10) and sum(b * n for a, b, n in C1) / Fr(50) == Fr(42, 10)
     and proche(POINTS["c1"]["moy"], 3.2), "c1 : 160/50 = 3,2 ; distracteurs 3 (centres sans effectifs), 2,2 et 4,2 (bornes)")

fd = Fr(40, 100) * 150
V.vf(Q["c2"], fd / 90 == Fr(40, 100))
V.ok(fd == 60 and round(float(fd / 90) * 100, 1) == 66.7 and fd <= 90 and proche(POINTS["c2"]["freq"], 2 / 3), "c2 : 60 filles danseuses, 60/90 ≈ 66,7 %")

C3 = [(0, 20, 40), (20, 40, 80), (40, 60, 60), (60, 80, 20)]
F, c = [], 0
for a, b, n in C3:
    c += n
    F.append((b, Fr(c, 200)))
cl = next(i for i, (b, fb) in enumerate(F) if fb >= Fr(1, 2))
a_, b_, _ = C3[cl]
Fa = F[cl - 1][1] if cl else Fr(0)
me3 = a_ + (b_ - a_) * (Fr(1, 2) - Fa) / (F[cl][1] - Fa)
V.ok(F == [(20, Fr(1, 5)), (40, Fr(3, 5)), (60, Fr(9, 10)), (80, 1)] and (a_, b_) == (20, 40) and me3 == 35,
     "c3 : fréquences cumulées 0,2 ; 0,6 ; 0,9 ; 1 ; classe médiane [20 ; 40[ ; Me ≈ 35")
V.saisies(Q["c3"], me3, 0.5)
V.ok(POINTS["c3"]["me"] == 35 and [tuple(p) for p in POINTS["c3"]["F"]][1:] == [(b, float(f)) for b, f in F], "c3_corrige : polygone et médiane 35")

T4 = {("m", "c"): 90, ("m", "w"): 30, ("p", "c"): 110, ("p", "w"): 170}
V.ok(sum(T4.values()) == 400 and T4["m", "c"] + T4["m", "w"] == 120 and T4["p", "c"] + T4["p", "w"] == 280
     and T4["m", "c"] + T4["p", "c"] == 200 and T4["m", "w"] + T4["p", "w"] == 200, "c4 : marges du tableau cohérentes (120, 280, 200, 200, 400)")
vals4 = [Fr(200, 400), Fr(90, 120), Fr(90, 200), Fr(120, 400)]
V.ok(vals4 == [Fr(d.strip("$").replace("{,}", ".")) for d in Q["c4"]["droite"]] and len(set(vals4)) == 4,
     "c4 : 0,5 ; 0,75 ; 0,45 ; 0,3 associés dans l'ordre, tous différents")
V.ok(" ".join(FM.C4[1] + FM.C4[2] + FM.C4[3]).count("$") > 0 and FM.C4[1][1:] == ["$90$", "$30$", "$120$"]
     and FM.C4[2][1:] == ["$110$", "$170$", "$280$"] and FM.C4[3][1:] == ["$200$", "$200$", "$400$"], "c4_enonce : tableau recopié des données")

v0 = Fr(100)
ajout = [Fr(v) for v in (8, 11, 15)]
V.cle(Q["c5"], [Fr(8, 10) * Fr(12, 10) == 1,
                variance([v + 3 for v in ajout]) == variance(ajout),
                False,
                True,
                moyenne(ajout + [Fr(20)]) > moyenne(ajout)])
V.ok(Fr(8, 10) * Fr(12, 10) == Fr(96, 100) and Fr(30 - 10, 10) == 2 and proche(POINTS["c5"]["cm"], 0.96),
     "c5 : 0,8 × 1,2 = 0,96 ; de 10 à 30, t = 2 = 200 % (un taux peut dépasser 100 %)")

# ================================================================ épreuve
V.titre("Épreuve : la médiathèque")
M = POINTS["ex"]["tab"]
V.ok(M[0][0] + M[0][1] == M[0][2] and M[1][0] + M[1][1] == M[1][2] and M[0][0] + M[1][0] == M[2][0]
     and M[0][1] + M[1][1] == M[2][1] and M[2][0] + M[2][1] == M[2][2] == 1840, "tableau croisé : lignes et colonnes donnent les totaux, 1 840 inscrits")
V.ok(Fr(M[0][0], M[2][0]) == Fr(1, 2) and Fr(M[0][1], M[2][1]) == Fr(1, 4), "tableau : 50 % des moins de 18 ans et 25 % des 18 ans ou plus empruntent des films")
p1 = Fr(M[2][0], M[2][2])
V.cle(Q["x1"], [p1 == Fr(40, 100), p1 == Fr(50, 100), p1 == Fr(20, 100), round(float(p1) * 100, 1) == 66.7])
V.ok(p1 == Fr(2, 5) and round(float(Fr(M[2][0], M[2][1])) * 100, 1) == 66.7, "x1 : 736/1 840 = 0,4 ; 736/1 104 ≈ 66,7 % (distracteur)")

t2x = Fr(1840 - 1600, 1600)
V.vf(Q["x2"], t2x == Fr(15, 100))
V.ok(round(float(Fr(240, 1840)), 2) == 0.13 and proche(POINTS["x2"]["t"], 0.15), "x2 : 240/1 600 = 0,15 ; 240/1 840 ≈ 0,13 (piège)")

f3 = Fr(M[0][0], M[0][2])
V.ok(round(float(f3) * 100) == 57 and abs(float(f3) * 100 - 57) <= 0.15 and Fr(M[0][1], M[0][2]) * 100 > 42,
     "x3 : 368/644 ≈ 57,1 % (arrondi 57) ; 276/644 ≈ 43 % (refusée)")
V.saisies(Q["x3"], 57, 0.15)

sx = serie(POINTS["ex"]["serie"])
mx = moyenne(sx)
q1x, q3x = quartiles(sx)
V.ok(len(sx) == 20 and mx == 4 and mediane(sx) == 3 and (q1x, q3x) == (2, 5) and POINTS["x4"]["cum"] == [2, 7, 11, 15, 19, 20],
     "x4 : N = 20, moyenne 4, médiane 3, Q1 = 2, Q3 = 5 ; effectifs cumulés 2, 7, 11, 15, 19, 20")
V.ok([Fr(d.strip("$")) for d in Q["x4"]["droite"]] == [mx, mediane(sx), q1x, q3x], "x4 : associations moyenne, médiane, Q1, Q3")
V.ok(round(float(sum(Fr(v) for v, _ in POINTS["ex"]["serie"]) / 6), 1) == 4.8, "x4 : la moyenne des six valeurs différentes vaut ≈ 4,8 (erreur citée)")

var_x = variance(sx)
sig = math.sqrt(var_x)
V.cle(Q["x5"], [round(sig, 2) == float(c.strip("$").replace("{,}", ".")) for c in Q["x5"]["choix"]])
V.ok(var_x == Fr(63, 10) and round(sig, 2) == 2.51 and round(math.sqrt(126), 2) == 11.22 and q3x - q1x == 3
     and POINTS["x5"]["somme"] == 126, "x5 : somme des carrés 126, variance 6,3, σ ≈ 2,51 ; distracteurs 6,3, 3 et 11,22")

et6 = Q["x6"]["etapes"]
cm6 = Fr(125, 100) * Fr(1840, 1600)
V.ok(Fr(1840, 1600) == Fr(115, 100) and cm6 == Fr(14375, 10000) and Fr(1600) / Fr(125, 100) == 1280 and 1280 * cm6 == 1840,
     "x6 : CM = 1,25 × 1,15 = 1,4375 ; 1 280 inscrits en 2023 et 1 280 × 1,4375 = 1 840")
V.ok("1{,}25" in et6[0] and "1{,}15" in et6[1] and "1{,}4375" in et6[2] and "0{,}4375" in et6[3] and "43{,}75" in et6[4],
     "x6 : étapes dans l'ordre (CM1, CM2, produit, taux, conclusion)")

a7, b7 = 4 - 2 * Fr(251, 100), 4 + 2 * Fr(251, 100)
dedans = sum(1 for v in sx if a7 <= v <= b7)
V.ok((a7, b7) == (Fr(-102, 100), Fr(902, 100)) and dedans == 19 and Fr(dedans, 20) == Fr(95, 100) and POINTS["x7"]["dedans"] == 19,
     "x7 : [−1,02 ; 9,02] contient 19 inscrits sur 20 (seul 12 est dehors)")
V.ok(sum(1 for v, _ in POINTS["ex"]["serie"] if a7 <= v <= b7) == 5 and round(5 / 6 * 100) == 83, "x7 : 5 valeurs différentes sur 6 ≈ 83 % (refusée)")
V.saisies(Q["x7"], 95, 0)
V.ok(abs(sig - 2.51) < 0.005 and sum(1 for v in sx if mx - 2 * sig <= v <= mx + 2 * sig) == 19, "x7 : même résultat avec σ non arrondi")

sx6 = sorted(sx[:-1] + [Fr(6)])
verites8 = [1840 * Fr(85, 100) == 1600, Fr(M[2][0], M[2][2]) * Fr(M[0][0], M[2][0]) == Fr(20, 100) == Fr(M[0][0], M[2][2]),
            Fr(M[0][0], M[0][2]) == Fr(1, 2), mediane(sx6) == 3, moyenne(sx6) == Fr(37, 10)]
V.cle(Q["x8"], verites8)
V.ok(1840 * Fr(85, 100) == 1564 and round(float(1 / Fr(115, 100)), 2) == 0.87 and sx[-1] == 12,
     "x8 : 1 840 × 0,85 = 1 564 ; réciproque ≈ 0,87 (baisse d'environ 13 %)")
V.ok(POINTS["x8"] == [bool(t) for t in verites8], "x8_corrige : verdicts du tableau")

V.fin()
