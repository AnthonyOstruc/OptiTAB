# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Se constituer un répertoire de fonctions de référence » (mathématiques Seconde, notion 171).

Tout est recalculé en valeurs exactes (sympy, solveset sur ℝ) : expression affine lue sur la droite, carrés et
inverses de négatifs, équations et inéquations avec x², 1/x, |x|, √x, x³, comparaisons justifiées par le sens de
variation, rangement de x, x², x³ ; les deux programmes Python des énoncés sont exécutés ; épreuve des boîtes
cubiques (prix affine, aire, volume, contrôle |a − 2| ≤ 0,05, encadrement, balayage, bilan) ; points des figures
relus dans POINTS ; graduations des figures (aucune ne touche un trait, aucune négative) ; énoncés sans vert ;
données absentes du cours, des exercices et de la fiche.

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


def D(t):
    """Décimal écrit à la française → rationnel exact."""
    return sp.Rational(t.replace(",", "."))


def sol(rel, dom=RE):
    return sp.solveset(rel, x, dom)


def proche(a, b, e=1e-9):
    return abs(float(a) - float(b)) < e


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
cours = (dossier / "cours_217.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_141.txt").read_text(encoding="utf-8")
tout = cours + exos + fiche
romains = ("I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X")
V.ok(all(f"## {r}. {p}" in cours for r, p in zip(romains, V.QUIZ["parties"])) and "## XI." not in cours,
     "parties = titres du cours (I à X)")
QZ = V.QUIZ["quiz"][:3]
V.ok([b["parties"] for b in QZ] == [V.QUIZ["parties"][0:3], V.QUIZ["parties"][3:6], V.QUIZ["parties"][6:10]],
     "les trois quiz se partagent les dix parties (3 + 3 + 4)")
V.ok(all({q["partie"] for q in b["questions"]} == set(b["parties"]) for b in QZ), "chaque partie d'un quiz a au moins une question")
for b in QZ:
    types = [q["type"] for q in b["questions"]]
    V.ok(len(types) == 5 and {"qcm", "vf", "saisie", "multi"} <= set(types) and ({"associer", "ordre"} & set(types)),
         f"« {b['titre']} » : 5 questions, qcm, vf, saisie, multi et associer ou ordre")
    niv = [q["niveau"][0] for q in b["questions"]]
    V.ok(niv == sorted(niv, key="DEA".index) and set(niv) == set("DEA"), f"« {b['titre']} » : Découverte → Entraînement → Approfondissement")
V.ok({q["type"] for q in V.QUESTIONS} == {"qcm", "vf", "saisie", "associer", "multi", "ordre"}, "les six types de question sont présents")
V.ok(set(EXO["parties"]) <= set(V.QUIZ["parties"]) and len(EXO["parties"]) == 8, "l'épreuve porte sur huit parties du cours")
V.ok(sorted(q["partie"] for q in EXO["questions"]) == sorted(EXO["parties"]), "l'épreuve a une question dans chacune de ses huit parties")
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
DONNEES = ["-3x + 5", "(-1{,}7)^2", "(-1{,}3)^2", "-0{,}8", "0{,}81", "\\frac{1}{x} > 5", "\\frac{1}{-5}",
           "\\frac{1}{x} \\le -2", "\\lvert x \\rvert = 3{,}2", "\\sqrt{x} = 3{,}5", "12{,}25", "\\lvert x - 9 \\rvert \\le 2{,}4",
           "-1{,}331", "\\sqrt{x} < 0{,}8", "\\sqrt{5{,}02}", "\\sqrt{5{,}2}", "\\sqrt{x} = -0{,}8", "x = 0{,}6",
           "-2{,}6", "-2{,}4", "\\sqrt{11}", "x**2 < 11", "\\sqrt{7{,}1}", "\\sqrt{7{,}3}", "\\frac{1}{0{,}7}",
           "\\frac{1}{0{,}9}", "(-1{,}8)^2", "(-1{,}6)^2", "(-0{,}7)^3", "(-0{,}6)^3", "x^2 \\ge 12{,}25",
           "\\lvert x \\rvert < 6", "\\frac{1}{x} \\ge 4", "4a + 1", "\\lvert a - 2 \\rvert \\le 0{,}05", "6{,}25",
           "0{,}343", "0{,}8", "a**2 < 6", "1{,}728", "9{,}20", "2{,}08"]
