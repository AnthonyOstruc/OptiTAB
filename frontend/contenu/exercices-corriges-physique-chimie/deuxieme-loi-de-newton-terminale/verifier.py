# -*- coding: utf-8 -*-
"""Vérification de la page « Deuxième loi de Newton : exercices corrigés (Terminale) ».

    python -X utf8 contenu/exercices-corriges-physique-chimie/deuxieme-loi-de-newton-terminale/verifier.py

1. Chaque relation entre grandeurs écrite dans la page, la FAQ, les textes des
   images et les schémas (« = », « ≈ », « < », « > ») est recalculée en
   fractions exactes (cosinus, sinus, tangentes et racines à 30 chiffres), AVEC
   SES UNITÉS (kg, m, mm, km, s, N, J, kJ, C, V, kV, m/s, km/h, m/s², N/kg,
   V/m, degrés). Une égalité doit être exacte, un « ≈ » l'arrondi au dernier
   chiffre écrit, une comparaison vraie. Une grandeur nommée en tête de chaîne
   (P, R, F, F_C, F_R, m, a, a_x, a_z, a_y, g, v, v_0, v_x, v_z, v_E, t, t_S,
   τ, x, y, z, y_S, Y, H, h, D, d, L, E, U, q, q′, E_c, E_p, E_m) impose sa
   dimension ; dans chaque question, les grandeurs nommées reçoivent leur
   valeur et chaque relation qui les cite est recalculée (hors erreur
   fréquente, qui écrit exprès des valeurs fausses). Les mots du texte coupent
   les calculs ; dans une formule, un symbole sans valeur prolonge le calcul,
   qui n'est alors pas relu.
2. Les données sont les mêmes dans les énoncés et dans figures.py, et
   vraisemblables (catapulte de porte-avions, pénalité au rugby, imprimante à
   jet d'encre, plongeon de haut vol) ; chaque réponse est recalculée à partir
   des seules données lues dans l'énoncé ; chaque nombre écrit dans un exercice
   est une donnée, un résultat ou une conversion de cet exercice.
3. Les schémas sont fidèles : forces dessinées depuis leur point
   d'application, à l'échelle de la barre d'échelle, une couleur par force ;
   points de mesure, droites et paraboles recalculés à partir des équations
   horaires ; scènes à l'échelle ; textes et descriptions des images exacts ;
   les images des énoncés ne donnent pas les réponses.
4. Référencement et forme de la page (4 exercices, « Type bac » en dernier),
   redirection des anciens chapitres, liens retour, contextes absents des
   pages voisines et des chapitres du site.

Variables d'environnement (tests de mutation) : NW_TEXTE (autre texte), NW_FIGURES (autre dossier
de figures), NW_ARRET=1 (s'arrêter à la première faute).
"""
from collections import Counter  # noqa: F401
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
TEXTE = Path(os.environ.get("NW_TEXTE", ICI / "formulaire.md")).read_text(encoding="utf-8")
INFO = json.loads(TEXTE.split("\n---\n")[0].removeprefix("---\n"))
CORPS = TEXTE.split("<!-- optitab:1 -->", 1)[1]
erreurs = []
controles = 0
stats = {"egalites": 0, "arrondis": 0, "comparaisons": 0, "unites": 0, "symboles": 0, "nommees": 0}


def ok(cond, quoi):
    global controles
    controles += 1
    if not cond:
        erreurs.append(quoi)
        if os.environ.get("NW_ARRET"):          # tests de mutation : s'arrêter à la première faute
            print("ERREUR :", quoi)
            sys.exit(1)


sys.path.insert(0, str(Path(os.environ.get("NW_FIGURES", ICI / "figures"))))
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


MASSE, LONG, DUREE, CHARGE = (1, 0, 0, 0, 0, 0), (0, 1, 0, 0, 0, 0), (0, 0, 1, 0, 0, 0), (0, 0, 0, 1, 0, 0)
ZERO = (0, 0, 0, 0, 0, 0)


def dim(*parts):
    return tuple(sum(p[i] * e for p, e in parts) for i in range(6))


VIT = dim((LONG, 1), (DUREE, -1))                              # m/s
ACC = dim((LONG, 1), (DUREE, -2))                              # m/s², N/kg
FORCE = dim((MASSE, 1), (ACC, 1))                              # N
ENERGIE = dim((FORCE, 1), (LONG, 1))                           # J
TENSION = dim((ENERGIE, 1), (CHARGE, -1))                      # V
CHAMP = dim((TENSION, 1), (LONG, -1))                          # V/m
PI = F(Decimal("3.14159265358979323846264338327950288419716939937510"))
DEG = None                                                     # un angle en degrés : nombre sans dimension, converti en radians

UNITES = {"kg": (F(1), MASSE), "m": (F(1), LONG), "mm": (F(1, 1000), LONG), "km": (F(1000), LONG), "s": (F(1), DUREE), "N": (F(1), FORCE),
          "J": (F(1), ENERGIE), "kJ": (F(1000), ENERGIE), "C": (F(1), CHARGE), "V": (F(1), TENSION), "kV": (F(1000), TENSION), "mpars": (F(1), VIT),
          "kmparh": (F(5, 18), VIT), "mpars2": (F(1), ACC), "Nparkg": (F(1), ACC), "Vparm": (F(1), CHAMP), "deg": (PI / 180, DEG)}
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
    s = s.translate(INDICES_U)
    s = re.sub(r"\\\\\s*&?\s*\\q?quad", " ", s)                  # ligne suivante d'un même calcul (« \\ &\quad + … »)
    s = re.sub(r"\\\\\s*&\s*(?=[=<>]|\\approx|\\leq|\\geq|\\neq)", " ", s)   # « \\ &= … », « \\ &\approx … » : le calcul continue
    s = re.sub(r"\\(?:begin|end)\{aligned\}", " ", s).replace("&", " ").replace("\\\\", " ⏎ ")
    s = re.sub(r"\\q?quad\b", " ⏎ ", s)
    s = racines(s).replace("½", "((1)/(2))")
    s = indices(s)
    s = re.sub(r"(?<![\w\\])([A-Za-z]{1,2}\d?)\((t|0|tS)\)", r"\1_\2_", s)   # x(t), v_z(0), z(t_S) : un seul mot
    s = dfrac(s)
    for u_, n_ in (("\\text{m/s}^2", "mpars2"), ("m/s²", "mpars2"), ("km/h", "kmparh"), ("m/s", "mpars"), ("N/kg", "Nparkg"), ("V/m", "Vparm")):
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


SYMB_DIM = {"P": FORCE, "R": FORCE, "F": FORCE, "FC": FORCE, "FR": FORCE, "m": MASSE, "a": ACC, "ax": ACC, "ay": ACC, "az": ACC, "g": ACC,
            "v": VIT, "v0": VIT, "vx": VIT, "vy": VIT, "vz": VIT, "v0x": VIT, "v0z": VIT, "vE": VIT, "t": DUREE, "tS": DUREE, "tau": DUREE,
            "x": LONG, "y": LONG, "z": LONG, "yS": LONG, "Y": LONG, "H": LONG, "h": LONG, "D": LONG, "d": LONG, "L": LONG, "E": CHAMP,
            "U": TENSION, "q": CHARGE, "q'": CHARGE, "Ec": ENERGIE, "Ep": ENERGIE, "Em": ENERGIE}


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
    en, co = (exos[i + 1].split("[CORRECTION]") + [""])[:2]
    EN[k], CO[k] = en, co.split("[FIN_CORRECTION]")[0]
QUESTIONS = {1: 4, 2: 4, 3: 4, 4: 5}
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


def etapes(k, q):
    return "\n".join(boites(question(k, q), "etape"))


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
    x = abs(F(x))
    e = 0
    while x >= 10:
        x, e = x / 10, e + 1
    while x < 1:
        x, e = x * 10, e - 1
    return x, e


def sci(x, d):
    """Écriture scientifique de la page : 1{,}80 \\times 10^{-4} (d décimales sur la mantisse)."""
    signe = "-" if F(x) < 0 else ""
    m_, e = expo(x)
    if arr(m_, d) >= 10:
        m_, e = m_ / 10, e + 1
    return f"{signe}{fr(m_, d)} \\times 10^{{{e}}}"


def arr_sci(x, d):
    m_, e = expo(x)
    return (-1 if F(x) < 0 else 1) * arr(m_, d) * F(10) ** e


def sans_erreur(txt):
    """Texte d'une question sans son encadré « Erreur fréquente » (qui écrit exprès des valeurs fausses)."""
    return re.sub(r"::: attention Erreur fréquente\n.*?\n:::", " ", txt, flags=re.S)


def deg(x):
    """Angle en degrés → radians, en fraction exacte à 50 chiffres."""
    return F(x) * PI / 180


def atan_deg(x):
    """Angle (en degrés) dont la tangente vaut x, par dichotomie sur trigo (sans math.atan)."""
    lo, hi = F(0), F(90)
    for _ in range(120):
        mi_ = (lo + hi) / 2
        if trigo("tan", deg(mi_)) < x:
            lo = mi_
        else:
            hi = mi_
    return lo


# rappel du cours : relations et définitions
RAPPEL = boites(CORPS, "rappel")
ok(len(RAPPEL) == 1, "un seul rappel du cours")
RAPPEL = RAPPEL[0] if RAPPEL else ""
for morceau in ("- **Deuxième loi de Newton** : dans un référentiel galiléen, $\\sum \\vec{F} = m\\,\\vec{a}$, où $\\vec{a}$ est l’accélération du centre de "
                "masse du système.",
                "- **Accélération et vitesse** : $\\vec{a} = \\dfrac{\\mathrm{d}\\vec{v}}{\\mathrm{d}t}$ et $\\vec{v} = \\dfrac{\\mathrm{d}\\overrightarrow{OG}}"
                "{\\mathrm{d}t}$ ; on obtient les équations horaires en cherchant des primitives, avec les conditions initiales.",
                "- **Chute libre** : un système soumis à son seul poids a pour accélération $\\vec{a} = \\vec{g}$, quelle que soit sa masse ; avec un axe $z$ "
                "vertical vers le haut, $a_x = 0$ et $a_z = -g$.",
                "- **Champ électrique uniforme** : entre deux plaques parallèles, $E = \\dfrac{U}{d}$ ; une particule de charge $q$ y subit la force "
                "$\\vec{F} = q\\,\\vec{E}$.",
                "- **Principe d’inertie** : un système qui ne subit aucune force, ou des forces qui se compensent, est en mouvement rectiligne uniforme.",
                "- **Énergie mécanique** : $E_m = E_c + E_p$, avec $E_c = \\dfrac{1}{2}\\,m\\,v^2$ et $E_p = m\\,g\\,z$ ; elle se conserve si seul le "
                "poids travaille."):
    ok(morceau in RAPPEL, f"rappel du cours : « {morceau[:50]} »")


def pts_figure(c_, coul, r=None):
    """Centres des disques pleins d'une couleur (points de mesure)."""
    return [(F(x), F(y)) for o, x, y, rr in re.findall(r"\\fill\[([^\]]*)\] \((-?[\d.]+),(-?[\d.]+)\) circle \(([\d.]+)\);", c_)
            if o == coul and (r is None or rr == r)]


# Exercice 1 : le catapultage d'un avion
L1 = lire(1, r"une catapulte, longue de \$" + NB + r"\$ m, l’accélère", "longueur de la catapulte")
M1 = lire(1, r"L’avion, de masse \$m = " + NBS + r"\$ kg, part arrêté", "masse de l’avion")
FR1 = lire(1, r"poussée horizontale de valeur \$F_R = " + NBS + r"\$ N", "poussée des réacteurs")
VMIN1 = lire(1, r"vitesse d’au moins \$" + NB + r"\$ km/h\.", "vitesse de décollage")
DT1 = lire(1, r"toutes les \$" + NB + r"\$ s pendant les deux premières secondes", "pas des mesures")
G1 = lire(1, r"Données : \$g = " + NB + r"\$ N/kg\.", "g")
ok((L1, M1, FR1, VMIN1, G1) == (FIG.EX1_L, FIG.EX1_M, FIG.EX1_FR, FIG.EX1_VMIN_KMH, FIG.G), "Ex1 : données ≠ figures.py")
# les mesures se lisent sur le graphique de l'énoncé (3 cm par seconde, 0,06 cm par m/s)
MES1 = [(x / 3, y / F("0.06")) for x, y in pts_figure(code.get("vitesse-de-l-avion-pendant-le-catapultage", ""), "cVitesse", "0.075")]
ok([t_ for t_, _ in MES1] == [DT1 * i_ for i_ in range(9)] and DT1 == F(1, 4), "Ex1 : une mesure toutes les 0,25 s, de 0 à 2 s")
V_DE1 = dict(MES1)
A1 = (V_DE1.get(2, 0) - V_DE1.get(1, 0)) / (2 - 1)
ok(all(v_ == A1 * t_ for t_, v_ in MES1) and A1 == FIG.EX1_A == 32, "Ex1 : mesures alignées sur une droite passant par l’origine, a = 32,0 m/s²")
ok(all(V_DE1[t_ + DT1] - V_DE1[t_] == 8 for t_, _ in MES1[:-1]), "Ex1 : la vitesse gagne 8,0 m/s toutes les 0,25 s")
P1 = M1 * G1
SOMME1 = M1 * A1
FC1 = SOMME1 - FR1
T1 = rac(2 * L1 / A1)
T1r = arr(T1, 3)
V1 = A1 * T1r
KMH1 = arr(V1, 1) * F(36, 10)
ok((P1, SOMME1, FC1) == (FIG.EX1_P, FIG.EX1_SOMME, FIG.EX1_FC) and abs(T1 - F(FIG.EX1_T_SORTIE)) < F(1, 10 ** 9)
   and abs(A1 * T1 - F(FIG.EX1_V_SORTIE)) < F(1, 10 ** 9), "Ex1 : calculs de figures.py ≠ calculs refaits")
ok(arr(KMH1, 0) == arr(A1 * T1 * F(36, 10), 0) == 249 and arr(KMH1, 0) > VMIN1, "Ex1 : 249 km/h, que l’on parte de 69,3 m/s ou de la valeur exacte")
ok(F(3) < A1 / G1 < F(4) and F(3) < FC1 / FR1 < F(4) and F(25) <= A1 <= F(45) and 15000 <= M1 <= 30000 and 50 <= L1 <= 100,
   "Ex1 : catapulte vraisemblable (3 à 4 g ; avion de 15 à 30 t ; 50 à 100 m)")
T1E = rac(L1 / A1)
V1E = A1 * arr(T1E, 2)
ok(resultat(1, 1) == "L’avion subit quatre forces : son poids $\\vec{P}$ et la réaction du pont $\\vec{R}$, verticales, qui se compensent, puis la poussée des "
   "réacteurs $\\vec{F}_R$ et la force de la catapulte $\\vec{F}_C$, horizontales, vers l’avant.", "Ex1 Q1 : résultat")
ok(f"P &= m \\times g = {sci(M1, 2)} \\times {fr(G1, 2)} \\\\\n&\\approx {sci(P1, 2)}\\ \\text{{N}}" in question(1, 1)
   and f"$\\vec{{R}}$ compense $\\vec{{P}}$, donc $R \\approx {sci(P1, 2)}$ N." in question(1, 1), "Ex1 Q1 : calcul du poids")
ok(f"écrire $P = {sci(M1, 2)}$ N : le poids vaut $P = m \\times g \\approx {sci(P1, 2)}$ N, près de dix fois plus." in erreur(1, 1)
   and arr(P1 / M1, 0) == 10, "Ex1 Q1 : erreur fréquente")
ok(resultat(1, 2) == f"L’accélération de l’avion est constante : $a = {fr(A1, 1)}$ m/s², plus de trois fois l’intensité de la pesanteur, car "
   f"$\\dfrac{{{fr(A1, 1)}}}{{{fr(G1, 2)}}} \\approx {fr(A1 / G1, 1)}$.", "Ex1 Q2 : résultat")
ok(f"la vitesse augmente de ${fr(V_DE1[DT1], 1)}$ m/s toutes les ${fr(DT1, 2)}$ s." in question(1, 2)
   and f"a = \\dfrac{{\\Delta v}}{{\\Delta t}} = \\dfrac{{{fr(V_DE1[2], 1)} - {fr(V_DE1[1], 1)}}}{{2{{,}}00 - 1{{,}}00}} = {fr(A1, 1)}\\ \\text{{m/s}}^2"
   in question(1, 2) and f"Entre $t = {fr(1, 2)}$ s et $t = {fr(2, 2)}$ s :\n" in question(1, 2) and 1 in V_DE1 and 2 in V_DE1, "Ex1 Q2 : lecture et coefficient directeur")
ok(f"Entre ${fr(DT1, 2)}$ s et ${fr(2 * DT1, 2)}$ s, la vitesse gagne ${fr(V_DE1[2 * DT1], 1)} - {fr(V_DE1[DT1], 1)} = {fr(V_DE1[2 * DT1] - V_DE1[DT1], 1)}$ m/s ; entre ${fr(7 * DT1, 2)}$ s et "
   f"${fr(8 * DT1, 2)}$ s, elle gagne ${fr(V_DE1[8 * DT1], 1)} - {fr(V_DE1[7 * DT1], 1)} = {fr(V_DE1[8 * DT1] - V_DE1[7 * DT1], 1)}$ m/s." in erreur(1, 2)
   and f"C’est le même gain en ${fr(DT1, 2)}$ s, donc $a = \\dfrac{{{fr(V_DE1[DT1], 1)}}}{{{fr(DT1, 2)}}} = {fr(A1, 1)}$ m/s² au début comme à la fin." in erreur(1, 2), "Ex1 Q2 : erreur fréquente")
ok(resultat(1, 3) == f"La catapulte exerce une force de valeur $F_C = {sci(FC1, 2)}$ N, plus de trois fois la poussée des réacteurs.", "Ex1 Q3 : résultat")
ok("$$\nF_C + F_R = m \\times a\n$$" in question(1, 3)
   and f"F_C &= m \\times a - F_R \\\\\n&= {sci(M1, 2)} \\times {fr(A1, 1)} - {sci(FR1, 2)} \\\\\n&= {sci(SOMME1, 2)} - {sci(FR1, 2)} \\\\\n"
       f"&= {sci(FC1, 2)}\\ \\text{{N}}" in question(1, 3), "Ex1 Q3 : projection et calcul")
ok(f"écrire $F_C = m \\times a = {sci(SOMME1, 2)}$ N : la force de la catapulte serait surestimée de ${sci(FR1, 2)}$ N, près d’un tiers." in erreur(1, 3)
   and abs(FR1 / FC1 - F(1, 3)) < F(3, 100), "Ex1 Q3 : erreur fréquente")
ok(resultat(1, 4) == f"L’avion quitte la catapulte au bout de ${fr(T1, 2)}$ s environ, à ${fr(V1, 1)}$ m/s, c’est-à-dire ${fr(KMH1, 0)}$ km/h : c’est plus "
   f"que les ${fr(VMIN1)}$ km/h nécessaires, il peut décoller.", "Ex1 Q4 : résultat")
ok(f"$v(t) = a\\,t = {fr(A1, 1)}\\,t$, car $v(0) = 0$, puis $x(t) = \\dfrac{{1}}{{2}}\\,a\\,t^2 = {fr(A1 / 2, 1)}\\,t^2$, car $x(0) = 0$." in question(1, 4)
   and f"L’avion atteint le bout de la catapulte quand $x(t) = {fr(L1, 1)}$ m :" in question(1, 4)
   and f"t = \\sqrt{{\\dfrac{{{fr(L1, 1)}}}{{{fr(A1 / 2, 1)}}}}} \\approx {fr(T1, 3)}\\ \\text{{s}}" in question(1, 4)
   and f"v = {fr(A1, 1)} \\times {fr(T1, 3)} \\approx {fr(V1, 1)}\\ \\text{{m/s}}" in question(1, 4)
   and f"En km/h : ${fr(V1, 1)} \\times 3{{,}}6 \\approx {fr(KMH1, 0)}$ km/h, et ${fr(KMH1, 0)} > {fr(VMIN1)}$." in question(1, 4), "Ex1 Q4 : calculs")
ok(f"écrire $x(t) = {fr(A1, 1)}\\,t^2$ : on trouverait $t = \\sqrt{{\\dfrac{{{fr(L1, 1)}}}{{{fr(A1, 1)}}}}} \\approx {fr(T1E, 2)}$ s et "
   f"$v = {fr(A1, 1)} \\times {fr(T1E, 2)} \\approx {fr(V1E, 1)}$ m/s, environ ${fr(arr(V1E, 1) * F(36, 10), 0)}$ km/h" in erreur(1, 4)
   and arr(arr(V1E, 1) * F(36, 10), 0) < VMIN1, "Ex1 Q4 : erreur fréquente")

