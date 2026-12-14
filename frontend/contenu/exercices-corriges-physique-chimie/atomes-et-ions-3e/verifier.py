# -*- coding: utf-8 -*-
"""Vérification de la page « Atomes et ions : exercices corrigés (3e) ».

    python -X utf8 contenu/exercices-corriges-physique-chimie/atomes-et-ions-3e/verifier.py

1. Chaque relation entre grandeurs écrite dans la page, la FAQ, les textes des
   images et les schémas (« = », « ≈ », « < », « > » et « , soit ») est
   recalculée en fractions exactes, AVEC SES UNITÉS (C, kg, m, cm) ; une
   égalité doit être exacte, un « ≈ » l'arrondi au dernier chiffre écrit, une
   comparaison vraie. Une grandeur nommée en tête de chaîne (q, m) impose son
   unité.
2. Les données sont les mêmes dans les énoncés et dans figures.py ; chaque
   énoncé, chaque étape, chaque résultat et chaque erreur fréquente est
   réécrit à partir des seules données ; chaque nombre écrit dans un exercice
   est une donnée, un résultat ou une conversion de cet exercice ; la
   composition de chaque atome et de chaque ion est recomptée.
3. Les schémas sont fidèles : nucléons et électrons comptés un à un, barres
   des charges et des masses à l'échelle, rayon de l'atome agrandi à l'échelle
   des terrains de football, ions calcium et chlorure dans le rapport de leurs
   rayons, précipités de la bonne couleur, échelle de pH graduée ; textes et
   descriptions des images exacts ; les images des énoncés ne donnent pas les
   réponses.
4. Référencement et forme de la page (3 exercices, « Type brevet » en
   dernier), redirection des anciens chapitres, lien retour, contextes absents
   des pages voisines et des chapitres du site.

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

# Grandeurs nommées de la page et leur dimension (masse, longueur, durée, température, intensité, euro)
SYMB_PAGE = {"q": (0, 0, 1, 0, 1, 0), "m": (1, 0, 0, 0, 0, 0), "Z": (0, 0, 0, 0, 0, 0)}
PAGE = {"questions": {1: 4, 2: 4, 3: 4}}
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


MASSE, LONG, DUREE, TEMP, COURANT, EURO = ((1, 0, 0, 0, 0, 0), (0, 1, 0, 0, 0, 0), (0, 0, 1, 0, 0, 0), (0, 0, 0, 1, 0, 0),
                                         (0, 0, 0, 0, 1, 0), (0, 0, 0, 0, 0, 1))
ZERO = (0, 0, 0, 0, 0, 0)


def dim(*parts):
    return tuple(sum(p[i] * e for p, e in parts) for i in range(6))


VIT = dim((LONG, 1), (DUREE, -1))                              # m/s
ACC = dim((LONG, 1), (DUREE, -2))                              # N/kg
FORCE = dim((MASSE, 1), (LONG, 1), (DUREE, -2))                # N
ENERGIE = dim((MASSE, 1), (LONG, 2), (DUREE, -2))              # J
PUISSANCE = dim((ENERGIE, 1), (DUREE, -1))                     # W
TENSION = dim((PUISSANCE, 1), (COURANT, -1))                   # V
CHARGE = dim((COURANT, 1), (DUREE, 1))                         # C
VOL = dim((LONG, 3),)                                          # m³
RHO = dim((MASSE, 1), (LONG, -3))                              # kg/m³
FREQ = dim((DUREE, -1),)                                       # Hz
PI = F(Decimal("3.14159265358979323846264338327950288419716939937510"))
KWH = F(3600000)

UNITES = {
    "mg": (F(1, 10 ** 6), MASSE), "g": (F(1, 1000), MASSE), "kg": (F(1), MASSE), "tonne": (F(1000), MASSE),
    "fm": (F(1, 10 ** 15), LONG), "pm": (F(1, 10 ** 12), LONG), "nm": (F(1, 10 ** 9), LONG), "mm": (F(1, 1000), LONG), "cm": (F(1, 100), LONG),
    "dm": (F(1, 10), LONG), "m": (F(1), LONG), "km": (F(1000), LONG),
    "mm3": (F(1, 10 ** 9), VOL), "cm3": (F(1, 10 ** 6), VOL), "dm3": (F(1, 1000), VOL), "m3": (F(1), VOL),
    "mL": (F(1, 10 ** 6), VOL), "cL": (F(1, 10 ** 5), VOL), "dL": (F(1, 10 ** 4), VOL), "L": (F(1, 1000), VOL),
    "s": (F(1), DUREE), "min": (F(60), DUREE), "h": (F(3600), DUREE), "jour": (F(86400), DUREE),
    "degC": (F(1), TEMP),
    "mA": (F(1, 1000), COURANT), "A": (F(1), COURANT), "mV": (F(1, 1000), TENSION), "V": (F(1), TENSION), "kV": (F(1000), TENSION),
    "W": (F(1), PUISSANCE), "kW": (F(1000), PUISSANCE), "MW": (F(10 ** 6), PUISSANCE),
    "J": (F(1), ENERGIE), "kJ": (F(1000), ENERGIE), "MJ": (F(10 ** 6), ENERGIE), "Wh": (F(3600), ENERGIE), "kWh": (KWH, ENERGIE),
    "C": (F(1), CHARGE), "Hz": (F(1), FREQ), "euro": (F(1), EURO), "N": (F(1), FORCE),
    "mpars": (F(1), VIT), "kmparh": (F(5, 18), VIT),
    "gparL": (F(1), RHO), "gparmL": (F(1000), RHO), "gparcm3": (F(1000), RHO), "kgparL": (F(1000), RHO), "kgparm3": (F(1), RHO),
}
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
    s = s.replace("°C", " degC ").replace("€", " euro ")
    for u_, n_ in (("kg/m³", "kgparm3"), ("g/cm³", "gparcm3"), ("g/mL", "gparmL"), ("kg/L", "kgparL"), ("g/L", "gparL"),
                   ("mm³", "mm3"), ("cm³", "cm3"), ("dm³", "dm3"), ("m³", "m3"), ("\\rho", "rho"), ("ρ", "rho"), ("\\pi", "PIVAL"), ("π", "PIVAL")):
        s = s.replace(u_, f" {n_} ")
    s = s.translate(INDICES_U)
    s = re.sub(r"\\\\\s*&?\s*\\q?quad", " ", s)                  # ligne suivante d'un même calcul (« \\ &\quad + … »)
    s = re.sub(r"\\\\\s*&\s*(?=[=<>]|\\approx|\\leq|\\geq|\\neq)", " ", s)   # « \\ &= … », « \\ &\approx … » : le calcul continue
    s = re.sub(r"\\(?:begin|end)\{aligned\}", " ", s).replace("&", " ").replace("\\\\", " ⏎ ")
    s = re.sub(r"\\q?quad\b", " ⏎ ", s)
    s = racines(s).replace("½", "((1)/(2))")
    s = indices(s)
    s = dfrac(s)
    for u_, n_ in (("km/h", "kmparh"), ("m/s", "mpars")):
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


SYMB_DIM = SYMB_PAGE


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
QUESTIONS = PAGE["questions"]
ok(sorted(EN) == sorted(QUESTIONS), f"exercices {sorted(QUESTIONS)}")
for k_ in QUESTIONS:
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
pareil(RAPPEL[0] if RAPPEL else "", '- **Atome** : un noyau, formé de **protons** (charge $+e$) et de **neutrons** (sans charge), entouré d’**électrons** (charge $-e$). Le numéro atomique $Z$ est le nombre de protons ; l’atome a autant d’électrons que de protons : il est **électriquement neutre**.\n- **Nucléons** : les protons et les neutrons du noyau. Le nombre de neutrons est le nombre de nucléons moins $Z$.\n- **Charge élémentaire** : $e = 1{,}6 \\times 10^{-19}$ C. Un proton porte la charge $+e$, un électron la charge $-e$.\n- **Masse** : un nucléon a une masse d’environ $1{,}67 \\times 10^{-27}$ kg, un électron environ $1\\,800$ fois moins ; la masse de l’atome est concentrée dans son noyau.\n- **Taille** : le noyau est des dizaines de milliers de fois plus petit que l’atome ; entre le noyau et les électrons, il y a du vide : l’atome a une **structure lacunaire**.\n- **Ion** : atome, ou groupe d’atomes, qui a **gagné** ou **perdu** un ou plusieurs électrons. Un **cation**, ion positif comme $\\mathrm{Cu^{2+}}$, a perdu des électrons ; un **anion**, ion négatif comme $\\mathrm{Cl^-}$, en a gagné. Le nombre de protons ne change pas.\n- **Neutralité** : un solide ionique, comme une solution, porte autant de charges positives que de charges négatives.\n- **Tests** : avec la soude, précipité bleu pour $\\mathrm{Cu^{2+}}$, vert pour $\\mathrm{Fe^{2+}}$, orange pour $\\mathrm{Fe^{3+}}$, blanc pour $\\mathrm{Zn^{2+}}$ ; avec le nitrate d’argent, précipité blanc qui noircit à la lumière pour $\\mathrm{Cl^-}$.\n- **pH** : une solution est acide si son pH est inférieur à $7$, avec plus d’ions $\\mathrm{H^+}$ que d’ions $\\mathrm{HO^-}$ ; neutre si son pH vaut $7$ ; basique si son pH est supérieur à $7$.', "rappel du cours")
CONSEIL = boites(CORPS, "conseil")
ok(len(CONSEIL) == 1, "un seul encadré de conseils")
pareil(CONSEIL[0] if CONSEIL else "", '- Les exercices vont de la **composition d’un atome** à un **exercice type brevet** : le titane d’une prothèse de hanche, le sel de déneigement des routes, puis la bouillie bordelaise de la vigne, qui rassemble tout.\n- Cherchez chaque exercice **seul, au brouillon**, puis ouvrez la correction détaillée : elle donne la méthode, chaque étape, le résultat et l’erreur fréquente à éviter.\n- Pour un ion, comptez **d’abord les protons** : leur nombre ne change jamais, seul celui des électrons change. Écrivez les **puissances de dix** avec soin dans les calculs de charge et de masse.', "conseils de l’introduction")
for morceau in ("formé de **protons** (charge $+e$) et de **neutrons** (sans charge), entouré d’**électrons** (charge $-e$)",
                "Le numéro atomique $Z$ est le nombre de protons", "il est **électriquement neutre**",
                "Le nombre de neutrons est le nombre de nucléons moins $Z$", "$e = 1{,}6 \\times 10^{-19}$ C",
                "un nucléon a une masse d’environ $1{,}67 \\times 10^{-27}$ kg, un électron environ $1\\,800$ fois moins",
                "la masse de l’atome est concentrée dans son noyau", "l’atome a une **structure lacunaire**",
                "a perdu des électrons ; un **anion**, ion négatif comme $\\mathrm{Cl^-}$, en a gagné", "Le nombre de protons ne change pas",
                "porte autant de charges positives que de charges négatives",
                "précipité bleu pour $\\mathrm{Cu^{2+}}$, vert pour $\\mathrm{Fe^{2+}}$, orange pour $\\mathrm{Fe^{3+}}$, blanc pour $\\mathrm{Zn^{2+}}$",
                "précipité blanc qui noircit à la lumière pour $\\mathrm{Cl^-}$",
                "une solution est acide si son pH est inférieur à $7$, avec plus d’ions $\\mathrm{H^+}$ que d’ions $\\mathrm{HO^-}$"):
    ok(morceau in (RAPPEL[0] if RAPPEL else ""), f"rappel : « {morceau[:50]} »")
for morceau in ("**composition d’un atome**", "**exercice type brevet**", "la méthode, chaque étape, le résultat et l’erreur fréquente",
                "comptez **d’abord les protons**", "**puissances de dix**"):
    ok(morceau in (CONSEIL[0] if CONSEIL else ""), f"conseils : « {morceau} »")
# constantes : arrondis des valeurs mesurées (CODATA) ; un électron environ 1 800 fois plus léger qu'un nucléon
E_, MN_, ME_ = F(FIG.E_CHARGE), F(FIG.M_NUCLEON), F(FIG.M_ELECTRON)
ok(E_ == F(16, 10) * F(10) ** -19 and abs(F(1602176634, 10 ** 9) * F(10) ** -19 - E_) < F(1, 100) * F(10) ** -19, "e = 1,6 × 10⁻¹⁹ C")
ok(MN_ == F(167, 100) * F(10) ** -27 and F(16726, 10 ** 4) * F(10) ** -27 < MN_ * F(1003, 1000) and MN_ < F(16749, 10 ** 4) * F(10) ** -27 * F(1003, 1000),
   "masse d’un nucléon : 1,67 × 10⁻²⁷ kg, entre celle du proton et celle du neutron")
ok(ME_ == F(911, 100) * F(10) ** -31 and arr(MN_ / ME_, -2) == 1800, "masse d’un électron : 9,11 × 10⁻³¹ kg, environ 1 800 fois moins qu’un nucléon")
for k_ in (1, 2):
    ok(lire(k_, r"charge élémentaire \$e = " + NBS + r"\$ C", "charge élémentaire") == E_, f"Ex{k_} : e = 1,6 × 10⁻¹⁹ C dans l’énoncé")


def ion_lu(k, formule, quoi):
    """Charge d'un ion écrit $\\mathrm{X^{n+}}$, $\\mathrm{X^{n-}}$, $\\mathrm{X^+}$ ou $\\mathrm{X^-}$ dans l'énoncé k."""
    m_ = re.search(r"\$\\mathrm\{" + formule + r"\^(?:\{(\d)([+-])\}|([+-]))\}\$", EN[k])
    ok(m_ is not None, f"Ex{k} : ion introuvable ({quoi})")
    if not m_:
        return 0
    n_, s_ = (int(m_.group(1)), m_.group(2)) if m_.group(1) else (1, m_.group(3))
    return n_ if s_ == "+" else -n_


# ---------------------------------------------------------------- Exercice 1 : le titane d'une prothèse de hanche
Z1 = lire(1, r"a pour numéro atomique \$Z = " + NB + r"\$", "numéro atomique")
A1 = lire(1, r"son noyau contient \$" + NB + r"\$ nucléons", "nombre de nucléons")
MN1 = lire(1, r"masse d’un nucléon : \$" + NBS + r"\$ kg", "masse d’un nucléon")
ME1 = lire(1, r"masse d’un électron : \$" + NBS + r"\$ kg", "masse d’un électron")
RA1 = lire(1, r"Le rayon de l’atome de titane vaut \$" + NBS + r"\$ m", "rayon de l’atome")
RN1 = lire(1, r"et celui de son noyau \$" + NBS + r"\$ m", "rayon du noyau")
BI1 = lire(1, r"une bille de \$" + NB + r"\$ cm de rayon", "rayon de la bille")
TE1 = lire(1, r"trois terrains de football de \$" + NB + r"\$ m", "longueur d’un terrain", CO[1])
ok((Z1, A1, MN1, ME1, RA1, RN1, BI1, TE1) == (FIG.EX1_Z, FIG.EX1_A, MN_, ME_, FIG.EX1_R_ATOME, FIG.EX1_R_NOYAU, FIG.EX1_BILLE_CM, FIG.EX1_TERRAIN_M),
   "Ex1 : données ≠ figures.py")
# titane : Z = 22, isotope le plus abondant 48Ti ; rayon atomique 147 pm ; rayon du noyau 1,2 × A^(1/3) fm ≈ 4,4 fm ; terrain de football de 105 m
ok(Z1 == 22 and A1 == 48 and abs(RA1 - F(147, 10 ** 12)) < F(5, 10 ** 12) and abs(float(RN1) - 1.2e-15 * 48 ** (1 / 3)) < 0.05e-15 and TE1 == 105,
   "Ex1 : titane 48, rayons de l’atome et du noyau, terrain de football vraisemblables")
N1 = A1 - Z1
Q1 = Z1 * E_
MNO1 = A1 * MN1
MEL1 = Z1 * ME1
RAPM1 = arr_sci(MNO1, 2) / arr_sci(MEL1, 2)
RR1 = RA1 / RN1
RAG1 = arr_sci(RR1, 1) * BI1 / 100
ok(arr(MNO1 / MEL1, -3) == arr(RAPM1, -3) == 4000, "Ex1 : le noyau est environ 4 000 fois plus lourd que les électrons (avec ou sans arrondi)")
ok(arr(RAG1, 0) == 340 and 3 * TE1 < RAG1 < 4 * TE1 and arr(RR1 * BI1 / 100, -1) == 340, "Ex1 : 340 m, plus que trois terrains de football")
ERR13, ERR14 = Z1 * MN1, RN1 / RA1
ok((N1, Q1, MNO1, MEL1, F(FIG.EX1_RAPPORT), F(FIG.EX1_R_AGRANDI_M)) == (FIG.EX1_N, FIG.EX1_Q, FIG.EX1_M_NOYAU, FIG.EX1_M_ELEC, RR1, RAG1),
   "Ex1 : calculs de figures.py ≠ calculs refaits")

# ---------------------------------------------------------------- Exercice 2 : le sel de déneigement
ZCA2 = lire(2, r"numéros atomiques du calcium, \$Z = " + NB + r"\$", "numéro atomique du calcium")
ZCL2 = lire(2, r"et du chlore, \$Z = " + NB + r"\$", "numéro atomique du chlore")
CCA2, CCL2 = ion_lu(2, "Ca", "ion calcium"), ion_lu(2, "Cl", "ion chlorure")
NCA2 = lire(2, r"Une poignée de ce sel contient \$" + NBS + r"\$ ions calcium", "ions calcium de la poignée")
m_ = re.search(r"\$\\mathrm\{CaCl_(\d)\}\$", EN[2])
IND2 = int(m_.group(1)) if m_ else 0
ok((ZCA2, ZCL2, CCA2, CCL2, NCA2) == (FIG.EX2_Z_CA, FIG.EX2_Z_CL, FIG.EX2_CHARGE_CA, FIG.EX2_CHARGE_CL, FIG.EX2_N_CA), "Ex2 : données ≠ figures.py")
ok(ZCA2 == 20 and ZCL2 == 17 and CCA2 == 2 and CCL2 == -1 and IND2 * -CCL2 == CCA2, "Ex2 : calcium 20, chlore 17, Ca²⁺ et Cl⁻, formule CaCl₂ neutre")
ok(25 < NCA2 / F(602214076, 10 ** 8) / 10 ** 23 * 111 < 45, "Ex2 : une poignée d’environ 30 g de chlorure de calcium")
ECA2, ECL2 = ZCA2 - CCA2, ZCL2 - CCL2
QCA2, QCL2 = CCA2 * E_, CCL2 * E_
NCL2 = NCA2 * CCA2 / -CCL2
ok(ECA2 == ECL2 == 18, "Ex2 : les deux ions ont 18 électrons")
ok((ECA2, ECL2, QCA2, QCL2, NCL2) == (FIG.EX2_E_CA, FIG.EX2_E_CL, FIG.EX2_Q_CA, FIG.EX2_Q_CL, FIG.EX2_N_CL), "Ex2 : calculs de figures.py ≠ calculs refaits")
ok((FIG.R_CA2, FIG.R_CL) == (100, 181), "Ex2 : rayons ioniques de Ca²⁺ (100 pm) et de Cl⁻ (181 pm)")

# ---------------------------------------------------------------- Exercice 3 : la bouillie bordelaise
ZCU3 = lire(3, r"cuivre, \$Z = " + NB + r"\$", "numéro atomique du cuivre")
ZFE3 = lire(3, r"fer, \$Z = " + NB + r"\$", "numéro atomique du fer")
PH13 = lire(3, r"a un pH voisin de \$" + NB + r"\$", "pH du sulfate de cuivre")
PH23 = lire(3, r"jusqu’à ce que le pH de la bouillie atteigne \$" + NB + r"\$", "pH de la bouillie")
CCU3, CFE3 = ion_lu(3, "Cu", "ion cuivre"), ion_lu(3, "Fe", "ion fer II")
ok((ZCU3, ZFE3, CCU3, CFE3, PH13, PH23) == (FIG.EX3_Z_CU, FIG.EX3_Z_FE, FIG.EX3_CHARGE_CU, FIG.EX3_CHARGE_FE2, FIG.EX3_PH_SULFATE, FIG.EX3_PH_BOUILLIE),
   "Ex3 : données ≠ figures.py")
ok(ZCU3 == 29 and ZFE3 == 26 and FIG.EX3_CHARGE_FE3 == 3 and PH13 < 7 == PH23, "Ex3 : cuivre 29, fer 26, sulfate de cuivre acide, bouillie neutre")
TESTS3 = dict((f"{e_}{n_}", c_) for e_, n_, c_ in re.findall(r"^\| ion \w+ \$\\mathrm\{(\w+)\^\{(\d)\+\}\}\$ \| (\w+) \|$", EN[3], re.M))
ok(TESTS3 == {"Cu2": "bleu", "Fe2": "vert", "Fe3": "orange", "Zn2": "blanc"}, f"Ex3 : tableau des tests à la soude ({TESTS3})")
ok("un précipité vert apparaît dans le tube A, et un précipité bleu dans le tube B" in EN[3], "Ex3 : observations des deux tubes")
SAC_CU3 = next((t_ for t_, c_ in (("A", "vert"), ("B", "bleu")) if c_ == TESTS3.get("Cu2")), "?")
ok(SAC_CU3 == "B", "Ex3 : le sulfate de cuivre est dans le sac B")
ECU3, EFE23, EFE33 = ZCU3 - CCU3, ZFE3 - CFE3, ZFE3 - FIG.EX3_CHARGE_FE3
ok((ECU3, EFE23, EFE33) == (FIG.EX3_E_CU2, FIG.EX3_E_FE2, FIG.EX3_E_FE3) and EFE23 - EFE33 == 1, "Ex3 : calculs de figures.py ≠ calculs refaits")

# ---------------------------------------------------------------- Valeurs recalculées, écrites comme dans la page
V.update({
    "e1_z": fr(Z1), "e1_a": fr(A1), "e1_n": fr(N1), "e1_e": sci(E_, 1), "e1_mn": sci(MN1, 2), "e1_me": sci(ME1, 2), "e1_ra": sci(RA1, 1),
    "e1_rn": sci(RN1, 1), "e1_q": sci(Q1, 2), "e1_mno": sci(MNO1, 2), "e1_mel": sci(MEL1, 2), "e1_rap": fr(RAPM1, -3), "e1_rr": sci(RR1, 1),
    "e1_rrn": fr(RR1, -3), "e1_bille": fr(BI1), "e1_rag": fr(RAG1), "e1_te": fr(TE1), "e1_trois": fr(3), "e1_315": fr(3 * TE1),
    "e1_err2": sci(2 * Q1, 2), "e1_err3": sci(ERR13, 2), "e1_err4": sci(ERR14, 1),
    "e2_zca": fr(ZCA2), "e2_zcl": fr(ZCL2), "e2_cca": fr(CCA2), "e2_un": fr(-CCL2), "e2_e": sci(E_, 1), "e2_eca": fr(ECA2), "e2_ecl": fr(ECL2),
    "e2_qca": sci(QCA2, 1), "e2_nca": sci(NCA2, 1), "e2_ncl": sci(NCL2, 1), "e2_err1": fr(ZCA2 + CCA2), "e2_err2": fr(ZCL2 + CCL2), "e2_zero": fr(0),
    "e3_zcu": fr(ZCU3), "e3_zfe": fr(ZFE3), "e3_ecu": fr(ECU3), "e3_efe2": fr(EFE23), "e3_efe3": fr(EFE33), "e3_ph1": fr(PH13), "e3_ph2": fr(PH23),
    "e3_deux": fr(CCU3), "e3_trois": fr(FIG.EX3_CHARGE_FE3), "e3_un": fr(EFE23 - EFE33), "e3_zero": fr(0),
})
# ---------------------------------------------------------------- Textes des exercices, réécrits à partir des seules données
# (chaque «clé» est une valeur recalculée dans specifique_b.py)
pareil(contexte(1), T(r"""Les prothèses de hanche sont souvent en titane, un métal léger qui ne rouille pas et que le corps tolère bien. L’atome de titane a pour numéro atomique $Z = «e1_z»$, et son noyau contient $«e1_a»$ nucléons.

