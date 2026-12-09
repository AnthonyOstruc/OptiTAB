# -*- coding: utf-8 -*-
"""Vérification de la page « Exercices corrigés sur le produit scalaire (1re) ».

    python -X utf8 contenu/exercices-corriges/produit-scalaire-premiere/verifier.py

1. Recalcule par le calcul formel (sympy) chaque relation écrite dans la page :
   égalités numériques (racines, cosinus, fractions), valeurs approchées,
   inégalités, identités en x et y, et chaque chaîne d'équations reliées par
   « ⟺ » (mêmes solutions : équations proportionnelles).
2. Refait chaque réponse par un calcul indépendant à partir des données de
   figures/figures.py : produits scalaires, normes, angles, Al-Kashi, vecteur
   normal, hauteur et projeté, aire, cercles, ensemble MA·MB = 0, tangente ;
   contrôle la FAQ.
3. Contrôle les schémas : leurs données sont justes (projeté, point du cercle,
   tangente), ce qu'ils écrivent est ce que dit la page, et ceux des énoncés ne
   donnent pas la réponse.
4. Compare le « Calculateur de produit scalaire et d'angle »
   (scripts/ressources/outils/produit-scalaire.js, exécuté par Node) à un calcul
   exact indépendant sur des milliers de vecteurs et de points tirés au hasard
   (entiers, décimaux, fractions) : produit scalaire, normes simplifiées,
   cosinus exact, angle exact ou arrondi, nature, chaque égalité écrite
   recalculée, refus des saisies impossibles ; ses exemples ne donnent aucune
   réponse de la page.
5. Référencement et forme (titre, description, images, boîtes de chaque
   question, liens, 4 exercices dont le type bac en dernier).
"""
import functools
import importlib.util
import json
import math

import mpmath
import random
import re
import subprocess
import sys
from fractions import Fraction as F
from pathlib import Path

import sympy as sp
from PIL import Image
from sympy.parsing.sympy_parser import (convert_xor, implicit_multiplication_application, parse_expr, rationalize,
                                        standard_transformations)

ICI = Path(__file__).resolve().parent
FRONT = ICI.parents[2]
TEXTE = (ICI / "formulaire.md").read_text(encoding="utf-8")
INFO = json.loads(TEXTE.split("---")[1])
CORPS = TEXTE.split("<!-- optitab:1 -->", 1)[1]
SRC_FIG = (ICI / "figures" / "figures.py").read_text(encoding="utf-8")
spec = importlib.util.spec_from_file_location("fig", ICI / "figures" / "figures.py")
FIG = importlib.util.module_from_spec(spec)
spec.loader.exec_module(FIG)
erreurs = []
controles = 0


def ok(cond, quoi):
    global controles
    controles += 1
    if not cond:
        erreurs.append(quoi)


def exo(k):
    blocs = re.split(r"^## Exercice (\d+) :", CORPS, flags=re.M)
    return blocs[2 * list(map(int, blocs[1::2])).index(k) + 2]


def enonce(k):
    return exo(k).split("[CORRECTION]")[0]


def question(k, q):
    corr = exo(k).split("[CORRECTION]")[1]
    return re.split(r"^#### Question ", corr, flags=re.M)[q]


def resultat(k, q):
    return question(k, q).split("::: resultat")[1].split(":::")[0]


def ecrit(fragment, ou, quoi):
    ok(fragment in ou, f"{quoi} : « {fragment} » absent")


# ---------------------------------------------------------------- 1. Relations (sympy)
X, Y, M = sp.symbols("x y m")
DEG = sp.pi / 180
LOC = {"x": X, "y": Y, "m": M, "sqrt": sp.sqrt, "cos": sp.cos, "D": DEG}
TR = standard_transformations + (implicit_multiplication_application, convert_xor, rationalize)


def argument(e, j):
    """Contenu de l'accolade ouverte en e[j] et position après elle."""
    if j >= len(e) or e[j] != "{":
        raise ValueError
    prof, k = 0, j
    while True:
        prof += {"{": 1, "}": -1}.get(e[k], 0)
        if prof == 0:
            return e[j + 1:k], k + 1
        k += 1


def commande(e, motif, n, gabarit):
    while True:
        m = re.search(motif, e)
        if not m:
            return e
        j, args = m.end(), []
        for _ in range(n):
            a, j = argument(e, j)
            args.append(a)
        e = e[:m.start()] + gabarit.format(*args) + e[j:]


def sympy_de(e):
    """Fragment LaTeX de la page → expression sympy, ou None si ce n'est pas un calcul (noms de points, vecteurs…)."""
    e = e.strip().rstrip(".,")
    if not e:
        return None
    try:
        e = (e.replace("\\left", "").replace("\\right", "").replace("\\,", "").replace("\\;", "").replace("{,}", ".")
             .replace("\\times", "*").replace("−", "-").replace("{}", ""))
        e = commande(e, r"\\d?frac", 2, "(({0})/({1}))")
        e = commande(e, r"\\sqrt", 1, "sqrt(({0}))")
        e = re.sub(r"\\cos\s*\(([^()]*)\)", r"cos((\1))", e)
        e = re.sub(r"\\cos\s*(\d+)\s*°", r"cos((\1)*D)", e)
        e = e.replace("°", "*D")
        e = re.sub(r"\^\{([^{}]*)\}", r"**(\1)", e).replace("^", "**")
    except (ValueError, IndexError):
        return None
    if "\\" in e or "{" in e or re.search(r"[A-Za-z]", re.sub(r"sqrt|cos|[xymD]", "", e)):
        return None
    if not re.fullmatch(r"[\w.\s+\-*/()]+", e):
        return None
    try:
        return parse_expr(e, local_dict=LOC, transformations=TR)
    except Exception:  # noqa: BLE001 — tout fragment illisible est ignoré
        return None


def nul(v):
    return sp.simplify(sp.expand(v)) == 0


def decimales(txt):
    m = re.fullmatch(r"\s*-?[\d\\,]+(?:\{,\}(\d+))?\s*°?\s*", txt)
    return None if not m else len(m.group(1) or "")


OPS = r"(=|<|>|\\approx|\\leqslant|\\geqslant|\\neq)"
nb_relations = nb_identites = nb_equivalences = nb_differents = 0
equations_avec_variables = []
blocs_page = re.findall(r"\$\$(.+?)\$\$", CORPS, re.S)
ok(all(len(re.findall(r"=|\\iff|\\approx", b)) >= 1 for b in blocs_page), "bloc de calcul sans relation")


def aplatir(b):
    b = re.sub(r"\\begin\{cases\}(.*?)\\end\{cases\}", lambda m: " ; ".join(m.group(1).split("\\\\")), b, flags=re.S)
    return re.sub(r"\\(begin|end)\{aligned\}|&|\\\\|\\quad", " ", b)


