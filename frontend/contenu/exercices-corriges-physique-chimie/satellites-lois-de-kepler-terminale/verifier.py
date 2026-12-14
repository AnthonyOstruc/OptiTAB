# -*- coding: utf-8 -*-
"""Vérification de la page « Satellites et lois de Kepler : exercices corrigés (Terminale) ».

    python -X utf8 contenu/exercices-corriges-physique-chimie/satellites-lois-de-kepler-terminale/verifier.py

1. Chaque relation entre grandeurs écrite dans la page, la FAQ, les textes des
   images et les schémas (« = », « ≈ », « < », « > » et « , soit ») est
   recalculée en fractions exactes, AVEC SES UNITÉS (N, N·m²/kg², kg, m, km,
   s, min, h, jour, m/s, km/s, km/h, m/s², s²/m³, m³, kg/m³) ; π vaut π. Une
   égalité doit être exacte, un « ≈ » l'arrondi au dernier chiffre écrit, une
   comparaison vraie. Une grandeur nommée en tête de chaîne (F, a, v, T, r, h,
   M, m, G, k, V, ρ et leurs indices) impose sa dimension.
2. Les données sont les mêmes dans les énoncés et dans figures.py, et
   vraies (Sentinel-2, satellites d'Uranus et Puck, orbite Molniya, sonde Dawn
   autour de Cérès) ; chaque énoncé, chaque étape, chaque résultat et chaque
   erreur fréquente est réécrit à partir des seules données ; chaque nombre
   écrit dans un exercice est une donnée, un résultat ou une conversion de
   cet exercice.
3. Les schémas sont fidèles : astres et orbites à l'échelle, forces,
   accélérations et vitesses depuis le satellite, dans la bonne direction et à
   l'échelle, tours d'une journée, points du graphique T² = f(r³), barres
   proportionnelles, ellipse de foyer le centre de la Terre, positions heure
   par heure tirées de l'équation de Kepler, aires balayées égales ; textes
   et descriptions des images exacts ; les images des énoncés ne donnent pas
   les réponses.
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
VIT2 = dim((LONG, 2), (DUREE, -2))                             # m²/s²
ACC = dim((LONG, 1), (DUREE, -2))                              # N/kg = m/s²
FORCE = dim((MASSE, 1), (LONG, 1), (DUREE, -2))                # N
SIG = dim((MASSE, -1), (LONG, 3), (DUREE, -2))                # N·m²/kg², constante de gravitation
K3L = dim((DUREE, 2), (LONG, -3))                              # s²/m³, quotient T²/r³
VOL = dim((LONG, 3),)                                          # m³
RHO = dim((MASSE, 1), (LONG, -3))                              # kg/m³
PI = F(Decimal("3.14159265358979323846264338327950288419716939937510"))
DEG = None                                                     # un angle en degrés : nombre sans dimension, converti en radians

UNITES = {"m": (F(1), LONG), "km": (F(1000), LONG), "s": (F(1), DUREE), "min": (F(60), DUREE), "h": (F(3600), DUREE),
          "jour": (F(86400), DUREE), "kg": (F(1), MASSE), "mpars": (F(1), VIT), "kmpars": (F(1000), VIT), "kmparh": (F(5, 18), VIT),
          "mpars2": (F(1), ACC), "N": (F(1), FORCE), "SIG": (F(1), SIG), "s2parm3": (F(1), K3L), "m3": (F(1), VOL), "kgparm3": (F(1), RHO)}
INDICES_U = str.maketrans("₀₁₂₃₄₅₆₇₈₉", "0123456789")
EXPOSANTS = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹⁻", "0123456789-")
FONCTIONS = ("cos", "sin", "tan", "abs")


def indices(s):
    """v_0 → v0 ; v_{0x} → v0x ; F_C → FC ; t_S → tS ; \\vec{F}_C → FC."""
    s = re.sub(r"\\vec\{([^{}]*)\}", r"\1", s)
    s = re.sub(r"_\{\\max\}", "max", s)
    s = re.sub(r"(?<=[A-Za-z])_\{(\d[a-z]?)\}", r"\1", s)
    s = re.sub(r"(?<=[A-Za-z])_(\d)", r"\1", s)
    s = re.sub(r"_\{\\(?:mathrm|text)\{([^{}]*)\}\}", lambda m: m.group(1).replace(" ", "").replace("/", "sur"), s)
    s = re.sub(r"_\{([A-Za-z/]+)\}", lambda m: m.group(1).replace("/", "sur"), s)
    return re.sub(r"(?<=[A-Za-z])_([A-Za-z])", r"\1", s)


def norm(s):
    """Texte (LaTeX ou Unicode) → suite de nombres, unités, fonctions, opérations et relations."""
    s = re.sub(r",\s*soit\s+environ\b", " ≈ ", s)              # « 4 m/s, soit 14,4 km/h » : une égalité
    s = re.sub(r",\s*soit\b", " = ", s)
    for u_, n_ in (("N·m²/kg²", "SIG"), ("s²/m³", "s2parm3"), ("kg/m³", "kgparm3"), ("m/s²", "mpars2"), ("m³", "m3"), ("\\rho", "rho"), ("ρ", "rho"),
                   ("\\pi", "PIVAL"), ("π", "PIVAL")):
        s = s.replace(u_, f" {n_} ")
    s = s.translate(INDICES_U)
    s = re.sub(r"\\\\\s*&?\s*\\q?quad", " ", s)                  # ligne suivante d'un même calcul (« \\ &\quad + … »)
    s = re.sub(r"\\\\\s*&\s*(?=[=<>]|\\approx|\\leq|\\geq|\\neq)", " ", s)   # « \\ &= … », « \\ &\approx … » : le calcul continue
    s = re.sub(r"\\(?:begin|end)\{aligned\}", " ", s).replace("&", " ").replace("\\\\", " ⏎ ")
    s = re.sub(r"\\q?quad\b", " ⏎ ", s)
    s = racines(s).replace("½", "((1)/(2))")
    s = indices(s)
    s = dfrac(s)
    for u_, n_ in (("km/h", "kmparh"), ("km/s", "kmpars"), ("m/s", "mpars")):
        s = s.replace(u_, f" {n_} ")
    s = re.sub(r"\\text\{\s*([^{}]*?)\s*\}", r" \1 ", s)
    s = s.replace("°", " deg ").replace("\\%", " /100 ").replace("%", " /100 ")
    for a, b in (("\\cos", " cos "), ("\\sin", " sin "), ("\\tan", " tan "), ("\\Delta", " Delta "), ("Δ", " Delta "), ("\\geq", "≥"),
                 ("′", "'")):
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
            elif mot == "PIVAL":
                res.append(("num", (PI, F(0), True, "π")))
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
        while voir() in (("op", "*"), ("op", "/")) or (pos[0] < len(toks) and (voir()[0] != "num" or voir()[1][3] == "π")
                                                      and operande(voir(), valeurs)):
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


SYMB_DIM = {**{v_: VIT for v_ in ("v", "vP", "vA", "v1", "v2")}, **{t_: DUREE for t_ in ("T", "T1", "T2")},
            **{r_: LONG for r_ in ("r", "r1", "r2", "rP", "rA", "RT", "RC", "R", "h", "h1", "h2")},
            **{m_: MASSE for m_ in ("M", "MT", "MU", "MC", "m")}, "F": FORCE, "G": SIG, "k": K3L, "V": VOL, "rho": RHO, "an": ACC, "at": ACC,
            "a": LONG}                 # a : accélération dans les exercices 1 et 4, demi-grand axe dans le rappel et l'exercice 3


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


def sens_de_a(k):
    """a : l'accélération dans les exercices 1 et 4, le demi-grand axe ailleurs."""
    SYMB_DIM["a"] = ACC if k in (1, 4) else LONG


for n_ligne, ligne in enumerate(une_ligne(CORPS).splitlines(), 1):
    if ligne.startswith("|"):
        continue
    if ligne.startswith("## Exercice "):
        sens_de_a(int(ligne.split()[2]))
    relations(ligne, f"page, ligne {n_ligne}")
sens_de_a(1)
for q_, r_ in INFO["faq"]:
    relations(r_, f"FAQ « {q_} »")
EXO_FIG = [1] * 5 + [2] * 5 + [3] * 5 + [4] * 5 + [0]       # exercice de chaque figure (0 : la carte)
for i_, f in enumerate(INFO["figures"]):
    sens_de_a(EXO_FIG[i_] if i_ < len(EXO_FIG) else 0)
    relations(f["alt"], f"texte de l’image {f['nom']}")
sens_de_a(0)
for champ in ("description", "chapo", "resume"):
    relations(INFO[champ], champ)
for i_, (nom, c_) in enumerate(code.items()):
    sens_de_a(EXO_FIG[i_] if i_ < len(EXO_FIG) else 0)
    for t_ in textes(c_):
        relations(t_, f"schéma {nom}")
sens_de_a(0)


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
pareil(RAPPEL[0] if RAPPEL else "", '- **Deuxième loi de Newton** : dans un référentiel galiléen, $\\sum \\vec{F} = m\\,\\vec{a}$. Pour un satellite de la Terre, on travaille dans le référentiel géocentrique ; on définit de même un référentiel lié au centre d’une autre planète.\n- **Force d’attraction gravitationnelle** : $F = G\\,\\dfrac{M\\,m}{r^2}$, dirigée vers le centre de l’astre attracteur de masse $M$, avec $r$ la distance entre les centres, en mètres, et $G = 6{,}67 \\times 10^{-11}$ N·m²/kg².\n- **Repère de Frenet** : au point où se trouve le satellite, $\\vec{u}_t$ est tangent à la trajectoire, dans le sens du mouvement, et $\\vec{u}_n$ est dirigé vers le centre de la courbe ; $\\vec{a} = \\dfrac{\\mathrm{d}v}{\\mathrm{d}t}\\,\\vec{u}_t + \\dfrac{v^2}{r}\\,\\vec{u}_n$.\n- **Satellite en orbite circulaire** : son mouvement est uniforme, de vitesse $v = \\sqrt{\\dfrac{G\\,M}{r}}$ et de période $T = \\dfrac{2\\pi\\,r}{v}$.\n- **Première loi de Kepler** : l’orbite est une ellipse dont le centre de l’astre attracteur occupe un foyer. Son demi-grand axe vaut $a = \\dfrac{r_P + r_A}{2}$, où $r_P$ et $r_A$ sont les distances au plus près et au plus loin ; un cercle est une ellipse de demi-grand axe $a = r$.\n- **Deuxième loi de Kepler, ou loi des aires** : le segment qui relie l’astre attracteur au satellite balaie des aires égales pendant des durées égales.\n- **Troisième loi de Kepler** : $\\dfrac{T^2}{a^3}$ a la même valeur pour tous les satellites d’un même astre. Pour une orbite circulaire, $\\dfrac{T^2}{r^3} = \\dfrac{4\\pi^2}{G\\,M}$.', "rappel du cours")
CONSEIL = boites(CORPS, "conseil")
ok(len(CONSEIL) == 1, "un seul encadré de conseils")
pareil(CONSEIL[0] if CONSEIL else "", '- Les exercices vont du **mouvement circulaire d’un satellite** aux **trois lois de Kepler** : le satellite Sentinel-2 autour de la Terre, les satellites d’Uranus, un satellite sur une orbite elliptique de type Molniya puis, pour finir, un exercice type bac sur la sonde Dawn autour de Cérès.\n- Cherchez chaque exercice **seul, au brouillon**, puis ouvrez la correction détaillée : elle donne la méthode, chaque étape, le résultat et l’erreur fréquente à éviter.\n- Mesurez toujours les distances **depuis le centre de l’astre** : le rayon de l’orbite est le rayon de l’astre plus l’altitude. Convertissez tout en unités du système international : les distances en mètres, les durées en secondes, les masses en kilogrammes.', "conseils de l’introduction")
for morceau in ("dans un référentiel galiléen, $\\sum \\vec{F} = m\\,\\vec{a}$", "on travaille dans le référentiel géocentrique",
                "$F = G\\,\\dfrac{M\\,m}{r^2}$, dirigée vers le centre de l’astre attracteur", "avec $r$ la distance entre les centres, en mètres",
                "$G = 6{,}67 \\times 10^{-11}$ N·m²/kg²", "$\\vec{u}_n$ est dirigé vers le centre de la courbe",
                "$\\vec{a} = \\dfrac{\\mathrm{d}v}{\\mathrm{d}t}\\,\\vec{u}_t + \\dfrac{v^2}{r}\\,\\vec{u}_n$",
                "son mouvement est uniforme, de vitesse $v = \\sqrt{\\dfrac{G\\,M}{r}}$ et de période $T = \\dfrac{2\\pi\\,r}{v}$",
                "l’orbite est une ellipse dont le centre de l’astre attracteur occupe un foyer", "$a = \\dfrac{r_P + r_A}{2}$",
                "un cercle est une ellipse de demi-grand axe $a = r$", "balaie des aires égales pendant des durées égales",
                "$\\dfrac{T^2}{a^3}$ a la même valeur pour tous les satellites d’un même astre", "$\\dfrac{T^2}{r^3} = \\dfrac{4\\pi^2}{G\\,M}$"):
    ok(morceau in (RAPPEL[0] if RAPPEL else ""), f"rappel : « {morceau[:50]} »")
for morceau in ("Mesurez toujours les distances **depuis le centre de l’astre**", "le rayon de l’orbite est le rayon de l’astre plus l’altitude",
                "les distances en mètres, les durées en secondes, les masses en kilogrammes",
                "la méthode, chaque étape, le résultat et l’erreur fréquente"):
    ok(morceau in (CONSEIL[0] if CONSEIL else ""), f"conseils : « {morceau} »")
SIGU = r"\$ N·m²/kg²"
G_, MT_, RT_ = F(FIG.G_N), F(FIG.M_T), F(FIG.R_T)
ok(G_ == F(667, 100) / 10 ** 11 and MT_ == F(597, 100) * 10 ** 24 and RT_ == 6370, "G = 6,67 × 10⁻¹¹ N·m²/kg², M_T = 5,97 × 10²⁴ kg, R_T = 6 370 km")
for k_ in (1, 2, 3, 4):
    ok(lire(k_, r"Données : \$G = " + NBS + SIGU, "G") == G_, f"Ex{k_} : G = 6,67 × 10⁻¹¹ N·m²/kg² dans l’énoncé")
for k_ in (1, 2, 3):
    ok(lire(k_, r"M_T = " + NBS + r"\$ kg", "masse de la Terre") == MT_, f"Ex{k_} : masse de la Terre dans l’énoncé")
for k_ in (1, 3):
    ok(lire(k_, r"R_T = " + NB + r"\$ km", "rayon de la Terre") == RT_, f"Ex{k_} : rayon de la Terre dans l’énoncé")
GM = G_ * MT_
GM4 = arr_sci(GM, 3)                                        # 3,982 × 10¹⁴, gardé avec quatre chiffres dans les calculs


def sur_meme_arrondi(approche, exact, d, quoi):
    ok(arr_sci(approche, d) == arr_sci(exact, d), f"{quoi} : même arrondi avec la valeur exacte ({float(approche):.6g} et {float(exact):.6g})")


# ---------------------------------------------------------------- Exercice 1 : le satellite Sentinel-2
M1 = lire(1, r"L’un d’eux, de masse \$m = " + NB + r"\$ kg, décrit une orbite circulaire", "masse du satellite")
H1 = lire(1, r"à l’altitude \$h = " + NB + r"\$ km\.", "altitude")
ok((M1, H1) == (FIG.EX1_M, FIG.EX1_H), "Ex1 : données ≠ figures.py")
ok("référentiel géocentrique, supposé galiléen" in EN[1] and "la seule force qui s’exerce sur lui est l’attraction de la Terre" in EN[1]
   and "Sentinel-2" in EN[1] and "Copernicus" in EN[1], "Ex1 : référentiel, seule force, Sentinel-2 et Copernicus")
R1 = RT_ + H1
R1M = R1 * 1000
F1 = GM4 * M1 / R1M ** 2
A1 = GM4 / R1M ** 2
V1 = rac(GM4 / R1M)
T1 = 2 * PI * R1M / arr_sci(V1, 2)                         # la page divise par la vitesse arrondie, 7,46 × 10³ m/s
NT1 = F(86400) / arr_sci(T1, 2)
T1X = 2 * PI * R1M / rac(GM / R1M)
sur_meme_arrondi(F1, GM * M1 / R1M ** 2, 2, "Ex1 Q1 : F")
sur_meme_arrondi(A1, GM / R1M ** 2, 2, "Ex1 Q2 : a")
sur_meme_arrondi(V1, rac(GM / R1M), 2, "Ex1 Q3 : v")
sur_meme_arrondi(T1, T1X, 2, "Ex1 Q4 : T")
ok(arr(NT1, 1) == arr(86400 / T1X, 1), "Ex1 Q4 : tours par jour, même arrondi avec la valeur exacte")
ok(R1 == FIG.EX1_R and abs(F(FIG.EX1_F) - GM * M1 / R1M ** 2) < F(1, 10 ** 9) and abs(F(FIG.EX1_A) - GM / R1M ** 2) < F(1, 10 ** 12)
   and abs(F(FIG.EX1_V) - rac(GM / R1M)) < F(1, 10 ** 6) and abs(F(FIG.EX1_T) - T1X) < F(1, 10 ** 5), "Ex1 : calculs de figures.py ≠ calculs refaits")
ok(arr(A1, 2) < arr(F(FIG.EX1_G0), 2) and F(98, 10) <= FIG.EX1_G0 <= F(99, 10), "Ex1 : l’accélération à l’altitude du satellite est plus faible qu’au sol (9,8 m/s²)")
MIN1 = arr_sci(T1, 2) / 60
ok(700 <= H1 <= 900 and 1000 <= M1 <= 1300 and 98 <= MIN1 <= 102 and arr(NT1, 1) == F(143, 10),
   "Ex1 : Sentinel-2 vraisemblable (786 km, 1 140 kg, environ 100 min, 14,3 tours par jour)")
