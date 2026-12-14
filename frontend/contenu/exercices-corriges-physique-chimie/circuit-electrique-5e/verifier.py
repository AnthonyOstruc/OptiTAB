# -*- coding: utf-8 -*-
"""Vérification de la page « Le circuit électrique : exercices corrigés (5e) ».

    python -X utf8 contenu/exercices-corriges-physique-chimie/circuit-electrique-5e/verifier.py

1. Chaque circuit dessiné est résolu une seconde fois, sans le modèle de
   figures.py, par les lois de Kirchhoff en fractions exactes : fils et
   interrupteurs fermés sans résistance, lampes, moteur et résistance de même
   résistance, DEL idéale passante dans un seul sens, pile idéale. On en tire
   l'intensité et le sens du courant dans chaque élément : une lampe brille
   normalement si elle reçoit le courant d'une lampe seule, faiblement si elle
   en reçoit moins ; une pile dont les bornes sont reliées sans récepteur est
   en court-circuit. Les boucles, les nœuds et les branches sont recomptés.
2. Les données sont les mêmes dans les énoncés et dans figures.py ; chaque
   énoncé, chaque étape, chaque résultat et chaque erreur fréquente est
   réécrit à partir des seules données ; chaque réponse (éclat des lampes,
   appareils qui fonctionnent, sens du courant, nombre de boucles, de nœuds et
   de branches) est celle du calcul.
3. Les schémas sont fidèles : chaque élément est relu dans le dessin (symbole
   normalisé, place, sens, fils de raccord), la pile a son trait long et fin
   du côté +, les lampes sont colorées selon leur éclat calculé, la DEL n'est
   allumée que dans son sens passant, les flèches du courant sont posées sur
   des fils et dans le sens calculé, les nœuds sont marqués là où se
   rejoignent au moins trois fils, les boucles et les branches surlignées
   suivent les fils ; textes et descriptions des images exacts ; les images
   des énoncés ne donnent pas les réponses.
4. Référencement et forme de la page (3 exercices, « Synthèse » en dernier,
   pas de brevet avant la 3e), redirection des anciens chapitres, lien
   retour, contextes absents des pages voisines et des chapitres du site.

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

# Grandeurs nommées de la page et leur dimension : aucune (les exercices de 5e ne calculent pas)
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


# ---------------------------------------------------------------- Rappel du cours et conseils
import itertools  # noqa: E402

RAPPEL = boites(CORPS, "rappel")
ok(len(RAPPEL) == 1, "un seul rappel du cours")
pareil(RAPPEL[0] if RAPPEL else "", '- **Circuit** : un **générateur**, la pile, fournit le courant aux **récepteurs** (lampe, moteur, DEL, résistance), reliés par des fils de connexion. Le courant ne circule que si le circuit forme une **boucle fermée** ; un interrupteur ouvert coupe la boucle.\n- **Schéma normalisé** : chaque élément est remplacé par son symbole ; pour la pile, le **trait long et fin** est la borne $+$, le trait court et épais la borne $-$.\n- **Sens du courant** : à l’extérieur du générateur, le courant va de la borne $+$ vers la borne $-$.\n- **DEL** : elle ne laisse passer le courant que dans son **sens passant**, celui de la pointe du triangle ; dans l’autre sens, elle bloque le courant et reste éteinte. On la protège par une **résistance de protection** placée dans la même boucle.\n- **Série** : les récepteurs sont dans **une seule boucle** ; si l’un est dévissé ou grillé, tous s’arrêtent. Deux lampes identiques en série brillent **moins** qu’une lampe seule.\n- **Dérivation** : chaque récepteur a **sa propre boucle** avec le générateur ; si l’un est dévissé, les autres continuent de fonctionner. Deux lampes identiques en dérivation brillent **normalement**, comme une lampe seule.\n- **Nœud** : point où se rejoignent au moins trois fils. **Branche** : portion de circuit entre deux nœuds ; la **branche principale** contient le générateur.\n- **Court-circuit** : deux points reliés par un simple fil. Si les deux bornes de la pile sont reliées par des fils seuls, le courant devient **très intense** : la pile chauffe, c’est dangereux.', "rappel du cours")
CONSEIL = boites(CORPS, "conseil")
ok(len(CONSEIL) == 1, "un seul encadré de conseils")
pareil(CONSEIL[0] if CONSEIL else "", '- Les exercices vont du **schéma normalisé** à un **exercice de synthèse** : la lampe frontale de randonnée, les deux lampes d’une maquette de train, puis l’éclairage d’une cabane de potager, qui rassemble tout.\n- Cherchez chaque exercice **seul, au brouillon**, puis ouvrez la correction détaillée : elle donne la méthode, chaque étape, le résultat et l’erreur fréquente à éviter.\n- Pour savoir si un récepteur fonctionne, **suivez les fils avec le doigt** depuis la borne $+$ de la pile : le courant ne circule que dans une **boucle fermée** qui revient à la borne $-$.', "conseils de l’introduction")
for morceau in ("un **générateur**, la pile, fournit le courant aux **récepteurs**", "Le courant ne circule que si le circuit forme une **boucle fermée**",
                "un interrupteur ouvert coupe la boucle", "le **trait long et fin** est la borne $+$, le trait court et épais la borne $-$",
                "à l’extérieur du générateur, le courant va de la borne $+$ vers la borne $-$",
                "elle ne laisse passer le courant que dans son **sens passant**, celui de la pointe du triangle",
                "les récepteurs sont dans **une seule boucle** ; si l’un est dévissé ou grillé, tous s’arrêtent",
                "Deux lampes identiques en série brillent **moins** qu’une lampe seule", "chaque récepteur a **sa propre boucle** avec le générateur",
                "Deux lampes identiques en dérivation brillent **normalement**, comme une lampe seule",
                "point où se rejoignent au moins trois fils", "portion de circuit entre deux nœuds ; la **branche principale** contient le générateur",
                "deux points reliés par un simple fil", "le courant devient **très intense** : la pile chauffe, c’est dangereux"):
    ok(morceau in (RAPPEL[0] if RAPPEL else ""), f"rappel : « {morceau[:50]} »")
for morceau in ("**schéma normalisé**", "**exercice de synthèse**", "la méthode, chaque étape, le résultat et l’erreur fréquente",
                "**suivez les fils avec le doigt**", "**boucle fermée**"):
    ok(morceau in (CONSEIL[0] if CONSEIL else ""), f"conseils : « {morceau} »")
ok("brevet" not in TEXTE.lower(), "pas de brevet avant la 3e")

# ---------------------------------------------------------------- Circuits résolus par les lois de Kirchhoff, sans le modèle de figures.py
# Un élément : (sorte, départ, arrivée, nom). Pile : départ = borne −, arrivée = borne + ; DEL passante du départ vers l'arrivée.
# Unités : tension de la pile 1, résistance d'une lampe 1 (moteur et résistance de protection aussi) ; fils, fil nu et
# interrupteur fermé sans résistance ; interrupteur ouvert et lampe dévissée : aucun courant ; DEL idéale.
CONDUCTEURS = ("fil", "nu", "Kf")
RESISTANTS = ("L", "M", "R")
APPAREILS = ("L", "M", "R", "DEL")


def pt(p):
    return (F(str(round(p[0], 3))), F(str(round(p[1], 3))))


def gauss(A, b):
    """Solution exacte de A x = b (A carrée inversible, fractions)."""
    n = len(b)
    M = [list(A[i]) + [b[i]] for i in range(n)]
    for c in range(n):
        piv = next((r for r in range(c, n) if M[r][c] != 0), None)
        ok(piv is not None, "système des potentiels non inversible")
        if piv is None:
            return [F(0)] * n
        M[c], M[piv] = M[piv], M[c]
        for r in range(n):
            if r != c and M[r][c] != 0:
                f_ = M[r][c] / M[c][c]
                M[r] = [a - f_ * b_ for a, b_ in zip(M[r], M[c])]
    return [M[i][n] / M[i][i] for i in range(n)]


def resoudre(elems):
    """Intensité de chaque élément, comptée du départ vers l'arrivée ; None si la pile est en court-circuit."""
    parent = {}

    def rac_(a):
        parent.setdefault(a, a)
        while parent[a] != a:
            a = parent[a]
        return a

    for k, p, q, _ in elems:
        rac_(pt(p)), rac_(pt(q))
        if k in CONDUCTEURS:
            parent[rac_(pt(p))] = rac_(pt(q))
    piles = [i for i, e in enumerate(elems) if e[0] == "pile"]
    ok(len(piles) == 1, "une seule pile par circuit")
    ip = piles[0]
    moins, plus = rac_(pt(elems[ip][1])), rac_(pt(elems[ip][2]))
    if moins == plus:
        return None
    dels = [i for i, e in enumerate(elems) if e[0] == "DEL"]
    solutions = []
    for choix in itertools.product((False, True), repeat=len(dels)):
        passantes = {i for i, c_ in zip(dels, choix) if c_}
        br = [(i, rac_(pt(elems[i][1])), rac_(pt(elems[i][2]))) for i, e in enumerate(elems) if e[0] in RESISTANTS or i in passantes]
        # points reliés à une borne de la pile par des récepteurs : les seuls dont le potentiel est fixé
        lies, a_voir = {plus, moins}, [plus, moins]
        while a_voir:
            n_ = a_voir.pop()
            for _, a, b in br:
                for x_, y_ in ((a, b), (b, a)):
                    if x_ == n_ and y_ not in lies:
                        lies.add(y_)
                        a_voir.append(y_)
        inconnus = sorted(lies - {plus, moins})
        rang = {n_: j for j, n_ in enumerate(inconnus)}
        A = [[F(0)] * len(inconnus) for _ in inconnus]
        b = [F(0)] * len(inconnus)
        fixe = {plus: F(1), moins: F(0)}
        for _, a, b_ in br:
            for x_, y_ in ((a, b_), (b_, a)):
                if x_ in rang:
                    A[rang[x_]][rang[x_]] += 1
                    if y_ in rang:
                        A[rang[x_]][rang[y_]] -= 1
                    elif y_ in fixe:
                        b[rang[x_]] += fixe[y_]
        sol = gauss(A, b) if inconnus else []
        pot = dict(fixe)
        pot.update({n_: sol[j] for n_, j in rang.items()})
        I = {i: (pot[a] - pot[b_]) if a in pot and b_ in pot else F(0) for i, a, b_ in br}
        coherent = all(I[i] >= 0 for i in passantes)
        for i in dels:
            if i not in passantes:
                a, b_ = rac_(pt(elems[i][1])), rac_(pt(elems[i][2]))
                coherent &= not (a in pot and b_ in pot and pot[a] > pot[b_])
        if coherent:
            solutions.append(I)
    ok(len(solutions) >= 1 and all(s_ == solutions[0] for s_ in solutions), "circuit : une seule solution des lois de Kirchhoff")
    I = dict(solutions[0]) if solutions else {}
    for i, e in enumerate(elems):
        if e[0] not in CONDUCTEURS and e[0] != "pile":
            I.setdefault(i, F(0))
    # pile : le courant qu'elle fournit sort par la borne + ; fils : loi des nœuds sur chaque groupe de fils (un arbre)
    I[ip] = sum((v_ if rac_(pt(elems[i][1])) == plus else -v_) for i, v_ in I.items() if i != ip and elems[i][0] not in CONDUCTEURS
                and plus in (rac_(pt(elems[i][1])), rac_(pt(elems[i][2]))))
    entree = {}
    for i, v_ in I.items():
        entree[pt(elems[i][2])] = entree.get(pt(elems[i][2]), F(0)) + v_
        entree[pt(elems[i][1])] = entree.get(pt(elems[i][1]), F(0)) - v_
    fils = [i for i, e in enumerate(elems) if e[0] in CONDUCTEURS]
    groupes = {}
    for i in fils:
        groupes.setdefault(rac_(pt(elems[i][1])), []).append(i)
    for g_, membres in groupes.items():
        sommets = {pt(elems[i][1]) for i in membres} | {pt(elems[i][2]) for i in membres}
        ok(len(membres) == len(sommets) - 1, "fils : chaque groupe de fils forme un arbre")
        ok(sum(entree.get(s_, F(0)) for s_ in sommets) == 0, "loi des nœuds : le courant qui entre dans un groupe de fils en ressort")
        restants, feuilles = set(membres), True
        reste = {s_: entree.get(s_, F(0)) for s_ in sommets}
        while restants and feuilles:
            feuilles = False
            for i in sorted(restants):
                a, b_ = pt(elems[i][1]), pt(elems[i][2])
                deg = lambda s_: sum(1 for j in restants if s_ in (pt(elems[j][1]), pt(elems[j][2])))      # noqa: E731
                if deg(a) == 1:                      # bout libre a : tout ce qui y entre part par ce fil, de a vers b
                    I[i], reste[b_] = reste[a], reste[b_] + reste[a]
                elif deg(b_) == 1:
                    I[i], reste[a] = -reste[b_], reste[a] + reste[b_]
                else:
                    continue
                restants.discard(i)
                feuilles = True
                break
    return I


def boucles(elems):
    """Chemins simples de la borne + à la borne − (une boucle chacun), interrupteurs supposés fermés, sans passer par la pile."""
    ip = next(i for i, e in enumerate(elems) if e[0] == "pile")
    plus, moins = pt(elems[ip][2]), pt(elems[ip][1])
    res = []

    def suivre(n_, vus, chemin):
        if n_ == moins:
            res.append(list(chemin))
            return
        for i, (k, p, q, _) in enumerate(elems):
            if i == ip or k == "vide" or i in chemin:
                continue
            for a, b in ((pt(p), pt(q)), (pt(q), pt(p))):
                if a == n_ and b not in vus:
                    suivre(b, vus | {b}, chemin + [i])
    suivre(plus, {plus}, [])
    return res


def degres(elems):
    d_ = Counter()
    for _, p, q, _ in elems:
        d_[pt(p)] += 1
        d_[pt(q)] += 1
    return d_


def noeuds_de(elems):
    return sorted(s_ for s_, n_ in degres(elems).items() if n_ >= 3)


def branches_de(elems):
    """Branches : suites d'éléments d'un nœud à un autre (ensembles d'indices)."""
    nds = set(noeuds_de(elems))
    res = []
    for i0, (_, p0, q0, _) in enumerate(elems):
        if pt(p0) not in nds:
            continue
        chaine, bout, i = [i0], pt(q0), i0
        while bout not in nds:
            suiv = [j for j, (_, p, q, _) in enumerate(elems) if j != i and bout in (pt(p), pt(q))]
            ok(len(suiv) == 1, "branche : un fil qui ne mène nulle part")
            if len(suiv) != 1:
                break
            i = suiv[0]
            chaine.append(i)
            bout = pt(elems[i][2]) if pt(elems[i][1]) == bout else pt(elems[i][1])
        if set(chaine) not in res:
            res.append(set(chaine))
    for i0, (_, p0, q0, _) in enumerate(elems):
        if pt(q0) in nds and not any(i0 in b_ for b_ in res):
            chaine, bout, i = [i0], pt(p0), i0
            while bout not in nds:
                i = next(j for j, (_, p, q, _) in enumerate(elems) if j != i and bout in (pt(p), pt(q)))
                chaine.append(i)
                bout = pt(elems[i][2]) if pt(elems[i][1]) == bout else pt(elems[i][1])
            if set(chaine) not in res:
                res.append(set(chaine))
    return res


