# -*- coding: utf-8 -*-
"""Vérification de la page « Ondes mécaniques : exercices corrigés (Première) ».

    python -X utf8 contenu/exercices-corriges-physique-chimie/ondes-mecaniques-premiere/verifier.py

1. Chaque relation entre grandeurs écrite dans la page, la FAQ, les textes des
   images et les schémas (« = », « ≈ », « < », « > », et « , soit ») est
   recalculée en fractions exactes, AVEC SES UNITÉS (m, cm, mm, km, s, ms, µs,
   m/s, km/h, Hz, kHz, MHz, °C). Une égalité doit être exacte, un « ≈ »
   l'arrondi au dernier chiffre écrit, une comparaison vraie. Une grandeur
   nommée en tête de chaîne (v, v_sol, v_air, v_AB, v_BA, c, u, λ, λ_sol,
   λ_air, d, x, x₁, x₂, y, T, t, t₁, t₂, t_AB, t_BA, τ, f) impose sa
   dimension.
2. Les données sont les mêmes dans les énoncés et dans figures.py, et
   vraisemblables (ressort-jouet de quelques mètres par seconde, vibrations du
   sol de camions vibreurs, piscine à vagues, ultrasons d'un anémomètre à
   40 kHz, célérité du son dans l'air selon la température) ; chaque énoncé,
   chaque étape, chaque résultat et chaque erreur fréquente est réécrit à
   partir des seules données ; chaque nombre écrit dans un exercice est une
   donnée, un résultat ou une conversion de cet exercice.
3. Les schémas sont fidèles : chaque spire du ressort à la place que lui
   donne l'onde (déplacement de la main reproduit avec le retard x / v), zone
   serrée en x₁ et x₂, ruban déplacé seulement pendant le passage ; courbes
   sinusoïdales tracées point par point avec leur période et leur longueur
   d'onde ; crêtes, creux, nageurs et cotes sur les bons points ; échelles
   des fréquences et des vitesses ; textes et descriptions des images exacts ;
   les images des énoncés ne donnent pas les réponses.
4. Référencement et forme de la page (4 exercices, « Type bac » en dernier),
   redirection de l'ancien chapitre, liens retour, contextes absents des pages
   voisines et des chapitres du site.

Variables d'environnement (tests de mutation) : PH_TEXTE (autre texte), PH_FIGURES (autre dossier
de figures), PH_ARRET=1 (s'arrêter à la première faute).
"""
from collections import Counter
import json
import math
import os
import re
import sys
from decimal import Decimal, ROUND_HALF_UP, getcontext
from fractions import Fraction as F
from pathlib import Path

getcontext().prec = 60
ICI = Path(__file__).resolve().parent
FRONT = ICI.parents[2]
SLUG = ICI.name
TEXTE = Path(os.environ.get("PH_TEXTE", ICI / "formulaire.md")).read_text(encoding="utf-8")
INFO = json.loads(TEXTE.split("\n---\n")[0].removeprefix("---\n"))
CORPS = TEXTE.split("<!-- optitab:1 -->", 1)[1]
erreurs = []
controles = 0
stats = {"egalites": 0, "arrondis": 0, "comparaisons": 0, "unites": 0, "symboles": 0, "nommees": 0, "logarithmes": 0, "puissances": 0}


def ok(cond, quoi):
    global controles
    controles += 1
    if not cond:
        erreurs.append(quoi)
        if os.environ.get("PH_ARRET"):          # tests de mutation : s'arrêter à la première faute
            print("ERREUR :", quoi)
            sys.exit(1)


sys.path.insert(0, str(Path(os.environ.get("PH_FIGURES", ICI / "figures"))))
try:
    import figures as FIG  # noqa: E402
except Exception as exc_:      # une faute qui fait planter figures.py sort en erreur propre
    ok(False, f"figures.py ne s’exécute pas : {exc_!r}")
    print("  ✗", erreurs[-1])
    sys.exit(1)

code = dict(FIG.FIGURES)
noms_fig = list(code)
# ---------------------------------------------------------------- 1. Relations entre grandeurs, avec unités
def accolade(s, j):
    prof = 0
    for i in range(j, len(s)):
        prof += {"{": 1, "}": -1}.get(s[i], 0)
        if prof == 0:
            return i
    raise ValueError(s)


def racines(s):
    """\\sqrt{X} → √(X)."""
    while "\\sqrt{" in s:
        i = s.index("\\sqrt{")
        j = accolade(s, i + 5)
        s = s[:i] + " √(" + s[i + 6:j] + ") " + s[j + 1:]
    return s


def rac(x):
    """Racine carrée : exacte pour un carré parfait, sinon à 30 chiffres."""
    x = F(x)
    if x < 0:
        raise ValueError("racine d'un nombre négatif")
    n_, d_ = math.isqrt(x.numerator), math.isqrt(x.denominator)
    if n_ * n_ == x.numerator and d_ * d_ == x.denominator:
        return F(n_, d_)
    return F(Decimal(x.numerator).sqrt() / Decimal(x.denominator).sqrt())


def dfrac(s):
    for nom in ("\\dfrac", "\\tfrac", "\\frac"):
        while nom in s:
            i = s.index(nom)
            j = i + len(nom)
            f1 = accolade(s, j)
            f2 = accolade(s, f1 + 1)
            s = s[:i] + f"(({s[j + 1:f1]})/({s[f1 + 2:f2]}))" + s[f2 + 1:]
    return s


MASSE, LONG, DUREE, TEMP = (1, 0, 0, 0, 0, 0), (0, 1, 0, 0, 0, 0), (0, 0, 1, 0, 0, 0), (0, 0, 0, 1, 0, 0)
ZERO = (0, 0, 0, 0, 0, 0)


def dim(*parts):
    return tuple(sum(p[i] * e for p, e in parts) for i in range(6))


VIT = dim((LONG, 1), (DUREE, -1))                              # m/s
FREQ = dim((DUREE, -1))                                        # Hz
PI = F(Decimal("3.14159265358979323846264338327950288419716939937510"))
DEG = None                                                     # un angle en degrés : nombre sans dimension, converti en radians

UNITES = {"m": (F(1), LONG), "cm": (F(1, 100), LONG), "mm": (F(1, 1000), LONG), "km": (F(1000), LONG), "s": (F(1), DUREE),
          "ms": (F(1, 1000), DUREE), "micros": (F(1, 10 ** 6), DUREE), "mpars": (F(1), VIT), "kmparh": (F(5, 18), VIT), "Hz": (F(1), FREQ),
          "kHz": (F(1000), FREQ), "MHz": (F(10 ** 6), FREQ), "degC": (F(1), TEMP), "deg": (PI / 180, DEG)}
INDICES_U = str.maketrans("₀₁₂₃₄₅₆₇₈₉", "0123456789")
EXPOSANTS = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹⁻", "0123456789-")
FONCTIONS = ("cos", "sin", "tan", "abs")


def indices(s):
    """v_0 → v0 ; v_{0x} → v0x ; F_C → FC ; t_S → tS ; \\vec{F}_C → FC."""
    s = re.sub(r"\\vec\{([^{}]*)\}", r"\1", s)
    s = re.sub(r"(?<=[A-Za-z])_\{(\d[a-z]?)\}", r"\1", s)
    s = re.sub(r"(?<=[A-Za-z])_(\d)", r"\1", s)
    s = re.sub(r"_\{\\(?:mathrm|text)\{([^{}]*)\}\}", lambda m: m.group(1).replace(" ", "").replace("/", "sur"), s)
    s = re.sub(r"_\{([A-Za-z/]+)\}", lambda m: m.group(1).replace("/", "sur"), s)
    return re.sub(r"(?<=[A-Za-z])_([A-Za-z])", r"\1", s)


def norm(s):
    """Texte (LaTeX ou Unicode) → suite de nombres, unités, fonctions, opérations et relations."""
    s = re.sub(r",\s*soit\s+environ\b", " ≈ ", s)              # « 4 m/s, soit 14,4 km/h » : une égalité
    s = re.sub(r",\s*soit\b", " = ", s)
    s = re.sub(r"[µμ]s\b", " micros ", s)
    s = s.replace("°C", " degC ").replace("\\lambda", " lambda").replace("λ", " lambda")
    s = s.translate(INDICES_U)
    s = re.sub(r"\\\\\s*&?\s*\\q?quad", " ", s)                  # ligne suivante d'un même calcul (« \\ &\quad + … »)
    s = re.sub(r"\\\\\s*&\s*(?=[=<>]|\\approx|\\leq|\\geq|\\neq)", " ", s)   # « \\ &= … », « \\ &\approx … » : le calcul continue
    s = re.sub(r"\\(?:begin|end)\{aligned\}", " ", s).replace("&", " ").replace("\\\\", " ⏎ ")
    s = re.sub(r"\\q?quad\b", " ⏎ ", s)
    s = racines(s).replace("½", "((1)/(2))")
    s = indices(s)
    s = re.sub(r"(?<![\w\\])([A-Za-z]{1,2}\d?)\((t|0|tS)\)", r"\1_\2_", s)   # x(t), v_z(0), z(t_S) : un seul mot
    s = dfrac(s)
    for u_, n_ in (("km/h", "kmparh"), ("m/s", "mpars")):
        s = s.replace(u_, f" {n_} ")
    s = re.sub(r"\\text\{\s*([^{}]*?)\s*\}", r" \1 ", s)
    s = s.replace("°", " deg ").replace("\\%", " /100 ").replace("%", " /100 ")
    for a, b in (("\\cos", " cos "), ("\\sin", " sin "), ("\\tan", " tan "), ("\\alpha", " alpha "), ("\\tau", " tau "), ("\\Delta", " Delta "),
                 ("Δ", " Delta "), ("α", " alpha "), ("τ", " tau "), ("\\sum", " sum "), ("\\overrightarrow", " "), ("′", "'")):
        s = s.replace(a, b)
    s = re.sub(r"\|([^|$]*)\|", r" abs(\1) ", s)
    s = s.replace("{,}", ",")
    for _ in range(3):
        s = re.sub(r"(\d)\\,(\d{3})(?!\d)", r"\1\2", s)
        s = re.sub(r"(\d)[\u00a0\u202f\u2009 ](\d{3})(?!\d)", r"\1\2", s)
    s = re.sub(r"(\d),(\d)", r"\1.\2", s)
    for a, b in (("\\times", "*"), ("\\div", "/"), ("\\approx", "≈"), ("\\leqslant", "≤"), ("\\geqslant", "≥"),
                 ("\\leq", "≤"), ("\\geq", "≥"), ("\\neq", "≠"), ("\\left", " "), ("\\right", " "),
                 ("×", "*"), ("÷", "/"), ("−", "-"), ("⩽", "≤"), ("⩾", "≥")):
        s = s.replace(a, b)
    s = re.sub(r"(?<![\d.])10([⁻⁰¹²³⁴⁵⁶⁷⁸⁹]+)", lambda m: "10^" + m.group(1).translate(EXPOSANTS), s)
    s = re.sub(r"[⁰¹²³⁴⁵⁶⁷⁸⁹]+", lambda m: "^" + m.group(0).translate(EXPOSANTS), s)
    s = re.sub(r"\^\{\s*(-?\d+)\s*\}", r"^\1", s)
    s = re.sub(r"\\[,;:! ]", " ", s)
    s = s.replace("{", " ").replace("}", " ")
    s = re.sub(r"(\d+(?:\.\d+)?)\s*\*\s*10\^(-?\d+)", lambda m: f" ⟦{m.group(1)}|{m.group(2)}⟧ ", s)
    s = re.sub(r"(?<![\d.])10\^(-?\d+)", lambda m: f" ⟦1|{m.group(1)}|p⟧ ", s)
    return s


TOK = re.compile(r"⟦(\d+(?:\.\d+)?)\|(-?\d+)(\|p)?⟧|(\d+(?:\.\d+)?)|([A-Za-zÀ-ÖØ-öø-ÿ][A-Za-z0-9À-ÖØ-öø-ÿ_’']*)|(≈|≤|≥|≠|=|<|>)|([-+*/()^√])|(\S)")


def nombre_lu(mant, exp=0):
    """(valeur exacte, pas du dernier chiffre écrit) ; un entier terminé par des zéros (6 000, 4 200) peut être arrondi à leur rang."""
    d = len(mant.split(".")[1]) if "." in mant else 0
    pas = F(1, 10 ** d)
    if d == 0 and exp == 0 and len(mant) >= 3 and mant.endswith("0"):
        pas = F(10) ** (len(mant) - len(mant.rstrip("0")))
    return F(mant) * F(10) ** exp, pas * F(10) ** exp


def jetons(s, valeurs=None):
    """Hors des $…$, les mots du texte deviennent des séparateurs (« sep ») ; dans une formule, un symbole reste un mot (« autre »).
    Une unité suit un nombre (ou une parenthèse fermante, si ce n'est pas le nom d'une grandeur connue)."""
    valeurs = valeurs or {}
    s = s.replace("$\\mu$s", "µs")
    morceaux = s.split("$")
    res = []
    for k_, morceau in enumerate(morceaux):
        formule = k_ % 2 == 1
        for m in TOK.finditer(norm(morceau)):
            mant, exp, pur, n, mot, rel, op, autre = m.groups()
            if mant:
                v, pas = nombre_lu(mant, int(exp))
                res.append(("num", (v, pas, bool(pur), f"{mant}e{exp}")))
            elif n:
                v, pas = nombre_lu(n)
                res.append(("num", (v, pas, False, n)))
            elif mot:
                prec = res[-1] if res else None
                if mot in UNITES and prec and (prec[0] in ("num", "unit") or (prec == ("op", ")") and mot not in valeurs)):
                    res.append(("unit", mot))
                elif mot in FONCTIONS:
                    res.append(("fn", mot))
                elif formule and mot != "Delta":
                    res.append(("autre", mot))
                else:
                    res.append(("sep", mot))
            elif rel:
                res.append(("rel", rel))
            elif op:
                res.append(("op", op))
            else:
                res.append(("autre" if formule and autre not in "⏎,;:." else "sep", autre))
    return res


def lisible(run):
    return " ".join(t[1][3] if t[0] == "num" else str(t[1]) for t in run)


class Grandeur:
    def __init__(self, si, brut, d):
        self.si, self.brut, self.d = si, brut, d


def trigo(nom, x):
    """cos, sin, tan d'un angle en radians, à 30 chiffres ; abs."""
    if nom == "abs":
        return abs(x)
    getcontext().prec = 60
    x = Decimal(x.numerator) / Decimal(x.denominator)
    s_, c_, terme, k = Decimal(0), Decimal(0), Decimal(1), 0
    while k < 80:                                   # séries de Taylor
        if k % 2 == 0:
            c_ += terme if k % 4 == 0 else -terme
        else:
            s_ += terme if k % 4 == 1 else -terme
        k += 1
        terme = terme * x / k
    return F({"cos": c_, "sin": s_, "tan": s_ / c_}[nom])


def operande(t, valeurs):
    return t[0] in ("num", "fn") or t in (("op", "("), ("op", "√")) or (t[0] == "autre" and t[1] in valeurs)