Données : charge élémentaire $e = «e1_e»$ C ; masse d’un nucléon : $«e1_mn»$ kg ; masse d’un électron : $«e1_me»$ kg.

[IMAGE_1]"""), "Ex1 : énoncé")
pareil(posees(1), [T(r"""1. Donner le nombre de protons, de neutrons et d’électrons de l’atome de titane."""),
                   T(r"""2. Calculer la charge électrique de son noyau, puis celle de l’ensemble de ses électrons. Que peut-on dire de l’atome ?"""),
                   T(r"""3. Calculer la masse de son noyau, puis celle de l’ensemble de ses électrons. Où se trouve la masse de l’atome ?"""),
                   T(r"""4. Le rayon de l’atome de titane vaut $«e1_ra»$ m, et celui de son noyau $«e1_rn»$ m. Combien de fois l’atome est-il plus grand que son noyau ? Si le noyau était une bille de $«e1_bille»$ cm de rayon, quel serait le rayon de l’atome ?""")], "Ex1 : questions")
pareil(etapes(1, 1), [T(r"""$Z = «e1_z»$ : le noyau contient $«e1_z»$ protons, et l’atome, neutre, a $«e1_z»$ électrons."""),
                      T(r"""$$
«e1_a» - «e1_z» = «e1_n»\ \text{neutrons}
$$""")], "Ex1 Q1 : étapes")
pareil(resultat(1, 1), T(r"""L’atome de titane est formé de $«e1_z»$ protons et $«e1_n»$ neutrons, dans le noyau, et de $«e1_z»$ électrons autour du noyau."""), "Ex1 Q1 : résultat")
pareil(erreur(1, 1), T(r"""Confondre les nucléons et les neutrons, et annoncer $«e1_a»$ neutrons. Le noyau contient $«e1_a»$ nucléons en tout, protons compris : il n’y a que $«e1_a» - «e1_z» = «e1_n»$ neutrons."""), "Ex1 Q1 : erreur fréquente")
pareil(etapes(1, 2), [T(r"""Les neutrons n’ont pas de charge : seuls les $«e1_z»$ protons comptent.
$$
\begin{aligned}
q &= «e1_z» \times «e1_e» \\
&= «e1_q»\ \text{C}
\end{aligned}
$$"""),
                      T(r"""Les $«e1_z»$ électrons portent une charge de même valeur, mais négative : $-«e1_q»$ C.""")], "Ex1 Q2 : étapes")
pareil(resultat(1, 2), T(r"""Le noyau porte la charge $+«e1_q»$ C et les électrons la charge $-«e1_q»$ C : les deux charges se compensent, l’atome est électriquement neutre."""), "Ex1 Q2 : résultat")
pareil(erreur(1, 2), T(r"""Additionner les deux charges sans leur signe :
$$
\begin{aligned}
&«e1_q» + «e1_q» \\
&= «e1_err2»\ \text{C}
\end{aligned}
$$
Les électrons sont chargés négativement : les deux charges sont opposées et leur somme est nulle."""), "Ex1 Q2 : erreur fréquente")
pareil(etapes(1, 3), [T(r"""$$
\begin{aligned}
m &= «e1_a» \times «e1_mn» \\
&\approx «e1_mno»\ \text{kg}
\end{aligned}
$$"""),
                      T(r"""$$
\begin{aligned}
m &= «e1_z» \times «e1_me» \\
&\approx «e1_mel»\ \text{kg}
\end{aligned}
$$"""),
                      T(r"""$$
\dfrac{«e1_mno»}{«e1_mel»} \approx «e1_rap»
$$""")], "Ex1 Q3 : étapes")
pareil(resultat(1, 3), T(r"""Le noyau a une masse d’environ $«e1_mno»$ kg, et les électrons d’environ $«e1_mel»$ kg : le noyau est environ $«e1_rap»$ fois plus lourd. La masse de l’atome est concentrée dans son noyau."""), "Ex1 Q3 : résultat")
pareil(erreur(1, 3), T(r"""Ne compter que les protons dans la masse du noyau :
$$
\begin{aligned}
m &= «e1_z» \times «e1_mn» \\
&\approx «e1_err3»\ \text{kg}
\end{aligned}
$$
Les neutrons ont presque la même masse que les protons : il faut compter les $«e1_a»$ nucléons."""), "Ex1 Q3 : erreur fréquente")
pareil(etapes(1, 4), [T(r"""$$
\dfrac{«e1_ra»}{«e1_rn»} \approx «e1_rr»
$$
L’atome est environ $«e1_rrn»$ fois plus grand que son noyau."""),
                      T(r"""Si le noyau avait un rayon de $«e1_bille»$ cm, l’atome aurait un rayon de $«e1_rr»$ cm, c’est-à-dire $«e1_rag»$ m. C’est plus que trois terrains de football de $«e1_te»$ m mis bout à bout : $«e1_trois» \times «e1_te» = «e1_315»$ m.""")], "Ex1 Q4 : étapes")
pareil(resultat(1, 4), T(r"""L’atome de titane est environ $«e1_rrn»$ fois plus grand que son noyau : avec un noyau de la taille d’une bille de $«e1_bille»$ cm, l’atome aurait un rayon de $«e1_rag»$ m. Entre le noyau et les électrons, il n’y a que du vide : l’atome a une structure lacunaire."""), "Ex1 Q4 : résultat")
pareil(erreur(1, 4), T(r"""Diviser dans le mauvais sens : $\dfrac{«e1_rn»}{«e1_ra»} \approx «e1_err4»$, un nombre plus petit que $«e1_bille»$, alors que l’atome est bien plus grand que son noyau. C’est le grand rayon qu’on divise par le petit."""), "Ex1 Q4 : erreur fréquente")
pareil(contexte(2), T(r"""En hiver, les services de la commune répandent sur les routes du chlorure de calcium, un sel qui fait fondre la glace. Ce solide est formé d’ions calcium $\mathrm{Ca^{2+}}$ et d’ions chlorure $\mathrm{Cl^-}$.

