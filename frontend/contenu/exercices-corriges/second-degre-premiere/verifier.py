# -*- coding: utf-8 -*-
"""Vérification de la page « Exercices corrigés sur le second degré : 1re spécialité maths ».

    python -X utf8 contenu/exercices-corriges/second-degre-premiere/verifier.py

1. Recalcule par le calcul formel (sympy) chaque relation écrite dans la page :
   - égalités et inégalités entre nombres (discriminants, racines, images f(2),
     B(35)…) ; dans les étapes et les résultats, les noms Δ, α, β, x₁, x₂, x₀,
     a, b et c valent ce qu'ils valent dans la question où ils sont écrits ;
   - identités en x (formes canoniques, factorisations, développements) : les
     deux membres doivent être le même polynôme, et un « ≠ » entre deux
     expressions de x doit séparer deux polynômes différents ;
   - chaînes « ⟺ » d'inéquations : chaque ligne doit être équivalente à la
     précédente (même différence à un facteur près, sens retourné s'il est négatif) ;
   - chaque « ≈ » doit être l'arrondi exact ;
   - chaque tableau de signes ou de variations est refait à partir de sa fonction.
2. Refait chaque réponse par un calcul indépendant (racines, ensembles de
   solutions d'inéquations, sommets) à partir des données de figures/figures.py,
   ainsi que les erreurs fréquentes annoncées et la FAQ.
3. Contrôle les schémas : chaque courbe tracée est celle de la page, les racines,
   sommets et points sont placés où il faut, ce qu'ils écrivent est juste, et
   ceux des énoncés ne donnent pas la réponse.
4. Référencement et forme (titre, description, images, boîtes de chaque
   question, liens, 4 exercices dont le type bac en dernier, pas d'outil).
"""
import importlib.util
import json
import math
import re
import sys
from fractions import Fraction as F
from pathlib import Path

import sympy as sp
from PIL import Image
from sympy.parsing.sympy_parser import (implicit_multiplication_application, parse_expr, rationalize,
                                        standard_transformations)

ICI = Path(__file__).resolve().parent
FRONT = ICI.parents[2]
TEXTE = (ICI / "formulaire.md").read_text(encoding="utf-8")
INFO = json.loads(TEXTE.split("---")[1])
CORPS = TEXTE.split("<!-- optitab:1 -->", 1)[1]
spec = importlib.util.spec_from_file_location("fig", ICI / "figures" / "figures.py")
FIG = importlib.util.module_from_spec(spec)
spec.loader.exec_module(FIG)
erreurs = []
controles = 0
NB_EXOS, NB_QUESTIONS = 4, 16
X = sp.Symbol("x")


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
    corr = exo(k).split("[CORRECTION]")[1].split("[FIN_CORRECTION]")[0]
    return re.split(r"^#### Question ", corr, flags=re.M)[q]


def resultat(k, q):
    return question(k, q).split("::: resultat")[1].split("\n:::")[0]


def erreur(k, q):
    return question(k, q).split("::: attention Erreur fréquente")[1].split("\n:::")[0]


def ecrit(fragment, ou, quoi):
    ok(fragment in ou, f"{quoi} : « {fragment} » absent")


def arrondi(x, d):
    """Arrondi « au plus proche » (5 et plus : on monte), sans les surprises des flottants."""
    q = 10 ** d
    return F(math.floor(F(x) * q + F(1, 2)), q)


def poly(t):
    a, b, c = t
    return a * X ** 2 + b * X + c


# ---------------------------------------------------------------- données (figures.py) et fonctions de chaque exercice
fE1, gE1, hE1 = poly(FIG.EX1_F), poly(FIG.EX1_G), poly(FIG.h_trinome())
E2 = [poly(t) for t in FIG.EX2]
fE3, q2E3 = poly(FIG.EX3_F), poly(FIG.EX3_Q2)
(gauche3, droite3) = FIG.EX3_Q3
q3E3 = sp.expand(poly(gauche3) - (droite3[0] * X + droite3[1]))
dE3 = sp.expand(poly(FIG.EX3_P) - (FIG.EX3_D[0] * X + FIG.EX3_D[1]))
RE4 = FIG.EX4_PRIX * X
CE4 = X ** 2 + FIG.EX4_FIXE
BE4 = sp.expand(RE4 - CE4)
q4E4 = sp.expand(BE4 - FIG.EX4_SEUIL)
FONCTIONS = {1: {"f": fE1, "g": gE1, "h": hE1}, 2: {}, 3: {"f": fE3, "p": q2E3, "q": q3E3, "d": dE3}, 4: {"R": RE4, "C": CE4, "B": BE4, "T": q4E4}}


def coefs(p):
    a, b, c = (sp.Poly(p, X).coeff_monomial(m) for m in (X ** 2, X, 1))
    return a, b, c


def noms_trinome(p, ordre=True):
    """Noms d'une question sur le trinôme p : a, b, c, Δ et les racines (x₁ avec −√Δ, comme la formule)."""
    a, b, c = coefs(p)
    delta = b ** 2 - 4 * a * c
    n = {"a": a, "b": b, "c": c, "\\Delta": delta, "\\alpha": -b / (2 * a), "\\beta": p.subs(X, -b / (2 * a))}
    if delta > 0 and ordre:
        n["x_1"] = sp.nsimplify((-b - sp.sqrt(delta)) / (2 * a))
        n["x_2"] = sp.nsimplify((-b + sp.sqrt(delta)) / (2 * a))
    if delta == 0:
        n["x_0"] = -b / (2 * a)
    return n


NOMS = {(1, 1): noms_trinome(fE1), (1, 2): noms_trinome(fE1), (1, 3): noms_trinome(gE1),
        (1, 4): {"a": coefs(hE1)[0], "\\alpha": FIG.EX1_H_SOMMET[0], "\\beta": FIG.EX1_H_SOMMET[1]},
        (2, 1): noms_trinome(E2[0]), (2, 2): noms_trinome(E2[1]), (2, 3): noms_trinome(E2[2]),
        (2, 4): {**noms_trinome(E2[3], ordre=False), "x_1": 1, "x_2": sp.Rational(coefs(E2[3])[2], coefs(E2[3])[0])},
        (3, 1): noms_trinome(fE3), (3, 2): noms_trinome(q2E3), (3, 3): noms_trinome(q3E3), (3, 4): noms_trinome(dE3),
        (4, 1): {}, (4, 2): {"a": coefs(BE4)[0]}, (4, 3): noms_trinome(BE4), (4, 4): noms_trinome(q4E4)}

# ---------------------------------------------------------------- 1. Relations (sympy)
TR = standard_transformations + (implicit_multiplication_application, rationalize)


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