ERR11 = GM4 * M1 / (H1 * 1000) ** 2
ERR12 = GM4 / R1 ** 2
ERR13 = rac(GM4 / R1)
ERR14 = 2 * PI * H1 * 1000 / arr_sci(V1, 2)
ok(80 < arr_sci(ERR11, 2) / arr_sci(F1, 2) < 90 and arr_sci(ERR12, 2) / arr(A1, 2) == 10 ** 6, "Ex1 : erreurs fréquentes, plus de quatre-vingts fois et un million de fois trop")
V.update(e1_m=fr(M1), e1_h=fr(H1), e1_g=sci(G_, 2), e1_mt=sci(MT_, 2), e1_rt=fr(RT_), e1_r=fr(R1), e1_rm=sci(R1M, 3), e1_gm=sci(GM, 3),
         e1_f=sci(F1, 2), e1_a=fr(A1, 2), e1_v=sci(V1, 2), e1_kmh=sci(arr_sci(V1, 2) * F(36, 10), 2), e1_t=sci(T1, 2), e1_min=fr(MIN1, -1),
         e1_n=fr(NT1, 1), e1_hm=sci(H1 * 1000, 2), e1_err1=sci(ERR11, 2), e1_err2=sci(ERR12, 2), e1_err3=sci(ERR13, 2),
         e1_err4=fr(ERR14, 0), e1_err4m=fr(ERR14 / 60, 0))

# ---------------------------------------------------------------- Exercice 2 : les satellites d'Uranus
LIGNES2 = re.findall(r"^\| (\w+) \| \$" + NB + r"\$ \| \$" + NB + r"\$ \|$", EN[2], re.M)
SAT2 = tuple((n_, F(r_.replace("{,}", ".")), F(t_.replace("{,}", "."))) for n_, r_, t_ in LIGNES2)
ok(SAT2 == tuple((n_, F(r_), F(t_)) for n_, r_, t_ in FIG.EX2_SAT) and [n_ for n_, _, _ in SAT2] == ["Miranda", "Ariel", "Umbriel", "Titania", "Obéron"],
   "Ex2 : tableau ≠ figures.py")
ok("| Satellite | Rayon de l’orbite (10³ km) | Période (jours) |" in EN[2], "Ex2 : en-tête du tableau, avec ses unités")
ok(all(a_[1] < b_[1] and a_[2] < b_[2] for a_, b_ in zip(SAT2, SAT2[1:])), "Ex2 : satellites rangés du plus proche au plus éloigné")
if len(SAT2) != 5:
    SAT2 = tuple((n_, F(i_ + 1), F(i_ + 1)) for i_, n_ in enumerate(("Miranda", "Ariel", "Umbriel", "Titania", "Obéron")))                   # tableau illisible : déjà signalé, la suite ne doit pas planter
JOUR = lire(2, r"\$1\$ jour \$= " + NB + r"\$ s", "durée d’un jour")
ok(JOUR == 86400, "Ex2 : un jour = 86 400 s")
ok("découverts par l’astronome William Herschel en $1787$" in EN[2] and "Le petit satellite Puck, découvert en $1985$" in EN[2],
   "Ex2 : Herschel (1787) et Puck (1985)")
QU = {n_: ((t_ * JOUR) ** 2 / (r_ * 10 ** 6) ** 3) for n_, r_, t_ in SAT2}
NOMS2 = [n_ for n_, _, _ in SAT2]
ok(len(QU) == 5 and max(QU.values()) / min(QU.values()) < F(1003, 1000), "Ex2 : T²/r³ égal à 0,3 % près pour les cinq satellites (troisième loi vérifiée)")
RM2, TM2 = SAT2[0][1] * 10 ** 6, SAT2[0][2] * JOUR
RO2, TO2 = SAT2[-1][1] * 10 ** 6, SAT2[-1][2] * JOUR
KM2 = arr_sci(TM2, 3) ** 2 / arr_sci(RM2, 3) ** 3
KO2 = arr_sci(TO2, 3) ** 2 / arr_sci(RO2, 3) ** 3
sur_meme_arrondi(KM2, TM2 ** 2 / RM2 ** 3, 2, "Ex2 Q1 : T²/r³ de Miranda")
sur_meme_arrondi(KO2, TO2 ** 2 / RO2 ** 3, 2, "Ex2 Q2 : T²/r³ d’Obéron")
K2 = arr_sci(KM2, 2)
ok(K2 == FIG.EX2_K and abs(arr_sci(KO2, 2) - K2) / K2 < F(2, 1000) and abs(QU["Obéron"] - QU["Miranda"]) / QU["Miranda"] < F(2, 1000),
   "Ex2 Q2 : moins de 0,2 % d’écart entre Miranda et Obéron ; k retenu = 6,80 × 10⁻¹⁵ s²/m³")
ok(arr_sci(K2, 1) == F(68, 10) / 10 ** 15 and FIG.KP2 == F(68, 100) and all(abs(q_ * 10 ** 14 - FIG.KP2) < F(2, 1000) for q_ in QU.values()),
   "Ex2 : pente du graphique, 6,8 × 10⁻¹⁵ s²/m³, et points sur la droite")
MU2 = 4 * PI ** 2 / (G_ * K2)
ok(abs(F(FIG.EX2_MU) - MU2) / MU2 < F(1, 10 ** 9), "Ex2 : masse d’Uranus de figures.py ≠ calcul refait")
sur_meme_arrondi(MU2, 4 * PI ** 2 / (G_ * QU["Miranda"]), 2, "Ex2 Q3 : M_U")
RAP2 = arr_sci(MU2, 2) / MT_
ok(arr(RAP2, 1) == arr(MU2 / MT_, 1) and abs(arr_sci(MU2, 2) - F(868, 100) * 10 ** 25) / (F(868, 100) * 10 ** 25) < F(1, 100),
   "Ex2 Q3 : 14,6 fois la Terre ; à moins de 1 % de la valeur admise, 8,68 × 10²⁵ kg")
RP2 = lire(2, r"orbite circulaire de rayon \$r = " + NB + r" \\times 10\^\{3\}\$ km\.", "rayon de l’orbite de Puck") * 1000 * 1000
ok(RP2 == FIG.EX2_RPUCK * 10 ** 6 and RP2 < RM2, "Ex2 : rayon de Puck ≠ figures.py, ou Puck plus loin que Miranda")
TP2 = rac(K2 * RP2 ** 3)
TPH2 = arr_sci(TP2, 2) / 3600
ok(arr(TPH2, 1) == arr(TP2 / 3600, 1) == arr(F(7618, 10000) * 24, 1) and abs(F(FIG.EX2_TPUCK) - TP2) < 1,
   "Ex2 Q4 : 18,3 h, comme la période mesurée de Puck (0,7618 jour)")
ERR21 = SAT2[0][2] ** 2 / arr_sci(RM2, 3) ** 3
ERR22A, ERR22B = arr_sci(TM2, 3) / arr_sci(RM2, 3), arr_sci(TO2, 3) / arr_sci(RO2, 3)
ERR23 = 4 * PI ** 2 * K2 / G_
ERR24 = rac(K2 * (RP2 / 1000) ** 3)
ok(arr_sci(ERR22B, 2) / arr_sci(ERR22A, 2) > 2, "Ex2 : T/r n’est pas constant (plus du double)")
V.update(**{f"e2_r{i_ + 1}": fr(r_, 1) for i_, (_, r_, _) in enumerate(SAT2)},
         **{f"e2_t{i_ + 1}": fr(t_, 3 if i_ < 4 else 2) for i_, (_, _, t_) in enumerate(SAT2)},
         e2_jour=fr(JOUR), e2_g=sci(G_, 2), e2_mt=sci(MT_, 2), e2_tm=sci(TM2, 3), e2_rmk=fr(SAT2[0][1], 1) + " \\times 10^{3}", e2_rm=sci(RM2, 3),
         e2_km=sci(KM2, 2), e2_to=sci(TO2, 3), e2_rok=fr(SAT2[-1][1], 1) + " \\times 10^{3}", e2_ro=sci(RO2, 3), e2_ko=sci(KO2, 2),
         e2_pente=sci(K2, 1), e2_mu=sci(MU2, 2), e2_rap=fr(RAP2, 1), e2_rpk=fr(RP2 / 10 ** 6, 2) + " \\times 10^{3}", e2_rp=sci(RP2, 3),
         e2_tp=sci(TP2, 2), e2_tph=fr(TPH2, 1), e2_err1=sci(ERR21, 2), e2_err2a=sci(ERR22A, 2), e2_err2b=sci(ERR22B, 2),
         e2_err3=sci(ERR23, 2), e2_rkm=fr(RP2 / 1000), e2_err4=fr(ERR24, 2))

# ---------------------------------------------------------------- Exercice 3 : l'orbite Molniya
HP3 = lire(3, r"passe au périgée P à \$" + NB + r"\$ km d’altitude", "altitude du périgée")
HA3 = lire(3, r"et à l’apogée A à \$" + NB + r"\$ km d’altitude ;", "altitude de l’apogée")
VP3 = lire(3, r"au périgée, la vitesse du satellite vaut \$v_P = " + NB + r"\$ km/s\.", "vitesse au périgée")
ok((HP3, HA3, VP3) == (FIG.EX3_HP, FIG.EX3_HA, FIG.EX3_VP), "Ex3 : données ≠ figures.py")
ok("l’apogée se trouve au-dessus de l’hémisphère Nord" in EN[3] and "orbite Molniya" in EN[3] and "référentiel géocentrique, supposé galiléen" in EN[3],
   "Ex3 : apogée au-dessus de l’hémisphère Nord, référentiel")
RP3, RA3 = RT_ + HP3, RT_ + HA3
A3 = (RP3 + RA3) / 2
A3M = A3 * 1000
T3 = 2 * PI * rac(A3M ** 3 / GM4)
T3X = 2 * PI * rac(A3M ** 3 / GM)
sur_meme_arrondi(T3, T3X, 2, "Ex3 Q2 : T")
T3H = arr_sci(T3, 2) / 3600
ok(arr(T3H, 1) == arr(T3X / 3600, 1) and abs(F(FIG.EX3_T) - T3X) < F(1, 10 ** 4) and (RP3, RA3, A3) == (FIG.EX3_RP, FIG.EX3_RA, FIG.EX3_A),
   "Ex3 : calculs de figures.py ≠ calculs refaits")
ok(11 <= T3H <= 13, "Ex3 : orbite Molniya vraisemblable, environ deux tours par jour")
VIS3 = rac(GM * (F(2) / (RP3 * 1000) - 1 / A3M)) / 1000
ok(abs(VIS3 - VP3) / VP3 < F(5, 1000), f"Ex3 : v_P donnée cohérente avec l’orbite (énergie, {float(VIS3):.3f} km/s)")
ERR31 = (HP3 + HA3) / 2
ERR32 = 2 * PI * rac(A3 ** 3 / GM4)
ERR33 = 2 * PI * A3 / arr_sci(T3, 2)
VA3 = VP3 * RP3 / RA3
RAP3 = RA3 / RP3
ok(arr(VP3 / arr(VA3, 2), 1) == arr(RAP3, 1) and abs(F(FIG.EX3_VA) - VA3) < F(1, 10 ** 9), "Ex3 Q4 : 6,6 fois moins vite, 6,6 fois plus loin")
ERR34 = VP3 * RA3 / RP3


def anomalie(t_s):
    """Anomalie excentrique à t_s secondes après le périgée (équation de Kepler, résolue ici à nouveau)."""
    e_ = float((A3 - RP3) / A3)
    m_ = 2 * math.pi * t_s / float(T3X)
    x_ = math.pi
    for _ in range(100):
        x_ -= (x_ - e_ * math.sin(x_) - m_) / (1 - e_ * math.cos(x_))
    return x_


E3 = float((A3 - RP3) / A3)
T_ENTREE = (math.pi / 2 - E3) / (2 * math.pi) * float(T3X) / 3600      # passage du petit axe, côté apogée
H_DEBUT, H_FIN = math.ceil(T_ENTREE), math.floor(float(T3X) / 3600 - T_ENTREE)
ok((H_DEBUT, H_FIN) == (2, 10) and float(T3X) / 3600 - 2 * T_ENTREE > 8, f"Ex3 Q3 : de 2 h à 10 h du côté de l’apogée, plus de 8 h ({T_ENTREE:.3f} h)")
V.update(e3_hp=fr(HP3), e3_ha=fr(HA3), e3_g=sci(G_, 2), e3_mt=sci(MT_, 2), e3_rt=fr(RT_), e3_vp=fr(VP3, 2), e3_rp=fr(RP3), e3_ra=fr(RA3),
         e3_a=fr(A3), e3_err1=fr(ERR31), e3_am=sci(A3M, 3), e3_gm=sci(GM, 3), e3_t=sci(T3, 2), e3_th=fr(T3H, 1),
         e3_err2=fr(ERR32, 2), e3_hd=fr(H_DEBUT), e3_hf=fr(H_FIN), e3_duree=fr(H_FIN - H_DEBUT), e3_tour=fr(T3H, 0), e3_err3=fr(ERR33, 2),
         e3_va=fr(VA3, 2), e3_rap=fr(RAP3, 1), e3_err4=fr(ERR34, 1))

# ---------------------------------------------------------------- Exercice 4 : la sonde Dawn autour de Cérès
RC4 = lire(4, r"une planète naine de rayon \$R_C = " + NB + r"\$ km", "rayon de Cérès")
H14 = lire(4, r"à l’altitude \$h_1 = " + NB + r"\$ km", "altitude de l’orbite 1")
T14 = lire(4, r"en \$T_1 = " + NB + r"\$ h par tour", "période sur l’orbite 1")
H24 = lire(4, r"circulaire et plus proche, à l’altitude \$h_2 = " + NB + r"\$ km\.", "altitude de l’orbite 2")
GL4 = lire(4, r"La glace d’eau a une masse volumique de \$" + NB + r"\$ kg/m³", "masse volumique de la glace")
RO4 = lire(4, r"a une masse volumique d’environ \$" + NB + r"\$ kg/m³\.", "masse volumique des roches")
ok((RC4, H14, T14, H24, GL4, RO4) == (FIG.EX4_RC, FIG.EX4_H1, FIG.EX4_T1, FIG.EX4_H2, FIG.EX4_GLACE, FIG.EX4_ROCHE), "Ex4 : données ≠ figures.py")
ok("En $2015$, la sonde spatiale Dawn de la NASA" in EN[4] and "référentiel lié au centre de Cérès, supposé galiléen" in EN[4]
   and "répartie avec une symétrie sphérique" in EN[4] and "$V = \\dfrac{4}{3}\\,\\pi\\,R^3$" in EN[4], "Ex4 : Dawn (2015), référentiel, symétrie sphérique, volume d’une boule")
R14, R24 = RC4 + H14, RC4 + H24
R1M4, T1S4 = R14 * 1000, T14 * 3600
MC4 = 4 * PI ** 2 * R1M4 ** 3 / (G_ * T1S4 ** 2)
ok(abs(F(FIG.EX4_MC) - MC4) / MC4 < F(1, 10 ** 9) and (R14, R24) == (FIG.EX4_R1, FIG.EX4_R2), "Ex4 : calculs de figures.py ≠ calculs refaits")
RCM4 = RC4 * 1000
VOL4 = F(4, 3) * PI * RCM4 ** 3
RHO4 = arr_sci(MC4, 2) / arr_sci(VOL4, 2)
sur_meme_arrondi(RHO4, MC4 / VOL4, 2, "Ex4 Q3 : ρ")
ok(GL4 < arr_sci(RHO4, 2) < RO4 and abs(F(FIG.EX4_RHO) - MC4 / VOL4) < F(1, 10 ** 6), "Ex4 Q3 : Cérès entre la glace et les roches")
ok(abs(arr_sci(MC4, 2) - F(938, 100) * 10 ** 20) / (F(938, 100) * 10 ** 20) < F(3, 100) and F(2, 1) * 10 ** 3 < arr_sci(RHO4, 2) < F(23, 10) * 10 ** 3,
   "Ex4 : masse (9,38 × 10²⁰ kg) et masse volumique (2,16 × 10³ kg/m³) de Cérès vraisemblables")
T24 = T14 * rac((R24 / R14) ** 3)
V24 = 2 * PI * R24 * 1000 / (arr(T24, 2) * 3600)
V14 = 2 * PI * R1M4 / T1S4
sur_meme_arrondi(V24, 2 * PI * R24 * 1000 / (T24 * 3600), 2, "Ex4 Q4 : v₂")
ok(abs(F(FIG.EX4_T2) - T24) < F(1, 10 ** 6) and abs(F(FIG.EX4_V1) - V14) < F(1, 10 ** 6) and abs(F(FIG.EX4_V2) - 2 * PI * R24 * 1000 / (T24 * 3600)) < F(1, 10 ** 5),
   "Ex4 : période et vitesses de figures.py ≠ calculs refaits")
ok(arr(V24, 0) > arr(V14, 0) and T24 < T14 and 5 <= T24 <= 6 and arr(V14, 0) == arr(rac(G_ * MC4 / R1M4), 0),
   "Ex4 Q4 : plus proche, plus rapide et plus courte ; v₁ = √(G M_C / r₁) aussi")
ERR42 = 4 * PI ** 2 * R1M4 ** 3 / (G_ * T14 ** 2)
ERR43 = arr_sci(MC4, 2) / (PI * RCM4 ** 3)
ERR44 = T14 * rac((H24 / H14) ** 3)
ok(GL4 < RO4 < arr_sci(ERR43, 2) * F(12, 10), "Ex4 : l’erreur fréquente donne une valeur proche de celle des roches")
V.update(e4_rc=fr(RC4), e4_h1=fr(H14), e4_t1=fr(T14, 1), e4_h2=fr(H24), e4_glace=fr(GL4), e4_roche=fr(RO4), e4_g=sci(G_, 2), e4_r1=fr(R14),
         e4_r1m=sci(R1M4, 3), e4_h=fr(3600), e4_t1s=sci(T1S4, 2), e4_mc=sci(MC4, 2), e4_err2=sci(ERR42, 2), e4_rcm=sci(RCM4, 2), e4_vol=sci(VOL4, 2),
         e4_rho=sci(RHO4, 2), e4_err3=sci(ERR43, 2), e4_r2=fr(R24), e4_t2=fr(T24, 2), e4_r2m=sci(R24 * 1000, 2), e4_v2=fr(V24, 0), e4_v1=fr(V14, 0),
         e4_err4=fr(ERR44, 2))
