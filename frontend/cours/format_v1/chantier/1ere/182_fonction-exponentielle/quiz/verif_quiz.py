# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Fonction exponentielle » (notion 182).

Toutes les réponses refaites par le calcul formel (sympy) : contre-exemple 3e^x, méthode d'Euler (h = 0,4),
règles de calcul, suite 3e^{−0,4n}, signe de e^x, approximation e^h ≈ 1 + h, équation et inéquation,
signe de (3 − x)e^{2x}, quotient e^6/e^2, dérivée de 4e^{−0,5t}, courbes e^{±kt}, taux e^{0,15} − 1, voiture ;
épreuve du médicament (dérivées, variations, maximum, équation produit, programme exécuté, seuil, valeurs exactes).
Distracteurs reproduits, nombres des corrigés recalculés, figures relues (POINTS = calcul), énoncés sans vert,
lignes de code ≤ 38 caractères (téléphone), données absentes du cours, des exercices et de la fiche.

    python verif_quiz.py
"""
import contextlib
import io
import math
import re
import sys
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif, lire, t, x  # noqa: E402

V = Verif(__file__)
Q, FIG, FM = V.Q, V.FIG, V.FIGM
POINTS = FM.POINTS
R = sp.S.Reals
d = sp.diff
ex = sp.exp


def proche(u, v, tol=1e-9):
    return abs(float(u) - float(v)) <= tol


def tex(s):
    r"""Expression d'un choix écrit en LaTeX ($t \mapsto -0{,}5\,e^{-0{,}5t}$, $16{,}2\,\%$, $10\,e^{-1}$…)."""
    s = s.strip("$").replace(r"t \mapsto", "").replace("{,}", ".").replace(r"\,", "").replace(r"\%", "")
    s = re.sub(r"e\^\{([^{}]*)\}", r"e^(\1)", s)
    return lire(s.strip())


def egal(a, b, var=t):
    return V.egal_num(a, b, var=var, pts=(0.3, 1.1, 2.0, 3.7, 6.2))


# ================================================================ structure
V.titre("Structure")
V.structure()
V.ok(all("::: resultat" in q["explication"] for q in V.QUESTIONS), "chaque question a un résultat")
V.ok(all("::: attention Erreur fréquente" in q["explication"] for q in V.QUESTIONS),
     "chaque question signale une erreur fréquente")
V.ok(all(re.search(r"^1\. \*\*", q["explication"]) and "\n2. **" in q["explication"] for q in V.QUESTIONS),
     "chaque corrigé est rédigé en étapes numérotées")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_170.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_79.txt").read_text(encoding="utf-8")
V.ok(all(f"## {r}. {p}" in cours for r, p in zip(("I", "II", "III", "IV", "V", "VI", "VII", "VIII"), V.QUIZ["parties"])),
     "parties = titres du cours")
for mot in ("1{,}4", "e^{-0{,}4", "e^{-0{,}04}", "e^{3x+1}", "e^{x+5}", "(3 - x)", "4e^{-0{,}5", "0{,}4t", "800",
            "truite", r"24\,000", "voiture", "0{,}15", "e^{-x+1}", "e^{x-4}", "e^{3x+4}", "e^{5-x}", "e^{x-5}",
            "5t\\,e^{-0{,}5t}"):
    V.ok(mot not in cours and mot not in exos and mot not in fiche, f"donnée « {mot} » absente du cours, des exercices et de la fiche")
VERTS_STYLES = ("legV", "otGreen", "guideV", "tanV", "courbeV", "borneF", "\\sol{", "celV", "flV")
for q in V.QUESTIONS:
    if q.get("figure"):
        V.ok(not any(m in FIG[q["figure"]] for m in VERTS_STYLES), f"{q['id']} : figure « {q['figure']} » sans aucun style vert")
V.ok(not any(m in FIG["ex_enonce"] for m in VERTS_STYLES), "épreuve : figure du contexte sans aucun style vert")
V.ok(all("figure_corrige" not in q or "otGreenDark" in FIG[q["figure_corrige"]] for q in V.QUESTIONS),
     "chaque figure de corrigé porte la réponse en vert")