def sympy_de(e, noms, fonctions):
    """Fragment LaTeX → expression sympy en x (noms remplacés par leur valeur, f(…) calculé), ou None."""
    e = e.strip().rstrip(".,;:")
    if not e:
        return None
    for nom_ in sorted(noms, key=len, reverse=True):
        e = re.sub(rf"(?<![A-Za-z\\]){re.escape(nom_)}(?![A-Za-z'′_])", lambda _m, v=noms[nom_]: f"({v})", e)
    for nom_ in fonctions:
        e = re.sub(rf"(?<![A-Za-z\\_]){nom_}\(", f"Fn_{nom_}(", e)
    try:
        e = (e.replace("\\left", "").replace("\\right", "").replace("\\,", "").replace("{,}", ".")
             .replace("\\times", "*").replace("\\div", "/").replace("−", "-"))
        e = commande(e, r"\\[dt]?frac", 2, "(({0})/({1}))")
        e = commande(e, r"\\sqrt", 1, "sqrt({0})")
        e = re.sub(r"\^\{([^{}]*)\}", r"**(\1)", e).replace("^", "**")
    except (ValueError, IndexError):
        return None
    if "\\" in e or "{" in e or "}" in e:
        return None
    if not set(re.findall(r"[A-Za-z_]\w*", e)) <= {"x", "sqrt"} | {f"Fn_{n}" for n in fonctions}:
        return None
    if not re.fullmatch(r"[\w.\s+\-*/()]+", e):
        return None
    local = {"x": X, "sqrt": sp.sqrt, **{f"Fn_{n}": sp.Lambda(X, p) for n, p in fonctions.items()}}
    try:
        return parse_expr(e, local_dict=local, transformations=TR)
    except Exception:  # noqa: BLE001 — tout fragment illisible est ignoré
        return None


OPS = r"(=|<|>|\\approx|\\neq|\\leqslant|\\geqslant)"
FLIP = {"<": ">", ">": "<", "\\leqslant": "\\geqslant", "\\geqslant": "\\leqslant"}
nb_relations = nb_identites = nb_differents = nb_arrondis = nb_equivalences = 0


def decimales(texte):
    """Nombre de décimales d'un nombre écrit seul (0{,}27 → 2 ; 36 → 0), None sinon."""
    m = re.fullmatch(r"\s*\d[\d\\,\s]*?(\{,\}(\d+))?\s*", texte)
    return (len(m.group(2)) if m.group(2) else 0) if m else None


def compare(a, op, b):
    a, b = float(a), float(b)
    return {"<": a < b, ">": a > b, "\\leqslant": a <= b, "\\geqslant": a >= b}[op]


def relations_seg(seg, noms, fonctions, ou):
    """Contrôle chaque relation d'un segment ; renvoie le nombre de relations recalculées."""
    global nb_relations, nb_identites, nb_differents, nb_arrondis
    n = 0
    for partie in re.split(r"\\iff(?:\{\})?", seg):
        morceaux = re.split(OPS, partie)
        textes = morceaux[0::2]
        valeurs = [sympy_de(t, noms, fonctions) for t in textes]
        for i, op in enumerate(morceaux[1::2]):
            a, b = valeurs[i], valeurs[i + 1]
            if a is None or b is None:
                continue
            quoi = f"{ou} : {textes[i].strip()} {op} {textes[i + 1].strip()}"
            en_x = (X in a.free_symbols, X in b.free_symbols)
            if any(en_x):
                if not all(en_x) or op not in ("=", r"\neq"):
                    continue  # équation ou inéquation d'inconnue x : une condition, pas une égalité à vérifier
                n += 1
                nb_relations += 1
                nb_identites += 1
                if op == "=":
                    ok(sp.expand(a - b) == 0, f"identité fausse, {quoi}")
                else:
                    nb_differents += 1
                    ok(sp.expand(a - b) != 0, f"« ≠ » faux, {quoi}")
                continue
            n += 1
            nb_relations += 1
            if op == "=":
                ok(sp.simplify(a - b) == 0, f"égalité fausse, {quoi} ({float(a)} ≠ {float(b)})")
            elif op == r"\neq":
                nb_differents += 1
                ok(sp.simplify(a - b) != 0, f"« ≠ » faux, {quoi}")
            elif op == r"\approx":
                d = decimales(textes[i + 1])
                ok(d is not None, f"valeur approchée sans nombre arrondi à droite, {quoi}")
                if d is not None:
                    nb_arrondis += 1
                    ok(sp.simplify(a - b) != 0 and arrondi(float(a), d) == F(str(b)), f"arrondi faux, {quoi} (valeur {float(a):.5f})")
            else:
                ok(compare(a, op, b), f"inégalité fausse, {quoi}")
    return n


def lignes_bloc(b, noms, fonctions):
    """Lignes d'un bloc $$…$$ ; une ligne « &= … » continue la précédente (son dernier membre lisible)."""
    b = re.sub(r"\\(begin|end)\{aligned\}", " ", b)
    sortie, prec = [], None
    for ligne in re.split(r"\\\\", b):
        ligne = re.sub(r"^(=|\\approx|\\neq)\{\}", r"\1", ligne.replace("&", " ").strip())  # « ={} & … »
        if not ligne:
            continue
        if re.match(r"^(=|\\approx|\\neq)", ligne) and prec is not None:
            ligne = prec + " " + ligne
        sortie.append(ligne)
        membres = re.split(OPS, ligne)[0::2]
        prec = next((m for m in reversed(membres) if sympy_de(m, noms, fonctions) is not None), None)
    return sortie


def equivalences(b, noms, fonctions, ou):
    """Bloc « ⟺ » : chaque inéquation équivaut à la précédente."""
    global nb_relations, nb_equivalences
    lignes = [l.replace("&", " ").strip() for l in re.split(r"\\\\", re.sub(r"\\(begin|end)\{aligned\}", " ", b))]
    lignes = [re.sub(r"^\\iff(\{\})?", "", l).strip() for l in lignes if l.strip()]
    prec, n = None, 0
    for l in lignes:
        m = re.split(r"(<|>|\\leqslant|\\geqslant)", l)
        A = sympy_de(m[0], noms, fonctions) if len(m) == 3 else None
        B = sympy_de(m[2], noms, fonctions) if len(m) == 3 else None
        ok(A is not None and B is not None, f"{ou} : ligne illisible dans une chaîne d'équivalences : {l}")
        if A is None or B is None:
            return n
        D, op = sp.expand(A - B), m[1]
        if prec is not None:
            r = sp.simplify(D / prec[0])
            ok(r.is_number and r != 0, f"{ou} : « {l} » n'équivaut pas à la ligne précédente")
            if r.is_number and r != 0:
                ok(op == (prec[1] if r > 0 else FLIP[prec[1]]), f"{ou} : sens de l'inégalité dans « {l} »")
            n += 1
            nb_relations += 1
            nb_equivalences += 1
        prec = (D, op)
    return n


def relations(texte, noms, fonctions, ou, blocs=True):
    """Toutes les relations d'un texte ; chaque bloc de calcul $$…$$ doit en contenir au moins une."""
    for b in re.findall(r"\$\$(.+?)\$\$", texte, re.S):
        if "\\iff" in b:
            n = equivalences(b, noms, fonctions, ou)
        else:
            n = sum(relations_seg(ligne, noms, fonctions, ou) for ligne in lignes_bloc(b, noms, fonctions))
        if blocs:
            ok(n > 0, f"{ou} : bloc de calcul non contrôlé : {b.strip()[:60]}")
    for seg in re.findall(r"\$([^$]+)\$", re.sub(r"\$\$.+?\$\$", " ", texte, flags=re.S)):
        relations_seg(seg, noms, fonctions, ou)


