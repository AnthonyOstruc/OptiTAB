# -*- coding: utf-8 -*-
"""Vérification de la page « Énergie mécanique : exercices corrigés (Première) ».

    python -X utf8 contenu/exercices-corriges-physique-chimie/energie-mecanique-premiere/verifier.py

1. Chaque relation entre grandeurs écrite dans la page, la FAQ, les textes des
   images et les schémas (« = », « ≈ », « < », « > », « ≥ » et « , soit ») est
   recalculée en fractions exactes, AVEC SES UNITÉS (J, W, N, N/kg, kg, g, t,
   m, km, s, min, h, m/s, km/h, m²/s², degrés, %). Une égalité doit être
   exacte, un « ≈ » l'arrondi au dernier chiffre écrit, une comparaison
   vraie. Une grandeur nommée en tête de chaîne (E_c, E_pp, E_m et leurs
   valeurs en un point, ΔE, W, P, f, v, z, h, m, g, η…) impose sa dimension.
2. Les données sont les mêmes dans les énoncés et dans figures.py, et
   vraisemblables (montée du col du Tourmalet, balle de jonglage, descente en
   bouée, trébuchet reconstruit) ; chaque énoncé, chaque étape, chaque
   résultat et chaque erreur fréquente est réécrit à partir des seules
   données ; chaque nombre écrit dans un exercice est une donnée, un résultat
   ou une conversion de cet exercice.
3. Les schémas sont fidèles : altitudes à l'échelle, courbes d'énergie de la
   balle tracées point par point à partir de son mouvement, piste à
   l'échelle, barres d'énergie proportionnelles, forces depuis leur point
   d'application, chute de 4,00 m du contrepoids, trajectoire parabolique du
   boulet avec son sommet à l'altitude trouvée par l'énergie, vitesses à la
   même échelle ; textes et descriptions des images exacts ; les images des
   énoncés ne donnent pas les réponses.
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
ENERGIE = dim((MASSE, 1), (LONG, 2), (DUREE, -2))              # J
PUISS = dim((MASSE, 1), (LONG, 2), (DUREE, -3))                # W
PI = F(Decimal("3.14159265358979323846264338327950288419716939937510"))
DEG = None                                                     # un angle en degrés : nombre sans dimension, converti en radians

UNITES = {"m": (F(1), LONG), "cm": (F(1, 100), LONG), "km": (F(1000), LONG), "s": (F(1), DUREE), "min": (F(60), DUREE),
          "h": (F(3600), DUREE), "kg": (F(1), MASSE), "g": (F(1, 1000), MASSE), "t": (F(1000), MASSE), "mpars": (F(1), VIT),
          "kmparh": (F(5, 18), VIT), "m2pars2": (F(1), VIT2), "Nparkg": (F(1), ACC), "N": (F(1), FORCE), "J": (F(1), ENERGIE),
          "kJ": (F(1000), ENERGIE), "W": (F(1), PUISS), "deg": (PI / 180, DEG)}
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
    s = re.sub(r"(\d)\\,g\\,", r"\1 \\times g\\,", s)              # « 2\,g\,h » : le symbole g (pesanteur), pas des grammes
    s = re.sub(r",\s*soit\s+environ\b", " ≈ ", s)              # « 4 m/s, soit 14,4 km/h » : une égalité
    s = re.sub(r",\s*soit\b", " = ", s)
    s = s.replace("m²/s²", " m2pars2 ").replace("N/kg", " Nparkg ").replace("\\eta", " eta ").replace("η", " eta ")
    s = s.translate(INDICES_U)
    s = re.sub(r"\\\\\s*&?\s*\\q?quad", " ", s)                  # ligne suivante d'un même calcul (« \\ &\quad + … »)
    s = re.sub(r"\\\\\s*&\s*(?=[=<>]|\\approx|\\leq|\\geq|\\neq)", " ", s)   # « \\ &= … », « \\ &\approx … » : le calcul continue
    s = re.sub(r"\\(?:begin|end)\{aligned\}", " ", s).replace("&", " ").replace("\\\\", " ⏎ ")
    s = re.sub(r"\\q?quad\b", " ⏎ ", s)
    s = racines(s).replace("½", "((1)/(2))")
    s = indices(s)
    s = re.sub(r"(?<![\w\\])([A-Za-z]{1,3}\d?)\((t|0|[VCABLSI]|P|f)\)", r"\1_\2_", s)   # E_pp(V), E_c(0), W_{VC}(P) : un seul mot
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


POINTS = ("", "_V_", "_C_", "_A_", "_B_", "_L_", "_S_", "_I_", "_0_")
SYMB_DIM = {**{e_ + p_: ENERGIE for e_ in ("E", "Ec", "Epp", "Em") for p_ in POINTS},
            **{w_: ENERGIE for w_ in ("W", "WVC_P_", "WAB_P_", "W_f_", "WBC_f_")},
            **{v_: VIT for v_ in ("v", "v0", "vB", "vL", "vS", "vI")},
            **{z_: LONG for z_ in ("z", "zV", "zC", "zA", "zB", "zS", "zL", "zmax", "h", "hc", "d", "BC")},
            "m": MASSE, "mc": MASSE, "g": ACC, "f": FORCE, "P": PUISS, "t": DUREE, "eta": ZERO}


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
pareil(RAPPEL[0] if RAPPEL else "", '- **Énergie cinétique** : $E_c = \\dfrac{1}{2}\\,m\\,v^2$, en joules, avec la masse $m$ en kilogrammes et la vitesse $v$ en mètres par seconde.\n- **Énergie potentielle de pesanteur** : $E_{pp} = m\\,g\\,z$, où $z$ est l’altitude du centre de gravité, en mètres, comptée vers le haut à partir d’une origine choisie, et $g = 9{,}81$ N/kg. Sa valeur dépend de l’origine, mais pas sa variation $\\Delta E_{pp} = m\\,g\\,(z_B - z_A)$ entre deux points A et B.\n- **Travail du poids** : $W_{AB}(\\vec{P}) = m\\,g\\,(z_A - z_B) = -\\Delta E_{pp}$. Il ne dépend pas du chemin suivi ; il est négatif, résistant, quand l’objet monte, et positif, moteur, quand il descend.\n- **Énergie mécanique** : $E_m = E_c + E_{pp}$.\n- **Conservation** : si seul le poids travaille, les frottements étant négligeables, l’énergie mécanique se conserve ; l’énergie cinétique et l’énergie potentielle s’échangent.\n- **Frottements** : la variation d’énergie mécanique est égale au travail des forces de frottement, $\\Delta E_m = W(\\vec{f})$. Pour une force constante de valeur $f$, opposée à un déplacement de longueur $d$, $W(\\vec{f}) = -f\\,d$ : l’énergie mécanique diminue, l’énergie perdue est dissipée, surtout en chaleur.\n- **Puissance moyenne** : $P = \\dfrac{E}{\\Delta t}$, en watts, avec l’énergie $E$ en joules et la durée $\\Delta t$ en secondes.', "rappel du cours")
CONSEIL = boites(CORPS, "conseil")
ok(len(CONSEIL) == 1, "un seul encadré de conseils")
pareil(CONSEIL[0] if CONSEIL else "", '- Les exercices vont de l’**énergie potentielle de pesanteur** au **bilan d’énergie avec frottements** : une cycliste qui monte au col du Tourmalet, une balle de jonglage, une descente en bouée sur la neige puis, pour finir, un exercice type bac sur un trébuchet.\n- Cherchez chaque exercice **seul, au brouillon**, puis ouvrez la correction détaillée : elle donne la méthode, chaque étape, le résultat et l’erreur fréquente à éviter.\n- Choisissez l’**origine de l’énergie potentielle** avant de calculer et gardez-la jusqu’au bout. Convertissez chaque grandeur : les masses en kilogrammes, les altitudes en mètres, les vitesses en mètres par seconde ; les énergies sont alors en joules.', "conseils de l’introduction")
for morceau in ("$E_c = \\dfrac{1}{2}\\,m\\,v^2$", "$E_{pp} = m\\,g\\,z$", "comptée vers le haut à partir d’une origine choisie",
                "Sa valeur dépend de l’origine, mais pas sa variation", "$W_{AB}(\\vec{P}) = m\\,g\\,(z_A - z_B) = -\\Delta E_{pp}$",
                "Il ne dépend pas du chemin suivi", "il est négatif, résistant, quand l’objet monte, et positif, moteur, quand il descend",
                "$E_m = E_c + E_{pp}$", "si seul le poids travaille", "$\\Delta E_m = W(\\vec{f})$", "$W(\\vec{f}) = -f\\,d$", "$P = \\dfrac{E}{\\Delta t}$"):
    ok(morceau in (RAPPEL[0] if RAPPEL else ""), f"rappel : « {morceau[:50]} »")
for morceau in ("Choisissez l’**origine de l’énergie potentielle** avant de calculer", "les masses en kilogrammes, les altitudes en mètres",
                "la méthode, chaque étape, le résultat et l’erreur fréquente"):
    ok(morceau in (CONSEIL[0] if CONSEIL else ""), f"conseils : « {morceau} »")
G_ = F(FIG.G)
ok(G_ == F(981, 100), "g = 9,81 N/kg")
for k_ in (1, 2, 3, 4):
    ok(lire(k_, r"Données? : \$g = " + NB + r"\$ N/kg", "g") == G_, f"Ex{k_} : g = 9,81 N/kg dans l’énoncé")

# ---------------------------------------------------------------- Exercice 1 : le col du Tourmalet
ZV1 = lire(1, r"part d’un village V, situé à \$" + NB + r"\$ m d’altitude", "altitude du village")
ZC1 = lire(1, r"jusqu’au col du Tourmalet C, dans les Pyrénées, à \$" + NB + r"\$ m d’altitude\.", "altitude du col")
M1 = lire(1, r"ont une masse totale \$m = " + NB + r"\$ kg\.", "masse")
H1 = lire(1, r"La montée dure \$" + NB + r"\$ h \$", "durée : heures")
MN1 = lire(1, r"La montée dure \$[^$]*\$ h \$" + NB + r"\$ min,", "durée : minutes")
DT1 = (H1 * 60 + MN1) * 60
ok((M1, ZV1, ZC1, DT1) == (FIG.EX1_M, FIG.EX1_ZV, FIG.EX1_ZC, FIG.EX1_DUREE), "Ex1 : données ≠ figures.py")
ok("la cycliste roule à la même vitesse en quittant le village et en arrivant au col" in EN[1], "Ex1 : même vitesse au départ et à l’arrivée")
EPPV1, EPPC1 = M1 * G_ * ZV1, M1 * G_ * ZC1
DZ1 = ZC1 - ZV1
DEPP1 = M1 * G_ * DZ1
W1 = M1 * G_ * (ZV1 - ZC1)
P1 = arr_sci(DEPP1, 2) / DT1                               # la page divise la valeur arrondie, 1,03 × 10⁶ J
ok((EPPV1, EPPC1, DEPP1, DEPP1 / DT1) == (FIG.EX1_EPPV, FIG.EX1_EPPC, FIG.EX1_DEPP, FIG.EX1_P), "Ex1 : calculs de figures.py ≠ calculs refaits")
ok(W1 == -DEPP1 and EPPC1 - EPPV1 == DEPP1, "Ex1 : W = −ΔE_pp ; même variation avec les deux origines")
ok(arr(P1, 0) == arr(DEPP1 / DT1, 0), "Ex1 Q4 : 172 W avec la valeur arrondie comme avec la valeur exacte")
ok(ZC1 == 2115 and 400 <= ZV1 <= 1000 and 50 <= M1 <= 100 and 100 <= arr(P1, 0) <= 300 and 3600 <= DT1 <= 4 * 3600,
   "Ex1 : col du Tourmalet (2 115 m), cycliste vraisemblable (de 100 à 300 W sur une longue montée)")
ERR11 = M1 * G_ * ZC1 / 1000
ERR14 = arr_sci(DEPP1, 2) / (H1 * 60 + MN1)
ok(ERR14 / P1 == 60 and arr_sci(ERR11, 2) * 1000 == arr_sci(EPPC1, 2), "Ex1 : erreurs fréquentes, soixante fois trop et mille fois trop peu")
V.update(e1_zv=fr(ZV1), e1_zc=fr(ZC1), e1_m=fr(M1), e1_h=fr(H1), e1_mn=fr(MN1), e1_g=fr(G_, 2), e1_eppv=sci(EPPV1, 2), e1_eppc=sci(EPPC1, 2),
         e1_dz=fr(DZ1), e1_depp=sci(DEPP1, 2), e1_mint=fr(H1 * 60 + MN1), e1_dt=fr(DT1), e1_p=fr(P1, 0), e1_zck=fr(ZC1 / 1000, 3),
         e1_err1=sci(ERR11, 2), e1_err4=sci(ERR14, 2))

# ---------------------------------------------------------------- Exercice 2 : la balle de jonglage
M2 = lire(2, r"une balle de masse \$m = " + NB + r"\$ g\.", "masse de la balle") / 1000
Z02 = lire(2, r"La balle quitte sa main à \$" + NB + r"\$ m au-dessus du sol\.", "altitude du lancer")
ZR2 = lire(2, r"plus bas qu’elle ne l’a lancée, à \$" + NB + r"\$ m du sol\.", "altitude où la balle est rattrapée")
ok((M2, Z02, ZR2) == (FIG.EX2_M, FIG.EX2_Z0, FIG.EX2_ZR), "Ex2 : données ≠ figures.py")
ok("l’origine de l’énergie potentielle étant prise au niveau du sol" in EN[2] and "pendant la première seconde du vol" in EN[2] and FIG.EX2_DUREE == 1,
   "Ex2 : origine au sol, une seconde enregistrée")
V02 = F(FIG.EX2_V0)                                         # lue sur le graphique par E_c(0) (courbes relues plus loin, point par point)
EC02 = M2 * V02 ** 2 / 2
EPP02 = M2 * G_ * Z02
EM2 = EC02 + EPP02
LU2 = F(FIG.EX2_LU)
ok((EC02, EPP02, EM2) == (FIG.EX2_EC0, FIG.EX2_EPP0, FIG.EX2_EM) and LU2 == arr(EM2, 1), "Ex2 : E_c(0), E_pp(0) et E_m ; lecture E_m ≈ 2,7 J")
ok(rac(2 * EC02 / M2) == V02 and arr(EC02, 1) == EC02, "Ex2 Q2 : v₀ = √(2 E_c(0) / m) avec E_c(0) lue exactement")
TS2 = V02 / G_
ZMAX2 = LU2 / (M2 * G_)
ok(arr(ZMAX2, 1) == arr(EM2 / (M2 * G_), 1) == arr(Z02 + V02 ** 2 / (2 * G_), 1), "Ex2 Q3 : z_max par l’énergie lue, exacte et par la cinématique")
MONT2 = EC02 / (M2 * G_)
ok(Z02 + arr(MONT2, 1) == arr(ZMAX2, 1), "Ex2 Q3, erreur : 1,00 + 1,3 = 2,3 m")
EPPR2 = M2 * G_ * ZR2
ECR2 = LU2 - arr(EPPR2, 2)
VR2 = rac(2 * ECR2 / M2)
ok(arr(VR2, 1) == arr(rac(V02 ** 2 + 2 * G_ * (Z02 - ZR2)), 1) and VR2 > V02, "Ex2 Q4 : 5,4 m/s, comme par la cinématique, plus que v₀")
ERR22 = rac(2 * EC02 / (M2 * 1000))
ERR24 = M2 * G_ * (Z02 - ZR2)
ok(2 * V02 / G_ > FIG.EX2_DUREE and 3 <= V02 <= 8 and F(1, 10) <= M2 <= F(2, 10) and 0 < ZR2 < Z02, "Ex2 : jonglage vraisemblable ; la balle vole plus d’une seconde")
V.update(e2_m=fr(M2 * 1000), e2_mkg=fr(M2, 3), e2_z0=fr(Z02, 2), e2_zr=fr(ZR2, 2), e2_g=fr(G_, 2), e2_ts=fr(TS2, 1), e2_ec0=fr(EC02, 1),
         e2_epp0=fr(EPP02, 1), e2_em=fr(LU2, 1), e2_v0=fr(V02, 1), e2_zmax=fr(ZMAX2, 1), e2_mont=fr(MONT2, 1), e2_eppr=fr(EPPR2, 2),
         e2_ecr=fr(ECR2, 2), e2_vr=fr(VR2, 1), e2_err2=fr(ERR22, 2), e2_dz=fr(Z02 - ZR2, 2), e2_err4=fr(ERR24, 2))

# ---------------------------------------------------------------- Exercice 3 : la descente en bouée
L3 = lire(3, r"La pente, longue de \$" + NB + r"\$ m, le conduit", "longueur de la pente")
H3 = lire(3, r"le conduit au point B, \$" + NB + r"\$ m plus bas\.", "dénivelé")
BC3 = lire(3, r"la bouée s’arrête au point C, à \$" + NB + r"\$ m de B\.", "longueur du tapis")
VB3 = lire(3, r"Un radar mesure la vitesse en B : \$v_B = " + NB + r"\$ m/s\.", "vitesse mesurée en B")
M3 = lire(3, r"ont une masse totale \$m = " + NB + r"\$ kg\.", "masse")
ok((M3, H3, L3, BC3, VB3) == (FIG.EX3_M, FIG.EX3_H, FIG.EX3_L, FIG.EX3_BC, FIG.EX3_VB), "Ex3 : données ≠ figures.py")
ok("part sans vitesse du haut de la piste" in EN[3] and "l’origine de l’énergie potentielle de pesanteur est prise au niveau de B et C" in EN[3],
   "Ex3 : départ sans vitesse, origine au niveau de B")
EMA3 = M3 * G_ * H3
VTH3 = rac(2 * G_ * H3)
KMH3 = VTH3 * F(36, 10)
EMB3 = M3 * VB3 ** 2 / 2
DISS3 = arr_sci(EMA3, 2) - EMB3                             # la page soustrait les valeurs arrondies
F3 = EMB3 / BC3
ok((EMA3, EMB3, EMA3 - EMB3, F3) == (FIG.EX3_EMA, FIG.EX3_EMB, FIG.EX3_DISS, FIG.EX3_F), "Ex3 : calculs de figures.py ≠ calculs refaits")
ok(arr_sci(DISS3, 2) == arr_sci(EMA3 - EMB3, 2) and VB3 < VTH3, "Ex3 Q3 : énergie dissipée identique avec les valeurs exactes ; v_B < v sans frottements")
ok(L3 / H3 == 5 and F(1, 10) <= H3 / L3 <= F(3, 10) and 5 <= VB3 <= 15 and 20 <= M3 <= 100 and F(1, 10) <= F3 / (M3 * G_) <= F(4, 10),
   "Ex3 : piste de bouée vraisemblable (pente de 6 à 17°, tapis freinant), erreur « cinq fois trop »")
RAT3 = F(309, 100) / F(471, 100)
ok(arr_sci(DISS3, 2) == F(309, 100) * 1000 and arr_sci(EMA3, 2) == F(471, 100) * 1000 and arr(RAT3, 2) == F(66, 100),
   "Ex3 Q3 : les deux tiers, 3,09 / 4,71 ≈ 0,66")
ERR31 = M3 * G_ * L3
ERR34 = arr_sci(EMA3, 2) / BC3
V.update(e3_l=fr(L3, 1), e3_h=fr(H3, 1), e3_bc=fr(BC3, 1), e3_vb=fr(VB3, 1), e3_m=fr(M3, 1), e3_g=fr(G_, 2), e3_ema=sci(EMA3, 2),
         e3_vth=fr(VTH3, 1), e3_kmh=fr(KMH3, 0), e3_v2=fr(2 * G_ * H3, 0), e3_emb=sci(EMB3, 2), e3_diss=sci(DISS3, 2), e3_rat=fr(RAT3, 2),
         e3_f=fr(F3), e3_err1=sci(ERR31, 2), e3_err4=sci(ERR34, 1))

# ---------------------------------------------------------------- Exercice 4 : le trébuchet
MC4 = lire(4, r"une caisse remplie de pierres de masse \$m_c = " + NB + r"\$ t\.", "masse du contrepoids") * 1000
M4 = lire(4, r"le boulet, une pierre de masse \$m = " + NB + r"\$ kg,", "masse du boulet")
HC4 = lire(4, r"son centre de gravité descend de \$h_c = " + NB + r"\$ m\.", "chute du contrepoids")
ZL4 = lire(4, r"au point L, à \$z_L = " + NB + r"\$ m au-dessus du sol", "altitude du lâcher")
VL4 = lire(4, r"avec une vitesse \$v_L = " + NB + r"\$ m/s", "vitesse au lâcher")
ANG4 = lire(4, r"m/s dirigée à \$" + NB + r"°\$ au-dessus de l’horizontale", "angle du lâcher")
ok((MC4, HC4, M4, ZL4, VL4, ANG4) == (FIG.EX4_MC, FIG.EX4_HC, FIG.EX4_M, FIG.EX4_ZL, FIG.EX4_VL, FIG.EX4_ANGLE), "Ex4 : données ≠ figures.py")
ok("posée au sol avant le tir" in EN[4] and "l’origine de l’énergie potentielle de pesanteur est prise au niveau du sol" in EN[4]
   and "on néglige les actions de l’air sur le boulet" in EN[4] and "$v_S = v_L \\times \\cos 45°$" in EN[4], "Ex4 : boulet au sol, origine au sol, air négligé, v_S donnée")
CEDE4 = MC4 * G_ * HC4
ECL4 = M4 * VL4 ** 2 / 2
EPPL4 = M4 * G_ * ZL4
EML4 = ECL4 + arr(EPPL4, 0)                                 # 16 000 + 2 354
ETA4 = EML4 / arr_sci(CEDE4, 2)
RESTE4 = CEDE4 - EML4
VS24 = VL4 ** 2 / 2                                         # v_L² cos² 45°
VS4 = rac(VS24)
ECS4 = M4 * VS24 / 2
EPPS4 = EML4 - ECS4
ZS4 = EPPS4 / (M4 * G_)
VI4 = rac(2 * EML4 / M4)
ok((CEDE4, ECL4, EPPL4, ECL4 + EPPL4, VS24, ECS4) == (FIG.EX4_CEDE, FIG.EX4_ECL, FIG.EX4_EPPL, FIG.EX4_EML, FIG.EX4_VS2, FIG.EX4_ECS),
   "Ex4 : calculs de figures.py ≠ calculs refaits")
ok(arr(ZS4, 1) == arr(FIG.EX4_ZS, 1) == arr(ZL4 + VS24 / (2 * G_), 1) and arr(VI4, 1) == arr(F(FIG.EX4_VI), 1) == arr(rac(VL4 ** 2 + 2 * G_ * ZL4), 1),
   "Ex4 Q3 et Q4 : z_S et v_I par l’énergie, comme par la cinématique (v_z² = v_L² sin² 45°)")
ok(arr(ETA4, 2) == arr((ECL4 + EPPL4) / CEDE4, 2) and arr(trigo("cos", F(ANG4) * PI / 180) * VL4, 1) == arr(VS4, 1),
   "Ex4 : rendement et v_S identiques avec les valeurs exactes")
ok(1000 <= MC4 <= 10000 and 5 <= M4 <= 100 and 20 <= VL4 <= 60 and F(1, 10) <= ETA4 <= F(7, 10) and VI4 > VL4 and ZS4 > ZL4,
   "Ex4 : trébuchet reconstruit vraisemblable (rendement de 10 à 70 %)")
ERR41 = MC4 / 1000 * G_ * HC4
ERR42 = ECL4 / arr_sci(CEDE4, 2)
ERR43 = EML4 / (M4 * G_)
V.update(e4_mc=fr(MC4 / 1000, 2), e4_mckg=sci(MC4, 2), e4_m=fr(M4, 1), e4_hc=fr(HC4, 2), e4_zl=fr(ZL4, 1), e4_vl=fr(VL4, 1), e4_ang=fr(ANG4),
         e4_g=fr(G_, 2), e4_cede=sci(CEDE4, 2), e4_ecl=fr(ECL4), e4_eppl=fr(EPPL4, 0), e4_eml=fr(EML4), e4_emls=sci(EML4, 2), e4_eta=fr(ETA4, 2),
         e4_etap=fr(arr(ETA4, 2) * 100), e4_reste=sci(RESTE4, 1), e4_vs=fr(VS4, 1), e4_vs2=fr(VS24), e4_ecs=fr(ECS4), e4_epps=fr(EPPS4),
         e4_zs=fr(ZS4, 1), e4_vi=fr(VI4, 1), e4_err1=fr(ERR41, 1), e4_err2=fr(ERR42, 2), e4_err2p=fr(arr(ERR42, 2) * 100), e4_err3=fr(ERR43, 1))
# ---------------------------------------------------------------- Textes des exercices, réécrits à partir des seules données
# (chaque «clé» est une valeur recalculée dans specifique_b.py)
pareil(contexte(1), T(r"""Une cycliste part d’un village V, situé à $«e1_zv»$ m d’altitude, et monte jusqu’au col du Tourmalet C, dans les Pyrénées, à $«e1_zc»$ m d’altitude. La cycliste et son vélo ont une masse totale $m = «e1_m»$ kg. La montée dure $«e1_h»$ h $«e1_mn»$ min, et la cycliste roule à la même vitesse en quittant le village et en arrivant au col.