Données : numéros atomiques du calcium, $Z = «e2_zca»$, et du chlore, $Z = «e2_zcl»$ ; charge élémentaire $e = «e2_e»$ C.

[IMAGE_6]"""), "Ex2 : énoncé")
pareil(posees(2), [T(r"""1. L’ion calcium $\mathrm{Ca^{2+}}$ provient d’un atome de calcium. Cet atome a-t-il gagné ou perdu des électrons ? Combien ? Donner la composition de l’ion."""),
                   T(r"""2. Mêmes questions pour l’ion chlorure $\mathrm{Cl^-}$, qui provient d’un atome de chlore."""),
                   T(r"""3. Calculer la charge électrique de chacun de ces deux ions, en coulombs."""),
                   T(r"""4. Le chlorure de calcium a pour formule $\mathrm{CaCl_2}$. Expliquer cette formule à l’aide des charges des ions. Une poignée de ce sel contient $«e2_nca»$ ions calcium : combien contient-elle d’ions chlorure ?""")], "Ex2 : questions")
pareil(etapes(2, 1), [T(r"""$Z = «e2_zca»$ : l’atome de calcium a $«e2_zca»$ protons et, neutre, $«e2_zca»$ électrons."""),
                      T(r"""L’ion $\mathrm{Ca^{2+}}$ porte deux charges positives : l’atome a perdu $«e2_cca»$ électrons. Il garde ses $«e2_zca»$ protons et n’a plus que $«e2_zca» - «e2_cca» = «e2_eca»$ électrons.""")], "Ex2 Q1 : étapes")
pareil(resultat(2, 1), T(r"""L’atome de calcium a perdu $«e2_cca»$ électrons : l’ion calcium $\mathrm{Ca^{2+}}$ a $«e2_zca»$ protons et $«e2_eca»$ électrons. C’est un cation."""), "Ex2 Q1 : résultat")
pareil(erreur(2, 1), T(r"""Croire qu’un ion positif a gagné des électrons : $«e2_zca» + «e2_cca» = «e2_err1»$ électrons. Un électron est négatif ; c’est en perdant des électrons que l’atome devient positif : $«e2_zca» - «e2_cca» = «e2_eca»$ électrons."""), "Ex2 Q1 : erreur fréquente")
pareil(etapes(2, 2), [T(r"""$Z = «e2_zcl»$ : l’atome de chlore a $«e2_zcl»$ protons et $«e2_zcl»$ électrons."""),
                      T(r"""L’ion $\mathrm{Cl^-}$ porte une charge négative : l’atome a gagné $«e2_un»$ électron. Il garde ses $«e2_zcl»$ protons et a $«e2_zcl» + «e2_un» = «e2_eca»$ électrons.""")], "Ex2 Q2 : étapes")
pareil(resultat(2, 2), T(r"""L’atome de chlore a gagné $«e2_un»$ électron : l’ion chlorure $\mathrm{Cl^-}$ a $«e2_zcl»$ protons et $«e2_eca»$ électrons. C’est un anion."""), "Ex2 Q2 : résultat")
pareil(erreur(2, 2), T(r"""Retirer l’électron au lieu de l’ajouter : $«e2_zcl» - «e2_un» = «e2_err2»$ électrons. L’ion chlorure est négatif, il a donc plus d’électrons que de protons : $«e2_zcl» + «e2_un» = «e2_eca»$ électrons."""), "Ex2 Q2 : erreur fréquente")
pareil(etapes(2, 3), [T(r"""$$
q = «e2_cca» \times «e2_e» = «e2_qca»\ \text{C}
$$"""),
                      T(r"""L’ion $\mathrm{Cl^-}$ porte une seule charge élémentaire, négative : $q = -«e2_e»$ C.""")], "Ex2 Q3 : étapes")
pareil(resultat(2, 3), T(r"""L’ion calcium $\mathrm{Ca^{2+}}$ porte la charge $+«e2_qca»$ C, et l’ion chlorure $\mathrm{Cl^-}$ la charge $-«e2_e»$ C."""), "Ex2 Q3 : résultat")
pareil(erreur(2, 3), T(r"""Oublier le $«e2_cca»$ de l’ion calcium et lui donner la charge $+«e2_e»$ C. L’ion $\mathrm{Ca^{2+}}$ porte deux charges élémentaires : $«e2_cca» \times «e2_e» = «e2_qca»$ C."""), "Ex2 Q3 : erreur fréquente")
pareil(etapes(2, 4), [T(r"""Un ion $\mathrm{Ca^{2+}}$ porte deux charges positives, un ion $\mathrm{Cl^-}$ une charge négative. Avec deux ions chlorure pour un ion calcium, les charges se compensent : $«e2_cca» - «e2_un» - «e2_un» = «e2_zero»$."""),
                      T(r"""Il y a deux fois plus d’ions chlorure que d’ions calcium :
$$
«e2_cca» \times «e2_nca» = «e2_ncl»
$$""")], "Ex2 Q4 : étapes")
pareil(resultat(2, 4), T(r"""La formule $\mathrm{CaCl_2}$ indique deux ions chlorure pour un ion calcium, ce qui rend le sel neutre. La poignée de sel contient $«e2_ncl»$ ions chlorure."""), "Ex2 Q4 : résultat")
pareil(erreur(2, 4), T(r"""Compter un ion chlorure par ion calcium : chaque paire porterait alors la charge $«e2_cca» - «e2_un» = «e2_un»$, positive, et le sel ne serait pas neutre. Il faut deux ions chlorure pour un ion calcium."""), "Ex2 Q4 : erreur fréquente")
pareil(contexte(3), T(r"""Pour protéger sa vigne du mildiou, une maladie due à un champignon, un viticulteur la pulvérise avec de la bouillie bordelaise. Il la prépare en dissolvant du sulfate de cuivre dans de l’eau, puis en ajoutant de la chaux.

**Document 1 : deux sacs sans étiquette**

Dans sa remise, le viticulteur trouve deux sacs de poudre, A et B, dont les étiquettes sont effacées. L’un contient du sulfate de cuivre, formé d’ions cuivre $\mathrm{Cu^{2+}}$ et d’ions sulfate $\mathrm{SO_4^{2-}}$ ; l’autre du sulfate de fer, un produit contre la mousse des pelouses, formé d’ions fer $\mathrm{Fe^{2+}}$ et d’ions sulfate. Il dissout un peu de chaque poudre dans un tube d’eau, puis ajoute quelques gouttes de soude : un précipité vert apparaît dans le tube A, et un précipité bleu dans le tube B.

**Document 2 : tests d’identification avec la soude**

| Ion | Couleur du précipité |
|---|---|
| ion cuivre $\mathrm{Cu^{2+}}$ | bleu |
| ion fer $\mathrm{Fe^{2+}}$ | vert |
| ion fer $\mathrm{Fe^{3+}}$ | orange |
| ion zinc $\mathrm{Zn^{2+}}$ | blanc |

**Document 3 : données**

- Numéros atomiques : cuivre, $Z = «e3_zcu»$ ; fer, $Z = «e3_zfe»$.
- La solution de sulfate de cuivre a un pH voisin de $«e3_ph1»$. La chaux apporte des ions hydroxyde $\mathrm{HO^-}$ : on en ajoute jusqu’à ce que le pH de la bouillie atteigne $«e3_ph2»$.