def boites(texte):
    """Découpe un texte en morceaux (type de la boîte la plus extérieure, texte) ; hors boîte : « libre »."""
    morceaux, pile, courant, type_ = [], [], [], "libre"
    for ligne in texte.splitlines():
        m = re.match(r"^::: (\w+)", ligne)
        if m:
            if not pile:
                morceaux.append((type_, "\n".join(courant)))
                courant, type_ = [], m.group(1)
            pile.append(m.group(1))
        elif ligne.strip() == ":::" and pile:
            pile.pop()
            if not pile:
                courant.append(ligne)
                morceaux.append((type_, "\n".join(courant)))
                courant, type_ = [], "libre"
                continue
        courant.append(ligne)
    morceaux.append((type_, "\n".join(courant)))
    ok(not pile, "boîte « ::: » non refermée")
    return morceaux


for k in range(1, NB_EXOS + 1):
    relations(enonce(k), {}, FONCTIONS[k], f"Ex{k} énoncé")
    nq = len(re.findall(r"^#### Question ", exo(k), re.M))
    for q in range(1, nq + 1):
        for type_, txt in boites(question(k, q)):
            # les méthodes et les erreurs fréquentes parlent de a, b, Δ… en général : seules les fonctions y sont connues
            noms = NOMS[(k, q)] if type_ in ("etape", "resultat", "libre") else {}
            relations(txt, noms, FONCTIONS[k], f"Ex{k} Q{q} ({type_})")
ok(nb_relations >= 229, f"seulement {nb_relations} relations recalculées dans la page")
SEUILS = (nb_relations, nb_identites, nb_equivalences, nb_arrondis, nb_differents)
# chaque « ≈ » de la page est suivi d'un nombre
for m in re.finditer(r"\\approx\s*([^$]*)\$", CORPS):
    if m.group(1).strip():
        ok(decimales(re.split(r"\\\\|\n", m.group(1))[0]) is not None, f"« ≈ » sans nombre : {m.group(0)[:40]}")

# ---------------------------------------------------------------- tableaux de signes et de variations
nb_tableaux = 0


def valeur_tab(v, noms):
    v = v.strip()
    if v in ("-\\infty", "+\\infty"):
        return sp.oo if v[0] == "+" else -sp.oo
    return sympy_de(v, noms, {})


def points(lo, hi, n=9):
    lo = hi - 4 if lo == -sp.oo else lo
    hi = lo + 4 if hi == sp.oo else hi
    return [lo + (hi - lo) * sp.Rational(j, n + 1) for j in range(1, n + 1)]


def controle_tableau(tab, noms, fonctions, ou):
    global nb_tableaux
    nb_tableaux += 1
    lignes = [l for l in tab.strip().splitlines() if l.strip()]
    ok(lignes[0].startswith("x : "), f"{ou} : première ligne du tableau")
    xs = [valeur_tab(v, noms) for v in lignes[0].split(" : ", 1)[1].split(",")]
    ok(all(v is not None for v in xs), f"{ou} : valeurs de x illisibles")
    if any(v is None for v in xs):
        return
    ok(all(xs[i] < xs[i + 1] for i in range(len(xs) - 1)), f"{ou} : valeurs de x non rangées dans l'ordre croissant")
    for l in lignes[1:]:
        lab, reste = l.split(" : ", 1)
        p = sympy_de(lab, {}, fonctions)
        ok(p is not None and X in p.free_symbols, f"{ou} : fonction du tableau illisible : {lab}")
        if p is None:
            continue
        items = [s.strip() for s in reste.split(",")]
        if any("/" in s for s in items):                       # ligne de variations
            ok(len(items) == len(xs), f"{ou} : {len(items)} cases de variations pour {len(xs)} valeurs")
            for s, xv in zip(items, xs):
                pos, val = s.split("/", 1)
                if xv.is_finite:
                    v = sympy_de(val, {}, {})
                    ok(v is not None and sp.simplify(v - p.subs(X, xv)) == 0, f"{ou} : {lab} en {xv} vaut {p.subs(X, xv)}, pas « {val} »")
                else:
                    ok(val == "", f"{ou} : pas de limite en 1re ({val})")
            for i in range(len(xs) - 1):
                monte = items[i][0] == "-" and items[i + 1][0] == "+"
                ok(monte or (items[i][0] == "+" and items[i + 1][0] == "-"), f"{ou} : flèche impossible entre {xs[i]} et {xs[i + 1]}")
                ps = [xs[i] if xs[i].is_finite else None] + points(xs[i], xs[i + 1]) + [xs[i + 1] if xs[i + 1].is_finite else None]
                vs = [p.subs(X, t) for t in ps if t is not None]
                ok(all((vs[j + 1] > vs[j]) == monte and vs[j + 1] != vs[j] for j in range(len(vs) - 1)),
                   f"{ou} : sens de variation faux entre {xs[i]} et {xs[i + 1]}")
        else:                                                   # ligne de signes
            ok(len(items) == 2 * len(xs) - 1, f"{ou} : {len(items)} cases de signes pour {len(xs)} valeurs")
            for i, xv in enumerate(xs):
                s = items[2 * i]
                if xv.is_finite:
                    ok((s == "z") == (sp.simplify(p.subs(X, xv)) == 0), f"{ou} : {lab} en {xv} : « {s} »")
                else:
                    ok(s == "", f"{ou} : case en l'infini")
            for i in range(len(xs) - 1):
                s = items[2 * i + 1]
                ok(s in "+-" and s != "", f"{ou} : signe illisible « {s} »")
                ok(all((p.subs(X, t) > 0) == (s == "+") and p.subs(X, t) != 0 for t in points(xs[i], xs[i + 1])),
                   f"{ou} : signe faux entre {xs[i]} et {xs[i + 1]}")
                ok(sp.solveset(p, X, sp.Interval.open(xs[i], xs[i + 1])) == sp.S.EmptySet, f"{ou} : une racine oubliée entre {xs[i]} et {xs[i + 1]}")


for k in range(1, NB_EXOS + 1):
    nq = len(re.findall(r"^#### Question ", exo(k), re.M))
    for q in range(1, nq + 1):
        for tab in re.findall(r"^::: tableau\n(.*?)^:::$", question(k, q), re.M | re.S):
            controle_tableau(tab, NOMS[(k, q)], FONCTIONS[k], f"Ex{k} Q{q} tableau")
ok(nb_tableaux == 9 and CORPS.count("::: tableau") == 9, f"{nb_tableaux} tableaux contrôlés")

# ---------------------------------------------------------------- 2. Chaque réponse, recalculée
def racines(p):
    return sorted(sp.solve(p, X), key=float)


def sol(ineq):
    return sp.solve_univariate_inequality(ineq, X, relational=False)