[IMAGE_1]

Donnée : $g = «e1_g»$ N/kg. On assimile l’altitude du centre de gravité de la cycliste et de son vélo à celle de la route."""), "Ex1 : énoncé")
pareil(posees(1), [T(r"""1. Calculer l’énergie potentielle de pesanteur de la cycliste et de son vélo au village, puis au col, en prenant l’origine de l’énergie potentielle au niveau de la mer."""),
                   T(r"""2. Reprendre ces calculs en prenant l’origine au village. Calculer, avec chacune des deux origines, la variation d’énergie potentielle entre le village et le col. Conclure."""),
                   T(r"""3. Calculer le travail du poids pendant la montée. Est-il moteur ou résistant ?"""),
                   T(r"""4. Quelle énergie la cycliste a-t-elle fournie, au minimum, pour monter ? En déduire la puissance moyenne minimale qu’elle a développée.""")], "Ex1 : questions")
pareil(etapes(1, 1), [T(r"""L’altitude vaut $z_V = «e1_zv»$ m :
$$
\begin{aligned}
E_{pp}(V) &= «e1_m» \times «e1_g» \times «e1_zv» \\
&\approx «e1_eppv»\ \text{J}
\end{aligned}
$$"""),
                      T(r"""L’altitude vaut $z_C = «e1_zc»$ m :
$$
\begin{aligned}
E_{pp}(C) &= «e1_m» \times «e1_g» \times «e1_zc» \\
&\approx «e1_eppc»\ \text{J}
\end{aligned}
$$""")], "Ex1 Q1 : étapes")
pareil(resultat(1, 1), T(r"""Avec l’origine au niveau de la mer, $E_{pp}(V) \approx «e1_eppv»$ J au village et $E_{pp}(C) \approx «e1_eppc»$ J au col."""), "Ex1 Q1 : résultat")
pareil(erreur(1, 1), T(r"""Prendre l’altitude en kilomètres : $«e1_m» \times «e1_g» \times «e1_zck» \approx «e1_err1»$ J au col, mille fois trop peu. Dans $E_{pp} = m\,g\,z$, l’altitude est en mètres."""), "Ex1 Q1 : erreur fréquente")
pareil(etapes(1, 2), [T(r"""Au village, $z_V = 0$, donc $E_{pp}(V) = 0$. Au col, $z_C = «e1_zc» - «e1_zv» = «e1_dz»$ m :
$$
\begin{aligned}
E_{pp}(C) &= «e1_m» \times «e1_g» \times «e1_dz» \\
&\approx «e1_depp»\ \text{J}
\end{aligned}
$$"""),
                      T(r"""Avec l’origine au village, $\Delta E_{pp} \approx «e1_depp»$ J. Avec l’origine au niveau de la mer :
$$
\begin{aligned}
\Delta E_{pp} &= m\,g\,(z_C - z_V) \\
&= «e1_m» \times «e1_g» \times («e1_zc» - «e1_zv») \\
&\approx «e1_depp»\ \text{J}
\end{aligned}
$$""")], "Ex1 Q2 : étapes")
pareil(resultat(1, 2), T(r"""Avec l’origine au village, $E_{pp}(V) = 0$ et $E_{pp}(C) \approx «e1_depp»$ J. Les valeurs de l’énergie potentielle dépendent de l’origine, mais pas sa variation : $\Delta E_{pp} \approx «e1_depp»$ J dans les deux cas. Seule la variation a un sens physique."""), "Ex1 Q2 : résultat")
pareil(erreur(1, 2), T(r"""Soustraire dans le mauvais sens : $E_{pp}(V) - E_{pp}(C) \approx -«e1_depp»$ J. On retranche toujours la valeur de départ de la valeur d’arrivée : l’énergie potentielle augmente pendant la montée."""), "Ex1 Q2 : erreur fréquente")
pareil(etapes(1, 3), [T(r"""La cycliste va du village V au col C :
$$
\begin{aligned}
W_{VC}(\vec{P}) &= m\,g\,(z_V - z_C) \\
&= «e1_m» \times «e1_g» \times («e1_zv» - «e1_zc») \\
&\approx -«e1_depp»\ \text{J}
\end{aligned}
$$"""),
                      T(r"""Le poids est vertical, vers le bas, alors que la cycliste monte : il s’oppose à la montée, et son travail est négatif.""")], "Ex1 Q3 : étapes")
pareil(resultat(1, 3), T(r"""Le travail du poids pendant la montée vaut $W_{VC}(\vec{P}) \approx -«e1_depp»$ J : il est négatif, le poids est résistant. C’est bien l’opposé de $\Delta E_{pp}$."""), "Ex1 Q3 : résultat")
pareil(erreur(1, 3), T(r"""Oublier le signe : $W = +«e1_depp»$ J. Pendant une montée, l’arrivée est plus haute que le départ et le travail du poids est négatif ; il n’est positif, moteur, que dans une descente."""), "Ex1 Q3 : erreur fréquente")
pareil(etapes(1, 4), [T(r"""$\Delta E_m = \Delta E_c + \Delta E_{pp}$, avec $\Delta E_c = 0$, donc $\Delta E_m \approx «e1_depp»$ J. La cycliste doit fournir au moins cette énergie en pédalant ; elle en fournit davantage, car l’air et les frottements des pneus sur la route en dissipent une partie."""),
                      T(r"""La montée dure $«e1_h»$ h $«e1_mn»$ min, c’est-à-dire $«e1_mint»$ min : $\Delta t = «e1_mint» \times 60 = «e1_dt»$ s, et
$$
P = \dfrac{\Delta E_m}{\Delta t} = \dfrac{«e1_depp»}{6\,000} \approx «e1_p»\ \text{W}
$$""")], "Ex1 Q4 : étapes")
pareil(resultat(1, 4), T(r"""La cycliste a fourni au moins $«e1_depp»$ J, l’énergie potentielle gagnée. Sa puissance moyenne vaut au minimum $P \approx «e1_p»$ W, l’ordre de grandeur de ce que développe une cycliste entraînée sur une longue montée."""), "Ex1 Q4 : résultat")
pareil(erreur(1, 4), T(r"""Garder la durée en minutes : $\dfrac{«e1_depp»}{«e1_mint»} = «e1_err4»$ W, soixante fois trop. Dans $P = \dfrac{E}{\Delta t}$, l’énergie est en joules et la durée en secondes."""), "Ex1 Q4 : erreur fréquente")
pareil(contexte(2), T(r"""Une jongleuse lance verticalement vers le haut une balle de masse $m = «e2_m»$ g. La balle quitte sa main à $«e2_z0»$ m au-dessus du sol. Une vidéo du lancer, traitée par un logiciel de pointage, donne l’énergie cinétique, l’énergie potentielle de pesanteur et l’énergie mécanique de la balle pendant la première seconde du vol, l’origine de l’énergie potentielle étant prise au niveau du sol. Les trois courbes sont notées a, b et c.

[IMAGE_6]

Donnée : $g = «e2_g»$ N/kg."""), "Ex2 : énoncé")
pareil(posees(2), [T(r"""1. Associer chaque courbe à l’énergie qu’elle représente. Justifier."""),
                   T(r"""2. Les actions de l’air sur la balle sont-elles négligeables ? Déterminer la vitesse de la balle quand elle quitte la main."""),
                   T(r"""3. Déterminer l’altitude maximale atteinte par la balle."""),
                   T(r"""4. La jongleuse rattrape la balle plus bas qu’elle ne l’a lancée, à $«e2_zr»$ m du sol. Calculer la vitesse de la balle à cet instant.""")], "Ex2 : questions")
pareil(etapes(2, 1), [T(r"""La vitesse s’annule au sommet, vers $t = «e2_ts»$ s : la courbe c, qui descend jusqu’à $0$ puis remonte, représente $E_c$."""),
                      T(r"""L’altitude est maximale au sommet : la courbe b, qui passe par un maximum au même instant, représente $E_{pp}$. La courbe a est au-dessus des deux autres et vaut leur somme à chaque instant : c’est $E_m$.""")], "Ex2 Q1 : étapes")
pareil(resultat(2, 1), T(r"""La courbe a représente l’énergie mécanique $E_m$, la courbe b l’énergie potentielle de pesanteur $E_{pp}$ et la courbe c l’énergie cinétique $E_c$."""), "Ex2 Q1 : résultat")
pareil(erreur(2, 1), T(r"""Confondre $E_c$ et $E_{pp}$ parce que leurs courbes partent de valeurs proches : à $t = 0$, $E_c = «e2_ec0»$ J et $E_{pp} \approx «e2_epp0»$ J. C’est la forme de la courbe qui compte : $E_c$ s’annule au sommet, $E_{pp}$ y est maximale."""), "Ex2 Q1 : erreur fréquente")
pareil(etapes(2, 2), [T(r"""La courbe a est horizontale : $E_m \approx «e2_em»$ J pendant toute la seconde enregistrée. L’énergie mécanique se conserve, donc les actions de l’air sont négligeables."""),
                      T(r"""À $t = 0$, la courbe c donne $E_c = «e2_ec0»$ J, avec $m = «e2_mkg»$ kg :