segments = [aplatir(b) for b in blocs_page] + re.findall(r"\$([^$]+)\$", re.sub(r"\$\$.+?\$\$", " ", CORPS, flags=re.S))
for seg in segments:
    parties = re.split(r"\\iff", seg)
    eqs = []
    for partie in parties:
        for sous in partie.split(";"):
            morceaux = re.split(OPS, sous)
            if len(morceaux) < 3:
                continue
            textes = morceaux[0::2]
            valeurs = [sympy_de(t) for t in textes]
            if len(parties) > 1 and sous is partie.split(";")[0]:
                eqs.append(valeurs[0] - valeurs[1] if valeurs[0] is not None and valeurs[1] is not None and morceaux[1] == "=" else None)
            for i, op in enumerate(morceaux[1::2]):
                a, b = valeurs[i], valeurs[i + 1]
                if a is None or b is None:
                    continue
                variables = a.free_symbols | b.free_symbols
                if variables:
                    if op == "=" and nul(a - b):
                        nb_identites += 1
                    else:
                        equations_avec_variables.append(f"{textes[i].strip()} {op} {textes[i + 1].strip()}")
                    continue
                nb_relations += 1
                va, vb = float(sp.N(a, 30)), float(sp.N(b, 30))
                if op == "=":
                    ok(nul(a - b), f"égalité fausse : {textes[i].strip()} = {textes[i + 1].strip()} ({va} ≠ {vb})")
                elif op == "\\neq":
                    nb_differents += 1
                    ok(not nul(a - b), f"« ≠ » faux : {textes[i].strip()} ≠ {textes[i + 1].strip()}")
                elif op == "\\approx":
                    d = decimales(textes[i + 1]) if decimales(textes[i + 1]) is not None else decimales(textes[i])
                    tol = 0.5 * 10 ** -d if d is not None else 1e-3 * max(abs(va), abs(vb))
                    ok(abs(va - vb) <= tol + 1e-12 and not nul(a - b), f"valeur approchée fausse : {textes[i].strip()} ≈ {textes[i + 1].strip()} ({va})")
                else:
                    sens = {"<": va < vb, ">": va > vb, "\\leqslant": va <= vb, "\\geqslant": va >= vb}[op]
                    ok(sens, f"inégalité fausse : {textes[i].strip()} {op} {textes[i + 1].strip()}")
    # équations reliées par ⟺ : mêmes solutions (ici, équations du premier membre proportionnelles)
    for p, q in zip(eqs, eqs[1:]):
        if p is None or q is None or not (p.free_symbols | q.free_symbols):
            continue
        nb_equivalences += 1
        r = sp.simplify(p / q)
        ok(r.free_symbols == set() and r != 0, f"équivalence fausse : {p} = 0 ⟺ {q} = 0")
ok(nb_relations >= 65, f"seulement {nb_relations} relations recalculées")
ok(nb_identites >= 5, f"seulement {nb_identites} identités en x et y")
ok(nb_equivalences >= 5, f"seulement {nb_equivalences} équivalences contrôlées")


def equations(texte):
    """Équations en x, y ou m écrites dans un texte (membres gauche − droit)."""
    trouvees = []
    segs = [aplatir(b) for b in re.findall(r"\$\$(.+?)\$\$", texte, re.S)]
    segs += re.findall(r"\$([^$]+)\$", re.sub(r"\$\$.+?\$\$", " ", texte, flags=re.S))
    for seg in segs:
        for sous in re.split(r"\\iff|;", seg):
            morceaux = re.split(OPS, sous)
            valeurs = [sympy_de(t) for t in morceaux[0::2]]
            for i, op in enumerate(morceaux[1::2]):
                a, b = valeurs[i], valeurs[i + 1]
                if op == "=" and a is not None and b is not None and (a.free_symbols | b.free_symbols) and not nul(a - b):
                    trouvees.append((a - b, f"{morceaux[2 * i].strip()} = {morceaux[2 * i + 2].strip()}"))
    return trouvees


# Chaque équation écrite dans une question est vérifiée par une solution connue de cette question
# (les étapes de calcul ne peuvent donc pas contenir de faute de signe ou de recopie).
SOLUTIONS = {(2, 2): [{M: sp.Rational(3, 2)}, {M: -6}],
             (3, 1): [{X: -1, Y: 0}, {X: 3, Y: 2}],
             (3, 2): [{X: 1, Y: 5}],
             (3, 3): [{X: sp.Rational(13, 5), Y: sp.Rational(9, 5)}],
             (4, 2): [{X: 5, Y: -2}, {X: -2, Y: -3}],
             (4, 4): [{X: 5, Y: -2}]}
nb_etapes = 0
for (k, q), sols in SOLUTIONS.items():
    for expr, txt in equations(question(k, q)):
        nb_etapes += 1
        ok(any(nul(expr.subs(s_)) for s_ in sols), f"Ex{k} Q{q} : l'équation « {txt} » n'est vérifiée par aucune solution")
ok(nb_etapes >= 20, f"seulement {nb_etapes} étapes d'équations contrôlées")

# ---------------------------------------------------------------- 2. Chaque réponse, recalculée
vec, ps = FIG.vec, FIG.ps


def n2(u):
    return u[0] * u[0] + u[1] * u[1]


def angle_exact(u, v):
    """Angle (u, v) en degrés, valeur exacte sympy."""
    c = sp.Rational(ps(u, v)) / sp.sqrt(sp.Rational(n2(u)) * sp.Rational(n2(v)))
    return sp.simplify(sp.acos(c) * 180 / sp.pi)


def racine_tex(r2):
    """√(r2) simplifié en écriture de la page : 2\\sqrt{5}, \\sqrt{13}, 7."""
    v = sp.sqrt(sp.Rational(r2))
    return sp.latex(v).replace("\\frac", "\\dfrac")


# Exercice 1
ef, eg, a = FIG.EX1_EFG
ps1 = sp.Integer(ef * eg) * sp.cos(a * DEG)
ecrit(f"\\overrightarrow{{EF}} \\cdot \\overrightarrow{{EG}} = {ps1}$", resultat(1, 1), "Ex1 Q1")
eh = sp.Integer(eg) * sp.cos(a * DEG)
ok(ef * eh == ps1, "Ex1 Q1 : contrôle par le projeté")
ecrit(f"EH = EG \\times \\cos {a}° = {eh}", question(1, 1), "Ex1 Q1 : EH")
L_, l_ = FIG.EX1_RECT
A1, B1, C1, D1 = (0, 0), (L_, 0), (L_, l_), (0, l_)
ecrit(f"\\overrightarrow{{AB}} \\cdot \\overrightarrow{{AC}} = {ps(vec(A1, B1), vec(A1, C1))}$", resultat(1, 2), "Ex1 Q2 : AB·AC")
ecrit(f"\\overrightarrow{{AD}} \\cdot \\overrightarrow{{AC}} = {ps(vec(A1, D1), vec(A1, C1))}$", resultat(1, 2), "Ex1 Q2 : AD·AC")
ecrit(f"\\overrightarrow{{AB}} \\cdot \\overrightarrow{{AD}} = {ps(vec(A1, B1), vec(A1, D1))}$", resultat(1, 2), "Ex1 Q2 : AB·AD")
ecrit(f"AC = \\sqrt{{{n2(vec(A1, C1))}}}", question(1, 2), "Ex1 Q2 : diagonale")
u, v = FIG.EX1_Q3
uv = (u[0] + v[0], u[1] + v[1])
ecrit(f"\\vec{{u}} \\cdot \\vec{{v}} = {ps(u, v)}$, $\\lVert \\vec{{u}} \\rVert = {racine_tex(n2(u))}$ et "
      f"$\\vec{{u}} \\cdot (\\vec{{u}} + \\vec{{v}}) = {ps(u, uv)}$", resultat(1, 3), "Ex1 Q3")
