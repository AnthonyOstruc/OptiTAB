# -*- coding: utf-8 -*-
"""Vérification de la page « Masse et volume : exercices corrigés (5e) ».

    python -X utf8 contenu/exercices-corriges-physique-chimie/masse-et-volume-5e/verifier.py

1. Les lectures sont refaites dans les dessins : les nombres affichés par
   les balances, les graduations du verre mesureur et de l'éprouvette (nombres
   écrits, nombre d'intervalles, bas du ménisque), les points du graphique
   relus sur ses axes. Les conversions sont refaites ; la masse de la pâte
   est la somme de ses ingrédients ; une boule et une baguette de même masse
   ont bien le même volume dans le dessin ; la masse volumique du pavé (bois
   de pin) et celle du cadenas (acier) sont comparées aux tables ; celle du
   jus de pomme (sucre dissous) est comprise entre 1,03 et 1,07 g/mL.
2. Les données sont les mêmes dans les énoncés et dans figures.py ; chaque
   énoncé, chaque étape, chaque résultat et chaque erreur fréquente est
   réécrit à partir des seules données ; chaque réponse est celle du calcul.
3. Les schémas sont fidèles : barres et récipients à l'échelle écrite, eau
   sous le bas du ménisque, cadenas entièrement sous l'eau, pavé de bonnes
   dimensions et quadrillé en cubes de 1 cm, points sur une droite passant
   par l'origine ; textes et descriptions des images exacts ; les images des
   énoncés ne donnent pas les réponses.
4. Référencement et forme de la page (3 exercices, « Synthèse » en dernier,
   pas de brevet avant la 3e), redirection de l'ancien chapitre, lien retour,
   contextes absents des pages voisines et des chapitres du site.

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

# Grandeurs nommées de la page et leur dimension : aucune (les calculs de 5e portent sur des nombres et leurs unités)
SYMB_PAGE = {}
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


# ---------------------------------------------------------------- Rappel du cours et conseils
RAPPEL = boites(CORPS, "rappel")
ok(len(RAPPEL) == 1, "un seul rappel du cours")
pareil(RAPPEL[0] if RAPPEL else "", '- **Masse** : la quantité de matière d’un objet, notée $m$, en kilogrammes (kg), grammes (g) ou milligrammes (mg) ; elle se mesure avec une **balance**. La touche **TARE** remet l’écran à $0$ avec le récipient posé dessus.\n- **Volume** : la place qu’occupe un objet, noté $V$, en mètres cubes (m³), litres (L), millilitres (mL) ou centimètres cubes (cm³). Un litre vaut un décimètre cube, un millilitre vaut un centimètre cube, et $1$ m³ vaut $1\\,000$ L.\n- **Récipient gradué** : on calcule d’abord l’écart entre deux traits, puis on lit au **bas du ménisque**, l’œil à sa hauteur.\n- **Volume d’un solide** : pour un pavé, on multiplie la longueur, la largeur et la hauteur ; pour une forme irrégulière, on le mesure par **déplacement d’eau** : $V = V_2 - V_1$, l’objet entièrement sous l’eau.\n- **Masse et volume** sont deux grandeurs différentes : la masse ne dépend pas de la forme, et deux matières différentes de même volume n’ont pas la même masse.\n- **Proportionnalité** : pour une même substance, la masse est **proportionnelle** au volume, et le graphique est une droite qui passe par l’origine. Pour l’eau, $1$ mL a une masse d’environ $1$ g.', "rappel du cours")
CONSEIL = boites(CORPS, "conseil")
ok(len(CONSEIL) == 1, "un seul encadré de conseils")
pareil(CONSEIL[0] if CONSEIL else "", '- Les exercices vont de la **balance et des récipients gradués** à un **exercice de synthèse** : la pâte à pain, le cadenas et le pavé de bois, puis le jus de pomme du verger, qui rassemble tout.\n- Cherchez chaque exercice **seul, au brouillon**, puis ouvrez la correction détaillée : elle donne la méthode, chaque étape, le résultat et l’erreur fréquente à éviter.\n- Avant de lire un récipient gradué, **calculez l’écart entre deux traits** ; et écrivez toujours l’**unité** : g ou kg pour une masse, mL, L ou cm³ pour un volume.', "conseils de l’introduction")
for morceau in ("**Masse** : la quantité de matière d’un objet", "elle se mesure avec une **balance**",
                "La touche **TARE** remet l’écran à $0$ avec le récipient posé dessus", "**Volume** : la place qu’occupe un objet",
                "Un litre vaut un décimètre cube, un millilitre vaut un centimètre cube, et $1$ m³ vaut $1\\,000$ L",
                "on calcule d’abord l’écart entre deux traits, puis on lit au **bas du ménisque**, l’œil à sa hauteur",
                "pour un pavé, on multiplie la longueur, la largeur et la hauteur", "**déplacement d’eau** : $V = V_2 - V_1$, l’objet entièrement sous l’eau",
                "la masse ne dépend pas de la forme, et deux matières différentes de même volume n’ont pas la même masse",
                "la masse est **proportionnelle** au volume, et le graphique est une droite qui passe par l’origine",
                "Pour l’eau, $1$ mL a une masse d’environ $1$ g"):
    ok(morceau in (RAPPEL[0] if RAPPEL else ""), f"rappel : « {morceau[:50]} »")
for morceau in ("**balance et des récipients gradués**", "**exercice de synthèse**", "la méthode, chaque étape, le résultat et l’erreur fréquente",
                "**calculez l’écart entre deux traits**", "**unité** : g ou kg pour une masse, mL, L ou cm³ pour un volume"):
    ok(morceau in (CONSEIL[0] if CONSEIL else ""), f"conseils : « {morceau} »")
ok("brevet" not in TEXTE.lower(), "pas de brevet avant la 3e")
# les égalités d'unités du rappel, recalculées
ok(UNITES["L"] == UNITES["dm3"] and UNITES["mL"] == UNITES["cm3"] and UNITES["m3"][0] / UNITES["L"][0] == 1000,
   "rappel : 1 L = 1 dm³, 1 mL = 1 cm³, 1 m³ = 1 000 L")

# ---------------------------------------------------------------- Masses volumiques, relues dans le tableau du site
MV_TXT = (FRONT / "contenu" / "physique-chimie" / "masse-volumique-des-materiaux" / "formulaire.md").read_text(encoding="utf-8")


def rho_table(nom):
    """Masse volumique (g/mL) d'une ligne du tableau du site : (min, max)."""
    m_ = re.search(rf"^\| {re.escape(nom)} \| (\d[\d\u202f]*)(?: à (\d[\d\u202f]*))? \|", MV_TXT, re.M)
    ok(m_ is not None, f"tableau des masses volumiques : ligne « {nom} »")
    if not m_:
        return (F(-1), F(-1))
    a_ = F(int(re.sub(r"\D", "", m_.group(1))), 1000)
    return (a_, F(int(re.sub(r"\D", "", m_.group(2))), 1000) if m_.group(2) else a_)


RHO_EAU = rho_table("eau à 20\u00a0°C")[0]          # g/mL
RHO_ACIER = rho_table("acier")[0]
RHO_PIN = rho_table("pin sylvestre")
RHO_LAIT, RHO_HUILE = rho_table("lait"), rho_table("huile d’olive")
ok(arr(RHO_EAU, 0) == 1 and RHO_EAU < 1, f"1 mL d’eau a une masse d’environ 1 g ({float(RHO_EAU)} g)")


# ---------------------------------------------------------------- Lecture des dessins
def menisques(c_, coul="cEau"):
    """Surfaces de l'eau : (bord gauche, bord droit, hauteur du bas du ménisque)."""
    res = []
    for m_ in re.finditer(rf"\\draw\[{coul}, line width=[\d.]+pt\] {PT} \.\. controls {PT} \.\. {PT} -- {PT} \.\. controls {PT} \.\. {PT};", c_):
        g_ = [float(x_) for x_ in m_.groups()]
        ok(proche(g_[5], g_[7]) and g_[1] > g_[5] and g_[11] > g_[5], "surface de l’eau : horizontale, creusée au milieu")
        res.append((g_[0], g_[10], g_[5]))
    return res


def eaux(c_, coul="cEau!22"):
    """Eau dessinée sous une surface : (bord gauche, bord droit, fond, hauteur du bas du ménisque)."""
    res = []
    for m_ in re.finditer(rf"\\fill\[{coul}\] {PT} -- {PT} \.\. controls {PT} \.\. {PT} -- {PT} \.\. controls {PT} \.\. {PT} -- {PT} -- cycle;", c_):
        g_ = [float(x_) for x_ in m_.groups()]
        res.append((g_[0], g_[14], g_[1], g_[7]))
    return res


def nombres_gris(c_, ancre, xmin=-99, xmax=99):
    """Nombres écrits en gris (graduations) : (valeur, x, y)."""
    return sorted((int(m_.group(1)), x_, y_) for o_, x_, y_, t_ in noeuds(c_) for m_ in [re.fullmatch(r"\$(\d+)\$", t_)]
                  if m_ and f"anchor={ancre}," in o_ and "text=otMuted" in o_ and xmin < x_ < xmax)


def lecture(c_, x1, x2, quoi, sur_trait=True):
    """Volume lu sur un récipient gradué dessiné : traits partant de la paroi gauche x1, nombres écrits à sa gauche, bas du
    ménisque entre x1 et x2. Renvoie (volume, écart entre deux traits, intervalles entre deux nombres écrits, nombre écrit
    sous le ménisque, traits au-dessus de ce nombre, volume au fond de l'eau dessinée)."""
    traits = sorted(s_[2] for s_ in segments(c_) if s_[0].startswith("otInk, line width") and proche(s_[1], x1) and proche(s_[2], s_[4]) and s_[3] > s_[1])
    nombres = [(v_, y_) for v_, _, y_ in nombres_gris(c_, "east", x1 - 0.2, x1)]
    surf = [s_ for s_ in menisques(c_) if proche(s_[0], x1) and proche(s_[1], x2)]
    eau = [e_ for e_ in eaux(c_) if proche(e_[0], x1) and proche(e_[1], x2)]
    ok(len(nombres) >= 2 and len(surf) == 1 and len(eau) == 1 and len(traits) >= 3, f"{quoi} : nombres, traits, surface de l’eau et eau dessinés")
    if len(nombres) < 2 or len(surf) != 1 or len(eau) != 1 or len(traits) < 3:
        return F(-1), F(-1), -1, -1, -1, F(-1)
    ym = surf[0][2]
    ok(proche(eau[0][3], ym), f"{quoi} : l’eau remplit le récipient jusqu’au bas du ménisque")
    ok(all(any(proche(y_, t_) for t_ in traits) for _, y_ in nombres), f"{quoi} : chaque nombre écrit en face d’un trait")
    (va, ya), (vb, yb) = nombres[0], nombres[1]
    ok(all(abs((y_ - ya) * (vb - va) - (v_ - va) * (yb - ya)) < 0.003 * (vb - va) for v_, y_ in nombres)
       and len({b[0] - a[0] for a, b in zip(nombres, nombres[1:])}) == 1, f"{quoi} : nombres régulièrement espacés")
    n_ = sum(1 for t_ in traits if ya - 0.003 <= t_ <= yb + 0.003) - 1
    ecarts = [b - a for a, b in zip(traits, traits[1:])]
    ok(n_ > 0 and max(ecarts) - min(ecarts) < 0.003, f"{quoi} : traits régulièrement espacés")
    ecart = F(vb - va, max(n_, 1))
    val = lambda y_: va + (y_ - ya) * (vb - va) / (yb - ya)     # noqa: E731
    fond = F(round(val(eau[0][2]) * 1000), 1000)
    if not sur_trait:
        return F(round(val(ym) * 1000), 1000), ecart, n_, None, None, fond
    ok(sum(1 for t_ in traits if proche(t_, ym)) == 1, f"{quoi} : le bas du ménisque est sur un trait")
    dessous = max(((v_, y_) for v_, y_ in nombres if y_ <= ym + 0.003), default=(0, ya))
    au_dessus = sum(1 for t_ in traits if dessous[1] + 0.003 < t_ <= ym + 0.003)
    vol = dessous[0] + au_dessus * ecart
    ok(abs(float(vol) - val(ym)) < float(ecart) / 20, f"{quoi} : lecture ({float(vol)} mL) ≠ hauteur de l’eau ({val(ym):.2f} mL)")
    return vol, ecart, n_, dessous[0], au_dessus, fond


def ecrans(c_):
    """Nombres affichés par les balances, de gauche à droite, chacun dans un écran blanc."""
    res = []
    for o_, x_, y_, t_ in sorted(noeuds(c_), key=lambda n_: n_[1]):
        m_ = re.fullmatch(r"\$(\d+)\$ g", t_)
        if m_ and "font=\\otMedium" in o_ and "text=otInk," in o_:
            ok(sum(1 for r_ in rectangles(c_) if "fill=white" in r_[0] and r_[1] < x_ < r_[3] and r_[2] < y_ < r_[4]) == 1, f"écran de balance ({t_})")
            res.append(F(m_.group(1)))
    return res


def barres(c_, coul):
    """Barres d'une couleur : (début, fin, hauteur du milieu), de bas en haut puis de gauche à droite."""
    return sorted(((r_[1], r_[3], round((r_[2] + r_[4]) / 2, 3)) for r_ in rectangles(c_) if r_[0].startswith(coul + ", line width=0.8pt, fill=")),
                  key=lambda b_: (b_[2], b_[0]))


def echelle(c_, motif, quoi):
    """Échelle écrite sur une figure : cm par unité."""
    m_ = next((re.fullmatch(motif, t_) for t_ in textes(c_) if re.fullmatch(motif, t_)), None)
    ok(m_ is not None, f"{quoi} : échelle écrite")
    if not m_:
        return [F(1)]
    g_ = [F(x_.replace("{,}", ".")) for x_ in m_.groups()]
    return [g_[i_] / g_[i_ + 1] for i_ in range(0, len(g_), 2)]


# ---------------------------------------------------------------- Exercice 1 : la pâte à pain
C1 = code.get("balance-et-verre-mesureur", "")
SAL1 = lire(1, r"l’écran affiche \$(\d+)\$ g\. Il appuie sur la touche TARE", "saladier vide")
FAR1 = lire(1, r"jusqu’à ce que l’écran affiche \$(\d+)\$ g", "farine")
SEL1 = lire(1, r"ajoute \$(\d+)\$ g de sel", "sel")
LEV1 = lire(1, r"et \$(\d+)\$ g de levure", "levure")
NP1 = lire(1, r"en \$(\d+)\$ pâtons de même masse", "pâtons")
ok(ecrans(C1) == [SAL1, FAR1], f"Ex1 : écrans des balances ({ecrans(C1)}) ≠ énoncé")
ok("cFarine" not in C1.split("saladier vide")[0] and "cFarine" in C1.split("saladier vide")[1].split("verre mesureur")[0],
   "Ex1 : farine dans le seul saladier de droite")
EAU1, PAS1, INT1, BASE1, AU1, FOND1 = lecture(C1, FIG.VERRE[0], FIG.VERRE[2], "Ex1 : verre mesureur")
REP1 = PAS1 * INT1
ok(FOND1 == 0, "Ex1 : le fond du verre correspond à 0 mL")
AFF1 = SAL1 + FAR1                  # sans la tare : saladier et farine
MEAU1 = EAU1 * arr(RHO_EAU, 0)      # 1 mL d'eau : environ 1 g
PATE1 = FAR1 + MEAU1 + SEL1 + LEV1
PATON1 = PATE1 / NP1
ok(PATON1 == int(PATON1), "Ex1 : masse d’un pâton entière")
ok((FIG.EX1_SALADIER_G, FIG.EX1_FARINE_G, FIG.EX1_EAU_ML, FIG.EX1_SEL_G, FIG.EX1_LEVURE_G, FIG.EX1_PATONS, FIG.EX1_PATE_G, FIG.EX1_PATON_G,
    FIG.EX1_REPERE, FIG.EX1_INTERVALLES) == (SAL1, FAR1, EAU1, SEL1, LEV1, NP1, PATE1, PATON1, REP1, INT1), "Ex1 : données de figures.py")