$$
v_0 = \sqrt{\dfrac{2 \times «e2_ec0»}{«e2_mkg»}} = «e2_v0»\ \text{m/s}
$$""")], "Ex2 Q2 : étapes")
pareil(resultat(2, 2), T(r"""L’énergie mécanique reste égale à $«e2_em»$ J : les actions de l’air sur la balle sont négligeables. La balle quitte la main à $v_0 = «e2_v0»$ m/s."""), "Ex2 Q2 : résultat")
pareil(erreur(2, 2), T(r"""Garder la masse en grammes : $\sqrt{\dfrac{2 \times «e2_ec0»}{«e2_m»}} \approx «e2_err2»$ m/s, bien trop lent. Dans $E_c = \dfrac{1}{2}\,m\,v^2$, la masse est en kilogrammes : $m = «e2_mkg»$ kg."""), "Ex2 Q2 : erreur fréquente")
pareil(etapes(2, 3), [T(r"""L’énergie potentielle y est égale à l’énergie mécanique, $E_m \approx «e2_em»$ J : c’est le maximum de la courbe b."""),
                      T(r"""$$
z_{\max} = \dfrac{E_m}{m\,g} = \dfrac{«e2_em»}{0{,}120 \times «e2_g»} \approx «e2_zmax»\ \text{m}
$$""")], "Ex2 Q3 : étapes")
pareil(resultat(2, 3), T(r"""La balle monte jusqu’à $z_{\max} \approx «e2_zmax»$ m au-dessus du sol, soit environ $«e2_mont»$ m au-dessus de la main."""), "Ex2 Q3 : résultat")
pareil(erreur(2, 3), T(r"""Utiliser l’énergie cinétique du lancer au lieu de l’énergie mécanique : $\dfrac{«e2_ec0»}{0{,}120 \times «e2_g»} \approx «e2_mont»$ m. C’est la montée de la balle au-dessus de la main ; son altitude au-dessus du sol vaut environ $«e2_z0» + «e2_mont» = «e2_zmax»$ m."""), "Ex2 Q3 : erreur fréquente")
pareil(etapes(2, 4), [T(r"""$E_{pp} = «e2_mkg» \times «e2_g» \times «e2_zr» \approx «e2_eppr»$ J, donc $E_c = «e2_em» - «e2_eppr» = «e2_ecr»$ J."""),
                      T(r"""$$
v = \sqrt{\dfrac{2 \times «e2_ecr»}{«e2_mkg»}} \approx «e2_vr»\ \text{m/s}
$$""")], "Ex2 Q4 : étapes")
pareil(resultat(2, 4), T(r"""La jongleuse rattrape la balle à $v \approx «e2_vr»$ m/s, un peu plus vite qu’elle ne l’a lancée : la balle est descendue $«e2_dz»$ m plus bas que la main."""), "Ex2 Q4 : résultat")
pareil(erreur(2, 4), T(r"""Croire que la balle revient toujours à sa vitesse de lancer, $«e2_v0»$ m/s : c’est vrai quand elle repasse à $«e2_z0»$ m, l’altitude de la main. Plus bas, elle a perdu encore $«e2_mkg» \times «e2_g» \times «e2_dz» \approx «e2_err4»$ J d’énergie potentielle, gagnés en énergie cinétique."""), "Ex2 Q4 : erreur fréquente")
pareil(contexte(3), T(r"""Dans une station de sports d’hiver, une piste de neige damée est réservée à la descente en bouée. Un enfant, assis dans une grosse bouée, part sans vitesse du haut de la piste, au point A. La pente, longue de $«e3_l»$ m, le conduit au point B, $«e3_h»$ m plus bas. La piste devient alors horizontale : sur cette zone de freinage, couverte d’un tapis, la bouée s’arrête au point C, à $«e3_bc»$ m de B. Un radar mesure la vitesse en B : $v_B = «e3_vb»$ m/s. L’enfant et sa bouée ont une masse totale $m = «e3_m»$ kg.

[IMAGE_11]

Données : $g = «e3_g»$ N/kg ; l’origine de l’énergie potentielle de pesanteur est prise au niveau de B et C."""), "Ex3 : énoncé")
pareil(posees(3), [T(r"""1. Calculer l’énergie mécanique de l’enfant et de sa bouée en A."""),
                   T(r"""2. Si les frottements étaient négligeables, quelle serait la vitesse en B ? La comparer à la vitesse mesurée."""),
                   T(r"""3. Calculer l’énergie mécanique en B, puis l’énergie dissipée par les frottements entre A et B."""),
                   T(r"""4. Sur la zone de freinage, on modélise les frottements par une force constante, opposée au mouvement, de valeur $f$. Calculer $f$.""")], "Ex3 : questions")
pareil(etapes(3, 1), [T(r"""$E_c(A) = 0$, et l’énergie potentielle vaut :
$$
\begin{aligned}
E_{pp}(A) &= «e3_m» \times «e3_g» \times «e3_h» \\
&\approx «e3_ema»\ \text{J}
\end{aligned}
$$"""),
                      T(r"""$E_m(A) = E_c(A) + E_{pp}(A)$, avec $E_c(A) = 0$, donc $E_m(A) \approx «e3_ema»$ J.""")], "Ex3 Q1 : étapes")
pareil(resultat(3, 1), T(r"""En A, l’énergie mécanique vaut $E_m(A) \approx «e3_ema»$ J, entièrement sous forme d’énergie potentielle."""), "Ex3 Q1 : résultat")
pareil(erreur(3, 1), T(r"""Prendre la longueur de la pente pour l’altitude : $«e3_m» \times «e3_g» \times «e3_l» \approx «e3_err1»$ J, cinq fois trop. Dans $E_{pp} = m\,g\,z$, $z$ est une hauteur mesurée à la verticale."""), "Ex3 Q1 : erreur fréquente")
pareil(etapes(3, 2), [T(r"""$\dfrac{1}{2}\,m\,v_B^2 = m\,g\,h$, avec $h = «e3_h»$ m : la masse se simplifie, et $v_B = \sqrt{2\,g\,h}$."""),
                      T(r"""$$
v_B = \sqrt{2 \times «e3_g» \times «e3_h»} \approx «e3_vth»\ \text{m/s}
$$""")], "Ex3 Q2 : étapes")
pareil(resultat(3, 2), T(r"""Sans frottements, la bouée arriverait en B à $«e3_vth»$ m/s, soit environ $«e3_kmh»$ km/h. Le radar mesure $«e3_vb»$ m/s : les frottements ne sont pas négligeables."""), "Ex3 Q2 : résultat")
pareil(erreur(3, 2), T(r"""Oublier la racine carrée : $2 \times «e3_g» \times «e3_h» \approx «e3_v2»$, c’est le carré de la vitesse, en m²/s², pas la vitesse."""), "Ex3 Q2 : erreur fréquente")
pareil(etapes(3, 3), [T(r"""$$
\begin{aligned}
E_m(B) &= \dfrac{1}{2} \times «e3_m» \times «e3_vb»^2 \\
&= «e3_emb»\ \text{J}
\end{aligned}
$$"""),
                      T(r"""$$
\begin{aligned}
E_m(A) - E_m(B) &\approx «e3_ema» \\
&\quad - «e3_emb» \\
&= «e3_diss»\ \text{J}
\end{aligned}
$$
C’est environ les deux tiers de l’énergie de départ : $\dfrac{3{,}09}{4{,}71} \approx «e3_rat»$.""")], "Ex3 Q3 : étapes")
pareil(resultat(3, 3), T(r"""En B, $E_m(B) = «e3_emb»$ J. Entre A et B, les frottements de la neige et de l’air ont dissipé environ $«e3_diss»$ J, surtout en chaleur : l’énergie mécanique a diminué."""), "Ex3 Q3 : résultat")
pareil(erreur(3, 3), T(r"""Prendre l’énergie qui reste en B pour l’énergie dissipée : $E_m(B) = «e3_emb»$ J. L’énergie dissipée est celle qui manque, $E_m(A) - E_m(B)$."""), "Ex3 Q3 : erreur fréquente")
pareil(etapes(3, 4), [T(r"""La bouée s’arrête en C : $E_m(C) = 0$, donc $\Delta E_m = 0 - «e3_emb» = -«e3_emb»$ J."""),
                      T(r"""$$
f = \dfrac{-\Delta E_m}{BC} = \dfrac{«e3_emb»}{«e3_bc»} = «e3_f»\ \text{N}
$$""")], "Ex3 Q4 : étapes")
pareil(resultat(3, 4), T(r"""La force de frottement exercée par le tapis vaut $f = «e3_f»$ N : sur $«e3_bc»$ m, elle dissipe les $«e3_emb»$ J d’énergie cinétique qui restaient à la bouée en B."""), "Ex3 Q4 : résultat")
pareil(erreur(3, 4), T(r"""Diviser l’énergie mécanique du départ par la longueur du tapis : $\dfrac{«e3_ema»}{«e3_bc»} \approx «e3_err4»$ N. Sur le tapis, la bouée ne perd que l’énergie qui lui restait en B."""), "Ex3 Q4 : erreur fréquente")
pareil(contexte(4), T(r"""**Document 1 : le trébuchet**

Dans un château, des passionnés ont reconstruit un trébuchet, une machine de siège du Moyen Âge. Un long bras de bois pivote autour d’un axe horizontal. À son extrémité courte est suspendu le contrepoids, une caisse remplie de pierres de masse $m_c = «e4_mc»$ t. À son extrémité longue, une fronde porte le boulet, une pierre de masse $m = «e4_m»$ kg, posée au sol avant le tir. Quand on libère le bras, le contrepoids tombe : son centre de gravité descend de $h_c = «e4_hc»$ m. Le bras bascule et la fronde lâche le boulet au point L.

[IMAGE_16]

**Document 2 : le vol du boulet**

Une vidéo du tir montre que le boulet quitte la fronde au point L, à $z_L = «e4_zl»$ m au-dessus du sol, avec une vitesse $v_L = «e4_vl»$ m/s dirigée à $«e4_ang»°$ au-dessus de l’horizontale. Il passe au sommet S de sa trajectoire, puis touche le sol au point I.

[IMAGE_17]

Données : $g = «e4_g»$ N/kg ; l’origine de l’énergie potentielle de pesanteur est prise au niveau du sol. Le rendement du trébuchet est le quotient de l’énergie mécanique gagnée par le boulet, entre le début du tir et le lâcher, par l’énergie cédée par le contrepoids. Pendant le vol, on néglige les actions de l’air sur le boulet ; au sommet S, la vitesse du boulet est horizontale et vaut $v_S = v_L \times \cos «e4_ang»°$."""), "Ex4 : énoncé")
pareil(posees(4), [T(r"""1. Calculer l’énergie cédée par le contrepoids pendant sa chute."""),
                   T(r"""2. Calculer l’énergie mécanique du boulet au point L, puis le rendement du trébuchet. Que devient le reste de l’énergie ?"""),
                   T(r"""3. Calculer l’altitude du sommet S de la trajectoire."""),
                   T(r"""4. Calculer la vitesse du boulet quand il touche le sol en I. Pourquoi est-elle supérieure à $v_L$ ?""")], "Ex4 : questions")
pareil(etapes(4, 1), [T(r"""$m_c = «e4_mc»$ t $= «e4_mckg»$ kg."""),
                      T(r"""$$
\begin{aligned}
m_c\,g\,h_c &= «e4_mckg» \times «e4_g» \\
&\quad \times «e4_hc» \\
&\approx «e4_cede»\ \text{J}
\end{aligned}
$$""")], "Ex4 Q1 : étapes")
pareil(resultat(4, 1), T(r"""En descendant de $«e4_hc»$ m, le contrepoids cède $«e4_cede»$ J : c’est l’énergie dont dispose le trébuchet pour lancer le boulet."""), "Ex4 Q1 : résultat")
pareil(erreur(4, 1), T(r"""Garder la masse en tonnes : $«e4_mc» \times «e4_g» \times «e4_hc» \approx «e4_err1»$ J, mille fois trop peu. Dans $E_{pp} = m\,g\,z$, la masse est en kilogrammes."""), "Ex4 Q1 : erreur fréquente")
pareil(etapes(4, 2), [T(r"""$$
\begin{aligned}
E_c(L) &= \dfrac{1}{2} \times «e4_m» \times «e4_vl»^2 \\
&= «e4_ecl»\ \text{J} \\
E_{pp}(L) &= «e4_m» \times «e4_g» \times «e4_zl» \\
&\approx «e4_eppl»\ \text{J} \\
E_m(L) &\approx «e4_ecl» + «e4_eppl» \\
&= «e4_eml»\ \text{J}
\end{aligned}
$$"""),
                      T(r"""$$
\eta = \dfrac{18\,354}{«e4_cede»} \approx «e4_eta»
$$""")], "Ex4 Q2 : étapes")
pareil(resultat(4, 2), T(r"""Au lâcher, $E_m(L) \approx «e4_emls»$ J, et le rendement vaut environ $«e4_etap»$ %. Le reste de l’énergie cédée par le contrepoids, environ $«e4_reste»$ J, n’est pas transmis au boulet : il reste dans le mouvement du bras et du contrepoids, qui oscillent encore après le tir, et une partie est dissipée par les frottements de l’axe."""), "Ex4 Q2 : résultat")
pareil(erreur(4, 2), T(r"""Oublier l’énergie potentielle gagnée par le boulet : $\dfrac{16\,000}{«e4_cede»} \approx «e4_err2»$, soit $«e4_err2p»$ % au lieu de $«e4_etap»$ %. Le boulet a aussi été soulevé de $«e4_zl»$ m."""), "Ex4 Q2 : erreur fréquente")
pareil(etapes(4, 3), [T(r"""Au sommet, $v_S = «e4_vl» \times \cos «e4_ang»° \approx «e4_vs»$ m/s mais, pour ne pas arrondir trop tôt, on garde $v_S^2 = «e4_vs2»$ m²/s² :
$$
E_c(S) = \dfrac{1}{2} \times «e4_m» \times «e4_vs2» = «e4_ecs»\ \text{J}
$$"""),
                      T(r"""$$