def coins_de(elems):
    """Points où deux fils seulement se rejoignent à angle droit."""
    res = 0
    for s_, n_ in degres(elems).items():
        if n_ != 2:
            continue
        dirs = []
        for _, p, q, _ in elems:
            if s_ in (pt(p), pt(q)):
                a, b = (pt(p), pt(q)) if pt(p) == s_ else (pt(q), pt(p))
                dirs.append((b[0] - a[0], b[1] - a[1]))
        res += dirs[0][0] * dirs[1][0] + dirs[0][1] * dirs[1][1] == 0
    return res


ECLAT = {F(1): "normal"}


def etat(elems, I, i):
    """État d'un appareil d'après son intensité : lampe éteinte, faible (moins que seule) ou normale (comme seule) ; autres en marche ou non."""
    k = elems[i][0]
    if I is None or I.get(i, F(0)) == 0:
        return "eteint"
    if k == "L":
        ok(0 < abs(I[i]) <= 1, "lampe : intensité au plus celle d’une lampe seule")
        return "normal" if abs(I[i]) == 1 else "faible"
    return "marche"


def nomme(elems, nom):
    return next((i for i, e in enumerate(elems) if e[3] == nom), None)


SPF = FIG.SCHEMAS_PAR_FIGURE
RES = {n_: [resoudre(e_) for e_ in schemas_] for n_, schemas_ in SPF.items()}

# ---------------------------------------------------------------- Exercice 1 : la lampe frontale
U1 = lire(1, r"une pile plate de \$" + NB + r"\$ V", "tension de la pile")
ok(U1 == F(FIG.TENSION_PILE.replace("{,}", ".")) == F(9, 2) and U1 == 3 * F(3, 2), "Ex1 : pile plate de 4,5 V, trois éléments de 1,5 V, comme dans figures.py")
F12, F13, F14 = (SPF[n_][0] for n_ in ("schema-normalise-de-la-lampe-frontale", "sens-du-courant-dans-la-lampe-frontale", "pile-remise-a-l-envers"))
I12, I13, I14 = (RES[n_][0] for n_ in ("schema-normalise-de-la-lampe-frontale", "sens-du-courant-dans-la-lampe-frontale", "pile-remise-a-l-envers"))
for e_, I_, quoi in ((F12, I12, "schéma normalisé"), (F13, I13, "sens du courant")):
    ok(I_ is not None and etat(e_, I_, nomme(e_, "DEL")) == etat(e_, I_, nomme(e_, "R")) == "marche", f"Ex1 : {quoi}, la DEL éclaire")
ok(I14 is not None and all(v_ == 0 for v_ in I14.values()), "Ex1 : pile à l’envers, aucun courant")
ok([e_[0] for e_ in F12] == [e_[0] for e_ in F13] and F14[1:] == F12[1:] and F14[0][1:3] == (F12[0][2], F12[0][1]),
   "Ex1 : la pile est seulement retournée à la question 4")


def ordre_depuis_plus(elems, I):
    """Appareils et interrupteurs rencontrés en suivant le courant depuis la borne +, avec le sens de traversée."""
    ip = next(i for i, e in enumerate(elems) if e[0] == "pile")
    n_, vus, res = pt(elems[ip][2]), set(), []
    while n_ != pt(elems[ip][1]):
        i = next((j for j, (k, p, q, _) in enumerate(elems) if j not in vus and j != ip and I.get(j, 0) != 0
                  and n_ == (pt(p) if I[j] > 0 else pt(q))), None)
        if i is None:
            break
        vus.add(i)
        if elems[i][0] not in ("fil", "nu"):
            res.append((elems[i][3], 1 if I[i] > 0 else -1))
        n_ = pt(elems[i][2]) if I[i] > 0 else pt(elems[i][1])
    return res


ORDRE1 = ordre_depuis_plus(F12, I12) if I12 else []
ok(ORDRE1 == [("K", 1), ("R", 1), ("DEL", 1)], f"Ex1 : depuis la borne +, l’interrupteur, la résistance puis la DEL dans son sens passant ({ORDRE1})")


def aire(elems, I):
    """Aire orientée balayée par le courant (négative : sens des aiguilles d'une montre)."""
    s_ = F(0)
    for i, v_ in I.items():
        if v_ != 0:
            (x1, y1), (x2, y2) = (pt(elems[i][1]), pt(elems[i][2])) if v_ > 0 else (pt(elems[i][2]), pt(elems[i][1]))
            s_ += x1 * y2 - x2 * y1
    return s_ / 2


ok(I13 is not None and aire(F13, I13) < 0, "Ex1 : le courant tourne dans le sens des aiguilles d’une montre")

# ---------------------------------------------------------------- Exercice 2 : les deux lampes de la maquette
A20, B20 = SPF["deux-montages-de-la-maquette"]
BA2, BB2 = len(boucles(A20)), len(boucles(B20))
ok((BA2, BB2) == (1, 2), f"Ex2 : boucles des montages A et B ({BA2}, {BB2})")
LA2 = sum(1 for i in boucles(A20)[0] if A20[i][0] == "L") if BA2 else 0
ok(all(sum(1 for i in b_ if B20[i][0] == "L") == 1 for b_ in boucles(B20)), "Ex2 : une lampe par boucle dans le montage B")
A22, B22 = SPF["eclat-des-lampes"]
IA22, IB22 = RES["eclat-des-lampes"]
ETA2 = [etat(A22, IA22, nomme(A22, n_)) for n_ in ("L1", "L2")]
ETB2 = [etat(B22, IB22, nomme(B22, n_)) for n_ in ("L1", "L2")]
ok(ETA2 == ["faible", "faible"] and ETB2 == ["normal", "normal"], f"Ex2 : éclat des lampes ({ETA2}, {ETB2})")
ok(IA22 and IA22[nomme(A22, "L1")] == IA22[nomme(A22, "L2")] == F(1, 2), "Ex2 : en série, la même intensité, moitié de celle d’une lampe seule")
A23, B23 = SPF["lampe-l1-devissee"]
IA23, IB23 = RES["lampe-l1-devissee"]
ok(A23[nomme(A23, "L1")][0] == B23[nomme(B23, "L1")][0] == "vide", "Ex2 : L1 dévissée dans les deux montages")
ETL2 = (etat(A23, IA23, nomme(A23, "L2")), etat(B23, IB23, nomme(B23, "L2")))
ok(ETL2 == ("eteint", "normal"), f"Ex2 : L2 quand L1 est dévissée ({ETL2})")
B24 = SPF["noeuds-et-branches-du-montage-b"][0]
N2, BR2, CO2 = len(noeuds_de(B24)), len(branches_de(B24)), coins_de(B24)
ok((N2, BR2, CO2) == (2, 3, 4) and (len(noeuds_de(B20)), len(branches_de(B20))) == (N2, BR2), f"Ex2 : nœuds, branches et coins du montage B ({N2}, {BR2}, {CO2})")
ok(len(noeuds_de(A20)) == 0 and len(boucles(B24)) == 2, "Ex2 : pas de nœud dans le montage A")

# ---------------------------------------------------------------- Exercice 3 : la cabane du potager
C3 = {n_: (SPF[n_][0], RES[n_][0]) for n_ in ("circuit-de-la-cabane", "k1-ferme-k2-ouvert", "k1-ouvert-k2-ferme", "sens-du-courant-dans-la-cabane",
                                              "court-circuit-de-la-pile")}


def lm(n_):
    e_, I_ = C3[n_]
    return etat(e_, I_, nomme(e_, "L")), etat(e_, I_, nomme(e_, "M"))


def interrupteurs(n_):
    e_ = C3[n_][0]
    return e_[nomme(e_, "K1")][0], e_[nomme(e_, "K2")][0]


ok([interrupteurs(n_) for n_ in C3] == [("K", "K"), ("Kf", "K"), ("K", "Kf"), ("Kf", "Kf"), ("Kf", "Kf")], "Ex3 : position des interrupteurs à chaque question")
ok(lm("circuit-de-la-cabane") == ("eteint", "eteint") and lm("k1-ferme-k2-ouvert") == ("normal", "eteint") and lm("k1-ouvert-k2-ferme") == ("eteint", "eteint")
   and lm("sens-du-courant-dans-la-cabane") == ("normal", "marche"), "Ex3 : appareils qui fonctionnent (questions 1 à 3)")
E33, I33 = C3["sens-du-courant-dans-la-cabane"]
ok(I33 is not None and I33[nomme(E33, "L")] > 0 > pt(E33[nomme(E33, "L")][2])[1] - pt(E33[nomme(E33, "L")][1])[1]
   and I33[nomme(E33, "M")] > 0 > pt(E33[nomme(E33, "M")][2])[1] - pt(E33[nomme(E33, "M")][1])[1], "Ex3 : le courant descend dans la lampe et dans le moteur")
ok(I33 is not None and I33[nomme(E33, "K1")] > 0 and pt(E33[nomme(E33, "K1")][2])[0] > pt(E33[nomme(E33, "K1")][1])[0], "Ex3 : le courant traverse K1 en s’éloignant de la pile")
E34, I34 = C3["court-circuit-de-la-pile"]
ok(I34 is None and resoudre([e_ for e_ in E34 if e_[0] != "nu"]) is not None, "Ex3 : le fil nu, et lui seul, met la pile en court-circuit")
NU3 = [e_ for e_ in E34 if e_[0] == "nu"]
ok(len(NU3) >= 1 and {pt(NU3[0][1]), pt(NU3[-1][2])} == {pt(E34[nomme(E34, "L")][1]), pt(E34[nomme(E34, "L")][2])},
   "Ex3 : le fil nu touche les deux bornes de la lampe")
ok(E34[:len(E34) - len(NU3)] == C3["sens-du-courant-dans-la-cabane"][0], "Ex3 : même circuit qu’à la question 3, avec le fil nu en plus")

# ---------------------------------------------------------------- Valeurs recalculées, écrites comme dans la page
V.update({
    "e1_u": fr(U1),
    "e2_bb": fr(BB2), "e2_ba": fr(BA2), "e2_la": fr(LA2), "e2_n": fr(N2), "e2_br": fr(BR2), "e2_coins": fr(CO2), "e2_tot": fr(N2 + CO2),
})
# ---------------------------------------------------------------- Textes des exercices, réécrits à partir des seules données
# (chaque «clé» est une valeur recalculée dans specifique_b.py)
pareil(contexte(1), T(r"""Pour une randonnée de nuit, on ouvre le boîtier d’une lampe frontale. Il contient une pile plate de $«e1_u»$ V, un interrupteur, une résistance de protection et une diode électroluminescente (DEL), reliés par des fils de connexion. Quand on ferme l’interrupteur, la DEL éclaire le chemin.

[IMAGE_1]"""), "Ex1 : énoncé")
pareil(posees(1), [T(r"""1. Parmi les éléments du circuit, lequel est le générateur ? Lesquels sont des récepteurs ?"""),
                   T(r"""2. Dessiner le schéma normalisé du circuit, interrupteur fermé."""),
                   T(r"""3. L’interrupteur est fermé et la DEL éclaire. Indiquer par des flèches le sens du courant dans le circuit."""),
                   T(r"""4. En changeant la pile, on la remet à l’envers. La DEL éclaire-t-elle encore ? Expliquer.""")], "Ex1 : questions")
pareil(etapes(1, 1), [T(r"""La pile est le seul élément qui fournit le courant : c’est le générateur."""),
                      T(r"""La DEL reçoit le courant et donne de la lumière. La résistance de protection reçoit aussi le courant et chauffe un peu : elle protège la DEL. Ce sont deux récepteurs."""),
                      T(r"""L’interrupteur ouvre ou ferme le circuit, et les fils de connexion relient les éléments : ce ne sont pas des récepteurs.""")], "Ex1 Q1 : étapes")
pareil(resultat(1, 1), T(r"""Le générateur est la pile de $«e1_u»$ V. Les récepteurs sont la DEL et la résistance de protection."""), "Ex1 Q1 : résultat")
pareil(erreur(1, 1), T(r"""Prendre l’interrupteur pour un récepteur parce qu’il fait partie du circuit. Il ne transforme pas le courant : il sert seulement à ouvrir ou à fermer la boucle."""), "Ex1 Q1 : erreur fréquente")
pareil(etapes(1, 2), [T(r"""La pile : un trait long et fin pour la borne $+$, un trait court et épais pour la borne $-$. L’interrupteur fermé : un trait entre deux points. La résistance : un rectangle. La DEL : un triangle et une barre, avec deux petites flèches pour la lumière émise."""),
                      T(r"""Dans la lampe frontale, la borne $+$ est reliée à l’interrupteur, puis à la résistance, puis à la DEL, qui revient à la borne $-$. La pointe du triangle de la DEL est tournée vers la borne $-$ : c’est son sens passant.""")], "Ex1 Q2 : étapes")
pareil(resultat(1, 2), T(r"""Le schéma forme une seule boucle : la pile, l’interrupteur fermé, la résistance de protection et la DEL, reliés par des fils droits. La pointe de la DEL est tournée vers la borne $-$ de la pile."""), "Ex1 Q2 : résultat")
pareil(erreur(1, 2), T(r"""Dessiner la DEL à l’envers, la pointe du triangle tournée vers la borne $+$ : sur ce schéma, elle serait dans le sens bloquant et resterait éteinte, alors que la lampe frontale éclaire."""), "Ex1 Q2 : erreur fréquente")
pareil(etapes(1, 3), [T(r"""Le courant sort par la borne $+$, en haut de la pile, et traverse l’interrupteur fermé."""),
                      T(r"""Il traverse ensuite la résistance de protection, puis la DEL dans son sens passant, et revient à la borne $-$ de la pile.""")], "Ex1 Q3 : étapes")