KG1, L1, CL1 = FAR1 / 1000, EAU1 / 1000, EAU1 / 10
ok(KG1 * UNITES["kg"][0] == FAR1 * UNITES["g"][0] and L1 * UNITES["L"][0] == EAU1 * UNITES["mL"][0] == CL1 * UNITES["cL"][0], "Ex1 : conversions")

# ---------------------------------------------------------------- Exercice 2 : le cadenas et le pavé de bois
C2 = code.get("eprouvette-avant-et-apres-le-cadenas", "")
L2 = lire(2, r"pavé de bois de \$(\d+)\$ cm de long", "longueur")
LA2 = lire(2, r"\$(\d+)\$ cm de large", "largeur")
H2 = lire(2, r"\$(\d+)\$ cm de haut", "hauteur")
MC2 = lire(2, r"\$(\d+)\$ g pour le cadenas", "masse du cadenas")
MP2 = lire(2, r"\$(\d+)\$ g pour le pavé", "masse du pavé")
EPR2 = lire(2, r"éprouvette graduée de \$(\d+)\$ mL", "éprouvette")
VP2 = L2 * LA2 * H2                 # cm³ = mL
LECT2 = {}
for cle_ in ("avant", "apres"):
    LECT2[cle_] = lecture(C2, FIG.ZOOM[cle_][0], FIG.ZOOM[cle_][1], f"Ex2 : partie agrandie ({cle_})")
    ent_ = lecture(C2, FIG.EPR[cle_][0], FIG.EPR[cle_][1], f"Ex2 : éprouvette entière ({cle_})", sur_trait=False)
    ok(ent_[0] == LECT2[cle_][0] and ent_[5] == 0, f"Ex2 : l’éprouvette entière ({cle_}, {float(ent_[0])} mL) et sa partie agrandie disent le même volume, "
       "et son fond est à 0 mL")
    ok(nombres_gris(C2, "east", FIG.EPR[cle_][0] - 0.2, FIG.EPR[cle_][0])[-1][0] == EPR2, f"Ex2 : éprouvette de {EPR2} mL ({cle_})")
V1_2, PAS2, INT2, BAS2_1, AU2_1, _ = LECT2["avant"]
V2_2, PAS2b, INT2b, BAS2_2, AU2_2, _ = LECT2["apres"]
REP2 = PAS2 * INT2
ok((PAS2, INT2) == (PAS2b, INT2b), "Ex2 : les deux parties agrandies ont les mêmes graduations")
VC2 = V2_2 - V1_2                   # mL = cm³
RAP2 = VP2 / VC2
MB2 = MP2 * VC2 / VP2               # bois du pavé, même volume que le cadenas
ok(RAP2 == int(RAP2) and MB2 == int(MB2), "Ex2 : rapport des volumes et masse du bois entiers")
RHO_BOIS2, RHO_CAD2 = MP2 / VP2, MC2 / VC2
ok(RHO_PIN[0] <= RHO_BOIS2 <= RHO_PIN[1], f"Ex2 : bois du pavé ({float(RHO_BOIS2)} g/cm³) : celle du pin, {float(RHO_PIN[0])} à {float(RHO_PIN[1])}")
ok(abs(RHO_CAD2 / RHO_ACIER - 1) < F(1, 100), f"Ex2 : cadenas en acier ({float(RHO_CAD2):.3f} g/cm³ pour {float(RHO_ACIER)})")
ok(VP2 > VC2 and MC2 > MP2 and MC2 > 3 * MP2 and MC2 < 4 * MP2, "Ex2 : le pavé, plus gros ; le cadenas, plus de 3 fois plus lourd")
SOM2 = L2 + LA2 + H2
ok((FIG.EX2_L, FIG.EX2_LARG, FIG.EX2_H, FIG.EX2_PAVE_G, FIG.EX2_CADENAS_G, FIG.EX2_V1, FIG.EX2_V2, FIG.EX2_REPERE, FIG.EX2_INTERVALLES)
   == (L2, LA2, H2, MP2, MC2, V1_2, V2_2, REP2, INT2), "Ex2 : données de figures.py")

# ---------------------------------------------------------------- Exercice 3 : le jus de pomme du verger
C3 = code.get("pesee-du-jus-de-pomme", "")
PREM3 = lire(3, r"y verse \$(\d+)\$ mL de jus", "premier volume")
BECH3, AFF3 = (ecrans(C3) + [F(-1), F(-1)])[:2]
ok(len(ecrans(C3)) == 2 and f"bécher et ${fr(PREM3)}$ mL de jus" in textes(C3), "Ex3 : deux pesées, la seconde avec le jus")
JUS3 = AFF3 - BECH3
lig_v = re.search(r"^\| Volume de jus \(mL\) \|(.*)\|$", EN[3], re.M)
lig_m = re.search(r"^\| Masse du jus \(g\) \|(.*)\|$", EN[3], re.M)
ok(lig_v is not None and lig_m is not None, "Ex3 : tableau des mesures")
MES3 = list(zip((F(x_) for x_ in re.findall(r"\$(\d+)\$", lig_v.group(1) if lig_v else "")),
                (F(x_) for x_ in re.findall(r"\$(\d+)\$", lig_m.group(1) if lig_m else ""))))
ok(len(MES3) == 3, "Ex3 : trois mesures")


def graphe(c_, quoi):
    """Points du graphique, relus sur ses axes : (volume en mL, masse en g)."""
    gx = [(v_, x_) for v_, x_, _ in nombres_gris(c_, "north")]
    gy = [(v_, y_) for v_, _, y_ in nombres_gris(c_, "east")]
    ok(len(gx) >= 5 and len(gy) >= 5 and gx[0][0] == 0, f"{quoi} : graduations des axes")
    if len(gx) < 2 or len(gy) < 2:
        return (lambda x_: 0, lambda y_: 0)
    kx = (gx[-1][1] - gx[0][1]) / (gx[-1][0] - gx[0][0])
    ky = (gy[-1][1] - gy[0][1]) / (gy[-1][0] - gy[0][0])
    ok(all(abs(x_ - gx[0][1] - kx * (v_ - gx[0][0])) < 0.003 for v_, x_ in gx) and all(abs(y_ - gy[0][1] - ky * (v_ - gy[0][0])) < 0.003 for v_, y_ in gy),
       f"{quoi} : graduations régulières")
    y0_ = gy[0][1] - ky * gy[0][0]
    fleches_ = [s_ for s_ in segments(c_) if s_[0].startswith("otInk, line width=0.9pt, -{Stealth")]
    ok(len(fleches_) == 2 and all(proche(s_[1], gx[0][1]) and proche(s_[2], y0_) for s_ in fleches_), f"{quoi} : les deux axes partent de l’origine (0 ; 0)")
    return (lambda x_: F(round((x_ - gx[0][1]) / kx)), lambda y_: F(round(gy[0][0] + (y_ - gy[0][1]) / ky)))


def points(c_, coul, quoi):
    vx, my = graphe(c_, quoi)
    return sorted((vx(x_), my(y_)) for o_, x_, y_, r_ in cercles(c_) if o_ == coul)


ok(points(code.get("masse-du-jus-en-fonction-du-volume", ""), "cJus", "Ex3 : document 2") == MES3, "Ex3 : points du graphique ≠ tableau")
Q3 = [m_ / v_ for v_, m_ in [(PREM3, JUS3)] + MES3]
ok(len(set(Q3)) == 1, f"Ex3 : même quotient masse ÷ volume pour toutes les mesures ({[float(q_) for q_ in Q3]})")
RHO3 = Q3[0]
ok(F(103, 100) <= RHO3 <= F(107, 100) and RHO3 > RHO_EAU, f"Ex3 : jus de pomme, eau et sucre dissous ({float(RHO3)} g/mL)")
EAU3 = lire(3, r"\$(\d+)\$ mL d’eau ont une masse d’environ \$(?:\d+)\$ g", "volume d’eau")
MEAU3 = lire(3, r"\$\d+\$ mL d’eau ont une masse d’environ \$(\d+)\$ g", "masse de l’eau")
ok(arr(RHO_EAU * EAU3, 0) == MEAU3, "Ex3 : masse de 100 mL d’eau")
LITRE3 = RHO3 * 1000                # g pour 1 L
CUVE3 = lire(3, r"contient \$" + NB + r"\$ m³ de jus", "cuve")
CUVEL3 = CUVE3 * UNITES["m3"][0] / UNITES["L"][0]
KG3 = CUVEL3 * LITRE3 / 1000
ok(KG3 == int(KG3), "Ex3 : masse du jus de la cuve")
ok((FIG.EX3_BECHER_G, FIG.EX3_AFFICHE_G, FIG.EX3_PREMIER_ML, FIG.EX3_MESURES, FIG.EX3_CUVE_M3, FIG.EX3_G_PAR_100ML, FIG.EX3_CUVE_L, FIG.EX3_CUVE_KG)
   == (BECH3, AFF3, PREM3, [(int(v_), int(m_)) for v_, m_ in MES3], CUVE3, JUS3, CUVEL3, KG3), "Ex3 : données de figures.py")

