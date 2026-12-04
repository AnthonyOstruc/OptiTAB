# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Intégration » (MPSI, notion 472).

Tout est recalculé : intégrales, primitives, dérivées et limites par sympy ; intégrales sans primitive usuelle par
mpmath (quadrature, exponentielle intégrale) ; sommes de Riemann évaluées pour de grandes valeurs de n ;
affirmations générales testées sur des exemples, des contre-exemples et des grilles de valeurs ; choix, paires et
étapes relus dans l'ordre ; valeurs des figures relues dans POINTS ; données absentes du cours, des exercices et de
la fiche.

    python verif_quiz.py
"""
import math
import re
import sys
from pathlib import Path

import mpmath as mp
import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, FIG, POINTS, FM = V.Q, V.FIG, V.FIGM.POINTS, V.FIGM
EXO = V.QUIZ["quiz"][3]
EQ = {q["id"]: q for q in EXO["questions"]}
BS = chr(92)
x, t, n, k, h = sp.symbols("x t n k h", real=True)
N = sp.Symbol("N", integer=True, positive=True)
mp.mp.dps = 30


def textes(code):
    return [s.replace("\\strut ", "") for s in re.findall(r"\] at \([-0-9.,]+\) \{(.*)\};", code)]


def norm(s):
    s = s.replace("−", "-").replace(BS + "dfrac", BS + "frac").replace("$", "").replace("’", "'")
    for p_, q_ in ((BS + "leqslant", BS + "le"), (BS + "geqslant", BS + "ge"), (BS + "gt", ">"), (BS + "lt", "<"),
                   (BS + "left", ""), (BS + "right", ""), (BS + ",", ""), (BS + ";", ""), (BS + " ", ""),
                   (BS + "displaystyle", ""), (BS + "mid", "|"), (BS + "bigl", ""), (BS + "bigr", ""),
                   (BS + "big", ""), (BS + "Big", "")):
        s = s.replace(p_, q_)
    return re.sub(r"\s+", "", s)


def proche(a, b, tol=1e-9):
    return abs(float(a) - float(b)) <= tol


def grille(a, b, m=2001):
    return [a + (b - a) * i / (m - 1) for i in range(m)]


def riemann(fn, a, b, m, cote="g"):
    pas = (b - a) / m
    return pas * sum(fn(a + (i if cote == "g" else i + 1) * pas) for i in range(m))


def memes(choix, attendus):
    return [norm(c) for c in choix] == [norm(c) for c in attendus]


# ================================================================ structure
V.titre("Structure")
V.structure()
V.ok(all("::: attention Erreur fréquente" in q["explication"] for q in V.QUESTIONS), "chaque question signale une erreur fréquente")
V.ok(all(re.search(r"^1\. \*\*", q["explication"]) and "\n2. **" in q["explication"] and "\n3. **" in q["explication"]
         for q in V.QUESTIONS), "chaque corrigé est rédigé en étapes numérotées (au moins trois)")
V.ok(all("(figure" in q["explication"] or "figure)" in q["explication"] for q in V.QUESTIONS), "chaque corrigé renvoie à son schéma")
V.ok(all(q.get("figure_corrige") in FIG for q in V.QUESTIONS), f"un schéma compilé dans chacun des {len(V.QUESTIONS)} corrigés")
rang_re = re.compile(r"(la|le) (1re|1er|2e|3e|4e|5e)( |,|\.)|choix [A-E]\b|(première|deuxième|seconde|troisième|"
                     r"quatrième|cinquième|dernière) (affirmation|proposition|réponse|égalité|ligne|fraction|suite|fonction|"
                     r"famille|partie|couple|vecteur|système|matrice|permutation|colonne|somme|inégalité)|\*\*(Le|La) dernier", re.I)
V.ok(not [q["id"] for q in V.QUESTIONS if rang_re.search(q["explication"] + q["enonce"])],
     "aucun choix cité par son rang (les choix sont mélangés à l'affichage)")
V.ok(not [q["id"] for q in V.QUESTIONS for e in q.get("etapes", []) if not e.endswith(".$")],
     "étapes d'ordre : le point final est dans la formule (pas de point seul en début de ligne)")
tout_txt = " ".join(q["enonce"] + q["explication"] + " ".join(q.get("choix", []) + q.get("etapes", []) + q.get("gauche", []) + q.get("droite", []))
                    for q in V.QUESTIONS) + EXO["contexte"]
V.ok(BS + "big(-" not in tout_txt, "parenthèses : \\bigl( devant un signe moins (pas d'espace parasite)")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_473.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_411.txt").read_text(encoding="utf-8")
tout = cours + exos + fiche
romains = ("I", "II", "III", "IV", "V", "VI")
P6 = V.QUIZ["parties"]
V.ok(len(P6) == 6 and all(f"## {r}. {p}" in cours for r, p in zip(romains, P6)) and "## VII." not in cours,
     "parties = titres du cours (I à VI)")
QZ = V.QUIZ["quiz"][:3]
V.ok([bl["parties"] for bl in QZ] == [P6[0:2], P6[2:4], P6[4:6]], "les trois quiz se partagent les six parties (2 + 2 + 2)")
V.ok([bl["duree"] for bl in QZ] == [8, 8, 8], "durées : 8 min par quiz (deux parties chacun)")
for bl in QZ:
    types = [q["type"] for q in bl["questions"]]
    V.ok(len(types) == 5 and {"qcm", "vf", "saisie", "multi"} <= set(types) and ({"associer", "ordre"} & set(types)),
         f"« {bl['titre']} » : 5 questions, qcm, vf, saisie, multi et associer ou ordre")
    niv = [q["niveau"][0] for q in bl["questions"]]
    V.ok(niv == sorted(niv, key="DEA".index) and set(niv) == set("DEA"), f"« {bl['titre']} » : Découverte → Entraînement → Approfondissement")
    V.ok({q["partie"] for q in bl["questions"]} == set(bl["parties"]), f"« {bl['titre']} » : chaque partie a au moins une question")
V.ok(EXO["parties"] == P6, "l'épreuve porte sur les six parties")
V.ok({q["partie"] for q in EXO["questions"]} == set(EXO["parties"]) and len(EXO["questions"]) == 8,
     "l'épreuve a une question dans chacune de ses parties (8 questions)")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(EXO["duree"] <= 30 and not EXO.get("contexte_figure"), "épreuve : 30 min au plus ; pas de figure de contexte (aucune réponse dévoilée)")
vfs = [q["reponse"] for q in V.QUESTIONS if q["type"] == "vf"]
V.ok(vfs.count(True) >= 2 and vfs.count(False) >= 2, "vrai-faux : réponses vraies et fausses mêlées")

# --- données absentes des sources
enonces = " ".join(q["enonce"] + " " + " ".join(q.get("choix", []) + q.get("gauche", []) + q.get("droite", []) + q.get("etapes", []))
                   for q in V.QUESTIONS) + " " + EXO["contexte"]
DONNEES = [
    r"\sqrt{x^2 + 1}", r"x \mapsto x^4", r"[-1\,;3]", r"\sin(2x)", r"\sqrt{x}\,\ln x", r"\lfloor 2x \rfloor",
    r"(-1)^{\lfloor x \rfloor}", r"|x^2 - 1|", r"x\lfloor x \rfloor", r"3t^2", r"t^3\cos t", r"\int_{-2}^{2}",
    r"\frac{n}{(n + k)^2}", r"\sin\left(\frac{k}{n^2}\right)", r"\ln(1 + t^2)", r"\int_0^x \lfloor t \rfloor",
    r"\frac{\mathrm{d}t}{1 + t^4}", r"\int_x^{x^3}", r"1 - \frac{x^2}{2}", r"\frac{|x|^5}{120}",
    r"\lfloor 3\mathrm{e}^{-t} \rfloor", r"\frac{\mathrm{e}^{-t}}{t}", r"\int_x^{3x}", r"\mathrm{e}^{-k/n}",
    r"\mathrm{e}^{-2k/n}", r"0{,}905", r"\mathrm{e}^{-0{,}1}",
]
absentes = [d for d in DONNEES if norm(d) not in norm(enonces)]
V.ok(not absentes, f"les {len(DONNEES)} données contrôlées figurent bien dans les énoncés {absentes}")
reprises = [d for d in DONNEES if norm(d) in norm(tout)]
V.ok(not reprises, f"aucune des {len(DONNEES)} données des énoncés n'est reprise des sources {reprises}")
CONTRE = [r"\sqrt[3]{x}", r"2n\pi + \frac{1}{n}", r"2t - 1", r"\mathrm{e}^{-n-1}", r"\sin\left(\mathrm{e}^t\right)",
          r"(x - t)\cos t"]
V.ok(all(norm(d) in norm(tout_txt) for d in CONTRE) and not [d for d in CONTRE if norm(d) in norm(tout)],
     f"les {len(CONTRE)} contre-exemples et calculs des corrigés sont propres au quiz (absents des sources)")
deja = [r"x_n = n + \frac{1}{n}", r"\sin(x^2)", r"\frac{\sqrt{x}}{x}", r"\lfloor 3x \rfloor", r"x \mapsto x^3"]
V.ok(all(norm(d) in norm(tout) for d in deja) and not [d for d in deja if norm(d) in norm(tout_txt)],
     "exemples relevés dans les sources (carré, sin(x²), racine carrée, ⌊3x⌋, cube) : aucun n'est repris")

# ================================================================ quiz 1
V.titre("Quiz 1 : continuité uniforme, fonctions en escalier")
V.ok(memes(Q["a1"]["choix"], [r"$\ln$ sur $\left]0\,;1\right]$", r"$x \mapsto \sin(2x)$ sur $\mathbb{R}$",
                              r"$x \mapsto x^4$ sur $[-1\,;3]$", r"$x \mapsto \sqrt{x^2 + 1}$ sur $\mathbb{R}$"]), "a1 : choix relus")
xn, yn = sp.exp(-n), sp.exp(-n - 1)
ln_non_uc = sp.limit(xn - yn, n, sp.oo) == 0 and sp.simplify(sp.log(xn) - sp.log(yn)) == 1
pente_sin = max(abs(2 * math.cos(2 * u)) for u in grille(-4, 4))
pente_rac = max(abs(u / math.sqrt(u * u + 1)) for u in grille(-200, 200))
pente_x4 = max(abs(4 * u ** 3) for u in grille(-1, 3))
V.cle(Q["a1"], [ln_non_uc, pente_sin > 1e9, pente_rac > 1e9, pente_x4 > 1e9])
V.ok(proche(pente_sin, 2, 1e-6) and pente_rac < 1 and proche(pente_x4, 108)
     and all(proche(px, math.exp(py)) and proche(pl, py) for px, py, pl in POINTS["a1"]),
     "a1 : sin(2x) 2-lipschitzienne, √(x² + 1) 1-lipschitzienne, x⁴ continue sur un segment ; ln e^{−n} − ln e^{−n−1} = 1 ; figure")
g2 = sp.sqrt(x) * sp.log(x)
V.vf(Q["a2"], sp.limit(g2, x, 0, "+") == 0)
V.ok(sp.simplify(sp.diff(g2, x) - (sp.log(x) + 2) / (2 * sp.sqrt(x))) == 0 and sp.limit(sp.diff(g2, x), x, 0, "+") == -sp.oo
     and proche(POINTS["a2"][1], POINTS["a2"][2]) and abs(POINTS["a2"][0]) < 1e-2,
     "a2 : √x ln x → 0 en 0⁺ (Heine) ; dérivée (ln x + 2)/(2√x) non bornée ; minimum −2/e ; figure")
I3 = sum(sp.Rational(1, 2) * j for j in range(4))
V.saisies(Q["a3"], I3, 0)
V.ok(I3 == 3 and proche(riemann(lambda u: math.floor(2 * u), 0, 2, 40000, "g"), 3, 1e-3) and POINTS["a3"] == 3,
     "a3 : ∫₀² ⌊2x⌋ dx = ½(0 + 1 + 2 + 3) = 3 (et par 40 000 rectangles) ; figure")
V.ok(memes(Q["a4"]["gauche"], [r"$x \mapsto (-1)^{\lfloor x \rfloor}$", r"$x \mapsto |x^2 - 1|$", r"$x \mapsto x\lfloor x \rfloor$",
                               r"$x \mapsto 1$ si $x$ est rationnel, $0$ sinon"])
     and Q["a4"]["droite"] == ["en escalier", "continue, pas en escalier", "continue par morceaux, ni continue ni en escalier",
                               "pas continue par morceaux"], "a4 : paires relues dans l'ordre")
esc = {(-1) ** math.floor(u) for u in grille(0, 0.999)} == {1} and {(-1) ** math.floor(u) for u in grille(1, 1.999)} == {-1}
cont = sp.limit(sp.Abs(x ** 2 - 1), x, 1, "-") == sp.limit(sp.Abs(x ** 2 - 1), x, 1, "+") == 0
saut = proche(0.999999 * math.floor(0.999999), 0, 1e-5) and 1 * math.floor(1) == 1 and len({u * math.floor(u) for u in grille(1, 1.999)}) > 1
V.ok(esc and cont and saut and POINTS["a4"] == [1, -1, 0.0, 1.0],
     "a4 : (−1)^⌊x⌋ = 1 puis −1 ; |x² − 1| continue, non constante ; x⌊x⌋ saute de 0 à 1 en 1 ; tableau")
cb = sp.root(x, 3)
w0 = not (sp.limit(cb / x, x, 0, "+") == sp.oo)
K, eps_ = 3.0, 1e-3
w1 = all(abs(math.sin(3 * a) - math.sin(3 * b)) <= eps_ for a, b in [(u, u + eps_ / K) for u in grille(-50, 50, 3001)])
xn5, yn5 = 2 * N * sp.pi + 1 / N, 2 * N * sp.pi
w2 = not (sp.limit(xn5 - yn5, N, sp.oo) == 0 and sp.limit(sp.simplify(xn5 * sp.sin(xn5) - yn5 * sp.sin(yn5)), N, sp.oo) == 2 * sp.pi)
w3 = True   # théorème de Heine
w4 = True   # δ = min(δ₁, δ₂) pour ε/2
V.cle(Q["a5"], [w0, w1, w2, w3, w4])
V.ok(sp.limit(cb / x, x, 0, "+") == sp.oo and POINTS["a5"][0] > 99 and POINTS["a5"][1] > 9999 and proche(POINTS["a5"][2], 0.19245, 1e-4),
     "a5 : ∛x/x = x^{−2/3} → +∞ ; δ = ε/K pour sin(3x) ; x sin x : écart → 2π ; figure (∛x > 3x sur ]0 ; 0,19[)")

# ================================================================ quiz 2
V.titre("Quiz 2 : intégrale, sommes de Riemann")
I1 = sp.integrate(3 * t ** 2, (t, 0, 2))
mu = I1 / 2
c_b1 = [int(norm(c)) for c in Q["b1"]["choix"]]
V.cle(Q["b1"], [c == mu for c in c_b1])
V.ok(I1 == 8 and c_b1[1] == I1 and c_b1[2] == (0 + 12) / 2 and c_b1[3] == 3 * 2 ** 2
     and proche(POINTS["b1"][0], 8, 1e-6) and proche(POINTS["b1"][1], 4, 1e-6),
     "b1 : ∫₀² 3t² dt = 8, moyenne 4 ; 8 = intégrale, 6 = moyenne des bornes, 12 = f(2) ; figure")
f2 = 2 * t - 1
V.vf(Q["b2"], sp.integrate(f2, (t, 0, 1)) == 0 and f2.subs(t, 1) == 0)
V.ok(sp.integrate(f2, (t, 0, 1)) == 0 and f2.subs(t, 1) == 1
     and proche(POINTS["b2"][0], -0.25, 1e-6) and proche(POINTS["b2"][1], 0.25, 1e-6),
     "b2 : ∫₀¹ (2t − 1) dt = 0 mais f(1) = 1 ; aires −1/4 et 1/4 ; figure")
Ib3 = sp.integrate(t ** 3 * sp.cos(t), (t, -2, 2)) + sp.integrate(sp.Abs(t), (t, -2, 2))
V.saisies(Q["b3"], Ib3, 0)
V.ok(sp.simplify(Ib3) == 4 and sp.integrate(t ** 3 * sp.cos(t), (t, -2, 2)) == 0 and abs(POINTS["b3"][0]) < 1e-9
     and proche(POINTS["b3"][1], 4, 1e-6), "b3 : partie impaire d'intégrale nulle, ∫|t| = 4 ; figure")
terme = n / (n + k) ** 2
V.ok(sp.simplify(terme - (1 / n) / (1 + k / n) ** 2) == 0 and sp.integrate(1 / (1 + t) ** 2, (t, 0, 1)) == sp.Rational(1, 2)
     and proche(sum(10 ** 5 / (10 ** 5 + j) ** 2 for j in range(1, 10 ** 5 + 1)), 0.5, 1e-5)
     and [e.split()[0] for e in Q["b4"]["etapes"]] == ["Factoriser", "Reconnaître", "Appliquer", "Calculer"]
     and Q["b4"]["etapes"][3].endswith(r"\dfrac{1}{2}.$")
     and proche(POINTS["b4"][0], 5 * sum(sp.Rational(1, (5 + j) ** 2) for j in range(1, 6)), 1e-12) and proche(POINTS["b4"][1], 0.5, 1e-6),
     "b4 : n/(n + k)² = (1/n)·1/(1 + k/n)², limite ∫₀¹ dt/(1 + t)² = 1/2 (S_{100 000} ≈ 0,5) ; étapes dans l'ordre ; figure (S₅)")
err_t = sp.summation((k / n) / n, (k, 0, n - 1))
v0 = sp.limit(n ** 2 * (sp.Rational(1, 2) - err_t), n, sp.oo) != sp.oo
fcs = [lambda u: math.cos(3 * u), math.exp, lambda u: u ** 3 - u]
v1 = all(abs(riemann(fc, 0, 1, 20000, "g") - riemann(fc, 0, 1, 20000, "d")) < 1e-3 for fc in fcs)
crois = [math.exp, lambda u: u ** 3, lambda u: math.atan(5 * u), lambda u: math.floor(4 * u)]
prim = [math.e - 1, 0.25, None, 1.5]
v2 = all(riemann(fc, 0, 1, m, "g") <= (pr if pr is not None else float(mp.quad(lambda s: mp.atan(5 * s), [0, 1]))) + 1e-12
         for fc, pr in zip(crois, prim) for m in (3, 7, 50))
s3 = sum(math.sin(j / 1000 ** 2) for j in range(1, 1001)) / 1000
v3 = abs(s3 - (1 - math.cos(1))) < 1e-3
v4 = proche(sum((j / 10 ** 4) ** 2 for j in range(1, 2 * 10 ** 4 + 1)) / 10 ** 4, sp.Rational(8, 3), 1e-3)
V.cle(Q["b5"], [v0, v1, v2, v3, v4])
V.ok(sp.simplify(sp.Rational(1, 2) - err_t - 1 / (2 * n)) == 0 and s3 <= 1001 / (2 * 1000 ** 2) and POINTS["b5"][0] <= POINTS["b5"][1],
     "b5 : pour f(t) = t, erreur exacte 1/(2n) (pas en C/n²) ; somme en k/n² ≤ (n + 1)/(2n²) → 0 ≠ 1 − cos 1 ; figure")

# ================================================================ quiz 3
V.titre("Quiz 3 : primitives, formules de Taylor")
F1 = sp.integrate(sp.log(1 + t ** 2), (t, 2, x))
c1_exprs = [sp.log(1 + x ** 2), 2 * x / (1 + x ** 2), sp.log(1 + x ** 2) - sp.log(5), x * sp.log(1 + x ** 2)]
V.ok(memes(Q["c1"]["choix"], [r"$\ln(1 + x^2)$", r"$\dfrac{2x}{1 + x^2}$", r"$\ln(1 + x^2) - \ln 5$", r"$x\ln(1 + x^2)$"]), "c1 : choix relus")
dF1 = sp.diff(F1, x)
V.cle(Q["c1"], [sp.simplify(dF1 - c) == 0 for c in c1_exprs])
V.ok(sp.simplify(sp.diff(dF1, x) - c1_exprs[1]) == 0 and proche(POINTS["c1"][0], POINTS["c1"][1], 1e-2) and proche(POINTS["c1"][1], math.log(10)),
     "c1 : F' = ln(1 + x²) (primitive explicite dérivée) ; 2x/(1 + x²) = F'' ; figure")


def Fc2(u):
    return float(mp.quad(lambda s: mp.floor(s), [0] + [j for j in (1, 2) if j < u] + [u])) if u > 0 else 0.0


gauche, droite = (Fc2(1) - Fc2(1 - 1e-6)) / 1e-6, (Fc2(1 + 1e-6) - Fc2(1)) / 1e-6
V.vf(Q["c2"], abs(gauche - droite) < 1e-3)
V.ok(proche(gauche, 0, 1e-6) and proche(droite, 1, 1e-6) and all(proche(Fc2(u), 0 if u <= 1 else (u - 1 if u <= 2 else 2 * u - 3), 1e-9)
                                                                for u in (0.5, 1, 1.5, 2, 2.5, 3))
     and proche(POINTS["c2"][0], 0, 1e-2) and proche(POINTS["c2"][1], 1, 1e-2) and proche(POINTS["c2"][3], 3, 1e-3),
     "c2 : F = 0 sur [0 ; 1], x − 1 sur [1 ; 2], 2x − 3 sur [2 ; 3] ; pentes 0 et 1 en 1 ; figure")
fq = 1 / (1 + t ** 4)
dG = 3 * x ** 2 * fq.subs(t, x ** 3) - fq.subs(t, x)


def Gc3(u):
    return mp.quad(lambda s: 1 / (1 + s ** 4), [u, u ** 3])


V.saisies(Q["c3"], dG.subs(x, 1), 0)
V.ok(dG.subs(x, 1) == 1 and proche(mp.diff(Gc3, 1), 1, 1e-8) and proche(mp.diff(Gc3, mp.mpf("0.7")), dG.subs(x, sp.Rational(7, 10)), 1e-8)
     and proche(POINTS["c3"][2], 1), "c3 : G'(x) = 3x²/(1 + x¹²) − 1/(1 + x⁴), G'(1) = 3/2 − 1/2 = 1 (dérivée numérique) ; tableau")
reste = sp.integrate((x - t) * sp.cos(t), (t, 0, x))
V.ok(sp.simplify(1 - reste - sp.cos(x)) == 0 and sp.integrate(x - t, (t, 0, x)) == x ** 2 / 2
     and all(math.cos(u) >= 1 - u * u / 2 - 1e-15 for u in grille(0, 30, 6001))
     and [e.split()[0] for e in Q["c4"]["etapes"]] == ["Écrire", "Majorer", "Intégrer", "Conclure"]
     and proche(POINTS["c4"][0], POINTS["c4"][1], 1e-9) and POINTS["c4"][1] <= POINTS["c4"][2],
     "c4 : cos x = 1 − ∫₀ˣ (x − t) cos t dt, ∫₀ˣ (x − t) dt = x²/2, cos x ≥ 1 − x²/2 sur [0 ; 30] ; étapes dans l'ordre ; figure (x = 4)")
u0 = all(abs(math.sin(u) - u + u ** 3 / 6) <= abs(u) ** 5 / 120 + 1e-12 for u in grille(-25, 25, 5001))
u1 = all(abs(math.exp(u) - 1 - u) <= u * u / 2 + 1e-15 for u in grille(0, 1))
u2 = all(abs(math.exp(u) - 1 - u - u * u / 2) <= abs(u) ** 3 / 6 + 1e-12 for u in grille(-5, 5))
u3 = all(abs(math.exp(u) - sum(u ** j / math.factorial(j) for j in range(4))) <= math.exp(max(u, 0)) * abs(u) ** 4 / 24 + 1e-12
         for u in grille(-3, 3)) and all(abs(math.cos(u) - 1 + u * u / 2) <= u ** 4 / 24 + 1e-12 for u in grille(-6, 6))
u4 = all(abs(math.log(1 + u) - u) <= u * u / 2 + 1e-15 for u in grille(0, 50, 5001))
V.cle(Q["c5"], [u0, u1, u2, u3, u4])
V.ok(proche(POINTS["c5"][1][0], math.e - 2) and POINTS["c5"][1][0] > 0.5 and POINTS["c5"][2][0] > 4.5
     and all(e_ <= b_ for e_, b_ in (POINTS["c5"][0], POINTS["c5"][3])),
     "c5 : sinus et ln(1 + x) testés sur des grilles ; e − 2 > 1/2 et e³ − 8,5 > 4,5 ; Taylor-Lagrange sur exp et cos ; tableau")

# ================================================================ épreuve
V.titre("Épreuve : la fonction t ↦ e^{−t} et ses intégrales")
fe = sp.exp(-t)
p_max = sp.maximum(sp.Abs(sp.diff(fe, t)), t, sp.Interval(0, sp.oo))
xs_, ys_ = sp.log(2 * N * sp.pi + sp.pi / 2), sp.log(2 * N * sp.pi)
borne_non_uc = sp.limit(xs_ - ys_, N, sp.oo) == 0 and sp.simplify(sp.sin(sp.exp(xs_)) - sp.sin(sp.exp(ys_))) == 1
V.cle(EQ["x1"], [p_max == 1, False, not borne_non_uc, False])
V.ok(p_max == 1 and borne_non_uc and proche(POINTS["x1"][0], 1),
     "x1 : |f'| ≤ 1 sur [0 ; +∞[ ; Heine exige un segment ; sin(e^t) bornée mais pas uniformément continue ; figure")
a_, b_ = sp.log(sp.Rational(3, 2)), sp.log(3)
seuils = sp.solve(sp.Eq(3 * sp.exp(-t), 2), t) == [a_] and sp.solve(sp.Eq(3 * sp.exp(-t), 1), t) == [b_]
morceaux = ({math.floor(3 * math.exp(-u)) for u in grille(1e-9, float(a_))} == {2}
            and {math.floor(3 * math.exp(-u)) for u in grille(float(a_) + 1e-9, float(b_))} == {1}
            and {math.floor(3 * math.exp(-u)) for u in grille(float(b_) + 1e-9, 2)} == {0})
V.vf(EQ["x2"], seuils and morceaux)
V.ok(POINTS["x2"] == [3, 2, 2, 1, 1, 0, 0], "x2 : seuils ln(3/2) et ln 3 ; valeurs 3 (en 0), 2, 1, 0 sur les trois intervalles ; figure")
I_x3 = 2 * a_ + 1 * (b_ - a_)
V.saisies(EQ["x3"], I_x3, 1e-12)
V.ok(sp.simplify(I_x3 - sp.log(sp.Rational(9, 2))) == 0 and proche(riemann(lambda u: math.floor(3 * math.exp(-u)), 0, 2, 200000), math.log(4.5), 1e-4)
     and proche(POINTS["x3"][0], POINTS["x3"][1]), "x3 : 2 ln(3/2) + ln 2 = ln(9/2) (et par 200 000 rectangles) ; tableau")
lims = [sp.integrate(fe, (t, 0, 1)), sp.integrate(sp.exp(-2 * t), (t, 0, 1)), sp.integrate(fe, (t, 0, 2)), 0]
m4 = 20000
num4 = [sum(math.exp(-j / m4) for j in range(m4)) / m4, sum(math.exp(-2 * j / m4) for j in range(1, m4 + 1)) / m4,
        sum(math.exp(-j / m4) for j in range(1, 2 * m4 + 1)) / m4, sum(math.exp(-j / m4) for j in range(1, m4 + 1)) / m4 ** 2]
dro4 = [1 - sp.exp(-1), (1 - sp.exp(-2)) / 2, 1 - sp.exp(-2), 0]
V.ok(memes(EQ["x4"]["droite"], [r"$1 - \mathrm{e}^{-1}$", r"$\dfrac{1 - \mathrm{e}^{-2}}{2}$", r"$1 - \mathrm{e}^{-2}$", r"$0$"])
     and all(sp.simplify(l_ - d_) == 0 for l_, d_ in zip(lims, dro4)) and all(proche(a, b, 1e-4) for a, b in zip(num4, lims))
     and len({round(float(v), 6) for v in lims}) == 4 and proche(POINTS["x4"][1], 1 - math.exp(-2)),
     "x4 : limites 1 − e⁻¹, (1 − e⁻²)/2, 1 − e⁻², 0 (sommes calculées pour n = 20 000 ; paires dans l'ordre) ; figure")
c_x5 = [(sp.exp(-3 * x) - sp.exp(-x)) / x, (sp.exp(-3 * x) - 3 * sp.exp(-x)) / (3 * x), (sp.exp(-x) - sp.exp(-3 * x)) / x, sp.exp(-3 * x) / (3 * x)]
V.ok(memes(EQ["x5"]["choix"], [r"$\dfrac{\mathrm{e}^{-3x} - \mathrm{e}^{-x}}{x}$", r"$\dfrac{\mathrm{e}^{-3x} - 3\mathrm{e}^{-x}}{3x}$",
                               r"$\dfrac{\mathrm{e}^{-x} - \mathrm{e}^{-3x}}{x}$", r"$\dfrac{\mathrm{e}^{-3x}}{3x}$"]), "x5 : choix relus")
phi = sp.exp(-t) / t
dGx = 3 * phi.subs(t, 3 * x) - phi.subs(t, x)


def Gx(u):
    return mp.quad(lambda s: mp.exp(-s) / s, [u, 3 * u])


V.cle(EQ["x5"], [sp.simplify(dGx - c) == 0 for c in c_x5])
V.ok(proche(mp.diff(Gx, mp.mpf("0.7")), c_x5[0].subs(x, sp.Rational(7, 10)), 1e-10) and POINTS["x5"][2] < 0
     and proche(POINTS["x5"][2], math.exp(-3) - math.exp(-1)), "x5 : G'(x) = 3φ(3x) − φ(x) (et dérivée numérique en 0,7) ; G' < 0 ; tableau")
G0 = grille(0, 30, 3001)
k0 = all(math.exp(-u) <= 1 - u for u in G0)
k1 = all(math.exp(-u) <= 1 - u + u * u / 2 + 1e-15 for u in G0)
k2 = all(abs(math.exp(-u) - (1 - u)) <= u * u / 2 + 1e-15 for u in G0)
k3 = all(abs(math.exp(-u) - (1 - u)) <= u * u / 2 + 1e-15 for u in grille(-5, 5))
k4 = abs(mp.exp(mp.mpf("-0.1")) - mp.mpf("0.905")) <= mp.mpf("0.1") ** 3 / 6
V.cle(EQ["x6"], [k0, k1, k2, k3, k4])
V.ok(proche(1 - 0.1 + 0.01 / 2, 0.905, 1e-15) and proche(math.exp(2) - 3, 4.389, 1e-3)
     and all(p_[1] <= p_[2] <= p_[3] for p_ in POINTS["x6"][:3]),
     "x6 : grilles sur [0 ; 30] et [−5 ; 5] ; T₂(0,1) = 0,905, écart 1,6 × 10⁻⁴ ≤ 1,7 × 10⁻⁴ ; e² − 3 > 2 ; figure")
Gl = mp.e1(mp.mpf("1e-10")) - mp.e1(mp.mpf("3e-10"))
V.saisies(EQ["x7"], sp.log(3), 1e-12)
lo7, g7, hi7 = POINTS["x7"]
V.ok(abs(Gl - mp.log(3)) < 1e-8 and proche(Gx(mp.mpf("0.5")), g7, 1e-6) and lo7 <= g7 <= hi7
     and sp.integrate(1 / t, (t, x, 3 * x)).simplify() == sp.log(3),
     "x7 : G(x) = E₁(x) − E₁(3x) → ln 3 ; ∫ₓ^{3x} dt/t = ln 3 ; encadrement vérifié en x = 0,5 ; figure")
L = 1 - math.exp(-1)


def Sn(m):
    return sum(math.exp(-j / m) for j in range(m)) / m


s0 = all(Sn(m) >= L for m in range(1, 300))
s1 = all(abs(Sn(m) - L) <= 1 / (2 * m) for m in range(1, 300))
lim8 = sp.limit(n * ((1 - sp.exp(-1)) / (n * (1 - sp.exp(-1 / n))) - (1 - sp.exp(-1))), n, sp.oo)
s2 = sp.simplify(lim8 - sp.Rational(1, 2)) == 0
s3 = all(proche(Sn(m), (1 - math.exp(-1)) / (m * (1 - math.exp(-1 / m))), 1e-12) for m in range(1, 300))
s4 = all(Sn(m + 1) >= Sn(m) for m in range(1, 300))
V.cle(EQ["x8"], [s0, s1, s2, s3, s4])
V.ok(sp.simplify(lim8 - (1 - sp.exp(-1)) / 2) == 0 and Sn(1) > Sn(2) and proche(POINTS["x8"][0], Sn(4)) and POINTS["x8"][0] >= POINTS["x8"][1],
     "x8 : n(S_n − L) → L/2 (et non 1/2) ; S₁ = 1 > S₂ ; formule géométrique vérifiée pour n ≤ 299 ; figure")

# ================================================================ figures
V.titre("Figures")
larg = [nom for nom, code in FIG.items() for s in textes(code) if "\\lt" in s or "\\gt" in s]
V.ok(not larg, f"aucune commande \\lt ou \\gt dans les figures (inconnues de LaTeX) {larg}")
V.ok(sorted(FIG) == sorted(f"{q['id']}_corrige" for q in V.QUESTIONS), f"{len(FIG)} figures : un corrigé par question")

V.fin()