pareil(resultat(1, 3), T(r"""Sur le schéma, les flèches tournent dans le sens des aiguilles d’une montre : de la borne $+$ vers l’interrupteur, la résistance et la DEL, puis vers la borne $-$."""), "Ex1 Q3 : résultat")
pareil(erreur(1, 3), T(r"""Faire partir le courant de la borne $-$. Par convention, à l’extérieur de la pile, il va toujours de la borne $+$ vers la borne $-$ : les flèches et la pointe de la DEL vont dans le même sens."""), "Ex1 Q3 : erreur fréquente")
pareil(etapes(1, 4), [T(r"""La pile retournée a sa borne $+$ en bas : le courant partirait vers la DEL par le fil du bas et l’atteindrait du côté de la barre."""),
                      T(r"""La DEL ne laisse passer le courant que du triangle vers la barre. Ici, le courant arriverait par la barre : c’est le sens bloquant. Aucun courant ne circule dans la boucle, pas même dans la résistance.""")], "Ex1 Q4 : étapes")
pareil(resultat(1, 4), T(r"""Non : la DEL est dans le sens bloquant, aucun courant ne circule et elle reste éteinte. Il faut remettre la pile dans le bon sens."""), "Ex1 Q4 : résultat")
pareil(erreur(1, 4), T(r"""Penser que la DEL brille comme une lampe, quel que soit le sens de la pile. Une lampe brille dans les deux sens, mais une DEL ne laisse passer le courant que dans son sens passant."""), "Ex1 Q4 : erreur fréquente")
pareil(contexte(2), T(r"""Pour éclairer la gare d’une maquette de train, on dispose d’une pile, d’un interrupteur $K$ et de deux lampes identiques $L_1$ et $L_2$. Branchée seule sur cette pile, une de ces lampes brille normalement. On réalise les deux montages A et B ci-dessous, interrupteur ouvert.

[IMAGE_6]"""), "Ex2 : énoncé")
pareil(posees(2), [T(r"""1. Dans quel montage les lampes sont-elles en série ? en dérivation ? Justifier en comptant les boucles."""),
                   T(r"""2. On ferme l’interrupteur. Comment brillent les lampes de chaque montage, par rapport à une lampe seule ?"""),
                   T(r"""3. L’interrupteur restant fermé, on dévisse la lampe $L_1$. Que devient la lampe $L_2$ dans chaque montage ?"""),
                   T(r"""4. Combien le montage B compte-t-il de nœuds et de branches ?""")], "Ex2 : questions")
pareil(etapes(2, 1), [T(r"""En partant de la borne $+$, on traverse $K$, puis $L_1$, puis $L_2$, et on revient à la borne $-$ : il n’y a qu’un seul chemin, donc $«e2_ba»$ boucle."""),
                      T(r"""Après l’interrupteur, le courant peut passer soit par $L_1$, soit par $L_2$ : il y a $«e2_bb»$ chemins, donc $«e2_bb»$ boucles.""")], "Ex2 Q1 : étapes")
pareil(resultat(2, 1), T(r"""Dans le montage A, les lampes sont en série : il n’a qu’$«e2_ba»$ boucle. Dans le montage B, elles sont en dérivation : il a $«e2_bb»$ boucles, une pour chaque lampe."""), "Ex2 Q1 : résultat")
pareil(erreur(2, 1), T(r"""Croire que les lampes du montage A sont en dérivation parce qu’elles sont dessinées sur deux côtés différents du schéma. Seul compte le nombre de boucles : le montage A n’en a qu’une."""), "Ex2 Q1 : erreur fréquente")
pareil(etapes(2, 2), [T(r"""La boucle unique contient les $«e2_la»$ lampes : elles brillent faiblement, moins qu’une lampe seule, et toutes les deux de la même façon."""),
                      T(r"""Chaque lampe est seule dans sa boucle avec la pile : chacune brille normalement, comme une lampe seule.""")], "Ex2 Q2 : étapes")
pareil(resultat(2, 2), T(r"""Dans le montage A, les deux lampes brillent faiblement. Dans le montage B, les deux lampes brillent normalement."""), "Ex2 Q2 : résultat")
pareil(erreur(2, 2), T(r"""Penser qu’en série la lampe $L_2$ brille moins que $L_1$ parce que le courant l’atteint en second. Le courant ne s’use pas : deux lampes identiques en série ont le même éclat, faible pour les deux."""), "Ex2 Q2 : erreur fréquente")
pareil(etapes(2, 3), [T(r"""La boucle unique passe par $L_1$ : en la dévissant, on ouvre la seule boucle. Le courant ne circule plus nulle part."""),
                      T(r"""Seule la boucle de $L_1$ est ouverte. La boucle de $L_2$ reste fermée : le courant y circule toujours.""")], "Ex2 Q3 : étapes")
pareil(resultat(2, 3), T(r"""Dans le montage A, $L_2$ s’éteint. Dans le montage B, $L_2$ reste allumée et brille toujours normalement."""), "Ex2 Q3 : résultat")
pareil(erreur(2, 3), T(r"""Penser que, dans le montage B, $L_2$ brille plus fort une fois $L_1$ dévissée. Elle reste seule dans sa boucle avec la pile, comme avant : son éclat ne change pas."""), "Ex2 Q3 : erreur fréquente")
pareil(etapes(2, 4), [T(r"""En haut et en bas de $L_1$, trois fils se rejoignent : le montage B a $«e2_n»$ nœuds. Aux quatre coins, seuls deux fils se rejoignent : ce ne sont pas des nœuds."""),
                      T(r"""Entre les deux nœuds, on trouve trois chemins : la branche principale, qui contient la pile et l’interrupteur, la branche de $L_1$ et la branche de $L_2$.""")], "Ex2 Q4 : étapes")
pareil(resultat(2, 4), T(r"""Le montage B compte $«e2_n»$ nœuds et $«e2_br»$ branches : la branche principale et deux branches dérivées, une pour chaque lampe."""), "Ex2 Q4 : résultat")
pareil(erreur(2, 4), T(r"""Compter aussi les coins du schéma comme des nœuds, et en trouver $«e2_n» + «e2_coins» = «e2_tot»$. À un coin, seuls deux fils se rejoignent : le montage B n’a que $«e2_n»$ nœuds."""), "Ex2 Q4 : erreur fréquente")
pareil(contexte(3), T(r"""Dans la cabane d’un potager, une pile alimente une lampe $L$ et le moteur $M$ d’une petite pompe qui arrose les plantations. Le schéma du circuit est donné ci-dessous, interrupteurs $K_1$ et $K_2$ ouverts.

[IMAGE_11]"""), "Ex3 : énoncé")
pareil(posees(3), [T(r"""1. On ferme $K_1$ et on laisse $K_2$ ouvert. Quels appareils fonctionnent ?"""),
                   T(r"""2. On ouvre $K_1$ et on ferme $K_2$. Quels appareils fonctionnent ?"""),
                   T(r"""3. On ferme $K_1$ et $K_2$. Indiquer le sens du courant dans chaque branche du circuit."""),
                   T(r"""4. $K_1$ et $K_2$ sont fermés quand un fil de cuivre nu tombe et touche les deux bornes de la lampe. Que se passe-t-il ? Pourquoi est-ce dangereux ?""")], "Ex3 : questions")
pareil(etapes(3, 1), [T(r"""$K_1$ est fermé : la boucle formée par la pile, $K_1$ et la lampe est fermée. La lampe, seule dans sa boucle, brille normalement."""),
                      T(r"""La boucle du moteur passe par $K_2$, qui est ouvert : elle est coupée, le moteur ne tourne pas.""")], "Ex3 Q1 : étapes")
pareil(resultat(3, 1), T(r"""Seule la lampe fonctionne ; le moteur de la pompe reste arrêté."""), "Ex3 Q1 : résultat")
pareil(erreur(3, 1), T(r"""Croire que le moteur tourne parce que $K_1$, l’interrupteur général, est fermé. $K_2$ est dans la branche du moteur : ouvert, il coupe cette branche, et seulement elle."""), "Ex3 Q1 : erreur fréquente")
pareil(etapes(3, 2), [T(r"""$K_1$ est dans la branche principale : ouvert, il coupe toutes les boucles, car chacune passe par la pile et par $K_1$."""),
                      T(r"""Fermer $K_2$ ne suffit pas : la boucle du moteur reste coupée par $K_1$.""")], "Ex3 Q2 : étapes")
pareil(resultat(3, 2), T(r"""Aucun appareil ne fonctionne : la lampe est éteinte et le moteur arrêté."""), "Ex3 Q2 : résultat")
pareil(erreur(3, 2), T(r"""Penser que le moteur tourne puisque son interrupteur $K_2$ est fermé. Sa boucle passe aussi par $K_1$ : avec $K_1$ ouvert, aucun courant ne circule."""), "Ex3 Q2 : erreur fréquente")
pareil(etapes(3, 3), [T(r"""Le courant sort par la borne $+$, en haut de la pile, traverse $K_1$ et arrive au nœud du haut ; il revient à la borne $-$ par le fil du bas."""),
                      T(r"""Au nœud du haut, le courant se partage : une partie descend dans la lampe, l’autre traverse $K_2$ et le moteur en descendant aussi. Les deux parties se rejoignent au nœud du bas.""")], "Ex3 Q3 : étapes")
pareil(resultat(3, 3), T(r"""Dans la branche principale, le courant va de la borne $+$ vers $K_1$, puis revient à la borne $-$ par le fil du bas. Dans les deux branches dérivées, il descend du nœud du haut vers le nœud du bas, dans la lampe comme dans le moteur."""), "Ex3 Q3 : résultat")
pareil(erreur(3, 3), T(r"""Dessiner le courant qui remonte dans une des branches dérivées. Les deux branches partent du même nœud, relié à la borne $+$ par $K_1$ : le courant descend dans les deux."""), "Ex3 Q3 : erreur fréquente")
pareil(etapes(3, 4), [T(r"""Le cuivre est un conducteur. Les bornes de la lampe sont reliées aux deux nœuds : l’un est relié à la borne $+$ par $K_1$ fermé, l’autre à la borne $-$. Le fil nu relie donc les deux bornes de la pile par des fils seuls : la pile est en court-circuit."""),
                      T(r"""Le courant passe par le fil nu plutôt que par la lampe et par le moteur, qui s’arrêtent. Ce courant devient très intense : les fils et la pile chauffent, la pile s’use très vite et peut brûler.""")], "Ex3 Q4 : étapes")
pareil(resultat(3, 4), T(r"""La lampe s’éteint et le moteur s’arrête : la pile est en court-circuit. C’est dangereux, car le courant très intense fait chauffer les fils et la pile, au risque de provoquer un incendie : il faut ouvrir $K_1$ aussitôt. Les fils gainés de plastique, un isolant, évitent ce danger."""), "Ex3 Q4 : résultat")
pareil(erreur(3, 4), T(r"""Penser que seule la lampe est court-circuitée et que le moteur continue de tourner. Le fil nu relie les deux nœuds, donc aussi les bornes du moteur et celles de la pile : tout s’arrête."""), "Ex3 Q4 : erreur fréquente")
# ---------------------------------------------------------------- Méthodes, titres et questions : figés
METHODES = [
    'Le générateur fournit le courant au circuit ; un récepteur reçoit ce courant et le transforme en lumière, en chaleur ou en mouvement. L’interrupteur et les fils ne sont ni l’un ni l’autre : ils ouvrent ou ferment le chemin du courant.',
    'On remplace chaque élément par son symbole normalisé, dans l’ordre où il est branché, et on trace les fils en traits droits avec des angles droits.',
    'À l’extérieur du générateur, le courant va de la borne $+$ vers la borne $-$. On pose une première flèche sur le fil qui part de la borne $+$, puis on continue dans le même sens tout autour de la boucle.',
    'On cherche dans quel sens le courant traverserait la DEL, puis on compare ce sens au sens passant de la DEL, celui de la pointe du triangle.',
    'On part de la borne $+$ de la pile et on suit les fils jusqu’à la borne $-$, en comptant les chemins possibles : chacun forme une boucle. Une seule boucle : montage en série ; plusieurs boucles : montage en dérivation.',
    'On compte les lampes dans la boucle de chaque lampe : une lampe seule dans sa boucle a un éclat normal ; plusieurs lampes en série dans la même boucle ont un éclat faible.',
    'Une lampe dévissée ouvre sa boucle. On regarde si la lampe $L_2$ est encore dans une boucle fermée avec la pile.',
    'Un nœud est un point où se rejoignent au moins trois fils. Une branche est une portion de circuit comprise entre deux nœuds.',
    'Pour chaque appareil, on cherche une boucle fermée qui part de la borne $+$, le traverse et revient à la borne $-$ sans passer par un interrupteur ouvert.',
    'Un interrupteur placé dans la branche principale, avec la pile, commande tous les appareils ; un interrupteur placé dans une branche dérivée ne commande que cette branche.',
    'À l’extérieur de la pile, le courant va de la borne $+$ vers la borne $-$. On suit chaque boucle à partir de la borne $+$ et on pose les flèches dans ce sens.',
    'Un élément est court-circuité quand ses deux bornes sont reliées par un simple fil. On regarde quels points du circuit le fil nu relie vraiment.',
]
TITRES_ETAPES = [
    'Trouver le générateur',
    'Trouver les récepteurs',
    'Le rôle de l’interrupteur et des fils',
    'Placer les symboles',
    'Respecter l’ordre et le sens de la DEL',
    'Partir de la borne +',
    'Faire le tour de la boucle',
    'Le nouveau sens du courant',
    'Comparer au sens passant',
    'Le montage A',
    'Le montage B',
    'Le montage A',
    'Le montage B',
    'Le montage A',
    'Le montage B',
    'Les nœuds',
    'Les branches',
    'La lampe',
    'Le moteur',
    'Le rôle de K1',
    'Le rôle de K2',
    'La branche principale',
    'Les deux branches dérivées',
    'Ce que relie le fil nu',
    'Les conséquences',
]
QUESTIONS_POSEES = [
    '1. Parmi les éléments du circuit, lequel est le générateur ? Lesquels sont des récepteurs ?',
    '2. Dessiner le schéma normalisé du circuit, interrupteur fermé.',
    '3. L’interrupteur est fermé et la DEL éclaire. Indiquer par des flèches le sens du courant dans le circuit.',
    '4. En changeant la pile, on la remet à l’envers. La DEL éclaire-t-elle encore ? Expliquer.',
    '1. Dans quel montage les lampes sont-elles en série ? en dérivation ? Justifier en comptant les boucles.',
    '2. On ferme l’interrupteur. Comment brillent les lampes de chaque montage, par rapport à une lampe seule ?',
    '3. L’interrupteur restant fermé, on dévisse la lampe $L_1$. Que devient la lampe $L_2$ dans chaque montage ?',
    '4. Combien le montage B compte-t-il de nœuds et de branches ?',
    '1. On ferme $K_1$ et on laisse $K_2$ ouvert. Quels appareils fonctionnent ?',
    '2. On ouvre $K_1$ et on ferme $K_2$. Quels appareils fonctionnent ?',
    '3. On ferme $K_1$ et $K_2$. Indiquer le sens du courant dans chaque branche du circuit.',
    '4. $K_1$ et $K_2$ sont fermés quand un fil de cuivre nu tombe et touche les deux bornes de la lampe. Que se passe-t-il ? Pourquoi est-ce dangereux ?',
]
TITRES_QUESTIONS = [
    'Le générateur et les récepteurs',
    'Le schéma normalisé',
    'Le sens du courant',
    'La pile à l’envers',
    'Série ou dérivation',
    'L’éclat des lampes',
    'La lampe dévissée',
    'Les nœuds et les branches',
    'K1 fermé, K2 ouvert',
    'K1 ouvert, K2 fermé',
    'Le sens du courant',
    'Le fil nu',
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
# les méthodes citent les bonnes lois
for i_, morceau in ((0, "Le générateur fournit le courant au circuit"), (0, "L’interrupteur et les fils ne sont ni l’un ni l’autre"),
                    (1, "On remplace chaque élément par son symbole normalisé"), (2, "À l’extérieur du générateur, le courant va de la borne $+$ vers la borne $-$"),
                    (3, "on compare ce sens au sens passant de la DEL, celui de la pointe du triangle"),
                    (4, "Une seule boucle : montage en série ; plusieurs boucles : montage en dérivation"),
                    (5, "une lampe seule dans sa boucle a un éclat normal ; plusieurs lampes en série dans la même boucle ont un éclat faible"),
                    (6, "Une lampe dévissée ouvre sa boucle"), (7, "Un nœud est un point où se rejoignent au moins trois fils"),
                    (7, "Une branche est une portion de circuit comprise entre deux nœuds"), (8, "sans passer par un interrupteur ouvert"),
                    (9, "Un interrupteur placé dans la branche principale, avec la pile, commande tous les appareils"),
                    (10, "À l’extérieur de la pile, le courant va de la borne $+$ vers la borne $-$"),
                    (11, "Un élément est court-circuité quand ses deux bornes sont reliées par un simple fil")):
    ok(morceau in (METHODES[i_] if len(METHODES) > i_ else ""), f"méthode {i_ + 1} : « {morceau[:40]} »")
ok(TITRES_ETAPES[:2] == ["Trouver le générateur", "Trouver les récepteurs"] and "Respecter l’ordre et le sens de la DEL" in TITRES_ETAPES
   and "Comparer au sens passant" in TITRES_ETAPES and TITRES_ETAPES[-2:] == ["Ce que relie le fil nu", "Les conséquences"], "titres des étapes")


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
    1: [(U1, "V"), (U1, None)],
    2: [(BA2, None), (BB2, None), (LA2, None), (N2, None), (BR2, None), (CO2, None), (N2 + CO2, None)],
    3: [],
}


