# -*- coding: utf-8 -*-
"""Vérification de la page « Puissance et énergie électrique : exercices corrigés (3e) ».

    python -X utf8 contenu/exercices-corriges-physique-chimie/puissance-et-energie-electrique-3e/verifier.py

1. Chaque relation entre grandeurs écrite dans la page, la FAQ, les textes des
   images et les schémas (« = », « ≈ », « < », « > » et « , soit ») est
   recalculée en fractions exactes, AVEC SES UNITÉS (V, A, mA, W, kW, J, Wh,
   kWh, s, min, h, €, km) : des watts ne sont jamais égaux à des ampères, des
   kilowattheures sont convertis en joules. Une égalité doit être exacte, un
   « ≈ » l'arrondi au dernier chiffre écrit, une comparaison vraie. Une
   grandeur nommée en tête de chaîne (P, U, I, E, t, d et leurs indices)
   impose son unité.
2. Les données sont les mêmes dans les énoncés et dans figures.py ; chaque
   énoncé, chaque étape, chaque résultat et chaque erreur fréquente est
   réécrit à partir des seules données ; chaque nombre écrit dans un exercice
   est une donnée, un résultat ou une conversion de cet exercice.
3. Les schémas sont fidèles : barres des puissances et frise de la soirée à
   l'échelle, cadran de l'intensité (aiguille et zone rouge à leur place),
   jauge de la batterie, frise de la nuit (heures creuses et durées de
   recharge), appareils en dérivation sur le secteur ; textes et descriptions
   des images exacts ; les images des énoncés ne donnent pas les réponses.
4. Référencement et forme de la page (3 exercices, « Type brevet » en
   dernier), redirection de l'ancien chapitre, lien retour, contextes absents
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
_P = (1, 2, -3, 0, 0, 0)
_U = (1, 2, -3, 0, -1, 0)
_I = (0, 0, 0, 0, 1, 0)
_E = (1, 2, -2, 0, 0, 0)
SYMB_PAGE = {**{p_: _P for p_ in ("P", "P1", "P2", "Pmax", "P'")}, "U": _U, **{i_: _I for i_ in ("I", "Imax", "I'")}, "E": _E,
             **{t_: (0, 0, 1, 0, 0, 0) for t_ in ("t", "t1", "t2")}, "d": (0, 1, 0, 0, 0, 0)}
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
pareil(RAPPEL[0] if RAPPEL else "", '- **Valeurs nominales** : la plaque signalétique d’un appareil indique sa **tension nominale**, en volts (V), et sa **puissance nominale**, en watts (W), celle qu’il reçoit quand il est branché sous sa tension nominale.\n- **Puissance électrique** : $P = U \\times I$, avec $P$ en watts (W), $U$ en volts (V) et $I$ en ampères (A). On en tire $I = \\dfrac{P}{U}$. Et $1$ kW $= 1\\,000$ W.\n- **Énergie électrique** : $E = P \\times t$, en joules (J) si $P$ est en watts et $t$ en secondes, en kilowattheures (kWh) si $P$ est en kilowatts et $t$ en heures. Et $1$ kWh $= 3{,}6 \\times 10^{6}$ J.\n- **Coût** : on multiplie l’énergie consommée, en kilowattheures, par le prix d’un kilowattheure.\n- **Montage en dérivation** : les appareils d’une maison sont branchés en dérivation ; chacun reçoit la tension du secteur, $230$ V, et leurs puissances, comme leurs intensités, s’ajoutent.\n- **Sécurité** : une intensité trop grande fait chauffer les fils. On ne dépasse jamais l’intensité maximale d’une multiprise ; le disjoncteur coupe le courant en cas de surintensité.', "rappel du cours")
CONSEIL = boites(CORPS, "conseil")
ok(len(CONSEIL) == 1, "un seul encadré de conseils")
pareil(CONSEIL[0] if CONSEIL else "", '- Les exercices vont des **valeurs nominales d’un appareil** à un **exercice type brevet** : un appareil à raclette, la multiprise de la buvette d’un tournoi de handball, puis la recharge d’une voiture électrique, qui rassemble tout.\n- Cherchez chaque exercice **seul, au brouillon**, puis ouvrez la correction détaillée : elle donne la méthode, chaque étape, le résultat et l’erreur fréquente à éviter.\n- Chaque calcul suit la **rédaction attendue au brevet** : la formule, les valeurs **dans les bonnes unités** (watts ou kilowatts, secondes ou heures), le résultat avec son unité, puis une phrase de conclusion.', "conseils de l’introduction")
for morceau in ("sa **tension nominale**, en volts (V), et sa **puissance nominale**, en watts (W)", "$P = U \\times I$", "On en tire $I = \\dfrac{P}{U}$",
                "$1$ kW $= 1\\,000$ W", "$E = P \\times t$, en joules (J) si $P$ est en watts et $t$ en secondes",
                "en kilowattheures (kWh) si $P$ est en kilowatts et $t$ en heures", "$1$ kWh $= 3{,}6 \\times 10^{6}$ J",
                "chacun reçoit la tension du secteur, $230$ V", "leurs puissances, comme leurs intensités, s’ajoutent",
                "le disjoncteur coupe le courant en cas de surintensité"):
    ok(morceau in (RAPPEL[0] if RAPPEL else ""), f"rappel : « {morceau[:50]} »")
for morceau in ("**valeurs nominales d’un appareil**", "**exercice type brevet**", "la méthode, chaque étape, le résultat et l’erreur fréquente",
                "**rédaction attendue au brevet**", "**dans les bonnes unités**"):
    ok(morceau in (CONSEIL[0] if CONSEIL else ""), f"conseils : « {morceau} »")
ok(F(FIG.KWH_EN_J) == 3600 * 1000, "1 kWh = 1 000 W × 3 600 s = 3,6 × 10⁶ J")
ok(FIG.U_SECTEUR == 230, "tension du secteur : 230 V")

# ---------------------------------------------------------------- Exercice 1 : l'appareil à raclette
U1 = lire(1, r"Sa plaque signalétique indique : \$" + NB + r"\$ V et", "tension nominale")
P1 = lire(1, r"V et \$" + NB + r"\$ W\.", "puissance nominale")
H1 = lire(1, r"qui dure \$" + NB + r"\$ h et", "durée : heures")
MN1 = lire(1, r"h et \$" + NB + r"\$ min\.", "durée : minutes")
PRIX1 = lire(1, r"Le kilowattheure coûte \$" + NB + r"\$ €\.", "prix du kilowattheure")
ok((U1, P1, H1, MN1, PRIX1) == (FIG.U_SECTEUR, FIG.EX1_P, FIG.EX1_T_H, FIG.EX1_T_MIN, FIG.EX1_PRIX), "Ex1 : données ≠ figures.py")
I1 = P1 / U1
T1 = H1 + MN1 / 60
PKW1 = P1 / 1000
E1 = PKW1 * T1
EJ1 = E1 * 3600 * 1000
C1 = E1 * PRIX1
ok(MN1 / 60 == F(1, 2) and T1 == F(5, 2), "Ex1 : 30 min est une demi-heure, la soirée dure 2,5 h")
ok(E1 * 1000 * 3600 == P1 * T1 * 3600, "Ex1 : E en joules = P en watts × t en secondes")
ERR11, ERR12, ERR13, ERR14 = P1 * 2, P1 * U1, PKW1 * (H1 + MN1 / 100), P1 * PRIX1
ok((I1, T1, E1, EJ1, C1) == (FIG.EX1_I, FIG.EX1_T, FIG.EX1_E_KWH, FIG.EX1_E_J, FIG.EX1_COUT), "Ex1 : calculs de figures.py ≠ calculs refaits")
ok(arr(I1, 1) * U1 != P1 and abs(arr(I1, 1) * U1 - P1) < 15, "Ex1 : I ≈ 5,2 A redonne à peu près 1 200 W")

# ---------------------------------------------------------------- Exercice 2 : la multiprise de la buvette
U2 = lire(2, r"prise murale du secteur, de \$" + NB + r"\$ V,", "tension du secteur")
PG2 = lire(2, r"un gaufrier de \$" + NB + r"\$ W", "gaufrier")
PC2 = lire(2, r"une machine à café de \$" + NB + r"\$ W\.", "machine à café")
IM2 = lire(2, r"Sur la multiprise, on lit : \$" + NB + r"\$ A maximum\.", "intensité maximale")
PCH2 = lire(2, r"un chauffe-plat de \$" + NB + r"\$ W", "chauffe-plat")
ok((U2, PG2, PC2, IM2, PCH2) == (FIG.U_SECTEUR, FIG.EX2_P_GAUFRIER, FIG.EX2_P_CAFE, FIG.EX2_I_MAX, FIG.EX2_P_CHAUFFE), "Ex2 : données ≠ figures.py")
P2 = PG2 + PC2
I2 = P2 / U2
IG2, IC2 = PG2 / U2, PC2 / U2
ok(arr(IG2, 1) + arr(IC2, 1) == arr(I2, 1), "Ex2 : la loi des nœuds avec les valeurs arrondies redonne 10,9 A")
PM2 = U2 * IM2
P2B = P2 + PCH2
I2B = P2B / U2
ok(P2 < PM2 < P2B and I2 < IM2 < I2B and arr(I2B, 1) > IM2 and PCH2 < PM2, "Ex2 : sans le chauffe-plat tout va bien, avec lui la limite est dépassée")
ok(I2B * U2 == P2B and abs(I2B - IM2) < F(1, 5), "Ex2 : 16,1 A, à peine au-dessus de la limite")
ERR21, ERR23 = U2 / 2, U2 + IM2
ok((P2, I2, IG2, IC2, PM2, P2B, I2B) == (FIG.EX2_P, FIG.EX2_I, FIG.EX2_I_GAUFRIER, FIG.EX2_I_CAFE, FIG.EX2_P_MAX, FIG.EX2_P2, FIG.EX2_I2),
   "Ex2 : calculs de figures.py ≠ calculs refaits")

# ---------------------------------------------------------------- Exercice 3 : la recharge d'une voiture électrique
CAP3 = lire(3, r"Capacité de la batterie : \$" + NB + r"\$ kWh\.", "capacité")
CO3 = lire(3, r"Consommation moyenne : \$" + NB + r"\$ kWh pour \$100\$ km\.", "consommation")
U3 = lire(3, r"Prise domestique : tension \$" + NB + r"\$ V,", "tension de la prise")
IP3 = lire(3, r"Prise domestique : tension \$\d+\$ V, intensité \$" + NB + r"\$ A\.", "intensité de la prise")
UB3 = lire(3, r"Borne murale : tension \$" + NB + r"\$ V,", "tension de la borne")
IB3 = lire(3, r"Borne murale : tension \$\d+\$ V, intensité \$" + NB + r"\$ A\.", "intensité de la borne")
HD3 = lire(3, r"Heures creuses, de \$" + NB + r"\$ h à", "début des heures creuses")
HF3 = lire(3, r"h à \$" + NB + r"\$ h : ", "fin des heures creuses")
PRIX3 = lire(3, r" h : \$" + NB + r"\$ € le kilowattheure\.", "prix en heures creuses")
DEP3 = lire(3, r"chargée à \$" + NB + r"\$ %", "charge de départ")
ARR3 = lire(3, r"jusqu’à \$" + NB + r"\$ %", "charge d’arrivée")
ok((CAP3, CO3, U3, UB3, IP3, IB3, HD3, HF3, PRIX3, DEP3, ARR3) == (FIG.EX3_CAPACITE, FIG.EX3_CONSO, FIG.U_SECTEUR, FIG.U_SECTEUR, FIG.EX3_I_PRISE,
                                                                     FIG.EX3_I_BORNE, FIG.EX3_HC_DEBUT, FIG.EX3_HC_FIN, FIG.EX3_PRIX, FIG.EX3_DEPART,
                                                                     FIG.EX3_ARRIVEE), "Ex3 : données ≠ figures.py")
PP3, PB3 = U3 * IP3, UB3 * IB3
PC3 = ARR3 - DEP3
E3 = PC3 / 100 * CAP3
TP3, TB3 = E3 / (PP3 / 1000), E3 / (PB3 / 1000)
HC3 = (HF3 - HD3) % 24
C3 = E3 * PRIX3
K3 = E3 / CO3
D3 = K3 * 100
ok(HC3 == 8 and TB3 < HC3 < TP3, "Ex3 : seule la borne recharge pendant les 8 heures creuses")
ok(arr(PB3 / 1000, 1) == F(74, 10) and arr(PB3 / PP3, 1) == F(32, 10), "Ex3 : borne d’environ 7,4 kW, plus de trois fois la prise")
ok(abs(arr(E3, 1) / arr(PB3 / 1000, 2) - TB3) < F(1, 1000) and arr(E3 / arr(PB3 / 1000, 1), 1) == arr(TB3, 1),
   "Ex3 : la durée à la borne ne dépend pas de l’arrondi de la puissance")
ERR31, ERR32, ERR33, ERR34 = F(ARR3, 100), F(ARR3, 100) * CAP3, (PP3 / 1000) / E3, E3 * CO3
ok((PP3, PB3, E3, TP3, TB3, C3, K3, D3, HC3) == (FIG.EX3_P_PRISE, FIG.EX3_P_BORNE, FIG.EX3_E, FIG.EX3_T_PRISE, FIG.EX3_T_BORNE, FIG.EX3_COUT, FIG.EX3_COEF,
                                                  FIG.EX3_D, FIG.EX3_HC), "Ex3 : calculs de figures.py ≠ calculs refaits")

# ---------------------------------------------------------------- Valeurs recalculées, écrites comme dans la page
V = {
    "e1_u": fr(U1), "e1_p": fr(P1), "e1_h": fr(H1), "e1_min": fr(MN1), "e1_prix": fr(PRIX1, 2), "e1_i": fr(I1, 1), "e1_pkw": fr(PKW1),
    "e1_demi": fr(MN1 / 60), "e1_t": fr(T1), "e1_e": fr(E1), "e1_kwh": sci(3600 * 1000, 1), "e1_ej": sci(EJ1, 2), "e1_cout": fr(C1, 2),
    "e1_err1": fr(ERR11), "e1_err2": fr(ERR12), "e1_err3a": fr(H1 + MN1 / 100, 2), "e1_err3b": fr(ERR13), "e1_err4": fr(ERR14),
    "e2_u": fr(U2), "e2_g": fr(PG2), "e2_c": fr(PC2), "e2_imax": fr(IM2), "e2_ch": fr(PCH2), "e2_p": fr(P2), "e2_i": fr(I2, 1), "e2_ig": fr(IG2, 1),
    "e2_ic": fr(IC2, 1), "e2_pmax": fr(PM2), "e2_p2": fr(P2B), "e2_i2": fr(I2B, 1), "e2_err1": fr(ERR21), "e2_err3": fr(ERR23),
    "e3_cap": fr(CAP3), "e3_conso": fr(CO3), "e3_u": fr(U3), "e3_ip": fr(IP3), "e3_ib": fr(IB3), "e3_hd": fr(HD3), "e3_hf": fr(HF3), "e3_prix": fr(PRIX3, 2),
    "e3_dep": fr(DEP3), "e3_arr": fr(ARR3), "e3_pp": fr(PP3), "e3_ppkw": fr(PP3 / 1000), "e3_pb": fr(PB3), "e3_pbkw": fr(PB3 / 1000, 1),
    "e3_pbkwx": fr(PB3 / 1000), "e3_pc": fr(PC3), "e3_e": fr(E3), "e3_tp": fr(TP3, 1), "e3_tb": fr(TB3, 1), "e3_hc": fr(HC3), "e3_cout": fr(C3),
    "e3_couta": fr(C3, 2), "e3_k": fr(K3), "e3_d": fr(D3), "e3_err1": fr(ERR31, 2), "e3_err2": fr(ERR32), "e3_err3": fr(ERR33, 3), "e3_err4": fr(ERR34),
}

# ---------------------------------------------------------------- Textes des exercices, réécrits à partir des seules données
# (chaque «clé» est une valeur recalculée dans specifique_b.py)
pareil(contexte(1), T(r"""Pour une soirée entre amis, la famille d’Anouk sort l’appareil à raclette et le branche sur une prise du secteur. Sa plaque signalétique indique : $«e1_u»$ V et $«e1_p»$ W.