# Exercice 2 : la pénalité au rugby
BARRE2 = lire(2, r"au-dessus de la barre transversale, située à \$" + NB + r"\$ m du sol", "hauteur de la barre")
D2 = lire(2, r"à \$D = " + NB + r"\$ m de la ligne de but", "distance aux poteaux")
M2 = lire(2, r"Le ballon, de masse \$m = " + NB + r"\$ kg", "masse du ballon")
V02 = lire(2, r"part avec une vitesse \$v_0 = " + NB + r"\$ m/s", "vitesse initiale")
ALPHA2 = lire(2, r"l’angle \$\\alpha = " + NB + r"°\$ avec l’horizontale", "angle de tir")
G2 = lire(2, r"Données : \$g = " + NB + r"\$ m/s²\.", "g")
ok((BARRE2, D2, M2, V02, ALPHA2, G2) == (FIG.EX2_BARRE, FIG.EX2_D, FIG.EX2_M, FIG.EX2_V0, FIG.EX2_ALPHA, FIG.G), "Ex2 : données ≠ figures.py")
ok(BARRE2 == 3 and F("0.410") <= M2 <= F("0.460") and 20 <= V02 <= 30, "Ex2 : barre à 3,00 m, ballon de 410 à 460 g, frappe de 20 à 30 m/s (règles du rugby)")
C2, S2 = trigo("cos", deg(ALPHA2)), trigo("sin", deg(ALPHA2))
T2_ = S2 / C2
VX2, VZ2 = V02 * C2, V02 * S2
K2 = G2 / (2 * V02 ** 2 * C2 ** 2)
TERME1, TERME2 = K2 * D2 ** 2, D2 * T2_
ZB2 = TERME2 - TERME1
TS2 = VZ2 / G2
H2 = VZ2 ** 2 / (2 * G2)
XS2 = VX2 * TS2
TB2 = D2 / arr(VX2, 2)
VZB2 = -G2 * arr(TB2, 2) + arr(VZ2, 2)
ok(abs(VX2 - F(FIG.EX2_VX)) < F(1, 10 ** 9) and abs(VZ2 - F(FIG.EX2_VZ)) < F(1, 10 ** 9) and abs(ZB2 - F(FIG.EX2_Z_BUT)) < F(1, 10 ** 9)
   and abs(H2 - F(FIG.EX2_H)) < F(1, 10 ** 9) and abs(XS2 - F(FIG.EX2_XS)) < F(1, 10 ** 9), "Ex2 : calculs de figures.py ≠ calculs refaits")
ok(ZB2 > BARRE2 and XS2 < D2 < 2 * XS2 and VZ2 - G2 * D2 / VX2 < 0 and arr(VZ2 - G2 * D2 / VX2, 1) == arr(VZB2, 1) == F("-9.1"),
   "Ex2 : pénalité réussie, ballon déjà en descente au-dessus de la ligne de but")
ok(arr(ZB2, 2) == arr(TERME2, 2) - arr(TERME1, 2), "Ex2 : 33,56 − 27,63 = 5,93")
ok(resultat(2, 1) == f"L’accélération du ballon est égale à $\\vec{{g}}$ : $a_x = 0$ et $a_z = -{fr(G2, 2)}$ m/s², quelle que soit sa masse.", "Ex2 Q1 : résultat")
ok("Seul le poids agit : $m\\,\\vec{g} = m\\,\\vec{a}$, donc $\\vec{a} = \\vec{g}$. La masse se simplifie : le ballon est en chute libre." in question(2, 1)
   and f"a_x = 0 \\qquad a_z = -g = -{fr(G2, 2)}\\ \\text{{m/s}}^2" in question(2, 1), "Ex2 Q1 : deuxième loi et projection")
ok(f"$P = m \\times g = {fr(M2, 3)} \\times {fr(G2, 2)} \\approx {fr(M2 * G2, 2)}$ N, et $a = \\dfrac{{P}}{{m}} = {fr(G2, 2)}$ m/s²." in erreur(2, 1),
   "Ex2 Q1 : erreur fréquente")
ok(resultat(2, 2) == f"Avec $t$ en secondes, les vitesses en m/s et les positions en mètres : $v_x(t) \\approx {fr(VX2, 1)}$, $v_z(t) \\approx -{fr(G2, 2)}\\,t + "
   f"{fr(VZ2, 1)}$, $x(t) \\approx {fr(VX2, 1)}\\,t$ et $z(t) \\approx -{fr(G2 / 2, 2)}\\,t^2 + {fr(VZ2, 1)}\\,t$.", "Ex2 Q2 : résultat")
ok(f"v_{{0x}} &= v_0 \\cos\\alpha = {fr(V02, 1)} \\times \\cos {fr(ALPHA2, 1)}° \\\\\n&\\approx {fr(VX2, 1)}\\ \\text{{m/s}} \\\\\n"
   f"v_{{0z}} &= v_0 \\sin\\alpha = {fr(V02, 1)} \\times \\sin {fr(ALPHA2, 1)}° \\\\\n&\\approx {fr(VZ2, 1)}\\ \\text{{m/s}}" in question(2, 2)
   and f"v_x(t) &= v_0 \\cos\\alpha \\approx {fr(VX2, 1)} \\\\\nv_z(t) &= -g\\,t + v_0 \\sin\\alpha \\\\\n&\\approx -{fr(G2, 2)}\\,t + {fr(VZ2, 1)}" in question(2, 2)
   and f"x(t) &= v_0 \\cos\\alpha \\; t \\approx {fr(VX2, 1)}\\,t \\\\\nz(t) &= -\\tfrac{{1}}{{2}}\\,g\\,t^2 + v_0 \\sin\\alpha \\; t \\\\\n"
       f"&\\approx -{fr(G2 / 2, 2)}\\,t^2 + {fr(VZ2, 1)}\\,t" in question(2, 2), "Ex2 Q2 : coordonnées et primitives")
ZE1, ZE2 = arr(G2 / 2, 2) + arr(VZ2, 1), -arr(G2 / 2, 2) + arr(VZ2, 1)
ok(f"avec $z(t) = {fr(G2 / 2, 2)}\\,t^2 + {fr(VZ2, 1)}\\,t$, on trouverait ${fr(G2 / 2, 2)} + {fr(VZ2, 1)} \\approx {fr(ZE1, 1)}$ m à $t = 1{{,}}00$ s au lieu de "
   f"$-{fr(G2 / 2, 2)} + {fr(VZ2, 1)} \\approx {fr(ZE2, 1)}$ m" in erreur(2, 2), "Ex2 Q2 : erreur fréquente")
ok(resultat(2, 3) == f"La trajectoire est une parabole d’équation $z \\approx {sci(-K2, 2)}\\,x^2 + {fr(T2_, 3)}\\,x$. À l’aplomb de la ligne de but, le ballon "
   f"est à ${fr(ZB2, 2)}$ m du sol, au-dessus de la barre, à ${fr(BARRE2, 2)}$ m : la pénalité est réussie.", "Ex2 Q3 : résultat")
ok("$$\nz = -\\dfrac{g}{2\\,v_0^2 \\cos^2\\alpha}\\,x^2 + x\\tan\\alpha\n$$" in question(2, 3)
   and f"Numériquement, $z \\approx {sci(-K2, 2)}\\,x^2 + {fr(T2_, 3)}\\,x$ : la trajectoire est une parabole." in question(2, 3)
   and f"Pour $x = {fr(D2, 1)}$ m :" in question(2, 3)
   and f"z &= -\\dfrac{{{fr(G2, 2)} \\times {fr(D2, 1)}^2}}{{2 \\times {fr(V02, 1)}^2 \\times \\cos^2 {fr(ALPHA2, 1)}°}} \\\\\n&\\quad + {fr(D2, 1)} \\times "
       f"\\tan {fr(ALPHA2, 1)}° \\\\\n&\\approx -{fr(TERME1, 2)} + {fr(TERME2, 2)} \\\\\n&= {fr(ZB2, 2)}\\ \\text{{m}}" in question(2, 3), "Ex2 Q3 : équation et altitude")
ZERR2 = -G2 * D2 ** 2 / (2 * V02 ** 2 * S2 ** 2) + D2 / T2_
ok("$z = -\\dfrac{g\\,x^2}{2\\,v_0^2 \\sin^2\\alpha} + \\dfrac{x}{\\tan\\alpha}$" in erreur(2, 3) and f"on trouverait $z \\approx {fr(ZERR2, 2)}$ m." in erreur(2, 3),
   "Ex2 Q3 : erreur fréquente")
ok(resultat(2, 4) == f"Le ballon monte jusqu’à $H \\approx {fr(H2, 1)}$ m, atteinte à $t_S \\approx {fr(TS2, 2)}$ s, à ${fr(XS2, 1)}$ m de son point de départ. "
   "Il passe à l’aplomb de la ligne de but en descendant.", "Ex2 Q4 : résultat")
ok(f"t_S = \\dfrac{{v_0 \\sin\\alpha}}{{g}} \\approx \\dfrac{{{fr(VZ2, 2)}}}{{{fr(G2, 2)}}} \\approx {fr(TS2, 2)}\\ \\text{{s}}" in question(2, 4)
   and f"H &= z(t_S) = \\dfrac{{(v_0 \\sin\\alpha)^2}}{{2\\,g}} \\\\\n&\\approx \\dfrac{{{fr(VZ2, 2)}^2}}{{2 \\times {fr(G2, 2)}}} \\approx {fr(H2, 1)}\\ \\text{{m}}"
   in question(2, 4)
   and f"à l’instant $t = \\dfrac{{{fr(D2, 1)}}}{{{fr(VX2, 2)}}} \\approx {fr(TB2, 2)}$ s, après le sommet. À cet instant :\n$$\n\\begin{{aligned}}\nv_z &\\approx -{fr(G2, 2)} \\times "
       f"{fr(TB2, 2)} + {fr(VZ2, 2)} \\\\\n&\\approx {fr(VZB2, 1)}\\ \\text{{m/s}}\n\\end{{aligned}}\n$$\ndonc $v_z < 0$." in question(2, 4) and arr(TB2, 2) > arr(TS2, 2), "Ex2 Q4 : sommet et ligne de but")
HE2 = V02 ** 2 / (2 * G2)
ok(f"$H = \\dfrac{{v_0^2}}{{2\\,g}} = \\dfrac{{{fr(V02, 1)}^2}}{{2 \\times {fr(G2, 2)}}} \\approx {fr(HE2, 1)}$ m : c’est plus du double de la hauteur atteinte."
   in erreur(2, 4) and HE2 > 2 * H2, "Ex2 Q4 : erreur fréquente")

# Exercice 3 : l'imprimante à jet d'encre
M3 = lire(3, r"Une goutte de masse \$m = " + NBS + r"\$ kg", "masse de la goutte")
Q3 = -lire(3, r"et de charge \$q = -" + NBS + r"\$ C", "charge de la goutte")
V03 = lire(3, r"avec une vitesse horizontale \$v_0 = " + NB + r"\$ m/s", "vitesse des gouttes")
U3 = lire(3, r"la tension entre les plaques vaut \$U = " + NB + r"\$ kV", "tension") * 1000
D3 = lire(3, r"leur écartement \$d = " + NB + r"\$ mm", "écartement") / 1000
L3 = lire(3, r"Les plaques ont une longueur \$L = " + NB + r"\$ mm", "longueur des plaques") / 1000
DS3 = lire(3, r"le support se trouve à \$D = " + NB + r"\$ mm de leur sortie", "distance au support") / 1000
Y2_3 = lire(3, r"frapperait le support \$" + NB + r"\$ mm au-dessus de l’axe", "point d’impact de la deuxième goutte") / 1000
G3 = lire(3, r"Données : \$g = " + NB + r"\$ N/kg\.", "g")
ok((M3, Q3, V03, U3, D3 * 1000, L3 * 1000, DS3 * 1000, Y2_3 * 1000, G3) == (FIG.EX3_M, FIG.EX3_Q, FIG.EX3_V0, FIG.EX3_U, FIG.EX3_D_MM, FIG.EX3_L_MM,
                                                                        FIG.EX3_DS_MM, FIG.EX3_Y2_MM, FIG.G), "Ex3 : données ≠ figures.py")
E3 = U3 / D3
F3 = -Q3 * E3
P3 = M3 * G3
RAP3 = F3 / arr_sci(P3, 2)
A3 = F3 / M3
C3 = A3 / (2 * V03 ** 2)
YS3 = C3 * L3 ** 2
TAU3 = L3 / V03
VY3 = A3 * TAU3
TD3 = DS3 / V03
MONT3 = VY3 * TD3
Y3 = YS3 + MONT3
QB3 = Q3 * Y2_3 / Y3
ok((E3, F3, P3, A3, YS3 * 1000, VY3, Y3 * 1000, QB3) == (FIG.EX3_E, FIG.EX3_F, FIG.EX3_P, FIG.EX3_A, FIG.EX3_YS_MM, FIG.EX3_VY, FIG.EX3_Y_MM, FIG.EX3_Q2),
   "Ex3 : calculs de figures.py ≠ calculs refaits")
ok(arr(RAP3, 0) == arr(F3 / P3, 0) == 153 and F3 / P3 > 100 and YS3 < D3 / 2 and E3 < 3 * 10 ** 6, "Ex3 : poids négligeable, goutte loin de la plaque, "
   "champ sous le seuil de claquage de l’air")
ok(YS3 + VY3 / V03 * DS3 == Y3 and VY3 / V03 * (L3 / 2) == YS3, "Ex3 : la droite de sortie prolonge la tangente, qui passe par le milieu des plaques")
ok(F(5, 10 ** 11) <= M3 <= F(5, 10 ** 10) and 10 <= V03 <= 25 and 1000 <= U3 <= 5000, "Ex3 : goutte de 50 à 500 pL, 10 à 25 m/s, tension de 1 à 5 kV "
   "(imprimantes à jet continu)")
ok(resultat(3, 1) == f"Le champ électrique est vertical, dirigé vers le bas, de la plaque $A$ vers la plaque $B$, de valeur $E = {sci(E3, 2)}$ V/m. La goutte, de "
   "charge négative, est déviée vers le haut, vers la plaque positive $A$.", "Ex3 Q1 : résultat")
ok(f"$U = {fr(U3 / 1000, 2)}$ kV $= {sci(U3, 2)}$ V et $d = {fr(D3 * 1000, 2)}$ mm $= {sci(D3, 2)}$ m :" in question(3, 1)
   and f"E &= \\dfrac{{U}}{{d}} = \\dfrac{{{sci(U3, 2)}}}{{{sci(D3, 2)}}} \\\\\n&= {sci(E3, 2)}\\ \\text{{V/m}}" in question(3, 1)
   and "$\\vec{E}$ est vertical, dirigé de $A$ vers $B$, donc vers le bas. La goutte est chargée négativement : $\\vec{F} = q\\,\\vec{E}$ est dirigée vers "
       "le haut, vers la plaque $A$." in question(3, 1) and "La plaque $A$, en haut, est positive" in EN[3] and Q3 < 0, "Ex3 Q1 : calcul et sens")
ok(f"$E = \\dfrac{{{sci(U3, 2)}}}{{{fr(D3 * 1000, 2)}}} = {fr(U3 / (D3 * 1000))}$ V/m, mille fois trop peu." in erreur(3, 1) and E3 / (U3 / (D3 * 1000)) == 1000,
   "Ex3 Q1 : erreur fréquente")
ok(resultat(3, 2) == f"La force électrique est environ ${fr(RAP3, 0)}$ fois plus grande que le poids : le poids de la goutte est négligeable entre les plaques.",
   "Ex3 Q2 : résultat")
ok(f"F &= |q| \\times E \\\\\n&= {sci(-Q3, 2)} \\times {sci(E3, 2)} \\\\\n&= {sci(F3, 2)}\\ \\text{{N}} \\\\\nP &= m \\times g = {sci(M3, 2)} \\times {fr(G3, 2)} \\\\\n"
   f"&\\approx {sci(P3, 2)}\\ \\text{{N}}" in question(3, 2)
   and f"\\dfrac{{F}}{{P}} \\approx \\dfrac{{{sci(F3, 2)}}}{{{sci(P3, 2)}}} \\approx {fr(RAP3, 0)}" in question(3, 2), "Ex3 Q2 : calculs")
ok(f"$E = {sci(E3 / 100, 2)}$ V/m, la force électrique vaudrait ${sci(-Q3, 2)} \\times {sci(E3 / 100, 2)} = {sci(F3 / 100, 2)}$ N, du même ordre que le poids"
   in erreur(3, 2) and F(1, 2) < (F3 / 100) / P3 < 2, "Ex3 Q2 : erreur fréquente")
ok(resultat(3, 3) == f"Entre les plaques, la trajectoire est un arc de parabole, d’équation $y = {fr(C3)}\\,x^2$ en mètres. La goutte en sort déviée de "
   f"$y_S = {fr(YS3 * 1000, 3)}$ mm vers le haut, bien moins que $\\dfrac{{d}}{{2}} = {fr(D3 * 500, 2)}$ mm : elle ne touche pas la plaque $A$.", "Ex3 Q3 : résultat")
ok(f"a_y &= \\dfrac{{|q| \\times E}}{{m}} = \\dfrac{{{sci(F3, 2)}}}{{{sci(M3, 2)}}} \\\\\n&= {sci(A3, 2)}\\ \\text{{m/s}}^2" in question(3, 3)
   and f"y &= \\dfrac{{a_y}}{{2\\,v_0^2}}\\,x^2 = \\dfrac{{{sci(A3, 2)}}}{{2 \\times {fr(V03, 1)}^2}}\\,x^2 \\\\\n&= {fr(C3)}\\,x^2" in question(3, 3)
   and f"Pour $x = L = {sci(L3, 2)}$ m :" in question(3, 3)
   and f"y_S &= {fr(C3)} \\times ({sci(L3, 2)})^2 \\\\\n&= {sci(YS3, 2)}\\ \\text{{m}}" in question(3, 3), "Ex3 Q3 : calculs")
YSE3 = A3 / V03 ** 2 * L3 ** 2
ok(f"et écrire $y_S = \\dfrac{{a_y}}{{v_0^2}}\\,L^2$. On trouve alors $\\dfrac{{a_y}}{{v_0^2}} = \\dfrac{{{sci(A3, 2)}}}{{{fr(V03, 1)}^2}} = {fr(A3 / V03 ** 2)}$, puis "
   f"${fr(A3 / V03 ** 2)} \\times {fr(L3, 4)}^2 = {sci(YSE3, 2)}$ m, deux fois trop." in erreur(3, 3)
   and YSE3 == 2 * YS3, "Ex3 Q3 : erreur fréquente")
ok(resultat(3, 4) == f"Après les plaques, la goutte a un mouvement rectiligne uniforme. Elle frappe le support $Y = {fr(Y3 * 1000, 3)}$ mm au-dessus de l’axe ; une "
   f"goutte de charge $q' = {sci(QB3, 2)}$ C le frapperait à ${fr(Y2_3 * 1000, 3)}$ mm.", "Ex3 Q4 : résultat")
ok(f"La goutte traverse les plaques en une durée :\n$$\n\\begin{{aligned}}\n\\tau &= \\dfrac{{L}}{{v_0}} = \\dfrac{{{sci(L3, 2)}}}{{{fr(V03, 1)}}} \\\\\n"
   f"&= {sci(TAU3, 2)}\\ \\text{{s}}\n\\end{{aligned}}\n$$\nElle en sort avec $v_x = "
   f"{fr(V03, 1)}$ m/s et :\n$$\n\\begin{{aligned}}\nv_y &= a_y \\times \\tau \\\\\n&= {sci(A3, 2)} \\times {sci(TAU3, 2)} \\\\\n&= {fr(VY3, 3)}\\ \\text{{m/s}}\n"
   "\\end{aligned}\n$$" in question(3, 4)
   and f"Elle parcourt $D = {sci(DS3, 2)}$ m en $\\dfrac{{{sci(DS3, 2)}}}{{{fr(V03, 1)}}} = {sci(TD3, 2)}$ s. Pendant ce temps, elle monte de :\n$$\n{fr(VY3, 3)} \\times "
       f"{sci(TD3, 2)} = {sci(MONT3, 2)}\\ \\text{{m}}\n$$\nElle frappe donc le support à :" in question(3, 4)
   and f"Y = {fr(YS3 * 1000, 3)} + {fr(MONT3 * 1000, 3)} = {fr(Y3 * 1000, 3)}\\ \\text{{mm}}" in question(3, 4)
   and f"q' &= q \\times \\dfrac{{{fr(Y2_3 * 1000, 3)}}}{{{fr(Y3 * 1000, 3)}}} \\\\\n&= {sci(Q3, 2)} \\times \\dfrac{{{fr(Y2_3 * 1000, 3)}}}{{{fr(Y3 * 1000, 3)}}} \\\\\n"
       f"&= {sci(QB3, 2)}\\ \\text{{C}}" in question(3, 4), "Ex3 Q4 : calculs")
YE3 = C3 * (L3 + DS3) ** 2
ok(f"Prolonger la parabole $y = {fr(C3)}\\,x^2$ jusqu’au support, en $x = {fr(L3 + DS3, 4)}$ m :\n$$\n{fr(C3)} \\times {fr(L3 + DS3, 4)}^2 \\approx {sci(YE3, 2)}\\ \\text{{m}}\n$$\nLa goutte arriverait à ${fr(YE3 * 1000, 2)}$ mm au lieu de ${fr(Y3 * 1000, 3)}$ mm." in erreur(3, 4),
   "Ex3 Q4 : erreur fréquente")