def inventaire(zone, liste, ou):
    si_ok, nus_ok = permis(liste)
    zone = re.sub(r"^\*[^*\n]+\*$", " ", zone, flags=re.M)                        # ligne de thème (relue plus loin)
    zone = re.sub(r"^(?:\d+\. |#### Question \d+ :)", " ", zone, flags=re.M)     # numéros des questions (relus plus loin)
    zone = re.sub(r"\[IMAGE_\d+\]|\{Collège\}", " ", zone)
    zone = re.sub(r"[LK]_\d", "X", zone)                                          # noms des lampes et des interrupteurs
    zone = re.sub(r"\b[LK]\d\b", "X", zone)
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


LUS_MIN = {1: 2, 2: 10, 3: 0}
for k in sorted(EN):
    lus_ = inventaire(EN[k] + CO[k], NOMBRES[k], f"Ex{k}")
    ok(lus_ >= LUS_MIN[k], f"Ex{k} : {lus_} nombres relus")
# noms des éléments : K, L1, L2 dans l'exercice 2 ; K1, K2, L, M dans l'exercice 3 ; chacun nommé dans l'énoncé
ok(set(re.findall(r"\$([A-Z](?:_\d)?)\$", EN[2] + CO[2])) == {"K", "L_1", "L_2"}, "Ex2 : noms des éléments")
ok(set(re.findall(r"\$([A-Z](?:_\d)?)\$", EN[3] + CO[3])) == {"K_1", "K_2", "L", "M"}, "Ex3 : noms des éléments")
ok(not re.findall(r"\$[A-Z](?:_\d)?\$", EN[1] + CO[1]), "Ex1 : pas de nom d’élément")
for k_, noms_ in ((2, ("K", "L_1", "L_2")), (3, ("K_1", "K_2", "L", "M"))):
    for n_ in noms_:
        ok(f"${n_}$" in contexte(k_), f"Ex{k_} : {n_} nommé dans l’énoncé")
# classes citées : la 5e seulement (sauf le paragraphe des liens, qui annonce la suite en 4e et en 3e)
CLASSES = r"\b(CP|CE1|CE2|CM1|CM2|Sixième|6e|Cinquième|5e|Quatrième|4e|Troisième|3e|Seconde|2de|Première|1re|Terminale|Tle)\b"
for champ in ("titre", "titreSeo", "titreCourt", "description", "chapo", "resume", "theme"):
    classes = re.findall(CLASSES, INFO[champ])
    ok(set(classes) <= {"5e"}, f"{champ} : classes citées {classes}")
ok("5e" in INFO["titre"] and "5e" in INFO["titreSeo"] and INFO["theme"].startswith("5e · "), "la 5e dans le titre, le titre Google et le thème")
LIENS = ("Le [formulaire de l’électricité](/ressources-gratuites/physique-chimie/lois-de-l-electricite/) rassemble les symboles et les lois des circuits, "
         "les [exercices corrigés sur la loi d’Ohm](/ressources-gratuites/exercices-corriges-physique-chimie/loi-d-ohm-4e/) prolongent ce travail en 4e "
         "avec la tension et l’intensité, et les [exercices sur la puissance et l’énergie électrique]"
         "(/ressources-gratuites/exercices-corriges-physique-chimie/puissance-et-energie-electrique-3e/) le poursuivent en 3e.")
ok(LIENS in CORPS, "paragraphe des liens : texte des liens")
ok(not re.findall(CLASSES, CORPS.replace(LIENS, "")), "classes citées dans la page")
# ce que les liens annoncent : symboles des circuits ; tension et intensité en 4e ; puissance et énergie en 3e
PAGE_ = lambda s_: (FRONT / "contenu" / s_ / "formulaire.md").read_text(encoding="utf-8")     # noqa: E731
LE_, OH_, PU_ = (PAGE_(s_) for s_ in ("physique-chimie/lois-de-l-electricite", "exercices-corriges-physique-chimie/loi-d-ohm-4e",
                                      "exercices-corriges-physique-chimie/puissance-et-energie-electrique-3e"))
ok("symbole" in LE_.lower() and "dérivation" in LE_ and '"section": "4e"' in OH_ and "intensité" in OH_ and "tension" in OH_
   and '"section": "3e"' in PU_ and "$P = U \\times I$" in PU_, "liens : contenu et classe des pages liées")
# physique : ce que disent les corrigés
for morceau, ou_ in (("La pile est le seul élément qui fournit le courant : c’est le générateur", CO[1]),
                     ("La pointe du triangle de la DEL est tournée vers la borne $-$ : c’est son sens passant", CO[1]),
                     ("La DEL ne laisse passer le courant que du triangle vers la barre", CO[1]),
                     ("Une lampe brille dans les deux sens, mais une DEL ne laisse passer le courant que dans son sens passant", CO[1]),
                     ("Le courant ne s’use pas", CO[2]), ("Seul compte le nombre de boucles", CO[2]),
                     ("À un coin, seuls deux fils se rejoignent", CO[2]), ("Le cuivre est un conducteur", CO[3]),
                     ("la pile est en court-circuit", CO[3]), ("Les fils gainés de plastique, un isolant, évitent ce danger", CO[3]),
                     ("il faut ouvrir $K_1$ aussitôt", CO[3]), ("Au nœud du haut, le courant se partage", CO[3])):
    ok(morceau in ou_, f"physique des corrigés : « {morceau} »")

# ---------------------------------------------------------------- Réponses : celles du calcul
ADV = {"faible": "faiblement", "normal": "normalement"}
ok(f"Dans le montage A, les deux lampes brillent {ADV.get(ETA2[0], '?')}. Dans le montage B, les deux lampes brillent {ADV.get(ETB2[0], '?')}."
   == resultat(2, 2) and ETA2[0] == ETA2[1] and ETB2[0] == ETB2[1], "Ex2 Q2 : éclat écrit ≠ éclat calculé")
ok(f"elles brillent {ADV.get(ETA2[0], '?')}, moins qu’une lampe seule, et toutes les deux de la même façon" in CO[2]
   and f"chacune brille {ADV.get(ETB2[0], '?')}, comme une lampe seule" in CO[2], "Ex2 Q2 : étapes ≠ éclat calculé")
DEV = {"eteint": "$L_2$ s’éteint", "normal": "$L_2$ reste allumée et brille toujours normalement"}
ok(resultat(2, 3) == f"Dans le montage A, {DEV.get(ETL2[0], '?')}. Dans le montage B, {DEV.get(ETL2[1], '?')}.", "Ex2 Q3 : résultat ≠ calcul")
SERIE = {1: "en série", 2: "en dérivation"}
ok(resultat(2, 1).startswith(f"Dans le montage A, les lampes sont {SERIE.get(BA2)}") and f"Dans le montage B, elles sont {SERIE.get(BB2)}" in resultat(2, 1),
   "Ex2 Q1 : série ou dérivation ≠ nombre de boucles calculé")
FONC = {("normal", "eteint"): "Seule la lampe fonctionne ; le moteur de la pompe reste arrêté.",
        ("eteint", "eteint"): "Aucun appareil ne fonctionne : la lampe est éteinte et le moteur arrêté."}
ok(resultat(3, 1) == FONC.get(lm("k1-ferme-k2-ouvert")) and resultat(3, 2) == FONC.get(lm("k1-ouvert-k2-ferme")), "Ex3 Q1 et Q2 : appareils qui fonctionnent ≠ calcul")
ok("La lampe, seule dans sa boucle, brille normalement" in CO[3] and lm("k1-ferme-k2-ouvert")[0] == "normal", "Ex3 Q1 : éclat de la lampe")
ok(resultat(3, 4).startswith("La lampe s’éteint et le moteur s’arrête : la pile est en court-circuit") and I34 is None
   and lm("court-circuit-de-la-pile") == ("eteint", "eteint"), "Ex3 Q4 : court-circuit")
ok("il descend du nœud du haut vers le nœud du bas, dans la lampe comme dans le moteur" in resultat(3, 3), "Ex3 Q3 : sens du courant dans les branches")
ok("aucun courant ne circule" in resultat(1, 4) and I14 is not None and not any(I14.values()), "Ex1 Q4 : aucun courant")
ok("les flèches tournent dans le sens des aiguilles d’une montre" in resultat(1, 3) and aire(F13, I13) < 0, "Ex1 Q3 : sens de rotation du courant")
ok(resultat(1, 1) == f"Le générateur est la pile de ${V['e1_u']}$ V. Les récepteurs sont la DEL et la résistance de protection."
   and [k_ for k_, *_ in F12 if k_ in APPAREILS] == ["R", "DEL"], "Ex1 Q1 : générateur et récepteurs")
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
    'lampe-frontale-ouverte': ['$4{,}5$ V', '$+$', '$-$', 'interrupteur', 'résistance de protection', 'pile de $4{,}5$ V', 'fils de connexion',
                               'DEL'],
    'generateur-et-recepteurs': ['$4{,}5$ V', '$+$', '$-$', 'interrupteur', 'récepteur : la résistance', 'générateur : la pile', 'fils de connexion',
                                 'récepteur : la DEL'],
    'schema-normalise-de-la-lampe-frontale': ['$+$', '$-$', 'pile', 'interrupteur fermé', 'résistance', 'DEL', 'de protection'],
    'sens-du-courant-dans-la-lampe-frontale': ['$+$', '$-$', 'pile', 'interrupteur fermé', 'résistance', 'DEL', 'de protection',
                                               'le courant va de la borne $+$ vers la borne $-$', 'à l’extérieur de la pile'],
    'pile-remise-a-l-envers': ['$+$', '$-$', 'pile', 'interrupteur fermé', 'résistance', 'DEL', 'de protection',
                               'DEL dans le sens bloquant : pas de courant,', 'la DEL reste éteinte'],
    'deux-montages-de-la-maquette': ['$+$', '$-$', '$+$', '$-$', '$K$', '$L_1$', '$L_2$', '$K$', '$L_1$', '$L_2$', 'montage A', 'montage B'],
    'boucles-des-deux-montages': ['$+$', '$-$', '$+$', '$-$', '$K$', '$L_1$', '$L_2$', '$K$', '$L_1$', '$L_2$', 'montage A : $1$ boucle',
                                  'montage B : $2$ boucles', 'en série', 'en dérivation'],
    'eclat-des-lampes': ['$+$', '$-$', '$+$', '$-$', '$K$', '$L_1$', '$L_2$', '$K$', '$L_1$', '$L_2$', 'montage A', 'montage B', 'éclat faible',
                         'éclat normal', 'éclat normal, comme une lampe seule', 'éclat faible'],
    'lampe-l1-devissee': ['$+$', '$-$', '$+$', '$-$', '$K$', '$L_2$', '$K$', '$L_2$', 'montage A', 'montage B', '$L_2$ s’éteint',
                          '$L_2$ reste allumée', '$L_1$', 'dévissée', '$L_1$', 'dévissée'],
    'noeuds-et-branches-du-montage-b': ['$+$', '$-$', '$K$', '$L_1$', '$L_2$', 'nœud', 'nœud', 'branche', 'principale', 'branche', 'de $L_1$',
                                        'branche', 'de $L_2$', '$2$ nœuds et $3$ branches'],
    'circuit-de-la-cabane': ['$+$', '$-$', 'M', '$K_1$', '$L$', '$K_2$'],
    'k1-ferme-k2-ouvert': ['$+$', '$-$', 'M', '$K_1$', '$L$', '$K_2$', '$L$ : allumée', '$M$ : arrêté'],
    'k1-ouvert-k2-ferme': ['$+$', '$-$', 'M', '$K_1$', '$L$', '$K_2$', '$L$ : éteinte', '$M$ : arrêté'],
    'sens-du-courant-dans-la-cabane': ['$+$', '$-$', 'M', '$K_1$', '$L$', '$K_2$', 'courant dans les trois branches'],
    'court-circuit-de-la-pile': ['$+$', '$-$', 'M', '$K_1$', '$L$', '$K_2$', 'fil nu', 'court-circuit de la pile : courant très intense,',
                                 'la pile chauffe ; $L$ et $M$ s’arrêtent'],
    'carte-exercices-circuit-electrique': ['Le circuit électrique', 'Exercices corrigés · 5e', 'La lampe frontale', 'Les deux lampes de la maquette',
                                           'Synthèse : la cabane du potager', '$+$', '$-$'],
}
ok(list(TEXTES) == noms_fig, "figures : liste ou ordre ≠ TEXTES")
for nom, attendus in TEXTES.items():
    ok(textes(code.get(nom, "")) == attendus, f"{nom} : textes du schéma ≠ attendus ({textes(code.get(nom, ''))[:4]}…)")