[IMAGE_1]"""), "Ex1 : énoncé")
pareil(posees(1), [T(r"""1. Que représentent les deux valeurs inscrites sur la plaque signalétique ?"""),
                   T(r"""2. Calculer l’intensité du courant qui traverse l’appareil quand il fonctionne normalement. Arrondir au dixième d’ampère."""),
                   T(r"""3. L’appareil reste allumé pendant toute la soirée, qui dure $«e1_h»$ h et $«e1_min»$ min. Calculer l’énergie électrique qu’il consomme, en kilowattheures, puis en joules."""),
                   T(r"""4. Le kilowattheure coûte $«e1_prix»$ €. Calculer le coût de la soirée raclette.""")], "Ex1 : questions")
pareil(etapes(1, 1), [T(r"""$«e1_u»$ V est une valeur en volts, l’unité d’une tension : c’est la **tension nominale** de l’appareil. C’est aussi la tension d’une prise du secteur."""),
                      T(r"""$«e1_p»$ W est une valeur en watts, l’unité d’une puissance : c’est la **puissance nominale**, celle que l’appareil reçoit quand il est branché sous $«e1_u»$ V.""")], "Ex1 Q1 : étapes")
pareil(resultat(1, 1), T(r"""$«e1_u»$ V est la tension nominale de l’appareil et $«e1_p»$ W sa puissance nominale : branché sur une prise du secteur, l’appareil à raclette reçoit une puissance électrique de $«e1_p»$ W."""), "Ex1 Q1 : résultat")
pareil(erreur(1, 1), T(r"""Prendre $«e1_p»$ W pour l’énergie consommée pendant la soirée. Le watt est l’unité d’une puissance, l’énergie reçue à chaque seconde : en deux heures, l’appareil consomme $«e1_p» \times «e1_h» = «e1_err1»$ Wh, bien plus que $«e1_p»$."""), "Ex1 Q1 : erreur fréquente")
pareil(etapes(1, 2), [T(r"""$P = «e1_p»$ W et $U = «e1_u»$ V."""),
                      T(r"""$$
I = \dfrac{P}{U} = \dfrac{«e1_p»}{«e1_u»} \approx «e1_i»\ \text{A}
$$""")], "Ex1 Q2 : étapes")
pareil(resultat(1, 2), T(r"""En fonctionnement normal, l’appareil à raclette est traversé par un courant d’environ $«e1_i»$ A."""), "Ex1 Q2 : résultat")
pareil(erreur(1, 2), T(r"""Multiplier la puissance par la tension : $«e1_p» \times «e1_u» = «e1_err2»$, une intensité absurde. De $P = U \times I$, on tire $I = P \div U$, d’où $«e1_p» \div «e1_u» \approx «e1_i»$ A."""), "Ex1 Q2 : erreur fréquente")
pareil(etapes(1, 3), [T(r"""$P = «e1_p»$ W $= «e1_pkw»$ kW. Comme $«e1_min»$ min $= «e1_demi»$ h, la soirée dure $t = «e1_t»$ h."""),
                      T(r"""$$
E = P \times t = «e1_pkw» \times «e1_t» = «e1_e»\ \text{kWh}
$$"""),
                      T(r"""$$
E = «e1_e» \times «e1_kwh» = «e1_ej»\ \text{J}
$$""")], "Ex1 Q3 : étapes")
pareil(resultat(1, 3), T(r"""Pendant la soirée, l’appareil consomme une énergie de $«e1_e»$ kWh, soit $«e1_ej»$ J."""), "Ex1 Q3 : résultat")
pareil(erreur(1, 3), T(r"""Écrire que $«e1_h»$ h et $«e1_min»$ min font $«e1_err3a»$ h, et trouver $«e1_pkw» \times «e1_err3a» = «e1_err3b»$ kWh. Une heure compte $60$ minutes et non $100$ : $«e1_min»$ min est une demi-heure, et la soirée dure $«e1_t»$ h."""), "Ex1 Q3 : erreur fréquente")
pareil(etapes(1, 4), [T(r"""L’énergie consommée vaut $«e1_e»$ kWh et un kilowattheure coûte $«e1_prix»$ €."""),
                      T(r"""On multiplie l’énergie par le prix : $«e1_e» \times «e1_prix» = «e1_cout»$ €.""")], "Ex1 Q4 : étapes")
pareil(resultat(1, 4), T(r"""La soirée raclette coûte $«e1_cout»$ € d’électricité."""), "Ex1 Q4 : résultat")
pareil(erreur(1, 4), T(r"""Multiplier la puissance en watts par le prix : $«e1_p» \times «e1_prix» = «e1_err4»$ €, une soirée hors de prix. Le prix est donné pour un kilowattheure : on le multiplie par l’énergie en kilowattheures, $«e1_e»$ kWh."""), "Ex1 Q4 : erreur fréquente")
pareil(contexte(2), T(r"""Au tournoi de handball du club, la buvette est installée dans le gymnase. Sur une multiprise branchée à une prise murale du secteur, de $«e2_u»$ V, on a branché un gaufrier de $«e2_g»$ W et une machine à café de $«e2_c»$ W. Sur la multiprise, on lit : $«e2_imax»$ A maximum.

[IMAGE_6]"""), "Ex2 : énoncé")
pareil(posees(2), [T(r"""1. Les appareils branchés sur la multiprise sont-ils montés en série ou en dérivation ? Quelle est la tension aux bornes de chacun ?"""),
                   T(r"""2. Calculer la puissance totale des appareils branchés, puis l’intensité du courant dans le câble de la multiprise. Arrondir au dixième d’ampère."""),
                   T(r"""3. Calculer la puissance maximale que la multiprise peut alimenter."""),
                   T(r"""4. Un bénévole veut brancher en plus un chauffe-plat de $«e2_ch»$ W sur la multiprise. Est-ce raisonnable ? Justifier par un calcul et expliquer le danger.""")], "Ex2 : questions")
pareil(etapes(2, 1), [T(r"""Chaque appareil est branché sur sa propre prise de la multiprise, et on peut débrancher le gaufrier sans éteindre la machine à café : les appareils sont montés en dérivation."""),
                      T(r"""En dérivation, chaque branche a la même tension à ses bornes : celle du secteur, $«e2_u»$ V.""")], "Ex2 Q1 : étapes")
pareil(resultat(2, 1), T(r"""Les appareils sont montés en dérivation : le gaufrier et la machine à café ont chacun une tension de $«e2_u»$ V à leurs bornes."""), "Ex2 Q1 : résultat")
pareil(erreur(2, 1), T(r"""Croire que les deux appareils se partagent la tension, comme en série : $«e2_u» \div 2 = «e2_err1»$ V chacun. En série, débrancher le gaufrier éteindrait la machine à café ; sur une multiprise, chaque appareil reçoit les $«e2_u»$ V du secteur."""), "Ex2 Q1 : erreur fréquente")
pareil(etapes(2, 2), [T(r"""$$
P = «e2_g» + «e2_c» = «e2_p»\ \text{W}
$$"""),
                      T(r"""$$
