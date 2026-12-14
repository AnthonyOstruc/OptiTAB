# -*- coding: utf-8 -*-
"""Vérification de la page « Les changements d’état : exercices corrigés (5e) ».

    python -X utf8 contenu/exercices-corriges-physique-chimie/changements-d-etat-5e/verifier.py

1. Les noms des six changements d'état sont relus dans le cours du site
   (chapitre « les changements d'état » de 5e) ; le corps reçoit de la chaleur
   quand il passe vers un état moins ordonné (solide, liquide, gaz), il en
   cède dans l'autre sens. Les courbes de température sont relues dans les
   dessins (graduations comprises) : le palier, sa température et sa durée,
   les états avant, pendant et après ; sa durée est recalculée par la
   chaleur de changement d'état du bismuth et de l'eau (tables) et la vitesse
   de refroidissement lue juste avant le palier ; la température de début de
   gel de l'eau de mer par la formule de l'UNESCO ; la masse volumique de la
   glace donne le volume occupé par 1 kg de glace ; les masses du
   distillateur se conservent et le sel reste dans le bac.
2. Les données sont les mêmes dans les énoncés et dans figures.py ; chaque
   énoncé, chaque étape, chaque résultat et chaque erreur fréquente est
   réécrit à partir des seules données ; chaque réponse est celle du calcul.
3. Les schémas sont fidèles : triangle des changements d'état (chaque flèche
   relie les bons états et porte le bon nom, rouge si le corps reçoit de la
   chaleur), barres à l'échelle écrite, courbes, paliers surlignés, points et
   durées à leur place, distillateur dessiné dans le bon sens (vitre inclinée
   vers la gouttière, gouttes sous la vitre, tuyau qui descend au bidon),
   mêmes grains de sel matin et soir ; textes et descriptions des images
   exacts ; les images des énoncés ne donnent pas les réponses.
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
pareil(RAPPEL[0] if RAPPEL else "", '- **Trois états** : un **solide** a une forme propre ; un **liquide** prend la forme du récipient et sa surface libre est horizontale ; un **gaz** occupe tout l’espace offert. La **vapeur d’eau** est un gaz invisible.\n- **Six changements d’état** : **fusion** (solide $\\to$ liquide), **solidification** (liquide $\\to$ solide), **vaporisation** (liquide $\\to$ gaz), **liquéfaction** (gaz $\\to$ liquide), **sublimation** (solide $\\to$ gaz) et **condensation** (gaz $\\to$ solide).\n- **Chaleur** : pendant une fusion, une vaporisation ou une sublimation, le corps **reçoit** de la chaleur ; pendant les trois autres changements, il en **cède**.\n- **Évaporation et ébullition** : ce sont deux vaporisations. L’évaporation est lente, à toute température, à la surface du liquide ; l’ébullition se fait à une température précise, avec des bulles dans tout le liquide.\n- **Masse et volume** : au cours d’un changement d’état, la **masse se conserve**, mais le **volume change**. L’eau est une exception : en gelant, son volume augmente.\n- **Palier** : pendant le changement d’état d’un **corps pur**, la température reste **constante** ; la courbe de température présente un **palier**, et les deux états sont présents. L’eau pure se solidifie à $0$ °C et bout à $100$ °C au niveau de la mer.\n- **Mélange** : un mélange, comme l’eau salée, change d’état **sans palier** : sa température continue de varier.', "rappel du cours")
CONSEIL = boites(CORPS, "conseil")
ok(len(CONSEIL) == 1, "un seul encadré de conseils")
pareil(CONSEIL[0] if CONSEIL else "", '- Les exercices vont des **noms des changements d’état** à un **exercice de synthèse** : la patinoire, les cristaux de bismuth, puis le distillateur solaire, qui rassemble tout.\n- Cherchez chaque exercice **seul, au brouillon**, puis ouvrez la correction détaillée : elle donne la méthode, chaque étape, le résultat et l’erreur fréquente à éviter.\n- Pour nommer un changement d’état, **écrivez d’abord l’état de départ et l’état d’arrivée** : le nom s’en déduit sans hésiter.', "conseils de l’introduction")
for morceau in ("un **solide** a une forme propre", "un **liquide** prend la forme du récipient et sa surface libre est horizontale",
                "un **gaz** occupe tout l’espace offert", "La **vapeur d’eau** est un gaz invisible",
                "pendant une fusion, une vaporisation ou une sublimation, le corps **reçoit** de la chaleur ; pendant les trois autres changements, il en **cède**",
                "L’évaporation est lente, à toute température, à la surface du liquide",
                "l’ébullition se fait à une température précise, avec des bulles dans tout le liquide",
                "la **masse se conserve**, mais le **volume change**", "L’eau est une exception : en gelant, son volume augmente",
                "pendant le changement d’état d’un **corps pur**, la température reste **constante**", "et les deux états sont présents",
                "L’eau pure se solidifie à $0$ °C et bout à $100$ °C au niveau de la mer", "change d’état **sans palier**"):
    ok(morceau in (RAPPEL[0] if RAPPEL else ""), f"rappel : « {morceau[:50]} »")
for morceau in ("**noms des changements d’état**", "**exercice de synthèse**", "la méthode, chaque étape, le résultat et l’erreur fréquente",
                "**écrivez d’abord l’état de départ et l’état d’arrivée**"):
    ok(morceau in (CONSEIL[0] if CONSEIL else ""), f"conseils : « {morceau} »")
ok("brevet" not in TEXTE.lower(), "pas de brevet avant la 3e")

# ---------------------------------------------------------------- Les six changements d'état, relus dans le cours du site (5e)
CHANTIER = FRONT / "cours" / "format_v1" / "chantier"
d550 = next(CHANTIER.joinpath("5e-pc").glob("550_*"), None)
COURS550 = "".join(p_.read_text(encoding="utf-8") for p_ in d550.glob("cours_*.txt")) if d550 else ""
ETATS3 = ("solide", "liquide", "gaz")
NOMS_CH = {}
for nom_, a_, b_ in re.findall(r"(?:^- |; )(\w+) : (solide|liquide|gaz) \$\\to\$ (solide|liquide|gaz)", COURS550, re.M | re.I):
    NOMS_CH[(a_.lower(), b_.lower())] = nom_.lower()
ok(len(NOMS_CH) == 6 and set(NOMS_CH.values()) == {"fusion", "solidification", "vaporisation", "liquéfaction", "sublimation", "condensation"},
   f"cours de 5e : six changements d’état relus ({NOMS_CH})")
ok(FIG.CHANGEMENTS == NOMS_CH, "figures.py : noms des changements d’état ≠ cours du site")
ORDRE = {e_: i_ for i_, e_ in enumerate(ETATS3)}          # du plus ordonné au moins ordonné
RECOIT = {n_ for (a_, b_), n_ in NOMS_CH.items() if ORDRE[b_] > ORDRE[a_]}
ok(RECOIT == {"fusion", "vaporisation", "sublimation"} and FIG.RECOIT == RECOIT, "chaleur reçue : fusion, vaporisation, sublimation")

# ---------------------------------------------------------------- Exercice 1 : la patinoire
PHEN = {"A": ("liquide", "solide"), "B": ("solide", "liquide"), "C": ("gaz", "liquide"), "D": ("liquide", "gaz")}
for l_, morceaux in (("A", ("la surfaceuse étale une fine couche d’eau sur la piste", "cette eau est devenue de la glace")),
                     ("B", ("les copeaux de glace raclés sur la piste sont déversés dehors, au soleil", "il ne reste qu’une petite mare d’eau")),
                     ("C", ("dans la tribune chauffée, de fines gouttes d’eau apparaissent sur la vitre froide",)),
                     ("D", ("les lames des patins sont mouillées", "posées près du radiateur du vestiaire, elles sont sèches"))):
    ligne_ = next((l for l in EN[1].splitlines() if l.startswith(f"- {l_} : ")), "")
    ok(all(m_ in ligne_ for m_ in morceaux), f"Ex1 : phénomène {l_} décrit dans l’énoncé")
ok(FIG.EX1_PHENOMENES == PHEN, "Ex1 : états des phénomènes dans figures.py")
NOMS1 = {l_: NOMS_CH[PHEN[l_]] for l_ in PHEN}
CHAL1 = {l_: NOMS1[l_] in RECOIT for l_ in PHEN}
ok(NOMS1 == {"A": "solidification", "B": "fusion", "C": "liquéfaction", "D": "vaporisation"}, f"Ex1 : noms ({NOMS1})")
EAU1 = lire(1, r"étale \$(\d+)\$ L d’eau", "volume d’eau étalé")
UN1 = lire(1, r"\$(\d+)\$ L d’eau liquide a une masse de \$1\$ kg", "1 L d’eau")
FAC1 = lire(1, r"occupe environ \$" + NB + r"\$ L", "volume de 1 kg de glace")
RHO_GLACE = F("0.9167")                    # kg/L, glace à 0 °C (tables)
ok(arr(1 / RHO_GLACE, 2) == FAC1 and UN1 == 1, f"Ex1 : 1 kg de glace occupe {float(1 / RHO_GLACE):.4f} L, soit {FAC1} L arrondi")
M1 = EAU1 * 1                               # 1 L d'eau liquide : 1 kg
VG1 = M1 * FAC1
ok((FIG.EX1_EAU_L, FIG.EX1_FACTEUR, FIG.EX1_GLACE_L) == (EAU1, FAC1, VG1), "Ex1 : volume d’eau, facteur et volume de glace dans figures.py")
ok(VG1 > EAU1, "Ex1 : la glace prend plus de place que l’eau")


# ---------------------------------------------------------------- Lecture d'une courbe dessinée, graduations comprises
def grad(c_, ancre):
    """Graduations numériques d'un axe : (valeur, position) relues dans les étiquettes grises."""
    res = []
    for o_, x_, y_, t_ in noeuds(c_):
        m_ = re.fullmatch(r"\$(-?\d+)\$", t_)
        if m_ and f"anchor={ancre}," in o_ and "text=otMuted" in o_:
            res.append((int(m_.group(1)), x_ if ancre == "north" else y_))
    return sorted(res)


def axe(c_, ancre, quoi):
    g_ = grad(c_, ancre)
    ok(len(g_) >= 5, f"{quoi} : graduations de l’axe ({len(g_)})")
    if len(g_) < 2:
        return lambda p_: 0.0
    (v0, p0), (v1, p1) = g_[0], g_[-1]
    k_ = (p1 - p0) / (v1 - v0)
    ok(all(abs(p_ - (p0 + k_ * (v_ - v0))) < 0.004 for v_, p_ in g_) and len({b[0] - a[0] for a, b in zip(g_, g_[1:])}) == 1,
       f"{quoi} : graduations régulières")
    return lambda p_: v0 + (p_ - p0) / k_


def lire_courbe(c_, coul, quoi):
    cs_ = courbes(c_, coul)
    ok(len(cs_) == 1, f"{quoi} : une courbe {coul} ({len(cs_)})")
    if not cs_:
        return []
    tx, ty = axe(c_, "north", quoi + " (temps)"), axe(c_, "east", quoi + " (température)")
    return [(tx(x_), ty(y_)) for x_, y_ in cs_[0]]


def palier(pts_, quoi, plancher=-1e9):
    """Plus longue suite de points de même température, au-dessus du plancher (la température du milieu, que la courbe
    approche sans fin, n'est pas un palier) : (début, fin, température)."""
    pts_ = [p_ for p_ in pts_ if p_[1] > plancher]
    best, i = (0, 0), 0
    while i < len(pts_):
        j = i
        while j + 1 < len(pts_) and abs(pts_[j + 1][1] - pts_[i][1]) < 0.02:
            j += 1
        if pts_[j][0] - pts_[i][0] > pts_[best[1]][0] - pts_[best[0]][0]:
            best = (i, j)
        i = j + 1
    if not pts_:
        return (0, 0, 0)
    return (round(pts_[best[0]][0] * 4) / 4, round(pts_[best[1]][0] * 4) / 4, pts_[best[0]][1])     # points tous les quarts de minute


def valeur(pts_, t):
    for (a, ya), (b, yb) in zip(pts_, pts_[1:]):
        if a <= t <= b:
            return ya + (yb - ya) * (t - a) / (b - a)
    return float("nan")


# ---------------------------------------------------------------- Exercice 2 : les cristaux de bismuth
TF_BI, L_BI, C_BI = 271.4, 11.30e3 / 208.98, 0.146      # °C, J/g, J/(g·°C) pour le liquide (tables)
M2 = lire(2, r"fondre \$(\d+)\$ g de bismuth pur", "masse de bismuth")
INST2 = [F(x_) for x_ in re.findall(r"\$(\d+)\$ min", next((l for l in EN[2].splitlines() if l.startswith("3. ")), ""))]
ok(len(INST2) == 3, "Ex2 : trois instants à la question 3")
P2 = lire_courbe(code.get("courbe-de-refroidissement-du-bismuth", ""), "otInk", "Ex2 : courbe de l’énoncé")
D2, E2, T2 = palier(P2, "Ex2")
ok(abs(T2 - TF_BI) < 1 and E2 - D2 > 10, f"Ex2 : palier à la température de solidification du bismuth ({T2:.1f} °C, de {D2} à {E2} min)")
ok(all(b[1] <= a[1] + 1e-9 for a, b in zip(P2, P2[1:])) and all(b[1] < a[1] for a, b in zip(P2, P2[1:]) if b[0] <= D2 or a[0] >= E2),
   "Ex2 : la température baisse sans cesse, sauf pendant le palier")
ok(P2 and P2[0][0] == 0 and P2[0][1] > T2 + 50 and P2[-1][1] < T2 - 50, "Ex2 : le bismuth part liquide, bien au-dessus du palier, et finit solide")
pre2 = [p_ for p_ in P2 if p_[0] <= D2][-2:]
pente2 = (pre2[1][1] - pre2[0][1]) / (pre2[1][0] - pre2[0][0]) if len(pre2) == 2 else -1
duree_th2 = L_BI / (C_BI * abs(pente2))
ok(abs(duree_th2 - (E2 - D2)) / (E2 - D2) < 0.08,
   f"Ex2 : durée du palier ({E2 - D2} min) ≠ chaleur de solidification / vitesse de refroidissement ({duree_th2:.1f} min)")