[IMAGE_11]"""), "Ex3 : énoncé")
pareil(posees(3), [T(r"""1. Quel sac contient le sulfate de cuivre ? Justifier à l’aide des documents 1 et 2."""),
                   T(r"""2. Donner la composition d’un atome de cuivre, puis celle de l’ion $\mathrm{Cu^{2+}}$. L’atome a-t-il gagné ou perdu des électrons ?"""),
                   T(r"""3. Au bout de quelques minutes à l’air, le précipité vert du tube A devient orange : les ions $\mathrm{Fe^{2+}}$ se sont transformés en ions $\mathrm{Fe^{3+}}$. Combien d’électrons possède chacun de ces deux ions ? Combien d’électrons un ion $\mathrm{Fe^{2+}}$ a-t-il perdus ?"""),
                   T(r"""4. La solution de sulfate de cuivre est-elle acide, neutre ou basique ? Expliquer pourquoi le viticulteur ajoute de la chaux avant de pulvériser la bouillie sur les feuilles.""")], "Ex3 : questions")
pareil(etapes(3, 1), [T(r"""Le précipité du tube B est bleu : d’après le document 2, il révèle les ions cuivre $\mathrm{Cu^{2+}}$."""),
                      T(r"""Le précipité du tube A est vert : il révèle les ions fer $\mathrm{Fe^{2+}}$, donc le sulfate de fer.""")], "Ex3 Q1 : étapes")
pareil(resultat(3, 1), T(r"""Le sac B contient le sulfate de cuivre, dont les ions $\mathrm{Cu^{2+}}$ donnent un précipité bleu avec la soude ; le sac A contient le sulfate de fer."""), "Ex3 Q1 : résultat")
pareil(erreur(3, 1), T(r"""Croire que les ions sulfate donnent la couleur. Les deux poudres en contiennent : dans chacune, un ion sulfate compense la charge d’un ion métallique, $«e3_deux» - «e3_deux» = «e3_zero»$, et les deux précipités seraient alors pareils. Ce sont les ions métalliques qui font la différence : $\mathrm{Cu^{2+}}$ donne du bleu et $\mathrm{Fe^{2+}}$ du vert."""), "Ex3 Q1 : erreur fréquente")
pareil(etapes(3, 2), [T(r"""$Z = «e3_zcu»$ : l’atome de cuivre a $«e3_zcu»$ protons et $«e3_zcu»$ électrons."""),
                      T(r"""L’ion $\mathrm{Cu^{2+}}$ porte deux charges positives : il a $«e3_zcu»$ protons et $«e3_zcu» - «e3_deux» = «e3_ecu»$ électrons.""")], "Ex3 Q2 : étapes")
pareil(resultat(3, 2), T(r"""L’atome de cuivre a $«e3_zcu»$ protons et $«e3_zcu»$ électrons ; l’ion $\mathrm{Cu^{2+}}$ a $«e3_zcu»$ protons et $«e3_ecu»$ électrons : l’atome a perdu $«e3_deux»$ électrons."""), "Ex3 Q2 : résultat")
pareil(erreur(3, 2), T(r"""Enlever deux protons pour obtenir un ion positif : $«e3_zcu» - «e3_deux» = «e3_ecu»$ protons. Un ion se forme sans que le noyau change : ce sont les électrons qui partent, et l’ion garde ses $«e3_zcu»$ protons."""), "Ex3 Q2 : erreur fréquente")
pareil(etapes(3, 3), [T(r"""L’ion $\mathrm{Fe^{2+}}$ a perdu $«e3_deux»$ électrons : il en a $«e3_zfe» - «e3_deux» = «e3_efe2»$."""),
                      T(r"""L’ion $\mathrm{Fe^{3+}}$ a perdu $«e3_trois»$ électrons : il en a $«e3_zfe» - «e3_trois» = «e3_efe3»$.""")], "Ex3 Q3 : étapes")
pareil(resultat(3, 3), T(r"""L’ion $\mathrm{Fe^{2+}}$ possède $«e3_efe2»$ électrons et l’ion $\mathrm{Fe^{3+}}$ $«e3_efe3»$ : en devenant un ion $\mathrm{Fe^{3+}}$, chaque ion $\mathrm{Fe^{2+}}$ a perdu $«e3_un»$ électron."""), "Ex3 Q3 : résultat")
pareil(erreur(3, 3), T(r"""Penser que l’ion $\mathrm{Fe^{3+}}$, plus chargé, a plus d’électrons : $«e3_zfe» + «e3_trois» = «e3_zcu»$. Plus un cation est chargé, plus il a perdu d’électrons : il en a $«e3_zfe» - «e3_trois» = «e3_efe3»$, un de moins que l’ion $\mathrm{Fe^{2+}}$."""), "Ex3 Q3 : erreur fréquente")
pareil(etapes(3, 4), [T(r"""Le pH de la solution de sulfate de cuivre vaut environ $«e3_ph1»$, et $«e3_ph1» < «e3_ph2»$ : la solution est acide."""),
                      T(r"""Les ions hydroxyde $\mathrm{HO^-}$ apportés par la chaux réagissent avec les ions $\mathrm{H^+}$ en excès : le pH monte, jusqu’à $«e3_ph2»$. La bouillie devient neutre.""")], "Ex3 Q4 : étapes")
pareil(resultat(3, 4), T(r"""La solution de sulfate de cuivre est acide. La chaux fait monter son pH jusqu’à $«e3_ph2»$ : la bouillie, devenue neutre, protège la vigne sans brûler ses feuilles."""), "Ex3 Q4 : résultat")
pareil(erreur(3, 4), T(r"""Croire qu’un pH de $«e3_ph1»$ est basique parce que c’est un petit nombre. Une solution est acide quand son pH est inférieur à $«e3_ph2»$ : ici $«e3_ph1» < «e3_ph2»$, la solution de sulfate de cuivre est acide."""), "Ex3 Q4 : erreur fréquente")
# ---------------------------------------------------------------- Méthodes, titres et questions : figés
METHODES = [
    'Le numéro atomique $Z$ est le nombre de protons du noyau. L’atome est neutre : il a autant d’électrons que de protons. Les nucléons sont les protons et les neutrons : le nombre de neutrons est le nombre de nucléons moins $Z$.',
    'Chaque proton porte la charge $+e$ et chaque électron la charge $-e$. On multiplie le nombre de particules par la charge élémentaire, en gardant le signe.',
    'La masse du noyau est le nombre de nucléons multiplié par la masse d’un nucléon ; celle des électrons, le nombre d’électrons multiplié par la masse d’un électron. On compare les deux en les divisant l’une par l’autre.',
    'Pour savoir combien de fois l’atome est plus grand que son noyau, on divise le rayon de l’atome par celui du noyau. On multiplie ensuite le rayon de la bille par ce nombre.',
    'Un atome devient un ion en gagnant ou en perdant des électrons ; son nombre de protons ne change pas. Le nombre de charges écrit en exposant donne le nombre d’électrons échangés : $2+$ signifie deux électrons perdus.',
    'On applique la même méthode : le nombre de protons est donné par $Z$ et ne change pas ; le signe $-$ de l’ion indique un électron gagné.',
    'La charge d’un ion est le nombre de charges écrit en exposant, multiplié par la charge élémentaire $e$, avec le signe de l’ion.',
    'Un solide ionique est électriquement neutre : il porte autant de charges positives que de charges négatives. On cherche combien d’ions chlorure compensent la charge d’un ion calcium.',
    'On compare la couleur de chaque précipité au tableau des tests : la couleur révèle l’ion présent dans le tube, donc la poudre du sac.',
    'Le numéro atomique donne le nombre de protons, et l’atome a autant d’électrons. Le $2+$ de l’ion indique deux électrons perdus ; le nombre de protons ne change pas.',
    'Les deux ions viennent du même atome de fer : ils ont tous les deux $26$ protons. Le nombre de charges positives indique combien d’électrons l’atome a perdus.',
    'On compare le pH à $7$ : en dessous, la solution est acide, avec plus d’ions $\\mathrm{H^+}$ que d’ions $\\mathrm{HO^-}$ ; à $7$, elle est neutre. Les ions $\\mathrm{HO^-}$ de la chaux réagissent avec les ions $\\mathrm{H^+}$ de la solution.',
]
TITRES_ETAPES = [
    'Compter les protons et les électrons',
    'Compter les neutrons',
    'Calculer la charge du noyau',
    'Calculer la charge des électrons',
    'Calculer la masse du noyau',
    'Calculer la masse des électrons',
    'Comparer les deux masses',
    'Comparer les rayons',
    'Agrandir jusqu’à la bille',
    'Composition de l’atome',
    'Composition de l’ion',
    'Composition de l’atome',
    'Composition de l’ion',
    'Charge de l’ion calcium',
    'Charge de l’ion chlorure',
    'Expliquer la formule',
    'Compter les ions chlorure',
    'Lire le tube B',
    'Lire le tube A',
    'Composition de l’atome',
    'Composition de l’ion',
    'Électrons de l’ion fer II',
    'Électrons de l’ion fer III',
    'Comparer le pH à 7',
    'Expliquer le rôle de la chaux',
]
QUESTIONS_POSEES = [
    '1. Donner le nombre de protons, de neutrons et d’électrons de l’atome de titane.',
    '2. Calculer la charge électrique de son noyau, puis celle de l’ensemble de ses électrons. Que peut-on dire de l’atome ?',
    '3. Calculer la masse de son noyau, puis celle de l’ensemble de ses électrons. Où se trouve la masse de l’atome ?',
    '4. Le rayon de l’atome de titane vaut $1{,}5 \\times 10^{-10}$ m, et celui de son noyau $4{,}4 \\times 10^{-15}$ m. Combien de fois l’atome est-il plus grand que son noyau ? Si le noyau était une bille de $1$ cm de rayon, quel serait le rayon de l’atome ?',
    '1. L’ion calcium $\\mathrm{Ca^{2+}}$ provient d’un atome de calcium. Cet atome a-t-il gagné ou perdu des électrons ? Combien ? Donner la composition de l’ion.',
    '2. Mêmes questions pour l’ion chlorure $\\mathrm{Cl^-}$, qui provient d’un atome de chlore.',
    '3. Calculer la charge électrique de chacun de ces deux ions, en coulombs.',
    '4. Le chlorure de calcium a pour formule $\\mathrm{CaCl_2}$. Expliquer cette formule à l’aide des charges des ions. Une poignée de ce sel contient $1{,}8 \\times 10^{23}$ ions calcium : combien contient-elle d’ions chlorure ?',
    '1. Quel sac contient le sulfate de cuivre ? Justifier à l’aide des documents 1 et 2.',
    '2. Donner la composition d’un atome de cuivre, puis celle de l’ion $\\mathrm{Cu^{2+}}$. L’atome a-t-il gagné ou perdu des électrons ?',
    '3. Au bout de quelques minutes à l’air, le précipité vert du tube A devient orange : les ions $\\mathrm{Fe^{2+}}$ se sont transformés en ions $\\mathrm{Fe^{3+}}$. Combien d’électrons possède chacun de ces deux ions ? Combien d’électrons un ion $\\mathrm{Fe^{2+}}$ a-t-il perdus ?',
    '4. La solution de sulfate de cuivre est-elle acide, neutre ou basique ? Expliquer pourquoi le viticulteur ajoute de la chaux avant de pulvériser la bouillie sur les feuilles.',
]
TITRES_QUESTIONS = [
    'La composition de l’atome',
    'Les charges électriques',
    'Les masses',
    'La taille de l’atome',
    'L’ion calcium',
    'L’ion chlorure',
    'La charge des ions',
    'La formule du sel',
    'Le sac de sulfate de cuivre',
    'De l’atome à l’ion cuivre',
    'Du fer II au fer III',
    'Le pH de la bouillie',
]
ok(re.findall(r"^::: methode\n(.*?)\n:::", CORPS, re.S | re.M) == METHODES, "méthodes ≠ attendues")
ok(re.findall(r"^::: etape (.*)$", CORPS, re.M) == TITRES_ETAPES, "titres des étapes ≠ attendus")
ok(re.findall(r"^(\d+\. .*)$", CORPS, re.M) == QUESTIONS_POSEES, "questions posées ≠ attendues")
ok(re.findall(r"^#### Question \d+ : (.*)$", CORPS, re.M) == TITRES_QUESTIONS, "titres des questions corrigées ≠ attendus")
NQ = sum(PAGE["questions"].values())
ok(len(METHODES) == len(QUESTIONS_POSEES) == len(TITRES_QUESTIONS) == NQ and len(TITRES_ETAPES) >= 2 * NQ,
   f"{NQ} méthodes, {NQ} questions, au moins {2 * NQ} étapes")
for k_ in sorted(CO):
    for q_ in range(1, PAGE["questions"][k_] + 1):
        ok(len(etapes(k_, q_)) >= 2, f"Ex{k_} Q{q_} : au moins deux étapes")
        ok(len(re.findall(r"^::: methode$", question(k_, q_), re.M)) == 1 and len(boites(question(k_, q_), "resultat")) == 1
           and len(boites(question(k_, q_), "attention Erreur fréquente")) == 1, f"Ex{k_} Q{q_} : une méthode, un résultat, une erreur fréquente")
        ok(re.search(r"\d", erreur(k_, q_)) is not None, f"Ex{k_} Q{q_} : l’erreur fréquente montre un calcul")
# les méthodes citent les bonnes lois
for i_, morceau in ((0, "Le numéro atomique $Z$ est le nombre de protons du noyau"), (0, "le nombre de neutrons est le nombre de nucléons moins $Z$"),
                    (1, "Chaque proton porte la charge $+e$ et chaque électron la charge $-e$"), (2, "le nombre de nucléons multiplié par la masse d’un nucléon"),
                    (3, "on divise le rayon de l’atome par celui du noyau"), (4, "son nombre de protons ne change pas"),
                    (4, "$2+$ signifie deux électrons perdus"), (5, "le signe $-$ de l’ion indique un électron gagné"),
                    (6, "multiplié par la charge élémentaire $e$, avec le signe de l’ion"), (7, "Un solide ionique est électriquement neutre"),
                    (8, "la couleur révèle l’ion présent dans le tube"), (9, "Le $2+$ de l’ion indique deux électrons perdus"),
                    (10, "ils ont tous les deux $26$ protons"), (11, "On compare le pH à $7$"),
                    (11, "Les ions $\\mathrm{HO^-}$ de la chaux réagissent avec les ions $\\mathrm{H^+}$ de la solution")):
    ok(morceau in (METHODES[i_] if len(METHODES) > i_ else ""), f"méthode {i_ + 1} : « {morceau[:40]} »")
ok(TITRES_ETAPES[:2] == ["Compter les protons et les électrons", "Compter les neutrons"] and "Expliquer la formule" in TITRES_ETAPES
   and "Expliquer le rôle de la chaux" in TITRES_ETAPES and TITRES_ETAPES[-2] == "Comparer le pH à 7", "titres des étapes")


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


CONVERSIONS = [(0, None), (1, None), (2, None), (100, None)]       # 100 : cm → m
NOMBRES = {
    1: deux((Z1, None), (A1, None), (N1, None), (E_, "C"), (MN1, "kg"), (ME1, "kg"), (RA1, "m"), (RN1, "m"), (arr_sci(Q1, 2), "C"),
            (arr_sci(MNO1, 2), "kg"), (arr_sci(MEL1, 2), "kg"), (arr(RAPM1, -3), None), (arr_sci(RR1, 1), None), (arr(RR1, -3), None), (BI1, "cm"),
            (RAG1, "m"), (arr_sci(RR1, 1) * BI1, "cm"), (TE1, "m"), (3, None), (3 * TE1, "m"), (arr_sci(2 * Q1, 2), "C"), (arr_sci(ERR13, 2), "kg"),
            (arr_sci(ERR14, 1), None)),
    2: deux((ZCA2, None), (ZCL2, None), (CCA2, None), (E_, "C"), (ECA2, None), (ECL2, None), (QCA2, "C"), (-QCL2, "C"), (NCA2, None), (NCL2, None),
            (ZCA2 + CCA2, None), (ZCL2 + CCL2, None)),
    3: deux((ZCU3, None), (ZFE3, None), (ECU3, None), (EFE23, None), (EFE33, None), (PH13, None), (PH23, None), (CCU3, None),
            (FIG.EX3_CHARGE_FE3, None), (ZFE3 + FIG.EX3_CHARGE_FE3, None)),
}


def inventaire(zone, liste, ou):
    si_ok, nus_ok = permis(liste + CONVERSIONS)
    zone = re.sub(r"^\*[^*\n]+\*$", " ", zone, flags=re.M)                        # ligne de thème (relue plus loin)
    zone = re.sub(r"^(?:\d+\. |#### Question \d+ :)", " ", zone, flags=re.M)     # numéros des questions (relus plus loin)
    zone = re.sub(r"\[IMAGE_\d+\]|\{Collège\}|\*\*Document \d", " ", zone)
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


LUS_MIN = {1: 67, 2: 61, 3: 56}
for k in sorted(EN):
    lus_ = inventaire(EN[k] + CO[k], NOMBRES[k], f"Ex{k}")
    ok(lus_ >= LUS_MIN[k], f"Ex{k} : {lus_} nombres relus")
# grandeurs écrites dans les corrigés : seulement celles dont la dimension est connue
for k in sorted(CO):
    for g_ in re.findall(r"(?<![\\\w{])([A-Za-z](?:_\{?\\?\w+(?:\{\w+\})?\}?)?'?)(?:\^2)?\s*&?=", CO[k]):
        ok(norm(g_).strip() in SYMB_DIM, f"Ex{k} : grandeur inconnue {g_}")
# classes citées : la 3e seulement
CLASSES = r"\b(CP|CE1|CE2|CM1|CM2|Sixième|6e|Cinquième|5e|Quatrième|4e|Troisième|3e|Seconde|2de|Première|1re|Terminale|Tle)\b"
for champ in ("titre", "titreSeo", "titreCourt", "description", "chapo", "resume", "theme"):
    classes = re.findall(CLASSES, INFO[champ])
    ok(set(classes) <= {"3e"}, f"{champ} : classes citées {classes}")
ok("3e" in INFO["titre"] and "3e" in INFO["titreSeo"] and INFO["theme"].startswith("3e · "), "la 3e dans le titre, le titre Google et le thème")
LIENS = ("La [liste des ions courants](/ressources-gratuites/physique-chimie/ions-courants/) donne la formule, la charge et le test de chaque ion, le "
         "[tableau périodique](/ressources-gratuites/physique-chimie/tableau-periodique/) le numéro atomique de chaque élément, et les "
         "[formules de physique-chimie du brevet](/ressources-gratuites/physique-chimie/formules-physique-chimie-brevet/) rassemblent celles de toute "
         "l’année de 3e.")
ok(LIENS in CORPS, "paragraphe des liens : texte des liens")
ok(not re.findall(CLASSES, CORPS.replace(LIENS, "")), "classes citées dans la page")
# ce que les liens annoncent : formules, charges et tests des ions ; numéros atomiques ; formules du brevet
PAGE_ = lambda s_: (FRONT / "contenu" / s_ / "formulaire.md").read_text(encoding="utf-8")     # noqa: E731
IC_, TP_, FB_ = PAGE_("physique-chimie/ions-courants"), PAGE_("physique-chimie/tableau-periodique"), PAGE_("physique-chimie/formules-physique-chimie-brevet")
ok("## V. Reconnaître un ion : les tests d’identification {Collège}" in IC_ and "## I. Atomes, ions, cations et anions {Collège}" in IC_
   and "numéro atomique" in TP_ and "brevet" in FB_ and "$\\mathrm{Cu^{2+}}$" in FB_, "liens : contenu des pages liées")
# physique et chimie : ce que disent les corrigés
for morceau, ou_ in (("Les neutrons n’ont pas de charge", CO[1]), ("les deux charges se compensent, l’atome est électriquement neutre", CO[1]),
                     ("La masse de l’atome est concentrée dans son noyau", CO[1]), ("Les neutrons ont presque la même masse que les protons", CO[1]),
                     ("l’atome a une structure lacunaire", CO[1]), ("c’est en perdant des électrons que l’atome devient positif", CO[2]),
                     ("il a donc plus d’électrons que de protons", CO[2]), ("les charges se compensent", CO[2]),
                     ("Ce sont les ions métalliques qui font la différence", CO[3]), ("Un ion se forme sans que le noyau change", CO[3]),
                     ("Plus un cation est chargé, plus il a perdu d’électrons", CO[3]), ("la solution est acide", CO[3]),
                     ("protège la vigne sans brûler ses feuilles", CO[3])):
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
    'prothese-de-hanche-en-titane': ['tige en titane', 'tête de la prothèse', 'fémur', 'atome de titane', 'numéro atomique : $Z = 22$',
                                     'noyau : $48$ nucléons'],
    'composition-de-l-atome-de-titane': ['modèle qui n’est pas à l’échelle', '$22$ protons', '$48 - 22 = 26$ neutrons', '$22$ électrons',
                                         'noyau : $48$ nucléons'],
    'charge-du-noyau-et-des-electrons': ['noyau : $+3{,}52 \\times 10^{-18}$ C', 'électrons : $-3{,}52 \\times 10^{-18}$ C', '$0$', 'somme : $0$ C',
                                         'atome neutre', '$10^{-18}$ C'],
    'masse-du-noyau-et-des-electrons': ['noyau : $8{,}02 \\times 10^{-26}$ kg', 'électrons : $2{,}00 \\times 10^{-29}$ kg',
                                        'barre de $0{,}002$ cm, trop fine pour être vue', '$1$ cm pour $10^{-26}$ kg'],
    'l-atome-est-presque-vide': ['trois terrains de football de $105$ m', 'rayon de l’atome : $340$ m',
                                 'noyau : une bille de $1$ cm, un point à cette échelle', 'électrons : très loin, et du vide entre les deux',
                                 '$1$ cm pour $50$ m'],
    'sel-de-deneigement-sur-la-route': ['chlorure de calcium :', 'ions $\\mathrm{Ca^{2+}}$ et $\\mathrm{Cl^-}$', 'route enneigée'],
    'formation-de-l-ion-calcium': ['atome de calcium', '$20$ protons', '$20$ électrons', 'ion $\\mathrm{Ca^{2+}}$', '$20$ protons', '$18$ électrons',
                                   'perd $2$ électrons', '$20 - 2 = 18$ électrons'],
    'formation-de-l-ion-chlorure': ['atome de chlore', '$17$ protons', '$17$ électrons', 'ion $\\mathrm{Cl^-}$', '$17$ protons', '$18$ électrons',
                                    'gagne $1$ électron', '$17 + 1 = 18$ électrons'],
    'charge-des-ions-calcium-et-chlorure': ['$\\mathrm{Ca^{2+}}$ : $2$ charges $+e$', '$\\times\\ 1{,}6 \\times 10^{-19}$ C',
                                            '$q = +3{,}2 \\times 10^{-19}$ C', '$\\mathrm{Cl^-}$ : $1$ charge $-e$', 'charge $-e$',
                                            '$q = -1{,}6 \\times 10^{-19}$ C', '$e = 1{,}6 \\times 10^{-19}$ C'],
    'neutralite-du-chlorure-de-calcium': ['$\\mathrm{Cl^-}$', '$\\mathrm{Ca^{2+}}$', '$\\mathrm{Cl^-}$', '$+2 - 1 - 1 = 0$ : sel neutre',
                                          'tailles des ions respectées', '$1{,}8 \\times 10^{23}$ ions $\\mathrm{Ca^{2+}}$', '$\\times\\ 2$',
                                          '$3{,}6 \\times 10^{23}$ ions $\\mathrm{Cl^-}$'],
    'deux-sacs-et-deux-tubes': ['A', 'B', 'deux sacs sans étiquette', 'tube A', 'tube B', 'après la soude', 'la vigne'],
    'tests-a-la-soude': ['tube A', 'précipité vert', 'ions $\\mathrm{Fe^{2+}}$', 'sac A : sulfate de fer', 'tube B', 'précipité bleu',
                         'ions $\\mathrm{Cu^{2+}}$', 'sac B : sulfate de cuivre'],
    'de-l-atome-de-cuivre-a-l-ion-cuivre': ['atome de cuivre', '$29$ protons', '$29$ électrons', 'ion $\\mathrm{Cu^{2+}}$', '$29$ protons',
                                            '$27$ électrons', 'perd $2$ électrons', '$29 - 2 = 27$ électrons'],
    'du-fer-ii-au-fer-iii': ['à l’air, quelques minutes', 'ion $\\mathrm{Fe^{2+}}$', '$26$ protons', '$24$ électrons', 'ion $\\mathrm{Fe^{3+}}$',
                             '$26$ protons', '$23$ électrons', 'perd $1$ électron'],
    'echelle-de-ph-de-la-bouillie': ['$0$', '$1$', '$2$', '$3$', '$4$', '$5$', '$6$', '$7$', '$8$', '$9$', '$10$', '$11$', '$12$', '$13$', '$14$',
                                     'sulfate de cuivre : pH $4$, acide', 'bouillie : pH $7$, neutre', '+ chaux : ions $\\mathrm{HO^-}$', 'acide',
                                     'basique'],
    'carte-exercices-atomes-et-ions': ['Atomes et ions', 'Exercices corrigés · 3e', 'Le titane d’une prothèse', 'Le sel de déneigement',
                                       'Type brevet : la bouillie bordelaise'],
}
ok(list(TEXTES) == noms_fig, "figures : liste ou ordre ≠ TEXTES")
for nom, attendus in TEXTES.items():
    ok(textes(code.get(nom, "")) == attendus, f"{nom} : textes du schéma ≠ attendus ({textes(code.get(nom, ''))[:4]}…)")
NFIG = 16
CODE = [code.get(n_, "") for n_ in noms_fig] + [""] * (NFIG - len(noms_fig))
NOM = noms_fig + [""] * (NFIG - len(noms_fig))
ok(len(noms_fig) == NFIG, f"{NFIG} figures")
PLUS, MOINS, MASSE, LONGUEUR, GRIS = "cPlus", "cMoins", "otGreenDark", "otNavy", "otMuted"


def boites_de(c_):
    """Encadrés des calculs en chaîne : (couleur du cadre, texte)."""
    lignes_ = c_.splitlines()
    res = []
    for i_, l_ in enumerate(lignes_[:-1]):
        m_ = re.match(r"\\draw\[([^,\]]+), line width=1pt, fill=white, rounded corners=4pt\] " + PT + " rectangle " + PT + ";$", l_)
        n_ = re.match(r"\\node\[[^\]]*\] at " + PT + r" \{(.*)\};$", lignes_[i_ + 1])
        if m_ and n_:
            res.append((m_.group(1), n_.group(3)))
    return res


def couleur(n_):
    m_ = re.search(r"text=([^,\]]+)", n_[0])
    return m_.group(1) if m_ else ""


def dans(n_, r_):
    return r_[1] < n_[1] < r_[3] and r_[2] < n_[2] < r_[4]


# --- énoncés : aucune réponse, aucun calcul (seule la donnée « Z = 22 » est écrite avec un signe égal)
REPONSES = {
    NOM[0]: [fr(N1), sci(Q1, 2), sci(MNO1, 2), sci(MEL1, 2), fr(RAG1), r"protons?", r"neutrons?", r"électrons?"],
    NOM[5]: [fr(ECA2), sci(QCA2, 1), sci(NCL2, 1), r"électrons?", r"neutre", r"perd", r"gagne"],
    NOM[10]: [fr(ECU3), fr(EFE23), fr(EFE33), r"cuivre", r"fer", r"Cu", r"Fe", r"sulfate", r"acide", r"neutre"],
}
for nom, reps in REPONSES.items():
    tout = " ".join(textes(code.get(nom, ""))) + " " + next((f["alt"] for f in INFO["figures"] if f["nom"] == nom), "")
    tout_txt = tout.replace("\\,", " ").replace("{,}", ",")
    for rep in reps:
        if re.fullmatch(r"[\w?]+", rep) and not rep.isdigit():
            ok(not re.search(rf"\b{rep}\b", tout), f"{nom} : l’énoncé donne une réponse ({rep})")
            continue
        for forme_ in {rep, rep.replace("\\,", " ").replace("{,}", ",")}:
            ok(not re.search(rf"(?<![\w,{{}}\\]){re.escape(forme_)}(?![\w,{{}}])", tout if "\\" in forme_ or "{" in forme_ else tout_txt),
               f"{nom} : l’énoncé donne une réponse ({forme_})")
    ok(not re.search(r"=|\\approx|≈|\\times|\\div|×|÷", re.sub(r"\$?Z = \d+\$?", "", tout)), f"{nom} : pas de calcul dans l’image de l’énoncé")

# --- couleurs : protons et charges positives en rouge, électrons et charges négatives en bleu, masses en vert, longueurs en bleu marine
nb_coul = Counter()
for nom, c_ in code.items():
    if nom == INFO["vignette"]:
        continue
    dans_boites = {t_ for _, t_ in boites_de(c_)}
    for n_ in noeuds(c_):
        t_, coul_ = n_[3], couleur(n_)
        if t_ in dans_boites:
            continue
        if coul_ == GRIS:
            nb_coul["gris"] += 1
            continue
        if "proton" in t_:
            nb_coul["protons"] += 1
            ok(coul_ == PLUS, f"{nom} : « {t_} » n’est pas en rouge")
        if "électron" in t_:
            nb_coul["électrons"] += 1
            ok(coul_ == (MASSE if t_.endswith("$ kg") else MOINS), f"{nom} : « {t_} » n’est pas de la couleur attendue")
        if t_.endswith("$ kg") and not t_.startswith("$1$ cm pour"):
            nb_coul["masses"] += 1
            ok(coul_ == MASSE, f"{nom} : la masse « {t_} » n’est pas en vert")
        if t_.endswith("$ C"):
            nb_coul["charges"] += 1
            attendu_ = PLUS if re.search(r"\$\+\d|\\times\\ ", t_) else MOINS if re.search(r"\$-\d", t_) else "otInk"
            ok(coul_ == attendu_, f"{nom} : la charge « {t_} » en {coul_} (attendu {attendu_})")
        if t_.endswith("$ m") and not t_.startswith("$1$ cm pour"):
            nb_coul["longueurs"] += 1
            ok(coul_ == LONGUEUR, f"{nom} : la longueur « {t_} » n’est pas en bleu marine")
        if t_ in (r"$\mathrm{Ca^{2+}}$", r"$\mathrm{Cl^-}$"):
            nb_coul["ions"] += 1
            ok(coul_ == (PLUS if "+" in t_ else MOINS), f"{nom} : l’ion « {t_} » n’est pas de la couleur de sa charge")
    for coul_, t_ in boites_de(c_):
        nb_coul["encadrés"] += 1
        attendu_ = PLUS if ("Ca^" in t_ or "= +" in t_) else MOINS if ("Cl^" in t_ or "= -" in t_) else "?"
        ok(coul_ == attendu_, f"{nom} : encadré « {t_} » en {coul_} (attendu {attendu_})")
ok(all(nb_coul[c_] >= n_ for c_, n_ in (("protons", 9), ("électrons", 12), ("masses", 2), ("charges", 4), ("longueurs", 1), ("ions", 3), ("encadrés", 6), ("gris", 10))),
   f"textes colorés lus : {dict(nb_coul)}")
DEFINIES = set(re.findall(r"\\definecolor\{(c[A-Z]\w*)\}", FIG.PREAMBULE_EXTRA))
LETS = dict(re.findall(r"\\colorlet\{(f[A-Z]\w*)\}\{(\w+)", FIG.PREAMBULE_EXTRA))
ok(len(set(re.findall(r"\\definecolor\{c[A-Z]\w*\}\{HTML\}\{(\w{6})\}", FIG.PREAMBULE_EXTRA))) == len(DEFINIES) == 13, "couleurs toutes différentes")
UTILISEES = set()
for nom, c_ in code.items():
    utilisees = set(re.findall(r"\b(c[A-Z][A-Za-z]*)\b", c_)) | {LETS[f_] for f_ in re.findall(r"\b(f[A-Z][A-Za-z]*)\b", c_) if f_ in LETS}
    UTILISEES |= utilisees
    ok(set(re.findall(r"\b(c[A-Z][A-Za-z]*)\b", c_)) <= DEFINIES and set(re.findall(r"\b(f[A-Z][A-Za-z]*)\b", c_)) <= set(LETS),
       f"{nom} : couleur inconnue")
ok(UTILISEES >= DEFINIES, f"couleurs définies et jamais utilisées : {DEFINIES - UTILISEES}")

# --- échelles des dessins
ok(FIG.EX1_CHARGE_CM == F(1, 2) * 10 ** 18 and FIG.EX1_MASSE_CM == 10 ** 26 and FIG.EX1_TERRAIN_CM == F(1, 50) and FIG.EX2_ION_CM == F(6, 10) / 181
   and FIG.EX3_PH_CM == F(55, 100), "échelles : 0,5 cm pour 10⁻¹⁸ C, 1 cm pour 10⁻²⁶ kg, 1 cm pour 50 m, 0,6 cm pour le rayon de Cl⁻, 0,55 cm par unité de pH")


def barre_echelle(c_, longueur, texte, quoi):
    """Barre d'échelle « \\draw[otInk, line width=1pt] (a) -- (b) … » de la longueur voulue, et son texte."""
    b_ = re.findall(rf"\\draw\[otInk, line width=1pt\] {PT} -- {PT} ", c_)
    ok(len(b_) == 1 and proche(math.hypot(float(b_[0][2]) - float(b_[0][0]), float(b_[0][3]) - float(b_[0][1])), longueur) and texte in textes(c_),
       f"{quoi} : barre d’échelle de {longueur:.2f} cm, « {texte} »")