I = \dfrac{P}{U} = \dfrac{«e2_p»}{«e2_u»} \approx «e2_i»\ \text{A}
$$"""),
                      T(r"""Le gaufrier est traversé par $«e2_g» \div «e2_u» \approx «e2_ig»$ A et la machine à café par $«e2_c» \div «e2_u» \approx «e2_ic»$ A : en tout, $«e2_ig» + «e2_ic» = «e2_i»$ A.""")], "Ex2 Q2 : étapes")
pareil(resultat(2, 2), T(r"""Les appareils branchés ont une puissance totale de $«e2_p»$ W, et le câble de la multiprise est traversé par un courant d’environ $«e2_i»$ A."""), "Ex2 Q2 : résultat")
pareil(erreur(2, 2), T(r"""Calculer l’intensité d’un seul appareil : $«e2_g» \div «e2_u» \approx «e2_ig»$ A. Le câble de la multiprise alimente les deux appareils : il est traversé par la somme de leurs courants, environ $«e2_i»$ A."""), "Ex2 Q2 : erreur fréquente")
pareil(etapes(2, 3), [T(r"""$U = «e2_u»$ V et $I_{\max} = «e2_imax»$ A."""),
                      T(r"""$$
\begin{aligned}
P_{\max} &= U \times I_{\max} \\
&= «e2_u» \times «e2_imax» = «e2_pmax»\ \text{W}
\end{aligned}
$$""")], "Ex2 Q3 : étapes")
pareil(resultat(2, 3), T(r"""La multiprise peut alimenter des appareils dont la puissance totale ne dépasse pas $«e2_pmax»$ W."""), "Ex2 Q3 : résultat")
pareil(erreur(2, 3), T(r"""Additionner au lieu de multiplier : $«e2_u» + «e2_imax» = «e2_err3»$, puis annoncer $«e2_err3»$ W. On n’ajoute pas des volts et des ampères : la puissance est le produit $«e2_u» \times «e2_imax» = «e2_pmax»$ W."""), "Ex2 Q3 : erreur fréquente")
pareil(etapes(2, 4), [T(r"""$$
P' = «e2_p» + «e2_ch» = «e2_p2»\ \text{W}
$$"""),
                      T(r"""$$
I' = \dfrac{P'}{U} = \dfrac{«e2_p2»}{«e2_u»} \approx «e2_i2»\ \text{A}
$$"""),
                      T(r"""$«e2_i2»$ A $> «e2_imax»$ A, et de même $«e2_p2»$ W $> «e2_pmax»$ W : la limite de la multiprise serait dépassée.""")], "Ex2 Q4 : étapes")
pareil(resultat(2, 4), T(r"""Non : avec le chauffe-plat, la puissance totale atteindrait $«e2_p2»$ W et l’intensité environ $«e2_i2»$ A, plus que les $«e2_imax»$ A permis. Le câble surchargé chaufferait, avec un risque d’incendie : il faut brancher le chauffe-plat sur une autre prise murale."""), "Ex2 Q4 : résultat")
pareil(erreur(2, 4), T(r"""Comparer la puissance du chauffe-plat seul à la limite : $«e2_ch»$ W $< «e2_pmax»$ W, donc tout irait bien. C’est la puissance **totale** qui compte : $«e2_p» + «e2_ch» = «e2_p2»$ W, plus que $«e2_pmax»$ W."""), "Ex2 Q4 : erreur fréquente")
pareil(contexte(3), T(r"""La famille de Timéo vient d’acheter une voiture électrique. Pour la recharger à la maison, elle hésite entre une prise domestique et une borne de recharge murale.

**Document 1 : la voiture**

- Capacité de la batterie : $«e3_cap»$ kWh.
- Consommation moyenne : $«e3_conso»$ kWh pour $100$ km.

**Document 2 : deux solutions de recharge**

- Prise domestique : tension $«e3_u»$ V, intensité $«e3_ip»$ A.
- Borne murale : tension $«e3_u»$ V, intensité $«e3_ib»$ A.

**Document 3 : le tarif de nuit**

- Heures creuses, de $«e3_hd»$ h à $«e3_hf»$ h : $«e3_prix»$ € le kilowattheure.

[IMAGE_11]"""), "Ex3 : énoncé")
pareil(posees(3), [T(r"""1. Calculer la puissance de recharge avec la prise domestique, puis avec la borne murale. Exprimer les résultats en kilowatts."""),
                   T(r"""2. Ce soir, la jauge indique que la batterie est chargée à $«e3_dep»$ %. Calculer l’énergie qu’il faut lui fournir pour la charger jusqu’à $«e3_arr»$ %."""),
                   T(r"""3. Calculer la durée de cette recharge avec chacune des deux solutions. Laquelle permet de recharger la voiture pendant les heures creuses ?"""),
                   T(r"""4. Calculer le coût de cette recharge en heures creuses, puis la distance que la voiture peut parcourir avec l’énergie reçue.""")], "Ex3 : questions")
pareil(etapes(3, 1), [T(r"""$$
P_1 = «e3_u» \times «e3_ip» = «e3_pp»\ \text{W} = «e3_ppkw»\ \text{kW}
$$"""),
                      T(r"""$$
P_2 = «e3_u» \times «e3_ib» = «e3_pb»\ \text{W} \approx «e3_pbkw»\ \text{kW}
$$""")], "Ex3 Q1 : étapes")
pareil(resultat(3, 1), T(r"""La prise domestique recharge la voiture avec une puissance de $«e3_ppkw»$ kW, et la borne murale avec une puissance d’environ $«e3_pbkw»$ kW, plus de trois fois plus grande."""), "Ex3 Q1 : résultat")
pareil(erreur(3, 1), T(r"""Oublier de convertir et annoncer une borne de plusieurs milliers de kilowatts. Pour passer des watts aux kilowatts, on divise par $1\,000$ : $«e3_pb» \div 1\,000 = «e3_pbkwx»$ kW, environ $«e3_pbkw»$ kW."""), "Ex3 Q1 : erreur fréquente")
pareil(etapes(3, 2), [T(r"""$«e3_arr»\,\% - «e3_dep»\,\% = «e3_pc»\,\%$ de la capacité de la batterie."""),
                      T(r"""$$
E = \dfrac{«e3_pc»}{100} \times «e3_cap» = «e3_e»\ \text{kWh}
$$""")], "Ex3 Q2 : étapes")
pareil(resultat(3, 2), T(r"""Pour charger la batterie de $«e3_dep»$ % à $«e3_arr»$ %, il faut lui fournir $«e3_e»$ kWh."""), "Ex3 Q2 : résultat")
pareil(erreur(3, 2), T(r"""Calculer $«e3_arr»$ % de la capacité, comme si la batterie était vide : $«e3_err1» \times «e3_cap» = «e3_err2»$ kWh. La batterie contient déjà $«e3_dep»$ % de sa charge : il ne faut lui apporter que $«e3_pc»$ % de sa capacité."""), "Ex3 Q2 : erreur fréquente")
pareil(etapes(3, 3), [T(r"""$$
t_1 = \dfrac{E}{P_1} = \dfrac{«e3_e»}{«e3_ppkw»} \approx «e3_tp»\ \text{h}
$$"""),
                      T(r"""$$
t_2 = \dfrac{E}{P_2} = \dfrac{«e3_e»}{«e3_pbkwx»} \approx «e3_tb»\ \text{h}
$$"""),
                      T(r"""De $«e3_hd»$ h à $«e3_hf»$ h, les heures creuses durent $«e3_hc»$ h. Or $«e3_tp»$ h $> «e3_hc»$ h, mais $«e3_tb»$ h $< «e3_hc»$ h.""")], "Ex3 Q3 : étapes")
pareil(resultat(3, 3), T(r"""La recharge dure environ $«e3_tp»$ h avec la prise domestique et environ $«e3_tb»$ h avec la borne murale. Seule la borne murale permet de recharger la voiture pendant les heures creuses."""), "Ex3 Q3 : résultat")
pareil(erreur(3, 3), T(r"""Diviser la puissance par l’énergie : $«e3_ppkw» \div «e3_e» \approx «e3_err3»$, une recharge de quelques minutes. La durée est l’énergie divisée par la puissance : $«e3_e» \div «e3_ppkw» \approx «e3_tp»$ h."""), "Ex3 Q3 : erreur fréquente")
pareil(etapes(3, 4), [T(r"""$$
«e3_e» \times «e3_prix» = «e3_cout»\ \text{€} \approx «e3_couta»\ \text{€}
$$"""),
                      T(r"""L’énergie reçue vaut $«e3_e» \div «e3_conso» = «e3_k»$ fois la consommation pour $100$ km, donc :