# Exercice 4 : le plongeon de haut vol (type bac)
HOM4 = lire(4, r"les hommes s’élancent d’une plateforme située à \$" + NB + r"\$ m au-dessus de l’eau", "plateforme des hommes")
FEM4 = lire(4, r"et les femmes à \$" + NB + r"\$ m\.", "plateforme des femmes")
M4 = lire(4, r"Un plongeur de masse \$m = " + NB + r"\$ kg", "masse du plongeur")
H4 = lire(4, r"quitte la plateforme à la hauteur \$h = " + NB + r"\$ m\.", "hauteur de départ")
SOC4 = lire(4, r"doit entrer dans l’eau à plus de \$" + NB + r"\$ m de l’aplomb du bord", "consigne de sécurité")
DT4 = lire(4, r"toutes les \$" + NB + r"\$ s pendant la première seconde du saut", "pas du pointage")
TM4 = lire(4, r"une durée de chute de \$" + NB + r"\$ s", "durée mesurée")
VM4 = lire(4, r"une vitesse d’entrée dans l’eau de \$" + NB + r"\$ km/h\.", "vitesse mesurée")
G4 = lire(4, r"Données : \$g = " + NB + r"\$ m/s² ;", "g")
ok((HOM4, FEM4) == (27, 20) and H4 == HOM4 == FIG.EX4_H, "Ex4 : plateformes de 27 m (hommes) et 20 m (femmes), comme en compétition")
ok((M4, SOC4, TM4, VM4, G4) == (FIG.EX4_MASSE, FIG.EX4_SOCLE, FIG.EX4_T_MES, FIG.EX4_V_MES_KMH, FIG.G) and DT4 == F(1, 10), "Ex4 : données ≠ figures.py")
# le pointage se lit sur les deux graphiques de l'énoncé : v_z (6 cm par seconde, 0,4 cm par m/s, de −10 à 2 m/s), v_x (0,5 cm par m/s, décalé de 6,2 cm)
C18 = code.get("vitesse-du-plongeur-par-pointage-video", "")
BAS18, HAUT18 = (C18.split("\\begin{scope}[shift={(0,6.200)}]") + [""])[:2]
MESZ4 = [(x / 6, y / F("0.4") - 10) for x, y in pts_figure(BAS18, "cVitesse", "0.07")]
MESX4 = [(x / 6, y / F("0.5")) for x, y in pts_figure(HAUT18, "cVitesse", "0.07")]
ok([t_ for t_, _ in MESZ4] == [t_ for t_, _ in MESX4] == [DT4 * i_ for i_ in range(11)], "Ex4 : pointage toutes les 0,10 s, de 0 à 1,0 s, sur les deux graphiques")
VX4 = MESX4[0][1] if MESX4 else F(0)
VZ04 = MESZ4[0][1] if MESZ4 else F(0)
VZ14 = MESZ4[-1][1] if MESZ4 else F(0)
AZ4 = (VZ14 - VZ04) / (MESZ4[-1][0] - MESZ4[0][0]) if MESZ4 else F(0)
ok(all(v_ == VX4 for _, v_ in MESX4) and all(abs(v_ - (VZ04 + AZ4 * t_)) <= F(3, 1000) for t_, v_ in MESZ4) and (VX4, VZ04, VZ14) == (2, F("1.5"), F("-8.31"))
   and AZ4 == -G4, "Ex4 : v_x constante, v_z alignée sur une droite de pente −g")
ok((VX4, VZ04) == (FIG.EX4_VX, FIG.EX4_VZ0), "Ex4 : pointage ≠ figures.py")
V04 = rac(VX4 ** 2 + VZ04 ** 2)
ALPHA4 = atan_deg(VZ04 / VX4)
ALPHAE4 = atan_deg(VX4 / VZ04)
TC4 = (VZ04 + rac(VZ04 ** 2 + 2 * G4 * H4)) / G4
DELTA4 = VZ04 ** 2 + 4 * (G4 / 2) * H4
XC4 = VX4 * arr(TC4, 3)
TE4 = rac(H4 / (G4 / 2))
VE4 = rac(V04 ** 2 + 2 * G4 * H4)
KMH4 = arr(VE4, 2) * F(36, 10)
EM4 = M4 * G4 * H4 + M4 * V04 ** 2 / 2
VMS4 = VM4 / F(36, 10)
EC4 = M4 * VMS4 ** 2 / 2
DISS4 = arr_sci(EM4, 2) - arr_sci(EC4, 2)
ok(V04 == F(FIG.EX4_V0).limit_denominator(1000) == F(5, 2) and abs(ALPHA4 - F(FIG.EX4_ALPHA)) < F(1, 10 ** 9) and abs(TC4 - F(FIG.EX4_TC)) < F(1, 10 ** 9)
   and abs(VE4 - F(FIG.EX4_VE)) < F(1, 10 ** 9) and abs(EM4 - F(FIG.EX4_EP0 + FIG.EX4_EC0)) < F(1, 10 ** 6), "Ex4 : calculs de figures.py ≠ calculs refaits")
ok(arr(VX4 * TC4, 2) == arr(XC4, 2) and XC4 > SOC4 and arr(TC4, 2) < TM4 and arr(VE4 * F(36, 10), 1) > VM4 and EC4 < EM4
   and arr(DISS4 / arr_sci(EM4, 2) * 100, 1) == arr((EM4 - EC4) / EM4 * 100, 1) == F("5.5") and arr_sci(EM4 - EC4, 1) == DISS4,
   "Ex4 : consigne respectée ; chute mesurée plus longue, vitesse plus faible, énergie dissipée de 5,5 %")
ok(70 <= KMH4 <= 100 and F(5, 10) <= DISS4 / EM4 * 10 <= 1, "Ex4 : entrée dans l’eau vers 80 à 90 km/h, frottements faibles (5 à 10 %)")
ok(resultat(4, 1) == f"Le plongeur s’élance à $v_0 = {fr(V04, 2)}$ m/s, dans une direction qui fait l’angle $\\alpha \\approx {fr(ALPHA4, 1)}°$ au-dessus de "
   "l’horizontale.", "Ex4 Q1 : résultat")
ok(f"$v_x$ reste égale à ${fr(VX4, 2)}$ m/s ; à $t = 0$, $v_z(0) = {fr(VZ04, 2)}$ m/s." in question(4, 1)
   and f"v_0 &= \\sqrt{{{fr(VX4, 2)}^2 + {fr(VZ04, 2)}^2}} \\\\\n&= \\sqrt{{{fr(V04 ** 2, 2)}}} = {fr(V04, 2)}\\ \\text{{m/s}}" in question(4, 1)
   and f"et $\\tan\\alpha = \\dfrac{{{fr(VZ04, 2)}}}{{{fr(VX4, 2)}}} = {fr(VZ04 / VX4, 3)}$, donc $\\alpha \\approx {fr(ALPHA4, 1)}°$." in question(4, 1),
   "Ex4 Q1 : lecture et calculs")
ok(f"$\\tan\\alpha = \\dfrac{{{fr(VX4, 2)}}}{{{fr(VZ04, 2)}}} \\approx {fr(VX4 / VZ04, 2)}$ donnerait $\\alpha \\approx {fr(ALPHAE4, 1)}°$, l’angle avec la "
   "verticale." in erreur(4, 1) and arr(ALPHA4 + ALPHAE4, 6) == 90, "Ex4 Q1 : erreur fréquente")
ok(resultat(4, 2) == f"Pendant la première seconde, $a_x = 0$ et $a_z = {fr(AZ4, 2)}$ m/s² : $\\vec{{a}} = \\vec{{g}}$. Le mouvement est conforme à une chute "
   "libre : l’action de l’air est négligeable sur cette durée.", "Ex4 Q2 : résultat")
ok(f"Les points de $v_z(t)$ sont alignés, de ${fr(VZ04, 2)}$ m/s à $t = 0$ jusqu’à ${fr(VZ14, 2)}$ m/s à $t = 1{{,}}00$ s :" in question(4, 2)
   and f"a_z = \\dfrac{{{fr(VZ14, 2)} - {fr(VZ04, 2)}}}{{1{{,}}00 - 0}} = {fr(AZ4, 2)}\\ \\text{{m/s}}^2" in question(4, 2)
   and f"$a_x = 0$ et $a_z = -g = -{fr(G4, 2)}$ m/s². C’est ce que donne le pointage." in question(4, 2), "Ex4 Q2 : pente et comparaison")
ok(f"$\\dfrac{{{fr(VZ14, 2)}}}{{1{{,}}00}} = {fr(VZ14, 2)}$ m/s², ce qui ferait croire à tort que $a \\neq g$." in erreur(4, 2)
   and f"il faut une différence, $\\dfrac{{{fr(VZ14, 2)} - {fr(VZ04, 2)}}}{{1{{,}}00}}$." in erreur(4, 2), "Ex4 Q2 : erreur fréquente")
ok(resultat(4, 3) == f"$x(t) = {fr(VX4, 2)}\\,t$ et $z(t) = -{fr(G4 / 2, 3)}\\,t^2 + {fr(VZ04, 2)}\\,t + {fr(H4, 1)}$. La chute dure environ ${fr(TC4, 2)}$ s, "
   f"et le plongeur entre dans l’eau à ${fr(XC4, 2)}$ m de l’aplomb du bord : c’est plus de ${fr(SOC4, 2)}$ m, la consigne est respectée.", "Ex4 Q3 : résultat")
ok(f"x(t) &= {fr(VX4, 2)}\\,t \\\\\nz(t) &= -{fr(G4 / 2, 3)}\\,t^2 + {fr(VZ04, 2)}\\,t + {fr(H4, 1)}" in question(4, 3)
   and f"$z(t) = 0$ donne $-{fr(G4 / 2, 3)}\\,t^2 + {fr(VZ04, 2)}\\,t + {fr(H4, 1)} = 0$. Le discriminant vaut $\\Delta = {fr(VZ04, 2)}^2 + 4 \\times {fr(G4 / 2, 3)} \\times {fr(H4, 1)} \\approx {fr(DELTA4, 1)}$ et la seule racine positive est :"
       in question(4, 3)
   and f"t = \\dfrac{{{fr(VZ04, 2)} + \\sqrt{{{fr(DELTA4, 1)}}}}}{{{fr(G4, 2)}}} \\approx {fr(TC4, 2)}\\ \\text{{s}}" in question(4, 3)
   and f"$x = {fr(VX4, 2)} \\times {fr(TC4, 3)} \\approx {fr(XC4, 2)}$ m, et ${fr(XC4, 2)} > {fr(SOC4, 2)}$." in question(4, 3), "Ex4 Q3 : calculs")
ok(f"résoudre ${fr(G4 / 2, 3)}\\,t^2 = {fr(H4, 1)}$ : on trouverait $t = \\sqrt{{\\dfrac{{{fr(H4, 1)}}}{{{fr(G4 / 2, 3)}}}}} \\approx {fr(TE4, 2)}$ s et "
   f"$x \\approx {fr(VX4 * TE4, 2)}$ m." in erreur(4, 3) and TE4 < TC4, "Ex4 Q3 : erreur fréquente")
ok(resultat(4, 4) == f"D’après le modèle, le plongeur entre dans l’eau à $v_E \\approx {fr(VE4, 1)}$ m/s, c’est-à-dire ${fr(KMH4, 1)}$ km/h environ.",
   "Ex4 Q4 : résultat")
ok("$$\n\\dfrac{1}{2}\\,m\\,v_0^2 + m\\,g\\,h = \\dfrac{1}{2}\\,m\\,v_E^2\n$$\ndonc $v_E = \\sqrt{v_0^2 + 2\\,g\\,h}$." in question(4, 4)
   and f"v_E &= \\sqrt{{{fr(V04, 2)}^2 + 2 \\times {fr(G4, 2)} \\times {fr(H4, 1)}}} \\\\\n&= \\sqrt{{{fr(V04 ** 2 + 2 * G4 * H4, 2)}}} \\approx {fr(VE4, 1)}\\ "
       "\\text{m/s}" in question(4, 4)
   and f"En km/h : ${fr(VE4, 2)} \\times 3{{,}}6 \\approx {fr(KMH4, 1)}$ km/h." in question(4, 4), "Ex4 Q4 : calculs")
ok(f"$\\dfrac{{{fr(VE4, 1)}}}{{3{{,}}6}} \\approx {fr(arr(VE4, 1) / F(36, 10), 1)}$ km/h, l’allure d’un marcheur rapide, invraisemblable après une chute de "
   f"${fr(H4, 1)}$ m." in erreur(4, 4), "Ex4 Q4 : erreur fréquente")
ET4 = (TM4 - arr(TC4, 2)) / arr(TC4, 2)
EV4 = (arr(KMH4, 1) - VM4) / arr(KMH4, 1)
ok(resultat(4, 5) == f"Le modèle donne une chute un peu trop courte, de ${fr(ET4 * 100)}$ %, et une vitesse d’entrée un peu trop grande, de "
   f"${fr(arr(EV4, 2) * 100)}$ % environ ; l’air dissipe environ ${sci(DISS4, 1)}$ J, à peu près ${fr(DISS4 / arr_sci(EM4, 2) * 100, 1)}$ % de l’énergie mécanique. "
   "Ces écarts faibles valident le modèle de la chute libre pour une première étude : les frottements de l’air expliquent les petites différences.",
   "Ex4 Q5 : résultat")
ok(f"Pour la durée, $\\dfrac{{{fr(TM4, 2)} - {fr(TC4, 2)}}}{{{fr(TC4, 2)}}} = {fr(ET4, 2)}$, c’est-à-dire ${fr(ET4 * 100)}$ %. Pour la vitesse, "
   f"$\\dfrac{{{fr(KMH4, 1)} - {fr(VM4)}}}{{{fr(KMH4, 1)}}} \\approx {fr(EV4, 2)}$, c’est-à-dire ${fr(arr(EV4, 2) * 100)}$ % environ." in question(4, 5)
   and f"E_m &= m\\,g\\,h + \\dfrac{{1}}{{2}}\\,m\\,v_0^2 \\\\\n&= {fr(M4, 1)} \\times {fr(G4, 2)} \\times {fr(H4, 1)} \\\\\n&\\quad + \\dfrac{{1}}{{2}} \\times {fr(M4, 1)} \\times "
       f"{fr(V04, 2)}^2 \\\\\n&\\approx {sci(EM4, 2)}\\ \\text{{J}}" in question(4, 5)
   and f"À l’entrée dans l’eau, ${fr(VM4)}$ km/h $= {fr(VMS4, 1)}$ m/s et l’énergie potentielle est nulle :" in question(4, 5)
   and f"E_c &= \\dfrac{{1}}{{2}} \\times {fr(M4, 1)} \\times {fr(VMS4, 1)}^2 \\\\\n&\\approx {sci(EC4, 2)}\\ \\text{{J}}" in question(4, 5)
   and f"L’énergie dissipée vaut environ ${sci(EM4, 2)} - {sci(EC4, 2)} = {sci(DISS4, 1)}$ J. Elle représente $\\dfrac{{{sci(DISS4, 1)}}}{{{sci(EM4, 2)}}} \\approx "
       f"{fr(DISS4 / arr_sci(EM4, 2), 3)}$ de l’énergie mécanique de départ, c’est-à-dire ${fr(DISS4 / arr_sci(EM4, 2) * 100, 1)}$ % environ." in question(4, 5),
   "Ex4 Q5 : écarts et énergies")
EE4 = M4 / 2 * (arr(KMH4, 1) ** 2 - VM4 ** 2)
ok(f"$\\dfrac{{1}}{{2}} \\times {fr(M4, 1)} \\times ({fr(KMH4, 1)}^2 - {fr(VM4)}^2) \\approx {sci(EE4, 1)}$ J, plus de dix fois trop." in erreur(4, 5)
   and EE4 > 10 * DISS4, "Ex4 Q5 : erreur fréquente")

# grandeurs nommées : leur valeur dans chaque question, relue dans chaque relation qui les cite (hors erreur fréquente)
METHODES = [
    'On définit le système, ici l’avion, et le référentiel, celui du porte-avions, supposé galiléen. On recense ensuite chaque action qui s’exerce sur l’avion : à distance, l’attraction de la Terre ; par contact, le pont, les gaz éjectés par les réacteurs et la catapulte.',
    'Pour un mouvement rectiligne, l’accélération est la dérivée de la vitesse : $a = \\dfrac{\\mathrm{d}v}{\\mathrm{d}t}$. Si les points du graphique $v(t)$ sont alignés, $a$ est constante et égale au coefficient directeur de la droite.',
    'On écrit la deuxième loi de Newton, $\\sum \\vec{F} = m\\,\\vec{a}$, puis on la projette sur un axe $x$ horizontal, orienté dans le sens du mouvement : seules les forces horizontales y interviennent.',
    'L’accélération est constante : on obtient $v(t)$ en cherchant une primitive de $a$, puis $x(t)$ en cherchant une primitive de $v(t)$. Les constantes viennent des conditions initiales : à $t = 0$, l’avion est arrêté, en $x = 0$.',
    'Après le coup de pied, plus rien ne touche le ballon : l’action de l’air étant négligée, il ne subit que son poids. On écrit $\\sum \\vec{F} = m\\,\\vec{a}$, puis on projette sur les axes.',
    'On cherche des primitives successives : de $\\vec{a}$ vers $\\vec{v}$, puis de $\\vec{v}$ vers $\\overrightarrow{OG}$. Les constantes sont fixées par les conditions initiales : à $t = 0$, le ballon est en $O$, avec la vitesse $\\vec{v}_0$.',
    'On élimine le temps : on tire $t$ de $x(t)$, puis on le remplace dans $z(t)$. On calcule ensuite l’altitude du ballon à l’aplomb de la ligne de but, pour $x = D$, et on la compare à la hauteur de la barre.',
    'Au sommet $S$, la vitesse est horizontale : $v_z = 0$. On en déduit l’instant $t_S$, puis la hauteur $H = z(t_S)$. Le signe de $v_z$ au passage de la ligne de but indique si le ballon monte ou descend.',
    'Entre deux plaques parallèles soumises à une tension $U$, le champ électrique est uniforme : perpendiculaire aux plaques, il va de la plaque positive vers la plaque négative, et sa valeur est $E = \\dfrac{U}{d}$, avec $d$ en mètres. La force $\\vec{F} = q\\,\\vec{E}$ a le sens de $\\vec{E}$ si $q > 0$, le sens contraire si $q < 0$.',
    'On calcule les deux forces, $F = |q| \\times E$ et $P = m \\times g$, puis leur quotient : une force est négligeable devant une autre si elle est au moins cent fois plus petite.',
    'On applique la deuxième loi de Newton à la goutte, qui ne subit que la force électrique : $q\\,\\vec{E} = m\\,\\vec{a}$. On projette sur les axes, puis on cherche des primitives avec les conditions initiales : à $t = 0$, la goutte est en $O$, avec la vitesse $v_0$ horizontale.',
    'Après les plaques, il n’y a plus de champ et le poids reste négligeable : d’après le principe d’inertie, la goutte va en ligne droite, à vitesse constante, avec la vitesse qu’elle avait à la sortie des plaques. La déviation est proportionnelle à l’accélération $a_y$, donc à la charge $q$.',
    'Les coordonnées de $\\vec{v}_0$ se lisent à $t = 0$ sur les deux graphiques. On en déduit sa valeur par le théorème de Pythagore et l’angle $\\alpha$ par sa tangente : $\\tan\\alpha = \\dfrac{v_z(0)}{v_x(0)}$.',
    'Chaque coordonnée de l’accélération est la dérivée de la coordonnée correspondante de la vitesse : $a_x = \\dfrac{\\mathrm{d}v_x}{\\mathrm{d}t}$ et $a_z = \\dfrac{\\mathrm{d}v_z}{\\mathrm{d}t}$. Si les points sont alignés, la dérivée est le coefficient directeur de la droite.',
    'Avec $\\vec{a} = \\vec{g}$, on cherche des primitives successives, avec les conditions initiales : $G$ part de $x = 0$ et $z = h$, avec $v_x = 2{,}00$ m/s et $v_z(0) = 1{,}50$ m/s. Le plongeur entre dans l’eau quand $z(t) = 0$.',
    'Si seul le poids agit, l’énergie mécanique $E_m = E_c + E_p$ se conserve entre le départ, à $z = h$, et l’entrée dans l’eau, à $z = 0$. La masse se simplifie.',
    'On calcule l’écart relatif entre le modèle et la mesure, $\\dfrac{|\\text{modèle} - \\text{mesure}|}{\\text{modèle}}$, pour la durée et pour la vitesse. L’énergie dissipée par l’action de l’air est la diminution de l’énergie mécanique entre le départ et l’entrée dans l’eau.',
]
TITRES_ETAPES = [
    'Les forces verticales',
    'Les forces horizontales',
    'Les points sont alignés',
    'Le coefficient directeur',
    'La projection sur l’axe horizontal',
    'Le calcul',
    'Les équations horaires',
    'L’instant de sortie',
    'La vitesse de sortie',
    'La deuxième loi de Newton',
    'La projection sur les axes',
    'Les coordonnées de la vitesse initiale',
    'La vitesse, puis la position',
    'L’équation de la trajectoire',
    'L’altitude à l’aplomb de la ligne de but',
    'L’instant et la hauteur du sommet',
    'Le sens du mouvement au-dessus de la ligne de but',
    'La valeur du champ',
    'Le sens de la force',
    'Les deux forces',
    'Le quotient',
    'L’accélération',
    'Les équations horaires et la trajectoire',
    'La déviation à la sortie',
    'La vitesse à la sortie des plaques',
    'La montée après les plaques',
    'La charge de la deuxième goutte',
    'La lecture des graphiques',
    'La valeur et la direction',
    'La coordonnée horizontale',
    'La coordonnée verticale',
    'La comparaison avec la deuxième loi',
    'Les équations horaires',
    'La durée de la chute',
    'Le point d’entrée',
    'La conservation de l’énergie mécanique',
    'Le calcul',
    'Les écarts relatifs',
    'L’énergie dissipée',
]
QUESTIONS_POSEES = [
    '1. Faire le bilan des forces qui s’exercent sur l’avion pendant le catapultage et les représenter.',
    '2. Déterminer l’accélération de l’avion à l’aide du graphique. Est-elle constante ?',
    '3. Appliquer la deuxième loi de Newton pour calculer la valeur $F_C$ de la force exercée par la catapulte.',
    '4. Établir les expressions de $v(t)$ et de $x(t)$, puis vérifier que l’avion peut décoller au bout des $75{,}0$ m de la catapulte.',
    '1. Appliquer la deuxième loi de Newton au ballon et en déduire les coordonnées de son accélération.',
    '2. Établir les équations horaires $v_x(t)$, $v_z(t)$, $x(t)$ et $z(t)$ du mouvement.',
    '3. Établir l’équation de la trajectoire. La pénalité est-elle réussie ?',
    '4. Calculer la hauteur maximale atteinte par le ballon. Quand il passe à l’aplomb de la ligne de but, le ballon monte-t-il ou descend-il ?',
    '1. Donner la direction et le sens du champ électrique entre les plaques, puis calculer sa valeur $E$. Dans quel sens la goutte est-elle déviée ?',
    '2. Comparer le poids de la goutte et la force électrique qu’elle subit. Conclure.',
    '3. Établir les équations horaires du mouvement entre les plaques, puis l’équation de la trajectoire. Calculer la déviation $y_S$ de la goutte à la sortie des plaques.',
    "4. Quel est le mouvement de la goutte après les plaques ? Calculer sa déviation $Y$ sur le support, puis la charge $q'$ d’une goutte qui frapperait le support $0{,}600$ mm au-dessus de l’axe.",
    '1. À l’aide du document 2, déterminer la valeur $v_0$ de la vitesse initiale du plongeur et l’angle $\\alpha$ qu’elle fait avec l’horizontale.',
    '2. Déterminer les coordonnées de l’accélération de $G$ pendant la première seconde. Montrer que ce résultat est conforme à la deuxième loi de Newton si le plongeur ne subit que son poids.',
    '3. Établir les équations horaires $x(t)$ et $z(t)$. Calculer la durée de la chute et l’abscisse du point d’entrée dans l’eau. La consigne de sécurité est-elle respectée ?',
    '4. En utilisant la conservation de l’énergie mécanique, calculer la vitesse d’entrée dans l’eau, en km/h.',
    '5. Comparer les résultats du modèle aux mesures du document 3. Calculer l’énergie dissipée par l’action de l’air et conclure sur la validité du modèle de la chute libre.',
]
ok(re.findall(r"^::: methode\n(.*?)\n:::", CORPS, re.S | re.M) == METHODES, "méthodes ≠ attendues")
ok(re.findall(r"^::: etape (.*)$", CORPS, re.M) == TITRES_ETAPES, "titres des étapes ≠ attendus")
ok(re.findall(r"^(\d+\. .*)$", CORPS, re.M) == QUESTIONS_POSEES, "questions posées ≠ attendues")
ok(len(METHODES) == len(QUESTIONS_POSEES) == 17 and len(TITRES_ETAPES) >= 34, "17 méthodes, au moins 34 étapes, 17 questions")