absentes = [d for d in DONNEES if norm(d) not in norm(enonces)]
V.ok(not absentes, f"les {len(DONNEES)} données contrôlées figurent bien dans les énoncés {absentes}")
reprises = [d for d in DONNEES if norm(d) in norm(tout)]
V.ok(not reprises, f"aucune des {len(DONNEES)} données des énoncés n'est reprise des sources {reprises}")
for mot in ("boîte", "arête", "carton", "contrôle de qualité"):
    V.ok(mot not in tout.lower(), f"« {mot} » absent du cours, des exercices et de la fiche")

# --- figures d'énoncé : ni vert ni réponse
for nom in ("a1_enonce", "ex_enonce"):
    V.ok("otGreen" not in FIG[nom] and "otOrange" not in FIG[nom], f"{nom} : énoncé sans vert ni orange")
V.ok(not any(s in FIG["a1_enonce"] for s in ("+2", "-6", "p =", "(0\\,;5)", "-3x")), "a1_enonce : ni coordonnées, ni escalier, ni expression")
textes = re.findall(r"\] at \([-0-9.,]+\) \{(.*)\};", FIG["ex_enonce"])
V.ok(len(textes) == 5 and not any(re.search(r"[0-9]", t.replace("^2", "").replace("^3", "")) for t in textes),
     "ex_enonce : aucune valeur numérique (données seulement)")
V.ok(FIG["ex_enonce"].count("dash pattern") == 3, "ex_enonce : les trois arêtes cachées du cube en pointillés")


# --- graduations : recalcul indépendant (O et les graduations ne touchent aucun trait de la figure)
def etiquettes_axes(code):
    return re.findall(r"legG,fill=white,anchor=([a-z ]+)\] at \(([-0-9.]+),([-0-9.]+)\) \{(\$[^$]*\$)\}", code)


def segments(code):
    segs = []
    for st, chemin in re.findall(r"\\draw\[([^\]]*)\] ((?:\([-0-9.]+,[-0-9.]+\)(?: -- )?)+);", code):
        if not re.match(r"(otNavy|otGreenDark|otOrange|otRed|otMuted)", st):
            continue
        pts = [(float(a), float(b)) for a, b in re.findall(r"\(([-0-9.]+),([-0-9.]+)\)", chemin)]
        segs += list(zip(pts, pts[1:]))
    return segs


graduees = [n for n, c in FIG.items() if "Stealth[length=1.6mm]" in c]
probleme, negatives = [], []
for nom in graduees:
    code = FIG[nom]
    sg = segments(code)
    for anc, sx, sy, t in etiquettes_axes(code):
        w = 0.38 if t == "$O$" else FM._largeur(t)[0]
        b = FM._boite(float(sx), float(sy), w, 0.36, anc)
        if any(FM._coupe(p, q, b, 0.03) for p, q in sg):
            probleme.append((nom, t))
        if t.startswith("$-"):
            negatives.append((nom, t))
V.ok(len(graduees) == 15 and not probleme, f"{len(graduees)} repères : O et les graduations ne touchent aucun trait {probleme}")
V.ok(not negatives, f"aucune graduation négative (le signe − se confondrait avec une ligne du quadrillage) {negatives}")


def libelle(nom, v):
    return FM.nb(v) in FIG[nom]


# ================================================================ quiz 1
V.titre("Quiz 1 : fonctions affines, carré et inverse")
fa = sp.interpolate([(0, 5), (2, -1)], x)
V.ok(sp.expand(fa) == -3 * x + 5, "a1 : la droite par (0 ; 5) et (2 ; −1) est y = −3x + 5")
V.cle(Q["a1"], [sp.expand(e - fa) == 0 for e in (-3 * x + 5, 5 * x - 3, 3 * x + 5, -x / 3 + 5)])
V.ok(POINTS["a1"] == {"p": 5, "f2": -1, "m": -3} and all(FM.fA1(t) == fa.subs(x, t) for t in (-3, 0, 2, 5)),
     "a1_enonce : la droite tracée est y = −3x + 5 (points (0 ; 5) et (2 ; −1) marqués)")
V.ok(R(2, -6) == R(-1, 3), "a1 : distracteur −1/3 (Δx/Δy)")

V.vf(Q["a2"], D("-1,7") ** 2 < D("-1,3") ** 2)
V.ok(D("-1,7") ** 2 == D("2,89") and D("-1,3") ** 2 == D("1,69"), "a2 : (−1,7)² = 2,89 et (−1,3)² = 1,69")
V.ok(all(proche(a, b) for a, b in zip(POINTS["a2"]["carres"], (2.89, 1.69))) and libelle("a2_corrige", 2.89)
     and libelle("a2_corrige", 1.69), "a2_corrige : points et valeurs tracés")