avec = [q["id"] for q in V.QUESTIONS if q.get("figure_corrige")]
V.ok(len(avec) >= 17, f"schémas dans {len(avec)} corrigés (sans schéma : calculs purs a3, a5, b3, c1, x2, x8)")
V.ok(all(q.get("figure") for q in V.QUESTIONS if "(figure)" in q["enonce"]), "énoncés qui citent une figure : figure fournie")

# ================================================================ quiz 1
V.titre("Quiz 1 : définition, Euler, calculs")
g = 3 * ex(x)
V.ok(egal(d(g, x), g, x) and g.subs(x, 0) == 3 and POINTS["a1"] == {"g0": 3.0, "f0": 1.0},
     "a1 : 3e^x vérifie f' = f mais vaut 3 en 0 ; figure")
V.vf(Q["a1"], False)

h = sp.Rational(2, 5)
eu = [(1 + h) ** j for j in range(4)]
V.ok(eu[3] == sp.Rational(343, 125) and 3 * h == sp.Rational(6, 5), "a2 : 3 pas de 0,4 jusqu'à 1,2 ; y3 = 1,4³ = 2,744")
V.saisies(Q["a2"], sp.Rational(343, 125))
V.ok([sp.Rational(196, 100), sp.Rational(38416, 10000), sp.Rational(42, 10)] == [eu[2], (1 + h) ** 4, 3 * (1 + h)]
     and proche(math.exp(1.2), 3.3201, 5e-5), "a2 : distracteurs 1,96 (2 pas), 3,8416 (4 pas), 4,2 (somme) ; e^{1,2} ≈ 3,32")
V.ok(all(proche(a, float(j * h)) and proche(b, float(eu[j])) for j, (a, b) in enumerate(POINTS["a2"]["euler"]))
     and all(float(eu[j]) < math.exp(float(j * h)) for j in (1, 2, 3)), "a2 : figure (points d'Euler sous la courbe)")

G3 = [ex(3 * x) * ex(-x + 1), ex(4 * x) / ex(x - 4), ex(-x) ** 4, 1 / ex(5 - x)]
D3 = [tex(s.replace("x", "t")).subs(t, x) for s in Q["a3"]["droite"]]
V.ok(all(sp.simplify(G3[i] / D3[i]) == 1 for i in range(4)), "a3 : les 4 paires sont justes (calcul formel)")
V.ok(not any(sp.simplify(G3[i] / D3[j]) == 1 for i in range(4) for j in range(4) if i != j), "a3 : aucune autre paire possible")
V.ok(r"\dfrac{e^{4x}}{e^{x-4}}" in Q["a3"]["gauche"][1] and r"\dfrac{1}{e^{5-x}}" in Q["a3"]["gauche"][3],
     "a3 : expressions de gauche = celles du calcul")
V.ok(not egal(ex(4 * x) / ex(x - 4), ex(3 * x - 4), x), "a3 : l'erreur 3x − 4 (parenthèses) est bien fausse")

u = 3 * ex(-sp.Rational(2, 5) * n) if (n := sp.Symbol("n", integer=True, nonnegative=True)) else None
q4 = sp.simplify(u.subs(n, n + 1) / u)
V.ok(q4 == ex(-sp.Rational(2, 5)) and proche(sp.N(q4), 0.670, 5e-4), "a4 : raison e^{−0,4} ≈ 0,670")
diff_const = sp.simplify(u.subs(n, n + 1) - u - (u.subs(n, 1) - u.subs(n, 0))) == 0
V.cle(Q["a4"], [q4 == ex(-sp.Rational(2, 5)) and q4 < 1, q4 == -sp.Rational(2, 5), diff_const,
                q4 == ex(-sp.Rational(2, 5)) and q4 > 1])
V.ok(all(proche(v, 3 * math.exp(-0.4 * j)) for j, v in POINTS["a4"]["u"]) and proche(POINTS["a4"]["q"], math.exp(-0.4)),
     "a4 : figure")

ver5 = [egal(ex(x + 1), sp.E * ex(x), x), egal(ex(2 * x), 2 * ex(x), x), egal(ex(x) ** 3, ex(3 * x), x),
        egal(ex(x) + ex(x), ex(2 * x), x), egal(ex(-x) * ex(x + 2), sp.E ** 2, x)]