LECT2 = 10 * round(T2 / 10)
ok(abs(LECT2 - T2) <= 5 and LECT2 % 10 == 0, "Ex2 : lecture du palier à 10 °C près")
ETAT2 = []
for t_ in INST2:
    ETAT2.append("liquide" if t_ < D2 else "solide" if t_ > E2 else "liquide et solide")
ok(ETAT2 == ["liquide", "liquide et solide", "solide"], f"Ex2 : états aux trois instants ({ETAT2})")
TEMP2 = [10 * round(valeur(P2, float(t_)) / 10) for t_ in INST2]
ok(abs(valeur(P2, float(INST2[0])) - TEMP2[0]) <= 5 and abs(valeur(P2, float(INST2[2])) - TEMP2[2]) <= 5, "Ex2 : températures lues à 10 °C près")
ok((FIG.EX2_MASSE_G, FIG.EX2_DEBUT, FIG.EX2_FIN, FIG.EX2_TF, FIG.EX2_LECTURE, list(FIG.EX2_INSTANTS)) == (M2, D2, E2, round(T2), LECT2, INST2),
   "Ex2 : données de figures.py")

# ---------------------------------------------------------------- Exercice 3 : le distillateur solaire
MER3 = lire(3, r"verse \$" + NB + r"\$ kg d’eau de mer", "eau de mer versée")
DOUCE3 = lire(3, r"le bidon contient \$" + NB + r"\$ kg d’eau", "eau recueillie")
SEL3 = lire(3, r"contient \$(\d+)\$ g de sel dissous", "sel par kilogramme")
TA3 = -lire(3, r"gros sel vers \$-(\d+)\$ °C", "mélange réfrigérant")
RESTE3 = MER3 - DOUCE3
SELG3 = MER3 * SEL3
CONC3 = SELG3 / RESTE3
ok(CONC3 > SEL3 and RESTE3 > 0, "Ex3 : l’eau du bac est plus salée le soir")
ok((FIG.EX3_MER_KG, FIG.EX3_DOUCE_KG, FIG.EX3_SEL_G_PAR_KG, FIG.EX3_TA, FIG.EX3_RESTE_KG, FIG.EX3_SEL_G) == (MER3, DOUCE3, SEL3, TA3, RESTE3, SELG3),
   "Ex3 : données de figures.py")
S_ = float(SEL3)                                           # g de sel par kg d'eau de mer
TGEL_UNESCO = -0.0575 * S_ + 1.710523e-3 * S_ ** 1.5 - 2.154996e-4 * S_ ** 2
DOC3 = code.get("courbes-de-refroidissement-des-deux-tubes", "")
C31, C32 = lire_courbe(DOC3, "cUn", "Ex3 : courbe 1"), lire_courbe(DOC3, "cDeux", "Ex3 : courbe 2")
PAL3 = {n_: palier(c_, f"courbe {n_}", float(TA3) + 3) for n_, c_ in ((1, C31), (2, C32))}
AVEC = [n_ for n_, (d_, e_, _) in PAL3.items() if e_ - d_ >= 2]
ok(len(AVEC) == 1, f"Ex3 : une seule courbe a un palier ({AVEC})")
PUR3 = AVEC[0] if AVEC else 0
MEL3 = 3 - PUR3 if PUR3 else 0
D3, E3, T3 = PAL3.get(PUR3, (0, 0, 9))
ok(abs(T3) < 0.05, f"Ex3 : palier à 0 °C, eau pure ({T3:.2f} °C)")
CPUR, CMEL = (C31, C32) if PUR3 == 1 else (C32, C31)
pre3 = [p_ for p_ in CPUR if p_[0] <= D3][-2:]
pente3 = (pre3[1][1] - pre3[0][1]) / (pre3[1][0] - pre3[0][0]) if len(pre3) == 2 else -1
duree_th3 = 334.0 / (4.18 * abs(pente3))
ok(abs(duree_th3 - (E3 - D3)) / max(E3 - D3, 1) < 0.08, f"Ex3 : durée du palier de l’eau ({E3 - D3} min) ≠ calcul ({duree_th3:.1f} min)")
pentes = [((b[1] - a[1]) / (b[0] - a[0]), a) for a, b in zip(CMEL, CMEL[1:])]
lent = next((a for p_, a in pentes if abs(p_) < 1), None)        # début du premier segment où le refroidissement ralentit : le gel commence
GEL3 = lent[1] if lent else 0
ok(lent is not None and abs(GEL3 - TGEL_UNESCO) < 0.1 and all(p_ < 0 for p_, a in pentes if a[1] > float(TA3) + 3), f"Ex3 : l’eau de mer commence à geler vers {GEL3:.2f} °C "
   f"(UNESCO : {TGEL_UNESCO:.2f} °C) et sa température baisse sans cesse")
ok(PAL3.get(MEL3, (0, 0, 0))[1] - PAL3.get(MEL3, (0, 0, 0))[0] < 0.5, "Ex3 : l’eau de mer n’a pas de palier")
ok(all(abs(c_[-1][1] - float(TA3)) < 1 for c_ in (C31, C32) if c_), "Ex3 : les deux tubes finissent à la température du mélange réfrigérant")
ok(FIG.EX3_COURBE_MER == MEL3, f"Ex3 : courbe de l’eau de mer dans figures.py ({MEL3})")
ok((FIG.EX3_DEBUT, FIG.EX3_FIN) == (D3, E3), f"Ex3 : palier dans figures.py ({D3}, {E3})")
ok(FIG.EX3_GEL_MER == F(str(round(TGEL_UNESCO, 1))), "Ex3 : début du gel de l’eau de mer dans figures.py")
T_EBULLITION = 100

# ---------------------------------------------------------------- Valeurs recalculées, écrites comme dans la page
V.update({
    "e1_eau": fr(EAU1), "e1_m": fr(M1), "e1_un": fr(UN1), "e1_fac": fr(FAC1), "e1_glace": fr(VG1),
    "e2_m": fr(M2), "e2_lect": fr(LECT2), "e2_tf": fr(round(TF_BI)), "e2_deb": fr(F(D2).limit_denominator(4)), "e2_fin": fr(F(E2).limit_denominator(4)),
    "e2_duree": fr(F(E2 - D2).limit_denominator(4)), "e2_t1": fr(INST2[0]), "e2_t2": fr(INST2[1]), "e2_t3": fr(INST2[2]),
    "e2_T1": fr(TEMP2[0]), "e2_T3": fr(TEMP2[2]),
    "e3_mer": fr(MER3, 1), "e3_douce": fr(DOUCE3, 1), "e3_reste": fr(RESTE3, 1), "e3_sel": fr(SEL3), "e3_selg": fr(SELG3), "e3_conc": fr(CONC3, 0),
    "e3_ta": fr(-TA3), "e3_deb": fr(F(D3).limit_denominator(4)), "e3_fin": fr(F(E3).limit_denominator(4)), "e3_gel": fr(-round(GEL3)),
    "e3_zero": fr(round(T3)), "e3_eb": fr(T_EBULLITION),
})
# ---------------------------------------------------------------- Textes des exercices, réécrits à partir des seules données
# (chaque «clé» est une valeur recalculée dans specifique_b.py)
pareil(contexte(1), T(r"""À la patinoire, on observe quatre phénomènes, repérés sur le plan ci-dessous.

- A : la surfaceuse étale une fine couche d’eau sur la piste ; quelques minutes plus tard, cette eau est devenue de la glace.
- B : les copeaux de glace raclés sur la piste sont déversés dehors, au soleil ; à midi, il ne reste qu’une petite mare d’eau.
- C : dans la tribune chauffée, de fines gouttes d’eau apparaissent sur la vitre froide qui donne sur la piste.
- D : après la séance, les lames des patins sont mouillées ; posées près du radiateur du vestiaire, elles sont sèches une heure plus tard.

[IMAGE_1]"""), "Ex1 : énoncé")
pareil(posees(1), [T(r"""1. Pour chaque phénomène A, B, C et D, donner l’état de l’eau au départ et à l’arrivée."""),
                   T(r"""2. Nommer chacun de ces quatre changements d’état."""),
                   T(r"""3. Pour chacun, l’eau reçoit-elle de la chaleur ou en cède-t-elle ?"""),
                   T(r"""4. La surfaceuse étale $«e1_eau»$ L d’eau ; $«e1_un»$ L d’eau liquide a une masse de $«e1_un»$ kg. Quelle est la masse de la glace obtenue ? Sachant que $«e1_un»$ kg de glace occupe environ $«e1_fac»$ L, quel est son volume ?""")], "Ex1 : questions")
pareil(etapes(1, 1), [T(r"""A : l’eau étalée est liquide, puis elle devient de la glace, solide. B : les copeaux de glace sont solides, puis ils deviennent de l’eau liquide."""),
                      T(r"""C : l’air de la tribune contient de la vapeur d’eau, un gaz invisible ; sur la vitre, elle devient des gouttes liquides. D : l’eau des lames est liquide, puis elle disparaît dans l’air sous forme de vapeur, un gaz.""")], "Ex1 Q1 : étapes")
pareil(resultat(1, 1), T(r"""A : de liquide à solide. B : de solide à liquide. C : de gaz à liquide. D : de liquide à gaz."""), "Ex1 Q1 : résultat")
pareil(erreur(1, 1), T(r"""Croire que les gouttes de C traversent la vitre depuis la piste. La vitre ne laisse pas passer l’eau : les gouttes viennent de la vapeur d’eau, invisible, contenue dans l’air de la tribune."""), "Ex1 Q1 : erreur fréquente")
pareil(etapes(1, 2), [T(r"""A : de liquide à solide, c’est une solidification. B : de solide à liquide, c’est une fusion."""),
                      T(r"""C : de gaz à liquide, c’est une liquéfaction. D : de liquide à gaz, c’est une vaporisation ; comme elle est lente et se fait à la surface de l’eau, sans bulles, c’est une évaporation.""")], "Ex1 Q2 : étapes")
pareil(resultat(1, 2), T(r"""A : solidification. B : fusion. C : liquéfaction. D : vaporisation, plus précisément une évaporation."""), "Ex1 Q2 : résultat")
pareil(erreur(1, 2), T(r"""Appeler condensation le phénomène C. En physique-chimie, la condensation est le passage direct du gaz au solide, comme le givre ; le passage de la vapeur aux gouttes d’eau liquide s’appelle la liquéfaction."""), "Ex1 Q2 : erreur fréquente")
pareil(etapes(1, 3), [T(r"""B, la fusion : les copeaux reçoivent la chaleur du soleil. D, la vaporisation : l’eau des lames reçoit la chaleur du radiateur."""),
                      T(r"""A, la solidification : l’eau étalée cède de la chaleur à la piste, très froide. C, la liquéfaction : la vapeur d’eau cède de la chaleur à la vitre froide.""")], "Ex1 Q3 : étapes")
pareil(resultat(1, 3), T(r"""L’eau reçoit de la chaleur en B et en D ; elle en cède en A et en C."""), "Ex1 Q3 : résultat")
pareil(erreur(1, 3), T(r"""Dire que l’eau de la surfaceuse reçoit du froid. Le froid n’est pas une chose que l’on reçoit : l’eau cède de la chaleur à la piste, plus froide qu’elle, et c’est pour cela qu’elle se solidifie."""), "Ex1 Q3 : erreur fréquente")
pareil(etapes(1, 4), [T(r"""$«e1_un»$ L d’eau liquide a une masse de $«e1_un»$ kg, donc $«e1_eau»$ L d’eau ont une masse de $«e1_m»$ kg. La masse se conserve : la glace a aussi une masse de $«e1_m»$ kg."""),
                      T(r"""$«e1_un»$ kg de glace occupe environ $«e1_fac»$ L, donc $«e1_m»$ kg de glace occupent environ $«e1_eau» \times «e1_fac» = «e1_glace»$ L.""")], "Ex1 Q4 : étapes")
pareil(resultat(1, 4), T(r"""La glace a une masse de $«e1_m»$ kg, comme l’eau, et un volume d’environ $«e1_glace»$ L : son volume a augmenté."""), "Ex1 Q4 : résultat")
pareil(erreur(1, 4), T(r"""Croire que la glace est plus lourde parce qu’elle prend plus de place. La masse reste de $«e1_m»$ kg : seul le volume augmente, car l’eau est une exception qui gonfle en gelant."""), "Ex1 Q4 : erreur fréquente")
pareil(contexte(2), T(r"""Au club de sciences, avec un adulte, on fait fondre $«e2_m»$ g de bismuth pur, un métal, dans un petit creuset en acier, puis on le laisse refroidir à l’air. Une sonde plongée dans le métal mesure sa température au cours du temps ; on obtient la courbe ci-dessous. De beaux cristaux se forment pendant que le métal devient solide.

[IMAGE_6]"""), "Ex2 : énoncé")
pareil(posees(2), [T(r"""1. Quel changement d’état se produit pendant le palier ? À quelle température environ ?"""),
                   T(r"""2. Combien de temps dure ce changement d’état ?"""),
                   T(r"""3. Dans quel état est le bismuth à $«e2_t1»$ min, à $«e2_t2»$ min et à $«e2_t3»$ min ? Donner sa température environ."""),
                   T(r"""4. Le bismuth est-il un corps pur ? Quelle masse de bismuth solide obtient-on à la fin ?""")], "Ex2 : questions")
pareil(etapes(2, 1), [T(r"""La partie horizontale se trouve sur le trait de $«e2_lect»$ °C : le palier est à environ $«e2_lect»$ °C. Les tables donnent $«e2_tf»$ °C pour le bismuth."""),
                      T(r"""Le métal refroidit : il était liquide au départ, il devient solide. De liquide à solide, c’est une solidification.""")], "Ex2 Q1 : étapes")