NFIG = 16
CODE = [code.get(n_, "") for n_ in noms_fig] + [""] * (NFIG - len(noms_fig))
NOM = noms_fig + [""] * (NFIG - len(noms_fig))
ok(len(noms_fig) == NFIG, f"{NFIG} figures")
COURANT, GEN, REC, GRIS = "cCourant", "cGen", "cRec", "otMuted"
FOND = {"eteint": "white", "faible": "yellow!18", "normal": "yellow!45"}
RAYON = {"faible": 0.40, "normal": 0.50}


def couleur(n_):
    m_ = re.search(r"text=([^,\]]+)", n_[0])
    return m_.group(1) if m_ else ""


# ---------------------------------------------------------------- Lecture d'un schéma dessiné : éléments, états, nœuds, flèches, surlignages
SCOPE = re.compile(r"^\\begin\{scope\}\[shift=\{" + PT + r"\}, rotate=" + NBX + r"\]\n(.*?)\n\\end\{scope\}$", re.S | re.M)


def sorte(corps_):
    """Sorte d'un symbole, d'après son dessin, et ses points d'attache (abscisses locales du côté départ et du côté arrivée)."""
    if "line width=2.6pt" in corps_:
        fin_ = re.findall(r"\\draw\[otInk, line width=0\.9pt\] " + PT + " -- " + PT + ";", corps_)
        epais = re.findall(r"\\draw\[otInk, line width=2\.6pt\] " + PT + " -- " + PT + ";", corps_)
        ok(len(fin_) == len(epais) == 1, "pile : un trait fin et un trait épais")
        if len(fin_) == len(epais) == 1:
            xf, xe = float(fin_[0][0]), float(epais[0][0])
            lf, le = abs(float(fin_[0][3]) - float(fin_[0][1])), abs(float(epais[0][3]) - float(epais[0][1]))
            ok(fin_[0][0] == fin_[0][2] and epais[0][0] == epais[0][2] and lf > le and xf > 0 > xe,
               "pile : trait long et fin (borne +) du côté de l’arrivée, trait court et épais (borne −) du côté du départ")
            return "pile", abs(xe), abs(xf)
        return "pile", 0.08, 0.08
    if "rectangle" in corps_:
        r_ = rectangles(corps_)
        ok(len(r_) == 1 and proche(-r_[0][1], r_[0][3]) and proche(-r_[0][2], r_[0][4]), "résistance : un rectangle centré")
        return "R", -r_[0][1], r_[0][3]
    if "-- cycle" in corps_:
        tri = re.findall(r"\\draw\[fil, fill=white, line join=round\] " + PT + " -- " + PT + " -- " + PT + " -- cycle;", corps_)
        ok(len(tri) == 1, "DEL : un triangle")
        if tri:
            (xa, ya), (xb, yb), (xc, yc) = [(float(tri[0][j]), float(tri[0][j + 1])) for j in (0, 2, 4)]
            barre = [s_ for s_ in segments(corps_) if s_[0] == "fil" and proche(s_[1], xc) and proche(s_[3], xc)]
            ok(proche(xa, xb) and proche(ya, -yb) and proche(yc, 0) and xc > xa and len(barre) == 1,
               "DEL : la pointe du triangle, contre la barre, est du côté de l’arrivée (sens passant du départ vers l’arrivée)")
            return "DEL", -xa, xc
        return "DEL", 0.18, 0.14
    c_ = cercles(corps_)
    if any(proche(r_, 0.06) for *_, r_ in c_):
        ok(sorted((x_, r_) for _, x_, _, r_ in c_) == [(-0.3, 0.06), (0.3, 0.06)], "lampe dévissée : deux bornes vides")
        return "vide", 0.3, 0.3
    if any(proche(r_, 0.25) for *_, r_ in c_):
        ok("(-0.177,-0.177) -- (0.177,0.177) (-0.177,0.177) -- (0.177,-0.177)" in corps_, "lampe : la croix dans le cercle")
        return "L", 0.25, 0.25
    if any(proche(r_, 0.3) for *_, r_ in c_):
        ok("{M};" in corps_, "moteur : la lettre M dans le cercle")
        return "M", 0.3, 0.3
    if "(-0.3,0) -- (0.3,0)" in corps_:
        ok(sorted(x_ for _, x_, _, _ in c_) == [-0.3, 0.3] and all(o_ == "otInk" for o_, *_ in c_), "interrupteur fermé : deux contacts pleins")
        return "Kf", 0.3, 0.3
    if re.search(r"\(-0\.3,0\) -- \(0\.22,-?0\.30\)", corps_):
        ok(sorted((o_, x_) for o_, x_, _, _ in c_) == [("fil, fill=white", 0.3), ("otInk", -0.3)], "interrupteur ouvert : levier et contact libre")
        return "K", 0.3, 0.3
    ok(False, f"symbole inconnu : {corps_[:60]}")
    return "?", 0.3, 0.3


def etat_dessine(k, corps_):
    if k == "L":
        fond = re.findall(r"\\draw\[fil, fill=([^\]]+)\] \(0,0\) circle \(0\.25\);", corps_)
        rayons = [s_ for s_ in segments(corps_) if s_[0].startswith("otOrange,")]
        e_ = next((e for e, f_ in FOND.items() if fond == [f_]), "?")
        lg = {round(math.hypot(s_[3], s_[4]), 2) for s_ in rayons}
        ok((e_ == "eteint" and not rayons) or (e_ in RAYON and len(rayons) == 4 and lg == {RAYON[e_]}), "lampe : rayons et fond accordés")
        return e_
    if k == "M":
        return "marche" if re.search(r"arc\[start angle", corps_) else "eteint"
    if k == "DEL":
        return "marche" if "\\fill[yellow!50]" in corps_ else "eteint"
    return None


def autre_bout(s_, att):
    o_, p, q = s_
    if proche(q[0], att[0]) and proche(q[1], att[1]):
        return p
    if proche(p[0], att[0]) and proche(p[1], att[1]):
        return q
    return None


def lire_schemas(c_):
    """Éléments du dessin (sorte, départ, arrivée), états dessinés, nœuds marqués."""
    hors = SCOPE.sub("", c_)                     # dessin hors des symboles (coordonnées de la figure)
    segs = [(o_, (a, b), (c, d)) for o_, a, b, c, d in segments(hors) if o_ in ("fil", "filnu")]
    pris, elems, etats_ = set(), [], []
    for m_ in SCOPE.finditer(c_):
        cx, cy, ang, corps_ = float(m_.group(1)), float(m_.group(2)), float(m_.group(3)), m_.group(4)
        k, h1, h2 = sorte(corps_)
        ok(ang % 90 == 0, "symbole : horizontal ou vertical")
        ux, uy = round(math.cos(math.radians(ang)), 6), round(math.sin(math.radians(ang)), 6)
        a1, a2 = (cx - ux * h1, cy - uy * h1), (cx + ux * h2, cy + uy * h2)
        bouts = []
        for att, sgn in ((a1, -1), (a2, +1)):
            # fil de raccord : il part du point d'attache et s'éloigne du symbole, dans l'axe de l'élément
            cand = [j for j, s_ in enumerate(segs) if s_[0] == "fil" and j not in pris and autre_bout(s_, att) is not None
                    and proche(((autre_bout(s_, att)[0] - att[0]) * uy - (autre_bout(s_, att)[1] - att[1]) * ux), 0)
                    and ((autre_bout(s_, att)[0] - att[0]) * ux + (autre_bout(s_, att)[1] - att[1]) * uy) * sgn > 0]
            ok(len(cand) == 1, f"{k} : un fil de raccord de chaque côté du symbole")
            if cand:
                pris.add(cand[0])
                bouts.append(autre_bout(segs[cand[0]], att))
            else:
                bouts.append(att)
        elems.append((k, bouts[0], bouts[1], ""))
        etats_.append(etat_dessine(k, corps_))
    for j, (o_, p, q) in enumerate(segs):
        if j not in pris:
            elems.append(("fil" if o_ == "fil" else "nu", p, q, ""))
            etats_.append(None)
    points = sorted((F(str(x_)), F(str(y_))) for o_, x_, y_, r_ in cercles(hors) if o_ == "otInk" and proche(r_, 0.07))
    return elems, etats_, points


def composantes(elems):
    """Circuits séparés d'une figure (indices des éléments)."""
    reste_, res = set(range(len(elems))), []
    while reste_:
        i0 = min(reste_)
        groupe, pts_ = {i0}, {pt(elems[i0][1]), pt(elems[i0][2])}
        change = True
        while change:
            change = False
            for j in sorted(reste_ - groupe):
                if pt(elems[j][1]) in pts_ or pt(elems[j][2]) in pts_:
                    groupe.add(j)
                    pts_ |= {pt(elems[j][1]), pt(elems[j][2])}
                    change = True
        res.append(sorted(groupe))
        reste_ -= groupe
    return res


def sur(a, b, s_):
    """Le point s_ est-il sur le segment [a, b] (bornes comprises) ?"""
    (xa, ya), (xb, yb), (xs, ys) = pt(a), pt(b), s_
    return (xb - xa) * (ys - ya) == (yb - ya) * (xs - xa) and min(xa, xb) <= xs <= max(xa, xb) and min(ya, yb) <= ys <= max(ya, yb)


def couverts(elems, pts_):
    """Éléments recouverts par une ligne brisée ; None si un morceau de la ligne ne suit aucun élément."""
    res = []
    for a, b in zip(pts_, pts_[1:]):
        a, b = pt(a), pt(b)
        lg = abs(b[0] - a[0]) + abs(b[1] - a[1])
        if (a[0] != b[0] and a[1] != b[1]) or lg == 0:
            return None
        morceaux = []
        for i, (k, p, q, _) in enumerate(elems):
            if sur(a, b, pt(p)) and sur(a, b, pt(q)):
                t1, t2 = sorted(((abs(pt(p)[0] - a[0]) + abs(pt(p)[1] - a[1])) / lg, (abs(pt(q)[0] - a[0]) + abs(pt(q)[1] - a[1])) / lg))
                morceaux.append((t1, t2, i))
        t_ = F(0)
        for t1, t2, i in sorted(morceaux):
            if t1 != t_:
                return None
            t_ = t2
            res.append(i)
        if t_ != 1:
            return None
    return res


SURL = re.compile(r"\\draw\[(c\w+), line width=" + NBX + r"pt, opacity=" + NBX + r", line join=round, line cap=round\] ((?:\(" + NBX + "," + NBX
                  + r"\)(?: -- )?)+)( -- cycle)?;")


def surlignages(c_):
    return [(m_.group(1), [(float(x_), float(y_)) for x_, y_ in re.findall(PT, m_.group(4))], bool(m_.group(7))) for m_ in SURL.finditer(c_)]


def d_seg(p_, a, b):
    """Distance d'un point à un segment."""
    (x, y), (x1, y1), (x2, y2) = p_, a, b
    t_ = max(0, min(1, ((x - x1) * (x2 - x1) + (y - y1) * (y2 - y1)) / ((x2 - x1) ** 2 + (y2 - y1) ** 2)))
    return math.hypot(x - x1 - t_ * (x2 - x1), y - y1 - t_ * (y2 - y1))


def nom_dessine(nom_fig, e_):
    """Nom (dans figures.py) de l'élément dessiné à cette place."""
    for schemas_ in SPF.get(nom_fig, []):
        for k, p, q, n_ in schemas_:
            if (k, pt(p), pt(q)) == (e_[0], pt(e_[1]), pt(e_[2])):
                return n_
    return ""


LUS = {}
for rang_, nom in enumerate(NOM):
    c_ = CODE[rang_]
    if rang_ in (0, 1) or not c_:
        continue
    elems, dessines, points = lire_schemas(c_)
    LUS[nom] = (elems, dessines)
    # dessin propre : éléments horizontaux ou verticaux, aucun bout posé au milieu d'un autre élément, aucun croisement
    for i, (k, p, q, _) in enumerate(elems):
        ok(pt(p) != pt(q) and (pt(p)[0] == pt(q)[0] or pt(p)[1] == pt(q)[1]), f"{nom} : élément {k} ni horizontal ni vertical")
        for j, (k2, p2, q2, _) in enumerate(elems):
            if j != i:
                for s_ in (pt(p2), pt(q2)):
                    ok(not sur(p, q, s_) or s_ in (pt(p), pt(q)), f"{nom} : un bout de {k2} touche {k} ailleurs qu’à une borne")
            if j > i and (pt(p)[0] == pt(q)[0]) != (pt(p2)[0] == pt(q2)[0]):
                v_, h_ = ((p, q), (p2, q2)) if pt(p)[0] == pt(q)[0] else ((p2, q2), (p, q))
                x_, y_ = pt(v_[0])[0], pt(h_[0])[1]
                croise = sur(v_[0], v_[1], (x_, y_)) and sur(h_[0], h_[1], (x_, y_))
                ok(not croise or (x_, y_) in (pt(p), pt(q)) and (x_, y_) in (pt(p2), pt(q2)), f"{nom} : deux fils se croisent")
    # nœuds : marqués là, et seulement là, où se rejoignent au moins trois fils
    ok(points == noeuds_de(elems), f"{nom} : points des nœuds ≠ points où se rejoignent trois fils")
    # chaque circuit dessiné : celui de figures.py, puis résolu par les lois de Kirchhoff ; états dessinés = états calculés
    circuits = composantes(elems)
    if nom in SPF:
        lus_ = sorted(sorted((elems[i][0], pt(elems[i][1]), pt(elems[i][2])) for i in g_) for g_ in circuits)
        attendus_ = sorted(sorted((k, pt(p), pt(q)) for k, p, q, _ in e_) for e_ in SPF[nom])
        ok(lus_ == attendus_, f"{nom} : circuit dessiné ≠ circuit de figures.py")
    for g_ in circuits:
        sous = [elems[i] for i in g_]
        I_ = resoudre(sous)
        for j, i in enumerate(g_):
            if elems[i][0] in ("L", "M", "DEL"):
                ok(dessines[i] == etat(sous, I_, j), f"{nom} : {elems[i][0]} dessiné « {dessines[i]} », calculé « {etat(sous, I_, j)} »")
    # flèches du courant : sur un fil, dans le sens du courant calculé
    fl_ = re.findall(r"\\draw\[courant\] " + PT + " -- " + PT + ";", SCOPE.sub("", c_))
    sur_fils = []
    for xa, ya, xb, yb in fl_:
        a, b = (F(xa), F(ya)), (F(xb), F(yb))
        g_ = next((g for g in circuits if any(sur(elems[i][1], elems[i][2], a) and sur(elems[i][1], elems[i][2], b) for i in g)), None)
        i = next((i for i in (g_ or []) if elems[i][0] in ("fil", "nu") and sur(elems[i][1], elems[i][2], a) and sur(elems[i][1], elems[i][2], b)), None)
        ok(i is not None, f"{nom} : flèche du courant hors d’un fil")
        if i is None:
            continue
        sous = [elems[j] for j in g_]
        I_ = resoudre(sous) or {}
        v_ = I_.get(g_.index(i), F(0))
        dp = (b[0] - a[0]) * (pt(elems[i][2])[0] - pt(elems[i][1])[0]) + (b[1] - a[1]) * (pt(elems[i][2])[1] - pt(elems[i][1])[1])
        ok(v_ != 0 and (dp > 0) == (v_ > 0), f"{nom} : flèche du courant dans le mauvais sens ou sur un fil sans courant")
        sur_fils.append(i)
    ok(len(sur_fils) == len(set(sur_fils)), f"{nom} : deux flèches sur le même fil")
    LUS[nom] = (elems, dessines, circuits, sur_fils)
    # noms des éléments : chacun près de son élément
    NOMS_TXT = {"$K$": ("K", "Kf"), "$K_1$": ("K", "Kf"), "$K_2$": ("K", "Kf"), "$L$": ("L",), "$L_1$": ("L", "vide"), "$L_2$": ("L",),
                "pile": ("pile",), "interrupteur fermé": ("Kf",), "résistance": ("R",), "DEL": ("DEL",)}
    for n_ in noeuds(c_):
        if n_[3] in NOMS_TXT and "text=otInk" in n_[0] or (n_[3] == "$L_1$" and rang_ == 8):
            cands = [(math.hypot(n_[1] - (e_[1][0] + e_[2][0]) / 2, n_[2] - (e_[1][1] + e_[2][1]) / 2), e_[0]) for e_ in elems if e_[0] not in ("fil", "nu")]
            ok(cands and min(cands)[1] in NOMS_TXT[n_[3]] and min(cands)[0] < 0.85, f"{nom} : le nom « {n_[3]} » n’est pas près de son élément")

