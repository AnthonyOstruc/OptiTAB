# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Étudier les variations et les extremums d'une fonction » (mathématiques Seconde, notion 173).

Tout est recalculé en valeurs exactes (sympy) : sens de variation par le signe de la dérivée (contrôle extérieur au
programme de Seconde, mais exact), extremums sur un intervalle (sp.maximum / sp.minimum), formes k ± (x − a)²,
tableau de variations, courbe lissée lue sur une grille fine, longueurs des cordes, problème de la boîte
(domaine, variations, maximum 144, identité 144 − V(x) = 4(x − 2)²(9 − x)) ; les deux programmes Python des énoncés
sont exécutés ; valeurs des figures relues dans POINTS ; graduations des figures (aucune ne touche un trait, aucune
négative, aucune derrière un bout de quadrillage trop court) ; énoncés sans vert ni réponse ; données absentes du
cours, des exercices et de la fiche.

    python verif_quiz.py
"""
import contextlib
import io
import re
import sys
from pathlib import Path

import sympy as sp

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
VIDE = sp.EmptySet


def sol(rel, dom=RE):
    return sp.solveset(rel, x, dom)


def decroissante(e, dom):
    return sol(sp.diff(e, x) > 0, dom) == VIDE


def croissante(e, dom):
    return sol(sp.diff(e, x) < 0, dom) == VIDE


def proche(a, b, e=1e-9):
    return abs(float(a) - float(b)) < e


def libelle(nom, v):
    return FM.nb(v) in FIG[nom]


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
cours = (dossier / "cours_225.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_143.txt").read_text(encoding="utf-8")
tout = cours + exos + fiche
romains = ("I", "II", "III", "IV", "V", "VI", "VII", "VIII")
P8 = V.QUIZ["parties"]
V.ok(len(P8) == 8 and all(f"## {r}. {p}" in cours for r, p in zip(romains, P8)) and "## IX." not in cours,
     "parties = titres du cours (I à VIII)")
QZ = V.QUIZ["quiz"][:3]
V.ok([b["parties"] for b in QZ] == [P8[0:3], P8[3:5], P8[5:8]], "les trois quiz se partagent les huit parties (3 + 2 + 3)")
V.ok(all({q["partie"] for q in b["questions"]} == set(b["parties"]) for b in QZ), "chaque partie d'un quiz a au moins une question")
for b in QZ:
    types = [q["type"] for q in b["questions"]]
    V.ok(len(types) == 5 and {"qcm", "vf", "saisie", "multi"} <= set(types) and ({"associer", "ordre"} & set(types)),
         f"« {b['titre']} » : 5 questions, qcm, vf, saisie, multi et associer ou ordre")
    niv = [q["niveau"][0] for q in b["questions"]]
    V.ok(niv == sorted(niv, key="DEA".index) and set(niv) == set("DEA"), f"« {b['titre']} » : Découverte → Entraînement → Approfondissement")
V.ok({q["type"] for q in V.QUESTIONS} == {"qcm", "vf", "saisie", "associer", "multi", "ordre"}, "les six types de question sont présents")
V.ok(set(EXO["parties"]) <= set(P8) and len(EXO["parties"]) == 6, "l'épreuve porte sur six parties du cours")
V.ok({q["partie"] for q in EXO["questions"]} == set(EXO["parties"]) and len(EXO["questions"]) == 8,
     "l'épreuve a au moins une question dans chacune de ses parties (8 questions)")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(EXO["duree"] <= 30, "épreuve : 30 min au plus")

# --- code des énoncés : lisible sur téléphone
blocs = [b for q in V.QUESTIONS for b in re.findall(r"```python\n(.*?)```", q["enonce"], re.S)]
V.ok(len(blocs) == 2 and all(len(l) <= 36 for b in blocs for l in b.splitlines()), "2 programmes, lignes de 36 caractères au plus")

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
DONNEES = ["[-4\\,;6]", "7 - 0{,}5x", "-4x + 9", "-x**2 + 6*x - 4", "maximum(0, 5, 4)", "2x^2 - 7", "x(14 - x)",
           "49 - (x - 7)^2", "x^2 - 3", "0{,}5x^2", "3 - (x + 2)^2", "(x - 1)^2 - 6", "5 + (x - 4)^2", "3x + 2",
           "x(16 - 2x)(10 - 2x)", "4(x - 2)^2(9 - x)", "range(1, 11)", "\\lvert -7 \\rvert"]
absentes = [d for d in DONNEES if norm(d) not in norm(enonces)]
V.ok(not absentes, f"les {len(DONNEES)} données contrôlées figurent bien dans les énoncés {absentes}")
reprises = [d for d in DONNEES if norm(d) in norm(tout)]
V.ok(not reprises, f"aucune des {len(DONNEES)} données des énoncés n'est reprise des sources {reprises}")
for mot in ("carton", "boîte"):
    V.ok(mot not in tout.lower(), f"« {mot} » absent du cours, des exercices et de la fiche")

# --- figures d'énoncé : ni vert, ni orange, ni réponse
for nom in ("a3_enonce", "a4_enonce", "ex_enonce"):
    V.ok("otGreen" not in FIG[nom] and "otOrange" not in FIG[nom], f"{nom} : énoncé sans vert ni orange")


def textes(code):
    return sorted(re.findall(r"\] at \([-0-9.,]+\) \{(.*)\};", code))


V.ok(textes(FIG["a3_enonce"]) == sorted(["$x$", "$f(x)$", "$-4$", "$-1$", "$3$", "$6$", "$1$", "$5$", "$-3$", "$2$"]),
     "a3_enonce : seulement le tableau (ni encadrement, ni réponse)")
V.ok(textes(FIG["a4_enonce"]) == sorted(["$\\mathcal{C}_f$", "$O$", "$1$", "$4$"]),
     f"a4_enonce : seulement le nom de la courbe, O et les graduations 1 et 4 {textes(FIG['a4_enonce'])}")
V.ok(textes(FIG["ex_enonce"]) == sorted(["$V$", "$16$ cm", "$10$ cm", "$x$", "$x$", "fond", "$1$", "$20$"]),
     f"ex_enonce : patron et courbe sans réponse {textes(FIG['ex_enonce'])}")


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
    xs = [float(a) for a, b, c in re.findall(r"\\draw\[otRule,line width=0.35pt\] \(([-0-9.]+),([-0-9.]+)\) -- \(([-0-9.]+),\2\)", code)]
    return min(xs) if xs else None


graduees = [n for n, c in FIG.items() if "-{Stealth[length=1.6mm]}] (" in c and "otRule" in c]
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
V.ok(len(graduees) == 19 and not probleme, f"{len(graduees)} repères : O et les graduations ne touchent aucun trait {probleme}")
V.ok(not negatives, f"aucune graduation négative (le signe − se confondrait avec une ligne du quadrillage) {negatives}")
V.ok(not bouts, f"aucune graduation précédée d'un bout de quadrillage trop court (lu comme un « − ») {bouts}")


def execute(code):
    env, sortie = {}, io.StringIO()
    with contextlib.redirect_stdout(sortie):
        exec(code, env)
    return env, sortie.getvalue().strip()


# ================================================================ quiz 1
V.titre("Quiz 1 : sens de variation, tableau et fonctions affines")
familles = [x, sp.Integer(0), x ** 3, (x + 4) ** 2 / 25 + R(1, 2)]
V.ok(all(croissante(e, I(-4, 6)) for e in familles), "a1 : quatre fonctions croissantes sur [−4 ; 6] (dont une constante)")
V.cle(Q["a1"], [all(e.subs(x, -1) <= e.subs(x, 3) for e in familles), all(e.subs(x, -1) >= e.subs(x, 3) for e in familles),
                all(e.subs(x, -1) == e.subs(x, 3) for e in familles), not all(e.subs(x, -1) <= e.subs(x, 3) for e in familles)])
V.ok(POINTS["a1"]["croissante"] and POINTS["a1"]["u"] <= POINTS["a1"]["v"], "a1_corrige : la courbe tracée est croissante, f(−1) ≤ f(3)")

g2 = 7 - x / 2
V.vf(Q["a2"], croissante(g2, RE) and sp.diff(g2, x) > 0)
V.ok(sp.diff(g2, x) == R(-1, 2) and POINTS["a2"] == {"g2": 6, "g8": 3}, "a2 : m = −0,5 ; g(2) = 6 > g(8) = 3")

xs3, fs3 = POINTS["a3"]["x"], POINTS["a3"]["f"]
V.ok(xs3 == [-4, -1, 3, 6] and fs3 == [1, 5, -3, 2], "a3 : tableau (−4 ; 1) ↗ (−1 ; 5) ↘ (3 ; −3) ↗ (6 ; 2)")
V.ok(all((fs3[i + 1] - fs3[i]) * (1 if i % 2 == 0 else -1) > 0 for i in range(3)), "a3 : flèches montante, descendante, montante")
V.ok(max(fs3[2:4]) == 2 and fs3[3] > fs3[2], "a3 : sur [3 ; 6], f croît de −3 à 2 : maximum 2 en 6")
V.saisies(Q["a3"], 2, 0)

grille = [-3 + k / 1000 for k in range(8001)]
fa4 = FM.fa4


def extremum(a, b, plus):
    pts = [t for t in grille if a - 1e-12 <= t <= b + 1e-12]
    t = (max if plus else min)(pts, key=fa4)
    return round(fa4(t), 9), round(t, 6)


V.ok(extremum(-3, 5, True) == (4, -1) and extremum(-3, 5, False) == (-2, 2) and extremum(2, 5, True) == (3, 4)
     and extremum(-3, 0, False) == (1, -3), "a4 : les quatre extremums lus sur la courbe tracée (grille de pas 0,001)")
V.ok(all((fa4(t + 0.001) - fa4(t)) * (y1 - y0) >= 0 for (x0, y0), (x1, y1) in zip(FM.NOEUDS_A4, FM.NOEUDS_A4[1:])
         for t in [x0 + k * 0.001 for k in range(int(round((x1 - x0) * 1000)))]), "a4 : courbe monotone entre deux nœuds")
V.ok(Q["a4"]["droite"] == ["$4$, atteint en $-1$", "$-2$, atteint en $2$", "$3$, atteint en $4$", "$1$, atteint en $-3$"]
     and proche(POINTS["a4"]["f0"], 2.444444444444, 1e-9) and "environ $2{,}4$" in Q["a4"]["explication"],
     "a4 : paires dans l'ordre ; f(0) ≈ 2,44 > 1")

h5 = -4 * x + 9
D5 = I(-1, 3)
V.cle(Q["a5"], [decroissante(h5, D5) and sp.diff(h5, x) < 0, sp.maximum(h5, x, D5) == 13 and h5.subs(x, -1) == 13,
                sp.minimum(h5, x, D5) == 3, (h5.subs(x, 2) - h5.subs(x, 0)) / 2 == 4, h5.subs(x, R(1, 2)) < h5.subs(x, R(3, 2))])
V.ok(sp.minimum(h5, x, D5) == -3 and h5.subs(x, 3) == -3 and POINTS["a5"] == {"max": (-1, 13), "min": (3, -3), "pente": -4},
     "a5_corrige : (−1 ; 13), (3 ; −3), triangle +1 / −4")

# ================================================================ quiz 2
V.titre("Quiz 2 : fonctions de référence et balayage")
SUR = I.open(0, oo)
V.cle(Q["b1"], [decroissante(e, SUR) and sol(sp.diff(e, x) >= 0, SUR) == VIDE for e in (1 / x, x ** 2, x, 3 * x + 2)])
V.ok(sp.Abs(x).subs(x, R(1, 2)) == R(1, 2) and POINTS["b1"] == {"u": 2, "v": 0.5}, "b1 : |x| = x sur ]0 ; +∞[ ; 1/0,5 = 2 > 1/2 = 0,5")

V.vf(Q["b2"], abs(-3) <= abs(0))
V.ok(abs(-3) == 3 > abs(0), "b2 : −3 < 0 mais |−3| = 3 > |0| = 0")

env3, _ = execute(blocs[0] + "\nresultat = maximum(0, 5, 4)\n")
f3 = -x ** 2 + 6 * x - 4
V.ok(env3["resultat"] == 4.75 and POINTS["b3"]["renvoie"] == 4.75, f"b3 : maximum(0, 5, 4) renvoie {env3['resultat']} (exécuté)")
V.saisies(Q["b3"], R(19, 4), 0)
V.ok(sp.expand(5 - (x - 3) ** 2 - f3) == 0 and sp.maximum(f3, x, I(0, 5)) == 5
     and [f3.subs(x, R(5 * k, 4)) for k in range(5)] == [-4, R(31, 16), R(19, 4), R(71, 16), 1],
     "b3 : images testées −4 ; 1,9375 ; 4,75 ; 4,4375 ; 1 ; vrai maximum 5 en 3")

u, v = sp.symbols("u v", real=True)
g4 = 2 * x ** 2 - 7
et4 = Q["b4"]["etapes"]
V.ok(sp.factor(g4.subs(x, v) - g4.subs(x, u)) == sp.factor(2 * (v - u) * (v + u)) and croissante(g4, I(0, oo)),
     "b4 : g(v) − g(u) = 2(v − u)(v + u) ; g croissante sur [0 ; +∞[")
V.ok("0 \\le u \\lt v" in et4[0] and "2(v - u)(v + u)" in et4[1] and "v + u \\gt 0" in et4[2] and "g(u) \\lt g(v)" in et4[3]
     and "strictement croissante" in et4[4], "b4 : étapes dans l'ordre du raisonnement")
V.ok(POINTS["b4"] == {"gu": -5, "gv": 5.5}, "b4_corrige : g(1) = −5 < g(2,5) = 5,5")

V.cle(Q["b5"], [decroissante(x ** 2, I.Ropen(-4, 0)), not (1 / sp.Integer(-1) < 1 / sp.Integer(1)),
                decroissante(1 / x, SUR), abs(-7) < abs(2), sol(x ** 2 < 9, I(3, oo)) == VIDE])
V.ok(POINTS["b5"] == [True, False, True, False, True], "b5_corrige : verdicts du tableau")

# ================================================================ quiz 3
V.titre("Quiz 3 : optimisation, longueur d'une courbe et réflexes")
A1 = x * (14 - x)
V.ok(sp.expand(49 - (x - 7) ** 2 - A1) == 0 and sp.maximum(A1, x, I(0, 14)) == 49 and sol(sp.Eq(A1, 49)) == FS(7),
     "c1 : A(x) = 49 − (x − 7)² ; maximum 49, atteint en 7 seulement")
V.cle(Q["c1"], [sp.maximum(A1, x, I(0, 14)) == a for a in (49, 7, 196, 14)])
V.ok(POINTS["c1"]["sommet"] == (7, 49), "c1_corrige : sommet (7 ; 49)")

f2 = x ** 2 - 3
cordes2 = sum(sp.sqrt(1 + (f2.subs(x, k + 1) - f2.subs(x, k)) ** 2) for k in range(3))
arc2 = sp.Integral(sp.sqrt(1 + sp.diff(f2, x) ** 2), (x, 0, 3)).evalf(20)
V.ok(sp.simplify(cordes2 - (sp.sqrt(2) + sp.sqrt(10) + sp.sqrt(26))) == 0 and round(float(cordes2), 2) == 9.68,
     "c2 : √2 + √10 + √26 ≈ 9,68")
V.vf(Q["c2"], cordes2.evalf(20) > arc2)
V.ok(proche(POINTS["c2"]["cordes"], float(cordes2)) and float(arc2) > float(cordes2), f"c2 : arc ≈ {float(arc2):.3f} > cordes")

f3c = x ** 2 / 2
cordes3 = sp.sqrt(2 ** 2 + (f3c.subs(x, 2) - 0) ** 2) + sp.sqrt(2 ** 2 + (f3c.subs(x, 4) - f3c.subs(x, 2)) ** 2)
V.ok(sp.simplify(cordes3 - sp.sqrt(8) - sp.sqrt(40)) == 0 and round(float(cordes3), 1) == 9.2, "c3 : √8 + √40 ≈ 9,153, soit 9,2")
V.saisies(Q["c3"], float(cordes3), 0.05)
V.ok(proche(POINTS["c3"]["cordes"], float(cordes3)), "c3_corrige : longueurs des deux cordes")

F4 = [(3 - (x + 2) ** 2, RE, "max"), ((x - 1) ** 2 - 6, RE, "min"), (2 * x + 1, I(-1, 3), "max"), (5 + (x - 4) ** 2, RE, "min")]
att4 = [(3, FS(-2)), (-6, FS(1)), (7, FS(3)), (5, FS(4))]
ok4 = True
for (e, dom, sens), (val, ou) in zip(F4, att4):
    ext = sp.maximum(e, x, dom) if sens == "max" else sp.minimum(e, x, dom)
    ok4 &= ext == val and sol(sp.Eq(e, val), dom) == ou
V.ok(ok4, "c4 : maximum 3 en −2 ; minimum −6 en 1 ; maximum 7 en 3 ; minimum 5 en 4")
V.ok([("Maximum" in d) for d in Q["c4"]["droite"]] == [True, False, True, False], "c4 : paires dans l'ordre")

contre = (x - 2) ** 2
verites_c5 = [not (contre.subs(x, 1) < contre.subs(x, 4) and not croissante(contre, I(1, 4))),
              sp.maximum(x ** 2, x, I(-2, 3)) == 9 and sol(sp.Eq(x ** 2, 9), I(-2, 3)) == FS(3),
              True, POINTS["b3"]["renvoie"] == 5, False]
V.cle(Q["c5"], verites_c5)
V.ok(POINTS["c5"] == [bool(t) for t in verites_c5], "c5_corrige : verdicts du tableau")

# ================================================================ épreuve
V.titre("Épreuve : la boîte sans couvercle")
dom = I(0, 5)
Vb = x * (16 - 2 * x) * (10 - 2 * x)
POS = I(0, oo)
V.cle(Q["x1"], [sol(10 - 2 * x >= 0, POS) == dom, sol(16 - 2 * x >= 0, POS) == dom, Vb.subs(x, 1) <= 5,
                sol(16 - 2 * x >= 10 - 2 * x, POS) == dom])
V.ok(Vb.subs(x, 1) == 112, "x1 : V(1) = 112 (le volume dépasse 5)")

V.ok(sp.expand(sp.diff(Vb, x) - 4 * (x - 2) * (3 * x - 20)) == 0 and croissante(Vb, I(0, 2)) and decroissante(Vb, I(2, 5)),
     "V croissante sur [0 ; 2], décroissante sur [2 ; 5] (V'(x) = 4(x − 2)(3x − 20))")
V.vf(Q["x2"], croissante(Vb, dom))
V.ok(Vb.subs(x, 2) == 144 and Vb.subs(x, 3) == 120, "x2 : V(2) = 144 > V(3) = 120")

V.ok(sp.maximum(Vb, x, I(3, 5)) == 120, "x3 : maximum de V sur [3 ; 5] = V(3) = 120")
V.saisies(Q["x3"], 120, 0)

L = 16 - 2 * x
V.vf(Q["x4"], sp.expand(L.subs(x, x + 1) - L) == -2 and sp.degree(L, x) == 1)
V.ok(POINTS["x4"] == {"L0": 16, "L5": 6, "pente": -2}, "x4_corrige : L(0) = 16, L(5) = 6, pente −2")

env5, sortie5 = execute(blocs[1])
V.ok(sortie5 == "144.0", f"x5 : le programme affiche « {sortie5} » (exécuté)")
V.cle(Q["x5"], [sortie5 == s.strip("`") for s in Q["x5"]["choix"]])
V.ok(POINTS["ex"]["m"] == 144 and [round(t, 1) for t in POINTS["ex"]["tests"]] == [k / 2 for k in range(11)],
     "x5_corrige : 11 valeurs testées, pas 0,5, maximum 144")

et6 = Q["x6"]["etapes"]
V.ok(sp.expand(144 - Vb - 4 * (x - 2) ** 2 * (9 - x)) == 0, "x6 : 144 − V(x) = 4(x − 2)²(9 − x) (identité vérifiée)")
V.ok(sp.maximum(Vb, x, dom) == 144 and sol(sp.Eq(144 - Vb, 0), dom) == FS(2) and sol(9 - x <= 0, dom) == VIDE,
     "x6 : sur [0 ; 5], 9 − x > 0, égalité seulement en 2 : maximum 144")
V.ok("[0\\,;5]" in et6[0] and "x(16 - 2x)(10 - 2x)" in et6[1] and "144 - V(x) \\ge 0" in et6[2] and "x = 2" in et6[3]
     and "144" in et6[4], "x6 : étapes dans l'ordre (variable, volume, majoration, égalité, conclusion)")

V1, V2 = Vb.subs(x, R(3, 2)), Vb.subs(x, R(5, 2))
V.cle(Q["x7"], [V1 < V2 and R(3, 2) < 2 < R(5, 2), croissante(Vb, I(R(3, 2), R(5, 2))), V1 == V2, V1 > V2])
V.ok(V1 == R(273, 2) and V2 == R(275, 2), "x7 : V(1,5) = 136,5 < V(2,5) = 137,5")

pas03 = max(Vb.subs(x, R(3 * k, 10)) for k in range(17))
verites_x8 = [sp.maximum(Vb, x, dom) == 144 and Vb.subs(x, 2) == 144, sp.maximum(Vb, x, dom) == 2, decroissante(Vb, I(2, 5)),
              pas03 == 144, sp.minimum(Vb, x, dom) == 0 and sol(sp.Eq(Vb, 0), dom) == FS(0, 5)]
V.cle(Q["x8"], verites_x8)
V.ok(pas03 == R(143724, 1000) and proche(POINTS["ex"]["pas03"], 143.724, 1e-6) and "143{,}724" in Q["x8"]["explication"],
     "x8 : le balayage de pas 0,3 s'arrête à 143,724 (en 2,1)")
V.ok(POINTS["x8"] == [bool(t) for t in verites_x8], "x8_corrige : verdicts du tableau")

V.fin()