pareil(resultat(2, 1), T(r"""Pendant le palier, le bismuth se solidifie, à environ $«e2_lect»$ °C."""), "Ex2 Q1 : résultat")
pareil(erreur(2, 1), T(r"""Appeler fusion ce palier. La courbe descend : le bismuth refroidit et passe de liquide à solide, c’est une solidification. La fusion se produit à la même température, mais quand on chauffe le métal solide."""), "Ex2 Q1 : erreur fréquente")
pareil(etapes(2, 2), [T(r"""La courbe devient horizontale à $«e2_deb»$ min et redescend à $«e2_fin»$ min."""),
                      T(r"""La solidification dure $«e2_fin» - «e2_deb» = «e2_duree»$ min.""")], "Ex2 Q2 : étapes")
pareil(resultat(2, 2), T(r"""La solidification du bismuth dure $«e2_duree»$ minutes."""), "Ex2 Q2 : résultat")
pareil(erreur(2, 2), T(r"""Donner $«e2_fin»$ min, l’instant où le palier se termine. On cherche une durée : c’est la différence entre la fin et le début, soit $«e2_fin» - «e2_deb» = «e2_duree»$ min."""), "Ex2 Q2 : erreur fréquente")
pareil(etapes(2, 3), [T(r"""À $«e2_t1»$ min, avant le palier, le bismuth est liquide, vers $«e2_T1»$ °C. À $«e2_t3»$ min, après le palier, il est solide, vers $«e2_T3»$ °C."""),
                      T(r"""À $«e2_t2»$ min, sur le palier, le bismuth est en train de se solidifier : il est à la fois liquide et solide, à environ $«e2_lect»$ °C.""")], "Ex2 Q3 : étapes")
pareil(resultat(2, 3), T(r"""À $«e2_t1»$ min : liquide, vers $«e2_T1»$ °C. À $«e2_t2»$ min : liquide et solide, vers $«e2_lect»$ °C. À $«e2_t3»$ min : solide, vers $«e2_T3»$ °C."""), "Ex2 Q3 : résultat")
pareil(erreur(2, 3), T(r"""Croire qu’à $«e2_t2»$ min le bismuth est tout liquide ou tout solide. Pendant le palier, le solide se forme peu à peu : les deux états sont présents jusqu’à la fin du palier."""), "Ex2 Q3 : erreur fréquente")
pareil(etapes(2, 4), [T(r"""La courbe présente un palier : la température reste constante pendant la solidification. Le bismuth est donc un corps pur."""),
                      T(r"""Il n’y a ni ajout ni perte de métal : la masse se conserve. Les $«e2_m»$ g de bismuth liquide donnent $«e2_m»$ g de bismuth solide.""")], "Ex2 Q4 : étapes")
pareil(resultat(2, 4), T(r"""Le bismuth est un corps pur, car sa courbe présente un palier. On obtient $«e2_m»$ g de bismuth solide."""), "Ex2 Q4 : résultat")
pareil(erreur(2, 4), T(r"""Penser que le métal devient plus léger en refroidissant, ou plus lourd en durcissant. La masse se conserve au cours d’un changement d’état : seul le volume change."""), "Ex2 Q4 : erreur fréquente")
pareil(contexte(3), T(r"""Sur une île sans source d’eau douce, une famille utilise un distillateur solaire (document 1). Le matin, elle verse $«e3_mer»$ kg d’eau de mer dans le bac noir. Le Soleil chauffe l’eau ; de fines gouttes apparaissent sous la vitre, plus froide, puis glissent jusqu’à la gouttière, qui remplit le bidon. Le soir, le bidon contient $«e3_douce»$ kg d’eau. Chaque kilogramme d’eau de mer contient $«e3_sel»$ g de sel dissous.

[IMAGE_11]

Pour vérifier l’eau obtenue, on plonge deux tubes à essais dans un mélange réfrigérant, de la glace pilée et du gros sel vers $-«e3_ta»$ °C : l’un contient de l’eau du bidon, l’autre de l’eau de mer prise le matin. Un thermomètre dans chaque tube donne les courbes 1 et 2 du document 2, sans dire quelle courbe correspond à quel tube.

[IMAGE_12]"""), "Ex3 : énoncé")
pareil(posees(3), [T(r"""1. Nommer les deux changements d’état qui se produisent dans le distillateur. Pourquoi la vitre doit-elle rester plus froide que la vapeur ?"""),
                   T(r"""2. Toute l’eau évaporée est recueillie dans le bidon. Quelle masse d’eau reste dans le bac le soir ?"""),
                   T(r"""3. Le sel ne s’évapore pas. Quelle masse de sel reste dans le bac le soir ? L’eau du bac est-elle alors plus salée ou moins salée que le matin ?"""),
                   T(r"""4. Associer chaque courbe du document 2 à son tube. Lequel contient un corps pur ? Justifier.""")], "Ex3 : questions")
pareil(etapes(3, 1), [T(r"""L’eau de mer, liquide, reçoit la chaleur du Soleil et devient de la vapeur d’eau, un gaz : c’est une vaporisation. Elle est lente et se fait à la surface de l’eau, sans bulles : c’est une évaporation."""),
                      T(r"""La vapeur d’eau touche la vitre, plus froide : elle lui cède de la chaleur et redevient liquide, en gouttes. De gaz à liquide, c’est une liquéfaction.""")], "Ex3 Q1 : étapes")
pareil(resultat(3, 1), T(r"""Une vaporisation (évaporation) dans le bac, puis une liquéfaction sous la vitre. La vitre doit rester plus froide pour que la vapeur lui cède de la chaleur et se liquéfie."""), "Ex3 Q1 : résultat")
pareil(erreur(3, 1), T(r"""Croire que l’eau doit bouillir pour donner de la vapeur. L’eau du bac n’atteint pas $«e3_eb»$ °C : elle s’évapore lentement à sa surface, comme une mare qui sèche au soleil."""), "Ex3 Q1 : erreur fréquente")
pareil(etapes(3, 2), [T(r"""Le bidon contient $«e3_douce»$ kg d’eau : le bac a donc perdu $«e3_douce»$ kg."""),
                      T(r"""Il reste $«e3_mer» - «e3_douce» = «e3_reste»$ kg d’eau de mer dans le bac.""")], "Ex3 Q2 : étapes")
pareil(resultat(3, 2), T(r"""Le soir, il reste $«e3_reste»$ kg d’eau de mer dans le bac."""), "Ex3 Q2 : résultat")
pareil(erreur(3, 2), T(r"""Penser que l’eau évaporée a disparu. La vapeur s’est liquéfiée sous la vitre et se retrouve dans le bidon : matin et soir, le total vaut toujours $«e3_mer»$ kg."""), "Ex3 Q2 : erreur fréquente")
pareil(etapes(3, 3), [T(r"""Chaque kilogramme d’eau de mer contient $«e3_sel»$ g de sel : $«e3_mer»$ kg en contiennent $«e3_mer» \times «e3_sel» = «e3_selg»$ g. Ces $«e3_selg»$ g restent dans le bac."""),
                      T(r"""Le soir, les $«e3_selg»$ g de sel sont dissous dans $«e3_reste»$ kg d’eau seulement : cela fait $«e3_selg» \div «e3_reste» \approx «e3_conc»$ g de sel par kilogramme, au lieu de $«e3_sel»$ g le matin.""")], "Ex3 Q3 : étapes")
pareil(resultat(3, 3), T(r"""Il reste $«e3_selg»$ g de sel dans le bac. L’eau du bac est plus salée que le matin : environ $«e3_conc»$ g de sel par kilogramme au lieu de $«e3_sel»$ g."""), "Ex3 Q3 : résultat")
pareil(erreur(3, 3), T(r"""Croire que le sel part avec la vapeur, comme l’eau. Seule l’eau se vaporise : le sel reste dans le bac, et c’est pour cela que l’eau du bidon est douce."""), "Ex3 Q3 : erreur fréquente")
pareil(etapes(3, 4), [T(r"""La courbe 2 présente un palier à $«e3_zero»$ °C, de $«e3_deb»$ min à $«e3_fin»$ min : le liquide du tube se solidifie à température constante. C’est un corps pur, l’eau du bidon."""),
                      T(r"""La courbe 1 n’a pas de palier : le liquide commence à geler vers $-«e3_gel»$ °C et sa température continue de baisser pendant la solidification. C’est un mélange, l’eau de mer, qui contient du sel.""")], "Ex3 Q4 : étapes")
pareil(resultat(3, 4), T(r"""La courbe 2 est celle de l’eau du bidon, un corps pur : elle a un palier à $«e3_zero»$ °C. La courbe 1 est celle de l’eau de mer, un mélange : elle n’a pas de palier."""), "Ex3 Q4 : résultat")
pareil(erreur(3, 4), T(r"""Choisir la courbe qui descend le plus bas ou qui part le plus haut. Ce qui compte est la forme de la courbe : seul un corps pur donne un palier, et l’eau pure se solidifie à $«e3_zero»$ °C."""), "Ex3 Q4 : erreur fréquente")
# ---------------------------------------------------------------- Méthodes, titres et questions : figés
METHODES = [
    'Pour chaque phénomène, on cherche l’état de l’eau avant, puis après. La vapeur d’eau est un gaz invisible : quand on voit de l’eau, elle est liquide ou solide.',
    'Le nom d’un changement d’état se déduit de l’état de départ et de l’état d’arrivée : on les lit sur le triangle des trois états, où chaque flèche porte un nom.',
    'Pour passer du solide au liquide, du liquide au gaz ou du solide au gaz, le corps reçoit de la chaleur ; pour les trois passages inverses, il en cède.',
    'Au cours d’un changement d’état, la masse se conserve, mais le volume change. On calcule donc d’abord la masse de l’eau, puis le volume de la glace avec le volume occupé par $1$ kg.',
    'Le palier est la partie horizontale de la courbe : la température y reste constante, car le corps change d’état. On lit sa température sur l’axe vertical, puis on regarde si le corps refroidit ou chauffe.',
    'La durée d’un changement d’état est la différence entre l’instant de la fin du palier et l’instant de son début, lus sur l’axe du temps.',
    'Avant le palier, le corps est encore dans son état de départ ; pendant le palier, les deux états sont présents ; après le palier, il est dans son état d’arrivée. On lit la température sur la courbe à chaque instant.',
    'Un corps pur change d’état à température constante : sa courbe présente un palier. Au cours d’un changement d’état, la masse se conserve.',
    'On suit l’eau depuis le bac jusqu’au bidon, en notant son état à chaque endroit : chaque changement d’état porte le nom tiré de l’état de départ et de l’état d’arrivée.',
    'La masse se conserve au cours des changements d’état : l’eau qui quitte le bac sous forme de vapeur se retrouve tout entière dans le bidon.',
    'Le sel ne s’évapore pas : il reste en entier dans le bac. On calcule sa masse le matin, puis on la compare à la masse d’eau qui reste le soir.',
    'On cherche sur chaque courbe un palier, une partie horizontale : seul un corps pur change d’état à température constante. L’eau pure se solidifie à $0$ °C.',
]
TITRES_ETAPES = [
    'Les phénomènes A et B',
    'Les phénomènes C et D',
    'Les phénomènes A et B',
    'Les phénomènes C et D',
    'L’eau reçoit de la chaleur',
    'L’eau cède de la chaleur',
    'La masse de la glace',
    'Le volume de la glace',
    'Lire la température du palier',
    'Nommer le changement d’état',
    'Lire le début et la fin du palier',
    'Calculer la durée',
    'Avant et après le palier',
    'Pendant le palier',
    'Corps pur ou mélange',
    'La masse du solide',
    'Dans le bac',
    'Sous la vitre',
    'La masse partie du bac',
    'La masse restée dans le bac',
    'La masse de sel',
    'Plus salée ou moins salée',
    'La courbe 2',
    'La courbe 1',
]
QUESTIONS_POSEES = [
    '1. Pour chaque phénomène A, B, C et D, donner l’état de l’eau au départ et à l’arrivée.',
    '2. Nommer chacun de ces quatre changements d’état.',
    '3. Pour chacun, l’eau reçoit-elle de la chaleur ou en cède-t-elle ?',
    '4. La surfaceuse étale $400$ L d’eau ; $1$ L d’eau liquide a une masse de $1$ kg. Quelle est la masse de la glace obtenue ? Sachant que $1$ kg de glace occupe environ $1{,}09$ L, quel est son volume ?',
    '1. Quel changement d’état se produit pendant le palier ? À quelle température environ ?',
    '2. Combien de temps dure ce changement d’état ?',
    '3. Dans quel état est le bismuth à $2$ min, à $14$ min et à $30$ min ? Donner sa température environ.',
    '4. Le bismuth est-il un corps pur ? Quelle masse de bismuth solide obtient-on à la fin ?',
    '1. Nommer les deux changements d’état qui se produisent dans le distillateur. Pourquoi la vitre doit-elle rester plus froide que la vapeur ?',
    '2. Toute l’eau évaporée est recueillie dans le bidon. Quelle masse d’eau reste dans le bac le soir ?',
    '3. Le sel ne s’évapore pas. Quelle masse de sel reste dans le bac le soir ? L’eau du bac est-elle alors plus salée ou moins salée que le matin ?',
    '4. Associer chaque courbe du document 2 à son tube. Lequel contient un corps pur ? Justifier.',
]
TITRES_QUESTIONS = [
    'Les états de départ et d’arrivée',
    'Les noms des changements d’état',
    'Chaleur reçue ou cédée',
    'La masse et le volume de la glace',
    'Le palier de solidification',
    'La durée de la solidification',
    'L’état du bismuth à trois instants',
    'Corps pur et masse du solide',
    'Les deux changements d’état',
    'La masse d’eau restée dans le bac',
    'Le sel resté dans le bac',
    'Eau pure ou eau de mer',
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
for i_, morceau in ((0, "La vapeur d’eau est un gaz invisible : quand on voit de l’eau, elle est liquide ou solide"),
                    (1, "Le nom d’un changement d’état se déduit de l’état de départ et de l’état d’arrivée"),
                    (2, "Pour passer du solide au liquide, du liquide au gaz ou du solide au gaz, le corps reçoit de la chaleur ; pour les trois passages inverses, "
                        "il en cède"),
                    (3, "Au cours d’un changement d’état, la masse se conserve, mais le volume change"),
                    (4, "la température y reste constante, car le corps change d’état"),
                    (5, "La durée d’un changement d’état est la différence entre l’instant de la fin du palier et l’instant de son début"),
                    (6, "pendant le palier, les deux états sont présents"),
                    (7, "Un corps pur change d’état à température constante : sa courbe présente un palier. Au cours d’un changement d’état, la masse se conserve"),
                    (8, "On suit l’eau depuis le bac jusqu’au bidon"),
                    (9, "l’eau qui quitte le bac sous forme de vapeur se retrouve tout entière dans le bidon"),
                    (10, "Le sel ne s’évapore pas : il reste en entier dans le bac"),
                    (11, "seul un corps pur change d’état à température constante. L’eau pure se solidifie à $0$ °C")):
    ok(morceau in (METHODES[i_] if len(METHODES) > i_ else ""), f"méthode {i_ + 1} : « {morceau[:40]} »")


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
    1: [(EAU1, "L"), (M1, "kg"), (UN1, "L"), (UN1, "kg"), (FAC1, "L"), (FAC1, None), (VG1, "L"), (EAU1, None), (VG1, None)],
    2: [(M2, "g"), (LECT2, "degC"), (round(TF_BI), "degC"), (D2, "min"), (E2, "min"), (E2 - D2, "min"), (D2, None), (E2, None), (E2 - D2, None)]
       + [(t_, "min") for t_ in INST2] + [(TEMP2[0], "degC"), (TEMP2[2], "degC")],
    3: [(MER3, "kg"), (DOUCE3, "kg"), (RESTE3, "kg"), (SEL3, "g"), (SELG3, "g"), (arr(CONC3, 0), "g"), (-TA3, "degC"), (D3, "min"), (E3, "min"),
        (-round(GEL3), "degC"), (round(T3), "degC"), (T_EBULLITION, "degC"), (MER3, None), (DOUCE3, None), (RESTE3, None), (SEL3, None),
        (SELG3, None), (arr(CONC3, 0), None), (1, None), (2, None)],
}