def G_(v, u=None):
    """Grandeur nommée, donnée dans l'unité u (ses nombres « bruts » sont ceux de cette unité)."""
    if u is None:
        return Grandeur(F(v), F(v), None)
    fac, d = UNITES[u]
    return Grandeur(F(v) * fac, F(v), d)


VALEURS = {
    (1, 1): {"m": G_(M1, "kg"), "g": G_(G1, "Nparkg"), "P": G_(P1, "N"), "R": G_(P1, "N")},
    (1, 2): {"a": G_(A1, "mpars2")},
    (1, 3): {"FC": G_(FC1, "N"), "FR": G_(FR1, "N"), "m": G_(M1, "kg"), "a": G_(A1, "mpars2")},
    (1, 4): {"a": G_(A1, "mpars2")},
    (2, 1): {"m": G_(M2, "kg"), "g": G_(G2, "mpars2")},
    (2, 2): {"v0": G_(V02, "mpars"), "alpha": G_(ALPHA2, "deg"), "g": G_(G2, "mpars2")},
    (2, 3): {"v0": G_(V02, "mpars"), "alpha": G_(ALPHA2, "deg"), "g": G_(G2, "mpars2")},
    (2, 4): {"v0": G_(V02, "mpars"), "alpha": G_(ALPHA2, "deg"), "g": G_(G2, "mpars2")},
    (3, 1): {"U": G_(U3, "V"), "d": G_(D3, "m"), "E": G_(E3, "Vparm")},
    (3, 2): {"q": G_(Q3, "C"), "E": G_(E3, "Vparm"), "m": G_(M3, "kg"), "g": G_(G3, "Nparkg"), "F": G_(F3, "N"), "P": G_(P3, "N")},
    (3, 3): {"q": G_(Q3, "C"), "E": G_(E3, "Vparm"), "m": G_(M3, "kg"), "ay": G_(A3, "mpars2"), "v0": G_(V03, "mpars"), "L": G_(L3, "m"),
             "yS": G_(YS3, "m"), "d": G_(D3, "m")},
    (3, 4): {"L": G_(L3, "m"), "v0": G_(V03, "mpars"), "tau": G_(TAU3, "s"), "vx": G_(V03, "mpars"), "vy": G_(VY3, "mpars"), "ay": G_(A3, "mpars2"),
             "D": G_(DS3, "m"), "Y": G_(Y3 * 1000, "mm"), "q": G_(Q3, "C"), "q'": G_(QB3, "C")},
    (4, 1): {"v0": G_(V04, "mpars"), "vx": G_(VX4, "mpars"), "vz_0_": G_(VZ04, "mpars")},
    (4, 2): {"ax": G_(0, "mpars2"), "az": G_(AZ4, "mpars2"), "g": G_(G4, "mpars2")},
    (4, 3): {"h": G_(H4, "m"), "vx": G_(VX4, "mpars"), "vz_0_": G_(VZ04, "mpars")},
    (4, 4): {"v0": G_(V04, "mpars"), "g": G_(G4, "mpars2"), "h": G_(H4, "m"), "m": G_(M4, "kg")},
    (4, 5): {"m": G_(M4, "kg"), "g": G_(G4, "mpars2"), "h": G_(H4, "m"), "v0": G_(V04, "mpars")},
}
ok(sorted(VALEURS) == [(k, q) for k in sorted(CO) for q in range(1, QUESTIONS[k] + 1)], "grandeurs nommées : une entrée par question")
for (k, q), val_ in VALEURS.items():
    texte_q = une_ligne(sans_erreur(question(k, q)))
    for ligne in texte_q.splitlines():
        relations(ligne, f"Ex{k} Q{q} (grandeurs nommées)", val_)
    mots = {t[1] for t in jetons(texte_q, val_) if t[0] == "autre"}
    for nom_ in val_:
        ok(nom_ in mots, f"Ex{k} Q{q} : la grandeur {nom_} n’est pas écrite")


# chaque nombre écrit dans un exercice : une donnée, un résultat ou une conversion de l'exercice (avec son unité)
def permis(liste):
    si_, nus = set(), set()
    for v_, u_ in liste:
        nus.add(F(v_))
        if u_ and UNITES[u_][1] is not None:
            fac, d = UNITES[u_]
            si_.add((F(v_) * fac, d))
    return si_, nus


def deux(*vals):
    """Chaque valeur, avec son unité et sans unité."""
    res = []
    for v_, u_ in vals:
        res += [(v_, u_), (v_, None)]
    return res


CONVERSIONS = [(0, None), (1, None), (2, None), (4, None), (100, None), (1000, None), (F(36, 10), None)]
NOMBRES = {
    1: deux((L1, "m"), (M1, "kg"), (FR1, "N"), (VMIN1, "kmparh"), (DT1, "s"), (G1, "Nparkg"), (P1, "N"), (arr_sci(P1, 2), "N"), (A1, "mpars2"),
            (SOMME1, "N"), (FC1, "N"), (T1r, "s"), (arr(T1, 2), "s"), (arr(V1, 1), "mpars"), (arr(KMH1, 0), "kmparh"), (A1 / 2, None),
            (arr(A1 / G1, 1), None), (M1, "N"), (arr(T1E, 2), "s"), (arr(V1E, 1), "mpars"), (arr(arr(V1E, 1) * F(36, 10), 0), "kmparh"), (1, "s"), (2, "s"), (L1, None))
       + deux(*[(v_, "mpars") for _, v_ in MES1]) + deux(*[(t_, "s") for t_, _ in MES1]),
    2: deux((BARRE2, "m"), (D2, "m"), (M2, "kg"), (V02, "mpars"), (ALPHA2, None), (G2, "mpars2"), (arr(VX2, 1), "mpars"), (arr(VZ2, 1), "mpars"),
            (arr(G2 / 2, 2), None), (arr_sci(K2, 2), None), (-arr_sci(K2, 2), None), (arr(T2_, 3), None), (arr(TERME1, 2), None), (arr(TERME2, 2), None),
            (arr(ZB2, 2), "m"), (arr(TS2, 2), "s"), (arr(VZ2, 2), None), (arr(H2, 1), "m"), (arr(XS2, 1), "m"), (arr(VX2, 2), None), (arr(TB2, 2), "s"),
            (arr(VZB2, 1), "mpars"), (arr(M2 * G2, 2), "N"), (G2, "mpars2"), (arr(ZE1, 1), "m"), (arr(ZE2, 1), "m"), (1, "s"), (arr(ZERR2, 2), "m"),
            (arr(HE2, 1), "m"), (-G2, "mpars2"), (-G2, None), (-arr(G2 / 2, 2), None), (arr(VZB2, 1), None), (3, None)),
    3: deux((M3, "kg"), (Q3, "C"), (-Q3, None), (V03, "mpars"), (U3 / 1000, "kV"), (U3, "V"), (D3 * 1000, "mm"), (D3, "m"), (L3 * 1000, "mm"), (L3, "m"),
            (DS3 * 1000, "mm"), (DS3, "m"), (Y2_3 * 1000, "mm"), (G3, "Nparkg"), (E3, "Vparm"), (F3, "N"), (arr_sci(P3, 2), "N"), (arr(RAP3, 0), None),
            (A3, "mpars2"), (C3, None), (YS3, "m"), (YS3 * 1000, "mm"), (D3 * 500, "mm"), (TAU3, "s"), (VY3, "mpars"), (TD3, "s"), (MONT3, "m"),
            (MONT3 * 1000, None), (Y3 * 1000, "mm"), (Y3 * 1000, None), (Y2_3 * 1000, None), (QB3, "C"), (U3 / (D3 * 1000), "Vparm"), (E3 / 100, "Vparm"),
            (F3 / 100, "N"), (YSE3, "m"), (A3 / V03 ** 2, None), (L3 + DS3, None), (L3 + DS3, "m"), (arr_sci(YE3, 2), "m"), (arr(YE3 * 1000, 2), "mm"), (V03, None), (L3, None), (DS3, None)),
    4: deux((HOM4, "m"), (FEM4, "m"), (M4, "kg"), (H4, "m"), (SOC4, "m"), (DT4, "s"), (TM4, "s"), (VM4, "kmparh"), (G4, "mpars2"), (VX4, "mpars"),
            (VZ04, "mpars"), (VZ14, "mpars"), (V04, "mpars"), (V04 ** 2, None), (VZ04 / VX4, None), (arr(ALPHA4, 1), None), (arr(VX4 / VZ04, 2), None),
            (arr(ALPHAE4, 1), None), (AZ4, "mpars2"), (-G4, "mpars2"), (G4 / 2, None), (arr(DELTA4, 1), None), (arr(TC4, 2), "s"), (arr(TC4, 3), None),
            (arr(XC4, 2), "m"), (arr(TE4, 2), "s"), (arr(VX4 * TE4, 2), "m"), (arr(VE4, 1), "mpars"), (V04 ** 2 + 2 * G4 * H4, None),
            (arr(VE4, 2), None), (arr(KMH4, 1), "kmparh"), (arr(arr(VE4, 1) / F(36, 10), 1), "kmparh"), (ET4, None), (ET4 * 100, None),
            (arr(EV4, 2), None), (arr(EV4, 2) * 100, None), (arr_sci(EM4, 2), "J"), (VMS4, "mpars"), (arr_sci(EC4, 2), "J"), (DISS4, "J"),
            (arr(DISS4 / arr_sci(EM4, 2), 3), None), (arr(DISS4 / arr_sci(EM4, 2) * 100, 1), None), (arr_sci(EE4, 1), "J"), (1, "s"), (VM4, None),
            (arr(KMH4, 1), None), (TM4, None), (arr(TC4, 2), None), (M4, None), (H4, None), (G4, None), (VZ14, None), (VZ04, None), (VX4, None),
            (arr(VZ14, 2), "mpars2"), (V04, None), (VMS4, None), (G4 / 2, None), (arr(VE4, 1), None)),
}


def inventaire(zone, liste, ou):
    si_ok, nus_ok = permis(liste + CONVERSIONS)
    zone = re.sub(r"^\*[^*\n]+\*$", " ", zone, flags=re.M)                        # ligne de thème (relue plus loin)
    zone = re.sub(r"^(?:\d+\. |#### Question \d+ :)", " ", zone, flags=re.M)     # numéros des questions (relus plus loin)
    zone = re.sub(r"\[IMAGE_\d+\]|\{Lycée\}|\*\*Document \d", " ", zone)
    zone = re.sub(r"questions? \d(?: et \d)?|documents? \d(?: et \d)?|exercice \d|_\{\d+[a-z]?\}|_\d",
                  " ", zone)
    lus = 0
    for ligne in une_ligne(zone).splitlines():
        toks = jetons(ligne)
        for i_, t_ in enumerate(toks):
            if t_[0] != "num" or (i_ and toks[i_ - 1] == ("op", "^")):
                continue
            v_, j_, d_, si = t_[1][0], i_ + 1, None, t_[1][0]
            if i_ and toks[i_ - 1] == ("op", "-") and (i_ < 2 or toks[i_ - 2][0] in ("rel", "sep", "autre", "op") and toks[i_ - 2] != ("op", ")")):
                v_, si = -v_, -si                                                       # nombre négatif
            while j_ < len(toks) and toks[j_][0] == "unit":
                fac, dd = UNITES[toks[j_][1]]
                if dd is not None:
                    si, d_ = si * fac, dd
                j_ += 1
            lus += 1
            ok(((si, d_) in si_ok) if d_ is not None else (v_ in nus_ok or -v_ in nus_ok),
               f"{ou} : nombre inattendu « {lisible(toks[max(0, i_ - 3):j_ + 2])} » ({ligne.strip()[:70]}…)")
    return lus


LUS_MIN = {1: 83, 2: 91, 3: 97, 4: 165}
for k in sorted(EN):
    lus_ = inventaire(EN[k] + CO[k], NOMBRES[k], f"Ex{k}")
    ok(lus_ >= LUS_MIN[k], f"Ex{k} : {lus_} nombres relus")
# grandeurs écrites en tête d'un calcul dans les corrigés : seulement celles dont la dimension est connue
for k in sorted(CO):
    for g_ in re.findall(r"(?<![\\\w{])([A-Za-z](?:_\{?\\?\w+(?:\{\w+\})?\}?)?'?)(?:\^2)?\s*&=", CO[k]):
        ok(norm(g_).strip() in SYMB_DIM, f"Ex{k} : grandeur inconnue {g_}")
# classes citées : la Terminale seulement
for champ in ("titre", "titreSeo", "titreCourt", "description", "chapo", "resume", "theme"):
    classes = re.findall(r"\b(Seconde|2de|Première|1re|Terminale|Tle|\de)\b", INFO[champ])
    ok(set(classes) <= {"Terminale", "Tle"}, f"{champ} : classes citées {classes}")
LIENS = ("Le [formulaire de mécanique](/ressources-gratuites/physique-chimie/formules-de-mecanique/) rassemble les relations utiles à ces exercices, les "
         "[exercices corrigés sur l’énergie cinétique](/ressources-gratuites/exercices-corriges-physique-chimie/energie-cinetique-3e/) reprennent la conversion des "
         "vitesses et l’énergie, utilisées dans l’exercice 4, et les [exercices corrigés sur le poids et la masse]"
         "(/ressources-gratuites/exercices-corriges-physique-chimie/poids-et-masse-3e/) revoient la différence entre ces deux grandeurs.")
ok(LIENS in CORPS, "paragraphe des liens : texte des liens")
ok(not re.findall(r"\b(Seconde|2de|Première|1re|\de)\b", CORPS.replace(LIENS, "")), "classes citées dans la page")
ok(CORPS.count("$\\sum \\vec{F} = m\\,\\vec{a}$") >= 3 and "$m\\,\\vec{g} = m\\,\\vec{a}$" in CORPS and "$q\\,\\vec{E} = m\\,\\vec{a}$" in CORPS,
   "deuxième loi de Newton écrite dans le rappel, pour le ballon, le plongeur et la goutte")
ok("près de dix fois plus" in CORPS and "plus de trois fois l’intensité de la pesanteur" in CORPS and "près d’un tiers" in CORPS
   and "plus du double" in CORPS and "mille fois trop peu" in CORPS and "deux fois trop" in CORPS and "plus de dix fois trop" in CORPS,
   "ordres de grandeur écrits en lettres")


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


def vecteurs(c_):
    """Vecteurs (forces, vitesses) : flèche Stealth de 2,8 mm ; couleur, origine, extrémité."""
    return [(o.split(",")[0], a, b, c, d) for o, a, b, c, d in segments(c_) if "Stealth[length=2.8mm" in o]


def noeuds(c_):
    return [(o, float(x), float(y), t) for o, x, y, t in re.findall(rf"\\node\[([^\]]*)\](?: \(\w+\))? at {PT} \{{(.*)\}};$", c_, re.M)]


def noeud(c_, texte, rang=0):
    res = [n_ for n_ in noeuds(c_) if n_[3] == texte]
    ok(len(res) > rang, f"texte « {texte} » : {len(res)} fois")
    return res[rang] if len(res) > rang else ("", 0.0, 0.0, "")


def proche(a, b, tol=0.003):
    return abs(float(a) - float(b)) <= tol


def courbes(c_, coul):
    """Courbes « plot coordinates » d'une couleur : listes de points."""
    return [[(float(x), float(y)) for x, y in re.findall(PT, m.group(2))]
            for m in re.finditer(r"\\draw\[([^\]]*)\] plot coordinates \{([^{}]*)\};", c_) if m.group(1).split(",")[0] == coul]


def graduations(c_, quoi, xmin, xmax, lx, xgrad, xdec, ymin, ymax, ly, ygrad, ydec):
    """Graduations d'un repère : chaque valeur sous l'axe des abscisses et à gauche de l'axe des ordonnées, à sa place."""
    xmin, xmax, xgrad, ymin, ymax, ygrad = map(F, (xmin, xmax, xgrad, ymin, ymax, ygrad))
    sx, sy = lx / (xmax - xmin), ly / (ymax - ymin)
    v = xmin
    while v <= xmax:
        ok(any(n_[3] == f"${fr(v, xdec) if v else '0'}$" and "anchor=north" in n_[0] and proche(n_[1], (v - xmin) * sx) and proche(n_[2], -0.08)
               for n_ in noeuds(c_)), f"{quoi} : graduation {float(v)} de l’axe des abscisses")
        v += xgrad
    v = ymin
    while v <= ymax:
        ok(any(n_[3] == f"${fr(v, ydec) if v else '0'}$" and "anchor=east" in n_[0] and proche(n_[1], -0.08) and proche(n_[2], (v - ymin) * sy)
               for n_ in noeuds(c_)), f"{quoi} : graduation {float(v)} de l’axe des ordonnées")
        v += ygrad


def vec(c_, coul):
    res = [v_ for v_ in vecteurs(c_) if v_[0] == coul]
    ok(len(res) == 1, f"un seul vecteur {coul} ({len(res)})")
    return res[0] if res else ("", 0.0, 0.0, 0.0, 0.0)


def longueur(v_):
    return math.hypot(v_[3] - v_[1], v_[4] - v_[2])


def angle(v_):
    return math.degrees(math.atan2(v_[4] - v_[2], v_[3] - v_[1]))