# --- Exercice 1 : modèle de l'atome (nucléons et électrons comptés), charges, masses, atome agrandi
c_ = CODE[1]
nuage_ = [ce_ for ce_ in cercles(c_) if ce_[0] == "fNuage"]
pro_ = [ce_ for ce_ in cercles(c_) if "fill=cPlus" in ce_[0] and proche(ce_[3], 0.09)]
neu_ = [ce_ for ce_ in cercles(c_) if "fill=fNeutron" in ce_[0] and proche(ce_[3], 0.09)]
ele_ = [ce_ for ce_ in cercles(c_) if ce_[0] == MOINS and proche(ce_[3], 0.07)]
ok(len(nuage_) == 1, f"{NOM[1]} : le nuage d’électrons")
ok(len(pro_) == Z1 and len(neu_) == N1 and len(ele_) == Z1, f"{NOM[1]} : {len(pro_)} protons, {len(neu_)} neutrons, {len(ele_)} électrons dessinés (attendu 22, 26, 22)")
if nuage_ and pro_ and ele_:
    cx_, cy_, R_ = nuage_[0][1], nuage_[0][2], nuage_[0][3]
    nuc_ = pro_ + neu_
    rn_ = max(math.hypot(x - cx_, y - cy_) for _, x, y, _ in nuc_) + 0.09
    ok(rn_ < 0.85, f"{NOM[1]} : les nucléons serrés au centre ({rn_:.2f} cm)")
    ok(all(rn_ + 0.25 < math.hypot(x - cx_, y - cy_) < R_ - 0.07 for _, x, y, _ in ele_), f"{NOM[1]} : les électrons dans le nuage, loin du noyau")
    ok(min(math.hypot(a[1] - b[1], a[2] - b[2]) for i_, a in enumerate(nuc_) for b in nuc_[i_ + 1:]) >= 0.18 - 0.003, f"{NOM[1]} : les nucléons ne se chevauchent pas")
    ok(min(math.hypot(a[1] - b[1], a[2] - b[2]) for i_, a in enumerate(ele_) for b in ele_[i_ + 1:]) >= 0.25, f"{NOM[1]} : les électrons bien séparés")
    gx_, gy_ = sum(x for _, x, _, _ in pro_) / len(pro_) - cx_, sum(y for _, _, y, _ in pro_) / len(pro_) - cy_
    ok(math.hypot(gx_, gy_) < 0.1, f"{NOM[1]} : protons et neutrons mêlés dans le noyau")
ok(noeud(c_, f"${Z1}$ protons")[0] != "" and noeud(c_, f"${A1} - {Z1} = {N1}$ neutrons")[0] != "" and noeud(c_, f"${Z1}$ électrons")[0] != "",
   f"{NOM[1]} : légende 22 protons, 48 − 22 = 26 neutrons, 22 électrons")
ok("modèle qui n’est pas à l’échelle" in textes(c_), f"{NOM[1]} : le modèle est dit « pas à l’échelle »")
c_ = CODE[2]
K1Q = float(FIG.EX1_CHARGE_CM)
bp_ = [r_ for r_ in rectangles(c_) if "fill=cPlus!35" in r_[0]]
bm_ = [r_ for r_ in rectangles(c_) if "fill=cMoins!35" in r_[0]]
axe_ = [s_ for s_ in segments(c_) if s_[0] == "otInk, line width=0.9pt" and proche(s_[2], s_[4])]
ok(len(bp_) == len(bm_) == len(axe_) == 1, f"{NOM[2]} : deux barres de charge et la ligne du zéro")
if len(bp_) == len(bm_) == len(axe_) == 1:
    y0_ = axe_[0][2]
    ok(proche(bp_[0][2], y0_) and proche(bp_[0][4] - y0_, K1Q * float(Q1)) and proche(bm_[0][2], y0_) and proche(y0_ - bm_[0][4], K1Q * float(Q1)),
       f"{NOM[2]} : +3,52 × 10⁻¹⁸ C vers le haut et −3,52 × 10⁻¹⁸ C vers le bas, à l’échelle, depuis le zéro")
    ok(axe_[0][1] < bp_[0][1] < bp_[0][3] < bm_[0][1] < bm_[0][3] < axe_[0][3], f"{NOM[2]} : les deux barres posées sur la ligne du zéro")