def inventaire(zone, liste, ou):
    si_ok, nus_ok = permis(liste)
    zone = re.sub(r"^\*[^*\n]+\*$", " ", zone, flags=re.M)                        # ligne de thème (relue plus loin)
    zone = re.sub(r"^(?:\d+\. |#### Question \d+ :)", " ", zone, flags=re.M)     # numéros des questions (relus plus loin)
    zone = re.sub(r"\[IMAGE_\d+\]|\{Collège\}", " ", zone)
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


LUS_MIN = {1: 20, 2: 34, 3: 45}
for k in sorted(EN):
    lus_ = inventaire(EN[k] + CO[k], NOMBRES[k], f"Ex{k}")
    ok(lus_ >= LUS_MIN[k], f"Ex{k} : {lus_} nombres relus")
# lettres des phénomènes : A, B, C et D, dans l'énoncé de l'exercice 1 seulement
ok(re.findall(r"^- ([A-Z]) : ", EN[1], re.M) == ["A", "B", "C", "D"] and not re.findall(r"^- [A-Z] : ", EN[2] + EN[3], re.M), "Ex1 : phénomènes A, B, C et D")
# classes citées : la 5e seulement (sauf le paragraphe des liens, qui annonce la suite en 4e)
CLASSES = r"\b(CP|CE1|CE2|CM1|CM2|Sixième|6e|Cinquième|5e|Quatrième|4e|Troisième|3e|Seconde|2de|Première|1re|Terminale|Tle)\b"
for champ in ("titre", "titreSeo", "titreCourt", "description", "chapo", "resume", "theme"):
    classes = re.findall(CLASSES, INFO[champ])
    ok(set(classes) <= {"5e"}, f"{champ} : classes citées {classes}")
ok("5e" in INFO["titre"] and "5e" in INFO["titreSeo"] and INFO["theme"].startswith("5e · "), "la 5e dans le titre, le titre Google et le thème")
LIENS = ("Le [tableau des masses volumiques des matériaux](/ressources-gratuites/physique-chimie/masse-volumique-des-materiaux/) donne celles de la glace, "
         "de l’eau et des métaux, les [exercices corrigés sur la masse volumique](/ressources-gratuites/exercices-corriges-physique-chimie/masse-volumique-4e/) "
         "prolongent ce travail en 4e, et les [exercices sur le circuit électrique](/ressources-gratuites/exercices-corriges-physique-chimie/circuit-electrique-5e/) "
         "complètent le programme de 5e.")
ok(LIENS in CORPS, "paragraphe des liens : texte des liens")
ok(not re.findall(CLASSES, CORPS.replace(LIENS, "")), "classes citées dans la page")
# ce que les liens annoncent : la glace, l'eau et les métaux dans le tableau ; la masse volumique en 4e ; le circuit en 5e
PAGE_ = lambda s_: (FRONT / "contenu" / s_ / "formulaire.md").read_text(encoding="utf-8")     # noqa: E731
MV_, MV4_, CE_ = (PAGE_(s_) for s_ in ("physique-chimie/masse-volumique-des-materiaux", "exercices-corriges-physique-chimie/masse-volumique-4e",
                                       "exercices-corriges-physique-chimie/circuit-electrique-5e"))
ok(all(m_ in MV_.lower() for m_ in ("glace (917)", "eau douce", "étain")) and round(RHO_GLACE * 1000) == 917,
   "lien : le tableau des masses volumiques donne la glace (917 kg/m³, la valeur utilisée ici), l’eau et des métaux")
ok('"section": "4e"' in MV4_ and "masse volumique" in MV4_ and '"section": "5e"' in CE_, "liens : contenu et classe des pages liées")
# physique : ce que disent les corrigés
for morceau, ou_ in (("La vitre ne laisse pas passer l’eau : les gouttes viennent de la vapeur d’eau, invisible, contenue dans l’air de la tribune", CO[1]),
                     ("En physique-chimie, la condensation est le passage direct du gaz au solide", CO[1]),
                     ("comme elle est lente et se fait à la surface de l’eau, sans bulles, c’est une évaporation", CO[1]),
                     ("Le froid n’est pas une chose que l’on reçoit", CO[1]),
                     ("car l’eau est une exception qui gonfle en gelant", CO[1]),
                     ("Le métal refroidit : il était liquide au départ, il devient solide", CO[2]),
                     ("La fusion se produit à la même température, mais quand on chauffe le métal solide", CO[2]),
                     ("il est à la fois liquide et solide", CO[2]), ("Le bismuth est donc un corps pur", CO[2]),
                     ("La masse se conserve au cours d’un changement d’état : seul le volume change", CO[2]),
                     ("elle lui cède de la chaleur et redevient liquide, en gouttes", CO[3]),
                     ("La vitre doit rester plus froide pour que la vapeur lui cède de la chaleur et se liquéfie", CO[3]),
                     ("elle s’évapore lentement à sa surface", CO[3]), ("La vapeur s’est liquéfiée sous la vitre et se retrouve dans le bidon", CO[3]),
                     ("Seule l’eau se vaporise : le sel reste dans le bac", CO[3]),
                     ("sa température continue de baisser pendant la solidification. C’est un mélange, l’eau de mer, qui contient du sel", CO[3])):
    ok(morceau in ou_, f"physique des corrigés : « {morceau[:60]} »")

# ---------------------------------------------------------------- Réponses : celles du calcul
DE_A = {"solide": "solide", "liquide": "liquide", "gaz": "gaz"}
ok(resultat(1, 1) == " ".join(f"{l_} : de {PHEN[l_][0]} à {PHEN[l_][1]}." for l_ in "ABCD"), "Ex1 Q1 : états ≠ phénomènes")
ok(resultat(1, 2) == "A : solidification. B : fusion. C : liquéfaction. D : vaporisation, plus précisément une évaporation."
   and all(f"{l_} : {NOMS1[l_]}" in resultat(1, 2) for l_ in "ABCD"), "Ex1 Q2 : noms ≠ cours du site")
REC1 = [l_ for l_ in "ABCD" if CHAL1[l_]]
CED1 = [l_ for l_ in "ABCD" if not CHAL1[l_]]
ok(resultat(1, 3) == f"L’eau reçoit de la chaleur en {REC1[0]} et en {REC1[1]} ; elle en cède en {CED1[0]} et en {CED1[1]}." and len(REC1) == len(CED1) == 2,
   "Ex1 Q3 : chaleur reçue ou cédée ≠ calcul")
ok("comme l’eau, et un volume d’environ" in resultat(1, 4) and "son volume a augmenté" in resultat(1, 4) and VG1 > M1, "Ex1 Q4 : masse conservée, volume augmenté")
ok(resultat(2, 1).startswith("Pendant le palier, le bismuth se solidifie") and P2 and P2[0][1] > T2, "Ex2 Q1 : solidification (le bismuth refroidit)")
ok(resultat(2, 3) == f"À ${fr(INST2[0])}$ min : {ETAT2[0]}, vers ${fr(TEMP2[0])}$ °C. À ${fr(INST2[1])}$ min : {ETAT2[1]}, vers ${fr(LECT2)}$ °C. "
   f"À ${fr(INST2[2])}$ min : {ETAT2[2]}, vers ${fr(TEMP2[2])}$ °C.", "Ex2 Q3 : états et températures ≠ courbe")
ok(resultat(2, 4).startswith("Le bismuth est un corps pur, car sa courbe présente un palier.") and E2 - D2 > 0, "Ex2 Q4 : corps pur")
ok(resultat(3, 1).startswith("Une vaporisation (évaporation) dans le bac, puis une liquéfaction sous la vitre.")
   and NOMS_CH[("liquide", "gaz")] == "vaporisation" and NOMS_CH[("gaz", "liquide")] == "liquéfaction", "Ex3 Q1 : les deux changements d’état")
ok("plus salée que le matin" in resultat(3, 3) and CONC3 > SEL3, "Ex3 Q3 : plus salée")
EAU_DE = {PUR3: "l’eau du bidon, un corps pur", MEL3: "l’eau de mer, un mélange"}
ok(resultat(3, 4) == f"La courbe {PUR3} est celle de {EAU_DE.get(PUR3)} : elle a un palier à $0$ °C. La courbe {MEL3} est celle de {EAU_DE.get(MEL3)} : "
   "elle n’a pas de palier.", "Ex3 Q4 : courbes ≠ lecture des courbes")
ok(f"La courbe {PUR3} présente un palier" in CO[3] and f"La courbe {MEL3} n’a pas de palier" in CO[3], "Ex3 Q4 : étapes ≠ lecture des courbes")
TEXTES = {
    'plan-de-la-patinoire': ['surfaceuse', 'piste', 'A', 'tribune chauffée', 'vitre', 'C', 'dehors', 'B', 'vestiaires', 'D'],
    'etats-de-depart-et-d-arrivee': ['A', 'liquide', 'solide', 'B', 'solide', 'liquide', 'C', 'gaz', 'liquide', 'D', 'liquide', 'gaz', 'départ',
                                     'arrivée', 'eau étalée, puis glace', 'copeaux, puis eau', 'vapeur de l’air, puis gouttes',
                                     'eau des lames, puis vapeur'],
    'noms-des-changements-d-etat': ['fusion', 'B', 'solidification', 'A', 'sublimation', 'condensation', 'vaporisation', 'D', 'liquéfaction', 'C',
                                    'solide', 'liquide', 'gaz'],
    'chaleur-recue-ou-cedee': ['fusion', 'B', 'solidification', 'A', 'sublimation', 'condensation', 'vaporisation', 'D', 'liquéfaction', 'C',
                               'solide', 'liquide', 'gaz', 'le corps reçoit de la chaleur', 'le corps cède de la chaleur'],
    'masse-et-volume-de-la-glace': ['eau', '$400$ kg', 'glace', '$400$ kg', 'eau', '$400$ L', 'glace', '$436$ L', 'masse : elle se conserve',
                                    'volume : il augmente', 'échelle : $1{,}2$ cm pour $100$ kg ou $100$ L'],
    'courbe-de-refroidissement-du-bismuth': ['$0$', '$4$', '$8$', '$12$', '$16$', '$20$', '$24$', '$28$', '$32$', '$160$', '$200$', '$240$', '$280$',
                                             '$320$', '$360$', '$t$ (min)', 'température (°C)'],
    'palier-de-solidification-du-bismuth': ['$0$', '$4$', '$8$', '$12$', '$16$', '$20$', '$24$', '$28$', '$32$', '$160$', '$200$', '$240$', '$280$',
                                            '$320$', '$360$', '$t$ (min)', 'température (°C)', 'palier : environ $270$ °C',
                                            'palier : environ $270$ °C', 'solidification', 'solidification', 'liquide', 'liquide', 'solide',
                                            'solide'],
    'duree-de-la-solidification': ['$0$', '$4$', '$8$', '$12$', '$16$', '$20$', '$24$', '$28$', '$32$', '$160$', '$200$', '$240$', '$280$', '$320$',
                                   '$360$', '$t$ (min)', 'température (°C)', '$26 - 4 = 22$ min', 'la solidification dure', 'la solidification dure'],
    'etats-du-bismuth-a-trois-instants': ['$0$', '$4$', '$8$', '$12$', '$16$', '$20$', '$24$', '$28$', '$32$', '$160$', '$200$', '$240$', '$280$',
                                          '$320$', '$360$', '$t$ (min)', 'température (°C)', 'à $2$ min : liquide', 'à $14$ min : liquide et solide',
                                          'à $30$ min : solide'],
    'corps-pur-et-masse-conservee': ['$0$', '$4$', '$8$', '$12$', '$16$', '$20$', '$24$', '$28$', '$32$', '$160$', '$200$', '$240$', '$280$',
                                     '$320$', '$360$', '$t$ (min)', 'température (°C)', 'palier : corps pur', 'palier : corps pur',
                                     'avant : $150$ g de bismuth liquide', 'après : $150$ g de bismuth solide'],
    'distillateur-solaire': ['eau de mer', 'bac noir', 'vitre', 'gouttière', 'bidon', 'Soleil'],
    'courbes-de-refroidissement-des-deux-tubes': ['$0$', '$5$', '$10$', '$15$', '$20$', '$25$', '$30$', '$-20$', '$-16$', '$-12$', '$-8$', '$-4$',
                                                  '$0$', '$4$', '$8$', '$12$', '$16$', '$20$', '$24$', '$t$ (min)', 'température (°C)', 'courbe 1',
                                                  'courbe 1', 'courbe 2', 'courbe 2'],
    'vaporisation-et-liquefaction-dans-le-distillateur': ['vaporisation', 'liquéfaction sur la vitre', 'chaleur cédée à l’air',
                                                          'chaleur reçue du Soleil'],
    'masses-du-matin-et-du-soir': ['matin', 'soir', 'eau de mer : $12{,}0$ kg', 'bidon : $3{,}5$ kg', 'bac : $8{,}5$ kg',
                                   'échelle : $0{,}5$ cm pour $1$ kg'],
    'le-sel-reste-dans-le-bac': ['matin : $12{,}0$ kg d’eau de mer', 'soir : $8{,}5$ kg d’eau de mer', '$35$ g de sel par kg',
                                 'environ $49$ g par kg', 'les mêmes $420$ g de sel, dans moins d’eau'],
    'eau-pure-et-eau-de-mer': ['$0$', '$5$', '$10$', '$15$', '$20$', '$25$', '$30$', '$-20$', '$-16$', '$-12$', '$-8$', '$-4$', '$0$', '$4$', '$8$',
                               '$12$', '$16$', '$20$', '$24$', '$t$ (min)', 'température (°C)', 'courbe 1', 'courbe 1', 'courbe 2', 'courbe 2',
                               'courbe 2 : eau du bidon, palier à $0$ °C, corps pur', 'courbe 1 : eau de mer, pas de palier, mélange',
                               'l’eau de mer commence à geler vers $-2$ °C'],
    'carte-exercices-changements-d-etat': ['Les changements d’état', 'Exercices corrigés · 5e', 'À la patinoire', 'Les cristaux de bismuth',
                                           'Synthèse : le distillateur solaire'],
}
ok(list(TEXTES) == noms_fig, "figures : liste ou ordre ≠ TEXTES")
for nom, attendus in TEXTES.items():
    ok(textes(code.get(nom, "")) == attendus, f"{nom} : textes du schéma ≠ attendus ({textes(code.get(nom, ''))[:4]}…)")