s3 = sol(sp.Eq(1 / x, D("-0,8")))
V.ok(s3 == sp.FiniteSet(R(-5, 4)), "a3 : 1/x = −0,8 ⟺ x = −5/4")
V.saisies(Q["a3"], R(-5, 4), 0)
V.ok(proche(POINTS["a3"]["x"], -1.25) and libelle("a3_corrige", -1.25), "a3_corrige : M(−1,25 ; −0,8) tracé")

k4 = D("0,81")
S4 = [sol(sp.Eq(x ** 2, k4)), sol(sp.Eq(x ** 2, -k4)), sol(x ** 2 <= k4), sol(x ** 2 > k4)]
V.ok(S4 == [sp.FiniteSet(R(-9, 10), R(9, 10)), sp.EmptySet, I(R(-9, 10), R(9, 10)),
            sp.Union(I.open(-oo, R(-9, 10)), I.open(R(9, 10), oo))], "a4 : ensembles de solutions recalculés")
V.ok(Q["a4"]["gauche"] == ["$x^2 = 0{,}81$", "$x^2 = -0{,}81$", "$x^2 \\le 0{,}81$", "$x^2 \\gt 0{,}81$"]
     and Q["a4"]["droite"][1] == "aucune solution" and "[-0{,}9\\,;0{,}9]" in Q["a4"]["droite"][2], "a4 : paires dans l'ordre")
V.ok(proche(POINTS["a4"]["x"], 0.9) and libelle("a4_corrige", -0.9), "a4_corrige : points (±0,9 ; 0,81)")

V.cle(Q["a5"], [sol(1 / x > 5) == I.open(0, R(1, 5)), R(1, -5) < R(1, -2), sol(sp.Eq(1 / x, 0)) == sp.FiniteSet(0),
                sp.simplify(1 / (-x) + 1 / x) == 0, sol(1 / x <= -2) == I(R(-1, 2), oo)])
V.ok(sol(1 / x <= -2) == I.Ropen(R(-1, 2), 0), "a5 : 1/x ≤ −2 ⟺ x ∈ [−0,5 ; 0[")
V.ok(proche(POINTS["a5"]["x"], 0.2) and libelle("a5_corrige", 0.2), "a5_corrige : intersection (0,2 ; 5)")

# ================================================================ quiz 2
V.titre("Quiz 2 : valeur absolue, racine carrée et cube")
s1 = sol(sp.Eq(sp.Abs(x), D("3,2")))
V.cle(Q["b1"], [s1 == sp.FiniteSet(-D("3,2"), D("3,2")), s1 == sp.FiniteSet(D("3,2")), s1 == sp.FiniteSet(-D("3,2")),
                s1 == sp.EmptySet])
V.ok(proche(POINTS["b1"]["x"], 3.2) and libelle("b1_corrige", -3.2), "b1_corrige : points (±3,2 ; 3,2)")

V.vf(Q["b2"], sol(sp.Eq(sp.sqrt(x), D("3,5"))) == sp.FiniteSet(D("12,25")))
V.ok(proche(POINTS["b2"]["x"], 12.25) and libelle("b2_corrige", 12.25), "b2_corrige : point (12,25 ; 3,5)")

s3b = sol(sp.Abs(x - 9) <= D("2,4"))
V.ok(s3b == I(D("6,6"), D("11,4")), "b3 : |x − 9| ≤ 2,4 ⟺ 6,6 ≤ x ≤ 11,4")
V.saisies(Q["b3"], D("11,4"), 0)
V.ok(all(proche(a, b) for a, b in zip(POINTS["b3"]["bornes"], (6.6, 11.4))), "b3_corrige : bornes 6,6 et 11,4")

V.ok(D("-1,1") ** 3 == D("-1,331") and sol(x ** 3 > D("-1,331")) == I.open(D("-1,1"), oo), "b4 : (−1,1)³ = −1,331 ; S = ]−1,1 ; +∞[")
et4 = Q["b4"]["etapes"]
V.ok("remarque" in et4[0] and "s'écrit" in et4[1] and "croissante" in et4[2] and "Donc" in et4[3] and et4[4].startswith("$S ="),
     "b4 : étapes dans l'ordre du raisonnement")
V.ok(proche(POINTS["b4"]["x"], -1.1) and libelle("b4_corrige", -1.1), "b4_corrige : point (−1,1 ; −1,331) et solutions")