# Exercice 1
ok(FIG.sommet(FIG.EX1_F) == (2, -2) and sp.expand(2 * (X - 2) ** 2 - 2 - fE1) == 0, "Ex1 Q1 : forme canonique de f")
ok(sp.solve(sp.diff(fE1, X)) == [2] and fE1.subs(X, 2) == -2 and coefs(fE1)[0] > 0, "Ex1 Q1 : minimum −2 en 2")
ecrit("$f(x) = 2(x - 2)^2 - 2$", resultat(1, 1), "Ex1 Q1")
ecrit("$S(2\\,;-2)$", resultat(1, 1), "Ex1 Q1")
ecrit("minimum égal à $-2$, atteint en $x = 2$", resultat(1, 1), "Ex1 Q1")
ok(sp.expand(2 * (X + 2) ** 2 - 2 - fE1) != 0, "Ex1 Q1 : l'erreur de signe donne une autre fonction")
ecrit("décroissante sur $]-\\infty\\,;2]$ et croissante sur $[2\\,;+\\infty[$", resultat(1, 2), "Ex1 Q2")
ecrit("f(x) : +/, -/-2, +/", question(1, 2), "Ex1 Q2 : tableau")
ok(FIG.sommet(FIG.EX1_G) == (3, 4) and sp.expand(-(X - 3) ** 2 + 4 - gE1) == 0 and coefs(gE1)[0] < 0, "Ex1 Q3 : forme canonique de g")
ecrit("$g(x) = -(x - 3)^2 + 4$", resultat(1, 3), "Ex1 Q3")
ecrit("maximum vaut $4$, atteint en $x = 3$", resultat(1, 3), "Ex1 Q3")
ecrit("g(x) : -/, +/4, -/", question(1, 3), "Ex1 Q3 : tableau")
ok(FIG.h_trinome() == (2, -4, 5), "Ex1 Q4 : h(x) = 2x² − 4x + 5")
ok(hE1.subs(X, FIG.EX1_H_POINT[0]) == FIG.EX1_H_POINT[1] and FIG.sommet(FIG.h_trinome()) == FIG.EX1_H_SOMMET, "Ex1 Q4 : h passe par A et a pour sommet S")
ok(hE1.subs(X, 2) == 5, "Ex1 Q4 : A′(2 ; 5)")
ecrit("$h(x) = 2(x - 1)^2 + 3 = 2x^2 - 4x + 5$", resultat(1, 4), "Ex1 Q4")
ok(((X - 1) ** 2 + 3).subs(X, 0) == 4, "Ex1 Q4 : l'erreur passe par (0 ; 4)")
ecrit("$(0\\,;4)$", erreur(1, 4), "Ex1 Q4 : erreur")
for frag in ("$f(x) = 2x^2 - 8x + 6$", "$g(x) = -x^2 + 6x - 5$", "$S(1\\,;3)$", "$A(0\\,;5)$"):
    ecrit(frag, enonce(1), "Ex1 : données")
# Exercice 2
ok(racines(E2[0]) == [-3, sp.Rational(1, 2)] and NOMS[(2, 1)]["\\Delta"] == 49, "Ex2 Q1 : Δ = 49, racines −3 et 1/2")
ok(sp.expand((X + 3) * (2 * X - 1) - E2[0]) == 0, "Ex2 Q1 : factorisation")
ecrit("$S = \\left\\{-3\\,;\\dfrac{1}{2}\\right\\}$", resultat(2, 1), "Ex2 Q1")
ecrit("$2x^2 + 5x - 3 = (x + 3)(2x - 1)$", resultat(2, 1), "Ex2 Q1")
ok(5 ** 2 - 4 * 2 * 3 == 1 != 49, "Ex2 Q1 : l'erreur de signe donnerait 1")
ok(racines(E2[1]) == [sp.Rational(2, 3)] and NOMS[(2, 2)]["\\Delta"] == 0 and sp.expand((3 * X - 2) ** 2 - E2[1]) == 0, "Ex2 Q2 : racine double 2/3")
ecrit("$S = \\left\\{\\dfrac{2}{3}\\right\\}$", resultat(2, 2), "Ex2 Q2")
ok(-12 ** 2 - 4 * 9 * 4 < 0, "Ex2 Q2 : l'erreur −12² donne un discriminant négatif")
ok(sp.solveset(E2[2], X, sp.S.Reals) == sp.S.EmptySet and NOMS[(2, 3)]["\\Delta"] == -3, "Ex2 Q3 : aucune racine réelle")
ok(FIG.sommet(FIG.EX2[2]) == (F(-1, 2), F(3, 4)), "Ex2 Q3 : minimum 3/4 en −1/2")
ecrit("$S = \\varnothing$", resultat(2, 3), "Ex2 Q3")
ok(sum(FIG.EX2[3]) == 0 and racines(E2[3]) == [sp.Rational(-3, 2), 1], "Ex2 Q4 : racine évidente 1 et −3/2")
ok(E2[3].subs(X, sp.Rational(3, 2)) == 3, "Ex2 Q4 : l'erreur 3/2 donne 3 ≠ 0")
ecrit("$S = \\left\\{-\\dfrac{3}{2}\\,;1\\right\\}$", resultat(2, 4), "Ex2 Q4")
for frag in ("$2x^2 + 5x - 3 = 0$", "$9x^2 - 12x + 4 = 0$", "$x^2 + x + 1 = 0$", "$2x^2 + x - 3 = 0$"):
    ecrit(frag, enonce(2), "Ex2 : données")
# Exercice 3
ok(racines(fE3) == [-1, 3] and sol(fE3 > 0) == sp.Interval.open(-1, 3), "Ex3 Q1 : f > 0 sur ]−1 ; 3[")
ok(sol(fE3 < 0) == sp.Union(sp.Interval.open(-sp.oo, -1), sp.Interval.open(3, sp.oo)), "Ex3 Q1 : f < 0 à l'extérieur")
ok(sp.expand(-(X + 1) * (X - 3) - fE3) == 0, "Ex3 Q1 : factorisation")
ecrit("$f(x) > 0$ pour $x \\in \\left]-1\\,;3\\right[$", resultat(3, 1), "Ex3 Q1")
ecrit("$f(x) < 0$ pour $x \\in \\left]-\\infty\\,;-1\\right[ \\cup \\left]3\\,;+\\infty\\right[$", resultat(3, 1), "Ex3 Q1")
ok(sol(q2E3 < 0) == sp.Interval.open(2 - sp.sqrt(3), 2 + sp.sqrt(3)), "Ex3 Q2 : ]2 − √3 ; 2 + √3[")
ecrit("$S = \\left]2 - \\sqrt{3}\\,;2 + \\sqrt{3}\\right[$", resultat(3, 2), "Ex3 Q2")
ok(sol(poly(gauche3) < droite3[0] * X + droite3[1]) == sp.Interval.open(-2, 3), "Ex3 Q3 : ]−2 ; 3[")
ok(sp.expand(q3E3 - (X ** 2 - X - 6)) == 0, "Ex3 Q3 : trinôme x² − x − 6")
ecrit("$S = \\left]-2\\,;3\\right[$", resultat(3, 3), "Ex3 Q3")
ok(sol(poly(FIG.EX3_P) < FIG.EX3_D[0] * X + FIG.EX3_D[1]) == sp.Interval.open(-1, 2), "Ex3 Q4 : P sous D sur ]−1 ; 2[")
ok([(r, r + 1) for r in racines(dE3)] == [(-1, 0), (2, 3)], "Ex3 Q4 : points d'intersection")
ecrit("$\\mathcal{P}$ est au-dessous de $\\mathcal{D}$ sur $\\left]-1\\,;2\\right[$", resultat(3, 4), "Ex3 Q4")
ecrit("$(-1\\,;0)$ et $(2\\,;3)$", resultat(3, 4), "Ex3 Q4")
for frag in ("$f(x) = -x^2 + 2x + 3$", "$x^2 - 4x + 1 < 0$", "$x^2 + 2x < 3x + 6$", "$y = x^2 - 1$", "$y = x + 1$"):
    ecrit(frag, enonce(3), "Ex3 : données")