barre_echelle(c_, K1Q * 1e-18, "$10^{-18}$ C", NOM[2])
ok(noeud(c_, f"noyau : $+{sci(Q1, 2)}$ C")[0] != "" and noeud(c_, f"électrons : $-{sci(Q1, 2)}$ C")[0] != "", f"{NOM[2]} : charges du noyau et des électrons")
c_ = CODE[3]
K1M = float(FIG.EX1_MASSE_CM)
bn_ = [r_ for r_ in rectangles(c_) if r_[0] == "otInk, line width=0.8pt, fill=otGreen!45"]
be_ = [r_ for r_ in rectangles(c_) if r_[0] == "otGreen!45"]
ok(len(bn_) == len(be_) == 1, f"{NOM[3]} : barre du noyau et barre des électrons")
if len(bn_) == len(be_) == 1:
    ok(proche(bn_[0][3] - bn_[0][1], K1M * float(MNO1)) and proche(be_[0][3] - be_[0][1], K1M * float(MEL1)) and proche(bn_[0][1], be_[0][1]),
       f"{NOM[3]} : barres de 8,02 cm et 0,002 cm, à l’échelle, partant du même bord")
barre_echelle(c_, K1M * 1e-26, "$1$ cm pour $10^{-26}$ kg", NOM[3])
ok(f"barre de ${fr(K1M * MEL1, 3)}$ cm, trop fine pour être vue" in textes(c_), f"{NOM[3]} : la barre des électrons, trop fine")
c_ = CODE[4]
K1T = float(FIG.EX1_TERRAIN_CM)
ter_ = sorted(r_ for r_ in rectangles(c_) if "fill=cTerrain" in r_[0])
cot_ = cotes(c_)
ok(len(ter_) == 3 and all(proche(r_[3] - r_[1], K1T * TE1) for r_ in ter_) and all(proche(ter_[j_][3], ter_[j_ + 1][1]) for j_ in range(2)),
   f"{NOM[4]} : trois terrains de 105 m bout à bout, à l’échelle")
ok(len(cot_) == 1 and proche(cot_[0][3] - cot_[0][1], K1T * float(RAG1)) and proche(cot_[0][2], cot_[0][4]), f"{NOM[4]} : rayon de 340 m à l’échelle")
if len(ter_) == 3 and len(cot_) == 1:
    ok(proche(cot_[0][1], ter_[0][1]) and ter_[2][3] < cot_[0][3] < ter_[2][3] + K1T * TE1, f"{NOM[4]} : le rayon part du bord du premier terrain et dépasse les trois")
    arc_ = re.findall(rf"\\draw\[cMoins, line width=0\.9pt, dash pattern=on 3pt off 2pt\] {PT} arc\[start angle=0, end angle={NBX}, radius={NBX}\];", c_)
    ok(len(arc_) == 1 and proche(float(arc_[0][0]), cot_[0][3]) and proche(float(arc_[0][1]), cot_[0][2]) and proche(float(arc_[0][3]), cot_[0][3] - cot_[0][1]),
       f"{NOM[4]} : l’arc du bord de l’atome est centré sur le noyau")
    ok(any(ce_[0] == PLUS and proche(ce_[1], cot_[0][1]) and proche(ce_[2], cot_[0][2]) for ce_ in cercles(c_)), f"{NOM[4]} : le noyau au centre, un point")
barre_echelle(c_, 1.0, f"$1$ cm pour ${fr(1 / FIG.EX1_TERRAIN_CM)}$ m", NOM[4])
ok(f"rayon de l’atome : ${fr(RAG1)}$ m" in textes(c_) and f"trois terrains de football de ${fr(TE1)}$ m" in textes(c_), f"{NOM[4]} : textes du rayon et des terrains")


# --- formation des ions : fiches, flèche, électrons qui partent ou arrivent
def formation(rang, titre_g, titre_d, z, e_g, e_d):
    c_ = CODE[rang]
    fi_ = sorted((r_ for r_ in rectangles(c_) if r_[0] == "otInk, line width=0.9pt, fill=white, rounded corners=4pt"), key=lambda r_: r_[1])
    ok(len(fi_) == 2, f"{NOM[rang]} : deux fiches")
    if len(fi_) != 2:
        return
    for r_, titre_, e_ in ((fi_[0], titre_g, e_g), (fi_[1], titre_d, e_d)):
        ok(any(n_[3] == titre_ and proche(n_[1], (r_[1] + r_[3]) / 2) and n_[2] > r_[4] for n_ in noeuds(c_)), f"{NOM[rang]} : titre « {titre_} » sur sa fiche")
        ok(any(n_[3] == f"${z}$ protons" and dans(n_, r_) for n_ in noeuds(c_)) and any(n_[3] == f"${e_}$ électrons" and dans(n_, r_) for n_ in noeuds(c_)),
           f"{NOM[rang]} : « {titre_} » : {z} protons et {e_} électrons")
    n_e = abs(e_g - e_d)
    perd_ = e_d < e_g
    fl_ = [s_ for s_ in fleches(c_, "otInk") if "line width=1.2pt" in s_[0]]
    ok(len(fl_) == 1 and fi_[0][3] < fl_[0][1] < fl_[0][3] < fi_[1][1] and proche(fl_[0][2], fl_[0][4]), f"{NOM[rang]} : la flèche va d’une fiche à l’autre sans les toucher")
    texte_ = (f"perd ${n_e}$ électron" if perd_ else f"gagne ${n_e}$ électron") + ("s" if n_e > 1 else "")
    ok(any(n_[3] == texte_ and couleur(n_) == MOINS for n_ in noeuds(c_)), f"{NOM[rang]} : « {texte_} » en bleu")
    pe_ = [s_ for s_ in fleches(c_, MOINS)]
    ok(len(pe_) == n_e and all((s_[4] > s_[2]) == perd_ for s_ in pe_), f"{NOM[rang]} : {n_e} électron(s) qui {'partent' if perd_ else 'arrivent'}")
    if fl_:
        dots_ = [ce_ for ce_ in cercles(c_) if ce_[0] == MOINS and proche(ce_[3], 0.07) and ce_[2] > fl_[0][2] + 0.3]
        ok(len(dots_) == n_e and all(fl_[0][1] < ce_[1] < fl_[0][3] for ce_ in dots_), f"{NOM[rang]} : {n_e} électron(s) dessiné(s) au-dessus de la flèche")


formation(6, "atome de calcium", r"ion $\mathrm{Ca^{2+}}$", ZCA2, ZCA2, ECA2)
ok(f"${ZCA2} - {CCA2} = {ECA2}$ électrons" in textes(CODE[6]), f"{NOM[6]} : 20 − 2 = 18 électrons")
formation(7, "atome de chlore", r"ion $\mathrm{Cl^-}$", ZCL2, ZCL2, ECL2)
ok(f"${ZCL2} + {-CCL2} = {ECL2}$ électrons" in textes(CODE[7]), f"{NOM[7]} : 17 + 1 = 18 électrons")
formation(12, "atome de cuivre", r"ion $\mathrm{Cu^{2+}}$", ZCU3, ZCU3, ECU3)
ok(f"${ZCU3} - {CCU3} = {ECU3}$ électrons" in textes(CODE[12]), f"{NOM[12]} : 29 − 2 = 27 électrons")
formation(13, r"ion $\mathrm{Fe^{2+}}$", r"ion $\mathrm{Fe^{3+}}$", ZFE3, EFE23, EFE33)

# --- Exercice 2 : charges des ions en chaîne, neutralité du sel avec les vraies tailles des ions
c_ = CODE[8]
ok([t_ for _, t_ in boites_de(c_)] == [r"$\mathrm{Ca^{2+}}$ : $2$ charges $+e$", f"$q = +{sci(QCA2, 1)}$ C", r"$\mathrm{Cl^-}$ : $1$ charge $-e$",
                                         f"$q = -{sci(-QCL2, 1)}$ C"], f"{NOM[8]} : encadrés des charges ({[t_ for _, t_ in boites_de(c_)]})")
ok(f"$e = {sci(E_, 1)}$ C" in textes(c_), f"{NOM[8]} : rappel de e")
c_ = CODE[9]
icl_ = sorted(ce_ for ce_ in cercles(c_) if ce_[0] == "cMoins, line width=1pt, fill=cMoins!18")
ica_ = [ce_ for ce_ in cercles(c_) if ce_[0] == "cPlus, line width=1pt, fill=cPlus!18"]
ok(len(icl_) == 2 and len(ica_) == 1, f"{NOM[9]} : deux ions chlorure et un ion calcium")
if len(icl_) == 2 and len(ica_) == 1:
    a_, b_, ca_ = icl_[0], icl_[1], ica_[0]
    ok(proche(a_[3], b_[3]) and proche(a_[3], float(FIG.EX2_ION_CM) * FIG.R_CL) and proche(ca_[3] / a_[3], FIG.R_CA2 / FIG.R_CL, 0.004),
       f"{NOM[9]} : rayons des ions dans le rapport 100 / 181")
    ok(proche(a_[2], ca_[2]) and proche(b_[2], ca_[2]) and a_[1] < ca_[1] < b_[1] and proche(ca_[1] - a_[1], a_[3] + ca_[3], 0.004)
       and proche(b_[1] - ca_[1], b_[3] + ca_[3], 0.004), f"{NOM[9]} : l’ion calcium entre les deux ions chlorure, qui se touchent")
    for ce_ in (a_, b_):
        ok(any(n_[3] == r"$\mathrm{Cl^-}$" and proche(n_[1], ce_[1]) and proche(n_[2], ce_[2]) for n_ in noeuds(c_)), f"{NOM[9]} : Cl⁻ écrit au centre de son ion")
    ok(any(n_[3] == r"$\mathrm{Ca^{2+}}$" and proche(n_[1], ca_[1]) and proche(n_[2], ca_[2] + ca_[3] + 0.08) and "anchor=south" in n_[0] for n_ in noeuds(c_)),
       f"{NOM[9]} : Ca²⁺ écrit juste au-dessus de son ion, trop petit pour le contenir")
ok(f"${fr(CCA2, 0)} - {fr(-CCL2)} - {fr(-CCL2)} = 0$ : sel neutre".replace("$2", "$+2") in textes(c_), f"{NOM[9]} : +2 − 1 − 1 = 0")
ok([t_ for _, t_ in boites_de(c_)] == [f"${sci(NCA2, 1)}$ ions $\\mathrm{{Ca^{{2+}}}}$", f"${sci(NCL2, 1)}$ ions $\\mathrm{{Cl^-}}$"]
   and r"$\times\ 2$" in textes(c_), f"{NOM[9]} : 1,8 × 10²³ ions Ca²⁺, × 2, 3,6 × 10²³ ions Cl⁻")


# --- Exercice 3 : tubes et précipités de la bonne couleur, fer II puis fer III, échelle de pH
def prec_x(c_, coul):
    return [ce_[1] for ce_ in cercles(c_) if ce_[0] == coul]


COUL_TEST = {"bleu": "cPrecBleu", "vert": "cPrecVert", "orange": "cPrecOrange"}
for rang_ in (10, 11):
    c_ = CODE[rang_]
    for tube_, obs_ in (("A", "vert"), ("B", "bleu")):
        xt_ = [n_[1] for n_ in noeuds(c_) if n_[3] == f"tube {tube_}"]
        xp_ = prec_x(c_, COUL_TEST[obs_])
        ok(len(xt_) == 1 and len(xp_) == 1 and proche(xt_[0], xp_[0]), f"{NOM[rang_]} : précipité {obs_} dans le tube {tube_}")
    ok(not prec_x(c_, "cPrecOrange"), f"{NOM[rang_]} : pas de précipité orange")
ok(sorted(n_[3] for n_ in noeuds(CODE[10]) if n_[3] in ("A", "B")) == ["A", "B"], f"{NOM[10]} : les sacs A et B")
c_ = CODE[11]
for tube_, lignes_ in (("A", [("cPrecVert", "précipité vert"), ("otInk", r"ions $\mathrm{Fe^{2+}}$"), (GRIS, "sac A : sulfate de fer")]),
                       ("B", [("cPrecBleu", "précipité bleu"), ("otInk", r"ions $\mathrm{Cu^{2+}}$"), (GRIS, f"sac {SAC_CU3} : sulfate de cuivre")])):
    xt_ = [n_[1] for n_ in noeuds(c_) if n_[3] == f"tube {tube_}"]
    col_ = sorted((n_ for n_ in noeuds(c_) if xt_ and proche(n_[1], xt_[0]) and n_[3] != f"tube {tube_}"), key=lambda n_: -n_[2])
    ok([(couleur(n_), n_[3]) for n_ in col_] == lignes_, f"{NOM[11]} : sous le tube {tube_} ({[(couleur(n_), n_[3]) for n_ in col_]})")
c_ = CODE[13]
for titre_, coul_ in ((r"ion $\mathrm{Fe^{2+}}$", "cPrecVert"), (r"ion $\mathrm{Fe^{3+}}$", "cPrecOrange")):
    xt_ = [n_[1] for n_ in noeuds(c_) if n_[3] == titre_]
    ok(len(xt_) == 1 and prec_x(c_, coul_) == xt_ and TESTS3.get("".join(re.search(r"\{(\w+)\^\{(\d)", titre_).groups())) == next(k_ for k_, v_ in COUL_TEST.items() if v_ == coul_),
       f"{NOM[13]} : précipité de la couleur de « {titre_} », au-dessus de sa fiche")
ok("à l’air, quelques minutes" in textes(c_), f"{NOM[13]} : le passage à l’air")
c_ = CODE[14]
KPH = float(FIG.EX3_PH_CM)
cases_ = sorted((r_ for r_ in rectangles(c_) if re.fullmatch(r"(red|orange|yellow|green|cyan|blue|violet)[\w!]*", r_[0])), key=lambda r_: r_[1])
ok(len(cases_) == 14 and all(proche(r_[3] - r_[1], KPH) for r_ in cases_) and all(proche(cases_[j_][3], cases_[j_ + 1][1]) for j_ in range(13)),
   f"{NOM[14]} : 14 cases de 0,55 cm, bout à bout")
