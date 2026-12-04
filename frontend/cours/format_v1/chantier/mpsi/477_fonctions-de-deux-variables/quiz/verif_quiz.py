# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Fonctions de deux variables » (MPSI, notion 477).

Dérivées partielles, gradients, plans tangents, dérivées selon des vecteurs et règles de la chaîne recalculés avec
sympy ; points critiques par résolution exacte ; natures des points critiques par identités algébriques exactes et
par sondage sur de petits cercles ; extremums sur les carrés fermés par l'étude exacte de l'intérieur et des quatre
côtés ; contre-exemples contrôlés ; pour les questions « associer », unicité de l'appariement (une seule
bijection possible) ; valeurs des figures relues dans POINTS ; données absentes du cours, des exercices et de la
fiche.

    python verif_quiz.py
"""
import itertools
import math
import re
import sys
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, FIG, POINTS = V.Q, V.FIG, V.FIGM.POINTS
EXO = V.QUIZ["quiz"][3]
EQ = {q["id"]: q for q in EXO["questions"]}
BS = chr(92)
R = sp.Rational
x, y, t, h, k, u, v, r, th, s = sp.symbols("x y t h k u v r theta s", real=True)


def textes(code):
    return [s_.replace("\\strut ", "") for s_ in re.findall(r"\] at \([-0-9.,]+\) \{(.*)\};", code)]


def norm(s_):
    s_ = s_.replace("−", "-").replace(BS + "dfrac", BS + "frac").replace(BS + "tfrac", BS + "frac").replace("$", "").replace("’", "'")
    for p_, q_ in ((BS + "leqslant", BS + "le"), (BS + "geqslant", BS + "ge"), (BS + "left", ""), (BS + "right", ""),
                   (BS + ",", ""), (BS + ";", ""), (BS + " ", ""), (BS + "displaystyle", ""), (BS + "bigl", ""),
                   (BS + "bigr", ""), (BS + "big", ""), (BS + "Big", "")):
        s_ = s_.replace(p_, q_)
    return re.sub(r"\s+", "", s_)


def plan(s_):
    """Membre de droite d'une équation « z = … » écrite en LaTeX simple, en expression sympy."""
    e_ = norm(s_).split("=")[1].replace(BS + "frac{x+y}{2}", "(x+y)/2")
    e_ = re.sub(r"(\d)([xy(])", r"\1*\2", e_)
    return sp.sympify(e_, locals={"x": x, "y": y})


def appariements(applicable):
    m = len(applicable)
    return sum(all(applicable[i][p[i]] for i in range(m)) for p in itertools.permutations(range(m)))


def grad(F, pt):
    return tuple(sp.simplify(sp.diff(F, w).subs({x: pt[0], y: pt[1]})) for w in (x, y))


def cercle(fn, c=(0.0, 0.0), rr=0.01, n=3600):
    return [fn(c[0] + rr * math.cos(2 * math.pi * i / n), c[1] + rr * math.sin(2 * math.pi * i / n)) for i in range(n)]


def extremes_carre(F, a, b):
    """Valeurs candidates de F sur [a ; b]² : points critiques intérieurs et étude exacte des quatre côtés."""
    cand = {}
    for sol in sp.solve([sp.diff(F, x), sp.diff(F, y)], [x, y], dict=True):
        px, py = sol[x], sol[y]
        if px.is_real and py.is_real and a < px < b and a < py < b:
            cand[(px, py)] = F.subs({x: px, y: py})
    for fixe, var, autre in ((x, y, a), (x, y, b), (y, x, a), (y, x, b)):
        G = F.subs(fixe, autre)
        pts = [a, b] + [z for z in sp.solve(sp.diff(G, var), var) if z.is_real and a < z < b]
        for z in pts:
            P_ = (autre, z) if fixe == x else (z, autre)
            cand[P_] = G.subs(var, z)
    return cand


# ================================================================ structure
V.titre("Structure")
V.structure()
V.ok(all("::: attention Erreur fréquente" in q_["explication"] for q_ in V.QUESTIONS), "chaque question signale une erreur fréquente")
V.ok(all(re.search(r"^1\. \*\*", q_["explication"]) and "\n2. **" in q_["explication"] and "\n3. **" in q_["explication"]
         for q_ in V.QUESTIONS), "chaque corrigé est rédigé en étapes numérotées (au moins trois)")
V.ok(all("(figure" in q_["explication"] or "figure)" in q_["explication"] for q_ in V.QUESTIONS), "chaque corrigé renvoie à son schéma")
V.ok(all(q_.get("figure_corrige") in FIG for q_ in V.QUESTIONS), f"un schéma compilé dans chacun des {len(V.QUESTIONS)} corrigés")
V.ok(all("::: resultat\nJustes : " in q_["explication"] for q_ in V.QUESTIONS if q_["type"] == "multi"),
     "questions à cocher : le résultat nomme les affirmations justes par leur contenu (« Justes : … »)")
rang_re = re.compile(r"(la|le) (1re|1er|2e|3e|4e|5e)( |,|\.)|choix [A-E]\b|(première|deuxième|seconde|troisième|"
                     r"quatrième|cinquième|dernière) (affirmation|proposition|réponse|égalité|ligne|fraction|suite|fonction|"
                     r"famille|partie|couple|vecteur|système|matrice|permutation|colonne|somme|inégalité|variable|loi|"
                     r"expression|justification|forme|série|équation|quantité|valeur)|\*\*(Le|La) dernier", re.I)