NFIG = 17
CODE = [code.get(n_, "") for n_ in noms_fig] + [""] * (NFIG - len(noms_fig))
NOM = noms_fig + [""] * (NFIG - len(noms_fig))
ok(len(noms_fig) == NFIG, f"{NFIG} figures")
GRIS, MASSE_C = "otMuted", "otGreenDark"
COUL_ETAT = {"solide": "cSolide", "liquide": "cLiquide", "gaz": "cGaz"}


def couleur(n_):
    m_ = re.search(r"text=([^,\]]+)", n_[0])
    return m_.group(1) if m_ else ""


def chemins(c_):
    """Lignes brisées « (a) -- (b) -- … » : (options, points, fermée)."""
    res = []
    for m_ in re.finditer(rf"\\(?:draw|fill)\[({OPT})\] (\({NBX},{NBX}\)(?: -- \({NBX},{NBX}\))+)( -- cycle)?;", c_):
        pts_ = [(float(x_), float(y_)) for x_, y_ in re.findall(PT, m_.group(2))]
        res.append((m_.group(1), pts_, bool(m_.group(m_.re.groups))))
    return res


def nommes(c_):
    return {n_: (o_, float(x_), float(y_), t_) for o_, n_, x_, y_, t_ in re.findall(rf"\\node\[([^\]]*)\] \((\w+)\) at {PT} \{{(.*)\}};$", c_, re.M)
            if "opacity=0" not in o_}          # les nœuds invisibles ne servent qu'à mesurer les pastilles blanches


def d_seg(p_, a, b):
    ax, ay = a
    bx, by = b
    px, py = p_
    L2 = (bx - ax) ** 2 + (by - ay) ** 2
    u = 0 if L2 == 0 else max(0, min(1, ((px - ax) * (bx - ax) + (py - ay) * (by - ay)) / L2))
    return math.hypot(px - ax - u * (bx - ax), py - ay - u * (by - ay))


def d_poly(p_, pts_):
    return min((d_seg(p_, a, b) for a, b in zip(pts_, pts_[1:])), default=99)


def d_rect(p_, r_):
    _, x1, y1, x2, y2 = r_
    dx = max(min(x1, x2) - p_[0], 0, p_[0] - max(x1, x2))
    dy = max(min(y1, y2) - p_[1], 0, p_[1] - max(y1, y2))
    return math.hypot(dx, dy)


def pos_axe(c_, ancre):
    g_ = grad(c_, ancre)
    if len(g_) < 2:
        return lambda v_: 0.0
    (v0, p0), (v1, p1) = g_[0], g_[-1]
    return lambda v_: p0 + (p1 - p0) * (float(v_) - v0) / (v1 - v0)


def boites_etats(c_):
    res = []
    for r_ in rectangles(c_):
        m_ = re.search(r"fill=(cSolide|cLiquide|cGaz)!18", r_[0])
        if m_:
            etat_ = {v_: k_ for k_, v_ in COUL_ETAT.items()}[m_.group(1)]
            res.append((etat_, r_))
    return res


# --- figures 3 et 4 : triangle des changements d'état
def triangle(rang):
    c_ = CODE[rang]
    bx = boites_etats(c_)
    ok(sorted(e_ for e_, _ in bx) == sorted(ETATS3), f"{NOM[rang]} : une boîte par état")
    noms_ = nommes(c_)
    fl_ = [s_ for s_ in segments(c_) if ("Stealth" in s_[0] or s_[0] in ("chaud", "froid")) and min(s_[2], s_[4]) > 0]      # sans la légende
    vus = {}
    for o_, x1, y1, x2, y2 in fl_:
        dep = min(bx, key=lambda b_: d_rect((x1, y1), b_[1]))
        arr_ = min(bx, key=lambda b_: d_rect((x2, y2), b_[1]))
        ok(d_rect((x1, y1), dep[1]) < 0.12 and d_rect((x2, y2), arr_[1]) < 0.12 and dep[0] != arr_[0], f"{NOM[rang]} : flèche d’une boîte à une autre")
        lab = min(noms_.values(), key=lambda n_: d_seg((n_[1], n_[2]), (x1, y1), (x2, y2)))
        vus[(dep[0], arr_[0])] = (o_, lab)
    ok(set(vus) == set(NOMS_CH) and len(fl_) == 6, f"{NOM[rang]} : six flèches, une par changement d’état")
    for (a_, b_), (o_, lab) in vus.items():
        ok(lab[3] == NOMS_CH.get((a_, b_)), f"{NOM[rang]} : flèche {a_} → {b_} nommée « {lab[3]} »")
        nom_ = NOMS_CH.get((a_, b_), "")
        if rang == 2:
            att = "otNavy" if nom_ in NOMS1.values() else GRIS
            ok(o_.startswith(att + ",") and couleur(lab) == att, f"{NOM[rang]} : {nom_} en {att}")
        else:
            att = "cChaud" if nom_ in RECOIT else "cFroid"
            ok(o_ == {"cChaud": "chaud", "cFroid": "froid"}[att] and couleur(lab) == att, f"{NOM[rang]} : {nom_} en {att}")
    # lettres des phénomènes accrochées au nom de leur changement d'état
    lettres = re.findall(r"at \(\[xshift=(-?2\.8mm)\](n\w+)\.(east|west)\) \{([A-D])\};", c_)
    ronds = re.findall(r"\(\[xshift=(-?2\.8mm)\](n\w+)\.(east|west)\) circle \(0\.2\);", c_)
    ok(sorted(l_[3] for l_ in lettres) == list("ABCD") and sorted(r_ for r_ in ronds) == sorted(l_[:3] for l_ in lettres), f"{NOM[rang]} : quatre pastilles A à D")
    for d_, ref, cote, l_ in lettres:
        ok(noms_.get(ref, ("", 0, 0, ""))[3] == NOMS1.get(l_) and (d_.startswith("-") == (cote == "west")), f"{NOM[rang]} : pastille {l_} sur « {NOMS1.get(l_)} »")


triangle(2)
triangle(3)
T4 = textes(CODE[3])
ok("le corps reçoit de la chaleur" in T4 and "le corps cède de la chaleur" in T4, f"{NOM[3]} : légende")
for o_, x1, y1, x2, y2 in segments(CODE[3]):
    if x1 < 0.5 and y1 < 0:
        lg = min((n_ for n_ in noeuds(CODE[3]) if n_[3].startswith("le corps")), key=lambda n_: abs(n_[2] - y1))
        ok(("reçoit" in lg[3]) == (o_ == "chaud") and couleur(lg) == {"chaud": "cChaud", "froid": "cFroid"}.get(o_), f"{NOM[3]} : légende « {lg[3]} »")

# --- figure 2 : tableau des états de départ et d'arrivée
bx2 = boites_etats(CODE[1])
lignes2 = {}
for o_, x_, y_, r_ in cercles(CODE[1]):
    let = next((n_[3] for n_ in noeuds(CODE[1]) if proche(n_[1], x_) and proche(n_[2], y_) and n_[3] in ("A", "B", "C", "D")), "")
    rang_ = sorted((b_ for b_ in bx2 if proche((b_[1][2] + b_[1][4]) / 2, y_)), key=lambda b_: b_[1][1])
    lignes2[let] = tuple(e_ for e_, _ in rang_)
ok(lignes2 == PHEN, f"{NOM[1]} : états de départ et d’arrivée ({lignes2})")
ok(len([s_ for s_ in segments(CODE[1]) if "Stealth" in s_[0] and s_[3] > s_[1]]) == 4, f"{NOM[1]} : quatre flèches, du départ vers l’arrivée")

# --- figure 1 : plan de la patinoire, chaque pastille près de son phénomène
c0 = CODE[0]
OBJ = {}
bande = [r_ for r_ in rectangles(c0) if r_[0] == "cLiquide!30"]
OBJ["A"] = ((bande[0][1] + bande[0][3]) / 2, (bande[0][2] + bande[0][4]) / 2) if bande else (99, 99)
tas = [p_ for o_, p_, f_ in chemins(c0) if "fill=cSolide!12" in o_ and f_]
OBJ["B"] = (sum(x for x, _ in tas[0][:3]) / 3, sum(y for _, y in tas[0][:3]) / 3) if tas else (99, 99)
gouttes0 = [(x_, y_) for o_, x_, y_, r_ in cercles(c0) if o_ == "cLiquide" and y_ > 2.9]
OBJ["C"] = (max(x for x, _ in gouttes0), gouttes0[0][1]) if gouttes0 else (99, 99)
patin = [p_ for o_, p_, f_ in chemins(c0) if "fill=otInk!10" in o_ and f_]
OBJ["D"] = (sum(x for x, _ in patin[0]) / len(patin[0]), sum(y for _, y in patin[0]) / len(patin[0])) if patin else (99, 99)
for o_, x_, y_, r_ in cercles(c0):
    if o_.startswith("otNavy"):
        let = next((n_[3] for n_ in noeuds(c0) if proche(n_[1], x_) and proche(n_[2], y_)), "")
        proches = sorted(OBJ, key=lambda k_: math.dist((x_, y_), OBJ[k_]))
        ok(let in OBJ and proches[0] == let and math.dist((x_, y_), OBJ[let]) < 1.0, f"{NOM[0]} : pastille {let} près de son phénomène")
ok(len(gouttes0) >= 4 and all(abs(y_ - gouttes0[0][1]) < 0.01 for _, y_ in gouttes0), f"{NOM[0]} : gouttes alignées sur la vitre")
vitre0 = [s_ for s_ in segments(c0) if s_[0].startswith("cSolide!60")]
ok(len(vitre0) == 1 and all(0 < y_ - vitre0[0][2] < 0.2 and vitre0[0][1] < x_ < vitre0[0][3] for x_, y_ in gouttes0),
   f"{NOM[0]} : gouttes du côté de la tribune, contre la vitre")
tribune = [r_ for r_ in rectangles(c0) if re.search(r"fill=otInk!5(?:,|$)", r_[0])]
ok(tribune and vitre0 and min(tribune[0][2], tribune[0][4]) > vitre0[0][2], f"{NOM[0]} : la tribune est derrière la vitre")

# --- figure 5 : barres de masse et de volume, à l'échelle écrite
c4 = CODE[4]
ech4 = re.search(r"échelle : \$(\d+(?:\{,\}\d+)?)\$ cm pour \$(\d+)\$ kg ou \$\2\$ L", " ".join(textes(c4)))
K4 = F(ech4.group(1).replace("{,}", ".")) / int(ech4.group(2)) if ech4 else F(1)
barres4 = [(r_[0].split(",")[0], abs(r_[3] - r_[1]), (r_[2] + r_[4]) / 2, max(r_[1], r_[3])) for r_ in rectangles(c4) if "!45" in r_[0]]
ATT4 = [(MASSE_C, M1, "kg"), (MASSE_C, M1, "kg"), ("cVolume", EAU1, "L"), ("cVolume", VG1, "L")]
ok(len(barres4) == 4, f"{NOM[4]} : quatre barres")
for (coul_, long_, yc, xd), (ca, va, ua), nm_ in zip(sorted(barres4, key=lambda b_: -b_[2]), ATT4, ("eau", "glace", "eau", "glace")):
    ok(coul_ == ca and abs(F(str(round(long_, 3))) - va * K4) < F(1, 500), f"{NOM[4]} : barre de {va} {ua} à l’échelle")
    lab = [n_ for n_ in noeuds(c4) if proche(n_[2], yc) and n_[1] > xd]
    ok(lab and lab[0][3] == f"${fr(va)}$ {ua}" and couleur(lab[0]) == ca, f"{NOM[4]} : valeur de la barre {va} {ua}")
    nomb = [n_ for n_ in noeuds(c4) if proche(n_[2], yc) and n_[1] < xd - 1]
    ok(len(nomb) == 1 and nomb[0][3] == nm_, f"{NOM[4]} : barre « {nm_} »")