V.cle(Q["a5"], ver5)

# ================================================================ quiz 2
V.titre("Quiz 2 : courbe, équations et inéquations")
V.ok(sp.solveset(sp.Eq(ex(x), 0), x, R) == sp.S.EmptySet and proche(math.exp(-30), 9.36e-14, 1e-15),
     "b1 : e^x = 0 sans solution ; e^{−30} ≈ 9 × 10⁻¹⁴")
V.vf(Q["b1"], False)
V.ok(all(proche(a, b) for a, b in zip(POINTS["b1"]["v"], (math.exp(-1), math.exp(-2), math.exp(-3))))
     and [round(math.exp(-j), 2) for j in (1, 2, 3)] == [0.37, 0.14, 0.05], "b1 : figure (e^{−1} ≈ 0,37 ; e^{−2} ≈ 0,14 ; e^{−3} ≈ 0,05)")

tg = 1 + x
V.ok(tg.subs(x, 0) == 1 and d(ex(x), x).subs(x, 0) == 1, "b2 : tangente en 0 : y = x + 1")
approx = tg.subs(x, -sp.Rational(4, 100))
V.cle(Q["b2"], [proche(tex(c), approx) for c in Q["b2"]["choix"]])
V.ok(proche(math.exp(-0.04), 0.9608, 5e-5) and POINTS["b2"]["approx"] == 0.96, "b2 : calculatrice 0,9608 ; figure")
V.ok(all(proche(tex(c), v) for c, v in zip(Q["b2"]["choix"][1:], (1.04, 1, -0.04))),
     "b2 : distracteurs signe perdu, e^0, exposant seul")

V.ok(sp.solveset(sp.Eq(ex(3 * x + 1) * ex(x), ex(9)), x, R) == sp.FiniteSet(2), "b3 : S = {2}")
V.saisies(Q["b3"], 2)
V.ok(sp.solveset(sp.Eq(3 * x + 1, 9), x, R) == sp.FiniteSet(sp.Rational(8, 3)), "b3 : l'erreur « oublier e^x » donne 8/3")

V.ok(sp.solveset(ex(x + 5) / ex(2 * x) > 1, x, R) == sp.Interval.open(-sp.oo, 5), "b4 : S = ]−∞ ; 5[")
V.ok(r"5[" in Q["b4"]["etapes"][-1] and "-x + 5 > 0" in Q["b4"]["etapes"][2], "b4 : étapes cohérentes")

fb = (3 - x) * ex(2 * x)
ver_b5 = [sp.solveset(sp.Eq(fb, 0), x, R) == sp.FiniteSet(3), sp.solveset(fb > 0, x, R) == sp.Interval.open(-sp.oo, 3),
          fb.subs(x, 4) > 0 and fb.subs(x, -5) > 0, fb.subs(x, -1) > 0, sp.solveset(sp.Eq(ex(2 * x), 0), x, R) == sp.FiniteSet(0)]
V.cle(Q["b5"], ver_b5)
V.ok(sp.simplify(fb.subs(x, -1) - 4 * ex(-2)) == 0 and proche(POINTS["b5"]["f_moins1"], 4 * math.exp(-2)), "b5 : f(−1) = 4e^{−2} ; figure")

# ================================================================ quiz 3
V.titre("Quiz 3 : fonctions e^{kt}, modèles")
V.vf(Q["c1"], sp.simplify(ex(6) / ex(2) - ex(3)) == 0)
V.ok(sp.simplify(ex(6) / ex(2) - ex(4)) == 0 and proche(math.exp(4), 54.6, 0.05) and proche(math.exp(3), 20.1, 0.05),
     "c1 : e^6/e^2 = e^4 ≈ 54,6 ; e^3 ≈ 20,1")

gc = 4 * ex(-t / 2)
V.ok(d(gc, t).subs(t, 0) == -2 and egal(d(gc, t), -2 * ex(-t / 2)), "c2 : g'(t) = −2e^{−0,5t}, g'(0) = −2")
V.saisies(Q["c2"], -2)
V.ok(POINTS["c2"] == {"g0": 4.0, "pente": -2}, "c2 : figure (tangente y = −2t + 4)")