V.cle(Q["b5"], [sol(sp.sqrt(x) < D("0,8")) == I.Ropen(0, D("0,64")), sp.sqrt(D("5,02")) < sp.sqrt(D("5,2")),
                sol(sp.Eq(sp.sqrt(x), D("-0,8"))) == sp.FiniteSet(D("0,64")),
                sp.sqrt(D("0,16")) <= D("0,16"), False])
V.ok(sp.sqrt(D("0,16")) == D("0,4"), "b5 : contre-exemple √0,16 = 0,4 > 0,16")
V.ok(proche(POINTS["b5"]["x"], 0.64) and libelle("b5_corrige", 0.64), "b5_corrige : point (0,64 ; 0,8)")

# ================================================================ quiz 3
V.titre("Quiz 3 : comparer, encadrer et les réflexes")
t = D("0,6")
V.cle(Q["c1"], [t ** 3 < t ** 2 < t, t < t ** 2 < t ** 3, t ** 2 < t < t ** 3, t < t ** 3 < t ** 2])
V.ok(all(proche(a, b) for a, b in zip(POINTS["c1"]["valeurs"], (0.216, 0.36, 0.6))) and libelle("c1_corrige", 0.216),
     "c1_corrige : 0,216 < 0,36 < 0,6")

V.vf(Q["c2"], 1 / D("-2,6") < 1 / D("-2,4"))
V.ok(round(float(1 / D("-2,6")), 3) == -0.385 and round(float(1 / D("-2,4")), 3) == -0.417, "c2 : ≈ −0,385 et ≈ −0,417")


def execute(code):
    env, sortie = {}, io.StringIO()
    with contextlib.redirect_stdout(sortie):
        exec(code, env)
    return env, sortie.getvalue().strip()


env3, _ = execute(blocs[0])
V.ok(round(env3["x"], 1) == 3.4 and FM.balayage(3, 11)[-1] == env3["x"], "c3 : le programme s'arrête à x ≈ 3,4 (exécuté)")
V.saisies(Q["c3"], D("3,4"), 0)
V.ok([round(v, 1) for v in POINTS["c3"]["vus"]] == [3, 3.1, 3.2, 3.3, 3.4] and D("3,3") ** 2 < 11 < D("3,4") ** 2,
     "c3_corrige : tableau des tours (3,3² = 10,89 < 11 ≤ 11,56 = 3,4²)")

C4 = [(sp.sqrt(x), "7,1", "7,3", I(0, oo), "<"), (1 / x, "0,7", "0,9", I.open(0, oo), ">"),
      (x ** 2, "-1,8", "-1,6", I(-oo, 0), ">"), (x ** 3, "-0,7", "-0,6", RE, "<")]
ok4 = True
for fn, a, b, dom, signe in C4:
    a, b = D(a), D(b)
    der = sp.diff(fn, x)
    croissante = sp.solveset(der < 0, x, dom) == sp.EmptySet
    decroissante = sp.solveset(der > 0, x, dom) == sp.EmptySet
    fa_, fb_ = fn.subs(x, a), fn.subs(x, b)
    ok4 &= a < b and a in dom and b in dom and ((croissante and fa_ < fb_ and signe == "<")
                                               or (decroissante and fa_ > fb_ and signe == ">"))
V.ok(ok4, "c4 : chaque comparaison est juste et justifiée par le sens de variation sur le bon intervalle")
V.ok(["décroissante" not in d for d in Q["c4"]["droite"]] == [True, False, False, True]
     and "racine" in Q["c4"]["droite"][0] and "inverse" in Q["c4"]["droite"][1] and "carré" in Q["c4"]["droite"][2]
     and "cube" in Q["c4"]["droite"][3], "c4 : paires dans l'ordre")
V.ok(POINTS["c4"] == [True, True, True, True], "c4_corrige : tableau conforme")

V.cle(Q["c5"], [sol(x ** 2 >= D("12,25")) == I(D("3,5"), oo), sol(sp.Abs(x) < 6) == I.open(-6, 6), True,
                sol(1 / x >= 4) == I(-oo, R(1, 4)), sol(x ** 2 >= x, I(0, 1)) == I(0, 1)])
V.ok(sol(1 / x >= 4) == I.Lopen(0, R(1, 4)) and sol(x ** 2 >= D("12,25")) == sp.Union(I(-oo, D("-3,5")), I(D("3,5"), oo)),
     "c5 : 1/x ≥ 4 ⟺ x ∈ ]0 ; 0,25] ; x² ≥ 12,25 en deux morceaux")
V.ok(POINTS["c5"] == [False, True, True, False, False], "c5_corrige : verdicts du tableau")