# --- figures 6 à 10 : la courbe du bismuth, la même partout
C5 = [courbes(CODE[r_], "otInk") for r_ in range(5, 10)]
ok(all(c_ == C5[0] and len(c_) == 1 for c_ in C5), "Ex2 : la même courbe dans les cinq figures")
for r_ in range(5, 10):
    c_ = CODE[r_]
    gx_, gy_ = pos_axe(c_, "north"), pos_axe(c_, "east")
    P_ = lire_courbe(c_, "otInk", NOM[r_])
    ok(P_ == P2, f"{NOM[r_]} : courbe ≠ celle de l’énoncé")
    ok("line width=0.7pt" in c_ and grad(c_, "east")[0][0] > 0, f"{NOM[r_]} : axe des températures coupé (il ne commence pas à 0)")
    grille = [s_ for s_ in segments(c_) if s_[0].startswith("otInk!12")]
    ok(len([s_ for s_ in grille if proche(s_[1], s_[3])]) >= 15 and len([s_ for s_ in grille if proche(s_[2], s_[4])]) >= 15, f"{NOM[r_]} : quadrillage")
    if r_ in (6, 9):
        bd = [s_ for s_ in segments(c_) if s_[0].startswith("cPalier, line width=6pt")]
        ok(len(bd) == 1 and proche(bd[0][1], gx_(D2)) and proche(bd[0][3], gx_(E2)) and proche(bd[0][2], gy_(T2)) and proche(bd[0][4], gy_(T2)),
           f"{NOM[r_]} : palier surligné de {D2} à {E2} min")
c6 = CODE[6]
gx6, gy6 = pos_axe(c6, "north"), pos_axe(c6, "east")
lect = [s_ for s_ in segments(c6) if s_[0].startswith("cPalier, line width=1pt")]
ok(len(lect) == 1 and proche(lect[0][1], gx6(D2)) and proche(lect[0][3], gx6(0)) and proche(lect[0][2], gy6(T2)), f"{NOM[6]} : lecture du palier sur l’axe")
N6 = {n_[3]: n_ for n_ in noeuds(c6)}
pal6 = N6.get(f"palier : environ ${fr(LECT2)}$ °C", ("", 0, 0, ""))
ok(pal6[2] > gy6(T2) and gx6(D2) < pal6[1] < gx6(E2) and N6.get("solidification", ("", 0, 99, ""))[2] < gy6(T2), f"{NOM[6]} : textes au-dessus et au-dessous du palier")


def x_courbe(pts_, T_, branche):
    """Abscisse dessinée où la courbe passe à la température T_, avant (branche 0) ou après (branche 1) le palier."""
    for (a, ya), (b, yb) in zip(pts_, pts_[1:]):
        if (b <= D2 if branche == 0 else a >= E2) and min(ya, yb) <= T_ <= max(ya, yb) and ya != yb:
            return a + (b - a) * (T_ - ya) / (yb - ya)
    return float("nan")


liq6, sol6 = N6.get("liquide", ("", 0, 0, "")), N6.get("solide", ("", 0, 0, ""))
ok(couleur(liq6) == "cLiquide" and "anchor=west" in liq6[0] and liq6[2] > gy6(T2)
   and liq6[1] > gx6(x_courbe(P2, T2 + (liq6[2] - gy6(T2)) / (gy6(T2 + 1) - gy6(T2)), 0)), f"{NOM[6]} : « liquide » à droite de la branche liquide")
ok(couleur(sol6) == "cSolide" and "anchor=east" in sol6[0] and sol6[2] < gy6(T2)
   and sol6[1] < gx6(x_courbe(P2, T2 + (sol6[2] - gy6(T2)) / (gy6(T2 + 1) - gy6(T2)), 1)), f"{NOM[6]} : « solide » à gauche de la branche solide")
c7 = CODE[7]
gx7, gy7 = pos_axe(c7, "north"), pos_axe(c7, "east")
v7 = [s_ for s_ in segments(c7) if s_[0].startswith("cDuree, line width=1pt, dash")]
ok(sorted(round(s_[1], 3) for s_ in v7) == [round(gx7(D2), 3), round(gx7(E2), 3)] and all(proche(s_[1], s_[3]) and proche(s_[2], gy7(T2)) for s_ in v7),
   f"{NOM[7]} : début et fin du palier marqués")
cote7 = cotes(c7)
lab7 = [n_ for n_ in noeuds(c7) if n_[3] == f"${fr(E2)} - {fr(D2)} = {fr(E2 - D2)}$ min"]
ok(len(cote7) == 1 and proche(cote7[0][1], gx7(D2)) and proche(cote7[0][3], gx7(E2)) and lab7 and proche(lab7[0][1], (gx7(D2) + gx7(E2)) / 2)
   and couleur(lab7[0]) == "cDuree", f"{NOM[7]} : durée cotée entre le début et la fin du palier")
c8 = CODE[8]
gx8, gy8 = pos_axe(c8, "north"), pos_axe(c8, "east")
COUL_ET2 = {"liquide": "cLiquide", "liquide et solide": "cPalier!80!black", "solide": "cSolide"}
pts8 = [(o_, x_, y_) for o_, x_, y_, r_ in cercles(c8) if r_ == 0.09]
ok(len(pts8) == 3, f"{NOM[8]} : trois points")
for (o_, x_, y_), t_, e_ in zip(sorted(pts8, key=lambda p_: p_[1]), INST2, ETAT2):
    ok(proche(x_, gx8(t_)) and abs(y_ - gy8(valeur(P2, float(t_)))) < 0.01 and o_ == COUL_ET2[e_], f"{NOM[8]} : point à {t_} min, sur la courbe, en {COUL_ET2[e_]}")
    lab = [n_ for n_ in noeuds(c8) if n_[3] == f"à ${fr(t_)}$ min : {e_}"]
    ok(lab and couleur(lab[0]) == COUL_ET2[e_], f"{NOM[8]} : légende « à {t_} min : {e_} »")
T9 = textes(CODE[9])
ok(f"avant : ${fr(M2)}$ g de bismuth liquide" in T9 and f"après : ${fr(M2)}$ g de bismuth solide" in T9 and "palier : corps pur" in T9, f"{NOM[9]} : masses et corps pur")

# --- figures 11 et 13 : le distillateur, dessiné dans le bon sens
for r_ in (10, 12):
    c_ = CODE[r_]
    vit = [s_ for s_ in segments(c_) if s_[0].startswith("cSolide!55")]
    ok(len(vit) == 1, f"{NOM[r_]} : une vitre")
    if not vit:
        continue
    _, xa, ya, xb, yb = vit[0]
    vy = lambda x_: ya + (yb - ya) * (x_ - xa) / (xb - xa)        # noqa: E731
    ok(xa < xb and ya > yb, f"{NOM[r_]} : la vitre descend vers la gouttière")
    sol = [s_ for s_ in segments(c_) if s_[0].startswith("otInk!60") and proche(s_[2], s_[4])]
    y0 = sol[0][2] if sol else 0
    murs = [s_ for s_ in segments(c_) if s_[0].startswith("otInk!70") and proche(s_[1], s_[3])]
    ok(any(proche(m_[1], xa) and {round(m_[2], 3), round(m_[4], 3)} == {round(y0, 3), round(ya, 3)} for m_ in murs)
       and any(proche(m_[1], xb) and {round(m_[2], 3), round(m_[4], 3)} == {round(y0, 3), round(yb, 3)} for m_ in murs), f"{NOM[r_]} : parois du sol à la vitre")
    bac = [p_ for o_, p_, f_ in chemins(c_) if o_ == "otInk!85" and f_]
    eau = [q_ for q_ in rectangles(c_) if q_[0] == "cLiquide!55"]
    eau_bac = [q_ for q_ in eau if bac and min(x for x, _ in bac[0]) < q_[1] < q_[3] < max(x for x, _ in bac[0])]
    ok(bac and len(eau_bac) == 1 and min(y for _, y in bac[0]) == y0 and eau_bac[0][4] < max(y for _, y in bac[0]) and xa < bac[0][0][0]
       and max(x for x, _ in bac[0]) < xb, f"{NOM[r_]} : bac noir au sol, sous la vitre, rempli d’eau de mer sous son bord")
    top_eau = eau_bac[0][4] if eau_bac else 0
    gouttes = [(x_, y_) for o_, x_, y_, rr in cercles(c_) if o_ == "cLiquide" and rr == 0.05]
    ok(len(gouttes) >= 4 and all(xa < x_ < xb and 0 < vy(x_) - y_ < 0.15 for x_, y_ in gouttes), f"{NOM[r_]} : gouttes accrochées sous la vitre")
    gt = [p_ for o_, p_, f_ in chemins(c_) if o_ == "otInk!70, line width=1pt" and len(p_) == 3 and proche(p_[0][0], p_[1][0])]
    ok(len(gt) == 1 and proche(gt[0][2][0], xb) and gt[0][0][1] < yb and gt[0][1][1] < gt[0][0][1] and gt[0][1][1] > top_eau,
       f"{NOM[r_]} : gouttière contre la paroi, sous le bas de la vitre")
    bid = [q_ for q_ in rectangles(c_) if "rounded corners=2pt" in q_[0]]
    tuy = [p_ for o_, p_, f_ in chemins(c_) if o_ == "otInk!70, line width=1pt" and len(p_) == 3 and proche(p_[0][0], xb)]
    ok(len(bid) == 1 and len(tuy) == 1 and bid[0][1] > xb and proche(bid[0][2], y0) and bid[0][1] < tuy[0][2][0] < bid[0][3]
       and proche(tuy[0][2][1], bid[0][4]) and tuy[0][0][1] >= tuy[0][2][1] and (gt and gt[0][1][1] < tuy[0][0][1] < gt[0][0][1]),
       f"{NOM[r_]} : tuyau qui part de la gouttière et descend dans le bidon, posé au sol dehors")
    so = [(x_, y_) for o_, x_, y_, rr in cercles(c_) if o_ == "otOrange"]
    ok(len(so) == 1 and so[0][1] > ya, f"{NOM[r_]} : le Soleil au-dessus du distillateur")
    if r_ == 12:
        ch = [s_ for s_ in segments(c_) if s_[0] == "chaud"]
        fr_ = [s_ for s_ in segments(c_) if s_[0] == "froid"]
        ok(len(ch) == 3 and all(abs(s_[2] - top_eau) < 0.15 and s_[4] > s_[2] and proche(s_[1], s_[3]) and s_[4] < vy(s_[1]) for s_ in ch),
           f"{NOM[r_]} : la vapeur monte de l’eau de mer vers la vitre")
        ok(len(fr_) == 1 and 0 < fr_[0][2] - vy(fr_[0][1]) < 0.15 and fr_[0][4] > fr_[0][2], f"{NOM[r_]} : la chaleur cédée sort par la vitre")
        N12 = {n_[3]: n_ for n_ in noeuds(c_)}
        va_ = N12.get("vaporisation", ("", 0, 0, ""))
        ok(couleur(va_) == "cChaud" and top_eau < va_[2] and va_[2] + 0.4 < vy(va_[1] + 2), f"{NOM[r_]} : « vaporisation » entre l’eau et la vitre")
        li_ = N12.get("liquéfaction sur la vitre", ("", 0, 0, ""))
        ok(couleur(li_) == "cFroid" and li_[2] > vy(li_[1]), f"{NOM[r_]} : « liquéfaction » au-dessus de la vitre")
        ok(couleur(N12.get("chaleur cédée à l’air", ("", 0, 0, ""))) == "cFroid" and couleur(N12.get("chaleur reçue du Soleil", ("", 0, 0, ""))) == "cChaud",
           f"{NOM[r_]} : chaleur reçue en rouge, cédée en bleu nuit")

# --- figures 12 et 16 : les deux courbes de l'exercice 3
for r_ in (11, 15):
    c_ = CODE[r_]
    ok(courbes(c_, "cUn") == courbes(DOC3, "cUn") and courbes(c_, "cDeux") == courbes(DOC3, "cDeux"), f"{NOM[r_]} : courbes ≠ document 2")
    gx_, gy_ = pos_axe(c_, "north"), pos_axe(c_, "east")
    cs_ = {1: courbes(c_, "cUn")[0] if courbes(c_, "cUn") else [], 2: courbes(c_, "cDeux")[0] if courbes(c_, "cDeux") else []}
    for n_, coul_ in ((1, "cUn"), (2, "cDeux")):
        lab = [m_ for m_ in noeuds(c_) if m_[3] == f"courbe {n_}" and "anchor=center" in m_[0]]
        ok(lab and couleur(lab[0]) == coul_ and d_poly(lab[0][1:3], cs_[n_]) < d_poly(lab[0][1:3], cs_[3 - n_]) and d_poly(lab[0][1:3], cs_[n_]) > 0.25,
           f"{NOM[r_]} : « courbe {n_} » près de sa courbe, sans la toucher")
    if r_ == 15:
        bd = [s_ for s_ in segments(c_) if s_[0].startswith("cPalier, line width=6pt")]
        ok(len(bd) == 1 and proche(bd[0][1], gx_(D3)) and proche(bd[0][3], gx_(E3)) and proche(bd[0][2], gy_(0)), f"{NOM[r_]} : palier surligné à 0 °C")
        ronds_ = [(x_, y_) for o_, x_, y_, rr in cercles(c_) if o_ == ("cUn" if MEL3 == 1 else "cDeux") and rr == 0.08]
        pt_ = [p_ for p_ in ronds_ if d_poly(p_, cs_[MEL3]) < 0.01]
        ok(len(pt_) == 1 and abs(pt_[0][0] - gx_(lent[0] if lent else 0)) < 0.06, f"{NOM[r_]} : point du début du gel de l’eau de mer, sur sa courbe")
        lg_ = [m_ for m_ in noeuds(c_) if m_[3].startswith("l’eau de mer commence")]
        ok(len(ronds_) == 2 and lg_ and any(abs(p_[0] - lg_[0][1]) < 0.2 and abs(p_[1] - (lg_[0][2] - 0.2)) < 0.05 for p_ in ronds_ if p_ not in pt_),
           f"{NOM[r_]} : le même point devant sa légende")
        T15 = textes(c_)
        ok(f"courbe {PUR3} : eau du bidon, palier à $0$ °C, corps pur" in T15 and f"courbe {MEL3} : eau de mer, pas de palier, mélange" in T15
           and f"l’eau de mer commence à geler vers $-{fr(-round(GEL3))}$ °C" in T15, f"{NOM[r_]} : légende")