# --- exercice 1 : un circuit, une boucle ; flèches sur les fils de chaque côté de la boucle
E2_ = LUS.get(NOM[2], ([], [], [], []))
ok(len(E2_[2]) == 1 and [k for k, *_ in E2_[0] if k not in ("fil", "nu")].count("Kf") == 1, f"{NOM[2]} : un circuit, interrupteur fermé")
E3_ = LUS.get(NOM[3], ([], [], [], []))
ok(len(E3_[3]) == 6, f"{NOM[3]} : six flèches du courant")
def cote_(e_):
    (x1, y1), (x2, y2) = pt(e_[1]), pt(e_[2])
    return ("h", y1) if y1 == y2 else ("v", x1)


cotes_ = {cote_(E3_[0][i]) for i in E3_[3]}
ok(len(cotes_) == 3 and cotes_ == {cote_(e_) for e_ in E3_[0] if e_[0] == "fil"}, f"{NOM[3]} : des flèches sur chaque côté de la boucle qui porte des fils")
ok(not re.search(r"\\draw\[courant\]", "".join(CODE[r_] for r_ in range(NFIG) if r_ not in (3, 13))), "flèches du courant : seulement aux questions du sens du courant")
# --- exercice 2 : boucles surlignées, une couleur par boucle
for rang_ in range(NFIG):
    if rang_ not in (6, 9, 14):
        ok(not surlignages(CODE[rang_]), f"{NOM[rang_]} : surlignage inattendu")
el6, _, ci6, _ = LUS.get(NOM[6], ([], [], [], []))
s6 = surlignages(CODE[6])
ok(len(s6) == BA2 + BB2 and all(cy_ for *_, cy_ in s6), f"{NOM[6]} : une boucle fermée surlignée par boucle du circuit")
for coul_, pts_, _ in s6:
    cov = couverts(el6, pts_ + [pts_[0]])
    ok(cov is not None, f"{NOM[6]} : boucle surlignée hors des fils")
    if cov is None:
        continue
    g_ = next((g for g in ci6 if set(cov) <= set(g)), [])
    sous = [el6[i] for i in g_]
    b_ = {frozenset(g_[j] for j in bb) for bb in boucles(sous)}
    sans_pile = frozenset(i for i in cov if el6[i][0] != "pile")
    ok(sans_pile in b_ and len(cov) == len(sans_pile) + 1, f"{NOM[6]} : la boucle surlignée n’est pas une boucle qui passe par la pile")
    a_l1 = any(nom_dessine(NOM[6], el6[j]) == "L1" for j in cov)
    ok(coul_ == ("cBoucleUn" if a_l1 else "cBoucleDeux"), f"{NOM[6]} : couleur de la boucle (celle de L1 en vert, celle de L2 seule en violet)")
# --- nœuds et branches : chaque branche surlignée d'un nœud à l'autre, de sa couleur
el9, _, ci9, _ = LUS.get(NOM[9], ([], [], [], []))
s9 = surlignages(CODE[9])
br9 = branches_de(el9) if el9 else []
ok(len(s9) == len(br9) == BR2 and not any(cy_ for *_, cy_ in s9), f"{NOM[9]} : une ligne surlignée par branche")
COUL_BR = {}
for coul_, pts_, _ in s9:
    cov = couverts(el9, pts_)
    ok(cov is not None and set(cov) in br9 and {pt(pts_[0]), pt(pts_[-1])} == set(noeuds_de(el9)), f"{NOM[9]} : branche surlignée ≠ branche d’un nœud à l’autre")
    sortes_ = sorted(el9[i][0] for i in (cov or []) if el9[i][0] not in ("fil", "nu"))
    COUL_BR[coul_] = sortes_
ok(COUL_BR.get("cPrincipale") == ["Kf", "pile"] and COUL_BR.get("cBoucleUn") == ["L"] and COUL_BR.get("cBoucleDeux") == ["L"], f"{NOM[9]} : couleurs des branches")
for coul_, pts_, _ in s9:
    if coul_ in ("cBoucleUn", "cBoucleDeux"):
        n_l = [nom_dessine(NOM[9], el9[i]) for i in (couverts(el9, pts_) or []) if el9[i][0] == "L"]
        ok(n_l == [{"cBoucleUn": "L1", "cBoucleDeux": "L2"}[coul_]], f"{NOM[9]} : la branche de L1 en vert, celle de L2 en violet")
for n_ in noeuds(CODE[9]):
    if couleur(n_) in ("cPrincipale", "cBoucleUn", "cBoucleDeux"):
        d_ = sorted((min(d_seg((n_[1], n_[2]), a, b) for a, b in zip(pts_, pts_[1:])), coul_) for coul_, pts_, _ in s9)
        ok(d_ and d_[0][1] == couleur(n_) and d_[0][0] < 0.9, f"{NOM[9]} : le texte « {n_[3]} » n’est pas de la couleur de la branche la plus proche")
ok(sorted((n_[3], couleur(n_)) for n_ in noeuds(CODE[9]) if couleur(n_) in ("cPrincipale", "cBoucleUn", "cBoucleDeux")) == sorted(
    [("branche", "cPrincipale"), ("principale", "cPrincipale"), ("branche", "cBoucleUn"), ("de $L_1$", "cBoucleUn"),
     ("branche", "cBoucleDeux"), ("de $L_2$", "cBoucleDeux")]), f"{NOM[9]} : textes des branches")
noeud9 = [n_ for n_ in noeuds(CODE[9]) if n_[3] == "nœud"]
ok(len(noeud9) == N2 and sorted((F(str(n_[1])), F(str(round(n_[2] + (0.12 if "north" in n_[0] else -0.12), 3)))) for n_ in noeud9) == noeuds_de(el9),
   f"{NOM[9]} : le mot nœud contre chaque nœud")
# --- exercice 3 : le chemin du court-circuit, surligné en rouge, ne passe que par des fils et l'interrupteur fermé
el14, _, ci14, _ = LUS.get(NOM[14], ([], [], [], []))
s14 = surlignages(CODE[14])
ok(len(s14) == 1 and s14[0][0] == COURANT and not s14[0][2], f"{NOM[14]} : un chemin du court-circuit, en rouge")
if s14 and el14:
    cov = couverts(el14, s14[0][1]) or []
    pile_ = next(e_ for e_ in el14 if e_[0] == "pile")
    ok(cov and all(el14[i][0] in CONDUCTEURS for i in cov) and any(el14[i][0] == "nu" for i in cov)
       and pt(s14[0][1][0]) == pt(pile_[2]) and pt(s14[0][1][-1]) == pt(pile_[1]), f"{NOM[14]} : chemin de la borne + à la borne − par des fils seuls")
    ok(resoudre(el14) is None, f"{NOM[14]} : la pile est en court-circuit")
ok(all(e_[0] != "nu" for r_ in range(NFIG) if r_ != 14 for e_ in LUS.get(NOM[r_], ([],))[0]), "fil nu : seulement à la question 4 de l’exercice 3")
ok("filnu/.style={cCuivre," in FIG.PREAMBULE_EXTRA, "fil nu couleur cuivre")
el13, _, ci13, fl13 = LUS.get(NOM[13], ([], [], [], []))
ok(len(fl13) == 7 and all(any(i in b_ for i in fl13) for b_ in branches_de(el13)), f"{NOM[13]} : des flèches dans chacune des trois branches")

# --- montage réel (figures 1 et 2) : pile plate, interrupteur, résistance, DEL, reliés dans l'ordre du schéma
for rang_ in (0, 1):
    c_ = CODE[rang_]
    poly = [[(float(x_), float(y_)) for x_, y_ in re.findall(PT, m_.group(1))]
            for m_ in re.finditer(r"\\draw\[otInk!70, line width=1pt, line join=round\] ((?:\(" + NBX + "," + NBX + r"\)(?: -- )?)+);", c_)]
    ok(poly == [[tuple(map(float, p_)) for p_ in l_] for l_ in FIG.FILS_MONTAGE], f"{NOM[rang_]} : fils du montage")
    bouts = {frozenset((tuple(l_[0]), tuple(l_[-1]))) for l_ in poly}
    ok(bouts == {frozenset((FIG.P_PLUS, FIG.K_A)), frozenset((FIG.K_B, FIG.R_A)), frozenset((FIG.R_B, FIG.D_PLUS)), frozenset((FIG.D_MOINS, FIG.P_MOINS))},
       f"{NOM[rang_]} : borne + → interrupteur → résistance → DEL (patte +) ; patte − de la DEL → borne −")
    lam = [r_ for r_ in rectangles(c_) if "fill=yellow!60!brown!60" in r_[0]]
    ok(len(lam) == 2, f"{NOM[rang_]} : deux lamelles de pile")
    if len(lam) == 2:
        courte, longue = sorted(lam, key=lambda r_: r_[4] - r_[2])
        ok(proche((courte[1] + courte[3]) / 2, FIG.P_PLUS[0]) and proche(courte[4], FIG.P_PLUS[1])
           and proche((longue[1] + longue[3]) / 2, FIG.P_MOINS[0]) and proche(longue[4], FIG.P_MOINS[1]),
           f"{NOM[rang_]} : la lamelle courte est la borne +, la longue la borne −")
        plus_ = [n_ for n_ in noeuds(c_) if n_[3] == "$+$"]
        moins_ = [n_ for n_ in noeuds(c_) if n_[3] == "$-$"]
        ok(len(plus_) == len(moins_) == 1 and abs(plus_[0][1] - courte[1]) < 0.2 and abs(moins_[0][1] - longue[1]) < 0.2
           and couleur(plus_[0]) == COURANT and couleur(moins_[0]) == GEN, f"{NOM[rang_]} : signes + et − contre leur lamelle")
    pattes = re.findall(r"\\draw\[otInk!80, line width=0\.7pt\] " + PT + " -- " + PT + " " + PT + " -- " + PT + ";", c_)
    ok(len(pattes) == 1, f"{NOM[rang_]} : pattes de la DEL")
    if pattes:
        p_ = [float(v_) for v_ in pattes[0]]
        l1_, l2_ = abs(p_[2] - p_[0]), abs(p_[6] - p_[4])
        longue_ = (p_[0], p_[1]) if l1_ > l2_ else (p_[4], p_[5])
        courte_ = (p_[4], p_[5]) if l1_ > l2_ else (p_[0], p_[1])
        ok(longue_ == FIG.D_PLUS and courte_ == FIG.D_MOINS, f"{NOM[rang_]} : la patte longue de la DEL (borne +) est reliée du côté de la borne + de la pile")
    ok(f"\\fill[otInk] ({FIG.K_A[0]:.2f},{FIG.K_A[1]:.2f}) circle (0.05);" in c_ and f"({FIG.K_B[0]:.2f},{FIG.K_B[1]:.2f}) circle (0.05);" in c_,
       f"{NOM[rang_]} : bornes de l’interrupteur")
    lev = re.findall(r"\\draw\[otInk, line width=1\.1pt, line cap=round\] " + PT + " -- " + PT + ";", c_)
    ok(len(lev) == 1 and (float(lev[0][0]), float(lev[0][1])) == FIG.K_A and math.dist((float(lev[0][2]), float(lev[0][3])), FIG.K_B) > 0.2,
       f"{NOM[rang_]} : interrupteur ouvert, le levier ne touche pas le contact")
    ok(f"({FIG.R_A[0]:.2f},{FIG.R_A[1]:.2f}) -- (3.70,2.60) (4.30,2.60) -- ({FIG.R_B[0]:.2f},{FIG.R_B[1]:.2f})" in c_, f"{NOM[rang_]} : bornes de la résistance")
    # traits de rappel : du texte à l'objet qu'il nomme
    traits = [s_ for s_ in segments(c_) if s_[0] == "otMuted, line width=0.6pt"]
    ok(len(traits) == 5, f"{NOM[rang_]} : cinq traits de rappel")
    pile_r = next((r_ for r_ in rectangles(c_) if "fill=cPile" in r_[0]), None)
    res_r = next((r_ for r_ in rectangles(c_) if "fill=yellow!25!orange!20" in r_[0]), None)

    def d_rect(p_, r_):
        return math.hypot(max(r_[1] - p_[0], 0, p_[0] - r_[3]), max(r_[2] - p_[1], 0, p_[1] - r_[4]))

    cibles = {"interrupteur": lambda p_: d_seg(p_, FIG.K_A, (float(lev[0][2]), float(lev[0][3]))) if lev else 9,
              "pile": lambda p_: d_rect(p_, pile_r) if pile_r else 9, "résistance": lambda p_: d_rect(p_, res_r) if res_r else 9,
              "fils": lambda p_: min(d_seg(p_, a, b) for l_ in FIG.FILS_MONTAGE for a, b in zip(l_, l_[1:])),
              "DEL": lambda p_: abs(math.hypot(p_[0] - 5.15, p_[1] - 1.65) - 0.25) if p_[0] > 5.15 else d_rect(p_, ("", 4.95, 1.40, 5.15, 1.90))}
    for _, x1, y1, x2, y2 in traits:
        bas_, haut_ = ((x1, y1), (x2, y2))
        textes_ = [n_ for n_ in noeuds(c_) if min(math.hypot(n_[1] - x_, n_[2] - y_) for x_, y_ in (bas_, haut_)) < 0.1]
        ok(len(textes_) == 1, f"{NOM[rang_]} : trait de rappel sans texte au bout")
        if len(textes_) != 1:
            continue
        objet = next((p_ for p_ in (bas_, haut_) if math.hypot(textes_[0][1] - p_[0], textes_[0][2] - p_[1]) >= 0.1), bas_)
        t_ = textes_[0][3]
        quoi = ("pile" if "pile" in t_ else "résistance" if "résistance" in t_ else "DEL" if "DEL" in t_ else "fils" if "fils" in t_ else "interrupteur")
        ok(cibles[quoi](objet) < 0.06, f"{NOM[rang_]} : le trait de « {t_} » ne touche pas l’objet ({cibles[quoi](objet):.3f})")