\begin{aligned}
E_{pp}(S) &= E_m(L) - E_c(S) \\
&\approx «e4_eml» - «e4_ecs» = «e4_epps»\ \text{J} \\
z_S &= \dfrac{10\,354}{20{,}0 \times «e4_g»} \approx «e4_zs»\ \text{m}
\end{aligned}
$$""")], "Ex4 Q3 : étapes")
pareil(resultat(4, 3), T(r"""Le sommet S de la trajectoire est à $z_S \approx «e4_zs»$ m au-dessus du sol. Le boulet y garde une énergie cinétique de $«e4_ecs»$ J."""), "Ex4 Q3 : résultat")
pareil(erreur(4, 3), T(r"""Croire que la vitesse est nulle au sommet : toute l’énergie deviendrait potentielle, et $z = \dfrac{18\,354}{20{,}0 \times «e4_g»} \approx «e4_err3»$ m. Seul un objet lancé verticalement s’arrête au sommet ; ici, le boulet garde sa vitesse horizontale."""), "Ex4 Q3 : erreur fréquente")
pareil(etapes(4, 4), [T(r"""$$
v_I = \sqrt{\dfrac{2 \times «e4_eml»}{«e4_m»}} \approx «e4_vi»\ \text{m/s}
$$"""),
                      T(r"""Entre L et I, le boulet descend de $«e4_zl»$ m : son énergie potentielle diminue de $«e4_eppl»$ J, et son énergie cinétique augmente d’autant, de $«e4_ecl»$ J à $«e4_eml»$ J.""")], "Ex4 Q4 : étapes")
pareil(resultat(4, 4), T(r"""Le boulet touche le sol à $v_I \approx «e4_vi»$ m/s, plus vite qu’au lâcher : le sol est $«e4_zl»$ m plus bas que le point L, et l’énergie potentielle perdue s’ajoute à l’énergie cinétique."""), "Ex4 Q4 : résultat")
pareil(erreur(4, 4), T(r"""Croire que le boulet retombe à sa vitesse de lâcher, $«e4_vl»$ m/s : ce serait le cas s’il retombait à l’altitude de L, $z_L = «e4_zl»$ m. Au sol, $z = 0$ et $E_c = E_m(L) \approx «e4_eml»$ J."""), "Ex4 Q4 : erreur fréquente")
# ---------------------------------------------------------------- Méthodes, titres et questions : figés
METHODES = [
    'L’énergie potentielle de pesanteur vaut $E_{pp} = m\\,g\\,z$, où $z$ est l’altitude au-dessus de l’origine choisie, en mètres. Avec l’origine au niveau de la mer, $z$ est l’altitude donnée par la carte.',
    'On mesure maintenant les altitudes à partir du village. Une variation se calcule toujours en retranchant la valeur de départ de la valeur d’arrivée : $\\Delta E_{pp} = E_{pp}(C) - E_{pp}(V)$.',
    'Le travail du poids entre deux points ne dépend que de leurs altitudes : $W_{AB}(\\vec{P}) = m\\,g\\,(z_A - z_B)$. C’est l’opposé de la variation d’énergie potentielle.',
    'L’énergie mécanique est la somme $E_m = E_c + E_{pp}$. La vitesse est la même au village et au col : l’énergie cinétique ne varie pas, et la variation d’énergie mécanique se réduit à celle de l’énergie potentielle. La puissance moyenne vaut $P = \\dfrac{E}{\\Delta t}$, avec la durée en secondes.',
    'On part du mouvement : la balle monte en ralentissant, s’arrête un instant au sommet, puis redescend en accélérant. Son énergie cinétique $E_c = \\dfrac{1}{2}\\,m\\,v^2$ suit sa vitesse, son énergie potentielle $E_{pp} = m\\,g\\,z$ suit son altitude, et l’énergie mécanique est leur somme.',
    'Si les actions de l’air sont négligeables, seul le poids travaille et l’énergie mécanique se conserve. On lit ensuite l’énergie cinétique à $t = 0$, puis on isole $v$ dans $E_c = \\dfrac{1}{2}\\,m\\,v^2$ : $v = \\sqrt{\\dfrac{2\\,E_c}{m}}$.',
    'La balle est lancée verticalement : au sommet de sa trajectoire, sa vitesse est nulle, donc $E_c = 0$. Toute l’énergie mécanique est alors potentielle : $E_m = m\\,g\\,z_{\\max}$.',
    'L’énergie mécanique se conserve encore après la fin de l’enregistrement. À l’altitude $z = 0{,}80$ m, l’énergie cinétique vaut $E_c = E_m - m\\,g\\,z$ ; on en déduit $v = \\sqrt{\\dfrac{2\\,E_c}{m}}$.',
    'L’énergie mécanique est la somme $E_m = E_c + E_{pp}$. En A, l’enfant part sans vitesse, donc $E_c(A) = 0$. L’altitude de A au-dessus de l’origine, le niveau de B, vaut $12{,}0$ m : c’est la hauteur verticale, pas la longueur de la pente.',
    'Sans frottements, seul le poids travaille, car la réaction de la piste est perpendiculaire au mouvement : l’énergie mécanique se conserve, $E_m(B) = E_m(A)$. En B, à l’altitude de l’origine, toute l’énergie est cinétique.',
    'En B, l’altitude est nulle : $E_m(B) = E_c(B) = \\dfrac{1}{2}\\,m\\,v_B^2$, avec la vitesse mesurée. L’énergie dissipée par les frottements est l’énergie mécanique perdue entre A et B : $E_m(A) - E_m(B)$.',
    'Sur la zone horizontale, l’énergie potentielle ne change pas, et le poids et la réaction du tapis ne travaillent pas. La variation d’énergie mécanique est égale au travail de la force de frottement : $\\Delta E_m = W_{BC}(\\vec{f}) = -f \\times BC$, car la force est opposée au déplacement.',
    'En descendant, le contrepoids perd de l’énergie potentielle : l’énergie qu’il cède est la diminution de son énergie potentielle, $m_c\\,g\\,h_c$, avec la masse en kilogrammes.',
    'Avant le tir, le boulet est immobile au sol : son énergie mécanique est nulle. Au lâcher, il a une énergie cinétique $\\dfrac{1}{2}\\,m\\,v_L^2$ et une énergie potentielle $m\\,g\\,z_L$. L’énergie mécanique gagnée est leur somme, et le rendement vaut $\\eta = \\dfrac{E_m(L)}{m_c\\,g\\,h_c}$.',
    'Pendant le vol, seul le poids travaille : l’énergie mécanique se conserve, $E_m(S) = E_m(L)$. Au sommet, la vitesse n’est pas nulle : elle est horizontale et vaut $v_S = v_L \\times \\cos 45°$.',
    'L’énergie mécanique se conserve jusqu’au sol : $E_m(I) = E_m(L)$. En I, l’altitude est nulle, donc toute l’énergie mécanique est cinétique : $\\dfrac{1}{2}\\,m\\,v_I^2 = E_m(L)$.',
]
TITRES_ETAPES = [
    'Au village',
    'Au col',
    'Les nouvelles valeurs',
    'Les deux variations',
    'Le calcul',
    'Le signe',
    'L’énergie minimale',
    'La puissance',
    'L’énergie cinétique',
    'Les deux autres courbes',
    'L’énergie mécanique',
    'La vitesse de lancer',
    'Au sommet',
    'L’altitude',
    'L’énergie cinétique',
    'La vitesse',
    'Les deux énergies',
    'La somme',
    'La conservation',
    'Le calcul',
    'L’énergie mécanique en B',
    'L’énergie dissipée',
    'La variation d’énergie mécanique',
    'La force',
    'La masse en kilogrammes',
    'Le calcul',
    'L’énergie mécanique en L',
    'Le rendement',
    'L’énergie cinétique au sommet',
    'L’altitude du sommet',
    'La vitesse',
    'La comparaison',
]
QUESTIONS_POSEES = [
    '1. Calculer l’énergie potentielle de pesanteur de la cycliste et de son vélo au village, puis au col, en prenant l’origine de l’énergie potentielle au niveau de la mer.',
    '2. Reprendre ces calculs en prenant l’origine au village. Calculer, avec chacune des deux origines, la variation d’énergie potentielle entre le village et le col. Conclure.',
    '3. Calculer le travail du poids pendant la montée. Est-il moteur ou résistant ?',
    '4. Quelle énergie la cycliste a-t-elle fournie, au minimum, pour monter ? En déduire la puissance moyenne minimale qu’elle a développée.',
    '1. Associer chaque courbe à l’énergie qu’elle représente. Justifier.',
    '2. Les actions de l’air sur la balle sont-elles négligeables ? Déterminer la vitesse de la balle quand elle quitte la main.',
    '3. Déterminer l’altitude maximale atteinte par la balle.',
    '4. La jongleuse rattrape la balle plus bas qu’elle ne l’a lancée, à $0{,}80$ m du sol. Calculer la vitesse de la balle à cet instant.',
    '1. Calculer l’énergie mécanique de l’enfant et de sa bouée en A.',
    '2. Si les frottements étaient négligeables, quelle serait la vitesse en B ? La comparer à la vitesse mesurée.',
    '3. Calculer l’énergie mécanique en B, puis l’énergie dissipée par les frottements entre A et B.',
    '4. Sur la zone de freinage, on modélise les frottements par une force constante, opposée au mouvement, de valeur $f$. Calculer $f$.',
    '1. Calculer l’énergie cédée par le contrepoids pendant sa chute.',
    '2. Calculer l’énergie mécanique du boulet au point L, puis le rendement du trébuchet. Que devient le reste de l’énergie ?',
    '3. Calculer l’altitude du sommet S de la trajectoire.',
    '4. Calculer la vitesse du boulet quand il touche le sol en I. Pourquoi est-elle supérieure à $v_L$ ?',
]
TITRES_QUESTIONS = [
    'Avec l’origine au niveau de la mer',
    'Avec l’origine au village',
    'Le travail du poids',
    'L’énergie fournie et la puissance',
    'Les trois courbes',
    'Les actions de l’air et la vitesse de lancer',
    'L’altitude maximale',
    'La balle rattrapée plus bas',
    'L’énergie mécanique au départ',
    'La vitesse en B sans frottements',
    'L’énergie dissipée dans la pente',
    'Le freinage sur le tapis',
    'L’énergie cédée par le contrepoids',
    'Le rendement du trébuchet',
    'L’altitude du sommet',
    'La vitesse au sol',
]
ok(re.findall(r"^::: methode\n(.*?)\n:::", CORPS, re.S | re.M) == METHODES, "méthodes ≠ attendues")
ok(re.findall(r"^::: etape (.*)$", CORPS, re.M) == TITRES_ETAPES, "titres des étapes ≠ attendus")
ok(re.findall(r"^(\d+\. .*)$", CORPS, re.M) == QUESTIONS_POSEES, "questions posées ≠ attendues")
ok(re.findall(r"^#### Question \d+ : (.*)$", CORPS, re.M) == TITRES_QUESTIONS, "titres des questions corrigées ≠ attendus")
ok(len(METHODES) == len(QUESTIONS_POSEES) == 16 and len(TITRES_ETAPES) >= 32, "16 méthodes, au moins 32 étapes, 16 questions")
# les méthodes citent les bonnes lois
for i_, morceau in ((0, "$E_{pp} = m\\,g\\,z$"), (0, "Avec l’origine au niveau de la mer, $z$ est l’altitude donnée par la carte"),
                    (1, "$\\Delta E_{pp} = E_{pp}(C) - E_{pp}(V)$"), (2, "$W_{AB}(\\vec{P}) = m\\,g\\,(z_A - z_B)$"),
                    (2, "C’est l’opposé de la variation d’énergie potentielle"), (3, "l’énergie cinétique ne varie pas"), (3, "$P = \\dfrac{E}{\\Delta t}$"),
                    (4, "Son énergie cinétique $E_c = \\dfrac{1}{2}\\,m\\,v^2$ suit sa vitesse"), (5, "seul le poids travaille et l’énergie mécanique se conserve"),
                    (5, "$v = \\sqrt{\\dfrac{2\\,E_c}{m}}$"), (6, "$E_m = m\\,g\\,z_{\\max}$"), (7, "$E_c = E_m - m\\,g\\,z$"),
                    (8, "c’est la hauteur verticale, pas la longueur de la pente"), (9, "car la réaction de la piste est perpendiculaire au mouvement"),
                    (9, "$E_m(B) = E_m(A)$"), (10, "$E_m(A) - E_m(B)$"), (11, "$\\Delta E_m = W_{BC}(\\vec{f}) = -f \\times BC$"), (12, "$m_c\\,g\\,h_c$"),
                    (13, "$\\eta = \\dfrac{E_m(L)}{m_c\\,g\\,h_c}$"), (14, "$E_m(S) = E_m(L)$"), (14, "$v_S = v_L \\times \\cos 45°$"),
                    (15, "$\\dfrac{1}{2}\\,m\\,v_I^2 = E_m(L)$")):
    ok(morceau in (METHODES[i_] if len(METHODES) > i_ else ""), f"méthode {i_ + 1} : « {morceau[:40]} »")
ok(TITRES_ETAPES[:2] == ["Au village", "Au col"] and TITRES_ETAPES.count("La vitesse") == 2 and "La masse en kilogrammes" in TITRES_ETAPES,
   "titres des étapes")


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


CONVERSIONS = [(0, None), (1, None), (2, None), (100, None), (60, None), (F(36, 10), None), (G_, "Nparkg"), (G_, None)]
NOMBRES = {
    1: deux((ZV1, "m"), (ZC1, "m"), (M1, "kg"), (H1, "h"), (MN1, "min"), (H1 * 60 + MN1, "min"), (DT1, "s"), (arr_sci(EPPV1, 2), "J"),
            (arr_sci(EPPC1, 2), "J"), (DZ1, "m"), (arr_sci(DEPP1, 2), "J"), (-arr_sci(DEPP1, 2), "J"), (arr(P1, 0), "W"), (arr_sci(ERR11, 2), "J"),
            (arr_sci(ERR14, 2), "W"))
       + nus(ZC1 / 1000),
    2: deux((M2, "kg"), (M2 * 1000, "g"), (Z02, "m"), (ZR2, "m"), (arr(TS2, 1), "s"), (EC02, "J"), (arr(EPP02, 1), "J"), (LU2, "J"), (V02, "mpars"),
            (arr(ERR22, 2), "mpars"), (arr(ZMAX2, 1), "m"), (arr(MONT2, 1), "m"), (arr(EPPR2, 2), "J"), (ECR2, "J"), (arr(VR2, 1), "mpars"),
            (Z02 - ZR2, "m"), (arr(ERR24, 2), "J")),
    3: deux((L3, "m"), (H3, "m"), (BC3, "m"), (VB3, "mpars"), (M3, "kg"), (arr_sci(EMA3, 2), "J"), (arr_sci(ERR31, 2), "J"), (arr(VTH3, 1), "mpars"),
            (arr(KMH3, 0), "kmparh"), (EMB3, "J"), (-EMB3, "J"), (arr_sci(DISS3, 2), "J"), (F3, "N"), (arr_sci(ERR34, 1), "N"))
       + nus(arr(2 * G_ * H3, 0), F(309, 100), F(471, 100), arr(RAT3, 2)),
    4: deux((MC4 / 1000, "t"), (MC4, "kg"), (M4, "kg"), (HC4, "m"), (ZL4, "m"), (VL4, "mpars"), (ANG4, "deg"), (arr_sci(CEDE4, 2), "J"),
            (arr(ERR41, 1), "J"), (ECL4, "J"), (arr(EPPL4, 0), "J"), (EML4, "J"), (arr_sci(EML4, 2), "J"), (arr_sci(RESTE4, 1), "J"), (arr(VS4, 1), "mpars"),
            (VS24, "m2pars2"), (ECS4, "J"), (EPPS4, "J"), (arr(ZS4, 1), "m"), (arr(ERR43, 1), "m"), (arr(VI4, 1), "mpars"))
       + nus(arr(ETA4, 2), arr(ETA4, 2) * 100, arr(ERR42, 2), arr(ERR42, 2) * 100),
}


def inventaire(zone, liste, ou):
    si_ok, nus_ok = permis(liste + CONVERSIONS)
    zone = re.sub(r"^\*[^*\n]+\*$", " ", zone, flags=re.M)                        # ligne de thème (relue plus loin)
    zone = re.sub(r"^(?:\d+\. |#### Question \d+ :)", " ", zone, flags=re.M)     # numéros des questions (relus plus loin)
    zone = re.sub(r"\[IMAGE_\d+\]|\{Lycée\}|\*\*Document \d|document \d|Document \d", " ", zone)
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


LUS_MIN = {1: 64, 2: 68, 3: 64, 4: 88}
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
LIENS = ("Les [exercices corrigés sur l’énergie cinétique](/ressources-gratuites/exercices-corriges-physique-chimie/energie-cinetique-3e/) reprennent "
         "la formule $E_c = \\dfrac{1}{2}\\,m\\,v^2$ au collège, les [formules de mécanique](/ressources-gratuites/physique-chimie/formules-de-mecanique/) "
         "rappellent le poids $P = m\\,g$, et les [exercices corrigés sur la deuxième loi de Newton]"
         "(/ressources-gratuites/exercices-corriges-physique-chimie/deuxieme-loi-de-newton-terminale/) reprennent l’énergie mécanique en "
         "Terminale, à partir d’un pointage vidéo.")
ok(LIENS in CORPS, "paragraphe des liens : texte des liens")
ok(not re.findall(r"\b(Seconde|2de|Première|1re|Terminale|\de)\b", CORPS.replace(LIENS, "")), "classes citées dans la page")
# ce que les liens annoncent : E_c au collège, le poids P = m g, l'énergie mécanique et un pointage vidéo en Terminale
PAGE_ = lambda s_: (FRONT / "contenu" / s_ / "formulaire.md").read_text(encoding="utf-8")     # noqa: E731
EC_, FM_, DN_ = (PAGE_("exercices-corriges-physique-chimie/energie-cinetique-3e"), PAGE_("physique-chimie/formules-de-mecanique"),
                 PAGE_("exercices-corriges-physique-chimie/deuxieme-loi-de-newton-terminale"))
ok("$E_c = \\dfrac{1}{2} \\times m \\times v^2$" in EC_ and '"theme": "3e ·' in EC_ and "$$P = m \\times g$$" in FM_
   and "avec un pointage vidéo et l’énergie mécanique" in DN_ and "l’énergie mécanique" in DN_ and '"theme": "Terminale ·' in DN_, "liens : contenu des pages liées")
# physique : ce que disent les corrigés
for morceau, ou_ in (("Seule la variation a un sens physique", CO[1]), ("il s’oppose à la montée, et son travail est négatif", CO[1]),
                     ("elle en fournit davantage, car l’air et les frottements des pneus sur la route en dissipent une partie", CO[1]),
                     ("La courbe a est horizontale", CO[2]), ("L’énergie mécanique se conserve, donc les actions de l’air sont négligeables", CO[2]),
                     ("au sommet de sa trajectoire, sa vitesse est nulle", CO[2]), ("un peu plus vite qu’elle ne l’a lancée", CO[2]),
                     ("les frottements ne sont pas négligeables", CO[3]), ("le poids et la réaction du tapis ne travaillent pas", CO[3]),
                     ("car la force est opposée au déplacement", CO[3]),
                     ("Avant le tir, le boulet est immobile au sol : son énergie mécanique est nulle", CO[4]),
                     ("Au sommet, la vitesse n’est pas nulle : elle est horizontale", CO[4]), ("Seul un objet lancé verticalement s’arrête au sommet", CO[4]),
                     ("l’énergie potentielle perdue s’ajoute à l’énergie cinétique", CO[4])):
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
    'montee-du-col-du-tourmalet': ['$0$', '$500$', '$1\\,000$', '$1\\,500$', '$2\\,000$', '$2\\,500$', 'altitude (m)', 'V', 'C', 'village, $715$ m',
                                   'col du Tourmalet, $2\\,115$ m', 'niveau de la mer', 'dessin sans échelle horizontale'],
    'energie-potentielle-au-village-et-au-col': ['$0$', '$500$', '$1\\,000$', '$1\\,500$', '$2\\,000$', '$2\\,500$', 'altitude (m)', 'V', 'C',
                                                 'village, $715$ m', 'col du Tourmalet, $2\\,115$ m', '$E_{pp}(V) \\approx 5{,}26 \\times 10^{5}$ J',
                                                 '$E_{pp}(C) \\approx 1{,}56 \\times 10^{6}$ J', 'origine : niveau de la mer, $E_{pp} = 0$'],
    'deux-origines-une-meme-variation': ['$0$', '$500$', '$1\\,000$', '$1\\,500$', '$2\\,000$', '$2\\,500$', '$0$', '$500$', '$1\\,000$',
                                         'altitude (m)\\\\depuis la mer', 'altitude (m)\\\\depuis le village', 'V', 'C', '$1\\,400$ m',
                                         'origine : la mer', 'origine : le village', '$E_{pp}(V)$', '$\\approx 5{,}26 \\times 10^{5}$ J', '$0$',
                                         '$E_{pp}(C)$', '$\\approx 1{,}56 \\times 10^{6}$ J', '$\\approx 1{,}03 \\times 10^{6}$ J',
                                         '$\\Delta E_{pp}$', '$\\approx 1{,}03 \\times 10^{6}$ J', '$\\approx 1{,}03 \\times 10^{6}$ J'],
    'travail-du-poids-pendant-la-montee': ['V', 'C', 'déplacement de V vers C', '$\\vec{P}$, appliqué en $G$', 'angle supérieur à $90°$',
                                           '$W_{VC}(\\vec{P}) = m\\,g\\,(z_V - z_C) \\approx -1{,}03 \\times 10^{6}$ J : travail résistant'],
    'energie-fournie-et-puissance': ['au village', 'au col', '$E_{pp} = 0$', '$E_{pp} \\approx 1{,}03 \\times 10^{6}$ J',
                                     'origine de l’énergie potentielle au village', 'même vitesse au départ et à l’arrivée : $\\Delta E_c = 0$',
                                     'énergie à fournir : au moins $1{,}03 \\times 10^{6}$ J en $6\\,000$ s',
                                     '$P \\geq \\dfrac{1{,}03 \\times 10^{6}}{6\\,000} \\approx 172$ W'],
    'courbes-d-energie-de-la-balle': ['$0$', '$0{,}2$', '$0{,}4$', '$0{,}6$', '$0{,}8$', '$1{,}0$', '$0$', '$0{,}5$', '$1{,}0$', '$1{,}5$',
                                      '$2{,}0$', '$2{,}5$', '$3{,}0$', '$t$ (s)', 'énergie (J)', 'a', 'b', 'c'],
    'identification-des-trois-courbes': ['$0$', '$0{,}2$', '$0{,}4$', '$0{,}6$', '$0{,}8$', '$1{,}0$', '$0$', '$0{,}5$', '$1{,}0$', '$1{,}5$',
                                         '$2{,}0$', '$2{,}5$', '$3{,}0$', '$t$ (s)', 'énergie (J)', 'a', 'b', 'c', 'sommet : $E_c = 0$',
                                         'a : $E_m$, la somme des deux autres', 'b : $E_{pp}$, maximale au sommet', 'c : $E_c$, nulle au sommet'],
    'vitesse-de-lancer-de-la-balle': ['$0$', '$0{,}2$', '$0{,}4$', '$0{,}6$', '$0{,}8$', '$1{,}0$', '$0$', '$0{,}5$', '$1{,}0$', '$1{,}5$',
                                      '$2{,}0$', '$2{,}5$', '$3{,}0$', '$t$ (s)', 'énergie (J)', '$E_m \\approx 2{,}7$ J',
                                      'lecture à $t = 0$ : $E_c(0) = 1{,}5$ J ; $E_m$ reste constante',
                                      '$v_0 = \\sqrt{\\dfrac{2\\,E_c(0)}{m}} = \\sqrt{\\dfrac{2 \\times 1{,}5}{0{,}120}} = 5{,}0$ m/s'],
    'altitude-maximale-de-la-balle': ['$0$', '$0{,}5$', '$1{,}0$', '$1{,}5$', '$2{,}0$', '$2{,}5$', '$z$ (m)', 'main, à $1{,}00$ m',
                                      'sommet : $z_{\\max} \\approx 2{,}3$ m', '$E_c = 0$ et $E_{pp} = E_m \\approx 2{,}7$ J'],
    'balle-rattrapee-plus-bas': ['$0$', '$0{,}5$', '$1{,}0$', '$1{,}5$', '$2{,}0$', '$2{,}5$', '$z$ (m)', '$\\vec{v}$ : $v \\approx 5{,}4$ m/s',
                                 'rattrapée à $0{,}80$ m', '$E_c = 1{,}76$ J', '$E_{pp} \\approx 0{,}94$ J', '$E_m \\approx 2{,}7$ J',
                                 'à $0{,}80$ m'],
    'piste-de-la-descente-en-bouee': ['A', 'B', 'C', '$12{,}0$ m', 'pente : $60{,}0$ m', '$20{,}0$ m', 'tapis', 'radar'],
    'energie-mecanique-au-depart': ['A', 'B', 'C', '$12{,}0$ m', 'origine : $E_{pp} = 0$', '$E_c(A) = 0$',
                                    '$E_m(A) = E_{pp}(A) \\approx 4{,}71 \\times 10^{3}$ J'],
    'vitesse-en-b-sans-frottements': ['A', 'B', 'C', 'sans frottements : $15{,}3$ m/s', 'mesurée : $9{,}0$ m/s', 'échelle : $5$ m/s'],
    'energie-dissipee-dans-la-pente': ['en A', 'en B', '$E_m(A) \\approx 4{,}71 \\times 10^{3}$ J', '$E_m(B) = 1{,}62 \\times 10^{3}$ J',
                                       'dissipée : $3{,}09 \\times 10^{3}$ J'],
    'freinage-sur-le-tapis': ['B', 'C', '$\\vec{P}$', '$\\vec{R}$', '$\\vec{f}$', 'sens du mouvement', '$BC = 20{,}0$ m',
                              '$f = \\dfrac{1{,}62 \\times 10^{3}}{20{,}0} = 81$ N'],
    'trebuchet-avant-et-apres-le-tir': ['$\\vec{v}_L$, à $45°$', 'L', '$z_L = 12{,}0$ m', '$4{,}00$ m', 'axe', 'bras', 'contrepoids',
                                        'boulet avant le tir', 'trait plein : au lâcher ; pointillés : avant le tir'],
    'trajectoire-du-boulet': ['L', 'S', 'I', '$\\vec{v}_L$', '$\\vec{v}_S$, horizontale', '$12{,}0$ m', 'trajectoire à l’échelle'],
    'energie-cedee-par-le-contrepoids': ['avant le tir', 'au lâcher', '$h_c = 4{,}00$ m',
                                         '$m_c\\,g\\,h_c = 2{,}00 \\times 10^{3} \\times 9{,}81 \\times 4{,}00 \\approx 7{,}85 \\times 10^{4}$ J'],
    'rendement-du-trebuchet': ['cédée par\\\\le contrepoids', 'où elle va', '$7{,}85 \\times 10^{4}$ J', '$E_c(L) = 16\\,000$ J',
                               '$E_{pp}(L) \\approx 2\\,354$ J', 'bras, contrepoids, frottements :', 'environ $6{,}0 \\times 10^{4}$ J',
                               '$\\eta = \\dfrac{18\\,354}{7{,}85 \\times 10^{4}} \\approx 0{,}23$, soit $23$ \\%'],
    'altitude-du-sommet-de-la-trajectoire': ['L', 'S', 'I', '$z_S \\approx 52{,}8$ m', '$v_S \\approx 28{,}3$ m/s', 'en L', 'en S',
                                             '$E_m \\approx 18\\,354$ J', '$E_c = 8\\,000$ J', '$E_{pp} \\approx 10\\,354$ J'],
    'vitesse-du-boulet-au-sol': ['L', 'S', 'I', '$\\vec{v}_I$', 'en L', 'en S', 'en I', '$E_m \\approx 18\\,354$ J, constante', '$E_c(I) = E_m$',
                                 '$v_I = \\sqrt{\\dfrac{2 \\times 18\\,354}{20{,}0}} \\approx 42{,}8$ m/s'],
    'carte-exercices-energie-mecanique': ['Énergie mécanique', 'Exercices corrigés · Première', 'Le col du Tourmalet à vélo', 'La balle de jonglage',
                                          'La descente en bouée', 'Type bac : le trébuchet', '$E_m = E_c + E_{pp}$'],
}
ok(list(TEXTES) == noms_fig, "figures : liste ou ordre ≠ TEXTES")
for nom, attendus in TEXTES.items():
    ok(textes(code.get(nom, "")) == attendus, f"{nom} : textes du schéma ≠ attendus ({textes(code.get(nom, ''))[:4]}…)")
CODE = [code.get(n_, "") for n_ in noms_fig] + [""] * (22 - len(noms_fig))
NOM = noms_fig + [""] * (22 - len(noms_fig))
ok(len(noms_fig) == 22, "22 figures")
VERT, GRIS, NAVY = "otGreenDark", "otMuted", "otNavy"


def courbe_suit(c_, coul, fx, fy, f_, quoi, tol=0.006, nmin=100):
    """Chaque point de la courbe de couleur coul, ramené aux grandeurs (fx, fy : cm → grandeur), vérifie y = f_(x)."""
    cs = courbes(c_, coul)
    ok(len(cs) == 1 and len(cs[0]) >= nmin, f"{quoi} : une courbe d’au moins {nmin} points ({[len(c) for c in cs]})")
    if cs:
        pire = max(abs(fy(Y) - f_(fx(X))) for X, Y in cs[0])
        ok(pire <= tol, f"{quoi} : la courbe s’écarte de la loi attendue ({pire:.4f})")
        return cs[0]
    return []


def cote_de(c_, a, b, quoi, tol=0.004):
    """Une cote (double flèche) de a à b (points en cm, dans un sens ou dans l'autre)."""
    ok(any((proche(s_[1], a[0], tol) and proche(s_[2], a[1], tol) and proche(s_[3], b[0], tol) and proche(s_[4], b[1], tol))
           or (proche(s_[1], b[0], tol) and proche(s_[2], b[1], tol) and proche(s_[3], a[0], tol) and proche(s_[4], a[1], tol)) for s_ in cotes(c_)),
       f"{quoi} : cote de ({a[0]:.3f}, {a[1]:.3f}) à ({b[0]:.3f}, {b[1]:.3f}) absente")


def point_en(c_, x, y, quoi, coul=None, tol=0.004):
    ok(any(proche(px, x, tol) and proche(py, y, tol) and (coul is None or o_ == coul or o_.endswith(f"fill={coul}")) for o_, px, py, r in cercles(c_)),
       f"{quoi} : point en ({x:.3f}, {y:.3f}) absent")


def fleche_de(c_, coul, a, b, quoi, tol=0.004):
    ok(any(proche(f_[1], a[0], tol) and proche(f_[2], a[1], tol) and proche(f_[3], b[0], tol) and proche(f_[4], b[1], tol) for f_ in fleches(c_, coul)),
       f"{quoi} : flèche de ({a[0]:.3f}, {a[1]:.3f}) à ({b[0]:.3f}, {b[1]:.3f}) absente")


def graduations_v(c_, quoi, valeurs, x, y_de, ancre="east"):
    """Étiquettes d'un axe vertical, chacune à la hauteur de sa valeur."""
    for v, texte in valeurs:
        ok(any(n_[3] == texte and f"anchor={ancre}" in n_[0] and proche(n_[1], x) and proche(n_[2], y_de(v)) for n_ in noeuds(c_)),
           f"{quoi} : graduation {texte} de l’axe vertical")


def barres(c_, coul):
    """Barres d'énergie d'une couleur : (milieu, bas, haut)."""
    return [((r_[1] + r_[3]) / 2, r_[2], r_[4]) for r_ in pleins(c_, coul)]


def barre_de(c_, coul, x, bas, haut, quoi, tol=0.004):
    ok(any(proche(m_, x, tol) and proche(b_, bas, tol) and proche(h_, haut, tol) for m_, b_, h_ in barres(c_, coul)),
       f"{quoi} : barre {coul} en x = {x:.2f}, de {bas:.3f} à {haut:.3f} cm, absente ({barres(c_, coul)})")


# --- énoncés : aucune réponse, aucune couleur de réponse
REPONSES = {
    NOM[0]: ["E_{pp}", "5{,}26", "1{,}56", "1{,}03", "1\\,400", "1 400", "172", "travail", "J", "W"],
    NOM[5]: ["E_c", "E_{pp}", "E_m", "cinétique", "potentielle", "mécanique", "2{,}7", "2,7", "5{,}0 m/s", "5,0 m/s", "2{,}3", "2,3", "sommet"],
    NOM[10]: ["E_{pp}", "E_m", "E_c", "4{,}71", "4,71", "15{,}3", "15,3", "1{,}62", "1,62", "3{,}09", "3,09", "81", "origine", "frottement", "J"],
    NOM[15]: ["7{,}85", "7,85", "16\\,000", "16 000", "2\\,354", "2 354", "18\\,354", "18 354", "0{,}23", "23", "rendement", "E_c", "E_{pp}", "E_m"],
    NOM[16]: ["52{,}8", "52,8", "28{,}3", "28,3", "42{,}8", "42,8", "8\\,000", "8 000", "10\\,354", "10 354", "E_c", "E_{pp}", "E_m", "J"],
}
for nom, reps in REPONSES.items():
    tout = " ".join(textes(code.get(nom, ""))) + " " + next((f["alt"] for f in INFO["figures"] if f["nom"] == nom), "")
    for rep in reps:
        ok(not re.search(rf"(?<![\w,{{}}\\]){re.escape(rep)}(?![\w,{{}}])", tout), f"{nom} : l’énoncé donne une réponse ({rep})")
    ok("otGreenDark" not in code.get(nom, "otGreenDark") and "otGreen!" not in code.get(nom, ""), f"{nom} : pas de réponse en vert dans l’énoncé")

# --- Exercice 1 : altitudes à l'échelle (axe gradué depuis le niveau de la mer), deux origines, travail, puissance
KZ, XV, XC = FIG.KZ, FIG.XV, FIG.XC
YV, YC = float(ZV1) * KZ, float(ZC1) * KZ
GRAD1 = [(z, f"${fr(z)}$") for z in range(0, 2501, 500)]
for rang_ in (0, 1):
    c_ = CODE[rang_]
    route = courbes(c_, "cRoute")
    ok(len(route) == 1 and len(route[0]) > 50 and proche(route[0][0][0], XV) and proche(route[0][0][1], YV) and proche(route[0][-1][0], XC)
       and proche(route[0][-1][1], YC) and all(b[1] > a[1] and b[0] > a[0] for a, b in zip(route[0], route[0][1:])),
       f"{NOM[rang_]} : la route monte sans cesse du village, à {fr(ZV1)} m, au col, à {fr(ZC1)} m")
    point_en(c_, XV, YV, NOM[rang_] + " (V)", NAVY)
    point_en(c_, XC, YC, NOM[rang_] + " (C)", NAVY)
    graduations_v(c_, NOM[rang_], GRAD1, -0.1, lambda z: z * KZ)
    ok(any(s_[0].startswith("cMer,") and proche(s_[2], 0) and proche(s_[4], 0) and s_[1] <= 0 for s_ in segments(c_)), f"{NOM[rang_]} : niveau de la mer en z = 0")
    ok(f"village, ${fr(ZV1)}$ m" in textes(c_) and f"col du Tourmalet, ${fr(ZC1)}$ m" in textes(c_), f"{NOM[rang_]} : altitudes écrites")
cote_de(CODE[1], (XV, 0), (XV, YV), NOM[1] + " (village)")
cote_de(CODE[1], (XC, 0), (XC, YC), NOM[1] + " (col)")
c_ = CODE[2]
XA1, XA2 = FIG.XA1, FIG.XA2
for x_ in (XA1, XA2):
    for y_ in (YV, YC):
        point_en(c_, x_, y_, NOM[2], NAVY)
graduations_v(c_, NOM[2], GRAD1, XA1 - 0.1, lambda z: z * KZ)
graduations_v(c_, NOM[2], [(z, f"${fr(z)}$") for z in (0, 500, 1000)], XA2 + 0.1, lambda z: YV + z * KZ, ancre="west")
ok(any(s_[0].startswith(GRIS + ",") and "Stealth" in s_[0] and proche(s_[1], XA2) and proche(s_[2], YV) and proche(s_[3], XA2) for s_ in segments(c_)),
   f"{NOM[2]} : le second axe part du village, son origine")
cote_de(c_, (XA1 + 1.5, YV), (XA1 + 1.5, YC), NOM[2])
ok(f"${fr(DZ1)}$ m" in textes(c_), f"{NOM[2]} : la dénivellation écrite")
c_ = CODE[3]
TV, TC = FIG.TV, FIG.TC
fleche_de(c_, NAVY, TV, TC, NOM[3] + " (déplacement)")
fl = [f_ for f_ in fleches(c_, "otInk") if proche(f_[1], TV[0]) and proche(f_[2], TV[1])]
ok(len(fl) == 1 and proche(fl[0][3], TV[0]) and fl[0][4] < TV[1], f"{NOM[3]} : le poids, vertical vers le bas, appliqué au point de la route")
arc = re.search(r"arc\[start angle=(-?[\d.]+), end angle=(-?[\d.]+), radius=", c_)
ang_vc = math.degrees(math.atan2(TC[1] - TV[1], TC[0] - TV[0]))
ok(arc is not None and float(arc.group(1)) == -90.0 and abs(float(arc.group(2)) - ang_vc) < 0.06 and ang_vc + 90 > 90 and TC[1] > TV[1],
   f"{NOM[3]} : angle entre le poids et le déplacement, supérieur à 90° puisque C est plus haut que V")
c_ = CODE[4]
barre_de(c_, "cPot!70", 3.2, 0.0, float(DEPP1) * FIG.KE1, NOM[4])
ok(any(s_[0].startswith("cPot,") and proche(s_[2], 0) and proche(s_[4], 0) for s_ in segments(c_)) and len(pleins(c_, "cPot!70")) == 1
   and not pleins(c_, "cCin!70"), f"{NOM[4]} : E_pp = 0 au village, une seule barre, aucune barre d’énergie cinétique hors d’échelle")

# --- Exercice 2 : courbes d'énergie recalculées à partir du lancer (m, z₀, v₀, g), lettres, balle
SX2, SY2 = 6.2, 4.2 / 3


def z2(t):
    return float(Z02) + float(V02) * t - float(G_) * t ** 2 / 2


def ec2(t):
    return float(M2) * (float(V02) - float(G_) * t) ** 2 / 2


def epp2(t):
    return float(M2) * float(G_) * z2(t)


ok(all(abs(ec2(t / 100) + epp2(t / 100) - float(EM2)) < 1e-9 for t in range(101)), "Ex2 : E_c + E_pp = E_m à chaque instant (modèle des courbes)")
ok(TS2 < FIG.EX2_DUREE and z2(float(FIG.EX2_DUREE)) > float(Z02), "Ex2 : le sommet est dans la seconde enregistrée ; la balle est encore au-dessus de la main à t = 1 s")
FONCS2 = {"cMec": lambda t: float(EM2), "cPot": epp2, "cCin": ec2}
for rang_ in (5, 6, 7):
    c_ = CODE[rang_]
    courbe_suit(c_, "cMec", lambda X: X / SX2, lambda Y: Y / SY2, FONCS2["cMec"], NOM[rang_] + " (E_m)", tol=0.002, nmin=2)
    courbe_suit(c_, "cPot", lambda X: X / SX2, lambda Y: Y / SY2, epp2, NOM[rang_] + " (E_pp)", tol=0.002, nmin=200)
    courbe_suit(c_, "cCin", lambda X: X / SX2, lambda Y: Y / SY2, ec2, NOM[rang_] + " (E_c)", tol=0.002, nmin=200)
    graduations(c_, NOM[rang_], [(v_, "$0$" if v_ == 0 else f"${fr(F(v_, 10), 1)}$") for v_ in range(0, 11, 2)], lambda v: v / 10 * SX2, y=-0.08)
    graduations_v(c_, NOM[rang_], [(v_, "$0$" if v_ == 0 else f"${fr(F(v_, 10), 1)}$") for v_ in range(0, 31, 5)], -0.08, lambda v: v / 10 * SY2)
for rang_ in (5, 6):
    for lettre, attendue in (("a", "cMec"), ("b", "cPot"), ("c", "cCin")):
        _, x_, y_, _ = noeud(CODE[rang_], lettre)
        t_ = max(0.0, min(1.0, x_ / SX2))
        ecarts = {k_: abs(y_ - f_(t_) * SY2) for k_, f_ in FONCS2.items()}
        ok(min(ecarts, key=ecarts.get) == attendue and ecarts[attendue] < 0.35, f"{NOM[rang_]} : la lettre {lettre} est contre sa courbe ({ecarts})")
point_en(CODE[6], float(TS2) * SX2, 0.0, NOM[6] + " (E_c nulle au sommet)", VERT)
ok(any("dash pattern" in s_[0] and proche(s_[1], float(TS2) * SX2) and proche(s_[3], float(TS2) * SX2) and proche(s_[4], float(EM2) * SY2)
       for s_ in segments(CODE[6])), f"{NOM[6]} : pointillé du sommet, à t = {float(TS2):.3f} s")
point_en(CODE[7], 0.0, float(EC02) * SY2, NOM[7] + " (E_c(0))", VERT)
KB, KEB, KVB = FIG.KB, FIG.KEB, FIG.KVB
for rang_ in (8, 9):
    graduations_v(CODE[rang_], NOM[rang_], [(v_, "$0$" if v_ == 0 else f"${fr(F(v_, 10), 1)}$") for v_ in range(0, 26, 5)], -0.1, lambda v: v / 10 * KB)
point_en(CODE[8], 1.4, float(Z02) * KB, NOM[8] + " (balle lancée)", "cCin")
point_en(CODE[8], 1.4, float(EM2 / (M2 * G_)) * KB, NOM[8] + " (balle au sommet)", "cCin")
ok(rang_ and f"main, à ${fr(Z02, 2)}$ m" in textes(CODE[8]) and "main" not in " ".join(textes(CODE[9])), "Ex2 : la main dessinée au lancer, pas à la réception")
c_ = CODE[9]
YR = float(ZR2) * KB
point_en(c_, 1.4, YR, NOM[9] + " (balle rattrapée)", "cCin")
fleche_de(c_, VERT, (1.4, YR), (1.4, YR - float(VR2) * KVB), NOM[9] + " (vitesse vers le bas, depuis la balle)")
barre_de(c_, "cCin!70", 5.0, 0.0, float(ECR2) * KEB, NOM[9])
barre_de(c_, "cPot!70", 5.0, float(ECR2) * KEB, float(ECR2 + EPPR2) * KEB, NOM[9])

# --- Exercice 3 : piste à l'échelle, vitesses, barres, forces
K3 = FIG.K3
YA3 = float(H3) * K3
XB3 = math.sqrt(float(L3 ** 2 - H3 ** 2)) * K3
XC3 = XB3 + float(BC3) * K3
for rang_ in (10, 11, 12):
    c_ = CODE[rang_]
    m_ = re.search(rf"\\draw\[otInk!75, line width=1\.0pt\] {PT} -- {PT} -- {PT} -- {PT};", c_)
    ok(m_ is not None, f"{NOM[rang_]} : profil de la piste")
    if m_:
        p_ = [(float(m_.group(i_)), float(m_.group(i_ + 1))) for i_ in (1, 3, 5, 7)]
        ok(proche(p_[1][0], 0) and proche(p_[1][1], YA3) and proche(p_[2][0], XB3) and proche(p_[2][1], 0) and proche(p_[0][1], YA3) and proche(p_[3][1], 0),
           f"{NOM[rang_]} : A à {fr(H3, 1)} m au-dessus de B, à l’échelle")
        ok(abs(math.hypot(p_[2][0] - p_[1][0], p_[2][1] - p_[1][1]) - float(L3) * K3) < 0.004, f"{NOM[rang_]} : la pente mesure {fr(L3, 1)} m, à l’échelle")
    for x_, y_ in ((0.0, YA3), (XB3, 0.0), (XC3, 0.0)):
        point_en(c_, x_, y_, NOM[rang_], NAVY)
    ok(any(s_[0].startswith("cTapis,") and proche(s_[1], XB3) and proche(s_[3], XC3) for s_ in segments(c_)), f"{NOM[rang_]} : le tapis de B à C")
for rang_ in (10, 11):
    c_ = CODE[rang_]
    ok(re.search(rf"fill=cBouee\] \({0:.3f},{YA3 + 0.11:.3f}\) ellipse \(0\.24 and 0\.11\);", c_) is not None, f"{NOM[rang_]} : la bouée posée en A")
    cote_de(c_, (-0.75, 0.0), (-0.75, YA3), NOM[rang_] + " (dénivelé)")
cote_de(CODE[10], (XB3, -0.55), (XC3, -0.55), NOM[10] + " (tapis)")
rot = re.search(r"rotate=(-?[\d.]+)\] at", CODE[10])
ok(rot is not None and abs(float(rot.group(1)) - math.degrees(math.atan2(-YA3, XB3))) < 0.01, f"{NOM[10]} : la longueur écrite le long de la pente")
c_ = CODE[12]
KV3 = FIG.KV3
fleche_de(c_, VERT, (XB3, 1.75), (XB3 + float(VTH3) * KV3, 1.75), NOM[12] + " (sans frottements)")
fleche_de(c_, "otInk", (XB3, 1.3), (XB3 + float(VB3) * KV3, 1.3), NOM[12] + " (mesurée)")
ok(len(fleches(c_, VERT)) == 1 and any(proche(f_[3] - f_[1], 5 * KV3) for f_ in fleches(c_, GRIS)) and "échelle : $5$ m/s" in textes(c_),
   f"{NOM[12]} : les deux vitesses à la même échelle, échelle dessinée")
c_ = CODE[13]
KE3 = FIG.KE3
barre_de(c_, "cPot!70", 1.0, 0.0, float(EMA3) * KE3, NOM[13] + " (en A)")
barre_de(c_, "cCin!70", 3.0, 0.0, float(EMB3) * KE3, NOM[13] + " (en B)")
barre_de(c_, "cDiss!35", 3.0, float(EMB3) * KE3, float(EMA3) * KE3, NOM[13] + " (dissipée : la barre de B, complétée, rejoint celle de A)")
c_ = CODE[14]
KF3, XG3 = FIG.KF3, (0.4 + 0.4 + float(BC3) * 0.3) / 2
ok(re.search(rf"fill=cBouee\] \({XG3:.3f},0\.110\) ellipse \(0\.24 and 0\.11\);", c_) is not None, f"{NOM[14]} : bouée posée sur le tapis")
point_en(c_, XG3, 0.22, NOM[14] + " (centre de gravité G)", "otInk")
fleche_de(c_, "otInk", (XG3, 0.22), (XG3, 0.22 - float(M3 * G_) * KF3), NOM[14] + " (poids, depuis G)")
fleche_de(c_, NAVY, (XG3 + 0.12, 0.0), (XG3 + 0.12, float(M3 * G_) * KF3), NOM[14] + " (réaction, depuis le contact, égale au poids)")
fleche_de(c_, "cFrott", (XG3 - 0.12, 0.0), (XG3 - 0.12 - float(F3) * KF3, 0.0), NOM[14] + " (frottement, depuis le contact, opposé au mouvement)")
ok(all(abs(dx_) < 0.24 for dx_ in (0.12, -0.12)) and any(f_[3] > f_[1] and proche(f_[2], f_[4]) for f_ in fleches(c_, GRIS)),
   f"{NOM[14]} : contacts sous la bouée ; mouvement vers C, frottement vers B")
cote_de(c_, (0.4, -2.45), (0.4 + float(BC3) * 0.3, -2.45), NOM[14])

# --- Exercice 4 : trébuchet, trajectoire parabolique, vitesses et barres à l'échelle
K4, X04, O4 = FIG.K4, FIG.X04, FIG.O4


def p4(x, y):
    return ((x + X04) * K4, y * K4)


c_ = CODE[15]
PIV = p4(*O4)
point_en(c_, *PIV, NOM[15] + " (axe)", "otInk")
BRAS = [s_ for s_ in segments(c_) if s_[0] == "cBois, line width=2.2pt"]
BRAS0 = [s_ for s_ in segments(c_) if s_[0] == "otMuted, line width=1.2pt, dash pattern=on 3pt off 2pt"]
ok(len(BRAS) == len(BRAS0) == 1, f"{NOM[15]} : le bras au lâcher et, en pointillés, avant le tir")
E1 = S1 = E0 = S0 = (0.0, 0.0)
if BRAS and BRAS0:
    E1, S1, E0, S0 = BRAS[0][1:3], BRAS[0][3:5], BRAS0[0][1:3], BRAS0[0][3:5]
    for e_, s_, quand in ((E1, S1, "au lâcher"), (E0, S0, "avant le tir")):
        lg, ct = math.dist(e_, PIV), math.dist(s_, PIV)
        ok(abs(lg - FIG.LONG * K4) < 0.005 and abs(ct - FIG.COURT * K4) < 0.005 and abs(lg + ct - math.dist(e_, s_)) < 0.005,
           f"{NOM[15]} : bras {quand}, pivotant autour de l’axe, mêmes longueurs")
    ok(E0[1] > 0 and E0[1] < S0[1] and E1[1] > S1[1], f"{NOM[15]} : avant le tir, le côté long en bas ; au lâcher, le côté long en haut")
CP = sorted([(x, y) for o_, x, y, r in cercles(c_) if o_ == "otInk" and proche(r, 0.04)], key=lambda p_: -p_[1])
ok(len(CP) == 2 and abs(CP[0][1] - CP[1][1] - float(HC4) * K4) < 0.004 and proche(CP[0][0], S0[0]) and proche(CP[1][0], S1[0])
   and proche(S0[1] - CP[0][1], FIG.SUSPENTE * K4) and proche(S1[1] - CP[1][1], FIG.SUSPENTE * K4),
   f"{NOM[15]} : le centre du contrepoids, suspendu sous le côté court, descend de {fr(HC4, 2)} m")
if len(CP) == 2:
    cote_de(c_, (p4(-6.9, 0)[0], CP[1][1]), (p4(-6.9, 0)[0], CP[0][1]), NOM[15] + " (chute du contrepoids)")
BOULET = [(x, y) for o_, x, y, r in cercles(c_) if o_.endswith("fill=cPierre") and proche(r, 0.1)]
ok(len(BOULET) == 1 and proche(BOULET[0][1], float(ZL4) * K4), f"{NOM[15]} : boulet lâché à {fr(ZL4, 1)} m du sol")
XL4 = BOULET[0][0] if BOULET else 0.0
cote_de(c_, (p4(8.0, 0)[0], 0.0), (p4(8.0, 0)[0], float(ZL4) * K4), NOM[15] + " (z_L)")
FR1 = [s_ for s_ in segments(c_) if s_[0] == "otInk!80, line width=0.7pt" and proche(s_[1], E1[0]) and proche(s_[2], E1[1])]
FR0 = [s_ for s_ in segments(c_) if "dash pattern=on 2.5pt" in s_[0] and proche(s_[1], E0[0]) and proche(s_[2], E0[1])]
B0 = [(x, y, r) for o_, x, y, r in cercles(c_) if "dash pattern" in o_]
ok(len(FR1) == len(FR0) == len(B0) == 1 and proche(FR1[0][3], XL4) and proche(FR1[0][4], float(ZL4) * K4) and proche(FR0[0][3], B0[0][0])
   and proche(FR0[0][4], B0[0][1]) and proche(B0[0][1], B0[0][2]) and abs(math.dist(FR1[0][1:3], FR1[0][3:5]) - math.dist(FR0[0][1:3], FR0[0][3:5])) < 0.006,
   f"{NOM[15]} : avant le tir, le boulet posé au sol, au bout de la même fronde tendue")
VL_ = [f_ for f_ in fleches(c_, "otInk") if proche(f_[1], XL4) and proche(f_[2], float(ZL4) * K4)]
ok(len(VL_) == 1 and VL_[0][3] > VL_[0][1] and proche(VL_[0][3] - VL_[0][1], VL_[0][4] - VL_[0][2]), f"{NOM[15]} : vitesse au lâcher dirigée à 45° vers le haut")

KT4, KV4 = FIG.KT4, FIG.KV4


def z4(x):
    """Altitude (m) du boulet à la distance horizontale x (m) de L : vitesse initiale à 45°, v_x² = v_S²."""
    return float(ZL4) + x - float(G_) * x ** 2 / (2 * float(VS24))


XS4 = float(VS24 / G_)
XI4 = XS4 * (1 + math.sqrt(1 + 2 * float(G_) * float(ZL4) / float(VS24)))
ok(abs(z4(XI4)) < 1e-9 and abs(z4(XS4) - float(ZS4)) < 0.01, "Ex4 : I au sol ; sommet de la parabole à l’altitude trouvée par l’énergie")
PENTE_I = 1 - float(G_) * XI4 / float(VS24)
VZI = -math.sqrt(float(VI4) ** 2 - float(VS24))
ok(abs(PENTE_I - VZI / float(VS4)) < 0.002, "Ex4 : en I, la vitesse trouvée par l’énergie est tangente à la trajectoire")
for rang_ in (16, 19, 20):
    c_ = CODE[rang_]
    pts = courbe_suit(c_, "cPierre", lambda X: X / KT4, lambda Y: Y / KT4, z4, NOM[rang_], tol=0.035, nmin=150)   # f2 : 0,0005 cm, soit 0,014 m, pente jusqu’à 1,4
    ok(pts and proche(pts[0][0], 0) and proche(pts[-1][0], XI4 * KT4) and abs(max(Y for _, Y in pts) / KT4 - float(ZS4)) < 0.03,
       f"{NOM[rang_]} : de L jusqu’au sol, sommet à {float(ZS4):.1f} m")
    for x_, y_, n_ in ((0.0, float(ZL4) * KT4, "L"), (XS4 * KT4, z4(XS4) * KT4, "S"), (XI4 * KT4, 0.0, "I")):
        point_en(c_, x_, y_, f"{NOM[rang_]} ({n_})", NAVY)
    u_ = float(VL4) * KV4 * math.cos(math.radians(float(ANG4)))
    fleche_de(c_, "otInk", (0.0, float(ZL4) * KT4), (u_, float(ZL4) * KT4 + u_), NOM[rang_] + " (v_L)")
    vs_ = [f_ for f_ in fleches(c_, "otInk") if proche(f_[1], XS4 * KT4) and proche(f_[2], z4(XS4) * KT4)]
    ok(len(vs_) == (0 if rang_ == 20 else 1) and all(proche(f_[4], f_[2]) and proche(f_[3] - f_[1], float(VS4) * KV4) for f_ in vs_),
       f"{NOM[rang_]} : v_S horizontale, à la même échelle que v_L")
cote_de(CODE[16], (-0.75, 0.0), (-0.75, float(ZL4) * KT4), NOM[16])
cote_de(CODE[19], (XS4 * KT4, 0.0), (XS4 * KT4, z4(XS4) * KT4), NOM[19])
fleche_de(CODE[20], VERT, (XI4 * KT4, 0.0), (XI4 * KT4 + float(VS4) * KV4, VZI * KV4), NOM[20] + " (v_I, tangente, à l’échelle)")
EMX4 = ECL4 + EPPL4                                        # 18 354,4 J, valeur exacte dessinée
KE4B = FIG.KE4B
for rang_, y0, pts_ in ((19, -2.5, ((0.0, ECL4), (XS4 * KT4, ECS4))), (20, -2.6, ((0.0, ECL4), (XS4 * KT4, ECS4), (XI4 * KT4, EMX4)))):
    c_ = CODE[rang_]
    for x_, ec_ in pts_:
        barre_de(c_, "cCin!70", x_, y0, y0 + float(ec_) * KE4B, NOM[rang_] + " (E_c)")
        if ec_ != EMX4:
            barre_de(c_, "cPot!70", x_, y0 + float(ec_) * KE4B, y0 + float(EMX4) * KE4B, NOM[rang_] + " (E_pp : E_m constante)")
    ok(len(barres(c_, "cCin!70")) == len(pts_) and len(barres(c_, "cPot!70")) == len(pts_) - (rang_ == 20)
       and any("dash pattern" in s_[0] and s_[0].startswith("cMec,") and proche(s_[2], y0 + float(EMX4) * KE4B) for s_ in segments(c_)),
       f"{NOM[rang_]} : une barre sous chaque point, niveau de E_m")
c_ = CODE[17]
CP17 = sorted([(x, y) for o_, x, y, r in cercles(c_) if o_ == "otInk"], key=lambda p_: p_[0])
ok(len(CP17) == 2 and abs(CP17[0][1] - CP17[1][1] - float(HC4) * 0.45) < 0.004, f"{NOM[17]} : le centre du contrepoids descend de {fr(HC4, 2)} m")
if len(CP17) == 2:
    cote_de(c_, (3.5, CP17[1][1]), (3.5, CP17[0][1]), NOM[17])
c_ = CODE[18]
KE4 = FIG.KE4
barre_de(c_, "cPierre!55", 1.0, 0.0, float(CEDE4) * KE4, NOM[18] + " (cédée)")
barre_de(c_, "cCin!70", 3.2, 0.0, float(ECL4) * KE4, NOM[18] + " (E_c)")
barre_de(c_, "cPot!70", 3.2, float(ECL4) * KE4, float(EMX4) * KE4, NOM[18] + " (E_pp)")
barre_de(c_, "cDiss!35", 3.2, float(EMX4) * KE4, float(CEDE4) * KE4, NOM[18] + " (le reste : les deux barres ont la même hauteur)")

# --- couleurs : toutes définies, toutes différentes, toutes utilisées
DEFINIES = set(re.findall(r"\\definecolor\{(c[A-Z]\w*)\}", FIG.PREAMBULE_EXTRA))
ok(len(set(re.findall(r"\\definecolor\{c[A-Z]\w*\}\{HTML\}\{(\w{6})\}", FIG.PREAMBULE_EXTRA))) == len(DEFINIES) == 13, "couleurs toutes différentes")
UTILISEES = set()
for nom, c_ in code.items():
    utilisees = set(re.findall(r"\b(c[A-Z][A-Za-z]*)\b", c_))
    UTILISEES |= utilisees
    ok(utilisees <= DEFINIES, f"{nom} : couleur inconnue {utilisees - DEFINIES}")
ok(UTILISEES == DEFINIES, f"couleurs définies et jamais utilisées : {DEFINIES - UTILISEES}")
ok(all("cBouee" not in CODE[i_] for i_ in list(range(0, 10)) + list(range(15, 22))) and all("cTerrain" not in CODE[i_] for i_ in range(10, 22)),
   "chaque couleur de décor reste dans son exercice")

# --- descriptions des images (exactes)
ALTS_ATTENDUS = [
    'Profil de la route, dessin sans échelle horizontale, sur un axe des altitudes gradué de 0 à 2 500 m à partir du niveau de la mer : le village V à 715 m d’altitude, le col du Tourmalet C à 2 115 m',
    'Le profil de la route avec l’origine de l’énergie potentielle au niveau de la mer : au village, à 715 m, E_pp ≈ 5,26 × 10⁵ J ; au col, à 2 115 m, E_pp ≈ 1,56 × 10⁶ J',
    'Deux axes des altitudes côte à côte, l’un partant du niveau de la mer, l’autre du village : les valeurs de l’énergie potentielle changent, mais entre le village et le col la dénivellation vaut 1 400 m dans les deux cas et ΔE_pp ≈ 1,03 × 10⁶ J',
    'La route qui monte du village V au col C : le poids, vertical vers le bas, et le déplacement de V vers C, vers le haut, font un angle supérieur à 90° ; le travail du poids vaut m g (z_V − z_C) ≈ −1,03 × 10⁶ J, il est résistant',
    'Énergies au village et au col, origine au village : l’énergie cinétique est la même, l’énergie potentielle passe de 0 à 1,03 × 10⁶ J ; fournie en 6 000 s, cette énergie demande une puissance moyenne d’au moins 172 W',
    'Trois courbes d’énergie notées a, b et c, en joules, en fonction du temps, de 0 à 1,0 s, pour une balle de jonglage lancée verticalement : la courbe a est horizontale, la courbe b passe par un maximum et la courbe c par un minimum nul, vers t = 0,5 s',
    'Les trois courbes identifiées : la courbe c est l’énergie cinétique, nulle au sommet ; la courbe b est l’énergie potentielle de pesanteur, maximale au sommet ; la courbe a, horizontale, est l’énergie mécanique, leur somme',
    'Lecture du graphique : l’énergie mécanique reste égale à 2,7 J, les actions de l’air sont négligeables ; à t = 0, E_c = 1,5 J, d’où v₀ = √(2 × 1,5 / 0,120) = 5,0 m/s',
    'La balle lancée verticalement depuis la main, à 1,00 m du sol : au sommet, sa vitesse est nulle et toute l’énergie mécanique, 2,7 J, est potentielle ; z_max = 2,7 / (0,120 × 9,81) ≈ 2,3 m',
    'La balle rattrapée à 0,80 m du sol : l’énergie mécanique, 2,7 J, se partage entre E_pp ≈ 0,94 J et E_c = 1,76 J, d’où une vitesse v ≈ 5,4 m/s, dirigée vers le bas',
    'Profil de la piste, à l’échelle : départ en A, 12,0 m au-dessus du bas de la pente B ; la pente mesure 60,0 m de long ; après B, une zone horizontale couverte d’un tapis, où la bouée s’arrête en C, à 20,0 m de B ; un radar mesure la vitesse en B',
    'En A, l’enfant part sans vitesse, 12,0 m au-dessus de l’origine de l’énergie potentielle, prise au niveau de B : E_c(A) = 0 et E_m(A) = E_pp(A) ≈ 4,71 × 10³ J',
    'Deux flèches vitesse en B, à la même échelle : sans frottements, v_B = √(2 × 9,81 × 12,0) ≈ 15,3 m/s ; mesurée par le radar, 9,0 m/s',
    'Barres d’énergie à l’échelle : en A, E_m ≈ 4,71 × 10³ J ; en B, E_m = 1,62 × 10³ J ; les frottements ont dissipé 3,09 × 10³ J entre A et B, environ les deux tiers',
    'La bouée sur la zone de freinage horizontale, de B à C, longue de 20,0 m : le poids P et la réaction R du tapis, verticaux, ne travaillent pas ; la force de frottement f, opposée au mouvement, dissipe les 1,62 × 10³ J qui restaient en B ; f = 1,62 × 10³ / 20,0 = 81 N',
    'Le trébuchet au moment du lâcher : le bras pivote autour de l’axe ; le contrepoids, en pointillés avant le tir, est descendu de 4,00 m ; le boulet, posé au sol avant le tir, quitte la fronde au point L, à 12,0 m au-dessus du sol, avec une vitesse dirigée à 45° au-dessus de l’horizontale',
    'Trajectoire du boulet, à l’échelle : il part du point L, à 12,0 m du sol, passe au sommet S, où sa vitesse est horizontale, puis touche le sol au point I',
    'Le contrepoids de 2,00 t avant et après sa chute : son centre de gravité descend de 4,00 m ; il cède 2,00 × 10³ × 9,81 × 4,00 ≈ 7,85 × 10⁴ J',
    'Bilan d’énergie à l’échelle : sur les 7,85 × 10⁴ J cédés par le contrepoids, le boulet reçoit environ 1,84 × 10⁴ J, dont 16 000 J d’énergie cinétique et environ 2 354 J d’énergie potentielle, soit un rendement d’environ 23 % ; le reste, environ 6,0 × 10⁴ J, demeure dans le mouvement du bras et du contrepoids ou est dissipé',
    'Trajectoire du boulet et barres d’énergie à l’échelle en L et en S : l’énergie mécanique reste égale à environ 18 354 J ; au sommet S, la vitesse horizontale v_S ≈ 28,3 m/s donne E_c = 8 000 J, donc E_pp ≈ 10 354 J et z_S ≈ 52,8 m',
    'Trajectoire du boulet et barres d’énergie à l’échelle en L, en S et en I : l’énergie mécanique reste égale à environ 18 354 J ; au sol, en I, elle est entièrement cinétique et v_I ≈ 42,8 m/s, plus que les 40,0 m/s du lâcher',
    'Aperçu : exercices corrigés sur l’énergie mécanique en Première, avec les barres d’énergie cinétique et d’énergie potentielle d’un objet qui tombe',
]
ok([f["alt"] for f in INFO["figures"]] == ALTS_ATTENDUS, "descriptions des images ≠ attendues")


def txt(x, d=None):
    return fr(x, d).replace("\\,", " ").replace("{,}", ",")


def txs(x, d=2):
    m_ = re.fullmatch(r"(.*) \\times 10\^\{(-?\d+)\}", sci(x, d))
    return m_.group(1).replace("{,}", ",") + " × 10" + m_.group(2).translate(str.maketrans("0123456789-", "⁰¹²³⁴⁵⁶⁷⁸⁹⁻")) if m_ else "?"


AL_ = {f["nom"]: f["alt"] for f in INFO["figures"]}
for i_, m_ in ((0, f"le village V à {txt(ZV1)} m d’altitude, le col du Tourmalet C à {txt(ZC1)} m"),
               (1, f"au village, à {txt(ZV1)} m, E_pp ≈ {txs(EPPV1)} J ; au col, à {txt(ZC1)} m, E_pp ≈ {txs(EPPC1)} J"),
               (2, f"la dénivellation vaut {txt(DZ1)} m dans les deux cas et ΔE_pp ≈ {txs(DEPP1)} J"),
               (3, f"le travail du poids vaut m g (z_V − z_C) ≈ −{txs(DEPP1)} J, il est résistant"),
               (4, f"l’énergie potentielle passe de 0 à {txs(DEPP1)} J ; fournie en {txt(DT1)} s, cette énergie demande une puissance moyenne d’au moins "
                   f"{txt(P1, 0)} W"),
               (7, f"l’énergie mécanique reste égale à {txt(LU2, 1)} J, les actions de l’air sont négligeables ; à t = 0, E_c = {txt(EC02, 1)} J, d’où "
                   f"v₀ = √(2 × {txt(EC02, 1)} / {txt(M2, 3)}) = {txt(V02, 1)} m/s"),
               (8, f"à {txt(Z02, 2)} m du sol : au sommet, sa vitesse est nulle et toute l’énergie mécanique, {txt(LU2, 1)} J, est potentielle ; "
                   f"z_max = {txt(LU2, 1)} / ({txt(M2, 3)} × {txt(G_, 2)}) ≈ {txt(ZMAX2, 1)} m"),
               (9, f"La balle rattrapée à {txt(ZR2, 2)} m du sol : l’énergie mécanique, {txt(LU2, 1)} J, se partage entre E_pp ≈ {txt(EPPR2, 2)} J et "
                   f"E_c = {txt(ECR2, 2)} J, d’où une vitesse v ≈ {txt(VR2, 1)} m/s, dirigée vers le bas"),
               (10, f"départ en A, {txt(H3, 1)} m au-dessus du bas de la pente B ; la pente mesure {txt(L3, 1)} m de long"),
               (11, f"E_c(A) = 0 et E_m(A) = E_pp(A) ≈ {txs(EMA3)} J"),
               (12, f"sans frottements, v_B = √(2 × {txt(G_, 2)} × {txt(H3, 1)}) ≈ {txt(VTH3, 1)} m/s ; mesurée par le radar, {txt(VB3, 1)} m/s"),
               (13, f"en A, E_m ≈ {txs(EMA3)} J ; en B, E_m = {txs(EMB3)} J ; les frottements ont dissipé {txs(DISS3)} J entre A et B"),
               (14, f"dissipe les {txs(EMB3)} J qui restaient en B ; f = {txs(EMB3)} / {txt(BC3, 1)} = {txt(F3)} N"),
               (15, f"est descendu de {txt(HC4, 2)} m ; le boulet, posé au sol avant le tir, quitte la fronde au point L, à {txt(ZL4, 1)} m au-dessus du sol"),
               (17, f"Le contrepoids de {txt(MC4 / 1000, 2)} t avant et après sa chute : son centre de gravité descend de {txt(HC4, 2)} m ; il cède "
                    f"{txs(MC4, 2)} × {txt(G_, 2)} × {txt(HC4, 2)} ≈ {txs(CEDE4)} J"),
               (18, f"le boulet reçoit environ {txs(EML4)} J, dont {txt(ECL4)} J d’énergie cinétique et environ {txt(EPPL4, 0)} J d’énergie potentielle, soit un "
                    f"rendement d’environ {txt(arr(ETA4, 2) * 100)} % ; le reste, environ {txs(RESTE4, 1)} J"),
               (19, f"l’énergie mécanique reste égale à environ {txt(EML4)} J ; au sommet S, la vitesse horizontale v_S ≈ {txt(VS4, 1)} m/s donne "
                    f"E_c = {txt(ECS4)} J, donc E_pp ≈ {txt(EPPS4)} J et z_S ≈ {txt(ZS4, 1)} m"),
               (20, f"l’énergie mécanique reste égale à environ {txt(EML4)} J ; au sol, en I, elle est entièrement cinétique et v_I ≈ {txt(VI4, 1)} m/s, plus "
                    f"que les {txt(VL4, 1)} m/s du lâcher")):
    ok(m_ in AL_.get(NOM[i_], ""), f"{NOM[i_]} : description « {m_[:60]} » absente ou fausse")
ok(AL_.get(INFO["vignette"], "").startswith("Aperçu : "), "description de la carte")

# --- FAQ : figée, exemples recalculés, absents des exercices, questions uniques sur le site
FAQ_ATTENDUE = [
    ['Comment calculer l’énergie potentielle de pesanteur ?',
     'On utilise E_pp = m × g × z, avec la masse m en kilogrammes, g = 9,81 N/kg sur Terre et l’altitude z en mètres, comptée vers le haut à partir d’une origine choisie. Un carton de 8,0 kg posé sur une étagère à 1,5 m du sol a, par rapport au sol, une énergie potentielle de 8,0 × 9,81 × 1,5 ≈ 118 J.'],
    ['Comment calculer l’énergie mécanique d’un objet ?',
     'On additionne son énergie cinétique et son énergie potentielle de pesanteur : E_m = E_c + E_pp, en joules. Un ballon de volley de 0,27 kg frappé à 3,0 m du sol à 12 m/s a une énergie cinétique de 19,4 J et une énergie potentielle d’environ 7,9 J : son énergie mécanique vaut environ 27,4 J.'],
    ['Quand l’énergie mécanique se conserve-t-elle ?',
     'Quand seul le poids travaille, c’est-à-dire quand les frottements sont négligeables : l’énergie cinétique et l’énergie potentielle s’échangent, mais leur somme reste constante. Un caillou lâché d’un pont, 20 m au-dessus d’une rivière, y arrive à √(2 × 9,81 × 20) ≈ 19,8 m/s si l’action de l’air est négligeable.'],
    ['Que devient l’énergie mécanique en présence de frottements ?',
     'Elle diminue : sa variation est égale au travail des forces de frottement, qui est négatif. L’énergie perdue n’a pas disparu, elle est dissipée, surtout en chaleur. Un pédalo lancé qui perd 600 J d’énergie mécanique en glissant sur 40 m d’eau calme subit une force de frottement moyenne de 600 / 40 = 15 N.'],
    ['L’énergie potentielle de pesanteur dépend-elle de l’origine choisie ?',
     'Sa valeur en dépend, mais pas ses variations, les seules qui ont un sens physique. Un livre de 1,2 kg posé sur une table à 0,75 m du sol a une énergie potentielle de 8,8 J par rapport au sol et de 0 J par rapport à la table ; s’il tombe au sol, la variation vaut −8,8 J avec les deux origines.'],
    ['Quel lien y a-t-il entre le travail du poids et l’énergie potentielle ?',
     'Le travail du poids entre deux points est l’opposé de la variation d’énergie potentielle : W(P) = m × g × (z_départ − z_arrivée) = −ΔE_pp. Il ne dépend pas du chemin suivi. Quand une benne de 500 kg descend de 30 m, le travail de son poids vaut 500 × 9,81 × 30 ≈ 1,47 × 10⁵ J : il est positif, moteur.'],
]
ok(INFO["faq"] == FAQ_ATTENDUE, "FAQ ≠ attendue")
REP_FAQ = " ".join(r_ for _, r_ in INFO["faq"])
ok(arr(8 * G_ * F(15, 10), 0) == 118 and arr(F(27, 100) * 12 ** 2 / 2, 1) == F(194, 10) and arr(F(27, 100) * G_ * 3, 1) == F(79, 10)
   and arr(F(27, 100) * 12 ** 2 / 2 + F(27, 100) * G_ * 3, 1) == F(274, 10), "FAQ : énergies du carton et du ballon")
ok(arr(rac(2 * G_ * 20), 1) == F(198, 10) and F(600, 40) == 15 and arr(F(12, 10) * G_ * F(75, 100), 1) == F(88, 10)
   and arr_sci(500 * G_ * 30, 2) == F(147000), "FAQ : caillou, pédalo, livre et benne")
ok("Quand seul le poids travaille" in REP_FAQ and "L’énergie perdue n’a pas disparu, elle est dissipée, surtout en chaleur" in REP_FAQ
   and "Il ne dépend pas du chemin suivi" in REP_FAQ, "FAQ : conservation, dissipation, travail du poids")
PLAT = re.sub(r"\\[,;]", " ", CORPS.replace("{,}", ",")).replace("$", "")
for deja in ("carton", "étagère", "volley", "caillou", "pont", "rivière", "pédalo", "livre", "table", "benne", "118", "19,4", "27,4", "19,8", "8,8",
             "0,27", "0,75", "600", "147"):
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
ok(INFO["niveaux"] == ["Lycée"] and INFO["theme"] == "1re · Énergie mécanique" and INFO.get("section") == "premiere" and "chapitresLies" not in INFO
   and "anciennesAdresses" not in INFO, "niveau, thème et classe")
ok(ICI.parent.name == "exercices-corriges-physique-chimie" and INFO["slug"] == SLUG == "energie-mecanique-premiere"
   and INFO["titreCourt"] == "Énergie mécanique", "rubrique, adresse et titre court")
ok(INFO["titre"] == "Énergie mécanique : exercices corrigés (Première)" and "brevet" not in TEXTE.lower(), "titre ; pas de brevet au lycée")
ok(INFO["titreSeo"] == "Énergie mécanique : exercices corrigés 1re, énergie potentielle", "titre pour les moteurs de recherche")
ok(INFO["chapo"] == "Calculer une énergie potentielle de pesanteur et le travail du poids, lire des courbes d’énergie, utiliser la conservation de "
   "l’énergie mécanique, chiffrer l’énergie dissipée par les frottements, puis un exercice type bac sur le trébuchet : 4 exercices de physique-chimie de "
   "Première corrigés pas à pas, avec un schéma à chaque question."
   and INFO["resume"] == "4 exercices : col à vélo, jonglage, bouée sur la neige, type bac", "chapeau et résumé")
ok(INFO["description"] == "4 exercices corrigés sur l’énergie mécanique en Première : énergie potentielle de pesanteur, travail du poids, conservation, "
   "frottements, type bac.", "description")
ok(INFO["ordre"] == 25 and INFO["vignette"] == "carte-exercices-energie-mecanique", "ordre et vignette")
ordres = {json.loads(p_.read_text(encoding="utf-8").split("\n---\n")[0].removeprefix("---\n")).get("ordre")
          for p_ in (FRONT / "contenu" / "exercices-corriges-physique-chimie").glob("*/formulaire.md") if p_.parent.name != SLUG}
ok(INFO["ordre"] not in ordres, f"ordre déjà pris par une autre page ({sorted(o for o in ordres if o is not None)})")
ok(len(INFO["motsCles"]) == len(set(INFO["motsCles"])) >= 10 and INFO["motsCles"][0] == "énergie mécanique exercices corrigés"
   and {"exercice corrigé énergie mécanique première", "énergie potentielle de pesanteur exercice", "conservation de l’énergie mécanique exercice",
        "énergie mécanique et frottements", "travail du poids exercice corrigé", "énergie cinétique et énergie potentielle", "courbes d’énergie exercice corrigé",
        "énergie dissipée par les frottements", "non-conservation de l’énergie mécanique", "énergie mécanique type bac", "Em = Ec + Epp"}
   <= set(INFO["motsCles"]), "mots-clés")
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
    '*Énergie potentielle de pesanteur, origine, travail du poids, puissance · Facile · 15 minutes*',
    '*Énergie cinétique, énergie potentielle, énergie mécanique, courbes d’énergie, conservation · Moyen · 20 minutes*',
    '*Conservation de l’énergie mécanique, frottements, énergie dissipée, travail d’une force · Moyen · 20 minutes*',
    '*Énergie potentielle, énergie mécanique, rendement, conservation · Type bac · 40 minutes*',
]
ok(re.findall(r"^\*[^*\n]+\*$", CORPS, re.M) == THEMES, "lignes de thème des exercices")
ok([int(m_) for m_ in re.findall(r"· (\d+) minutes\*$", CORPS, re.M)] == [15, 20, 20, 40], "durées conseillées : 15, 20, 20 et 40 minutes")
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
ok(INFO["liees"] == ["exercices-corriges-physique-chimie/energie-cinetique-3e", "exercices-corriges-physique-chimie/deuxieme-loi-de-newton-terminale",
                     "physique-chimie/formules-de-mecanique", "physique-chimie/unites-si-constantes-physiques"], "pages liées")