# --- figure 14 : masses du matin et du soir, à l'échelle écrite
c13 = CODE[13]
ech13 = re.search(r"échelle : \$(\d+(?:\{,\}\d+)?)\$ cm pour \$1\$ kg", " ".join(textes(c13)))
K13 = F(ech13.group(1).replace("{,}", ".")) if ech13 else F(1)
b13 = sorted((r_ for r_ in rectangles(c13) if r_[0].startswith(MASSE_C)), key=lambda r_: (-r_[2], r_[1]))
ok(len(b13) == 3, f"{NOM[13]} : trois barres")
if len(b13) == 3:
    lg = [F(str(round(abs(r_[3] - r_[1]), 3))) / K13 for r_ in b13]
    ok(lg == [MER3, DOUCE3, RESTE3] and proche(b13[0][1], b13[1][1]) and proche(b13[1][3], b13[2][1]) and proche(b13[2][3], b13[0][3]),
       f"{NOM[13]} : matin {lg[0]} kg ; soir {lg[1]} kg dans le bidon et {lg[2]} kg dans le bac, à la suite, même total")
T13 = textes(c13)
ok(f"eau de mer : ${fr(MER3, 1)}$ kg" in T13 and f"bidon : ${fr(DOUCE3, 1)}$ kg" in T13 and f"bac : ${fr(RESTE3, 1)}$ kg" in T13, f"{NOM[13]} : valeurs")

# --- figure 15 : le sel reste dans le bac
c14 = CODE[14]
bacs = sorted((p_ for o_, p_, f_ in chemins(c14) if o_ == "otInk, line width=1pt" and len(p_) == 4), key=lambda p_: p_[0][0])
eaux = sorted((r_ for r_ in rectangles(c14) if r_[0] == "cLiquide!35"), key=lambda r_: r_[1])
grains = [(x_, y_) for o_, x_, y_, rr in cercles(c14) if o_ == "otInk!70"]
ok(len(bacs) == 2 and len(eaux) == 2, f"{NOM[14]} : deux bacs avec de l’eau")
if len(eaux) == 2:
    fonds_ = [min(y for _, y in b_) for b_ in bacs]
    h_ = [r_[4] - f_ for r_, f_ in zip(eaux, fonds_)]                   # hauteur d'eau depuis le fond du bac
    ok(abs(h_[0] / h_[1] - float(MER3 / RESTE3)) < 0.005, f"{NOM[14]} : hauteurs d’eau proportionnelles aux masses ({h_})")
    dans = [sum(1 for g_ in grains if r_[1] < g_[0] < r_[3] and r_[2] < g_[1] < r_[4]) for r_ in eaux]
    ok(dans[0] == dans[1] >= 10 and sum(dans) == len(grains), f"{NOM[14]} : mêmes grains de sel matin et soir, tous dans l’eau ({dans})")
T14 = textes(c14)
ok(f"${fr(SEL3)}$ g de sel par kg" in T14 and f"environ ${fr(CONC3, 0)}$ g par kg" in T14 and f"les mêmes ${fr(SELG3)}$ g de sel, dans moins d’eau" in T14,
   f"{NOM[14]} : valeurs")

# --- couleurs des textes
for r_ in range(NFIG - 1):
    for n_ in noeuds(CODE[r_]) + list(nommes(CODE[r_]).values()):
        t_, c_ = n_[3], couleur(n_)
        if re.fullmatch(r"\$-?\d+\$|\$t\$ \(min\)|température \(°C\)|échelle : .*|départ|arrivée", t_) or r_ in (0, 10) and t_ not in "ABCD" \
                or r_ == 1 and re.search(r", puis ", t_):
            att = GRIS
        elif t_ in "ABCD" and len(t_) == 1:
            att = "otNavy"
        elif t_ in ETATS3:
            att = COUL_ETAT[t_] + "!70!black" if r_ in (1, 2, 3) else COUL_ETAT[t_]
        elif t_ in ("eau", "glace", "matin", "soir") or t_.startswith(("matin : ", "soir : ")):
            att = "otInk"
        else:
            continue                    # couleurs relues plus haut, figure par figure
        ok(c_ == att, f"{NOM[r_]} : « {t_} » en {c_}, attendu en {att}")
COULEURS = dict(re.findall(r"\\definecolor\{(\w+)\}\{HTML\}\{(\w{6})\}", FIG.PREAMBULE_EXTRA))
ok(len(COULEURS) == 10 and len(set(COULEURS.values())) == len(COULEURS), "couleurs : dix couleurs, toutes différentes")
for c_ in COULEURS:
    ok(any(c_ in x_ for x_ in CODE), f"couleur inutilisée : {c_}")
ok("chaud/.style={cChaud," in FIG.PREAMBULE_EXTRA and "froid/.style={cFroid," in FIG.PREAMBULE_EXTRA, "flèches de chaleur : rouge reçue, bleu nuit cédée")

# --- énoncés : aucune réponse
REPONSES = {
    0: [r"solidification", r"fusion", r"liquéfaction", r"vaporisation", r"évaporation", r"condensation", r"sublimation", r"solide", r"liquide",
        r"gaz", r"vapeur", r"reçoit", r"cède", r"chaleur"],
    5: [r"palier", r"solidification", r"fusion", r"corps pur", r"mélange", r"liquide", r"solide", rf"{fr(E2 - D2)}", rf"{fr(LECT2)}", r"271"],
    10: [r"vaporisation", r"évaporation", r"liquéfaction", r"condensation", r"ébullition", r"chaleur", r"vapeur"],
    11: [r"eau du bidon", r"eau de mer", r"palier", r"corps pur", r"mélange", r"pure", r"sel"],
}
AL_ = {f["nom"]: f["alt"] for f in INFO["figures"]}
for rang_, reps in REPONSES.items():
    tout = " ".join(textes(CODE[rang_])) + " " + AL_.get(NOM[rang_], "")
    for rep in reps:
        ok(not re.search(rf"(?<!\w){rep}(?!\w)", tout, re.I), f"{NOM[rang_]} : l’énoncé donne une réponse ({rep})")

# --- descriptions des images (exactes)
ALTS_ATTENDUS = [
    'Plan de la patinoire avec quatre repères : A sur la bande d’eau que la surfaceuse vient d’étaler sur la piste, B sur le tas de copeaux de glace déversé dehors au soleil, C sur les gouttes de la vitre côté tribune chauffée, D sur le patin aux lames mouillées posé près du radiateur des vestiaires',
    'Tableau des quatre phénomènes : A de liquide à solide, B de solide à liquide, C de gaz à liquide, D de liquide à gaz, avec une couleur pour chaque état',
    'Triangle des trois états, solide, liquide et gaz, relié par six flèches nommées ; les quatre changements des phénomènes sont en bleu marine : A solidification, B fusion, C liquéfaction, D vaporisation ; la sublimation et la condensation sont en gris',
    'Le même triangle en deux couleurs : en rouge la fusion, la vaporisation et la sublimation, où le corps reçoit de la chaleur ; en bleu nuit la solidification, la liquéfaction et la condensation, où il en cède',
    'Barres à la même échelle : la masse vaut 400 kg pour l’eau comme pour la glace, en vert ; le volume passe de 400 L d’eau à 436 L de glace, en brun',
    'Courbe de la température du bismuth en fonction du temps, de 0 à 32 minutes : elle descend de 350 °C, reste horizontale de 4 à 26 minutes, puis redescend jusque vers 175 °C ; l’axe des températures est gradué de 160 à 360 °C',
    'La même courbe avec le palier surligné : il se trouve à environ 270 °C, c’est la solidification ; le bismuth est liquide avant le palier et solide après',
    'Le palier va de 4 minutes à 26 minutes, marqué par deux traits pointillés ; une double flèche sous l’axe du temps indique 26 − 4 = 22 minutes',
    'Trois points sur la courbe : à 2 minutes, vers 310 °C, le bismuth est liquide ; à 14 minutes, sur le palier, il est liquide et solide ; à 30 minutes, vers 200 °C, il est solide',
    'La courbe avec son palier surligné, signe d’un corps pur ; sous le graphique, avant : 150 g de bismuth liquide, après : 150 g de bismuth solide',
    'Coupe du distillateur solaire : un bac noir rempli d’eau de mer, posé au sol sous une vitre inclinée ; des gouttes sont accrochées sous la vitre, une gouttière au bas de la vitre mène par un tuyau à un bidon placé dehors ; le Soleil éclaire l’ensemble',
    'Document 2 : deux courbes de température de 0 à 30 minutes ; la courbe 2 part de 24 °C et reste horizontale à 0 °C de 3 à 19 minutes ; la courbe 1 part de 16 °C et ne cesse de descendre, avec un changement de pente vers −2 °C ; les deux finissent vers −18 °C',
    'Le distillateur avec des flèches rouges qui montent de l’eau de mer, marquées vaporisation, et chaleur reçue du Soleil ; sous la vitre, la liquéfaction, avec une flèche bleu nuit pour la chaleur cédée à l’air',
    'Deux barres à la même échelle : le matin, 12,0 kg d’eau de mer ; le soir, 3,5 kg dans le bidon et 8,5 kg dans le bac, soit toujours 12,0 kg en tout',
    'Deux bacs avec les mêmes grains de sel : le matin dans 12,0 kg d’eau de mer, 35 g de sel par kg ; le soir dans 8,5 kg seulement, environ 49 g par kg ; les mêmes 420 g de sel, dans moins d’eau',
    'Le document 2 annoté : le palier de la courbe 2 à 0 °C est surligné, c’est l’eau du bidon, un corps pur ; un point marque le début du gel de la courbe 1 vers −2 °C, c’est l’eau de mer, un mélange sans palier',
    'Aperçu : exercices corrigés sur les changements d’état en 5e, avec une courbe de refroidissement et son palier',
]
ok([f["alt"] for f in INFO["figures"]] == ALTS_ATTENDUS, "descriptions des images ≠ attendues")
for i_, m_ in ((1, ", ".join(f"{l_} de {a_} à {b_}" for l_, (a_, b_) in sorted(PHEN.items()))),
               (2, ", ".join(f"{l_} {NOMS1[l_]}" for l_ in sorted(NOMS1))),
               (3, "en rouge la fusion, la vaporisation et la sublimation, où le corps reçoit de la chaleur"),
               (4, f"la masse vaut {fr(M1)} kg pour l’eau comme pour la glace"), (4, f"le volume passe de {fr(EAU1)} L d’eau à {fr(VG1)} L de glace"),
               (5, f"reste horizontale de {fr(D2)} à {fr(E2)} minutes"), (6, f"il se trouve à environ {fr(LECT2)} °C, c’est la solidification"),
               (7, f"{fr(E2)} − {fr(D2)} = {fr(E2 - D2)} minutes"),
               (8, f"à {fr(INST2[0])} minutes, vers {fr(TEMP2[0])} °C, le bismuth est liquide"), (8, f"à {fr(INST2[1])} minutes, sur le palier, il est liquide et solide"),
               (8, f"à {fr(INST2[2])} minutes, vers {fr(TEMP2[2])} °C, il est solide"),
               (9, f"avant : {fr(M2)} g de bismuth liquide, après : {fr(M2)} g de bismuth solide"),
               (11, f"la courbe {PUR3} part de"), (11, f"de {fr(D3)} à {fr(E3)} minutes"),
               (13, f"le matin, {fr(MER3, 1).replace('{,}', ',')} kg d’eau de mer ; le soir, {fr(DOUCE3, 1).replace('{,}', ',')} kg dans le bidon et "
                    f"{fr(RESTE3, 1).replace('{,}', ',')} kg dans le bac"),
               (14, f"{fr(SEL3)} g de sel par kg"), (14, f"environ {fr(CONC3, 0)} g par kg"), (14, f"les mêmes {fr(SELG3)} g de sel"),
               (15, f"le palier de la courbe {PUR3} à 0 °C est surligné, c’est l’eau du bidon, un corps pur"),
               (15, f"un point marque le début du gel de la courbe {MEL3} vers −{fr(-round(GEL3))} °C, c’est l’eau de mer, un mélange sans palier")):
    ok(m_ in AL_.get(NOM[i_], ""), f"{NOM[i_]} : description « {m_[:60]} » absente ou fausse")
ok(AL_.get(INFO["vignette"], "").startswith("Aperçu : "), "description de la carte")
CARTE = textes(CODE[16])
TH_ = re.findall(r"^\| \d \| ([^|]+) \| [^|]+ \|$", CORPS, re.M)
ok(CARTE[2:5] == [t_.strip() if j < 2 else f"Synthèse : {t_.strip()[0].lower()}{t_.strip()[1:]}" for j, t_ in enumerate(TH_)], "carte : thèmes des exercices")
ok("cPalier" in CODE[16] and "line width=1.4pt" in CODE[16], "carte : une courbe avec son palier")