# ---------------------------------------------------------------- Textes des exercices, réécrits à partir des seules données
# (chaque «clé» est une valeur recalculée dans specifique_b.py)
pareil(contexte(1), T(r"""Les satellites Sentinel-2 photographient les terres émergées pour Copernicus, le programme européen d’observation de la Terre. L’un d’eux, de masse $m = «e1_m»$ kg, décrit une orbite circulaire de centre O, le centre de la Terre, à l’altitude $h = «e1_h»$ km. On étudie son mouvement dans le référentiel géocentrique, supposé galiléen ; la seule force qui s’exerce sur lui est l’attraction de la Terre.

[IMAGE_1]

Données : $G = «e1_g»$ N·m²/kg² ; masse de la Terre $M_T = «e1_mt»$ kg ; rayon de la Terre $R_T = «e1_rt»$ km."""), "Ex1 : énoncé")
pareil(posees(1), [T(r"""1. Donner la direction et le sens de la force exercée par la Terre sur le satellite, puis calculer sa valeur."""),
                   T(r"""2. En appliquant la deuxième loi de Newton, calculer l’accélération du satellite. Montrer, dans le repère de Frenet, que son mouvement est uniforme."""),
                   T(r"""3. Établir l’expression de la vitesse du satellite, puis la calculer."""),
                   T(r"""4. Calculer la période de révolution du satellite. Combien de tours fait-il en une journée ?""")], "Ex1 : questions")
pareil(etapes(1, 1), [T(r"""La distance au centre est le rayon de la Terre plus l’altitude :
$$
\begin{aligned}
r &= R_T + h = «e1_rt» + «e1_h» \\
&= «e1_r»\ \text{km} = «e1_rm»\ \text{m}
\end{aligned}
$$"""),
                      T(r"""Ce produit revient dans tout l’exercice ; on le calcule une fois, en gardant quatre chiffres :
$$
\begin{aligned}
G\,M_T &= «e1_g» \times «e1_mt» \\
&\approx «e1_gm»
\end{aligned}
$$
en unités du système international."""),
                      T(r"""$$
\begin{aligned}
F &= \dfrac{«e1_gm» \times «e1_m»}{(«e1_rm»)^2} \\
&\approx «e1_f»\ \text{N}
\end{aligned}
$$""")], "Ex1 Q1 : étapes")
pareil(resultat(1, 1), T(r"""La force exercée par la Terre sur le satellite est dirigée vers le centre O de la Terre et vaut $F \approx «e1_f»$ N."""), "Ex1 Q1 : résultat")
pareil(erreur(1, 1), T(r"""Prendre l’altitude à la place du rayon de l’orbite : $\dfrac{«e1_gm» \times «e1_m»}{(«e1_hm»)^2} \approx «e1_err1»$ N, plus de quatre-vingts fois trop. La distance $r$ se mesure depuis le centre de la Terre."""), "Ex1 Q1 : erreur fréquente")
pareil(etapes(1, 2), [T(r"""La masse du satellite se simplifie :
$$
\begin{aligned}
a &= \dfrac{«e1_gm»}{(«e1_rm»)^2} \\
&\approx «e1_a»\ \text{m/s²}
\end{aligned}
$$"""),
                      T(r"""L’accélération est dirigée vers le centre O, selon $\vec{u}_n$ : sa composante tangentielle est nulle, $\dfrac{\mathrm{d}v}{\mathrm{d}t} = 0$. La valeur de la vitesse ne varie donc pas : le mouvement circulaire est uniforme.""")], "Ex1 Q2 : étapes")
pareil(resultat(1, 2), T(r"""L’accélération du satellite vaut $a \approx «e1_a»$ m/s² ; elle est dirigée vers le centre de la Terre et ne dépend pas de la masse du satellite. Sa composante tangentielle est nulle : le mouvement est circulaire et uniforme. Les objets à bord flottent parce qu’ils tombent avec la même accélération que le satellite, pas parce que la Terre ne les attire plus."""), "Ex1 Q2 : résultat")
pareil(erreur(1, 2), T(r"""Laisser $r$ en kilomètres : $\dfrac{«e1_gm»}{7\,156^2} \approx «e1_err2»$ m/s², un million de fois trop. Dans $\dfrac{G\,M_T}{r^2}$, la distance est en mètres."""), "Ex1 Q2 : erreur fréquente")
pareil(etapes(1, 3), [T(r"""On multiplie les deux membres par $r$ : $v^2 = \dfrac{G\,M_T}{r}$, donc $v = \sqrt{\dfrac{G\,M_T}{r}}$."""),
                      T(r"""$$
\begin{aligned}
v &= \sqrt{\dfrac{«e1_gm»}{«e1_rm»}} \\
&\approx «e1_v»\ \text{m/s}
\end{aligned}
$$""")], "Ex1 Q3 : étapes")
pareil(resultat(1, 3), T(r"""$v = \sqrt{\dfrac{G\,M_T}{r}} \approx «e1_v»$ m/s, soit environ $«e1_kmh»$ km/h. Cette vitesse ne dépend pas de la masse du satellite, seulement de la masse de la Terre et du rayon de l’orbite."""), "Ex1 Q3 : résultat")
pareil(erreur(1, 3), T(r"""Laisser $r$ en kilomètres conduit à une vitesse absurde :
$$
\sqrt{\dfrac{«e1_gm»}{7\,156}} \approx «e1_err3»\ \text{m/s}
$$
Dans la formule, la distance est en mètres."""), "Ex1 Q3 : erreur fréquente")
pareil(etapes(1, 4), [T(r"""$$
\begin{aligned}
T &= \dfrac{2\pi \times «e1_rm»}{«e1_v»} \\
&\approx «e1_t»\ \text{s}
\end{aligned}
$$"""),
                      T(r"""$$
\dfrac{86\,400}{«e1_t»} \approx «e1_n»
$$""")], "Ex1 Q4 : étapes")
pareil(resultat(1, 4), T(r"""La période de révolution vaut $T \approx «e1_t»$ s, soit environ $«e1_min»$ min, et le satellite fait environ $«e1_n»$ tours par jour. La Terre tourne sous son orbite : il survole ainsi, jour après jour, toutes les régions du globe."""), "Ex1 Q4 : résultat")
pareil(erreur(1, 4), T(r"""Utiliser l’altitude à la place du rayon : $\dfrac{2\pi \times «e1_hm»}{«e1_v»} \approx «e1_err4»$ s, à peine $«e1_err4m»$ min. Le satellite tourne autour du centre de la Terre, sur un cercle de rayon $r = R_T + h$."""), "Ex1 Q4 : erreur fréquente")
pareil(contexte(2), T(r"""Uranus est accompagnée de cinq gros satellites naturels, dont Titania et Obéron, découverts par l’astronome William Herschel en $1787$. Leurs orbites sont pratiquement des cercles centrés sur Uranus ; le tableau donne leur rayon $r$ et leur période de révolution $T$.

| Satellite | Rayon de l’orbite (10³ km) | Période (jours) |
|---|---|---|
| Miranda | $«e2_r1»$ | $«e2_t1»$ |
| Ariel | $«e2_r2»$ | $«e2_t2»$ |
| Umbriel | $«e2_r3»$ | $«e2_t3»$ |
| Titania | $«e2_r4»$ | $«e2_t4»$ |
| Obéron | $«e2_r5»$ | $«e2_t5»$ |

[IMAGE_6]

Données : $G = «e2_g»$ N·m²/kg² ; $1$ jour $= «e2_jour»$ s ; masse de la Terre $M_T = «e2_mt»$ kg ; pour un satellite en orbite circulaire de rayon $r$ autour d’un astre de masse $M$, $\dfrac{T^2}{r^3} = \dfrac{4\pi^2}{G\,M}$."""), "Ex2 : énoncé")
pareil(posees(2), [T(r"""1. Énoncer la troisième loi de Kepler. Calculer $\dfrac{T^2}{r^3}$ pour Miranda, en unités du système international."""),
                   T(r"""2. Faire le même calcul pour Obéron. La troisième loi de Kepler est-elle vérifiée ? Comment le montrer avec les cinq satellites ?"""),
                   T(r"""3. En déduire la masse d’Uranus."""),
                   T(r"""4. Le petit satellite Puck, découvert en $1985$, tourne autour d’Uranus sur une orbite circulaire de rayon $r = «e2_rpk»$ km. Prévoir sa période de révolution, en heures.""")], "Ex2 : questions")
pareil(etapes(2, 1), [T(r"""$$
\begin{aligned}
T &= «e2_t1» \times «e2_jour» \approx «e2_tm»\ \text{s} \\
r &= «e2_rmk»\ \text{km} = «e2_rm»\ \text{m}
\end{aligned}
$$"""),
                      T(r"""$$
\begin{aligned}
\dfrac{T^2}{r^3} &= \dfrac{(«e2_tm»)^2}{(«e2_rm»)^3} \\
&\approx «e2_km»\ \text{s²/m³}
\end{aligned}
$$""")], "Ex2 Q1 : étapes")
pareil(resultat(2, 1), T(r"""Troisième loi de Kepler : le carré de la période divisé par le cube du demi-grand axe de l’orbite, ici son rayon, a la même valeur pour tous les satellites d’un même astre. Pour Miranda, $\dfrac{T^2}{r^3} \approx «e2_km»$ s²/m³."""), "Ex2 Q1 : résultat")
pareil(erreur(2, 1), T(r"""Garder la période en jours : $\dfrac{1{,}413^2}{(«e2_rm»)^3} \approx «e2_err1»$, un nombre qui changerait avec l’unité choisie. On convertit en secondes et en mètres avant de comparer."""), "Ex2 Q1 : erreur fréquente")
pareil(etapes(2, 2), [T(r"""$$
\begin{aligned}
T &= «e2_t5» \times «e2_jour» \approx «e2_to»\ \text{s} \\
r &= «e2_rok»\ \text{km} = «e2_ro»\ \text{m}
\end{aligned}
$$
donc
$$
\begin{aligned}
\dfrac{T^2}{r^3} &= \dfrac{(«e2_to»)^2}{(«e2_ro»)^3} \\
&\approx «e2_ko»\ \text{s²/m³}
\end{aligned}
$$"""),
                      T(r"""Les points de coordonnées $(r^3\,;\,T^2)$ des cinq satellites sont alignés sur une droite qui passe par l’origine, de coefficient directeur environ $«e2_pente»$ s²/m³ : $T^2$ est proportionnel à $r^3$.""")], "Ex2 Q2 : étapes")
pareil(resultat(2, 2), T(r"""Pour Obéron, $\dfrac{T^2}{r^3} \approx «e2_ko»$ s²/m³ : les deux valeurs diffèrent de moins de $0{,}2$ %, et la troisième loi de Kepler est vérifiée. Le graphique de $T^2$ en fonction de $r^3$ le montre pour les cinq satellites."""), "Ex2 Q2 : résultat")
pareil(erreur(2, 2), T(r"""Comparer $\dfrac{T}{r}$ au lieu de $\dfrac{T^2}{r^3}$ : $\dfrac{«e2_tm»}{«e2_rm»} \approx «e2_err2a»$ pour Miranda et $\dfrac{«e2_to»}{«e2_ro»} \approx «e2_err2b»$ pour Obéron. Ce quotient n’est pas constant : c’est $T^2$ qui est proportionnel à $r^3$."""), "Ex2 Q2 : erreur fréquente")
pareil(etapes(2, 3), [T(r"""On multiplie les deux membres par $M_U$, puis on divise par $k$ : $M_U = \dfrac{4\pi^2}{G\,k}$."""),
                      T(r"""$$
\begin{aligned}
M_U &= \dfrac{4\pi^2}{«e2_g» \times «e2_km»} \\
&\approx «e2_mu»\ \text{kg}
\end{aligned}
$$""")], "Ex2 Q3 : étapes")
pareil(resultat(2, 3), T(r"""La masse d’Uranus vaut $M_U \approx «e2_mu»$ kg, environ $«e2_rap»$ fois la masse de la Terre. La valeur admise aujourd’hui, $8{,}68 \times 10^{25}$ kg, est très proche."""), "Ex2 Q3 : résultat")
pareil(erreur(2, 3), T(r"""Placer $k$ au numérateur donne la masse d’un petit caillou :
$$
\begin{aligned}
M_U &= \dfrac{4\pi^2 \times «e2_km»}{G} \\
&\approx «e2_err3»\ \text{kg}
\end{aligned}
$$
Dans $M_U = \dfrac{4\pi^2}{G\,k}$, le quotient $k$ est au dénominateur."""), "Ex2 Q3 : erreur fréquente")
pareil(etapes(2, 4), [T(r"""$r = «e2_rpk»$ km $= «e2_rp»$ m."""),
                      T(r"""$$
\begin{aligned}
T &= \sqrt{«e2_km» \times («e2_rp»)^3} \\
&\approx «e2_tp»\ \text{s}
\end{aligned}
$$
En heures, $\dfrac{«e2_tp»}{3\,600} \approx «e2_tph»$ h.""")], "Ex2 Q4 : étapes")
pareil(resultat(2, 4), T(r"""Puck fait le tour d’Uranus en $T \approx «e2_tph»$ h. Plus proche d’Uranus que Miranda, il a une période plus courte. Les mesures donnent $0{,}7618$ jour, soit environ $«e2_tph»$ h : la prévision est excellente."""), "Ex2 Q4 : résultat")
pareil(erreur(2, 4), T(r"""Laisser $r$ en kilomètres conduit à une période absurde :
$$
T = \sqrt{«e2_km» \times «e2_rkm»^3} \approx «e2_err4»\ \text{s}
$$
Le quotient $k$ a été calculé avec des mètres et des secondes : il faut garder ces unités."""), "Ex2 Q4 : erreur fréquente")
pareil(contexte(3), T(r"""Pour desservir les régions proches du pôle Nord, que les satellites placés au-dessus de l’équateur voient très bas sur l’horizon, des satellites de télécommunication décrivent une orbite très allongée, dite orbite Molniya. L’un d’eux passe au périgée P à $«e3_hp»$ km d’altitude et à l’apogée A à $«e3_ha»$ km d’altitude ; l’apogée se trouve au-dessus de l’hémisphère Nord. On étudie son mouvement dans le référentiel géocentrique, supposé galiléen.

[IMAGE_11]

Données : $G = «e3_g»$ N·m²/kg² ; $M_T = «e3_mt»$ kg ; $R_T = «e3_rt»$ km ; pour un satellite de la Terre, $\dfrac{T^«e3_hd»}{a^3} = \dfrac{4\pi^«e3_hd»}{G\,M_T}$, où $a$ est le demi-grand axe de l’orbite ; au périgée, la vitesse du satellite vaut $v_P = «e3_vp»$ km/s."""), "Ex3 : énoncé")
pareil(posees(3), [T(r"""1. D’après la première loi de Kepler, quelle est la forme de l’orbite et où se trouve le centre de la Terre ? Calculer les distances $r_P$ et $r_A$ du satellite au centre de la Terre, au périgée et à l’apogée, puis le demi-grand axe $a$ de l’orbite."""),
                   T(r"""2. Calculer la période de révolution du satellite."""),
                   T(r"""3. Énoncer la deuxième loi de Kepler. En quel point le satellite va-t-il le plus vite ? Le plus lentement ? Pourquoi place-t-on l’apogée au-dessus des régions à desservir ?"""),
                   T(r"""4. Au périgée et à l’apogée, la vitesse est perpendiculaire au segment qui relie le satellite au centre de la Terre, et la loi des aires donne $r_P\,v_P = r_A\,v_A$. Calculer la vitesse $v_A$ du satellite à l’apogée.""")], "Ex3 : questions")
pareil(etapes(3, 1), [T(r"""$$
\begin{aligned}
r_P &= «e3_rt» + «e3_hp» = «e3_rp»\ \text{km} \\
r_A &= «e3_rt» + «e3_ha» = «e3_ra»\ \text{km}
\end{aligned}
$$"""),
                      T(r"""$$
\begin{aligned}
a &= \dfrac{r_P + r_A}{«e3_hd»} = \dfrac{6\,970 + «e3_ra»}{«e3_hd»} \\
&= «e3_a»\ \text{km}
\end{aligned}
$$""")], "Ex3 Q1 : étapes")
pareil(resultat(3, 1), T(r"""L’orbite est une ellipse dont le centre O de la Terre occupe un foyer. Au périgée, $r_P = «e3_rp»$ km ; à l’apogée, $r_A = «e3_ra»$ km ; le demi-grand axe vaut $a = «e3_a»$ km."""), "Ex3 Q1 : résultat")
pareil(erreur(3, 1), T(r"""Oublier le rayon de la Terre : $\dfrac{600 + «e3_ha»}{«e3_hd»} = «e3_err1»$ km. Les altitudes se comptent depuis le sol, les distances des lois de Kepler depuis le centre de la Terre."""), "Ex3 Q1 : erreur fréquente")
pareil(etapes(3, 2), [T(r"""$a = «e3_a»$ km $= «e3_am»$ m et
$$
\begin{aligned}
G\,M_T &= «e3_g» \times «e3_mt» \\
&\approx «e3_gm»
\end{aligned}
$$
en unités du système international."""),
                      T(r"""$$
\begin{aligned}
T &= «e3_hd»\pi\,\sqrt{\dfrac{(«e3_am»)^3}{«e3_gm»}} \\
&\approx «e3_t»\ \text{s}
\end{aligned}
$$
En heures, $\dfrac{«e3_t»}{3\,«e3_hp»} \approx «e3_th»$ h.""")], "Ex3 Q2 : étapes")
pareil(resultat(3, 2), T(r"""La période de révolution vaut $T \approx «e3_t»$ s, soit environ $«e3_th»$ h : le satellite fait deux tours par jour. Une orbite circulaire de rayon $a$ aurait la même période."""), "Ex3 Q2 : résultat")
pareil(erreur(3, 2), T(r"""Prendre $a$ en kilomètres : $«e3_hd»\pi\,\sqrt{\dfrac{26\,520^3}{«e3_gm»}} \approx «e3_err2»$ s, une période absurde. Dans la troisième loi, les distances sont en mètres."""), "Ex3 Q2 : erreur fréquente")
pareil(etapes(3, 3), [T(r"""Le satellite va le plus vite au périgée P, le point le plus proche de la Terre, et le plus lentement à l’apogée A, le plus éloigné."""),
                      T(r"""Le schéma ci-dessous marque les positions du satellite toutes les heures, obtenues avec la loi des aires : de $«e3_hd»$ h à $«e3_hf»$ h, il est dans la moitié de l’orbite du côté de l’apogée. Il y passe plus de $«e3_duree»$ h sur un tour d’environ $«e3_tour»$ h.""")], "Ex3 Q3 : étapes")