# Exercice 4
ok(sp.expand(BE4 - (-X ** 2 + 70 * X - 600)) == 0 and sp.expand(-(X - 10) * (X - 60) - BE4) == 0, "Ex4 Q1-Q2 : B(x)")
ecrit("$R(x) = 70x$ et $B(x) = -x^2 + 70x - 600$", resultat(4, 1), "Ex4 Q1")
ok(sol(BE4 > 0).intersect(sp.Interval(0, FIG.EX4_XMAX)) == sp.Interval.open(10, 60), "Ex4 Q2 : bénéfice positif sur ]10 ; 60[")
entiers = [n for n in range(0, FIG.EX4_XMAX + 1) if BE4.subs(X, n) > 0]
ok(entiers[0] == 11 and entiers[-1] == 59, "Ex4 Q2 : de 11 à 59 lampes")
ecrit("entre $11$ et $59$ lampes", resultat(4, 2), "Ex4 Q2")
ok(FIG.sommet(FIG.B4) == (35, 625) and sp.expand(-(X - 35) ** 2 + 625 - BE4) == 0, "Ex4 Q3 : sommet (35 ; 625)")
ok(max(BE4.subs(X, n) for n in range(0, 61)) == 625 == BE4.subs(X, 35), "Ex4 Q3 : maximum sur les entiers")
ecrit("maximal pour $35$ lampes vendues ; il vaut alors $625$ €", resultat(4, 3), "Ex4 Q3")
ok(BE4.subs(X, 0) == -600 and BE4.subs(X, 60) == 0, "Ex4 Q3 : B(0) et B(60)")
ok(sol(BE4 >= FIG.EX4_SEUIL) == sp.Interval(20, 50), "Ex4 Q4 : B ≥ 400 sur [20 ; 50]")
ok(sol((X - 35) ** 2 <= 225) == sp.Interval(20, 50) and 625 - 400 == 225 == 15 ** 2, "Ex4 Q4 : par la forme canonique")
ecrit("$(x - 35)^2 \\leqslant 225$", question(4, 4), "Ex4 Q4 : forme canonique")
ecrit("$-15 \\leqslant x - 35 \\leqslant 15$", question(4, 4), "Ex4 Q4 : forme canonique")
ecrit("$B(x) \\geqslant 400$ pour $20 \\leqslant x \\leqslant 50$", resultat(4, 4), "Ex4 Q4")
for frag in ("$C(x) = x^2 + 600$", "$70$ €", "$0 \\leqslant x \\leqslant 60$", "$B(x) = -x^2 + 70x - 600$", "$B(x) = -(x - 10)(x - 60)$", "$400$ €"):
    ecrit(frag, enonce(4), "Ex4 : données")
ok((FIG.EX4_PRIX, FIG.EX4_FIXE, FIG.EX4_XMAX, FIG.EX4_SEUIL) == (70, 600, 60, 400), "Ex4 : données des schémas")

# FAQ (exemples différents de ceux des exercices)
faq = " ".join(r for _, r in INFO["faq"])
ok(racines(3 * X ** 2 - 7 * X + 2) == [sp.Rational(1, 3), 2] and 49 - 24 == 25, "FAQ 1")
ecrit("Δ = 49 − 24 = 25, donc x = (7 − 5)/6 = 1/3 ou x = (7 + 5)/6 = 2", faq, "FAQ 1")
ok(sp.expand((X + 3) ** 2 - 8 - (X ** 2 + 6 * X + 1)) == 0 and 9 - 18 + 1 == -8, "FAQ 2")
ecrit("α = −3 et β = 9 − 18 + 1 = −8, donc x² + 6x + 1 = (x + 3)² − 8", faq, "FAQ 2")
p3 = -2 * X ** 2 + 8 * X + 1
ok(sp.solve(sp.diff(p3, X)) == [2] and p3.subs(X, 2) == 9 == -8 + 16 + 1, "FAQ 3")
ecrit("maximum f(2) = −8 + 16 + 1 = 9, atteint en x = 2", faq, "FAQ 3")
ok(sol(X ** 2 < 4 * X) == sp.Interval.open(0, 4), "FAQ 4")
ecrit("x(x − 4) < 0 : les racines sont 0 et 4, a = 1 > 0, donc S = ]0 ; 4[", faq, "FAQ 4")
ok(racines(X ** 2 - 7 * X + 10) == [2, 5], "FAQ 5")
ecrit("pour x² − 7x + 10, la somme 7 et le produit 10 donnent les racines 2 et 5", faq, "FAQ 5")
ok(sp.expand(X ** 2 - (3 * X - 2) - (X - 1) * (X - 2)) == 0 and sol(X ** 2 < 3 * X - 2) == sp.Interval.open(1, 2), "FAQ 6")
ecrit("x² − (3x − 2) = x² − 3x + 2 = (x − 1)(x − 2) est négative entre 1 et 2", faq, "FAQ 6")
for calcul in ("49 - 24", "9 - 18 + 1", "-8 + 16 + 1", "x(x - 4)", "x^2 - 7x + 10", "x^2 - 3x + 2", "3x^2 - 7x"):
    ok(calcul not in CORPS, f"la FAQ reprend un calcul des exercices : {calcul}")
ok(len(INFO["faq"]) == 6, "6 questions de FAQ")
formulaire = (FRONT / "contenu" / "formulaires" / "second-degre" / "formulaire.md").read_text(encoding="utf-8")
for exemple in ("2x^2 - 3x - 2", "2x² − 3x − 2"):
    ok(exemple not in TEXTE, f"exemple déjà pris par le formulaire du second degré : {exemple}")
ok("x^2 - 5x + 4" in formulaire and "x^2 - 5x + 4" not in CORPS, "racine évidente : exemple du formulaire non repris")

# ---------------------------------------------------------------- 3. Schémas
figs = FIG.FIGURES
noms = [f["nom"] for f in INFO["figures"]]
# où est chaque image : énoncé (k, 0) ou question (k, q)
place = {}
for k in range(1, NB_EXOS + 1):
    for i in map(int, re.findall(r"\[IMAGE_(\d+)\]", enonce(k))):
        place[noms[i - 1]] = (k, 0)
    for q in range(1, len(re.findall(r"^#### Question ", exo(k), re.M)) + 1):
        for i in map(int, re.findall(r"\[IMAGE_(\d+)\]", question(k, q))):
            place[noms[i - 1]] = (k, q)
ok(len(place) == len(noms) - 1, "chaque image est placée une fois")