# --- FAQ : figée, faits recalculés, exemples absents des exercices, questions uniques sur le site
FAQ_ATTENDUE = [
    ['Quels sont les six changements d’état de la matière ?',
     'La fusion (solide vers liquide), la solidification (liquide vers solide), la vaporisation (liquide vers gaz), la liquéfaction (gaz vers liquide), la sublimation (solide vers gaz) et la condensation (gaz vers solide). La neige carbonique, de la glace de dioxyde de carbone, se sublime : elle passe directement de l’état solide à l’état gazeux, sans fondre.'],
    ['Quelle est la différence entre évaporation et ébullition ?',
     'Ce sont deux formes de vaporisation. L’évaporation est lente, se produit à toute température et seulement à la surface du liquide : une flaque sèche même en hiver. L’ébullition est rapide et se produit à une température précise, 100 °C pour l’eau au niveau de la mer, avec des bulles de vapeur qui se forment dans tout le liquide.'],
    ['Pourquoi la température reste-t-elle constante pendant un changement d’état ?',
     'Pendant le changement d’état d’un corps pur, la chaleur reçue ou cédée sert à changer l’état, pas la température. Un verre d’eau avec des glaçons reste ainsi à 0 °C tant qu’il reste de la glace, même dans une pièce chaude : la courbe de température présente un palier.'],
    ['La masse change-t-elle quand l’eau gèle ?',
     'Non : au cours d’un changement d’état, la masse se conserve, et 50 g d’eau donnent 50 g de glace. Le volume, lui, change : la glace prend environ un dixième de place en plus, c’est pourquoi une bouteille pleine d’eau peut éclater au congélateur. Pour la plupart des autres corps, comme la cire d’une bougie, le volume diminue au contraire en devenant solide.'],
    ['À quelle température l’eau bout-elle en montagne ?',
     'Au niveau de la mer, l’eau pure bout à 100 °C. En altitude, l’air appuie moins sur l’eau : elle bout à une température plus basse, environ 90 °C à 3 000 m d’altitude. Les pâtes y cuisent plus lentement, car l’eau qui bout est moins chaude.'],
    ['Comment savoir si un liquide est un corps pur ?',
     'On relève sa température pendant qu’il se solidifie ou qu’il bout. Un corps pur change d’état à température constante : sa courbe présente un palier, à une température qui le caractérise, comme 0 °C pour la solidification de l’eau pure. Un mélange, comme l’eau salée ou l’eau sucrée, n’a pas de palier : sa température continue de varier.'],
]
ok(INFO["faq"] == FAQ_ATTENDUE, "FAQ ≠ attendue")
REP_FAQ = " ".join(r_ for _, r_ in INFO["faq"])
ok(all(f"{NOMS_CH[(a_, b_)]} ({a_} vers {b_})" in REP_FAQ for a_, b_ in NOMS_CH), "FAQ : les six changements d’état, avec leurs états")
# l'eau bout vers 90 °C à 3 000 m : pression de l'atmosphère type, puis formule de Clapeyron
p_3000 = 101325 * (1 - 2.25577e-5 * 3000) ** 5.25588
T_3000 = 1 / (1 / 373.15 - 8.314 * math.log(p_3000 / 101325) / 40660) - 273.15
ok(abs(T_3000 - 90) < 1.5 and "environ 90 °C à 3 000 m d’altitude" in REP_FAQ, f"FAQ : ébullition en montagne ({T_3000:.1f} °C)")
ok(abs(float(1 / RHO_GLACE - 1) - 0.1) < 0.015 and "la glace prend environ un dixième de place en plus" in REP_FAQ, "FAQ : volume de la glace")
ok("50 g d’eau donnent 50 g de glace" in REP_FAQ and "comme 0 °C pour la solidification de l’eau pure" in REP_FAQ
   and "100 °C pour l’eau au niveau de la mer" in REP_FAQ, "FAQ : exemples écrits")
PLAT = re.sub(r"\\[,;]", " ", CORPS.replace("{,}", ",")).replace("$", "")
for deja in ("neige carbonique", "dioxyde de carbone", "flaque", "glaçons", "bouteille", "bougie", "cire", "pâtes", "altitude", "montagne", "eau sucrée",
             "verre d’eau"):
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
ok(INFO["niveaux"] == ["Collège"] and INFO["theme"] == "5e · Les changements d’état" and INFO.get("section") == "5e" and "chapitresLies" not in INFO
   and "anciennesAdresses" not in INFO, "niveau, thème et classe")
ok(ICI.parent.name == "exercices-corriges-physique-chimie" and INFO["slug"] == SLUG == "changements-d-etat-5e"
   and INFO["titreCourt"] == "Les changements d’état", "rubrique, adresse et titre court")
ok(INFO["titre"] == "Les changements d’état : exercices corrigés (5e)" and "brevet" not in TEXTE.lower(), "titre ; pas de brevet en 5e")
ok(INFO["titreSeo"] == "Changements d’état 5e : exercices corrigés, palier et courbe", "titre pour les moteurs de recherche")
ok(INFO["chapo"] == "Donner l’état de l’eau avant et après un phénomène, nommer les six changements d’état, dire si le corps reçoit ou cède de la chaleur, "
   "lire une courbe de refroidissement et son palier, reconnaître un corps pur, appliquer la conservation de la masse, puis un exercice de synthèse sur un "
   "distillateur solaire qui rend l’eau de mer buvable : 3 exercices de physique-chimie corrigés pas à pas, avec un schéma à chaque question."
   and INFO["resume"] == "3 exercices : patinoire, cristaux de bismuth, synthèse sur le distillateur solaire", "chapeau et résumé")
ok(INFO["description"] == "3 exercices corrigés sur les changements d’état en 5e : états de l’eau, noms des changements, chaleur, courbe et palier, corps pur, "
   "masse et synthèse.", "description")
ok(INFO["ordre"] == 30 and INFO["vignette"] == "carte-exercices-changements-d-etat", "ordre et vignette")
ordres = {json.loads(p_.read_text(encoding="utf-8").split("\n---\n")[0].removeprefix("---\n")).get("ordre")
          for p_ in (FRONT / "contenu" / "exercices-corriges-physique-chimie").glob("*/formulaire.md") if p_.parent.name != SLUG}
ok(INFO["ordre"] not in ordres, f"ordre déjà pris par une autre page ({sorted(o for o in ordres if o is not None)})")
ok(len(INFO["motsCles"]) == len(set(INFO["motsCles"])) >= 10 and INFO["motsCles"][0] == "changements d’état exercices corrigés"
   and {"exercice changement d’état 5e corrigé", "fusion solidification vaporisation liquéfaction", "nom des changements d’état exercice",
        "courbe de refroidissement exercice 5e", "palier de solidification corps pur", "température de changement d’état exercice",
        "masse et volume au cours d’un changement d’état", "évaporation et ébullition exercice", "eau pure et eau salée solidification",
        "états de la matière exercice 5e", "changements d’état exercice de synthèse"} <= set(INFO["motsCles"]), "mots-clés")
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
    '*États de l’eau, noms des changements d’état, chaleur, masse et volume · Facile · 15 minutes*',
    '*Courbe de refroidissement, palier, corps pur, conservation de la masse · Moyen · 20 minutes*',
    '*Vaporisation et liquéfaction, conservation de la masse, mélange et corps pur · Synthèse · 25 minutes*',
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
                     "exercices-corriges-physique-chimie/circuit-electrique-5e", "exercices-corriges-physique-chimie/masse-et-volume-5e",
                     "physique-chimie/unites-si-constantes-physiques"], "pages liées")
for chemin in INFO["liees"]:
    ok((FRONT / "contenu" / chemin / "formulaire.md").exists(), f"page liée introuvable : {chemin}")
# lien retour : la page de la masse volumique (4e) renvoie vers celle-ci, à la fin de son texte d'introduction
LIEN_RETOUR = (f"Pour revoir les bases de 5e, les [exercices corrigés sur les changements d’état](/ressources-gratuites/exercices-corriges-physique-chimie/{SLUG}/) "
               "montrent que la masse se conserve quand le volume change, par exemple quand l’eau gèle.")
PM_T = (FRONT / "contenu" / "exercices-corriges-physique-chimie" / "masse-volumique-4e" / "formulaire.md").read_text(encoding="utf-8")
retour = json.loads(PM_T.split("\n---\n")[0].removeprefix("---\n"))
ok(f"exercices-corriges-physique-chimie/{SLUG}" in retour.get("liees", []), "lien retour absent : masse volumique (4e)")
ok(PM_T.count(LIEN_RETOUR) == 1 and PM_T.count(f"/exercices-corriges-physique-chimie/{SLUG}/") == 1
   and PM_T.index(LIEN_RETOUR) < PM_T.index("## Exercice 1"), "lien retour : une phrase dans l’introduction de la page de la masse volumique")
for lien in re.findall(r"\]\((/ressources-gratuites/[^)]*)\)", CORPS):
    ok(lien.endswith("/"), f"lien sans « / » final : {lien}")
    ok((FRONT / "contenu" / lien.removeprefix("/ressources-gratuites/").strip("/") / "formulaire.md").exists(), f"lien mort : {lien}")
ok(len(re.findall(r"\]\((/ressources-gratuites/[^)]*)\)", CORPS)) == 3, "trois liens dans le texte")
# redirection des anciens chapitres « les états physiques de la matière » et « les changements d'état » (5e)
retraits = (FRONT / "scripts" / "ressources" / "retraits.mjs").read_text(encoding="utf-8")
bloc_r = re.search(rf"'{SLUG}': \[(.*?)\]", retraits, re.S)
CHAP = {"5e/les-etats-physiques-de-la-matiere", "5e/les-changements-d-etat"}
ok(bloc_r is not None and set(re.findall(r"'([^']+)'", bloc_r.group(1))) == CHAP, "retraits.mjs : les chapitres des changements d’état ne sont pas redirigés vers la page")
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
ok(len(formules) >= 84, f"formules lues : {len(formules)}")
for f_ in formules:
    ok(not re.search(r"(?<![\\A-Za-z])(imes|frac|dfrac|times|div|approx|text|mathrm|qquad|quad|left|right|sqrt|longrightarrow|cdot|rho|max|textcolor)\b", f_),
       f"commande LaTeX sans antislash : {f_[:40]}")
    ok(f_.count("{") == f_.count("}") and len(re.findall(r"\\left(?![a-z])", f_)) == len(re.findall(r"\\right(?![a-z])", f_)),
       f"accolades ou parenthèses déséquilibrées : {f_[:40]}")
# unités : chaque nombre d'un résultat est suivi de son unité (°C, min, kg, g, L), sauf les numéros des courbes
nb_res_ = 0
for k in sorted(CO):
    for r_ in boites(CO[k], "resultat"):
        nb_res_ += 1
        for m in re.finditer(r"\$([^$]*\d[^$]*)\$", r_):
            apres_ = r_[m.end():m.end() + 12]
            ok(re.match(r"\s(?:°C|minutes|min|kg|g|L)(?![\w])", apres_) is not None, f"Ex{k} : nombre sans unité dans un résultat ({m.group(1)})")
ok(nb_res_ == sum(PAGE["questions"].values()), f"un résultat par question ({nb_res_})")
# contextes : pas déjà dans les pages liées, les autres pages de physique-chimie ni les chapitres des états de la matière du site
CHANTIER = FRONT / "cours" / "format_v1" / "chantier"
chapitres = []
for dossier, num in (("5e-pc", "549"), ("5e-pc", "550"), ("5e-pc", "551"), ("4e-pc", "533"), ("3e-pc", "516")):
    d_ = next(CHANTIER.joinpath(dossier).glob(f"{num}_*"), None)
    ok(d_ is not None, f"chapitre {num} introuvable")
    if d_:
        chapitres += [p_.read_text(encoding="utf-8") for p_ in d_.glob("*.txt")]
ok(len(chapitres) >= 12, f"chapitres du site : cours, fiches et exercices lus ({len(chapitres)})")
ok(any("solidification" in c_ for c_ in chapitres) and any("palier" in c_ for c_ in chapitres) and any("corps pur" in c_ for c_ in chapitres),
   "chapitres du site : ceux des changements d’état sont bien lus")
autres = [(FRONT / "contenu" / chemin / "formulaire.md").read_text(encoding="utf-8") for chemin in INFO["liees"]]
autres += [p_.read_text(encoding="utf-8") for p_ in (FRONT / "contenu" / "exercices-corriges-physique-chimie").glob("*/formulaire.md") if p_.parent.name != SLUG]
autres += [p_.read_text(encoding="utf-8") for p_ in (FRONT / "contenu" / "physique-chimie").glob("*/formulaire.md")]
for autre in autres + chapitres:
    autre = autre.replace(LIEN_RETOUR, "")
    for propre in ("patinoire", "surfaceuse", "cristaux de bismuth", "distillateur", "gouttière", "bidon", "copeaux", "tribune", "vestiaires"):
        ok(not re.search(rf"(?<![\w]){re.escape(propre)}(?![\w])", autre, re.I), f"contexte déjà présent dans une page voisine ou un chapitre : {propre}")
# situations des exercices et des quiz des chapitres : jamais reprises
for deja in ("linge", "miroir", "serviette", "casserole", "bouilloire", "couvercle", "caillou", "seringue", "ballon", "beurre", "pare-brise", "gallium",
             "sirop", "lavande", "stéarique", "cyclohexane", "paraffine", "figurine", "congélateur", "étain", "flaque", "chocolat", "buée"):
    ok(not re.search(rf"(?<!\w){re.escape(deja)}(?!\w)", CORPS, re.I), f"situation d’un exercice d’un chapitre reprise : {deja}")
STATS_MIN = {"egalites": 7, "arrondis": 1}
ok(all(stats[k_] >= v_ for k_, v_ in STATS_MIN.items()), f"relations lues : {stats}")
print(f"{controles} contrôles ({stats['egalites']} égalités, {stats['arrondis']} arrondis, {stats['comparaisons']} comparaisons, "
      f"{stats['unites']} avec unités des deux côtés, {stats['symboles']} unités de grandeurs nommées, {stats['nommees']} relations entre grandeurs nommées, "
      f"{stats['puissances']} avec une puissance de 10 calculée), {len(erreurs)} erreur(s)")
for e_ in erreurs[:40]:
    print("  ✗", e_)
sys.exit(1 if erreurs else 0)