for chemin in INFO["liees"]:
    ok((FRONT / "contenu" / chemin / "formulaire.md").exists(), f"page liée introuvable : {chemin}")
# lien retour : la page de l'énergie cinétique (3e) renvoie vers celle-ci, à la fin de son texte d'introduction
LIEN_RETOUR = (f"Au lycée, les [exercices corrigés sur l’énergie mécanique](/ressources-gratuites/exercices-corriges-physique-chimie/{SLUG}/) ajoutent "
               "l’énergie potentielle de pesanteur, la conservation de l’énergie mécanique et les frottements.")
EC_T = (FRONT / "contenu" / "exercices-corriges-physique-chimie" / "energie-cinetique-3e" / "formulaire.md").read_text(encoding="utf-8")
retour = json.loads(EC_T.split("\n---\n")[0].removeprefix("---\n"))
ok(f"exercices-corriges-physique-chimie/{SLUG}" in retour.get("liees", []), "lien retour absent : énergie cinétique (3e)")
ok(EC_T.count(LIEN_RETOUR) == 1 and EC_T.count(f"/exercices-corriges-physique-chimie/{SLUG}/") == 1
   and EC_T.index(LIEN_RETOUR) < EC_T.index("## Exercice 1"), "lien retour : une phrase dans l’introduction de la page de l’énergie cinétique")