# chaque courbe tracée est celle de la page
COURBES = {"parabole-p-sommet-s-1-3-passant-par-a-0-5": FIG.h_trinome(),
           "parabole-f-sommet-s-2-moins-2-minimum-axe-x-egal-2": FIG.EX1_F,
           "parabole-g-tournee-vers-le-bas-maximum-4-en-x-egal-3": FIG.EX1_G,
           "fonction-h-2-x-moins-1-au-carre-plus-3-point-symetrique": FIG.h_trinome(),
           "racines-moins-3-et-un-demi-discriminant-49": FIG.EX2[0],
           "racine-double-deux-tiers-discriminant-nul": FIG.EX2[1],
           "aucune-racine-discriminant-negatif-minimum-trois-quarts": FIG.EX2[2],
           "racine-evidente-1-produit-des-racines-moins-trois-demis": FIG.EX2[3],
           "signe-de-moins-x2-plus-2x-plus-3-positif-entre-moins-1-et-3": FIG.EX3_F,
           "inequation-x2-moins-4x-plus-1-negatif-entre-2-moins-et-2-plus-racine-3": FIG.EX3_Q2,
           "inequation-x2-moins-x-moins-6-negatif-entre-moins-2-et-3": (1, -1, -6),
           "position-parabole-et-droite-p-sous-d-entre-moins-1-et-2": FIG.EX3_P,
           "signe-du-benefice-positif-entre-10-et-60-lampes": FIG.B4,
           "benefice-maximal-625-euros-pour-35-lampes": FIG.B4,
           "benefice-au-moins-400-euros-entre-20-et-50-lampes": FIG.B4}
for nom_, t in COURBES.items():
    ecrit(FIG.expr(t), figs[nom_], f"schéma {nom_} : courbe")
    ok(figs[nom_].count(r"\addplot[courbe") == 1, f"schéma {nom_} : une seule parabole")
ok(sp.expand(poly(COURBES["inequation-x2-moins-x-moins-6-negatif-entre-moins-2-et-3"]) - q3E3) == 0, "schéma Ex3 Q3 : trinôme")
ecrit("{x + 1}", figs["position-parabole-et-droite-p-sous-d-entre-moins-1-et-2"], "schéma Ex3 Q4 : droite D")
ecrit("{70*x}", figs["recette-et-cout-benefice-nul-pour-10-et-60-lampes"], "schéma Ex4 : recette")
ecrit("{x^2 + 600}", figs["recette-et-cout-benefice-nul-pour-10-et-60-lampes"], "schéma Ex4 : coût")


def pnt(x, y):
    return f"{{{x}}}{{{y}}}"


# points placés (racines, sommets, points donnés), recalculés
PLACES = {"parabole-p-sommet-s-1-3-passant-par-a-0-5": [pnt(1, 3), pnt(0, 5)],
          "parabole-f-sommet-s-2-moins-2-minimum-axe-x-egal-2": [pnt(*FIG.sommet(FIG.EX1_F))],
          "parabole-g-tournee-vers-le-bas-maximum-4-en-x-egal-3": [pnt(*FIG.sommet(FIG.EX1_G))],
          "fonction-h-2-x-moins-1-au-carre-plus-3-point-symetrique": [pnt(1, 3), pnt(0, 5), pnt(2, 5)],
          "racines-moins-3-et-un-demi-discriminant-49": [pnt(FIG.f4(r), 0) for r in racines(E2[0])],
          "racine-double-deux-tiers-discriminant-nul": [pnt(FIG.f4(r), 0) for r in racines(E2[1])],
          "aucune-racine-discriminant-negatif-minimum-trois-quarts": [pnt(FIG.f4(F(-1, 2)), FIG.f4(F(3, 4)))],
          "racine-evidente-1-produit-des-racines-moins-trois-demis": [pnt(FIG.f4(r), 0) for r in racines(E2[3])],
          "signe-de-moins-x2-plus-2x-plus-3-positif-entre-moins-1-et-3": [pnt(r, 0) for r in racines(fE3)],
          "inequation-x2-moins-4x-plus-1-negatif-entre-2-moins-et-2-plus-racine-3": [pnt(FIG.f4(r), FIG.f4(s)) for r, s in [sorted(sp.solve(q2E3, X), key=float)]],
          "inequation-x2-moins-x-moins-6-negatif-entre-moins-2-et-3": [pnt(*racines(q3E3))],
          "position-parabole-et-droite-p-sous-d-entre-moins-1-et-2": [pnt(r, r + 1) for r in racines(dE3)],
          "recette-et-cout-benefice-nul-pour-10-et-60-lampes": [pnt(r, RE4.subs(X, r)) for r in racines(BE4)],
          "signe-du-benefice-positif-entre-10-et-60-lampes": [pnt(r, 0) for r in racines(BE4)],
          "benefice-maximal-625-euros-pour-35-lampes": [pnt(*FIG.sommet(FIG.B4))],
          "benefice-au-moins-400-euros-entre-20-et-50-lampes": [pnt(r, FIG.EX4_SEUIL) for r in racines(q4E4)] + [pnt(*racines(q4E4))]}
for nom_, frags in PLACES.items():
    for x_ in frags:
        ecrit(x_, figs[nom_], f"schéma {nom_} : point")