kc = {}
for gch, drt in zip(Q["c3"]["gauche"], Q["c3"]["droite"]):
    kc[gch] = float(sp.log(tex(drt)).simplify().subs(t, 1))
V.ok(kc == {r"$\mathscr{C}_1$": -0.4, r"$\mathscr{C}_2$": 1.5, r"$\mathscr{C}_3$": -1.5, r"$\mathscr{C}_4$": 0.4}
     and POINTS["c3"] == kc, "c3 : chaque courbe de la figure est tracée avec le k de sa fonction")
V.ok(len(set(kc.values())) == 4 and all(abs(v) in (0.4, 1.5) for v in kc.values()), "c3 : quatre k distincts (±0,4, ±1,5)")

taux = math.exp(0.15) - 1
V.cle(Q["c4"], [abs(float(tex(c)) / 100 - taux) < 5e-4 for c in Q["c4"]["choix"]])
V.ok(proche(math.exp(0.15), 1.162, 5e-4) and [round(800 * math.exp(0.15 * j)) for j in range(1, 5)] == [929, 1080, 1255, 1458]
     and proche(POINTS["c4"]["q"], math.exp(0.15)), "c4 : × 1,162 ; valeurs de la figure 929, 1 080, 1 255, 1 458")

Vv = 24000 * ex(-t / 5)
t0 = sp.solveset(sp.Eq(Vv, 12000), t, R)
V.ok(t0 == sp.FiniteSet(5 * sp.log(2)) and proche(POINTS["c5"]["t0"], 5 * math.log(2)), "c5 : passage sous 12 000 € en t = 5 ln 2 ≈ 3,47")
ver_c5 = [sp.simplify(d(Vv, t) + Vv / 5) == 0 and Vv.subs(t, 0) > 0, proche(math.exp(-0.2), 0.8),
          round(24000 * math.exp(-1)) == 8829 and sp.simplify(Vv.subs(t, 5) - 24000 * ex(-1)) == 0,
          sp.simplify(d(Vv, t) + sp.Rational(1, 5) * Vv) == 0, 2 < 5 * math.log(2) <= 3]
V.cle(Q["c5"], ver_c5)
V.ok(round(24000 * math.exp(-0.6)) == 13171 and round(24000 * math.exp(-0.8)) == 10784 and proche(1 - math.exp(-0.2), 0.181, 5e-4)
     and proche(POINTS["c5"]["V3"], 24000 * math.exp(-0.6)) and proche(POINTS["c5"]["V4"], 24000 * math.exp(-0.8)),
     "c5 : V(3) ≈ 13 171 €, V(4) ≈ 10 784 €, baisse annuelle ≈ 18,1 % ; figure")

# ================================================================ épreuve
V.titre("Épreuve : le médicament C(t) = 5t e^{−0,5t}")
C = 5 * t * ex(-t / 2)
Cp = d(C, t)
I = sp.Interval(0, 10)
V.ok(egal(d(ex(-t / 2), t), -ex(-t / 2) / 2), "x1 : (e^{−0,5t})' = −0,5 e^{−0,5t}")
V.cle(Q["x1"], [egal(tex(c), d(ex(-t / 2), t)) for c in Q["x1"]["choix"]])
V.ok(POINTS["x1"]["pente"] == -0.5, "x1 : figure (tangente de pente −0,5)")

V.cle(Q["x2"], [egal(tex(c), Cp) for c in Q["x2"]["choix"]])
V.ok(egal(tex(Q["x2"]["choix"][2]), d(5 * t, t) * d(ex(-t / 2), t)), "x2 : distracteur « u'v' » reproduit")

V.ok(egal(Cp, (5 - sp.Rational(5, 2) * t) * ex(-t / 2)), "x3 : C'(t) = (5 − 2,5t)e^{−0,5t}")
V.ok(sp.solveset(Cp > 0, t, I) == sp.Interval.Ropen(0, 2) and sp.solveset(Cp < 0, t, I) == sp.Interval.Lopen(2, 10),
     "x3 : C croissante sur [0 ; 2], décroissante sur [2 ; 10]")