def evaluer(toks, valeurs=None):
    """expr := terme (± terme)* ; terme := facteur ((× ou ÷ ou rien) facteur)* ;
    facteur := −facteur | √facteur | fonction[^n] facteur | primaire [^ entier] ; primaire := (expr) | nombre [unités] | grandeur nommée."""
    pos = [0]
    valeurs = valeurs or {}

    def voir():
        return toks[pos[0]] if pos[0] < len(toks) else (None, None)

    def prendre():
        t = toks[pos[0]]
        pos[0] += 1
        return t

    def exposant():
        e = prendre() if pos[0] < len(toks) else (None, None)
        if e[0] != "num" or e[1][0].denominator != 1:
            raise ValueError("exposant")
        return int(e[1][0])

    def facteur():
        t = voir()
        if t == ("op", "-"):
            prendre()
            g = facteur()
            return Grandeur(-g.si, -g.brut, g.d)
        if t == ("op", "√"):
            prendre()
            g = facteur()
            if g.d is not None and any(x % 2 for x in g.d):
                raise ValueError("racine d'une dimension impaire")
            return Grandeur(rac(g.si), rac(g.brut), None if g.d is None else tuple(x // 2 for x in g.d))
        if t[0] == "fn":
            prendre()
            n = 1
            if voir() == ("op", "^"):
                prendre()
                n = exposant()
            g = facteur()
            if t[1] != "abs" and g.d not in (None, ZERO):
                raise ValueError("angle avec une unité")
            v = trigo(t[1], g.si) ** n
            return Grandeur(v, v, None) if t[1] != "abs" else Grandeur(abs(g.si), abs(g.brut), g.d)
        nommee = False
        if t == ("op", "("):
            prendre()
            g = expr()
            if voir() != ("op", ")"):
                raise ValueError("parenthèse")
            prendre()
        elif t[0] == "num":
            prendre()
            g = Grandeur(t[1][0], t[1][0], None)
        elif t[0] == "autre" and t[1] in valeurs:
            prendre()
            g, nommee = valeurs[t[1]], True
        else:
            raise ValueError(f"jeton {t}")
        while not nommee and voir()[0] == "unit":
            fac, d = UNITES[prendre()[1]]
            g = Grandeur(g.si * fac, g.brut, g.d if d is None else (d if g.d is None else dim((g.d, 1), (d, 1))))
        while voir() == ("op", "^"):
            prendre()
            n = exposant()
            g = Grandeur(g.si ** n, g.brut ** n, None if g.d is None else tuple(x * n for x in g.d))
        return g

    def terme():
        g = facteur()
        while voir() in (("op", "*"), ("op", "/")) or (pos[0] < len(toks) and voir()[0] != "num" and operande(voir(), valeurs)):
            op = prendre()[1] if voir()[0] == "op" and voir()[1] in "*/" else "*"
            h = facteur()
            d = None if g.d is None and h.d is None else dim((g.d or ZERO, 1), (h.d or ZERO, 1 if op == "*" else -1))
            g = Grandeur(g.si * h.si if op == "*" else g.si / h.si, g.brut * h.brut if op == "*" else g.brut / h.brut, d)
        return g

    def expr():
        g = terme()
        while voir() in (("op", "+"), ("op", "-")):
            op = prendre()[1]
            h = terme()
            if g.d is not None and h.d is not None and g.d != h.d:
                raise ValueError("somme de grandeurs différentes")
            s = 1 if op == "+" else -1
            g = Grandeur(g.si + s * h.si, g.brut + s * h.brut, g.d if g.d is not None else h.d)
        return g

    g = expr()
    if pos[0] != len(toks):
        raise ValueError("reste")
    return g


NUMERIQUE = ("num", "unit", "op", "fn")
BINAIRES = (("op", "*"), ("op", "/"), ("op", "^"), ("op", "+"), ("op", "√"))


def cote(toks, i, sens, valeurs=None):
    """Plus longue suite de jetons numériques (ou de grandeurs de valeur connue) collée à la relation, réduite jusqu'à être
    lisible ; rien si elle prolonge un calcul sur un symbole sans valeur (« 16,0 t² », « m g z »)."""
    valeurs = valeurs or {}
    j = i + sens
    run = []
    while 0 <= j < len(toks) and (toks[j][0] in NUMERIQUE or (toks[j][0] == "autre" and toks[j][1] in valeurs)):
        run.append(toks[j])
        j += sens
    if sens < 0:
        run.reverse()
    if run and 0 <= j < len(toks) and toks[j][0] == "autre":
        return [], None                                                     # le calcul continue sur un symbole sans valeur
    while run:
        debut_ = i - len(run) if sens < 0 else i + 1
        if sens < 0 and debut_ > 0 and toks[debut_ - 1] == ("op", "^"):      # un exposant n'est pas un membre de la relation
            run = run[1:]
            continue
        if any(t[0] == "num" or (t[0] == "autre" and t[1] in valeurs) for t in run):
            try:
                return run, evaluer(run, valeurs)
            except (ValueError, ZeroDivisionError):
                pass
        run = run[1:] if sens < 0 else run[:-1]
    return [], None


SYMB_DIM = {"v": VIT, "vsol": VIT, "vair": VIT, "vAB": VIT, "vBA": VIT, "c": VIT, "u": VIT, "lambda": LONG, "lambdasol": LONG,
            "lambdaair": LONG, "d": LONG, "x": LONG, "x1": LONG, "x2": LONG, "y": LONG, "T": DUREE, "t": DUREE, "t1": DUREE, "t2": DUREE,
            "tAB": DUREE, "tBA": DUREE, "tau": DUREE, "f": FREQ}


OPERANDES = ("op", "autre", "num", "unit", "fn")       # un symbole précédé d'un opérande (produit implicite « m g ») n'est pas en tête de chaîne


def relations(brut, ou, valeurs=None):
    toks = jetons(brut, valeurs)
    chaine = None
    for i, (genre, val) in enumerate(toks):
        if genre in ("autre", "sep"):
            suiv = toks[i + 1] if i + 1 < len(toks) else ("", "")
            prec = toks[i - 1] if i else ("", "")
            puis = toks[i + 2:i + 4]
            if genre == "sep":
                chaine = None
            elif val in SYMB_DIM and suiv == ("op", "^") and len(puis) == 2 and puis[0][0] == "num" and puis[1][0] == "rel" and prec[0] not in OPERANDES:
                n = int(puis[0][1][0])
                chaine = (f"{val}^{n}", tuple(x * n for x in SYMB_DIM[val]))
            elif val in SYMB_DIM and suiv[0] == "rel" and prec[0] not in OPERANDES:
                chaine = (val, SYMB_DIM[val])
            elif val in SYMB_DIM and suiv[0] == "op" and prec[0] != "rel":
                chaine = None
            elif val not in SYMB_DIM:
                chaine = None
            continue
        if genre != "rel":
            continue
        rel = val
        rg, g = cote(toks, i, -1, valeurs)
        rd, d = cote(toks, i, +1, valeurs)
        if g is None and d is None:
            continue
        if chaine:
            for c_, r_ in ((g, rg), (d, rd)):
                if c_ is not None and c_.d is not None:
                    stats["symboles"] += 1
                    ok(c_.d == chaine[1], f"{ou} : unité qui ne convient pas à {chaine[0]} ({lisible(r_)})")
        if g is None or d is None:
            continue
        nomme_g, nomme_d = (any(t[0] == "autre" for t in r_) for r_ in (rg, rd))
        stats["nommees"] += nomme_g or nomme_d
        lien = f"{ou} : « {lisible(rg)} {rel} {lisible(rd)} »"
        nums_d = [t[1] for t in rd if t[0] == "num"]
        if (nomme_g and d.d is None) or (nomme_d and g.d is None):
            a, b, fac = g.brut, d.brut, F(1)     # grandeur nommée face à un calcul sans unité : nombres dans l'unité où la grandeur est donnée
        elif g.d is not None and d.d is not None:
            stats["unites"] += 1
            ok(g.d == d.d, f"unités incompatibles, {lien}")
            a, b = g.si, d.si
            unite_d = [t[1] for t in rd if t[0] == "unit" and UNITES[t[1]][1] is not None]
            fac = UNITES[unite_d[-1]][0] if unite_d else F(1)
        else:
            a, b, fac = g.brut, d.brut, F(1)
        if rel == "=":
            stats["egalites"] += 1
            ok(a == b, f"égalité fausse, {lien}")
        elif rel == "≈":
            if not nums_d:
                continue
            stats["arrondis"] += 1
            tol = nums_d[-1][1] / 2 * fac
            if any(t[0] in ("op", "fn") and t[1] in ("*", "/", "+", "-", "√", "cos", "sin", "tan") for t in rd):
                # calcul à droite fait sur des valeurs arrondies : erreur relative = somme des demi-pas relatifs de ses nombres non entiers
                rel_ = F(0)
                for j_, t_ in enumerate(rd):
                    if t_[0] == "num" and not t_[1][2] and t_[1][0] != 0 and ("." in t_[1][3] or "e" in t_[1][3]):
                        puiss = rd[j_ + 2][1][0] if rd[j_ + 1:j_ + 2] == [("op", "^")] and j_ + 2 < len(rd) and rd[j_ + 2][0] == "num" else 1
                        rel_ += t_[1][1] / 2 / abs(t_[1][0]) * puiss
                if rel_:
                    tol = abs(b) * rel_
                if all(t_[1] in "+-()" for t_ in rd if t_[0] in ("op", "fn")):
                    # somme ou différence de valeurs arrondies : les demi-pas s'ajoutent (erreur absolue)
                    tol = max(tol, sum(t_[1][1] / 2 for t_ in rd if t_[0] == "num" and not t_[1][2] and ("." in t_[1][3] or "e" in t_[1][3])) * fac)
            ok(abs(a - b) <= tol and a != b, f"arrondi faux (ou égalité exacte), {lien}")
        else:
            stats["comparaisons"] += 1
            vrai = {"<": a < b, ">": a > b, "≤": a <= b, "≥": a >= b, "≠": a != b}[rel]
            ok(vrai, f"comparaison fausse, {lien}")


def textes(code_):
    """Textes écrits sur une figure : contenu des nœuds « … {texte}; »."""
    res = []
    for m in re.finditer(r"(?:\]|\))\s*\{", code_):
        fin = accolade(code_, m.end() - 1)
        if code_[fin + 1:fin + 3].lstrip().startswith(";"):
            res.append(code_[m.end():fin])
    return res


def boites(txt, genre):
    return re.findall(rf"^::: {genre}[^\n]*\n(.*?)\n:::", txt, re.S | re.M)


def une_ligne(txt):
    return re.sub(r"\$\$(.+?)\$\$", lambda m: "$" + m.group(1).replace("\n", " ") + "$", txt, flags=re.S)


for n_ligne, ligne in enumerate(une_ligne(CORPS).splitlines(), 1):
    if ligne.startswith("|"):
        continue
    relations(ligne, f"page, ligne {n_ligne}")
for q_, r_ in INFO["faq"]:
    relations(r_, f"FAQ « {q_} »")
for f in INFO["figures"]:
    relations(f["alt"], f"texte de l’image {f['nom']}")
for champ in ("description", "chapo", "resume"):
    relations(INFO[champ], champ)
for nom, c_ in code.items():
    for t_ in textes(c_):
        relations(t_, f"schéma {nom}")


# ---------------------------------------------------------------- 2. Données et réponses recalculées
exos = re.split(r"^## Exercice (\d+) :", CORPS, flags=re.M)
EN, CO = {}, {}
for i in range(1, len(exos), 2):
    k = int(exos[i])
    en, co = exos[i + 1].split("[CORRECTION]")
    EN[k], CO[k] = en, co.split("[FIN_CORRECTION]")[0]
QUESTIONS = {1: 4, 2: 4, 3: 4, 4: 4}
ok(sorted(EN) == [1, 2, 3, 4], "exercices 1 à 4")
for k_ in (1, 2, 3, 4):
    EN.setdefault(k_, "")
    CO.setdefault(k_, "")


def question(k, q):
    parts = re.split(r"^#### Question (\d+) :", CO[k], flags=re.M)
    return dict(zip(map(int, parts[1::2]), parts[2::2])).get(q, "")


def resultat(k, q):
    return " ".join(boites(question(k, q), "resultat"))


def erreur(k, q):
    return " ".join(boites(question(k, q), "attention Erreur fréquente"))


NB = r"(\d+(?:\\,\d{3})*(?:\{,\}\d+)?)"
NBS = r"(\d+(?:\{,\}\d+)?) \\times 10\^\{(-?\d+)\}"


def lire(k, motif, quoi, ou=None):
    m = re.search(motif, EN[k] if ou is None else ou)
    ok(m is not None, f"Ex{k} : donnée introuvable ({quoi})")
    if not m:
        return F(-1)
    v = F(m.group(1).replace("\\,", "").replace("{,}", "."))
    if m.re.groups >= 2 and m.group(2) is not None and re.fullmatch(r"-?\d+", m.group(2)):
        v *= F(10) ** int(m.group(2))
    return v


def fr(x, d=None):
    """Nombre écrit comme dans la page : 1\\,140 ; 0{,}98 ; avec d décimales si d est donné (d < 0 : arrondi aux dizaines…)."""
    x = F(x)
    q = Decimal(x.numerator) / Decimal(x.denominator)
    if d is None:
        ok(q * 10 ** 6 == int(q * 10 ** 6), f"nombre non décimal écrit sans arrondi : {float(x)}")
        s = format(q.normalize(), "f")
    else:
        s = format(q.quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP), "f") if d >= 0 else \
            format((q / 10 ** -d).quantize(Decimal(1), rounding=ROUND_HALF_UP) * 10 ** -d, "f")
    signe = ""
    if s.startswith("-"):
        signe, s = "-", s[1:]
    ent, _, frac = s.partition(".")
    g_ = []
    while len(ent) > 3 and ent.isdigit():
        g_.insert(0, ent[-3:])
        ent = ent[:-3]
    ent = "\\,".join([ent] + g_)
    return signe + ent + ("{,}" + frac if frac else "")


def arr(x, d):
    """Valeur arrondie à d décimales (demi vers le haut) ; d < 0 : aux dizaines, centaines…"""
    return F(fr(x, d).replace("\\,", "").replace("{,}", "."))


def expo(x):
    x = F(x)
    e = 0
    while x >= 10:
        x, e = x / 10, e + 1
    while x < 1:
        x, e = x * 10, e - 1
    return x, e


def sci(x, d):
    """Écriture scientifique de la page : 1{,}80 \\times 10^{-4} (d décimales sur la mantisse)."""
    m_, e = expo(x)
    if arr(m_, d) >= 10:
        m_, e = m_ / 10, e + 1
    return f"{fr(m_, d)} \\times 10^{{{e}}}"


def arr_sci(x, d):
    m_, e = expo(x)
    return arr(m_, d) * F(10) ** e


def sans_erreur(txt):
    """Texte d'une question sans son encadré « Erreur fréquente » (qui écrit exprès des valeurs fausses)."""
    return re.sub(r"::: attention Erreur fréquente\n.*?\n:::", " ", txt, flags=re.S)


def pareil(a, b, quoi):
    """Égalité de deux textes ; en cas d'écart, le début de la différence."""
    if a == b:
        ok(True, quoi)
        return
    i = next((j for j in range(min(len(a), len(b))) if a[j] != b[j]), min(len(a), len(b)))
    ok(False, f"{quoi} : écart au caractère {i} « {a[max(0, i - 30):i + 40]} » ≠ « {b[max(0, i - 30):i + 40]} »")


def etapes(k, q):
    return re.findall(r"^::: etape [^\n]*\n(.*?)\n:::$", question(k, q), re.S | re.M)


def contexte(k):
    """Texte de l'énoncé entre la ligne de thème et la première question."""
    t_ = EN[k].split("\n\n", 2)[-1]
    return t_[:t_.index("\n1. ")].strip() if "\n1. " in t_ else t_


def posees(k):
    return re.findall(r"^(\d+\. .*)$", EN[k], re.M)


V = {}


def T(modele):
    """Texte attendu : chaque «clé» est remplacée par la valeur recalculée V[clé]."""
    def r_(m):
        ok(m.group(1) in V, f"valeur inconnue «{m.group(1)}»")
        return V.get(m.group(1), "?")
    return re.sub(r"«(\w+)»", r_, modele)


# ---------------------------------------------------------------- Rappel du cours et conseils
RAPPEL = boites(CORPS, "rappel")
ok(len(RAPPEL) == 1, "un seul rappel du cours")
pareil(RAPPEL[0] if RAPPEL else "", '- **Onde mécanique progressive** : propagation d’une perturbation dans un milieu matériel, de proche en proche, sans transport de matière mais avec transport d’énergie. Elle ne se propage pas dans le vide.\n- **Onde transversale ou longitudinale** : l’onde est transversale si les points du milieu se déplacent perpendiculairement à la direction de propagation, longitudinale s’ils se déplacent parallèlement à cette direction.\n- **Célérité** : $v = \\dfrac{d}{\\Delta t}$, en mètres par seconde, où $d$ est la distance parcourue par la perturbation pendant la durée $\\Delta t$. Elle dépend du milieu de propagation.\n- **Retard** : un point situé à la distance $d$ de la source reproduit le mouvement de la source avec le retard $\\tau = \\dfrac{d}{v}$.\n- **Onde périodique** : la période $T$, en secondes, est la plus petite durée au bout de laquelle un point du milieu retrouve le même état ; la fréquence vaut $f = \\dfrac{1}{T}$, en hertz. La longueur d’onde $\\lambda$, en mètres, est la plus petite distance entre deux points du milieu dans le même état : c’est la distance parcourue par l’onde pendant une période, $\\lambda = v\\,T = \\dfrac{v}{f}$. La fréquence est imposée par la source.\n- **Points en phase** : deux points séparés d’un nombre entier de longueurs d’onde vibrent en phase ; séparés d’un nombre impair de demi-longueurs d’onde, ils vibrent en opposition de phase.', "rappel du cours")
CONSEIL = boites(CORPS, "conseil")
ok(len(CONSEIL) == 1, "un seul encadré de conseils")
pareil(CONSEIL[0] if CONSEIL else "", '- Les exercices vont de la **perturbation qui se propage** à l’**onde périodique** : un long ressort-jouet filmé d’au-dessus, les vibrations du sol produites par un camion vibreur, une piscine à vagues puis, pour finir, un exercice type bac sur l’anémomètre à ultrasons.\n- Cherchez chaque exercice **seul, au brouillon**, puis ouvrez la correction détaillée : elle donne la méthode, chaque étape, le résultat et l’erreur fréquente à éviter.\n- Convertissez **chaque grandeur** avant de calculer : les distances en mètres, les durées en secondes ; une célérité s’exprime alors en mètres par seconde.', "conseils de l’introduction")
for morceau in ("sans transport de matière mais avec transport d’énergie", "Elle ne se propage pas dans le vide",
                "perpendiculairement à la direction de propagation, longitudinale s’ils se déplacent parallèlement à cette direction",
                "$v = \\dfrac{d}{\\Delta t}$", "$\\tau = \\dfrac{d}{v}$", "$f = \\dfrac{1}{T}$", "$\\lambda = v\\,T = \\dfrac{v}{f}$",
                "La fréquence est imposée par la source", "séparés d’un nombre entier de longueurs d’onde vibrent en phase",
                "séparés d’un nombre impair de demi-longueurs d’onde, ils vibrent en opposition de phase"):
    ok(morceau in (RAPPEL[0] if RAPPEL else ""), f"rappel : « {morceau[:50]} »")
for morceau in ("les distances en mètres, les durées en secondes", "la méthode, chaque étape, le résultat et l’erreur fréquente"):
    ok(morceau in (CONSEIL[0] if CONSEIL else ""), f"conseils : « {morceau} »")

# ---------------------------------------------------------------- Exercice 1 : le ressort-jouet
L1 = lire(1, r"étendu sur le carrelage d’un couloir, sur \$" + NB + r"\$ m\.", "longueur du ressort")
R1 = lire(1, r"Un ruban rouge est noué sur une spire, à \$" + NB + r"\$ m de sa main\.", "position du ruban")
X11 = lire(1, r"le centre de la zone serrée est en \$x_1 = " + NB + r"\$ m", "x₁")
T11 = lire(1, r"\$x_1 = [^$]*\$ m à \$t_1 = " + NB + r"\$ s", "t₁")
X12 = lire(1, r"puis en \$x_2 = " + NB + r"\$ m", "x₂")
T12 = lire(1, r"\$x_2 = [^$]*\$ m à \$t_2 = " + NB + r"\$ s\.", "t₂")
ok((L1, R1, X11, T11, X12, T12) == (FIG.EX1_L, FIG.EX1_RUBAN, FIG.EX1_X1, FIG.EX1_T1, FIG.EX1_X2, FIG.EX1_T2), "Ex1 : données ≠ figures.py")
ok("La main commence son geste à $t = 0$" in EN[1] and "une élève tient l’autre, à l’abscisse $x = 0$" in EN[1], "Ex1 : origines des temps et des abscisses")
D1, DT1 = X12 - X11, T12 - T11
V1 = D1 / DT1
TAU1 = R1 / V1
ERR13 = X12 / T12
ERR14 = (L1 - R1) / V1
ok(V1 == FIG.EX1_V and TAU1 == FIG.EX1_TAU, "Ex1 : calculs de figures.py ≠ calculs refaits")
ok(F(1) <= V1 <= 10 and 0 < X11 < X12 < R1 < L1 <= 10 and T11 < T12 < TAU1, "Ex1 : ressort-jouet vraisemblable, zone serrée vue deux fois avant d’atteindre le ruban")
# modèle des figures : la main se déplace de A sin²(π t / D) pendant D ; la spire d'abscisse x reproduit ce mouvement avec le retard x / v.
# La zone serrée est centrée sur la spire de repos x = v (t − D/4), où le déplacement décroît le plus vite avec x ; cette spire est poussée de A/2,
# le centre vu sur l'image est donc en v (t − D/4) + A/2. La zone étirée : spire de repos v (t − 3 D/4), vue en v (t − 3 D/4) + A/2.
GESTE, AMPL = F(FIG.EX1_D), F(FIG.EX1_A)
ok(X11 == V1 * (T11 - GESTE / 4) + AMPL / 2 and X12 == V1 * (T12 - GESTE / 4) + AMPL / 2, "Ex1 : le centre de la zone serrée des figures passe en x₁ à t₁ et en x₂ à t₂")
ok(X11 < V1 * T11 and X12 < V1 * T12, "Ex1 Q3, erreur : le centre de la zone serrée quitte la main un peu après le début du geste")
ok(AMPL == F(1, 10) and GESTE <= F(1, 4), "Ex1 : la main pousse d’une dizaine de centimètres, d’un geste bref")
ok(arr(ERR13, 1) != V1 and L1 - R1 > 1, "Ex1 : les erreurs fréquentes donnent d’autres valeurs")
V.update(e1_l=fr(L1, 1), e1_r=fr(R1, 2), e1_x1=fr(X11, 2), e1_t1=fr(T11, 2), e1_x2=fr(X12, 2), e1_t2=fr(T12, 2), e1_d=fr(D1, 2), e1_dt=fr(DT1, 2),
         e1_v=fr(V1, 1), e1_tau=fr(TAU1, 2), e1_err2=fr(L1 - R1, 2), e1_err3=fr(ERR13, 1), e1_err4=fr(ERR14, 2))

# ---------------------------------------------------------------- Exercice 2 : les camions vibreurs
D2 = lire(2, r"le géophone \$\\mathrm\{G_2\}\$ est \$" + NB + r"\$ m plus loin que le géophone", "distance des géophones")
TAU2 = lire(2, r"atteignent \$\\mathrm\{G_2\}\$ avec un retard de \$" + NB + r"\$ s sur", "retard")
FMIN2 = lire(2, r"de fréquence comprise entre \$" + NB + r"\$ Hz", "seuil bas de l’audition")
FMAX2 = lire(2, r"Hz et \$" + NB + r"\$ kHz ;", "seuil haut de l’audition") * 1000
VAIR = lire(2, r"\$v_\{\\text\{air\}\} = " + NB + r"\$ m/s\.", "célérité du son dans l’air")
ok((D2, TAU2, VAIR, (FMIN2, FMAX2)) == (FIG.EX2_D, FIG.EX2_TAU, FIG.EX2_VAIR, FIG.AUDIBLE), "Ex2 : données ≠ figures.py")
N2, DUREE2 = FIG.EX2_N, F(FIG.EX2_DUREE)                    # lus sur l'enregistrement (relu plus loin, point par point)
T2 = DUREE2 / N2
F2 = 1 / T2
V2 = D2 / TAU2
LS2 = V2 * T2
LA2 = VAIR * T2
ok((T2, F2, V2, LS2, LA2) == (FIG.EX2_T, FIG.EX2_F, FIG.EX2_V, FIG.EX2_LSOL, FIG.EX2_LAIR), "Ex2 : calculs de figures.py ≠ calculs refaits")
ok(FMIN2 <= F2 <= FMAX2 and F2 < 100 and 1 / DUREE2 < FMIN2, "Ex2 Q1 : 25 Hz est audible et très grave ; l’erreur, 5 Hz, est un infrason")
ok(100 <= V2 <= 1500 and 1 <= F2 <= 120, "Ex2 : vibrations du sol vraisemblables (célérité de 100 à 1 500 m/s, fréquence de 1 à 120 Hz)")
ok(V2 > VAIR and LS2 > LA2, "Ex2 Q4 : le son est plus lent dans l’air que les vibrations dans ce sol, sa longueur d’onde plus courte")
ok(arr(V2 / LS2, 0) == F2 and VAIR / LS2 != F2, "Ex2 : λ = v / f ; l’erreur de la question 4 change la fréquence")
V.update(e2_d=fr(D2), e2_tau=fr(TAU2, 3), e2_fmin=fr(FMIN2), e2_fmax=fr(FMAX2 / 1000), e2_vair=fr(VAIR), e2_n=str(N2), e2_duree=fr(DUREE2, 3),
         e2_t=fr(T2, 3), e2_f=fr(F2), e2_v=fr(V2), e2_ls=fr(LS2), e2_la=fr(LA2, 1), e2_err1=fr(1 / DUREE2, 1), e2_err2=fr(D2 * TAU2),
         e2_err3=fr(V2 / T2), e2_err4=fr(VAIR / LS2))

# ---------------------------------------------------------------- Exercice 3 : la piscine à vagues
PLAGE = lire(3, r"Jusqu’au début de la plage, à \$" + NB + r"\$ m de la machine", "début de la plage")
P31 = lire(3, r"dans l’axe du bassin, à \$" + NB + r"\$ m l’un de l’autre ; deux autres", "premiers nageurs")
P32 = lire(3, r"deux autres, à \$" + NB + r"\$ m l’un de l’autre\.", "seconds nageurs")
ok(PLAGE == FIG.EX3_PLAGE and (P31, P32) == tuple(b_ - a_ for a_, b_ in FIG.EX3_PAIRES), "Ex3 : données ≠ figures.py")
A3, T3, L3, C3 = F(FIG.EX3_A), F(FIG.EX3_T), F(FIG.EX3_L), F(FIG.EX3_CRETE)     # lus sur les graphiques (relus plus loin, point par point)
CREUX3 = tuple(F(c_) for c_ in FIG.CREUX3)
ok(CREUX3[1] - CREUX3[0] == 2 * T3 and all((c_ / T3 - F(3, 4)).denominator == 1 for c_ in CREUX3), "Ex3 : deux creux du ballon, deux périodes entre eux")
CRETES3 = (C3, C3 + L3, C3 + 2 * L3)
V3 = L3 / T3
DT3 = PLAGE / V3
ok((V3, DT3) == (FIG.EX3_V, FIG.EX3_DT), "Ex3 : calculs de figures.py ≠ calculs refaits")
ok(F(1, 2) <= V3 <= 5 and 2 <= T3 <= 10 and F(1, 10) <= A3 <= 1 and PLAGE > CRETES3[-1], "Ex3 : piscine à vagues vraisemblable")
ok(P31 / L3 == F(1, 2) and (P32 / L3).denominator == 1, "Ex3 Q4 : 6,0 m, une demi-longueur d’onde ; 24 m, deux longueurs d’onde")
CREUX_SUIV = CRETES3[1] + L3 / 2
V.update(e3_plage=fr(PLAGE), e3_p1=fr(P31, 1), e3_p2=fr(P32), e3_c1=fr(CREUX3[0], 1), e3_c2=fr(CREUX3[1]), e3_t=fr(T3, 1), e3_a=fr(A3, 2),
         e3_err1=fr(2 * A3, 2), e3_x1=fr(CRETES3[0], 1), e3_x2=fr(CRETES3[1]), e3_x3=fr(CRETES3[2]), e3_l=fr(L3), e3_creux=fr(CREUX_SUIV),
         e3_err2=fr(CREUX_SUIV - CRETES3[1], 1), e3_v=fr(V3, 1), e3_dt=fr(DT3), e3_err3=fr(T3 / L3, 2), e3_r1=fr(P31 / L3, 2))

# ---------------------------------------------------------------- Exercice 4 : l'anémomètre à ultrasons
D4 = lire(4, r"à une distance \$d = " + NB + r"\$ cm l’un de l’autre", "distance A–B") / 100
TAB = lire(4, r"\| de A vers B \| \$t_\{AB\} = " + NB + r"\$ µs \|", "durée de A vers B") / 10 ** 6
TBA = lire(4, r"\| de B vers A \| \$t_\{BA\} = " + NB + r"\$ µs \|", "durée de B vers A") / 10 ** 6
C15 = lire(4, r"\$c = " + NB + r"\$ m/s à \$15\$ °C", "célérité à 15 °C")
C25 = lire(4, r"et \$c = " + NB + r"\$ m/s à \$25\$ °C\.", "célérité à 25 °C")
FMIN4 = lire(4, r"perçoit les sons de \$" + NB + r"\$ Hz", "seuil bas de l’audition")
FMAX4 = lire(4, r"Hz à \$" + NB + r"\$ kHz ;", "seuil haut de l’audition") * 1000
ok((D4, TAB, TBA, C15, C25, (FMIN4, FMAX4)) == (FIG.EX4_D, FIG.EX4_TAB, FIG.EX4_TBA, FIG.EX4_C15, FIG.EX4_C25, FIG.AUDIBLE), "Ex4 : données ≠ figures.py")
N4, DUREE4 = FIG.EX4_N, F(FIG.EX4_DUREE5)                  # 5 périodes en 125 µs, lues sur l'oscillogramme (relu plus loin)
T4US = DUREE4 / N4
T4 = T4US / 10 ** 6
F4 = 1 / T4
LAM4 = C15 * T4
VAB, VBA = D4 / TAB, D4 / TBA
VABR, VBAR = arr(VAB, 0), arr(VBA, 0)
U4 = (VABR - VBAR) / 2
C4 = (VABR + VBAR) / 2
US4 = VABR - C25
ok((T4, F4, LAM4, VAB, VBA, U4, C4, US4) == (FIG.EX4_T, FIG.EX4_F, FIG.EX4_LAMBDA, FIG.EX4_VAB, FIG.EX4_VBA, FIG.EX4_U, FIG.EX4_C, FIG.EX4_U_SIMPLE),
   "Ex4 : calculs de figures.py ≠ calculs refaits")
ok(F4 > FMAX4 and VAB > VBA and C4 == C15 and U4 > 0, "Ex4 : ultrasons ; vent de A vers B ; c = 340 m/s, l’air est à 15 °C")
ok(arr((VAB - VBA) / 2, 0) == U4 and arr((VAB + VBA) / 2, 0) == C4, "Ex4 Q3 : u et c identiques avec les célérités non arrondies")
ok(arr(F("331.3") + F("0.6") * 15, 0) == C15 and arr(F("331.3") + F("0.6") * 25, 0) == C25, "Ex4 : célérité du son selon la température, c ≈ 331,3 + 0,6 θ")
ok(F(20000) <= F4 <= 500000 and F(1, 10) <= D4 <= F(1, 2) and U4 <= 40, "Ex4 : anémomètre vraisemblable (ultrasons, 10 à 50 cm, vent jusqu’à 40 m/s)")
ok(C25 - C4 == U4 - US4, "Ex4 Q4 : l’erreur de 6 m/s sur c passe tout entière dans u")
V.update(e4_d=fr(D4 * 100, 1), e4_dm=fr(D4, 3), e4_tab=fr(TAB * 10 ** 6, 1), e4_tba=fr(TBA * 10 ** 6, 1), e4_tab6=f"{fr(TAB * 10 ** 6, 1)} \\times 10^{{-6}}",
         e4_tba6=f"{fr(TBA * 10 ** 6, 1)} \\times 10^{{-6}}", e4_c15=fr(C15), e4_c25=fr(C25), e4_fmin=fr(FMIN4), e4_fmax=fr(FMAX4 / 1000), e4_n=str(N4),
         e4_duree=fr(DUREE4), e4_t=fr(T4US), e4_t6=f"{fr(T4US)} \\times 10^{{-6}}", e4_f=sci(F4, 1), e4_fk=fr(F4 / 1000), e4_lam=sci(LAM4, 1),
         e4_lammm=fr(LAM4 * 1000, 1), e4_vab=fr(VABR), e4_vba=fr(VBAR), e4_u=fr(U4), e4_c=fr(C4), e4_kmh=fr(U4 * F(36, 10)), e4_us=fr(US4),
         e4_kmh2=fr(US4 * F(36, 10), 1), e4_ecart=fr(C25 - C4), e4_errc=fr((C25 - C15) / C15 * 100, 1), e4_erru=fr((U4 - US4) / U4 * 100),
         e4_err1=fr(1 / T4US, 3), e4_err2=sci(D4 * 100 / TAB, 2), e4_err3=fr(VABR - VBAR))
# ---------------------------------------------------------------- Textes des exercices, réécrits à partir des seules données
# (chaque «clé» est une valeur recalculée dans specifique_b.py)
pareil(contexte(1), T(r"""Au club de sciences, un long ressort-jouet à spires souples est étendu sur le carrelage d’un couloir, sur $«e1_l»$ m. Une extrémité est attachée au pied d’une table ; une élève tient l’autre, à l’abscisse $x = 0$. Un ruban rouge est noué sur une spire, à $«e1_r»$ m de sa main.

- Geste A : l’élève pousse brusquement sa main vers la table, dans l’axe du ressort, puis la ramène. Une zone où les spires sont serrées, suivie d’une zone où elles sont écartées, parcourt le ressort.
- Geste B : elle déplace vivement sa main sur le côté, perpendiculairement au ressort, puis la ramène. Une bosse parcourt le ressort.

Une vidéo du geste A, filmée d’au-dessus, donne deux images du ressort. La main commence son geste à $t = 0$ ; le centre de la zone serrée est en $x_1 = «e1_x1»$ m à $t_1 = «e1_t1»$ s, puis en $x_2 = «e1_x2»$ m à $t_2 = «e1_t2»$ s.

[IMAGE_1]"""), "Ex1 : énoncé")
pareil(posees(1), [T(r"""1. Pour chacun des deux gestes, l’onde qui parcourt le ressort est-elle transversale ou longitudinale ?"""),
                   T(r"""2. Au passage de la perturbation du geste A, le ruban avance d’une dizaine de centimètres vers la table, puis revient à sa place. Qu’est-ce qui se propage le long du ressort ?"""),
                   T(r"""3. Calculer la célérité de la perturbation du geste A."""),
                   T(r"""4. Le ruban reproduit le mouvement de la main avec un retard $\tau$. Calculer ce retard. À quel instant le ruban commence-t-il à bouger ?""")], "Ex1 : questions")
pareil(etapes(1, 1), [T(r"""Les spires avancent puis reculent dans l’axe du ressort, comme la main : elles se déplacent parallèlement à la direction de propagation."""),
                      T(r"""Chaque spire s’écarte sur le côté puis revient, comme la main, pendant que la bosse avance vers la table : les spires se déplacent perpendiculairement à la direction de propagation.""")], "Ex1 Q1 : étapes")
pareil(resultat(1, 1), T(r"""Le geste A produit une onde longitudinale, faite de compressions et d’étirements du ressort ; le geste B produit une onde transversale."""), "Ex1 Q1 : résultat")
pareil(erreur(1, 1), T(r"""Croire qu’une onde est longitudinale parce qu’elle avance le long du ressort : les deux ondes avancent le long du ressort. Ce qui compte, c’est l’angle $\alpha$ entre le déplacement des spires et la direction de propagation : $\alpha = 0°$ dans le geste A, $\alpha = 90°$ dans le geste B."""), "Ex1 Q1 : erreur fréquente")
pareil(etapes(1, 2), [T(r"""Le ruban, noué sur une spire, avance d’une dizaine de centimètres puis revient à sa place : la spire oscille autour de sa position, elle ne part pas vers la table. Le ressort ne se déplace pas, seule sa déformation avance."""),
                      T(r"""Quand la perturbation atteint la table, elle pousse le pied de la table : l’énergie fournie par la main a parcouru les $«e1_l»$ m du ressort.""")], "Ex1 Q2 : étapes")
pareil(resultat(1, 2), T(r"""Une perturbation, la déformation du ressort, se propage de spire en spire : l’onde transporte de l’énergie, de la main jusqu’à la table, mais pas de matière."""), "Ex1 Q2 : résultat")
pareil(erreur(1, 2), T(r"""Croire que la spire du ruban part avec la perturbation : elle aurait parcouru $«e1_l» - «e1_r» = «e1_err2»$ m jusqu’à la table. Elle ne s’écarte que d’une dizaine de centimètres de sa place, puis revient."""), "Ex1 Q2 : erreur fréquente")
pareil(etapes(1, 3), [T(r"""Entre les deux images, le centre de la zone serrée avance de $d = x_2 - x_1$, pendant la durée $\Delta t = t_2 - t_1$ :
$$
d = «e1_x2» - «e1_x1» = «e1_d»\ \text{m}
$$
$$
\Delta t = «e1_t2» - «e1_t1» = «e1_dt»\ \text{s}
$$"""),
                      T(r"""$$
v = \dfrac{d}{\Delta t} = \dfrac{«e1_d»}{«e1_dt»} = «e1_v»\ \text{m/s}
$$""")], "Ex1 Q3 : étapes")
pareil(resultat(1, 3), T(r"""La perturbation se propage le long du ressort à la célérité $v = «e1_v»$ m/s."""), "Ex1 Q3 : résultat")
pareil(erreur(1, 3), T(r"""Diviser la position $x_2$ par l’instant $t_2$ : $\dfrac{«e1_x2»}{«e1_t2»} \approx «e1_err3»$ m/s. Le centre de la zone serrée ne quitte pas la main à $t = 0$, mais un peu après le début du geste : il faut une distance parcourue et la durée de ce parcours."""), "Ex1 Q3 : erreur fréquente")
pareil(etapes(1, 4), [T(r"""La source de l’onde est la main. Le ruban est à $d = «e1_r»$ m de la main, et la perturbation avance à $v = «e1_v»$ m/s."""),
                      T(r"""$$
\tau = \dfrac{d}{v} = \dfrac{«e1_r»}{«e1_v»} = «e1_tau»\ \text{s}
$$
La main commence son geste à $t = 0$ : le ruban commence le même mouvement $«e1_tau»$ s plus tard.""")], "Ex1 Q4 : étapes")
pareil(resultat(1, 4), T(r"""Le ruban reproduit le mouvement de la main avec un retard $\tau = «e1_tau»$ s : il commence à bouger à $t = «e1_tau»$ s."""), "Ex1 Q4 : résultat")
pareil(erreur(1, 4), T(r"""Compter la distance depuis la table : $\dfrac{6{,}0 - «e1_r»}{«e1_v»} = «e1_err4»$ s. Le retard se compte depuis la source de l’onde, la main, d’où part la perturbation."""), "Ex1 Q4 : erreur fréquente")
pareil(contexte(2), T(r"""Pour chercher de l’eau chaude dans le sous-sol, une campagne de prospection géothermique fait vibrer le sol avec des camions vibreurs. Chaque camion appuie sur la chaussée une plaque d’acier, qu’il fait vibrer de haut en bas. Pour un essai, la plaque vibre à une fréquence constante. Deux géophones, des capteurs qui enregistrent les vibrations du sol, sont posés en surface, alignés avec le camion : le géophone $\mathrm{G_2}$ est $«e2_d»$ m plus loin que le géophone $\mathrm{G_1}$. Les vibrations atteignent $\mathrm{G_2}$ avec un retard de $«e2_tau»$ s sur $\mathrm{G_1}$. L’enregistrement du géophone $\mathrm{G_1}$ est reproduit sous le schéma.

[IMAGE_6]

Données : l’oreille humaine perçoit les sons de fréquence comprise entre $«e2_fmin»$ Hz et $«e2_fmin»$ kHz ; célérité du son dans l’air, $v_{\text{air}} = «e2_vair»$ m/s."""), "Ex2 : énoncé")
pareil(posees(2), [T(r"""1. Mesurer la période des vibrations sur l’enregistrement du géophone $\mathrm{G_1}$, puis calculer leur fréquence. Les riverains peuvent-ils entendre le camion vibrer ?"""),
                   T(r"""2. Calculer la célérité des vibrations dans le sol."""),
                   T(r"""3. Calculer la longueur d’onde des vibrations dans le sol."""),
                   T(r"""4. La plaque fait aussi vibrer l’air, à la même fréquence : le camion produit un son. Calculer la longueur d’onde de ce son dans l’air. Pourquoi diffère-t-elle de celle des vibrations du sol ?""")], "Ex2 : questions")
pareil(etapes(2, 1), [T(r"""Sur l’enregistrement, $«e2_n»$ périodes durent $«e2_duree»$ s : $T = \dfrac{«e2_duree»}{«e2_n»} = «e2_t»$ s."""),
                      T(r"""$$
f = \dfrac{1}{T} = \dfrac{1}{«e2_t»} = «e2_f»\ \text{Hz}
$$
Cette fréquence est comprise entre $«e2_fmin»$ Hz et $«e2_fmin»$ kHz.""")], "Ex2 Q1 : étapes")
pareil(resultat(2, 1), T(r"""La période vaut $T = «e2_t»$ s et la fréquence $f = «e2_f»$ Hz : c’est un son audible, très grave. Les riverains entendent le camion gronder."""), "Ex2 Q1 : résultat")
pareil(erreur(2, 1), T(r"""Prendre la durée des $«e2_n»$ périodes pour une seule période : $f = \dfrac{1}{«e2_duree»} = «e2_err1»$ Hz, un infrason, cinq fois trop grave. On divise d’abord la durée mesurée par le nombre de périodes."""), "Ex2 Q1 : erreur fréquente")
pareil(etapes(2, 2), [T(r"""Les vibrations parcourent $d = «e2_d»$ m de $\mathrm{G_1}$ à $\mathrm{G_2}$, et y mettent le retard $\tau = «e2_tau»$ s."""),
                      T(r"""$$
v_{\text{sol}} = \dfrac{d}{\tau} = \dfrac{«e2_d»}{«e2_tau»} = «e2_v»\ \text{m/s}
$$""")], "Ex2 Q2 : étapes")
pareil(resultat(2, 2), T(r"""Les vibrations se propagent dans le sol à la célérité $v_{\text{sol}} = «e2_v»$ m/s."""), "Ex2 Q2 : résultat")
pareil(erreur(2, 2), T(r"""Multiplier la distance par le retard : $«e2_d» \times «e2_tau» = «e2_err2»$, en mètres-secondes, qui ne sont pas une unité de vitesse. Une célérité est une distance divisée par une durée."""), "Ex2 Q2 : erreur fréquente")
pareil(etapes(2, 3), [T(r"""Dans le sol, $v_{\text{sol}} = «e2_v»$ m/s et la période vaut $T = «e2_t»$ s."""),
                      T(r"""$$
\lambda_{\text{sol}} = v_{\text{sol}} \times T = «e2_v» \times «e2_t» = «e2_fmin»\ \text{m}
$$
Deux points du sol distants de $«e2_fmin»$ m, dans l’axe du camion, vibrent en phase.""")], "Ex2 Q3 : étapes")
pareil(resultat(2, 3), T(r"""La longueur d’onde des vibrations dans le sol vaut $\lambda_{\text{sol}} = «e2_fmin»$ m."""), "Ex2 Q3 : résultat")
pareil(erreur(2, 3), T(r"""Diviser la célérité par la période : $\dfrac{«e2_v»}{«e2_t»} = «e2_err3»$, qui n’est pas une longueur. On multiplie par la période, ou on divise par la fréquence : $\dfrac{«e2_v»}{«e2_f»} = «e2_fmin»$ m."""), "Ex2 Q3 : erreur fréquente")
pareil(etapes(2, 4), [T(r"""La plaque impose sa période à l’air comme au sol : $T = «e2_t»$ s."""),
                      T(r"""La même relation s’applique dans l’air, avec la célérité du son : $\lambda_{\text{air}} = v_{\text{air}} \times T$.
$$
\lambda_{\text{air}} = «e2_vair» \times «e2_t» = «e2_la»\ \text{m}
$$""")], "Ex2 Q4 : étapes")
pareil(resultat(2, 4), T(r"""Dans l’air, la longueur d’onde vaut $\lambda_{\text{air}} = «e2_la»$ m. La fréquence est la même, imposée par la plaque, mais le son est plus lent dans l’air que les vibrations dans ce sol : pendant une période, il parcourt une distance plus courte."""), "Ex2 Q4 : résultat")
pareil(erreur(2, 4), T(r"""Garder la longueur d’onde du sol et changer la fréquence : $f = \dfrac{«e2_vair»}{«e2_fmin»} = «e2_err4»$ Hz. La fréquence ne dépend que de la source ; c’est la longueur d’onde qui change avec le milieu."""), "Ex2 Q4 : erreur fréquente")
pareil(contexte(3), T(r"""Dans une piscine à vagues, une machine placée à une extrémité du bassin produit des vagues régulières, qui avancent vers la plage. Jusqu’au début de la plage, à $«e3_plage»$ m de la machine, le fond est plat et la profondeur constante. Une vidéo du bassin permet de tracer deux graphiques : le premier donne l’altitude $y$ d’un ballon qui flotte, comptée à partir du niveau de l’eau calme, en fonction du temps $t$ ; le second donne le profil de la surface de l’eau à un instant donné, en fonction de la distance $x$ à la machine.

[IMAGE_11]"""), "Ex3 : énoncé")
pareil(posees(3), [T(r"""1. À l’aide du premier graphique, déterminer la période et l’amplitude des vagues."""),
                   T(r"""2. À l’aide du second graphique, déterminer la longueur d’onde des vagues."""),
                   T(r"""3. Calculer la célérité des vagues, puis la durée que met une crête pour aller de la machine au début de la plage."""),
                   T(r"""4. Deux nageurs flottent dans l’axe du bassin, à $«e3_p1»$ m l’un de l’autre ; deux autres, à $«e3_p2»$ m l’un de l’autre. Dans chaque cas, les deux nageurs montent-ils et descendent-ils en même temps ?""")], "Ex3 : questions")
pareil(etapes(3, 1), [T(r"""Entre les creux de $t = «e3_c1»$ s et $t = «e3_c2»$ s, il y a $2$ périodes : $T = \dfrac{11 - «e3_c1»}{2} = «e3_t»$ s."""),
                      T(r"""Le ballon monte jusqu’à $y = «e3_a»$ m et descend jusqu’à $y = -«e3_a»$ m : il s’écarte au plus de $«e3_a»$ m du niveau de l’eau calme.""")], "Ex3 Q1 : étapes")
pareil(resultat(3, 1), T(r"""Les vagues ont une période $T = «e3_t»$ s et une amplitude de $«e3_a»$ m."""), "Ex3 Q1 : résultat")
pareil(erreur(3, 1), T(r"""Prendre l’écart entre le creux et la crête pour l’amplitude : $«e3_a» - (-«e3_a») = «e3_err1»$ m, le double. L’amplitude se mesure depuis le niveau de l’eau calme."""), "Ex3 Q1 : erreur fréquente")
pareil(etapes(3, 2), [T(r"""Sur le second graphique, les crêtes sont en $x = «e3_c1»$ m, $«e3_x2»$ m et $«e3_x3»$ m."""),
                      T(r"""De la première à la troisième crête, il y a $2$ longueurs d’onde : $\lambda = \dfrac{27 - «e3_c1»}{2} = «e3_l»$ m.""")], "Ex3 Q2 : étapes")
pareil(resultat(3, 2), T(r"""La longueur d’onde des vagues vaut $\lambda = «e3_l»$ m."""), "Ex3 Q2 : résultat")
pareil(erreur(3, 2), T(r"""Mesurer la distance entre une crête et le creux suivant : $«e3_creux» - «e3_x2» = «e3_p1»$ m, une demi-longueur d’onde seulement. Deux crêtes voisines sont séparées d’une longueur d’onde."""), "Ex3 Q2 : erreur fréquente")
pareil(etapes(3, 3), [T(r"""$$
v = \dfrac{\lambda}{T} = \dfrac{«e3_l»}{«e3_t»} = «e3_c1»\ \text{m/s}
$$"""),
                      T(r"""Le fond est plat jusqu’à la plage : la célérité reste la même sur tout le trajet.
$$
\Delta t = \dfrac{d}{v} = \dfrac{«e3_plage»}{«e3_c1»} = «e3_x2»\ \text{s}
$$""")], "Ex3 Q3 : étapes")
pareil(resultat(3, 3), T(r"""Les vagues avancent à $v = «e3_c1»$ m/s : une crête met $«e3_x2»$ s pour aller de la machine au début de la plage."""), "Ex3 Q3 : résultat")
pareil(erreur(3, 3), T(r"""Diviser la période par la longueur d’onde : $\dfrac{«e3_t»}{«e3_l»} \approx «e3_err3»$, en secondes par mètre. La célérité est une distance divisée par une durée : $\dfrac{\lambda}{T}$."""), "Ex3 Q3 : erreur fréquente")
pareil(etapes(3, 4), [T(r"""$\dfrac{«e3_p1»}{«e3_l»} = «e3_r1»$ : ils sont séparés d’une demi-longueur d’onde. Quand l’un est sur une crête, l’autre est dans un creux."""),
                      T(r"""$\dfrac{«e3_p2»}{«e3_l»} = 2$ : ils sont séparés de deux longueurs d’onde. Ils sont toujours dans le même état, sur une crête ou dans un creux au même instant.""")], "Ex3 Q4 : étapes")
pareil(resultat(3, 4), T(r"""Les nageurs distants de $«e3_p1»$ m vibrent en opposition de phase : l’un monte quand l’autre descend. Ceux distants de $«e3_p2»$ m vibrent en phase : ils montent et descendent en même temps."""), "Ex3 Q4 : résultat")
pareil(erreur(3, 4), T(r"""Croire que deux nageurs proches bougent ensemble : à $«e3_p1»$ m l’un de l’autre, $\dfrac{«e3_p1»}{«e3_l»} = «e3_r1»$ longueur d’onde, ils sont en opposition de phase, alors que des nageurs bien plus éloignés, à $«e3_p2»$ m, vibrent en phase."""), "Ex3 Q4 : erreur fréquente")
pareil(contexte(4), T(r"""**Document 1 : le principe de l’appareil**

Les stations météorologiques et les éoliennes mesurent souvent le vent avec un anémomètre à ultrasons, qui n’a aucune pièce mobile. Deux émetteurs-récepteurs A et B se font face, à une distance $d = «e4_d»$ cm l’un de l’autre, dans l’axe du vent. Chacun émet à son tour une brève salve d’ultrasons, que l’autre reçoit, et l’appareil mesure la durée de chaque trajet. L’air en mouvement entraîne l’onde : par rapport à l’appareil, elle avance à la célérité $c + u$ dans le sens du vent et $c - u$ contre le vent, où $c$ est la célérité du son dans l’air immobile et $u$ la vitesse du vent.

[IMAGE_16]

**Document 2 : le début de la salve reçue par B**

Tension $u_B$ délivrée par le récepteur B en fonction du temps, l’origine des temps étant prise au début de la réception.

[IMAGE_17]

**Document 3 : les durées mesurées**

| Trajet | Durée mesurée |
|---|---|
| de A vers B | $t_{AB} = «e4_tab»$ µs |
| de B vers A | $t_{BA} = «e4_tba»$ µs |

Données : l’oreille humaine perçoit les sons de $«e4_fmin»$ Hz à $«e4_fmin»$ kHz ; la célérité $c$ du son dans l’air immobile dépend de la température : $c = «e4_c15»$ m/s à $15$ °C et $c = «e4_c25»$ m/s à $«e4_t»$ °C."""), "Ex4 : énoncé")
pareil(posees(4), [T(r"""1. À l’aide du document 2, déterminer la période des ultrasons, puis leur fréquence. Justifier le mot ultrasons, puis calculer leur longueur d’onde dans l’air immobile à $15$ °C."""),
                   T(r"""2. Calculer les célérités $v_{AB}$ et $v_{BA}$ de l’onde sur les trajets de A vers B et de B vers A. Dans quel sens souffle le vent ? Justifier."""),
                   T(r"""3. Montrer que $u = \dfrac{v_{AB} - v_{BA}}{2}$, puis calculer la vitesse du vent, en m/s et en km/h. Calculer aussi $c$ et en déduire la température de l’air."""),
                   T(r"""4. Un appareil plus simple ne mesurerait que $t_{AB}$ et prendrait $c = «e4_c25»$ m/s, la valeur à $«e4_t»$ °C. Quelle vitesse du vent indiquerait-il ? Pourquoi l’anémomètre mesure-t-il deux durées ?""")], "Ex4 : questions")
pareil(etapes(4, 1), [T(r"""Sur le document 2, $«e4_n»$ périodes durent $«e4_duree»$ µs : $T = \dfrac{«e4_duree»}{«e4_n»} = «e4_t»$ µs."""),
                      T(r"""$$
\begin{aligned}
f &= \dfrac{1}{T} = \dfrac{1}{«e4_t6»} \\
&= «e4_f»\ \text{Hz} \\
\lambda &= c\,T = «e4_c15» \times «e4_t6» \\
&= «e4_lam»\ \text{m}
\end{aligned}
$$
La fréquence vaut $«e4_fk»$ kHz, bien au-dessus de $«e4_fmin»$ kHz.""")], "Ex4 Q1 : étapes")
pareil(resultat(4, 1), T(r"""Les ultrasons ont une période $T = «e4_t»$ µs et une fréquence $f = «e4_fk»$ kHz, supérieure à $«e4_fmin»$ kHz : l’oreille humaine ne les perçoit pas, d’où leur nom. Dans l’air immobile à $15$ °C, leur longueur d’onde vaut $\lambda = «e4_lammm»$ mm."""), "Ex4 Q1 : résultat")
pareil(erreur(4, 1), T(r"""Garder la période en microsecondes : $\dfrac{1}{«e4_t»} = «e4_err1»$ Hz, une vibration bien trop lente. La période doit être en secondes : $«e4_t»$ µs $= «e4_t6»$ s."""), "Ex4 Q1 : erreur fréquente")
pareil(etapes(4, 2), [T(r"""$$
\begin{aligned}
v_{AB} &= \dfrac{d}{t_{AB}} = \dfrac{«e4_dm»}{«e4_tab6»} \\
&\approx «e4_vab»\ \text{m/s} \\
v_{BA} &= \dfrac{d}{t_{BA}} = \dfrac{«e4_dm»}{«e4_tba6»} \\
&\approx «e4_vba»\ \text{m/s}
\end{aligned}
$$"""),
                      T(r"""L’onde va plus vite de A vers B : $v_{AB} > v_{BA}$. Sur ce trajet, elle avance à $c + u$ : elle va dans le sens du vent.""")], "Ex4 Q2 : étapes")
pareil(resultat(4, 2), T(r"""$v_{AB} \approx «e4_vab»$ m/s et $v_{BA} \approx «e4_vba»$ m/s : l’onde est plus rapide de A vers B, le vent souffle donc de A vers B."""), "Ex4 Q2 : résultat")
pareil(erreur(4, 2), T(r"""Garder $d$ en centimètres : $\dfrac{«e4_d»}{«e4_tab6»} \approx «e4_err2»$ m/s, cent fois trop. La distance doit être en mètres : $d = «e4_dm»$ m."""), "Ex4 Q2 : erreur fréquente")
pareil(etapes(4, 3), [T(r"""D’après le document 1, $v_{AB} = c + u$ et $v_{BA} = c - u$. En retranchant la seconde égalité de la première, $v_{AB} - v_{BA} = 2\,u$, d’où $u = \dfrac{v_{AB} - v_{BA}}{2}$. En les additionnant, $c = \dfrac{v_{AB} + v_{BA}}{2}$."""),
                      T(r"""$$
\begin{aligned}
u &= \dfrac{350 - «e4_vba»}{2} = «e4_u»\ \text{m/s} \\
c &= \dfrac{350 + «e4_vba»}{2} = «e4_c15»\ \text{m/s}
\end{aligned}
$$
En kilomètres par heure : $«e4_u» \times 3{,}6 = «e4_kmh»$ km/h.""")], "Ex4 Q3 : étapes")
pareil(resultat(4, 3), T(r"""Le vent souffle de A vers B à $u = «e4_u»$ m/s, soit $«e4_kmh»$ km/h. La célérité du son dans l’air immobile vaut $c = «e4_c15»$ m/s : l’air est à $15$ °C."""), "Ex4 Q3 : résultat")
pareil(erreur(4, 3), T(r"""Oublier de diviser par $2$ : $«e4_vab» - «e4_vba» = «e4_fmin»$ m/s, le double de la vitesse du vent. La différence des deux célérités contient deux fois $u$ : $(c + u) - (c - u) = 2\,u$."""), "Ex4 Q3 : erreur fréquente")
pareil(etapes(4, 4), [T(r"""L’appareil simple calculerait $«e4_vab» - «e4_c25» = «e4_us»$ m/s, soit $«e4_kmh2»$ km/h, au lieu de $«e4_u»$ m/s."""),
                      T(r"""Dans $u = \dfrac{v_{AB} - v_{BA}}{2}$, la célérité $c$ a disparu : la vitesse du vent ne dépend que de $d$ et des deux durées mesurées, quelle que soit la température de l’air.""")], "Ex4 Q4 : étapes")
pareil(resultat(4, 4), T(r"""L’appareil simple indiquerait $«e4_us»$ m/s au lieu de $«e4_u»$ m/s : l’erreur de $«e4_ecart»$ m/s sur $c$ passe tout entière dans $u$. En mesurant les deux durées, l’anémomètre élimine $c$, qui dépend de la température."""), "Ex4 Q4 : résultat")
pareil(erreur(4, 4), T(r"""Croire qu’une petite erreur sur $c$ est sans conséquence : $\dfrac{346 - «e4_c15»}{«e4_c15»} \approx «e4_errc»$ % d’erreur sur $c$, mais $\dfrac{10 - «e4_us»}{«e4_u»} = «e4_erru»$ % sur la vitesse du vent."""), "Ex4 Q4 : erreur fréquente")
# ---------------------------------------------------------------- Méthodes, titres et questions : figés
METHODES = [
    'On compare la direction dans laquelle se déplacent les spires à la direction de propagation de l’onde, le long du ressort : parallèles, l’onde est longitudinale ; perpendiculaires, elle est transversale.',
    'Une onde mécanique est la propagation d’une perturbation, de proche en proche, dans un milieu matériel. On regarde si la matière avance avec l’onde, puis ce que l’onde apporte au bout du ressort.',
    'La célérité est la distance parcourue par la perturbation divisée par la durée du parcours : $v = \\dfrac{d}{\\Delta t}$. On suit le même repère sur les deux images, le centre de la zone serrée.',
    'Un point situé à la distance $d$ de la source reproduit le mouvement de la source avec le retard $\\tau = \\dfrac{d}{v}$ : c’est la durée que met l’onde pour aller de la source à ce point.',
    'La période $T$ est la plus petite durée au bout de laquelle le signal se répète. On la mesure sur plusieurs périodes, pour être plus précis, puis on calcule la fréquence $f = \\dfrac{1}{T}$.',
    'Entre les deux géophones, les vibrations parcourent la distance $d$ qui les sépare pendant la durée du retard $\\tau$ : $v = \\dfrac{d}{\\tau}$.',
    'La longueur d’onde est la distance parcourue par l’onde pendant une période : $\\lambda = v\\,T$.',
    'La fréquence d’une onde est imposée par sa source : elle reste la même dans l’air. La célérité, elle, dépend du milieu : la longueur d’onde $\\lambda = v\\,T$ change donc avec le milieu.',
    'Sur le graphique de $y$ en fonction de $t$, la période est la durée d’un motif complet ; on la mesure sur plusieurs motifs. L’amplitude est l’écart maximal entre la surface et le niveau de l’eau calme, $y = 0$.',
    'Sur le profil, à un instant donné, la longueur d’onde est la distance entre deux crêtes voisines ; on la mesure sur plusieurs longueurs d’onde, pour être plus précis.',
    'Pendant une période, l’onde parcourt une longueur d’onde : $v = \\dfrac{\\lambda}{T}$. Une crête avance à cette célérité : elle parcourt la distance $d$ en $\\Delta t = \\dfrac{d}{v}$.',
    'Deux points séparés d’un nombre entier de longueurs d’onde vibrent en phase ; séparés d’un nombre impair de demi-longueurs d’onde, ils vibrent en opposition de phase. On divise donc chaque distance par $\\lambda$.',
    'On mesure plusieurs périodes sur l’oscillogramme, puis on calcule la fréquence $f = \\dfrac{1}{T}$ et la longueur d’onde $\\lambda = c\\,T$, avec la période en secondes.',
    'Sur chaque trajet, l’onde parcourt la distance $d$ pendant la durée mesurée : $v = \\dfrac{d}{t}$, avec $d$ en mètres et $t$ en secondes. Le trajet le plus rapide est celui qui va dans le sens du vent.',
    'On écrit les deux célérités données par le document 1, puis on les combine : leur différence ne contient plus que $u$, leur somme plus que $c$.',
    'Avec une seule durée, l’appareil doit supposer la valeur de $c$ et calculer $u = v_{AB} - c$. On compare ce résultat à la vitesse du vent trouvée avec les deux durées, puis on regarde ce que devient $c$ dans le calcul à deux durées.',
]
TITRES_ETAPES = [
    'Le geste A',
    'Le geste B',
    'La matière ne voyage pas',
    'L’énergie voyage',
    'La distance et la durée',
    'Le quotient',
    'La distance du ruban à la source',
    'Le calcul du retard',
    'Mesurer plusieurs périodes',
    'Calculer la fréquence',
    'Les données utiles',
    'Le quotient',
    'Les deux grandeurs',
    'Le produit',
    'La même période',
    'La longueur d’onde dans l’air',
    'La période',
    'L’amplitude',
    'Repérer les crêtes',
    'Mesurer deux longueurs d’onde',
    'La célérité',
    'La durée du trajet',
    'Les nageurs distants de 6,0 m',
    'Les nageurs distants de 24 m',
    'La période',
    'Fréquence et longueur d’onde',
    'Les deux célérités',
    'Le sens du vent',
    'Combiner les deux célérités',
    'Les valeurs',
    'Avec une seule durée',
    'Avec deux durées',
]
QUESTIONS_POSEES = [
    '1. Pour chacun des deux gestes, l’onde qui parcourt le ressort est-elle transversale ou longitudinale ?',
    '2. Au passage de la perturbation du geste A, le ruban avance d’une dizaine de centimètres vers la table, puis revient à sa place. Qu’est-ce qui se propage le long du ressort ?',
    '3. Calculer la célérité de la perturbation du geste A.',
    '4. Le ruban reproduit le mouvement de la main avec un retard $\\tau$. Calculer ce retard. À quel instant le ruban commence-t-il à bouger ?',
    '1. Mesurer la période des vibrations sur l’enregistrement du géophone $\\mathrm{G_1}$, puis calculer leur fréquence. Les riverains peuvent-ils entendre le camion vibrer ?',
    '2. Calculer la célérité des vibrations dans le sol.',
    '3. Calculer la longueur d’onde des vibrations dans le sol.',
    '4. La plaque fait aussi vibrer l’air, à la même fréquence : le camion produit un son. Calculer la longueur d’onde de ce son dans l’air. Pourquoi diffère-t-elle de celle des vibrations du sol ?',
    '1. À l’aide du premier graphique, déterminer la période et l’amplitude des vagues.',
    '2. À l’aide du second graphique, déterminer la longueur d’onde des vagues.',
    '3. Calculer la célérité des vagues, puis la durée que met une crête pour aller de la machine au début de la plage.',
    '4. Deux nageurs flottent dans l’axe du bassin, à $6{,}0$ m l’un de l’autre ; deux autres, à $24$ m l’un de l’autre. Dans chaque cas, les deux nageurs montent-ils et descendent-ils en même temps ?',
    '1. À l’aide du document 2, déterminer la période des ultrasons, puis leur fréquence. Justifier le mot ultrasons, puis calculer leur longueur d’onde dans l’air immobile à $15$ °C.',
    '2. Calculer les célérités $v_{AB}$ et $v_{BA}$ de l’onde sur les trajets de A vers B et de B vers A. Dans quel sens souffle le vent ? Justifier.',
    '3. Montrer que $u = \\dfrac{v_{AB} - v_{BA}}{2}$, puis calculer la vitesse du vent, en m/s et en km/h. Calculer aussi $c$ et en déduire la température de l’air.',
    '4. Un appareil plus simple ne mesurerait que $t_{AB}$ et prendrait $c = 346$ m/s, la valeur à $25$ °C. Quelle vitesse du vent indiquerait-il ? Pourquoi l’anémomètre mesure-t-il deux durées ?',
]
TITRES_QUESTIONS = [
    'Transversale ou longitudinale',
    'Ce qui se propage',
    'La célérité',
    'Le retard du ruban',
    'Période et fréquence',
    'La célérité dans le sol',
    'La longueur d’onde dans le sol',
    'La longueur d’onde dans l’air',
    'Période et amplitude',
    'La longueur d’onde',
    'Célérité et durée du trajet',
    'En phase ou en opposition',
    'Les ultrasons',
    'Le sens du vent',
    'La vitesse du vent',
    'Pourquoi deux durées',
]
ok(re.findall(r"^::: methode\n(.*?)\n:::", CORPS, re.S | re.M) == METHODES, "méthodes ≠ attendues")
ok(re.findall(r"^::: etape (.*)$", CORPS, re.M) == TITRES_ETAPES, "titres des étapes ≠ attendus")
ok(re.findall(r"^(\d+\. .*)$", CORPS, re.M) == QUESTIONS_POSEES, "questions posées ≠ attendues")
ok(re.findall(r"^#### Question \d+ : (.*)$", CORPS, re.M) == TITRES_QUESTIONS, "titres des questions corrigées ≠ attendus")
ok(len(METHODES) == len(QUESTIONS_POSEES) == 16 and len(TITRES_ETAPES) >= 32, "16 méthodes, au moins 32 étapes, 16 questions")
# les méthodes citent les bonnes lois
for i_, morceau in ((0, "parallèles, l’onde est longitudinale ; perpendiculaires, elle est transversale"), (1, "de proche en proche, dans un milieu matériel"),
                    (2, "$v = \\dfrac{d}{\\Delta t}$"), (3, "$\\tau = \\dfrac{d}{v}$"), (4, "$f = \\dfrac{1}{T}$"), (5, "$v = \\dfrac{d}{\\tau}$"),
                    (6, "$\\lambda = v\\,T$"), (7, "La fréquence d’une onde est imposée par sa source"), (9, "la distance entre deux crêtes voisines"),
                    (10, "$v = \\dfrac{\\lambda}{T}$"), (11, "nombre impair de demi-longueurs d’onde"), (12, "$\\lambda = c\\,T$"),
                    (13, "$v = \\dfrac{d}{t}$"), (14, "leur différence ne contient plus que $u$, leur somme plus que $c$"), (15, "$u = v_{AB} - c$")):
    ok(morceau in (METHODES[i_] if len(METHODES) > i_ else ""), f"méthode {i_ + 1} : « {morceau[:40]} »")
ok(TITRES_ETAPES.count("La période") == 2 and "Les nageurs distants de 6,0 m" in TITRES_ETAPES and "Les nageurs distants de 24 m" in TITRES_ETAPES
   and fr(P31, 1).replace("{,}", ",") == "6,0" and fr(P32) == "24", "titres des étapes : distances des nageurs")


# chaque nombre écrit dans un exercice : une donnée, un résultat ou une conversion de l'exercice (avec son unité)
def permis(liste):
    si_, nus_ = set(), set()
    for v_, u_ in liste:
        nus_.add(F(v_))
        if u_:
            fac, d = UNITES[u_]
            si_.add((F(v_) * fac, d))
    return si_, nus_


def deux(*vals):
    """Chaque valeur, avec son unité et sans unité."""
    res = []
    for v_, u_ in vals:
        res += [(v_, u_), (v_, None)]
    return res


def nus(*vals):
    return [(v_, None) for v_ in vals]


CONVERSIONS = [(0, None), (1, None), (2, None), (F(36, 10), None), (100, None)]
NOMBRES = {
    1: deux((L1, "m"), (R1, "m"), (X11, "m"), (T11, "s"), (X12, "m"), (T12, "s"), (D1, "m"), (DT1, "s"), (V1, "mpars"), (TAU1, "s"), (L1 - R1, "m"),
            (arr(ERR13, 1), "mpars"), (ERR14, "s"))
       + nus(90),
    2: deux((D2, "m"), (TAU2, "s"), (FMIN2, "Hz"), (FMAX2, "Hz"), (VAIR, "mpars"), (DUREE2, "s"), (T2, "s"), (F2, "Hz"), (V2, "mpars"), (LS2, "m"),
            (LA2, "m"), (1 / DUREE2, "Hz"), (VAIR / LS2, "Hz"))
       + nus(N2, D2 * TAU2, V2 / T2),
    3: deux((PLAGE, "m"), (P31, "m"), (P32, "m"), (A3, "m"), (2 * A3, "m"), (T3, "s"), (CREUX3[0], "s"), (CREUX3[1], "s"), (CRETES3[0], "m"),
            (CRETES3[1], "m"), (CRETES3[2], "m"), (CREUX_SUIV, "m"), (L3, "m"), (V3, "mpars"), (DT3, "s"))
       + nus(arr(T3 / L3, 2), P31 / L3, P32 / L3),
    4: deux((D4, "m"), (D4 * 100, "cm"), (TAB, "s"), (TBA, "s"), (C15, "mpars"), (C25, "mpars"), (15, "degC"), (25, "degC"), (FMIN4, "Hz"), (FMAX4, "Hz"),
            (DUREE4 / 10 ** 6, "s"), (T4, "s"), (F4, "Hz"), (LAM4, "m"), (VABR, "mpars"), (VBAR, "mpars"), (U4, "mpars"), (US4, "mpars"),
            (C25 - C4, "mpars"), (VABR - VBAR, "mpars"), (1 / T4US, "Hz"), (arr_sci(D4 * 100 / TAB, 2), "mpars"))
       + nus(DUREE4, N4, T4US, TAB * 10 ** 6, TBA * 10 ** 6, arr((C25 - C15) / C15 * 100, 1), (U4 - US4) / U4 * 100),
}


def inventaire(zone, liste, ou):
    si_ok, nus_ok = permis(liste + CONVERSIONS)
    zone = re.sub(r"^\*[^*\n]+\*$", " ", zone, flags=re.M)                        # ligne de thème (relue plus loin)
    zone = re.sub(r"^(?:\d+\. |#### Question \d+ :)", " ", zone, flags=re.M)     # numéros des questions (relus plus loin)
    zone = re.sub(r"\[IMAGE_\d+\]|\{Lycée\}|\*\*Document \d|document \d|Document \d", " ", zone)
    zone = re.sub(r"\\mathrm\{G_[12]\}|[xt]_[12]|^::: etape .*$", " ", zone, flags=re.M)
    lus = 0
    for ligne in une_ligne(zone).splitlines():
        toks = jetons(ligne)
        for i_, t_ in enumerate(toks):
            if t_[0] != "num" or (i_ and toks[i_ - 1] == ("op", "^")):
                continue
            v_, j_, d_, si = t_[1][0], i_ + 1, None, t_[1][0]
            while j_ < len(toks) and toks[j_][0] == "unit":
                fac, dd = UNITES[toks[j_][1]]
                si, d_ = si * fac, dd
                j_ += 1
            lus += 1
            ok(((si, d_) in si_ok) if d_ is not None else (v_ in nus_ok),
               f"{ou} : nombre inattendu « {lisible(toks[max(0, i_ - 3):j_ + 2])} » ({ligne.strip()[:70]}…)")
    return lus


LUS_MIN = {1: 41, 2: 53, 3: 55, 4: 92}
for k in sorted(EN):
    lus_ = inventaire(EN[k] + CO[k], NOMBRES[k], f"Ex{k}")
    ok(lus_ >= LUS_MIN[k], f"Ex{k} : {lus_} nombres relus")
# grandeurs écrites dans les corrigés : seulement celles dont la dimension est connue
for k in sorted(CO):
    for g_ in re.findall(r"(?<![\\\w{])([A-Za-z](?:_\{?\\?\w+(?:\{\w+\})?\}?)?'?)(?:\^2)?\s*&?=", CO[k]):
        ok(norm(g_).strip() in SYMB_DIM, f"Ex{k} : grandeur inconnue {g_}")
# classes citées : la Première seulement
for champ in ("titre", "titreSeo", "titreCourt", "description", "chapo", "resume", "theme"):
    classes = re.findall(r"\b(Seconde|2de|Première|1re|Terminale|Tle|\de)\b", INFO[champ])
    ok(set(classes) <= {"Première", "1re"}, f"{champ} : classes citées {classes}")
LIENS = ("Les [exercices corrigés sur la vitesse](/ressources-gratuites/exercices-corriges-physique-chimie/vitesse-4e/) reprennent le calcul d’une vitesse "
         "moyenne, la page des [unités du Système international](/ressources-gratuites/physique-chimie/unites-si-constantes-physiques/) définit le hertz, "
         "l’unité de fréquence, et le [convertisseur d’unités](/ressources-gratuites/methodes/convertisseur-d-unites/) passe des mètres par seconde aux "
         "kilomètres par heure.")
ok(LIENS in CORPS, "paragraphe des liens : texte des liens")
ok(not re.findall(r"\b(Seconde|2de|Première|1re|Terminale|\de)\b", CORPS.replace(LIENS, "")), "classes citées dans la page")
# ce que les liens annoncent : la vitesse moyenne, le hertz, les m/s et les km/h
PAGE_ = lambda s_: (FRONT / "contenu" / s_ / "formulaire.md").read_text(encoding="utf-8")     # noqa: E731
VT_, SI_, CV_ = (PAGE_("exercices-corriges-physique-chimie/vitesse-4e"), PAGE_("physique-chimie/unites-si-constantes-physiques"),
                 PAGE_("methodes/convertisseur-d-unites"))
ok("vitesse moyenne" in VT_ and "| hertz (Hz) | fréquence : 1\u00a0Hz = 1\u00a0s⁻¹ |" in SI_ and "km/h" in CV_ and "m/s" in CV_, "liens : contenu des pages liées")
# physique : ce que disent les corrigés
for morceau, ou_ in (("elle ne part pas vers la table", CO[1]), ("l’onde transporte de l’énergie, de la main jusqu’à la table, mais pas de matière", CO[1]),
                     ("c’est un son audible, très grave", CO[2]), ("le son est plus lent dans l’air que les vibrations dans ce sol", CO[2]),
                     ("Le fond est plat jusqu’à la plage : la célérité reste la même sur tout le trajet", CO[3]),
                     ("l’un monte quand l’autre descend", CO[3]), ("l’oreille humaine ne les perçoit pas, d’où leur nom", CO[4]),
                     ("le vent souffle donc de A vers B", CO[4]), ("quelle que soit la température de l’air", CO[4])):
    ok(morceau in ou_, f"physique des corrigés : « {morceau} »")
# ---------------------------------------------------------------- 3. Schémas
NBX = r"(-?\d+(?:\.\d+)?)"
OPT = r"(?:[^\[\]]|\[[^\]]*\])*"       # options, avec les crochets des flèches (Stealth[...])
PT = rf"\({NBX},{NBX}\)"


def cercles(c_):
    return [(o, float(x), float(y), float(r)) for o, x, y, r in re.findall(rf"\\(?:draw|fill)\[({OPT})\] {PT} circle \({NBX}\);", c_)]


def rectangles(c_):
    return [(o, float(a), float(b), float(c), float(d)) for o, a, b, c, d in re.findall(rf"\\(?:draw|fill)\[({OPT})\] {PT} rectangle {PT};", c_)]


def segments(c_):
    return [(o, float(a), float(b), float(c), float(d)) for o, a, b, c, d in re.findall(rf"\\draw\[({OPT})\] {PT} -- {PT};", c_)]


def noeuds(c_):
    return [(o, float(x), float(y), t) for o, x, y, t in re.findall(rf"\\node\[([^\]]*)\] at {PT} \{{(.*)\}};$", c_, re.M)]


def noeud(c_, texte, rang=0):
    res = [n_ for n_ in noeuds(c_) if n_[3] == texte]
    ok(len(res) > rang, f"texte « {texte} » : {len(res)} fois")
    return res[rang] if len(res) > rang else ("", 0.0, 0.0, "")


def proche(a, b, tol=0.003):
    return abs(float(a) - float(b)) <= tol


def courbes(c_, coul):
    """Courbes « plot coordinates » d'une couleur : listes de points."""
    return [[(float(x), float(y)) for x, y in re.findall(PT, m.group(1))]
            for m in re.finditer(rf"\\draw\[{re.escape(coul)}, line width=[\d.]+pt, line join=round\] plot coordinates \{{([^{{}}]*)\}};", c_)]


def fleches(c_, coul):
    """Flèches droites d'une couleur (pointe Stealth à l'arrivée)."""
    return [s_ for s_ in segments(c_) if s_[0].startswith(coul + ",") and "-{Stealth" in s_[0] and "}-{" not in s_[0]]


def cotes(c_):
    return [s_ for s_ in segments(c_) if "}-{Stealth" in s_[0]]


def pleins(c_, coul):
    """Rectangles d'une couleur de remplissage (\\fill[coul] ou fill=coul)."""
    return [r_ for r_ in rectangles(c_) if r_[0] == coul or re.search(rf"fill={re.escape(coul)}(?:,|$)", r_[0])]


def graduations(c_, quoi, valeurs, x_de, y=-0.14, ancre="north"):
    """Étiquette de chaque valeur de l'axe, à sa place."""
    for v, texte in valeurs:
        ok(any(n_[3] == texte and f"anchor={ancre}" in n_[0] and proche(n_[1], x_de(v)) and proche(n_[2], y) for n_ in noeuds(c_)),
           f"{quoi} : graduation {texte} de l’axe")


TEXTES = {
    'ressort-jouet-filme-d-au-dessus': ['$t_1 = 0{,}45$ s', '$t_2 = 1{,}05$ s', '$x_1$', '$x_2$', 'zone serrée', 'zone étirée', 'ruban', 'main',
                                        'pied de la table', '$0$', '$1$', '$2$', '$3$', '$4$', '$5$', '$6$', '$x$ (m)'],
    'deplacement-des-spires-et-propagation': ['Geste A : onde longitudinale', 'propagation', 'déplacement des spires', 'Geste B : onde transversale',
                                              'propagation', 'déplacement des spires'],
    'le-ruban-revient-a-sa-place': ['avant le passage', 'pendant le passage', 'après le passage', '$3{,}90$ m', 'énergie : vers la table'],
    'celerite-de-la-zone-serree': ['$t_1 = 0{,}45$ s', '$t_2 = 1{,}05$ s', '$d = 1{,}80$ m', '$\\Delta t = 1{,}05 - 0{,}45 = 0{,}60$ s',
                                   '$v = \\dfrac{1{,}80}{0{,}60} = 3{,}0$ m/s', '$0$', '$1$', '$2$', '$3$', '$4$', '$5$', '$6$', '$x$ (m)'],
    'retard-du-ruban': ['main (source)', '$d = 3{,}90$ m', '$v = 3{,}0$ m/s', '$\\tau = \\dfrac{3{,}90}{3{,}0} = 1{,}30$ s', '$0$', '$1$', '$2$',
                        '$3$', '$4$', '$5$', '$6$', '$x$ (m)'],
    'camion-vibreur-et-geophones': ['$\\mathrm{G_1}$', '$\\mathrm{G_2}$', 'camion vibreur', 'plaque d’acier', 'sol', 'dessin sans échelle',
                                    '$300$ m', '$0$', '$0{,}050$', '$0{,}100$', '$0{,}150$', '$0{,}200$', '$t$ (s)',
                                    'vibration du sol en $\\mathrm{G_1}$'],
    'periode-des-vibrations-du-sol': ['$0$', '$0{,}050$', '$0{,}100$', '$0{,}150$', '$0{,}200$', '$t$ (s)', 'vibration du sol en $\\mathrm{G_1}$',
                                      '$5\\,T = 0{,}200$ s', '$T = 0{,}040$ s ; $f = 25$ Hz', 'infrasons', 'sons audibles', 'ultrasons', '1 Hz',
                                      '10 Hz', '100 Hz', '1 kHz', '10 kHz', '100 kHz', '1 MHz', '$25$ Hz'],
    'retard-entre-les-deux-geophones': ['$\\mathrm{G_1}$', '$\\mathrm{G_2}$', 'dessin sans échelle', '$d = 300$ m', 'retard $\\tau = 0{,}600$ s',
                                        '$v_{\\text{sol}} = \\dfrac{300}{0{,}600} = 500$ m/s'],
    'longueur-d-onde-dans-le-sol': ['$0$', '$10$', '$20$', '$30$', '$40$', '$50$', '$60$', '$x$ (m)', 'vibration du sol', '$\\lambda = 20$ m',
                                    '$\\lambda_{\\text{sol}} = 500 \\times 0{,}040 = 20$ m'],
    'longueur-d-onde-dans-l-air': ['$0$', '$10$', '$20$', '$30$', '$40$', '$50$', '$60$', '$x$ (m)', 'dans le sol',
                                   '$\\lambda_{\\text{sol}} = 20$ m', '$0$', '$10$', '$20$', '$30$', '$40$', '$50$', '$60$', '$x$ (m)', 'dans l’air',
                                   '$\\lambda_{\\text{air}} = 13{,}6$ m', 'même fréquence, $f = 25$ Hz :',
                                   '$\\lambda_{\\text{air}} = 340 \\times 0{,}040 = 13{,}6$ m'],
    'graphiques-de-la-piscine-a-vagues': ['$0$', '$2$', '$4$', '$6$', '$8$', '$10$', '$12$', '$-0{,}50$', '$-0{,}40$', '$-0{,}30$', '$-0{,}20$',
                                          '$-0{,}10$', '$0$', '$0{,}10$', '$0{,}20$', '$0{,}30$', '$0{,}40$', '$0{,}50$', '$t$ (s)', '$y$ (m)',
                                          'altitude du ballon', '$0$', '$6$', '$12$', '$18$', '$24$', '$30$', '$36$', '$-0{,}50$', '$-0{,}40$',
                                          '$-0{,}30$', '$-0{,}20$', '$-0{,}10$', '$0$', '$0{,}10$', '$0{,}20$', '$0{,}30$', '$0{,}40$', '$0{,}50$',
                                          '$x$ (m)', '$y$ (m)', 'profil de la surface à un instant'],
    'periode-et-amplitude-des-vagues': ['$0$', '$2$', '$4$', '$6$', '$8$', '$10$', '$12$', '$-0{,}50$', '$-0{,}40$', '$-0{,}30$', '$-0{,}20$',
                                        '$-0{,}10$', '$0$', '$0{,}10$', '$0{,}20$', '$0{,}30$', '$0{,}40$', '$0{,}50$', '$t$ (s)', '$y$ (m)',
                                        '$2\\,T = 8{,}0$ s, donc $T = 4{,}0$ s', '$0{,}30$ m'],
    'longueur-d-onde-des-vagues': ['$0$', '$6$', '$12$', '$18$', '$24$', '$30$', '$36$', '$-0{,}50$', '$-0{,}40$', '$-0{,}30$', '$-0{,}20$',
                                   '$-0{,}10$', '$0$', '$0{,}10$', '$0{,}20$', '$0{,}30$', '$0{,}40$', '$0{,}50$', '$x$ (m)', '$y$ (m)',
                                   '$2\\,\\lambda = 24$ m, donc $\\lambda = 12$ m'],
    'trajet-d-une-crete-jusqu-a-la-plage': ['machine', 'plage', 'une crête avance à $v = \\dfrac{12}{4{,}0} = 3{,}0$ m/s', '$45$ m',
                                            '$\\Delta t = \\dfrac{45}{3{,}0} = 15$ s', 'fond plat', 'hauteurs agrandies'],
    'nageurs-en-phase-et-en-opposition': ['$0$', '$6$', '$12$', '$18$', '$24$', '$30$', '$36$', '$-0{,}50$', '$-0{,}40$', '$-0{,}30$', '$-0{,}20$',
                                          '$-0{,}10$', '$0$', '$0{,}10$', '$0{,}20$', '$0{,}30$', '$0{,}40$', '$0{,}50$', '$x$ (m)', '$y$ (m)',
                                          '$6{,}0$ m $= \\dfrac{\\lambda}{2}$ : opposition', '$24$ m $= 2\\,\\lambda$ : en phase'],
    'anemometre-a-ultrasons': ['A', 'B', '$d = 20{,}0$ cm', 'salves d’ultrasons'],
    'salve-recue-par-b': ['$0$', '$25$', '$50$', '$75$', '$100$', '$125$', '$150$', '$t$ ($\\mu$s)', '$u_B$'],
    'periode-des-ultrasons': ['$0$', '$25$', '$50$', '$75$', '$100$', '$125$', '$150$', '$t$ ($\\mu$s)', '$u_B$', '$5\\,T = 125$ $\\mu$s',
                              '$T = 25$ $\\mu$s ; $f = 40$ kHz', 'infrasons', 'sons audibles', 'ultrasons', '1 Hz', '10 Hz', '100 Hz', '1 kHz',
                              '10 kHz', '100 kHz', '1 MHz', '$40$ kHz'],
    'le-vent-souffle-de-a-vers-b': ['A', 'B', 'de A vers B : $v_{AB} = c + u \\approx 350$ m/s', 'de B vers A : $v_{BA} = c - u \\approx 330$ m/s',
                                    'vent'],
    'vitesse-du-vent-et-celerite-du-son': ['$320$', '$330$', '$340$', '$350$', '$360$', 'm/s', '$v_{BA}$', '$c$', '$v_{AB}$', '$u = 10$ m/s',
                                           '$u = 10$ m/s', '$c = \\dfrac{350 + 330}{2} = 340$ m/s'],
    'une-seule-duree-trompe-l-appareil': ['$320$', '$330$', '$340$', '$350$', '$360$', 'm/s', '$320$', '$330$', '$340$', '$350$', '$360$', 'm/s',
                                          'avec les deux durées', 'avec la seule durée de A vers B', '$c = 340$', '$v_{AB}$', '$c = 346$',
                                          '$v_{AB}$', '$10$ m/s', '$4$ m/s'],
    'carte-exercices-ondes-mecaniques': ['Ondes mécaniques', 'Exercices corrigés · Première', 'Le ressort-jouet', 'Les camions vibreurs',
                                         'La piscine à vagues', 'Type bac : l’anémomètre à ultrasons', '$\\lambda$'],
}
ok(list(TEXTES) == noms_fig, "figures : liste ou ordre ≠ TEXTES")
for nom, attendus in TEXTES.items():
    ok(textes(code.get(nom, "")) == attendus, f"{nom} : textes du schéma ≠ attendus ({textes(code.get(nom, ''))[:4]}…)")
CODE = [code.get(n_, "") for n_ in noms_fig] + [""] * (22 - len(noms_fig))
NOM = noms_fig + [""] * (22 - len(noms_fig))
ok(len(noms_fig) == 22, "22 figures")
VERT, GRIS = "otGreenDark", "otMuted"


def portees(c_):
    """Parties d'un dessin : [(décalage, code)] ; d'abord le code hors des « scope » décalés, puis chaque « scope »."""
    res, hors = [], c_
    for m in re.finditer(r"\\begin\{scope\}\[shift=\{\((-?[\d.]+),(-?[\d.]+)\)\}\]\n(.*?)\n\\end\{scope\}", c_, re.S):
        res.append(((float(m.group(1)), float(m.group(2))), m.group(3)))
        hors = hors.replace(m.group(0), "")
    return [((0.0, 0.0), hors)] + res


def partie(c_, rang):
    p_ = portees(c_)
    ok(len(p_) > rang, f"partie {rang} d’un dessin introuvable")
    return p_[rang][1] if len(p_) > rang else ""


def courbe_suit(c_, coul, fx, fy, f_, quoi, tol=0.006, nmin=100):
    """Chaque point de la courbe de couleur coul, ramené aux grandeurs (fx, fy : cm → grandeur), vérifie y = f_(x)."""
    cs = courbes(c_, coul)
    ok(len(cs) == 1 and len(cs[0]) >= nmin, f"{quoi} : une courbe d’au moins {nmin} points ({[len(c) for c in cs]})")
    if cs:
        pire = max(abs(fy(Y) - f_(fx(X))) for X, Y in cs[0])
        ok(pire <= tol, f"{quoi} : la courbe s’écarte de la loi attendue ({pire:.4f})")
        return cs[0]
    return []


def cote_entre(c_, a, b, y=None, quoi=""):
    """Une cote (double flèche) d'abscisses a et b (cm), à la hauteur y si elle est donnée."""
    ok(any(proche(s_[1], a) and proche(s_[3], b) and proche(s_[2], s_[4]) and (y is None or proche(s_[2], y)) for s_ in cotes(c_)),
       f"{quoi} : cote de {a:.3f} à {b:.3f} cm absente")


# --- énoncés : aucune réponse, aucune couleur de réponse
REPONSES = {
    NOM[0]: ["3{,}0", "3,0", "1{,}80", "1,80", "0{,}60", "0,60", "1{,}30", "1,30", "longitudinale", "transversale", "énergie", "célérité", "retard"],
    NOM[5]: ["0{,}040", "0,040", "25", "500", "20 m", "13{,}6", "13,6", "0{,}600", "0,600", "période", "fréquence", "célérité"],
    NOM[10]: ["4{,}0", "4,0", "12 m", "3{,}0 m/s", "15 s", "période", "longueur d’onde", "\\lambda", "λ", "crête", "creux", "opposition", "en phase"],
    NOM[15]: ["vent", "350", "330", "10 m/s", "25", "40", "kHz", "\\mu", "µs"],
    NOM[16]: ["25 µs", "40", "kHz", "période", "5\\,T", "125 µs"],
}
for nom, reps in REPONSES.items():
    tout = " ".join(textes(code.get(nom, ""))) + " " + next((f["alt"] for f in INFO["figures"] if f["nom"] == nom), "")
    for rep in reps:
        ok(not re.search(rf"(?<![\w,{{}}]){re.escape(rep)}(?![\w,{{}}])", tout), f"{nom} : l’énoncé donne une réponse ({rep})")
    ok("otGreenDark" not in code.get(nom, "otGreenDark") and "otGreen!" not in code.get(nom, ""), f"{nom} : pas de réponse en vert dans l’énoncé")

# --- Exercice 1 : chaque spire à la place que lui donne l'onde, recalculée ici sans figures.py
PAS1, K1 = F(FIG.EX1_PAS), FIG.EX1_K
XS1 = [PAS1 * i_ for i_ in range(int(L1 / PAS1) + 1)]
ok(len(XS1) == 61 and XS1[-1] == L1, "Ex1 : 61 spires, de la main au pied de la table")


def dep1(x, t):
    """Déplacement (m) de la spire d'abscisse x à l'instant t : le geste de la main, A sin²(π u / D), reproduit avec le retard x / v."""
    if t is None:
        return 0.0
    u = F(t) - F(x) / V1
    if u <= 0 or u >= GESTE:
        return 0.0
    return float(AMPL) * math.sin(math.pi * float(u / GESTE)) ** 2


def spires_y(c_, y, tol=0.003):
    return [float(x) for x, yy in re.findall(rf"\\draw\[otInk!65, line width=0\.45pt\] {PT} ellipse \(0\.035 and 0\.2\);", c_) if abs(float(yy) - y) <= tol]


def rubans(c_):
    """Rubans dessinés : (abscisse du milieu, hauteur de la spire)."""
    return [(float(m_[0]) + 0.06, float(m_[1]) - 0.2) for m_ in re.findall(rf"\\fill\[cRuban\] {PT} -- {PT} -- {PT} -- {PT} -- cycle;", c_)]


def ressort_juste(c_, y, t, k, x0, xs, quoi):
    vus = spires_y(c_, y)
    attendus = [x0 + (float(x) + dep1(x, t)) * k for x in xs]
    ok(len(vus) == len(attendus) and all(abs(a - b) <= 0.0006 for a, b in zip(vus, attendus)), f"{quoi} : spires mal placées")
    return vus


def zones(vus, k, x0=0.0):
    """Milieux (m) de l'écart le plus petit (zone serrée) et du plus grand (zone étirée) entre deux spires voisines."""
    ecarts = [(vus[i_ + 1] - vus[i_], (vus[i_] + vus[i_ + 1]) / 2) for i_ in range(len(vus) - 1)]
    bas, haut = min(e_ for e_, _ in ecarts), max(e_ for e_, _ in ecarts)
    # deux écarts égaux de part et d'autre du centre : on prend leur milieu
    milieu = lambda cible: sum(m_ for e_, m_ in ecarts if abs(e_ - cible) < 1e-6) / sum(1 for e_, _ in ecarts if abs(e_ - cible) < 1e-6)
    return (milieu(bas) - x0) / k, (milieu(haut) - x0) / k


for rang_, avec in ((0, False), (3, True)):
    c_ = CODE[rang_]
    for y_, t_, x_ in ((FIG.Y1, T11, X11), (FIG.Y2, T12, X12)):
        vus = ressort_juste(c_, y_, t_, K1, 0.0, XS1, f"{NOM[rang_]}, à t = {float(t_)} s")
        if vus:
            serre, etire = zones(vus, K1)
            ok(abs(serre - float(x_)) <= float(PAS1) / 2 and abs(etire - float(V1 * (t_ - 3 * GESTE / 4) + AMPL / 2)) <= float(PAS1) / 2 and etire < serre,
               f"{NOM[rang_]} : zone serrée en {float(x_)} m à t = {float(t_)} s, zone étirée derrière elle")
        ok(any(proche(xr, float(R1) * K1) and proche(yr, y_) for xr, yr in rubans(c_)), f"{NOM[rang_]} : ruban immobile à 3,90 m (l’onde ne l’a pas atteint)")
        ok(t_ < TAU1, "Ex1 : les deux images sont prises avant que l’onde atteigne le ruban")
    if avec:
        for x_, y_ in ((X11, FIG.Y1), (X12, FIG.Y2)):
            ok(any(o_ == VERT and proche(x, float(x_) * K1) and proche(y, y_) for o_, x, y, r in cercles(c_)), f"{NOM[3]} : point vert au centre de la zone serrée")
        cote_entre(c_, float(X11) * K1, float(X12) * K1, quoi=NOM[3])
    else:
        for x_ in (X11, X12):
            ok(any(proche(s_[1], float(x_) * K1) and proche(s_[3], float(x_) * K1) and proche(s_[4], FIG.YAXE) for s_ in segments(c_) if "dash pattern" in s_[0]),
               f"{NOM[0]} : pointillé de la zone serrée jusqu’à l’axe, en {float(x_)} m")
    graduations(c_, NOM[rang_], [(i_, f"${i_}$") for i_ in range(7)], lambda v: v * K1, y=FIG.YAXE - 0.1)
# les deux gestes : A longitudinal (spires déplacées dans l'axe), B transversal (spires déplacées sur le côté)
c_ = CODE[1]
TA1, XA1, XB1, KT1 = F(FIG.TA), F(FIG.XA_), F(FIG.XB_), FIG.KT
XS_T = [x for x in XS1 if XA1 <= x <= XB1]
vus = ressort_juste(c_, 3.0, TA1, KT1, -float(XA1) * KT1, XS_T, f"{NOM[1]}, geste A")
if vus:
    serre, _ = zones(vus, KT1, -float(XA1) * KT1)
    ok(abs(serre - float(V1 * (TA1 - GESTE / 4) + AMPL / 2)) <= float(PAS1) / 2 and XA1 < V1 * (TA1 - GESTE) and V1 * TA1 < XB1, f"{NOM[1]} : impulsion entière dans le tronçon dessiné")
B_ = [(float(x), float(y)) for x, y in re.findall(rf"\\draw\[otInk!65, line width=0\.45pt\] {PT} ellipse \(0\.035 and 0\.2\);", c_) if float(y) < 1.5]
ok(len(B_) == len(XS_T) and all(proche(X, (float(x) - float(XA1)) * KT1) for (X, _), x in zip(B_, XS_T)), f"{NOM[1]} : geste B, aucune spire déplacée dans l’axe")
ok(B_ and max(B_, key=lambda p_: p_[1])[0] == min(B_, key=lambda p_: abs(p_[0] - (FIG.XBOSSE - float(XA1)) * KT1))[0] and max(y for _, y in B_) > 0.3
   and sum(1 for _, y in B_ if abs(y) < 0.001) >= len(B_) - 7, f"{NOM[1]} : geste B, une bosse sur le côté, le reste du ressort au repos")
doubles = cotes(c_)
ok(any(proche(s_[2], s_[4]) and s_[2] > 2 for s_ in doubles) and any(proche(s_[1], s_[3]) and s_[2] < 0 for s_ in doubles),
   f"{NOM[1]} : déplacement des spires dans l’axe pour A, perpendiculaire pour B")
ok(len([f_ for f_ in fleches(c_, VERT) if f_[3] > f_[1] and proche(f_[2], f_[4])]) == 2, f"{NOM[1]} : propagation vers la table dans les deux gestes")
# le ruban : immobile avant le passage, déplacé vers la table pendant, revenu après
c_ = CODE[2]
AV, PE, AP = F(FIG.AVANT), F(FIG.PENDANT), F(FIG.APRES)
ok(AV < TAU1 < PE < TAU1 + GESTE < AP and V1 * AV > 3 and V1 * AP <= F(48, 10), f"{NOM[2]} : avant, pendant et après le passage au ruban")
XS_R = [x for x in XS1 if F(3) <= x <= F(48, 10)]
for y_, t_ in zip((3.6, 2.2, 0.8), (AV, PE, AP)):
    ressort_juste(c_, y_, t_, 4.0, -12.0, XS_R, f"{NOM[2]}, à t = {float(t_)} s")
    ok(any(proche(xr, (float(R1) - 3 + dep1(R1, t_)) * 4) and proche(yr, y_) for xr, yr in rubans(c_)), f"{NOM[2]} : ruban à sa place à t = {float(t_)} s")
ok(dep1(R1, AV) == dep1(R1, AP) == 0 and dep1(R1, PE) > 0.05, f"{NOM[2]} : le ruban ne bouge que pendant le passage, vers la table")
fl = fleches(c_, VERT)
ok(len(fl) == 1 and fl[0][3] > fl[0][1] and proche(fl[0][2], fl[0][4]), f"{NOM[2]} : l’énergie va de la main vers la table")
# le retard : ressort au repos, cote de la main au ruban
c_ = CODE[4]
ressort_juste(c_, 1.2, None, K1, 0.0, XS1, NOM[4])
cote_entre(c_, 0.0, float(R1) * K1, quoi=NOM[4])
fl = fleches(c_, VERT)
ok(len(fl) == 1 and fl[0][3] > fl[0][1] and proche(fl[0][2], fl[0][4]), f"{NOM[4]} : la perturbation avance de la main vers le ruban")

# --- Exercice 2 : enregistrement, échelle des fréquences, géophones, longueurs d'onde
SX2, SY2 = 7.4 / 0.22, 2.2 / 2.6


def g1(c_, quoi):
    courbe_suit(c_, "cOndeSol", lambda X: X / SX2, lambda Y: Y / SY2 - 1.3, lambda t: math.sin(2 * math.pi * t / float(T2)), quoi)
    graduations(c_, quoi, [(F(5 * i_, 100), "$0$" if i_ == 0 else f"${fr(F(5 * i_, 100), 3)}$") for i_ in range(5)], lambda v: float(v) * SX2, y=-0.08)


for rang_ in (5, 7):
    c_ = CODE[rang_]
    for x_, g_ in ((FIG.XG1, "1"), (FIG.XG2, "2")):
        ok(any(n_[3] == f"$\\mathrm{{G_{g_}}}$" and proche(n_[1], x_) for n_ in noeuds(c_)), f"{NOM[rang_]} : géophone G{g_}")
    cote_entre(c_, FIG.XG1, FIG.XG2, quoi=NOM[rang_])
    ok(any(n_[3] == "dessin sans échelle" for n_ in noeuds(c_)), f"{NOM[rang_]} : dessin sans échelle signalé")
g1(partie(CODE[5], 1), NOM[5])
g1(partie(CODE[6], 1), NOM[6])
cote_entre(partie(CODE[6], 1), 0.02, float(DUREE2) * SX2, quoi=NOM[6])
ok(proche(float(DUREE2) * SX2 - 0.0, float(N2 * T2) * SX2), f"{NOM[6]} : la cote couvre 5 périodes")
fl = [f_ for f_ in fleches(CODE[7], "cOndeSol")]
ok(len(fl) == 1 and fl[0][3] > fl[0][1] and fl[0][2] < 0 and fl[0][1] >= FIG.XG1 and fl[0][3] <= FIG.XG2, f"{NOM[7]} : l’onde va de G₁ vers G₂, dans le sol")


def echelle(c_, f_, quoi):
    """Échelle logarithmique : 20 Hz et 20 kHz à leur place, la fréquence marquée dans la bonne zone."""
    dec = FIG.DECADE
    for fb in (FMIN2, FMAX2):
        ok(any(proche(s_[1], math.log10(float(fb)) * dec) and proche(s_[1], s_[3]) for s_ in segments(c_)), f"{quoi} : limite {float(fb)} Hz de l’échelle")
    ok(any(o_ == VERT and proche(x, math.log10(float(f_)) * dec) for o_, x, y, r in cercles(c_)), f"{quoi} : {float(f_)} Hz à sa place sur l’échelle")
    bornes = [0.0, math.log10(float(FMIN2)) * dec, math.log10(float(FMAX2)) * dec, 6 * dec]
    bandes = sorted((r_[1], r_[3]) for r_ in rectangles(c_) if r_[0] in ("otMuted!25", "cAir!22", "cUltra!22"))
    ok(len(bandes) == 3 and all(proche(a, bornes[i_]) and proche(b, bornes[i_ + 1]) for i_, (a, b) in enumerate(bandes)),
       f"{quoi} : infrasons jusqu’à 20 Hz, sons audibles jusqu’à 20 kHz, ultrasons au-delà")
    for i_, nom_ in enumerate(("infrasons", "sons audibles", "ultrasons")):
        ok(any(n_[3] == nom_ and proche(n_[1], (bornes[i_] + bornes[i_ + 1]) / 2) for n_ in noeuds(c_)), f"{quoi} : « {nom_} » dans sa zone")
    graduations(c_, quoi, [(i_, lab) for i_, lab in enumerate(("1 Hz", "10 Hz", "100 Hz", "1 kHz", "10 kHz", "100 kHz", "1 MHz"))], lambda v: v * dec, y=-0.08)


echelle(partie(CODE[6], 0), F2, NOM[6])
SX8, SY8 = 7.4 / 60, 2.0 / 3.3


def profil_sol(c_, coul, lam, quoi):
    courbe_suit(c_, coul, lambda X: X / SX8, lambda Y: Y / SY8 - 1.3, lambda x: math.cos(2 * math.pi * (x - 5) / float(lam)), quoi)
    cote_entre(c_, 5 * SX8, (5 + float(lam)) * SX8, quoi=quoi)


profil_sol(CODE[8], "cOndeSol", LS2, NOM[8])
profil_sol(partie(CODE[9], 1), "cOndeSol", LS2, NOM[9] + " (sol)")
profil_sol(partie(CODE[9], 0), "cAir", LA2, NOM[9] + " (air)")

# --- Exercice 3 : les deux graphiques, crêtes, creux, nageurs, bassin
SXT, SXP, SY3 = 6.8 / 12, 6.8 / 36, 3.2


def ballon(t):
    return float(A3) * math.sin(2 * math.pi * t / float(T3))


def profil(x):
    return float(A3) * math.cos(2 * math.pi * (x - float(C3)) / float(L3))


def courbe_temps(c_, quoi):
    courbe_suit(c_, "cVague", lambda X: X / SXT, lambda Y: Y / SY3 - 0.5, ballon, quoi, tol=0.002)


def courbe_profil(c_, quoi):
    courbe_suit(c_, "cVague", lambda X: X / SXP, lambda Y: Y / SY3 - 0.5, profil, quoi, tol=0.002)


courbe_temps(partie(CODE[10], 1), NOM[10] + " (ballon)")
courbe_profil(partie(CODE[10], 0), NOM[10] + " (profil)")
courbe_temps(CODE[11], NOM[11])
for c3 in CREUX3:
    ok(proche(ballon(float(c3)), -float(A3)) and any(o_ == VERT and proche(x, float(c3) * SXT) and proche(y, (0.5 - float(A3)) * SY3) for o_, x, y, r in cercles(CODE[11])),
       f"{NOM[11]} : creux en t = {float(c3)} s")
cote_entre(CODE[11], float(CREUX3[0]) * SXT, float(CREUX3[1]) * SXT, quoi=NOM[11])
ok(proche(ballon(1), float(A3)) and any(proche(s_[1], SXT) and proche(s_[3], SXT) and proche(s_[2], 0.5 * SY3) and proche(s_[4], (0.5 + float(A3)) * SY3)
                                        for s_ in cotes(CODE[11])), f"{NOM[11]} : amplitude mesurée de y = 0 jusqu’à une crête")
courbe_profil(CODE[12], NOM[12])
for c3 in CRETES3:
    ok(proche(profil(float(c3)), float(A3)) and any(o_ == VERT and proche(x, float(c3) * SXP) and proche(y, (0.5 + float(A3)) * SY3) for o_, x, y, r in cercles(CODE[12])),
       f"{NOM[12]} : crête en x = {float(c3)} m")
cote_entre(CODE[12], float(CRETES3[0]) * SXP, float(CRETES3[2]) * SXP, quoi=NOM[12])
courbe_profil(CODE[14], NOM[14])
for (a_, b_), fill_, etats in zip(FIG.EX3_PAIRES, ("cPaire", "cUltra!70"), ((1, -1), (1, 1))):
    for x_, e_ in zip((a_, b_), etats):
        ok(proche(profil(float(x_)), e_ * float(A3)) and any(o_.endswith(f"fill={fill_}") and proche(x, float(x_) * SXP) and proche(y, (0.5 + e_ * float(A3)) * SY3 + 0.14)
                                                            for o_, x, y, r in cercles(CODE[14])), f"{NOM[14]} : nageur en x = {float(x_)} m, sur une {'crête' if e_ > 0 else 'creux'}")
    cote_entre(CODE[14], float(a_) * SXP, float(b_) * SXP, quoi=NOM[14])
# le bassin : surface tracée avec la même onde, plage à 45 m, flèche de la machine à la plage
c_ = CODE[13]
KP3, HP3, KV3 = FIG.KP, FIG.HP, FIG.KV
XP3 = float(PLAGE) * KP3
cs = courbes(c_, "cVague")
ok(len(cs) == 1 and len(cs[0]) > 200 and all(abs(Y - (HP3 + KV3 * profil(X / KP3))) <= 0.002 for X, Y in cs[0]), f"{NOM[13]} : surface du bassin")
ok(cs and XP3 < cs[0][-1][0] < XP3 + FIG.PENTE, f"{NOM[13]} : la surface s’arrête sur la pente de la plage")
cote_entre(c_, 0.0, XP3, quoi=NOM[13])
ok(any(proche(f_[1], 0.05) and proche(f_[3], XP3 - 0.05) for f_ in fleches(c_, VERT)), f"{NOM[13]} : une crête va de la machine au début de la plage")

# --- Exercice 4 : anémomètre, salve, échelle, vent, axes des vitesses
c_ = CODE[15]
KA4 = FIG.KA
ok(proche(FIG.XB - FIG.XA, float(D4) * 100 * KA4), "Ex4 : A et B à 20,0 cm l’un de l’autre, à l’échelle")
cote_entre(c_, FIG.XA, FIG.XB, quoi=NOM[15])
for rang_ in (15, 18):
    fl = fleches(CODE[rang_], "cUltra")
    ok(len(fl) == 2 and {f_[3] > f_[1] for f_ in fl} == {True, False}, f"{NOM[rang_]} : une salve de A vers B, une de B vers A")
SX4, SY4 = 7.2 / 150, 2.2 / 2.4


def salve(t):
    env = math.sin(math.pi * t / 100) ** 2 if t < 50 else 1.0
    return env * math.sin(2 * math.pi * t / float(T4US))


courbe_suit(CODE[16], "cUltra", lambda X: X / SX4, lambda Y: Y / SY4 - 1.2, salve, NOM[16])
courbe_suit(partie(CODE[17], 1), "cUltra", lambda X: X / SX4, lambda Y: Y / SY4 - 1.2, salve, NOM[17])
cote_entre(partie(CODE[17], 1), 25 * SX4, float(25 + DUREE4) * SX4, quoi=NOM[17])
ok(25 + DUREE4 <= 150 and (25 / T4US).denominator == 1, f"{NOM[17]} : 5 périodes entières mesurées entre deux passages par zéro")
echelle(partie(CODE[17], 0), F4, NOM[17])
fl = fleches(CODE[18], VERT)
ok(len(fl) == 1 and fl[0][1] < FIG.XA and fl[0][3] > FIG.XB, f"{NOM[18]} : le vent souffle de A vers B")


def xv(v):
    return (float(v) - 320) * FIG.KV4


for v_ in (VBAR, C4, VABR):
    ok(any(proche(x, xv(v_)) and proche(y, 0.6) for o_, x, y, r in cercles(CODE[19])), f"{NOM[19]} : {float(v_)} m/s sur l’axe")
cote_entre(CODE[19], xv(VBAR), xv(C4), quoi=NOM[19])
cote_entre(CODE[19], xv(C4), xv(VABR), quoi=NOM[19])
ok(C4 - VBAR == VABR - C4 == U4, f"{NOM[19]} : v_BA et v_AB à u de part et d’autre de c")
for y_, c4_ in ((2.7, C4), (0.6, C25)):
    for v_ in (c4_, VABR):
        ok(any(proche(x, xv(v_)) and proche(y, y_) for o_, x, y, r in cercles(CODE[20])), f"{NOM[20]} : {float(v_)} m/s sur l’axe")
cote_entre(CODE[20], xv(C4), xv(VABR), quoi=NOM[20])
cote_entre(CODE[20], xv(C25), xv(VABR), quoi=NOM[20])
graduations(CODE[19], NOM[19], [(v_, f"${v_}$") for v_ in range(320, 361, 10)], xv, y=0.5)

# --- couleurs : toutes définies, toutes différentes
DEFINIES = set(re.findall(r"\\definecolor\{(c[A-Z]\w*)\}", FIG.PREAMBULE_EXTRA))
ok(len(set(re.findall(r"\\definecolor\{c[A-Z]\w*\}\{HTML\}\{(\w{6})\}", FIG.PREAMBULE_EXTRA))) == len(DEFINIES) == 9, "couleurs toutes différentes")
UTILISEES = set()
for nom, c_ in code.items():
    utilisees = set(re.findall(r"\b(c[A-Z][A-Za-z]*)\b", c_))
    UTILISEES |= utilisees
    ok(utilisees <= DEFINIES, f"{nom} : couleur inconnue {utilisees - DEFINIES}")
ok(UTILISEES == DEFINIES, f"couleurs définies et jamais utilisées : {DEFINIES - UTILISEES}")
ok(all(f"\\fill[cRuban]" not in CODE[i_] for i_ in range(5, 22)), "le ruban rouge n’apparaît que dans l’exercice 1")

# --- descriptions des images (exactes)
ALTS_ATTENDUS = [
    'Deux images du ressort-jouet vu d’au-dessus, sur un axe gradué de 0 à 6,0 m : la main de l’élève en x = 0, le pied de la table au bout, le ruban rouge à 3,90 m ; à t₁ = 0,45 s, le centre de la zone serrée est en x₁ = 1,25 m, et à t₂ = 1,05 s en x₂ = 3,05 m ; une zone étirée suit chaque zone serrée',
    'Les deux gestes : dans le geste A, les spires se déplacent dans l’axe du ressort, parallèlement à la propagation, onde longitudinale ; dans le geste B, une bosse avance et chaque spire se déplace sur le côté, perpendiculairement à la propagation, onde transversale',
    'Le ruban à trois instants : avant le passage de la perturbation, il est à 3,90 m de la main ; pendant, il avance d’une dizaine de centimètres vers la table ; après, il est revenu à 3,90 m, alors que la perturbation continue jusqu’à la table',
    'Les deux images du ressort l’une au-dessus de l’autre : le centre de la zone serrée avance de 1,80 m, de x₁ = 1,25 m à x₂ = 3,05 m, en 0,60 s ; v = 1,80 / 0,60 = 3,0 m/s',
    'Axe du ressort : la main, source de l’onde, en x = 0 et le ruban à d = 3,90 m ; la perturbation avance à v = 3,0 m/s et atteint le ruban avec le retard τ = d / v = 1,30 s',
    'Coupe du sol : un camion vibreur appuie une plaque d’acier sur la chaussée ; plus loin, alignés avec lui, deux géophones G₁ et G₂ distants de 300 m, dessin sans échelle ; dessous, l’enregistrement du géophone G₁, une vibration sinusoïdale tracée de 0 à 0,200 s',
    'Enregistrement du géophone G₁ : 5 périodes durent 0,200 s, donc T = 0,040 s et f = 25 Hz ; sur l’échelle des fréquences, 25 Hz est juste au-dessus de 20 Hz, parmi les sons audibles, très graves',
    'Les deux géophones distants de 300 m : les vibrations atteignent G₂ avec un retard de 0,600 s sur G₁ ; leur célérité dans le sol vaut v = 300 / 0,600 = 500 m/s',
    'Vibration du sol le long de la route à un instant donné, de 0 à 60 m : 3 longueurs d’onde de 20 m ; λ = 500 × 0,040 = 20 m',
    'Deux ondes de même fréquence, 25 Hz, tracées à la même échelle sur 60 m : dans le sol, λ = 20 m ; dans l’air, λ = 13,6 m, plus courte, car le son y est plus lent',
    'Deux graphiques : l’altitude y du ballon en fonction du temps, de 0 à 12 s, une sinusoïde qui monte jusqu’à 0,30 m et descend jusqu’à −0,30 m ; le profil de la surface de l’eau en fonction de la distance x à la machine, de 0 à 36 m',
    'Altitude du ballon en fonction du temps : entre les creux de t = 3,0 s et t = 11 s, 2 périodes durent 8,0 s, donc T = 4,0 s ; l’amplitude, mesurée depuis le niveau de l’eau calme, vaut 0,30 m',
    'Profil de la surface de l’eau : crêtes en x = 3,0 m, 15 m et 27 m ; entre la première et la troisième, 2 longueurs d’onde sur 24 m, donc λ = 12 m',
    'Coupe du bassin : la machine à vagues à gauche, le fond plat, puis la plage à 45 m de la machine ; une crête avance à v = 12 / 4,0 = 3,0 m/s et met 45 / 3,0 = 15 s pour atteindre la plage',
    'Profil de la surface de l’eau avec deux paires de nageurs : à 6,0 m l’un de l’autre, une demi-longueur d’onde, l’un est sur une crête et l’autre dans un creux, en opposition de phase ; à 24 m, deux longueurs d’onde, tous deux sur une crête, en phase',
    'Anémomètre à ultrasons : en haut d’un mât, deux émetteurs-récepteurs A et B se font face à d = 20,0 cm l’un de l’autre ; une salve d’ultrasons va de A vers B, une autre de B vers A',
    'Oscillogramme du début de la salve reçue par B : une tension sinusoïdale dont l’amplitude grandit puis reste constante, tracée de 0 à 150 µs',
    'Oscillogramme de la salve reçue : 5 périodes durent 125 µs, donc T = 25 µs et f = 40 kHz, au-dessus de 20 kHz, dans le domaine des ultrasons',
    'L’anémomètre et les deux trajets : de A vers B, dans le sens du vent, v_AB = c + u ≈ 350 m/s ; de B vers A, contre le vent, v_BA = c − u ≈ 330 m/s ; le vent souffle de A vers B',
    'Axe des vitesses de 320 à 360 m/s : v_BA ≈ 330 m/s et v_AB ≈ 350 m/s sont à égale distance de c = 340 m/s ; chaque écart vaut u = 10 m/s',
    'Deux axes des vitesses : avec les deux durées, c = 340 m/s et u = 10 m/s ; avec la seule durée de A vers B et c supposée égale à 346 m/s, l’appareil trouverait 4 m/s',
    'Aperçu : exercices corrigés sur les ondes mécaniques en Première, avec une onde sinusoïdale et sa longueur d’onde',
]
ok([f["alt"] for f in INFO["figures"]] == ALTS_ATTENDUS, "descriptions des images ≠ attendues")


def txt(x, d=None):
    return fr(x, d).replace("\\,", " ").replace("{,}", ",")


AL_ = {f["nom"]: f["alt"] for f in INFO["figures"]}
for i_, m_ in ((0, f"le ruban rouge à {txt(R1, 2)} m ; à t₁ = {txt(T11, 2)} s, le centre de la zone serrée est en x₁ = {txt(X11, 2)} m, et à t₂ = {txt(T12, 2)} s "
                   f"en x₂ = {txt(X12, 2)} m"),
               (3, f"avance de {txt(D1, 2)} m, de x₁ = {txt(X11, 2)} m à x₂ = {txt(X12, 2)} m, en {txt(DT1, 2)} s ; v = {txt(D1, 2)} / {txt(DT1, 2)} = {txt(V1, 1)} m/s"),
               (4, f"le ruban à d = {txt(R1, 2)} m ; la perturbation avance à v = {txt(V1, 1)} m/s et atteint le ruban avec le retard τ = d / v = {txt(TAU1, 2)} s"),
               (6, f"{N2} périodes durent {txt(DUREE2, 3)} s, donc T = {txt(T2, 3)} s et f = {txt(F2)} Hz"),
               (7, f"retard de {txt(TAU2, 3)} s sur G₁ ; leur célérité dans le sol vaut v = {txt(D2)} / {txt(TAU2, 3)} = {txt(V2)} m/s"),
               (8, f"de 0 à 60 m : 3 longueurs d’onde de {txt(LS2)} m ; λ = {txt(V2)} × {txt(T2, 3)} = {txt(LS2)} m"),
               (9, f"dans le sol, λ = {txt(LS2)} m ; dans l’air, λ = {txt(LA2, 1)} m, plus courte"),
               (11, f"entre les creux de t = {txt(CREUX3[0], 1)} s et t = {txt(CREUX3[1])} s, 2 périodes durent {txt(2 * T3, 1)} s, donc T = {txt(T3, 1)} s ; "
                    f"l’amplitude, mesurée depuis le niveau de l’eau calme, vaut {txt(A3, 2)} m"),
               (12, f"crêtes en x = {txt(CRETES3[0], 1)} m, {txt(CRETES3[1])} m et {txt(CRETES3[2])} m ; entre la première et la troisième, 2 longueurs d’onde sur "
                    f"{txt(CRETES3[2] - CRETES3[0])} m, donc λ = {txt(L3)} m"),
               (13, f"la plage à {txt(PLAGE)} m de la machine ; une crête avance à v = {txt(L3)} / {txt(T3, 1)} = {txt(V3, 1)} m/s et met {txt(PLAGE)} / {txt(V3, 1)} = "
                    f"{txt(DT3)} s pour atteindre la plage"),
               (14, f"à {txt(P31, 1)} m l’un de l’autre, une demi-longueur d’onde, l’un est sur une crête et l’autre dans un creux, en opposition de phase ; à "
                    f"{txt(P32)} m, deux longueurs d’onde, tous deux sur une crête, en phase"),
               (15, f"se font face à d = {txt(D4 * 100, 1)} cm l’un de l’autre"),
               (17, f"{N4} périodes durent {txt(DUREE4)} µs, donc T = {txt(T4US)} µs et f = {txt(F4 / 1000)} kHz, au-dessus de {txt(FMAX4 / 1000)} kHz"),
               (18, f"v_AB = c + u ≈ {txt(VABR)} m/s ; de B vers A, contre le vent, v_BA = c − u ≈ {txt(VBAR)} m/s ; le vent souffle de A vers B"),
               (19, f"v_BA ≈ {txt(VBAR)} m/s et v_AB ≈ {txt(VABR)} m/s sont à égale distance de c = {txt(C4)} m/s ; chaque écart vaut u = {txt(U4)} m/s"),
               (20, f"c = {txt(C4)} m/s et u = {txt(U4)} m/s ; avec la seule durée de A vers B et c supposée égale à {txt(C25)} m/s, l’appareil trouverait {txt(US4)} m/s")):
    ok(m_ in AL_.get(NOM[i_], ""), f"{NOM[i_]} : description « {m_[:60]} » absente ou fausse")
ok(AL_.get(INFO["vignette"], "").startswith("Aperçu : "), "description de la carte")

# --- FAQ : figée, exemples recalculés, absents des exercices, questions uniques sur le site
FAQ_ATTENDUE = [
    ['Qu’est-ce qu’une onde mécanique progressive ?',
     'C’est la propagation d’une perturbation dans un milieu matériel, de proche en proche, sans transport de matière mais avec transport d’énergie. Une onde mécanique ne se propage pas dans le vide : le son ne traverse pas l’espace entre les étoiles. Un bouchon posé sur un étang monte et descend au passage d’une ride, mais n’avance pas avec elle.'],
    ['Quelle est la différence entre une onde transversale et une onde longitudinale ?',
     'Dans une onde transversale, les points du milieu se déplacent perpendiculairement à la direction de propagation, comme une corde à linge secouée de haut en bas. Dans une onde longitudinale, ils se déplacent parallèlement à cette direction : c’est le cas du son, fait de compressions et de dilatations successives de l’air.'],
    ['Comment calculer la célérité d’une onde ?',
     'On divise la distance parcourue par la perturbation par la durée du parcours : v = d / Δt, en mètres par seconde. Si une ride parcourt 6,0 m sur un étang en 20 s, sa célérité vaut 6,0 / 20 = 0,30 m/s. La célérité dépend du milieu de propagation, pas de la forme de la perturbation.'],
    ['Qu’est-ce que le retard d’une onde ?',
     'C’est la durée τ qui sépare le mouvement d’un point du milieu de celui de la source : un point situé à la distance d de la source reproduit son mouvement avec le retard τ = d / v. Le coup de sifflet d’un arbitre parvient à un juge de touche placé à 68 m avec un retard de 68 / 340 = 0,20 s.'],
    ['Quelle relation lie la longueur d’onde, la période et la célérité ?',
     'La longueur d’onde λ est la distance parcourue par l’onde pendant une période T : λ = v × T, ou λ = v / f avec la fréquence f = 1 / T. Un son de 680 Hz a dans l’air une longueur d’onde de 340 / 680 = 0,50 m. La fréquence est imposée par la source ; la longueur d’onde dépend aussi du milieu.'],
    ['Quand deux points d’une onde vibrent-ils en phase ?',
     'Quand la distance qui les sépare, dans la direction de propagation, est un nombre entier de longueurs d’onde : ils passent au même instant par un maximum. Ils vibrent en opposition de phase quand cette distance vaut un nombre impair de demi-longueurs d’onde. Pour λ = 0,80 m, deux points distants de 2,4 m vibrent en phase, et deux points distants de 1,2 m en opposition de phase.'],
]
ok(INFO["faq"] == FAQ_ATTENDUE, "FAQ ≠ attendue")
REP_FAQ = " ".join(r_ for _, r_ in INFO["faq"])
ok(F(60, 10) / 20 == F(3, 10) and F(68) / 340 == F(1, 5) and F(340) / 680 == F(1, 2), "FAQ : célérité, retard et longueur d’onde des exemples")
ok(F(24, 10) / F(8, 10) == 3 and F(12, 10) / F(8, 10) == F(3, 2), "FAQ : 2,4 m = 3 λ, en phase ; 1,2 m = 1,5 λ, en opposition de phase")
ok("le son ne traverse pas l’espace entre les étoiles" in REP_FAQ and "c’est le cas du son, fait de compressions et de dilatations successives de l’air" in REP_FAQ,
   "FAQ : le son, onde mécanique et longitudinale")
PLAT = re.sub(r"\\[,;]", " ", CORPS.replace("{,}", ",")).replace("$", "")
for deja in ("étang", "ride", "juge de touche", "arbitre", "sifflet", "corde à linge", "680", "0,80", "2,4", "1,2", "68", "bouchon"):
    ok(not re.search(rf"(?<![\w,^{{]){re.escape(deja)}(?![\w,])", PLAT), f"exemple de la FAQ repris dans les exercices : {deja}")
for p_ in (FRONT / "contenu").glob("*/*/formulaire.md"):
    if p_.parent.name == SLUG:
        continue
    try:
        autre_ = json.loads(p_.read_text(encoding="utf-8").split("\n---\n")[0].removeprefix("---\n"))
    except ValueError:
        continue
    for q_, _ in autre_.get("faq", []):
        ok(q_ not in [q for q, _ in INFO["faq"]], f"question de la FAQ déjà posée sur {p_.parent.name} : {q_}")

# ---------------------------------------------------------------- 4. Forme de la page
from PIL import Image  # noqa: E402

EXAMEN = "Type bac"
ok(len(INFO["titreSeo"]) <= 65, f"titreSeo trop long ({len(INFO['titreSeo'])})")
ok(140 <= len(INFO["description"]) <= 160, f"description : {len(INFO['description'])} caractères")
ok(all(re.search(r"\b4 exercices\b", INFO[c_]) for c_ in ("description", "chapo", "resume")), "nombre d'exercices annoncé")
ok(INFO["niveaux"] == ["Lycée"] and INFO["theme"] == "1re · Ondes mécaniques" and INFO.get("section") == "premiere" and "chapitresLies" not in INFO
   and "anciennesAdresses" not in INFO, "niveau, thème et classe")
ok(ICI.parent.name == "exercices-corriges-physique-chimie" and INFO["slug"] == SLUG == "ondes-mecaniques-premiere"
   and INFO["titreCourt"] == "Ondes mécaniques", "rubrique, adresse et titre court")
ok(INFO["titre"] == "Ondes mécaniques : exercices corrigés (Première)" and "brevet" not in TEXTE.lower(), "titre ; pas de brevet au lycée")
ok(INFO["titreSeo"] == "Ondes mécaniques : exercices corrigés 1re, célérité, retard", "titre pour les moteurs de recherche")
ok(INFO["chapo"] == "Reconnaître une onde transversale ou longitudinale, calculer une célérité et un retard, mesurer une période et une longueur "
   "d’onde, relier les deux par la célérité, puis un exercice type bac sur l’anémomètre à ultrasons : 4 exercices de physique-chimie de Première "
   "corrigés pas à pas, avec un schéma à chaque question."
   and INFO["resume"] == "4 exercices : ressort, camions vibreurs, piscine à vagues, type bac", "chapeau et résumé")
ok(INFO["description"] == "4 exercices corrigés sur les ondes mécaniques en Première : onde transversale ou longitudinale, célérité, retard, période, "
   "longueur d’onde, type bac.", "description")
ok(INFO["ordre"] == 24 and INFO["vignette"] == "carte-exercices-ondes-mecaniques", "ordre et vignette")
ordres = {json.loads(p_.read_text(encoding="utf-8").split("\n---\n")[0].removeprefix("---\n")).get("ordre")
          for p_ in (FRONT / "contenu" / "exercices-corriges-physique-chimie").glob("*/formulaire.md") if p_.parent.name != SLUG}
ok(INFO["ordre"] not in ordres, f"ordre déjà pris par une autre page ({sorted(o for o in ordres if o is not None)})")
ok(len(INFO["motsCles"]) == len(set(INFO["motsCles"])) >= 10 and INFO["motsCles"][0] == "ondes mécaniques exercices corrigés"
   and {"exercice corrigé onde mécanique progressive", "ondes mécaniques première", "célérité d’une onde exercice", "retard d’une onde exercice corrigé",
        "onde transversale et longitudinale", "longueur d’onde exercice corrigé", "période et longueur d’onde", "relation entre longueur d’onde et célérité",
        "onde périodique sinusoïdale exercice", "double périodicité d’une onde", "ondes mécaniques type bac"} <= set(INFO["motsCles"]), "mots-clés")
ok(INFO["typeRessource"] == ["Exercices corrigés", "Exercice"] and INFO["publie"] == INFO["modifie"] == "2026-12-12", "type de ressource, dates")
ok(len(re.findall(r"^## Exercice \d+ : .* \{Lycée\}$", CORPS, re.M)) == 4, "4 exercices de niveau Lycée")
TABLEAU = CORPS.split("| Exercice | Thème | Niveau |\n|---|---|---|\n", 1)[-1].split("\n\n", 1)[0]
niveaux = re.findall(r"^\| (\d) \| [^|]+ \| ([^|]+) \|$", TABLEAU, re.M)
ok([k for k, _ in niveaux] == list("1234"), "tableau des exercices")
for k, niv in niveaux:
    ok(re.search(rf"^## Exercice {k} :.*\n\n\*[^*\n]*· {re.escape(niv.strip())} ·", CORPS, re.M) is not None, f"Ex{k} : niveau du tableau ≠ niveau de l'exercice")
for k, th in re.findall(r"^\| (\d) \| ([^|]+) \| [^|]+ \|$", TABLEAU, re.M):
    titre_ = th.strip() if k != "4" else f"{EXAMEN} – {th.strip()}"
    ok(f"## Exercice {k} : {titre_} {{Lycée}}" in CORPS, f"Ex{k} : thème du tableau ≠ titre")
ok([niv.strip() for _, niv in niveaux] == ["Facile", "Moyen", "Moyen", EXAMEN], f"niveaux : Facile, Moyen, Moyen, {EXAMEN}")
THEMES = [
    '*Onde mécanique progressive, onde transversale ou longitudinale, célérité, retard · Facile · 15 minutes*',
    '*Onde périodique, période, fréquence, célérité, retard, longueur d’onde · Moyen · 25 minutes*',
    '*Onde périodique, double périodicité, amplitude, longueur d’onde, célérité, points en phase · Moyen · 25 minutes*',
    '*Ultrasons, période, fréquence, longueur d’onde, célérité, retard, vitesse du vent · Type bac · 40 minutes*',
]
ok(re.findall(r"^\*[^*\n]+\*$", CORPS, re.M) == THEMES, "lignes de thème des exercices")
ok([int(m_) for m_ in re.findall(r"· (\d+) minutes\*$", CORPS, re.M)] == [15, 25, 25, 40], "durées conseillées : 15, 25, 25 et 40 minutes")
for k in sorted(EN):
    ok([int(n_) for n_ in re.findall(r"^(\d+)\. ", EN[k], re.M)] == list(range(1, QUESTIONS[k] + 1)), f"Ex{k} : numéros des questions posées")
    ok([int(n_) for n_ in re.findall(r"^#### Question (\d+) :", CO[k], re.M)] == list(range(1, QUESTIONS[k] + 1)), f"Ex{k} : numéros des questions corrigées")
figs = INFO["figures"]
appels = [int(k) for k in re.findall(r"\[IMAGE_(\d+)\]", CORPS)]
ok(appels == list(range(1, len(figs))) and len(figs) == 22, f"appels d'images {appels} pour {len(figs)} figures")
ok(figs[-1].get("carte") and figs[-1]["nom"] == INFO["vignette"] and figs[-1]["alt"].startswith("Aperçu : ") and sum(1 for f in figs if f.get("carte")) == 1,
   "la carte doit être la dernière figure")
ok(noms_fig == [f["nom"] for f in figs], "ordre des figures : formulaire.md ≠ figures.py")
for f in figs:
    png = ICI / "figures" / "images" / (f["nom"] + ".png")
    ok(png.exists(), f"image manquante : {png.name}")
    if png.exists():
        with Image.open(png) as im:
            ok(im.width <= 900, f"{png.name} : {im.width} px de large")
pngs = {p.stem for p in (ICI / "figures" / "images").glob("*.png")}
ok(pngs == {f["nom"] for f in figs}, f"images en trop : {pngs - {f['nom'] for f in figs}}")
for k in sorted(EN):
    ok("[IMAGE_" in EN[k], f"Ex{k} : il faut un schéma dans l’énoncé")
    posees = len(re.findall(r"^\d+\. ", EN[k], re.M))
    corrigees = len(re.findall(r"^#### Question ", CO[k], re.M))
    ok(posees == corrigees == QUESTIONS[k], f"Ex{k} : {posees} questions posées, {corrigees} corrigées")
    for qq in re.split(r"^#### ", CO[k], flags=re.M)[1:]:
        for boite in ("::: methode", "::: etape", "::: resultat", "::: attention Erreur fréquente", "[IMAGE_"):
            ok(boite in qq, f"Ex{k} « {qq.splitlines()[0]} » : il manque {boite}")
        ok(qq.count("::: etape") >= 2, f"Ex{k} « {qq.splitlines()[0]} » : au moins deux étapes")
        attention = qq.split("::: attention Erreur fréquente", 1)[-1]
        OP_ = r"(?:\\times|\\div|=|\\approx|<|>|\^|\\longrightarrow)"
        ok(re.search(rf"\$[^$]*(?:\d[^$]*{OP_}|{OP_}[^$]*\d)[^$]*\$", attention) is not None,
           f"Ex{k} « {qq.splitlines()[0]} » : l’erreur fréquente sans calcul")
        ok("[IMAGE_" in qq and "::: resultat" in qq and qq.index("[IMAGE_") < qq.index("::: resultat"), f"Ex{k} « {qq.splitlines()[0]} » : le schéma doit précéder le résultat")
ok(CORPS.count("[ABONNEMENT]") == 1 and CORPS.count("[OUTIL]") == 0 and "outil" not in INFO, "marqueurs : abonnement, pas d’outil")
ok(CORPS.index("## Exercice 2") < CORPS.index("[ABONNEMENT]") < CORPS.index("## Exercice 3")
   and CORPS.index("[ABONNEMENT]") > CORPS.index("[FIN_CORRECTION]", CORPS.index("## Exercice 2")), "abonnement après la correction de l’exercice 2")
ok(CORPS.count("[CORRECTION]") == CORPS.count("[FIN_CORRECTION]") == 4
   and all(l_ in ("[CORRECTION]", "[FIN_CORRECTION]") for l_ in re.findall(r"^.*\[(?:FIN_)?CORRECTION\].*$", CORPS, re.M)), "4 corrections repliées, marqueurs seuls sur leur ligne")
ok("«" not in CORPS and "»" not in CORPS, "pas de guillemets dans les exercices")
# MathJax : un « [ » en tête de ligne d'un bloc aligned est lu comme argument optionnel et disparaît : il doit être entre accolades
for bloc_ in re.findall(r"\\begin\{aligned\}(.*?)\\end\{aligned\}", CORPS, re.S):
    for ligne_ in re.split(r"\\\\", bloc_):
        ok(not ligne_.lstrip().startswith("["), f"bloc aligned : ligne qui commence par « [ », effacée par MathJax ({ligne_.strip()[:40]})")
ok(INFO["liees"] == ["exercices-corriges-physique-chimie/vitesse-4e", "physique-chimie/formules-de-mecanique", "physique-chimie/unites-si-constantes-physiques",
                     "methodes/convertisseur-d-unites"], "pages liées")
for chemin in INFO["liees"]:
    ok((FRONT / "contenu" / chemin / "formulaire.md").exists(), f"page liée introuvable : {chemin}")
# lien retour : la page des formules du brevet, à la fin de la partie XI « La lumière et le son »
LIEN_BREVET = (f"Au lycée, les [exercices corrigés sur les ondes mécaniques](/ressources-gratuites/exercices-corriges-physique-chimie/{SLUG}/) prolongent "
               "cette partie : célérité et retard d’une onde, période, fréquence et longueur d’onde, jusqu’à un exercice type bac sur les ultrasons.")
BREVET_T = (FRONT / "contenu" / "physique-chimie" / "formules-physique-chimie-brevet" / "formulaire.md").read_text(encoding="utf-8")
retour = json.loads(BREVET_T.split("\n---\n")[0].removeprefix("---\n"))
ok(f"exercices-corriges-physique-chimie/{SLUG}" in retour.get("liees", []), "lien retour absent : formules du brevet")
partie_xi = BREVET_T.split("## XI. La lumière et le son {Collège}", 1)[-1].split("## XII.", 1)[0]
ok(partie_xi.rstrip().endswith(LIEN_BREVET) and "| Ultrason |" in partie_xi and BREVET_T.count(f"/exercices-corriges-physique-chimie/{SLUG}/") == 1,
   "lien retour : à la fin de la partie XI des formules du brevet, après le tableau des sons")
for lien in re.findall(r"\]\((/ressources-gratuites/[^)]*)\)", CORPS):
    ok(lien.endswith("/"), f"lien sans « / » final : {lien}")
    ok((FRONT / "contenu" / lien.removeprefix("/ressources-gratuites/").strip("/") / "formulaire.md").exists(), f"lien mort : {lien}")
ok(len(re.findall(r"\]\((/ressources-gratuites/[^)]*)\)", CORPS)) == 3, "trois liens dans le texte")
# redirection de l'ancien chapitre « ondes mécaniques » (Première)
retraits = (FRONT / "scripts" / "ressources" / "retraits.mjs").read_text(encoding="utf-8")
bloc_r = re.search(rf"'{SLUG}': \[(.*?)\]", retraits, re.S)
CHAP = {"premiere/ondes-mecaniques"}
ok(bloc_r is not None and set(re.findall(r"'([^']+)'", bloc_r.group(1))) == CHAP, "retraits.mjs : le chapitre des ondes mécaniques n’est pas redirigé vers la page")
for ch_ in CHAP:
    ok(retraits.count(f"'{ch_}'") == 1, f"retraits.mjs : {ch_} cité plusieurs fois")
sans_maths = re.sub(r"\$[^$]+\$", "", re.sub(r"\$\$.+?\$\$", "", CORPS, flags=re.S))
ok("'" not in sans_maths, "apostrophes typographiques")
ok("'" not in json.dumps(INFO, ensure_ascii=False), "apostrophes typographiques (en-tête)")
ok("sweelco" not in TEXTE.lower() and "OPTITAB" not in TEXTE, "noms interdits")
ok(not re.search(r"\b(\d+) (?:chapitres|exercices corrigés en ligne)", TEXTE), "aucun chiffre du site écrit en dur")
for fichier in (ICI / "formulaire.md", ICI / "figures" / "figures.py", ICI / "verifier.py"):
    octets = fichier.read_bytes()
    ok(not any(c_ in octets for c_ in (b"\t", b"\x0c", b"\x08", b"\x07", b"\x0b", b"\r")), f"{fichier.name} : caractère de contrôle ou fin de ligne CRLF")
formules = re.findall(r"\$\$(.+?)\$\$", CORPS, re.S) + re.findall(r"\$([^$]+)\$", re.sub(r"\$\$.+?\$\$", " ", CORPS, flags=re.S))
ok(len(formules) >= 221, f"formules lues : {len(formules)}")
for f_ in formules:
    ok(not re.search(r"(?<![\\A-Za-z])(imes|frac|dfrac|times|div|approx|text|mathrm|qquad|quad|left|right|sqrt|longrightarrow|cdot|rho|max|textcolor)\b", f_),
       f"commande LaTeX sans antislash : {f_[:40]}")
    ok(f_.count("{") == f_.count("}") and len(re.findall(r"\\left(?![a-z])", f_)) == len(re.findall(r"\\right(?![a-z])", f_)),
       f"accolades ou parenthèses déséquilibrées : {f_[:40]}")
# unités : une grandeur physique n'est jamais écrite sans son unité dans un encadré « résultat »
UNITES_TXT = r"(?:m/s|km/h|mm|cm|m|µs|s|kHz|Hz|°C)"
AVEC_UNITE = {V1, TAU1, T2, F2, V2, LS2, LA2, T3, A3, L3, V3, DT3, P31, P32, T4US, F4 / 1000, LAM4 * 1000, VABR, VBAR, U4, U4 * F(36, 10), C4, US4, C25 - C4}
for k in sorted(CO):
    for r_ in boites(CO[k], "resultat"):
        for m in re.finditer(r"\$([^$]*\d[^$]*)\$(?!\s*" + UNITES_TXT + r"(?![\w]))", r_):
            nums_ = [t_[1][0] for t_ in jetons(m.group(1)) if t_[0] == "num"]
            ok(not nums_ or nums_[-1] not in AVEC_UNITE, f"Ex{k} : résultat sans unité ({m.group(1)})")
# contextes : pas déjà dans les pages liées, les autres pages de physique-chimie ni les chapitres d'ondes et de sons du site
CHANTIER = FRONT / "cours" / "format_v1" / "chantier"
chapitres = []
for dossier, num in (("premiere-pc", "494"), ("premiere-pc", "497"), ("seconde-pc", "511"), ("seconde-pc", "515"), ("3e-pc", "531"), ("4e-pc", "546"),
                     ("terminale-pc", "452")):
    d_ = next(CHANTIER.joinpath(dossier).glob(f"{num}_*"), None)
    ok(d_ is not None, f"chapitre {num} introuvable")
    if d_:
        chapitres += [p_.read_text(encoding="utf-8") for p_ in d_.glob("*.txt")]
ok(len(chapitres) >= 20, f"chapitres du site : cours, fiches et exercices lus ({len(chapitres)})")
ok(any("longueur d’onde" in c_ for c_ in chapitres) and any("célérité" in c_ for c_ in chapitres), "chapitres du site : ceux des ondes sont bien lus")
autres = [(FRONT / "contenu" / chemin / "formulaire.md").read_text(encoding="utf-8") for chemin in INFO["liees"]]
autres += [p_.read_text(encoding="utf-8") for p_ in (FRONT / "contenu" / "exercices-corriges-physique-chimie").glob("*/formulaire.md") if p_.parent.name != SLUG]
autres += [p_.read_text(encoding="utf-8") for p_ in (FRONT / "contenu" / "physique-chimie").glob("*/formulaire.md")]
for autre in autres + chapitres:
    autre = autre.replace(LIEN_BREVET, "")
    for propre in ("ressort-jouet", "camion vibreur", "camions vibreurs", "géophone", "géophones", "prospection géothermique", "piscine à vagues",
                   "machine à vagues", "anémomètre", "émetteurs-récepteurs", "club de sciences", "ruban rouge"):
        ok(not re.search(rf"(?<![\w]){re.escape(propre)}(?![\w])", autre, re.I), f"contexte déjà présent dans une page voisine ou un chapitre : {propre}")
for mot in ("ola", "corde", "orage", "tonnerre", "séisme", "houle", "bateau", "sonar", "tsunami", "Python", "cuve à ondes", "radar", "baleine", "hydrophone",
            "éléphant", "éléphants", "chauve-souris", "échographie", "dauphin", "stade", "haut-parleur", "micro", "microphone", "diapason", "guitare"):
    ok(not re.search(rf"(?<![\w-]){re.escape(mot)}(?![\w])", PLAT.replace(LIENS, ""), re.I), f"contexte repris d’un chapitre ou d’une page voisine : {mot}")
STATS_MIN = {'egalites': 55, 'arrondis': 6, 'unites': 3, 'symboles': 88}
ok(all(stats[k_] >= v_ for k_, v_ in STATS_MIN.items()), f"relations lues : {stats}")
print(f"{controles} contrôles ({stats['egalites']} égalités, {stats['arrondis']} arrondis, {stats['comparaisons']} comparaisons, "
      f"{stats['unites']} avec unités des deux côtés, {stats['symboles']} unités de grandeurs nommées, {stats['nommees']} relations entre grandeurs nommées, "
      f"{stats['puissances']} avec une puissance de 10 calculée), {len(erreurs)} erreur(s)")
for e_ in erreurs[:40]:
    print("  ✗", e_)
sys.exit(1 if erreurs else 0)
