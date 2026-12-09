# -*- coding: utf-8 -*-
"""Vérification de la page « Exercices corrigés sur la dérivation : 1re spécialité maths ».

    python -X utf8 contenu/exercices-corriges/derivation-premiere/verifier.py

1. Recalcule par le calcul formel (sympy) chaque relation écrite dans la page :
   - égalités et inégalités entre nombres (images, nombres dérivés f′(1),
     discriminant, volumes…) ; dans les étapes et les résultats, les noms a, b,
     Δ, x₁ et x₂ valent ce qu'ils valent dans la question où ils sont écrits ;
   - identités en x ou en h (taux d'accroissement, dérivées, factorisations,
     développements) : les deux membres doivent être la même fonction ; f′, g′…
     sont les dérivées calculées ici, et « (…)′ » est dérivé par sympy ;
     un « ≠ » doit séparer deux fonctions différentes ;
   - chaque « ≈ » doit être l'arrondi exact ;
   - chaque tableau de signes ou de variations est refait à partir de sa fonction
     (double barre là où le dénominateur s'annule).
2. Refait chaque réponse par un calcul indépendant (limite du taux
   d'accroissement, tangentes, dérivées, extremums, équation du volume) à partir
   des données de figures/figures.py, ainsi que les erreurs fréquentes et la FAQ.
3. Contrôle les schémas : chaque courbe et chaque tangente tracées sont celles de
   la page, les points sont placés où il faut, ce qu'ils écrivent est juste, et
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
X, H = sp.Symbol("x"), sp.Symbol("h")
VARIABLES = {X, H}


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


def poly(c):
    n = len(c) - 1
    return sum(a * X ** (n - i) for i, a in enumerate(c))


def nul(e):
    return sp.simplify(sp.together(e)) == 0


# ---------------------------------------------------------------- données (figures.py) et fonctions de chaque question
fE1, gE1 = poly(FIG.EX1_F), poly(FIG.EX1_G)
f2, g2 = 3 * X ** 4 - 5 * X ** 2 + 2 * X - 7, (2 * X + 1) * sp.sqrt(X)
k2, m2 = (3 * X - 1) / (X + 2), (2 * X - 5) ** 3
fE3 = poly(FIG.EX3_F)
gE3 = (X ** 2 + 3) / (X - 1)
c = FIG.EX4_COTE
VE4 = X * (c - 2 * X) ** 2


def avec_derivees(d):
    """Ajoute à chaque fonction sa dérivée, sous le nom f′ (écrit f' dans les formules)."""
    return {**d, **{n + "'": sp.diff(e, X) for n, e in d.items()}}


FONCTIONS = {
    (1, 0): avec_derivees({"f": fE1, "g": gE1}),
    (2, 0): {"f": f2, "g": g2, "k": k2, "m": m2},
    (2, 1): avec_derivees({"f": f2}),
    (2, 2): avec_derivees({"g": g2, "u": 2 * X + 1, "v": sp.sqrt(X)}),
    (2, 3): avec_derivees({"k": k2, "u": 3 * X - 1, "v": X + 2}),
    (2, 4): avec_derivees({"m": m2, "g": X ** 3}),        # g : la fonction cube de la question 4
    (3, 0): avec_derivees({"f": fE3, "g": gE3}),
    (3, 4): avec_derivees({"g": gE3, "u": X ** 2 + 3, "v": X - 1}),
    (4, 0): avec_derivees({"V": VE4}),
}


def fonctions(k, q):
    return FONCTIONS.get((k, q), FONCTIONS.get((k, 0), {}))


def noms_trinome(p):
    a, b, cc = (sp.Poly(p, X).coeff_monomial(m) for m in (X ** 2, X, 1))
    delta = b ** 2 - 4 * a * cc
    return {"a": a, "b": b, "c": cc, "\\Delta": delta,
            "x_1": sp.nsimplify((-b - sp.sqrt(delta)) / (2 * a)), "x_2": sp.nsimplify((-b + sp.sqrt(delta)) / (2 * a))}


NOMS = {(1, 2): {"a": FIG.EX1_A}, (1, 3): {"a": 2},
        (2, 4): {"a": 2, "b": -5},
        (3, 1): {"\\Delta": noms_trinome(sp.expand(sp.diff(fE3, X) / 3))["\\Delta"]},
        (4, 4): {k_: v for k_, v in noms_trinome(X ** 2 - 22 * X + 49).items() if k_ in ("\\Delta", "x_1", "x_2")}}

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


def primes(e):
    """« (…)' » → « Dv(…) » : la dérivée de l'expression entre parenthèses."""
    while ")'" in e:
        i = e.index(")'")
        prof, j = 0, i
        while j >= 0:
            prof += {")": 1, "(": -1}.get(e[j], 0)
            if prof == 0:
                break
            j -= 1
        if j < 0:
            return None
        e = e[:j] + "Dv(" + e[j + 1:i] + ")" + e[i + 2:]
    return e


def code(nom_):
    return "Fn_" + nom_.replace("'", "p")


def sympy_de(e, noms, fonctions_):
    """Fragment LaTeX → expression sympy en x et h (noms remplacés, f(…) et f'(…) calculés), ou None."""
    e = e.strip().rstrip(".,;:")
    if not e:
        return None
    for nom_ in sorted(noms, key=len, reverse=True):
        e = re.sub(rf"(?<![A-Za-z\\]){re.escape(nom_)}(?![A-Za-z'′_])", lambda _m, v=noms[nom_]: f"({v})", e)
    for nom_ in sorted(fonctions_, key=len, reverse=True):
        e = re.sub(rf"(?<![A-Za-z\\_]){re.escape(nom_)}\(", code(nom_) + "(", e)
    try:
        e = (e.replace("\\left", "").replace("\\right", "").replace("\\,", "").replace("{,}", ".")
             .replace("\\times", "*").replace("\\div", "/").replace("−", "-"))
        e = primes(e)
        if e is None:
            return None
        e = commande(e, r"\\[dt]?frac", 2, "(({0})/({1}))")
        e = commande(e, r"\\sqrt", 1, "sqrt({0})")
        e = re.sub(r"\^\{([^{}]*)\}", r"**(\1)", e).replace("^", "**")
    except (ValueError, IndexError):
        return None
    if "\\" in e or "{" in e or "}" in e:
        return None
    if not set(re.findall(r"[A-Za-z_]\w*", e)) <= {"x", "h", "sqrt", "Dv"} | {code(n) for n in fonctions_}:
        return None
    if not re.fullmatch(r"[\w.\s+\-*/()]+", e):
        return None
    local = {"x": X, "h": H, "sqrt": sp.sqrt, "Dv": lambda u: sp.diff(sp.sympify(u), X),
             **{code(n): sp.Lambda(X, p) for n, p in fonctions_.items()}}
    try:
        return sp.sympify(parse_expr(e, local_dict=local, transformations=TR))
    except Exception:  # noqa: BLE001 — tout fragment illisible est ignoré
        return None


OPS = r"(=|<|>|\\approx|\\neq|\\leqslant|\\geqslant)"
nb_relations = nb_identites = nb_differents = nb_arrondis = nb_derivees = 0


def decimales(texte):
    """Nombre de décimales d'un nombre écrit seul (0{,}27 → 2 ; 36 → 0), None sinon."""
    m = re.fullmatch(r"\s*\d[\d\\,\s]*?(\{,\}(\d+))?\s*", texte)
    return (len(m.group(2)) if m.group(2) else 0) if m else None


def compare(a, op, b):
    a, b = float(a), float(b)
    return {"<": a < b, ">": a > b, "\\leqslant": a <= b, "\\geqslant": a >= b}[op]


def relations_seg(seg, noms, fonctions_, ou):
    """Contrôle chaque relation d'un segment ; renvoie le nombre de relations recalculées."""
    global nb_relations, nb_identites, nb_differents, nb_arrondis, nb_derivees
    n = 0
    morceaux = re.split(OPS, seg)
    textes = morceaux[0::2]
    valeurs = [sympy_de(t, noms, fonctions_) for t in textes]
    for i, op in enumerate(morceaux[1::2]):
        a, b = valeurs[i], valeurs[i + 1]
        if a is None or b is None:
            continue
        quoi = f"{ou} : {textes[i].strip()} {op} {textes[i + 1].strip()}"
        if ")'" in textes[i] or "'(" in textes[i]:
            nb_derivees += 1
        en_var = (bool(a.free_symbols & VARIABLES), bool(b.free_symbols & VARIABLES))
        if any(en_var):
            if not all(en_var) or op not in ("=", r"\neq"):
                continue  # équation ou inéquation d'inconnue x : une condition, pas une égalité à vérifier
            n += 1
            nb_relations += 1
            nb_identites += 1
            if op == "=":
                ok(nul(a - b), f"identité fausse, {quoi}")
            else:
                nb_differents += 1
                ok(not nul(a - b), f"« ≠ » faux, {quoi}")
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


def lignes_bloc(b, noms, fonctions_):
    """Lignes d'un bloc $$…$$ ; une ligne « &= … » continue la précédente (son dernier membre lisible)."""
    b = re.sub(r"\\(begin|end)\{aligned\}", " ", b)
    sortie, prec = [], None
    for ligne in re.split(r"\\\\", b):
        ligne = re.sub(r"^(=|\\approx|\\neq)\{\}", r"\1", ligne.replace("&", " ").strip())  # « ={} & … »
        if not ligne:
            continue
        suite = re.sub(r"^\\quad\s*(\{\}\s*)?", "", ligne)
        if re.match(r"^[+-] ", suite) and sortie:            # « &\quad - 8x^2 + … » : suite de la ligne précédente
            sortie[-1] += " " + suite
            membres = re.split(OPS, sortie[-1])[0::2]
            prec = next((m for m in reversed(membres) if sympy_de(m, noms, fonctions_) is not None), None)
            continue
        if re.match(r"^(=|\\approx|\\neq)", ligne) and prec is not None:
            ligne = prec + " " + ligne
        sortie.append(ligne)
        membres = re.split(OPS, ligne)[0::2]
        prec = next((m for m in reversed(membres) if sympy_de(m, noms, fonctions_) is not None), None)
    return sortie


def relations(texte, noms, fonctions_, ou, blocs=True):
    """Toutes les relations d'un texte ; chaque bloc de calcul $$…$$ doit en contenir au moins une."""
    for b in re.findall(r"\$\$(.+?)\$\$", texte, re.S):
        n = sum(relations_seg(ligne, noms, fonctions_, ou) for ligne in lignes_bloc(b, noms, fonctions_))
        if blocs:
            ok(n > 0, f"{ou} : bloc de calcul non contrôlé : {b.strip()[:60]}")
    for seg in re.findall(r"\$([^$]+)\$", re.sub(r"\$\$.+?\$\$", " ", texte, flags=re.S)):
        relations_seg(seg, noms, fonctions_, ou)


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


def nb_questions(k):
    return len(re.findall(r"^#### Question ", exo(k), re.M))


for k in range(1, NB_EXOS + 1):
    relations(enonce(k), {}, fonctions(k, 0), f"Ex{k} énoncé")
    for q in range(1, nb_questions(k) + 1):
        for type_, txt in boites(question(k, q)):
            # les méthodes et les erreurs fréquentes parlent de a, b, Δ… en général : seules les fonctions y sont connues
            noms = NOMS.get((k, q), {}) if type_ in ("etape", "resultat", "libre") else {}
            relations(txt, noms, fonctions(k, q), f"Ex{k} Q{q} ({type_})")
ok(nb_relations >= 200, f"seulement {nb_relations} relations recalculées dans la page")
SEUILS = (nb_relations, nb_identites, nb_derivees, nb_arrondis, nb_differents)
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


def interdit(p, xv):
    """La fonction p n'est pas définie en xv (son dénominateur s'y annule)."""
    return sp.denom(sp.together(p)).subs(X, xv) == 0


def split_top(s, sep=","):
    """Découpe comme le site (splitTop de src/utils/optitabDoc.js) : hors {}, (), [] et $…$, un caractère précédé d'un antislash est protégé."""
    parts, prof, maths, buf, i = [], 0, False, "", 0
    while i < len(s):
        ch = s[i]
        if ch == "\\" and i + 1 < len(s):
            buf += s[i:i + 2]
            i += 2
            continue
        if ch == "$":
            maths = not maths
        if not maths:
            if ch in "{([":
                prof += 1
            elif ch in "})]" and prof > 0:
                prof -= 1
        if ch == sep and prof == 0 and not maths:
            parts.append(buf.strip())
            buf = ""
        else:
            buf += ch
        i += 1
    parts.append(buf.strip())
    return parts


def controle_tableau(tab, noms, fonctions_, ou):
    global nb_tableaux
    nb_tableaux += 1
    lignes = [l for l in tab.strip().splitlines() if l.strip()]
    ok(lignes[0].startswith("x : "), f"{ou} : première ligne du tableau")
    xs = [valeur_tab(v, noms) for v in split_top(lignes[0].split(" : ", 1)[1])]
    ok(all(v is not None for v in xs), f"{ou} : valeurs de x illisibles")
    if any(v is None for v in xs):
        return
    ok(all(xs[i] < xs[i + 1] for i in range(len(xs) - 1)), f"{ou} : valeurs de x non rangées dans l'ordre croissant")
    for l in lignes[1:]:
        lab, reste = l.split(" : ", 1)
        p = sympy_de(lab, {}, fonctions_)
        ok(p is not None and X in p.free_symbols, f"{ou} : fonction du tableau illisible : {lab}")
        if p is None:
            continue
        items = split_top(reste)
        if any("/" in s for s in items):                       # ligne de variations
            ok(len(items) == len(xs), f"{ou} : {len(items)} cases de variations pour {len(xs)} valeurs")
            exclu = [split_top(s, "/")[0].startswith("D") for s in items]
            pos = [split_top(s, "/")[0].replace("D", "") for s in items]
            for s, xv, ex in zip(items, xs, exclu):
                val = split_top(s, "/")[1]
                if ex:
                    ok(xv.is_finite and interdit(p, xv) and val == "", f"{ou} : double barre en {xv} injustifiée ou avec une valeur")
                elif xv.is_finite:
                    v = sympy_de(val, {}, {})
                    ok(v is not None and sp.simplify(v - p.subs(X, xv)) == 0, f"{ou} : {lab} en {xv} vaut {p.subs(X, xv)}, pas « {val} »")
                else:
                    ok(val == "", f"{ou} : pas de limite en 1re ({val})")
            for i in range(len(xs) - 1):
                monte = pos[i] == "-" and pos[i + 1] == "+"
                ok(monte or (pos[i] == "+" and pos[i + 1] == "-"), f"{ou} : flèche impossible entre {xs[i]} et {xs[i + 1]}")
                gauche = xs[i] if xs[i].is_finite and not exclu[i] else None
                droite = xs[i + 1] if xs[i + 1].is_finite and not exclu[i + 1] else None
                ps = [gauche] + points(xs[i], xs[i + 1]) + [droite]
                vs = [p.subs(X, t) for t in ps if t is not None]
                ok(all(v.is_finite for v in vs), f"{ou} : {lab} n'est pas définie en une valeur du tableau sans double barre")
                if not all(v.is_finite for v in vs):
                    continue
                ok(all((vs[j + 1] > vs[j]) == monte and vs[j + 1] != vs[j] for j in range(len(vs) - 1)),
                   f"{ou} : sens de variation faux entre {xs[i]} et {xs[i + 1]}")
        else:                                                   # ligne de signes
            ok(len(items) == 2 * len(xs) - 1, f"{ou} : {len(items)} cases de signes pour {len(xs)} valeurs")
            for i, xv in enumerate(xs):
                s = items[2 * i]
                if not xv.is_finite:
                    ok(s == "", f"{ou} : case en l'infini")
                elif s == "d":
                    ok(interdit(p, xv), f"{ou} : double barre en {xv} alors que {lab} y est définie")
                else:
                    ok(not interdit(p, xv) and (s == "z") == (sp.simplify(p.subs(X, xv)) == 0), f"{ou} : {lab} en {xv} : « {s} »")
            for i in range(len(xs) - 1):
                s = items[2 * i + 1]
                ok(s in "+-" and s != "", f"{ou} : signe illisible « {s} »")
                ok(all((p.subs(X, t) > 0) == (s == "+") and p.subs(X, t) != 0 for t in points(xs[i], xs[i + 1])),
                   f"{ou} : signe faux entre {xs[i]} et {xs[i + 1]}")
                ok(sp.solveset(sp.numer(sp.together(p)), X, sp.Interval.open(xs[i], xs[i + 1])) == sp.S.EmptySet,
                   f"{ou} : une racine oubliée entre {xs[i]} et {xs[i + 1]}")


for k in range(1, NB_EXOS + 1):
    for q in range(1, nb_questions(k) + 1):
        for tab in re.findall(r"^::: tableau\n(.*?)^:::$", question(k, q), re.M | re.S):
            controle_tableau(tab, NOMS.get((k, q), {}), fonctions(k, q), f"Ex{k} Q{q} tableau")
ok(nb_tableaux == 4 and CORPS.count("::: tableau") == 4, f"{nb_tableaux} tableaux contrôlés")


# ---------------------------------------------------------------- 2. Chaque réponse, recalculée
def d(e):
    return sp.diff(e, X)


def tangente(e, a):
    return sp.expand(d(e).subs(X, a) * (X - a) + e.subs(X, a))


# Exercice 1
taux = (fE1.subs(X, 1 + H) - fE1.subs(X, 1)) / H
ok(nul(taux - (H + 3)) and sp.limit(taux, H, 0) == 3 == d(fE1).subs(X, 1), "Ex1 Q1 : taux h + 3, limite 3")
ok([sp.Rational(1) + h_ for h_ in (1, sp.Rational(1, 2))] == [2, sp.Rational(3, 2)]
   and [taux.subs(H, h_) for h_ in FIG.EX1_H] == [4, sp.Rational(7, 2)], "Ex1 Q1 : pentes des sécantes 4 et 3,5")
ecrit("$f'(1) = 3$", resultat(1, 1), "Ex1 Q1")
ecrit("$h + 3$", resultat(1, 1), "Ex1 Q1")
ecrit("$\\dfrac{0}{0}$", erreur(1, 1), "Ex1 Q1 : erreur")
ok(tangente(fE1, 1) == 3 * X - 1, "Ex1 Q2 : tangente y = 3x − 1")
ecrit("$y = 3x - 1$", resultat(1, 2), "Ex1 Q2")
ok((3 * (X - 1)).subs(X, 1) == 0 != fE1.subs(X, 1), "Ex1 Q2 : l'erreur passe par (1 ; 0)")
ecrit("$y = 3(x - 1)$", erreur(1, 2), "Ex1 Q2 : erreur")
ok(sp.solve(sp.Eq(d(fE1), FIG.EX1_PENTE), X) == [2] and fE1.subs(X, 2) == 6, "Ex1 Q3 : point P(2 ; 6)")
ok(tangente(fE1, 2) == 5 * X - 4, "Ex1 Q3 : tangente y = 5x − 4")
ecrit("$P(2\\,;6)$", resultat(1, 3), "Ex1 Q3")
ecrit("$y = 5x - 4$", resultat(1, 3), "Ex1 Q3")
ok(sp.solve(sp.Eq(fE1, 5), X) != [2], "Ex1 Q3 : l'erreur f(x) = 5 donne autre chose")
ok(d(gE1).subs(X, 0) == 0 and d(gE1).subs(X, 1) == -3 and gE1.subs(X, 0) == 2 and gE1.subs(X, 1) == 0, "Ex1 Q4 : g′(0) = 0, g′(1) = −3")
ok(tangente(gE1, 1) == -3 * X + 3 and tangente(gE1, 1).subs(X, 0) == 3 and tangente(gE1, 0) == 2, "Ex1 Q4 : T_B y = −3x + 3 par (0 ; 3)")
ecrit("$g'(0) = 0$", resultat(1, 4), "Ex1 Q4")
ecrit("$g'(1) = -3$", resultat(1, 4), "Ex1 Q4")
ecrit("$y = -3x + 3$", resultat(1, 4), "Ex1 Q4")
ecrit("$g(x) = x^3 - 3x^2 + 2$", question(1, 4), "Ex1 Q4 : la courbe tracée")
for frag in ("$f(x) = x^2 + x$", "$y = 5x$", "$A(0\\,;2)$", "$B(1\\,;0)$", "$h \\neq 0$"):
    ecrit(frag, enonce(1), "Ex1 : données")
ok("g(x) =" not in enonce(1), "Ex1 Q4 : l'énoncé ne donne pas l'expression de g (lecture graphique)")
# Exercice 2
ok(sp.expand(d(f2) - (12 * X ** 3 - 10 * X + 2)) == 0, "Ex2 Q1 : f′")
ecrit("$f'(x) = 12x^3 - 10x + 2$", resultat(2, 1), "Ex2 Q1")
ecrit("$(3x^4)' \\neq 12x^4$", erreur(2, 1), "Ex2 Q1 : erreur")
ok(nul(d(g2) - (6 * X + 1) / (2 * sp.sqrt(X))), "Ex2 Q2 : g′ = (6x + 1)/(2√x)")
ok(not nul(d(2 * X + 1) * d(sp.sqrt(X)) - d(g2)), "Ex2 Q2 : u′v′ ≠ g′")
ecrit("$g'(x) = \\dfrac{6x + 1}{2\\sqrt{x}}$", resultat(2, 2), "Ex2 Q2")
ok(nul(d(k2) - 7 / (X + 2) ** 2), "Ex2 Q3 : k′ = 7/(x + 2)²")
ok(sp.expand(3 * (X + 2) - 3 * X - 1) == 5 != 7, "Ex2 Q3 : l'oubli des parenthèses donne 5")
ok(nul((3 * X - 1 - 3 * (X + 2)) / (X + 2) ** 2 + d(k2)), "Ex2 Q3 : uv′ − u′v donne l'opposé")
ecrit("$k'(x) = \\dfrac{7}{(x + 2)^2}$", resultat(2, 3), "Ex2 Q3")
ok(sp.expand(d(m2) - 6 * (2 * X - 5) ** 2) == 0 and sp.expand(m2 - (8 * X ** 3 - 60 * X ** 2 + 150 * X - 125)) == 0, "Ex2 Q4 : m′")
ok(sp.Poly(sp.expand(3 * (2 * X - 5) ** 2), X).coeff_monomial(X ** 2) == 12 and sp.Poly(d(m2), X).coeff_monomial(X ** 2) == 24, "Ex2 Q4 : 24x² contre 12x²")
ecrit("$m'(x) = 6(2x - 5)^2$", resultat(2, 4), "Ex2 Q4")
for frag in ("$f(x) = 3x^4 - 5x^2 + 2x - 7$", "$g(x) = (2x + 1)\\sqrt{x}$", "$k(x) = \\dfrac{3x - 1}{x + 2}$", "$m(x) = (2x - 5)^3$"):
    ecrit(frag, enonce(2), "Ex2 : données")
# Exercice 3
ok(sp.expand(d(fE3) - 3 * (X + 1) * (X - 3)) == 0 and sorted(sp.solve(d(fE3), X)) == [-1, 3], "Ex3 Q1 : f′ = 3(x + 1)(x − 3)")
ecrit("$f'(x) = 3x^2 - 6x - 9 = 3(x + 1)(x - 3)$", resultat(3, 1), "Ex3 Q1")
ok(fE3.subs(X, -1) == 10 and fE3.subs(X, 3) == -22, "Ex3 Q2 : extremums locaux")
ok(sp.solve_univariate_inequality(d(fE3) > 0, X, relational=False) == sp.Union(sp.Interval.open(-sp.oo, -1), sp.Interval.open(3, sp.oo)), "Ex3 Q2 : signe de f′")
ecrit("maximum local $f(-1) = 10$", resultat(3, 2), "Ex3 Q2")
ecrit("minimum local $f(3) = -22$", resultat(3, 2), "Ex3 Q2")
ecrit("f(x) : -/, +/10, -/-22, +/", question(3, 2), "Ex3 Q2 : tableau")
a3, b3 = FIG.EX3_I
candidats = [a3, b3] + [r for r in sp.solve(d(fE3), X) if a3 <= r <= b3]
valeurs = {v: fE3.subs(X, v) for v in candidats}
ok(max(valeurs.values()) == 10 == fE3.subs(X, -1) and min(valeurs.values()) == -22 == fE3.subs(X, 3), "Ex3 Q3 : max 10, min −22")
ok(fE3.subs(X, a3) == 3 and fE3.subs(X, b3) == -15, "Ex3 Q3 : valeurs aux bornes")
grille = [fE3.subs(X, a3 + sp.Rational(j, 100)) for j in range(100 * (b3 - a3) + 1)]
ok(max(grille) == 10 and min(grille) == -22, "Ex3 Q3 : contrôle de 0,01 en 0,01 sur [−2 ; 4]")
ecrit("le maximum de $f$ vaut $10$, atteint en $x = -1$, et le minimum vaut $-22$, atteint en $x = 3$", resultat(3, 3), "Ex3 Q3")
ok(nul(d(gE3) - (X + 1) * (X - 3) / (X - 1) ** 2) and [r for r in sp.solve(d(gE3), X) if r > 1] == [3], "Ex3 Q4 : g′ et racine 3")
ok(gE3.subs(X, 3) == 6 and nul(gE3 - 6 - (X - 3) ** 2 / (X - 1)), "Ex3 Q4 : g(3) = 6 et g(x) − 6 = (x − 3)²/(x − 1)")
ok(min(gE3.subs(X, 1 + sp.Rational(j, 20)) for j in range(1, 400)) == 6, "Ex3 Q4 : 6 est la plus petite valeur (contrôle sur une grille)")
ecrit("$g(3) = 6$, donc $g(x) \\geqslant 6$ pour tout $x > 1$", resultat(3, 4), "Ex3 Q4")
ecrit("g(x) : D+/, -/6, +/", question(3, 4), "Ex3 Q4 : tableau")
for frag in ("$f(x) = x^3 - 3x^2 - 9x + 5$", "$[-2\\,;4]$", "$g(x) = \\dfrac{x^2 + 3}{x - 1}$", "$g(x) \\geqslant 6$"):
    ecrit(frag, enonce(3), "Ex3 : données")
# Exercice 4
ok(sp.expand(VE4 - poly(FIG.V_POLY)) == 0 and FIG.V_POLY == (4, -120, 900, 0), "Ex4 Q1 : V(x) = 4x³ − 120x² + 900x")
ecrit("$V(x) = x(30 - 2x)^2$, soit $V(x) = 4x^3 - 120x^2 + 900x$", resultat(4, 1), "Ex4 Q1")
ok(sp.expand((c - 2 * X) ** 2 - (900 - 4 * X ** 2)) != 0, "Ex4 Q1 : l'erreur (30 − 2x)² = 900 − 4x²")
ok(sp.expand(d(VE4) - 12 * (X - 5) * (X - 15)) == 0, "Ex4 Q2 : V′")
ecrit("$V'(x) = 12x^2 - 240x + 900$, soit $V'(x) = 12(x - 5)(x - 15)$", resultat(4, 2), "Ex4 Q2")
crit = [r for r in sp.solve(d(VE4), X) if 0 <= r <= c / 2]
ok(max(VE4.subs(X, v) for v in crit + [0, c / 2]) == 2000 == VE4.subs(X, 5), "Ex4 Q3 : maximum 2 000 en 5")
ok(max(VE4.subs(X, sp.Rational(j, 10)) for j in range(0, 151)) == 2000, "Ex4 Q3 : contrôle sur une grille")
ecrit("maximal pour $x = 5$ cm : il vaut $V(5) = 2\\,000$ cm³, soit $2$ litres", resultat(4, 3), "Ex4 Q3")
ecrit("V(x) : -/0, +/2\\,000, -/0", question(4, 3), "Ex4 Q3 : tableau")
ok(sp.expand(VE4 - FIG.EX4_VOLUME - 4 * (X - 8) * (X ** 2 - 22 * X + 49)) == 0, "Ex4 Q4 : factorisation")
sols = sorted(sp.solve(VE4 - FIG.EX4_VOLUME, X), key=float)
ok(sols == [11 - 6 * sp.sqrt(2), 8, 11 + 6 * sp.sqrt(2)], f"Ex4 Q4 : solutions {sols}")
ok([s for s in sols if 0 <= s <= c / 2] == [11 - 6 * sp.sqrt(2), 8], "Ex4 Q4 : deux solutions dans [0 ; 15]")
ok(arrondi(float(11 - 6 * sp.sqrt(2)), 2) == F("2.51") and arrondi(float(11 + 6 * sp.sqrt(2)), 2) == F("19.49"), "Ex4 Q4 : arrondis")
ecrit("pour $x = 8$ cm ou pour $x = 11 - 6\\sqrt{2} \\approx 2{,}51$ cm", resultat(4, 4), "Ex4 Q4")
ecrit("$11 + 6\\sqrt{2} \\approx 19{,}49$", erreur(4, 4), "Ex4 Q4 : erreur")
for frag in ("$30$ cm", "$0 \\leqslant x \\leqslant 15$", "$V(x) = x(30 - 2x)^2$", "$V(x) = 4x^3 - 120x^2 + 900x$",
             "$V'(x) = 12(x - 5)(x - 15)$", "$V(x) - 1\\,568 = 4(x - 8)(x^2 - 22x + 49)$", "$1\\,568$ cm³"):
    ecrit(frag, enonce(4), "Ex4 : données")
ok((FIG.EX4_COTE, FIG.EX4_VOLUME) == (30, 1568), "Ex4 : données des schémas")

# FAQ (exemples différents de ceux des exercices et du formulaire des dérivées)
faq = " ".join(r for _, r in INFO["faq"])
ok(sp.limit(((3 + H) ** 2 - 9) / H, H, 0) == 6 and nul(((3 + H) ** 2 - 9) / H - (6 + H)), "FAQ 1")
ecrit("[(3 + h)² − 9]/h = (6h + h²)/h = 6 + h, qui tend vers 6, donc f′(3) = 6", faq, "FAQ 1")
ok(tangente(1 / X, 2) == -X / 4 + 1 and d(1 / X).subs(X, 2) == sp.Rational(-1, 4), "FAQ 2")
ecrit("f(2) = 1/2 et f′(2) = −1/4, donc y = −(x − 2)/4 + 1/2, soit y = −x/4 + 1", faq, "FAQ 2")
ok(nul(d(X * sp.sqrt(X)) - sp.Rational(3, 2) * sp.sqrt(X)) and nul(X / (2 * sp.sqrt(X)) - sp.sqrt(X) / 2), "FAQ 3")
ecrit("f′(x) = 1 × √x + x × 1/(2√x) = √x + √x/2 = (3/2)√x", faq, "FAQ 3")
ok(nul(d(X / (X + 1)) - 1 / (X + 1) ** 2), "FAQ 4")
ecrit("f′(x) = [1 × (x + 1) − x × 1]/(x + 1)² = 1/(x + 1)²", faq, "FAQ 4")
p5 = X ** 3 - 12 * X
ok(sp.expand(d(p5) - 3 * (X - 2) * (X + 2)) == 0 and p5.subs(X, -2) == 16 and p5.subs(X, 2) == -16, "FAQ 5")
ecrit("3x² − 12 = 3(x − 2)(x + 2)", faq, "FAQ 5")
ecrit("maximum local f(−2) = 16 et un minimum local f(2) = −16", faq, "FAQ 5")
ok(nul(d(sp.sqrt(4 * X + 1)) - 2 / sp.sqrt(4 * X + 1)) and nul(d(1 / (2 * X + 3)) + 2 / (2 * X + 3) ** 2), "FAQ 6")
ecrit("4 × 1/(2√(4x + 1)) = 2/√(4x + 1)", faq, "FAQ 6")
ecrit("2 × (−1/(2x + 3)²) = −2/(2x + 3)²", faq, "FAQ 6")
for calcul in ("(3 + h)", "x^3 - 12x", "x\\sqrt{x}", "\\dfrac{x}{x + 1}", "4x + 1", "2x + 3", "-\\dfrac{x}{4}"):
    ok(calcul not in CORPS, f"la FAQ reprend un calcul des exercices : {calcul}")
ok(len(INFO["faq"]) == 6, "6 questions de FAQ")
derivees = (FRONT / "contenu" / "formulaires" / "derivees" / "formulaire.md").read_text(encoding="utf-8")
ok("x^3 - 3x$" in derivees and re.search(r"x\^3 - 3x(?![\^\d])", TEXTE) is None, "exemple x³ − 3x du formulaire des dérivées non repris")
ok("y = 2x − 1" in derivees and "2x - 1" not in TEXTE and "2x − 1" not in TEXTE, "tangente de x² en 1 (formulaire) non reprise")

# ---------------------------------------------------------------- 3. Schémas
figs = FIG.FIGURES
noms_figs = [f["nom"] for f in INFO["figures"]]
place = {}
for k in range(1, NB_EXOS + 1):
    for i in map(int, re.findall(r"\[IMAGE_(\d+)\]", enonce(k))):
        place[noms_figs[i - 1]] = (k, 0)
    for q in range(1, nb_questions(k) + 1):
        for i in map(int, re.findall(r"\[IMAGE_(\d+)\]", question(k, q))):
            place[noms_figs[i - 1]] = (k, q)
ok(len(place) == len(noms_figs) - 1, "chaque image est placée une fois")


def expr_pgf(t):
    return sp.sympify(t.replace("^", "**"), locals={"x": X})


# chaque courbe tracée est celle de la page
COURBES = {"courbe-de-g-tangentes-en-a-0-2-et-en-b-1-0": gE1,
           "secantes-vers-la-tangente-nombre-derive-f-prime-1-egal-3": fE1,
           "tangente-y-egal-3x-moins-1-au-point-a-1-2": fE1,
           "tangente-parallele-a-y-egal-5x-au-point-p-2-6": fE1,
           "lecture-graphique-g-prime-0-egal-0-et-g-prime-1-egal-moins-3": gE1,
           "derivee-f-prime-3-x-plus-1-x-moins-3-signe": d(fE3),
           "courbe-de-f-maximum-local-10-minimum-local-moins-22": fE3,
           "extremums-de-f-sur-l-intervalle-moins-2-4": fE3,
           "fonction-g-minimum-6-en-x-egal-3-sur-1-plus-infini": gE3,
           "derivee-du-volume-v-prime-12-x-moins-5-x-moins-15": d(VE4),
           "volume-maximal-2000-cm3-pour-x-egal-5": VE4,
           "volume-1568-cm3-pour-x-egal-8-ou-11-moins-6-racine-2": VE4}
for nom_, fn in COURBES.items():
    tracees = re.findall(r"\\addplot\[courbe[^\]]*\]\s*\{(.+?)\};", figs[nom_])
    ok(len(tracees) == 1 and nul(expr_pgf(tracees[0]) - fn), f"schéma {nom_} : courbe tracée")
    for pale in re.findall(r"\\addplot\[pale[^\]]*\]\s*\{(.+?)\};", figs[nom_]):
        ok(nul(expr_pgf(pale) - fn), f"schéma {nom_} : partie pâle de la courbe")
ok(figs["extremums-de-f-sur-l-intervalle-moins-2-4"].count(r"\addplot[pale") == 2
   and "domain=-2.0000:4.0000" in figs["extremums-de-f-sur-l-intervalle-moins-2-4"], "schéma Ex3 Q3 : courbe foncée sur [−2 ; 4]")


def droites(code_, style):
    """(pente, ordonnée à l'origine) des segments tracés avec ce style."""
    res = set()
    motif = r"\\draw\[" + re.escape(style) + r"\] \(axis cs:([-\d.]+),([-\d.]+)\) -- \(axis cs:([-\d.]+),([-\d.]+)\);"
    for m in re.finditer(motif, code_):
        x1, y1, x2, y2 = map(float, m.groups())
        pente = (y2 - y1) / (x2 - x1)
        res.add((round(pente, 3), round(y1 - pente * x1, 3)))
    return res


def droite_de(expr_):
    p = sp.Poly(sp.expand(expr_), X)
    return (round(float(p.coeff_monomial(X)), 3), round(float(p.coeff_monomial(1)), 3))


SEC_D = "otOrange, line width=1pt, dash pattern=on 4pt off 2.5pt"
DROITES = {"courbe-de-g-tangentes-en-a-0-2-et-en-b-1-0": {FIG.TANG: {droite_de(tangente(gE1, 0)), droite_de(tangente(gE1, 1))}},
           "lecture-graphique-g-prime-0-egal-0-et-g-prime-1-egal-moins-3": {FIG.TANG: {droite_de(tangente(gE1, 0)), droite_de(tangente(gE1, 1))}},
           "secantes-vers-la-tangente-nombre-derive-f-prime-1-egal-3": {
               FIG.TANG: {droite_de(tangente(fE1, 1))},
               FIG.SEC1: {droite_de(taux.subs(H, 1) * (X - 1) + 2)},
               FIG.SEC2: {droite_de(taux.subs(H, sp.Rational(1, 2)) * (X - 1) + 2)}},
           "tangente-y-egal-3x-moins-1-au-point-a-1-2": {FIG.TANG: {droite_de(tangente(fE1, 1))}},
           "tangente-parallele-a-y-egal-5x-au-point-p-2-6": {FIG.TANG: {droite_de(tangente(fE1, 2))}, SEC_D: {(5.0, 0.0)}}}
for nom_, par_style in DROITES.items():
    for style, attendu in par_style.items():
        ok(droites(figs[nom_], style) == attendu, f"schéma {nom_} : droites {droites(figs[nom_], style)} ≠ {attendu}")
ok(droite_de(tangente(fE1, 1)) == (3.0, -1.0) and droite_de(tangente(gE1, 1)) == (-3.0, 3.0), "tangentes attendues")
ok("otOrange" not in figs["courbe-de-g-tangentes-en-a-0-2-et-en-b-1-0"], "schéma de l'énoncé Ex1 : pas de triangle de pente")
ecrit("(axis cs:0,3) -- (axis cs:1,3) -- (axis cs:1,0)", figs["lecture-graphique-g-prime-0-egal-0-et-g-prime-1-egal-moins-3"], "schéma Ex1 Q4 : triangle de pente")


def pnt(x, y):
    return f"{{{x}}}{{{y}}}"


x1_ = 11 - 6 * sp.sqrt(2)
PLACES = {"courbe-de-g-tangentes-en-a-0-2-et-en-b-1-0": [pnt(0, gE1.subs(X, 0)), pnt(1, gE1.subs(X, 1))],
          "lecture-graphique-g-prime-0-egal-0-et-g-prime-1-egal-moins-3": [pnt(0, gE1.subs(X, 0)), pnt(1, gE1.subs(X, 1))],
          "secantes-vers-la-tangente-nombre-derive-f-prime-1-egal-3": [pnt(1, 2), pnt("2.0000", "6.0000"), pnt("1.5000", "3.7500")],
          "tangente-y-egal-3x-moins-1-au-point-a-1-2": [pnt(1, fE1.subs(X, 1))],
          "tangente-parallele-a-y-egal-5x-au-point-p-2-6": [pnt(2, fE1.subs(X, 2))],
          "derivee-f-prime-3-x-plus-1-x-moins-3-signe": [pnt(r, 0) for r in sorted(sp.solve(d(fE3), X))],
          "courbe-de-f-maximum-local-10-minimum-local-moins-22": [pnt(-1, 10), pnt(3, -22)],
          "extremums-de-f-sur-l-intervalle-moins-2-4": [pnt(-1, 10), pnt(3, -22), pnt(a3, fE3.subs(X, a3)), pnt(b3, fE3.subs(X, b3))],
          "fonction-g-minimum-6-en-x-egal-3-sur-1-plus-infini": [pnt(3, gE3.subs(X, 3))],
          "derivee-du-volume-v-prime-12-x-moins-5-x-moins-15": [pnt(r, 0) for r in sorted(sp.solve(d(VE4), X))],
          "volume-maximal-2000-cm3-pour-x-egal-5": [pnt(5, VE4.subs(X, 5))],
          "volume-1568-cm3-pour-x-egal-8-ou-11-moins-6-racine-2": [pnt(FIG.f4(x1_), 1568), pnt(FIG.f4(8), 1568)]}
for nom_, frags in PLACES.items():
    places_ = re.findall(r"\\pnt(?:\[[^\]]*\])?(\{[^}]*\}\{[^}]*\})", figs[nom_])
    for x_ in frags:
        ok(x_ in places_, f"schéma {nom_} : point {x_} non placé")
ok(fE1.subs(X, 2) == 6 and fE1.subs(X, sp.Rational(3, 2)) == sp.Rational(15, 4), "schéma Ex1 Q1 : M1(2 ; 6) et M2(1,5 ; 3,75)")
ecrit(r"\draw[otRed, line width=3pt, line cap=butt, opacity=0.85] (axis cs:-1.0000,0) -- (axis cs:3.0000,0);",
      figs["derivee-f-prime-3-x-plus-1-x-moins-3-signe"], "schéma Ex3 Q2 : f′ négative entre −1 et 3")
ecrit(r"\draw[otRed, line width=3pt, line cap=butt, opacity=0.85] (axis cs:5.0000,0) -- (axis cs:15.0000,0);",
      figs["derivee-du-volume-v-prime-12-x-moins-5-x-moins-15"], "schéma Ex4 Q3 : V′ négative entre 5 et 15")
ecrit(r"\draw[asymptote] (axis cs:1,0)", figs["fonction-g-minimum-6-en-x-egal-3-sur-1-plus-infini"], "schéma Ex3 Q4 : valeur interdite 1")
ecrit(r"\draw[seuil] (axis cs:1,6)", figs["fonction-g-minimum-6-en-x-egal-3-sur-1-plus-infini"], "schéma Ex3 Q4 : droite y = 6")
ecrit(rf"\draw[seuil] (axis cs:0,{FIG.EX4_VOLUME})", figs["volume-1568-cm3-pour-x-egal-8-ou-11-moins-6-racine-2"], "schéma Ex4 Q4 : droite 1 568")
# ce que les schémas écrivent
for nom_, frag in {
        "courbe-de-g-tangentes-en-a-0-2-et-en-b-1-0": ["$A(0\\,;2)$", "$B(1\\,;0)$", "$T_A$", "$T_B$"],
        "secantes-vers-la-tangente-nombre-derive-f-prime-1-egal-3": ["$h = 1$, pente $4$", "$h = 0{,}5$, pente $3{,}5$", "$f'(1) = 3$"],
        "tangente-y-egal-3x-moins-1-au-point-a-1-2": ["$y = 3x - 1$"],
        "tangente-parallele-a-y-egal-5x-au-point-p-2-6": ["$y = 5x - 4$", "$y = 5x$", "$P$"],
        "lecture-graphique-g-prime-0-egal-0-et-g-prime-1-egal-moins-3": ["$g'(0) = 0$", "$g'(1) = -3$", "$+1$", "{$-3$}"],
        "formules-de-derivation-produit-quotient-et-g-ax-plus-b": ["$(uv)' = u'v + uv'$", "\\dfrac{u'v - uv'}{v^2}", "a\\,g'(ax + b)", "$(\\sqrt{x})' = \\dfrac{1}{2\\sqrt{x}}$"],
        "derivee-du-produit-2x-plus-1-fois-racine-de-x": ["$u(x) = 2x + 1$", "$v(x) = \\sqrt{x}$", "$g'(x) = \\dfrac{6x + 1}{2\\sqrt{x}}$"],
        "derivee-du-quotient-3x-moins-1-sur-x-plus-2": ["$u(x) = 3x - 1$", "$v(x) = x + 2$", "$k'(x) = \\dfrac{7}{(x + 2)^2}$"],
        "derivee-de-2x-moins-5-au-cube-fonction-composee-affine": ["$g(X) = X^3$", "$a = 2$", "$m'(x) = 6(2x - 5)^2$"],
        "signe-de-la-derivee-et-sens-de-variation": ["$f'(x) > 0$", "$f'(x) < 0$", "$f'(x) = 0$ : maximum", "$f'(x) = 0$ : minimum"],
        "derivee-f-prime-3-x-plus-1-x-moins-3-signe": ["$f'(x) = 3(x + 1)(x - 3)$", "{$-1$}", "{$3$}"],
        "courbe-de-f-maximum-local-10-minimum-local-moins-22": ["$(-1\\,;10)$", "$(3\\,;-22)$", "maximum local $10$ en $-1$", "minimum local $-22$ en $3$"],
        "extremums-de-f-sur-l-intervalle-moins-2-4": ["$(-2\\,;3)$", "$(4\\,;-15)$", "sur $[-2\\,;4]$ : maximum $10$, minimum $-22$"],
        "fonction-g-minimum-6-en-x-egal-3-sur-1-plus-infini": ["$(3\\,;6)$", "$y = 6$", "$g(x) \\geqslant 6$ pour tout $x > 1$"],
        "boite-sans-couvercle-feuille-30-cm-carres-de-cote-x": ["$30$ cm", "{$x$}"],
        "patron-de-la-boite-fond-30-moins-2x-hauteur-x": ["côté $30 - 2x$", "hauteur $x$", "$V(x) = x(30 - 2x)^2$"],
        "derivee-du-volume-v-prime-12-x-moins-5-x-moins-15": ["$V'(x) = 12(x - 5)(x - 15)$", "{$5$}", "{$15$}"],
        "volume-maximal-2000-cm3-pour-x-egal-5": ["$(5\\,;2\\,000)$", "$2\\,000$ cm³ pour $x = 5$ cm"],
        "volume-1568-cm3-pour-x-egal-8-ou-11-moins-6-racine-2": ["$1\\,568$", "$x = 11 - 6\\sqrt{2} \\approx 2{,}51$ ou $x = 8$", "{$2{,}51$}", "{$8$}"]}.items():
    for x_ in frag:
        ecrit(x_, figs[nom_], f"schéma {nom_}")
# relations écrites dans les schémas : recalculées comme celles de la page (fonctions de la question où l'image est placée)
for nom_ in noms_figs[:-1]:
    k, q = place[nom_]
    avant = nb_relations
    relations(" ".join(f"${m}$" for m in re.findall(r"\$([^$]+)\$", figs[nom_])), NOMS.get((k, q), {}), fonctions(k, q), f"schéma {nom_}")
    if q > 0 and re.search(r"\(x\) = |'\(\d\) = |\\approx", figs[nom_]):
        ok(nb_relations > avant, f"schéma {nom_} : aucune relation recalculée")
# les schémas des énoncés ne donnent pas la réponse
ENONCES = {"courbe-de-g-tangentes-en-a-0-2-et-en-b-1-0": ["g'", "y = ", "+1", "$-3$", "= 0", "= -3"],
           "formules-de-derivation-produit-quotient-et-g-ax-plus-b": ["6x + 1", "7}", "6(2x", "12x", "2x + 1", "3x - 1", "2x - 5"],
           "signe-de-la-derivee-et-sens-de-variation": ["-1", "3", "10", "22", "x^"],
           "boite-sans-couvercle-feuille-30-cm-carres-de-cote-x": ["2x", "V(x)", "fond", "hauteur", "5", "2\\,000", "1\\,568"]}


def textes_affiches(code_):
    """Textes écrits sur un schéma (contenu des nœuds TikZ), sans le code de dessin."""
    return " | ".join(argument(code_, m.end() - 1)[0] for m in re.finditer(r"node\s*(\[[^\]]*\])?\s*(at\s*\([^)]*\))?\s*\{", code_))


alts = {f["nom"]: f["alt"] for f in INFO["figures"]}
for nom_, interdits in ENONCES.items():
    affiche = textes_affiches(figs[nom_])
    ok(len(affiche) > 15, f"schéma de l'énoncé {nom_} : textes introuvables")
    for x_ in interdits:
        ok(x_ not in affiche, f"le schéma de l'énoncé {nom_} donne « {x_} »")
        ok(x_.replace("-", "−").replace("'", "′") not in alts[nom_], f"le texte de l'image de l'énoncé {nom_} donne « {x_} »")
for nom_, (k, q) in place.items():
    ok((q == 0) == (nom_ in ENONCES), f"{nom_} : image d'énoncé non contrôlée comme telle (ou l'inverse)")
# textes des images (alt) : les valeurs de la page
for nom_, attendus in {
        "courbe-de-g-tangentes-en-a-0-2-et-en-b-1-0": ["A(0 ; 2)", "B(1 ; 0)", "TA", "TB"],
        "secantes-vers-la-tangente-nombre-derive-f-prime-1-egal-3": ["x² + x", "A(1 ; 2)", "pente 4 pour h = 1", "pente 3,5 pour h = 0,5", "f′(1) = 3"],
        "tangente-y-egal-3x-moins-1-au-point-a-1-2": ["x² + x", "A(1 ; 2)", "y = 3x − 1"],
        "tangente-parallele-a-y-egal-5x-au-point-p-2-6": ["y = 5x", "P(2 ; 6)", "y = 5x − 4"],
        "lecture-graphique-g-prime-0-egal-0-et-g-prime-1-egal-moins-3": ["A(0 ; 2)", "g′(0) = 0", "B(1 ; 0)", "g′(1) = −3", "avançant de 1 on descend de 3"],
        "formules-de-derivation-produit-quotient-et-g-ax-plus-b": ["produit", "quotient", "g(ax + b)"],
        "derivee-du-produit-2x-plus-1-fois-racine-de-x": ["(2x + 1)√x", "u′(x) = 2", "v′(x) = 1/(2√x)", "g′(x) = (6x + 1)/(2√x)"],
        "derivee-du-quotient-3x-moins-1-sur-x-plus-2": ["(3x − 1)/(x + 2)", "u′(x) = 3", "v′(x) = 1", "k′(x) = 7/(x + 2)²"],
        "derivee-de-2x-moins-5-au-cube-fonction-composee-affine": ["(2x − 5)³", "3X²", "a = 2", "6(2x − 5)²"],
        "signe-de-la-derivee-et-sens-de-variation": ["positive", "croissante", "négative", "décroissante"],
        "derivee-f-prime-3-x-plus-1-x-moins-3-signe": ["f′(x) = 3(x + 1)(x − 3)", "en −1 et 3"],
        "courbe-de-f-maximum-local-10-minimum-local-moins-22": ["x³ − 3x² − 9x + 5", "(−1 ; 10)", "(3 ; −22)"],
        "extremums-de-f-sur-l-intervalle-moins-2-4": ["[−2 ; 4]", "(−2 ; 3)", "(4 ; −15)", "maximum 10", "minimum −22"],
        "fonction-g-minimum-6-en-x-egal-3-sur-1-plus-infini": ["(x² + 3)/(x − 1)", "y = 6", "(3 ; 6)"],
        "boite-sans-couvercle-feuille-30-cm-carres-de-cote-x": ["30 cm", "côté x"],
        "patron-de-la-boite-fond-30-moins-2x-hauteur-x": ["30 − 2x", "hauteur x", "V(x) = x(30 − 2x)²"],
        "derivee-du-volume-v-prime-12-x-moins-5-x-moins-15": ["12(x − 5)(x − 15)", "[0 ; 15]", "en 5 et en 15"],
        "volume-maximal-2000-cm3-pour-x-egal-5": ["4x³ − 120x² + 900x", "(5 ; 2 000)", "2 000 cm³", "x = 5 cm"],
        "volume-1568-cm3-pour-x-egal-8-ou-11-moins-6-racine-2": ["1 568 cm³", "11 − 6√2", "2,51", "x = 8"]}.items():
    for a_txt in attendus:
        ecrit(a_txt, alts[nom_], f"texte de l'image {nom_}")

# ---------------------------------------------------------------- 4. Référencement et forme
ok(len(INFO["titreSeo"]) <= 65, f"titreSeo trop long ({len(INFO['titreSeo'])})")
ok(140 <= len(INFO["description"]) <= 160, f"description : {len(INFO['description'])} caractères")
figs_info = INFO["figures"]
appels = [int(k) for k in re.findall(r"\[IMAGE_(\d+)\]", CORPS)]
ok(sorted(appels) == list(range(1, len(figs_info))) and appels == sorted(appels), f"appels d'images {appels} pour {len(figs_info)} figures")
ok(figs_info[-1].get("carte") and figs_info[-1]["nom"] == INFO["vignette"], "la carte doit être la dernière figure")
ok(noms_figs == list(FIG.FIGURES), "ordre des figures : formulaire.md ≠ figures.py")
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
retour = (FRONT / "contenu" / "exercices-corriges" / "second-degre-premiere" / "formulaire.md").read_text(encoding="utf-8")
ok('"exercices-corriges/derivation-premiere"' in retour, "lien retour depuis second-degre-premiere")
sans_code = re.sub(r"::: tableau\n.*?\n:::", "", re.sub(r"\$[^$]+\$", "", re.sub(r"\$\$.+?\$\$", "", CORPS, flags=re.S)), flags=re.S)
ok("’" in TEXTE and "'" not in sans_code, "apostrophes typographiques (les primes f′ sont dans les formules et les tableaux)")
ok("'" not in json.dumps(INFO, ensure_ascii=False), "apostrophes typographiques (en-tête, textes des images compris)")
ok(re.search(rf"\b{NB_EXOS} exercices\b", INFO["description"]) and re.search(rf"\b{NB_EXOS} exercices\b", INFO["chapo"])
   and INFO["resume"].startswith(f"{NB_EXOS} exercices"), "nombre d'exercices annoncé")
ok(INFO["chapitresLies"] == ["premiere/derivation-variations-et-courbes-representatives"], "chapitre de la dérivation (redirection de l'ancienne page)")
ok(INFO["section"] == "premiere" and INFO["niveaux"] == ["Lycée"], "classe et niveau")

r_, i_, dv_, a_, d_ = SEUILS
ok(i_ >= 100 and dv_ >= 60 and a_ >= 4 and d_ >= 3, f"seuils : {SEUILS}")
print(f"{controles} contrôles ({nq} questions, {r_} relations recalculées dans la page dont {i_} identités en x ou en h, "
      f"{dv_} dérivées, {a_} arrondis et {d_} « ≠ » ; {nb_tableaux} tableaux refaits), {len(erreurs)} erreur(s)")
for e in erreurs[:40]:
    print(" ✗", e)
sys.exit(1 if erreurs else 0)