pareil(resultat(3, 3), T(r"""Le satellite va le plus vite au périgée et le plus lentement à l’apogée. Il passe plus de $«e3_duree»$ h par tour du côté de l’apogée : placé au-dessus des régions à desservir, il y reste longtemps haut dans le ciel, facile à viser avec une antenne."""), "Ex3 Q3 : résultat")
pareil(erreur(3, 3), T(r"""Croire que la vitesse est la même partout, égale à $\dfrac{2\pi \times «e3_a»}{«e3_t»} \approx «e3_err3»$ km/s : ce serait le cas sur un cercle. Sur une ellipse, la vitesse varie, et c’est l’aire balayée en une heure qui reste la même."""), "Ex3 Q3 : erreur fréquente")
pareil(etapes(3, 4), [T(r"""On divise les deux membres par $r_A$ : $v_A = v_P \times \dfrac{r_P}{r_A}$."""),
                      T(r"""$$
v_A = «e3_vp» \times \dfrac{6\,970}{46\,070} \approx «e3_va»\ \text{km/s}
$$""")], "Ex3 Q4 : étapes")
pareil(resultat(3, 4), T(r"""À l’apogée, $v_A \approx «e3_va»$ km/s : le satellite y va environ $«e3_rap»$ fois moins vite qu’au périgée, parce qu’il est $«e3_rap»$ fois plus loin du centre de la Terre."""), "Ex3 Q4 : résultat")
pareil(erreur(3, 4), T(r"""Inverser le quotient : $«e3_vp» \times \dfrac{46\,070}{6\,970} \approx «e3_err4»$ km/s, plus vite qu’au périgée, ce qui contredit la loi des aires. Loin de la Terre, le satellite va moins vite."""), "Ex3 Q4 : erreur fréquente")
pareil(contexte(4), T(r"""**Document 1 : la sonde Dawn**

Cérès, une planète naine de rayon $R_C = «e4_rc»$ km, est le plus gros corps de la ceinture d’astéroïdes. En $2015$, la sonde spatiale Dawn de la NASA s’est placée en orbite autour d’elle pour l’étudier. Elle a d’abord décrit l’orbite 1, circulaire, à l’altitude $h_1 = «e4_h1»$ km, en $T_1 = «e4_t1»$ h par tour, puis elle est descendue sur l’orbite 2, circulaire et plus proche, à l’altitude $h_2 = «e4_h2»$ km.

[IMAGE_16]

**Document 2 : des masses volumiques**

La glace d’eau a une masse volumique de $«e4_glace»$ kg/m³ ; une roche silicatée compacte, comme celles du manteau terrestre, a une masse volumique d’environ $«e4_roche»$ kg/m³.

Données : $G = «e4_g»$ N·m²/kg² ; volume d’une boule de rayon $R$ : $V = \dfrac{4}{3}\,\pi\,R^3$. On étudie le mouvement de la sonde, de masse $m$, dans un référentiel lié au centre de Cérès, supposé galiléen ; la seule force qui s’exerce sur elle est l’attraction de Cérès, de masse $M_C$, répartie avec une symétrie sphérique."""), "Ex4 : énoncé")
pareil(posees(4), [T(r"""1. En appliquant la deuxième loi de Newton dans le repère de Frenet, montrer que le mouvement de la sonde sur une orbite circulaire de rayon $r$ est uniforme et que sa vitesse vaut $v = \sqrt{\dfrac{G\,M_C}{r}}$."""),
                   T(r"""2. Établir la troisième loi de Kepler, $\dfrac{T^2}{r^3} = \dfrac{4\pi^2}{G\,M_C}$, puis calculer la masse de Cérès à partir de l’orbite 1."""),
                   T(r"""3. Calculer la masse volumique moyenne de Cérès. Que peut-on en déduire sur sa composition ?"""),
                   T(r"""4. Calculer la période de révolution $T_2$ et la vitesse $v_2$ de la sonde sur l’orbite 2. Comparer à l’orbite 1.""")], "Ex4 : questions")
pareil(etapes(4, 1), [T(r"""La force n’a pas de composante selon $\vec{u}_t$ : $\dfrac{\mathrm{d}v}{\mathrm{d}t} = 0$. La valeur de la vitesse est constante : le mouvement est uniforme."""),
                      T(r"""Selon $\vec{u}_n$ : $m\,\dfrac{v^2}{r} = G\,\dfrac{M_C\,m}{r^2}$. On simplifie par $m$ et on multiplie par $r$ : $v^2 = \dfrac{G\,M_C}{r}$, donc $v = \sqrt{\dfrac{G\,M_C}{r}}$.""")], "Ex4 Q1 : étapes")
pareil(resultat(4, 1), T(r"""Le mouvement circulaire de la sonde est uniforme et sa vitesse vaut $v = \sqrt{\dfrac{G\,M_C}{r}}$ : elle ne dépend pas de la masse de la sonde."""), "Ex4 Q1 : résultat")
pareil(erreur(4, 1), T(r"""Écrire $a_n = \dfrac{v}{r}$ au lieu de $a_n = \dfrac{v^2}{r}$ : on trouverait $v = \dfrac{G\,M_C}{r}$, une expression qui n’a même pas l’unité d’une vitesse."""), "Ex4 Q1 : erreur fréquente")
pareil(etapes(4, 2), [T(r"""$T^2 = \dfrac{4\pi^2\,r^2}{v^2} = \dfrac{4\pi^2\,r^3}{G\,M_C}$, donc $\dfrac{T^2}{r^3} = \dfrac{4\pi^2}{G\,M_C}$."""),
                      T(r"""$$
\begin{aligned}
r_1 &= «e4_rc» + «e4_h1» = «e4_r1»\ \text{km} \\
&= «e4_r1m»\ \text{m} \\
T_1 &= «e4_t1» \times «e4_h» = «e4_t1s»\ \text{s}
\end{aligned}
$$"""),
                      T(r"""$$
\begin{aligned}
M_C &= \dfrac{4\pi^2\,r_1^3}{G\,T_1^2} \\
&= \dfrac{4\pi^2 \times («e4_r1m»)^3}{«e4_g» \times («e4_t1s»)^2} \\
&\approx «e4_mc»\ \text{kg}
\end{aligned}
$$""")], "Ex4 Q2 : étapes")
pareil(resultat(4, 2), T(r"""$\dfrac{T^2}{r^3} = \dfrac{4\pi^2}{G\,M_C}$ : c’est la troisième loi de Kepler, établie pour une orbite circulaire. La masse de Cérès vaut $M_C \approx «e4_mc»$ kg."""), "Ex4 Q2 : résultat")
pareil(erreur(4, 2), T(r"""Laisser la période en heures donne une masse absurde pour un astre de $«e4_rc»$ km de rayon :
$$
\begin{aligned}
M_C &= \dfrac{4\pi^2 \times («e4_r1m»)^3}{«e4_g» \times «e4_t1»^2} \\
&\approx «e4_err2»\ \text{kg}
\end{aligned}
$$
La période doit être en secondes."""), "Ex4 Q2 : erreur fréquente")
pareil(etapes(4, 3), [T(r"""$R_C = «e4_rc»$ km $= «e4_rcm»$ m, donc
$$
\begin{aligned}
V &= \dfrac{4}{3}\,\pi \times («e4_rcm»)^3 \\
&\approx «e4_vol»\ \text{m³}
\end{aligned}
$$"""),
                      T(r"""$$
\rho = \dfrac{«e4_mc»}{«e4_vol»} \approx «e4_rho»\ \text{kg/m³}
$$""")], "Ex4 Q3 : étapes")
pareil(resultat(4, 3), T(r"""La masse volumique moyenne de Cérès vaut $\rho \approx «e4_rho»$ kg/m³, entre celle de la glace, $«e4_glace»$ kg/m³, et celle des roches, $«e4_roche»$ kg/m³ : Cérès est faite d’un mélange de roches et de glace d’eau."""), "Ex4 Q3 : résultat")
pareil(erreur(4, 3), T(r"""Oublier le facteur $\dfrac{4}{3}$ donne une valeur proche de celle des roches :
$$
\begin{aligned}
\rho &= \dfrac{«e4_mc»}{\pi \times («e4_rcm»)^3} \\
&\approx «e4_err3»\ \text{kg/m³}
\end{aligned}
$$
On conclurait à tort à un astre presque sans glace."""), "Ex4 Q3 : erreur fréquente")
pareil(etapes(4, 4), [T(r"""$r_2 = «e4_rc» + «e4_h2» = «e4_r2»$ km, et
$$
T_2 = «e4_t1» \times \sqrt{\left(\dfrac{«e4_r2»}{1\,940}\right)^3} \approx «e4_t2»\ \text{h}
$$"""),
                      T(r"""Sur l’orbite 2,
$$
v_2 = \dfrac{2\pi \times «e4_r2m»}{5{,}56 \times «e4_h»} \approx «e4_v2»\ \text{m/s}
$$
et, sur l’orbite 1,
$$
v_1 = \dfrac{2\pi \times «e4_r1m»}{«e4_t1s»} \approx «e4_v1»\ \text{m/s}
$$""")], "Ex4 Q4 : étapes")
pareil(resultat(4, 4), T(r"""Sur l’orbite 2, $T_2 \approx «e4_t2»$ h et $v_2 \approx «e4_v2»$ m/s, contre $T_1 = «e4_t1»$ h et $v_1 \approx «e4_v1»$ m/s sur l’orbite 1 : plus la sonde est proche de Cérès, plus elle va vite et plus sa période est courte."""), "Ex4 Q4 : résultat")
pareil(erreur(4, 4), T(r"""Utiliser les altitudes à la place des rayons : $«e4_t1» \times \sqrt{\left(\dfrac{«e4_h2»}{1\,«e4_rc»}\right)^3} \approx «e4_err4»$ h. La troisième loi porte sur les distances au centre de Cérès, $r = R_C + h$."""), "Ex4 Q4 : erreur fréquente")
# ---------------------------------------------------------------- Méthodes, titres et questions : figés
METHODES = [
    'La force d’attraction gravitationnelle est dirigée du satellite vers le centre O de la Terre et vaut $F = G\\,\\dfrac{M_T\\,m}{r^2}$, où $r$ est la distance entre le satellite et le centre de la Terre, en mètres.',
    'Dans le référentiel géocentrique, la deuxième loi de Newton s’écrit $m\\,\\vec{a} = \\vec{F}$ : l’accélération a la direction et le sens de la force, et sa valeur est $a = \\dfrac{F}{m} = \\dfrac{G\\,M_T}{r^2}$. Dans le repère de Frenet, $\\vec{a} = \\dfrac{\\mathrm{d}v}{\\mathrm{d}t}\\,\\vec{u}_t + \\dfrac{v^2}{r}\\,\\vec{u}_n$.',
    'Selon $\\vec{u}_n$, la deuxième loi de Newton s’écrit $\\dfrac{v^2}{r} = \\dfrac{G\\,M_T}{r^2}$. On en tire $v$, puis on remplace par les valeurs, avec $r$ en mètres.',
    'Pendant une période $T$, le satellite parcourt une fois son orbite, de longueur $2\\pi\\,r$, à la vitesse $v$ : $T = \\dfrac{2\\pi\\,r}{v}$. Le nombre de tours en une journée est le quotient de la durée d’une journée, $86\\,400$ s, par $T$.',
    'La troisième loi de Kepler affirme que le quotient $\\dfrac{T^2}{r^3}$ a la même valeur pour tous les satellites d’un même astre. Pour le calculer en unités du système international, on convertit la période en secondes et le rayon en mètres.',
    'On reprend le calcul pour Obéron : si le quotient est le même, la loi est vérifiée. Pour les cinq satellites à la fois, on trace $T^2$ en fonction de $r^3$ : la loi est vérifiée si les points sont alignés sur une droite qui passe par l’origine.',
    'On note $k = \\dfrac{T^2}{r^3}$. D’après la donnée, $k = \\dfrac{4\\pi^2}{G\\,M_U}$, où $M_U$ est la masse d’Uranus : on isole $M_U$, puis on remplace $k$ par sa valeur, $6{,}80 \\times 10^{-15}$ s²/m³.',
    'Puck tourne autour d’Uranus : son quotient $\\dfrac{T^2}{r^3}$ a la même valeur que celui des autres satellites. Donc $T^2 = k\\,r^3$, avec $r$ en mètres, et $T = \\sqrt{k\\,r^3}$.',
    'Première loi de Kepler : l’orbite est une ellipse dont le centre de la Terre occupe un foyer. Les distances au centre de la Terre s’obtiennent en ajoutant le rayon de la Terre aux altitudes ; le grand axe va de P à A et sa longueur vaut $2a = r_P + r_A$.',
    'La troisième loi de Kepler s’applique à une orbite elliptique avec son demi-grand axe : $T^2 = \\dfrac{4\\pi^2\\,a^3}{G\\,M_T}$, donc $T = 2\\pi\\,\\sqrt{\\dfrac{a^3}{G\\,M_T}}$, avec $a$ en mètres.',
    'Deuxième loi de Kepler : le segment qui relie le centre de la Terre au satellite balaie des aires égales pendant des durées égales. Près de la Terre, ce segment est court : pour balayer la même aire, le satellite doit parcourir un arc plus long, donc aller plus vite.',
    'On isole $v_A$ dans $r_P\\,v_P = r_A\\,v_A$. Les distances apparaissent dans un quotient : on peut les garder en kilomètres.',
    'Dans le repère de Frenet, l’accélération s’écrit $\\vec{a} = \\dfrac{\\mathrm{d}v}{\\mathrm{d}t}\\,\\vec{u}_t + \\dfrac{v^2}{r}\\,\\vec{u}_n$. La deuxième loi de Newton, $m\\,\\vec{a} = \\vec{F}$, avec $\\vec{F} = G\\,\\dfrac{M_C\\,m}{r^2}\\,\\vec{u}_n$ dirigée vers le centre de Cérès, donne les deux composantes de l’accélération.',
    'Pendant une période, la sonde parcourt la circonférence $2\\pi\\,r$ à la vitesse $v$ : $T = \\dfrac{2\\pi\\,r}{v}$. On élève au carré et on remplace $v^2$ par $\\dfrac{G\\,M_C}{r}$. On isole ensuite $M_C$ et on calcule avec $r_1 = R_C + h_1$ en mètres et $T_1$ en secondes.',
    'La masse volumique moyenne est le quotient de la masse par le volume : $\\rho = \\dfrac{M_C}{V}$, avec $V = \\dfrac{4}{3}\\,\\pi\\,R_C^3$ et $R_C$ en mètres.',
    'Les deux orbites ont le même astre attracteur : d’après la troisième loi de Kepler, $\\dfrac{T_2^2}{r_2^3} = \\dfrac{T_1^2}{r_1^3}$, donc $T_2 = T_1 \\times \\sqrt{\\left(\\dfrac{r_2}{r_1}\\right)^3}$. La vitesse vaut ensuite $v = \\dfrac{2\\pi\\,r}{T}$.',
]
TITRES_ETAPES = [
    'Le rayon de l’orbite',
    'Le produit G M',
    'La valeur de la force',
    'La valeur de l’accélération',
    'Le mouvement uniforme',
    'L’expression de la vitesse',
    'Le calcul',
    'La période',
    'Le nombre de tours par jour',
    'Les conversions',
    'Le quotient',
    'Le quotient pour Obéron',
    'Les cinq satellites',
    'L’expression de la masse',
    'Le calcul',
    'Le rayon en mètres',
    'La période',
    'Les distances au centre de la Terre',
    'Le demi-grand axe',
    'Les valeurs',
    'La période',
    'Le plus vite, le plus lentement',
    'Le temps passé du côté de l’apogée',
    'L’expression de la vitesse',
    'Le calcul',
    'La composante tangentielle',
    'La composante normale',
    'La troisième loi',
    'Les valeurs de l’orbite 1',
    'La masse de Cérès',
    'Le volume',
    'La masse volumique',
    'La période',
    'Les vitesses',
]
QUESTIONS_POSEES = [
    '1. Donner la direction et le sens de la force exercée par la Terre sur le satellite, puis calculer sa valeur.',
    '2. En appliquant la deuxième loi de Newton, calculer l’accélération du satellite. Montrer, dans le repère de Frenet, que son mouvement est uniforme.',
    '3. Établir l’expression de la vitesse du satellite, puis la calculer.',
    '4. Calculer la période de révolution du satellite. Combien de tours fait-il en une journée ?',
    '1. Énoncer la troisième loi de Kepler. Calculer $\\dfrac{T^2}{r^3}$ pour Miranda, en unités du système international.',
    '2. Faire le même calcul pour Obéron. La troisième loi de Kepler est-elle vérifiée ? Comment le montrer avec les cinq satellites ?',
    '3. En déduire la masse d’Uranus.',
    '4. Le petit satellite Puck, découvert en $1985$, tourne autour d’Uranus sur une orbite circulaire de rayon $r = 86{,}00 \\times 10^{3}$ km. Prévoir sa période de révolution, en heures.',
    '1. D’après la première loi de Kepler, quelle est la forme de l’orbite et où se trouve le centre de la Terre ? Calculer les distances $r_P$ et $r_A$ du satellite au centre de la Terre, au périgée et à l’apogée, puis le demi-grand axe $a$ de l’orbite.',
    '2. Calculer la période de révolution du satellite.',
    '3. Énoncer la deuxième loi de Kepler. En quel point le satellite va-t-il le plus vite ? Le plus lentement ? Pourquoi place-t-on l’apogée au-dessus des régions à desservir ?',
    '4. Au périgée et à l’apogée, la vitesse est perpendiculaire au segment qui relie le satellite au centre de la Terre, et la loi des aires donne $r_P\\,v_P = r_A\\,v_A$. Calculer la vitesse $v_A$ du satellite à l’apogée.',
    '1. En appliquant la deuxième loi de Newton dans le repère de Frenet, montrer que le mouvement de la sonde sur une orbite circulaire de rayon $r$ est uniforme et que sa vitesse vaut $v = \\sqrt{\\dfrac{G\\,M_C}{r}}$.',
    '2. Établir la troisième loi de Kepler, $\\dfrac{T^2}{r^3} = \\dfrac{4\\pi^2}{G\\,M_C}$, puis calculer la masse de Cérès à partir de l’orbite 1.',
    '3. Calculer la masse volumique moyenne de Cérès. Que peut-on en déduire sur sa composition ?',
    '4. Calculer la période de révolution $T_2$ et la vitesse $v_2$ de la sonde sur l’orbite 2. Comparer à l’orbite 1.',
]
TITRES_QUESTIONS = [
    'La force exercée par la Terre',
    'L’accélération et le mouvement uniforme',
    'La vitesse du satellite',
    'La période et le nombre de tours par jour',
    'La troisième loi pour Miranda',
    'Obéron et les cinq satellites',
    'La masse d’Uranus',
    'La période de Puck',
    'La forme de l’orbite et le demi-grand axe',
    'La période de révolution',
    'La loi des aires',
    'La vitesse à l’apogée',
    'Un mouvement circulaire uniforme',
    'La troisième loi et la masse de Cérès',
    'La masse volumique de Cérès',
    'L’orbite la plus proche',
]
ok(re.findall(r"^::: methode\n(.*?)\n:::", CORPS, re.S | re.M) == METHODES, "méthodes ≠ attendues")
ok(re.findall(r"^::: etape (.*)$", CORPS, re.M) == TITRES_ETAPES, "titres des étapes ≠ attendus")
ok(re.findall(r"^(\d+\. .*)$", CORPS, re.M) == QUESTIONS_POSEES, "questions posées ≠ attendues")
ok(re.findall(r"^#### Question \d+ : (.*)$", CORPS, re.M) == TITRES_QUESTIONS, "titres des questions corrigées ≠ attendus")
ok(len(METHODES) == len(QUESTIONS_POSEES) == 16 and len(TITRES_ETAPES) >= 32, "16 méthodes, au moins 32 étapes, 16 questions")
# les méthodes citent les bonnes lois
for i_, morceau in ((0, "$F = G\\,\\dfrac{M_T\\,m}{r^2}$"), (0, "est dirigée du satellite vers le centre O de la Terre"),
                    (1, "la deuxième loi de Newton s’écrit $m\\,\\vec{a} = \\vec{F}$"), (1, "$a = \\dfrac{F}{m} = \\dfrac{G\\,M_T}{r^2}$"),
                    (2, "$\\dfrac{v^2}{r} = \\dfrac{G\\,M_T}{r^2}$"), (3, "$T = \\dfrac{2\\pi\\,r}{v}$"), (3, "$86\\,400$ s"),
                    (4, "a la même valeur pour tous les satellites d’un même astre"), (4, "on convertit la période en secondes et le rayon en mètres"),
                    (5, "on trace $T^2$ en fonction de $r^3$"), (5, "alignés sur une droite qui passe par l’origine"),
                    (6, "$k = \\dfrac{4\\pi^2}{G\\,M_U}$"), (7, "$T = \\sqrt{k\\,r^3}$"),
                    (8, "l’orbite est une ellipse dont le centre de la Terre occupe un foyer"), (8, "$2a = r_P + r_A$"),
                    (9, "$T = 2\\pi\\,\\sqrt{\\dfrac{a^3}{G\\,M_T}}$"), (9, "s’applique à une orbite elliptique avec son demi-grand axe"),
                    (10, "balaie des aires égales pendant des durées égales"), (10, "le satellite doit parcourir un arc plus long, donc aller plus vite"),
                    (11, "$r_P\\,v_P = r_A\\,v_A$"), (11, "on peut les garder en kilomètres"),
                    (12, "$\\vec{a} = \\dfrac{\\mathrm{d}v}{\\mathrm{d}t}\\,\\vec{u}_t + \\dfrac{v^2}{r}\\,\\vec{u}_n$"),
                    (12, "$\\vec{F} = G\\,\\dfrac{M_C\\,m}{r^2}\\,\\vec{u}_n$"), (13, "$T = \\dfrac{2\\pi\\,r}{v}$"), (13, "$r_1 = R_C + h_1$ en mètres"),
                    (14, "$\\rho = \\dfrac{M_C}{V}$"), (14, "$V = \\dfrac{4}{3}\\,\\pi\\,R_C^3$"),
                    (15, "$\\dfrac{T_2^2}{r_2^3} = \\dfrac{T_1^2}{r_1^3}$"), (15, "$T_2 = T_1 \\times \\sqrt{\\left(\\dfrac{r_2}{r_1}\\right)^3}$")):
    ok(morceau in (METHODES[i_] if len(METHODES) > i_ else ""), f"méthode {i_ + 1} : « {morceau[:40]} »")