ok(all(CE4.subs(X, r) == RE4.subs(X, r) for r in racines(BE4)), "schéma Ex4 : la recette égale le coût en 10 et 60")
ok(r"\sol{0.2679}{3.7321}" in figs["inequation-x2-moins-4x-plus-1-negatif-entre-2-moins-et-2-plus-racine-3"], "schéma Ex3 Q2 : intervalle solution")
ok(r"\sol{-2}{3}" in figs["inequation-x2-moins-x-moins-6-negatif-entre-moins-2-et-3"], "schéma Ex3 Q3 : intervalle solution")
ok(r"\sol{20}{50}" in figs["benefice-au-moins-400-euros-entre-20-et-50-lampes"], "schéma Ex4 Q4 : intervalle solution")
ok("domain=-1:2" in figs["position-parabole-et-droite-p-sous-d-entre-moins-1-et-2"], "schéma Ex3 Q4 : zone entre −1 et 2")
ok("domain=10:60" in figs["recette-et-cout-benefice-nul-pour-10-et-60-lampes"], "schéma Ex4 Q1 : zone entre 10 et 60")
# ce que les schémas écrivent
for nom_, frag in {
        "parabole-p-sommet-s-1-3-passant-par-a-0-5": ["$S(1\\,;3)$", "$A(0\\,;5)$"],
        "parabole-f-sommet-s-2-moins-2-minimum-axe-x-egal-2": ["$S(2\\,;-2)$", "$x = 2$", "$a = 2 > 0$", "{$1$}", "{$3$}"],
        "parabole-g-tournee-vers-le-bas-maximum-4-en-x-egal-3": ["$S(3\\,;4)$", "$x = 3$", "$a = -1 < 0$", "{$1$}", "{$5$}"],
        "fonction-h-2-x-moins-1-au-carre-plus-3-point-symetrique": ["$h(x) = 2(x - 1)^2 + 3$", "$A'(2\\,;5)$", "$x = 1$"],
        "trois-cas-du-discriminant-positif-nul-negatif-parabole": ["$\\Delta > 0$", "$\\Delta = 0$", "$\\Delta < 0$"],
        "racines-moins-3-et-un-demi-discriminant-49": ["{$-3$}", "{$\\frac{1}{2}$}", "$y = 2x^2 + 5x - 3$", "$\\Delta = 49 > 0$"],
        "racine-double-deux-tiers-discriminant-nul": ["{$\\frac{2}{3}$}", "$y = 9x^2 - 12x + 4$", "$\\Delta = 0$"],
        "aucune-racine-discriminant-negatif-minimum-trois-quarts": ["{$\\frac{3}{4}$}", "$y = x^2 + x + 1$", "$\\Delta = -3 < 0$"],
        "racine-evidente-1-produit-des-racines-moins-trois-demis": ["{$1$}", "{$-\\frac{3}{2}$}", "$x_1 \\times x_2 = -\\frac{3}{2}$", "$x_2 = -\\frac{3}{2}$"],
        "signe-de-moins-x2-plus-2x-plus-3-positif-entre-moins-1-et-3": ["{$-1$}", "{$3$}"],
        "inequation-x2-moins-4x-plus-1-negatif-entre-2-moins-et-2-plus-racine-3": ["{$2 - \\sqrt{3}$}", "{$2 + \\sqrt{3}$}"],
        "inequation-x2-moins-x-moins-6-negatif-entre-moins-2-et-3": ["{$-2$}", "{$3$}", "$y = x^2 - x - 6$"],
        "position-parabole-et-droite-p-sous-d-entre-moins-1-et-2": ["$(-1\\,;0)$", "$(2\\,;3)$", "$-1 < x < 2$"],
        "artisan-lampes-recette-70-euros-par-lampe-cout-x2-plus-600": ["$70$ € par lampe", "$C(x) = x^2 + 600$", "$0 \\leqslant x \\leqslant 60$"],
        "recette-et-cout-benefice-nul-pour-10-et-60-lampes": ["recette $70x$", "coût $x^2 + 600$"],
        "signe-du-benefice-positif-entre-10-et-60-lampes": ["{$10$}", "{$60$}", "$B(x) > 0$ pour $10 < x < 60$"],
        "benefice-maximal-625-euros-pour-35-lampes": ["maximum $625$ €", "$B(x) = -(x - 35)^2 + 625$"],
        "benefice-au-moins-400-euros-entre-20-et-50-lampes": ["$400$ €", "$B(x) \\geqslant 400$ pour $20 \\leqslant x \\leqslant 50$"]}.items():
    for x_ in frag:
        ecrit(x_, figs[nom_], f"schéma {nom_}")
# relations écrites dans les schémas : recalculées comme celles de la page (noms de la question où l'image est placée)
for nom_ in noms[:-1]:
    k, q = place[nom_]
    avant = nb_relations
    noms_fig = dict(NOMS.get((k, q), {}))
    if nom_ in COURBES:
        noms_fig["y"] = poly(COURBES[nom_])  # « y = … » : l'équation de la courbe tracée
    relations(" ".join(f"${m}$" for m in re.findall(r"\$([^$]+)\$", figs[nom_])), noms_fig, FONCTIONS[k], f"schéma {nom_}")
    if q > 0 and re.search(r"\$y = |\\Delta =|\\times|\(x\) = |\$a = ", figs[nom_]):
        ok(nb_relations > avant, f"schéma {nom_} : aucune relation recalculée")
# les schémas des énoncés ne donnent pas la réponse
ENONCES = {"parabole-p-sommet-s-1-3-passant-par-a-0-5": ["h(x)", "2(x", "A'", "x = 1", "2x"],
           "trois-cas-du-discriminant-positif-nul-negatif-parabole": ["49", "-3", "\\frac", "9x", "12x", "x + 1", "5x"],
           "regle-du-signe-d-un-trinome-signe-de-a-a-l-exterieur-des-racines": ["-1", "3", "\\sqrt", "f(x)", "]"],
           "artisan-lampes-recette-70-euros-par-lampe-cout-x2-plus-600": ["10", "35", "625", "400", "-x^2", "B(x)", "20", "50"]}


def textes_affiches(code):
    """Textes écrits sur un schéma (contenu des nœuds TikZ), sans le code de dessin."""
    return " | ".join(argument(code, m.end() - 1)[0] for m in re.finditer(r"node\s*(\[[^\]]*\])?\s*(at\s*\([^)]*\))?\s*\{", code))


alts = {f["nom"]: f["alt"] for f in INFO["figures"]}
for nom_, interdits in ENONCES.items():
    affiche = textes_affiches(figs[nom_])
    ok(len(affiche) > 15, f"schéma de l'énoncé {nom_} : textes introuvables")
    for x_ in interdits:
        ok(x_ not in affiche, f"le schéma de l'énoncé {nom_} donne « {x_} »")
        ok(x_.replace("-", "−").replace("x^2", "x²") not in alts[nom_], f"le texte de l'image de l'énoncé {nom_} donne « {x_} »")
for nom_, (k, q) in place.items():
    ok((q == 0) == (nom_ in ENONCES), f"{nom_} : image d'énoncé non contrôlée comme telle (ou l'inverse)")
# textes des images (alt) : les valeurs de la page
for nom_, attendus in {
        "parabole-p-sommet-s-1-3-passant-par-a-0-5": ["S(1 ; 3)", "A(0 ; 5)"],
        "parabole-f-sommet-s-2-moins-2-minimum-axe-x-egal-2": ["2x² − 8x + 6", "S(2 ; −2)", "x = 2", "minimum de f vaut −2", "en 1 et en 3"],
        "parabole-g-tournee-vers-le-bas-maximum-4-en-x-egal-3": ["−x² + 6x − 5", "S(3 ; 4)", "x = 3", "maximum de g vaut 4", "en 1 et en 5"],
        "fonction-h-2-x-moins-1-au-carre-plus-3-point-symetrique": ["h(x) = 2(x − 1)² + 3", "S(1 ; 3)", "A(0 ; 5)", "A′(2 ; 5)"],
        "trois-cas-du-discriminant-positif-nul-negatif-parabole": ["Δ > 0", "Δ = 0", "Δ < 0"],
        "racines-moins-3-et-un-demi-discriminant-49": ["2x² + 5x − 3", "Δ = 49 > 0", "x = −3 et x = 1/2"],
        "racine-double-deux-tiers-discriminant-nul": ["9x² − 12x + 4", "Δ = 0", "x = 2/3"],
        "aucune-racine-discriminant-negatif-minimum-trois-quarts": ["x² + x + 1", "Δ = −3 < 0", "minimum vaut 3/4", "x = −1/2"],
        "racine-evidente-1-produit-des-racines-moins-trois-demis": ["2x² + x − 3", "en 1", "en −3/2", "x1 × x2 = −3/2"],
        "regle-du-signe-d-un-trinome-signe-de-a-a-l-exterieur-des-racines": ["a > 0", "a < 0", "x1 et x2"],
        "signe-de-moins-x2-plus-2x-plus-3-positif-entre-moins-1-et-3": ["−x² + 2x + 3", "en −1 et 3", "positif entre −1 et 3"],
        "inequation-x2-moins-4x-plus-1-negatif-entre-2-moins-et-2-plus-racine-3": ["x² − 4x + 1", "2 − √3 et 2 + √3"],
        "inequation-x2-moins-x-moins-6-negatif-entre-moins-2-et-3": ["x² − x − 6", "en −2 et 3"],
        "position-parabole-et-droite-p-sous-d-entre-moins-1-et-2": ["y = x² − 1", "y = x + 1", "(−1 ; 0) et (2 ; 3)", "P est sous D"],
        "artisan-lampes-recette-70-euros-par-lampe-cout-x2-plus-600": ["0 ≤ x ≤ 60", "70 € par lampe", "C(x) = x² + 600"],
        "recette-et-cout-benefice-nul-pour-10-et-60-lampes": ["70x", "x² + 600", "pour 10 et 60 lampes"],
        "signe-du-benefice-positif-entre-10-et-60-lampes": ["B(x) = −x² + 70x − 600", "nul pour 10 et 60 lampes"],
        "benefice-maximal-625-euros-pour-35-lampes": ["(35 ; 625)", "625 €", "35 lampes", "B(x) = −(x − 35)² + 625"],
        "benefice-au-moins-400-euros-entre-20-et-50-lampes": ["400 €", "de 20 à 50"]}.items():
    for a_txt in attendus:
        ecrit(a_txt, alts[nom_], f"texte de l'image {nom_}")