ok(ps(u, uv) == n2(u) + ps(u, v), "Ex1 Q3 : développement")
ecrit(f"$({uv[0]}\\,;{uv[1]})$", question(1, 3), "Ex1 Q3 : u + v")
ok(f"\\vec{{u}}\\,({u[0]}\\,;{u[1]})" in enonce(1) and f"\\vec{{v}}\\,({v[0]}\\,;{v[1]})" in enonce(1), "Ex1 Q3 : données de l'énoncé")
u, v = FIG.EX1_Q4
ok(f"\\vec{{u}}\\,({u[0]}\\,;{u[1]})" in enonce(1) and f"\\vec{{v}}\\,({v[0]}\\,;{v[1]})" in enonce(1), "Ex1 Q4 : données de l'énoncé")
th = angle_exact(u, v)
ecrit(f"\\vec{{u}} \\cdot \\vec{{v}} = {ps(u, v)}$ et $\\theta = {th}°$", resultat(1, 4), "Ex1 Q4")
ecrit(f"\\lVert \\vec{{u}} \\rVert = \\sqrt{{1 + 4}} = {racine_tex(n2(u))}", question(1, 4), "Ex1 Q4 : norme de u")
ecrit(f"\\lVert \\vec{{v}} \\rVert = \\sqrt{{9 + 1}} = {racine_tex(n2(v))}", question(1, 4), "Ex1 Q4 : norme de v")
ok(th > 90 and ps(u, v) < 0, "Ex1 Q4 : angle obtus")

# Exercice 2
A2, B2, C2 = FIG.EX2_PTS["A"], FIG.EX2_PTS["B"], FIG.EX2_PTS["C"]
ok(ps(vec(A2, B2), vec(A2, C2)) == 0 and "rectangle en $A$" in resultat(2, 1), "Ex2 Q1 : angle droit en A")
ok(f"A({A2[0]}\\,;{A2[1]})$, $B({B2[0]}\\,;{B2[1]})$ et $C({C2[0]}\\,;{C2[1]})" in enonce(2), "Ex2 Q1 : données de l'énoncé")
ok(ps(vec(B2, A2), vec(B2, C2)) != 0, "Ex2 Q1 : l'erreur citée (BA·BC) n'est pas nulle")
(mu, u2y), (v2x, v2y) = FIG.EX2_UV
m_sol = sp.solve(sp.Eq(M * v2x + u2y * v2y, 0), M)
ok(m_sol == [sp.Rational(mu)], f"Ex2 Q2 : m = {m_sol}")
ecrit("$m = \\dfrac{3}{2}$, soit $m = 1{,}5$", resultat(2, 2), "Ex2 Q2")
m_col = sp.solve(sp.Eq(M * v2y - v2x * u2y, 0), M)
ok(m_col == [-6] and "m = -6" in question(2, 2), "Ex2 Q2 : l'erreur fréquente (colinéarité) donne m = −6")
kl, km, ak = FIG.EX2_KLM
lm2 = kl ** 2 + km ** 2 - 2 * kl * km * sp.cos(ak * DEG)
ok(lm2 == 49, f"Ex2 Q3 : LM² = {lm2}")
ecrit(f"$LM = {sp.sqrt(lm2)}$", resultat(2, 3), "Ex2 Q3")
ok(kl ** 2 + km ** 2 - 2 * kl * km * sp.Rational(1, 2) == 19 and "LM^2 = 19" in question(2, 3), "Ex2 Q3 : erreur fréquente (19)")
pq, pr, qr = FIG.EX2_TERRAIN
cp = sp.Rational(pq * pq + pr * pr - qr * qr, 2 * pq * pr)
ok(cp == sp.Rational(1, 5), "Ex2 Q4 : cosinus")
ang = float(sp.acos(cp) * 180 / sp.pi)
ecrit(f"\\approx {ang:.2f}°".replace(".", "{,}"), question(2, 4), "Ex2 Q4 : angle au centième")
ecrit(f"\\widehat{{QPR}} \\approx {ang:.1f}°".replace(".", "{,}"), resultat(2, 4), "Ex2 Q4")
ok(qr > pq and qr > pr, "Ex2 Q4 : QR est le plus grand côté (angle cherché le plus grand)")