ok(TITRES_ETAPES[:3] == ["Le rayon de l’orbite", "Le produit G M", "La valeur de la force"] and "Le temps passé du côté de l’apogée" in TITRES_ETAPES
   and "La masse de Cérès" in TITRES_ETAPES, "titres des étapes")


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


CONVERSIONS = [(0, None), (1, None), (2, None), (3, None), (4, None), (PI, None), (G_, "SIG"), (G_, None), (3600, None), (100, None), (JOUR, "s"), (JOUR, None)]       # 100 : « % »
NOMBRES = {
    1: deux((M1, "kg"), (H1, "km"), (H1 * 1000, "m"), (MT_, "kg"), (RT_, "km"), (R1, "km"), (R1M, "m"), (GM4, None), (arr_sci(F1, 2), "N"), (arr(A1, 2), "mpars2"),
            (arr_sci(V1, 2), "mpars"), (arr_sci(arr_sci(V1, 2) * F(36, 10), 2), "kmparh"), (arr_sci(T1, 2), "s"), (arr(MIN1, -1), "min"),
            (arr(NT1, 1), None), (arr_sci(ERR11, 2), "N"), (arr_sci(ERR12, 2), "mpars2"), (arr_sci(ERR13, 2), "mpars"), (arr(ERR14, 0), "s"),
            (arr(ERR14 / 60, 0), "min")),
    2: deux(*[(r_, None) for _, r_, _ in SAT2], *[(t_, "jour") for _, _, t_ in SAT2], (MT_, "kg"), (arr_sci(TM2, 3), "s"), (RM2, "m"),
            (SAT2[0][1] * 1000, None), (arr_sci(KM2, 2), "s2parm3"), (arr_sci(TO2, 3), "s"), (RO2, "m"), (SAT2[-1][1] * 1000, None),
            (arr_sci(KO2, 2), "s2parm3"), (arr_sci(K2, 1), "s2parm3"), (arr_sci(MU2, 2), "kg"), (arr(RAP2, 1), None), (RP2, "m"), (RP2 / 10 ** 6 * 1000, None),
            (arr_sci(TP2, 2), "s"), (arr(TPH2, 1), "h"), (arr_sci(ERR21, 2), None), (arr_sci(ERR22A, 2), None), (arr_sci(ERR22B, 2), None),
            (arr_sci(ERR23, 2), "kg"), (RP2 / 1000, None), (arr(ERR24, 2), "s"))
       + nus(1787, 1985, F(2, 10), F(868, 100) * 10 ** 25, F(7618, 10000)) + [(F(7618, 10000), "jour"), (F(868, 100) * 10 ** 25, "kg")],
    3: deux((HP3, "km"), (HA3, "km"), (MT_, "kg"), (RT_, "km"), (VP3, "kmpars"), (RP3, "km"), (RA3, "km"), (A3, "km"), (ERR31, "km"), (A3M, "m"),
            (GM4, None), (arr_sci(T3, 2), "s"), (arr(T3H, 1), "h"), (arr(ERR32, 2), "s"), (H_DEBUT, "h"), (H_FIN, "h"), (H_FIN - H_DEBUT, "h"),
            (arr(T3H, 0), "h"), (arr(ERR33, 2), "kmpars"), (arr(VA3, 2), "kmpars"), (arr(RAP3, 1), None), (arr(ERR34, 1), "kmpars")),
    4: deux((RC4, "km"), (RCM4, "m"), (H14, "km"), (T14, "h"), (H24, "km"), (GL4, "kgparm3"), (RO4, "kgparm3"), (R14, "km"), (R1M4, "m"),
            (T1S4, "s"), (arr_sci(MC4, 2), "kg"), (arr_sci(ERR42, 2), "kg"), (arr_sci(VOL4, 2), "m3"), (arr_sci(RHO4, 2), "kgparm3"),
            (arr_sci(ERR43, 2), "kgparm3"), (R24, "km"), (R24 * 1000, "m"), (arr(T24, 2), "h"), (arr(V24, 0), "mpars"), (arr(V14, 0), "mpars"),
            (arr(ERR44, 2), "h"))
       + nus(2015, T14),
}


def inventaire(zone, liste, ou):
    si_ok, nus_ok = permis(liste + CONVERSIONS)
    zone = re.sub(r"^\*[^*\n]+\*$", " ", zone, flags=re.M)                        # ligne de thème (relue plus loin)
    zone = re.sub(r"^(?:\d+\. |#### Question \d+ :)", " ", zone, flags=re.M)     # numéros des questions (relus plus loin)
    zone = re.sub(r"\[IMAGE_\d+\]|\{Lycée\}|\*\*Document \d|Sentinel-2|orbite [12]\b|\(10³ km\)", " ", zone)
    zone = re.sub(r"^::: etape .*$", " ", zone, flags=re.M)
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


LUS_MIN = {1: 59, 2: 82, 3: 72, 4: 99}
for k in sorted(EN):
    lus_ = inventaire(EN[k] + CO[k], NOMBRES[k], f"Ex{k}")
    ok(lus_ >= LUS_MIN[k], f"Ex{k} : {lus_} nombres relus")
# grandeurs écrites dans les corrigés : seulement celles dont la dimension est connue
for k in sorted(CO):
    for g_ in re.findall(r"(?<![\\\w{])([A-Za-z](?:_\{?\\?\w+(?:\{\w+\})?\}?)?'?)(?:\^2)?\s*&?=", CO[k]):
        ok(norm(g_).strip() in SYMB_DIM, f"Ex{k} : grandeur inconnue {g_}")
# classes citées : la Terminale seulement (la « Première loi de Kepler » n'est pas une classe)
CLASSES = r"\b(Seconde|2de|Première|1re|Terminale|Tle|\de)\b(?! loi)(?!, deuxième)"
for champ in ("titre", "titreSeo", "titreCourt", "description", "chapo", "resume", "theme"):
    classes = re.findall(CLASSES, INFO[champ])
    ok(set(classes) <= {"Terminale", "Tle"}, f"{champ} : classes citées {classes}")
LIENS = ("Les [exercices corrigés sur la deuxième loi de Newton](/ressources-gratuites/exercices-corriges-physique-chimie/deuxieme-loi-de-newton-terminale/) "
         "appliquent la même loi aux mouvements dans un champ uniforme, les [exercices corrigés sur le poids et la masse]"
         "(/ressources-gratuites/exercices-corriges-physique-chimie/poids-et-masse-3e/) abordent la gravitation universelle au collège, et les "
         "[formules de mécanique](/ressources-gratuites/physique-chimie/formules-de-mecanique/) rassemblent la force de gravitation et les lois de Kepler.")
ok(LIENS in CORPS, "paragraphe des liens : texte des liens")
ok(not re.findall(CLASSES, CORPS.replace(LIENS, "")), "classes citées dans la page")
ok(len(re.findall(r"Première loi de Kepler|Première, deuxième et troisième lois de Kepler", CORPS)) == 3, "la première loi de Kepler, trois fois")
# ce que les liens annoncent : le champ uniforme en Terminale, la gravitation universelle au collège, la gravitation et Kepler dans les formules
PAGE_ = lambda s_: (FRONT / "contenu" / s_ / "formulaire.md").read_text(encoding="utf-8")     # noqa: E731
DN_, PM_, FM_ = (PAGE_("exercices-corriges-physique-chimie/deuxieme-loi-de-newton-terminale"), PAGE_("exercices-corriges-physique-chimie/poids-et-masse-3e"),
                 PAGE_("physique-chimie/formules-de-mecanique"))
ok("**mouvement dans un champ uniforme**" in DN_ and '"theme": "Terminale ·' in DN_ and "gravitation universelle" in PM_ and '"theme": "3e ·' in PM_
   and "::: retenir Les trois lois de Kepler" in FM_ and "La force de gravitation F exercée par la T" in FM_, "liens : contenu des pages liées")
# physique : ce que disent les corrigés
for morceau, ou_ in (("La masse du satellite se simplifie", CO[1]), ("La distance $r$ se mesure depuis le centre de la Terre", CO[1]),
                     ("Les objets à bord flottent parce qu’ils tombent avec la même accélération que le satellite", CO[1]),
                     ("Cette vitesse ne dépend pas de la masse du satellite", CO[1]), ("La Terre tourne sous son orbite", CO[1]),
                     ("c’est $T^2$ qui est proportionnel à $r^3$", CO[2]), ("le quotient $k$ est au dénominateur", CO[2]),
                     ("Plus proche d’Uranus que Miranda, il a une période plus courte", CO[2]),
                     ("Une orbite circulaire de rayon $a$ aurait la même période", CO[3]), ("Le satellite va le plus vite au périgée P", CO[3]),
                     ("c’est l’aire balayée en une heure qui reste la même", CO[3]), ("Loin de la Terre, le satellite va moins vite", CO[3]),
                     ("La force n’a pas de composante selon $\\vec{u}_t$", CO[4]), ("elle ne dépend pas de la masse de la sonde", CO[4]),
                     ("Cérès est faite d’un mélange de roches et de glace d’eau", CO[4]),
                     ("plus la sonde est proche de Cérès, plus elle va vite et plus sa période est courte", CO[4])):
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
    'orbite-du-satellite-sentinel-2': ['O', 'Terre', 'S', '$R_T$', 'altitude $h$', '$1\\,000$ km'],
    'force-exercee-par-la-terre': ['O', 'Terre', 'S', '$\\vec{F}$', '$r = R_T + h = 7\\,156$ km',
                                   '$F = \\dfrac{G\\,M_T\\,m}{r^2} \\approx 8{,}86 \\times 10^{3}$ N', 'dirigée vers le centre O de la Terre'],
    'acceleration-dans-le-repere-de-frenet': ['O', 'Terre', 'S', '$\\vec{u}_t$', '$\\vec{u}_n$', '$\\vec{a}$',
                                              '$a = \\dfrac{G\\,M_T}{r^2} \\approx 7{,}78$ m/s², selon $\\vec{u}_n$ ; $\\dfrac{\\mathrm{d}v}{\\mathrm{d}t} = 0$'],
    'vitesse-du-satellite': ['O', 'Terre', 'S', '$\\vec{v}$',
                             '$v = \\sqrt{\\dfrac{G\\,M_T}{r}} \\approx 7{,}46 \\times 10^{3}$ m/s, tangente à l’orbite'],
    'periode-et-tours-par-jour': ['$0$', '$6$ h', '$12$ h', '$18$ h', '$24$ h',
                                  'un tour : $T \\approx 6{,}03 \\times 10^{3}$ s, soit environ $100$ min', '$14$ tours complets',
                                  'en $24$ h $= 86\\,400$ s : $\\dfrac{86\\,400}{6{,}03 \\times 10^{3}} \\approx 14{,}3$ tours'],
    'orbites-des-satellites-d-uranus': ['Miranda', 'Ariel', 'Umbriel', 'Titania', 'Obéron', 'Uranus', '$100\\,000$ km'],
    'troisieme-loi-pour-miranda': ['Miranda', '$r$', 'Uranus', '$r = 1{,}299 \\times 10^{8}$ m', '$T = 1{,}221 \\times 10^{5}$ s',
                                   '$\\dfrac{T^2}{r^3} \\approx 6{,}80 \\times 10^{-15}$ s²/m³'],
    't2-en-fonction-de-r3': ['$0$', '$4$', '$8$', '$12$', '$16$', '$20$', '$0$', '$2$', '$4$', '$6$', '$8$', '$10$', '$12$', '$14$',
                             '$r^3$ ($10^{25}$ m³)', '$T^2$ ($10^{11}$ s²)', 'Obéron', 'Titania', 'Miranda, Ariel, Umbriel',
                             'droite passant par l’origine :', '$\\dfrac{T^2}{r^3} \\approx 6{,}8 \\times 10^{-15}$ s²/m³'],
    'masse-d-uranus': ['Terre', 'Uranus', '$5{,}97 \\times 10^{24}$ kg', '$M_U \\approx 8{,}70 \\times 10^{25}$ kg',
                       '$M_U = \\dfrac{4\\pi^2}{G \\times 6{,}80 \\times 10^{-15}}$', 'environ $14{,}6$ fois', 'la masse de la Terre'],
    'periode-de-puck': ['Puck', 'Miranda', 'Uranus', 'Puck : $T \\approx 18{,}3$ h', 'Miranda : $T = 1{,}413$ jour, soit environ $33{,}9$ h',
                        'plus proche d’Uranus, Puck a une période plus courte'],
    'orbite-molniya': ['Terre', 'P', 'A', 'S', '$10\\,000$ km'],
    'foyer-et-demi-grand-axe': ['Terre', 'P', 'A', 'O′', 'C', 'O', '$r_P = 6\\,970$ km', '$r_A = 46\\,070$ km', '$2a = r_P + r_A = 53\\,040$ km',
                                '$a = 26\\,520$ km'],
    'periode-de-l-orbite-elliptique': ['Terre', 'P', 'A', 'pointillés : orbite circulaire de rayon $a$, centrée sur la Terre',
                                       'même $a$, même période : $T \\approx 4{,}30 \\times 10^{4}$ s, soit environ $11{,}9$ h'],
    'loi-des-aires-heure-par-heure': ['$0$ h', '$1$ h', '$2$ h', '$3$ h', '$4$ h', '$5$ h', '$6$ h', '$7$ h', '$8$ h', '$9$ h', '$10$ h', '$11$ h',
                                      'balayée de 0 à 1 h', 'balayée de 6 à 7 h', 'mêmes durées, aires égales :',
                                      'rapide près de la Terre, lent loin d’elle'],
    'vitesses-au-perigee-et-a-l-apogee': ['Terre', 'P', 'A', '$\\vec{v}_P$', '$\\vec{v}_A$', '$v_P = 9{,}96$ km/s', '$v_A \\approx 1{,}51$ km/s',
                                          '$r_P\\,v_P = r_A\\,v_A$ : $v_A = 9{,}96 \\times \\dfrac{6\\,970}{46\\,070}$'],
    'sonde-dawn-autour-de-ceres': ['Dawn', '$R_C$', '$h_1$', '$h_2$', 'orbite 2', 'orbite 1', 'Cérès', '$500$ km'],
    'force-et-mouvement-uniforme': ['Dawn', '$\\vec{F}$', '$\\vec{v}$', 'Cérès',
                                    '$\\vec{a} = \\dfrac{\\vec{F}}{m}$ est dirigée vers le centre de Cérès :',
                                    '$a_t = \\dfrac{\\mathrm{d}v}{\\mathrm{d}t} = 0$ : le mouvement est uniforme ;',
                                    '$a_n = \\dfrac{v^2}{r} = \\dfrac{G\\,M_C}{r^2}$'],
    'masse-de-ceres': ['Dawn', '$r_1 = 1\\,940$ km', 'Cérès', '$T_1 = 19{,}0$ h $= 68\\,400$ s',
                       '$M_C = \\dfrac{4\\pi^2\\,r_1^3}{G\\,T_1^2} \\approx 9{,}24 \\times 10^{20}$ kg'],
    'masse-volumique-de-ceres': ['glace d’eau', 'Cérès', 'roches', '$920$ kg/m³', '$\\rho \\approx 2{,}12 \\times 10^{3}$ kg/m³', '$3\\,300$ kg/m³',
                                 'entre la glace et les roches :', 'un mélange de roches et de glace'],
    'orbite-la-plus-proche': ['$\\vec{v}_1$', '$\\vec{v}_2$', 'Cérès', 'orbite 1 : $T_1 = 19{,}0$ h et $v_1 \\approx 178$ m/s',
                              'orbite 2 : $T_2 \\approx 5{,}56$ h et $v_2 \\approx 268$ m/s'],
    'carte-exercices-lois-de-kepler': ['Lois de Kepler', 'Exercices corrigés · Terminale', 'Le satellite Sentinel-2', 'Les satellites d’Uranus',
                                       'L’orbite Molniya', 'Type bac : Dawn autour de Cérès'],
}
ok(list(TEXTES) == noms_fig, "figures : liste ou ordre ≠ TEXTES")
for nom, attendus in TEXTES.items():
    ok(textes(code.get(nom, "")) == attendus, f"{nom} : textes du schéma ≠ attendus ({textes(code.get(nom, ''))[:4]}…)")