# ---------------------------------------------------------------- Valeurs recalculées, écrites comme dans la page
V.update({
    "e1_sal": fr(SAL1), "e1_far": fr(FAR1), "e1_aff": fr(AFF1), "e1_faux": fr(FAR1 - SAL1), "e1_eau": fr(EAU1), "e1_pas": fr(PAS1),
    "e1_base": fr(BASE1), "e1_haut": fr(BASE1 + REP1), "e1_rep": fr(REP1), "e1_faux_l": fr(BASE1 + 10), "e1_kg": fr(KG1), "e1_l": fr(L1),
    "e1_cl": fr(CL1), "e1_faux_ml": fr(EAU1 * 1000), "e1_pate": fr(PATE1), "e1_paton": fr(PATON1),
    "e1_sel": fr(SEL1), "e1_lev": fr(LEV1), "e1_int": fr(INT1), "e1_np": fr(NP1),
    "e2_vp": fr(VP2), "e2_mp": fr(MP2), "e2_mc": fr(MC2), "e2_v1": fr(V1_2), "e2_v2": fr(V2_2), "e2_vc": fr(VC2), "e2_mb": fr(MB2),
    "e2_epr": fr(EPR2), "e2_l": fr(L2), "e2_la": fr(LA2), "e2_h": fr(H2), "e2_som": fr(SOM2), "e2_bas1": fr(BAS2_1), "e2_bas2": fr(BAS2_2),
    "e2_int": fr(INT2), "e2_rep": fr(REP2), "e2_pas": fr(PAS2), "e2_au1": fr(AU2_1), "e2_au2": fr(AU2_2), "e2_rap": fr(RAP2),
    "e2_rapm": fr(MC2 // MP2),
    "e3_bech": fr(BECH3), "e3_aff": fr(AFF3), "e3_jus": fr(JUS3), "e3_q": fr(RHO3), "e3_litre": fr(LITRE3),
    "e3_cuve": fr(CUVE3), "e3_cuve_l": fr(CUVEL3), "e3_kg": fr(KG3), "e3_prem": fr(PREM3), "e3_eau": fr(EAU3), "e3_meau": fr(MEAU3),
    "e3_fois": fr(UNITES["L"][0] / UNITES["mL"][0] / PREM3), "e3_faux1": fr(CUVE3 * 10), "e3_faux2": fr(CUVE3 * 100),
    "e3_v1": fr(MES3[0][0]), "e3_m1": fr(MES3[0][1]), "e3_v2": fr(MES3[1][0]), "e3_m2": fr(MES3[1][1]), "e3_v3": fr(MES3[2][0]), "e3_m3": fr(MES3[2][1]),
})
# ---------------------------------------------------------------- Textes des exercices, réécrits à partir des seules données
# (chaque «clé» est une valeur recalculée dans specifique_b.py)
pareil(contexte(1), T(r"""Pour faire du pain, Malo pose un saladier vide sur la balance de la cuisine : l’écran affiche $«e1_sal»$ g. Il appuie sur la touche TARE, puis verse de la farine jusqu’à ce que l’écran affiche $«e1_far»$ g. Il mesure l’eau dans un verre mesureur, ajoute $«e1_sel»$ g de sel et $«e1_lev»$ g de levure, puis pétrit le tout.

[IMAGE_1]"""), "Ex1 : énoncé")
pareil(posees(1), [T(r"""1. Quelle masse de farine Malo a-t-il versée ? Qu’aurait affiché l’écran s’il n’avait pas appuyé sur TARE ?"""),
                   T(r"""2. Combien de millilitres séparent deux traits du verre mesureur ? Quel volume d’eau Malo a-t-il mesuré ?"""),
                   T(r"""3. Convertir la masse de farine en kilogrammes, puis le volume d’eau en litres et en centilitres. Quelle est la masse de cette eau ?"""),
                   T(r"""4. Quelle est la masse de la pâte ? Malo la partage en $«e1_np»$ pâtons de même masse : deux boules et deux baguettes. Quelle est la masse de chaque pâton ? Une baguette a-t-elle la même masse qu’une boule ?""")], "Ex1 : questions")
pareil(etapes(1, 1), [T(r"""Malo a appuyé sur TARE avec le saladier posé : l’écran affiche directement la masse de la farine seule, $«e1_far»$ g."""),
                      T(r"""L’écran aurait affiché la masse du saladier et de la farine ensemble : $«e1_sal» + «e1_far» = «e1_aff»$ g.""")], "Ex1 Q1 : étapes")
pareil(resultat(1, 1), T(r"""Malo a versé $«e1_far»$ g de farine. Sans la touche TARE, l’écran aurait affiché $«e1_aff»$ g."""), "Ex1 Q1 : résultat")
pareil(erreur(1, 1), T(r"""Retrancher encore la masse du saladier et trouver $«e1_far» - «e1_sal» = «e1_faux»$ g de farine. Après la tare, l’écran ne compte plus le saladier : les $«e1_far»$ g affichés sont déjà la masse de la farine seule."""), "Ex1 Q1 : erreur fréquente")
pareil(etapes(1, 2), [T(r"""Entre $«e1_base»$ et $«e1_haut»$ mL, on compte $«e1_int»$ intervalles : chaque intervalle vaut $«e1_rep» \div «e1_int» = «e1_pas»$ mL."""),
                      T(r"""Le bas du ménisque est sur le premier trait au-dessus de $«e1_base»$ : le volume est $«e1_base» + «e1_pas» = «e1_eau»$ mL.""")], "Ex1 Q2 : étapes")
pareil(resultat(1, 2), T(r"""Deux traits sont séparés de $«e1_pas»$ mL ; Malo a mesuré $«e1_eau»$ mL d’eau."""), "Ex1 Q2 : résultat")
pareil(erreur(1, 2), T(r"""Compter $10$ mL par intervalle, comme sur une règle graduée, et lire $«e1_faux_l»$ mL. Entre $«e1_base»$ et $«e1_haut»$, il n’y a que $«e1_int»$ intervalles : chacun vaut $«e1_rep» \div «e1_int» = «e1_pas»$ mL."""), "Ex1 Q2 : erreur fréquente")
pareil(etapes(1, 3), [T(r"""Un kilogramme vaut $1\,000$ g, donc on divise par $1\,000$ : $«e1_far» \div 1\,000 = «e1_kg»$. La farine a une masse de $«e1_kg»$ kg."""),
                      T(r"""Un litre vaut $1\,000$ mL : $«e1_eau» \div 1\,000 = «e1_l»$, soit $«e1_l»$ L. Un centilitre vaut $10$ mL : $«e1_eau» \div 10 = «e1_cl»$, soit $«e1_cl»$ cL. Comme $1$ mL d’eau a une masse d’environ $1$ g, l’eau a une masse d’environ $«e1_eau»$ g.""")], "Ex1 Q3 : étapes")
pareil(resultat(1, 3), T(r"""La farine a une masse de $«e1_kg»$ kg ; l’eau occupe $«e1_l»$ L, soit $«e1_cl»$ cL, et a une masse d’environ $«e1_eau»$ g."""), "Ex1 Q3 : résultat")
pareil(erreur(1, 3), T(r"""Multiplier au lieu de diviser et écrire que l’eau occupe $«e1_eau» \times 1\,000 = «e1_faux_ml»$ L. Le litre est une unité plus grande que le millilitre : le nombre doit devenir plus petit, on divise par $1\,000$."""), "Ex1 Q3 : erreur fréquente")
pareil(etapes(1, 4), [T(r"""La farine, l’eau, le sel et la levure se retrouvent tous dans la pâte : $«e1_far» + «e1_eau» + «e1_sel» + «e1_lev» = «e1_pate»$ g."""),
                      T(r"""Les $«e1_np»$ pâtons ont la même masse : $«e1_pate» \div «e1_np» = «e1_paton»$ g chacun. Rouler un pâton en baguette change sa forme, mais pas sa masse.""")], "Ex1 Q4 : étapes")
pareil(resultat(1, 4), T(r"""La pâte a une masse de $«e1_pate»$ g ; chaque pâton a une masse de $«e1_paton»$ g, qu’il soit en boule ou en baguette."""), "Ex1 Q4 : résultat")
pareil(erreur(1, 4), T(r"""Penser que la baguette, plus longue, est plus lourde que la boule. Elle est plus longue mais plus fine : elle contient la même quantité de pâte, donc elle a la même masse, $«e1_paton»$ g."""), "Ex1 Q4 : erreur fréquente")
pareil(contexte(2), T(r"""Jade compare deux objets : un petit cadenas tout en acier et un pavé de bois de $«e2_l»$ cm de long, $«e2_la»$ cm de large et $«e2_h»$ cm de haut. La balance indique $«e2_mc»$ g pour le cadenas et $«e2_mp»$ g pour le pavé. Pour mesurer le volume du cadenas, elle verse de l’eau dans une éprouvette graduée de $«e2_epr»$ mL, puis y fait glisser doucement le cadenas, qui coule au fond.

[IMAGE_6]"""), "Ex2 : énoncé")
pareil(posees(2), [T(r"""1. Calculer le volume du pavé de bois, en cm³ puis en mL."""),
                   T(r"""2. Combien de millilitres séparent deux traits de l’éprouvette ? Lire le volume d’eau avant, puis après l’ajout du cadenas."""),
                   T(r"""3. Calculer le volume du cadenas, en mL puis en cm³. Pourquoi Jade ne l’a-t-elle pas mesuré avec une règle ?"""),
                   T(r"""4. Quel objet a le plus grand volume ? Lequel a la plus grande masse ? Quelle serait la masse d’un morceau du même bois, de même volume que le cadenas ?""")], "Ex2 : questions")
pareil(etapes(2, 1), [T(r"""Le pavé mesure $«e2_l»$ cm de long, $«e2_la»$ cm de large et $«e2_h»$ cm de haut : les trois longueurs sont dans la même unité, le centimètre."""),
                      T(r"""$V = «e2_l» \times «e2_la» \times «e2_h» = «e2_vp»$ cm³. Un centimètre cube valant un millilitre, le pavé a un volume de $«e2_vp»$ mL.""")], "Ex2 Q1 : étapes")
pareil(resultat(2, 1), T(r"""Le pavé de bois a un volume de $«e2_vp»$ cm³, soit $«e2_vp»$ mL."""), "Ex2 Q1 : résultat")
pareil(erreur(2, 1), T(r"""Additionner les trois longueurs : $«e2_l» + «e2_la» + «e2_h» = «e2_som»$ cm. On obtient une longueur, pas un volume : un volume se calcule en multipliant la longueur, la largeur et la hauteur."""), "Ex2 Q1 : erreur fréquente")
pareil(etapes(2, 2), [T(r"""Entre $«e2_bas1»$ et $«e2_bas2»$ mL, on compte $«e2_int»$ intervalles : chaque trait vaut $«e2_rep» \div «e2_int» = «e2_pas»$ mL."""),
                      T(r"""Avant, le bas du ménisque est $«e2_au1»$ traits au-dessus de $«e2_bas1»$ : $V_1 = «e2_bas1» + «e2_au1» \times «e2_pas» = «e2_v1»$ mL. Après, il est $«e2_au2»$ traits au-dessus de $«e2_bas2»$ : $V_2 = «e2_bas2» + «e2_au2» \times «e2_pas» = «e2_v2»$ mL.""")], "Ex2 Q2 : étapes")
pareil(resultat(2, 2), T(r"""Deux traits sont séparés de $«e2_pas»$ mL ; le volume passe de $«e2_v1»$ mL avant l’ajout du cadenas à $«e2_v2»$ mL après."""), "Ex2 Q2 : résultat")
pareil(erreur(2, 2), T(r"""Lire le haut du ménisque, au bord du verre, où l’eau remonte un peu. On lit toujours le bas du ménisque, au milieu de la surface, l’œil à sa hauteur : sinon on trouve un volume trop grand."""), "Ex2 Q2 : erreur fréquente")
pareil(etapes(2, 3), [T(r"""$V = «e2_v2» - «e2_v1» = «e2_vc»$ mL. Un millilitre valant un centimètre cube, le cadenas a un volume de $«e2_vc»$ cm³."""),
                      T(r"""Le cadenas a une forme irrégulière : une anse arrondie et un corps aux coins arrondis. Il n’a pas une longueur, une largeur et une hauteur simples, alors que l’eau épouse toute sa forme.""")], "Ex2 Q3 : étapes")
pareil(resultat(2, 3), T(r"""Le cadenas a un volume de $«e2_vc»$ mL, soit $«e2_vc»$ cm³. Sa forme irrégulière empêche de le calculer avec une règle."""), "Ex2 Q3 : résultat")
pareil(erreur(2, 3), T(r"""Donner $«e2_v2»$ mL, le volume lu après l’ajout du cadenas. Ce volume compte aussi les $«e2_v1»$ mL d’eau versés au départ : le cadenas n’occupe que la différence, $«e2_v2» - «e2_v1» = «e2_vc»$ mL."""), "Ex2 Q3 : erreur fréquente")
pareil(etapes(2, 4), [T(r"""Volumes : $«e2_vp»$ cm³ pour le pavé, $«e2_vc»$ cm³ pour le cadenas, donc le pavé a le plus grand volume. Masses : $«e2_mp»$ g pour le pavé, $«e2_mc»$ g pour le cadenas, donc le cadenas a la plus grande masse."""),
                      T(r"""Le volume du cadenas est $«e2_vp» \div «e2_vc» = «e2_rap»$ fois plus petit que celui du pavé. Un morceau du même bois de $«e2_vc»$ cm³ a donc une masse $«e2_rap»$ fois plus petite : $«e2_mp» \div «e2_rap» = «e2_mb»$ g.""")], "Ex2 Q4 : étapes")
pareil(resultat(2, 4), T(r"""Le pavé a le plus grand volume, le cadenas la plus grande masse. Un morceau du même bois de $«e2_vc»$ cm³ aurait une masse de $«e2_mb»$ g, contre $«e2_mc»$ g pour le cadenas."""), "Ex2 Q4 : résultat")
pareil(erreur(2, 4), T(r"""Croire que l’objet le plus gros est aussi le plus lourd. Le pavé prend $«e2_rap»$ fois plus de place que le cadenas, mais sa masse est plus de $«e2_rapm»$ fois plus petite : la masse ne se déduit pas du volume quand les matières sont différentes."""), "Ex2 Q4 : erreur fréquente")
pareil(contexte(3), T(r"""Au verger, on presse des pommes pour faire du jus. Lina pose un bécher vide sur une balance, puis, sans appuyer sur TARE, y verse $«e3_prem»$ mL de jus mesurés à l’éprouvette (document 1). Elle mesure ensuite d’autres volumes de jus, en tarant cette fois la balance avec le bécher vide, et place ses mesures sur un graphique (document 2).

Document 1 : la pesée sans la tare.

[IMAGE_11]

Document 2 : les mesures de Lina, balance tarée.

| Volume de jus (mL) | $«e3_v1»$ | $«e3_v2»$ | $«e3_v3»$ |
|---|---|---|---|
| Masse du jus (g) | $«e3_m1»$ | $«e3_m2»$ | $«e3_m3»$ |

[IMAGE_12]"""), "Ex3 : énoncé")
pareil(posees(3), [T(r"""1. Quelle est la masse des $«e3_prem»$ mL de jus du document 1 ? Comment Lina aurait-elle pu la lire directement ?"""),
                   T(r"""2. La masse du jus est-elle proportionnelle à son volume ? Justifier avec le graphique, puis par un calcul."""),
                   T(r"""3. $«e3_eau»$ mL d’eau ont une masse d’environ $«e3_meau»$ g. Pour un même volume, le jus a-t-il la même masse que l’eau ? Quelle est la masse de $1$ L de jus ?"""),
                   T(r"""4. La cuve du pressoir contient $«e3_cuve»$ m³ de jus. Quel est ce volume en litres ? Quelle est la masse du jus de la cuve, en kilogrammes ?""")], "Ex3 : questions")
pareil(etapes(3, 1), [T(r"""Le bécher vide affiche $«e3_bech»$ g ; avec le jus, l’écran affiche $«e3_aff»$ g."""),
                      T(r"""$«e3_aff» - «e3_bech» = «e3_jus»$ g. Si Lina avait appuyé sur TARE avec le bécher vide posé, l’écran aurait affiché directement la masse du jus.""")], "Ex3 Q1 : étapes")
pareil(resultat(3, 1), T(r"""Les $«e3_prem»$ mL de jus ont une masse de $«e3_jus»$ g ; la touche TARE, appuyée avec le bécher vide, aurait donné cette masse directement."""), "Ex3 Q1 : résultat")
pareil(erreur(3, 1), T(r"""Donner $«e3_aff»$ g, le nombre affiché par l’écran. Sans la tare, ce nombre compte aussi le bécher : la masse du jus seul est $«e3_aff» - «e3_bech» = «e3_jus»$ g."""), "Ex3 Q1 : erreur fréquente")
pareil(etapes(3, 2), [T(r"""Les points de Lina, avec celui de la question 1, sont alignés sur une droite qui passe par l’origine."""),
                      T(r"""$«e3_m1» \div «e3_v1» = «e3_q»$ ; $«e3_m2» \div «e3_v2» = «e3_q»$ ; $«e3_m3» \div «e3_v3» = «e3_q»$ ; $«e3_jus» \div «e3_prem» = «e3_q»$. Le quotient est toujours le même : chaque millilitre de jus a une masse de $«e3_q»$ g.""")], "Ex3 Q2 : étapes")
pareil(resultat(3, 2), T(r"""Oui : la masse du jus est proportionnelle à son volume, et $1$ mL de jus a une masse de $«e3_q»$ g."""), "Ex3 Q2 : résultat")
pareil(erreur(3, 2), T(r"""Conclure dès que les points sont alignés, même sur une droite qui ne passe pas par l’origine. Pour la proportionnalité, un volume nul doit correspondre à une masse nulle : la droite doit passer par l’origine du graphique."""), "Ex3 Q2 : erreur fréquente")
pareil(etapes(3, 3), [T(r"""$«e3_prem»$ mL de jus ont une masse de $«e3_jus»$ g, contre environ $«e3_meau»$ g pour $«e3_eau»$ mL d’eau : le jus a une masse un peu plus grande. En plus de l’eau, il contient du sucre dissous."""),
                      T(r"""Un litre, c’est $«e3_fois»$ fois $«e3_prem»$ mL : $1$ L de jus a une masse de $«e3_fois» \times «e3_jus» = «e3_litre»$ g, soit $«e3_q»$ kg.""")], "Ex3 Q3 : étapes")
pareil(resultat(3, 3), T(r"""Non : pour un même volume, le jus a une masse un peu plus grande que l’eau. $1$ L de jus a une masse de $«e3_litre»$ g, soit $«e3_q»$ kg."""), "Ex3 Q3 : résultat")
pareil(erreur(3, 3), T(r"""Utiliser les valeurs de l’eau et écrire que $1$ L de jus a une masse de $1$ kg. Ce n’est vrai que pour l’eau : la proportionnalité relie la masse et le volume d’une même substance, ici le jus."""), "Ex3 Q3 : erreur fréquente")
pareil(etapes(3, 4), [T(r"""$«e3_cuve» \times 1\,000 = «e3_cuve_l»$ : la cuve contient $«e3_cuve_l»$ L de jus."""),
                      T(r"""$1$ L de jus a une masse de $«e3_q»$ kg, donc $«e3_cuve_l»$ L ont une masse de $«e3_cuve_l» \times «e3_q» = «e3_kg»$ kg.""")], "Ex3 Q4 : étapes")
pareil(resultat(3, 4), T(r"""La cuve contient $«e3_cuve_l»$ L de jus, d’une masse de $«e3_kg»$ kg."""), "Ex3 Q4 : résultat")
pareil(erreur(3, 4), T(r"""Écrire que la cuve contient $«e3_faux1»$ L ou $«e3_faux2»$ L en déplaçant mal la virgule. Un mètre cube vaut $1\,000$ L : on multiplie $«e3_cuve»$ par $1\,000$ et l’on trouve $«e3_cuve_l»$ L."""), "Ex3 Q4 : erreur fréquente")
# ---------------------------------------------------------------- Méthodes, titres et questions : figés
METHODES = [
    'La touche TARE remet l’écran à $0$ avec le récipient posé sur la balance : l’écran affiche ensuite la masse de ce que l’on verse, seul. Sans la tare, il affiche la masse du récipient et de son contenu ensemble.',
    'On calcule d’abord l’écart entre deux traits : la différence entre deux nombres écrits, divisée par le nombre d’intervalles qui les séparent. On lit ensuite le volume au bas du ménisque, l’œil à sa hauteur.',
    'Pour passer à une unité plus grande, on divise ; pour passer à une unité plus petite, on multiplie. Dans un tableau de conversion, cela revient à déplacer la virgule. Pour l’eau, $1$ mL a une masse d’environ $1$ g.',
    'La masse d’un mélange est la somme des masses de ses ingrédients. Quand on change la forme d’un objet sans rien ajouter ni enlever, sa masse ne change pas.',
    'Le volume d’un pavé est le produit de sa longueur, de sa largeur et de sa hauteur, exprimées dans la même unité. Avec des longueurs en centimètres, il s’exprime en cm³, et un centimètre cube vaut un millilitre.',
    'On repère deux nombres écrits sur l’éprouvette et on compte les intervalles entre eux pour trouver l’écart entre deux traits ; on lit ensuite chaque volume au bas du ménisque, sur la partie agrandie.',
    'Quand un objet coule entièrement sous l’eau, l’eau monte d’un volume égal au volume de l’objet : $V = V_2 - V_1$, avec $V_1$ le volume lu avant et $V_2$ le volume lu après.',
    'La masse et le volume sont deux grandeurs différentes : on compare les volumes entre eux, puis les masses entre elles. Pour une même matière, la masse est proportionnelle au volume.',
    'Sans la tare, l’écran affiche la masse du bécher et du jus ensemble : on retranche la masse du bécher vide, lue avant de verser le jus.',
    'Deux grandeurs sont proportionnelles quand leurs points sont alignés sur une droite qui passe par l’origine du graphique, ou quand la masse divisée par le volume donne toujours le même nombre.',
    'Pour comparer deux liquides, on compare les masses d’un même volume. Pour un même liquide, on passe de $100$ mL à $1$ L en multipliant par $10$, car un litre vaut $1\\,000$ mL.',
    'On convertit d’abord le volume en litres, sachant qu’un mètre cube vaut $1\\,000$ L, puis on utilise la masse de $1$ L de jus et la proportionnalité.',
]
TITRES_ETAPES = [
    'La masse de la farine',
    'Sans la touche TARE',
    'L’écart entre deux traits',
    'La lecture',
    'La masse de la farine',
    'Le volume et la masse de l’eau',
    'La masse de la pâte',
    'Les quatre pâtons',
    'Les trois longueurs',
    'Le calcul',
    'L’écart entre deux traits',
    'Les deux lectures',
    'Le calcul',
    'Pourquoi pas la règle',
    'Comparer les deux objets',
    'Un morceau de bois de même volume que le cadenas',
    'Les deux pesées',
    'La masse du jus',
    'Le graphique',
    'Le calcul',
    'Un même volume',
    'Un litre de jus',
    'Le volume en litres',
    'La masse du jus',
]
QUESTIONS_POSEES = [
    '1. Quelle masse de farine Malo a-t-il versée ? Qu’aurait affiché l’écran s’il n’avait pas appuyé sur TARE ?',
    '2. Combien de millilitres séparent deux traits du verre mesureur ? Quel volume d’eau Malo a-t-il mesuré ?',
    '3. Convertir la masse de farine en kilogrammes, puis le volume d’eau en litres et en centilitres. Quelle est la masse de cette eau ?',
    '4. Quelle est la masse de la pâte ? Malo la partage en $4$ pâtons de même masse : deux boules et deux baguettes. Quelle est la masse de chaque pâton ? Une baguette a-t-elle la même masse qu’une boule ?',
    '1. Calculer le volume du pavé de bois, en cm³ puis en mL.',
    '2. Combien de millilitres séparent deux traits de l’éprouvette ? Lire le volume d’eau avant, puis après l’ajout du cadenas.',
    '3. Calculer le volume du cadenas, en mL puis en cm³. Pourquoi Jade ne l’a-t-elle pas mesuré avec une règle ?',
    '4. Quel objet a le plus grand volume ? Lequel a la plus grande masse ? Quelle serait la masse d’un morceau du même bois, de même volume que le cadenas ?',
    '1. Quelle est la masse des $100$ mL de jus du document 1 ? Comment Lina aurait-elle pu la lire directement ?',
    '2. La masse du jus est-elle proportionnelle à son volume ? Justifier avec le graphique, puis par un calcul.',
    '3. $100$ mL d’eau ont une masse d’environ $100$ g. Pour un même volume, le jus a-t-il la même masse que l’eau ? Quelle est la masse de $1$ L de jus ?',
    '4. La cuve du pressoir contient $0{,}4$ m³ de jus. Quel est ce volume en litres ? Quelle est la masse du jus de la cuve, en kilogrammes ?',
]
TITRES_QUESTIONS = [
    'La farine et la touche TARE',
    'Lire le verre mesureur',
    'Les conversions',
    'La pâte et les pâtons',
    'Le volume du pavé de bois',
    'Lire l’éprouvette',
    'Le volume du cadenas',
    'Masse et volume',
    'La masse des 100 mL de jus',
    'La proportionnalité',
    'Le jus et l’eau',
    'La cuve du pressoir',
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
        # en 5e, l'erreur fréquente est une idée fausse, puis sa correction : deux phrases au moins
        ok(re.search(r"[.:;] ", erreur(k_, q_)) is not None and len(erreur(k_, q_)) >= 120,
           f"Ex{k_} Q{q_} : l’erreur fréquente dit l’idée fausse puis la corrige")
# les méthodes citent les bonnes règles
for i_, morceau in ((0, "La touche TARE remet l’écran à $0$ avec le récipient posé sur la balance : l’écran affiche ensuite la masse de ce que l’on verse, seul"),
                    (1, "la différence entre deux nombres écrits, divisée par le nombre d’intervalles qui les séparent. On lit ensuite le volume au bas du ménisque"),
                    (2, "Pour passer à une unité plus grande, on divise ; pour passer à une unité plus petite, on multiplie"),
                    (3, "La masse d’un mélange est la somme des masses de ses ingrédients. Quand on change la forme d’un objet sans rien ajouter ni enlever, "
                        "sa masse ne change pas"),
                    (4, "Le volume d’un pavé est le produit de sa longueur, de sa largeur et de sa hauteur, exprimées dans la même unité"),
                    (5, "on compte les intervalles entre eux pour trouver l’écart entre deux traits ; on lit ensuite chaque volume au bas du ménisque"),
                    (6, "Quand un objet coule entièrement sous l’eau, l’eau monte d’un volume égal au volume de l’objet : $V = V_2 - V_1$"),
                    (7, "La masse et le volume sont deux grandeurs différentes"), (7, "Pour une même matière, la masse est proportionnelle au volume"),
                    (8, "Sans la tare, l’écran affiche la masse du bécher et du jus ensemble : on retranche la masse du bécher vide"),
                    (9, "leurs points sont alignés sur une droite qui passe par l’origine du graphique, ou quand la masse divisée par le volume donne toujours le même nombre"),
                    (10, "Pour comparer deux liquides, on compare les masses d’un même volume"),
                    (11, "On convertit d’abord le volume en litres, sachant qu’un mètre cube vaut $1\\,000$ L")):
    ok(morceau in (METHODES[i_] if len(METHODES) > i_ else ""), f"méthode {i_ + 1} : « {morceau[:40]} »")
ok(UNITES["kg"][0] / UNITES["g"][0] == 1000 and UNITES["L"][0] / UNITES["mL"][0] == 1000 and UNITES["cL"][0] / UNITES["mL"][0] == 10
   and UNITES["m3"][0] / UNITES["L"][0] == 1000, "facteurs de conversion des corrigés")


# chaque nombre écrit dans un exercice : une donnée ou un résultat recalculé de l'exercice
def permis(liste):
    si_, nus_ = set(), set()
    for v_, u_ in liste:
        nus_.add(F(v_))
        if u_:
            fac, d = UNITES[u_]
            si_.add((F(v_) * fac, d))
    return si_, nus_


NOMBRES = {
    1: [(SAL1, "g"), (FAR1, "g"), (AFF1, "g"), (FAR1 - SAL1, "g"), (SEL1, "g"), (LEV1, "g"), (EAU1, "mL"), (MEAU1, "g"), (PAS1, "mL"),
        (BASE1 + REP1, "mL"), (BASE1 + 10, "mL"), (UNITES["cL"][0] / UNITES["mL"][0], "mL"), (KG1, "kg"), (L1, "L"), (CL1, "cL"),
        (EAU1 * 1000, "L"), (PATE1, "g"), (PATON1, "g"), (UNITES["kg"][0] / UNITES["g"][0], "g"), (UNITES["L"][0] / UNITES["mL"][0], "mL"),
        (1, "mL"), (arr(RHO_EAU, 0), "g")]
       + [(x_, None) for x_ in (SAL1, FAR1, AFF1, FAR1 - SAL1, EAU1, PAS1, BASE1, BASE1 + REP1, REP1, INT1, NP1, KG1, L1, CL1, 1000, 10, EAU1 * 1000,
                                SEL1, LEV1, PATE1, PATON1, 0)],
    2: [(L2, "cm"), (LA2, "cm"), (H2, "cm"), (MC2, "g"), (MP2, "g"), (EPR2, "mL"), (VP2, "cm3"), (VP2, "mL"), (SOM2, "cm"), (BAS2_2, "mL"),
        (PAS2, "mL"), (V1_2, "mL"), (V2_2, "mL"), (VC2, "mL"), (VC2, "cm3"), (MB2, "g")]
       + [(x_, None) for x_ in (L2, LA2, H2, VP2, BAS2_1, BAS2_2, INT2, REP2, PAS2, AU2_1, AU2_2, V1_2, V2_2, VC2, RAP2, MP2, MB2, MC2 // MP2)],
    3: [(BECH3, "g"), (AFF3, "g"), (PREM3, "mL"), (JUS3, "g"), (RHO3, "g"), (1, "mL"), (EAU3, "mL"), (MEAU3, "g"), (1, "L"), (LITRE3, "g"),
        (LITRE3 / 1000, "kg"), (CUVE3, "m3"), (UNITES["m3"][0] / UNITES["L"][0], "L"), (CUVEL3, "L"), (KG3, "kg"), (arr(RHO_EAU, 0), "kg"),
        (CUVE3 * 10, "L"), (CUVE3 * 100, "L"), (UNITES["L"][0] / UNITES["mL"][0], "mL")]
       + [(x_, None) for v_m in MES3 for x_ in v_m]
       + [(x_, None) for x_ in (PREM3, JUS3, RHO3, UNITES["L"][0] / UNITES["mL"][0] / PREM3, 1000, CUVE3, CUVEL3, BECH3, AFF3)],
}


def inventaire(zone, liste, ou):
    si_ok, nus_ok = permis(liste)
    zone = re.sub(r"^\*[^*\n]+\*$", " ", zone, flags=re.M)                        # ligne de thème (relue plus loin)
    zone = re.sub(r"^(?:\d+\. |#### Question \d+ :)", " ", zone, flags=re.M)     # numéros des questions (relus plus loin)
    zone = re.sub(r"\[IMAGE_\d+\]|\{Collège\}|[Dd]ocument \d", " ", zone)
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


LUS_MIN = {1: 77, 2: 69, 3: 80}
for k in sorted(EN):
    lus_ = inventaire(EN[k] + CO[k], NOMBRES[k], f"Ex{k}")
    ok(lus_ >= LUS_MIN[k], f"Ex{k} : {lus_} nombres relus")
# documents : 1 et 2, dans l'exercice 3 seulement
ok(re.findall(r"\(document (\d)\)", EN[3]) == ["1", "2"] and re.findall(r"^Document (\d) : ", EN[3], re.M) == ["1", "2"]
   and "ocument" not in EN[1] + EN[2], "Ex3 : documents 1 et 2")
# classes citées : la 5e seulement (sauf le paragraphe des liens, qui annonce la suite en 4e)
CLASSES = r"\b(CP|CE1|CE2|CM1|CM2|Sixième|6e|Cinquième|5e|Quatrième|4e|Troisième|3e|Seconde|2de|Première|1re|Terminale|Tle)\b"
for champ in ("titre", "titreSeo", "titreCourt", "description", "chapo", "resume", "theme"):
    classes = re.findall(CLASSES, INFO[champ])
    ok(set(classes) <= {"5e"}, f"{champ} : classes citées {classes}")
ok("5e" in INFO["titre"] and "5e" in INFO["titreSeo"] and INFO["theme"].startswith("5e · "), "la 5e dans le titre, le titre Google et le thème")
LIENS = ("Le [tableau des masses volumiques des matériaux](/ressources-gratuites/physique-chimie/masse-volumique-des-materiaux/) donne la masse d’un mètre "
         "cube d’eau, d’acier ou de bois de pin, les [exercices corrigés sur la masse volumique](/ressources-gratuites/exercices-corriges-physique-chimie/"
         "masse-volumique-4e/) prolongent ce travail en 4e, et les [exercices sur les changements d’état](/ressources-gratuites/exercices-corriges-physique-chimie/"
         "changements-d-etat-5e/) montrent que la masse se conserve quand le volume change.")
ok(LIENS in CORPS, "paragraphe des liens : texte des liens")
ok(not re.findall(CLASSES, CORPS.replace(LIENS, "")), "classes citées dans la page")
# ce que les liens annoncent : l'eau, l'acier et le pin dans le tableau ; la masse volumique en 4e ; la conservation de la masse en 5e
PAGE_ = lambda s_: (FRONT / "contenu" / s_ / "formulaire.md").read_text(encoding="utf-8")     # noqa: E731
MV4_, CE_ = (PAGE_(s_) for s_ in ("exercices-corriges-physique-chimie/masse-volumique-4e", "exercices-corriges-physique-chimie/changements-d-etat-5e"))
ok(RHO_EAU > 0 and RHO_ACIER > 0 and RHO_PIN[0] > 0, "lien : le tableau donne l’eau, l’acier et le pin")
ok('"section": "4e"' in MV4_ and "masse volumique" in MV4_ and '"section": "5e"' in CE_ and "la **masse se conserve**" in CE_,
   "liens : contenu et classe des pages liées")
# physique : ce que disent les corrigés
for morceau, ou_ in (("Après la tare, l’écran ne compte plus le saladier", CO[1]),
                     ("Le litre est une unité plus grande que le millilitre : le nombre doit devenir plus petit", CO[1]),
                     ("Rouler un pâton en baguette change sa forme, mais pas sa masse", CO[1]),
                     ("Elle est plus longue mais plus fine : elle contient la même quantité de pâte, donc elle a la même masse", CO[1]),
                     ("La farine, l’eau, le sel et la levure se retrouvent tous dans la pâte", CO[1]),
                     ("On obtient une longueur, pas un volume", CO[2]),
                     ("On lit toujours le bas du ménisque, au milieu de la surface, l’œil à sa hauteur", CO[2]),
                     ("Le cadenas a une forme irrégulière", CO[2]), ("alors que l’eau épouse toute sa forme", CO[2]),
                     ("Ce volume compte aussi les", CO[2]),
                     ("la masse ne se déduit pas du volume quand les matières sont différentes", CO[2]),
                     ("Sans la tare, ce nombre compte aussi le bécher", CO[3]),
                     ("un volume nul doit correspondre à une masse nulle : la droite doit passer par l’origine du graphique", CO[3]),
                     ("En plus de l’eau, il contient du sucre dissous", CO[3]),
                     ("la proportionnalité relie la masse et le volume d’une même substance, ici le jus", CO[3])):
    ok(morceau in ou_, f"physique des corrigés : « {morceau[:60]} »")
ok("qui coule au fond" in EN[2] and RHO_CAD2 > RHO_EAU, "Ex2 : le cadenas, en acier, coule bien au fond")

# ---------------------------------------------------------------- Réponses : celles du calcul et des lectures
ok("est sur le premier trait au-dessus de" in etapes(1, 2)[1] if len(etapes(1, 2)) > 1 else False, "Ex1 Q2 : lecture au premier trait")
ok(AU1 == 1, f"Ex1 Q2 : le bas du ménisque est sur le premier trait au-dessus du nombre ({AU1})")
ok(resultat(2, 4).startswith("Le pavé a le plus grand volume, le cadenas la plus grande masse.") and VP2 > VC2 and MC2 > MP2,
   "Ex2 Q4 : plus grand volume, plus grande masse")
ok("donc le pavé a le plus grand volume" in CO[2] and "donc le cadenas a la plus grande masse" in CO[2], "Ex2 Q4 : comparaisons des étapes")
ok(resultat(3, 2).startswith("Oui : la masse du jus est proportionnelle à son volume") and len(set(Q3)) == 1, "Ex3 Q2 : proportionnalité")
ok(resultat(3, 3).startswith("Non : pour un même volume, le jus a une masse un peu plus grande que l’eau") and JUS3 > MEAU3 and RHO3 > RHO_EAU,
   "Ex3 Q3 : le jus, plus lourd que l’eau à volume égal")
ok("le jus a une masse un peu plus grande" in CO[3] and JUS3 - MEAU3 < MEAU3 / 10, "Ex3 Q3 : un peu plus grande (moins de 10 %)")
TEXTES = {
    'balance-et-verre-mesureur': ['$450$ g', 'saladier vide', '$500$ g', 'après TARE,', 'avec la farine', '$100$', '$200$', '$300$', '$400$',
                                  '$500$', 'mL', 'verre mesureur'],
    'masse-sans-la-touche-tare': ['sans TARE', 'saladier : $450$ g', 'farine : $500$ g', '$450 + 500 = 950$ g affichés', 'avec TARE', 'remis à $0$',
                                  '$500$ g affichés', 'échelle : $0{,}6$ cm pour $100$ g'],
    'lire-le-verre-mesureur': ['$300$', '$400$', '$25$ mL', '$25$ mL', '$25$ mL', '$25$ mL', '$100 \\div 4 = 25$ mL', 'par intervalle', '$325$ mL',
                               'l’œil à la hauteur du bas du ménisque'],
    'tableaux-de-conversion': ['masse de la farine', 'kg', 'hg', 'dag', 'g', '$0$', '$5$', '$0$', '$0$', '$= 0{,}5$ kg', 'volume de l’eau', 'L',
                               'dL', 'cL', 'mL', '$0$', '$3$', '$2$', '$5$', '$= 0{,}325$ L', '$0$', '$3$', '$2$', '$5$', '$= 32{,}5$ cL',
                               '$1$ mL d’eau a une masse d’environ $1$ g :', '$325$ mL d’eau ont une masse de $325$ g'],
    'masse-de-la-pate-et-des-patons': ['farine : $500$ g', 'eau : $325$ g', 'sel et levure : $10 + 5$ g', 'pâte : $840$ g', '$210$ g', '$210$ g',
                                       '$210$ g', '$210$ g', '$840 \\div 4 = 210$ g : la forme ne change pas la masse'],
    'eprouvette-avant-et-apres-le-cadenas': ['$100$', '$50$', '$50$', '$60$', '$70$', 'avant', '$100$', '$50$', '$50$', '$60$', '$70$', 'après',
                                             'éprouvette entière et partie agrandie (en mL)'],
    'volume-du-pave-de-bois': ['$5$ cm', '$3$ cm', '$4$ cm', '$5 \\times 4 \\times 3 = 60$ cm³', 'soit $60$ mL', '$60$ petits cubes',
                               'de $1$ cm de côté'],
    'lire-les-graduations-de-l-eprouvette': ['$50$', '$60$', '$70$', '$56$ mL', 'avant', '$50$', '$60$', '$70$', '$68$ mL', 'après',
                                             '$10 \\div 5 = 2$ mL par trait'],
    'volume-du-cadenas-par-deplacement-d-eau': ['$50$', '$60$', '$70$', '$56$ mL', '$50$', '$60$', '$70$', '$68$ mL', '$68 - 56 = 12$ mL',
                                                'soit $12$ cm³', 'l’eau monte du volume', 'du cadenas'],
    'masse-et-volume-du-pave-et-du-cadenas': ['volume', 'pavé de bois', '$60$ cm³', 'cadenas', '$12$ cm³', 'masse', 'pavé de bois', '$30$ g',
                                              'cadenas', '$94$ g', 'bois, $12$ cm³', '$6$ g',
                                              'même volume, $12$ cm³ : $6$ g de bois, $94$ g d’acier',
                                              'échelles : $1$ cm pour $20$ cm³ ; $1$ cm pour $40$ g'],
    'pesee-du-jus-de-pomme': ['$120$ g', 'bécher vide', '$225$ g', 'bécher et $100$ mL de jus', 'sans TARE'],
    'masse-du-jus-en-fonction-du-volume': ['$0$', '$100$', '$200$', '$300$', '$400$', '$500$', '$600$', '$100$', '$200$', '$300$', '$400$', '$500$',
                                           '$600$', '$700$', 'volume (mL)', 'masse du jus (g)'],
    'masse-des-100-premiers-millilitres': ['affiché', 'bécher : $120$ g', 'jus', 'écran : $225$ g', 'jus : $225 - 120 = 105$ g pour $100$ mL',
                                           'échelle : $1$ cm pour $40$ g'],
    'droite-passant-par-l-origine': ['$0$', '$100$', '$200$', '$300$', '$400$', '$500$', '$600$', '$100$', '$200$', '$300$', '$400$', '$500$',
                                     '$600$', '$700$', 'volume (mL)', 'masse du jus (g)', 'droite qui passe', 'droite qui passe', 'par l’origine',
                                     'par l’origine', '$100$ mL : $105$ g', '$100$ mL : $105$ g'],
    'jus-de-pomme-et-eau': ['$0$', '$100$', '$200$', '$300$', '$400$', '$500$', '$600$', '$100$', '$200$', '$300$', '$400$', '$500$', '$600$',
                            '$700$', 'volume (mL)', 'masse du jus (g)', 'jus : $525$ g', 'jus : $525$ g', 'eau : $500$ g', 'eau : $500$ g',
                            'jus de pomme : $105$ g pour $100$ mL', 'eau : $100$ g pour $100$ mL'],
    'masse-du-jus-de-la-cuve': ['volume (L)', 'masse (kg)', '$1$', '$1{,}05$', '$400$', '$420$', '$\\times 400$', '$\\times 400$',
                                'cuve : $0{,}4$ m³ $= 400$ dm³ $= 400$ L', '$1$ L de jus a une masse de $1{,}05$ kg, pas $1$ kg comme l’eau'],
    'carte-exercices-masse-et-volume': ['Masse et volume', 'Exercices corrigés · 5e', 'La pâte à pain', 'Le cadenas et le pavé de bois',
                                        'Synthèse : le jus de pomme du verger'],
}
ok(list(TEXTES) == noms_fig, "figures : liste ou ordre ≠ TEXTES")
for nom, attendus in TEXTES.items():
    ok(textes(code.get(nom, "")) == attendus, f"{nom} : textes du schéma ≠ attendus ({textes(code.get(nom, ''))[:4]}…)")
NFIG = 17
CODE = [code.get(n_, "") for n_ in noms_fig] + [""] * (NFIG - len(noms_fig))
NOM = noms_fig + [""] * (NFIG - len(noms_fig))
ok(len(noms_fig) == NFIG, f"{NFIG} figures")
GRIS, MASSE_C = "otMuted", "otGreenDark"


def couleur(n_):
    m_ = re.search(r"text=([^,\]]+)", n_[0])
    return m_.group(1) if m_ else ""


def textes_en(c_, coul):
    return [n_[3] for n_ in noeuds(c_) if couleur(n_) == coul]


def accolades(c_, coul):
    """Accolades (crochets) sous les barres : (x de début, x de fin, y du trait)."""
    return [(float(a_), float(g_), float(f_)) for a_, b_, c2_, d_, e_, f_, g_, h_ in
            re.findall(rf"\\draw\[{coul}, line width=0\.9pt\] {PT} -- {PT} -- {PT} -- {PT};", c_)]


def valeur_y(c_, x1):
    """Échelle d'un récipient gradué : volume (mL) d'une hauteur, relu sur les nombres écrits à gauche de la paroi x1."""
    nb_ = [(v_, y_) for v_, _, y_ in nombres_gris(c_, "east", x1 - 0.2, x1)]
    if len(nb_) < 2:
        ok(False, f"graduations introuvables en x = {x1}")
        return lambda y_: -1.0
    (va, ya), (vb, yb) = nb_[0], nb_[-1]
    return lambda y_: va + (y_ - ya) * (vb - va) / (yb - ya)


# --- figure 1 : balances et verre mesureur (relus plus haut) ; le verre ne déborde pas
ok(nombres_gris(CODE[0], "east", FIG.VERRE[0] - 0.2, FIG.VERRE[0])[-1][0] == FIG.EX1_VMAX and EAU1 < FIG.EX1_VMAX, "verre mesureur : 500 mL, l’eau en dessous")
# --- figure 2 : sans TARE, le saladier et la farine bout à bout ; avec TARE, la farine seule
c_ = CODE[1]
k1 = echelle(c_, r"échelle : \$(.+?)\$ cm pour \$(\d+)\$ g", NOM[1])[0]
gr_, ve_ = barres(c_, "otInk!55"), barres(c_, MASSE_C)
ok(len(gr_) == 1 and len(ve_) == 2, f"{NOM[1]} : une barre du saladier, deux de la farine")
if len(gr_) == 1 and len(ve_) == 2:
    sal_, (tare_, sans_) = gr_[0], ve_
    ok(proche(sal_[1] - sal_[0], float(k1 * SAL1)) and proche(sans_[1] - sans_[0], float(k1 * FAR1)) and proche(tare_[1] - tare_[0], float(k1 * FAR1)),
       f"{NOM[1]} : barres à l’échelle écrite")
    ok(proche(sans_[0], sal_[1]) and sal_[2] == sans_[2] and sans_[2] > tare_[2], f"{NOM[1]} : sans TARE, la farine suit le saladier")
    ok(proche(tare_[0], sans_[0]), f"{NOM[1]} : avec TARE, la farine seule, à la même place")
    tir_ = [r_ for r_ in rectangles(c_) if "dash pattern" in r_[0]]
    ok(len(tir_) == 1 and proche(tir_[0][1], sal_[0]) and proche(tir_[0][3], sal_[1]) and tir_[0][2] < tare_[2] < tir_[0][4],
       f"{NOM[1]} : la place du saladier, remise à 0, en pointillés")
    acc_ = accolades(c_, MASSE_C)
    ok(len(acc_) == 1 and proche(acc_[0][0], sal_[0]) and proche(acc_[0][1], sans_[1]), f"{NOM[1]} : l’accolade couvre le saladier et la farine")
    for t_, y_ in (("sans TARE", sans_[2]), ("avec TARE", tare_[2]), ("remis à $0$", tare_[2])):
        ok(proche(noeud(c_, t_)[2], y_), f"{NOM[1]} : « {t_} » sur sa ligne")
# --- figure 3 : la partie agrandie du verre, relue comme l'énoncé
c_ = CODE[2]
lu_ = lecture(c_, 1.4, 3.6, NOM[2])
ok(lu_[:5] == (EAU1, PAS1, INT1, BASE1, AU1), f"{NOM[2]} : lecture ≠ énoncé ({lu_[:5]})")
ym_ = next((s_[2] for s_ in menisques(c_) if proche(s_[0], 1.4)), -1)
oeil_ = [c2_ for c2_ in cercles(c_) if c2_[0] == "otInk" and proche(c2_[3], 0.045)]
ok(len(oeil_) == 1 and proche(oeil_[0][2], ym_) and oeil_[0][1] < 1.4, f"{NOM[2]} : l’œil, à gauche, à la hauteur du bas du ménisque")
vise_ = [s_ for s_ in segments(c_) if s_[0].startswith("cLecture") and "dash" in s_[0]]
ok(len(vise_) == 1 and proche(vise_[0][2], ym_) and proche(vise_[0][4], ym_), f"{NOM[2]} : ligne de visée horizontale, au bas du ménisque")
fl_ = sorted((s_[2], s_[4]) for s_ in cotes(c_) if s_[0].startswith("cLecture"))
vy_ = valeur_y(c_, 1.4)
ok(len(fl_) == INT1 and all(abs(vy_(a_) - (BASE1 + i_ * PAS1)) < 1.5 and abs(vy_(b_) - (BASE1 + (i_ + 1) * PAS1)) < 1.5
                            for i_, (a_, b_) in enumerate(fl_)), f"{NOM[2]} : une flèche par intervalle, de {BASE1} à {BASE1 + REP1} mL")
ok(textes(c_).count(f"${fr(PAS1)}$ mL") == INT1 and proche(noeud(c_, f"${fr(EAU1)}$ mL")[2], ym_ - 0.12), f"{NOM[2]} : écarts et lecture écrits")


# --- figure 4 : tableaux de conversion, relus colonne par colonne
def conversion(c_, unites_, coul, quoi):
    tetes = sorted((n_[1], n_[3], n_[2]) for n_ in noeuds(c_) if n_[3] in unites_ and "font=\\otMedium" in n_[0])
    ok([t_ for _, t_, _ in tetes] == unites_, f"{quoi} : colonnes {unites_}")
    if len(tetes) != len(unites_):
        return []
    l_, yt_ = tetes[1][0] - tetes[0][0], tetes[0][2]
    xs_ = [x_ for x_, _, _ in tetes]
    lignes_ = {}
    for o_, x_, y_, t_ in noeuds(c_):
        if re.fullmatch(r"\$\d\$", t_) and yt_ - 1.1 < y_ < yt_ and any(proche(x_, xc_) for xc_ in xs_):
            lignes_.setdefault(round(y_, 3), []).append((x_, t_[1]))
    res = []
    for y_, chiffres_ in sorted(lignes_.items(), reverse=True):
        ch_ = "".join(c3_ for _, c3_ in sorted(chiffres_))
        ok(len(ch_) == len(unites_), f"{quoi} : un chiffre par colonne")
        pt_ = [c2_ for c2_ in cercles(c_) if c2_[0] == coul and y_ - 0.25 < c2_[2] < y_]
        ok(len(pt_) == 1, f"{quoi} : une virgule par ligne")
        if not pt_:
            continue
        i_ = round((pt_[0][1] - (xs_[0] - l_ / 2)) / l_) - 1
        val_ = F(int(ch_[:i_ + 1] or "0")) + (F(int(ch_[i_ + 1:]), 10 ** len(ch_[i_ + 1:])) if ch_[i_ + 1:] else 0)
        ecrit_ = [n_[3] for n_ in noeuds(c_) if proche(n_[2], y_) and couleur(n_) == coul and n_[3].startswith("$= ")]
        res.append((F(int(ch_)), val_, unites_[i_], ecrit_[0] if ecrit_ else ""))
    return res


c_ = CODE[3]
CONV_M = conversion(c_, ["kg", "hg", "dag", "g"], MASSE_C, NOM[3] + " (masse)")
CONV_V = conversion(c_, ["L", "dL", "cL", "mL"], "cVolume", NOM[3] + " (volume)")
ok([(b_, u_, e_) for a_, b_, u_, e_ in CONV_M] == [(KG1, "kg", f"$= {fr(KG1)}$ kg")] and all(a_ == FAR1 for a_, *_ in CONV_M),
   f"{NOM[3]} : {FAR1} g = {float(KG1)} kg, virgule après la colonne des kg")
ok([(b_, u_, e_) for a_, b_, u_, e_ in CONV_V] == [(L1, "L", f"$= {fr(L1)}$ L"), (CL1, "cL", f"$= {fr(CL1)}$ cL")] and all(a_ == EAU1 for a_, *_ in CONV_V),
   f"{NOM[3]} : {EAU1} mL = {float(L1)} L = {float(CL1)} cL")
for a_, b_, u_, _ in CONV_M + CONV_V:
    ok(b_ * UNITES[u_][0] == a_ * UNITES["g" if u_ == "kg" else "mL"][0], f"{NOM[3]} : conversion juste ({b_} {u_})")
# --- figure 5 : la pâte, somme des ingrédients ; quatre pâtons de même masse et de même volume
c_ = CODE[4]
fa_, ea_, sl_ = barres(c_, "cFarine"), barres(c_, "cEau"), barres(c_, "otInk!70")
ok(len(fa_) == len(ea_) == len(sl_) == 1, f"{NOM[4]} : trois barres")
if len(fa_) == len(ea_) == len(sl_) == 1:
    kp_ = (fa_[0][1] - fa_[0][0]) / float(FAR1)
    ok(proche(ea_[0][1] - ea_[0][0], kp_ * float(MEAU1)) and proche(sl_[0][1] - sl_[0][0], kp_ * float(SEL1 + LEV1)),
       f"{NOM[4]} : longueurs proportionnelles aux masses")
    ok(proche(ea_[0][0], fa_[0][1]) and proche(sl_[0][0], ea_[0][1]) and fa_[0][2] == ea_[0][2] == sl_[0][2], f"{NOM[4]} : barres bout à bout")
    acc_ = accolades(c_, MASSE_C)
    ok(len(acc_) == 1 and proche(acc_[0][0], fa_[0][0]) and proche(acc_[0][1], sl_[0][1]) and proche(acc_[0][1] - acc_[0][0], kp_ * float(PATE1)),
       f"{NOM[4]} : l’accolade de la pâte couvre les {PATE1} g")
pa_ = "cFarine!80!black, line width=0.8pt, fill=cFarine!35"
boules_ = [c2_ for c2_ in cercles(c_) if c2_[0] == pa_]
bag_ = [r_ for r_ in rectangles(c_) if r_[0].startswith(pa_ + ", rounded corners=")]
ok(len(boules_) == 2 and len(bag_) == 2 and len(boules_) + len(bag_) == NP1, f"{NOM[4]} : deux boules et deux baguettes, {NP1} pâtons")
vols_ = [4 / 3 * math.pi * b_[3] ** 3 for b_ in boules_]
for r_ in bag_:
    a_ = (r_[4] - r_[2]) / 2
    ar_ = float(re.search(r"rounded corners=([\d.]+)cm", r_[0]).group(1))
    ok(proche(ar_, a_), f"{NOM[4]} : bouts de la baguette arrondis en demi-cercles")
    vols_.append(math.pi * a_ ** 2 * (r_[3] - r_[1] - 2 * a_) + 4 / 3 * math.pi * a_ ** 3)
ok(len(vols_) == 4 and max(vols_) / min(vols_) < 1.01, f"{NOM[4]} : boules et baguettes de même volume ({[round(v_, 3) for v_ in vols_]})")
ok(all(r_[3] - r_[1] > 4 * boules_[0][3] for r_ in bag_) and all((r_[4] - r_[2]) < boules_[0][3] for r_ in bag_) if boules_ else False,
   f"{NOM[4]} : baguettes plus longues mais plus fines")
centres_ = sorted([b_[1] for b_ in boules_] + [(r_[1] + r_[3]) / 2 for r_ in bag_])
etq_ = sorted(n_[1] for n_ in noeuds(c_) if n_[3] == f"${fr(PATON1)}$ g")
ok(len(etq_) == 4 and all(proche(a_, b_) for a_, b_ in zip(centres_, etq_)), f"{NOM[4]} : « {PATON1} g » sous chaque pâton")
# --- figure 6 : éprouvettes, parties agrandies et cadenas
c_ = CODE[5]
for cle_ in ("avant", "apres"):
    e1_, e2_ = FIG.EPR[cle_]
    z1_, z2_ = FIG.ZOOM[cle_]
    ve_, vz_ = valeur_y(c_, e1_), valeur_y(c_, z1_)
    cad_ = [r_ for r_ in rectangles(c_) if r_[0].startswith("otInk!45") and e1_ - 0.1 < r_[1] < e1_]
    ok(len(cad_) == 1 and abs(ve_(cad_[0][2]) - FIG.EX2_ZOOM[0]) < 0.05 and abs(ve_(cad_[0][4]) - FIG.EX2_ZOOM[1]) < 0.05,
       f"{NOM[5]} ({cle_}) : repère de la partie agrandie, de {FIG.EX2_ZOOM[0]} à {FIG.EX2_ZOOM[1]} mL")
    fen_ = [r_ for r_ in rectangles(c_) if r_[0] == "otInk!60, line width=0.8pt" and proche(r_[1], z1_)]
    ok(len(fen_) == 1 and abs(vz_(fen_[0][2]) - FIG.EX2_ZOOM[0]) < 0.05 and abs(vz_(fen_[0][4]) - FIG.EX2_ZOOM[1]) < 0.05,
       f"{NOM[5]} ({cle_}) : partie agrandie de {FIG.EX2_ZOOM[0]} à {FIG.EX2_ZOOM[1]} mL")
corps_ = [r_ for r_ in rectangles(c_) if r_[0].startswith("cAcier!80!black")]
anse_ = [tuple(map(float, m_)) for m_ in re.findall(rf"\\draw\[cAcier, line width=1\.6pt\] {PT} -- {PT} arc\[start angle=180, end angle=0, radius={NBX}\] -- {PT};", c_)]
ok(len(corps_) == 1 and len(anse_) == 1, f"{NOM[5]} : un seul cadenas")
if len(corps_) == 1 and len(anse_) == 1:
    e1_, e2_ = FIG.EPR["apres"]
    surf_ = next((s_[2] for s_ in menisques(c_) if proche(s_[0], e1_)), -1)
    haut_ = anse_[0][3] + anse_[0][4] + 0.03            # sommet de l'anse, épaisseur du trait comprise
    ok(e1_ < corps_[0][1] and corps_[0][3] < e2_ and FIG.EPR_Y0 <= corps_[0][2] < FIG.EPR_Y0 + 0.05,
       f"{NOM[5]} : le cadenas repose au fond de l’éprouvette d’après")
    ok(haut_ < surf_ - 0.05, f"{NOM[5]} : le cadenas est entièrement sous l’eau ({haut_:.3f} < {surf_:.3f})")
    ok(proche(anse_[0][0] + anse_[0][4], (corps_[0][1] + corps_[0][3]) / 2) and proche(anse_[0][1], corps_[0][4]),
       f"{NOM[5]} : anse centrée sur le corps du cadenas")
    ok(0 < anse_[0][3] - anse_[0][1] + anse_[0][4] < corps_[0][4] - corps_[0][2] and 2 * anse_[0][4] < corps_[0][3] - corps_[0][1]
       and proche(anse_[0][5], anse_[0][0] + 2 * anse_[0][4]) and proche(anse_[0][6], anse_[0][1]),
       f"{NOM[5]} : anse moins haute et moins large que le corps, ses deux branches posées sur lui")
# --- figure 7 : le pavé, dimensions et petits cubes
c_ = CODE[6]
cc_ = float(FIG.EX2_C)
face_ = [r_ for r_ in rectangles(c_) if r_[0] == "cBois!25"]
ok(len(face_) == 1 and proche((face_[0][3] - face_[0][1]) / cc_, L2) and proche((face_[0][4] - face_[0][2]) / cc_, H2) if face_ else False,
   f"{NOM[6]} : face avant de {L2} cm sur {H2} cm")
fuy_ = [s_ for s_ in segments(c_) if s_[0] == "cBois!80!black, line width=1.1pt" and s_[3] > s_[1] and s_[4] > s_[2]]
ok(len(fuy_) == 3 and all(proche(math.hypot(s_[3] - s_[1], s_[4] - s_[2]), cc_ * float(LA2) / 2, 0.005) and proche(s_[3] - s_[1], s_[4] - s_[2])
                          for s_ in fuy_), f"{NOM[6]} : fuyantes de {LA2} cm, à 45° et réduites de moitié")
cach_ = [s_ for s_ in segments(c_) if s_[0].startswith("cBois!80!black, line width=0.7pt, dash pattern")]
if face_:
    d0_ = (face_[0][1] + cc_ * float(LA2) / 2 / math.sqrt(2), face_[0][2] + cc_ * float(LA2) / 2 / math.sqrt(2))
    ok(len(cach_) == 3 and all(proche(s_[3], d0_[0], 0.005) and proche(s_[4], d0_[1], 0.005) or proche(s_[1], d0_[0], 0.005) and proche(s_[2], d0_[1], 0.005)
                               for s_ in cach_), f"{NOM[6]} : les trois arêtes cachées partent du sommet arrière en bas à gauche, en pointillés")
quad_ = [m_ for m_ in re.findall(rf"\\draw\[cBois!80!black, line width=0\.4pt\] {PT} -- {PT} -- {PT};", c_)]
ok(len(quad_) == (L2 - 1) + (H2 - 1) + (LA2 - 1), f"{NOM[6]} : quadrillage en cubes de 1 cm ({len(quad_)} lignes)")
cot_ = {round(math.hypot(s_[3] - s_[1], s_[4] - s_[2]) / cc_, 3): s_ for s_ in cotes(c_)}
ok(sorted(cot_) == sorted([float(L2), float(H2), float(LA2) / 2]), f"{NOM[6]} : cotes de {L2}, {H2} et {LA2} cm (fuyante réduite)")
# --- figure 8 : les deux parties agrandies, relues
c_ = CODE[7]
for cle_, v_ in (("avant", V1_2), ("apres", V2_2)):
    x1_ = FIG.ZOOM[cle_][0] - 0.9
    lu_ = lecture(c_, x1_, FIG.ZOOM[cle_][1] - 0.9, f"{NOM[7]} ({cle_})")
    ok(lu_[0] == v_ and lu_[1] == PAS2, f"{NOM[7]} ({cle_}) : lecture {lu_[0]} ≠ énoncé")
    ym_ = next((s_[2] for s_ in menisques(c_) if proche(s_[0], x1_)), -1)
    ok(proche(noeud(c_, f"${fr(v_)}$ mL")[2], ym_), f"{NOM[7]} ({cle_}) : « {v_} mL » au bas du ménisque")
x1_ = FIG.ZOOM["avant"][0] - 0.9
acc_ = re.findall(rf"\\draw\[cLecture, line width=0\.9pt\] {PT} -- {PT} -- {PT} -- {PT};", c_)
vy_ = valeur_y(c_, x1_)
ok(len(acc_) == 1 and abs(vy_(float(acc_[0][1])) - BAS2_1) < 0.05 and abs(vy_(float(acc_[0][7])) - BAS2_2) < 0.05,
   f"{NOM[7]} : l’accolade va de {BAS2_1} à {BAS2_2} mL")
# --- figure 9 : la bande du volume du cadenas
c_ = CODE[8]
lu1_, lu2_ = lecture(c_, 0.9, 2.2, NOM[8] + " (avant)"), lecture(c_, 3.4, 4.7, NOM[8] + " (après)")
ok((lu1_[0], lu2_[0]) == (V1_2, V2_2), f"{NOM[8]} : lectures {lu1_[0]} et {lu2_[0]}")
vy_ = valeur_y(c_, 3.4)
bande_ = [r_ for r_ in rectangles(c_) if r_[0] == "cVolume!30"]
ok(len(bande_) == 1 and abs(vy_(bande_[0][2]) - float(V1_2)) < 0.05 and abs(vy_(bande_[0][4]) - float(V2_2)) < 0.05 and proche(bande_[0][1], 3.4),
   f"{NOM[8]} : bande de {V1_2} à {V2_2} mL dans l’éprouvette d’après")
cv_ = [s_ for s_ in cotes(c_) if s_[0].startswith("cVolume")]
ok(len(cv_) == 1 and abs(vy_(cv_[0][2]) - float(V1_2)) < 0.05 and abs(vy_(cv_[0][4]) - float(V2_2)) < 0.05, f"{NOM[8]} : flèche de {V1_2} à {V2_2} mL")
pt_ = [s_ for s_ in segments(c_) if s_[0].startswith("cLecture") and "dash" in s_[0]]
ok(len(pt_) == 1 and abs(vy_(pt_[0][2]) - float(V1_2)) < 0.05 and proche(pt_[0][2], pt_[0][4]), f"{NOM[8]} : niveau de départ reporté en pointillés")
# --- figure 10 : barres des volumes et des masses, à l'échelle écrite
c_ = CODE[9]
kv_, km_ = (echelle(c_, r"échelles : \$(\d+)\$ cm pour \$(\d+)\$ cm³ ; \$(\d+)\$ cm pour \$(\d+)\$ g", NOM[9]) + [F(1), F(1)])[:2]
bv_, bm_ = barres(c_, "cVolume"), barres(c_, MASSE_C)
ok([round((b_[1] - b_[0]) / float(kv_), 2) for b_ in bv_] == [float(VC2), float(VP2)], f"{NOM[9]} : volumes à l’échelle ({VC2}, {VP2} cm³)")
ok([round((b_[1] - b_[0]) / float(km_), 2) for b_ in bm_] == [float(MB2), float(MC2), float(MP2)], f"{NOM[9]} : masses à l’échelle ({MB2}, {MC2}, {MP2} g)")
for b_, nom_ in zip(bv_ + bm_, ["cadenas", "pavé de bois", f"bois, ${fr(VC2)}$ cm³", "cadenas", "pavé de bois"]):
    ok(any(n_[3] == nom_ and proche(n_[2], b_[2]) and n_[1] < b_[0] for n_ in noeuds(c_)), f"{NOM[9]} : « {nom_} » devant sa barre")
for b_, val_ in zip(bv_ + bm_, [f"${fr(VC2)}$ cm³", f"${fr(VP2)}$ cm³", f"${fr(MB2)}$ g", f"${fr(MC2)}$ g", f"${fr(MP2)}$ g"]):
    ok(any(n_[3] == val_ and proche(n_[2], b_[2]) and proche(n_[1], b_[1] + 0.1) for n_ in noeuds(c_)), f"{NOM[9]} : « {val_} » au bout de sa barre")
ok(len(bm_) == 3 and "fill=otGreenDark!15" in next((r_[0] for r_ in rectangles(c_) if proche(r_[2] + 0.16, bm_[0][2])), ""),
   f"{NOM[9]} : la masse calculée du bois, en clair")
# --- figure 11 : la pesée du jus ; seul le second bécher contient du jus
c_ = CODE[10]
jus_ = [r_ for r_ in rectangles(c_) if r_[0] == "cJus!40"]
ok(len(jus_) == 1 and jus_[0][1] > 4 and proche((jus_[0][4] - jus_[0][2]), float(FIG.BECHER_ML_CM * PREM3)), f"{NOM[10]} : jus dans le seul bécher de droite")
# --- figure 12 : le graphique de l'énoncé, sans droite
ok("\\draw[cJus" not in CODE[11] and "cLecture" not in CODE[11], f"{NOM[11]} : les points seuls, sans droite")
# --- figure 13 : pesée sans la tare, à l'échelle écrite
c_ = CODE[12]
k3_ = echelle(c_, r"échelle : \$(\d+)\$ cm pour \$(\d+)\$ g", NOM[12])[0]
gb_, vb_ = barres(c_, "otInk!55"), barres(c_, MASSE_C)
ok(len(gb_) == len(vb_) == 1 and proche(gb_[0][1] - gb_[0][0], float(k3_ * BECH3)) and proche(vb_[0][1] - vb_[0][0], float(k3_ * JUS3))
   and proche(vb_[0][0], gb_[0][1]) if gb_ and vb_ else False, f"{NOM[12]} : bécher et jus bout à bout, à l’échelle")
acc_ = accolades(c_, "otInk")
ok(len(acc_) == 1 and proche(acc_[0][1] - acc_[0][0], float(k3_ * AFF3)), f"{NOM[12]} : l’accolade de l’écran couvre {AFF3} g")
# --- figures 14 et 15 : droites passant par l'origine
for r_, droites_ in ((13, (("cJus, line width=1.3pt", RHO3),)), (14, (("cJus, line width=1.3pt", RHO3), ("cEau, line width=1.2pt, dash pattern", arr(RHO_EAU, 0))))):
    c_ = CODE[r_]
    vx_, my_ = graphe(c_, NOM[r_])
    for debut_, pente_ in droites_:
        d_ = [s_ for s_ in segments(c_) if s_[0].startswith(debut_) and math.hypot(s_[3] - s_[1], s_[4] - s_[2]) > 2]       # sans la légende
        ok(len(d_) == 1, f"{NOM[r_]} : une droite {debut_.split(',')[0]}")
        if d_:
            ok((vx_(d_[0][1]), my_(d_[0][2])) == (0, 0) and my_(d_[0][4]) == pente_ * vx_(d_[0][3]),
               f"{NOM[r_]} : droite {debut_.split(',')[0]} de l’origine, pente {float(pente_)} g/mL")
ok(points(CODE[13], "cJus", NOM[13]) == MES3 and points(CODE[13], "cLecture", NOM[13]) == [(PREM3, JUS3)], f"{NOM[13]} : les points de Lina et celui de la question 1")
vx_, my_ = graphe(CODE[14], NOM[14])
p14_ = sorted((vx_(c2_[1]), my_(c2_[2]), c2_[0]) for c2_ in cercles(CODE[14]))
ok(p14_ == sorted([(F(500), RHO3 * 500, "cJus"), (F(500), arr(RHO_EAU, 0) * 500, "cEau")]), f"{NOM[14]} : jus et eau à 500 mL ({p14_})")
for debut_, texte_ in (("cJus, line width=1.3pt", f"jus de pomme : ${fr(JUS3)}$ g pour ${fr(PREM3)}$ mL"),
                       ("cEau, line width=1.2pt, dash pattern", f"eau : ${fr(MEAU3)}$ g pour ${fr(EAU3)}$ mL")):
    leg_ = [s_ for s_ in segments(CODE[14]) if s_[0].startswith(debut_) and math.hypot(s_[3] - s_[1], s_[4] - s_[2]) < 1]
    n_ = noeud(CODE[14], texte_)
    ok(len(leg_) == 1 and proche(leg_[0][2], n_[2]) and proche(leg_[0][4], n_[2]) and 0 < n_[1] - leg_[0][3] < 0.3, f"{NOM[14]} : légende « {texte_[:12]} »")
ok(f"jus : ${fr(RHO3 * 500)}$ g" in textes(CODE[14]) and f"eau : ${fr(arr(RHO_EAU, 0) * 500)}$ g" in textes(CODE[14])
   and f"jus de pomme : ${fr(JUS3)}$ g pour ${fr(PREM3)}$ mL" in textes(CODE[14]) and f"eau : ${fr(MEAU3)}$ g pour ${fr(EAU3)}$ mL" in textes(CODE[14]),
   f"{NOM[14]} : masses écrites")
# --- figure 16 : tableau de proportionnalité de la cuve
c_ = CODE[15]
ok([n_[3] for n_ in sorted(noeuds(c_), key=lambda n_: n_[1]) if "font=\\otMedium" in n_[0] and couleur(n_) == "cVolume" and n_[3].startswith("$")]
   == ["$1$", f"${fr(CUVEL3)}$"], f"{NOM[15]} : ligne des volumes")
ok([n_[3] for n_ in sorted(noeuds(c_), key=lambda n_: n_[1]) if "font=\\otMedium" in n_[0] and couleur(n_) == MASSE_C and n_[3].startswith("$")]
   == [f"${fr(RHO3)}$", f"${fr(KG3)}$"], f"{NOM[15]} : ligne des masses")
ok(textes(c_).count(f"$\\times {fr(CUVEL3)}$") == 2 and KG3 == RHO3 * CUVEL3, f"{NOM[15]} : on multiplie par {CUVEL3} sur les deux lignes")
ok(f"cuve : ${fr(CUVE3)}$ m³ $= {fr(CUVEL3)}$ dm³ $= {fr(CUVEL3)}$ L" in textes(c_), f"{NOM[15]} : conversion de la cuve")


# --- couleurs des textes : masses en vert, volumes en brun, lectures en framboise, graduations et légendes en gris
def attendu(r_, n_):
    t_ = n_[3]
    if (r_, t_) in ((1, "sans TARE"), (1, "avec TARE"), (12, "affiché")) or r_ == 9 and t_ in ("pavé de bois", "cadenas", f"bois, ${fr(VC2)}$ cm³"):
        return "otInk"
    if r_ == 3 and (t_ in ("kg", "hg", "dag", "g", "L", "dL", "cL", "mL") or re.fullmatch(r"\$\d\$", t_)):
        return "otInk"
    if r_ in (0, 10) and re.fullmatch(r"\$\d+\$ g", t_) or r_ == 12 and t_.startswith("écran : "):
        return "otInk"
    if r_ == 15:
        if t_ in ("$1$", f"${fr(CUVEL3)}$") or t_.startswith(("cuve", "volume")):
            return "cVolume"
        if t_.startswith("$\\times"):
            return "cLecture"
        return MASSE_C
    if re.fullmatch(r"\$\d+\$", t_) or t_ in ("mL", "volume (mL)", "masse du jus (g)", "avant", "après", "remis à $0$") \
            or t_.startswith(("échelle", "saladier", "bécher", "éprouvette", "l’œil", "l’eau monte", "du cadenas", "après TARE", "avec la farine",
                              "verre mesureur", "sans TARE", "de $1$ cm")) or t_.endswith("petits cubes"):
        return GRIS
    if r_ in (13, 14):
        return "cLecture" if t_.startswith("$") else "cJus" if t_.startswith(("jus", "droite", "par l’origine")) else "cEau" if t_.startswith("eau") else None
    if r_ in (2, 7) or r_ == 8 and re.fullmatch(r"\$\d+\$ mL", t_):
        return "cLecture"
    if r_ == 12 and t_ == "jus" or " g" in t_ or "masse" in t_ or "kg" in t_:
        return MASSE_C
    if "cm" in t_ or "volume" in t_ or t_.endswith((" L", " cL", " mL")):
        return "cVolume"
    return None


for r_ in range(NFIG - 1):
    for n_ in noeuds(CODE[r_]):
        att = attendu(r_, n_)
        ok(att is not None and couleur(n_) == att, f"{NOM[r_]} : « {n_[3]} » en {couleur(n_)}, attendu en {att}")
COULEURS = dict(re.findall(r"\\definecolor\{(\w+)\}\{HTML\}\{(\w{6})\}", FIG.PREAMBULE_EXTRA))
ok(len(COULEURS) == 7 and len(set(COULEURS.values())) == len(COULEURS), "couleurs : sept couleurs, toutes différentes")
for c2_ in COULEURS:
    ok(any(c2_ in x_ for x_ in CODE), f"couleur inutilisée : {c2_}")

# --- énoncés : aucune réponse
REPONSES = {
    0: [fr(AFF1), fr(EAU1), fr(PAS1), fr(PATE1), fr(PATON1), r"0,5", r"0,325", r"32,5"],
    5: [fr(V1_2), fr(V2_2), fr(VC2), rf"{fr(PAS2)} mL", r"par trait"],
    10: [fr(JUS3)],
    11: [r"droite", r"proportionnel\w*", r"origine", r"1,05", fr(JUS3)],
}
AL_ = {f["nom"]: f["alt"] for f in INFO["figures"]}
for rang_, reps in REPONSES.items():
    tout = (" ".join(textes(CODE[rang_])) + " " + AL_.get(NOM[rang_], "")).replace("{,}", ",")
    for rep in reps:
        ok(not re.search(rf"(?<![\w,]){rep}(?![\w,])", tout, re.I), f"{NOM[rang_]} : l’énoncé donne une réponse ({rep})")

# --- descriptions des images (exactes)
ALTS_ATTENDUS = [
    'À gauche, la balance de la cuisine affiche 450 g avec le saladier vide ; au milieu, après la touche TARE et la farine, elle affiche 500 g ; à droite, le verre mesureur porte un nombre tous les 100 mL jusqu’à 500 mL et trois petits traits entre deux nombres, et le bas de la surface de l’eau est sur le premier petit trait au-dessus de 300',
    'Barres à l’échelle : sans TARE, le saladier de 450 g et la farine de 500 g bout à bout donnent 450 + 500 = 950 g affichés ; avec TARE, le saladier est remis à 0 et l’écran affiche 500 g, la farine seule',
    'Partie agrandie du verre mesureur entre 300 et 400 mL : quatre intervalles de 25 mL, car 100 ÷ 4 = 25 ; l’œil, à la hauteur du bas du ménisque, lit 325 mL',
    'Tableaux de conversion : 500 g écrits dans les colonnes kg, hg, dag et g donnent 0,5 kg ; 325 mL écrits dans les colonnes L, dL, cL et mL donnent 0,325 L et 32,5 cL ; 325 mL d’eau ont une masse de 325 g',
    'Barre de la pâte à l’échelle : farine 500 g, eau 325 g, sel et levure 10 + 5 g ; en tout, la pâte a une masse de 840 g ; dessous, deux boules et deux baguettes de 210 g chacune, car 840 ÷ 4 = 210',
    'Deux éprouvettes graduées de 100 mL, avant et après l’ajout du cadenas, qui repose au fond ; pour chacune, une partie agrandie de 48 à 72 mL, avec un nombre tous les 10 mL et cinq intervalles entre deux nombres : avant, le bas du ménisque est trois traits au-dessus de 50 ; après, quatre traits au-dessus de 60',
    'Pavé de bois en perspective, de 5 cm, 4 cm et 3 cm, quadrillé en petits cubes de 1 cm de côté, arêtes cachées en pointillés ; 5 × 4 × 3 = 60 cm³, soit 60 mL',
    'Les deux parties agrandies : entre 50 et 60 mL, cinq intervalles, donc 10 ÷ 5 = 2 mL par trait ; le bas du ménisque est à 56 mL avant l’ajout du cadenas, à 68 mL après',
    'L’eau monte de 56 mL à 68 mL quand le cadenas est au fond : la bande entre les deux niveaux représente 68 − 56 = 12 mL, soit 12 cm³, le volume du cadenas',
    'Barres à l’échelle : volumes de 60 cm³ pour le pavé et de 12 cm³ pour le cadenas ; masses de 30 g pour le pavé, de 94 g pour le cadenas et de 6 g pour 12 cm³ du même bois',
    'Document 1 : la balance affiche 120 g avec le bécher vide, puis 225 g avec le bécher et 100 mL de jus de pomme, sans la touche TARE',
    'Document 2 : graphique de la masse du jus, de 0 à 700 g, en fonction du volume, de 0 à 600 mL, avec trois points : 200 mL et 210 g, 300 mL et 315 g, 500 mL et 525 g',
    'Barres à l’échelle : l’écran affiche 225 g, dont 120 g pour le bécher ; le jus compte pour 225 − 120 = 105 g, pour 100 mL',
    'Les quatre points, dont 100 mL et 105 g, sont alignés sur une droite qui passe par l’origine : la masse du jus est proportionnelle à son volume',
    'La droite du jus, 105 g pour 100 mL, est au-dessus de celle de l’eau, 100 g pour 100 mL ; à 500 mL, le jus a une masse de 525 g et l’eau de 500 g',
    'La cuve contient 0,4 m³ = 400 dm³ = 400 L ; tableau de proportionnalité : 1 L pour 1,05 kg, 400 L pour 420 kg, en multipliant par 400',
    'Aperçu : exercices corrigés sur la masse et le volume en 5e, avec une éprouvette graduée',
]
ok([f["alt"] for f in INFO["figures"]] == ALTS_ATTENDUS, "descriptions des images ≠ attendues")
EN_LETTRES = {1: "premier", 2: "deux", 3: "trois", 4: "quatre", 5: "cinq"}
p_ = lambda x_: fr(x_).replace("{,}", ",")       # noqa: E731
for i_, m_ in ((0, f"la balance de la cuisine affiche {p_(SAL1)} g avec le saladier vide"), (0, f"après la touche TARE et la farine, elle affiche {p_(FAR1)} g"),
               (0, f"un nombre tous les {p_(REP1)} mL jusqu’à {FIG.EX1_VMAX} mL et {EN_LETTRES[INT1 - 1]} petits traits entre deux nombres"),
               (0, f"est sur le {EN_LETTRES[AU1]} petit trait au-dessus de {p_(BASE1)}"),
               (1, f"donnent {p_(SAL1)} + {p_(FAR1)} = {p_(AFF1)} g affichés"), (1, f"l’écran affiche {p_(FAR1)} g, la farine seule"),
               (2, f"entre {p_(BASE1)} et {p_(BASE1 + REP1)} mL : {EN_LETTRES[INT1]} intervalles de {p_(PAS1)} mL, car {p_(REP1)} ÷ {INT1} = {p_(PAS1)}"),
               (2, f"lit {p_(EAU1)} mL"),
               (3, f"{p_(FAR1)} g écrits dans les colonnes kg, hg, dag et g donnent {p_(KG1)} kg"),
               (3, f"{p_(EAU1)} mL écrits dans les colonnes L, dL, cL et mL donnent {p_(L1)} L et {p_(CL1)} cL"), (3, f"{p_(EAU1)} mL d’eau ont une masse de {p_(MEAU1)} g"),
               (4, f"farine {p_(FAR1)} g, eau {p_(MEAU1)} g, sel et levure {p_(SEL1)} + {p_(LEV1)} g"), (4, f"la pâte a une masse de {p_(PATE1)} g"),
               (4, f"deux boules et deux baguettes de {p_(PATON1)} g chacune, car {p_(PATE1)} ÷ {NP1} = {p_(PATON1)}"),
               (5, f"Deux éprouvettes graduées de {p_(EPR2)} mL"), (5, f"de {FIG.EX2_ZOOM[0]} à {FIG.EX2_ZOOM[1]} mL, avec un nombre tous les {p_(REP2)} mL et "
                                                                    f"{EN_LETTRES[INT2]} intervalles entre deux nombres"),
               (5, f"avant, le bas du ménisque est {EN_LETTRES[AU2_1]} traits au-dessus de {p_(BAS2_1)} ; après, {EN_LETTRES[AU2_2]} traits au-dessus de {p_(BAS2_2)}"),
               (6, f"de {p_(L2)} cm, {p_(LA2)} cm et {p_(H2)} cm"), (6, f"{p_(L2)} × {p_(LA2)} × {p_(H2)} = {p_(VP2)} cm³, soit {p_(VP2)} mL"),
               (7, f"entre {p_(BAS2_1)} et {p_(BAS2_2)} mL, {EN_LETTRES[INT2]} intervalles, donc {p_(REP2)} ÷ {INT2} = {p_(PAS2)} mL par trait"),
               (7, f"à {p_(V1_2)} mL avant l’ajout du cadenas, à {p_(V2_2)} mL après"),
               (8, f"de {p_(V1_2)} mL à {p_(V2_2)} mL"), (8, f"{p_(V2_2)} − {p_(V1_2)} = {p_(VC2)} mL, soit {p_(VC2)} cm³"),
               (9, f"volumes de {p_(VP2)} cm³ pour le pavé et de {p_(VC2)} cm³ pour le cadenas"),
               (9, f"masses de {p_(MP2)} g pour le pavé, de {p_(MC2)} g pour le cadenas et de {p_(MB2)} g pour {p_(VC2)} cm³ du même bois"),
               (10, f"affiche {p_(BECH3)} g avec le bécher vide, puis {p_(AFF3)} g avec le bécher et {p_(PREM3)} mL de jus de pomme, sans la touche TARE"),
               (11, " : " + ", ".join(f"{p_(v_)} mL et {p_(m_)} g" for v_, m_ in MES3)),
               (12, f"l’écran affiche {p_(AFF3)} g, dont {p_(BECH3)} g pour le bécher ; le jus compte pour {p_(AFF3)} − {p_(BECH3)} = {p_(JUS3)} g, pour {p_(PREM3)} mL"),
               (13, f"dont {p_(PREM3)} mL et {p_(JUS3)} g"), (14, f"{p_(JUS3)} g pour {p_(PREM3)} mL"),
               (14, f"à 500 mL, le jus a une masse de {p_(RHO3 * 500)} g et l’eau de {p_(arr(RHO_EAU, 0) * 500)} g"),
               (15, f"{p_(CUVE3)} m³ = {p_(CUVEL3)} dm³ = {p_(CUVEL3)} L"),
               (15, f"1 L pour {p_(RHO3)} kg, {p_(CUVEL3)} L pour {p_(KG3)} kg, en multipliant par {p_(CUVEL3)}")):
    ok(m_ in AL_.get(NOM[i_], ""), f"{NOM[i_]} : description « {m_[:60]} » absente ou fausse")
ok(AL_.get(INFO["vignette"], "").startswith("Aperçu : "), "description de la carte")
CARTE = textes(CODE[16])
TH_ = re.findall(r"^\| \d \| ([^|]+) \| [^|]+ \|$", CORPS, re.M)
ok(CARTE[2:5] == [t_.strip() if j < 2 else f"Synthèse : {t_.strip()[0].lower()}{t_.strip()[1:]}" for j, t_ in enumerate(TH_)], "carte : thèmes des exercices")
ok("cEau!25" in CODE[16] and CODE[16].count("\\draw[otInk, line width=0.5pt]") == 8, "carte : une éprouvette graduée")

# --- FAQ : figée, faits recalculés, exemples absents des exercices, questions uniques sur le site
FAQ_ATTENDUE = [
    ['Quelle est la différence entre la masse et le volume d’un objet ?',
     'La masse indique la quantité de matière : elle se mesure avec une balance, en kilogrammes ou en grammes. Le volume est la place occupée : il s’exprime en litres, en millilitres ou en mètres cubes. Ce sont deux grandeurs différentes : un oreiller et un livre peuvent avoir la même masse sans occuper la même place.'],
    ['Combien y a-t-il de centimètres cubes dans un litre ?',
     'Un litre vaut un décimètre cube, soit 1 000 cm³ ; un millilitre vaut donc exactement un centimètre cube. Un mètre cube vaut 1 000 L : une piscine de 50 m³ contient 50 000 L d’eau.'],
    ['Comment lire correctement une éprouvette graduée ?',
     'On pose l’éprouvette sur une table horizontale, on place l’œil à la hauteur de la surface du liquide et on lit au bas du ménisque, la surface un peu creusée près du verre. Avant de lire, on calcule l’écart entre deux traits : selon l’éprouvette, un trait vaut 1 mL, 2 mL ou 5 mL.'],
    ['À quoi sert la touche TARE d’une balance ?',
     'Elle remet l’écran à zéro avec un récipient posé sur le plateau : la balance affiche ensuite la masse de ce que l’on verse, sans celle du récipient. Pour peser 200 g de riz dans un bol, on pose le bol, on appuie sur TARE, puis on verse le riz jusqu’à lire 200 g.'],
    ['Quelle est la masse d’un litre d’eau ?',
     'Un litre d’eau a une masse d’environ 1 kg, soit 1 000 g : 1 mL d’eau a une masse d’environ 1 g. Ce n’est vrai que pour l’eau : un litre d’huile a une masse d’environ 920 g et un litre de lait d’environ 1,03 kg.'],
    ['Comment mesurer le volume d’un objet qui flotte ?',
     'Par déplacement d’eau, l’objet doit être entièrement sous l’eau. Un bouchon de liège flotte : on l’enfonce avec une tige très fine, dont le volume est négligeable, et on lit le volume quand le bouchon est juste sous la surface. On peut aussi l’attacher à un objet lourd dont on a mesuré le volume à part, puis retrancher ce volume.'],
]
ok(INFO["faq"] == FAQ_ATTENDUE, "FAQ ≠ attendue")
REP_FAQ = " ".join(r_ for _, r_ in INFO["faq"])
ok(UNITES["L"][0] / UNITES["cm3"][0] == 1000 and "Un litre vaut un décimètre cube, soit 1 000 cm³" in REP_FAQ, "FAQ : 1 L = 1 000 cm³")
ok(50 * UNITES["m3"][0] / UNITES["L"][0] == 50000 and "une piscine de 50 m³ contient 50 000 L d’eau" in REP_FAQ, "FAQ : la piscine")
ok(RHO_HUILE[0] <= F(920, 1000) <= RHO_HUILE[1] and "un litre d’huile a une masse d’environ 920 g" in REP_FAQ, "FAQ : l’huile (tableau du site)")
ok(RHO_LAIT[0] <= F(103, 100) <= RHO_LAIT[1] and "un litre de lait d’environ 1,03 kg" in REP_FAQ, "FAQ : le lait (tableau du site)")
ok(arr(RHO_EAU * 1000, -3) == 1000 and "Un litre d’eau a une masse d’environ 1 kg, soit 1 000 g : 1 mL d’eau a une masse d’environ 1 g" in REP_FAQ, "FAQ : l’eau")
PLAT = re.sub(r"\\[,;]", " ", CORPS.replace("{,}", ",")).replace("$", "")
for deja in ("oreiller", "livre", "piscine", "riz", "bol", "huile", "lait", "bouchon", "liège", "tige"):
    ok(not re.search(rf"(?<!\w){re.escape(deja)}(?!\w)", PLAT, re.I), f"exemple de la FAQ repris dans les exercices : {deja}")
for p2_ in (FRONT / "contenu").glob("*/*/formulaire.md"):
    if p2_.parent.name == SLUG:
        continue
    try:
        autre_ = json.loads(p2_.read_text(encoding="utf-8").split("\n---\n")[0].removeprefix("---\n"))
    except ValueError:
        continue
    for q_, _ in autre_.get("faq", []):
        ok(q_ not in [q for q, _ in INFO["faq"]], f"question de la FAQ déjà posée sur {p2_.parent.name} : {q_}")

# ---------------------------------------------------------------- 4. Forme de la page
from PIL import Image  # noqa: E402

EXAMEN = "Synthèse"
NEX = len(PAGE["questions"])
ok(len(INFO["titreSeo"]) <= 65, f"titreSeo trop long ({len(INFO['titreSeo'])})")
ok(140 <= len(INFO["description"]) <= 160, f"description : {len(INFO['description'])} caractères")
ok(all(re.search(rf"\b{NEX} exercices\b", INFO[c_]) for c_ in ("description", "chapo", "resume")) and NEX == 3, "nombre d'exercices annoncé : 3")
ok(INFO["niveaux"] == ["Collège"] and INFO["theme"] == "5e · Masse et volume" and INFO.get("section") == "5e" and "chapitresLies" not in INFO
   and "anciennesAdresses" not in INFO, "niveau, thème et classe")
ok(ICI.parent.name == "exercices-corriges-physique-chimie" and INFO["slug"] == SLUG == "masse-et-volume-5e"
   and INFO["titreCourt"] == "Masse et volume", "rubrique, adresse et titre court")
ok(INFO["titre"] == "Masse et volume : exercices corrigés (5e)" and "brevet" not in TEXTE.lower(), "titre ; pas de brevet en 5e")
ok(INFO["titreSeo"] == "Masse et volume 5e : exercices corrigés, éprouvette et balance", "titre pour les moteurs de recherche")
ok(INFO["chapo"] == "Peser avec la touche TARE, lire un verre mesureur et une éprouvette graduée, convertir des masses et des volumes, calculer le volume "
   "d’un pavé et mesurer celui d’un objet par déplacement d’eau, distinguer la masse et le volume, reconnaître la proportionnalité, puis un exercice de "
   "synthèse sur le jus de pomme du verger : 3 exercices de physique-chimie corrigés pas à pas, avec un schéma à chaque question."
   and INFO["resume"] == "3 exercices : pâte à pain, cadenas et pavé de bois, synthèse sur le jus de pomme", "chapeau et résumé")
ok(INFO["description"] == "3 exercices corrigés sur la masse et le volume en 5e : balance et tare, éprouvette graduée, conversions, déplacement d’eau, "
   "proportionnalité et synthèse.", "description")
ok(INFO["ordre"] == 31 and INFO["vignette"] == "carte-exercices-masse-et-volume", "ordre et vignette")
ordres = {json.loads(p_.read_text(encoding="utf-8").split("\n---\n")[0].removeprefix("---\n")).get("ordre")
          for p_ in (FRONT / "contenu" / "exercices-corriges-physique-chimie").glob("*/formulaire.md") if p_.parent.name != SLUG}
ok(INFO["ordre"] not in ordres, f"ordre déjà pris par une autre page ({sorted(o for o in ordres if o is not None)})")
ok(len(INFO["motsCles"]) == len(set(INFO["motsCles"])) >= 10 and INFO["motsCles"][0] == "masse et volume exercices corrigés"
   and {"exercice masse et volume 5e corrigé", "lire une éprouvette graduée exercice", "mesurer un volume par déplacement d’eau",
        "touche tare balance exercice", "convertir des mL en cm3 et des L en dm3", "volume d’un pavé exercice 5e", "masse proportionnelle au volume",
        "différence entre masse et volume", "conversion de masses et de volumes", "lecture du ménisque",
        "masse et volume exercice de synthèse"} <= set(INFO["motsCles"]), "mots-clés")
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
    '*Balance et tare, lecture d’un récipient gradué, conversions, conservation de la masse · Facile · 15 minutes*',
    '*Volume d’un pavé, éprouvette graduée, déplacement d’eau, masse et volume · Moyen · 20 minutes*',
    '*Tare, proportionnalité, graphique, comparaison avec l’eau, conversions · Synthèse · 25 minutes*',
]
ok(re.findall(r"^\*[^*\n]+\*$", CORPS, re.M) == THEMES, "lignes de thème des exercices")
ok([int(m_) for m_ in re.findall(r"· (\d+) minutes\*$", CORPS, re.M)] == [15, 20, 25], "durées conseillées : 15, 20 et 25 minutes")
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
ok(INFO["liees"] == ["physique-chimie/masse-volumique-des-materiaux", "exercices-corriges-physique-chimie/masse-volumique-4e",
                     "exercices-corriges-physique-chimie/changements-d-etat-5e", "physique-chimie/unites-si-constantes-physiques"], "pages liées")
for chemin in INFO["liees"]:
    ok((FRONT / "contenu" / chemin / "formulaire.md").exists(), f"page liée introuvable : {chemin}")
# lien retour : la page de la masse volumique (4e) renvoie vers celle-ci, à la fin de son texte d'introduction
LIEN_RETOUR = (f"Les [exercices corrigés sur la masse et le volume](/ressources-gratuites/exercices-corriges-physique-chimie/{SLUG}/) "
               "reprennent la lecture d’une éprouvette et la mesure d’un volume par déplacement d’eau.")
PM_T = (FRONT / "contenu" / "exercices-corriges-physique-chimie" / "masse-volumique-4e" / "formulaire.md").read_text(encoding="utf-8")
retour = json.loads(PM_T.split("\n---\n")[0].removeprefix("---\n"))
ok(f"exercices-corriges-physique-chimie/{SLUG}" in retour.get("liees", []), "lien retour absent : masse volumique (4e)")
ok(PM_T.count(LIEN_RETOUR) == 1 and PM_T.count(f"/exercices-corriges-physique-chimie/{SLUG}/") == 1
   and PM_T.index(LIEN_RETOUR) < PM_T.index("## Exercice 1"), "lien retour : une phrase dans l’introduction de la page de la masse volumique")
for lien in re.findall(r"\]\((/ressources-gratuites/[^)]*)\)", CORPS):
    ok(lien.endswith("/"), f"lien sans « / » final : {lien}")
    ok((FRONT / "contenu" / lien.removeprefix("/ressources-gratuites/").strip("/") / "formulaire.md").exists(), f"lien mort : {lien}")
ok(len(re.findall(r"\]\((/ressources-gratuites/[^)]*)\)", CORPS)) == 3, "trois liens dans le texte")
# redirection de l'ancien chapitre « masse et volume » (5e)
retraits = (FRONT / "scripts" / "ressources" / "retraits.mjs").read_text(encoding="utf-8")
bloc_r = re.search(rf"'{SLUG}': \[(.*?)\]", retraits, re.S)
CHAP = {"5e/masse-et-volume"}
ok(bloc_r is not None and set(re.findall(r"'([^']+)'", bloc_r.group(1))) == CHAP, "retraits.mjs : le chapitre « masse et volume » n’est pas redirigé vers la page")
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
ok(len(formules) >= 171, f"formules lues : {len(formules)}")
for f_ in formules:
    ok(not re.search(r"(?<![\\A-Za-z])(imes|frac|dfrac|times|div|approx|text|mathrm|qquad|quad|left|right|sqrt|longrightarrow|cdot|rho|max|textcolor)\b", f_),
       f"commande LaTeX sans antislash : {f_[:40]}")
    ok(f_.count("{") == f_.count("}") and len(re.findall(r"\\left(?![a-z])", f_)) == len(re.findall(r"\\right(?![a-z])", f_)),
       f"accolades ou parenthèses déséquilibrées : {f_[:40]}")
# unités : chaque nombre d'un résultat est suivi de son unité
nb_res_ = 0
for k in sorted(CO):
    for r_ in boites(CO[k], "resultat"):
        nb_res_ += 1
        for m in re.finditer(r"\$([^$]*\d[^$]*)\$", r_):
            apres_ = r_[m.end():m.end() + 12]
            ok(re.match(r"\s(?:kg|g|mL|cL|L|cm³|m³)(?![\w])", apres_) is not None, f"Ex{k} : nombre sans unité dans un résultat ({m.group(1)})")
ok(nb_res_ == sum(PAGE["questions"].values()), f"un résultat par question ({nb_res_})")
# contextes : pas déjà dans les pages liées, les autres pages de physique-chimie ni les chapitres de la masse et du volume du site
CHANTIER = FRONT / "cours" / "format_v1" / "chantier"
chapitres = []
for dossier, num in (("5e-pc", "548"), ("5e-pc", "549"), ("4e-pc", "535"), ("4e-pc", "533")):
    d_ = next(CHANTIER.joinpath(dossier).glob(f"{num}_*"), None)
    ok(d_ is not None, f"chapitre {num} introuvable")
    if d_:
        chapitres += [p_.read_text(encoding="utf-8") for p_ in d_.glob("*.txt")]
ok(len(chapitres) >= 12, f"chapitres du site : cours, fiches et exercices lus ({len(chapitres)})")
ok(any("éprouvette" in c_ for c_ in chapitres) and any("ménisque" in c_ for c_ in chapitres) and any("masse volumique" in c_ for c_ in chapitres),
   "chapitres du site : ceux de la masse et du volume sont bien lus")
autres = [(FRONT / "contenu" / chemin / "formulaire.md").read_text(encoding="utf-8") for chemin in INFO["liees"]]
autres += [p_.read_text(encoding="utf-8") for p_ in (FRONT / "contenu" / "exercices-corriges-physique-chimie").glob("*/formulaire.md") if p_.parent.name != SLUG]
autres += [p_.read_text(encoding="utf-8") for p_ in (FRONT / "contenu" / "physique-chimie").glob("*/formulaire.md")]
for autre in autres + chapitres:
    autre = autre.replace(LIEN_RETOUR, "")
    for propre in ("pâte à pain", "pâton", "pâtons", "verre mesureur", "cadenas", "pavé de bois", "jus de pomme", "pressoir"):
        ok(not re.search(rf"(?<![\w]){re.escape(propre)}(?![\w])", autre, re.I), f"contexte déjà présent dans une page voisine ou un chapitre : {propre}")
# situations des exercices et des quiz des chapitres : jamais reprises
for deja in ("caillou", "perle", "perles", "bille", "billes", "goutte", "gouttes", "flacon", "huile", "miel", "canette", "bouteille", "bouteilles",
             "aquarium", "figurine", "pâte à modeler", "plume", "plumes", "cuillère", "pierre", "clé", "glaçon", "sable", "or", "plomb", "aluminium"):
    ok(not re.search(rf"(?<!\w){re.escape(deja)}(?!\w)", CORPS, re.I), f"situation d’un exercice d’un chapitre reprise : {deja}")
STATS_MIN = {"egalites": 57, "unites": 12}
ok(all(stats[k_] >= v_ for k_, v_ in STATS_MIN.items()), f"relations lues : {stats}")
print(f"{controles} contrôles ({stats['egalites']} égalités, {stats['arrondis']} arrondis, {stats['comparaisons']} comparaisons, "
      f"{stats['unites']} avec unités des deux côtés, {stats['symboles']} unités de grandeurs nommées, {stats['nommees']} relations entre grandeurs nommées, "
      f"{stats['puissances']} avec une puissance de 10 calculée), {len(erreurs)} erreur(s)")
for e_ in erreurs[:40]:
    print("  ✗", e_)
sys.exit(1 if erreurs else 0)