for lien in re.findall(r"\]\((/ressources-gratuites/[^)]*)\)", CORPS):
    ok(lien.endswith("/"), f"lien sans « / » final : {lien}")
    ok((FRONT / "contenu" / lien.removeprefix("/ressources-gratuites/").strip("/") / "formulaire.md").exists(), f"lien mort : {lien}")
ok(len(re.findall(r"\]\((/ressources-gratuites/[^)]*)\)", CORPS)) == 3, "trois liens dans le texte")
# redirection de l'ancien chapitre « énergie potentielle et énergie mécanique » (Première)
retraits = (FRONT / "scripts" / "ressources" / "retraits.mjs").read_text(encoding="utf-8")
bloc_r = re.search(rf"'{SLUG}': \[(.*?)\]", retraits, re.S)
CHAP = {"premiere/energie-potentielle-et-energie-mecanique"}
ok(bloc_r is not None and set(re.findall(r"'([^']+)'", bloc_r.group(1))) == CHAP, "retraits.mjs : le chapitre de l’énergie mécanique n’est pas redirigé vers la page")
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
ok(len(formules) >= 216, f"formules lues : {len(formules)}")
for f_ in formules:
    ok(not re.search(r"(?<![\\A-Za-z])(imes|frac|dfrac|times|div|approx|text|mathrm|qquad|quad|left|right|sqrt|longrightarrow|cdot|rho|max|textcolor)\b", f_),
       f"commande LaTeX sans antislash : {f_[:40]}")
    ok(f_.count("{") == f_.count("}") and len(re.findall(r"\\left(?![a-z])", f_)) == len(re.findall(r"\\right(?![a-z])", f_)),
       f"accolades ou parenthèses déséquilibrées : {f_[:40]}")