TEXTES = {
    'catapultage-sur-le-pont-du-porte-avions': ['G', 'catapulte : $75{,}0$ m', 'O', 'x', 'sens du mouvement'],
    'vitesse-de-l-avion-pendant-le-catapultage': ['$0$', '$0{,}5$', '$1{,}0$', '$1{,}5$', '$2{,}0$', '$0$', '$10$', '$20$', '$30$', '$40$', '$50$',
                                                  '$60$', '$70$', '$t$ (s)', '$v$ (m/s)'],
    'forces-sur-l-avion-catapulte': ['G', '$\\vec{P}$', '$\\vec{R}$', '$\\vec{F}_R$', '$\\vec{F}_C$', '$\\vec{P}$ : poids',
                                     '$\\vec{R}$ : réaction du pont', '$\\vec{F}_R$ : poussée des réacteurs', '$\\vec{F}_C$ : force de la catapulte',
                                     '$1 \\times 10^{5}$ N'],
    'acceleration-pente-de-la-droite': ['$0$', '$0{,}5$', '$1{,}0$', '$1{,}5$', '$2{,}0$', '$0$', '$10$', '$20$', '$30$', '$40$', '$50$', '$60$',
                                        '$70$', '$t$ (s)', '$v$ (m/s)', '$\\Delta t = 1{,}00$ s', '$\\Delta v = 32{,}0$ m/s',
                                        '$a = \\dfrac{\\Delta v}{\\Delta t} = 32{,}0$ m/s²'],
    'somme-des-forces-horizontales': ['$\\vec{F}_C$ : $4{,}90 \\times 10^{5}$ N', '$\\vec{F}_R$', '$1{,}50 \\times 10^{5}$ N',
                                      '$m\\,\\vec{a}$ : $2{,}00 \\times 10^{4} \\times 32{,}0 = 6{,}40 \\times 10^{5}$ N', '$1 \\times 10^{5}$ N'],
    'position-de-l-avion-au-bout-de-la-catapulte': ['$0$', '$0{,}5$', '$1{,}0$', '$1{,}5$', '$2{,}0$', '$0$', '$20$', '$40$', '$60$', '$80$',
                                                    '$t$ (s)', '$x$ (m)', 'bout de la catapulte : $75{,}0$ m', '$2{,}17$ s', '$x(t) = 16{,}0\\,t^2$',
                                                    'en sortie : $v \\approx 69{,}3$ m/s', 'soit $249$ km/h'],
    'penalite-au-rugby': ['x', 'z', 'O', '$\\vec{v}_0$', '$\\alpha$', '$40{,}0$ m', '$3{,}00$ m', 'barre', 'poteau'],
    'seul-le-poids-agit-sur-le-ballon': ['$\\vec{P} = m\\,\\vec{g}$', '$\\vec{v}$', '$\\vec{a} = \\vec{g}$, vertical, vers le bas',
                                         'seule force : le poids'],
    'coordonnees-de-la-vitesse-initiale-du-ballon': ['x', 'z', '$40{,}0°$', '$v_0 = 22{,}0$ m/s', '$v_{0x} = v_0 \\cos\\alpha \\approx 16{,}9$ m/s',
                                                     '$v_{0z} = v_0 \\sin\\alpha$', '$\\approx 14{,}1$ m/s'],
    'trajectoire-au-dessus-de-la-barre': ['$0$', '$10$', '$20$', '$30$', '$40$', '$50$', '$0$', '$2$', '$4$', '$6$', '$8$', '$10$', '$12$',
                                          '$x$ (m)', '$z$ (m)', 'ballon : $5{,}93$ m', 'barre : $3{,}00$ m',
                                          '$z = -1{,}73 \\times 10^{-2}\\,x^2 + 0{,}839\\,x$'],
    'sommet-de-la-trajectoire-du-ballon': ['$0$', '$10$', '$20$', '$30$', '$40$', '$50$', '$0$', '$2$', '$4$', '$6$', '$8$', '$10$', '$12$',
                                           '$x$ (m)', '$z$ (m)', 'sommet S : $v_z = 0$', '$H \\approx 10{,}2$ m', '$24{,}3$ m', 'le ballon',
                                           'redescend'],
    'tete-d-imprimante-a-jet-d-encre': ['y', 'x', 'O', '$L = 12{,}0$ mm', '$D = 14{,}0$ mm', '$d$', 'A', 'B', 'buse', 'électrode', 'de charge',
                                        'support'],
    'champ-et-force-entre-les-plaques': ['$+$', '$-$', '$+$', '$-$', '$+$', '$-$', '$+$', '$-$', '$+$', '$-$', '$+$', '$-$', '$\\vec{E}$',
                                         '$\\vec{F} = q\\,\\vec{E}$', '$q < 0$', 'plaque A', 'plaque B'],
    'force-electrique-et-poids-de-la-goutte': ['force électrique : $F = 1{,}80 \\times 10^{-7}$ N', 'poids : $P \\approx 1{,}18 \\times 10^{-9}$ N',
                                               'environ 153 fois plus petit', 'à la même échelle'],
    'trajectoire-de-la-goutte-entre-les-plaques': ['$0$', '$2$', '$4$', '$6$', '$8$', '$10$', '$12$', '$0$', '$0{,}1$', '$0{,}2$', '$0{,}3$',
                                                   '$x$ (mm)', '$y$ (mm)', 'sortie : $y_S = 0{,}270$ mm', '$y = 1{,}875\\,x^2$ (en mètres)'],
    'deviation-de-la-goutte-sur-le-support': ['$0$', '$4$', '$8$', '$12$', '$16$', '$20$', '$24$', '$28$', '$0$', '$0{,}2$', '$0{,}4$', '$0{,}6$',
                                              '$0{,}8$', '$1{,}0$', '$x$ (mm)', '$y$ (mm)', '$Y = 0{,}900$ mm', "$q'$ : $0{,}600$ mm", 'sortie des',
                                              'plaques'],
    'plongeon-de-haut-vol': ['x', 'z', 'O', 'G, au départ', '$27{,}0$ m', '$3{,}00$ m', 'entrée interdite', 'tour'],
    'vitesse-du-plongeur-par-pointage-video': ['$0$', '$0{,}2$', '$0{,}4$', '$0{,}6$', '$0{,}8$', '$1{,}0$', '$-10$', '$-8$', '$-6$', '$-4$', '$-2$',
                                               '$0$', '$2$', '$t$ (s)', '$v_z$ (m/s)', '$0$', '$0{,}2$', '$0{,}4$', '$0{,}6$', '$0{,}8$', '$1{,}0$',
                                               '$0$', '$1$', '$2$', '$3$', '$t$ (s)', '$v_x$ (m/s)'],
    'vitesse-initiale-du-plongeur': ['x', 'z', '$\\alpha \\approx 36{,}9°$', '$v_0 = 2{,}50$ m/s', '$v_x = 2{,}00$ m/s', '$v_z(0) = 1{,}50$ m/s'],
    'acceleration-verticale-du-plongeur': ['$0$', '$0{,}2$', '$0{,}4$', '$0{,}6$', '$0{,}8$', '$1{,}0$', '$-10$', '$-8$', '$-6$', '$-4$', '$-2$',
                                           '$0$', '$2$', '$t$ (s)', '$v_z$ (m/s)', '$\\Delta t = 1{,}00$ s', '$\\Delta v_z = -9{,}81$ m/s',
                                           '$a_z = \\dfrac{\\Delta v_z}{\\Delta t} = -9{,}81$ m/s²'],
    'point-d-entree-dans-l-eau': ['$0$', '$1$', '$2$', '$3$', '$4$', '$5$', '$6$', '$0$', '$4$', '$8$', '$12$', '$16$', '$20$', '$24$', '$28$',
                                  '$x$ (m)', '$z$ (m)', 'interdit', '$x \\approx 5{,}01$ m', 'durée de la chute : $t \\approx 2{,}50$ s'],
    'energies-du-plongeur': ['au départ', 'à l’entrée dans l’eau', '$E_p$', '$19{,}9$ kJ', '$E_c = 0{,}23$ kJ', '$E_c$', '$20{,}1$ kJ',
                             '$E_m$ conservée'],
    'modele-et-mesures-du-plongeon': ['durée de la chute', 'modèle : $2{,}50$ s', 'mesure : $2{,}55$ s', 'vitesse d’entrée',
                                      'modèle : $83{,}3$ km/h', 'mesure : $81$ km/h'],
    'carte-exercices-deuxieme-loi-de-newton': ['Deuxième loi de Newton', 'Exercices corrigés · Terminale', 'Le catapultage d’un avion',
                                               'La pénalité au rugby', 'L’imprimante à jet d’encre', 'Type bac : le plongeon de haut vol'],
}
ok(list(TEXTES) == noms_fig, "figures : liste ou ordre ≠ TEXTES")
for nom, attendus in TEXTES.items():
    ok(textes(code.get(nom, "")) == attendus, f"{nom} : textes du schéma ≠ attendus ({textes(code.get(nom, ''))[:4]}…)")
T_ = TEXTES
ok(f"catapulte : ${fr(L1, 1)}$ m" in T_["catapultage-sur-le-pont-du-porte-avions"]
   and f"$\\Delta v = {fr(V_DE1[2] - V_DE1[1], 1)}$ m/s" in T_["acceleration-pente-de-la-droite"]
   and f"$a = \\dfrac{{\\Delta v}}{{\\Delta t}} = {fr(A1, 1)}$ m/s²" in T_["acceleration-pente-de-la-droite"]
   and f"$\\vec{{F}}_C$ : ${sci(FC1, 2)}$ N" in T_["somme-des-forces-horizontales"] and f"${sci(FR1, 2)}$ N" in T_["somme-des-forces-horizontales"]
   and f"$m\\,\\vec{{a}}$ : ${sci(M1, 2)} \\times {fr(A1, 1)} = {sci(SOMME1, 2)}$ N" in T_["somme-des-forces-horizontales"]
   and T_["position-de-l-avion-au-bout-de-la-catapulte"][-5:] == [f"bout de la catapulte : ${fr(L1, 1)}$ m", f"${fr(T1, 2)}$ s", f"$x(t) = {fr(A1 / 2, 1)}\\,t^2$",
                                                                  f"en sortie : $v \\approx {fr(V1, 1)}$ m/s", f"soit ${fr(KMH1, 0)}$ km/h"]
   and f"${fr(D2, 1)}$ m" in T_["penalite-au-rugby"] and f"${fr(BARRE2, 2)}$ m" in T_["penalite-au-rugby"]
   and [f"${fr(ALPHA2, 1)}°$", f"$v_0 = {fr(V02, 1)}$ m/s", f"$v_{{0x}} = v_0 \\cos\\alpha \\approx {fr(VX2, 1)}$ m/s", "$v_{0z} = v_0 \\sin\\alpha$",
        f"$\\approx {fr(VZ2, 1)}$ m/s"] == T_["coordonnees-de-la-vitesse-initiale-du-ballon"][-5:]
   and T_["trajectoire-au-dessus-de-la-barre"][-3:] == [f"ballon : ${fr(ZB2, 2)}$ m", f"barre : ${fr(BARRE2, 2)}$ m",
                                                         f"$z = {sci(-K2, 2)}\\,x^2 + {fr(T2_, 3)}\\,x$"]
   and f"$H \\approx {fr(H2, 1)}$ m" in T_["sommet-de-la-trajectoire-du-ballon"] and f"${fr(XS2, 1)}$ m" in T_["sommet-de-la-trajectoire-du-ballon"]
   and f"$L = {fr(L3 * 1000, 1)}$ mm" in T_["tete-d-imprimante-a-jet-d-encre"] and f"$D = {fr(DS3 * 1000, 1)}$ mm" in T_["tete-d-imprimante-a-jet-d-encre"]
   and T_["force-electrique-et-poids-de-la-goutte"] == [f"force électrique : $F = {sci(F3, 2)}$ N", f"poids : $P \\approx {sci(P3, 2)}$ N",
                                                         f"environ {fr(RAP3, 0)} fois plus petit", "à la même échelle"]
   and f"sortie : $y_S = {fr(YS3 * 1000, 3)}$ mm" in T_["trajectoire-de-la-goutte-entre-les-plaques"]
   and f"$y = {fr(C3)}\\,x^2$ (en mètres)" in T_["trajectoire-de-la-goutte-entre-les-plaques"]
   and f"$Y = {fr(Y3 * 1000, 3)}$ mm" in T_["deviation-de-la-goutte-sur-le-support"]
   and f"$q'$ : ${fr(Y2_3 * 1000, 3)}$ mm" in T_["deviation-de-la-goutte-sur-le-support"]
   and f"${fr(H4, 1)}$ m" in T_["plongeon-de-haut-vol"] and f"${fr(SOC4, 2)}$ m" in T_["plongeon-de-haut-vol"]
   and T_["vitesse-initiale-du-plongeur"][-4:] == [f"$\\alpha \\approx {fr(ALPHA4, 1)}°$", f"$v_0 = {fr(V04, 2)}$ m/s", f"$v_x = {fr(VX4, 2)}$ m/s",
                                                   f"$v_z(0) = {fr(VZ04, 2)}$ m/s"]
   and T_["acceleration-verticale-du-plongeur"][-3:] == ["$\\Delta t = 1{,}00$ s", f"$\\Delta v_z = {fr(VZ14 - VZ04, 2)}$ m/s",
                                                          f"$a_z = \\dfrac{{\\Delta v_z}}{{\\Delta t}} = {fr(AZ4, 2)}$ m/s²"]
   and T_["point-d-entree-dans-l-eau"][-3:] == ["interdit", f"$x \\approx {fr(XC4, 2)}$ m", f"durée de la chute : $t \\approx {fr(TC4, 2)}$ s"]
   and [f"${fr(M4 * G4 * H4 / 1000, 1)}$ kJ", f"$E_c = {fr(M4 * V04 ** 2 / 2000, 2)}$ kJ", f"${fr(EM4 / 1000, 1)}$ kJ"]
   == [t_ for t_ in T_["energies-du-plongeur"] if "kJ" in t_]
   and T_["modele-et-mesures-du-plongeon"] == ["durée de la chute", f"modèle : ${fr(TC4, 2)}$ s", f"mesure : ${fr(TM4, 2)}$ s", "vitesse d’entrée",
                                                f"modèle : ${fr(KMH4, 1)}$ km/h", f"mesure : ${fr(VM4)}$ km/h"], "textes des schémas ≠ valeurs recalculées")
# les images des énoncés ne donnent pas les réponses
ENONCES = {
    "catapultage-sur-le-pont-du-porte-avions": ["32", "4,90", "4{,}90", "249", "69", "2,17", "2{,}17", "1,96", "1{,}96", "\\vec", "F_C", "décolle"],
    "vitesse-de-l-avion-pendant-le-catapultage": ["32", "a =", "pente", "\\Delta"],
    "penalite-au-rugby": ["5,93", "5{,}93", "10,2", "10{,}2", "16,9", "16{,}9", "14,1", "14{,}1", "24,3", "24{,}3", "réussi", "H", "S", "40{,}0°"],
    "tete-d-imprimante-a-jet-d-encre": ["7,50", "7{,}50", "0,270", "0{,}270", "0,900", "0{,}900", "1,875", "1{,}875", "\\vec{E}", "y_S", "Y ="],
    "plongeon-de-haut-vol": ["5,01", "5{,}01", "2,50", "2{,}50", "36,9", "36{,}9", "23,2", "23{,}2", "83", "respect"],
    "vitesse-du-plongeur-par-pointage-video": ["9,81", "9{,}81", "2,50", "2{,}50", "36,9", "36{,}9", "a_z", "\\Delta"],
}
for nom, reps in ENONCES.items():
    tout = " ".join(textes(code.get(nom, ""))) + " " + next((f["alt"] for f in INFO["figures"] if f["nom"] == nom), "")
    for rep in reps:
        ok(not re.search(rf"(?<![\w,{{]){re.escape(rep)}(?![\w,}}])", tout), f"{nom} : l’énoncé donne une réponse ({rep})")
    c_ = code.get(nom, "VERT")
    ok("otGreenDark" not in c_ and "cAcc" not in c_ and "plot coordinates" not in c_ and not [s_ for s_ in segments(c_) if s_[0].startswith("cVitesse,") and "Stealth[length=2.8mm" not in s_[0]]
       and all(v_[0] == "cVitesse" for v_ in vecteurs(c_)), f"{nom} : ni réponse en vert, ni trajectoire, ni droite tracée, ni force dans l’énoncé")

# --- Ex1 : la scène à l'échelle (0,1 cm par mètre), l'avion à l'arrêt, son centre de masse au-dessus de O
c1 = code.get("catapultage-sur-le-pont-du-porte-avions", "")
k1 = 0.1
cat1 = [s_ for s_ in segments(c1) if s_[0] == "otInk!75, line width=1.6pt"]
ok(len(cat1) == 1 and proche(cat1[0][1], 0) and proche(cat1[0][3], float(L1) * k1) and cat1[0][2] == cat1[0][4] < 0, "scène 1 : catapulte de 75,0 m à l’échelle")
cot1 = [s_ for s_ in segments(c1) if "Stealth[length=1.6mm" in s_[0]]
ok(len(cot1) == 1 and proche(cot1[0][1], 0) and proche(cot1[0][3], float(L1) * k1), "scène 1 : cote de la catapulte")
sc1 = re.search(r"\\begin\{scope\}\[shift=\{\((-?[\d.]+),(-?[\d.]+)\)\}, scale=([\d.]+)\]", c1)
fus = re.search(r"fill=cAvion, line join=round\] (.*?) -- cycle;", c1)
xs_fus = [float(x) for x, _ in re.findall(PT, fus.group(1))] if fus else [0.0]
s1 = float(sc1.group(3)) if sc1 else 0.0
ok(sc1 is not None and proche(float(sc1.group(1)) + FIG.AVION_G[0] * s1, 0) and float(sc1.group(2)) == 0
   and any(c_[0] == "otInk" and proche(c_[1], 0) and proche(c_[2], FIG.AVION_G[1] * s1) for c_ in cercles(c1)),
   "scène 1 : avion posé sur le pont, centre de masse G à l’aplomb de O")
ok(14 <= (max(xs_fus) - FIG.AVION_TUYERE[0]) * s1 / k1 <= 17, f"scène 1 : avion de chasse de 14 à 17 m de long ({(max(xs_fus) + 0.15) * s1 / k1:.1f} m)")
ok(any(r_[0] == "otInk!60, line width=0.7pt, fill=cPont" and proche(r_[4], 0) for r_ in rectangles(c1)), "scène 1 : pont à la hauteur des roues")
ax1 = [s_ for s_ in segments(c1) if s_[0].startswith("otMuted, line width=0.7pt, -{Stealth")]
ok(len(ax1) == 1 and proche(ax1[0][1], 0) and ax1[0][3] > float(L1) * k1, "scène 1 : axe x depuis O, dans le sens du mouvement")
# --- Ex1 : mesures, puis droite (3 cm par seconde, 0,06 cm par m/s)
for nom in ("vitesse-de-l-avion-pendant-le-catapultage", "acceleration-pente-de-la-droite"):
    c_ = code.get(nom, "")
    graduations(c_, nom, 0, 2, 6.0, F(1, 2), 1, 0, 70, 4.2, 10, 0)
    ok([(x / 3, y / F("0.06")) for x, y in pts_figure(c_, "cVitesse", "0.075")] == MES1, f"{nom} : mesures ≠ mesures de l’énoncé")
c4 = code.get("acceleration-pente-de-la-droite", "")
dr4 = [s_ for s_ in segments(c4) if s_[0].startswith("cVitesse, line width=1.1pt")]
ok(len(dr4) == 1 and dr4[0][1:3] == (0.0, 0.0) and proche(dr4[0][3], 6.0) and proche(dr4[0][4], float(A1 * 2) * 0.06), "pente : droite par l’origine et les mesures")
tir4 = [s_ for s_ in segments(c4) if "dash pattern" in s_[0]]
ok(len(tir4) == 2 and proche(tir4[0][1], 3) and proche(tir4[0][2], float(V_DE1[1]) * 0.06) and proche(tir4[0][3], 6) and proche(tir4[1][4], float(V_DE1[2]) * 0.06),
   "pente : Δt de 1,00 à 2,00 s, Δv de 32,0 à 64,0 m/s")
# --- Ex1 Q1 : forces à l'échelle de la barre (1 × 10⁵ N), chacune depuis son point d'application
c3 = code.get("forces-sur-l-avion-catapulte", "")


def echelle(c_):
    """Échelle des forces : longueur de la barre suivie du texte « 1 × 10⁵ N », en cm par newton."""
    for s_ in segments(c_):
        if s_[0] == "otInk, line width=0.8pt" and s_[2] == s_[4] and any(n_[3] == "$1 \\times 10^{5}$ N" and proche(n_[1], s_[3] + 0.12)
                                                                          and proche(n_[2], s_[2]) for n_ in noeuds(c_)):
            return F(f"{s_[3] - s_[1]:.3f}") / 100000
    ok(False, "barre d’échelle des forces introuvable")
    return F(1)


k3 = echelle(c3)
ok(k3 == FIG.EX1_ECHELLE, "forces : échelle de 0,9 cm pour 1 × 10⁵ N")
vP, vR, vFR, vFC = (vec(c3, c_) for c_ in ("cPoids", "cReaction", "cPoussee", "cCatapulte"))
gx, gy = FIG.AVION_G
ok(any(c_[0] == "otInk" and proche(c_[1], gx) and proche(c_[2], gy) for c_ in cercles(c3)) and proche(vP[1], gx) and proche(vP[2], gy)
   and proche(vP[3], gx) and proche(vP[2] - vP[4], float(P1 * k3)), "forces : poids vertical, vers le bas, depuis G, à l’échelle")
roue = [c_ for c_ in cercles(c3) if "fill=otInk!55" in c_[0] and c_[3] == 0.12]
ok(len(roue) == 1 and proche(vR[1], roue[0][1]) and proche(vR[2], roue[0][2] - roue[0][3]) and proche(vR[3], vR[1])
   and proche(vR[4] - vR[2], float(P1 * k3)), "forces : réaction verticale, vers le haut, depuis le contact du train principal avec le pont, égale au poids")
tuy = [r_ for r_ in rectangles(c3) if "fill=otInk!45" in r_[0]]
ok(len(tuy) == 1 and proche(vFR[1], tuy[0][1]) and proche(vFR[2], (tuy[0][2] + tuy[0][4]) / 2) and proche(vFR[2], vFR[4])
   and proche(vFR[3] - vFR[1], float(FR1 * k3)), "forces : poussée horizontale, vers l’avant, depuis la sortie des réacteurs, à l’échelle")
avant = [c_ for c_ in cercles(c3) if "fill=otInk!55" in c_[0] and c_[3] == 0.1]
ok(len(avant) == 1 and proche(vFC[1], avant[0][1]) and proche(vFC[2], avant[0][2]) and proche(vFC[2], vFC[4])
   and proche(vFC[3] - vFC[1], float(FC1 * k3)), "forces : force de la catapulte horizontale, vers l’avant, depuis le train avant, à l’échelle")
fus3 = re.search(r"fill=cAvion, line join=round\] (.*?) -- cycle;", c3)
nez = max((float(x), float(y)) for x, y in re.findall(PT, fus3.group(1))) if fus3 else (0, 0)
ok(nez[0] > avant[0][1] if avant else False, "forces : le nez de l’avion est à droite, dans le sens des forces horizontales")
for coul, txt_ in (("cPoids", "$\\vec{P}$"), ("cReaction", "$\\vec{R}$"), ("cPoussee", "$\\vec{F}_R$"), ("cCatapulte", "$\\vec{F}_C$")):
    ok(f"text={coul}" in noeud(c3, txt_)[0], f"forces : {txt_} écrit dans la couleur de sa flèche")
# --- Ex1 Q3 : F_C puis F_R bout à bout, de même longueur que m a
c5 = code.get("somme-des-forces-horizontales", "")
k5 = echelle(c5)
s5c, s5r, s5m = vec(c5, "cCatapulte"), vec(c5, "cPoussee"), vec(c5, "otGreenDark")
ok(k5 == k3 and proche(s5c[1], 0) and proche(s5c[3], float(FC1 * k5)) and proche(s5r[1], s5c[3]) and proche(s5r[3] - s5r[1], float(FR1 * k5))
   and proche(s5m[1], 0) and proche(s5m[3], float(SOMME1 * k5)) and proche(s5r[3], s5m[3]), "somme : F_C + F_R = m a, à l’échelle des forces")
# --- Ex1 Q4 : x(t) = a t² / 2 (2,5 cm par seconde, 0,05 cm par mètre)
c6 = code.get("position-de-l-avion-au-bout-de-la-catapulte", "")
graduations(c6, "position", 0, F(24, 10), 6.0, F(1, 2), 1, 0, 80, 4.0, 20, 0)
cb6 = courbes(c6, "cTraj")
ok(len(cb6) == 1 and len(cb6[0]) >= 100 and all(proche(y, float(A1 / 2) * (x / 2.5) ** 2 * 0.05, 0.0011) for x, y in cb6[0]) and proche(cb6[0][-1][0], 2.24 * 2.5),
   "position : parabole x = 16,0 t², de 0 à 2,24 s")