CODE = [code.get(n_, "") for n_ in noms_fig] + [""] * (21 - len(noms_fig))
NOM = noms_fig + [""] * (21 - len(noms_fig))
ok(len(noms_fig) == 21, "21 figures")
VERT, GRIS, NAVY = "otGreenDark", "otMuted", "otNavy"


def cercle_de(c_, x, y, r, quoi, bord=None, tol=0.004):
    """Un cercle (orbite ou astre) de centre (x, y) et de rayon r ; bord : couleur du trait."""
    ok(any(proche(cx, x, tol) and proche(cy, y, tol) and proche(cr, r, tol) and (bord is None or o_.startswith(bord + ",")) for o_, cx, cy, cr in cercles(c_)),
       f"{quoi} : cercle de centre ({x:.3f}, {y:.3f}) et de rayon {r:.3f} absent")


def point_en(c_, x, y, quoi, coul=None, tol=0.004):
    ok(any(proche(px, x, tol) and proche(py, y, tol) and (coul is None or o_ == coul) for o_, px, py, r in cercles(c_)),
       f"{quoi} : point en ({x:.3f}, {y:.3f}) absent")


def fleche_de(c_, coul, a, b, quoi, tol=0.004):
    ok(any(proche(f_[1], a[0], tol) and proche(f_[2], a[1], tol) and proche(f_[3], b[0], tol) and proche(f_[4], b[1], tol) for f_ in fleches(c_, coul)),
       f"{quoi} : flèche de ({a[0]:.3f}, {a[1]:.3f}) à ({b[0]:.3f}, {b[1]:.3f}) absente")


def cote_de(c_, a, b, quoi, tol=0.004):
    ok(any((proche(s_[1], a[0], tol) and proche(s_[2], a[1], tol) and proche(s_[3], b[0], tol) and proche(s_[4], b[1], tol))
           or (proche(s_[1], b[0], tol) and proche(s_[2], b[1], tol) and proche(s_[3], a[0], tol) and proche(s_[4], a[1], tol)) for s_ in cotes(c_)),
       f"{quoi} : cote de ({a[0]:.3f}, {a[1]:.3f}) à ({b[0]:.3f}, {b[1]:.3f}) absente")


def barre_ech(c_, longueur, texte, quoi):
    """Barre d'échelle (extrémités en barres) de la longueur donnée, avec son texte."""
    ok(any("{Bar" in s_[0] and proche(s_[2], s_[4]) and proche(s_[3] - s_[1], longueur) for s_ in segments(c_)) and texte in textes(c_),
       f"{quoi} : barre d’échelle de {longueur:.3f} cm ({texte})")


def sens_trigo(c_, quoi):
    """Sens de parcours : arc fléché tourné dans le sens inverse des aiguilles d'une montre."""
    arcs = re.findall(r"arc\[start angle=(-?[\d.]+), end angle=(-?[\d.]+), radius=", c_)
    ok(len(arcs) == 1 and float(arcs[0][1]) > float(arcs[0][0]), f"{quoi} : sens de parcours inverse des aiguilles d’une montre")


def ellipses(c_):
    return [(o, float(x), float(y), float(a), float(b)) for o, x, y, a, b in re.findall(rf"\\draw\[({OPT})\] {PT} ellipse \({NBX} and {NBX}\);", c_)]


def polygones(c_):
    """Surfaces remplies « \\fill[cAire, …] (x,y) -- … -- cycle; » : listes de points."""
    return [[(float(x), float(y)) for x, y in re.findall(PT, m.group(1))] for m in re.finditer(r"\\fill\[cAire[^\]]*\] (.*?) -- cycle;", c_)]


def aire(pts):
    return abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(pts, pts[1:] + pts[:1]))) / 2


def graduations_v(c_, quoi, valeurs, x, y_de, ancre="east"):
    """Étiquettes d'un axe vertical, chacune à la hauteur de sa valeur."""
    for v, texte in valeurs:
        ok(any(n_[3] == texte and f"anchor={ancre}" in n_[0] and proche(n_[1], x) and proche(n_[2], y_de(v)) for n_ in noeuds(c_)),
           f"{quoi} : graduation {texte} de l’axe vertical")


def barre_de(c_, coul, x, bas, haut, quoi, tol=0.004):
    """Barre verticale remplie de la couleur coul, centrée en x, de bas à haut (cm)."""
    bs = [((r_[1] + r_[3]) / 2, r_[2], r_[4]) for r_ in pleins(c_, coul)]
    ok(any(proche(m_, x, tol) and proche(b_, bas, tol) and proche(h_, haut, tol) for m_, b_, h_ in bs),
       f"{quoi} : barre {coul} en x = {x:.2f}, de {bas:.3f} à {haut:.3f} cm, absente ({bs})")


def unitaire(ang):
    return (math.cos(math.radians(ang)), math.sin(math.radians(ang)))


# --- énoncés : aucune réponse, aucune couleur de réponse
REPONSES = {
    NOM[0]: ["7\\,156", "7 156", "8{,}86", "7{,}78", "7{,}46", "6{,}03", "14{,}3", "100 min", "vitesse", "période", "\\vec"],
    NOM[5]: ["6{,}80", "6{,}8", "8{,}70", "18{,}3", "T^2", "Puck", "droite"],
    NOM[10]: ["6\\,970", "46\\,070", "26\\,520", "4{,}30", "11{,}9", "1{,}51", "foyer", "vite"],
    NOM[15]: ["1\\,940", "855", "9{,}24", "2{,}12", "5{,}56", "268", "178", "r_1", "r_2", "\\vec"],
}
for nom, reps in REPONSES.items():
    tout = " ".join(textes(code.get(nom, ""))) + " " + next((f["alt"] for f in INFO["figures"] if f["nom"] == nom), "")
    for rep in reps:
        ok(not re.search(rf"(?<![\w,{{}}\\]){re.escape(rep)}(?![\w,{{}}])", tout), f"{nom} : l’énoncé donne une réponse ({rep})")
    ok("otGreenDark" not in code.get(nom, "otGreenDark") and "otGreen!" not in code.get(nom, ""), f"{nom} : pas de réponse en vert dans l’énoncé")
    ok(not fleches(code.get(nom, ""), "cForce") and not fleches(code.get(nom, ""), "cVit") and not fleches(code.get(nom, ""), "cAcc"),
       f"{nom} : aucun vecteur dans l’énoncé")

# --- Exercice 1 : la Terre et l'orbite à l'échelle ; force, accélération et vitesse depuis S ; tours d'une journée
K1, AS1 = FIG.K1, FIG.AS1
RT1, RO1 = float(RT_) * K1, float(R1) * K1
ok(proche(RT1, 2.6), "Ex1 : la Terre a 2,6 cm de rayon")
S1 = (RO1 * math.cos(math.radians(AS1)), RO1 * math.sin(math.radians(AS1)))
VERS_O = (-math.cos(math.radians(AS1)), -math.sin(math.radians(AS1)))
TANG = (-math.sin(math.radians(AS1)), math.cos(math.radians(AS1)))          # tangente, dans le sens de parcours (trigonométrique)
for rang_ in range(4):
    c_ = CODE[rang_]
    cercle_de(c_, 0, 0, RT1, NOM[rang_] + " (Terre)", "cTerreBord")
    cercle_de(c_, 0, 0, RO1, NOM[rang_] + " (orbite)", "cOrbite")
    point_en(c_, *S1, NOM[rang_] + " (S)", NAVY)
    point_en(c_, 0, 0, NOM[rang_] + " (O)")
    sens_trigo(c_, NOM[rang_])
    ok("O" in textes(c_) and "S" in textes(c_) and "Terre" in textes(c_), f"{NOM[rang_]} : O, S et la Terre nommés")
c_ = CODE[0]
barre_ech(c_, 1000 * K1, "$1\\,000$ km", NOM[0])
ok(any("{Bar" in s_[0] and proche(math.hypot(s_[1], s_[2]), RT1) and proche(math.hypot(s_[3], s_[4]), RO1)
       and proche(math.atan2(s_[2], s_[1]), math.atan2(s_[4], s_[3])) for s_ in segments(c_)), f"{NOM[0]} : l’altitude h, du sol à l’orbite, le long d’un rayon")
cote_de(c_, (0, 0), (-RT1, 0), NOM[0] + " (R_T)")
LF1 = float(arr_sci(F1, 2)) * FIG.KF1
fleche_de(CODE[1], "cForce", S1, (S1[0] + LF1 * VERS_O[0], S1[1] + LF1 * VERS_O[1]), NOM[1] + " (F, depuis S vers O, 1 cm pour 5 000 N)")
ok(LF1 < RO1, f"{NOM[1]} : la flèche de la force reste dans l’orbite")
LA1 = float(arr(A1, 2)) * FIG.KA1
fleche_de(CODE[2], "cAcc", S1, (S1[0] + LA1 * VERS_O[0], S1[1] + LA1 * VERS_O[1]), NOM[2] + " (a, vers O, 1 cm pour 4 m/s²)")
fleche_de(CODE[2], "otInk", S1, (S1[0] + 0.6 * TANG[0], S1[1] + 0.6 * TANG[1]), NOM[2] + " (u_t, tangent, dans le sens du mouvement)")
fleche_de(CODE[2], "otInk", S1, (S1[0] + 0.6 * VERS_O[0], S1[1] + 0.6 * VERS_O[1]), NOM[2] + " (u_n, vers O)")
LV1 = float(arr_sci(V1, 2)) * FIG.KV1
fleche_de(CODE[3], "cVit", S1, (S1[0] + LV1 * TANG[0], S1[1] + LV1 * TANG[1]), NOM[3] + " (v, tangente, dans le sens du mouvement)")
ok(len(re.findall(r"\\draw\[otInk!70, line width=0\.6pt\] \(", CODE[3])) == 1, f"{NOM[3]} : angle droit entre la vitesse et le rayon")
c_ = CODE[4]
KJ1 = FIG.KJ1
LT1 = float(T1X) * KJ1
N1 = int(F(86400) / T1X)
tours = sorted((r_ for r_ in rectangles(c_) if "fill=cOrbite!" in r_[0]), key=lambda r_: r_[1])
ok(N1 == 14 and len(tours) == N1 and all(proche(r_[1], k_ * LT1) and proche(r_[3], (k_ + 1) * LT1) for k_, r_ in enumerate(tours)),
   f"{NOM[4]} : 14 tours de T ≈ {float(T1X):.0f} s, bout à bout, à l’échelle de la journée")
ok(any("fill=white" in r_[0] and proche(r_[1], N1 * LT1) and proche(r_[3], 86400 * KJ1) for r_ in rectangles(c_)), f"{NOM[4]} : le tiers de tour restant")
graduations(c_, NOM[4], [(h_, "$0$" if h_ == 0 else f"${h_}$ h") for h_ in (0, 6, 12, 18, 24)], lambda h_: h_ * 3600 * KJ1, y=-0.16)
cote_de(c_, (0, -0.85), (N1 * LT1, -0.85), NOM[4] + " (14 tours complets)")
ok(f"${N1}$ tours complets" in textes(c_), f"{NOM[4]} : nombre de tours complets écrit")

# --- Exercice 2 : orbites à l'échelle, quotients, graphique, barres de masse, Puck
KU1 = FIG.KU1
c_ = CODE[5]
cercle_de(c_, 0, 0, float(FIG.EX2_RU) / 1000 * KU1, NOM[5] + " (Uranus)", "cUranusBord")
ok(abs(FIG.EX2_RU - 25559) <= 1, "Ex2 : rayon d’Uranus, 25 559 km")
for (n_, r_, _), y_ in zip(SAT2, FIG.POS2):
    rr = float(r_) * KU1
    cercle_de(c_, 0, 0, rr, f"{NOM[5]} ({n_})", "cOrbite")
    point_en(c_, math.sqrt(rr ** 2 - y_ ** 2), y_, f"{NOM[5]} ({n_} sur son orbite)", NAVY)
    ok(any(n3_ == n_ and proche(x3_, 3.75) and proche(y3_, y_) for _, x3_, y3_, n3_ in noeuds(c_)), f"{NOM[5]} : {n_} nommé en face de son point")
ok(list(FIG.POS2) == sorted(FIG.POS2, reverse=True), f"{NOM[5]} : noms rangés de haut en bas, du plus proche au plus éloigné")
sens_trigo(c_, NOM[5])
barre_ech(c_, 100 * KU1, "$100\\,000$ km", NOM[5])
c_ = CODE[6]
KU2 = FIG.KU2
cercle_de(c_, 0, 0, float(SAT2[0][1]) * KU2, NOM[6] + " (orbite de Miranda)", "cOrbite")
cercle_de(c_, 0, 0, float(FIG.EX2_RU) / 1000 * KU2, NOM[6] + " (Uranus, à la même échelle)", "cUranusBord")
cote_de(c_, (0, 0), (0, -float(SAT2[0][1]) * KU2), NOM[6] + " (r)")
point_en(c_, *[float(SAT2[0][1]) * KU2 * u_ for u_ in unitaire(35)], NOM[6] + " (Miranda)", NAVY)
c_ = CODE[7]
SX7, SY7 = 6.6 / 20, 4.62 / 14
for n_, r_, t_ in SAT2:
    x_, y_ = float((r_ * 10 ** 6) ** 3 / 10 ** 25), float((t_ * JOUR) ** 2 / 10 ** 11)
    point_en(c_, x_ * SX7, y_ * SY7, f"{NOM[7]} ({n_} : r³ et T² en unités du graphique)", NAVY)
DROITE7 = [s_ for s_ in segments(c_) if s_[0].startswith(VERT + ",")]
ok(len(DROITE7) == 1 and proche(DROITE7[0][1], 0) and proche(DROITE7[0][2], 0)
   and abs((DROITE7[0][4] / SY7) / (DROITE7[0][3] / SX7) - float(arr_sci(K2, 1)) * 10 ** 14) < 1e-3,
   f"{NOM[7]} : droite passant par l’origine, de pente 6,8 × 10⁻¹⁵ s²/m³")
graduations(c_, NOM[7], [(v_, "$0$" if v_ == 0 else f"${v_}$") for v_ in range(0, 21, 4)], lambda v_: v_ * SX7, y=-0.08)
graduations_v(c_, NOM[7], [(v_, "$0$" if v_ == 0 else f"${v_}$") for v_ in range(0, 15, 2)], -0.08, lambda v_: v_ * SY7)
c_ = CODE[8]
barre_de(c_, "cTerre", 1.2, 0, float(MT_) / 1e25 * FIG.KM2, NOM[8] + " (Terre)")
barre_de(c_, "cUranus", 3.6, 0, float(MU2) / 1e25 * FIG.KM2, NOM[8] + " (Uranus)")
c_ = CODE[9]
KU3 = FIG.KU3
cercle_de(c_, 0, 0, float(SAT2[0][1]) * KU3, NOM[9] + " (Miranda)", "cOrbite")
cercle_de(c_, 0, 0, float(RP2 / 10 ** 6) * KU3, NOM[9] + " (Puck, à la même échelle)", "cOrbite")
cercle_de(c_, 0, 0, float(FIG.EX2_RU) / 1000 * KU3, NOM[9] + " (Uranus)", "cUranusBord")
ok(float(FIG.EX2_RU) / 1000 < float(RP2 / 10 ** 6), "Ex2 : Puck tourne au-dessus d’Uranus")