V.ok(proche(POINTS["x3"]["C2"], 10 / math.e) and POINTS["x3"]["C0"] == 0 and proche(POINTS["x3"]["C10"], 50 * math.exp(-5)),
     "x3 : tableau (0, 10e^{−1}, 50e^{−5})")

cmax = max(C.subs(t, v) for v in (0, 2, 10))
V.ok(cmax == 10 * ex(-1) and proche(sp.N(cmax), 3.6788, 5e-5), "x4 : maximum C(2) = 10/e ≈ 3,68")
V.ok(Q["x4"]["tolerance"] == 0.005, "x4 : tolérance au centième")
V.saisies(Q["x4"], cmax, tol=0.005)
V.ok(proche(POINTS["x4"]["max"], 10 / math.e), "x4 : figure")

V.ok(sp.solveset(sp.Eq(C, 0), t, I) == sp.FiniteSet(0) and proche(sp.N(C.subs(t, 10)), 0.337, 5e-4),
     "x5 : C(t) = 0 ⟺ t = 0 ; C(10) ≈ 0,34")
V.vf(Q["x5"], len(sp.solveset(sp.Eq(C, 0), t, I)) == 2)

code = re.search(r"```python\n(.*?)```", Q["x6"]["enonce"], re.S).group(1)
longues = [l for l in code.split("\n") if len(l) > 38]
V.ok(not longues, f"x6 : lignes de code ≤ 38 caractères (téléphone) {longues}")
sortie = io.StringIO()
with contextlib.redirect_stdout(sortie):
    exec(code, {})
V.ok(sortie.getvalue().strip() == "5.1" and POINTS["x6"]["affiche"] == 5.1, "x6 : le programme affiche 5.1 ; figure")
V.saisies(Q["x6"], sp.Rational(51, 10))
V.ok(round(float(C.subs(t, 5)), 3) == 2.052 and round(float(C.subs(t, sp.Rational(51, 10))), 3) == 1.991,
     "x6 : C(5) ≈ 2,052 ⩾ 2 et C(5,1) ≈ 1,991 < 2")

r1 = sp.nsolve(C - 2, t, 0.5)
r2 = sp.nsolve(C - 2, t, 5)
V.ok(proche(r1, 0.518, 5e-4) and proche(r2, 5.085, 5e-4) and proche(POINTS["x7"]["r1"], r1, 1e-6)
     and proche(POINTS["x7"]["r2"], r2, 1e-6), "x7 : C(t) = 2 pour t ≈ 0,52 et t ≈ 5,09 ; figure")
ver_x7 = [sp.solveset(C <= 0, t, sp.Interval.Lopen(0, 10)) == sp.S.EmptySet,
          all(C.subs(t, 2) > C.subs(t, v) for v in (0, 1, 3, 10)) and Cp.subs(t, 2) == 0,
          sp.simplify(C.subs(t, 4) - C.subs(t, 1)) == 0,
          C.subs(t, 0) == 0 and Cp.subs(t, 0) == 5,
          float(r2 - r1) > 5]
V.cle(Q["x7"], ver_x7)
V.ok(proche(r2 - r1, 4.57, 0.01) and round(float(C.subs(t, 1)), 2) == 3.03 and round(float(C.subs(t, 4)), 2) == 2.71,
     "x7 : durée ≈ 4,6 h ; C(1) ≈ 3,03 ; C(4) ≈ 2,71")

vals = {r"$C(2)$": C.subs(t, 2), r"$C'(0)$": Cp.subs(t, 0), r"$C(4)$": C.subs(t, 4), r"$C'(4)$": Cp.subs(t, 4)}
D8 = [tex(s) for s in Q["x8"]["droite"]]
G8 = [vals[s] for s in Q["x8"]["gauche"]]
V.ok(all(proche(sp.N(G8[i]), sp.N(D8[i])) for i in range(4)), "x8 : les 4 paires sont justes")
V.ok(not any(proche(sp.N(G8[i]), sp.N(D8[j])) for i in range(4) for j in range(4) if i != j), "x8 : aucune autre paire possible")

V.fin()