# ---------------------------------------------------------------- 4. Référencement et forme
ok(len(INFO["titreSeo"]) <= 65, f"titreSeo trop long ({len(INFO['titreSeo'])})")
ok(140 <= len(INFO["description"]) <= 160, f"description : {len(INFO['description'])} caractères")
figs_info = INFO["figures"]
appels = [int(k) for k in re.findall(r"\[IMAGE_(\d+)\]", CORPS)]
ok(sorted(appels) == list(range(1, len(figs_info))) and appels == sorted(appels), f"appels d'images {appels} pour {len(figs_info)} figures")
ok(figs_info[-1].get("carte") and figs_info[-1]["nom"] == INFO["vignette"], "la carte doit être la dernière figure")
ok(noms == list(FIG.FIGURES), "ordre des figures : formulaire.md ≠ figures.py")
for f in figs_info:
    ok(len(f["alt"]) >= 60, f"alt trop court : {f['nom']}")
    png = ICI / "figures" / "images" / (f["nom"] + ".png")
    ok(png.exists(), f"image manquante : {png.name}")
    if png.exists():
        with Image.open(png) as im:
            ok(im.width <= 900, f"{png.name} : {im.width} px de large")
pngs = {p.stem for p in (ICI / "figures" / "images").glob("*.png")}
ok(pngs == {f["nom"] for f in figs_info}, f"images en trop : {pngs - {f['nom'] for f in figs_info}}")
for k in range(1, NB_EXOS + 1):
    ok(re.search(r"\[IMAGE_\d+\]", enonce(k)) is not None, f"Ex{k} : pas de schéma dans l'énoncé")
    ok(re.search(r"\[IMAGE_\d+\]", exo(k).split("[CORRECTION]")[1]) is not None, f"Ex{k} : pas de schéma dans le corrigé")
ok("sweelco" not in TEXTE.lower(), "nom interdit")
ok("brevet" not in TEXTE.lower() and "Synthèse" not in TEXTE, "lycée : ni brevet ni synthèse")
ok(len(re.findall(r"^## Exercice \d+ : [^\n]* \{Lycée\}$", CORPS, re.M)) == NB_EXOS, f"{NB_EXOS} exercices {{Lycée}}")
ok(re.search(rf"## Exercice {NB_EXOS} : [^\n]*\{{Lycée\}}\n\n\*[^*]*· Type bac ·", CORPS) is not None, "le dernier exercice doit être le type bac")
ok(CORPS.count("Type bac") == 2, "« Type bac » : niveau de l'exercice et tableau")
niveaux = re.findall(r"^\| (\d) \| [^|]+ \| ([^|]+) \|$", CORPS, re.M)
for k, niv in niveaux:
    ok(re.search(rf"## Exercice {k} :.*\n\n\*[^*]*· {niv.strip()} ·", CORPS) is not None, f"Ex{k} : niveau du tableau ≠ niveau de l'exercice")
ok([n.strip() for _, n in niveaux] == ["Facile", "Facile", "Moyen", "Type bac"], "tableau des exercices")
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
ok(nq == NB_QUESTIONS, f"{nq} questions corrigées")
ok(CORPS.count("[ABONNEMENT]") == 1, "marqueur ABONNEMENT")
ok(CORPS.index("## Exercice 2") < CORPS.index("[ABONNEMENT]") < CORPS.index("## Exercice 3"), "abonnement après l'exercice 2")
ok("[OUTIL]" not in CORPS and "outil" not in INFO, "pas d'outil sur cette page (décision du 08/12)")
for chemin in INFO["liees"]:
    ok((FRONT / "contenu" / chemin / "formulaire.md").exists(), f"page liée introuvable : {chemin}")
for lien in re.findall(r"\]\((/ressources-gratuites/[^)]*)\)", CORPS):
    ok(lien.endswith("/"), f"lien sans « / » final : {lien}")
    ok((FRONT / "contenu" / lien.removeprefix("/ressources-gratuites/").strip("/") / "formulaire.md").exists(), f"lien mort : {lien}")
retour = (FRONT / "contenu" / "exercices-corriges" / "produit-scalaire-premiere" / "formulaire.md").read_text(encoding="utf-8")
ok('"exercices-corriges/second-degre-premiere"' in retour, "lien retour depuis produit-scalaire-premiere")
ok("’" in TEXTE and "'" not in re.sub(r"\$[^$]*\$", "", re.sub(r"\$\$.+?\$\$", "", CORPS, flags=re.S)), "apostrophes typographiques")
ok("'" not in json.dumps({k: v for k, v in INFO.items() if k != "figures"}, ensure_ascii=False), "apostrophes typographiques (en-tête)")
ok(re.search(rf"\b{NB_EXOS} exercices\b", INFO["description"]) and re.search(rf"\b{NB_EXOS} exercices\b", INFO["chapo"])
   and INFO["resume"].startswith(f"{NB_EXOS} exercices"), "nombre d'exercices annoncé")
ok(INFO["chapitresLies"] == ["premiere/equations-fonctions-polynomes-du-second-degre"], "chapitre du second degré (redirection de l'ancienne page)")
ok(INFO["section"] == "premiere" and INFO["niveaux"] == ["Lycée"], "classe et niveau")

r_, i_, e_, a_, d_ = SEUILS
ok(i_ >= 50 and e_ >= 3 and a_ >= 2 and d_ >= 3, f"seuils : {SEUILS}")
print(f"{controles} contrôles ({nq} questions, {r_} relations recalculées dans la page dont {i_} identités en x, "
      f"{e_} équivalences, {a_} arrondis et {d_} « ≠ » ; {nb_tableaux} tableaux refaits), {len(erreurs)} erreur(s)")
for e in erreurs[:40]:
    print(" ✗", e)
sys.exit(1 if erreurs else 0)