# --- Exercice 3 : ellipse de foyer O, positions heure par heure (équation de Kepler), aires égales, vitesses
B3 = rac(RP3 * RA3)
C3 = A3 - RP3
ok(B3 ** 2 + C3 ** 2 - A3 ** 2 == 0 or abs(B3 ** 2 + C3 ** 2 - A3 ** 2) < F(1, 10 ** 6), "Ex3 : b² + c² = a² (foyer)")
for rang_, k_, lettres_ in ((10, FIG.K3, True), (11, FIG.K3, True), (12, FIG.K3B, True), (13, FIG.K3, False), (14, FIG.K3, True)):
    c_ = CODE[rang_]
    a_, b_, cc_ = float(A3) * k_, float(B3) * k_, float(C3) * k_
    el = ellipses(c_)
    ok(len(el) == 1 and proche(el[0][1], 0) and proche(el[0][2], 0) and proche(el[0][3], a_) and proche(el[0][4], b_),
       f"{NOM[rang_]} : ellipse de demi-axes a = {a_:.3f} cm et b = √(r_P r_A) = {b_:.3f} cm")
    cercle_de(c_, -cc_, 0, float(RT_) * k_, NOM[rang_] + " (la Terre, à l’échelle, centrée sur un foyer)", "cTerreBord")
    ok(proche(a_ - cc_, float(RP3) * k_) and proche(a_ + cc_, float(RA3) * k_), f"{NOM[rang_]} : r_P et r_A à l’échelle depuis le centre de la Terre")
    pl = [[(float(x), float(y)) for x, y in re.findall(PT, m_.group(1))] for m_ in re.finditer(r"\\draw\[cOrbite, line width=1\.0pt, -\{Stealth\[[^\]]*\]\}\] plot coordinates \{([^{}]*)\};", c_)]
    ok(len(pl) == 1 and len(pl[0]) >= 5 and all(abs((x / a_) ** 2 + (y / b_) ** 2 - 1) < 0.004 for x, y in pl[0])
       and all((p0[0] + cc_) * (p1[1]) - (p1[0] + cc_) * p0[1] > 0 for p0, p1 in zip(pl[0], pl[0][1:])),
       f"{NOM[rang_]} : flèche de sens sur l’ellipse, dans le sens inverse des aiguilles d’une montre")
    if lettres_:
        ok(any(n_[3] == "P" and n_[1] < -a_ and proche(n_[2], 0) for n_ in noeuds(c_)) and any(n_[3] == "A" and n_[1] > a_ and proche(n_[2], 0) for n_ in noeuds(c_)),
           f"{NOM[rang_]} : périgée P du côté de la Terre, apogée A à l’opposé")


def position3(h, k_):
    """Position du satellite h heures après le périgée (cm), recalculée par l'équation de Kepler."""
    e_ = anomalie(h * 3600)
    return (-float(A3) * k_ * math.cos(e_), -float(B3) * k_ * math.sin(e_))


barre_ech(CODE[10], 10000 * FIG.K3, "$10\\,000$ km", NOM[10])
point_en(CODE[10], *position3(3, FIG.K3), NOM[10] + " (S sur l’orbite)", NAVY)
c_ = CODE[11]
a11, c11 = float(A3) * FIG.K3, float(C3) * FIG.K3
point_en(c_, c11, 0, NOM[11] + " (second foyer O′)")
point_en(c_, 0, 0, NOM[11] + " (centre C)")
yb = -float(B3) * FIG.K3
cote_de(c_, (-a11, yb - 0.45), (-c11, yb - 0.45), NOM[11] + " (r_P)")
cote_de(c_, (-c11, yb - 0.45), (a11, yb - 0.45), NOM[11] + " (r_A)")
cote_de(c_, (-a11, yb - 1.2), (a11, yb - 1.2), NOM[11] + " (2a)")
c_ = CODE[12]
cercle_de(c_, -float(C3) * FIG.K3B, 0, float(A3) * FIG.K3B, NOM[12] + " (cercle de rayon a centré sur la Terre)", "cOrbite")
ok("dash pattern" in next((o_ for o_, x_, y_, r_ in cercles(c_) if proche(r_, float(A3) * FIG.K3B)), ""), f"{NOM[12]} : cercle en pointillés")
c_ = CODE[13]
for h_ in range(12):
    x_, y_ = position3(h_, FIG.K3)
    point_en(c_, x_, y_, f"{NOM[13]} (position à {h_} h, équation de Kepler)", NAVY)
    ok((x_ > 0) == (H_DEBUT <= h_ <= H_FIN), f"{NOM[13]} : la position à {h_} h n’est pas dans la bonne moitié")
POLY = polygones(c_)
AIRE_H = math.pi * float(A3) * FIG.K3 * float(B3) * FIG.K3 * 3600 / float(T3X)
ok(len(POLY) == 2 and all(proche(p_[0][0], -float(C3) * FIG.K3) and proche(p_[0][1], 0) for p_ in POLY), f"{NOM[13]} : deux aires balayées depuis le centre de la Terre")
for p_, (h0, h1) in zip(POLY, ((0, 1), (6, 7))):
    ok(proche(p_[1][0], position3(h0, FIG.K3)[0]) and proche(p_[1][1], position3(h0, FIG.K3)[1]) and proche(p_[-1][0], position3(h1, FIG.K3)[0])
       and proche(p_[-1][1], position3(h1, FIG.K3)[1]), f"{NOM[13]} : aire balayée de {h0} à {h1} h, entre les bonnes positions")
    ok(abs(aire(p_) / AIRE_H - 1) < 0.01, f"{NOM[13]} : l’aire balayée en une heure vaut π a b / T ({aire(p_):.4f} cm² pour {AIRE_H:.4f})")
c_ = CODE[14]
LP3, LA3 = float(VP3) * FIG.KV3, float(VA3) * FIG.KV3
a14 = float(A3) * FIG.K3
fleche_de(c_, "cVit", (-a14, 0), (-a14, -LP3), NOM[14] + " (v_P, au périgée, vers le bas : sens de parcours)")
fleche_de(c_, "cVit", (a14, 0), (a14, LA3), NOM[14] + " (v_A, à l’apogée, vers le haut)")
ok(abs(LP3 / LA3 - float(RAP3)) < 1e-6, f"{NOM[14]} : vitesses à la même échelle, dans le rapport r_A / r_P")

# --- Exercice 4 : Cérès et les orbites de Dawn à l'échelle ; force, vitesse ; masses volumiques ; vitesses à la même échelle
K4, AD4 = FIG.K4, FIG.AD4
RC4C, R14C, R24C = float(RC4) * K4, float(R14) * K4, float(R24) * K4
D4 = (R14C * math.cos(math.radians(AD4)), R14C * math.sin(math.radians(AD4)))
for rang_ in (15, 16, 17, 19):
    c_ = CODE[rang_]
    cercle_de(c_, 0, 0, RC4C, NOM[rang_] + " (Cérès)", "cCeresBord")
    cercle_de(c_, 0, 0, R14C, NOM[rang_] + " (orbite 1, à l’échelle)", "cOrbite")
    sens_trigo(c_, NOM[rang_])
for rang_ in (15, 19):
    cercle_de(CODE[rang_], 0, 0, R24C, NOM[rang_] + " (orbite 2, à l’échelle)", "cOrbite")
for rang_ in (15, 16, 17):
    point_en(CODE[rang_], *D4, NOM[rang_] + " (Dawn sur l’orbite 1)", NAVY)
c_ = CODE[15]
cote_de(c_, (0, 0), (0, RC4C), NOM[15] + " (R_C)")
cote_de(c_, (-RC4C, 0), (-R14C, 0), NOM[15] + " (h₁, du sol à l’orbite 1)")
ok(any("{Bar" in s_[0] and proche(math.hypot(s_[1], s_[2]), RC4C) and proche(math.hypot(s_[3], s_[4]), R24C) for s_ in segments(c_)),
   f"{NOM[15]} : h₂, du sol à l’orbite 2")
barre_ech(c_, 500 * K4, "$500$ km", NOM[15])
c_ = CODE[16]
VO4 = (-math.cos(math.radians(AD4)), -math.sin(math.radians(AD4)))
TA4 = (-math.sin(math.radians(AD4)), math.cos(math.radians(AD4)))
fleche_de(c_, "cForce", D4, (D4[0] + 1.5 * VO4[0], D4[1] + 1.5 * VO4[1]), NOM[16] + " (F, vers le centre de Cérès)")
fleche_de(c_, "cVit", D4, (D4[0] + 1.5 * TA4[0], D4[1] + 1.5 * TA4[1]), NOM[16] + " (v, tangente, dans le sens de parcours)")
cote_de(CODE[17], (0, 0), (-R14C, 0), NOM[17] + " (r₁)")
c_ = CODE[18]
for x_, rho_, coul_ in ((1.0, GL4, "cGlace"), (3.0, arr_sci(RHO4, 2), "cCeres"), (5.0, RO4, "cRoche!45")):
    barre_de(c_, coul_, x_, 0, float(rho_) * FIG.KR4, f"{NOM[18]} ({coul_})")
c_ = CODE[19]
for r_, ang_, v_, quoi in ((R14C, AD4, V14, "v₁"), (R24C, 150, 2 * PI * R24 * 1000 / (T24 * 3600), "v₂")):
    d_ = (r_ * math.cos(math.radians(ang_)), r_ * math.sin(math.radians(ang_)))
    t_ = (-math.sin(math.radians(ang_)), math.cos(math.radians(ang_)))
    point_en(c_, *d_, f"{NOM[19]} (Dawn sur son orbite, {quoi})", NAVY)
    fleche_de(c_, "cVit", d_, (d_[0] + float(v_) * FIG.KV4 * t_[0], d_[1] + float(v_) * FIG.KV4 * t_[1]), f"{NOM[19]} ({quoi}, tangente, même échelle)")

# --- valeurs écrites dans les schémas des corrigés : celles recalculées
for rang_, val_ in ((1, fr(R1)), (1, sci(F1, 2)), (2, fr(A1, 2)), (3, sci(V1, 2)), (4, sci(T1, 2)), (4, fr(MIN1, -1)), (4, fr(NT1, 1)), (4, fr(86400)),
                    (6, sci(RM2, 3)), (6, sci(TM2, 3)), (6, sci(KM2, 2)), (7, sci(K2, 1)), (8, sci(MT_, 2)), (8, sci(MU2, 2)), (8, sci(K2, 2)), (8, fr(RAP2, 1)),
                    (9, fr(TPH2, 1)), (9, fr(SAT2[0][2], 3)), (9, fr(SAT2[0][2] * 24, 1)), (11, fr(RP3)), (11, fr(RA3)), (11, fr(2 * A3)), (11, fr(A3)),
                    (12, sci(T3, 2)), (12, fr(T3H, 1)), (14, fr(VP3, 2)), (14, fr(VA3, 2)), (14, fr(RP3)), (14, fr(RA3)), (17, fr(R14)), (17, fr(T14, 1)),
                    (17, fr(T1S4)), (17, sci(MC4, 2)), (18, fr(GL4)), (18, sci(RHO4, 2)), (18, fr(RO4)), (19, fr(T14, 1)), (19, fr(V14, 0)), (19, fr(T24, 2)),
                    (19, fr(V24, 0))):
    ok(re.search(rf"(?<![\d,}}]){re.escape(val_)}(?![\d{{])", " ".join(textes(CODE[rang_]))) is not None, f"{NOM[rang_]} : valeur {val_} absente du schéma")

# --- couleurs : toutes définies, toutes différentes, toutes utilisées, chacune dans son exercice
DEFINIES = set(re.findall(r"\\definecolor\{(c[A-Z]\w*)\}", FIG.PREAMBULE_EXTRA))
ok(len(set(re.findall(r"\\definecolor\{c[A-Z]\w*\}\{HTML\}\{(\w{6})\}", FIG.PREAMBULE_EXTRA))) == len(DEFINIES) == 13, "couleurs toutes différentes")
UTILISEES = set()
for nom, c_ in code.items():
    utilisees = set(re.findall(r"\b(c[A-Z][A-Za-z]*)\b", c_))
    UTILISEES |= utilisees
    ok(utilisees <= DEFINIES, f"{nom} : couleur inconnue {utilisees - DEFINIES}")
ok(UTILISEES == DEFINIES, f"couleurs définies et jamais utilisées : {DEFINIES - UTILISEES}")
ok(all("cUranus" not in CODE[i_] for i_ in list(range(0, 5)) + list(range(10, 21))) and all("cCeres" not in CODE[i_] for i_ in range(0, 15))
   and all("cGlace" not in CODE[i_] and "cRoche" not in CODE[i_] for i_ in range(21) if i_ != 18), "chaque couleur de décor reste dans son exercice")

# --- descriptions des images (exactes)
ALTS_ATTENDUS = [
    'La Terre et l’orbite circulaire du satellite S, à l’échelle : le rayon de la Terre R_T et l’altitude h de l’orbite, petite devant le rayon de la Terre ; le satellite tourne dans le sens inverse des aiguilles d’une montre',
    'Le satellite S sur son orbite de rayon r = R_T + h = 7 156 km : la force exercée par la Terre part du satellite et est dirigée vers le centre O de la Terre, F ≈ 8,86 × 10³ N',
    'Le repère de Frenet au point S, avec le vecteur u_t tangent à l’orbite dans le sens du mouvement et le vecteur u_n dirigé vers le centre O : l’accélération, a ≈ 7,78 m/s², est portée par u_n, donc dv/dt = 0',
    'Le vecteur vitesse du satellite, tangent à l’orbite et perpendiculaire au rayon OS, de valeur v ≈ 7,46 × 10³ m/s',
    'Une journée de 24 h découpée en tours de T ≈ 6,03 × 10³ s, soit environ 100 min : 14 tours complets et un tiers de tour, environ 14,3 tours par jour',
    'Uranus et les orbites circulaires de ses cinq gros satellites, à l’échelle : Miranda, Ariel, Umbriel, Titania et Obéron, du plus proche au plus éloigné',
    'L’orbite de Miranda autour d’Uranus : r = 1,299 × 10⁸ m et T = 1,221 × 10⁵ s donnent T²/r³ ≈ 6,80 × 10⁻¹⁵ s²/m³',
    'Graphique de T² en fonction de r³ pour les cinq satellites d’Uranus : les points sont alignés sur une droite qui passe par l’origine, de coefficient directeur T²/r³ ≈ 6,8 × 10⁻¹⁵ s²/m³',
    'Barres à l’échelle des masses de la Terre, 5,97 × 10²⁴ kg, et d’Uranus, M_U ≈ 8,70 × 10²⁵ kg, environ 14,6 fois plus',
    'Les orbites de Puck et de Miranda autour d’Uranus, à l’échelle : Puck, plus proche d’Uranus, fait un tour en T ≈ 18,3 h, Miranda en 1,413 jour, soit environ 33,9 h',
    'L’orbite elliptique du satellite S autour de la Terre, à l’échelle : la Terre est près d’une extrémité du grand axe, le périgée P tout près d’elle et l’apogée A très loin',
    'L’ellipse de centre C et de foyers O, le centre de la Terre, et O′ : r_P = 6 970 km, r_A = 46 070 km, 2a = r_P + r_A = 53 040 km, donc a = 26 520 km',
    'L’orbite elliptique et, en pointillés, l’orbite circulaire de rayon a centrée sur la Terre : même demi-grand axe, même période, T ≈ 4,30 × 10⁴ s, soit environ 11,9 h',
    'Positions du satellite toutes les heures, de 0 h à 11 h : serrées près de l’apogée, espacées près du périgée ; les aires balayées de 0 à 1 h et de 6 à 7 h sont égales',
    'Vecteurs vitesse au périgée et à l’apogée, perpendiculaires au grand axe et à la même échelle : v_P = 9,96 km/s et v_A ≈ 1,51 km/s, car r_P v_P = r_A v_A',
    'Cérès, de rayon R_C, et les deux orbites circulaires de la sonde Dawn, à l’échelle : l’orbite 1 à l’altitude h₁ et l’orbite 2, plus proche, à l’altitude h₂',
    'La sonde Dawn sur son orbite : la force exercée par Cérès est dirigée vers le centre de Cérès et la vitesse est tangente à l’orbite ; l’accélération est normale, dv/dt = 0 et a_n = v²/r = G M_C/r²',
    'L’orbite 1 de rayon r₁ = 1 940 km, parcourue en T₁ = 19,0 h = 68 400 s : M_C = 4π² r₁³/(G T₁²) ≈ 9,24 × 10²⁰ kg',
    'Barres à l’échelle des masses volumiques : glace d’eau, 920 kg/m³ ; Cérès, ρ ≈ 2,12 × 10³ kg/m³ ; roches, 3 300 kg/m³ : Cérès est un mélange de roches et de glace',
    'Les deux orbites de Dawn à l’échelle, avec les vitesses à la même échelle : sur l’orbite 1, T₁ = 19,0 h et v₁ ≈ 178 m/s ; sur l’orbite 2, plus proche, T₂ ≈ 5,56 h et v₂ ≈ 268 m/s',
    'Aperçu : exercices corrigés sur les satellites et les lois de Kepler en Terminale, avec une orbite elliptique et deux aires égales balayées autour de la Terre',
]
ok([f["alt"] for f in INFO["figures"]] == ALTS_ATTENDUS, "descriptions des images ≠ attendues")


def txt(x, d=None):
    return fr(x, d).replace("\\,", " ").replace("{,}", ",")


def txs(x, d=2):
    m_ = re.fullmatch(r"(.*) \\times 10\^\{(-?\d+)\}", sci(x, d))
    return m_.group(1).replace("{,}", ",") + " × 10" + m_.group(2).translate(str.maketrans("0123456789-", "⁰¹²³⁴⁵⁶⁷⁸⁹⁻")) if m_ else "?"


AL_ = {f["nom"]: f["alt"] for f in INFO["figures"]}
for i_, m_ in ((1, f"r = R_T + h = {txt(R1)} km"), (1, f"F ≈ {txs(F1)} N"), (2, f"a ≈ {txt(A1, 2)} m/s²"), (3, f"v ≈ {txs(V1)} m/s"),
               (4, f"T ≈ {txs(T1)} s, soit environ {txt(MIN1, -1)} min : {N1} tours complets et un tiers de tour, environ {txt(NT1, 1)} tours par jour"),
               (6, f"r = {txs(RM2, 3)} m et T = {txs(TM2, 3)} s donnent T²/r³ ≈ {txs(KM2)} s²/m³"), (7, f"T²/r³ ≈ {txs(K2, 1)} s²/m³"),
               (8, f"{txs(MT_)} kg, et d’Uranus, M_U ≈ {txs(MU2)} kg, environ {txt(RAP2, 1)} fois plus"),
               (9, f"T ≈ {txt(TPH2, 1)} h, Miranda en {txt(SAT2[0][2], 3)} jour, soit environ {txt(SAT2[0][2] * 24, 1)} h"),
               (11, f"r_P = {txt(RP3)} km, r_A = {txt(RA3)} km, 2a = r_P + r_A = {txt(2 * A3)} km, donc a = {txt(A3)} km"),
               (12, f"T ≈ {txs(T3)} s, soit environ {txt(T3H, 1)} h"), (13, f"de 0 h à {int(T3X / 3600)} h"),
               (14, f"v_P = {txt(VP3, 2)} km/s et v_A ≈ {txt(VA3, 2)} km/s, car r_P v_P = r_A v_A"),
               (17, f"r₁ = {txt(R14)} km, parcourue en T₁ = {txt(T14, 1)} h = {txt(T1S4)} s : M_C = 4π² r₁³/(G T₁²) ≈ {txs(MC4)} kg"),
               (18, f"glace d’eau, {txt(GL4)} kg/m³ ; Cérès, ρ ≈ {txs(RHO4)} kg/m³ ; roches, {txt(RO4)} kg/m³"),
               (19, f"T₁ = {txt(T14, 1)} h et v₁ ≈ {txt(V14, 0)} m/s ; sur l’orbite 2, plus proche, T₂ ≈ {txt(T24, 2)} h et v₂ ≈ {txt(V24, 0)} m/s")):
    ok(m_ in AL_.get(NOM[i_], ""), f"{NOM[i_]} : description « {m_[:60]} » absente ou fausse")