ok(any(c_[0] == "cTraj" and proche(c_[1], float(T1) * 2.5) and proche(c_[2], float(L1) * 0.05) for c_ in cercles(c6)), "position : sortie de la catapulte en (t, 75 m)")

# --- Ex2 : la scène (0,15 cm par mètre)
c7 = code.get("penalite-au-rugby", "")
k7 = float(FIG.EX2_ECHELLE)
pot = [r_ for r_ in rectangles(c7) if "fill=cPoteau" in r_[0]]
ok(len(pot) == 1 and proche((pot[0][1] + pot[0][3]) / 2, float(D2) * k7) and proche(pot[0][2], 0) and pot[0][4] > float(BARRE2) * k7 + 1,
   "scène 2 : poteau à 40,0 m, plus haut que la barre")
ok(any(c_[0] == "otInk" and proche(c_[1], float(D2) * k7) and proche(c_[2], float(BARRE2) * k7) for c_ in cercles(c7)), "scène 2 : barre à 3,00 m")
cot7 = sorted((s_ for s_ in segments(c7) if "Stealth[length=1.6mm" in s_[0]), key=lambda s_: s_[3] - s_[1], reverse=True)
ok(len(cot7) == 2 and proche(cot7[0][1], 0) and proche(cot7[0][3], float(D2) * k7) and proche(cot7[1][2], 0) and proche(cot7[1][4], float(BARRE2) * k7),
   "scène 2 : cotes de 40,0 m et de 3,00 m à l’échelle")
v07 = vec(c7, "cVitesse")
ok(proche(v07[1], 0) and proche(angle(v07), float(ALPHA2), 0.3), "scène 2 : vitesse initiale depuis le ballon, inclinée de 40,0°")
ok(re.search(r"ellipse \(0\.130 and 0\.080\)", c7) and re.search(r"rotate around=\{40\.000:\(0\.000,0\.080\)\}", c7), "scène 2 : ballon posé au sol en O, incliné "
   "dans la direction du tir")
# --- Ex2 Q1 : seul le poids, vertical ; la vitesse tangente à la trajectoire
c8 = code.get("seul-le-poids-agit-sur-le-ballon", "")
cb8 = courbes(c8, "cTraj")


def z2(x):
    return T2_ * F(x) - K2 * F(x) ** 2


ok(len(cb8) == 1 and all(proche(y, float(z2(F(x) / F(str(k7)))) * k7, 0.0015) for x, y in cb8[0]), "poids : trajectoire en pointillés sur la parabole")
vP8, vV8 = vec(c8, "cPoids"), vec(c8, "cVitesse")
bout8 = cb8[0][-1] if cb8 else (0, 0)
ok(proche(vP8[1], bout8[0]) and proche(vP8[2], bout8[1]) and proche(vP8[3], vP8[1]) and vP8[4] < vP8[2] and proche(vV8[1], bout8[0]) and proche(vV8[2], bout8[1])
   and proche(angle(vV8), math.degrees(math.atan2(float(VZ2 - G2), float(VX2))), 0.3), "poids : P vertical depuis le ballon ; v tangente, à t = 1 s")
# --- Ex2 Q2 : coordonnées de v₀ (0,25 cm par m/s)
c9 = code.get("coordonnees-de-la-vitesse-initiale-du-ballon", "")
v9 = vec(c9, "cVitesse")
comp9 = [v_ for v_ in vecteurs(c9) if v_[0] == "cVitesse!60"]
ok(proche(longueur(v9), float(V02) * 0.25) and proche(angle(v9), float(ALPHA2), 0.2) and len(comp9) == 2 and proche(comp9[0][3], float(VX2) * 0.25)
   and proche(comp9[1][4], float(VZ2) * 0.25), "coordonnées : v₀ de 22,0 m/s à 40,0°, et ses deux coordonnées, à l’échelle")
# --- Ex2 Q3 et Q4 : la trajectoire (0,15 cm par mètre en x, 0,3 cm par mètre en z)
for nom in ("trajectoire-au-dessus-de-la-barre", "sommet-de-la-trajectoire-du-ballon"):
    c_ = code.get(nom, "")
    graduations(c_, nom, 0, 50, 7.5, 10, 0, 0, 12, 3.6, 2, 0)
    cb_ = courbes(c_, "cTraj")
    ok(len(cb_) == 1 and len(cb_[0]) >= 100 and all(proche(y, float(z2(F(x) / F("0.15"))) * 0.3, 0.002) for x, y in cb_[0])
       and cb_[0][0] == (0.0, 0.0) and proche(cb_[0][-1][0] / 0.15, float(2 * XS2), 0.01) and proche(cb_[0][-1][1], 0), f"{nom} : parabole, de O au retour au sol")
    ok(any(r_[0].endswith("fill=cPoteau") and proche((r_[1] + r_[3]) / 2, float(D2) * 0.15) for r_ in rectangles(c_))
       and any(c2_[0] == "otInk" and proche(c2_[1], float(D2) * 0.15) and proche(c2_[2], float(BARRE2) * 0.3) for c2_ in cercles(c_)),
       f"{nom} : poteau à 40,0 m, barre à 3,00 m")
ok(any(c_[0] == "cTraj" and proche(c_[1], float(D2) * 0.15) and proche(c_[2], float(ZB2) * 0.3) for c_ in cercles(code.get("trajectoire-au-dessus-de-la-barre", ""))),
   "trajectoire : ballon à 5,93 m au-dessus de la ligne de but")
c11 = code.get("sommet-de-la-trajectoire-du-ballon", "")
ok(any(c_[0] == "cAcc" and proche(c_[1], float(XS2) * 0.15) and proche(c_[2], float(H2) * 0.3) for c_ in cercles(c11))
   and len([s_ for s_ in segments(c11) if "dash pattern" in s_[0]]) == 2, "sommet : S en (24,3 m ; 10,2 m), avec ses deux lectures")

# --- Ex3 : la tête d'imprimante (0,22 cm par millimètre)
c12 = code.get("tete-d-imprimante-a-jet-d-encre", "")
k12 = float(FIG.EX3_ECHELLE)
pl12 = sorted((r_ for r_ in rectangles(c12) if r_[0].endswith("fill=cPlaque")), key=lambda r_: -r_[2])
ok(len(pl12) == 2 and proche(pl12[0][2] - pl12[1][4], float(D3 * 1000) * k12) and all(proche(r_[1], 0) and proche(r_[3], float(L3 * 1000) * k12) for r_ in pl12)
   and proche(pl12[0][2], -pl12[1][4]), "tête : plaques de 12,0 mm écartées de 4,00 mm, symétriques autour de l’axe")
sup12 = [r_ for r_ in rectangles(c12) if r_[0].endswith("fill=cSupport")]
ok(len(sup12) == 1 and proche(sup12[0][1], float((L3 + DS3) * 1000) * k12), "tête : support à 14,0 mm de la sortie des plaques")
cot12 = [s_ for s_ in segments(c12) if "Stealth[length=1.6mm" in s_[0]]
ok(len(cot12) == 3 and proche(cot12[0][3] - cot12[0][1], float(L3 * 1000) * k12) and proche(cot12[1][1], float(L3 * 1000) * k12)
   and proche(cot12[1][3], float((L3 + DS3) * 1000) * k12) and proche(cot12[2][4] - cot12[2][2], float(D3 * 1000) * k12), "tête : cotes L, D et d à l’échelle")
ok(noeud(c12, "A")[2] > 0 > noeud(c12, "B")[2], "tête : plaque A en haut, B en bas")
gouttes12 = [c_ for c_ in cercles(c12) if c_[0] == "cEncre"]
ok(len(gouttes12) >= 4 and all(c_[2] == 0 and c_[1] < 0 for c_ in gouttes12), "tête : gouttes sur l’axe, avant les plaques")
# --- Ex3 Q1 : le champ de la plaque positive vers la plaque négative, la force en sens contraire (q < 0)
c13 = code.get("champ-et-force-entre-les-plaques", "")
pl13 = sorted((r_ for r_ in rectangles(c13) if r_[0].endswith("fill=cPlaque")), key=lambda r_: -r_[2])
plus13 = [n_ for n_ in noeuds(c13) if n_[3] == "$+$"]
moins13 = [n_ for n_ in noeuds(c13) if n_[3] == "$-$"]
champ13 = [s_ for s_ in segments(c13) if s_[0].startswith("cChamp")]
ok(len(pl13) == 2 and len(plus13) == len(moins13) == 6 and all(n_[2] >= pl13[0][4] for n_ in plus13) and all(n_[2] <= pl13[1][2] for n_ in moins13),
   "champ : plaque A chargée +, plaque B chargée −")
ok(len(champ13) == 4 and all(s_[1] == s_[3] and s_[2] > s_[4] and s_[2] < pl13[0][2] and s_[4] > pl13[1][4] for s_ in champ13) if len(pl13) == 2 else False,
   "champ : lignes de champ verticales, de A (+) vers B (−), entre les plaques")
vF13 = vec(c13, "cForceE")
ok(any(c_[0] == "cEncre" and proche(c_[1], vF13[1]) and proche(c_[2], vF13[2]) for c_ in cercles(c13)) and vF13[1] == vF13[3] and vF13[4] > vF13[2] and Q3 < 0,
   "champ : force verticale vers le haut, depuis la goutte de charge négative")
ok(noeud(c13, "plaque A")[2] > 0 > noeud(c13, "plaque B")[2], "champ : noms des plaques")
# --- Ex3 Q2 : barres de la force électrique et du poids, à la même échelle
b14 = {r_[0].split("fill=")[1]: r_ for r_ in rectangles(code.get("force-electrique-et-poids-de-la-goutte", "")) if "fill=" in r_[0]}
ok("cForceE!55" in b14 and "cPoids" in b14 and proche(b14["cPoids"][3] / b14["cForceE!55"][3], float(P3 / F3), 0.0002) and b14["cPoids"][1] == b14["cForceE!55"][1] == 0,
   "comparaison : barres proportionnelles à F et à P")
# --- Ex3 Q3 : parabole entre les plaques (0,5 cm par mm en x, 12 cm par mm en y)
c15 = code.get("trajectoire-de-la-goutte-entre-les-plaques", "")
graduations(c15, "plaques", 0, 12, 6.0, 2, 0, 0, F(3, 10), 3.6, F(1, 10), 1)
cb15 = courbes(c15, "cEncre")
ok(len(cb15) == 1 and len(cb15[0]) == 121 and all(proche(y, float(C3 * (F(x) * 2) ** 2 / 1000) * 12, 0.0011) for x, y in cb15[0])
   and proche(cb15[0][-1][0], float(L3 * 1000) * 0.5), "plaques : parabole y = 1,875 x², de 0 à 12 mm")
ok(any(c_[0] == "cEncre" and proche(c_[1], 6.0) and proche(c_[2], float(YS3 * 1000) * 12) for c_ in cercles(c15)), "plaques : sortie en y_S")
# --- Ex3 Q4 : droites après les plaques, tangentes à la parabole (0,25 cm par mm en x, 3,5 cm par mm en y)
c16 = code.get("deviation-de-la-goutte-sur-le-support", "")
graduations(c16, "support", 0, 28, 7.0, 4, 0, 0, 1, 3.5, F(1, 5), 1)
for coul, coef, yfin in (("cEncre", F(1), Y3 * 1000), ("cDeux", Y2_3 / Y3, Y2_3 * 1000)):
    cb_ = courbes(c16, coul)
    ok(len(cb_) == 1 and len(cb_[0]) == 122, f"support : une trajectoire {coul}")
    if cb_:
        par, fin_ = cb_[0][:-1], cb_[0][-1]
        ok(all(proche(y, float(coef * C3 * (F(x) / F("0.25")) ** 2 / 1000) * 3.5, 0.0011) for x, y in par) and proche(par[-1][0], 3.0)
           and proche(fin_[0], float((L3 + DS3) * 1000) * 0.25) and proche(fin_[1], float(yfin) * 3.5), f"support : {coul}, parabole puis droite jusqu’au point d’impact")
        pente_ = (F(str(fin_[1])) / F("3.5") - coef * YS3 * 1000) / (DS3 * 1000)
        ok(abs(pente_ - 2 * coef * C3 * L3) < F(1, 1000), f"support : {coul}, la droite prolonge la tangente à la sortie des plaques")
mil16 = [s_ for s_ in segments(c16) if s_[0].startswith("cEncre, line width=0.6pt, dash pattern")]
ok(len(mil16) == 1 and proche(mil16[0][1], float(L3 * 1000 / 2) * 0.25) and proche(mil16[0][2], 0), "support : la droite prolongée passe par le milieu des plaques")
ok(any(r_[0].endswith("fill=cSupport") and proche(r_[1], float((L3 + DS3) * 1000) * 0.25) for r_ in rectangles(c16)), "support : à 26 mm de l’entrée")

# --- Ex4 : la tour (0,20 cm par mètre)
c17 = code.get("plongeon-de-haut-vol", "")
k17 = float(FIG.EX4_ECHELLE)
pla17 = [r_ for r_ in rectangles(c17) if r_[0].endswith("fill=otInk!55")]
tour17 = [r_ for r_ in rectangles(c17) if r_[0].endswith("fill=cTour!45")]
ok(len(pla17) == 1 and proche(pla17[0][3], 0) and proche(pla17[0][4], float(H4) * k17) and len(tour17) == 1 and proche(tour17[0][3], pla17[0][1])
   and proche(tour17[0][4], float(H4) * k17), "scène 4 : plateforme à 27,0 m, son bord à l’aplomb de O")
ok(any(c_[0] == "otInk" and proche(c_[1], 0) and proche(c_[2], float(H4) * k17) for c_ in cercles(c17)), "scène 4 : G au départ, à 27,0 m au-dessus de O")
int17 = [s_ for s_ in segments(c17) if s_[0] == "cInterdit, line width=1.6pt"]
ok(len(int17) == 1 and proche(int17[0][1], 0) and proche(int17[0][3], float(SOC4) * k17), "scène 4 : zone interdite de 3,00 m")
cot17 = [s_ for s_ in segments(c17) if "Stealth[length=1.6mm" in s_[0]]
ok(len(cot17) == 2 and proche(cot17[0][2], 0) and proche(cot17[0][4], float(H4) * k17) and proche(cot17[1][3] - cot17[1][1], float(SOC4) * k17),
   "scène 4 : cotes de 27,0 m et de 3,00 m")
ok(any(r_[0] == "cEau" and proche(r_[4], 0) for r_ in rectangles(c17)), "scène 4 : surface de l’eau en z = 0")
# --- Ex4 : pointage (v_z : 6 cm par seconde, 0,4 cm par m/s ; v_x : 0,5 cm par m/s)
graduations(BAS18, "pointage v_z", 0, 1, 6.0, F(1, 5), 1, -10, 2, 4.8, 2, 0)
graduations(HAUT18, "pointage v_x", 0, 1, 6.0, F(1, 5), 1, 0, 3, 1.5, 1, 0)
ok("\\end{scope}" in HAUT18 and noeud(HAUT18, "$v_x$ (m/s)")[3] and noeud(BAS18, "$v_z$ (m/s)")[3], "pointage : deux graphiques nommés, v_x au-dessus de v_z")
c20 = code.get("acceleration-verticale-du-plongeur", "")
graduations(c20, "pente v_z", 0, 1, 6.0, F(1, 5), 1, -10, 2, 4.8, 2, 0)
ok([(x / 6, y / F("0.4") - 10) for x, y in pts_figure(c20, "cVitesse", "0.07")] == MESZ4, "pente v_z : mesures ≠ pointage de l’énoncé")
dr20 = [s_ for s_ in segments(c20) if s_[0].startswith("cVitesse, line width=1.1pt")]
ok(len(dr20) == 1 and proche(dr20[0][2], float(VZ04 + 10) * 0.4) and proche(dr20[0][4], float(VZ14 + 10) * 0.4) and dr20[0][1] == 0 and proche(dr20[0][3], 6),
   "pente v_z : droite de 1,50 à −8,31 m/s")
# --- Ex4 Q1 : vitesse initiale (1,6 cm par m/s)
c19 = code.get("vitesse-initiale-du-plongeur", "")
v19 = vec(c19, "cVitesse")
comp19 = [v_ for v_ in vecteurs(c19) if v_[0] == "cVitesse!60"]
ok(proche(longueur(v19), float(V04) * 1.6) and proche(angle(v19), float(ALPHA4), 0.2) and len(comp19) == 2 and proche(comp19[0][3], float(VX4) * 1.6)
   and proche(comp19[1][4], float(VZ04) * 1.6), "vitesse initiale : v₀ de 2,50 m/s à 36,9°, coordonnées à l’échelle")
# --- Ex4 Q3 : trajectoire jusqu'à l'eau (1 cm par mètre en x, 0,2 cm par mètre en z)
c21 = code.get("point-d-entree-dans-l-eau", "")
graduations(c21, "entrée", 0, 6, 6.0, 1, 0, 0, 28, 5.6, 4, 0)
cb21 = courbes(c21, "cTraj")


def z4(x):
    t_ = F(x) / VX4
    return H4 + VZ04 * t_ - G4 / 2 * t_ ** 2


ok(len(cb21) == 1 and all(proche(y, float(z4(F(x)) * F("0.2")), 0.002) for x, y in cb21[0]) and cb21[0][0] == (0.0, float(H4) * 0.2)
   and proche(cb21[0][-1][0], float(VX4 * TC4)) and proche(cb21[0][-1][1], 0), "entrée : parabole de G, de la plateforme à l’eau")
ok(any(c_[0] == "cTraj" and proche(c_[1], float(VX4 * TC4)) and proche(c_[2], 0) for c_ in cercles(c21))
   and any(s_[0] == "cInterdit, line width=1.6pt" and proche(s_[3], float(SOC4)) for s_ in segments(c21)), "entrée : point d’entrée à 5,01 m, zone interdite de 3,00 m")
# --- Ex4 Q4 : énergies (0,2 cm par kJ)
b22 = {r_[0].split("fill=")[1]: r_ for r_ in rectangles(code.get("energies-du-plongeur", "")) if "fill=" in r_[0]}
k22 = 0.2 / 1000
ok({"cEp!25", "cEc!70", "cEc!25"} <= set(b22) and proche(b22["cEp!25"][4], float(M4 * G4 * H4) * k22) and proche(b22["cEc!70"][2], b22["cEp!25"][4])
   and proche(b22["cEc!70"][4] - b22["cEc!70"][2], float(M4 * V04 ** 2 / 2) * k22) and proche(b22["cEc!25"][4], b22["cEc!70"][4]),
   "énergies : E_p + E_c au départ = E_c à l’entrée dans l’eau, à l’échelle")
# --- Ex4 Q5 : modèle et mesures (2 cm par seconde, 0,06 cm par km/h)
b23 = [r_ for r_ in rectangles(code.get("modele-et-mesures-du-plongeon", "")) if re.search(r"fill=c(Modele|Mesure)!45", r_[0])]
ok(len(b23) == 4 and proche(b23[0][3], float(TC4) * 2) and proche(b23[1][3], float(TM4) * 2) and proche(b23[2][3], float(VE4 * F(36, 10)) * 0.06)
   and proche(b23[3][3], float(VM4) * 0.06) and "cModele" in b23[0][0] and "cMesure" in b23[1][0], "modèle et mesures : barres à l’échelle")
# --- carte : titres des exercices, trajectoire du ballon
cc = code.get("carte-exercices-deuxieme-loi-de-newton", "")
ok([th.strip() if k != "4" else f"Type bac : {th.strip()[0].lower()}{th.strip()[1:]}" for k, th in re.findall(r"^\| (\d) \| ([^|]+) \| [^|]+ \|$", CORPS, re.M)]
   == TEXTES["carte-exercices-deuxieme-loi-de-newton"][2:6], "carte : titres des exercices")
cbc = courbes(cc, "cTraj")
kc = 2.3 / float(2 * XS2)
ok(len(cbc) == 1 and all(proche((y - 3.9) / kc, float(z2(F(x - 6.2) / F(kc))), 0.05) for x, y in cbc[0]), "carte : parabole du ballon")
# une couleur par force, partout ; une couleur par objet, propre à son exercice
FORCES = {"cPoids": "$\\vec{P}", "cReaction": "$\\vec{R}", "cPoussee": "$\\vec{F}_R", "cCatapulte": "$\\vec{F}_C", "cForceE": "$\\vec{F} = q"}
for nom, c_ in code.items():
    for v_ in vecteurs(c_):
        ok(v_[0] in set(FORCES) | {"cVitesse", "cVitesse!60", "otGreenDark"}, f"{nom} : flèche de couleur {v_[0]}")
    for n_ in noeuds(c_):
        for coul, debut_ in FORCES.items():
            if n_[3].startswith(debut_):
                ok(f"text={coul}" in n_[0], f"{nom} : {n_[3]} n’est pas écrit dans la couleur de sa force")
PAR_EX = {1: noms_fig[0:6], 2: noms_fig[6:11], 3: noms_fig[11:16], 4: noms_fig[16:23]}
PROPRES_COUL = {1: {"cReaction", "cPoussee", "cCatapulte", "cPont", "cCoque", "cMer", "cAvion", "cVitre"}, 2: {"cPelouse", "cBallon", "cPoteau"},
                3: {"cEncre", "cChamp", "cForceE", "cPlaque", "cSupport", "cDeux"}, 4: {"cEau", "cTour", "cInterdit", "cEp", "cEc", "cModele", "cMesure"}}