# unités : une grandeur physique n'est jamais écrite sans son unité dans un encadré « résultat »
UNITES_TXT = r"(?:m²/s²|m/s|km/h|kg|cm|km|m|s|min|h|t|N|J|W|%)"
AVEC_UNITE = {arr_sci(EPPV1, 2), arr_sci(EPPC1, 2), arr_sci(DEPP1, 2), -arr_sci(DEPP1, 2), arr(P1, 0), V02, arr(ZMAX2, 1), arr(MONT2, 1), arr(VR2, 1), Z02 - ZR2, arr_sci(EMA3, 2), arr(VTH3, 1), arr(KMH3, 0), VB3, EMB3, arr_sci(DISS3, 2), F3, BC3, arr_sci(CEDE4, 2), HC4, arr_sci(EML4, 2), arr(ETA4, 2) * 100, arr_sci(RESTE4, 1), arr(ZS4, 1), ECS4, arr(VI4, 1)}
for k in sorted(CO):
    for r_ in boites(CO[k], "resultat"):
        for m in re.finditer(r"\$([^$]*\d[^$]*)\$(?!\s*" + UNITES_TXT + r"(?![\w]))", r_):
            nums_ = [t_[1][0] for t_ in jetons(m.group(1)) if t_[0] == "num"]
            ok(not nums_ or nums_[-1] not in AVEC_UNITE, f"Ex{k} : résultat sans unité ({m.group(1)})")