ok(AL_.get(INFO["vignette"], "").startswith("Aperçu : "), "description de la carte")

# --- FAQ : figée, exemples recalculés, absents des exercices, questions uniques sur le site
FAQ_ATTENDUE = [
    ['Que disent les trois lois de Kepler ?',
     'La première : l’orbite est une ellipse dont le centre de l’astre attracteur occupe un foyer, le cercle étant un cas particulier. La deuxième, ou loi des aires : le segment qui relie l’astre au corps en orbite balaie des aires égales pendant des durées égales. La troisième : le quotient T²/a³ de la période au carré par le demi-grand axe au cube a la même valeur pour tous les corps en orbite autour d’un même astre.'],
    ['Comment calculer la période de révolution d’un satellite ?',
     'Sur une orbite circulaire de rayon r, le satellite parcourt la circonférence 2π × r à la vitesse v, donc T = 2π × r / v. Un satellite à r = 7 370 km du centre de la Terre va à environ 7,35 × 10³ m/s : sa période vaut T = 2π × 7,37 × 10⁶ / 7,35 × 10³ ≈ 6,30 × 10³ s, soit 105 min.'],
    ['Comment déterminer la masse d’une planète avec la troisième loi de Kepler ?',
     'Pour un satellite en orbite circulaire, T²/r³ = 4π² / (G × M), donc M = 4π² × r³ / (G × T²), avec r en mètres et T en secondes. Un satellite qui fait le tour de la Terre en 9 957 s sur une orbite de rayon 1,00 × 10⁷ m donne M = 4π² × (1,00 × 10⁷)³ / (6,67 × 10⁻¹¹ × 9 957²) ≈ 5,97 × 10²⁴ kg : on retrouve la masse de la Terre.'],
    ['Pourquoi le mouvement circulaire d’un satellite est-il uniforme ?',
     'La seule force, l’attraction de l’astre, est dirigée vers son centre : dans le repère de Frenet, l’accélération n’a pas de composante tangentielle, dv/dt = 0, et la valeur de la vitesse ne change pas. L’accélération est normale et vaut G × M / r². Sur une orbite de rayon 7 370 km autour de la Terre, elle vaut 6,67 × 10⁻¹¹ × 5,97 × 10²⁴ / (7,37 × 10⁶)² ≈ 7,33 m/s².'],
    ['La vitesse d’un satellite dépend-elle de sa masse ?',
     'Non : sur une orbite circulaire, v = √(G × M / r) ne fait intervenir que la masse M de l’astre attracteur et le rayon r de l’orbite. Deux satellites de 100 kg et de 5 000 kg placés à r = 7 370 km du centre de la Terre vont tous les deux à √(6,67 × 10⁻¹¹ × 5,97 × 10²⁴ / 7,37 × 10⁶) ≈ 7,35 × 10³ m/s.'],
    ['Pourquoi un satellite va-t-il plus vite près de son astre ?',
     'C’est la loi des aires : le segment qui relie l’astre au satellite balaie des aires égales pendant des durées égales. Près de l’astre, ce segment est court, et le satellite doit parcourir un arc plus long pour balayer la même aire. Au plus près et au plus loin, la vitesse est perpendiculaire au segment et r × v garde la même valeur : un satellite 3 fois plus loin de son astre à l’apogée qu’au périgée y va 3 fois moins vite.'],
]
ok(INFO["faq"] == FAQ_ATTENDUE, "FAQ ≠ attendue")
R_FAQ = F(737, 100) * 10 ** 6
V_FAQ = rac(GM / R_FAQ)
ok(arr_sci(V_FAQ, 2) == F(735, 100) * 10 ** 3 and arr_sci(2 * PI * R_FAQ / arr_sci(V_FAQ, 2), 2) == 6300 and F(6300, 60) == 105
   and arr(GM / R_FAQ ** 2, 2) == F(733, 100), "FAQ : vitesse, période et accélération sur l’orbite de 7 370 km")
ok(arr_sci(4 * PI ** 2 * F(10) ** 21 / (G_ * 9957 ** 2), 2) == MT_, "FAQ : la troisième loi redonne la masse de la Terre (9 957 s, 1,00 × 10⁷ m)")
REP_FAQ = " ".join(r_ for _, r_ in INFO["faq"])
ok("l’orbite est une ellipse dont le centre de l’astre attracteur occupe un foyer" in REP_FAQ and "aires égales pendant des durées égales" in REP_FAQ
   and "ne fait intervenir que la masse M de l’astre attracteur et le rayon r de l’orbite" in REP_FAQ and "r × v garde la même valeur" in REP_FAQ,
   "FAQ : les trois lois, la vitesse indépendante de la masse, r v constant")
PLAT = re.sub(r"\\[,;]", " ", CORPS.replace("{,}", ",")).replace("$", "")
for deja in ("7 370", "7,37", "9 957", "5 000", "105", "6,30", "7,33", "100 kg"):
    ok(not re.search(rf"(?<![\w,^{{]){re.escape(deja)}(?![\w,])", PLAT, re.I), f"exemple de la FAQ repris dans les exercices : {deja}")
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
ok(INFO["niveaux"] == ["Lycée"] and INFO["theme"] == "Terminale · Satellites et lois de Kepler" and INFO.get("section") == "terminale" and "chapitresLies" not in INFO
   and "anciennesAdresses" not in INFO, "niveau, thème et classe")
ok(ICI.parent.name == "exercices-corriges-physique-chimie" and INFO["slug"] == SLUG == "satellites-lois-de-kepler-terminale"
   and INFO["titreCourt"] == "Satellites et lois de Kepler", "rubrique, adresse et titre court")
ok(INFO["titre"] == "Satellites et lois de Kepler : exercices corrigés (Terminale)" and "brevet" not in TEXTE.lower(), "titre ; pas de brevet au lycée")
ok(INFO["titreSeo"] == "Lois de Kepler et satellites : exercices corrigés Terminale", "titre pour les moteurs de recherche")
ok(INFO["chapo"] == "Appliquer la deuxième loi de Newton à un satellite, calculer sa vitesse et sa période, vérifier la troisième loi de Kepler et en "
   "déduire la masse d’une planète, utiliser la loi des aires sur une orbite elliptique, puis un exercice type bac sur la sonde Dawn : 4 exercices de "
   "physique-chimie de Terminale corrigés pas à pas, avec un schéma à chaque question."
   and INFO["resume"] == "4 exercices : Sentinel-2, satellites d’Uranus, Molniya, type bac", "chapeau et résumé")
ok(INFO["description"] == "4 exercices corrigés sur les satellites et les lois de Kepler en Terminale : vitesse, période, troisième loi, orbite elliptique, "
   "loi des aires, type bac.", "description")
ok(INFO["ordre"] == 26 and INFO["vignette"] == "carte-exercices-lois-de-kepler", "ordre et vignette")
ordres = {json.loads(p_.read_text(encoding="utf-8").split("\n---\n")[0].removeprefix("---\n")).get("ordre")
          for p_ in (FRONT / "contenu" / "exercices-corriges-physique-chimie").glob("*/formulaire.md") if p_.parent.name != SLUG}
ok(INFO["ordre"] not in ordres, f"ordre déjà pris par une autre page ({sorted(o for o in ordres if o is not None)})")
ok(len(INFO["motsCles"]) == len(set(INFO["motsCles"])) >= 10 and INFO["motsCles"][0] == "lois de Kepler exercices corrigés"
   and {"exercice corrigé satellite terminale", "troisième loi de Kepler exercice", "mouvement d’un satellite exercice corrigé",
        "vitesse d’un satellite en orbite circulaire", "période de révolution d’un satellite", "deuxième loi de Kepler loi des aires",
        "masse d’une planète troisième loi de Kepler", "repère de Frenet satellite", "orbite elliptique exercice corrigé",
        "mouvement dans un champ de gravitation", "lois de Kepler type bac"} <= set(INFO["motsCles"]), "mots-clés")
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
    '*Force de gravitation, deuxième loi de Newton, vitesse, période · Facile · 15 minutes*',
    '*Troisième loi de Kepler, graphique, masse d’une planète · Moyen · 20 minutes*',
    '*Première, deuxième et troisième lois de Kepler, orbite elliptique · Moyen · 20 minutes*',
    '*Deuxième loi de Newton, troisième loi de Kepler, masse et masse volumique · Type bac · 40 minutes*',
]
ok(re.findall(r"^\*[^*\n]+\*$", CORPS, re.M) == THEMES, "lignes de thème des exercices")
ok([int(m_) for m_ in re.findall(r"· (\d+) minutes\*$", CORPS, re.M)] == [15, 20, 20, 40], "durées conseillées : 15, 20, 20 et 40 minutes")
for k in sorted(EN):
    ok([int(n_) for n_ in re.findall(r"^(\d+)\. ", EN[k], re.M)] == list(range(1, QUESTIONS[k] + 1)), f"Ex{k} : numéros des questions posées")
    ok([int(n_) for n_ in re.findall(r"^#### Question (\d+) :", CO[k], re.M)] == list(range(1, QUESTIONS[k] + 1)), f"Ex{k} : numéros des questions corrigées")
figs = INFO["figures"]
appels = [int(k) for k in re.findall(r"\[IMAGE_(\d+)\]", CORPS)]
ok(appels == list(range(1, len(figs))) and len(figs) == 21, f"appels d'images {appels} pour {len(figs)} figures")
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
ok(INFO["liees"] == ["exercices-corriges-physique-chimie/deuxieme-loi-de-newton-terminale", "exercices-corriges-physique-chimie/poids-et-masse-3e",
                     "physique-chimie/formules-de-mecanique", "physique-chimie/unites-si-constantes-physiques"], "pages liées")
for chemin in INFO["liees"]:
    ok((FRONT / "contenu" / chemin / "formulaire.md").exists(), f"page liée introuvable : {chemin}")
# lien retour : la page du poids et de la masse (3e) renvoie vers celle-ci, à la fin de son texte d'introduction
LIEN_RETOUR = (f"Au lycée, les [exercices corrigés sur les satellites et les lois de Kepler](/ressources-gratuites/exercices-corriges-physique-chimie/{SLUG}/) "
               "appliquent la gravitation universelle au mouvement des satellites.")
PM_T = (FRONT / "contenu" / "exercices-corriges-physique-chimie" / "poids-et-masse-3e" / "formulaire.md").read_text(encoding="utf-8")
retour = json.loads(PM_T.split("\n---\n")[0].removeprefix("---\n"))
ok(f"exercices-corriges-physique-chimie/{SLUG}" in retour.get("liees", []), "lien retour absent : poids et masse (3e)")
ok(PM_T.count(LIEN_RETOUR) == 1 and PM_T.count(f"/exercices-corriges-physique-chimie/{SLUG}/") == 1
   and PM_T.index(LIEN_RETOUR) < PM_T.index("## Exercice 1"), "lien retour : une phrase dans l’introduction de la page du poids et de la masse")
for lien in re.findall(r"\]\((/ressources-gratuites/[^)]*)\)", CORPS):
    ok(lien.endswith("/"), f"lien sans « / » final : {lien}")
    ok((FRONT / "contenu" / lien.removeprefix("/ressources-gratuites/").strip("/") / "formulaire.md").exists(), f"lien mort : {lien}")
ok(len(re.findall(r"\]\((/ressources-gratuites/[^)]*)\)", CORPS)) == 3, "trois liens dans le texte")
# redirection de l'ancien chapitre « mouvement dans un champ de gravitation » (Terminale)
retraits = (FRONT / "scripts" / "ressources" / "retraits.mjs").read_text(encoding="utf-8")
bloc_r = re.search(rf"'{SLUG}': \[(.*?)\]", retraits, re.S)
CHAP = {"terminale/mouvement-dans-un-champ-de-gravitation"}
ok(bloc_r is not None and set(re.findall(r"'([^']+)'", bloc_r.group(1))) == CHAP, "retraits.mjs : le chapitre du champ de gravitation n’est pas redirigé vers la page")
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
ok(len(formules) >= 263, f"formules lues : {len(formules)}")
for f_ in formules:
    ok(not re.search(r"(?<![\\A-Za-z])(imes|frac|dfrac|times|div|approx|text|mathrm|qquad|quad|left|right|sqrt|longrightarrow|cdot|rho|max|textcolor)\b", f_),
       f"commande LaTeX sans antislash : {f_[:40]}")
    ok(f_.count("{") == f_.count("}") and len(re.findall(r"\\left(?![a-z])", f_)) == len(re.findall(r"\\right(?![a-z])", f_)),
       f"accolades ou parenthèses déséquilibrées : {f_[:40]}")
# unités : une grandeur physique n'est jamais écrite sans son unité dans un encadré « résultat »
UNITES_TXT = r"(?:N·m²/kg²|s²/m³|kg/m³|m/s²|m³|km/s|km/h|m/s|kg|km|m|s|min|h|jour|N|%)"
AVEC_UNITE = {arr_sci(F1, 2), arr(A1, 2), arr_sci(V1, 2), arr_sci(T1, 2), arr(MIN1, -1), arr_sci(KM2, 2), arr_sci(KO2, 2), arr_sci(MU2, 2), arr(TPH2, 1),
              RP3, RA3, A3, arr_sci(T3, 2), arr(T3H, 1), arr(VA3, 2), arr_sci(MC4, 2), arr_sci(RHO4, 2), arr(T24, 2), arr(V24, 0), arr(V14, 0), GL4, RO4}
for k in sorted(CO):
    for r_ in boites(CO[k], "resultat"):
        for m in re.finditer(r"\$([^$]*\d[^$]*)\$(?!\s*" + UNITES_TXT + r"(?![\w]))", r_):
            nums_ = [t_[1][0] for t_ in jetons(m.group(1)) if t_[0] == "num"]
            ok(not nums_ or nums_[-1] not in AVEC_UNITE, f"Ex{k} : résultat sans unité ({m.group(1)})")
# contextes : pas déjà dans les pages liées, les autres pages de physique-chimie ni les chapitres de mécanique et d'énergie du site
CHANTIER = FRONT / "cours" / "format_v1" / "chantier"
chapitres = []
for dossier, num in (("terminale-pc", "444"), ("terminale-pc", "445"), ("terminale-pc", "446"), ("terminale-pc", "447"), ("terminale-pc", "455"),
                     ("premiere-pc", "488"), ("seconde-pc", "508"), ("seconde-pc", "509"), ("3e-pc", "522"), ("3e-pc", "525")):
    d_ = next(CHANTIER.joinpath(dossier).glob(f"{num}_*"), None)
    ok(d_ is not None, f"chapitre {num} introuvable")
    if d_:
        chapitres += [p_.read_text(encoding="utf-8") for p_ in d_.glob("*.txt")]
ok(len(chapitres) >= 30, f"chapitres du site : cours, fiches et exercices lus ({len(chapitres)})")
ok(any("troisième loi de Kepler" in c_ for c_ in chapitres) and any("gravitation universelle" in c_ for c_ in chapitres),
   "chapitres du site : ceux du champ de gravitation et de la gravitation universelle sont bien lus")
autres = [(FRONT / "contenu" / chemin / "formulaire.md").read_text(encoding="utf-8") for chemin in INFO["liees"]]
autres += [p_.read_text(encoding="utf-8") for p_ in (FRONT / "contenu" / "exercices-corriges-physique-chimie").glob("*/formulaire.md") if p_.parent.name != SLUG]
autres += [p_.read_text(encoding="utf-8") for p_ in (FRONT / "contenu" / "physique-chimie").glob("*/formulaire.md")]
for autre in autres + chapitres:
    autre = autre.replace(LIEN_RETOUR, "")
    for propre in ("Sentinel", "Copernicus", "Molniya", "Dawn", "Miranda", "Umbriel", "Obéron", "Puck", "Herschel"):
        ok(not re.search(rf"(?<![\w]){re.escape(propre)}(?![\w])", autre, re.I), f"contexte déjà présent dans une page voisine ou un chapitre : {propre}")
PLAT_SANS_LIENS = re.sub(r"\\[,;]", " ", CORPS.replace(LIENS, "").replace("{,}", ",")).replace("$", "")
ok(len(PLAT_SANS_LIENS) < len(PLAT) - 300, "paragraphe des liens retiré avant la recherche des contextes")
for mot in ("Lune", "comète", "Halley", "géostationnaire", "Jupiter", "Io", "Europe", "GPS", "Mars", "Phobos", "Hubble", "TRAPPIST", "Neptune", "ISS",
            "Titan", "Saturne", "Voyager", "Python", "Galileo", "Meteosat", "Soleil", "Vénus", "Mercure", "exoplanète"):
    ok(not re.search(rf"(?<![\w-]){re.escape(mot)}(?![\w])", PLAT_SANS_LIENS, re.I), f"contexte repris d’un chapitre ou d’une page voisine : {mot}")
STATS_MIN = {"egalites": 20, "arrondis": 52, "unites": 22, "symboles": 109}
ok(all(stats[k_] >= v_ for k_, v_ in STATS_MIN.items()), f"relations lues : {stats}")
print(f"{controles} contrôles ({stats['egalites']} égalités, {stats['arrondis']} arrondis, {stats['comparaisons']} comparaisons, "
      f"{stats['unites']} avec unités des deux côtés, {stats['symboles']} unités de grandeurs nommées, {stats['nommees']} relations entre grandeurs nommées, "
      f"{stats['puissances']} avec une puissance de 10 calculée), {len(erreurs)} erreur(s)")
for e_ in erreurs[:40]:
    print("  ✗", e_)
sys.exit(1 if erreurs else 0)