# Exercice 3
A3, B3, C3 = FIG.EX3_PTS["A"], FIG.EX3_PTS["B"], FIG.EX3_PTS["C"]
n3 = FIG.EX3_N
ok(ps(n3, vec(A3, B3)) == 0, "Ex3 Q1 : n normal à (AB)")
c_ab = -(n3[0] * A3[0] + n3[1] * A3[1])
ok(c_ab == 1 and n3[0] * B3[0] + n3[1] * B3[1] + c_ab == 0, "Ex3 Q1 : équation de (AB)")
ecrit("$(AB) : x - 2y + 1 = 0$", resultat(3, 1), "Ex3 Q1")
ab3 = vec(A3, B3)
c_d = -(ab3[0] * C3[0] + ab3[1] * C3[1])
g = math.gcd(math.gcd(ab3[0], ab3[1]), c_d)
ok((ab3[0] // g, ab3[1] // g, c_d // g) == (2, 1, -7), "Ex3 Q2 : équation de la hauteur")
ecrit("$d : 2x + y - 7 = 0$", resultat(3, 2), "Ex3 Q2")
H3 = FIG.projete(A3, B3, C3)
sol = sp.solve([X - 2 * Y + 1, 2 * X + Y - 7], [X, Y])
ok((sol[X], sol[Y]) == (sp.Rational(H3[0]), sp.Rational(H3[1])) == (sp.Rational(13, 5), sp.Rational(9, 5)), "Ex3 Q3 : H")
ecrit("$H\\left(\\dfrac{13}{5}\\,;\\dfrac{9}{5}\\right)$, soit $H(2{,}6\\,;1{,}8)$", resultat(3, 3), "Ex3 Q3")
ok(ps(ab3, vec(A3, H3)) == ps(ab3, vec(A3, C3)) == 18, "Ex3 Q3 : propriété du projeté")
ab_len = sp.sqrt(n2(ab3))
ch_len = sp.sqrt(sp.Rational(n2(vec(C3, H3))))
aire3 = sp.simplify(ab_len * ch_len / 2)
aire_det = sp.Rational(abs(ab3[0] * vec(A3, C3)[1] - ab3[1] * vec(A3, C3)[0]), 2)
ok(ab_len == 2 * sp.sqrt(5) and ch_len == sp.Rational(8, 5) * sp.sqrt(5) and aire3 == aire_det == 8, "Ex3 Q4 : longueurs et aire")
ecrit("$AB = 2\\sqrt{5}$, $CH = \\dfrac{8\\sqrt{5}}{5}$ et l’aire du triangle $ABC$ vaut $8$", resultat(3, 4), "Ex3 Q4")

# Exercice 4
A4, B4, C4 = FIG.EX4_PTS["A"], FIG.EX4_PTS["B"], FIG.EX4_PTS["C"]
ok(f"A({A4[0]}\\,;{A4[1]})$, $B({B4[0]}\\,;{B4[1]})$ et $C({C4[0]}\\,;{C4[1]})" in enonce(4), "Ex4 : données de l'énoncé")
ca, cb = vec(C4, A4), vec(C4, B4)
ok(ps(ca, cb) == 0 and ca == (-7, -1) and cb == (-1, 7), "Ex4 Q1")
ecrit("rectangle en $C$", resultat(4, 1), "Ex4 Q1")
gam = sp.expand((A4[0] - X) * (B4[0] - X) + (A4[1] - Y) * (B4[1] - Y))
ok(gam == X ** 2 + Y ** 2 - 2 * X - 2 * Y - 23, f"Ex4 Q2 : MA·MB = {gam}")
W4 = (F(A4[0] + B4[0], 2), F(A4[1] + B4[1], 2))
r4 = sp.sqrt(n2(vec(A4, B4))) / 2
ok(W4 == (1, 1) and r4 == 5 and sp.expand((X - 1) ** 2 + (Y - 1) ** 2 - 25 - gam) == 0, "Ex4 Q2 : centre milieu de [AB], rayon AB/2")
ok(gam.subs({X: C4[0], Y: C4[1]}) == 0, "Ex4 Q2 : C sur Γ")
ecrit("cercle de centre $\\Omega(1\\,;1)$ et de rayon $5$, de diamètre $[AB]$ ; le point $C$ appartient à $\\Gamma$", resultat(4, 2), "Ex4 Q2")
ok(f"x^2 + y^2 - 2x - 2y - 23 = 0" in enonce(4), "Ex4 Q2 : équation annoncée dans l'énoncé")
ab4, ac4 = vec(A4, B4), vec(A4, C4)
ok(ps(ab4, ac4) == 50 and angle_exact(ab4, ac4) == 45, "Ex4 Q3")
ecrit("$\\overrightarrow{AB} \\cdot \\overrightarrow{AC} = 50$", resultat(4, 3), "Ex4 Q3 : produit")
ecrit("$\\widehat{BAC} = 45°$", resultat(4, 3), "Ex4 Q3 : angle")
wc = (C4[0] - W4[0], C4[1] - W4[1])
ct = -(wc[0] * C4[0] + wc[1] * C4[1])
ok(wc == (4, -3) and ct == -26, "Ex4 Q4 : tangente")
ecrit("$T : 4x - 3y - 26 = 0$", resultat(4, 4), "Ex4 Q4")
# la tangente ne coupe le cercle qu'en C (discriminant nul)
yt = (4 * X - 26) / 3
racines = sp.solve(sp.expand(gam.subs(Y, yt)), X)
ok(racines == [C4[0]], f"Ex4 Q4 : la droite T touche Γ en un seul point ({racines})")
ok(n2(ca) == n2(cb) == 50 and sp.Rational(n2(ca), 2) == 25, "Ex4 Q5 : isocèle, aire 25")
ecrit("rectangle isocèle en $C$, et son aire vaut $25$", resultat(4, 5), "Ex4 Q5")
ok(sp.Rational(10 * 5, 2) == 25, "Ex4 Q5 : contrôle avec la base AB")

# FAQ (exemples recalculés)
faq = " ".join(" ".join(x) for x in INFO["faq"])
ok(ps((2, 5), (3, -1)) == 1 and "u(2 ; 5) et v(3 ; −1) donnent 6 − 5 = 1" in faq, "FAQ : coordonnées")
ok(ps((2, 3), (-6, 4)) == 0 and "2 × (−6) + 3 × 4 = −12 + 12 = 0" in faq, "FAQ : orthogonalité")
ok(angle_exact((2, 0), (3, 3)) == 45 and "‖v‖ = 3√2, donc cos θ = √2/2 et θ = 45°" in faq, "FAQ : angle")
bc2 = 16 + 36 - 2 * 4 * 6 * sp.Rational(1, 2)
ok(bc2 == 28 and abs(float(sp.sqrt(28)) - 5.29) < 0.005 and "BC² = 16 + 36 − 24 = 28, donc BC = 2√7 ≈ 5,29" in faq, "FAQ : Al-Kashi")
ok(2 * 1 - 1 * 3 + 1 == 0 and "2 − 3 + c = 0, donc c = 1 : 2x − y + 1 = 0" in faq, "FAQ : vecteur normal")
cf, kf = FIG.cercle(4, -2, -11)
ok(cf == (-2, 1) and kf == 16 and "(x + 2)² + (y − 1)² = 16 : cercle de centre (−2 ; 1) et de rayon 4" in faq, "FAQ : cercle")

# ---------------------------------------------------------------- 3. Schémas
figs = FIG.FIGURES
ok(FIG.ps(FIG.vec(*FIG.EX1_Q4[:1] * 0 or ((0, 0), FIG.EX1_Q4[0])), FIG.EX1_Q4[1]) == -5, "schéma : vecteurs de l'exercice 1")
ok(FIG.EX4_M != A4 and (FIG.EX4_M[0] - 1) ** 2 + (FIG.EX4_M[1] - 1) ** 2 == 25 and ps(vec(FIG.EX4_M, A4), vec(FIG.EX4_M, B4)) == 0,
   "schéma : le point M est sur Γ et MA·MB = 0")
alts = {f["nom"]: f["alt"] for f in INFO["figures"]}
for nom, attendus in {
        "produit-scalaire-avec-projete-orthogonal-eh-2-ef-eg-10": ["EH = 4 × cos 60° = 2", "EF × EH = 5 × 2 = 10"],
        "rectangle-abcd-projetes-de-c-produits-scalaires-36-16-0": ["AB² = 36", "AD² = 16"],
        "angle-de-deux-vecteurs-par-coordonnees-135-degres": ["u(1 ; 2)", "v(−3 ; −1)", "135°", "−5"],
        "triangle-rectangle-en-a-produit-scalaire-nul-dans-un-repere": ["A(1 ; 2), B(5 ; 4) et C(0 ; 4)", "AB(4 ; 2)", "AC(−1 ; 2)"],
        "vecteurs-orthogonaux-u-3-sur-2-3-et-v-4-moins-2": ["u(3/2 ; 3)", "v(4 ; −2)", "3/2 × 4 + 3 × (−2) = 0"],
        "al-kashi-triangle-klm-lm-egal-7": ["LM² = 25 + 9 + 15 = 49", "LM = 7"],
        "al-kashi-angle-du-terrain-environ-78-5-degres": ["1/5", "78,5°"],
        "droite-ab-vecteur-directeur-et-vecteur-normal": ["x − 2y + 1 = 0", "AB(4 ; 2)", "n(1 ; −2)"],
        "hauteur-issue-de-c-de-vecteur-normal-ab": ["2x + y − 7 = 0", "C(1 ; 5)"],
        "projete-orthogonal-h-de-c-sur-la-droite-ab": ["H(13/5 ; 9/5)"],
        "aire-du-triangle-base-ab-hauteur-ch-aire-8": ["AB = 2√5", "CH = 8√5/5", "= 8"],
        "triangle-abc-rectangle-en-c-produit-scalaire-ca-cb-nul": ["CA(−7 ; −1)", "CB(−1 ; 7)"],
        "cercle-de-diametre-ab-ensemble-des-points-m-ma-mb-nul": ["Ω(1 ; 1)", "rayon 5"],
        "angle-bac-45-degres-triangle-rectangle-isocele-en-c": ["AB = 10", "AC = 5√2", "45°"],
        "tangente-au-cercle-en-c-perpendiculaire-au-rayon": ["4x − 3y − 26 = 0", "ΩC(4 ; −3)"]}.items():
    for a_txt in attendus:
        ecrit(a_txt, alts[nom], f"texte de l'image {nom}")
# ce que les schémas écrivent
for nom, frag in {"produit-scalaire-avec-projete-orthogonal-eh-2-ef-eg-10": ["EH = 4 \\times \\cos 60° = 2", "5 \\times 2 = 10"],
                  "rectangle-abcd-projetes-de-c-produits-scalaires-36-16-0": ["AB^2 = 36", "AD^2 = 16", "\\overrightarrow{AB} \\cdot \\overrightarrow{AD} = 0"],
                  "triangle-rectangle-en-a-produit-scalaire-nul-dans-un-repere": ["4 \\times (-1) + 2 \\times 2 = 0"],
                  "al-kashi-triangle-klm-lm-egal-7": ["LM = 7", "25 + 9 + 15 = 49"],
                  "al-kashi-angle-du-terrain-environ-78-5-degres": ["78{,}5°", "\\dfrac{1}{5}"],
                  "droite-ab-vecteur-directeur-et-vecteur-normal": ["x - 2y + 1 = 0", "1 \\times 4 + (-2) \\times 2 = 0"],
                  "triangle-abc-rectangle-en-c-produit-scalaire-ca-cb-nul": ["7 - 7 = 0"]}.items():
    for x_ in frag:
        ecrit(x_, figs[nom], f"schéma {nom}")
# les schémas des énoncés ne donnent pas la réponse
ENONCES = {"triangle-efg-angle-60-degres-et-rectangle-abcd": [r"\cos", "=", "36", "16", "10"],
           "triangle-klm-angle-120-degres-et-terrain-triangulaire-50-60-70-m": ["LM =", "= 7", "78", r"\cos"],
           "triangle-abc-dans-un-repere-orthonorme-quadrille": ["$H", "x - 2y", "2x + y", "13", r"\vec{n}"],
           "trois-points-a-b-c-places-dans-un-repere-orthonorme": [r"\Omega", r"\Gamma", "45", r"\overrightarrow", "= 0"]}
def textes_affiches(code):
    """Textes écrits sur un schéma (contenu des nœuds TikZ), sans le code de dessin."""
    return " | ".join(argument(code, m.end() - 1)[0] for m in re.finditer(r"node\s*(\[[^\]]*\])?\s*(at\s*\([^)]*\))?\s*\{", code))


for nom, interdits in ENONCES.items():
    affiche = textes_affiches(figs[nom])
    ok(len(affiche) > 20, f"schéma de l'énoncé {nom} : textes introuvables")
    for x_ in interdits:
        ok(x_ not in affiche, f"le schéma de l'énoncé {nom} donne « {x_} »")
# chaque image de l'énoncé est bien dans l'énoncé, celles des corrigés dans les corrigés
noms = [f["nom"] for f in INFO["figures"]]
for k in range(1, 5):
    for i in map(int, re.findall(r"\[IMAGE_(\d+)\]", enonce(k))):
        ok(noms[i - 1] in ENONCES, f"Ex{k} : l'image {noms[i - 1]} de l'énoncé n'est pas contrôlée comme énoncé")

# ---------------------------------------------------------------- 4. Le calculateur, comparé à un calcul indépendant
OUTIL = FRONT / "scripts" / "ressources" / "outils" / "produit-scalaire.js"
HARNAIS = r"""
const fs = require('fs'), vm = require('vm')
const bac = { window: {} }
vm.createContext(bac)
vm.runInContext(fs.readFileSync(process.argv[1], 'utf8'), bac)
const S = bac.window.OTScalaire
const cas = JSON.parse(fs.readFileSync(0, 'utf8'))
const s = (a) => a ? [String(a[0]), String(a[1])] : null
const n = (x) => x ? { k: String(x.k), m: String(x.m), L: String(x.L) } : null
const out = cas.map(([mode, champs]) => {
  const R = S.construire(mode, champs)
  const o = { html: S.resultatHtml(R), txt: S.resultatTxt(R) }
  if (R.erreur) { o.erreur = R.erreur; return o }
  o.u = R.u.map(s); o.v = R.v.map(s); o.p = s(R.p); o.n1 = n(R.n1); o.n2 = n(R.n2); o.nul = R.nul || null
  o.nature = S.texteBrut(R.nature); o.formule = S.texteBrut(R.html.formule)
  o.cos = R.cos ? { c: s(R.cos.c), m: String(R.cos.m) } : null
  o.angle = R.angle === undefined ? null : R.angle; o.angleApprox = R.angleApprox === undefined ? null : R.angleApprox
  o.lignes = []
  for (const b of R.blocs) for (const p of b.html.split('</p>')) if (p.trim()) o.lignes.push(S.texteBrut(p))
  return o
})
process.stdout.write(JSON.stringify({ exemples: S.EXEMPLES, out }))
"""


def outil(cas):
    r = subprocess.run(["node", "-e", HARNAIS, str(OUTIL)], input=json.dumps(cas, ensure_ascii=False),
                       capture_output=True, text=True, encoding="utf-8")
    if r.returncode:
        print(r.stderr)
        sys.exit(1)
    return json.loads(r.stdout)


def fr(a):
    return F(int(a[0]), int(a[1]))


@functools.lru_cache(maxsize=None)
def sans_carre(m):
    return m >= 1 and all(e < 2 for e in sp.factorint(m).values())


mpmath.mp.dps = 50


def egal(a, b):
    """Égalité de deux nombres écrits par l'outil (rationnels et racines), calculés avec 50 chiffres."""
    return abs(a - b) <= mpmath.mpf("1e-40") * max(1, abs(a))


@functools.lru_cache(maxsize=None)
def valeur_txt(t):
    """Morceau de calcul écrit par l'outil (2,5√2 ; −2√5/25 ; √(9 + 16) ; (−2)² + 1²…) → valeur, ou None."""
    s = t.strip().rstrip(".").replace("\u202f", "").replace("−", "-").replace("×", "*").replace(",", ".").replace("²", "**2")
    if not s or re.search(r"[A-Za-zθ‖·°]", s):
        return None
    s = re.sub(r"√\(", "sqrt(", s)
    s = re.sub(r"√([\d.]+)", r"sqrt(\1)", s)
    s = re.sub(r"(\d|\))\s*sqrt", r"\1*sqrt", s)
    if not re.fullmatch(r"[\d.\s+\-*/()sqrt]+", s):
        return None
    s = re.sub(r"(\d+\.\d+|\d+)", r"Q('\1')", s)
    try:   # expression filtrée ci-dessus : chiffres, opérations, parenthèses et sqrt seulement
        return eval(s, {"__builtins__": {}}, {"sqrt": mpmath.sqrt, "Q": mpmath.mpf})
    except Exception:  # noqa: BLE001
        return None


def entree(v, style):
    """Écriture d'une coordonnée telle qu'un élève la tape."""
    if style == "frac" and v.denominator != 1:
        return f"{v.numerator}/{v.denominator}"
    if v.denominator == 1:
        return str(v.numerator)
    return str(float(v)).replace(".", ",")


def tirage(style):
    if style == "ent":
        return F(random.randint(-12, 12))
    if style == "dec":
        return F(random.randint(-400, 400), random.choice([1, 2, 4, 5, 10, 20, 25, 50, 100]))
    return F(random.randint(-30, 30), random.randint(1, 12))


random.seed(20261208)
CAS, ATTENDU = [], []
for i in range(3200):
    style = ["ent", "ent", "dec", "frac"][i % 4]
    mode = "points" if i % 3 == 0 else "vecteurs"
    if mode == "vecteurs":
        if i % 17 == 0:      # colinéaires
            u_ = (tirage(style), tirage(style))
            k_ = random.choice([F(-3), F(-1, 2), F(2), F(3, 2), F(-1)])
            w_ = (k_ * u_[0], k_ * u_[1])
        elif i % 13 == 0:    # orthogonaux
            u_ = (tirage(style), tirage(style))
            k_ = random.choice([F(1), F(-2), F(1, 2), F(3)])
            w_ = (-k_ * u_[1], k_ * u_[0])
        elif i % 11 == 0:    # angle de 45° ou 135°
            a_, b_ = random.randint(-6, 6), random.randint(-6, 6)
            w_ = (F(a_ - b_), F(a_ + b_)) if random.random() < 0.5 else (F(b_ - a_), F(-a_ - b_))
            u_ = (F(a_), F(b_))
        else:
            u_ = (tirage(style), tirage(style))
            w_ = (tirage(style), tirage(style))
        if any(abs(c) > 100 or (style == "frac" and c.denominator > 12) for c in u_ + w_):
            continue
        champs = {"ux": entree(u_[0], style), "uy": entree(u_[1], style), "vx": entree(w_[0], style), "vy": entree(w_[1], style)}
        lu = {k: F(t.replace(",", ".")) if "/" not in t else F(t) for k, t in champs.items()}
        u_, w_ = (lu["ux"], lu["uy"]), (lu["vx"], lu["vy"])
    else:
        pts = [(tirage(style), tirage(style)) for _ in range(3)]
        if any(abs(c) > 100 for P in pts for c in P):
            continue
        champs = {}
        for nom_, P in zip("abc", pts):
            champs[nom_ + "x"], champs[nom_ + "y"] = entree(P[0], style), entree(P[1], style)
        lu = {k: F(t.replace(",", ".")) if "/" not in t else F(t) for k, t in champs.items()}
        A_, B_, C_ = (lu["ax"], lu["ay"]), (lu["bx"], lu["by"]), (lu["cx"], lu["cy"])
        u_, w_ = vec(A_, B_), vec(A_, C_)
    if style == "dec" and any(F(t.replace(",", ".")) * 100 != int(F(t.replace(",", ".")) * 100) for t in champs.values()):
        continue
    CAS.append([mode, champs])
    ATTENDU.append((u_, w_, style))
res = outil(CAS)
EXEMPLES = res["exemples"]
nb_calculs = nb_lignes = nb_exacts = nb_approches = nb_nuls = 0
for (mode, champs), (u_, w_, style), r in zip(CAS, ATTENDU, res["out"]):
    quoi = f"outil {mode} {champs}"
    if "erreur" in r:
        ok(False, f"{quoi} : refusé ({r['erreur']})")
        continue
    nb_calculs += 1
    ok((fr(r["u"][0]), fr(r["u"][1]), fr(r["v"][0]), fr(r["v"][1])) == (u_[0], u_[1], w_[0], w_[1]), f"{quoi} : coordonnées des vecteurs")
    p = ps(u_, w_)
    ok(fr(r["p"]) == p, f"{quoi} : produit scalaire {r['p']} au lieu de {p}")
    for nn, vv in ((r["n1"], u_), (r["n2"], w_)):
        k_, m_, L_ = int(nn["k"]), int(nn["m"]), int(nn["L"])
        ok(F(k_ * k_ * m_, L_ * L_) == n2(vv) and sans_carre(m_) and math.gcd(k_, L_) in (1, L_ if k_ == 0 else 1),
           f"{quoi} : norme {k_}√{m_}/{L_} pour {n2(vv)}")
    if n2(u_) == 0 or n2(w_) == 0:
        nb_nuls += 1
        ok(r["nul"] and "nul" in r["nature"] and r["cos"] is None, f"{quoi} : vecteur nul")
        continue
    c_, m_ = fr(r["cos"]["c"]), int(r["cos"]["m"])
    cos2 = F(p * p) / (n2(u_) * n2(w_))
    ok(c_ * c_ * m_ == cos2 and (c_ > 0) == (p > 0) and (c_ == 0) == (p == 0) and sans_carre(m_), f"{quoi} : cosinus {c_}√{m_}")
    vrai = math.degrees(math.acos(max(-1.0, min(1.0, float(p) / math.sqrt(float(n2(u_) * n2(w_)))))))
    remarquable = {F(1): (0, 180), F(3, 4): (30, 150), F(1, 2): (45, 135), F(1, 4): (60, 120), F(0): (90, 90)}.get(cos2)
    if remarquable:
        nb_exacts += 1
        att = remarquable[0] if p >= 0 else remarquable[1]
        ok(r["angle"] == att and abs(vrai - att) < 1e-6, f"{quoi} : angle exact {r['angle']} au lieu de {att}")
        ok(f"= {att}°" in r["lignes"][-1] and "≈" not in r["lignes"][-1], f"{quoi} : angle exact écrit « {r['lignes'][-1]} »")
    else:
        nb_approches += 1
        ok(r["angle"] is None and abs(r["angleApprox"] - vrai) < 1e-6, f"{quoi} : angle {r['angleApprox']} au lieu de {vrai}")
        lu_ = re.search(r"≈ ([\d,]+)°", r["lignes"][-1])
        ok(lu_ is not None and abs(float(lu_.group(1).replace(",", ".")) - vrai) <= 0.05 + 1e-9, f"{quoi} : angle écrit « {r['lignes'][-1]} » ({vrai})")
    cross = u_[0] * w_[1] - u_[1] * w_[0]
    if p == 0:
        ok("orthogonaux" in r["nature"], f"{quoi} : nature « {r['nature']} »")
    elif cross == 0:
        ok("colinéaires" in r["nature"] and ("même sens" in r["nature"]) == (p > 0), f"{quoi} : nature « {r['nature']} »")
    else:
        ok(("aigu" in r["nature"]) == (p > 0) and ("obtus" in r["nature"]) == (p < 0), f"{quoi} : nature « {r['nature']} »")
    ok(r["formule"].endswith(" = " + r["lignes"][[i for i, l in enumerate(r["lignes"]) if " = xx′ + yy′" in l][0] + 1].split(" = ")[-1]),
       f"{quoi} : formule « {r['formule']} »")
    # chaque égalité écrite, recalculée ; jamais d'espace ordinaire entre deux chiffres
    for ligne in r["lignes"]:
        ok(not re.search(r"\d \d", ligne), f"{quoi} : espace dans un nombre « {ligne} »")
        corps_ = ligne.split(" donne ")[-1]
        morceaux = re.split(r" (=|≈) ", corps_)
        vals = [valeur_txt(re.sub(r"^.*?:\s*", "", m)) if j == 0 else valeur_txt(m) for j, m in enumerate(morceaux[0::2])]
        for j, op in enumerate(morceaux[1::2]):
            a_, b_ = vals[j], vals[j + 1]
            if a_ is None or b_ is None:
                continue
            nb_lignes += 1
            if op == "=":
                ok(egal(a_, b_), f"{quoi} : « {ligne} » ({a_} ≠ {b_})")
            else:
                d_ = len(morceaux[2 * j + 2].split(",")[1]) if "," in morceaux[2 * j + 2] else 0
                ok(abs(float(a_) - float(b_)) <= 0.5 * 10 ** -d_ + 1e-12, f"{quoi} : « {ligne} »")
ok(nb_calculs >= 2700 and nb_lignes >= 25000 and nb_exacts >= 300 and nb_approches >= 2000,
   f"seulement {nb_calculs} calculs, {nb_lignes} égalités, {nb_exacts} angles exacts, {nb_approches} angles arrondis")

ERREURS = [({"ux": "", "uy": "1", "vx": "2", "vy": "3"}, "Il manque l’abscisse de u"),
           ({"ux": "1,234", "uy": "1", "vx": "2", "vy": "3"}, "Au plus 2 décimales"),
           ({"ux": "1/0", "uy": "1", "vx": "2", "vy": "3"}, "Dénominateur nul"),
           ({"ux": "1/13", "uy": "1", "vx": "2", "vy": "3"}, "dénominateur de 12 au plus"),
           ({"ux": "abc", "uy": "1", "vx": "2", "vy": "3"}, "n’est pas un nombre"),
           ({"ux": "101", "uy": "1", "vx": "2", "vy": "3"}, "entre −100 et 100"),
           ({"ux": "1", "uy": "1", "vx": "2", "vy": "1e3"}, "n’est pas un nombre"),
           ({"ux": "2", "uy": "-", "vx": "2", "vy": "3"}, "n’est pas un nombre")]
r_err = outil([["vecteurs", c] for c, _ in ERREURS])["out"]
for (c, mot), r in zip(ERREURS, r_err):
    ok("erreur" in r and mot in r["erreur"], f"outil : saisie {c} : {r.get('erreur')}")
r_pts = outil([["points", {"ax": "1", "ay": "2", "bx": "1", "by": "2", "cx": "3", "cy": "4"}]])["out"][0]
ok("confondus" in r_pts.get("nature", ""), "outil : points A et B confondus")

# Exemples de l'outil : justes et sans aucun calcul ni réponse de la page
PAIRES_PAGE = {frozenset(map(lambda t: (F(t[0]), F(t[1])), x)) for x in [
    FIG.EX1_Q3, FIG.EX1_Q4, (vec(A2, B2), vec(A2, C2)), FIG.EX2_UV, (vec(A3, B3), vec(A3, C3)), (ca, cb), (ab4, ac4),
    (vec(B4, A4), vec(B4, C4)), ((4, 2), (1, -2)), ((4, 2), (2, 1)), ((2, 2), (-2, 2))]}
r_ex = outil([[m_, c_] for _, m_, c_ in EXEMPLES])["out"]
ok(len(EXEMPLES) >= 5 and all("erreur" not in r for r in r_ex), "outil : exemples")
ANGLES_PAGE = {60, 135, 120, 90, 45}
for e_, r in zip(EXEMPLES, r_ex):
    paire = frozenset([(fr(r["u"][0]), fr(r["u"][1])), (fr(r["v"][0]), fr(r["v"][1]))])
    ok(paire not in PAIRES_PAGE, f"outil : l'exemple « {e_[0]} » reprend des vecteurs de la page")
    ok(fr(r["p"]) not in {10, 36, 16, 2, 15, -5, 18, 50, 25, 8, 49}, f"outil : l'exemple « {e_[0]} » donne un résultat de la page ({r['p']})")
    if e_[1] == "points":
        trio = {(F(e_[2][k + "x"].replace(",", ".").replace("−", "-")), F(e_[2][k + "y"].replace(",", ".").replace("−", "-"))) for k in "abc"}
        for pts_ in (FIG.EX2_PTS, FIG.EX3_PTS, FIG.EX4_PTS):
            ok(trio != {(F(a), F(b)) for a, b in pts_.values()}, f"outil : l'exemple « {e_[0]} » reprend les points de la page")
ok(r_ex[0]["formule"] == "u · v = −2" and r_ex[0]["angle"] is None, f"outil : premier exemple {r_ex[0]['formule']}")
ok({r["angle"] for r in r_ex} >= {90, 180} and any(e_[1] == "points" for e_ in EXEMPLES)
   and any("/" in "".join(e_[2].values()) for e_ in EXEMPLES) and any("," in "".join(e_[2].values()) for e_ in EXEMPLES),
   "outil : les exemples montrent l'orthogonalité, la colinéarité, trois points, des fractions et des décimaux")
ok(not ({r["angle"] for r in r_ex if r["angle"] is not None} & (ANGLES_PAGE - {90})), "outil : un exemple donne un angle de la page")
mjs = (FRONT / "scripts" / "ressources" / "outils.mjs").read_text(encoding="utf-8")
ok("'produit-scalaire': {" in mjs and "produitScalaireHtml" in mjs and INFO["outil"] == "produit-scalaire", "outil déclaré")
pre = subprocess.run(["node", "--input-type=module", "-e",
                      "import { produitScalaireHtml } from './scripts/ressources/produit-scalaire.mjs'; process.stdout.write(produitScalaireHtml())"],
                     cwd=FRONT, capture_output=True, text=True, encoding="utf-8")
ok(pre.returncode == 0 and r_ex[0]["html"] in pre.stdout, f"outil : HTML écrit au build {pre.stderr[:300]}")
ok(pre.stdout.count("data-ps-champ=") == 10 and pre.stdout.count("data-ps-exemple=") == len(EXEMPLES)
   and pre.stdout.count("data-ps-mode-bouton=") == 2 and pre.stdout.count("data-ps-groupe=") == 2, "outil : champs, exemples et modes")
css = (FRONT / "scripts" / "ressources" / "exercices.css").read_bytes()
ok(all(x in css for x in (b".ps__v::before", b".ps__v::after", b".ps__rad {", b".ps__angle::before", b".ps__graph .ps__svg", b".sr__saisie.ps__saisie")), "outil : style")
src_js = OUTIL.read_text(encoding="utf-8")
ok("\u202f" not in src_js and "\\u202f" in src_js, "outil : espace fine écrite en échappement")

# ---------------------------------------------------------------- 5. Référencement et forme
ok(len(INFO["titreSeo"]) <= 65, f"titreSeo trop long ({len(INFO['titreSeo'])})")
ok(140 <= len(INFO["description"]) <= 160, f"description : {len(INFO['description'])} caractères")
figs_info = INFO["figures"]
appels = [int(k) for k in re.findall(r"\[IMAGE_(\d+)\]", CORPS)]
ok(sorted(appels) == list(range(1, len(figs_info))) and appels == sorted(appels), f"appels d'images {appels} pour {len(figs_info)} figures")
ok(figs_info[-1].get("carte") and figs_info[-1]["nom"] == INFO["vignette"], "la carte doit être la dernière figure")
ok([f["nom"] for f in figs_info] == list(FIG.FIGURES), "ordre des figures : formulaire.md ≠ figures.py")
for f in figs_info:
    ok(len(f["alt"]) >= 60, f"alt trop court : {f['nom']}")
    png = ICI / "figures" / "images" / (f["nom"] + ".png")
    ok(png.exists(), f"image manquante : {png.name}")
    if png.exists():
        with Image.open(png) as im:
            ok(im.width <= 900, f"{png.name} : {im.width} px de large")
pngs = {p.stem for p in (ICI / "figures" / "images").glob("*.png")}
ok(pngs == {f["nom"] for f in figs_info}, f"images en trop : {pngs - {f['nom'] for f in figs_info}}")
for k in range(1, 5):
    ok(re.search(r"\[IMAGE_\d+\]", enonce(k)) is not None, f"Ex{k} : pas de schéma dans l'énoncé")
    ok(re.search(r"\[IMAGE_\d+\]", exo(k).split("[CORRECTION]")[1]) is not None, f"Ex{k} : pas de schéma dans le corrigé")
ok("sweelco" not in TEXTE.lower(), "nom interdit")
ok("brevet" not in TEXTE.lower(), "« brevet » : page de 1re")
ok(len(re.findall(r"^## Exercice \d+ :", CORPS, re.M)) == 4, "4 exercices")
ok(re.search(r"## Exercice 4 : [^\n]*\{Lycée\}\n\n\*[^*]*· Type bac ·", CORPS) is not None, "le dernier exercice doit être le type bac")
niveaux = re.findall(r"^\| (\d) \| [^|]+ \| ([^|]+) \|$", CORPS, re.M)
for k, niv in niveaux:
    ok(re.search(rf"## Exercice {k} :.*\n\n\*[^*]*· {niv.strip()} ·", CORPS) is not None, f"Ex{k} : niveau du tableau ≠ niveau de l'exercice")
ok(len(niveaux) == 4 and niveaux[-1][1].strip() == "Type bac", "tableau des exercices")
for k, th_ in re.findall(r"^\| (\d) \| ([^|]+) \| [^|]+ \|$", CORPS, re.M):
    ok(re.search(rf"^## Exercice {k} : {re.escape(th_.strip())} \{{Lycée\}}$", CORPS, re.M) is not None, f"Ex{k} : thème du tableau ≠ titre")
nq = 0
for bloc in CORPS.split("[CORRECTION]")[1:]:
    corr = bloc.split("[FIN_CORRECTION]")[0]
    for q in re.split(r"^#### ", corr, flags=re.M)[1:]:
        nq += 1
        titre = q.splitlines()[0]
        for boite in ("::: methode", "::: etape", "::: resultat", "::: attention Erreur fréquente"):
            ok(boite in q, f"« {titre} » : il manque {boite}")
exos = re.split(r"^## Exercice (\d+) :", CORPS, flags=re.M)
for i in range(1, len(exos), 2):
    k, txt = exos[i], exos[i + 1]
    posees = len(re.findall(r"^\d+\. ", txt.split("[CORRECTION]")[0], re.M))
    corrigees = len(re.findall(r"^#### Question ", txt, re.M))
    ok(posees == corrigees, f"Ex{k} : {posees} questions posées, {corrigees} corrigées")
ok(nq == 17, f"{nq} questions corrigées")
ok(CORPS.count("[ABONNEMENT]") == 1 and CORPS.count("[OUTIL]") == 1, "marqueurs ABONNEMENT / OUTIL")
ok(CORPS.index("## Exercice 2") < CORPS.index("[ABONNEMENT]") < CORPS.index("## Exercice 3"), "abonnement après l'exercice 2")
ok(CORPS.index("## Exercice 3") < CORPS.index("[OUTIL]") < CORPS.index("## Exercice 4"), "outil après l’exercice 3")
ecrit("Après l’exercice 3, un **calculateur gratuit**", CORPS, "conseil : place de l'outil")
for chemin in INFO["liees"]:
    ok((FRONT / "contenu" / chemin / "formulaire.md").exists(), f"page liée introuvable : {chemin}")
for lien in re.findall(r"\]\((/ressources-gratuites/[^)]*)\)", CORPS):
    ok(lien.endswith("/"), f"lien sans « / » final : {lien}")
    ok((FRONT / "contenu" / lien.removeprefix("/ressources-gratuites/").strip("/") / "formulaire.md").exists(), f"lien mort : {lien}")
retour = (FRONT / "contenu" / "exercices-corriges" / "suites-premiere" / "formulaire.md").read_text(encoding="utf-8")
ok('"exercices-corriges/produit-scalaire-premiere"' in retour, "lien retour depuis suites-premiere")
ok("’" in TEXTE and "'" not in re.sub(r"\$[^$]*\$", "", CORPS), "apostrophes typographiques")
ok("'" not in json.dumps({k: v for k, v in INFO.items() if k != "figures"}, ensure_ascii=False).replace("′", ""), "apostrophes typographiques (en-tête)")
ok(re.search(r"\b4 exercices\b", INFO["description"]) and re.search(r"\b4 exercices\b", INFO["chapo"]) and INFO["resume"].startswith("4 exercices"),
   "nombre d'exercices annoncé")
# chapitres liés : la construction (generer.mjs) refuse un chapitre inconnu du catalogue
ok(len(INFO["chapitresLies"]) == 2 and all(c_.startswith("premiere/") for c_ in INFO["chapitresLies"]), "chapitres liés de 1re")

print(f"{controles} contrôles ({nq} questions, {nb_relations} relations recalculées dont {nb_differents} « ≠ », {nb_identites} identités, "
      f"{nb_equivalences} équivalences, {nb_calculs} calculs de l'outil dont {nb_lignes} égalités recalculées, {nb_exacts} angles exacts, "
      f"{nb_approches} angles arrondis, {nb_nuls} vecteurs nuls), {len(erreurs)} erreur(s)")
for e in erreurs[:40]:
    print(" ✗", e)
sys.exit(1 if erreurs else 0)