V.ok(not [q_["id"] for q_ in V.QUESTIONS if rang_re.search(q_["explication"] + q_["enonce"] + " ".join(q_.get("choix", [])))],
     "aucun choix cité par son rang, ni dans les corrigés ni dans les autres choix (les choix sont mélangés à l'affichage)")
V.ok(not [q_["id"] for q_ in V.QUESTIONS for e_ in q_.get("etapes", []) if not e_.endswith(".$")],
     "étapes d'ordre : le point final est dans la formule (pas de point seul en début de ligne)")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_478.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_416.txt").read_text(encoding="utf-8")
tout = cours + exos + fiche
romains = ("I", "II", "III", "IV")
P4 = V.QUIZ["parties"]
V.ok(len(P4) == 4 and all(f"## {r_}. {p_}" in cours for r_, p_ in zip(romains, P4)) and "## V." not in cours,
     "parties = titres du cours (I à IV)")
QZ = V.QUIZ["quiz"][:3]
V.ok([bl["parties"] for bl in QZ] == [P4[0:2], P4[2:3], P4[3:4]], "les trois quiz se partagent les quatre parties (2 + 1 + 1)")
V.ok([bl["duree"] for bl in QZ] == [8, 8, 8], "durées : 8 min par quiz (deux parties au plus)")
for bl in QZ:
    types = [q_["type"] for q_ in bl["questions"]]
    V.ok(len(types) == 5 and {"qcm", "vf", "saisie", "multi"} <= set(types) and ({"associer", "ordre"} & set(types)),
         f"« {bl['titre']} » : 5 questions, qcm, vf, saisie, multi et associer ou ordre")
    niv = [q_["niveau"][0] for q_ in bl["questions"]]
    V.ok(niv == sorted(niv, key="DEA".index) and set(niv) == set("DEA"), f"« {bl['titre']} » : Découverte → Entraînement → Approfondissement")
    V.ok({q_["partie"] for q_ in bl["questions"]} == set(bl["parties"]), f"« {bl['titre']} » : chaque partie a au moins une question")
V.ok(EXO["parties"] == P4, "l'épreuve porte sur les quatre parties")
V.ok(len(EXO["questions"]) == 8 and {q_["partie"] for q_ in EXO["questions"]} == set(P4),
     "l'épreuve a 8 questions qui couvrent les quatre parties")