# ================================================================ épreuve
V.titre("Épreuve : les boîtes cubiques")
P = 4 * x + 1
dom = I.open(0, oo)
V.ok(sol(P > 13, dom) == I.open(3, oo), "x1 : 4a + 1 > 13 ⟺ a > 3")
V.cle(Q["x1"], [sol(P > 13, dom) == s for s in (I.open(3, oo), I.open(0, 3), I.open(D("3,5"), oo), I.open(12, oo))])
V.ok(R(13 + 1, 4) == D("3,5"), "x1 : distracteur 3,5 ((13 + 1)/4)")
V.ok(proche(POINTS["x1"]["x"], 3) and FM.prix(3) == 13, "x1_corrige : P(3) = 13 tracé")

V.vf(Q["x2"], sol(sp.Eq(x ** 2, D("6,25")), dom) == sp.FiniteSet(D("2,5")))
V.ok(proche(POINTS["x2"]["x"], 2.5), "x2_corrige : point (2,5 ; 6,25)")

V.ok(sol(sp.Eq(x ** 3, D("0,343"))) == sp.FiniteSet(D("0,7")), "x3 : a³ = 0,343 ⟺ a = 0,7 (une seule solution réelle)")
V.saisies(Q["x3"], D("0,7"), 0)
V.ok(proche(POINTS["x3"]["x"], 0.7), "x3_corrige : point (0,7 ; 0,343)")

V.vf(Q["x4"], D("0,8") ** 3 > D("0,8") ** 2)
V.ok(D("0,8") ** 3 == D("0,512") and D("0,8") ** 2 == D("0,64") and sp.factor(x ** 3 - x ** 2) == x ** 2 * (x - 1),
     "x4 : 0,512 < 0,64 ; a³ − a² = a²(a − 1)")
V.ok(proche(POINTS["x4"]["a2"], 0.64) and proche(POINTS["x4"]["a3"], 0.512) and POINTS["x4"]["inter"] == (1, 1),
     "x4_corrige : points (0,8 ; 0,64), (0,8 ; 0,512) et (1 ; 1)")

s5 = sol(sp.Abs(x - 2) <= D("0,05"))
V.ok(s5 == I(D("1,95"), D("2,05")), "x5 : |a − 2| ≤ 0,05 ⟺ 1,95 ≤ a ≤ 2,05")
V.saisies(Q["x5"], D("1,95"), 0)
V.ok(all(proche(a, b) for a, b in zip(POINTS["x5"]["bornes"], (1.95, 2.05))), "x5_corrige : intervalle [1,95 ; 2,05]")

V.ok(D("1,95") ** 2 == D("3,8025") and D("2,05") ** 2 == D("4,2025"), "x6 : 1,95² = 3,8025 et 2,05² = 4,2025")
V.ok(sp.imageset(sp.Lambda(x, x ** 2), s5) == I(D("3,8025"), D("4,2025")), "x6 : image de [1,95 ; 2,05] par le carré")
et6 = Q["x6"]["etapes"]
V.ok("1{,}95 \\le a" in et6[0] and "croissante" in et6[1] and "conserve" in et6[2] and "3{,}8025" in et6[3],
     "x6 : étapes dans l'ordre du raisonnement")
V.ok(all(proche(a, b) for a, b in zip(POINTS["x6"]["carres"], (3.8025, 4.2025))), "x6_corrige : flèches vers 3,8025 et 4,2025")

env7, sortie7 = execute(blocs[1])
V.ok(sortie7 == "2.4 2.5", f"x7 : le programme affiche « {sortie7} » (exécuté)")
V.cle(Q["x7"], [sortie7 == s for s in ("2.4 2.5", "2.5 2.6", "2.3 2.4", "2.44 2.45")])
V.ok(D("2,4") ** 2 < 6 <= D("2,5") ** 2 and [round(v, 1) for v in POINTS["x7"]["vus"]] == [2, 2.1, 2.2, 2.3, 2.4, 2.5],
     "x7_corrige : tableau des tours (2,4² = 5,76 < 6 ≤ 6,25)")

V.cle(Q["x8"], [sol(sp.Eq(x ** 3, D("1,728"))) == sp.FiniteSet(D("1,2")),
                P.subs(x, D("2,05")) <= D("9,20") and sp.diff(P, x) > 0,
                sp.expand((2 * x) ** 3) == 2 * x ** 3,
                sol(sp.Eq(x ** 2, 4), dom) == sp.FiniteSet(-2, 2),
                abs(D("2,08") - 2) <= D("0,05")])
V.ok(POINTS["x8"] == [True, True, False, False, False], "x8_corrige : verdicts du tableau")

V.fin()