if len(cases_) == 14:
    x0_ = cases_[0][1]
    ok(all(re.match(r"(red|orange|yellow)", r_[0]) for r_ in cases_[:6]) and cases_[7][0].startswith("green")
       and all(re.match(r"(cyan|blue|violet)", r_[0]) for r_ in cases_[9:]), f"{NOM[14]} : rouge côté acide, vert vers 7, bleu et violet côté basique")
    for p_ in range(15):
        ok(any(n_[3] == f"${p_}$" and proche(n_[1], x0_ + KPH * p_) for n_ in noeuds(c_)), f"{NOM[14]} : graduation {p_}")
    haut_ = cases_[0][4]
    fl_ = sorted(fleches(c_, "otInk"), key=lambda s_: s_[1])
    ok(len(fl_) == 2 and all(proche(s_[1], s_[3]) and s_[4] < s_[2] and haut_ < s_[4] < haut_ + 0.1 for s_ in fl_)
       and proche(fl_[0][1], x0_ + KPH * PH13) and proche(fl_[1][1], x0_ + KPH * PH23), f"{NOM[14]} : flèches sur pH 4 et pH 7")
    ok(f"sulfate de cuivre : pH ${PH13}$, acide" in textes(c_) and f"bouillie : pH ${PH23}$, neutre" in textes(c_), f"{NOM[14]} : textes des deux pH")
    cb_ = re.findall(rf"\\draw\[otInk, line width=0\.9pt, -\{{Stealth\[length=2mm\]\}}\] {PT} to\[bend right=35\] {PT};", c_)
    ok(len(cb_) == 1 and proche(float(cb_[0][0]), x0_ + KPH * PH13) and proche(float(cb_[0][2]), x0_ + KPH * PH23), f"{NOM[14]} : la chaux fait passer de pH 4 à pH 7")
    ok(any(n_[3] == "acide" and n_[1] < x0_ + 7 * KPH for n_ in noeuds(c_)) and any(n_[3] == "basique" and n_[1] > x0_ + 7 * KPH for n_ in noeuds(c_)),
       f"{NOM[14]} : acide à gauche de 7, basique à droite")
    ok(proche(x0_ + 7 * KPH, (cases_[0][1] + cases_[-1][3]) / 2), f"{NOM[14]} : 7 au milieu de l’échelle")

# --- valeurs écrites dans les schémas des corrigés : celles recalculées
for rang_, val_ in ((1, fr(Z1)), (1, fr(N1)), (1, fr(A1)), (2, sci(Q1, 2)), (3, sci(MNO1, 2)), (3, sci(MEL1, 2)), (4, fr(RAG1)), (4, fr(TE1)),
                    (4, fr(BI1)), (6, fr(ZCA2)), (6, fr(ECA2)), (6, fr(CCA2)), (7, fr(ZCL2)), (7, fr(ECL2)), (8, sci(QCA2, 1)), (8, sci(E_, 1)),
                    (8, sci(-QCL2, 1)), (9, sci(NCA2, 1)), (9, sci(NCL2, 1)), (12, fr(ZCU3)), (12, fr(ECU3)), (13, fr(ZFE3)), (13, fr(EFE23)),
                    (13, fr(EFE33)), (14, fr(PH13)), (14, fr(PH23))):
    ok(re.search(rf"(?<![\d,}}]){re.escape(val_)}(?![\d{{])", " ".join(textes(CODE[rang_]))) is not None, f"{NOM[rang_]} : valeur {val_} absente du schéma")

# --- descriptions des images (exactes)
ALTS_ATTENDUS = [
    'Une prothèse de hanche en titane, avec sa tige plantée dans le fémur et sa tête sphérique, et la fiche de l’atome de titane : numéro atomique Z = 22, 48 nucléons dans le noyau',
    'Modèle de l’atome de titane, qui n’est pas à l’échelle : un noyau de 22 protons et 26 neutrons, soit 48 nucléons, entouré de 22 électrons',
    'Deux barres de même longueur, l’une vers le haut pour la charge du noyau, +3,52 × 10⁻¹⁸ C, l’autre vers le bas pour celle des électrons, −3,52 × 10⁻¹⁸ C : leur somme est nulle, l’atome est neutre',
    'Deux barres à l’échelle de 1 cm pour 10⁻²⁶ kg : celle du noyau mesure 8,02 cm, pour 8,02 × 10⁻²⁶ kg, celle des électrons 0,002 cm, pour 2,00 × 10⁻²⁹ kg, trop fine pour être vue ; le noyau est environ 4 000 fois plus lourd',
    'Si le noyau était une bille de 1 cm de rayon, l’atome aurait un rayon de 340 m : la bille à côté de trois terrains de football de 105 m mis bout à bout, à l’échelle de 1 cm pour 50 m ; entre le noyau et les électrons, il y a du vide',
    'Une saleuse répand du chlorure de calcium sur une route enneigée ; le sel est formé d’ions calcium Ca²⁺ et d’ions chlorure Cl⁻',
    'L’atome de calcium, 20 protons et 20 électrons, perd 2 électrons et devient l’ion calcium Ca²⁺, 20 protons et 18 électrons',
    'L’atome de chlore, 17 protons et 17 électrons, gagne 1 électron et devient l’ion chlorure Cl⁻, 17 protons et 18 électrons',
    'Calculs en chaîne : l’ion Ca²⁺ porte deux charges élémentaires, 2 × 1,6 × 10⁻¹⁹ = 3,2 × 10⁻¹⁹ C ; l’ion Cl⁻ porte une charge négative, −1,6 × 10⁻¹⁹ C',
    'Un ion calcium Ca²⁺ entouré de deux ions chlorure Cl⁻ : +2 − 1 − 1 = 0, le sel est neutre ; donc 2 × 1,8 × 10²³ = 3,6 × 10²³ ions chlorure',
    'Deux sacs sans étiquette, A et B, et deux tubes après ajout de soude : un précipité vert dans le tube A, un précipité bleu dans le tube B ; à côté, une vigne',
    'Le tube A, précipité vert, révèle les ions fer Fe²⁺ : sulfate de fer ; le tube B, précipité bleu, révèle les ions cuivre Cu²⁺ : le sac B contient le sulfate de cuivre',
    'L’atome de cuivre, 29 protons et 29 électrons, perd 2 électrons et devient l’ion cuivre Cu²⁺, 29 protons et 27 électrons',
    'À l’air, le précipité vert devient orange : l’ion Fe²⁺, 26 protons et 24 électrons, perd 1 électron et devient l’ion Fe³⁺, 26 protons et 23 électrons',
    'Une échelle de pH de 0 à 14, à l’échelle : la solution de sulfate de cuivre, pH 4, est acide ; la chaux apporte des ions hydroxyde HO⁻ et la bouillie monte à pH 7, neutre',
    'Aperçu : exercices corrigés sur les atomes et les ions en 3e, avec un modèle d’atome et un tube à essais',
]
ok([f["alt"] for f in INFO["figures"]] == ALTS_ATTENDUS, "descriptions des images ≠ attendues")


def txt(x, d=None):
    return fr(x, d).replace("\\,", " ").replace("{,}", ",")


SUP_ = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")


def usci(x, d):
    m_ = re.fullmatch(r"(.*) \\times 10\^\{(-?\d+)\}", sci(x, d))
    return f"{m_.group(1).replace('{,}', ',')} × 10{m_.group(2).translate(SUP_)}"


AL_ = {f["nom"]: f["alt"] for f in INFO["figures"]}
for i_, m_ in ((0, f"numéro atomique Z = {Z1}, {A1} nucléons dans le noyau"),
               (1, f"un noyau de {Z1} protons et {N1} neutrons, soit {A1} nucléons, entouré de {Z1} électrons"), (1, "qui n’est pas à l’échelle"),
               (2, f"+{usci(Q1, 2)} C"), (2, f"−{usci(Q1, 2)} C"),
               (3, f"celle du noyau mesure {txt(K1M * MNO1, 2)} cm, pour {usci(MNO1, 2)} kg, celle des électrons {txt(K1M * MEL1, 3)} cm, pour {usci(MEL1, 2)} kg"),
               (3, f"environ {txt(RAPM1, -3)} fois plus lourd"),
               (4, f"une bille de {txt(BI1)} cm de rayon, l’atome aurait un rayon de {txt(RAG1)} m"), (4, f"trois terrains de football de {txt(TE1)} m"),
               (4, f"1 cm pour {txt(1 / FIG.EX1_TERRAIN_CM)} m"), (5, "d’ions calcium Ca²⁺ et d’ions chlorure Cl⁻"),
               (6, f"{ZCA2} protons et {ZCA2} électrons, perd {CCA2} électrons et devient l’ion calcium Ca²⁺, {ZCA2} protons et {ECA2} électrons"),
               (7, f"{ZCL2} protons et {ZCL2} électrons, gagne {-CCL2} électron et devient l’ion chlorure Cl⁻, {ZCL2} protons et {ECL2} électrons"),
               (8, f"{CCA2} × {usci(E_, 1)} = {usci(QCA2, 1)} C"), (8, f"−{usci(-QCL2, 1)} C"),
               (9, f"+{CCA2} − {-CCL2} − {-CCL2} = 0"), (9, f"{CCA2} × {usci(NCA2, 1)} = {usci(NCL2, 1)} ions chlorure"),
               (10, "un précipité vert dans le tube A, un précipité bleu dans le tube B"), (11, f"le sac {SAC_CU3} contient le sulfate de cuivre"),
               (12, f"{ZCU3} protons et {ZCU3} électrons, perd {CCU3} électrons et devient l’ion cuivre Cu²⁺, {ZCU3} protons et {ECU3} électrons"),
               (13, f"l’ion Fe²⁺, {ZFE3} protons et {EFE23} électrons, perd {EFE23 - EFE33} électron et devient l’ion Fe³⁺, {ZFE3} protons et {EFE33} électrons"),
               (14, f"pH {PH13}, est acide"), (14, f"monte à pH {PH23}, neutre")):
    ok(m_ in AL_.get(NOM[i_], ""), f"{NOM[i_]} : description « {m_[:60]} » absente ou fausse")
ok(AL_.get(INFO["vignette"], "").startswith("Aperçu : "), "description de la carte")

# --- FAQ : figée, exemples recalculés, absents des exercices, questions uniques sur le site
FAQ_ATTENDUE = [
    ['Comment trouver le nombre de protons, de neutrons et d’électrons d’un atome ?',
     'Le numéro atomique Z donne le nombre de protons, et l’atome a autant d’électrons que de protons. Le nombre de neutrons est le nombre de nucléons moins Z : l’atome d’aluminium (Z = 13, 27 nucléons) a 13 protons, 13 électrons et 27 − 13 = 14 neutrons.'],
    ['Comment se forme un ion ?',
     'Un atome qui perd des électrons devient un ion positif, ou cation ; un atome qui en gagne devient un ion négatif, ou anion. Le nombre de protons ne change pas : l’atome de sodium (Z = 11) perd un électron et devient l’ion Na⁺, avec 11 protons et 11 − 1 = 10 électrons.'],
    ['Comment calculer la charge électrique d’un ion ?',
     'On multiplie le nombre de charges de l’ion par la charge élémentaire, e = 1,6 × 10⁻¹⁹ C, avec le signe de l’ion. L’ion aluminium Al³⁺ porte trois charges positives : q = 3 × 1,6 × 10⁻¹⁹ = 4,8 × 10⁻¹⁹ C.'],
    ['Pourquoi dit-on que l’atome est essentiellement vide ?',
     'Le noyau est des dizaines de milliers de fois plus petit que l’atome, et presque toute la masse y est concentrée ; entre le noyau et les électrons, il n’y a rien. L’atome d’hydrogène est environ 60 000 fois plus grand que son noyau : on dit que l’atome a une structure lacunaire.'],
    ['Quels sont les tests d’identification des ions au collège ?',
     'On ajoute quelques gouttes d’un réactif à la solution et on observe la couleur du précipité. Avec la soude : bleu pour l’ion cuivre Cu²⁺, vert pour l’ion fer Fe²⁺, orange pour l’ion fer Fe³⁺, blanc pour l’ion zinc Zn²⁺. Avec le nitrate d’argent : précipité blanc qui noircit à la lumière pour l’ion chlorure Cl⁻.'],
    ['Quel est le lien entre le pH et les ions d’une solution ?',
     'Une solution acide, de pH inférieur à 7, contient plus d’ions hydrogène H⁺ que d’ions hydroxyde HO⁻ ; une solution basique, de pH supérieur à 7, plus d’ions HO⁻ que d’ions H⁺ ; une solution neutre, de pH égal à 7, autant des deux. Diluer une solution acide dans l’eau fait monter son pH vers 7.'],
]
ok(INFO["faq"] == FAQ_ATTENDUE, "FAQ ≠ attendue")
REP_FAQ = " ".join(r_ for _, r_ in INFO["faq"])
# aluminium Z = 13 (27 nucléons), sodium Z = 11, Al³⁺ ; hydrogène : rayon de Bohr 5,29 × 10⁻¹¹ m, rayon du proton 8,4 × 10⁻¹⁶ m
ok(27 - 13 == 14 and 11 - 1 == 10 and 3 * E_ == F(48, 10) * F(10) ** -19 and arr(F(529, 100) * F(10) ** -11 / (F(84, 10) * F(10) ** -16), -4) == 60000,
   "FAQ : exemples recalculés")
ok("(Z = 13, 27 nucléons) a 13 protons, 13 électrons et 27 − 13 = 14 neutrons" in REP_FAQ and "11 protons et 11 − 1 = 10 électrons" in REP_FAQ
   and "q = 3 × 1,6 × 10⁻¹⁹ = 4,8 × 10⁻¹⁹ C" in REP_FAQ and "environ 60 000 fois plus grand que son noyau" in REP_FAQ, "FAQ : exemples écrits")
ok("Le numéro atomique Z donne le nombre de protons" in REP_FAQ and "Le nombre de protons ne change pas" in REP_FAQ and "e = 1,6 × 10⁻¹⁹ C" in REP_FAQ
   and "structure lacunaire" in REP_FAQ and "bleu pour l’ion cuivre Cu²⁺, vert pour l’ion fer Fe²⁺, orange pour l’ion fer Fe³⁺, blanc pour l’ion zinc Zn²⁺" in REP_FAQ
   and "de pH inférieur à 7, contient plus d’ions hydrogène H⁺ que d’ions hydroxyde HO⁻" in REP_FAQ, "FAQ : les lois du cours")
PLAT = re.sub(r"\\[,;]", " ", CORPS.replace("{,}", ",")).replace("$", "")
for deja in ("aluminium", "sodium", "hydrogène", "4,8", "60 000", "13", "Al", "Na"):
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

EXAMEN = "Type brevet"
NEX = len(PAGE["questions"])
ok(len(INFO["titreSeo"]) <= 65, f"titreSeo trop long ({len(INFO['titreSeo'])})")
ok(140 <= len(INFO["description"]) <= 160, f"description : {len(INFO['description'])} caractères")
ok(all(re.search(rf"\b{NEX} exercices\b", INFO[c_]) for c_ in ("description", "chapo", "resume")) and NEX == 3, "nombre d'exercices annoncé : 3")
ok(INFO["niveaux"] == ["Collège"] and INFO["theme"] == "3e · Atomes et ions" and INFO.get("section") == "3e" and "chapitresLies" not in INFO
   and "anciennesAdresses" not in INFO, "niveau, thème et classe")