COMMUNES = {"cPoids", "cVitesse", "cAcc", "cTraj"}
DEFINIES = set(re.findall(r"\\definecolor\{(c[A-Z]\w*)\}", FIG.PREAMBULE_EXTRA))
ok(DEFINIES == set().union(*PROPRES_COUL.values()) | COMMUNES, "couleurs définies = couleurs des exercices")
for k, noms_ in PAR_EX.items():
    autres_c = set().union(*(v_ for e_, v_ in PROPRES_COUL.items() if e_ != k))
    for nom in noms_:
        utilisees = set(re.findall(r"\b(c[A-Z][A-Za-z]*)\b", code.get(nom, "")))
        ok(utilisees <= DEFINIES, f"{nom} : couleur inconnue {utilisees - DEFINIES}")
        ok(not utilisees & autres_c, f"{nom} : couleur d’un autre exercice {utilisees & autres_c}")
ok(sum(map(len, PAR_EX.values())) + 1 == len(noms_fig) == 24, "24 figures : 6, 5, 5 et 7, puis la carte")
# teintes : dans une même figure, deux couleurs différentes n'ont jamais la même valeur (sauf la vitesse dessinée sur sa trajectoire)
HEX = dict(re.findall(r"\\definecolor\{(c[A-Z]\w*)\}\{HTML\}\{([0-9A-F]{6})\}", FIG.PREAMBULE_EXTRA))
ok(set(HEX) == DEFINIES, "chaque couleur a sa valeur HTML")
for nom in noms_fig:
    utilisees = sorted(set(re.findall(r"\b(c[A-Z][A-Za-z]*)\b", code.get(nom, ""))) & set(HEX))
    for i_, c1_ in enumerate(utilisees):
        for c2_ in utilisees[i_ + 1:]:
            ok(HEX[c1_] != HEX[c2_] or {c1_, c2_} == {"cTraj", "cVitesse"}, f"{nom} : {c1_} et {c2_} ont la même teinte ({HEX[c1_]})")


# --- pointillés de lecture et arcs d'angle, à leur place exacte
def lectures(c_, attendus, quoi):
    t_ = [s_[1:] for s_ in segments(c_) if "dash pattern" in s_[0]]
    ok(len(t_) == len(attendus) and all(all(proche(a_, float(b_)) for a_, b_ in zip(s_, e_)) for s_, e_ in zip(t_, attendus)),
       f"{quoi} : pointillés de lecture mal placés {t_}")


lectures(c1, [(0, 0, 0, F("1.35")), (L1 * F(1, 10), 0, L1 * F(1, 10), F("1.35"))], "scène 1 (départ en O, bout de la catapulte à 75,0 m)")
lectures(c6, [(0, L1 * F(5, 100), T1 * F(5, 2), L1 * F(5, 100)), (T1 * F(5, 2), 0, T1 * F(5, 2), L1 * F(5, 100))], "position (75,0 m atteint à 2,17 s)")
lectures(c11, [(XS2 * F(15, 100), 0, XS2 * F(15, 100), H2 * F(3, 10)), (0, H2 * F(3, 10), XS2 * F(15, 100), H2 * F(3, 10))], "sommet (24,3 m ; 10,2 m)")
lectures(c15, [(0, YS3 * 12000, 6, YS3 * 12000)], "plaques (y_S = 0,270 mm)")
lectures(c20, [(0, (VZ04 + 10) * F(4, 10), 6, (VZ04 + 10) * F(4, 10)), (6, (VZ04 + 10) * F(4, 10), 6, (VZ04 - G4 + 10) * F(4, 10))], "pente v_z (Δt = 1 s, Δv_z = −9,81 m/s)")


def arcs(c_):
    return [(float(x), float(y), float(a0), float(a1), float(r)) for x, y, a0, a1, r in re.findall(rf"{PT} arc\[start angle={NBX}, end angle={NBX}, radius={NBX}\]", c_)]


for c_, centre_, alpha_, quoi in ((c7, (0, 0.08), ALPHA2, "scène 2"), (c9, (0, 0), ALPHA2, "coordonnées"), (c19, (0, 0), ALPHA4, "vitesse initiale")):
    a_ = arcs(c_)
    ok(len(a_) == 1 and a_[0][2] == 0 and proche(a_[0][3], float(alpha_), 0.001) and proche(a_[0][0] - a_[0][4], centre_[0]) and proche(a_[0][1], centre_[1]),
       f"{quoi} : l’arc de l’angle α part de l’horizontale, depuis l’origine de v₀, et va jusqu’à {float(alpha_):.1f}°")

# --- descriptions des images (exactes)
ALTS_ATTENDUS = [
    'Le pont d’un porte-avions vu de profil, à l’échelle : l’avion de chasse, à l’arrêt, a son centre de masse G au-dessus du point O ; la catapulte s’étend sur 75,0 m le long du pont ; l’axe x est orienté dans le sens du mouvement',
    'Graphique de la vitesse v de l’avion, en m/s, en fonction du temps t, de 0 à 2,0 s : neuf points de mesure, un toutes les 0,25 s, de 0 à 64,0 m/s',
    'Les forces qui s’exercent sur l’avion, à l’échelle, chacune depuis son point d’application : le poids P, vertical, vers le bas, en G ; la réaction du pont R, vers le haut, au train principal ; la poussée des réacteurs F_R, vers l’avant, aux tuyères ; la force de la catapulte F_C, vers l’avant, au train avant ; un segment d’échelle représente 1 × 10⁵ N',
    'Les points de mesure sont alignés sur une droite qui passe par l’origine ; entre 1,00 s et 2,00 s, la vitesse augmente de 32,0 m/s : a = Δv / Δt = 32,0 m/s²',
    'Les forces horizontales mises bout à bout, à l’échelle : F_C, de 4,90 × 10⁵ N, suivie de F_R, de 1,50 × 10⁵ N, ont la même longueur totale que m × a = 2,00 × 10⁴ × 32,0 = 6,40 × 10⁵ N',
    'Graphique de la position x(t) = 16,0 t² de l’avion : la courbe atteint 75,0 m, le bout de la catapulte, à t ≈ 2,17 s ; la vitesse vaut alors environ 69,3 m/s, c’est-à-dire 249 km/h',
    'Le ballon posé au sol en O, à 40,0 m de la ligne de but, et les poteaux, dont la barre transversale est à 3,00 m du sol ; la vitesse initiale v_0 fait l’angle α avec l’horizontale ; l’axe x est horizontal et l’axe z vertical',
    'Le ballon en vol, au bout de sa trajectoire en pointillés : une seule force, son poids P = m g, vertical, vers le bas, et sa vitesse v, tangente à la trajectoire ; l’accélération a = g est verticale, vers le bas',
    'La vitesse initiale v_0 = 22,0 m/s, inclinée de 40,0° sur l’horizontale, et ses deux coordonnées : v_0x = v_0 cos α ≈ 16,9 m/s et v_0z = v_0 sin α ≈ 14,1 m/s',
    'La trajectoire parabolique du ballon, z = −1,73 × 10⁻² x² + 0,839 x, tracée de x = 0 jusqu’au retour au sol : à x = 40,0 m, le ballon est à 5,93 m du sol, au-dessus de la barre, à 3,00 m',
    'Le sommet S de la trajectoire, où v_z = 0 : à 24,3 m du départ, à la hauteur H ≈ 10,2 m ; à l’aplomb de la ligne de but, à 40,0 m, le ballon redescend',
    'La tête d’une imprimante à jet d’encre, à l’échelle : la buse, l’électrode de charge, puis les plaques A, en haut, et B, en bas, longues de L = 12,0 mm et écartées de d, et le support, à D = 14,0 mm de leur sortie ; les gouttes entrent en O, sur l’axe x',
    'Entre la plaque A, chargée positivement, et la plaque B, chargée négativement, le champ électrique E est vertical, dirigé vers le bas ; la goutte, de charge q < 0, subit la force F = q E, dirigée vers le haut',
    'Deux barres à la même échelle : la force électrique, F = 1,80 × 10⁻⁷ N, et le poids de la goutte, P ≈ 1,18 × 10⁻⁹ N, environ 153 fois plus petit, à peine visible',
    'La trajectoire de la goutte entre les plaques, y = 1,875 x² en mètres, tracée de x = 0 à 12 mm : à la sortie, la déviation vaut y_S = 0,270 mm',
    'Après la sortie des plaques, à 12 mm, la trajectoire devient une droite, dont le prolongement passe par le milieu des plaques ; la goutte frappe le support, à 26 mm, à Y = 0,900 mm ; une goutte de charge q′ le frappe à 0,600 mm',
    'La tour de plongeon et sa plateforme, à l’échelle : le centre de masse G du plongeur part à 27,0 m au-dessus de l’eau, à l’aplomb du point O ; à la surface, l’entrée dans l’eau est interdite à moins de 3,00 m de cet aplomb ; l’axe x est horizontal et l’axe z vertical',
    'Deux graphiques issus du pointage vidéo, de 0 à 1,0 s, un point toutes les 0,10 s : en haut, v_x, en m/s ; en bas, v_z, en m/s, qui part de 1,50 m/s et diminue régulièrement jusqu’à −8,31 m/s',
    'La vitesse initiale du plongeur et ses coordonnées : v_x = 2,00 m/s et v_z(0) = 1,50 m/s, d’où v_0 = 2,50 m/s et α ≈ 36,9°',
    'Les points de v_z(t) sont alignés sur une droite : entre 0 et 1,00 s, v_z diminue de 9,81 m/s, donc a_z = Δv_z / Δt = −9,81 m/s²',
    'La trajectoire de G, de la plateforme, à 27,0 m, jusqu’à l’eau : la chute dure environ 2,50 s et G entre dans l’eau à x ≈ 5,01 m, au-delà de la zone interdite, qui s’arrête à 3,00 m',
    'Bilan d’énergie en chute libre : au départ, E_p = 19,9 kJ et E_c = 0,23 kJ ; à l’entrée dans l’eau, E_c = 20,1 kJ ; l’énergie mécanique est conservée',
    'Comparaison du modèle et des mesures : pour la durée de la chute, 2,50 s d’après le modèle et 2,55 s mesurées ; pour la vitesse d’entrée, 83,3 km/h d’après le modèle et 81 km/h mesurés',
    'Aperçu : exercices corrigés sur la deuxième loi de Newton en Terminale, avec la trajectoire parabolique d’un ballon',
]
ok([f["alt"] for f in INFO["figures"]] == ALTS_ATTENDUS, "descriptions des images ≠ attendues")


def txt(x, d=None):
    return fr(x, d).replace("\\,", " ").replace("{,}", ",").replace("-", "−")


def txs(x, d):
    m_ = re.fullmatch(r"(−?[\d,]+) \\times 10\^\{(-?\d+)\}", sci(x, d).replace("{,}", ",").replace("-", "−", 1) if F(x) < 0 else sci(x, d).replace("{,}", ","))
    return f"{m_.group(1)} × 10{m_.group(2).translate(str.maketrans('-0123456789', '⁻⁰¹²³⁴⁵⁶⁷⁸⁹'))}" if m_ else "?"


A_ = {f["nom"]: f["alt"] for f in INFO["figures"]}
ok(f"la catapulte s’étend sur {txt(L1, 1)} m le long du pont" in A_["catapultage-sur-le-pont-du-porte-avions"]
   and f"neuf points de mesure, un toutes les {txt(DT1, 2)} s, de 0 à {txt(V_DE1[2], 1)} m/s" in A_["vitesse-de-l-avion-pendant-le-catapultage"]
   and f"la vitesse augmente de {txt(A1, 1)} m/s : a = Δv / Δt = {txt(A1, 1)} m/s²" in A_["acceleration-pente-de-la-droite"]
   and f"F_C, de {txs(FC1, 2)} N, suivie de F_R, de {txs(FR1, 2)} N, ont la même longueur totale que m × a = {txs(M1, 2)} × {txt(A1, 1)} = {txs(SOMME1, 2)} N"
       in A_["somme-des-forces-horizontales"]
   and f"x(t) = {txt(A1 / 2, 1)} t² de l’avion : la courbe atteint {txt(L1, 1)} m, le bout de la catapulte, à t ≈ {txt(T1, 2)} s ; la vitesse vaut alors environ "
       f"{txt(V1, 1)} m/s, c’est-à-dire {txt(KMH1, 0)} km/h" in A_["position-de-l-avion-au-bout-de-la-catapulte"]
   and f"à {txt(D2, 1)} m de la ligne de but" in A_["penalite-au-rugby"] and f"à {txt(BARRE2, 2)} m du sol" in A_["penalite-au-rugby"]
   and f"v_0 = {txt(V02, 1)} m/s, inclinée de {txt(ALPHA2, 1)}° sur l’horizontale, et ses deux coordonnées : v_0x = v_0 cos α ≈ {txt(VX2, 1)} m/s et "
       f"v_0z = v_0 sin α ≈ {txt(VZ2, 1)} m/s" in A_["coordonnees-de-la-vitesse-initiale-du-ballon"]
   and f"z = {txs(-K2, 2)} x² + {txt(T2_, 3)} x" in A_["trajectoire-au-dessus-de-la-barre"]
   and f"à x = {txt(D2, 1)} m, le ballon est à {txt(ZB2, 2)} m du sol, au-dessus de la barre, à {txt(BARRE2, 2)} m" in A_["trajectoire-au-dessus-de-la-barre"]
   and f"à {txt(XS2, 1)} m du départ, à la hauteur H ≈ {txt(H2, 1)} m" in A_["sommet-de-la-trajectoire-du-ballon"]
   and f"longues de L = {txt(L3 * 1000, 1)} mm" in A_["tete-d-imprimante-a-jet-d-encre"] and f"à D = {txt(DS3 * 1000, 1)} mm" in A_["tete-d-imprimante-a-jet-d-encre"]
   and f"F = {txs(F3, 2)} N, et le poids de la goutte, P ≈ {txs(P3, 2)} N, environ {txt(RAP3, 0)} fois plus petit" in A_["force-electrique-et-poids-de-la-goutte"]
   and f"y = {txt(C3)} x² en mètres, tracée de x = 0 à {txt(L3 * 1000)} mm : à la sortie, la déviation vaut y_S = {txt(YS3 * 1000, 3)} mm"
       in A_["trajectoire-de-la-goutte-entre-les-plaques"]
   and f"à {txt(L3 * 1000)} mm" in A_["deviation-de-la-goutte-sur-le-support"] and f"à {txt((L3 + DS3) * 1000)} mm, à Y = {txt(Y3 * 1000, 3)} mm"
       in A_["deviation-de-la-goutte-sur-le-support"] and f"le frappe à {txt(Y2_3 * 1000, 3)} mm" in A_["deviation-de-la-goutte-sur-le-support"]
   and f"part à {txt(H4, 1)} m au-dessus de l’eau" in A_["plongeon-de-haut-vol"] and f"à moins de {txt(SOC4, 2)} m de cet aplomb" in A_["plongeon-de-haut-vol"]
   and f"qui part de {txt(VZ04, 2)} m/s et diminue régulièrement jusqu’à {txt(VZ14, 2)} m/s" in A_["vitesse-du-plongeur-par-pointage-video"]
   and f"v_x = {txt(VX4, 2)} m/s et v_z(0) = {txt(VZ04, 2)} m/s, d’où v_0 = {txt(V04, 2)} m/s et α ≈ {txt(ALPHA4, 1)}°" in A_["vitesse-initiale-du-plongeur"]
   and f"v_z diminue de {txt(G4, 2)} m/s, donc a_z = Δv_z / Δt = {txt(AZ4, 2)} m/s²" in A_["acceleration-verticale-du-plongeur"]
   and f"la chute dure environ {txt(TC4, 2)} s et G entre dans l’eau à x ≈ {txt(XC4, 2)} m, au-delà de la zone interdite, qui s’arrête à {txt(SOC4, 2)} m"
       in A_["point-d-entree-dans-l-eau"]
   and f"E_p = {txt(M4 * G4 * H4 / 1000, 1)} kJ et E_c = {txt(M4 * V04 ** 2 / 2000, 2)} kJ ; à l’entrée dans l’eau, E_c = {txt(EM4 / 1000, 1)} kJ"
       in A_["energies-du-plongeur"]
   and f"{txt(TC4, 2)} s d’après le modèle et {txt(TM4, 2)} s mesurées" in A_["modele-et-mesures-du-plongeon"]
   and f"{txt(KMH4, 1)} km/h d’après le modèle et {txt(VM4)} km/h mesurés" in A_["modele-et-mesures-du-plongeon"], "descriptions : valeurs recalculées")
FAQ_ATTENDUE = [
    ['Comment appliquer la deuxième loi de Newton dans un exercice ?',
     'On définit le système et un référentiel galiléen, on fait le bilan des forces, puis on écrit que leur somme est égale à la masse multipliée par l’accélération du centre de masse. On projette enfin cette relation sur des axes bien choisis. Un traîneau de 50,0 kg tiré sur la neige par une force horizontale de 65,0 N, les frottements étant négligés, a une accélération a = 65,0 / 50,0 = 1,30 m/s², dans le sens de la traction.'],
    ['Comment calculer la portée d’un tir dans le champ de pesanteur ?',
     'On écrit les équations horaires, puis on cherche l’instant, autre que t = 0, où le projectile revient à l’altitude de départ. Pour un tir depuis le sol, il revient au sol à t = 2 v0 sin α / g, et la portée vaut D = v0² sin(2α) / g. Avec v0 = 18,0 m/s et α = 30,0°, D = 18,0² × sin 60,0° / 9,81 ≈ 28,6 m.'],
    ['Comment calculer la hauteur maximale atteinte par un projectile ?',
     'Au sommet de la trajectoire, la vitesse est horizontale : sa coordonnée verticale s’annule. On en tire l’instant du sommet, t = v0 sin α / g, puis on le remplace dans z(t). Pour un départ au sol, la hauteur maximale vaut (v0 sin α)² / (2g). Si la vitesse verticale initiale vaut 6,50 m/s, le sommet est atteint à 6,50 / 9,81 ≈ 0,663 s, à la hauteur 6,50² / (2 × 9,81) ≈ 2,15 m.'],
    ['Pourquoi la masse n’intervient-elle pas dans une chute libre ?',
     'Un objet en chute libre ne subit que son poids, m g. La deuxième loi de Newton s’écrit alors m g = m a : la masse se simplifie et l’accélération est égale à g, la même pour tous les objets. Si l’on néglige l’air, une bille d’acier et une boule de bowling lâchées ensemble de 3,20 m touchent le sol au même instant, au bout de √(2 × 3,20 / 9,81) ≈ 0,808 s.'],
    ['Le poids d’une particule chargée est-il négligeable ?',
     'Pour un électron ou un ion, presque toujours : la force électrique est des milliards de fois plus grande que le poids. Pour un électron dans un champ de 2,0 × 10⁴ V/m, la force électrique vaut 1,6 × 10⁻¹⁹ × 2,0 × 10⁴ = 3,2 × 10⁻¹⁵ N, et le poids 9,11 × 10⁻³¹ × 9,81 ≈ 8,9 × 10⁻³⁰ N. Pour une goutte chargée, beaucoup plus lourde, il faut comparer les deux forces avant de négliger le poids.'],
    ['Comment obtenir l’équation de la trajectoire à partir des équations horaires ?',
     'On élimine le temps : on exprime t en fonction de x à partir de x(t), puis on remplace t dans z(t). Pour un tir oblique, on obtient une parabole. Si x = 5,00 t et z = −½ × 9,81 t² + 3,50 t, alors t = x / 5,00, et z ≈ −0,196 x² + 0,700 x.'],
]
ok(INFO["faq"] == FAQ_ATTENDUE, "FAQ ≠ attendue")
PLAT = re.sub(r"\\[,;]", " ", CORPS.replace("{,}", ",")).replace("$", "")
# exemples de la FAQ, recalculés, et absents des exercices
ok(F("65.0") / F("50.0") == F("1.30") and arr(F(18) ** 2 * trigo("sin", deg(60)) / G4, 1) == F("28.6") and arr(F("6.50") / G4, 3) == F("0.663")
   and arr(F("6.50") ** 2 / (2 * G4), 2) == F("2.15") and arr(rac(2 * F("3.20") / G4), 3) == F("0.808")
   and F("1.6e-19") * F("2.0e4") == F("3.2e-15") and arr_sci(F("9.11e-31") * G4, 1) == F("8.9e-30")
   and arr(G4 / 2 / F(5) ** 2, 3) == F("0.196") and F("3.50") / 5 == F("0.700") and trigo("sin", deg(60)) == trigo("sin", deg(2 * 30)),
   "FAQ : exemples recalculés (traîneau, portée, hauteur, chute de 3,20 m, électron, trajectoire)")
for deja in ("50,0", "65,0", "1,30", "18,0", "30,0", "60,0", "28,6", "6,50", "0,663", "2,15", "3,20", "0,808", "2,0", "1,6", "3,2", "9,11", "8,9", "5,00",
             "3,50", "0,196", "0,700", "traîneau", "bowling", "bille", "électron"):
    ok(not re.search(rf"(?<![\w,]){re.escape(deja)}(?![\w])", PLAT), f"exemple de la FAQ repris dans les exercices : {deja}")
# une question de la FAQ par page : pas déjà posée ailleurs sur le site (pages gratuites et blog)
for p_ in list((FRONT / "contenu").glob("*/*/formulaire.md")) + list((FRONT / "contenu" / "blog").glob("*.md")):
    if p_.parent.name == SLUG:
        continue
    try:
        autre_ = json.loads(p_.read_text(encoding="utf-8").split("\n---\n")[0].removeprefix("---\n"))
    except ValueError:
        continue
    for q_, *_ in autre_.get("faq", []):
        ok(q_ not in [q for q, _ in INFO["faq"]], f"question de la FAQ déjà posée sur {p_.parent.name}/{p_.name} : {q_}")


# ---------------------------------------------------------------- 4. Forme de la page
from PIL import Image  # noqa: E402