$$
d = «e3_k» \times 100 = «e3_d»\ \text{km}
$$""")], "Ex3 Q4 : étapes")
pareil(resultat(3, 4), T(r"""La recharge coûte environ $«e3_couta»$ € en heures creuses, et l’énergie reçue permet de parcourir environ $«e3_d»$ km."""), "Ex3 Q4 : résultat")
pareil(erreur(3, 4), T(r"""Multiplier l’énergie par la consommation : $«e3_e» \times «e3_conso» = «e3_err4»$, puis annoncer près de $500$ km. Plus la voiture consomme, moins elle va loin : on divise l’énergie par la consommation, $«e3_e» \div «e3_conso» \times 100 = «e3_d»$ km."""), "Ex3 Q4 : erreur fréquente")
# ---------------------------------------------------------------- Méthodes, titres et questions : figés
METHODES = [
    'Les valeurs inscrites sur la plaque signalétique d’un appareil sont ses **valeurs nominales** : la tension sous laquelle il doit être branché pour fonctionner normalement, en volts, et la puissance électrique qu’il reçoit alors, en watts.',
    'La puissance reçue par un appareil est $P = U \\times I$. On connaît $P$ et $U$ : on en tire $I = \\dfrac{P}{U}$, avec $P$ en watts, $U$ en volts et $I$ en ampères.',
    'L’énergie électrique se calcule avec $E = P \\times t$. Pour l’obtenir en kilowattheures, on prend la puissance en kilowatts et la durée en heures ; on la convertit ensuite en joules avec $1$ kWh $= 3{,}6 \\times 10^{6}$ J.',
    'Le coût est l’énergie consommée, en kilowattheures, multipliée par le prix d’un kilowattheure.',
    'Sur une multiprise, chaque appareil est relié aux deux fils de la prise murale par sa propre prise : chaque appareil forme une **branche**. Dans un montage en dérivation, chaque branche reçoit la tension du générateur, ici le secteur.',
    'Dans un montage en dérivation, les puissances des appareils s’ajoutent, comme leurs intensités (loi des nœuds). L’intensité dans le câble de la multiprise se calcule avec $I = \\dfrac{P}{U}$, à partir de la puissance totale.',
    'La multiprise supporte au plus $16$ A. Sous $230$ V, la puissance correspondante se calcule avec $P = U \\times I$.',
    'On calcule la nouvelle puissance totale, puis l’intensité dans le câble, et on la compare à l’intensité maximale de la multiprise, $16$ A.',
    'Pendant la recharge, la voiture reçoit la puissance $P = U \\times I$, en watts. On divise par $1\\,000$ pour l’exprimer en kilowatts.',
    'La batterie passe de $20$ % à $80$ % de sa capacité : elle reçoit la différence des deux pourcentages, appliquée à la capacité de $52$ kWh. Prendre un pourcentage d’une quantité, c’est la multiplier par ce pourcentage, divisé par $100$.',
    'De $E = P \\times t$, on tire $t = \\dfrac{E}{P}$ : avec l’énergie en kilowattheures et la puissance en kilowatts, la durée sort en heures. On la compare à la durée des heures creuses, de $22$ h à $6$ h.',
    'Le coût est l’énergie, en kilowattheures, multipliée par le prix d’un kilowattheure. Pour la distance, on utilise la proportionnalité : la voiture consomme $16$ kWh pour $100$ km.',
]
TITRES_ETAPES = [
    'Reconnaître la tension',
    'Reconnaître la puissance',
    'Écrire les valeurs',
    'Calculer l’intensité',
    'Convertir la puissance et la durée',
    'Calculer l’énergie en kilowattheures',
    'Convertir en joules',
    'Écrire les valeurs',
    'Calculer le coût',
    'Reconnaître le montage',
    'En déduire la tension de chaque appareil',
    'Additionner les puissances',
    'Calculer l’intensité dans le câble',
    'Vérifier avec la loi des nœuds',
    'Écrire les valeurs',
    'Calculer la puissance maximale',
    'Calculer la nouvelle puissance totale',
    'Calculer la nouvelle intensité',
    'Comparer aux valeurs maximales',
    'Avec la prise domestique',
    'Avec la borne murale',
    'Calculer le pourcentage à recharger',
    'Calculer l’énergie',
    'Avec la prise domestique',
    'Avec la borne murale',
    'Comparer aux heures creuses',
    'Calculer le coût',
    'Calculer la distance',
]
QUESTIONS_POSEES = [
    '1. Que représentent les deux valeurs inscrites sur la plaque signalétique ?',
    '2. Calculer l’intensité du courant qui traverse l’appareil quand il fonctionne normalement. Arrondir au dixième d’ampère.',
    '3. L’appareil reste allumé pendant toute la soirée, qui dure $2$ h et $30$ min. Calculer l’énergie électrique qu’il consomme, en kilowattheures, puis en joules.',
    '4. Le kilowattheure coûte $0{,}20$ €. Calculer le coût de la soirée raclette.',
    '1. Les appareils branchés sur la multiprise sont-ils montés en série ou en dérivation ? Quelle est la tension aux bornes de chacun ?',
    '2. Calculer la puissance totale des appareils branchés, puis l’intensité du courant dans le câble de la multiprise. Arrondir au dixième d’ampère.',
    '3. Calculer la puissance maximale que la multiprise peut alimenter.',
    '4. Un bénévole veut brancher en plus un chauffe-plat de $1\\,200$ W sur la multiprise. Est-ce raisonnable ? Justifier par un calcul et expliquer le danger.',
    '1. Calculer la puissance de recharge avec la prise domestique, puis avec la borne murale. Exprimer les résultats en kilowatts.',
    '2. Ce soir, la jauge indique que la batterie est chargée à $20$ %. Calculer l’énergie qu’il faut lui fournir pour la charger jusqu’à $80$ %.',
    '3. Calculer la durée de cette recharge avec chacune des deux solutions. Laquelle permet de recharger la voiture pendant les heures creuses ?',
    '4. Calculer le coût de cette recharge en heures creuses, puis la distance que la voiture peut parcourir avec l’énergie reçue.',
]
TITRES_QUESTIONS = [
    'Les valeurs nominales',
    'L’intensité du courant',
    'L’énergie consommée',
    'Le coût de la soirée',
    'Série ou dérivation ?',
    'La puissance totale et l’intensité',
    'La puissance maximale',
    'Le chauffe-plat en plus',
    'Les puissances de recharge',
    'L’énergie à fournir',
    'La durée de la recharge',
    'Le coût et la distance',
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
for i_, morceau in ((0, "**valeurs nominales**"), (0, "la tension sous laquelle il doit être branché pour fonctionner normalement"),
                    (1, "$P = U \\times I$"), (1, "on en tire $I = \\dfrac{P}{U}$"), (2, "$E = P \\times t$"),
                    (2, "on prend la puissance en kilowatts et la durée en heures"), (2, "$1$ kWh $= 3{,}6 \\times 10^{6}$ J"),
                    (3, "multipliée par le prix d’un kilowattheure"), (4, "chaque appareil forme une **branche**"),
                    (4, "chaque branche reçoit la tension du générateur"), (5, "les puissances des appareils s’ajoutent, comme leurs intensités (loi des nœuds)"),
                    (6, "$P = U \\times I$"), (7, "on la compare à l’intensité maximale de la multiprise"),
                    (8, "On divise par $1\\,000$ pour l’exprimer en kilowatts"), (9, "elle reçoit la différence des deux pourcentages"),
                    (10, "on tire $t = \\dfrac{E}{P}$"), (10, "la durée sort en heures"), (11, "on utilise la proportionnalité")):
    ok(morceau in (METHODES[i_] if len(METHODES) > i_ else ""), f"méthode {i_ + 1} : « {morceau[:40]} »")
ok(TITRES_ETAPES[:2] == ["Reconnaître la tension", "Reconnaître la puissance"] and "Vérifier avec la loi des nœuds" in TITRES_ETAPES
   and "Comparer aux heures creuses" in TITRES_ETAPES and TITRES_ETAPES[-1] == "Calculer la distance", "titres des étapes")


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


CONVERSIONS = [(0, None), (1, None), (1, "kWh"), (KWH, None), (KWH, "J"), (60, None), (100, None), (1000, None)]       # 100 : « % »
NOMBRES = {
    1: deux((U1, "V"), (P1, "W"), (H1, "h"), (MN1, "min"), (PRIX1, "euro"), (arr(I1, 1), "A"), (PKW1, "kW"), (MN1 / 60, "h"), (T1, "h"),
            (E1, "kWh"), (EJ1, "J"), (C1, "euro"), (ERR11, "Wh"), (ERR12, None), (H1 + MN1 / 100, "h"), (ERR13, "kWh"), (ERR14, "euro")),
    2: deux((U2, "V"), (PG2, "W"), (PC2, "W"), (IM2, "A"), (PCH2, "W"), (P2, "W"), (arr(I2, 1), "A"), (arr(IG2, 1), "A"), (arr(IC2, 1), "A"),
            (PM2, "W"), (P2B, "W"), (arr(I2B, 1), "A"), (ERR21, "V"), (ERR23, "W")) + nus(2),
    3: deux((CAP3, "kWh"), (CO3, "kWh"), (100, "km"), (U3, "V"), (IP3, "A"), (IB3, "A"), (HD3, "h"), (HF3, "h"), (PRIX3, "euro"), (DEP3, None),
            (ARR3, None), (PP3, "W"), (PP3 / 1000, "kW"), (PB3, "W"), (PB3 / 1000, "kW"), (arr(PB3 / 1000, 1), "kW"), (PC3, None), (E3, "kWh"),
            (arr(TP3, 1), "h"), (arr(TB3, 1), "h"), (HC3, "h"), (C3, "euro"), (arr(C3, 2), "euro"), (K3, None), (D3, "km"), (ERR31, None),
            (ERR32, "kWh"), (arr(ERR33, 3), None), (ERR34, None), (500, "km")),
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


LUS_MIN = {1: 63, 2: 67, 3: 106}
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
LIENS = ("Les [exercices corrigés sur la loi d’Ohm](/ressources-gratuites/exercices-corriges-physique-chimie/loi-d-ohm-4e/) font calculer tensions et "
         "intensités dans un circuit, le [formulaire des lois de l’électricité](/ressources-gratuites/physique-chimie/lois-de-l-electricite/) reprend "
         "ces lois jusqu’au lycée, et les [formules de physique-chimie du brevet](/ressources-gratuites/physique-chimie/formules-physique-chimie-brevet/) "
         "rassemblent celles de toute l’année de 3e.")
ok(LIENS in CORPS, "paragraphe des liens : texte des liens")
ok(not re.findall(CLASSES, CORPS.replace(LIENS, "")), "classes citées dans la page")
# ce que les liens annoncent : la loi d'Ohm, les lois de l'électricité (P = U × I, E = P × t), les formules du brevet
PAGE_ = lambda s_: (FRONT / "contenu" / s_ / "formulaire.md").read_text(encoding="utf-8")     # noqa: E731
LO_, LE_, FB_ = (PAGE_("exercices-corriges-physique-chimie/loi-d-ohm-4e"), PAGE_("physique-chimie/lois-de-l-electricite"),
                 PAGE_("physique-chimie/formules-physique-chimie-brevet"))
ok("$U = R \\times I$" in LO_ and '"theme": "4e ·' in LO_ and "$$P = U \\times I$$" in LE_ and "$$E = P \\times t$$" in LE_
   and "| Puissance électrique | $P = U \\times I$ | watt (W) |" in FB_ and "| Énergie | $E = P \\times t$ |" in FB_, "liens : contenu des pages liées")
# physique : ce que disent les corrigés
for morceau, ou_ in (("Le watt est l’unité d’une puissance, l’énergie reçue à chaque seconde", CO[1]), ("Une heure compte $60$ minutes et non $100$", CO[1]),
                     ("Le prix est donné pour un kilowattheure", CO[1]), ("on peut débrancher le gaufrier sans éteindre la machine à café", CO[2]),
                     ("En dérivation, chaque branche a la même tension à ses bornes", CO[2]),
                     ("il est traversé par la somme de leurs courants", CO[2]), ("On n’ajoute pas des volts et des ampères", CO[2]),
                     ("Le câble surchargé chaufferait, avec un risque d’incendie", CO[2]), ("C’est la puissance **totale** qui compte", CO[2]),
                     ("La batterie contient déjà $" + V["e3_dep"] + "$ % de sa charge", CO[3]),
                     ("Seule la borne murale permet de recharger la voiture pendant les heures creuses", CO[3]),
                     ("La durée est l’énergie divisée par la puissance", CO[3]), ("Plus la voiture consomme, moins elle va loin", CO[3])):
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
    'appareil-a-raclette-et-sa-plaque-signaletique': ['prise du secteur', '$230$ V', '$1\\,200$ W', 'plaque signalétique', 'appareil à raclette'],
    'valeurs-nominales-230-v-et-1-200-w': ['$230$ V', '$1\\,200$ W', 'plaque signalétique', 'tension nominale', 'celle de la prise du secteur',
                                           'puissance nominale', 'reçue sous $230$ V'],
    'intensite-du-courant-5-2-a': ['$P = 1\\,200$ W', '$\\div\\, U = 230$ V', '$I \\approx 5{,}2$ A', '$I = 1\\,200 \\div 230 \\approx 5{,}2$ A'],
    'energie-de-la-soiree-3-kwh': ['$0$', '$30$ min', '$1$ h', '$1$ h $30$', '$2$ h', '$2$ h $30$', 'durée de la soirée', '$P = 1{,}2$ kW',
                                   '$t = 2{,}5$ h', '$\\times$', '$E = 3$ kWh', '$E = 3 \\times 3{,}6 \\times 10^{6} = 1{,}08 \\times 10^{7}$ J'],
    'cout-de-la-soiree-raclette': ['$E = 3$ kWh', '$\\times\\ 0{,}20$ € par kWh', 'coût : $0{,}60$ €', '$3 \\times 0{,}20 = 0{,}60$ €'],
    'multiprise-de-la-buvette': ['$230$ V', 'multiprise : $16$ A maximum', 'gaufrier : $1\\,400$ W', 'machine à café : $1\\,100$ W',
                                 'chauffe-plat : $1\\,200$ W', 'pas encore branché'],
    'appareils-branches-en-derivation': ['secteur', 'gaufrier', 'machine à café', '$230$ V', '$230$ V', '$230$ V',
                                         'en dérivation, chaque appareil reçoit $230$ V'],
    'puissance-totale-et-intensite': ['gaufrier : $1\\,400$ W', 'café : $1\\,100$ W', 'en tout : $P = 2\\,500$ W', '$1$ cm pour $400$ W',
                                      '$I = 2\\,500 \\div 230 \\approx 10{,}9$ A'],
    'puissance-maximale-de-la-multiprise': ['$U = 230$ V', '$\\times\\, I_{\\max} = 16$ A', '$P_{\\max} = 3\\,680$ W',
                                            '$230 \\times 16 = 3\\,680$ W'],
    'multiprise-en-surcharge': ['$0$', '$4$', '$8$', '$12$', '$16$', '$20$', 'intensité dans le câble (A)', "$I' \\approx 16{,}1$ A",
                                'plus que $16$ A', '$3\\,700$ W $>$ $3\\,680$ W'],
    'recharge-de-la-voiture-electrique': ['prise', 'domestique', 'borne', 'murale', 'batterie : $20$ \\%', 'prise : $230$ V, $10$ A',
                                          'borne : $230$ V, $32$ A'],
    'puissance-de-la-prise-et-de-la-borne': ['prise domestique', '$U = 230$ V', '$\\times\\, I = 10$ A', '$P = 2\\,300$ W', '$= 2{,}3$ kW',
                                             'borne murale', '$U = 230$ V', '$\\times\\, I = 32$ A', '$P = 7\\,360$ W', '$\\approx 7{,}4$ kW'],
    'batterie-de-20-a-80-pour-cent': ['$0$ \\%', '$20$ \\%', '$40$ \\%', '$60$ \\%', '$80$ \\%', '$100$ \\%', 'capacité : $52$ kWh',
                                      'à recharger : $60$ \\% de $52$ kWh', '$E = 31{,}2$ kWh'],
    'duree-de-recharge-pendant-la-nuit': ['heures creuses : $8$ h', '$22$ h', '$0$ h', '$2$ h', '$4$ h', '$6$ h', '$8$ h', '$10$ h', '$12$ h',
                                          'borne : $4{,}2$ h', 'prise : $13{,}6$ h'],
    'cout-et-autonomie-de-la-recharge': ['$E = 31{,}2$ kWh', '$\\times\\ 0{,}16$ € par kWh', 'coût $\\approx 4{,}99$ €',
                                         '$31{,}2 \\times 0{,}16 = 4{,}992$ €', 'énergie (kWh)', '$16$', '$31{,}2$', 'distance (km)', '$100$',
                                         '$195$', '$\\times\\ 1{,}95$'],
    'carte-exercices-puissance-et-energie': ['Puissance et énergie', 'Exercices corrigés · 3e', 'L’appareil à raclette',
                                             'La multiprise de la buvette', 'Type brevet : la voiture électrique'],
}
ok(list(TEXTES) == noms_fig, "figures : liste ou ordre ≠ TEXTES")
for nom, attendus in TEXTES.items():
    ok(textes(code.get(nom, "")) == attendus, f"{nom} : textes du schéma ≠ attendus ({textes(code.get(nom, ''))[:4]}…)")
NFIG = 16
CODE = [code.get(n_, "") for n_ in noms_fig] + [""] * (NFIG - len(noms_fig))
NOM = noms_fig + [""] * (NFIG - len(noms_fig))
ok(len(noms_fig) == NFIG, f"{NFIG} figures")
TENSION, COURANT, COURANT_T, PUISS, ENERGIE, COUT = "otNavy", "otOrange!85!black", "otOrange!75!black", "cPuiss", "otGreenDark", "cCout"


def fils(c_):
    """Lignes brisées « \\draw[...] (a) -- (b) -- (c)…; » : listes de points."""
    return [(m_.group(1), [(float(x), float(y)) for x, y in re.findall(PT, m_.group(2))])
            for m_ in re.finditer(rf"\\draw\[({OPT})\] ((?:\({NBX},{NBX}\) -- )+\({NBX},{NBX}\));", c_)]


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


# --- énoncés : aucune réponse, aucun calcul
REPONSES = {
    NOM[0]: [fr(I1, 1), fr(T1), fr(PKW1), fr(EJ1 / 10 ** 7, 2), fr(C1, 2), "kWh", "intensité", "nominale"],
    NOM[5]: [fr(P2), fr(I2, 1), fr(IG2, 1), fr(IC2, 1), fr(PM2), fr(P2B), fr(I2B, 1), fr(ERR21), "dérivation", "série", "total"],
    NOM[10]: [fr(PP3), fr(PB3), fr(PP3 / 1000), fr(PB3 / 1000, 1), fr(E3), fr(TP3, 1), fr(TB3, 1), fr(C3, 2), fr(D3), fr(ARR3), "kW", "creuses"],
}
for nom, reps in REPONSES.items():
    tout = " ".join(textes(code.get(nom, ""))) + " " + next((f["alt"] for f in INFO["figures"] if f["nom"] == nom), "")
    tout_txt = tout.replace("\\,", " ").replace("{,}", ",")
    for rep in reps:
        for forme_ in {rep, rep.replace("\\,", " ").replace("{,}", ",")}:
            ok(not re.search(rf"(?<![\w,{{}}\\]){re.escape(forme_)}(?![\w,{{}}])", tout if "\\" in forme_ or "{" in forme_ else tout_txt),
               f"{nom} : l’énoncé donne une réponse ({forme_})")
    ok(not re.search(r"=|\\approx|≈|\\times|\\div|×|÷", tout), f"{nom} : pas de calcul dans l’image de l’énoncé")

# --- couleurs : une par grandeur, dans les encadrés et dans les textes
SYMB_COUL = {"U": TENSION, "I": COURANT, "P": PUISS, "E": ENERGIE}
nb_boites = 0
for nom, c_ in code.items():
    for coul_, texte_ in boites_de(c_):
        nb_boites += 1
        m_ = re.match(r"\$([UIPE])\b|\$([UIPE])_|(coût)", texte_)
        attendu_ = (SYMB_COUL[m_.group(1) or m_.group(2)] if m_ and not m_.group(3) else COUT) if m_ else "otInk"
        ok(coul_ == attendu_, f"{nom} : encadré « {texte_} » en {coul_} (attendu {attendu_})")
ok(nb_boites >= 15, f"encadrés des calculs en chaîne lus ({nb_boites})")
UNITE_COUL = {TENSION: r"\$ V\b|tension", PUISS: r"\$ k?W\b|puissance", COURANT_T: r"\$ A\b", COUT: r"€",
              ENERGIE: r"kWh|\$ J$|\\%|^\$" + re.escape(fr(E3, 1)) + r"\$$"}
nb_coul = Counter()
for nom, c_ in code.items():
    if nom == INFO["vignette"]:
        continue
    for o_, x_, y_, t_ in noeuds(c_):
        m_ = re.search(r"text=([^,\]]+)", o_)
        coul_ = m_.group(1) if m_ else ""
        if coul_ in UNITE_COUL:
            nb_coul[coul_] += 1
            ok(re.search(UNITE_COUL[coul_], t_) is not None, f"{nom} : texte « {t_} » écrit en {coul_}, couleur d’une autre grandeur")
        if re.fullmatch(r"\$\d+\$ V", t_):
            ok(coul_ in (TENSION, "otMuted"), f"{nom} : la tension « {t_} » n’est pas en bleu")
ok(all(nb_coul[c_] >= 2 for c_ in UNITE_COUL), f"textes colorés lus : {dict(nb_coul)}")
DEFINIES = set(re.findall(r"\\definecolor\{(c[A-Z]\w*)\}", FIG.PREAMBULE_EXTRA))
LETS = dict(re.findall(r"\\colorlet\{(f[A-Z]\w*)\}\{(\w+)", FIG.PREAMBULE_EXTRA))
ok(len(set(re.findall(r"\\definecolor\{c[A-Z]\w*\}\{HTML\}\{(\w{6})\}", FIG.PREAMBULE_EXTRA))) == len(DEFINIES) == 9, "couleurs toutes différentes")
UTILISEES = set()
for nom, c_ in code.items():
    utilisees = set(re.findall(r"\b(c[A-Z][A-Za-z]*)\b", c_)) | {LETS[f_] for f_ in re.findall(r"\b(f[A-Z][A-Za-z]*)\b", c_) if f_ in LETS}
    UTILISEES |= utilisees
    ok(set(re.findall(r"\b(c[A-Z][A-Za-z]*)\b", c_)) <= DEFINIES and set(re.findall(r"\b(f[A-Z][A-Za-z]*)\b", c_)) <= set(LETS),
       f"{nom} : couleur inconnue")
ok(UTILISEES >= DEFINIES, f"couleurs définies et jamais utilisées : {DEFINIES - UTILISEES}")

# --- échelles des dessins
ok(FIG.EX1_FRISE_CM == 2 and FIG.EX2_BARRE_CM == F(1, 400) and FIG.EX2_CADRAN == (20, 180) and FIG.EX3_JAUGE_CM == F(7, 100) and FIG.EX3_FRISE_CM == F(1, 2),
   "échelles : 2 cm par heure, 1 cm pour 400 W, cadran de 0 à 20 A sur un demi-cercle, 7 cm pour 100 %, 0,5 cm par heure")

# --- Exercice 1 : plaque signalétique reliée à l'appareil, frise de la soirée à l'échelle
c_ = CODE[0]
socle_ = [r_ for r_ in rectangles(c_) if "fill=fAppareil" in r_[0]]
ok(len(socle_) == 1, f"{NOM[0]} : le socle de l’appareil")
petites = [r_ for r_ in rectangles(c_) if "fill=white" in r_[0] and proche(r_[3] - r_[1], 0.6) and proche(r_[4] - r_[2], 0.3)]
grande = [r_ for r_ in rectangles(c_) if "fill=otInk!4" in r_[0]]
tir = [s_ for s_ in segments(c_) if "dash pattern" in s_[0]]
ok(len(petites) == 1 and len(grande) == 1 and len(tir) == 1, f"{NOM[0]} : une petite plaque sur l’appareil, la plaque agrandie, un trait de rappel")
if len(petites) == len(grande) == len(tir) == 1:
    p_, g_, s_ = petites[0], grande[0], tir[0]
    ok(bool(socle_) and socle_[0][1] < p_[1] < p_[3] < socle_[0][3] and socle_[0][2] < p_[2] < p_[4] < socle_[0][4], f"{NOM[0]} : la petite plaque est sur le socle")
    ok(proche(s_[1], (p_[1] + p_[3]) / 2) and proche(s_[2], p_[4]) and proche(s_[3], g_[1]) and g_[2] <= s_[4] <= g_[4],
       f"{NOM[0]} : le trait de rappel va de la petite plaque à la plaque agrandie")
    ok(any(n_[3] == f"${fr(U1)}$ V" and g_[1] < n_[1] < g_[3] and g_[2] < n_[2] < g_[4] for n_ in noeuds(c_))
       and any(n_[3] == f"${fr(P1)}$ W" and g_[1] < n_[1] < g_[3] and g_[2] < n_[2] < g_[4] for n_ in noeuds(c_)), f"{NOM[0]} : 230 V et 1 200 W sur la plaque")
c_ = CODE[3]
K1 = float(FIG.EX1_FRISE_CM)
frise = [r_ for r_ in rectangles(c_) if r_[0] == "otGreen!25"]
ok(len(frise) == 1 and proche(frise[0][3] - frise[0][1], K1 * float(T1)), f"{NOM[3]} : la soirée de 2,5 h à l’échelle ({K1} cm par heure)")
if frise:
    x0_ = frise[0][1]
    for j_, lib_ in enumerate(["$0$", "$30$ min", "$1$ h", "$1$ h $30$", "$2$ h", "$2$ h $30$"]):
        ok(any(n_[3] == lib_ and proche(n_[1], x0_ + K1 * j_ * 30 / 60) for n_ in noeuds(c_)), f"{NOM[3]} : graduation {lib_} à sa place")
    ok(proche(frise[0][1] + K1 * float(H1 + MN1 / 60), frise[0][3]), f"{NOM[3]} : la frise finit à 2 h 30 min")

# --- Exercice 2 : appareils en dérivation, barres des puissances, cadran de l'intensité
c_ = CODE[6]
gen_ = [ce_ for ce_ in cercles(c_) if "fill=white" in ce_[0]]
app_ = [r_ for r_ in rectangles(c_) if "fill=white" in r_[0]]
ok(len(gen_) == 1 and len(app_) == 2, f"{NOM[6]} : un générateur (le secteur) et deux appareils")
if len(gen_) == 1 and len(app_) == 2:
    xg_, ym_, rg_ = gen_[0][1], gen_[0][2], gen_[0][3]
    pts_ = [p_ for _, l_ in fils(c_) for p_ in l_]
    yh_, yb_ = max(y for _, y in pts_), min(y for _, y in pts_)
    rails = [l_ for o_, l_ in fils(c_) if len(l_) == 4]
    ok(len(rails) == 2 and all(proche(l_[0][0], xg_) and proche(abs(l_[0][1] - ym_), rg_) for l_ in rails),
       f"{NOM[6]} : les deux fils partent des bornes du secteur")
    for r_ in app_:
        xa_ = (r_[1] + r_[3]) / 2
        haut_ = any(proche(l_[0][0], xa_) and proche(l_[-1][0], xa_) and {round(l_[0][1], 2), round(l_[-1][1], 2)} == {round(yh_, 2), round(r_[4], 2)}
                    for _, l_ in fils(c_)) or any(proche(l_[-2][0], xa_) and proche(l_[-2][1], yh_) and proche(l_[-1][1], r_[4]) for l_ in rails)
        bas_ = any(proche(l_[0][0], xa_) and proche(l_[-1][0], xa_) and {round(l_[0][1], 2), round(l_[-1][1], 2)} == {round(yb_, 2), round(r_[2], 2)}
                   for _, l_ in fils(c_)) or any(proche(l_[-2][0], xa_) and proche(l_[-2][1], yb_) and proche(l_[-1][1], r_[2]) for l_ in rails)
        ok(haut_ and bas_, f"{NOM[6]} : l’appareil en x = {xa_:.2f} est relié aux deux fils (une branche)")
        ok(any(n_[3] == f"${fr(U2)}$ V" and "text=otNavy" in n_[0] and proche(n_[1], r_[3] + 0.12) for n_ in noeuds(c_)),
           f"{NOM[6]} : 230 V écrit à côté de l’appareil en x = {xa_:.2f}")
    xs_ = sorted((r_[1] + r_[3]) / 2 for r_ in app_)
    pts_n = [(float(x), float(y)) for x, y in re.findall(rf"\\fill\[otInk\] {PT} circle \(2pt\);", c_)]
    ok(len(pts_n) == 2 and sum(1 for x, y in pts_n if proche(x, xs_[0]) and (proche(y, yh_) or proche(y, yb_))) == 2,
       f"{NOM[6]} : deux nœuds à la première branche")
    ok(xg_ < xs_[0] < xs_[1], f"{NOM[6]} : secteur à gauche, puis les deux branches")
    ok([n_[3] for n_ in noeuds(c_)].count(f"${fr(U2)}$ V") == 3, f"{NOM[6]} : 230 V pour le secteur et pour chaque appareil")
c_ = CODE[7]
K2 = float(FIG.EX2_BARRE_CM)
b1_ = [r_ for r_ in rectangles(c_) if "fill=cPuiss!45" in r_[0]]
b2_ = [r_ for r_ in rectangles(c_) if "fill=cPuiss!20" in r_[0]]
ok(len(b1_) == len(b2_) == 1, f"{NOM[7]} : deux barres de puissance")
if len(b1_) == len(b2_) == 1:
    ok(proche(b1_[0][3] - b1_[0][1], K2 * PG2) and proche(b2_[0][3] - b2_[0][1], K2 * PC2) and proche(b1_[0][3], b2_[0][1])
       and proche(b1_[0][2], b2_[0][2]) and proche(b1_[0][4], b2_[0][4]), f"{NOM[7]} : barres de 1 400 W et 1 100 W à l’échelle, mises bout à bout")
    acc_ = re.findall(rf"\\draw\[cPuiss, line width=0\.9pt, decorate, decoration=\{{brace, amplitude=5pt, mirror\}}\] {PT} -- {PT};", c_)
    ok(len(acc_) == 1 and proche(float(acc_[0][0]), b1_[0][1]) and proche(float(acc_[0][2]), b2_[0][3]), f"{NOM[7]} : l’accolade du total couvre les deux barres")
    ech_ = re.findall(rf"\\draw\[otInk, line width=1pt\] {PT} -- {PT} ", c_)
    ok(len(ech_) == 1 and proche(float(ech_[0][2]) - float(ech_[0][0]), 1) and f"$1$ cm pour ${fr(1 / FIG.EX2_BARRE_CM)}$ W" in textes(c_),
       f"{NOM[7]} : barre d’échelle de 1 cm pour 400 W")
c_ = CODE[9]
IMAX_C, ANG_C = FIG.EX2_CADRAN
arc_ = re.findall(rf"\\draw\[otInk, line width=1pt\] {PT} arc\[start angle=180, end angle=0, radius={NBX}\];", c_)
ok(len(arc_) == 1, f"{NOM[9]} : le cadran en demi-cercle")
if arc_:
    R9 = float(arc_[0][2])
    CX9, CY9 = float(arc_[0][0]) + R9, float(arc_[0][1])

    def pos9(i, rr):
        a = math.radians(180 - float(F(i) / IMAX_C) * ANG_C)
        return CX9 + rr * math.cos(a), CY9 + rr * math.sin(a)

    for i_ in range(0, int(IMAX_C) + 1, 4):
        ok(any(n_[3] == f"${i_}$" and proche(n_[1], pos9(i_, R9 + 0.28)[0]) and proche(n_[2], pos9(i_, R9 + 0.28)[1]) for n_ in noeuds(c_)),
           f"{NOM[9]} : graduation {i_} A à sa place")
    ok(sum(1 for s_ in segments(c_) if s_[0] == "otInk, line width=0.8pt" and proche(math.hypot(s_[1] - CX9, s_[2] - CY9), R9)) == int(IMAX_C) // 2 + 1,
       f"{NOM[9]} : un trait tous les 2 A")
    aig_ = fleches(c_, COURANT)
    ok(len(aig_) == 1 and proche(aig_[0][1], CX9) and proche(aig_[0][2], CY9), f"{NOM[9]} : l’aiguille part du centre du cadran")
    if aig_:
        ang_ = math.degrees(math.atan2(aig_[0][4] - CY9, aig_[0][3] - CX9))
        ok(abs(ang_ - (180 - float(I2B / IMAX_C) * ANG_C)) < 0.05, f"{NOM[9]} : l’aiguille indique 16,1 A ({ang_:.2f}°)")
        ok(math.hypot(aig_[0][3] - CX9, aig_[0][4] - CY9) < R9, f"{NOM[9]} : l’aiguille reste dans le cadran")
    zone_ = re.findall(rf"\\fill\[cDanger!30\] {PT} arc\[start angle={NBX}, end angle=0, radius={NBX}\] -- {PT} arc\[start angle=0, end angle={NBX}, radius={NBX}\] -- cycle;", c_)
    ok(len(zone_) == 1, f"{NOM[9]} : une zone rouge")
    if zone_:
        z_ = [float(v_) for v_ in zone_[0]]
        a16_ = 180 - float(F(IM2) / IMAX_C) * ANG_C
        ok(abs(z_[2] - a16_) < 0.01 and abs(z_[6] - a16_) < 0.01 and proche(z_[3], R9) and proche(z_[0], pos9(IM2, R9)[0]) and proche(z_[1], pos9(IM2, R9)[1])
           and proche(z_[4], CX9 + z_[7]) and proche(z_[5], CY9) and 0 < z_[7] < R9, f"{NOM[9]} : la zone rouge commence à 16 A et va jusqu’à 20 A")
        ok(a16_ > ang_ > 0 if aig_ else False, f"{NOM[9]} : l’aiguille est dans la zone rouge")

# --- Exercice 3 : jauge de l'énoncé, jauge de la batterie, frise de la nuit, tableau de proportionnalité
c_ = CODE[10]
cad_ = [r_ for r_ in rectangles(c_) if r_[0].startswith("otInk, line width=0.8pt, fill=white, rounded corners=1.5pt")]
rem_ = [r_ for r_ in rectangles(c_) if r_[0] == "otGreen"]
ok(len(cad_) == 1 and len(rem_) == 1 and proche(rem_[0][1] - cad_[0][1], 0.06)
   and proche((rem_[0][3] - rem_[0][1]) / ((cad_[0][3] - cad_[0][1]) - 0.12), float(DEP3) / 100), f"{NOM[10]} : la jauge de l’énoncé est remplie à 20 %")
c_ = CODE[12]
KJ3 = float(FIG.EX3_JAUGE_CM)
deja_ = [r_ for r_ in rectangles(c_) if r_[0] == "fDeja"]
charge_ = [r_ for r_ in rectangles(c_) if r_[0] == "fCharge"]
bord_ = [r_ for r_ in rectangles(c_) if r_[0].startswith("otInk, line width=1pt, rounded corners=2pt")]
ok(len(deja_) == len(charge_) == len(bord_) == 1, f"{NOM[12]} : la jauge, la partie déjà chargée, la partie à recharger")
if len(deja_) == len(charge_) == len(bord_) == 1:
    x0_ = bord_[0][1]
    ok(proche(bord_[0][3] - x0_, 100 * KJ3) and proche(deja_[0][1], x0_) and proche(deja_[0][3], x0_ + KJ3 * float(DEP3))
       and proche(charge_[0][1], x0_ + KJ3 * float(DEP3)) and proche(charge_[0][3], x0_ + KJ3 * float(ARR3)), f"{NOM[12]} : jauge de 0 à 100 %, de 20 % à 80 %, à l’échelle")
    for p_ in range(0, 101, 20):
        ok(any(n_[3] == f"${p_}$ \\%" and proche(n_[1], x0_ + KJ3 * p_) for n_ in noeuds(c_)), f"{NOM[12]} : graduation {p_} %")
    acc_ = re.findall(rf"\\draw\[otGreenDark, line width=0\.9pt, decorate, decoration=\{{brace, amplitude=5pt, mirror\}}\] {PT} -- {PT};", c_)
    ok(len(acc_) == 1 and proche(float(acc_[0][0]), charge_[0][1]) and proche(float(acc_[0][2]), charge_[0][3]), f"{NOM[12]} : l’accolade couvre la partie à recharger")
    ok(sum(1 for s_ in segments(c_) if s_[0] == "otInk!55, line width=0.5pt" and abs((s_[1] - x0_) / KJ3 - 10 * round((s_[1] - x0_) / KJ3 / 10)) < 0.05) == 9, f"{NOM[12]} : un trait tous les 10 %")
c_ = CODE[13]
K4 = float(FIG.EX3_FRISE_CM)
nuit_ = [r_ for r_ in rectangles(c_) if r_[0] == "otNavy!10"]
axe_ = [s_ for s_ in segments(c_) if "-{Stealth" in s_[0] and s_[0].startswith("otInk")]
ok(len(nuit_) == 1 and len(axe_) == 1, f"{NOM[13]} : les heures creuses et l’axe du temps")
if nuit_ and axe_:
    x0_ = axe_[0][1]
    ok(proche(nuit_[0][1], x0_) and proche(nuit_[0][3], x0_ + K4 * float(HC3)), f"{NOM[13]} : heures creuses de 22 h à 6 h, à l’échelle")
    for h_ in range(0, 15, 2):
        ok(any(n_[3] == f"${(int(HD3) + h_) % 24}$ h" and proche(n_[1], x0_ + K4 * h_) for n_ in noeuds(c_)), f"{NOM[13]} : graduation {(int(HD3) + h_) % 24} h")
    for coul_, duree_, quoi in (("otGreen!55", TB3, "borne"), ("cDanger!55", TP3, "prise")):
        b_ = [r_ for r_ in rectangles(c_) if f"fill={coul_}" in r_[0]]
        ok(len(b_) == 1 and proche(b_[0][1], x0_) and proche(b_[0][3] - b_[0][1], K4 * float(duree_)), f"{NOM[13]} : recharge à la {quoi} à l’échelle")
        if b_:
            ok((b_[0][3] < nuit_[0][3]) == (duree_ < HC3), f"{NOM[13]} : recharge à la {quoi} avant ou après 6 h")
c_ = CODE[14]
tab_ = re.search(rf"\\draw\[otInk!70, line width=0\.7pt\] {PT} -- {PT} {PT} -- {PT} {PT} -- {PT};", c_)
cols_ = sorted({float(tab_.group(1)), float(tab_.group(3)), float(tab_.group(5)), float(tab_.group(9))}) if tab_ else []
ok(len(cols_) == 4, f"{NOM[14]} : le quadrillage du tableau")
for nom_l, attendu_l in (("énergie (kWh)", [f"${fr(CO3)}$", f"${fr(E3, 1)}$"]), ("distance (km)", ["$100$", f"${fr(D3)}$"])):
    y_l = [n_[2] for n_ in noeuds(c_) if n_[3] == nom_l]
    ligne_ = sorted((n_[1], n_[3]) for n_ in noeuds(c_) if y_l and proche(n_[2], y_l[0]))
    ok(len(y_l) == 1 and [t_ for _, t_ in ligne_] == [nom_l] + attendu_l, f"{NOM[14]} : ligne « {nom_l} » du tableau ({[t_ for _, t_ in ligne_]})")
    ok(len(cols_) == 4 and len(ligne_) == 3 and all(proche(x_, (cols_[j_] + cols_[j_ + 1]) / 2) for j_, (x_, _) in enumerate(ligne_)),
       f"{NOM[14]} : chaque nombre de la ligne « {nom_l} » dans sa colonne")
ok(K3 > 0 and fr(D3 / 100) == fr(K3) and f"$\\times\\ {fr(K3, 2)}$" in textes(c_), f"{NOM[14]} : coefficient de proportionnalité 1,95")

# --- valeurs écrites dans les schémas des corrigés : celles recalculées
for rang_, val_ in ((1, fr(U1)), (1, fr(P1)), (2, fr(I1, 1)), (2, fr(P1)), (3, fr(PKW1)), (3, fr(T1)), (3, fr(E1)), (3, sci(EJ1, 2)), (4, fr(PRIX1, 2)),
                    (4, fr(C1, 2)), (6, fr(U2)), (7, fr(PG2)), (7, fr(PC2)), (7, fr(P2)), (7, fr(I2, 1)), (8, fr(IM2)), (8, fr(PM2)), (9, fr(I2B, 1)),
                    (9, fr(P2B)), (9, fr(PM2)), (11, fr(PP3)), (11, fr(PB3)), (11, fr(PP3 / 1000)), (11, fr(PB3 / 1000, 1)), (12, fr(CAP3)),
                    (12, fr(PC3)), (12, fr(E3, 1)), (13, fr(TB3, 1)), (13, fr(TP3, 1)), (13, fr(HC3)), (14, fr(E3, 1)), (14, fr(PRIX3, 2)),
                    (14, fr(C3, 2)), (14, fr(C3, 3)), (14, fr(D3)), (14, fr(K3, 2))):
    ok(re.search(rf"(?<![\d,}}]){re.escape(val_)}(?![\d{{])", " ".join(textes(CODE[rang_]))) is not None, f"{NOM[rang_]} : valeur {val_} absente du schéma")

# --- descriptions des images (exactes)
ALTS_ATTENDUS = [
    'Un appareil à raclette branché sur une prise du secteur, avec ses poêlons, et sa plaque signalétique agrandie qui indique 230 V et 1 200 W',
    'La plaque signalétique de l’appareil à raclette : 230 V est la tension nominale, celle de la prise du secteur, et 1 200 W la puissance nominale, reçue par l’appareil quand il est branché sous 230 V',
    'Calcul en chaîne : P = 1 200 W, divisé par U = 230 V, donne I ≈ 5,2 A ; I = 1 200 ÷ 230 ≈ 5,2 A',
    'Une frise de la soirée, de 0 à 2 h 30 min, graduée toutes les 30 minutes, puis le calcul en chaîne : P = 1,2 kW multiplié par t = 2,5 h donne E = 3 kWh, et 3 kWh valent 1,08 × 10⁷ J',
    'Calcul en chaîne : E = 3 kWh, multiplié par 0,20 € par kWh, donne un coût de 0,60 €',
    'Une multiprise branchée sur une prise murale de 230 V et marquée 16 A maximum, sur laquelle sont branchés un gaufrier de 1 400 W et une machine à café de 1 100 W ; à côté, un chauffe-plat de 1 200 W n’est pas encore branché',
    'Schéma électrique : le secteur et deux branches en dérivation, le gaufrier et la machine à café ; la tension aux bornes de chaque appareil vaut 230 V, celle du secteur',
    'Une barre de 1 400 W pour le gaufrier, suivie d’une barre de 1 100 W pour la machine à café, à l’échelle : en tout 2 500 W ; puis I = 2 500 ÷ 230 ≈ 10,9 A dans le câble de la multiprise',
    'Calcul en chaîne : U = 230 V, multiplié par l’intensité maximale de 16 A, donne une puissance maximale de 3 680 W',
    'Un cadran gradué de 0 à 20 A, avec une zone rouge au-delà de 16 A : l’aiguille de l’intensité dans le câble, 16,1 A avec le chauffe-plat, est dans la zone rouge ; 3 700 W > 3 680 W',
    'Une voiture électrique garée devant le mur d’une maison, qui porte une prise domestique de 230 V et 10 A et une borne murale de 230 V et 32 A ; la jauge de la batterie indique 20 %',
    'Deux calculs en chaîne : pour la prise domestique, 230 V multiplié par 10 A donne 2 300 W, soit 2,3 kW ; pour la borne murale, 230 V multiplié par 32 A donne 7 360 W, environ 7,4 kW',
    'La batterie de 52 kWh dessinée comme une jauge graduée de 10 % en 10 % : la partie de 0 à 20 % est déjà chargée, la partie de 20 % à 80 % est à recharger, soit 60 % de la capacité et 31,2 kWh',
    'Une frise horaire de 22 h à 12 h le lendemain, avec les heures creuses de 22 h à 6 h : la recharge à la borne murale, environ 4,2 h, finit avant 6 h ; la recharge à la prise domestique, environ 13,6 h, dépasse 6 h',
    'Calcul du coût : 31,2 kWh multiplié par 0,16 € par kWh donne environ 4,99 € ; tableau de proportionnalité : 16 kWh pour 100 km, 31,2 kWh pour 195 km, avec le coefficient 1,95',
    'Aperçu : exercices corrigés sur la puissance et l’énergie électrique en 3e, avec une prise électrique et un éclair',
]
ok([f["alt"] for f in INFO["figures"]] == ALTS_ATTENDUS, "descriptions des images ≠ attendues")


def txt(x, d=None):
    return fr(x, d).replace("\\,", " ").replace("{,}", ",")


AL_ = {f["nom"]: f["alt"] for f in INFO["figures"]}
for i_, m_ in ((0, f"{txt(U1)} V et {txt(P1)} W"), (2, f"I = {txt(P1)} ÷ {txt(U1)} ≈ {txt(I1, 1)} A"),
               (3, f"P = {txt(PKW1)} kW multiplié par t = {txt(T1)} h donne E = {txt(E1)} kWh, et {txt(E1)} kWh valent {txt(EJ1 / 10 ** 7, 2)} × 10⁷ J"),
               (4, f"E = {txt(E1)} kWh, multiplié par {txt(PRIX1, 2)} € par kWh, donne un coût de {txt(C1, 2)} €"),
               (5, f"prise murale de {txt(U2)} V et marquée {txt(IM2)} A maximum"), (5, f"un gaufrier de {txt(PG2)} W et une machine à café de {txt(PC2)} W"),
               (5, f"un chauffe-plat de {txt(PCH2)} W"), (7, f"en tout {txt(P2)} W ; puis I = {txt(P2)} ÷ {txt(U2)} ≈ {txt(I2, 1)} A"),
               (8, f"U = {txt(U2)} V, multiplié par l’intensité maximale de {txt(IM2)} A, donne une puissance maximale de {txt(PM2)} W"),
               (9, f"{txt(I2B, 1)} A avec le chauffe-plat, est dans la zone rouge ; {txt(P2B)} W > {txt(PM2)} W"),
               (10, f"prise domestique de {txt(U3)} V et {txt(IP3)} A et une borne murale de {txt(UB3)} V et {txt(IB3)} A ; la jauge de la batterie indique {txt(DEP3)} %"),
               (11, f"donne {txt(PP3)} W, soit {txt(PP3 / 1000)} kW"), (11, f"donne {txt(PB3)} W, environ {txt(PB3 / 1000, 1)} kW"),
               (12, f"La batterie de {txt(CAP3)} kWh"), (12, f"soit {txt(PC3)} % de la capacité et {txt(E3, 1)} kWh"),
               (13, f"la recharge à la borne murale, environ {txt(TB3, 1)} h, finit avant {txt(HF3)} h"),
               (13, f"la recharge à la prise domestique, environ {txt(TP3, 1)} h, dépasse {txt(HF3)} h"),
               (14, f"{txt(E3, 1)} kWh multiplié par {txt(PRIX3, 2)} € par kWh donne environ {txt(C3, 2)} €"),
               (14, f"{txt(CO3)} kWh pour 100 km, {txt(E3, 1)} kWh pour {txt(D3)} km, avec le coefficient {txt(K3, 2)}")):
    ok(m_ in AL_.get(NOM[i_], ""), f"{NOM[i_]} : description « {m_[:60]} » absente ou fausse")
ok(AL_.get(INFO["vignette"], "").startswith("Aperçu : "), "description de la carte")

# --- FAQ : figée, exemples recalculés, absents des exercices, questions uniques sur le site
FAQ_ATTENDUE = [
    ['Comment calculer la puissance électrique d’un appareil ?',
     'On multiplie la tension par l’intensité : P = U × I, avec U en volts, I en ampères et P en watts. Un appareil branché sous 230 V et traversé par un courant de 4 A reçoit une puissance de 230 × 4 = 920 W.'],
    ['Comment calculer l’énergie électrique consommée par un appareil ?',
     'On multiplie la puissance par la durée de fonctionnement : E = P × t. Avec P en kilowatts et t en heures, l’énergie est en kilowattheures : un radiateur de 1,5 kW qui fonctionne pendant 5 h consomme 1,5 × 5 = 7,5 kWh. Avec P en watts et t en secondes, elle est en joules.'],
    ['Comment convertir des kilowattheures en joules ?',
     '1 kWh = 3,6 × 10⁶ J, car 1 kW = 1 000 W et 1 h = 3 600 s, et 1 000 × 3 600 = 3 600 000 J. Pour convertir, on multiplie par 3,6 × 10⁶ : 2 kWh valent 2 × 3,6 × 10⁶ = 7,2 × 10⁶ J.'],
    ['Comment calculer le prix de l’électricité consommée ?',
     'On multiplie l’énergie consommée, en kilowattheures, par le prix d’un kilowattheure. À 0,25 € le kilowattheure, une consommation de 12 kWh coûte 12 × 0,25 = 3 €. Une énergie donnée en wattheures se divise d’abord par 1 000.'],
    ['Pourquoi ne faut-il pas brancher trop d’appareils sur une multiprise ?',
     'Les appareils branchés sur une multiprise sont en dérivation : leurs puissances et leurs intensités s’ajoutent dans le câble. Avec un radiateur de 2 000 W et un fer à repasser de 2 200 W, la puissance totale atteint 4 200 W, et l’intensité 4 200 ÷ 230 ≈ 18,3 A, bien plus que les 16 A d’une multiprise courante : le câble chauffe et peut provoquer un incendie.'],
    ['Quelle est la différence entre la puissance et l’énergie ?',
     'La puissance, en watts, est l’énergie reçue par un appareil chaque seconde ; l’énergie, en joules ou en kilowattheures, dépend aussi de la durée de fonctionnement. Un appareil de 1 000 W reçoit 1 000 J chaque seconde : en 1 h, soit 3 600 s, il reçoit 1 000 × 3 600 = 3,6 × 10⁶ J, c’est-à-dire 1 kWh.'],
]
ok(INFO["faq"] == FAQ_ATTENDUE, "FAQ ≠ attendue")
REP_FAQ = " ".join(r_ for _, r_ in INFO["faq"])
ok(230 * 4 == 920 and F(15, 10) * 5 == F(75, 10) and 12 * F(25, 100) == 3 and 2000 + 2200 == 4200 and arr(F(4200, 230), 1) == F(183, 10)
   and arr(F(4200, 230), 1) > 16 and 2 * KWH == F(72, 10) * 10 ** 6 and 1000 * 3600 == KWH, "FAQ : exemples recalculés")
ok("P = U × I" in REP_FAQ and "E = P × t" in REP_FAQ and "1 kWh = 3,6 × 10⁶ J" in REP_FAQ and "sont en dérivation" in REP_FAQ
   and "l’énergie reçue par un appareil chaque seconde" in REP_FAQ, "FAQ : les lois du cours")
PLAT = re.sub(r"\\[,;]", " ", CORPS.replace("{,}", ",")).replace("$", "")
for deja in ("920", "1,5", "7,5", "0,25", "12", "2 000", "2 200", "4 200", "18,3", "7,2"):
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

EXAMEN = "Type brevet"
NEX = len(PAGE["questions"])
ok(len(INFO["titreSeo"]) <= 65, f"titreSeo trop long ({len(INFO['titreSeo'])})")
ok(140 <= len(INFO["description"]) <= 160, f"description : {len(INFO['description'])} caractères")
ok(all(re.search(rf"\b{NEX} exercices\b", INFO[c_]) for c_ in ("description", "chapo", "resume")) and NEX == 3, "nombre d'exercices annoncé : 3")
ok(INFO["niveaux"] == ["Collège"] and INFO["theme"] == "3e · Puissance et énergie électrique" and INFO.get("section") == "3e" and "chapitresLies" not in INFO
   and "anciennesAdresses" not in INFO, "niveau, thème et classe")
ok(ICI.parent.name == "exercices-corriges-physique-chimie" and INFO["slug"] == SLUG == "puissance-et-energie-electrique-3e"
   and INFO["titreCourt"] == "Puissance et énergie électrique", "rubrique, adresse et titre court")
ok(INFO["titre"] == "Puissance et énergie électrique : exercices corrigés (3e)" and "type brevet" in TEXTE.lower(), "titre ; exercice type brevet en 3e")
ok(INFO["titreSeo"] == "Puissance et énergie électrique : exercices corrigés 3e", "titre pour les moteurs de recherche")
ok(INFO["chapo"] == "Lire les valeurs nominales d’un appareil, calculer une puissance avec P = U × I, une énergie en kilowattheures et en joules avec "
   "E = P × t, le coût de l’électricité, vérifier qu’une multiprise n’est pas surchargée, puis un exercice type brevet sur la recharge d’une voiture "
   "électrique : 3 exercices de physique-chimie corrigés pas à pas, avec un schéma à chaque question."
   and INFO["resume"] == "3 exercices : P = U × I, E = P × t, coût, multiprise, type brevet", "chapeau et résumé")
ok(INFO["description"] == "3 exercices corrigés sur la puissance et l’énergie électrique en 3e : P = U × I, E = P × t, kWh et joules, coût, multiprise "
   "et exercice type brevet.", "description")
ok(INFO["ordre"] == 27 and INFO["vignette"] == "carte-exercices-puissance-et-energie", "ordre et vignette")
ordres = {json.loads(p_.read_text(encoding="utf-8").split("\n---\n")[0].removeprefix("---\n")).get("ordre")
          for p_ in (FRONT / "contenu" / "exercices-corriges-physique-chimie").glob("*/formulaire.md") if p_.parent.name != SLUG}
ok(INFO["ordre"] not in ordres, f"ordre déjà pris par une autre page ({sorted(o for o in ordres if o is not None)})")
ok(len(INFO["motsCles"]) == len(set(INFO["motsCles"])) >= 10 and INFO["motsCles"][0] == "puissance et énergie électrique exercices corrigés"
   and {"puissance électrique 3e exercice corrigé", "énergie électrique 3e exercice", "calculer la puissance P = U × I", "calculer l’énergie E = P × t",
        "convertir des kWh en joules", "calculer le coût de l’énergie électrique", "valeurs nominales plaque signalétique",
        "multiprise surcharge intensité maximale", "puissance et énergie exercice type brevet", "recharge d’une voiture électrique exercice",
        "kilowattheure exercice 3e"} <= set(INFO["motsCles"]), "mots-clés")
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
    '*Valeurs nominales, $P = U \\times I$, $E = P \\times t$, coût · Facile · 15 minutes*',
    '*Montage en dérivation, puissance totale, intensité maximale · Moyen · 20 minutes*',
    '*Puissance, énergie, durée de recharge, coût · Type brevet · 30 minutes*',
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
ok(INFO["liees"] == ["exercices-corriges-physique-chimie/loi-d-ohm-4e", "physique-chimie/lois-de-l-electricite",
                     "physique-chimie/formules-physique-chimie-brevet", "physique-chimie/unites-si-constantes-physiques"], "pages liées")
for chemin in INFO["liees"]:
    ok((FRONT / "contenu" / chemin / "formulaire.md").exists(), f"page liée introuvable : {chemin}")
# lien retour : la page de la loi d'Ohm (4e) renvoie vers celle-ci, à la fin de son texte d'introduction
LIEN_RETOUR = (f"En 3e, les [exercices corrigés sur la puissance et l’énergie électrique](/ressources-gratuites/exercices-corriges-physique-chimie/{SLUG}/) "
               "prolongent ces lois avec $P = U \\times I$ et $E = P \\times t$.")
PM_T = (FRONT / "contenu" / "exercices-corriges-physique-chimie" / "loi-d-ohm-4e" / "formulaire.md").read_text(encoding="utf-8")
retour = json.loads(PM_T.split("\n---\n")[0].removeprefix("---\n"))
ok(f"exercices-corriges-physique-chimie/{SLUG}" in retour.get("liees", []), "lien retour absent : loi d’Ohm (4e)")
ok(PM_T.count(LIEN_RETOUR) == 1 and PM_T.count(f"/exercices-corriges-physique-chimie/{SLUG}/") == 1
   and PM_T.index(LIEN_RETOUR) < PM_T.index("## Exercice 1"), "lien retour : une phrase dans l’introduction de la page de la loi d’Ohm")
for lien in re.findall(r"\]\((/ressources-gratuites/[^)]*)\)", CORPS):
    ok(lien.endswith("/"), f"lien sans « / » final : {lien}")
    ok((FRONT / "contenu" / lien.removeprefix("/ressources-gratuites/").strip("/") / "formulaire.md").exists(), f"lien mort : {lien}")
ok(len(re.findall(r"\]\((/ressources-gratuites/[^)]*)\)", CORPS)) == 3, "trois liens dans le texte")
# redirection de l'ancien chapitre « puissance et énergie électriques » (3e)
retraits = (FRONT / "scripts" / "ressources" / "retraits.mjs").read_text(encoding="utf-8")
bloc_r = re.search(rf"'{SLUG}': \[(.*?)\]", retraits, re.S)
CHAP = {"3e/puissance-et-energie-electriques"}
ok(bloc_r is not None and set(re.findall(r"'([^']+)'", bloc_r.group(1))) == CHAP, "retraits.mjs : le chapitre de la puissance et de l’énergie n’est pas redirigé vers la page")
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
ok(len(formules) >= 177, f"formules lues : {len(formules)}")
for f_ in formules:
    ok(not re.search(r"(?<![\\A-Za-z])(imes|frac|dfrac|times|div|approx|text|mathrm|qquad|quad|left|right|sqrt|longrightarrow|cdot|rho|max|textcolor)\b", f_),
       f"commande LaTeX sans antislash : {f_[:40]}")
    ok(f_.count("{") == f_.count("}") and len(re.findall(r"\\left(?![a-z])", f_)) == len(re.findall(r"\\right(?![a-z])", f_)),
       f"accolades ou parenthèses déséquilibrées : {f_[:40]}")
# unités : une grandeur physique n'est jamais écrite sans son unité dans un encadré « résultat »
UNITES_TXT = r"(?:kWh|kW|km|W|V|A|J|h|€|%)"
AVEC_UNITE = {arr(I1, 1), E1, C1, P2, arr(I2, 1), PM2, P2B, arr(I2B, 1), PP3 / 1000, arr(PB3 / 1000, 1), E3, arr(TP3, 1), arr(TB3, 1), arr(C3, 2), D3}
for k in sorted(CO):
    for r_ in boites(CO[k], "resultat"):
        for m in re.finditer(r"\$([^$]*\d[^$]*)\$(?!\s*" + UNITES_TXT + r"(?![\w]))", r_):
            nums_ = [t_[1][0] for t_ in jetons(m.group(1)) if t_[0] == "num"]
            ok(not nums_ or nums_[-1] not in AVEC_UNITE, f"Ex{k} : résultat sans unité ({m.group(1)})")
# contextes : pas déjà dans les pages liées, les autres pages de physique-chimie ni les chapitres d'électricité et d'énergie du site
CHANTIER = FRONT / "cours" / "format_v1" / "chantier"
chapitres = []
for dossier, num in (("3e-pc", "526"), ("3e-pc", "528"), ("3e-pc", "529"), ("3e-pc", "530"), ("4e-pc", "542"), ("4e-pc", "543"), ("4e-pc", "544"),
                     ("4e-pc", "545"), ("5e-pc", "558"), ("5e-pc", "559"), ("5e-pc", "560")):
    d_ = next(CHANTIER.joinpath(dossier).glob(f"{num}_*"), None)
    ok(d_ is not None, f"chapitre {num} introuvable")
    if d_:
        chapitres += [p_.read_text(encoding="utf-8") for p_ in d_.glob("*.txt")]
ok(len(chapitres) >= 30, f"chapitres du site : cours, fiches et exercices lus ({len(chapitres)})")
ok(any("multiprise" in c_ for c_ in chapitres) and any("E = P \\times t" in c_ for c_ in chapitres),
   "chapitres du site : ceux de la puissance et des circuits sont bien lus")
autres = [(FRONT / "contenu" / chemin / "formulaire.md").read_text(encoding="utf-8") for chemin in INFO["liees"]]
autres += [p_.read_text(encoding="utf-8") for p_ in (FRONT / "contenu" / "exercices-corriges-physique-chimie").glob("*/formulaire.md") if p_.parent.name != SLUG]
autres += [p_.read_text(encoding="utf-8") for p_ in (FRONT / "contenu" / "physique-chimie").glob("*/formulaire.md")]
for autre in autres + chapitres:
    autre = autre.replace(LIEN_RETOUR, "")
    for propre in ("raclette", "gaufrier", "handball", "buvette", "chauffe-plat", "Anouk", "Timéo", "borne murale"):
        ok(not re.search(rf"(?<![\w]){re.escape(propre)}(?![\w])", autre, re.I), f"contexte déjà présent dans une page voisine ou un chapitre : {propre}")
# données : jamais celles des exercices des chapitres (voiture de 50 kWh qui consomme 15 kWh, multiprise de 18,9 A)
for donnee in (r"\$50\$ kWh", r"\$15\$ kWh", r"18\{,\}9", r"8\{,\}7", r"9\{,\}6"):
    ok(not re.search(donnee, CORPS), f"donnée d’un exercice d’un chapitre reprise : {donnee}")
STATS_MIN = {"egalites": 48, "arrondis": 18, "comparaisons": 7, "unites": 21, "symboles": 40}
ok(all(stats[k_] >= v_ for k_, v_ in STATS_MIN.items()), f"relations lues : {stats}")
print(f"{controles} contrôles ({stats['egalites']} égalités, {stats['arrondis']} arrondis, {stats['comparaisons']} comparaisons, "
      f"{stats['unites']} avec unités des deux côtés, {stats['symboles']} unités de grandeurs nommées, {stats['nommees']} relations entre grandeurs nommées, "
      f"{stats['puissances']} avec une puissance de 10 calculée), {len(erreurs)} erreur(s)")
for e_ in erreurs[:40]:
    print("  ✗", e_)
sys.exit(1 if erreurs else 0)
