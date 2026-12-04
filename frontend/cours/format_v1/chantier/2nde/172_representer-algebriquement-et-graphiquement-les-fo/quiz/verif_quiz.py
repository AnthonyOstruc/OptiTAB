# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Représenter algébriquement et graphiquement les fonctions » (mathématiques Seconde, notion 172).

Tout est recalculé en valeurs exactes (sympy, solveset sur ℝ ou sur le domaine de la situation) : images,
ensembles de définition, appartenance d'un point à une courbe, résolutions graphiques recalculées par le calcul,
parité, tableaux de signes de produits et de quotients, équations quotients, modélisation (piscine, atelier de
bougies : coût, recette, bénéfice, coût moyen) ; le programme Python de l'épreuve est exécuté ; points, zéros et
intersections des figures relus dans POINTS ; graduations des figures (aucune ne touche un trait, aucune négative,
aucune derrière un bout de quadrillage trop court) ; énoncés sans vert ni réponse ; données absentes du cours,
des exercices et de la fiche.

    python verif_quiz.py
"""
import contextlib
import io
import re
import sys
from pathlib import Path

import sympy as sp
from sympy.calculus.util import continuous_domain

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, FIG, POINTS = V.Q, V.FIG, V.FIGM.POINTS
EXO = V.QUIZ["quiz"][3]
FM = V.FIGM
x = sp.Symbol("x", real=True)
R = sp.Rational
oo = sp.oo
I = sp.Interval
RE = sp.S.Reals
FS = sp.FiniteSet
U = sp.Union


def sol(rel, dom=RE):
    return sp.solveset(rel, x, dom)


def proche(a, b, e=1e-9):
    return abs(float(a) - float(b)) < e


def tous_proches(a, b):
    return len(a) == len(b) and all(proche(u, v) for u, v in zip(a, b))


def libelle(nom, v):
    return FM.nb(v) in FIG[nom]


def paire(fn):
    return sp.simplify(fn.subs(x, -x) - fn) == 0


def impaire(fn):
    return sp.simplify(fn.subs(x, -x) + fn) == 0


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
cours = (dossier / "cours_218.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_142.txt").read_text(encoding="utf-8")
tout = cours + exos + fiche
romains = ("I", "II", "III", "IV", "V", "VI", "VII", "VIII")
V.ok(len(V.QUIZ["parties"]) == 8 and all(f"## {r}. {p}" in cours for r, p in zip(romains, V.QUIZ["parties"]))
     and "## IX." not in cours, "parties = titres du cours (I à VIII)")
QZ = V.QUIZ["quiz"][:3]
P8 = V.QUIZ["parties"]
V.ok([b["parties"] for b in QZ] == [P8[0:3], P8[3:5], P8[5:8]], "les trois quiz se partagent les huit parties (3 + 2 + 3)")
V.ok(all({q["partie"] for q in b["questions"]} == set(b["parties"]) for b in QZ), "chaque partie d'un quiz a au moins une question")
for b in QZ:
    types = [q["type"] for q in b["questions"]]
    V.ok(len(types) == 5 and {"qcm", "vf", "saisie", "multi"} <= set(types) and ({"associer", "ordre"} & set(types)),
         f"« {b['titre']} » : 5 questions, qcm, vf, saisie, multi et associer ou ordre")
    niv = [q["niveau"][0] for q in b["questions"]]
    V.ok(niv == sorted(niv, key="DEA".index) and set(niv) == set("DEA"), f"« {b['titre']} » : Découverte → Entraînement → Approfondissement")
V.ok({q["type"] for q in V.QUESTIONS} == {"qcm", "vf", "saisie", "associer", "multi", "ordre"}, "les six types de question sont présents")
V.ok(set(EXO["parties"]) <= set(P8) and len(EXO["parties"]) == 7, "l'épreuve porte sur sept parties du cours (la parité, hors programme commun, n'y est pas)")
V.ok({q["partie"] for q in EXO["questions"]} == set(EXO["parties"]) and len(EXO["questions"]) == 8,
     "l'épreuve a au moins une question dans chacune de ses parties (8 questions)")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(EXO["duree"] <= 30, "épreuve : 30 min au plus")

# --- code des énoncés : lisible sur téléphone
blocs = [b for q in V.QUESTIONS for b in re.findall(r"```python\n(.*?)```", q["enonce"], re.S)]
V.ok(len(blocs) == 1 and all(len(l) <= 36 for b in blocs for l in b.splitlines()), "1 programme, lignes de 36 caractères au plus")

# --- données absentes des sources
BS = chr(92)


def norm(t):
    t = t.replace("−", "-").replace(BS + "dfrac", BS + "frac").replace("$", "")
    t = re.sub(re.escape(BS) + r"lt(?![a-z])", "<", t)
    t = re.sub(re.escape(BS) + r"gt(?![a-z])", ">", t)
    t = t.replace(BS + "left", "").replace(BS + "right", "")
    return re.sub(r"\s+", "", t)


enonces = " ".join(q["enonce"] + " " + " ".join(q.get("choix", []) + q.get("gauche", []) + q.get("etapes", []))
                   for q in V.QUESTIONS) + " " + EXO["contexte"]
DONNEES = ["2x^2 - 5x + 1", "\\frac{5}{2x - 7}", "x^2 + 4x - 1", "-\\frac{1}{2}x - 1", "x^2 - 6x + 5", "(6\\,;11)",
           "x^4 - 3x^2", "x^3 + 3x^2", "-2x + 6", "(x + 4)(x - 1)", "(3x - 6)(x + 5)", "x^3 - 4x", "x^2 + 2x",
           "\\frac{x - 6}{x + 2}", "12t + 5", "\\frac{2x + 7}{x - 1}", "\\frac{x - 4}{x + 3}", "(x - 4)(x + 3)",
           "\\frac{x + 7}{x - 2}", "x^2 > 9", "x^2 + 3x + 6", "R(x) = 10x", "E(4\\,;40)", "(x - 1)(6 - x)",
           "-x^2 + 7x - 6", "M(k / 10) > 9"]
absentes = [d for d in DONNEES if norm(d) not in norm(enonces)]
V.ok(not absentes, f"les {len(DONNEES)} données contrôlées figurent bien dans les énoncés {absentes}")
reprises = [d for d in DONNEES if norm(d) in norm(tout)]
V.ok(not reprises, f"aucune des {len(DONNEES)} données des énoncés n'est reprise des sources {reprises}")
for mot in ("bougie", "piscine"):
    V.ok(mot not in tout.lower(), f"« {mot} » absent du cours, des exercices et de la fiche")

# --- figures d'énoncé : ni vert, ni orange, ni réponse
for nom in ("a4_enonce", "ex_enonce"):
    V.ok("otGreen" not in FIG[nom] and "otOrange" not in FIG[nom], f"{nom} : énoncé sans vert ni orange")


def textes(code):
    return re.findall(r"\] at \([-0-9.,]+\) \{(.*)\};", code)


V.ok(sorted(textes(FIG["a4_enonce"])) == sorted(["$\\mathcal{C}_f$", "$d$", "$O$", "$1$", "$2$"]),
     f"a4_enonce : seulement les noms Cf et d, O et les graduations 1 et 2 {textes(FIG['a4_enonce'])}")
V.ok(sorted(textes(FIG["ex_enonce"])) == sorted(["$C$", "$R$", "$1$", "$10$"]),
     f"ex_enonce : seulement les noms C et R et les graduations 1 et 10 {textes(FIG['ex_enonce'])}")


# --- graduations : recalcul indépendant (O et les graduations ne touchent aucun trait de la figure)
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


def bord_gauche(code):
    """Abscisse (cm) où commencent les lignes horizontales du quadrillage."""
    xs = [float(a) for a, b, c in re.findall(r"\\draw\[otRule,line width=0.35pt\] \(([-0-9.]+),([-0-9.]+)\) -- \(([-0-9.]+),\2\)", code)]
    return min(xs) if xs else None


graduees = [n for n, c in FIG.items() if "Stealth[length=1.6mm]" in c]
probleme, negatives, bouts = [], [], []
for nom in graduees:
    code = FIG[nom]
    sg = segments(code)
    xg = bord_gauche(code)
    for anc, sx, sy, t in etiquettes_axes(code):
        w = 0.38 if t == "$O$" else FM._largeur(t)[0]
        b = FM._boite(float(sx), float(sy), w, 0.36, anc)
        if any(FM._coupe(p, q, b, 0.03) for p, q in sg):
            probleme.append((nom, t))
        if t.startswith("$-"):
            negatives.append((nom, t))
        if anc == "east" and t != "$O$" and xg is not None and -0.05 < b[0] - xg < 0.5:
            bouts.append((nom, t))
V.ok(len(graduees) == 13 and not probleme, f"{len(graduees)} repères : O et les graduations ne touchent aucun trait {probleme}")
V.ok(not negatives, f"aucune graduation négative (le signe − se confondrait avec une ligne du quadrillage) {negatives}")
V.ok(not bouts, f"aucune graduation précédée d'un bout de quadrillage trop court (lu comme un « − ») {bouts}")

# ================================================================ quiz 1
V.titre("Quiz 1 : image, antécédent et lecture graphique")
f1 = 2 * x ** 2 - 5 * x + 1
V.cle(Q["a1"], [f1.subs(x, -2) == v for v in (19, -1, 27, 3)])
V.ok(POINTS["a1"]["image"] == 19 and POINTS["a1"]["termes"] == (8, 10) and "$19$" in FIG["a1_corrige"],
     "a1_corrige : 2 × 4 = 8, + 10, + 1, f(−2) = 19")

d2 = continuous_domain(5 / (2 * x - 7), x, RE)
V.vf(Q["a2"], d2 == RE - FS(R(7, 2)))
V.ok(proche(POINTS["a2"]["interdite"], 3.5) and libelle("a2_corrige", 3.5), "a2_corrige : valeur interdite 3,5")

g3 = x ** 2 + 4 * x - 1
V.ok(g3.subs(x, -3) == -4, "a3 : g(−3) = 9 − 12 − 1 = −4")
V.saisies(Q["a3"], -4, 0)
V.ok(POINTS["a3"]["k"] == -4 and "A(-3\\,;-4)" in FIG["a3_corrige"], "a3_corrige : A(−3 ; −4) sur la parabole")

f4 = (x - 1) * (x + 2) * (x - 4) / 4
g4 = -x / 2 - 1
D4 = I(-3, 4)
S4 = [sol(sp.Eq(f4, g4), D4), sol(f4 > g4, D4), sol(sp.Eq(f4, 0), D4), sol(f4 <= 0, D4)]
V.ok(S4 == [FS(-2, 2, 3), U(I.open(-2, 2), I.Lopen(3, 4)), FS(-2, 1, 4), U(I(-3, -2), I(1, 4))],
     "a4 : les quatre ensembles lus sur la figure sont confirmés par le calcul")
V.ok(Q["a4"]["gauche"] == ["$f(x) = g(x)$", "$f(x) \\gt g(x)$", "$f(x) = 0$", "$f(x) \\le 0$"]
     and Q["a4"]["droite"] == ["$\\{-2\\,;2\\,;3\\}$", "${]{-2}\\,;2[} \\cup {]3\\,;4]}$", "$\\{-2\\,;1\\,;4\\}$",
                               "$[-3\\,;-2] \\cup [1\\,;4]$"], "a4 : paires dans l'ordre")
V.ok(all(proche(FM.fa4(t), f4.subs(x, t)) and proche(FM.ga4(t), g4.subs(x, t)) for t in (-3, -1.5, 0, 2.5, 4)),
     "a4_enonce : la courbe et la droite tracées sont celles de f et de g")
V.ok(tous_proches(POINTS["a4"]["inter"], (-2, 2, 3)) and tous_proches(POINTS["a4"]["zeros"], (-2, 1, 4)),
     "a4_corrige : intersections −2, 2, 3 et zéros −2, 1, 4 placés")
V.ok(FM.WA4[0] <= -3 and FM.WA4[1] >= 4 and FM.WA4[2] <= -7 and FM.WA4[3] >= f4.subs(x, -1),
     "a4_enonce : toute la courbe tient dans la fenêtre (f(−3) = −7)")

f5 = x ** 2 - 6 * x + 5
V.cle(Q["a5"], [sol(sp.Eq(f5, 0)) == FS(1, 5), f5.subs(x, 6) == 11, sol(sp.Eq(f5, -5)) != sp.EmptySet,
                False, continuous_domain(1 / f5, x, RE) == RE - FS(1, 5)])
V.ok(f5.subs(x, 6) == 5 and sp.expand((x - 3) ** 2 - 4 - f5) == 0, "a5 : f(6) = 5 ; f(x) = (x − 3)² − 4 ≥ −4")
V.ok(tous_proches(POINTS["a5"]["zeros"], (1, 5)) and POINTS["a5"]["sommet"] == (3, -4) and POINTS["a5"]["f6"] == 5,
     "a5_corrige : racines 1 et 5, sommet (3 ; −4), point (6 ; 5)")

# ================================================================ quiz 2
V.titre("Quiz 2 : parité et tableaux de signes")
V.cle(Q["b1"], [paire(e) for e in (x ** 4 - 3 * x ** 2, x ** 3 + 3 * x ** 2, 2 * x - 1, x ** 2 + x)])
V.ok(POINTS["b1"] == {-2: 4, -1: -2, 1: -2, 2: 4}, "b1_corrige : M(2 ; 4), M'(−2 ; 4), N(1 ; −2), N'(−1 ; −2)")

V.vf(Q["b2"], sol(-2 * x + 6 > 0) == I.open(3, oo))
V.ok(sol(-2 * x + 6 > 0) == I.open(-oo, 3), "b2 : −2x + 6 > 0 ⟺ x < 3")

s3 = sol((x + 4) * (x - 1) <= 0)
V.ok(s3 == I(-4, 1), "b3 : (x + 4)(x − 1) ≤ 0 ⟺ x ∈ [−4 ; 1]")
V.saisies(Q["b3"], -4, 0)

s4 = sol((3 * x - 6) * (x + 5) < 0)
et4 = Q["b4"]["etapes"]
V.ok(s4 == I.open(-5, 2), "b4 : (3x − 6)(x + 5) < 0 ⟺ x ∈ ]−5 ; 2[")
V.ok("x = 2" in et4[0] and "x = -5" in et4[0] and "$-5$ puis $2$" in et4[1] and "coefficient" in et4[2]
     and "négatif" in et4[3] and "{]{-5}\\,;2[}" in et4[4], "b4 : étapes dans l'ordre du raisonnement")

V.cle(Q["b5"], [impaire(x ** 3 - 4 * x), not paire(x ** 2) or (1 ** 2 == -((-1) ** 2)),
                (x ** 2 + 2 * x).subs(x, 1) == 3 and (x ** 2 + 2 * x).subs(x, -1) == -1 and not paire(x ** 2 + 2 * x),
                impaire(1 / x ** 2), sp.solve(sp.Eq(sp.Symbol("y"), -sp.Symbol("y"))) == [0]])
V.ok(POINTS["b5"] == {"N": (1, -3), "N'": (-1, 3)}, "b5_corrige : N(1 ; −3) et N'(−1 ; 3) symétriques par rapport à O")

# ================================================================ quiz 3
V.titre("Quiz 3 : quotients, modélisation et réflexes")
s1 = sol(sp.Eq((x - 6) / (x + 2), 0))
V.cle(Q["c1"], [s1 == e for e in (FS(6), FS(-2), FS(-2, 6), sp.EmptySet)])
V.ok(proche(POINTS["c1"]["interdite"], -2) and proche(POINTS["c1"]["solution"], 6), "c1_corrige : −2 interdite, 6 solution")

t = sp.Symbol("t", real=True)
Vt = 12 * t + 5
V.vf(Q["c2"], Vt.subs(t, 0) == 5 and sp.solveset(sp.Eq(Vt, 65), t, RE) == FS(5))
V.ok(POINTS["c2"]["V0"] == 5 and proche(POINTS["c2"]["fin"], 5), "c2_corrige : (0 ; 5) et (5 ; 65)")

s3c = sol(sp.Eq((2 * x + 7) / (x - 1), 3))
V.ok(s3c == FS(10) and R(27, 9) == 3, "c3 : (2x + 7)/(x − 1) = 3 ⟺ x = 10 (27/9 = 3)")
V.saisies(Q["c3"], 10, 0)
V.ok(proche(POINTS["c3"]["solution"], 10), "c3_corrige : solution 10")

q4 = (x - 4) / (x + 3)
S4c = [sol(q4 >= 0), sol(q4 < 0), sol(sp.Eq(q4, 0)), sol((x - 4) * (x + 3) <= 0)]
V.ok(S4c == [U(I.open(-oo, -3), I(4, oo)), I.open(-3, 4), FS(4), I(-3, 4)], "c4 : ensembles recalculés (−3 exclu du quotient)")
V.ok(Q["c4"]["droite"] == ["${]{-\\infty}\\,;-3[} \\cup {[4\\,;+\\infty[}$", "${]{-3}\\,;4[}$", "$\\{4\\}$", "$[-3\\,;4]$"],
     "c4 : paires dans l'ordre")

S5 = sol((x + 7) / (x - 2) >= 0)
verites_c5 = [True, 2 in S5, False, True, sol(x ** 2 > 9) == I.open(3, oo)]
V.cle(Q["c5"], verites_c5)
V.ok(sol(x ** 2 > 9) == U(I.open(-oo, -3), I.open(3, oo)) and 2 not in S5, "c5 : x² > 9 en deux morceaux ; 2 exclu")
V.ok(POINTS["c5"] == [bool(v) for v in verites_c5], "c5_corrige : verdicts du tableau")

# ================================================================ épreuve
V.titre("Épreuve : l'atelier de bougies")
dom = I.Lopen(0, 8)
C = x ** 2 + 3 * x + 6
Rr = 10 * x
B = Rr - C
M = C / x
V.ok(sp.expand(B - (x - 1) * (6 - x)) == 0 and sp.expand(B - (-x ** 2 + 7 * x - 6)) == 0, "B(x) = −x² + 7x − 6 = (x − 1)(6 − x)")
V.ok(all(proche(FM.Cx(u), C.subs(x, u)) and proche(FM.Rx(u), Rr.subs(x, u)) for u in (0.5, 2, 4, 7.5)),
     "ex_enonce : les courbes tracées sont celles de C et de R")
V.ok(FM.WE[3] >= C.subs(x, 8) and FM.WE[3] >= Rr.subs(x, 8), "ex_enonce : C(8) = 94 et R(8) = 80 tiennent dans la fenêtre")

V.cle(Q["x1"], [100 * C.subs(x, 2) == v for v in (1600, 16, 1300, 1000)])
V.ok(POINTS["ex"]["C2"] == 16 and libelle("x1_corrige", 16), "x1_corrige : point (2 ; 16)")

V.vf(Q["x2"], C.subs(x, 4) == 40)
V.ok(POINTS["ex"]["C4"] == 34 and "(4\\,;34)" in FIG["x2_corrige"], "x2_corrige : (4 ; 34) sur la courbe, E au-dessus")

s_x3 = sol(sp.Eq(C, Rr), dom)
V.ok(s_x3 == FS(1, 6), "x3 : C(x) = R(x) ⟺ x = 1 ou x = 6")
V.saisies(Q["x3"], 6, 0)
V.ok(tous_proches(POINTS["ex"]["inter"], (1, 6)), "x3_corrige : intersections en 1 et 6")

s_x4 = sol(B > 0, dom)
V.vf(Q["x4"], s_x4 == U(I.open(0, 1), I.Lopen(6, 8)))
V.ok(s_x4 == I.open(1, 6), "x4 : B(x) > 0 ⟺ 1 < x < 6")

s_x5 = sol(sp.Eq(M, 8), dom)
V.ok(s_x5 == FS(2, 3), "x5 : M(x) = 8 ⟺ x² − 5x + 6 = 0 ⟺ x = 2 ou x = 3")
V.saisies(Q["x5"], 3, 0)
V.ok(tous_proches(POINTS["x5"]["sol"], (2, 3)), "x5_corrige : points en 2 et 3 sur y = 8")

et6 = Q["x6"]["etapes"]
V.ok("0 \\lt x \\le 8" in et6[0] and "-x^2 + 7x - 6" in et6[1] and "B(x) \\gt 0" in et6[2]
     and "1 \\lt x \\lt 6" in et6[3] and "exclues" in et6[4], "x6 : étapes dans l'ordre du raisonnement")
V.ok(tous_proches(POINTS["x6"]["zeros"], (1, 6)) and B.subs(x, 0) == -6 and B.subs(x, 8) == -14
     and FM.CTX is not None, "x6_corrige : zéros 1 et 6 ; B(0) = −6, B(8) = −14 dans la fenêtre")


def execute(code):
    env, sortie = {}, io.StringIO()
    with contextlib.redirect_stdout(sortie):
        exec(code, env)
    return env, sortie.getvalue().strip()


env7, sortie7 = execute(blocs[0])
V.ok(sortie7 == "1.3", f"x7 : le programme affiche « {sortie7} » (exécuté)")
V.cle(Q["x7"], [sortie7 == s for s in ("1.3", "1.2", "4.8", "1.27")])
V.ok(POINTS["x7"]["vus"] == [10, 11, 12, 13] and M.subs(x, R(12, 10)) > 9 >= M.subs(x, R(13, 10))
     and M.subs(x, 1) == 10 and M.subs(x, R(12, 10)) == R(46, 5), "x7_corrige : tours k = 10 à 13 (M(1,2) = 9,2 > 9 ≥ M(1,3))")

verites_x8 = [0 in continuous_domain(M, x, RE), 100 * B.subs(x, 4) == 600, False,
              sol(sp.Eq(B, 0)) == FS(1, 6), len(sol(sp.Eq(C, 16), dom)) == 2]
V.cle(Q["x8"], verites_x8)
V.ok(sol(sp.Eq(C, 16)) == FS(-5, 2) and sol(sp.Eq(C, 16), dom) == FS(2), "x8 : C(x) = 16 ⟺ x = −5 ou x = 2, seul 2 dans ]0 ; 8]")
V.ok(POINTS["x8"] == [bool(v) for v in verites_x8], "x8_corrige : verdicts du tableau")

V.fin()