EXAMEN = "Type bac"
ok(len(INFO["titreSeo"]) <= 65, f"titreSeo trop long ({len(INFO['titreSeo'])})")
ok(140 <= len(INFO["description"]) <= 160, f"description : {len(INFO['description'])} caractères")
ok(all(re.search(r"\b4 exercices\b", INFO[c_]) for c_ in ("description", "chapo", "resume")), "nombre d'exercices annoncé")
ok(INFO["niveaux"] == ["Lycée"] and INFO["theme"] == "Terminale · Deuxième loi de Newton" and INFO.get("section") == "terminale" and "chapitresLies" not in INFO
   and "anciennesAdresses" not in INFO, "niveau, thème et classe")
ok(ICI.parent.name == "exercices-corriges-physique-chimie" and INFO["slug"] == SLUG == "deuxieme-loi-de-newton-terminale"
   and INFO["titreCourt"] == "Deuxième loi de Newton", "rubrique, adresse et titre court")
ok(INFO["titre"] == "Deuxième loi de Newton : exercices corrigés (Terminale)" and "brevet" not in TEXTE.lower(), "titre ; pas de brevet au lycée")
ok(INFO["titreSeo"] == "Deuxième loi de Newton et champ uniforme : exercices corrigés Tle", "titre pour les moteurs de recherche")
ok(INFO["chapo"] == "Appliquer la deuxième loi de Newton à un avion catapulté, établir les équations horaires d’un ballon en chute libre, calculer la déviation "
   "d’une goutte d’encre dans un champ électrique uniforme, puis un exercice type bac sur un plongeon de haut vol, avec un pointage vidéo et l’énergie mécanique : "
   "4 exercices de physique de Terminale corrigés pas à pas, avec un schéma à chaque question."
   and INFO["resume"] == "4 exercices : forces, chute libre, champ électrique, type bac", "chapeau et résumé")
ok(INFO["description"] == "4 exercices corrigés sur la deuxième loi de Newton en Terminale : bilan des forces, chute libre, trajectoire, champ électrique uniforme, "
   "type bac.", "description")
ok(INFO["ordre"] == 17 and INFO["vignette"] == "carte-exercices-deuxieme-loi-de-newton", "ordre et vignette")
ordres = {json.loads(p_.read_text(encoding="utf-8").split("\n---\n")[0].removeprefix("---\n")).get("ordre")
          for p_ in (FRONT / "contenu" / "exercices-corriges-physique-chimie").glob("*/formulaire.md") if p_.parent.name != SLUG}
ok(INFO["ordre"] not in ordres, f"ordre déjà pris par une autre page ({sorted(o for o in ordres if o is not None)})")
ok(len(INFO["motsCles"]) == len(set(INFO["motsCles"])) >= 10 and INFO["motsCles"][0] == "exercices corrigés deuxième loi de Newton"
   and {"mouvement dans un champ uniforme", "chute libre exercice corrigé", "équations horaires", "équation de la trajectoire",
        "particule chargée dans un champ électrique"} <= set(INFO["motsCles"]), "mots-clés")
ok("- Les exercices vont de la **deuxième loi de Newton** appliquée à un avion catapulté au **mouvement dans un champ uniforme** : un ballon en chute libre, une "
   "goutte d’encre déviée par un champ électrique puis, pour finir, un exercice type bac sur un plongeon de haut vol, avec un pointage vidéo et l’énergie mécanique."
   in CORPS and "Chaque résolution suit la **rédaction attendue** : le système, le référentiel, le bilan des forces, la deuxième loi de Newton projetée sur des "
   "axes, les équations horaires, puis le résultat avec son unité et une phrase de conclusion." in CORPS, "conseils de l’introduction")
ok(INFO["typeRessource"] == ["Exercices corrigés", "Exercice"] and INFO["publie"] == INFO["modifie"] == "2026-12-12", "type de ressource, dates")
ok(len(re.findall(r"^## Exercice \d+ : .* \{Lycée\}$", CORPS, re.M)) == 4, "4 exercices de niveau Lycée")
niveaux = re.findall(r"^\| (\d) \| [^|]+ \| ([^|]+) \|$", CORPS, re.M)
ok([k for k, _ in niveaux] == list("1234"), "tableau des exercices")
for k, niv in niveaux:
    ok(re.search(rf"^## Exercice {k} :.*\n\n\*[^*\n]*· {re.escape(niv.strip())} ·", CORPS, re.M) is not None, f"Ex{k} : niveau du tableau ≠ niveau de l'exercice")
for k, th in re.findall(r"^\| (\d) \| ([^|]+) \| [^|]+ \|$", CORPS, re.M):
    titre_ = th.strip() if k != "4" else f"{EXAMEN} – {th.strip()}"
    ok(f"## Exercice {k} : {titre_} {{Lycée}}" in CORPS, f"Ex{k} : thème du tableau ≠ titre")
ok([niv.strip() for _, niv in niveaux] == ["Facile", "Moyen", "Moyen", EXAMEN], f"niveaux : Facile, Moyen, Moyen, {EXAMEN}")
THEMES = [
    '*Bilan des forces, accélération, deuxième loi de Newton, équations horaires · Facile · 15 minutes*',
    '*Chute libre, équations horaires, équation de la trajectoire, hauteur maximale · Moyen · 25 minutes*',
    '*Champ électrique uniforme, comparaison des forces, trajectoire parabolique, principe d’inertie · Moyen · 25 minutes*',
    '*Pointage vidéo, deuxième loi de Newton, équations horaires, énergie mécanique, validité d’un modèle · Type bac · 40 minutes*',
]
ok(re.findall(r"^\*[^*\n]+\*$", CORPS, re.M) == THEMES, "lignes de thème des exercices")
for k in sorted(EN):
    ok([int(n_) for n_ in re.findall(r"^(\d+)\. ", EN[k], re.M)] == list(range(1, QUESTIONS[k] + 1)), f"Ex{k} : numéros des questions posées")
    ok([int(n_) for n_ in re.findall(r"^#### Question (\d+) :", CO[k], re.M)] == list(range(1, QUESTIONS[k] + 1)), f"Ex{k} : numéros des questions corrigées")
figs = INFO["figures"]
appels = [int(k) for k in re.findall(r"\[IMAGE_(\d+)\]", CORPS)]
ok(appels == list(range(1, len(figs))) and len(figs) == 24, f"appels d'images {appels} pour {len(figs)} figures")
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
# un schéma dans chaque énoncé ; les images d'un exercice sont appelées dans cet exercice
for k in sorted(EN):
    ok("[IMAGE_" in EN[k], f"Ex{k} : il faut un schéma dans l’énoncé")
    nums_ = [int(n_) for n_ in re.findall(r"\[IMAGE_(\d+)\]", EN[k] + CO[k])]
    ok([noms_fig[n_ - 1] for n_ in nums_] == PAR_EX[k], f"Ex{k} : images ≠ figures de l’exercice")
    posees = len(re.findall(r"^\d+\. ", EN[k], re.M))
    corrigees = len(re.findall(r"^#### Question ", CO[k], re.M))
    ok(posees == corrigees == QUESTIONS[k], f"Ex{k} : {posees} questions posées, {corrigees} corrigées")
    for qq in re.split(r"^#### ", CO[k], flags=re.M)[1:]:
        for boite in ("::: methode", "::: etape", "::: resultat", "::: attention Erreur fréquente", "[IMAGE_"):
            ok(boite in qq, f"Ex{k} « {qq.splitlines()[0]} » : il manque {boite}")
        ok(qq.count("::: etape") >= 2, f"Ex{k} « {qq.splitlines()[0]} » : au moins deux étapes")
        attention = qq.split("::: attention Erreur fréquente", 1)[-1]
        ok(re.search(r"\$[^$]*\d[^$]*(?:\\times|\\div|=|\\approx|<|>|\^|\\dfrac)[^$]*\$", attention) is not None,
           f"Ex{k} « {qq.splitlines()[0]} » : l’erreur fréquente sans calcul")
        ok("[IMAGE_" in qq and "::: resultat" in qq and qq.index("[IMAGE_") < qq.index("::: resultat"), f"Ex{k} « {qq.splitlines()[0]} » : le schéma doit précéder le résultat")
ok(CORPS.count("[ABONNEMENT]") == 1 and CORPS.count("[OUTIL]") == 0 and "outil" not in INFO, "marqueurs : abonnement, pas d’outil")
ok(CORPS.index("## Exercice 2") < CORPS.index("[ABONNEMENT]") < CORPS.index("## Exercice 3") and "[FIN_CORRECTION]\n\n[ABONNEMENT]\n\n## Exercice 3" in CORPS,
   "abonnement après l’exercice 2")
ok(CORPS.count("[CORRECTION]") == CORPS.count("[FIN_CORRECTION]") == 4
   and all(l_ in ("[CORRECTION]", "[FIN_CORRECTION]") for l_ in re.findall(r"^.*\[(?:FIN_)?CORRECTION\].*$", CORPS, re.M)), "4 corrections repliées, marqueurs seuls sur leur ligne")
ok("«" not in CORPS and "»" not in CORPS, "pas de guillemets dans les exercices")
ok(INFO["liees"] == ["physique-chimie/formules-de-mecanique", "exercices-corriges-physique-chimie/energie-cinetique-3e", "exercices-corriges-physique-chimie/vitesse-4e",
                     "exercices-corriges-physique-chimie/poids-et-masse-3e"], "pages liées")
for chemin in INFO["liees"]:
    ok((FRONT / "contenu" / chemin / "formulaire.md").exists(), f"page liée introuvable : {chemin}")
# lien retour : le formulaire de mécanique (son générateur et la page produite)
MECA = FRONT / "contenu" / "physique-chimie" / "formules-de-mecanique"
meca = (MECA / "formulaire.md").read_text(encoding="utf-8")
retour = json.loads(meca.split("\n---\n")[0].removeprefix("---\n"))
PHRASE_RETOUR = ("Pour s’entraîner, les [exercices corrigés sur la deuxième loi de Newton](/ressources-gratuites/exercices-corriges-physique-chimie/"
                 f"{SLUG}/) appliquent ces relations à un avion catapulté, à une pénalité au rugby, à une imprimante à jet d’encre et à un plongeon de haut vol.")
ok(retour.get("liees", [""])[0] == f"exercices-corriges-physique-chimie/{SLUG}" and PHRASE_RETOUR in meca.split("<!-- optitab:1 -->", 1)[1]
   and meca.count(f"/exercices-corriges-physique-chimie/{SLUG}/") == 1, "lien retour absent : formulaire de mécanique")
gen_meca = (MECA / "generer.py").read_text(encoding="utf-8")
ok(f'"exercices-corriges-physique-chimie/{SLUG}"' in gen_meca and PHRASE_RETOUR in gen_meca, "lien retour absent du générateur du formulaire de mécanique")
for lien in re.findall(r"\]\((/ressources-gratuites/[^)]*)\)", CORPS):
    ok(lien.endswith("/"), f"lien sans « / » final : {lien}")
    ok((FRONT / "contenu" / lien.removeprefix("/ressources-gratuites/").strip("/") / "formulaire.md").exists(), f"lien mort : {lien}")
ok(len(re.findall(r"\]\((/ressources-gratuites/[^)]*)\)", CORPS)) == 3, "trois liens dans le texte")
# redirection des anciens chapitres « deuxième loi de Newton » et « mouvement dans un champ uniforme » (Terminale)
retraits = (FRONT / "scripts" / "ressources" / "retraits.mjs").read_text(encoding="utf-8")
bloc_r = re.search(rf"'{SLUG}': \[(.*?)\]", retraits, re.S)
CHAP = {"terminale/deuxieme-loi-de-newton", "terminale/mouvement-dans-un-champ-uniforme"}
ok(bloc_r is not None and set(re.findall(r"'([^']+)'", bloc_r.group(1))) == CHAP, "retraits.mjs : les chapitres de mécanique ne sont pas redirigés vers la page")
for ch_ in CHAP:
    ok(retraits.count(f"'{ch_}'") == 1, f"retraits.mjs : {ch_} cité plusieurs fois")
sans_maths = re.sub(r"\$[^$]+\$", "", re.sub(r"\$\$.+?\$\$", "", CORPS, flags=re.S))
ok("'" not in sans_maths, "apostrophes typographiques")
ok("'" not in json.dumps(INFO, ensure_ascii=False), "apostrophes typographiques (en-tête)")
ok(re.findall(r"[A-Za-z]'", CORPS) == ["q'"] * 3, "seule apostrophe droite : le prime de q′, dans les formules")
ok("sweelco" not in TEXTE.lower() and "OPTITAB" not in TEXTE, "noms interdits")
ok(not re.search(r"\b(\d+) (?:chapitres|exercices corrigés en ligne)", TEXTE), "aucun chiffre du site écrit en dur")
for fichier in (ICI / "formulaire.md", ICI / "figures" / "figures.py", ICI / "verifier.py"):
    octets = fichier.read_bytes()
    ok(not any(c_ in octets for c_ in (b"\t", b"\x0c", b"\x08", b"\x07", b"\x0b", b"\r")), f"{fichier.name} : caractère de contrôle ou fin de ligne CRLF")
formules = re.findall(r"\$\$(.+?)\$\$", CORPS, re.S) + re.findall(r"\$([^$]+)\$", re.sub(r"\$\$.+?\$\$", " ", CORPS, flags=re.S))
ok(len(formules) >= 378, f"formules lues : {len(formules)}")
for f_ in formules:
    ok(not re.search(r"(?<![\\A-Za-z])(imes|frac|dfrac|tfrac|times|div|approx|text|mathrm|qquad|quad|left|right|sqrt|vec|overrightarrow|alpha|tau|Delta|sum|cos|"
                     r"sin|tan|neq)\b", f_), f"commande LaTeX sans antislash : {f_[:40]}")
    ok(f_.count("{") == f_.count("}") and f_.count("\\left") == f_.count("\\right"), f"accolades ou parenthèses déséquilibrées : {f_[:40]}")
# unités : jamais un résultat sans unité dans un encadré « résultat » (sauf zéro, équations horaires et équation de la trajectoire)
UNITES_TXT = r"(?:m/s²|m/s|km/h|N|kg|mm|m|s|V/m|C|J|%|fois)"
for k in sorted(CO):
    for r_ in boites(CO[k], "resultat"):
        for m in re.finditer(r"\$([^$]*\d[^$]*)\$(?!\s*" + UNITES_TXT + r"(?![\w]))", r_):
            if m.group(1).endswith("= 0") or "\\dfrac" in m.group(1) or re.search(r"\\,[tx]\^2|\\,[tx]\b|x\(t\)|\\approx 16\{,\}9$", m.group(1)) or "°" in m.group(1):
                continue
            ok(False, f"Ex{k} : nombre sans unité dans un résultat ({m.group(1)})")
# contextes : pas déjà dans les pages voisines, les autres exercices de physique-chimie ni les chapitres de physique-chimie du site
CHANTIER = FRONT / "cours" / "format_v1" / "chantier"
chapitres = [p_.read_text(encoding="utf-8") for dossier in ("terminale-pc", "premiere-pc", "seconde-pc", "3e-pc", "4e-pc", "5e-pc")
             for p_ in CHANTIER.joinpath(dossier).glob("*/*.txt")]
ok(len(chapitres) >= 300, f"chapitres de physique-chimie du site : cours, fiches et exercices lus ({len(chapitres)})")
autres = [(FRONT / "contenu" / chemin / "formulaire.md").read_text(encoding="utf-8").replace(PHRASE_RETOUR, "") for chemin in INFO["liees"]]
autres += [p_.read_text(encoding="utf-8") for p_ in (FRONT / "contenu" / "exercices-corriges-physique-chimie").glob("*/formulaire.md") if p_.parent.name != SLUG]
for autre in autres + chapitres:
    for propre in ("porte-avions", "catapulte", "catapulté", "rugby", "jet d’encre", "plongeon", "haut vol", "pénalité", "buteur", "embouteillage",
                   "avion de chasse"):
        ok(not re.search(rf"(?<![\w-]){re.escape(propre)}(?![\w])", autre, re.I), f"contexte déjà présent dans une page voisine ou un chapitre : {propre}")
for mot in ("basket", "pétanque", "javelot", "tennis", "football", "skieur", "satellite", "électron", "canon", "parachut", "volley", "skate", "toboggan", "boulet", "luge", "jet d’eau", "oscilloscope", "accélérateur", "fusée", "ascenseur", "cycliste", "voiture", "bille", "proton", "palet", "curling", "hockey", "montgolfière", "bateau", "planète", "lune", "fontaine", "kayak", "drone", "badminton", "motard"):
    ok(not re.search(rf"(?<![\w-]){re.escape(mot)}", PLAT, re.I), f"contexte repris d’un chapitre du site ou d’une page voisine : {mot}")

# --- formules littérales (sans nombre décimal, avec un chiffre ou un signe moins) : relues une à une, figées dans l’ordre de la page ; toute retouche doit être relue
FORMULES_LITTERALES = [
    'a_x = 0', 'a_z = -g', 'E_c = \\dfrac{1}{2}\\,m\\,v^2', '240', 't = 0', 'x = 0', 'v(0) = 0', 'x(0) = 0', '249 > 240', '249', '240',
    '\\dfrac{1}{2}', '176', 'a_x = 0', 't = 0', '\\vec{v}_0', 'x(0) = 0', 'z(0) = 0', 'a_z = -g', 't = \\dfrac{x}{v_0 \\cos\\alpha}',
    '\nz = -\\dfrac{g}{2\\,v_0^2 \\cos^2\\alpha}\\,x^2 + x\\tan\\alpha\n', 'v_{0x} = v_0 \\sin\\alpha',
    'z = -\\dfrac{g\\,x^2}{2\\,v_0^2 \\sin^2\\alpha} + \\dfrac{x}{\\tan\\alpha}', '\\vec{v}_0', 'v_0 \\cos\\alpha', 'v_z = 0', 'v_z < 0',
    'v_0 \\sin\\alpha', 'q > 0', 'q < 0', '153', 't = 0', 'v_0', 'a_x = 0', 'v_x = v_0', 'x = v_0\\,t', 'y = \\dfrac{1}{2}\\,a_y\\,t^2',
    't = \\dfrac{x}{v_0}', '\\dfrac{1}{2}', 'y_S = \\dfrac{a_y}{v_0^2}\\,L^2', '\\dfrac{1}{2}\\,a_y\\,t^2', '27', '20', 't = 0', '81',
    'E_c = \\dfrac{1}{2}\\,m\\,v^2', 'v_0', '\\vec{v}_0', 't = 0', '\\tan\\alpha = \\dfrac{v_z(0)}{v_x(0)}', 't = 0', 'a_x = 0', 't = 0', 'a_x = 0',
    'a_x = 0', 'x = 0', 'z(t) = 0', 'z(t) = 0', 'z = 0', '\n\\dfrac{1}{2}\\,m\\,v_0^2 + m\\,g\\,h = \\dfrac{1}{2}\\,m\\,v_E^2\n',
    'v_E = \\sqrt{v_0^2 + 2\\,g\\,h}', '\\dfrac{|\\text{modèle} - \\text{mesure}|}{\\text{modèle}}', '2', '3', '81', '2', '3',
    'E_c = \\dfrac{1}{2}\\,m\\,v^2',
]
LITTERALES = [m_.group(1) if m_.group(1) is not None else m_.group(2) for m_ in re.finditer(r"\$\$(.+?)\$\$|\$([^$\n]+)\$", CORPS, re.S)]
LITTERALES = [f_ for f_ in LITTERALES if "{,}" not in f_ and re.search(r"[\d-]", f_)]
ok(LITTERALES == FORMULES_LITTERALES, f"formules littérales modifiées : {[f_ for f_ in LITTERALES if f_ not in FORMULES_LITTERALES][:3]} "
   f"({len(LITTERALES)} lues, {len(FORMULES_LITTERALES)} attendues)")
ok("$x(0) = 0$ et $z(0) = 0$" in CO[2] and "$a_x = 0$" in CO[3] and "$E_c = \\dfrac{1}{2}\\,m\\,v^2$" in EN[4]
   and "L’instant $t = 0$ est celui où le plongeur quitte la plateforme." in EN[4], "positions initiales, a_x nulle, origine des dates")
# --- Ex4 : trois documents, chacun utilisé par la bonne question
docs = re.findall(r"^\*\*Document (\d) : ([^*]+)\*\*$", EN[4], re.M)
ok(docs == [("1", "le plongeon de haut vol"), ("2", "le pointage vidéo"), ("3", "les mesures complètes")], "Ex4 : documents 1, 2 et 3")
parts_ = re.split(r"^\*\*Document \d : [^*]+\*\*$", EN[4], flags=re.M)
ok(len(parts_) == 4 and "[IMAGE_17]" in parts_[1] and "[IMAGE_18]" in parts_[2] and "pointage" in parts_[2] and "durée de chute" in parts_[3]
   and "vitesse d’entrée dans l’eau" in parts_[3], "Ex4 : contenu de chaque document")
ok(re.findall(r"document (\d)", EN[4] + CO[4]) == ["2", "3"] and "1. À l’aide du document 2, déterminer la valeur $v_0$" in EN[4]
   and "5. Comparer les résultats du modèle aux mesures du document 3." in EN[4], "Ex4 : questions 1 et 5 renvoient au pointage et aux mesures")

STATS_MIN = {'egalites': 113, 'arrondis': 67, 'comparaisons': 4, 'unites': 41, 'symboles': 214, 'nommees': 57}
ok(all(stats[k_] >= v_ for k_, v_ in STATS_MIN.items()), f"relations lues : {stats}")
print(f"{controles} contrôles ({stats['egalites']} égalités, {stats['arrondis']} arrondis, {stats['comparaisons']} comparaisons, "
      f"{stats['unites']} avec unités des deux côtés, {stats['symboles']} unités de grandeurs nommées, {stats['nommees']} relations entre grandeurs nommées), "
      f"{len(erreurs)} erreur(s)")
for e_ in erreurs[:40]:
    print("  ✗", e_)
sys.exit(1 if erreurs else 0)