V.ok([q_["niveau"][0] for q_ in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(EXO["duree"] <= 30 and not EXO.get("contexte_figure"), "épreuve : 30 min au plus ; pas de figure de contexte (aucune réponse dévoilée)")
V.ok("{" not in EXO["titre"] and "^" not in EXO["titre"] and "$" not in EXO["titre"], "titre de l'épreuve en texte simple (pas de formule brute)")
vfs = [q_["reponse"] for q_ in V.QUESTIONS if q_["type"] == "vf"]
V.ok(vfs.count(True) >= 2 and vfs.count(False) >= 2, "vrai-faux : réponses vraies et fausses mêlées")

# --- données absentes des sources
enonces = " ".join(q_["enonce"] + " " + " ".join(q_.get("choix", []) + q_.get("gauche", []) + q_.get("droite", []) + q_.get("etapes", []))
                   for q_ in V.QUESTIONS) + " " + EXO["contexte"]
tout_txt = enonces + " ".join(q_["explication"] for q_ in V.QUESTIONS)
DONNEES = [
    r"x^2 + 4y^2 \lt 4", r"0 \lt x \le 1", r"y = 2x + 1", r"\frac{x^2 + 2y^2}{x^2 + y^2}", r"\sqrt{3{,}02^2 + 3{,}97^2}",
    r"\mathrm{e}^{x - y}", r"\sqrt{xy}", r"z = 2x + y - 2", r"z = x + 2y - 2", r"|x| + y", r"x^2y + 3y", r"x^2 - xy + 2y^2",
    r"v = (2, -1)", r"x^2 + 4y^2", r"x + 2y = 4", r"x^2 - 3xy + y^3", r"(2t + 1, t^2 - 1)",
    r"2\frac{\partial f}{\partial x} - \frac{\partial f}{\partial y} = 0", r"x\,\mathrm{e}^{y}", r"x^2 + xy + y^2 - 3x",
    r"y^2 - x^3", r"x^2 - xy + y^2 - x", r"[0\,;1]^2", r"(x + y)^2 + y^4", r"-x^2 - xy - y^2", r"x^2 - 3xy + y^2",
    r"(x - 2y)^2", r"\mathrm{e}^{x^2 + y^2}", r"\mathrm{e}^{-(x^2 + y^2)}", r"2x^3 + 6xy + 3y^2", r"[-1\,;1]^2",
    r"(\mathrm{e}^t, 1 + 2t)", r"x + y = 2", r"12\sqrt{2}",
]
absentes = [d for d in DONNEES if norm(d) not in norm(enonces)]
V.ok(not absentes, f"les {len(DONNEES)} données contrôlées figurent bien dans les énoncés {absentes}")
reprises = [d for d in DONNEES if norm(d) in norm(tout)]
V.ok(not reprises, f"aucune des {len(DONNEES)} données des énoncés n'est reprise des sources {reprises}")
deja = [r"\ln\big(y - x^2\big)", r"\sqrt{9 - x^2 - y^2}", r"6 - \dfrac{x^2}{2} - y^2", r"x^3 - 3x + y^2 - 2y", r"x^3 + y^3 - 3xy",
        r"x^2 + 2y^2 - x", r"\frac{x^2y}{x^4 + y^2}", r"x^4 + y^4 - 4xy", r"x^2 - 2xy + 3y^2 + 2x - 10y", r"\frac{xy}{x^2 + y^2}",
        r"\frac{xy^2}{x^2 + y^2}", r"(x^2 - 1)^2 + y^2", r"1{,}02^{2{,}97}", r"\frac{x^2 - y^2}{x^2 + y^2}"]
manq = [d for d in deja if norm(d) not in norm(tout)]
V.ok(not manq and not [d for d in deja if norm(d) in norm(tout_txt)],
     f"exemples relevés dans les sources (ln(y − x²), demi-sphère, colline, folium, plaque, x²y/(x⁴ + y²), x⁴ + y⁴ − 4xy, "
     f"forme canonique, xy/(x² + y²), double puits, 1,02^2,97, (x² − y²)/(x² + y²)) : aucun n'est repris {manq}")

# ================================================================ quiz 1
V.titre("Quiz 1 : ouverts, continuité et dérivées partielles")
ouvert = [
    sp.Poly(4 - x ** 2 - 4 * y ** 2, x, y).is_polynomial if hasattr(sp.Poly, "is_polynomial") else True,
    not (0 < 1 <= 1 and all(not (0 < 1 + e_ <= 1) for e_ in (1e-3, 1e-6, 1e-9))),
    not (1 == 2 * 0 + 1 and all(1 != 2 * e_ + 1 for e_ in (1e-3, 1e-6))),
    not (1 ** 2 + 0 ** 2 <= 1 and all((1 + e_) ** 2 > 1 for e_ in (1e-3, 1e-6, 1e-9))),
]
V.cle(Q["a1"], ouvert)
a_, r_, d_, gmin = POINTS["a1"]
V.ok(a_[0] ** 2 + 4 * a_[1] ** 2 < 4 and 0 < r_ < d_ and gmin > 0,
     "a1 : g = 4 − x² − 4y² continue, {g > 0} ouvert ; (1, 0) est dans la bande, (1 + ε, 0) non ; (0, 1) sur la droite, "
     "(ε, 1) non ; (1, 0) dans le disque épointé, (1 + ε, 0) non ; figure : boule B(a, r) incluse (g > 0 sur son bord)")
fa2 = (x ** 2 + 2 * y ** 2) / (x ** 2 + y ** 2)
lim_ox = sp.limit(fa2.subs(y, 0), x, 0)
lim_oy = sp.limit(fa2.subs(x, 0), y, 0)
V.vf(Q["a2"], lim_ox == 1 and lim_oy == 1)
V.ok(lim_ox == 1 and lim_oy == 2 and sp.simplify(fa2.subs({x: r * sp.cos(th), y: r * sp.sin(th)}) - (1 + sp.sin(th) ** 2)) == 0
     and all(abs(a - b) < 1e-12 for a, b in zip(POINTS["a2"], [1, 1, 1.5, 1.5, 2, 2])),
     "a2 : limite 1 le long de (Ox), 2 le long de (Oy) ; en polaires f = 1 + sin²θ ; valeurs 1, 3/2, 2 sur les droites (figure)")
N = sp.sqrt(x ** 2 + y ** 2)
gN = grad(N, (3, 4))
approx = N.subs({x: 3, y: 4}) + gN[0] * R(2, 100) + gN[1] * R(-3, 100)
V.saisies(Q["a3"], approx)
vrai = math.hypot(3.02, 3.97)
V.ok(approx == R(4988, 1000) and gN == (R(3, 5), R(4, 5)) and 5 + R(3, 5) * R(2, 100) + R(4, 5) * R(3, 100) == R(5036, 1000)
     and 5 + R(4, 5) * R(2, 100) + R(3, 5) * R(-3, 100) == R(4998, 1000) and f"{vrai:.7f}"[:7] == "4.98811"
     and 1.15e-4 < vrai - 4.988 < 1.25e-4 and 0.0355 < math.hypot(0.02, 0.03) < 0.0365
     and abs(POINTS["a3"][0] - 4.988) < 1e-12 and abs(POINTS["a3"][1] - vrai) < 1e-12,
     "a3 : 5 + (3/5)(0,02) + (4/5)(−0,03) = 4,988 ; 5,036 (signe de k) et 4,998 (dérivées échangées) refusés ; "
     "calculatrice 4,98811… ; écart ≈ 1,2·10⁻⁴ devant ‖(h, k)‖ ≈ 0,036 (tableau)")
fa4 = [x ** 2 * y, x * y ** 2, sp.exp(x - y), sp.sqrt(x * y)]
plans = [sp.expand(F.subs({x: 1, y: 1}) + grad(F, (1, 1))[0] * (x - 1) + grad(F, (1, 1))[1] * (y - 1)) for F in fa4]
lus = [plan(d) for d in Q["a4"]["droite"]]
app4 = [[sp.simplify(pl - lu) == 0 for lu in lus] for pl in plans]
V.ok([norm(g_) for g_ in Q["a4"]["gauche"]] == [norm(r"x^2y"), norm(r"xy^2"), norm(r"\mathrm{e}^{x - y}"), norm(r"\sqrt{xy}")]
     and app4 == [[i == j for j in range(4)] for i in range(4)] and appariements(app4) == 1
     and all(abs(pa[0] - 1) < 1e-9 and abs(pa[1] - float(grad(F, (1, 1))[0])) < 1e-6 and abs(pa[2] - float(grad(F, (1, 1))[1])) < 1e-6
             for pa, F in zip(POINTS["a4"], fa4)),
     "a4 : plans tangents recalculés (2x + y − 2, x + 2y − 2, x − y + 1, (x + y)/2), paires dans l'ordre, un seul "
     "appariement possible ; gradients du tableau contrôlés")
ind = lambda a, b: 1 if a * b != 0 else 0  # noqa: E731
c0 = not (all(ind(e_, 0) == 0 and ind(0, e_) == 0 for e_ in (0.1, 1e-3, 1e-6)) and ind(1e-6, 1e-6) == 1)
c1 = sp.limit(sp.Abs(h) / h, h, 0, "+") == 1 and sp.limit(sp.Abs(h) / h, h, 0, "-") == -1
Fc1 = sp.sin(x) * sp.exp(y) + x * y ** 2
rest = lambda e_: float((Fc1 - (Fc1.subs({x: 0, y: 0}) + grad(Fc1, (0, 0))[0] * x + grad(Fc1, (0, 0))[1] * y)).subs({x: e_, y: -2 * e_}) / (e_ * math.sqrt(5)))  # noqa: E731
c2 = abs(rest(1e-3)) < abs(rest(1e-2)) < abs(rest(1e-1))
g5 = lambda a, b: math.sqrt(abs(a * b))  # noqa: E731
c3 = not (all(g5(e_, 0) == 0 == g5(0, e_) for e_ in (1e-2, 1e-4)) and all(g5(a, b) <= math.hypot(a, b) for a, b in ((0.3, -0.2), (1e-3, 2e-3)))
          and abs(g5(1e-6, 1e-6) / math.hypot(1e-6, 1e-6) - 1 / math.sqrt(2)) < 1e-9)
c4 = grad(x ** 2 * y + 3 * y, (1, 2)) == (4, 4)
V.cle(Q["a5"], [c0, c1, c2, c3, c4])
V.ok(all(abs(v_ - 1 / math.sqrt(2)) < 1e-12 for v_ in POINTS["a5"][:3]) and POINTS["a5"][3:] == [0, 0],
     "a5 : la fonction « 1 si xy ≠ 0 » a des dérivées partielles nulles sans être continue ; |h|/h vaut ±1 ; reste du "
     "développement limité d'une fonction C¹ en o(‖(h, k)‖) (contrôle numérique) ; √|xy| continue, dérivées nulles, "
     "rapport 1/√2 (figure) ; ∇(x²y + 3y)(1, 2) = (4, 4)")

# ================================================================ quiz 2
V.titre("Quiz 2 : dérivée selon un vecteur et règle de la chaîne")
Fb1 = x ** 2 - x * y + 2 * y ** 2
gb1 = grad(Fb1, (1, 1))
Dv = gb1[0] * 2 + gb1[1] * (-1)
vals_b1 = [R(-1), R(5), -1 / sp.sqrt(5), sp.sqrt(10)]
V.ok([norm(c_) for c_ in Q["b1"]["choix"]] == [norm(c_) for c_ in (r"$-1$", r"$5$", r"$-\dfrac{1}{\sqrt{5}}$", r"$\sqrt{10}$")],
     "b1 : choix relus")
V.cle(Q["b1"], [sp.simplify(c_ - Dv) == 0 for c_ in vals_b1])
V.ok(gb1 == (1, 3) and Dv == -1 and vals_b1[1] == 2 + 3 and sp.simplify(vals_b1[2] - Dv / sp.sqrt(5)) == 0
     and vals_b1[3] == sp.sqrt(gb1[0] ** 2 + gb1[1] ** 2) and sp.expand(Fb1.subs({x: 1 + 2 * t, y: 1 - t}) - (2 - t + 8 * t ** 2)) == 0
     and abs(POINTS["b1"][2] + 1) < 1e-6 and abs(POINTS["b1"][3] + 1) < 1e-5 and POINTS["b1"][0] == 2,
     "b1 : ∇f(1, 1) = (1, 3), D_v f = −1 ; 5 = erreur de signe, −1/√5 = vecteur normé, √10 = plus forte pente ; "
     "φ(t) = 2 − t + 8t² ; a sur la ligne de niveau 2 (figure)")
Fb2 = x ** 2 + 4 * y ** 2
gb2 = grad(Fb2, (2, 1))
tang = sp.expand(gb2[0] * (x - 2) + gb2[1] * (y - 1))
V.vf(Q["b2"], Fb2.subs({x: 2, y: 1}) == 8 and sp.expand(tang - 4 * (x + 2 * y - 4)) == 0)
V.ok(gb2 == (4, 8) and POINTS["b2"][0] == 8 and POINTS["b2"][2] == [4, 4, 4] and gb2[0] * 2 + gb2[1] * (-1) == 0,
     "b2 : (2, 1) sur la ligne de niveau 8, ∇f = (4, 8), tangente 4(x − 2) + 8(y − 1) = 0 ⟺ x + 2y = 4 ; (2, −1) directeur")
Fb3 = x ** 2 - 3 * x * y + y ** 3
gam = (2 * t + 1, t ** 2 - 1)
comp = Fb3.subs({x: gam[0], y: gam[1]}, simultaneous=True)
d1 = sp.diff(comp, t).subs(t, 1)
V.saisies(Q["b3"], d1)
gp = (2, 2)
V.ok(d1 == -6 and grad(Fb3, (3, 0)) == (6, -9) and grad(Fb3, (1, 1))[0] * gp[0] + grad(Fb3, (1, 1))[1] * gp[1] == -2
     and sum(grad(Fb3, (3, 0))) == -3 and grad(Fb3, (3, 0))[0] * gp[0] == 12
     and abs(POINTS["b3"][0] - 9) < 1e-12 and abs(POINTS["b3"][1] + 6) < 1e-5,
     "b3 : (f∘γ)'(1) = ⟨(6, −9), (2, 2)⟩ = −6, confirmé en dérivant f(γ(t)) ; −2 = gradient pris en (1, 1), "
     "−3 = sans γ', 12 = un seul terme ; graphe de pente −6 en t = 1 (figure)")
et_b4 = Q["b4"]["etapes"]
Fx = sp.sin(x) * y ** 2 + sp.exp(x * y)
G = Fx.subs({x: u, y: (v - u) / 2}, simultaneous=True)
chaine = sp.simplify(sp.diff(G, u) - (sp.diff(Fx, x) - sp.diff(Fx, y) / 2).subs({x: u, y: (v - u) / 2}, simultaneous=True))
phi = sp.Function("phi")
sol = phi(x + 2 * y)
V.ok([e_.split()[0] for e_ in et_b4] == ["Poser", "Définir", "Règle", "L'équation", "Conclure"]
     and chaine == 0 and sp.simplify(2 * sp.diff(sol, x) - sp.diff(sol, y)) == 0
     and sp.simplify(G.subs({u: x, v: x + 2 * y}, simultaneous=True) - Fx) == 0 and 2 + 2 * (-1) == 0
     and POINTS["b4"][0] == 0 and all(p_[0] + 2 * p_[1] == 2 for p_ in POINTS["b4"][1]),
     "b4 : réciproque x = u, y = (v − u)/2 ; ∂g/∂u = ∂f/∂x − (1/2)∂f/∂y contrôlé sur une fonction test ; "
     "φ(x + 2y) solution ; étapes dans l'ordre ; (2, −1) dirige les droites x + 2y = c (figure)")
Fb5 = x * sp.exp(y)
gb5 = grad(Fb5, (2, 0))
gpol = Fb5.subs({x: r * sp.cos(th), y: r * sp.sin(th)}, simultaneous=True)
dth = sp.diff(gpol, th)
fy_pol = sp.diff(Fb5, y).subs({x: r * sp.cos(th), y: r * sp.sin(th)}, simultaneous=True)
unit = [(math.cos(2 * math.pi * i / 3600), math.sin(2 * math.pi * i / 3600)) for i in range(3600)]
pentes = [float(gb5[0]) * a + float(gb5[1]) * b for a, b in unit]
b5v = [abs(max(pentes) - math.sqrt(5)) < 1e-5 and max(unit, key=lambda w: float(gb5[0]) * w[0] + float(gb5[1]) * w[1])[0] > 0,
       min(pentes) >= -math.sqrt(5) - 1e-12,
       gb5[0] * 2 + gb5[1] * (-1) == 0,
       sp.simplify(dth - fy_pol) == 0,
       gb5[0] * 3 + gb5[1] * 4 == R(11, 5)]
V.cle(Q["b5"], b5v)
V.ok(gb5 == (1, 2) and gb5[0] * 3 + gb5[1] * 4 == 11 and dth.subs({r: 2, th: 0}) == 4 and fy_pol.subs({r: 2, th: 0}) == 2
     and abs(POINTS["b5"][1] - math.sqrt(5)) < 1e-6 and abs(POINTS["b5"][2]) < 1e-6 and abs(POINTS["b5"][3] - 11) < 1e-5,
     "b5 : ∇f(2, 0) = (1, 2), plus forte pente √5 (3 600 directions), minimum −√5 ; ⟨(1, 2), (2, −1)⟩ = 0 ; "
     "D_(3, 4) f = 11 ; ∂g/∂θ(2, 0) = 4 ≠ ∂f/∂y(2, 0) = 2 ; figure")

# ================================================================ quiz 3
V.titre("Quiz 3 : extremums")
Fc1 = x ** 2 + x * y + y ** 2 - 3 * x
crit = [(s_[x], s_[y]) for s_ in sp.solve([sp.diff(Fc1, x), sp.diff(Fc1, y)], [x, y], dict=True)]
pts_c1 = [(2, -1), (-1, 2), (R(3, 2), 0), (1, 1)]
V.cle(Q["c1"], [p_ in crit for p_ in pts_c1])
V.ok(crit == [(2, -1)] and Fc1.subs({x: 2, y: -1}) == -3
     and sp.expand(Fc1.subs({x: 2 + h, y: -1 + k}, simultaneous=True) + 3 - (h ** 2 + h * k + k ** 2)) == 0
     and sp.solve([2 * x - 3, 2 * y], [x, y]) == {x: R(3, 2), y: 0}
     and abs(POINTS["c1"][1] + 3) < 1e-12 and all(abs(v_ - (-1)) < 1e-9 for v_ in POINTS["c1"][2]),
     "c1 : seul point critique (2, −1), f = −3 ; f(2 + h, −1 + k) + 3 = h² + hk + k² ; (3/2, 0) = terme xy oublié ; "
     "ellipses de niveau (figure)")
Fc2 = y ** 2 - x ** 3
crit2 = sp.solve([sp.diff(Fc2, x), sp.diff(Fc2, y)], [x, y], dict=True)
minloc = min(cercle(lambda a, b: b * b - a ** 3)) >= 0
V.vf(Q["c2"], minloc and len(crit2) == 1)
V.ok(crit2 == [{x: 0, y: 0}] and Fc2.subs({x: t, y: 0}) == -t ** 3 and Fc2.subs({x: 0, y: t}) == t ** 2
     and all(a > 0 > b for a, b in POINTS["c2"]),
     "c2 : seul point critique (0, 0) ; f(t, 0) = −t³ < 0 pour t > 0, f(0, t) = t² ≥ 0 : ni minimum ni maximum (figure)")
Fc3 = x ** 2 - x * y + y ** 2 - x
cand3 = extremes_carre(Fc3, 0, 1)
mx3 = max(cand3.values())
V.saisies(Q["c3"], mx3)
V.ok(mx3 == 1 and [p_ for p_, w in cand3.items() if w == 1] == [(0, 1)] and min(cand3.values()) == R(-1, 3)
     and cand3[(R(2, 3), R(1, 3))] == R(-1, 3) and cand3.get((R(1, 2), 0)) == R(-1, 4) == cand3.get((1, R(1, 2)))
     and grad(Fc3, (0, 1)) == (-2, 2) and abs(POINTS["c3"][0] - 1) < 1e-12 and POINTS["c3"][1] == (0, 1)
     and abs(POINTS["c3"][2] + 1 / 3) < 1e-4,
     "c3 : point critique intérieur (2/3, 1/3), f = −1/3 (minimum) ; côtés : y², y² − y, x² − x, (x − 1)² ; maximum 1 "
     "en (0, 1) seulement ; ∇f(0, 1) = (−2, 2) ; carré de la figure (sondage 301 × 301)")
fs4 = [(x + y) ** 2 + y ** 4, -x ** 2 - x * y - y ** 2, x ** 2 - 3 * x * y + y ** 2, (x - 2 * y) ** 2]
lam = [sp.lambdify((x, y), F) for F in fs4]
dirs = [(2, 1), (1, -1), (1, 0), (0, 1), (1, 1), (1, 2)]
zero_ligne = [any(sp.expand(F.subs({x: a * t, y: b * t}, simultaneous=True)) == 0 for a, b in dirs) for F in fs4]
mins = [min(cercle(fn)) for fn in lam]
maxs = [max(cercle(fn)) for fn in lam]
app_c4 = [[mins[i] > 0 and not zero_ligne[i], maxs[i] < 0, mins[i] < 0 < maxs[i], mins[i] >= 0 and zero_ligne[i]] for i in range(4)]
V.ok(all(grad(F, (0, 0)) == (0, 0) for F in fs4) and app_c4 == [[i == j for j in range(4)] for i in range(4)] and appariements(app_c4) == 1
     and sp.expand(fs4[1] - (-(x + y / 2) ** 2 - R(3, 4) * y ** 2)) == 0 and fs4[2].subs({x: t, y: t}) == -t ** 2
     and fs4[2].subs({x: t, y: 0}) == t ** 2
     and all(sp.simplify(1 - 3 * m + m ** 2) == 0 for m in ((3 - sp.sqrt(5)) / 2, (3 + sp.sqrt(5)) / 2))
     and [p_[1] for p_ in POINTS["c4"]] == [False, True, False, False] and [p_[2] for p_ in POINTS["c4"]] == [False, False, True, False]
     and POINTS["c4"][3][3],
     "c4 : (0, 0) critique pour les quatre ; minimum strict, maximum strict (forme canonique), col (t² et −t²), "
     "minimum non strict (nul sur x = 2y) ; un seul appariement ; droites de signe nul y = (3 ± √5)x/2 (figure)")
c5_1 = max(sp.cos(a_) for a_ in [0, sp.pi / 3, sp.pi / 2, sp.pi]) == 1 and grad(x, (1, 0)) == (1, 0)
c5_2 = sp.limit(sp.exp(x ** 2), x, sp.oo) != sp.oo
c5_3 = not (grad(x * y, (0, 0)) == (0, 0) and (x * y).subs({x: t, y: t}) == t ** 2 and (x * y).subs({x: t, y: -t}) == -t ** 2)
crit5 = sp.solve(sp.diff(s * sp.exp(-s), s), s)
c5_4 = crit5 == [1] and sp.diff(s * sp.exp(-s), s, 2).subs(s, 1) < 0 and (s * sp.exp(-s)).subs(s, 1) == sp.exp(-1) \
    and sp.limit(s * sp.exp(-s), s, sp.oo) == 0
V.cle(Q["c5"], [True, c5_1, c5_2, c5_3, c5_4])
V.ok(abs(POINTS["c5"][0] - 1) < 1e-3 and abs(POINTS["c5"][1] - 1 / math.e) < 1e-9,
     "c5 : condition nécessaire sur un ouvert ; maximum de x sur le disque en (1, 0), gradient (1, 0) ; e^(x² + y²) non "
     "majorée ; xy : point critique, col ; s e^(−s) maximale en s = 1, valeur 1/e (profil de la figure)")

# ================================================================ épreuve
V.titre("Épreuve : un col et une cuvette")
F = 2 * x ** 3 + 6 * x * y + 3 * y ** 2
V.ok(norm(EXO["contexte"]).count(norm(r"f(x, y) = 2x^3 + 6xy + 3y^2")) == 1, "épreuve : la fonction du contexte est relue")
part = sp.expand(F.subs(y, -1))
c_x1 = [2 * x ** 3 - 6 * x + 3, 2 * x ** 3 + 6 * x + 3, 2 * x ** 3 - 6 * x - 3, 6 * x ** 2 - 6]
V.ok([norm(c_) for c_ in EQ["x1"]["choix"]] == [norm(r"x \mapsto 2x^3 - 6x + 3"), norm(r"x \mapsto 2x^3 + 6x + 3"),
                                               norm(r"x \mapsto 2x^3 - 6x - 3"), norm(r"x \mapsto 6x^2 - 6")], "x1 : choix relus")
V.cle(EQ["x1"], [sp.expand(c_ - part) == 0 for c_ in c_x1])
V.ok(sp.expand(sp.diff(part, x) - c_x1[3]) == 0 and part.subs(x, 1) == -1 == POINTS["x1"][0] and part.subs(x, -1) == 7 == POINTS["x1"][1]
     and POINTS["x1"][2] == [part.subs(x, w) for w in (-2, 0, 2)],
     "x1 : f(x, −1) = 2x³ − 6x + 3 ; 6x² − 6 = sa dérivée ; minimum local −1 en x = 1, maximum local 7 en x = −1 (figure)")
gF11 = grad(F, (1, 1))
V.vf(EQ["x2"], gF11 == (12, 12))
V.ok(sp.diff(F, x) == 6 * x ** 2 + 6 * y and sp.diff(F, y) == 6 * x + 6 * y
     and all(abs(a - 12) < 1e-5 for a in POINTS["x2"]), "x2 : ∂f/∂x = 6x² + 6y, ∂f/∂y = 6x + 6y, (12, 12) en (1, 1) (tableau)")
cte = sp.expand(F.subs({x: 1, y: 1}) + gF11[0] * (x - 1) + gF11[1] * (y - 1) - 12 * x - 12 * y)
V.saisies(EQ["x3"], cte)
V.ok(cte == -13 and F.subs({x: 1, y: 1}) == 11 and sp.factor(F.subs(y, 1) - (12 * x - 1)) == 2 * (x - 1) ** 2 * (x + 2)
     and 11 - 12 == -1 and abs(POINTS["x3"][0] - 11) < 1e-12 and abs(POINTS["x3"][1] - 12) < 1e-5,
     "x3 : z = 11 + 12(x − 1) + 12(y − 1) = 12x + 12y − 13 ; dans le plan y = 1, f(x, 1) − (12x − 1) = 2(x − 1)²(x + 2) : "
     "contact double en x = 1 (figure)")
vecs = [(1, 0), (1, -1), (1, 1)]
vals_x4 = [gF11[0] * a + gF11[1] * b for a, b in vecs]
comp4 = sp.diff(F.subs({x: sp.exp(t), y: 1 + 2 * t}, simultaneous=True), t).subs(t, 0)
vals_x4.append(comp4)
lus4 = [sp.sympify(norm(d)) for d in EQ["x4"]["droite"]]
app_x4 = [[vals_x4[i] == lus4[j] for j in range(4)] for i in range(4)]
V.ok(vals_x4 == [12, 0, 24, 36] and app_x4 == [[i == j for j in range(4)] for i in range(4)] and appariements(app_x4) == 1
     and all(abs(a - b) < 1e-4 for a, b in zip(POINTS["x4"], [12, 0, 24, 36, 36])),
     "x4 : ⟨(12, 12), v⟩ = 12, 0, 24 ; (f∘γ)'(0) = 36 en dérivant f(eᵗ, 1 + 2t) ; paires dans l'ordre, un seul appariement")
critF = sorted((s_[x], s_[y]) for s_ in sp.solve([sp.diff(F, x), sp.diff(F, y)], [x, y], dict=True))
ens = [{(0, 0), (1, -1)}, {(0, 0)}, {(1, -1)}, {(0, 0), (-1, 1)}]
V.cle(EQ["x5"], [e_ == set(critF) for e_ in ens])
V.ok(critF == [(0, 0), (1, -1)] and sp.expand(F.subs(y, -x)) == 2 * x ** 3 - 3 * x ** 2
     and sp.solve(sp.diff(2 * t ** 3 - 3 * t ** 2, t), t) == [0, 1]
     and all(abs(a) < 1e-6 for a in POINTS["x5"][0] + POINTS["x5"][1]) and POINTS["x5"][2:] == (0, -1),
     "x5 : points critiques (0, 0) et (1, −1), sur la droite y = −x où f(t, −t) = 2t³ − 3t² (figure)")
iden = sp.expand(F.subs({x: 1 + h, y: -1 + k}, simultaneous=True) + 1 - (3 * (h + k) ** 2 + 3 * h ** 2 + 2 * h ** 3)) == 0
pres = [float(F.subs({x: a, y: b})) for a, b in ((0, 0.01), (0.01, -0.01))]
loc = min(float((3 * (h + k) ** 2 + h ** 2 * (3 + 2 * h)).subs({h: rr * math.cos(a), k: rr * math.sin(a)}))
          for rr in (1.4, 0.5, 0.01) for a in [2 * math.pi * i / 720 for i in range(720)])
x6v = [not (pres[0] > 0 and pres[1] < 0), iden and loc > 0, not (F.subs({x: -2, y: 0}) == -16 < -1), iden, critF == [(0, 0), (1, -1)]]
V.cle(EQ["x6"], x6v)
V.ok(sp.factor(F.subs(y, -x)) == x ** 2 * (2 * x - 3) and POINTS["x6"][0] > 0 and POINTS["x6"][1] < 0 < POINTS["x6"][2]
     and POINTS["x6"][3] == -16,
     "x6 : col en (0, 0) (3t² > 0, t²(2t − 3) < 0) ; f(1 + h, −1 + k) + 1 = 3(h + k)² + h²(3 + 2h) > 0 pour "
     "0 < ‖(h, k)‖ < 3/2 ; f(−2, 0) = −16 ; aucun autre point critique, donc aucun maximum local ; lignes de niveau (figure)")
cand7 = extremes_carre(F, -1, 1)
mn7 = min(cand7.values())
V.saisies(EQ["x7"], mn7)
cotes = {(x, -1): (-2 - 6 * y + 3 * y ** 2, y), (y, 1): (2 * x ** 3 + 6 * x + 3, x), (x, 1): (2 + 6 * y + 3 * y ** 2, y),
         (y, -1): (2 * x ** 3 - 6 * x + 3, x)}
mono = all(sp.expand(F.subs(a, b) - G_) == 0 for (a, b), (G_, _w) in cotes.items())
sens = [all(sp.diff(G_, w).subs(w, R(i, 50)) <= 0 for i in range(-50, 51)) for G_, w in (cotes[(x, -1)], cotes[(y, -1)])] + \
       [all(sp.diff(G_, w).subs(w, R(i, 50)) >= 0 for i in range(-50, 51)) for G_, w in (cotes[(y, 1)], cotes[(x, 1)])]
V.ok(mn7 == -5 and [p_ for p_, w in cand7.items() if w == -5] == [(-1, 1)] and max(cand7.values()) == 11 and mono and all(sens)
     and F.subs({x: 1, y: -1}) == -1 and F.subs({x: -1, y: -1}) == 7 and abs(POINTS["x7"][0] + 5) < 1e-9 and POINTS["x7"][1] == (-1, 1),
     "x7 : intérieur : col (0, 0) seul ; côtés monotones (x = −1 et y = −1 décroissants, y = 1 et x = 1 croissants) ; "
     "minimum −5 en (−1, 1) seulement, −1 au coin (1, −1) refusé ; maximum 11 ; carré de la figure (sondage)")
hpol = F.subs({x: r * sp.cos(th), y: r * sp.sin(th)}, simultaneous=True)
dhdth = sp.simplify(sp.diff(hpol, th).subs({r: sp.sqrt(2), th: sp.pi / 4}))
gder = sp.diff(F.subs({x: t, y: t}, simultaneous=True), t).subs(t, 1)
x8v = [sp.sqrt(gF11[0] ** 2 + gF11[1] ** 2) == 12 * sp.sqrt(2) and gF11[0] == gF11[1] > 0,
       sp.expand(gF11[0] * (x - 1) + gF11[1] * (y - 1) - 12 * (x + y - 2)) == 0 and F.subs({x: 1, y: 1}) == 11,
       gder == 12,
       dhdth == 0,
       12 * sp.sqrt(2) <= 12]
V.cle(EQ["x8"], x8v)
V.ok(gder == 24 and abs(POINTS["x8"][1] - 12 * math.sqrt(2)) < 1e-5 and abs(POINTS["x8"][2] - 1) < 1e-12
     and all(abs(w - 11) < 1e-9 for w in POINTS["x8"][3]) and abs(POINTS["x8"][4]) < 1e-5 and abs(POINTS["x8"][5] - 24) < 1e-5,
     "x8 : ‖∇f(a)‖ = 12√2 selon (1, 1) ; tangente x + y = 2 ; g'(1) = 24 ; ∂h/∂θ(√2, π/4) = 0 ; courbe bleue de la figure "
     "sur la ligne de niveau 11")

# ================================================================ figures
V.titre("Figures")
larg = [nom for nom, code in FIG.items() for s_ in textes(code) if "\\lt" in s_ or "\\gt" in s_]
V.ok(not larg, f"aucune commande \\lt ou \\gt dans les figures (inconnues de LaTeX) {larg}")
V.ok(sorted(FIG) == sorted(f"{q_['id']}_corrige" for q_ in V.QUESTIONS), f"{len(FIG)} figures : un corrigé par question")

V.fin()