ok(ICI.parent.name == "exercices-corriges-physique-chimie" and INFO["slug"] == SLUG == "atomes-et-ions-3e"
   and INFO["titreCourt"] == "Atomes et ions", "rubrique, adresse et titre court")
ok(INFO["titre"] == "Atomes et ions : exercices corrigés (3e)" and "type brevet" in TEXTE.lower(), "titre ; exercice type brevet en 3e")
ok(INFO["titreSeo"] == "Atomes et ions : exercices corrigés 3e, tests des ions", "titre pour les moteurs de recherche")
ok(INFO["chapo"] == "Donner la composition d’un atome, calculer la charge de son noyau, comparer la masse du noyau et des électrons, mesurer le vide "
   "de l’atome, expliquer la formation d’un ion et la formule d’un sel, puis un exercice type brevet sur la bouillie bordelaise, avec les tests "
   "d’identification et le pH : 3 exercices de physique-chimie corrigés pas à pas, avec un schéma à chaque question."
   and INFO["resume"] == "3 exercices : atome de titane, ions du sel, tests des ions, type brevet", "chapeau et résumé")
ok(INFO["description"] == "3 exercices corrigés sur les atomes et les ions en 3e : composition, charge, masse et taille de l’atome, formation d’un ion, "
   "tests, pH et type brevet.", "description")
ok(INFO["ordre"] == 28 and INFO["vignette"] == "carte-exercices-atomes-et-ions", "ordre et vignette")
ordres = {json.loads(p_.read_text(encoding="utf-8").split("\n---\n")[0].removeprefix("---\n")).get("ordre")
          for p_ in (FRONT / "contenu" / "exercices-corriges-physique-chimie").glob("*/formulaire.md") if p_.parent.name != SLUG}
ok(INFO["ordre"] not in ordres, f"ordre déjà pris par une autre page ({sorted(o for o in ordres if o is not None)})")
ok(len(INFO["motsCles"]) == len(set(INFO["motsCles"])) >= 10 and INFO["motsCles"][0] == "atomes et ions exercices corrigés"
   and {"exercice atome 3e corrigé", "exercice ion 3e corrigé", "composition d’un atome exercice", "nombre de protons neutrons électrons",
        "formation d’un ion exercice", "charge électrique d’un ion", "masse du noyau et des électrons", "l’atome est essentiellement vide",
        "test d’identification des ions exercice", "ions et pH 3e exercice", "atomes et ions exercice type brevet"} <= set(INFO["motsCles"]), "mots-clés")
ok(INFO["typeRessource"] == ["Exercices corrigés", "Exercice"] and INFO["publie"] == INFO["modifie"] == "2026-12-14", "type de ressource, dates")
ok(len(re.findall(r"^## Exercice \d+ : .* \{Collège\}$", CORPS, re.M)) == NEX, f"{NEX} exercices de niveau Collège")
TABLEAU = CORPS.split("| Exercice | Thème | Niveau |\n|---|---|---|\n", 1)[-1].split("\n\n", 1)[0]
niveaux = re.findall(r"^\| (\d) \| [^|]+ \| ([^|]+) \|$", TABLEAU, re.M)
ok([k for k, _ in niveaux] == [str(k_) for k_ in range(1, NEX + 1)], "tableau des exercices")
for k, niv in niveaux:
    ok(re.search(rf"^## Exercice {k} :.*\n\n\*[^*\n]*· {re.escape(niv.strip())} ·", CORPS, re.M) is not None, f"Ex{k} : niveau du tableau ≠ niveau de l'exercice")
for k, th in re.findall(r"^\| (\d) \| ([^|]+) \| [^|]+ \|$", TABLEAU, re.M):
    titre_ = th.strip() if k != str(NEX) else f"{EXAMEN} – {th.strip()}"
    ok(f"## Exercice {k} : {titre_} {{Collège}}" in CORPS, f"Ex{k} : thème du tableau ≠ titre")
ok([niv.strip() for _, niv in niveaux] == ["Facile", "Moyen", EXAMEN], f"niveaux : Facile, Moyen, {EXAMEN}")
THEMES = [
    '*Composition, charge, masse et taille d’un atome · Facile · 15 minutes*',
    '*Formation d’un ion, charge électrique, neutralité · Moyen · 20 minutes*',
    '*Tests d’identification, composition d’un ion, pH · Type brevet · 30 minutes*',
]
ok(re.findall(r"^\*[^*\n]+\*$", CORPS, re.M) == THEMES, "lignes de thème des exercices")
ok([int(m_) for m_ in re.findall(r"· (\d+) minutes\*$", CORPS, re.M)] == [15, 20, 30], "durées conseillées : 15, 20 et 30 minutes")
for k in sorted(EN):
    ok([int(n_) for n_ in re.findall(r"^(\d+)\. ", EN[k], re.M)] == list(range(1, QUESTIONS[k] + 1)), f"Ex{k} : numéros des questions posées")
    ok([int(n_) for n_ in re.findall(r"^#### Question (\d+) :", CO[k], re.M)] == list(range(1, QUESTIONS[k] + 1)), f"Ex{k} : numéros des questions corrigées")
figs = INFO["figures"]
appels = [int(k) for k in re.findall(r"\[IMAGE_(\d+)\]", CORPS)]
ok(appels == list(range(1, len(figs))) and len(figs) == NFIG, f"appels d'images {appels} pour {len(figs)} figures")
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
ok("[ABONNEMENT]" in CORPS and CORPS.index("## Exercice 2") < CORPS.index("[ABONNEMENT]") < CORPS.index("## Exercice 3")
   and CORPS.index("[ABONNEMENT]") > CORPS.index("[FIN_CORRECTION]", CORPS.index("## Exercice 2")), "abonnement après la correction de l’exercice 2")
ok(CORPS.count("[CORRECTION]") == CORPS.count("[FIN_CORRECTION]") == NEX
   and all(l_ in ("[CORRECTION]", "[FIN_CORRECTION]") for l_ in re.findall(r"^.*\[(?:FIN_)?CORRECTION\].*$", CORPS, re.M)), f"{NEX} corrections repliées, marqueurs seuls sur leur ligne")
ok("«" not in CORPS and "»" not in CORPS, "pas de guillemets dans les exercices")
# MathJax : un « [ » en tête de ligne d'un bloc aligned est lu comme argument optionnel et disparaît : il doit être entre accolades
for bloc_ in re.findall(r"\\begin\{aligned\}(.*?)\\end\{aligned\}", CORPS, re.S):
    for ligne_ in re.split(r"\\\\", bloc_):
        ok(not ligne_.lstrip().startswith("["), f"bloc aligned : ligne qui commence par « [ », effacée par MathJax ({ligne_.strip()[:40]})")
ok(INFO["liees"] == ["physique-chimie/ions-courants", "physique-chimie/tableau-periodique",
                     "physique-chimie/formules-physique-chimie-brevet", "physique-chimie/unites-si-constantes-physiques"], "pages liées")
for chemin in INFO["liees"]:
    ok((FRONT / "contenu" / chemin / "formulaire.md").exists(), f"page liée introuvable : {chemin}")
# lien retour : la page de la quantité de matière (Seconde) renvoie vers celle-ci, à la fin de son texte d'introduction
LIEN_RETOUR = (f"Au collège, les [exercices corrigés sur les atomes et les ions](/ressources-gratuites/exercices-corriges-physique-chimie/{SLUG}/) "
               "revoient la composition d’un atome, la formation d’un ion et la masse du noyau.")
PM_T = (FRONT / "contenu" / "exercices-corriges-physique-chimie" / "quantite-de-matiere-seconde" / "formulaire.md").read_text(encoding="utf-8")
retour = json.loads(PM_T.split("\n---\n")[0].removeprefix("---\n"))
ok(f"exercices-corriges-physique-chimie/{SLUG}" in retour.get("liees", []), "lien retour absent : quantité de matière (Seconde)")
ok(PM_T.count(LIEN_RETOUR) == 1 and PM_T.count(f"/exercices-corriges-physique-chimie/{SLUG}/") == 1
   and PM_T.index(LIEN_RETOUR) < PM_T.index("## Exercice 1"), "lien retour : une phrase dans l’introduction de la page de la quantité de matière")
for lien in re.findall(r"\]\((/ressources-gratuites/[^)]*)\)", CORPS):
    ok(lien.endswith("/"), f"lien sans « / » final : {lien}")
    ok((FRONT / "contenu" / lien.removeprefix("/ressources-gratuites/").strip("/") / "formulaire.md").exists(), f"lien mort : {lien}")
ok(len(re.findall(r"\]\((/ressources-gratuites/[^)]*)\)", CORPS)) == 3, "trois liens dans le texte")
# redirection des anciens chapitres « les constituants de l'atome » et « les ions et le pH » (3e)
retraits = (FRONT / "scripts" / "ressources" / "retraits.mjs").read_text(encoding="utf-8")
bloc_r = re.search(rf"'{SLUG}': \[(.*?)\]", retraits, re.S)
CHAP = {"3e/les-constituants-de-l-atome", "3e/les-ions-et-le-ph"}
ok(bloc_r is not None and set(re.findall(r"'([^']+)'", bloc_r.group(1))) == CHAP, "retraits.mjs : les chapitres de l’atome et des ions ne sont pas redirigés vers la page")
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
ok(len(formules) >= 197, f"formules lues : {len(formules)}")
for f_ in formules:
    ok(not re.search(r"(?<![\\A-Za-z])(imes|frac|dfrac|times|div|approx|text|mathrm|qquad|quad|left|right|sqrt|longrightarrow|cdot|rho|max|textcolor)\b", f_),
       f"commande LaTeX sans antislash : {f_[:40]}")
    ok(f_.count("{") == f_.count("}") and len(re.findall(r"\\left(?![a-z])", f_)) == len(re.findall(r"\\right(?![a-z])", f_)),
       f"accolades ou parenthèses déséquilibrées : {f_[:40]}")
# unités : une grandeur physique n'est jamais écrite sans son unité dans un encadré « résultat »
UNITES_TXT = r"(?:C|kg|m|cm|km)"
AVEC_UNITE = {arr_sci(Q1, 2), arr_sci(MNO1, 2), arr_sci(MEL1, 2), RAG1, QCA2, E_, 3 * TE1}
nb_res_ = 0
for k in sorted(CO):
    for r_ in boites(CO[k], "resultat"):
        nb_res_ += 1
        for m in re.finditer(r"\$([^$]*\d[^$]*)\$(?!\s*" + UNITES_TXT + r"(?![\w]))", r_):
            nums_ = [t_[1][0] for t_ in jetons(m.group(1)) if t_[0] == "num"]
            ok(not nums_ or nums_[-1] not in AVEC_UNITE, f"Ex{k} : résultat sans unité ({m.group(1)})")
ok(nb_res_ == sum(PAGE["questions"].values()), f"un résultat par question ({nb_res_})")
# écriture scientifique : une mantisse entre 1 et 10 dans les résultats
for k in sorted(CO):
    for r_ in boites(CO[k], "resultat"):
        for mant in re.findall(r"(\d+(?:\{,\}\d+)?) \\times 10\^", r_):
            ok(1 <= float(mant.replace("{,}", ".")) < 10, f"Ex{k} : résultat en écriture scientifique mal normalisée ({mant})")
# composition des ions écrite dans les corrigés : protons = Z, électrons = Z − charge
for k_, ion_, z_, e_ in ((2, "Ca^{2+}", ZCA2, ECA2), (2, "Cl^-", ZCL2, ECL2), (3, "Cu^{2+}", ZCU3, ECU3), (3, "Fe^{2+}", ZFE3, EFE23), (3, "Fe^{3+}", ZFE3, EFE33)):
    ok(z_ - e_ == {"Ca^{2+}": 2, "Cl^-": -1, "Cu^{2+}": 2, "Fe^{2+}": 2, "Fe^{3+}": 3}[ion_], f"Ex{k_} : composition de {ion_}")
# contextes : pas déjà dans les pages liées, les autres pages de physique-chimie ni les chapitres de l'atome, des ions et du pH du site
CHANTIER = FRONT / "cours" / "format_v1" / "chantier"
chapitres = []
for dossier, num in (("3e-pc", "518"), ("3e-pc", "519"), ("3e-pc", "520"), ("3e-pc", "521"), ("4e-pc", "537"), ("5e-pc", "554")):
    d_ = next(CHANTIER.joinpath(dossier).glob(f"{num}_*"), None)
    ok(d_ is not None, f"chapitre {num} introuvable")
    if d_:
        chapitres += [p_.read_text(encoding="utf-8") for p_ in d_.glob("*.txt")]
ok(len(chapitres) >= 15, f"chapitres du site : cours, fiches et exercices lus ({len(chapitres)})")
ok(any("lacunaire" in c_ for c_ in chapitres) and any("précipité" in c_ for c_ in chapitres),
   "chapitres du site : ceux de l’atome et des ions sont bien lus")
autres = [(FRONT / "contenu" / chemin / "formulaire.md").read_text(encoding="utf-8") for chemin in INFO["liees"]]
autres += [p_.read_text(encoding="utf-8") for p_ in (FRONT / "contenu" / "exercices-corriges-physique-chimie").glob("*/formulaire.md") if p_.parent.name != SLUG]
autres += [p_.read_text(encoding="utf-8") for p_ in (FRONT / "contenu" / "physique-chimie").glob("*/formulaire.md")]
for autre in autres + chapitres:
    autre = autre.replace(LIEN_RETOUR, "")
    for propre in ("prothèse", "hanche", "fémur", "déneigement", "saleuse", "route enneigée", "bouillie bordelaise", "mildiou"):
        ok(not re.search(rf"(?<![\w]){re.escape(propre)}(?![\w])", autre, re.I), f"contexte déjà présent dans une page voisine ou un chapitre : {propre}")
# données : jamais celles des exercices des chapitres
for donnee in (r"Z = 13\b", r"Z = 11\b", r"\$27\$ nucléons", r"Z = 79", r"\$197\$"):
    ok(not re.search(donnee, CORPS), f"donnée d’un exercice d’un chapitre ou de la FAQ reprise : {donnee}")
STATS_MIN = {'egalites': 33, 'arrondis': 6, 'comparaisons': 2, 'symboles': 6}
ok(all(stats[k_] >= v_ for k_, v_ in STATS_MIN.items()), f"relations lues : {stats}")
print(f"{controles} contrôles ({stats['egalites']} égalités, {stats['arrondis']} arrondis, {stats['comparaisons']} comparaisons, "
      f"{stats['unites']} avec unités des deux côtés, {stats['symboles']} unités de grandeurs nommées, {stats['nommees']} relations entre grandeurs nommées, "
      f"{stats['puissances']} avec une puissance de 10 calculée), {len(erreurs)} erreur(s)")
for e_ in erreurs[:40]:
    print("  ✗", e_)
sys.exit(1 if erreurs else 0)