# contextes : pas déjà dans les pages liées, les autres pages de physique-chimie ni les chapitres de mécanique et d'énergie du site
CHANTIER = FRONT / "cours" / "format_v1" / "chantier"
chapitres = []
for dossier, num in (("premiere-pc", "490"), ("premiere-pc", "492"), ("premiere-pc", "493"), ("seconde-pc", "508"), ("seconde-pc", "509"),
                     ("seconde-pc", "510"), ("terminale-pc", "444"), ("terminale-pc", "445"), ("terminale-pc", "446"), ("terminale-pc", "447"),
                     ("3e-pc", "526"), ("3e-pc", "527"), ("4e-pc", "542"), ("5e-pc", "558")):
    d_ = next(CHANTIER.joinpath(dossier).glob(f"{num}_*"), None)
    ok(d_ is not None, f"chapitre {num} introuvable")
    if d_:
        chapitres += [p_.read_text(encoding="utf-8") for p_ in d_.glob("*.txt")]
ok(len(chapitres) >= 40, f"chapitres du site : cours, fiches et exercices lus ({len(chapitres)})")
ok(any("énergie potentielle de pesanteur" in c_ for c_ in chapitres) and any("énergie mécanique" in c_ for c_ in chapitres),
   "chapitres du site : ceux de l’énergie mécanique sont bien lus")
autres = [(FRONT / "contenu" / chemin / "formulaire.md").read_text(encoding="utf-8") for chemin in INFO["liees"]]
autres += [p_.read_text(encoding="utf-8") for p_ in (FRONT / "contenu" / "exercices-corriges-physique-chimie").glob("*/formulaire.md") if p_.parent.name != SLUG]
autres += [p_.read_text(encoding="utf-8") for p_ in (FRONT / "contenu" / "physique-chimie").glob("*/formulaire.md")]
for autre in autres + chapitres:
    autre = autre.replace(LIEN_RETOUR, "")
    for propre in ("Tourmalet", "jongleuse", "jonglage", "jongler", "bouée", "trébuchet", "contrepoids", "fronde", "sports d’hiver", "neige damée", "pédalo"):
        ok(not re.search(rf"(?<![\w]){re.escape(propre)}(?![\w])", autre, re.I), f"contexte déjà présent dans une page voisine ou un chapitre : {propre}")
PLAT_SANS_LIENS = re.sub(r"\\[,;]", " ", CORPS.replace(LIENS, "").replace("{,}", ",")).replace("$", "")
ok(len(PLAT_SANS_LIENS) < len(PLAT) - 300, "paragraphe des liens retiré avant la recherche des contextes")
for mot in ("ascenseur", "pomme", "montagnes russes", "pendule", "perche", "rebond", "rebondit", "hydroélectrique", "Python", "skateur", "tyrolienne",
            "plongeon", "pétanque", "traîneau", "bille", "skieur", "skieuse", "ski", "toboggan", "sauteur", "randonneur", "refuge", "ballon", "canon",
            "tennis", "basket", "javelot", "élastique"):
    ok(not re.search(rf"(?<![\w-]){re.escape(mot)}(?![\w])", PLAT_SANS_LIENS, re.I), f"contexte repris d’un chapitre ou d’une page voisine : {mot}")
STATS_MIN = {'egalites': 22, 'arrondis': 39, 'unites': 2, 'symboles': 101}
ok(all(stats[k_] >= v_ for k_, v_ in STATS_MIN.items()), f"relations lues : {stats}")
print(f"{controles} contrôles ({stats['egalites']} égalités, {stats['arrondis']} arrondis, {stats['comparaisons']} comparaisons, "
      f"{stats['unites']} avec unités des deux côtés, {stats['symboles']} unités de grandeurs nommées, {stats['nommees']} relations entre grandeurs nommées, "
      f"{stats['puissances']} avec une puissance de 10 calculée), {len(erreurs)} erreur(s)")
for e_ in erreurs[:40]:
    print("  ✗", e_)
sys.exit(1 if erreurs else 0)