# ordre du montage réel = ordre du schéma normalisé
ok([n_ for n_, _ in ORDRE1] == ["K", "R", "DEL"], "montage réel et schéma : même ordre depuis la borne +")

# --- couleurs des textes : une couleur par grandeur
TXT_COURANT = {3: {"le courant va de la borne $+$ vers la borne $-$", "à l’extérieur de la pile"},
               4: {"DEL dans le sens bloquant : pas de courant,", "la DEL reste éteinte"}, 13: {"courant dans les trois branches"},
               14: {"court-circuit de la pile : courant très intense,", "la pile chauffe ; $L$ et $M$ s’arrêtent"}}
for rang_ in range(NFIG - 1):
    for n_ in noeuds(CODE[rang_]):
        t_, c_ = n_[3], couleur(n_)
        if t_ == "$+$":
            att = COURANT
        elif t_ == "$-$":
            att = GEN
        elif t_ in TXT_COURANT.get(rang_, ()):
            att = COURANT
        elif rang_ == 1 and t_.startswith("générateur"):
            att = GEN
        elif rang_ == 1 and t_.startswith("récepteur"):
            att = REC
        elif rang_ == 0 and t_ != "$4{,}5$ V" or rang_ == 8 and t_ in ("$L_1$", "dévissée") and "east" in n_[0]:
            att = GRIS
        elif t_ == "fil nu":
            att = "cCuivre"
        elif rang_ == 9 and c_ in ("cPrincipale", "cBoucleUn", "cBoucleDeux"):
            att = c_                    # relu plus haut
        else:
            att = "otInk"
        ok(c_ == att, f"{NOM[rang_]} : « {t_} » en {c_}, attendu en {att}")
COULEURS = dict(re.findall(r"\\definecolor\{(\w+)\}\{HTML\}\{(\w{6})\}", FIG.PREAMBULE_EXTRA))
ok(len(COULEURS) == 10 and len(set(COULEURS.values())) == len(COULEURS), "couleurs : dix couleurs, toutes différentes")
for c_ in COULEURS:
    ok(any(c_ in x_ for x_ in CODE) or c_ in ("cCourant", "cCuivre") and c_ in FIG.PREAMBULE_EXTRA.split("\\tikzset", 1)[1], f"couleur inutilisée : {c_}")
ok("courant/.style={cCourant," in FIG.PREAMBULE_EXTRA, "flèches du courant en rouge")

# --- énoncés : aucune réponse
REPONSES = {
    0: [r"générateur", r"récepteurs?"],
    5: [r"série", r"dérivation", r"boucles?", r"éclat", r"faible", r"normal", r"allumée?s?", r"éteinte?s?", r"nœuds?", r"branches?"],
    10: [r"allumée", r"éteinte", r"arrêté", r"fonctionnent?", r"court-circuit", r"brille", r"marche", r"tourne", r"nœuds?", r"branches?"],
}
AL_ = {f["nom"]: f["alt"] for f in INFO["figures"]}
for rang_, reps in REPONSES.items():
    tout = " ".join(textes(CODE[rang_])) + " " + AL_.get(NOM[rang_], "")
    for rep in reps:
        ok(not re.search(rf"(?<!\w){rep}(?!\w)", tout, re.I), f"{NOM[rang_]} : l’énoncé donne une réponse ({rep})")
for rang_ in (5, 10):
    el_, de_, *_ = LUS.get(NOM[rang_], ([], []))
    ok(el_ and all(k != "Kf" for k, *_ in el_) and all(d_ in (None, "eteint") for d_ in de_), f"{NOM[rang_]} : interrupteurs ouverts, rien ne fonctionne")

# --- valeurs et réponses écrites dans les schémas des corrigés : celles du calcul
T6 = textes(CODE[6])
ok(f"montage A : ${BA2}$ boucle" in T6 and f"montage B : ${BB2}$ boucles" in T6 and SERIE.get(BA2) in T6 and SERIE.get(BB2) in T6, f"{NOM[6]} : boucles et montages")
T7 = textes(CODE[7])
ok(f"éclat {ETA2[0]}" in T7 and f"éclat {ETB2[0]}" in T7, f"{NOM[7]} : éclat des lampes")
leg7 = [(n_[3], n_[2]) for n_ in noeuds(CODE[7]) if "éclat" in n_[3] and n_[2] < -1.2]
for t_, y_ in leg7:
    e_ = "normal" if "normal" in t_ else "faible"
    ok(any(o_ == f"fil, fill={FOND[e_]}" and proche(yy, y_) and r_ == 0.2 for o_, _, yy, r_ in cercles(CODE[7])), f"{NOM[7]} : légende « {t_} »")
ok(len(leg7) == 2, f"{NOM[7]} : légende des deux éclats")
T8 = textes(CODE[8])
ok(("$L_2$ s’éteint" in T8) == (ETL2[0] == "eteint") and ("$L_2$ reste allumée" in T8) == (ETL2[1] == "normal"), f"{NOM[8]} : L2 quand L1 est dévissée")
ok(f"${N2}$ nœuds et ${BR2}$ branches" in textes(CODE[9]), f"{NOM[9]} : nœuds et branches")
ETATS_TXT = {"normal": "allumée", "eteint": "éteinte"}
for rang_, n_ in ((11, "k1-ferme-k2-ouvert"), (12, "k1-ouvert-k2-ferme")):
    l_, m_ = lm(n_)
    ok(f"$L$ : {ETATS_TXT.get(l_)}" in textes(CODE[rang_]) and ("$M$ : arrêté" in textes(CODE[rang_])) == (m_ == "eteint"), f"{NOM[rang_]} : appareils")
for rang_ in (5, 6, 7, 8):
    for n_ in noeuds(CODE[rang_]):
        if n_[3].startswith("montage A") or n_[3] in (SERIE.get(BA2), f"éclat {ETA2[0]}", "$L_2$ s’éteint"):
            ok(n_[1] < FIG.XB - 0.3, f"{NOM[rang_]} : « {n_[3]} » sous le montage A")
        if n_[3].startswith("montage B") or n_[3] in (SERIE.get(BB2), f"éclat {ETB2[0]}", "$L_2$ reste allumée"):
            ok(n_[1] > FIG.XB, f"{NOM[rang_]} : « {n_[3]} » sous le montage B")
ok(f"pile de ${V['e1_u']}$ V" in textes(CODE[0]) and f"${V['e1_u']}$ V" in textes(CODE[0]), f"{NOM[0]} : tension de la pile")

# --- descriptions des images (exactes)
ALTS_ATTENDUS = [
    'Le boîtier ouvert d’une lampe frontale : une pile plate de 4,5 V, un interrupteur ouvert, une résistance de protection et une DEL, reliés par des fils de connexion ; la borne + de la pile est reliée à l’interrupteur, puis à la résistance et à la DEL, qui revient à la borne −',
    'Le même montage avec le rôle de chaque élément : la pile est le générateur, la DEL et la résistance de protection sont des récepteurs ; l’interrupteur et les fils de connexion ne sont ni l’un ni l’autre',
    'Schéma normalisé de la lampe frontale : une seule boucle avec la pile, l’interrupteur fermé, la résistance de protection et la DEL, dont la pointe est tournée vers la borne − de la pile ; la DEL est allumée',
    'Le même schéma avec des flèches rouges sur les fils : le courant va de la borne + de la pile vers l’interrupteur, la résistance et la DEL, puis revient à la borne −, dans le sens des aiguilles d’une montre',
    'Le schéma avec la pile retournée, borne + en bas : la DEL est dans le sens bloquant, aucun courant ne circule et la DEL reste éteinte',
    'Deux schémas, interrupteur K ouvert, avec la même pile et deux lampes identiques L1 et L2 : le montage A à gauche, le montage B à droite',
    'Les boucles surlignées : le montage A n’a qu’une boucle, qui passe par L1 et par L2, les lampes sont en série ; le montage B a 2 boucles, l’une par L1, l’autre par L2, les lampes sont en dérivation',
    'Interrupteur fermé : dans le montage A, en série, les deux lampes ont un éclat faible ; dans le montage B, en dérivation, les deux lampes ont un éclat normal, comme une lampe seule',
    'L1 dévissée : dans le montage A, la boucle unique est ouverte et L2 s’éteint ; dans le montage B, la boucle de L2 reste fermée et L2 reste allumée',
    'Le montage B avec ses 2 nœuds, en haut et en bas de L1, et ses 3 branches en couleur : la branche principale avec la pile et l’interrupteur, la branche de L1 et la branche de L2',
    'Schéma du circuit de la cabane, interrupteurs ouverts : la pile et K1 à gauche et en haut, la lampe L au milieu, K2 et le moteur M de la pompe à droite',
    'K1 fermé et K2 ouvert : la lampe L, seule dans sa boucle fermée, brille normalement ; la branche du moteur est coupée par K2, le moteur M est arrêté',
    'K1 ouvert et K2 fermé : K1, dans la branche principale, coupe toutes les boucles ; la lampe est éteinte et le moteur arrêté',
    'K1 et K2 fermés : des flèches rouges montrent le courant qui sort par la borne +, traverse K1, descend dans la branche de la lampe et dans celle du moteur, puis revient à la borne − par le fil du bas',
    'Un fil de cuivre nu touche les deux bornes de la lampe : avec K1 fermé, il relie les bornes de la pile par des fils seuls, la pile est en court-circuit ; le chemin du courant très intense est surligné en rouge, la lampe et le moteur s’arrêtent',
    'Aperçu : exercices corrigés sur le circuit électrique en 5e, avec le schéma d’une pile et d’une lampe',
]
ok([f["alt"] for f in INFO["figures"]] == ALTS_ATTENDUS, "descriptions des images ≠ attendues")
MOTS = {1: "une", 2: "2"}
for i_, m_ in ((0, f"une pile plate de {V['e1_u'].replace('{,}', ',')} V"), (2, "la DEL est allumée"), (3, "dans le sens des aiguilles d’une montre"),
               (4, "aucun courant ne circule et la DEL reste éteinte"), (6, f"le montage A n’a qu’{MOTS.get(BA2)} boucle, qui passe par L1 et par L2, les lampes sont "
                                                                       f"{SERIE.get(BA2)}"),
               (6, f"le montage B a {BB2} boucles, l’une par L1, l’autre par L2, les lampes sont {SERIE.get(BB2)}"),
               (7, f"les deux lampes ont un éclat {ETA2[0]}"), (7, f"les deux lampes ont un éclat {ETB2[0]}, comme une lampe seule"),
               (8, "L2 s’éteint" if ETL2[0] == "eteint" else "?"), (8, "L2 reste allumée" if ETL2[1] == "normal" else "?"),
               (9, f"ses {N2} nœuds"), (9, f"ses {BR2} branches"), (11, "brille normalement" if lm("k1-ferme-k2-ouvert")[0] == "normal" else "?"),
               (11, "le moteur M est arrêté" if lm("k1-ferme-k2-ouvert")[1] == "eteint" else "?"),
               (12, "la lampe est éteinte et le moteur arrêté" if lm("k1-ouvert-k2-ferme") == ("eteint", "eteint") else "?"),
               (14, "la pile est en court-circuit" if I34 is None else "?")):
    ok(m_ in AL_.get(NOM[i_], ""), f"{NOM[i_]} : description « {m_[:60]} » absente ou fausse")
ok(AL_.get(INFO["vignette"], "").startswith("Aperçu : "), "description de la carte")
CARTE = textes(CODE[15])
TH_ = re.findall(r"^\| \d \| ([^|]+) \| [^|]+ \|$", CORPS, re.M)
ok(CARTE[2:5] == [t_.strip() if j < 2 else f"Synthèse : {t_.strip()[0].lower()}{t_.strip()[1:]}" for j, t_ in enumerate(TH_)], "carte : thèmes des exercices")
elc, dec, *_ = LUS.get(NOM[15], ([], []))
ok([k for k, *_ in elc if k != "fil"] == ["pile", "L"] and dec[1] == "normal", "carte : une pile et une lampe qui brille")

# --- FAQ : figée, exemples recalculés, absents des exercices, questions uniques sur le site
FAQ_ATTENDUE = [
    ['Comment dessiner un schéma électrique normalisé ?',
     'On remplace chaque élément du montage par son symbole normalisé, puis on relie les symboles par des traits droits, avec des angles droits. Pour une pile, le trait long et fin est la borne +, le trait court et épais la borne −. Un circuit formé d’une pile, d’un interrupteur et d’un moteur se dessine ainsi comme un rectangle qui porte trois symboles.'],
    ['Dans quel sens circule le courant électrique ?',
     'Par convention, à l’extérieur du générateur, le courant va de la borne + vers la borne −. Si l’on retourne la pile, le sens du courant s’inverse dans tout le circuit : un moteur tourne alors dans l’autre sens, alors qu’une lampe brille de la même façon.'],
    ['Comment savoir si des lampes sont en série ou en dérivation ?',
     'On part de la borne + de la pile et on suit les fils jusqu’à la borne − en comptant les chemins possibles. Une seule boucle : les lampes sont en série. Plusieurs boucles : elles sont en dérivation. Trois lampes branchées chacune dans sa propre boucle avec la pile sont en dérivation, avec 3 boucles.'],
    ['Que se passe-t-il quand une lampe grille dans un circuit ?',
     'Son filament se casse et ouvre sa boucle. En série, la boucle unique est ouverte : tous les récepteurs s’arrêtent. En dérivation, seule la boucle de la lampe grillée est ouverte : les autres récepteurs fonctionnent toujours. C’est pour cela que les lampes d’une maison sont branchées en dérivation.'],
    ['Qu’est-ce qu’un court-circuit ?',
     'Deux points d’un circuit sont en court-circuit quand ils sont reliés par un simple fil. Un récepteur court-circuité s’arrête, car le courant passe par le fil. Relier les deux bornes d’une pile par un fil est dangereux : le courant devient très intense et la pile chauffe. À la maison, les disjoncteurs et les fusibles coupent alors le courant.'],
    ['Quelle est la différence entre un conducteur et un isolant ?',
     'Un conducteur laisse passer le courant électrique, un isolant ne le laisse pas passer. Les métaux comme le cuivre, l’aluminium ou le fer sont conducteurs, comme le graphite d’une mine de crayon ; le plastique, le verre, le bois sec et l’air sont isolants. Pour tester un objet, on le place dans un circuit avec une pile et une lampe : si la lampe brille, il est conducteur.'],
]
ok(INFO["faq"] == FAQ_ATTENDUE, "FAQ ≠ attendue")
REP_FAQ = " ".join(r_ for _, r_ in INFO["faq"])
TROIS = [("pile", (0, 0), (0, 2), ""), ("fil", (0, 2), (1, 2), ""), ("fil", (1, 2), (2, 2), ""), ("fil", (2, 2), (3, 2), ""), ("L", (1, 2), (1, 0), ""),
         ("L", (2, 2), (2, 0), ""), ("L", (3, 2), (3, 0), ""), ("fil", (3, 0), (2, 0), ""), ("fil", (2, 0), (1, 0), ""), ("fil", (1, 0), (0, 0), "")]
I_T = resoudre(TROIS)
ok(len(boucles(TROIS)) == 3 and all(etat(TROIS, I_T, i) == "normal" for i in (4, 5, 6)), "FAQ : trois lampes en dérivation, 3 boucles")
MOT = [("pile", (0, 0), (0, 2), ""), ("fil", (0, 2), (2, 2), ""), ("M", (2, 2), (2, 0), ""), ("fil", (2, 0), (0, 0), "")]
LAM = [("L",) + e_[1:] if e_[0] == "M" else e_ for e_ in MOT]
inv = lambda e_: [("pile", e_[0][2], e_[0][1], "")] + e_[1:]       # noqa: E731
ok(resoudre(MOT)[2] == -resoudre(inv(MOT))[2] != 0 and etat(LAM, resoudre(LAM), 2) == etat(inv(LAM), resoudre(inv(LAM)), 2) == "normal",
   "FAQ : pile retournée, le moteur tourne dans l’autre sens, la lampe brille pareil")
CC = [("pile", (0, 0), (0, 2), ""), ("fil", (0, 2), (1, 2), ""), ("L", (1, 2), (2, 2), ""), ("L", (2, 2), (2, 0), ""), ("fil", (2, 0), (0, 0), ""),
      ("fil", (1, 2), (1, 1), ""), ("fil", (1, 1), (2, 1), ""), ("fil", (2, 1), (2, 2), "")]
I_C = resoudre(CC)
ok(etat(CC, I_C, 2) == "eteint" and etat(CC, I_C, 3) == "normal" and resoudre(CC[:5]) is not None, "FAQ : un récepteur court-circuité s’arrête")
ok("Trois lampes branchées chacune dans sa propre boucle avec la pile sont en dérivation, avec 3 boucles" in REP_FAQ
   and "le trait long et fin est la borne +, le trait court et épais la borne −" in REP_FAQ and "de la borne + vers la borne −" in REP_FAQ
   and "un moteur tourne alors dans l’autre sens, alors qu’une lampe brille de la même façon" in REP_FAQ
   and "Un récepteur court-circuité s’arrête, car le courant passe par le fil" in REP_FAQ and "les lampes d’une maison sont branchées en dérivation" in REP_FAQ,
   "FAQ : exemples et lois écrits")
PLAT = re.sub(r"\\[,;]", " ", CORPS.replace("{,}", ",")).replace("$", "")
for deja in ("trois lampes", "disjoncteur", "fusible", "graphite", "aluminium", "verre", "maison", "grillée", "tourne alors dans l’autre sens"):
    ok(not re.search(rf"(?<!\w){re.escape(deja)}(?!\w)", PLAT, re.I), f"exemple de la FAQ repris dans les exercices : {deja}")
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

EXAMEN = "Synthèse"
NEX = len(PAGE["questions"])
ok(len(INFO["titreSeo"]) <= 65, f"titreSeo trop long ({len(INFO['titreSeo'])})")
ok(140 <= len(INFO["description"]) <= 160, f"description : {len(INFO['description'])} caractères")
ok(all(re.search(rf"\b{NEX} exercices\b", INFO[c_]) for c_ in ("description", "chapo", "resume")) and NEX == 3, "nombre d'exercices annoncé : 3")
ok(INFO["niveaux"] == ["Collège"] and INFO["theme"] == "5e · Le circuit électrique" and INFO.get("section") == "5e" and "chapitresLies" not in INFO
   and "anciennesAdresses" not in INFO, "niveau, thème et classe")
ok(ICI.parent.name == "exercices-corriges-physique-chimie" and INFO["slug"] == SLUG == "circuit-electrique-5e"
   and INFO["titreCourt"] == "Le circuit électrique", "rubrique, adresse et titre court")
ok(INFO["titre"] == "Le circuit électrique : exercices corrigés (5e)" and "brevet" not in TEXTE.lower(), "titre ; pas de brevet en 5e")
ok(INFO["titreSeo"] == "Circuit électrique 5e : exercices corrigés, série et dérivation", "titre pour les moteurs de recherche")
ok(INFO["chapo"] == "Reconnaître le générateur et les récepteurs, dessiner le schéma normalisé d’un circuit, indiquer le sens du courant, comprendre la "
   "diode électroluminescente, distinguer un circuit en série d’un circuit en dérivation, compter les nœuds et les branches, puis un exercice de synthèse "
   "sur l’éclairage d’une cabane et le danger du court-circuit : 3 exercices de physique-chimie corrigés pas à pas, avec un schéma à chaque question."
   and INFO["resume"] == "3 exercices : lampe frontale, série et dérivation, synthèse sur le court-circuit", "chapeau et résumé")
ok(INFO["description"] == "3 exercices corrigés sur le circuit électrique en 5e : schéma normalisé, sens du courant, DEL, série et dérivation, nœuds, "
   "court-circuit et synthèse.", "description")
ok(INFO["ordre"] == 29 and INFO["vignette"] == "carte-exercices-circuit-electrique", "ordre et vignette")
ordres = {json.loads(p_.read_text(encoding="utf-8").split("\n---\n")[0].removeprefix("---\n")).get("ordre")
          for p_ in (FRONT / "contenu" / "exercices-corriges-physique-chimie").glob("*/formulaire.md") if p_.parent.name != SLUG}
ok(INFO["ordre"] not in ordres, f"ordre déjà pris par une autre page ({sorted(o for o in ordres if o is not None)})")
ok(len(INFO["motsCles"]) == len(set(INFO["motsCles"])) >= 10 and INFO["motsCles"][0] == "circuit électrique exercices corrigés"
   and {"exercice circuit électrique 5e corrigé", "schéma normalisé circuit électrique", "sens du courant électrique exercice",
        "diode électroluminescente sens passant", "circuit en série et en dérivation exercice", "nœuds et branches exercice", "éclat des lampes en série",
        "lampe dévissée en série et en dérivation", "court-circuit exercice 5e", "générateur et récepteur exercice",
        "circuit électrique exercice de synthèse"} <= set(INFO["motsCles"]), "mots-clés")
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
    '*Générateur, schéma normalisé, sens du courant, DEL · Facile · 15 minutes*',
    '*Série et dérivation, éclat des lampes, nœuds et branches · Moyen · 20 minutes*',
    '*Dérivation, interrupteurs, sens du courant, court-circuit · Synthèse · 25 minutes*',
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
ok(INFO["liees"] == ["physique-chimie/lois-de-l-electricite", "exercices-corriges-physique-chimie/loi-d-ohm-4e",
                     "exercices-corriges-physique-chimie/puissance-et-energie-electrique-3e", "physique-chimie/unites-si-constantes-physiques"], "pages liées")
for chemin in INFO["liees"]:
    ok((FRONT / "contenu" / chemin / "formulaire.md").exists(), f"page liée introuvable : {chemin}")
# lien retour : la page de la loi d'Ohm (4e) renvoie vers celle-ci, à la fin de son texte d'introduction
LIEN_RETOUR = (f"Pour revoir les bases de 5e, les [exercices corrigés sur le circuit électrique](/ressources-gratuites/exercices-corriges-physique-chimie/{SLUG}/) "
               "reprennent le schéma normalisé, le sens du courant et les montages en série et en dérivation.")
PM_T = (FRONT / "contenu" / "exercices-corriges-physique-chimie" / "loi-d-ohm-4e" / "formulaire.md").read_text(encoding="utf-8")
retour = json.loads(PM_T.split("\n---\n")[0].removeprefix("---\n"))
ok(f"exercices-corriges-physique-chimie/{SLUG}" in retour.get("liees", []), "lien retour absent : loi d’Ohm (4e)")
ok(PM_T.count(LIEN_RETOUR) == 1 and PM_T.count(f"/exercices-corriges-physique-chimie/{SLUG}/") == 1
   and PM_T.index(LIEN_RETOUR) < PM_T.index("## Exercice 1"), "lien retour : une phrase dans l’introduction de la page de la loi d’Ohm")
for lien in re.findall(r"\]\((/ressources-gratuites/[^)]*)\)", CORPS):
    ok(lien.endswith("/"), f"lien sans « / » final : {lien}")
    ok((FRONT / "contenu" / lien.removeprefix("/ressources-gratuites/").strip("/") / "formulaire.md").exists(), f"lien mort : {lien}")
ok(len(re.findall(r"\]\((/ressources-gratuites/[^)]*)\)", CORPS)) == 3, "trois liens dans le texte")
# redirection des anciens chapitres « le circuit électrique » et « circuits en série et en dérivation » (5e)
retraits = (FRONT / "scripts" / "ressources" / "retraits.mjs").read_text(encoding="utf-8")
bloc_r = re.search(rf"'{SLUG}': \[(.*?)\]", retraits, re.S)
CHAP = {"5e/le-circuit-electrique", "5e/circuits-en-serie-et-en-derivation"}
ok(bloc_r is not None and set(re.findall(r"'([^']+)'", bloc_r.group(1))) == CHAP, "retraits.mjs : les chapitres du circuit électrique ne sont pas redirigés vers la page")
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
ok(len(formules) >= 106, f"formules lues : {len(formules)}")
for f_ in formules:
    ok(not re.search(r"(?<![\\A-Za-z])(imes|frac|dfrac|times|div|approx|text|mathrm|qquad|quad|left|right|sqrt|longrightarrow|cdot|rho|max|textcolor)\b", f_),
       f"commande LaTeX sans antislash : {f_[:40]}")
    ok(f_.count("{") == f_.count("}") and len(re.findall(r"\\left(?![a-z])", f_)) == len(re.findall(r"\\right(?![a-z])", f_)),
       f"accolades ou parenthèses déséquilibrées : {f_[:40]}")
# unités : la tension de la pile n'est jamais écrite sans son unité ; un résultat par question
nb_res_ = 0
for k in sorted(CO):
    for r_ in boites(CO[k], "resultat"):
        nb_res_ += 1
        for m in re.finditer(r"\$([^$]*\d[^$]*)\$(?!\s*V(?![\w]))", r_):
            nums_ = [t_[1][0] for t_ in jetons(m.group(1)) if t_[0] == "num"]
            ok(not nums_ or nums_[-1] != U1, f"Ex{k} : tension sans unité ({m.group(1)})")
ok(nb_res_ == sum(PAGE["questions"].values()), f"un résultat par question ({nb_res_})")
# contextes : pas déjà dans les pages liées, les autres pages de physique-chimie ni les chapitres du circuit électrique du site
CHANTIER = FRONT / "cours" / "format_v1" / "chantier"
chapitres = []
for dossier, num in (("5e-pc", "559"), ("5e-pc", "560"), ("4e-pc", "543"), ("4e-pc", "544")):
    d_ = next(CHANTIER.joinpath(dossier).glob(f"{num}_*"), None)
    ok(d_ is not None, f"chapitre {num} introuvable")
    if d_:
        chapitres += [p_.read_text(encoding="utf-8") for p_ in d_.glob("*.txt")]
ok(len(chapitres) >= 10, f"chapitres du site : cours, fiches et exercices lus ({len(chapitres)})")
ok(any("dérivation" in c_ for c_ in chapitres) and any("court-circuit" in c_ for c_ in chapitres),
   "chapitres du site : ceux du circuit électrique sont bien lus")
autres = [(FRONT / "contenu" / chemin / "formulaire.md").read_text(encoding="utf-8") for chemin in INFO["liees"]]
autres += [p_.read_text(encoding="utf-8") for p_ in (FRONT / "contenu" / "exercices-corriges-physique-chimie").glob("*/formulaire.md") if p_.parent.name != SLUG]
autres += [p_.read_text(encoding="utf-8") for p_ in (FRONT / "contenu" / "physique-chimie").glob("*/formulaire.md")]
for autre in autres + chapitres:
    autre = autre.replace(LIEN_RETOUR, "")
    for propre in ("lampe frontale", "randonnée", "maquette", "maquette de train", "gare", "cabane", "potager", "pompe", "plantations"):
        ok(not re.search(rf"(?<![\w]){re.escape(propre)}(?![\w])", autre, re.I), f"contexte déjà présent dans une page voisine ou un chapitre : {propre}")
# situations des exercices des chapitres : jamais reprises
for deja in ("lampe de poche", "guirlande", "ventilateur", "jouet", "boîte mystère", "boîtes mystères", "réfrigérateur", "vélo", "phare"):
    ok(not re.search(rf"(?<!\w){re.escape(deja)}(?!\w)", CORPS, re.I), f"situation d’un exercice d’un chapitre reprise : {deja}")
STATS_MIN = {'egalites': 1}
ok(all(stats[k_] >= v_ for k_, v_ in STATS_MIN.items()), f"relations lues : {stats}")
print(f"{controles} contrôles ({stats['egalites']} égalités, {stats['arrondis']} arrondis, {stats['comparaisons']} comparaisons, "
      f"{stats['unites']} avec unités des deux côtés, {stats['symboles']} unités de grandeurs nommées, {stats['nommees']} relations entre grandeurs nommées, "
      f"{stats['puissances']} avec une puissance de 10 calculée), {len(erreurs)} erreur(s)")
for e_ in erreurs[:40]:
    print("  ✗", e_)
sys.exit(1 if erreurs else 0)
