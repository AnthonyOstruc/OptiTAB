# -*- coding: utf-8 -*-
"""Vérification de la page « Circuit RC et condensateur : exercices corrigés (Terminale) ».

    python -X utf8 contenu/exercices-corriges-physique-chimie/circuit-rc-condensateur-terminale/verifier.py

1. Chaque relation entre grandeurs écrite dans la page, la FAQ, les textes des
   images et les schémas (« = », « ≈ », « < », « > ») est recalculée en
   fractions exactes, AVEC SES UNITÉS (V, A, mA, µA, s, ms, µs, ns, min, C,
   F, µF, pF, fF, Ω, kΩ, °C) ; le logarithme népérien et l'exponentielle sont
   calculés à 60 chiffres. Une égalité doit être exacte, un « ≈ » l'arrondi au
   dernier chiffre écrit, une comparaison vraie. Une grandeur nommée en tête de
   chaîne (q, C, u, E, U₀, u_R, u_s, i, I, R, R_T, R_f, τ, τ_f, t, t_s, Δt, N,
   e, RC) impose sa dimension : RC est une durée, C u une charge. Dans chaque
   question, les grandeurs nommées reçoivent leur valeur et chaque relation qui
   les cite est recalculée, produits implicites compris (« RC », « τ ln 3 »),
   hors erreur fréquente, qui écrit exprès des valeurs fausses.
2. Les données sont les mêmes dans les énoncés et dans figures.py, et
   conformes à la réalité (sonde capacitive, permittivité de l'eau,
   essuie-glace intermittent, condensateur de 1 F d'un feu arrière, cellule
   de mémoire vive de 20 fF rafraîchie toutes les 64 ms, 32 ms au-delà de
   85 °C) ; chaque énoncé, chaque étape, chaque résultat et chaque erreur
   fréquente est réécrit à partir des seules données ; chaque nombre écrit dans
   un exercice est une donnée, un résultat ou une conversion de cet exercice.
3. Les schémas sont fidèles : circuits (pôle + du générateur, sens du courant,
   flèches de tension en convention générateur et récepteur, loi des mailles),
   sonde et lignes de champ de la piste + vers la piste −, droites de charge à
   intensité constante, courbes de charge et de décharge recalculées point par
   point, tangentes à l'origine, seuils, lectures, échelles et barres ; textes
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


def lg(x):
    """Logarithme décimal à 60 chiffres (exact pour une puissance de 10)."""
    x = F(x)
    return F((Decimal(x.numerator) / Decimal(x.denominator)).log10())


def ln_(x):
    """Logarithme népérien à 60 chiffres."""
    x = F(x)
    return F((Decimal(x.numerator) / Decimal(x.denominator)).ln())


E_ = F(Decimal(1).exp())                              # e, à 60 chiffres


def puiss(b, e):
    """b puissance e, e décimal non entier : 60 chiffres."""
    b, e = F(b), F(e)
    return F((Decimal(b.numerator) / Decimal(b.denominator)) ** (Decimal(e.numerator) / Decimal(e.denominator)))


def dfrac(s):
    for nom in ("\\dfrac", "\\tfrac", "\\frac"):
        while nom in s:
            i = s.index(nom)
            j = i + len(nom)
            f1 = accolade(s, j)
            f2 = accolade(s, f1 + 1)
            s = s[:i] + f"(({s[j + 1:f1]})/({s[f1 + 2:f2]}))" + s[f2 + 1:]
    return s


TENSION, COURANT, DUREE, TEMP, LONG, AUTRE = ((1, 0, 0, 0, 0, 0), (0, 1, 0, 0, 0, 0), (0, 0, 1, 0, 0, 0), (0, 0, 0, 1, 0, 0),
                                            (0, 0, 0, 0, 1, 0), (0, 0, 0, 0, 0, 1))
ZERO = (0, 0, 0, 0, 0, 0)


def dim(*parts):
    return tuple(sum(p[i] * e for p, e in parts) for i in range(6))


CHARGE = dim((COURANT, 1), (DUREE, 1))                # coulomb : A·s
CAPA = dim((CHARGE, 1), (TENSION, -1))                # farad : C/V
OHM = dim((TENSION, 1), (COURANT, -1))                # ohm : V/A (donc RC est une durée)


UNITES = {"V": (F(1), TENSION), "mV": (F(1, 1000), TENSION), "A": (F(1), COURANT), "mA": (F(1, 1000), COURANT), "microA": (F(1, 10 ** 6), COURANT),
          "s": (F(1), DUREE), "ms": (F(1, 1000), DUREE), "micros": (F(1, 10 ** 6), DUREE), "ns": (F(1, 10 ** 9), DUREE), "min": (F(60), DUREE),
          "minutes": (F(60), DUREE), "C": (F(1), CHARGE), "F": (F(1), CAPA), "microF": (F(1, 10 ** 6), CAPA), "nF": (F(1, 10 ** 9), CAPA),
          "pF": (F(1, 10 ** 12), CAPA), "fF": (F(1, 10 ** 15), CAPA), "ohm": (F(1), OHM), "kohm": (F(1000), OHM), "Mohm": (F(10 ** 6), OHM),
          "degC": (F(1), TEMP)}
INDICES_U = str.maketrans("₀₁₂₃₄₅₆₇₈₉", "0123456789")
EXPOSANTS = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹⁻", "0123456789-")


def indices(s):
    """C_0 → C0 ; S_{1} → S1 ; C_m → Cm ; g_{\\text{Titan}} → gTitan."""
    s = re.sub(r"\\vec\{([^{}]*)\}", r"\1", s)
    s = re.sub(r"_\{1/2\}", "demi", s)                         # t_{1/2} → tdemi ; t'_{1/2} → t'demi
    s = re.sub(r"\]_(?:\{(\d+)\}|(\d))", lambda m: "]i" + (m.group(1) or m.group(2)), s)    # [B]_0 → [B]i0 : un nom, pas le nombre 0
    s = re.sub(r"(?<=[A-Za-z])_\{(\d+)\}", r"\1", s)
    s = re.sub(r"(?<=[A-Za-z])_(\d)", r"\1", s)
    s = re.sub(r"_\{\\(?:mathrm|text)\{([^{}]*)\}\}", lambda m: m.group(1).replace(" ", "").replace("/", "sur"), s)
    s = re.sub(r"_\{([A-Za-z/]+\d*)\}", lambda m: m.group(1).replace("/", "sur"), s)
    return re.sub(r"(?<=[A-Za-z])_([A-Za-z])", r"\1", s)


def norm(s):
    """Texte (LaTeX ou Unicode) → suite de nombres, unités, opérations et relations."""
    s = s.replace("$", " ")
    # u(0), i(0), u(t), i(t), u(t_s) : des noms de grandeurs, pas des produits
    s = re.sub(r"(?<![A-Za-z\\])([iuq])\s*(?:\\left)?\(\s*(0|t|t_s)\s*(?:\\right)?\)", lambda m: f" {m.group(1)}de{m.group(2).replace('_', '')} ", s)
    s = re.sub(r"\\Delta\s*t(?![A-Za-z])|Δt", " Dt ", s)
    # unités : préfixes et symboles grecs, avant toute autre transformation
    s = re.sub(r"[µμ](?=[A-Za-z])", " micro", s)
    s = re.sub(r"(?<![A-Za-z])k\s*(?:\\Omega|Ω)", " kohm ", s)
    s = re.sub(r"(?<![A-Za-z])M\s*(?:\\Omega|Ω)", " Mohm ", s)
    s = re.sub(r"\\Omega|Ω", " ohm ", s)
    s = s.replace("°C", " degC ")
    s = re.sub(r"\\varepsilon_(?:\{0\}|0)|ε₀|ε_0", " epszero ", s)
    s = s.replace("\\varepsilon", " eps ").replace("ε", " eps ")
    s = re.sub(r"\\mathrm\{e\}", " ℯ ", s)                                                  # constante e
    s = re.sub(r"\\\\\s*(?=[^&\s])", " ⁞ ", s)          # nouvelle ligne d'un bloc aligned qui ne commence pas par « & » : nouvelle relation
    s = s.translate(INDICES_U)
    s = re.sub(r"\\tau_(?:\{([A-Za-z0-9]+)\}|([A-Za-z0-9]))", lambda m: f" τ{m.group(1) or m.group(2)} ", s).replace("\\tau", " τ ")          # τ_f → τf ; τ_{95} → τ95
    s = re.sub(r"τ_\{?([A-Za-z0-9]+)\}?", r"τ\1", s)
    s = re.sub(r"\\log\b|(?<![A-Za-z])log\b", " ㏒ ", s)                                     # logarithme décimal
    s = re.sub(r"\\ln\b|(?<![A-Za-z])ln\b", " ㏑ ", s)                                       # logarithme népérien
    s = re.sub(r"\\(?:begin|end)\{aligned\}", " ", s).replace("&", " ").replace("\\\\", " ")
    s = re.sub(r"\\q?quad\b", " ", s)
    s = racines(s).replace("½", "((1)/(2))")
    s = indices(s)
    s = dfrac(s)
    s = re.sub(r"\\text\{\s*([^{}]*?)\s*\}", r" \1 ", s)
    s = re.sub(r"\|([^|$]*)\|", r"(\1)", s)       # |x − y| : ici toujours positif, relu à part
    s = s.replace("{,}", ",")
    for _ in range(3):
        s = re.sub(r"(\d)\\,(\d{3})(?!\d)", r"\1\2", s)
        s = re.sub(r"(\d)[\u00a0\u202f\u2009 ](\d{3})(?!\d)", r"\1\2", s)
    s = re.sub(r"(\d),(\d)", r"\1.\2", s)
    s = re.sub(r"(\d+(?:\.\d+)?)\s*\\?%", r" ⟦\1|-2|%⟧ ", s)            # 3,6 % → 3,6 × 10⁻², au pas du dernier chiffre écrit
    s = s.replace("\\%", " pourcent ").replace("%", " pourcent ")
    for a, b in (("\\times", "*"), ("\\div", "/"), ("\\approx", "≈"), ("\\leqslant", "≤"), ("\\geqslant", "≥"),
                 ("\\leq", "≤"), ("\\geq", "≥"), ("\\neq", "≠"), ("\\left", " "), ("\\right", " "),
                 ("×", "*"), ("÷", "/"), ("−", "-"), ("⩽", "≤"), ("⩾", "≥")):
        s = s.replace(a, b)
    s = re.sub(r"(?<![\d.])10([⁻⁰¹²³⁴⁵⁶⁷⁸⁹]+)", lambda m: "10^" + m.group(1).translate(EXPOSANTS), s)
    s = re.sub(r"[⁰¹²³⁴⁵⁶⁷⁸⁹]+", lambda m: "^" + m.group(0).translate(EXPOSANTS), s)
    s = re.sub(r"\^\{\s*(-?\d+)\s*\}", r"^\1", s)
    s = re.sub(r"\^\{([^{}]*)\}", r"^(\1)", s)                               # e^{-0,064/0,12} : exposant calculé
    s = re.sub(r"\\[,;:! ]", " ", s)
    s = s.replace("{", " ").replace("}", " ")
    s = re.sub(r"(\d+(?:\.\d+)?)\s*\*\s*10\^(-?\d+)", lambda m: f" ⟦{m.group(1)}|{m.group(2)}⟧ ", s)
    s = re.sub(r"(?<![\d.])10\^(-?\d+)", lambda m: f" ⟦1|{m.group(1)}|p⟧ ", s)
    s = re.sub(r"\^\s*(-\d+)", r"^(\1)", s)                                   # e^{-1}, e^(−5) : exposant négatif entre parenthèses
    s = re.sub(r",\s*soit\s+environ\b", " ≈ ", s)
    s = re.sub(r",\s*soit\b", " = ", s)
    return s


TOK = re.compile(r"⟦(\d+(?:\.\d+)?)\|(-?\d+)(\|[p%])?⟧|(\d+(?:\.\d+)?)|([A-Za-zÀ-ÖØ-öø-ÿτ][A-Za-z0-9À-ÖØ-öø-ÿ_’']*)|(≈|≤|≥|≠|=|<|>)|([-+*/()^√㏒㏑])|(\S)")


def nombre_lu(mant, exp=0):
    """(valeur exacte, pas du dernier chiffre écrit) ; un entier terminé par des zéros (6 000, 4 200) peut être arrondi à leur rang."""
    d = len(mant.split(".")[1]) if "." in mant else 0
    pas = F(1, 10 ** d)
    if d == 0 and exp == 0 and len(mant) >= 3 and mant.endswith("0"):
        pas = F(10) ** (len(mant) - len(mant.rstrip("0")))
    return F(mant) * F(10) ** exp, pas * F(10) ** exp


def jetons(s):
    res = []
    for m in TOK.finditer(norm(s)):
        mant, exp, pur, n, mot, rel, op, autre = m.groups()
        if mant:
            v, pas = nombre_lu(mant, int(exp))
            res.append(("num", (v, pas, pur == "|p", f"{mant} %" if pur == "|%" else f"{mant}e{exp}")))
        elif n:
            v, pas = nombre_lu(n)
            res.append(("num", (v, pas, False, n)))
        elif mot:
            prec = res[-1] if res else None
            if mot in UNITES and prec and (prec[0] in ("num", "unit") or prec == ("op", ")")):
                res.append(("unit", mot))
            else:
                res.append(("autre", mot))
        elif rel:
            res.append(("rel", rel))
        elif autre == "ℯ":
            res.append(("num", (E_, F(1, 10 ** 40), False, "e")))
        elif op:
            res.append(("op", op))
        else:
            res.append(("autre", autre))
    return res


def lisible(run):
    return " ".join(t[1][3] if t[0] == "num" else str(t[1]) for t in run)


class Grandeur:
    def __init__(self, si, brut, d):
        self.si, self.brut, self.d = si, brut, d


def evaluer(toks, valeurs=None):
    """expr := terme (± terme)* ; terme := facteur (× ou ÷ facteur)* ;
    facteur := −facteur | primaire [^ entier] ; primaire := (expr) | nombre [unités] | grandeur nommée de valeur connue."""
    pos = [0]
    valeurs = valeurs or {}

    def voir():
        return toks[pos[0]] if pos[0] < len(toks) else (None, None)

    def prendre():
        t = toks[pos[0]]
        pos[0] += 1
        return t

    def facteur():
        t = voir()
        if t == ("op", "-"):
            prendre()
            g = facteur()
            return Grandeur(-g.si, -g.brut, g.d)
        nommee = False
        if t == ("op", "㏒"):
            prendre()
            g = facteur()
            if g.brut <= 0:
                raise ValueError("logarithme d'un nombre négatif")
            return Grandeur(lg(g.brut), lg(g.brut), None)
        if t == ("op", "㏑"):
            prendre()
            g = facteur()
            if g.brut <= 0:
                raise ValueError("logarithme d'un nombre négatif")
            return Grandeur(ln_(g.brut), ln_(g.brut), None)
        if t == ("op", "√"):
            prendre()
            g = facteur()
            if g.d is not None and any(x % 2 for x in g.d):
                raise ValueError("racine d'une dimension impaire")
            return Grandeur(rac(g.si), rac(g.brut), None if g.d is None else tuple(x // 2 for x in g.d))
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
        while (not nommee and voir()[0] == "unit") or voir() == ("op", "^"):
            if voir()[0] == "unit":
                fac, d = UNITES[prendre()[1]]
                g = Grandeur(g.si * fac, g.brut, d if g.d is None else dim((g.d, 1), (d, 1)))
                continue
            prendre()
            if voir() == ("op", "("):
                prendre()
                e_ = expr()
                if voir() != ("op", ")") or e_.d not in (None, ZERO):
                    raise ValueError("exposant")
                prendre()
                ev = e_.brut
            else:
                e = prendre() if pos[0] < len(toks) else (None, None)
                if e[0] != "num":
                    raise ValueError("exposant")
                ev = e[1][0]
            if ev.denominator == 1:
                n = int(ev)
                g = Grandeur(g.si ** n, g.brut ** n, None if g.d is None else tuple(x * n for x in g.d))
            else:
                if g.d not in (None, ZERO) or g.brut <= 0:
                    raise ValueError("exposant décimal d'une grandeur")
                g = Grandeur(puiss(g.si, ev), puiss(g.brut, ev), g.d)
        return g

    def implicite():
        """Produit sans signe : « R C », « τ ln 3 », « E (1 − …) » (grandeurs de valeur connue)."""
        t_ = voir()
        if t_ in (("op", "㏑"), ("op", "㏒")) or (t_[0] == "autre" and t_[1] in valeurs) or (t_[0] == "num" and t_[1][3] == "e"):
            return True                                                     # « E ℯ^(−t/τ) » : produit par l'exponentielle
        return t_ == ("op", "(") and pos[0] > 0 and toks[pos[0] - 1][0] == "autre" and toks[pos[0] - 1][1] in valeurs

    def terme():
        g = facteur()
        while voir() in (("op", "*"), ("op", "/")) or implicite():
            op = prendre()[1] if voir() in (("op", "*"), ("op", "/")) else "*"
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


NUMERIQUE = ("num", "unit", "op")
BINAIRES = (("op", "*"), ("op", "/"), ("op", "^"), ("op", "+"), ("op", "-"), ("op", "㏒"), ("op", "㏑"))


def cote(toks, i, sens, valeurs=None):
    """Plus longue suite de jetons numériques (ou de grandeurs de valeur connue) collée à la relation,
    réduite jusqu'à être lisible ; rien si elle prolonge un calcul sur une grandeur inconnue (« F ÷ 4 »)."""
    valeurs = valeurs or {}
    j = i + sens
    run = []
    while 0 <= j < len(toks) and (toks[j][0] in NUMERIQUE or (toks[j][0] == "autre" and toks[j][1] in valeurs)):
        run.append(toks[j])
        j += sens
    if sens < 0:
        run.reverse()
    bord = (run[0] if sens < 0 else run[-1]) if run else None
    if run and 0 <= j < len(toks) and toks[j][0] == "autre":
        connu = bord[0] == "autre" and bord[1] in valeurs
        if sens > 0:     # « R i », « 3τ » : produit par une grandeur inconnue
            calcul = bord in BINAIRES or bord == ("op", "(") or (toks[j][1] in SYMB_DIM and (bord[0] == "num" or connu))
        else:   # « −1 + 1 » après un mot : signe moins ; « c − 3,6 » : soustraction ; « R C » : produit
            calcul = (bord in BINAIRES and bord != ("op", "-")) or bord == ("op", ")") or (bord == ("op", "-") and (toks[j][1] in SYMB_DIM or toks[j][1] in "])")) \
                or (toks[j][1] in SYMB_DIM and connu)
        if calcul:
            return [], None                                                 # « (m_A / m) × 100 » : la suite prolonge un calcul littéral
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


SYMB_DIM = {"q": CHARGE, "C": CAPA, "Cair": CAPA, "u": TENSION, "E": TENSION, "U0": TENSION, "uR": TENSION, "us": TENSION, "ude0": TENSION,
            "udet": TENSION, "udets": TENSION, "i": COURANT, "I": COURANT, "ide0": COURANT, "idet": COURANT, "R": OHM, "RT": OHM, "Rf": OHM,
            "τ": DUREE, "τf": DUREE, "τ95": DUREE, "t": DUREE, "ts": DUREE, "t95": DUREE, "tmin": DUREE, "tmax": DUREE, "Dt": DUREE, "RC": DUREE,
            "N": ZERO, "e": CHARGE}

def relations(brut, ou, valeurs=None):
    toks = jetons(brut)
    chaine = None
    for i, (genre, val) in enumerate(toks):
        if genre == "autre":
            suiv = toks[i + 1] if i + 1 < len(toks) else ("", "")
            prec = toks[i - 1] if i else ("", "")
            puis = toks[i + 2:i + 4]
            if val in SYMB_DIM and suiv == ("op", "^") and len(puis) == 2 and puis[0][0] == "num" and puis[1][0] == "rel" and prec[0] != "op":
                n = int(puis[0][1][0])
                chaine = (f"{val}^{n}", tuple(x * n for x in SYMB_DIM[val]))
            elif val in SYMB_DIM and suiv[0] == "rel" and prec[0] == "autre" and prec[1] in SYMB_DIM:
                chaine = (f"{prec[1]} {val}", dim((SYMB_DIM[prec[1]], 1), (SYMB_DIM[val], 1)))      # produit implicite : « λN », « λt »
            elif val in SYMB_DIM and suiv[0] == "rel" and prec[0] != "op":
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
        elif (g.d is None) != (d.d is None):
            a, b, fac = g.brut, d.brut, F(1)     # calcul sans unité face à un résultat avec unité : mêmes nombres
        elif g.d is not None and d.d is not None:
            stats["unites"] += 1
            ok(g.d == d.d, f"unités incompatibles, {lien}")
            a, b = g.si, d.si
            unite_d = [t[1] for t in rd if t[0] == "unit"]
            fac = UNITES[unite_d[-1]][0] if unite_d else F(1)
        else:
            a, b, fac = g.brut, d.brut, F(1)
        stats["logarithmes"] += any(t in (("op", "㏒"), ("op", "㏑")) for t in rg + rd)
        stats["puissances"] += any(t == ("op", "^") and u == ("op", "(") for r_ in (rg, rd) for t, u in zip(r_, r_[1:]))
        if rel == "=":
            stats["egalites"] += 1
            ok(a == b or abs(a - b) <= abs(b) * F(1, 10 ** 40), f"égalité fausse, {lien}")     # puissances décimales : 60 chiffres
        elif rel == "≈":
            if not nums_d:
                continue
            stats["arrondis"] += 1
            tol = nums_d[-1][1] / 2 * fac
            if any(t[0] == "op" and t[1] in "*/+-" for t in rd):
                # calcul à droite fait sur des valeurs arrondies : erreur relative = somme des demi-pas relatifs de ses nombres non entiers
                rel_ = F(0)
                for j_, t_ in enumerate(rd):
                    if t_[0] == "num" and not t_[1][2] and t_[1][0] != 0 and ("." in t_[1][3] or "e" in t_[1][3]):
                        puiss = rd[j_ + 2][1][0] if rd[j_ + 1:j_ + 2] == [("op", "^")] and j_ + 2 < len(rd) and rd[j_ + 2][0] == "num" else 1
                        rel_ += t_[1][1] / 2 / abs(t_[1][0]) * puiss
                if rel_:
                    tol = abs(b) * rel_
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


def dfr(a, b):
    return f"\\dfrac{{{a}}}{{{b}}}"


def al(*lignes):
    """Bloc de calcul centré, aligné sur « & »."""
    return "$$\n\\begin{aligned}\n" + " \\\\\n".join(lignes) + "\n\\end{aligned}\n$$"


def bloc(ligne):
    return f"$$\n{ligne}\n$$"


def ex_(x):
    """Exponentielle à 60 chiffres."""
    return puiss(E_, x)


LN2, LN3 = ln_(2), ln_(3)
MU, PF, FF = F(1, 10 ** 6), F(1, 10 ** 12), F(1, 10 ** 15)
QE = F(FIG.E_CHARGE)
ok(QE == F(160, 100) / 10 ** 19, "charge élémentaire : 1,60 × 10⁻¹⁹ C")

# rappel du cours et conseils : textes relus, lois vérifiées
RAPPEL = boites(CORPS, "rappel")
ok(len(RAPPEL) == 1, "un seul rappel du cours")
pareil(RAPPEL[0] if RAPPEL else "", '- **Intensité** : l’intensité est le débit de charge, $i = \\dfrac{\\mathrm{d}q}{\\mathrm{d}t}$ ; à intensité constante $I$, la charge reçue pendant $\\Delta t$ vaut $q = I\\,\\Delta t$.\n- **Condensateur** : la charge de l’armature positive est proportionnelle à la tension, $q = C\\,u$, avec $C$ en farads (F). En convention récepteur, $i = C\\,\\dfrac{\\mathrm{d}u}{\\mathrm{d}t}$ : la tension aux bornes d’un condensateur ne peut pas varier brusquement.\n- **Condensateur plan** : $C = \\dfrac{\\varepsilon S}{e}$, où $S$ est la surface des armatures, $e$ leur distance et $\\varepsilon$ la permittivité de l’isolant qui les sépare.\n- **Circuit RC série** : la loi des mailles et la loi d’Ohm, $u_R = R\\,i$, donnent $RC\\,\\dfrac{\\mathrm{d}u}{\\mathrm{d}t} + u = E$ pour la charge sous la tension $E$, et $RC\\,\\dfrac{\\mathrm{d}u}{\\mathrm{d}t} + u = 0$ pour la décharge.\n- **Solutions** : charge d’un condensateur déchargé, $u(t) = E\\left(1 - \\mathrm{e}^{-t/\\tau}\\right)$ ; décharge depuis la tension $U_0$, $u(t) = U_0\\,\\mathrm{e}^{-t/\\tau}$, avec $\\tau = RC$, en secondes.\n- **Temps caractéristique** : à $t = \\tau$, la charge atteint $63$ % de $E$ et la décharge laisse $37$ % de $U_0$ ; la tangente à l’origine coupe l’asymptote à l’instant $\\tau$. Au bout de $5\\tau$, la charge ou la décharge est terminée à plus de $99$ %.', "rappel du cours")
CONSEIL = boites(CORPS, "conseil")
ok(len(CONSEIL) == 1, "un seul encadré de conseils")
pareil(CONSEIL[0] if CONSEIL else "", '- Les exercices vont du **condensateur** au **circuit RC** : la sonde d’humidité d’une jardinière, l’essuie-glace intermittent, le feu arrière d’un vélo qui reste allumé à l’arrêt puis, pour finir, un exercice type bac sur la mémoire vive d’un ordinateur.\n- Cherchez chaque exercice **seul, au brouillon**, puis ouvrez la correction détaillée : elle donne la méthode, chaque étape, le résultat et l’erreur fréquente à éviter.\n- Convertissez les **préfixes** avant tout calcul : $1$ µF $= 10^{-6}$ F, $1$ pF $= 10^{-12}$ F, $1$ kΩ $= 10^{3}$ Ω. Un instant tiré d’une exponentielle se calcule avec le **logarithme népérien**.', "conseils de l’introduction")
for morceau in ("$i = \\dfrac{\\mathrm{d}q}{\\mathrm{d}t}$", "$q = I\\,\\Delta t$", "$q = C\\,u$", "$i = C\\,\\dfrac{\\mathrm{d}u}{\\mathrm{d}t}$",
                "$C = \\dfrac{\\varepsilon S}{e}$", "$u_R = R\\,i$", "$RC\\,\\dfrac{\\mathrm{d}u}{\\mathrm{d}t} + u = E$",
                "$RC\\,\\dfrac{\\mathrm{d}u}{\\mathrm{d}t} + u = 0$", "$u(t) = E\\left(1 - \\mathrm{e}^{-t/\\tau}\\right)$",
                "$u(t) = U_0\\,\\mathrm{e}^{-t/\\tau}$", "$\\tau = RC$", "la charge atteint $63$ % de $E$", "la décharge laisse $37$ % de $U_0$",
                "Au bout de $5\\tau$", "plus de $99$ %"):
    ok(morceau in (RAPPEL[0] if RAPPEL else ""), f"rappel : loi « {morceau[:40]} »")
for morceau in ("$1$ µF $= 10^{-6}$ F", "$1$ pF $= 10^{-12}$ F", "$1$ kΩ $= 10^{3}$ Ω", "**logarithme népérien**"):
    ok(morceau in (CONSEIL[0] if CONSEIL else ""), f"conseils : « {morceau} »")
# lois : 63 % et 37 % à t = τ, 95 % à 3τ, plus de 99 % à 5τ ; 90 % à τ ln 10 ≈ 2,3 τ
ok(arr(100 * (1 - ex_(-1)), 0) == 63 and arr(100 * ex_(-1), 0) == 37 and arr(100 * (1 - ex_(-3)), 0) == 95 and 1 - ex_(-5) > F(99, 100)
   and arr(ln_(10), 1) == F(23, 10) and abs(ex_(-ln_(10)) - F(1, 10)) < F(1, 10 ** 40), "lois de la charge et de la décharge")

# ---------------------------------------------------------------- Exercice 1 : la sonde d'humidité d'une jardinière
I1, U1, CS1, CA1, SE1, DT1, CAIR1, EPSE1 = (F(FIG.EX1_I), F(FIG.EX1_U), F(FIG.EX1_C_SEC), F(FIG.EX1_C_ARROSEE), F(FIG.EX1_SEUIL), F(FIG.EX1_DT),
                                            F(FIG.EX1_C_AIR), F(FIG.EX1_EPS_EAU))
Q1 = CS1 * PF * U1
DTS1, DTA1 = CS1 * PF * U1 / I1 / MU, CA1 * PF * U1 / I1 / MU
CJ1 = I1 * DT1 * MU / U1 / PF
EJ1 = CJ1 / CAIR1
ok(FIG.EX1_Q_SEC == Q1 and FIG.EX1_DT_SEC == DTS1 and FIG.EX1_DT_ARROSEE == DTA1 and FIG.EX1_C_AUJ == CJ1
   and FIG.EX1_EPS == {"air": 1, "sec": CS1 / CAIR1, "auj": EJ1, "arrosee": CA1 / CAIR1, "eau": EPSE1}, "Ex1 : grandeurs calculées par figures.py")
# réalité : sondes capacitives de quelques dizaines à quelques centaines de pF ; permittivité relative de l'eau ≈ 80 (78,4 à 25 °C), d'une terre
# sèche 3 à 5, d'une terre humide 15 à 30 ; courant de charge de quelques µA ; mesure en quelques dizaines de µs
ok(EPSE1 == 80 and 3 <= CS1 / CAIR1 <= 6 and 15 <= EJ1 <= 30 and 15 <= CA1 / CAIR1 <= 30 and CS1 < SE1 < CJ1 < CA1 and I1 == 5 * MU,
   "Ex1 : données réelles (permittivités, seuil entre la terre sèche et la terre arrosée)")
pareil(contexte(1), "Un système d’arrosage automatique surveille la terre d’une jardinière avec une sonde capacitive : deux pistes de cuivre, côte à "
       "côte sur une petite carte et recouvertes d’un vernis isolant, forment les armatures d’un condensateur ; la terre qui les entoure joue le "
       "rôle d’isolant. L’eau a une permittivité bien plus grande que la terre sèche : plus la terre est humide, plus la capacité $C$ de la sonde "
       f"est grande.\n\nPour mesurer cette capacité, un module électronique charge la sonde, initialement déchargée, avec un courant d’intensité "
       f"constante $I = {fr(I1 / MU, 1)}$ µA. Il mesure la durée $\\Delta t$ nécessaire pour que la tension $u$ aux bornes de la sonde atteigne "
       f"${fr(U1)}$ V, puis il la décharge et recommence. Aujourd’hui, il affiche $\\Delta t = {fr(DT1)}$ µs.\n\n[IMAGE_1]\n\nDonnées : capacité de la "
       f"sonde dans la terre sèche, ${fr(CS1)}$ pF ; dans la terre bien arrosée, ${fr(CA1)}$ pF ; l’arrosage se déclenche quand la capacité devient "
       f"inférieure à ${fr(SE1)}$ pF ; capacité de la sonde dans l’air, ${fr(CAIR1)}$ pF ; permittivité de l’eau : environ ${fr(EPSE1)}\\,\\varepsilon_0$ ; "
       "$1$ pF $= 10^{-12}$ F.", "Ex1 : énoncé")
pareil(posees(1), [f"1. Calculer la charge $q$ portée par la piste positive de la sonde, dans la terre sèche, quand la tension à ses bornes vaut ${fr(U1)}$ V.",
                   "2. Montrer que, pendant la mesure, la tension aux bornes de la sonde est proportionnelle au temps. Calculer la durée $\\Delta t$ "
                   "affichée dans la terre sèche, puis dans la terre bien arrosée.",
                   "3. Calculer la capacité de la sonde aujourd’hui. L’arrosage va-t-il se déclencher ?",
                   "4. La sonde se comporte comme un condensateur plan, $C = \\dfrac{\\varepsilon S}{e}$, dont seule la permittivité $\\varepsilon$ de "
                   "l’isolant change. Exprimer la permittivité de la terre aujourd’hui en fonction de $\\varepsilon_0$, puis expliquer pourquoi elle "
                   "augmente quand on arrose."], "Ex1 : questions")
pareil(etapes(1, 1), [f"$C = {fr(CS1)}$ pF $= {fr(CS1)} \\times 10^{{-12}}$ F.",
                      al(f"q &= C\\,u = {fr(CS1)} \\times 10^{{-12}} \\times {fr(U1)}", f"&= {sci(Q1, 2)}\\ \\text{{C}}")], "Ex1 Q1 : étapes")
pareil(resultat(1, 1), f"Dans la terre sèche, sous ${fr(U1)}$ V, la piste positive porte $q = {sci(Q1, 2)}$ C et la piste négative $-{sci(Q1, 2)}$ C.",
       "Ex1 Q1 : résultat")
pareil(erreur(1, 1), f"Oublier de convertir les picofarads : ${fr(CS1)} \\times {fr(U1)} = {fr(CS1 * U1)}$ C, une charge colossale pour une sonde de "
       "jardin. $1$ pF vaut $10^{-12}$ F.", "Ex1 Q1 : erreur fréquente")
ok(arr_sci(Q1, 2) == Q1 and CS1 * U1 / Q1 == 10 ** 12, "Ex1 Q1 : charge exacte ; l’erreur donne 10¹² fois trop")
pareil(etapes(1, 2), ["$q = I\\,t$ et $q = C\\,u$ donnent :\n" + bloc("u = \\dfrac{I\\,t}{C}")
                      + "\n$I$ et $C$ sont constants : $u$ est proportionnelle à $t$, sa courbe est une droite qui passe par l’origine.",
                      f"La tension atteint ${fr(U1)}$ V à l’instant $\\Delta t = \\dfrac{{C\\,u}}{{I}}$. Dans la terre sèche :\n"
                      + al(f"\\Delta t &= {dfr(f'{fr(CS1)} \\times 10^{{-12}} \\times {fr(U1)}', f'{fr(I1 / MU, 1)} \\times 10^{{-6}}')}",
                           f"&= {sci(DTS1 * MU, 1)}\\ \\text{{s}} = {fr(DTS1)}\\ \\text{{µs}}")
                      + f"\nDans la terre bien arrosée, la capacité est ${fr(CA1 / CS1)}$ fois plus grande, donc la durée aussi : "
                        f"${fr(CA1 / CS1)} \\times {fr(DTS1)} = {fr(DTA1)}$ µs."], "Ex1 Q2 : étapes")
pareil(resultat(1, 2), "Pendant la mesure, $u = \\dfrac{I\\,t}{C}$ : la tension croît proportionnellement au temps. Le module affiche "
       f"$\\Delta t = {fr(DTS1)}$ µs dans la terre sèche et $\\Delta t = {fr(DTA1)}$ µs dans la terre bien arrosée : la durée mesurée est "
       "proportionnelle à la capacité.", "Ex1 Q2 : résultat")
pareil(erreur(1, 2), "Utiliser la loi de charge exponentielle $u = E\\left(1 - \\mathrm{e}^{-t/\\tau}\\right)$ : elle décrit la charge sous une tension "
       f"constante, à travers une résistance. Ici, l’intensité est imposée : la charge reçue en ${fr(DTS1)}$ µs, ${fr(I1 / MU, 1)} \\times 10^{{-6}} \\times "
       f"{fr(DTS1)} \\times 10^{{-6}} = {sci(I1 * DTS1 * MU, 2)}$ C, est celle de la question 1.", "Ex1 Q2 : erreur fréquente")
ok(I1 * DTS1 * MU == Q1 and DTA1 / DTS1 == CA1 / CS1 and arr_sci(DTS1 * MU, 1) == DTS1 * MU, "Ex1 Q2 : même charge qu’à la question 1 ; durées proportionnelles")
pareil(etapes(1, 3), [al(f"C &= {dfr(f'{fr(I1 / MU, 1)} \\times 10^{{-6}} \\times {fr(DT1)} \\times 10^{{-6}}', fr(U1))}",
                         f"&= {sci(CJ1 * PF, 1)}\\ \\text{{F}} = {fr(CJ1)}\\ \\text{{pF}}"),
                      f"${fr(CJ1)}$ pF $> {fr(SE1)}$ pF : la capacité est au-dessus du seuil d’arrosage. Elle se situe entre celle de la terre sèche, "
                      f"${fr(CS1)}$ pF, et celle de la terre bien arrosée, ${fr(CA1)}$ pF."], "Ex1 Q3 : étapes")
pareil(resultat(1, 3), f"Aujourd’hui, $C = {fr(CJ1)}$ pF : la terre est encore assez humide, l’arrosage ne se déclenche pas.", "Ex1 Q3 : résultat")
ERR13 = I1 * DT1 / U1
pareil(erreur(1, 3), f"Garder $\\Delta t$ en microsecondes : ${dfr(f'{fr(I1 / MU, 1)} \\times 10^{{-6}} \\times {fr(DT1)}', fr(U1))} = {sci(ERR13, 1)}$ F, un "
       "million de fois trop. Toutes les grandeurs doivent être en unités du Système international : "
       f"${fr(DT1)}$ µs $= {fr(DT1)} \\times 10^{{-6}}$ s.", "Ex1 Q3 : erreur fréquente")
ok(ERR13 / (CJ1 * PF) == 10 ** 6 and arr_sci(CJ1 * PF, 1) == CJ1 * PF, "Ex1 Q3 : un million de fois trop")
pareil(etapes(1, 4), [bloc(f"\\dfrac{{\\varepsilon}}{{\\varepsilon_0}} = \\dfrac{{C}}{{C_{{\\text{{air}}}}}} = {dfr(fr(CJ1), fr(CAIR1))} = {fr(EJ1)}"),
                      f"Dans la terre sèche, ${dfr(fr(CS1), fr(CAIR1))} = {fr(CS1 / CAIR1)}$ : la permittivité vaut ${fr(CS1 / CAIR1)}\\,\\varepsilon_0$. Celle "
                      f"de l’eau, environ ${fr(EPSE1)}\\,\\varepsilon_0$, est bien plus grande : l’eau que retient la terre augmente sa permittivité."],
        "Ex1 Q4 : étapes")
pareil(resultat(1, 4), f"Aujourd’hui, la permittivité de la terre vaut ${fr(EJ1)}\\,\\varepsilon_0$, contre ${fr(CS1 / CAIR1)}\\,\\varepsilon_0$ pour la terre "
       f"sèche. L’eau a une permittivité très grande, environ ${fr(EPSE1)}\\,\\varepsilon_0$ : plus la terre en contient, plus sa permittivité, donc la "
       "capacité de la sonde, augmente.", "Ex1 Q4 : résultat")
pareil(erreur(1, 4), "Croire que la capacité augmente parce que l’eau conduit le courant d’une piste à l’autre : le vernis isolant l’en empêche. C’est la "
       f"permittivité qui change : dans la terre bien arrosée, ${dfr(fr(CA1), fr(CAIR1))} = {fr(CA1 / CAIR1)}$, d’où une permittivité de "
       f"${fr(CA1 / CAIR1)}\\,\\varepsilon_0$.", "Ex1 Q4 : erreur fréquente")
ok(CS1 / CAIR1 < EJ1 < CA1 / CAIR1 < EPSE1, "Ex1 Q4 : la permittivité monte vers celle de l’eau quand on arrose")

# ---------------------------------------------------------------- Exercice 2 : l'essuie-glace intermittent
E2, C2, R2, US2, RMIN2, RMAX2, P2 = (F(FIG.EX2_E), F(FIG.EX2_C), F(FIG.EX2_R), F(FIG.EX2_US), F(FIG.EX2_R_MIN), F(FIG.EX2_R_MAX),
                                     F(FIG.EX2_PAUSE))
TAU2 = R2 * 1000 * C2 * MU
UTAU2 = E2 * (1 - ex_(-1))
ok(E2 / (E2 - US2) == 3, "Ex2 : seuil aux deux tiers de E, d’où ln 3")
TS2 = TAU2 * LN3
TMIN2, TMAX2 = RMIN2 * 1000 * C2 * MU * LN3, RMAX2 * 1000 * C2 * MU * LN3
RP2 = P2 / (C2 * MU * LN3)
ok(abs(FIG.EX2_TAU - float(TAU2)) < 1e-12 and abs(FIG.EX2_U_TAU - float(UTAU2)) < 1e-12 and abs(FIG.EX2_TS - float(TS2)) < 1e-12
   and abs(FIG.EX2_TS_MIN - float(TMIN2)) < 1e-12 and abs(FIG.EX2_TS_MAX - float(TMAX2)) < 1e-12 and abs(FIG.EX2_R_PAUSE - float(RP2 / 1000)) < 1e-9,
   "Ex2 : grandeurs calculées par figures.py")
# réalité : batterie de voiture de 12 V ; essuie-glace intermittent de Robert Kearns (brevet déposé en 1964) ; pauses réglables de quelques secondes
# à une vingtaine de secondes
ok(E2 == 12 and 1 < TMIN2 < 3 and 15 < TMAX2 < 30 and RMIN2 < RP2 / 1000 < RMAX2 and TAU2 < TS2 < 2 * TAU2, "Ex2 : données réelles, pause dans la plage")
pareil(contexte(2), "Par petite pluie, un essuie-glace qui balaie sans arrêt use ses balais et gêne le conducteur. Dans les années 1960, l’inventeur "
       "américain Robert Kearns met au point un essuie-glace intermittent, qui marque une pause entre deux balayages ; son principe repose sur la charge "
       "d’un condensateur.\n\nOn modélise le montage par le circuit ci-dessous : la batterie de la voiture, de tension "
       f"$E = {fr(E2)}$ V, charge un condensateur de capacité $C = {fr(C2)}$ µF à travers une résistance réglable $R$. Au début de la pause, à $t = 0$, "
       f"le condensateur est déchargé. Quand la tension $u$ à ses bornes atteint $u_s = {fr(US2, 1)}$ V, le déclencheur commande un balayage et "
       "décharge aussitôt le condensateur : une nouvelle pause commence.\n\n[IMAGE_6]", "Ex2 : énoncé")
pareil(posees(2), ["1. Établir l’équation différentielle vérifiée par la tension $u$ pendant la pause.",
                   "2. Vérifier que $u(t) = E\\left(1 - \\mathrm{e}^{-t/\\tau}\\right)$, avec $\\tau = RC$, est solution de cette équation et respecte la "
                   f"condition initiale. Calculer $\\tau$ pour $R = {fr(R2)}$ kΩ.",
                   "3. Calculer la durée $t_s$ de la pause pour ce réglage.",
                   f"4. Le conducteur peut régler $R$ de ${fr(RMIN2)}$ kΩ à ${fr(RMAX2)}$ kΩ. Calculer la pause la plus courte et la plus longue, puis la "
                   f"résistance qui donne une pause de ${fr(P2)}$ s."], "Ex2 : questions")
pareil(etapes(2, 1), ["La tension de la batterie se partage entre la résistance et le condensateur : $E = u_R + u$.",
                      "$u_R = R\\,i = RC\\,\\dfrac{\\mathrm{d}u}{\\mathrm{d}t}$, donc :\n" + bloc("RC\\,\\dfrac{\\mathrm{d}u}{\\mathrm{d}t} + u = E")],
        "Ex2 Q1 : étapes")
pareil(resultat(2, 1), "Pendant la pause, la tension aux bornes du condensateur vérifie $RC\\,\\dfrac{\\mathrm{d}u}{\\mathrm{d}t} + u = E$.", "Ex2 Q1 : résultat")
pareil(erreur(2, 1), "Écrire $i = C\\,u$ : c’est la charge, pas l’intensité, qui est proportionnelle à $u$. Au début de la pause, $u = 0$ : toute la tension "
       f"est aux bornes de la résistance, et l’intensité vaut $\\dfrac{{E}}{{R}} = {dfr(fr(E2), f'{fr(R2)} \\times 10^{{3}}')} \\approx "
       f"{sci(E2 / (R2 * 1000), 1)}$ A alors que $C\\,u$ est nul.", "Ex2 Q1 : erreur fréquente")
pareil(etapes(2, 2), ["$\\dfrac{\\mathrm{d}u}{\\mathrm{d}t} = \\dfrac{E}{\\tau}\\,\\mathrm{e}^{-t/\\tau}$, donc, avec $\\tau = RC$ :\n"
                      + al("RC\\,\\dfrac{\\mathrm{d}u}{\\mathrm{d}t} + u &= E\\,\\mathrm{e}^{-t/\\tau} + E - E\\,\\mathrm{e}^{-t/\\tau}", "&= E"),
                      bloc("u(0) = E\\left(1 - \\mathrm{e}^{0}\\right) = E \\times (1 - 1) = 0") + "\nLe condensateur est bien déchargé à $t = 0$.",
                      al(f"\\tau &= RC = {fr(R2)} \\times 10^{{3}} \\times {fr(C2)} \\times 10^{{-6}}", f"&= {fr(TAU2)}\\ \\text{{s}}")], "Ex2 Q2 : étapes")
pareil(resultat(2, 2), "$u(t) = E\\left(1 - \\mathrm{e}^{-t/\\tau}\\right)$ vérifie l’équation différentielle et la condition initiale. Pour "
       f"$R = {fr(R2)}$ kΩ, $\\tau = {fr(TAU2)}$ s : à cet instant, la tension atteint $63$ % de $E$, environ ${fr(UTAU2, 1)}$ V.", "Ex2 Q2 : résultat")
pareil(erreur(2, 2), f"Oublier les préfixes : ${fr(R2)} \\times {fr(C2)} = {fr(R2 * C2)}$ s, plus d’une heure de pause. Les kilohms et les microfarads se "
       f"convertissent : ${fr(R2)}$ kΩ $= {fr(R2)} \\times 10^{{3}}$ Ω et ${fr(C2)}$ µF $= {fr(C2)} \\times 10^{{-6}}$ F.", "Ex2 Q2 : erreur fréquente")
ok(R2 * C2 > 3600 and R2 * C2 / TAU2 == 1000, "Ex2 Q2 : plus d’une heure, mille fois trop")
pareil(etapes(2, 3), [bloc(f"\\mathrm{{e}}^{{-t_s/\\tau}} = 1 - \\dfrac{{u_s}}{{E}} = 1 - {dfr(fr(US2, 1), fr(E2))} = \\dfrac{{1}}{{3}}"),
                      "$-\\dfrac{t_s}{\\tau} = \\ln \\dfrac{1}{3} = -\\ln 3$, donc :\n"
                      + bloc(f"t_s = \\tau \\ln 3 = {fr(TAU2)} \\times \\ln 3 \\approx {fr(TS2, 1)}\\ \\text{{s}}")], "Ex2 Q3 : étapes")
pareil(resultat(2, 3), f"Pour $R = {fr(R2)}$ kΩ, la pause dure $t_s = \\tau \\ln 3 \\approx {fr(TS2, 1)}$ s : un peu plus que $\\tau$, car le seuil, "
       f"${fr(US2, 1)}$ V, dépasse les $63$ % de $E$.", "Ex2 Q3 : résultat")
ok(US2 > UTAU2 and TAU2 < TS2, "Ex2 Q3 : seuil au-dessus de 63 % de E, pause un peu plus longue que τ")
pareil(erreur(2, 3), f"Prendre le logarithme décimal : ${fr(TAU2)} \\times \\log 3 \\approx {fr(TAU2 * lg(3), 1)}$ s. La solution contient l’exponentielle de "
       f"base $\\mathrm{{e}}$ : on utilise le logarithme népérien, $\\ln 3 \\approx {fr(LN3, 2)}$.", "Ex2 Q3 : erreur fréquente")
pareil(etapes(2, 4), [al(f"t_{{\\text{{min}}}} &= {fr(RMIN2)} \\times 10^{{3}} \\times {fr(C2)} \\times 10^{{-6}} \\times \\ln 3", f"&\\approx {fr(TMIN2, 1)}\\ \\text{{s}}",
                         f"t_{{\\text{{max}}}} &= {fr(RMAX2)} \\times 10^{{3}} \\times {fr(C2)} \\times 10^{{-6}} \\times \\ln 3", f"&\\approx {fr(TMAX2, 1)}\\ \\text{{s}}"),
                      al(f"R &= \\dfrac{{t_s}}{{C \\ln 3}} = {dfr(fr(P2), f'{fr(C2)} \\times 10^{{-6}} \\times \\ln 3')}", f"&\\approx {sci(RP2, 1)}\\ \\Omega")],
        "Ex2 Q4 : étapes")
pareil(resultat(2, 4), f"Le conducteur peut régler la pause d’environ ${fr(TMIN2, 1)}$ s à ${fr(TMAX2, 1)}$ s. Une pause de ${fr(P2)}$ s demande "
       f"$R \\approx {fr(arr_sci(RP2, 1) / 1000)}$ kΩ.", "Ex2 Q4 : résultat")
pareil(erreur(2, 4), "Croire qu’une batterie de tension plus grande allonge la pause : $t_s = RC \\ln \\dfrac{E}{E - u_s}$ ne dépend que du rapport "
       f"$\\dfrac{{u_s}}{{E}}$. Avec $E = {fr(2 * E2)}$ V et un seuil de ${fr(2 * US2)}$ V, ${dfr(fr(2 * E2), f'{fr(2 * E2)} - {fr(2 * US2)}')} = "
       f"{fr(2 * E2 / (2 * E2 - 2 * US2))}$ : la pause ne change pas. C’est $R$ ou $C$ qu’il faut modifier.", "Ex2 Q4 : erreur fréquente")
ok(2 * E2 / (2 * E2 - 2 * US2) == E2 / (E2 - US2), "Ex2 Q4 : même rapport, même pause")

# ---------------------------------------------------------------- Exercice 3 : le feu arrière qui reste allumé à l'arrêt
C3, U03, US3, TAU3 = F(FIG.EX3_C), F(FIG.EX3_U0), F(FIG.EX3_US), F(FIG.EX3_TAU)
R3 = TAU3 / C3
UT3 = U03 * ex_(-1)
I03 = -U03 / R3
IT3 = I03 * ex_(-1)
D3 = TAU3 * ln_(U03 / US3)
L63 = TAU3 * ln_(1 / F(63, 100))                       # lecture fausse : instant où u = 63 % de U₀
ok(FIG.EX3_R == float(R3) and abs(FIG.EX3_U_TAU - float(UT3)) < 1e-12 and abs(FIG.EX3_I0 - float(I03 * 1000)) < 1e-12
   and abs(FIG.EX3_I_TAU - float(IT3 * 1000)) < 1e-12 and abs(FIG.EX3_DUREE - float(D3)) < 1e-9, "Ex3 : grandeurs calculées par figures.py")
# réalité : feux arrière à dynamo avec éclairage à l'arrêt (condensateur de 0,5 à 1 F sous 5 V environ) ; au moins 4 minutes d'éclairage à l'arrêt
ok(C3 == 1 and U03 == 5 and 4 * 60 <= D3 < 5 * 60 and 100 < R3 < 1000, "Ex3 : données réelles, un peu plus de 4 minutes")
pareil(contexte(3), "Certains vélos sont éclairés par une dynamo, entraînée par la roue : à l’arrêt, à un feu rouge, l’éclairage s’éteindrait. Pour que le "
       f"cycliste reste visible, le feu arrière contient un condensateur de grande capacité, $C = {fr(C3, 1)}$ F. Pendant que le vélo roule, la dynamo le "
       f"charge sous $U_0 = {fr(U03, 1)}$ V. Dès que le vélo s’arrête, le condensateur se décharge dans le feu, que l’on modélise par une résistance "
       "$R$.\n\nUn élève a enregistré la tension $u$ aux bornes du condensateur à partir de l’arrêt du vélo, à $t = 0$.\n\n[IMAGE_11]\n\nLe feu reste "
       f"bien visible tant que $u \\geqslant {fr(US3, 1)}$ V. Le fabricant annonce un éclairage à l’arrêt d’environ $4$ minutes.", "Ex3 : énoncé")
pareil(posees(3), ["1. Établir l’équation différentielle vérifiée par $u$ pendant la décharge, puis vérifier que $u(t) = U_0\\,\\mathrm{e}^{-t/\\tau}$, "
                   "avec $\\tau = RC$, en est la solution.",
                   "2. Déterminer graphiquement le temps caractéristique $\\tau$, puis la résistance $R$ du feu.",
                   "3. On oriente le courant vers l’armature positive du condensateur, en convention récepteur. Exprimer l’intensité $i(t)$, puis "
                   "calculer sa valeur à $t = 0$. Interpréter son signe.",
                   "4. Calculer la durée pendant laquelle le feu reste bien visible. Le fabricant dit-il vrai ?"], "Ex3 : questions")
pareil(etapes(3, 1), ["Sans générateur, la somme des tensions de la maille est nulle : $u + u_R = 0$, avec "
                      "$u_R = R\\,i = RC\\,\\dfrac{\\mathrm{d}u}{\\mathrm{d}t}$. Donc :\n" + bloc("RC\\,\\dfrac{\\mathrm{d}u}{\\mathrm{d}t} + u = 0"),
                      "$\\dfrac{\\mathrm{d}u}{\\mathrm{d}t} = -\\dfrac{U_0}{\\tau}\\,\\mathrm{e}^{-t/\\tau}$, donc, avec $\\tau = RC$ :\n"
                      + al("RC\\,\\dfrac{\\mathrm{d}u}{\\mathrm{d}t} + u &= -U_0\\,\\mathrm{e}^{-t/\\tau} + U_0\\,\\mathrm{e}^{-t/\\tau}", "&= 0")
                      + "\nComme $\\mathrm{e}^{0} = 1$, la solution vaut $U_0$ à $t = 0$ : la condition initiale est respectée."], "Ex3 Q1 : étapes")
pareil(resultat(3, 1), "Pendant la décharge, $RC\\,\\dfrac{\\mathrm{d}u}{\\mathrm{d}t} + u = 0$, et $u(t) = U_0\\,\\mathrm{e}^{-t/\\tau}$ en est la solution qui "
       "vaut $U_0$ à l’arrêt du vélo.", "Ex3 Q1 : résultat")
pareil(erreur(3, 1), "Garder un second membre : $RC\\,\\dfrac{\\mathrm{d}u}{\\mathrm{d}t} + u = U_0$ admet la solution constante "
       f"$u = U_0 = {fr(U03, 1)}$ V, un feu qui ne s’éteindrait jamais. Sans générateur dans la maille, le second membre est nul : $u$ tend vers $0$.",
       "Ex3 Q1 : erreur fréquente")
pareil(etapes(3, 2), [f"La tension vaut ${fr(U03, 1)} \\times \\mathrm{{e}}^{{-1}} \\approx {fr(UT3, 2)}$ V à $t = {fr(TAU3)}$ s, et la tangente à l’origine "
                      f"coupe l’axe des temps au même instant : $\\tau = {fr(TAU3)}$ s.",
                      bloc(f"R = \\dfrac{{\\tau}}{{C}} = {dfr(fr(TAU3), fr(C3, 1))} = {fr(R3)}\\ \\Omega")], "Ex3 Q2 : étapes")
pareil(resultat(3, 2), f"Le temps caractéristique vaut $\\tau = {fr(TAU3)}$ s et la résistance du feu $R = {fr(R3)}$ Ω.", "Ex3 Q2 : résultat")
pareil(erreur(3, 2), f"Chercher l’instant où $u = 0{{,}}63 \\times {fr(U03, 1)} \\approx {fr(F(63, 100) * U03, 1)}$ V : on lirait environ ${fr(L63, 0)}$ s au lieu "
       f"de ${fr(TAU3)}$ s. Les $63$ % concernent la charge ; en décharge, à $t = \\tau$, il reste $37$ % de la tension initiale.", "Ex3 Q2 : erreur fréquente")
ok(L63 < TAU3 / 2 and arr(L63, 0) == 125, "Ex3 Q2 : la lecture à 63 % donne environ 125 s")
pareil(etapes(3, 3), [al("i &= C\\,\\dfrac{\\mathrm{d}u}{\\mathrm{d}t} = -\\dfrac{C\\,U_0}{\\tau}\\,\\mathrm{e}^{-t/\\tau}", "&= -\\dfrac{U_0}{R}\\,\\mathrm{e}^{-t/\\tau}"),
                      al(f"i(0) &= -\\dfrac{{U_0}}{{R}} = -{dfr(fr(U03, 1), fr(R3))}",
                         f"&\\approx -{sci(-I03, 2)}\\ \\text{{A}} = -{fr(-I03 * 1000, 1)}\\ \\text{{mA}}")], "Ex3 Q3 : étapes")
ok(arr_sci(-I03, 2) * 1000 == arr(-I03 * 1000, 1), "Ex3 Q3 : même arrondi en ampères et en milliampères")
pareil(resultat(3, 3), f"$i(t) = -\\dfrac{{U_0}}{{R}}\\,\\mathrm{{e}}^{{-t/\\tau}}$ ; à l’arrêt, $i(0) \\approx -{fr(-I03 * 1000, 1)}$ mA. L’intensité est "
       "négative : le courant circule dans le sens contraire de celui choisi, il sort de l’armature positive. Le condensateur se décharge, et "
       "l’intensité décroît en valeur absolue comme la tension.", "Ex3 Q3 : résultat")
pareil(erreur(3, 3), f"Oublier le signe moins et conclure que le condensateur se charge. Sa charge $q = C\\,u$ diminue au contraire : ${fr(C3, 1)} \\times "
       f"{fr(U03, 1)} = {fr(C3 * U03, 1)}$ C à l’arrêt, ${fr(C3, 1)} \\times {fr(UT3, 2)} = {fr(C3 * arr(UT3, 2), 2)}$ C au bout de ${fr(TAU3)}$ s.",
       "Ex3 Q3 : erreur fréquente")
pareil(etapes(3, 4), [bloc(f"\\mathrm{{e}}^{{-t/\\tau}} = {dfr(fr(US3, 1), fr(U03, 1))} = {fr(US3 / U03, 2)}"),
                      bloc(f"t = \\tau \\ln {dfr(fr(U03, 1), fr(US3, 1))} = {fr(TAU3)} \\times \\ln {fr(U03 / US3)} \\approx {fr(D3, 0)}\\ \\text{{s}}")],
        "Ex3 Q4 : étapes")
pareil(resultat(3, 4), f"Le feu reste bien visible pendant environ ${fr(D3, 0)}$ s, un peu plus de $4$ minutes : l’annonce du fabricant est exacte.",
       "Ex3 Q4 : résultat")
ERR34 = TAU3 * (U03 - US3) / U03
pareil(erreur(3, 4), "Suivre la tangente à l’origine, comme si la tension baissait à vitesse constante : elle atteindrait "
       f"${fr(US3, 1)}$ V au bout de ${fr(TAU3)} \\times {dfr(f'{fr(U03, 1)} - {fr(US3, 1)}', fr(U03, 1))} = {fr(ERR34)}$ s. La décharge ralentit au fil "
       "du temps : il faut la loi exponentielle.", "Ex3 Q4 : erreur fréquente")
ok(ERR34 < D3, "Ex3 Q4 : la tangente sous-estime la durée")

# ---------------------------------------------------------------- Exercice 4 : la mémoire vive d'un ordinateur (type bac)
C4, E4, RT4, RF4, US4, RAF4, RAFC4, T4, T4C = (F(FIG.EX4_C), F(FIG.EX4_E), F(FIG.EX4_RT), F(FIG.EX4_RF), F(FIG.EX4_US), F(FIG.EX4_RAFR),
                                              F(FIG.EX4_RAFR_CHAUD), FIG.EX4_T, FIG.EX4_T_CHAUD)
Q4 = C4 * FF * E4
N4 = Q4 / QE
TAU4 = RT4 * 1000 * C4 * FF
U54 = E4 * (1 - ex_(-5))
TF4 = RF4 * C4 * FF
TL4 = TF4 * ln_(E4 / US4)
UR4 = E4 * ex_(-RAF4 / 1000 / TF4)
TF95 = TF4 / 2
TL95 = TF95 * ln_(E4 / US4)
UR95 = E4 * ex_(-RAFC4 / 1000 / TF95)
ok(FIG.EX4_Q == Q4 and FIG.EX4_N == N4 and abs(FIG.EX4_TAU_E - float(TAU4 * 10 ** 9)) < 1e-12 and abs(FIG.EX4_TAU_F - float(TF4 * 1000)) < 1e-9
   and abs(FIG.EX4_TLIM - float(TL4 * 1000)) < 1e-9 and abs(FIG.EX4_U_RAFR - float(UR4)) < 1e-12 and abs(FIG.EX4_TAU_CHAUD - float(TF95 * 1000)) < 1e-9
   and abs(FIG.EX4_TLIM_CHAUD - float(TL95 * 1000)) < 1e-9, "Ex4 : grandeurs calculées par figures.py")
# réalité : condensateur de cellule de 10 à 30 fF ; tension de 1,2 V (DDR4) ; rafraîchissement toutes les 64 ms (norme JEDEC), 32 ms entre 85 et
# 95 °C ; temps de rétention divisé par deux environ tous les 10 °C ; seuil de lecture à la moitié de la tension
ok(10 <= C4 <= 30 and E4 == F(12, 10) and RAF4 == 64 and RAFC4 * 2 == RAF4 and T4 == 85 and T4C - T4 == 10 and US4 * 2 == E4
   and TL95 < RAFC4 / 1000 * 2 and RAFC4 / 1000 < TL95 < RAF4 / 1000 < TL4, "Ex4 : données réelles ; 64 ms suffit à 85 °C, pas à 95 °C, 32 ms suffit")
ok(N4 == 150000 and TAU4 * 5 < F(1, 10 ** 9) and TF4 / TAU4 > 10 ** 8, "Ex4 : cent cinquante mille électrons ; écriture en moins d’une nanoseconde")
pareil(contexte(4), f"**Document 1 : une cellule de mémoire vive**\n\nLa mémoire vive d’un ordinateur stocke chaque bit dans une cellule formée d’un minuscule "
       f"condensateur, de capacité $C = {fr(C4)}$ fF, et d’un transistor qui joue le rôle d’interrupteur. Un bit $1$ correspond à un condensateur chargé "
       f"sous $E = {fr(E4)}$ V, un bit $0$ à un condensateur déchargé.\n\n**Document 2 : l’écriture d’un bit**\n\nPour écrire un bit $1$, la ligne de mot "
       f"ferme le transistor : le condensateur, déchargé, se charge sous $E = {fr(E4)}$ V par la ligne de bit, à travers le transistor, qui se comporte "
       f"alors comme une résistance $R_T = {fr(RT4, 1)}$ kΩ.\n\n**Document 3 : les fuites**\n\nTransistor ouvert, le condensateur se décharge lentement : "
       f"on modélise ces fuites par une résistance $R_f = {sci(RF4, 1)}$ Ω branchée entre ses armatures, pour la cellule la plus fragile d’une barrette "
       f"à ${T4}$ °C. Le bit $1$ est lu correctement tant que la tension $u$ aux bornes du condensateur reste supérieure à ${fr(US4, 2)}$ V.\n\n"
       f"**Document 4 : le rafraîchissement**\n\nPour ne pas perdre les données, l’ordinateur relit et réécrit chaque cellule toutes les ${fr(RAF4)}$ ms : "
       f"c’est le rafraîchissement. Au-delà de ${T4}$ °C, la norme impose de rafraîchir toutes les ${fr(RAFC4)}$ ms. La résistance de fuite est environ "
       f"divisée par deux quand la température augmente de ${T4C - T4}$ °C.\n\n[IMAGE_16]\n\nDonnées : charge élémentaire, $e = {sci(QE, 2)}$ C ; "
       "$1$ fF $= 10^{-15}$ F.", "Ex4 : énoncé")
pareil(posees(4), ["1. Calculer la charge du condensateur d’une cellule qui stocke un bit $1$, puis le nombre d’électrons qui ont quitté son armature "
                   "positive.",
                   "2. Calculer le temps caractéristique de l’écriture d’un bit et montrer qu’elle dure moins d’une nanoseconde.",
                   "3. Établir l’équation différentielle vérifiée par $u$ pendant les fuites et donner sa solution. Calculer le temps caractéristique "
                   f"$\\tau_f$ des fuites, puis l’instant où le bit $1$ serait perdu. Un rafraîchissement toutes les ${fr(RAF4)}$ ms suffit-il ?",
                   f"4. À ${T4C}$ °C, la cellule perdrait-elle son bit avec un rafraîchissement toutes les ${fr(RAF4)}$ ms ? Justifier la règle des "
                   f"${fr(RAFC4)}$ ms."], "Ex4 : questions")
pareil(etapes(4, 1), [al(f"q &= C\\,E = {fr(C4)} \\times 10^{{-15}} \\times {fr(E4)}", f"&= {sci(Q4, 1)}\\ \\text{{C}}"),
                      bloc(f"N = \\dfrac{{q}}{{e}} = {dfr(sci(Q4, 1), sci(QE, 2))} = {sci(N4, 1)}")], "Ex4 Q1 : étapes")
pareil(resultat(4, 1), f"Un bit $1$ correspond à une charge $q = {sci(Q4, 1)}$ C : ${sci(N4, 1)}$ électrons, cent cinquante mille, ont quitté l’armature "
       "positive pour stocker un seul bit.", "Ex4 Q1 : résultat")
ERR41 = C4 * E4 / QE
pareil(erreur(4, 1), f"Oublier les femtofarads : ${fr(C4)} \\times {fr(E4)} = {fr(C4 * E4)}$ C, et ${dfr(fr(C4 * E4), sci(QE, 2))} = {sci(ERR41, 1)}$ électrons "
       "pour un seul bit, une absurdité. $1$ fF vaut $10^{-15}$ F.", "Ex4 Q1 : erreur fréquente")
ok(arr_sci(Q4, 1) == Q4 and arr_sci(N4, 1) == N4 and arr_sci(ERR41, 1) == ERR41 and ERR41 / N4 == 10 ** 15, "Ex4 Q1 : valeurs exactes ; 10¹⁵ fois trop")
pareil(etapes(4, 2), [al(f"\\tau &= R_T\\,C = {fr(RT4, 1)} \\times 10^{{3}} \\times {fr(C4)} \\times 10^{{-15}}", f"&= {sci(TAU4, 1)}\\ \\text{{s}}"),
                      al(f"5\\tau &= 5 \\times {sci(TAU4, 1)}", f"&= {sci(5 * TAU4, 1)}\\ \\text{{s}} = {fr(5 * TAU4 * 10 ** 9, 2)}\\ \\text{{ns}}")
                      + f"\nÀ cet instant, $u = {fr(E4)} \\times \\left(1 - \\mathrm{{e}}^{{-5}}\\right) \\approx {fr(U54, 2)}$ V : le condensateur est chargé."],
        "Ex4 Q2 : étapes")
pareil(resultat(4, 2), f"$\\tau = {sci(TAU4, 1)}$ s, soit ${fr(TAU4 * 10 ** 9, 2)}$ ns : l’écriture d’un bit est terminée au bout de "
       f"$5\\tau = {fr(5 * TAU4 * 10 ** 9, 2)}$ ns, moins d’une nanoseconde.", "Ex4 Q2 : résultat")
pareil(erreur(4, 2), f"Prendre la résistance de fuite : ${sci(RF4, 1)} \\times {fr(C4)} \\times 10^{{-15}} = {fr(TF4, 2)}$ s, un temps "
       f"${dfr(fr(TF4, 2), sci(TAU4, 1))} = {sci(TF4 / TAU4, 1)}$ fois trop long. Pendant l’écriture, le courant passe par le transistor fermé, de "
       "résistance $R_T$.", "Ex4 Q2 : erreur fréquente")
ok(arr_sci(TF4 / TAU4, 1) == TF4 / TAU4 and arr(TF4, 2) == TF4 and U54 > F(99, 100) * E4, "Ex4 Q2 : rapport exact ; plus de 99 % de E à 5τ")
pareil(etapes(4, 3), ["Le condensateur et la résistance de fuite forment une maille sans générateur : $R_f C\\,\\dfrac{\\mathrm{d}u}{\\mathrm{d}t} + u = 0$. "
                      "Comme $u(0) = E$, la solution est $u(t) = E\\,\\mathrm{e}^{-t/\\tau_f}$.",
                      al(f"\\tau_f &= R_f\\,C = {sci(RF4, 1)} \\times {fr(C4)} \\times 10^{{-15}}", f"&= {fr(TF4, 2)}\\ \\text{{s}}"),
                      f"$E\\,\\mathrm{{e}}^{{-t/\\tau_f}} = {fr(US4, 2)}$ V donne :\n"
                      + al(f"t &= \\tau_f \\ln {dfr(fr(E4), fr(US4, 2))} = {fr(TF4, 2)} \\times \\ln {fr(E4 / US4)}",
                           f"&\\approx {sci(TL4, 1)}\\ \\text{{s}} = {fr(TL4 * 1000, 0)}\\ \\text{{ms}}")
                      + f"\nAu moment du rafraîchissement, $u = {fr(E4)} \\times \\mathrm{{e}}^{{-{fr(RAF4 / 1000)}/{fr(TF4, 2)}}} \\approx {fr(UR4, 2)}$ V."],
        "Ex4 Q3 : étapes")
ok(arr_sci(TL4, 1) * 1000 == arr(TL4 * 1000, 0) and UR4 > US4, "Ex4 Q3 : même arrondi en s et en ms ; tension au-dessus du seuil au rafraîchissement")
pareil(resultat(4, 3), f"$\\tau_f = {fr(TF4, 2)}$ s ; sans rafraîchissement, le bit $1$ serait perdu au bout de ${fr(TL4 * 1000, 0)}$ ms. Rafraîchie toutes les "
       f"${fr(RAF4)}$ ms, la cellule ne descend pas sous ${fr(UR4, 2)}$ V : le rafraîchissement suffit, avec une marge.", "Ex4 Q3 : résultat")
pareil(erreur(4, 3), f"Comparer ${fr(RAF4)}$ ms au temps caractéristique : $\\tau_f = {fr(TF4 * 1000)}$ ms laisserait croire à une marge de près du double. "
       "Le seuil de lecture, la moitié de $E$, est atteint bien avant $\\tau_f$, au bout de $\\tau_f \\ln 2$, car "
       f"$\\ln 2 \\approx {fr(LN2, 2)}$.", "Ex4 Q3 : erreur fréquente")
ok(F(17, 10) < TF4 * 1000 / RAF4 < 2 and US4 / E4 == F(1, 2) and TL4 < TF4, "Ex4 Q3 : près du double ; seuil à la moitié de E, atteint avant τf")
pareil(etapes(4, 4), [bloc(f"\\tau_{{{T4C}}} = {dfr(fr(TF4, 2), 2)} = {fr(TF95, 3)}\\ \\text{{s}}"),
                      al(f"t_{{{T4C}}} &= \\tau_{{{T4C}}} \\ln 2 = {fr(TF95, 3)} \\times \\ln 2", f"&\\approx {sci(TL95, 1)}\\ \\text{{s}} = {fr(TL95 * 1000, 0)}\\ \\text{{ms}}")
                      + f"\n${fr(TL95 * 1000, 0)}$ ms $< {fr(RAF4)}$ ms. Avec un rafraîchissement toutes les ${fr(RAFC4)}$ ms, "
                        f"$u = {fr(E4)} \\times \\mathrm{{e}}^{{-{fr(RAFC4 / 1000)}/{fr(TF95, 3)}}} \\approx {fr(UR95, 2)}$ V au moment de la réécriture."],
        "Ex4 Q4 : étapes")
ok(arr_sci(TL95, 1) * 1000 == arr(TL95 * 1000, 0) and UR95 == UR4, "Ex4 Q4 : même arrondi ; même tension au rafraîchissement qu’à 85 °C")
pareil(resultat(4, 4), f"À ${T4C}$ °C, $\\tau_{{{T4C}}} = {fr(TF95, 3)}$ s : le bit serait perdu au bout de ${fr(TL95 * 1000, 0)}$ ms, avant un rafraîchissement à "
       f"${fr(RAF4)}$ ms. En rafraîchissant toutes les ${fr(RAFC4)}$ ms, la tension ne descend pas sous ${fr(UR95, 2)}$ V, comme à ${T4}$ °C : c’est "
       f"pourquoi la norme divise la période par deux au-delà de ${T4}$ °C.", "Ex4 Q4 : résultat")
pareil(erreur(4, 4), "Croire que la chaleur change la capacité ou la tension d’écriture : seule la résistance de fuite baisse. Diviser $\\tau_f$ par deux "
       f"divise aussi par deux la durée de conservation : ${dfr(fr(TL4 * 1000, 0), 2)} \\approx {fr(arr(TL4 * 1000, 0) / 2, 0)}$ ms.", "Ex4 Q4 : erreur fréquente")
ok(arr(arr(TL4 * 1000, 0) / 2, 0) == arr(TL95 * 1000, 0), "Ex4 Q4 : la moitié de 83 ms arrondie donne bien 42 ms")
# grandeurs nommées : leur valeur dans chaque question, relue dans chaque relation qui les cite (hors erreur fréquente)
METHODES = [
    'La charge d’un condensateur est proportionnelle à la tension à ses bornes : $q = C\\,u$, avec $q$ en coulombs, $C$ en farads et $u$ en volts. On convertit d’abord les picofarads en farads.',
    'L’intensité est le débit de charge, $i = \\dfrac{\\mathrm{d}q}{\\mathrm{d}t}$ : à intensité constante, la charge d’une sonde d’abord déchargée augmente proportionnellement au temps, $q = I\\,t$. Avec $q = C\\,u$, on en tire $u$.',
    'On inverse la relation de la question 2 : $C = \\dfrac{I\\,\\Delta t}{u}$, avec $\\Delta t$ en secondes. On compare ensuite la capacité au seuil d’arrosage.',
    'Dans $C = \\dfrac{\\varepsilon S}{e}$, la surface $S$ des pistes et leur écartement $e$ ne changent pas : la capacité est proportionnelle à la permittivité $\\varepsilon$ de ce qui entoure les pistes. Dans l’air, $\\varepsilon \\approx \\varepsilon_0$ et la sonde a une capacité de $10$ pF.',
    'On applique la loi des mailles au circuit série, puis on exprime chaque tension en fonction de $u$ : la loi d’Ohm $u_R = R\\,i$ pour la résistance et, pour le condensateur en convention récepteur, $i = \\dfrac{\\mathrm{d}q}{\\mathrm{d}t} = C\\,\\dfrac{\\mathrm{d}u}{\\mathrm{d}t}$.',
    'On remplace $u(t)$ et sa dérivée dans l’équation différentielle, puis on vérifie la condition initiale $u(0) = 0$ : le condensateur est déchargé au début de la pause. On calcule ensuite $\\tau = RC$ en unités du Système international.',
    'La pause dure jusqu’à l’instant $t_s$ où $u(t_s) = u_s$. On isole l’exponentielle, puis on prend le logarithme népérien.',
    'La durée de la pause, $t_s = RC \\ln 3$, est proportionnelle à la résistance $R$. On la calcule aux deux bouts du réglage, puis on inverse la relation pour trouver $R$.',
    'Le condensateur et le feu forment une seule maille, sans générateur. Avec la loi d’Ohm, $u_R = R\\,i$, et $i = C\\,\\dfrac{\\mathrm{d}u}{\\mathrm{d}t}$ pour le condensateur en convention récepteur, la loi des mailles donne une équation en $u$ ; on y remplace ensuite la solution proposée.',
    'Deux lectures donnent $\\tau$ : la tangente à la courbe à l’origine coupe l’axe des temps à l’instant $\\tau$ ; à cet instant, la tension ne vaut plus que $37$ % de $U_0$, car $\\mathrm{e}^{-1} \\approx 0{,}37$. On en déduit $R = \\dfrac{\\tau}{C}$.',
    'En convention récepteur, l’intensité du courant orienté vers l’armature positive vaut $i = C\\,\\dfrac{\\mathrm{d}u}{\\mathrm{d}t}$. On dérive $u(t)$, puis on calcule $i$ à $t = 0$.',
    'On cherche l’instant $t$ où $u(t) = 2{,}0$ V : on isole l’exponentielle, puis on prend le logarithme népérien.',
    'La charge vaut $q = C\\,u$, avec $C$ en farads. Chaque électron porte la charge $-e$ : le nombre d’électrons qui ont quitté l’armature positive est $N = \\dfrac{q}{e}$.',
    'Pendant l’écriture, le condensateur se charge sous $E$ à travers la résistance $R_T$ : c’est un circuit RC, de temps caractéristique $\\tau = R_T\\,C$. La charge est considérée comme terminée au bout de $5\\tau$, quand $u$ dépasse $99$ % de $E$.',
    'Transistor ouvert, le condensateur se décharge dans la résistance de fuite : c’est la décharge d’un circuit RC, de temps caractéristique $\\tau_f = R_f\\,C$. On cherche ensuite l’instant où $u$ descend à $0{,}60$ V.',
    'Une hausse de $10$ °C divise la résistance de fuite par deux, donc aussi $\\tau_f = R_f\\,C$. On recalcule l’instant où le bit serait perdu et on le compare à la période de rafraîchissement.',
]
TITRES_ETAPES = [
    'Convertir la capacité',
    'Calculer la charge',
    'La tension au cours du temps',
    'La durée de la mesure',
    'Calculer la capacité',
    'Comparer au seuil',
    'Comparer à la sonde dans l’air',
    'Comparer à la terre sèche et à l’eau',
    'Loi des mailles',
    'Exprimer la tension de la résistance',
    'Vérifier l’équation',
    'Vérifier la condition initiale',
    'Calculer τ',
    'Isoler l’exponentielle',
    'Prendre le logarithme',
    'Les deux pauses extrêmes',
    'La résistance pour une pause de 10 s',
    'Loi des mailles',
    'Vérifier la solution',
    'Lire τ',
    'Calculer R',
    'Dériver la tension',
    'À l’arrêt du vélo',
    'Isoler l’exponentielle',
    'Prendre le logarithme',
    'La charge',
    'Le nombre d’électrons',
    'Le temps caractéristique',
    'La durée de l’écriture',
    'L’équation et sa solution',
    'Le temps caractéristique des fuites',
    'L’instant où le bit serait perdu',
    'Le temps caractéristique à 95 °C',
    'L’instant où le bit serait perdu',
]
QUESTIONS_POSEES = [
    '1. Calculer la charge $q$ portée par la piste positive de la sonde, dans la terre sèche, quand la tension à ses bornes vaut $2{,}5$ V.',
    '2. Montrer que, pendant la mesure, la tension aux bornes de la sonde est proportionnelle au temps. Calculer la durée $\\Delta t$ affichée dans la terre sèche, puis dans la terre bien arrosée.',
    '3. Calculer la capacité de la sonde aujourd’hui. L’arrosage va-t-il se déclencher ?',
    '4. La sonde se comporte comme un condensateur plan, $C = \\dfrac{\\varepsilon S}{e}$, dont seule la permittivité $\\varepsilon$ de l’isolant change. Exprimer la permittivité de la terre aujourd’hui en fonction de $\\varepsilon_0$, puis expliquer pourquoi elle augmente quand on arrose.',
    '1. Établir l’équation différentielle vérifiée par la tension $u$ pendant la pause.',
    '2. Vérifier que $u(t) = E\\left(1 - \\mathrm{e}^{-t/\\tau}\\right)$, avec $\\tau = RC$, est solution de cette équation et respecte la condition initiale. Calculer $\\tau$ pour $R = 39$ kΩ.',
    '3. Calculer la durée $t_s$ de la pause pour ce réglage.',
    '4. Le conducteur peut régler $R$ de $18$ kΩ à $180$ kΩ. Calculer la pause la plus courte et la plus longue, puis la résistance qui donne une pause de $10$ s.',
    '1. Établir l’équation différentielle vérifiée par $u$ pendant la décharge, puis vérifier que $u(t) = U_0\\,\\mathrm{e}^{-t/\\tau}$, avec $\\tau = RC$, en est la solution.',
    '2. Déterminer graphiquement le temps caractéristique $\\tau$, puis la résistance $R$ du feu.',
    '3. On oriente le courant vers l’armature positive du condensateur, en convention récepteur. Exprimer l’intensité $i(t)$, puis calculer sa valeur à $t = 0$. Interpréter son signe.',
    '4. Calculer la durée pendant laquelle le feu reste bien visible. Le fabricant dit-il vrai ?',
    '1. Calculer la charge du condensateur d’une cellule qui stocke un bit $1$, puis le nombre d’électrons qui ont quitté son armature positive.',
    '2. Calculer le temps caractéristique de l’écriture d’un bit et montrer qu’elle dure moins d’une nanoseconde.',
    '3. Établir l’équation différentielle vérifiée par $u$ pendant les fuites et donner sa solution. Calculer le temps caractéristique $\\tau_f$ des fuites, puis l’instant où le bit $1$ serait perdu. Un rafraîchissement toutes les $64$ ms suffit-il ?',
    '4. À $95$ °C, la cellule perdrait-elle son bit avec un rafraîchissement toutes les $64$ ms ? Justifier la règle des $32$ ms.',
]
TITRES_QUESTIONS = [
    'La charge de la sonde',
    'Une tension proportionnelle au temps',
    'La capacité de la sonde aujourd’hui',
    'La permittivité de la terre',
    'L’équation différentielle',
    'La solution et le temps caractéristique',
    'La durée de la pause',
    'Le réglage de la pause',
    'L’équation de la décharge',
    'Le temps caractéristique et la résistance',
    'L’intensité pendant la décharge',
    'La durée d’éclairage à l’arrêt',
    'La charge d’un bit et ses électrons',
    'L’écriture d’un bit',
    'Les fuites et le rafraîchissement',
    'La mémoire à 95 °C',
]
ok(re.findall(r"^::: methode\n(.*?)\n:::", CORPS, re.S | re.M) == METHODES, "méthodes ≠ attendues")
ok(re.findall(r"^::: etape (.*)$", CORPS, re.M) == TITRES_ETAPES, "titres des étapes ≠ attendus")
ok(re.findall(r"^(\d+\. .*)$", CORPS, re.M) == QUESTIONS_POSEES, "questions posées ≠ attendues")
ok(re.findall(r"^#### Question \d+ : (.*)$", CORPS, re.M) == TITRES_QUESTIONS, "titres des questions corrigées ≠ attendus")
ok(len(METHODES) == len(QUESTIONS_POSEES) == 16 and len(TITRES_ETAPES) >= 32, "16 méthodes, au moins 32 étapes, 16 questions")
# méthodes : les données qu'elles citent sont celles de l'exercice
ok(f"capacité de ${fr(CAIR1)}$ pF" in METHODES[3] and f"descend à ${fr(US4, 2)}$ V" in METHODES[14] and f"Une hausse de ${T4C - T4}$ °C" in METHODES[15]
   and f"$u(t) = {fr(US3, 1)}$ V" in METHODES[11], "méthodes : données de l’exercice")


def G_(v, u=None):
    if u is None:
        return Grandeur(F(v), F(v), None)
    fac, d = UNITES[u]
    return Grandeur(F(v) * fac, F(v), d)


def G0(v):
    """Nombre d'électrons : sans unité, mais de dimension connue (un nombre pur)."""
    return Grandeur(F(v), F(v), ZERO)


VALEURS = {
    (1, 1): {"C": G_(CS1 * PF, "F"), "u": G_(U1, "V"), "q": G_(Q1, "C")},
    (1, 2): {"I": G_(I1, "A"), "u": G_(U1, "V")},
    (1, 3): {"I": G_(I1, "A"), "u": G_(U1, "V"), "C": G_(CJ1 * PF, "F"), "Dt": G_(DT1 * MU, "s")},
    (1, 4): {"C": G_(CJ1 * PF, "F"), "Cair": G_(CAIR1 * PF, "F")},
    (2, 1): {"E": G_(E2, "V")},
    (2, 2): {"E": G_(E2, "V"), "R": G_(R2 * 1000, "ohm"), "τ": G_(TAU2, "s"), "RC": G_(TAU2, "s")},
    (2, 3): {"E": G_(E2, "V"), "us": G_(US2, "V"), "τ": G_(TAU2, "s"), "ts": G_(TS2, "s")},
    (2, 4): {"C": G_(C2 * MU, "F"), "ts": G_(P2, "s"), "tmin": G_(TMIN2, "s"), "tmax": G_(TMAX2, "s")},
    (3, 1): {},
    (3, 2): {"τ": G_(TAU3, "s"), "C": G_(C3, "F"), "R": G_(R3, "ohm")},
    (3, 3): {"U0": G_(U03, "V"), "R": G_(R3, "ohm"), "C": G_(C3, "F"), "τ": G_(TAU3, "s"), "ide0": G_(I03, "A")},
    (3, 4): {"τ": G_(TAU3, "s"), "t": G_(D3, "s")},
    (4, 1): {"C": G_(C4 * FF, "F"), "E": G_(E4, "V"), "q": G_(Q4, "C"), "e": G_(QE, "C"), "N": G0(N4)},
    (4, 2): {"RT": G_(RT4 * 1000, "ohm"), "C": G_(C4 * FF, "F"), "τ": G_(TAU4, "s"), "E": G_(E4, "V")},
    (4, 3): {"Rf": G_(RF4, "ohm"), "C": G_(C4 * FF, "F"), "τf": G_(TF4, "s"), "E": G_(E4, "V"), "t": G_(TL4, "s")},
    (4, 4): {"τf": G_(TF4, "s"), "τ95": G_(TF95, "s"), "t95": G_(TL95, "s")},
}
ok(sorted(VALEURS) == [(k, q) for k in sorted(CO) for q in range(1, QUESTIONS[k] + 1)], "grandeurs nommées : une entrée par question")
for (k, q), val_ in VALEURS.items():
    texte_q = une_ligne(sans_erreur(question(k, q)))
    for ligne in texte_q.splitlines():
        relations(ligne, f"Ex{k} Q{q} (grandeurs nommées)", val_)
    mots = {t[1] for t in jetons(texte_q) if t[0] == "autre"}
    for nom_ in val_:
        ok(nom_ in mots, f"Ex{k} Q{q} : la grandeur {nom_} n’est pas écrite")


# chaque nombre écrit dans un exercice : une donnée, un résultat ou une conversion de l'exercice (avec son unité)
def permis(liste):
    si_, nus = set(), set()
    for v_, u_ in liste:
        nus.add(F(v_))
        if u_:
            fac, d = UNITES[u_]
            si_.add((F(v_) * fac, d))
    return si_, nus


def deux(*vals):
    """Chaque valeur, avec son unité et sans unité."""
    res = []
    for v_, u_ in vals:
        res += [(v_, u_), (v_, None)]
    return res


def nus(*vals):
    return [(v_, None) for v_ in vals]


CONVERSIONS = [(0, None), (1, None), (2, None), (100, None)] + deux((1, "pF"), (PF, "F"), (1, "fF"), (FF, "F"))
NOMBRES = {
    1: deux((I1, "A"), (I1 / MU, "microA"), (U1, "V"), (DT1, "micros"), (DT1 * MU, "s"), (CS1, "pF"), (CS1 * PF, "F"), (CA1, "pF"), (SE1, "pF"),
            (CAIR1, "pF"), (Q1, "C"), (CS1 * U1, "C"), (DTS1, "micros"), (DTS1 * MU, "s"), (DTA1, "micros"), (CJ1, "pF"), (CJ1 * PF, "F"), (ERR13, "F"))
       + nus(EPSE1, CA1 / CS1, EJ1, CS1 / CAIR1, CA1 / CAIR1),
    2: deux((E2, "V"), (C2, "microF"), (C2 * MU, "F"), (US2, "V"), (R2, "kohm"), (R2 * 1000, "ohm"), (RMIN2, "kohm"), (RMAX2, "kohm"), (P2, "s"),
            (TAU2, "s"), (arr(UTAU2, 1), "V"), (arr_sci(E2 / (R2 * 1000), 1), "A"), (R2 * C2, "s"), (arr(TS2, 1), "s"), (arr(TAU2 * lg(3), 1), "s"),
            (arr(TMIN2, 1), "s"), (arr(TMAX2, 1), "s"), (arr_sci(RP2, 1), "ohm"), (arr_sci(RP2, 1) / 1000, "kohm"), (2 * E2, "V"), (2 * US2, "V"))
       + nus(1960, RMIN2 * 1000, RMAX2 * 1000, 63, 3, arr(LN3, 2)),
    3: deux((C3, "F"), (U03, "V"), (US3, "V"), (4, "minutes"), (TAU3, "s"), (R3, "ohm"), (arr(UT3, 2), "V"), (arr(F(63, 100) * U03, 1), "V"),
            (arr(L63, 0), "s"), (arr_sci(-I03, 2), "A"), (arr(-I03 * 1000, 1), "mA"), (C3 * U03, "C"), (C3 * arr(UT3, 2), "C"), (arr(D3, 0), "s"),
            (ERR34, "s"))
       + nus(37, 63, arr(ex_(-1), 2), F(63, 100), US3 / U03, U03 / US3),
    4: deux((C4, "fF"), (C4 * FF, "F"), (E4, "V"), (RT4, "kohm"), (RT4 * 1000, "ohm"), (RF4, "ohm"), (T4, "degC"), (T4C, "degC"), (T4C - T4, "degC"),
            (US4, "V"), (RAF4, "ms"), (RAFC4, "ms"), (QE, "C"), (Q4, "C"), (C4 * E4, "C"), (TAU4, "s"), (5 * TAU4, "s"), (TAU4 * 10 ** 9, "ns"),
            (5 * TAU4 * 10 ** 9, "ns"), (arr(U54, 2), "V"), (TF4, "s"), (arr_sci(TL4, 1), "s"), (arr(TL4 * 1000, 0), "ms"), (arr(UR4, 2), "V"),
            (TF95, "s"), (arr_sci(TL95, 1), "s"), (arr(TL95 * 1000, 0), "ms"))
       + nus(N4, ERR41, TF4 / TAU4, 5, 99, RAF4 / 1000, RAFC4 / 1000, arr(LN2, 2), E4 / US4),
}


def sans_mathrm(t):
    """\\mathrm{e} et \\mathrm{d} effacés (la constante e et les différentielles ne sont pas des données)."""
    res, i = "", 0
    while True:
        j = t.find("\\mathrm{", i)
        if j < 0:
            return res + t[i:]
        fin = accolade(t, j + 7)
        res += t[i:j] + " "
        i = fin + 1


def inventaire(zone, liste, ou):
    si_ok, nus_ok = permis(liste + CONVERSIONS)
    zone = re.sub(r"^\*[^*\n]+\*$", " ", zone, flags=re.M)                        # ligne de thème (relue plus loin)
    zone = re.sub(r"^(?:\d+\. |#### Question \d+ :)", " ", zone, flags=re.M)     # numéros des questions (relus plus loin)
    zone = re.sub(r"\[IMAGE_\d+\]|\{Lycée\}|\*\*Document \d", " ", zone)
    zone = sans_mathrm(zone)
    zone = re.sub(r"questions? \d(?: et \d)?|document \d|exercices? \d(?: à \d)?", " ", zone)
    lus = 0
    for ligne in une_ligne(zone).splitlines():
        toks = jetons(ligne)
        for i_, t_ in enumerate(toks):
            if t_[0] != "num" or (i_ and toks[i_ - 1] == ("op", "^")) or t_[1][3] == "e":
                continue
            v_, j_, d_, si = t_[1][0], i_ + 1, None, t_[1][0]
            if t_[1][3].endswith(" %"):                    # pourcentage : le nombre écrit
                v_ = si = F(t_[1][3][:-2])
            while j_ < len(toks) and toks[j_][0] == "unit":
                fac, dd = UNITES[toks[j_][1]]
                si, d_ = si * fac, dd
                j_ += 1
            lus += 1
            ok(((si, d_) in si_ok) if d_ is not None else (v_ in nus_ok),
               f"{ou} : nombre inattendu « {lisible(toks[max(0, i_ - 3):j_ + 2])} » ({ligne.strip()[:70]}…)")
    return lus


LUS_MIN = {1: 73, 2: 85, 3: 67, 4: 121}
for k in sorted(EN):
    lus_ = inventaire(EN[k] + CO[k], NOMBRES[k], f"Ex{k}")
    ok(lus_ >= LUS_MIN[k], f"Ex{k} : {lus_} nombres relus")
# grandeurs écrites dans les corrigés : seulement celles dont la dimension est connue
for k in sorted(CO):
    for g_ in re.findall(r"(?<![\\\w{])([A-Za-z](?:_\{?\\?\w+(?:\{\w+\})?\}?)?'?)(?:\^2)?\s*&?=", CO[k]):
        ok(norm(g_).strip() in SYMB_DIM, f"Ex{k} : grandeur inconnue {g_}")
# classes citées : la Terminale seulement
for champ in ("titre", "titreSeo", "titreCourt", "description", "chapo", "resume", "theme"):
    classes = re.findall(r"\b(Seconde|2de|Première|1re|Terminale|Tle|\de)\b", INFO[champ])
    ok(set(classes) <= {"Terminale", "Tle"}, f"{champ} : classes citées {classes}")
LIENS = ("Les [formules de l’électricité](/ressources-gratuites/physique-chimie/lois-de-l-electricite/) rassemblent la loi des mailles, la loi d’Ohm et "
         "les relations du condensateur, les [exercices corrigés de décroissance radioactive](/ressources-gratuites/exercices-corriges-physique-chimie/"
         "decroissance-radioactive-terminale/) utilisent la même loi exponentielle, avec une demi-vie, et les [exercices corrigés sur les équations "
         "différentielles](/ressources-gratuites/exercices-corriges/equations-differentielles-terminale/) résolvent l’équation $y' = ay + b$, dont "
         "l’équation du circuit RC est un exemple.")
ok(LIENS in CORPS, "paragraphe des liens : texte des liens")
ok(not re.findall(r"\b(Seconde|2de|Première|1re|Terminale|\de)\b", CORPS.replace(LIENS, "")), "classes citées dans la page")
# les équations différentielles des exercices 2 à 4 sont bien de la forme y' = ay + b, avec a = −1/τ
ok(all("\\dfrac{\\mathrm{d}u}{\\mathrm{d}t} + u = " in CO[k] for k in (2, 3, 4)) and "\\mathrm{e}^{-t/\\tau}" in CO[2] + CO[3], "liens : équations différentielles")
# ordres de grandeur écrits en lettres
ok("une charge colossale" in CO[1] and CS1 * U1 > 100 and "un million de fois trop" in CO[1] and ERR13 / (CJ1 * PF) == 10 ** 6
   and "plus d’une heure de pause" in CO[2] and R2 * C2 > 3600 and "un peu plus que $\\tau$" in CO[2] and TAU2 < TS2 < F(12, 10) * TAU2
   and "un peu plus de $4$ minutes" in CO[3] and 240 < D3 < 270 and "cent cinquante mille" in CO[4] and N4 == 150000
   and "moins d’une nanoseconde" in CO[4] and 5 * TAU4 < F(1, 10 ** 9) and "une marge de près du double" in CO[4] and F(17, 10) < TF4 * 1000 / RAF4 < 2
   and "une absurdité" in CO[4] and ERR41 > 10 ** 18 and "bien avant $\\tau_f$" in CO[4] and TL4 < F(3, 4) * TF4 and "avec une marge" in CO[4]
   and TL4 - RAF4 / 1000 > F(15, 1000) and "un feu qui ne s’éteindrait jamais" in CO[3], "ordres de grandeur écrits en lettres")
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
    'sonde-capacitive-dans-une-jardiniere': ['module de mesure', 'charge à $I = 5{,}0$ µA', '$\\Delta t = 80$ µs', 'pistes de cuivre',
                                             'sous un vernis isolant', 'terre de la jardinière'],
    'la-sonde-vue-comme-un-condensateur': ['piste $+q$', 'piste $-q$', '$u = 2{,}5$ V', 'terre : l’isolant',
                                           '$q = C\\,u = 1{,}25 \\times 10^{-10}$ C'],
    'charge-de-la-sonde-a-intensite-constante': ['$0$', '$20$', '$40$', '$60$', '$80$', '$100$', '$120$', '$140$', '$0$', '$0{,}5$', '$1{,}0$',
                                                 '$1{,}5$', '$2{,}0$', '$2{,}5$', '$3{,}0$', '$t$ (µs)', '$u$ (V)', '$\\Delta t = 25$ µs',
                                                 '$\\Delta t = 125$ µs', 'terre sèche : $50$ pF', 'terre arrosée : $250$ pF'],
    'capacite-de-la-sonde-aujourd-hui': ['$0$', '$50$', '$100$', '$150$', '$200$', '$250$', '$C$ (pF)', 'arrosage', 'terre sèche', 'seuil',
                                         'aujourd’hui : $160$ pF', 'terre arrosée'],
    'permittivite-de-la-terre-et-de-l-eau': ['air', '$1\\,\\varepsilon_0$', 'terre sèche', '$5\\,\\varepsilon_0$', 'aujourd’hui',
                                             '$16\\,\\varepsilon_0$', 'eau', '$80\\,\\varepsilon_0$',
                                             '$\\varepsilon$ en multiples de $\\varepsilon_0$, à la même échelle'],
    'montage-de-l-essuie-glace-intermittent': ['$+$', '$R$', '$C$', '$i$', '$E$', '$u$', 'déclencheur', 'du balayage'],
    'loi-des-mailles-du-circuit-rc': ['$+$', '$R$', '$C$', '$i$', '$E$', '$u$', '$u_R$', '$E = u_R + u$',
                                      '$RC\\,\\dfrac{\\mathrm{d}u}{\\mathrm{d}t} + u = E$'],
    'charge-du-condensateur-et-tangente': ['$0$', '$2$', '$4$', '$6$', '$8$', '$10$', '$12$', '$14$', '$16$', '$18$', '$20$', '$0$', '$2$', '$4$',
                                           '$6$', '$8$', '$10$', '$12$', '$14$', '$t$ (s)', '$u$ (V)', '$E = 12$ V', '$\\tau = 3{,}9$ s',
                                           '$63$ \\% de $E$ : $7{,}6$ V', 'tangente à l’origine'],
    'duree-de-la-pause-entre-deux-balayages': ['$0$', '$1$', '$2$', '$3$', '$4$', '$5$', '$6$', '$7$', '$8$', '$9$', '$10$', '$0$', '$2$', '$4$',
                                               '$6$', '$8$', '$10$', '$12$', '$14$', '$t$ (s)', '$u$ (V)', '$E = 12$ V', 'seuil : $u_s = 8{,}0$ V',
                                               'pause : $t_s \\approx 4{,}3$ s', 'balayage'],
    'pause-selon-la-resistance': ['$0$', '$40$', '$80$', '$120$', '$160$', '$200$', '$0$', '$4$', '$8$', '$12$', '$16$', '$20$', '$R$ (k$\\Omega$)',
                                  '$t_s$ (s)', '$18$ k$\\Omega$ : $2{,}0$ s', '$180$ k$\\Omega$ : $19{,}8$ s',
                                  '$10$ s pour $R \\approx 91$ k$\\Omega$'],
    'decharge-du-condensateur-du-feu-arriere': ['$0$', '$90$', '$180$', '$270$', '$360$', '$450$', '$540$', '$630$', '$720$', '$810$', '$900$',
                                                '$0$', '$1$', '$2$', '$3$', '$4$', '$5$', '$t$ (s)', '$u$ (V)',
                                                'décharge du condensateur dans le feu'],
    'circuit-de-decharge-du-feu-arriere': ['$C$', '$R$', 'feu arrière', '$i$', '$u$', '$u_R$', '$u + u_R = 0$',
                                           '$RC\\,\\dfrac{\\mathrm{d}u}{\\mathrm{d}t} + u = 0$'],
    'temps-caracteristique-par-la-tangente': ['$0$', '$90$', '$180$', '$270$', '$360$', '$450$', '$540$', '$630$', '$720$', '$810$', '$900$', '$0$',
                                              '$1$', '$2$', '$3$', '$4$', '$5$', '$t$ (s)', '$u$ (V)', '$37$ \\% de $5{,}0$ V : $1{,}84$ V',
                                              'tangente : $\\tau = 270$ s'],
    'intensite-pendant-la-decharge': ['$90$', '$180$', '$270$', '$360$', '$450$', '$540$', '$630$', '$720$', '$810$', '$900$', '$-20$', '$-15$',
                                      '$-10$', '$-5$', '$0$', '$t$ (s)', '$i$ (mA)', '$i(0) \\approx -18{,}5$ mA', '$-6{,}8$ mA à $t = \\tau$'],
    'duree-d-eclairage-a-l-arret': ['$0$', '$90$', '$180$', '$270$', '$360$', '$450$', '$540$', '$630$', '$720$', '$810$', '$900$', '$0$', '$1$',
                                    '$2$', '$3$', '$4$', '$5$', '$t$ (s)', '$u$ (V)', 'feu bien visible tant que $u \\geqslant 2{,}0$ V',
                                    '$t \\approx 247$ s, environ $4$ min'],
    'cellule-de-memoire-vive': ['ligne de bit', 'ligne de mot', 'transistor', '$C$', '$R_f$ :', 'fuites'],
    'charge-et-electrons-d-un-bit': ['$C = 20$ fF chargé sous $E = 1{,}2$ V', '$q = 2{,}4 \\times 10^{-14}$ C',
                                     '$N = 1{,}5 \\times 10^{5}$ électrons', '$q = C\\,E$', '$\\div\\, e$, avec $e = 1{,}60 \\times 10^{-19}$ C'],
    'ecriture-d-un-bit-en-moins-d-une-nanoseconde': ['$0$', '$0{,}1$', '$0{,}2$', '$0{,}3$', '$0{,}4$', '$0{,}5$', '$0{,}6$', '$0$', '$0{,}2$',
                                                     '$0{,}4$', '$0{,}6$', '$0{,}8$', '$1{,}0$', '$1{,}2$', '$1{,}4$', '$t$ (ns)', '$u$ (V)',
                                                     '$E = 1{,}2$ V', '$\\tau = 0{,}10$ ns', '$5\\tau = 0{,}50$ ns'],
    'fuite-et-rafraichissement-toutes-les-64-ms': ['$0$', '$32$', '$64$', '$96$', '$128$', '$160$', '$0$', '$0{,}2$', '$0{,}4$', '$0{,}6$',
                                                   '$0{,}8$', '$1{,}0$', '$1{,}2$', '$1{,}4$', '$t$ (ms)', '$u$ (V)',
                                                   'seuil de lecture : $0{,}60$ V', 'sans rafraîchissement : $83$ ms', 'rafraîchissement',
                                                   'rafraîchissement', '$0{,}70$ V'],
    'fuite-plus-rapide-a-95-degres': ['$0$', '$16$', '$32$', '$48$', '$64$', '$80$', '$96$', '$112$', '$0$', '$0{,}2$', '$0{,}4$', '$0{,}6$',
                                      '$0{,}8$', '$1{,}0$', '$1{,}2$', '$1{,}4$', '$t$ (ms)', '$u$ (V)', 'seuil : $0{,}60$ V',
                                      'à $85$ °C : $\\tau_f = 120$ ms', 'à $95$ °C :', '$\\tau_f = 60$ ms', '$42$ ms', '$83$ ms'],
    'carte-exercices-circuit-rc': ['Circuit RC et condensateur', 'Exercices corrigés · Terminale', 'La sonde d’humidité d’une jardinière',
                                   'L’essuie-glace intermittent', 'Le feu arrière qui reste allumé', 'Type bac : la mémoire vive d’un ordinateur'],
}

TEXTES = {
    'sonde-capacitive-dans-une-jardiniere': ['module de mesure', 'charge à $I = 5{,}0$ µA', '$\\Delta t = 80$ µs', 'pistes de cuivre',
                                             'sous un vernis isolant', 'terre de la jardinière'],
    'la-sonde-vue-comme-un-condensateur': ['piste $+q$', 'piste $-q$', '$u = 2{,}5$ V', 'terre : l’isolant',
                                           '$q = C\\,u = 1{,}25 \\times 10^{-10}$ C'],
    'charge-de-la-sonde-a-intensite-constante': ['$0$', '$20$', '$40$', '$60$', '$80$', '$100$', '$120$', '$140$', '$0$', '$0{,}5$', '$1{,}0$',
                                                 '$1{,}5$', '$2{,}0$', '$2{,}5$', '$3{,}0$', '$t$ (µs)', '$u$ (V)', '$\\Delta t = 25$ µs',
                                                 '$\\Delta t = 125$ µs', 'terre sèche : $50$ pF', 'terre arrosée : $250$ pF'],
    'capacite-de-la-sonde-aujourd-hui': ['$0$', '$50$', '$100$', '$150$', '$200$', '$250$', '$C$ (pF)', 'arrosage', 'terre sèche', 'seuil',
                                         'aujourd’hui : $160$ pF', 'terre arrosée'],
    'permittivite-de-la-terre-et-de-l-eau': ['air', '$1\\,\\varepsilon_0$', 'terre sèche', '$5\\,\\varepsilon_0$', 'aujourd’hui',
                                             '$16\\,\\varepsilon_0$', 'eau', '$80\\,\\varepsilon_0$',
                                             '$\\varepsilon$ en multiples de $\\varepsilon_0$, à la même échelle'],
    'montage-de-l-essuie-glace-intermittent': ['$+$', '$R$', '$C$', '$i$', '$E$', '$u$', 'déclencheur', 'du balayage'],
    'loi-des-mailles-du-circuit-rc': ['$+$', '$R$', '$C$', '$i$', '$E$', '$u$', '$u_R$', '$E = u_R + u$',
                                      '$RC\\,\\dfrac{\\mathrm{d}u}{\\mathrm{d}t} + u = E$'],
    'charge-du-condensateur-et-tangente': ['$0$', '$2$', '$4$', '$6$', '$8$', '$10$', '$12$', '$14$', '$16$', '$18$', '$20$', '$0$', '$2$', '$4$',
                                           '$6$', '$8$', '$10$', '$12$', '$14$', '$t$ (s)', '$u$ (V)', '$E = 12$ V', '$\\tau = 3{,}9$ s',
                                           '$63$ \\% de $E$ : $7{,}6$ V', 'tangente à l’origine'],
    'duree-de-la-pause-entre-deux-balayages': ['$0$', '$1$', '$2$', '$3$', '$4$', '$5$', '$6$', '$7$', '$8$', '$9$', '$10$', '$0$', '$2$', '$4$',
                                               '$6$', '$8$', '$10$', '$12$', '$14$', '$t$ (s)', '$u$ (V)', '$E = 12$ V', 'seuil : $u_s = 8{,}0$ V',
                                               'pause : $t_s \\approx 4{,}3$ s', 'balayage'],
    'pause-selon-la-resistance': ['$0$', '$40$', '$80$', '$120$', '$160$', '$200$', '$0$', '$4$', '$8$', '$12$', '$16$', '$20$', '$R$ (k$\\Omega$)',
                                  '$t_s$ (s)', '$18$ k$\\Omega$ : $2{,}0$ s', '$180$ k$\\Omega$ : $19{,}8$ s',
                                  '$10$ s pour $R \\approx 91$ k$\\Omega$'],
    'decharge-du-condensateur-du-feu-arriere': ['$0$', '$90$', '$180$', '$270$', '$360$', '$450$', '$540$', '$630$', '$720$', '$810$', '$900$',
                                                '$0$', '$1$', '$2$', '$3$', '$4$', '$5$', '$t$ (s)', '$u$ (V)',
                                                'décharge du condensateur dans le feu'],
    'circuit-de-decharge-du-feu-arriere': ['$C$', '$R$', 'feu arrière', '$i$', '$u$', '$u_R$', '$u + u_R = 0$',
                                           '$RC\\,\\dfrac{\\mathrm{d}u}{\\mathrm{d}t} + u = 0$'],
    'temps-caracteristique-par-la-tangente': ['$0$', '$90$', '$180$', '$270$', '$360$', '$450$', '$540$', '$630$', '$720$', '$810$', '$900$', '$0$',
                                              '$1$', '$2$', '$3$', '$4$', '$5$', '$t$ (s)', '$u$ (V)', '$37$ \\% de $5{,}0$ V : $1{,}84$ V',
                                              'tangente : $\\tau = 270$ s'],
    'intensite-pendant-la-decharge': ['$90$', '$180$', '$270$', '$360$', '$450$', '$540$', '$630$', '$720$', '$810$', '$900$', '$-20$', '$-15$',
                                      '$-10$', '$-5$', '$0$', '$t$ (s)', '$i$ (mA)', '$i(0) \\approx -18{,}5$ mA', '$-6{,}8$ mA à $t = \\tau$'],
    'duree-d-eclairage-a-l-arret': ['$0$', '$90$', '$180$', '$270$', '$360$', '$450$', '$540$', '$630$', '$720$', '$810$', '$900$', '$0$', '$1$',
                                    '$2$', '$3$', '$4$', '$5$', '$t$ (s)', '$u$ (V)', 'feu bien visible tant que $u \\geqslant 2{,}0$ V',
                                    '$t \\approx 247$ s, environ $4$ min'],
    'cellule-de-memoire-vive': ['ligne de bit', 'ligne de mot', 'transistor', '$C$', '$R_f$ :', 'fuites'],
    'charge-et-electrons-d-un-bit': ['$C = 20$ fF chargé sous $E = 1{,}2$ V', '$q = 2{,}4 \\times 10^{-14}$ C',
                                     '$N = 1{,}5 \\times 10^{5}$ électrons', '$q = C\\,E$', '$\\div\\, e$, avec $e = 1{,}60 \\times 10^{-19}$ C'],
    'ecriture-d-un-bit-en-moins-d-une-nanoseconde': ['$0$', '$0{,}1$', '$0{,}2$', '$0{,}3$', '$0{,}4$', '$0{,}5$', '$0{,}6$', '$0$', '$0{,}2$',
                                                     '$0{,}4$', '$0{,}6$', '$0{,}8$', '$1{,}0$', '$1{,}2$', '$1{,}4$', '$t$ (ns)', '$u$ (V)',
                                                     '$E = 1{,}2$ V', '$\\tau = 0{,}10$ ns', '$5\\tau = 0{,}50$ ns'],
    'fuite-et-rafraichissement-toutes-les-64-ms': ['$0$', '$32$', '$64$', '$96$', '$128$', '$160$', '$0$', '$0{,}2$', '$0{,}4$', '$0{,}6$',
                                                   '$0{,}8$', '$1{,}0$', '$1{,}2$', '$1{,}4$', '$t$ (ms)', '$u$ (V)',
                                                   'seuil de lecture : $0{,}60$ V', 'sans rafraîchissement : $83$ ms', 'rafraîchissement',
                                                   'rafraîchissement', '$0{,}70$ V'],
    'fuite-plus-rapide-a-95-degres': ['$0$', '$16$', '$32$', '$48$', '$64$', '$80$', '$96$', '$112$', '$0$', '$0{,}2$', '$0{,}4$', '$0{,}6$',
                                      '$0{,}8$', '$1{,}0$', '$1{,}2$', '$1{,}4$', '$t$ (ms)', '$u$ (V)', 'seuil : $0{,}60$ V',
                                      'à $85$ °C : $\\tau_f = 120$ ms', 'à $95$ °C :', '$\\tau_f = 60$ ms', '$42$ ms', '$83$ ms'],
    'carte-exercices-circuit-rc': ['Circuit RC et condensateur', 'Exercices corrigés · Terminale', 'La sonde d’humidité d’une jardinière',
                                   'L’essuie-glace intermittent', 'Le feu arrière qui reste allumé', 'Type bac : la mémoire vive d’un ordinateur'],
}
ok(list(TEXTES) == noms_fig, "figures : liste ou ordre ≠ TEXTES")
for nom, attendus in TEXTES.items():
    ok(textes(code.get(nom, "")) == attendus, f"{nom} : textes du schéma ≠ attendus ({textes(code.get(nom, ''))[:4]}…)")
T_ = TEXTES
CODE = [code.get(n_, "") for n_ in noms_fig] + [""] * (21 - len(noms_fig))
NOM = noms_fig + [""] * (21 - len(noms_fig))
ok(len(noms_fig) == 21, "21 figures")


def dans_texte(i, morceau):
    ok(morceau in T_.get(NOM[i], []), f"{NOM[i]} : texte « {morceau} » absent ou faux")


# --- textes des schémas recalculés
for i, m_ in ((0, f"charge à $I = {fr(I1 / MU, 1)}$ µA"), (0, f"$\\Delta t = {fr(DT1)}$ µs"),
              (1, f"$u = {fr(U1)}$ V"), (1, f"$q = C\\,u = {sci(Q1, 2)}$ C"), (1, "piste $+q$"), (1, "piste $-q$"),
              (2, f"$\\Delta t = {fr(DTS1)}$ µs"), (2, f"$\\Delta t = {fr(DTA1)}$ µs"), (2, f"terre sèche : ${fr(CS1)}$ pF"), (2, f"terre arrosée : ${fr(CA1)}$ pF"),
              (3, f"aujourd’hui : ${fr(CJ1)}$ pF"), (3, "terre sèche"), (3, "seuil"), (3, "terre arrosée"), (3, "arrosage"),
              (4, f"${fr(1)}\\,\\varepsilon_0$"), (4, f"${fr(CS1 / CAIR1)}\\,\\varepsilon_0$"), (4, f"${fr(EJ1)}\\,\\varepsilon_0$"), (4, f"${fr(EPSE1)}\\,\\varepsilon_0$"),
              (6, "$E = u_R + u$"), (6, "$RC\\,\\dfrac{\\mathrm{d}u}{\\mathrm{d}t} + u = E$"),
              (7, f"$E = {fr(E2)}$ V"), (7, f"$\\tau = {fr(TAU2)}$ s"), (7, f"$63$ \\% de $E$ : ${fr(UTAU2, 1)}$ V"),
              (8, f"seuil : $u_s = {fr(US2, 1)}$ V"), (8, f"pause : $t_s \\approx {fr(TS2, 1)}$ s"), (8, f"$E = {fr(E2)}$ V"),
              (9, f"${fr(RMIN2)}$ k$\\Omega$ : ${fr(TMIN2, 1)}$ s"), (9, f"${fr(RMAX2)}$ k$\\Omega$ : ${fr(TMAX2, 1)}$ s"),
              (9, f"${fr(P2)}$ s pour $R \\approx {fr(arr_sci(RP2, 1) / 1000)}$ k$\\Omega$"),
              (11, "$u + u_R = 0$"), (11, "$RC\\,\\dfrac{\\mathrm{d}u}{\\mathrm{d}t} + u = 0$"),
              (12, f"$37$ \\% de ${fr(U03, 1)}$ V : ${fr(UT3, 2)}$ V"), (12, f"tangente : $\\tau = {fr(TAU3)}$ s"),
              (13, f"$i(0) \\approx -{fr(-I03 * 1000, 1)}$ mA"), (13, f"$-{fr(-IT3 * 1000, 1)}$ mA à $t = \\tau$"),
              (14, f"feu bien visible tant que $u \\geqslant {fr(US3, 1)}$ V"), (14, f"$t \\approx {fr(D3, 0)}$ s, environ $4$ min"),
              (16, f"$C = {fr(C4)}$ fF chargé sous $E = {fr(E4)}$ V"), (16, f"$q = {sci(Q4, 1)}$ C"), (16, f"$N = {sci(N4, 1)}$ électrons"),
              (16, "$q = C\\,E$"), (16, f"$\\div\\, e$, avec $e = {sci(QE, 2)}$ C"),
              (17, f"$E = {fr(E4)}$ V"), (17, f"$\\tau = {fr(TAU4 * 10 ** 9, 2)}$ ns"), (17, f"$5\\tau = {fr(5 * TAU4 * 10 ** 9, 2)}$ ns"),
              (18, f"seuil de lecture : ${fr(US4, 2)}$ V"), (18, f"sans rafraîchissement : ${fr(TL4 * 1000, 0)}$ ms"), (18, f"${fr(UR4, 2)}$ V"),
              (19, f"à ${T4}$ °C : $\\tau_f = {fr(TF4 * 1000)}$ ms"), (19, f"à ${T4C}$ °C :"), (19, f"$\\tau_f = {fr(TF95 * 1000)}$ ms"),
              (19, f"seuil : ${fr(US4, 2)}$ V"), (19, f"${fr(TL95 * 1000, 0)}$ ms"), (19, f"${fr(TL4 * 1000, 0)}$ ms")):
    dans_texte(i, m_)
ok(T_.get(NOM[18], []).count("rafraîchissement") == 2, "Ex4 Q3 : deux rafraîchissements marqués")
# les images des énoncés ne donnent pas les réponses
REPONSES = {
    NOM[0]: ["1,25", "1{,}25", "25", "125", "160", "16", "1,6", "1{,}6", "10^{-10}", "permittivité"],
    NOM[5]: ["u_R", "RC", "\\dfrac", "3,9", "3{,}9", "4,3", "4{,}3", "τ", "\\tau", "91", "19,8", "19{,}8", "2,0", "2{,}0", "ln", "63", "mailles"],
    NOM[10]: ["\\tau", "τ", "tangente", "1,84", "1{,}84", "37", "247", "18,5", "18{,}5", "R =", "min", "2,0", "2{,}0"],
    NOM[15]: ["2,4", "2{,}4", "1,5", "1{,}5", "0,10", "0{,}10", "0,50", "0{,}50", "0,12", "0{,}12", "83", "42", "0,70", "0{,}70", "\\tau", "τ", "électrons"],
}
for nom, reps in REPONSES.items():
    tout = " ".join(textes(code.get(nom, ""))) + " " + next((f["alt"] for f in INFO["figures"] if f["nom"] == nom), "")
    for rep in reps:
        ok(not re.search(rf"(?<![\w,{{}}]){re.escape(rep)}(?![\w,{{}}])", tout), f"{nom} : l’énoncé donne une réponse ({rep})")
    ok("otGreenDark" not in code.get(nom, "otGreenDark") and "otGreen!" not in code.get(nom, ""), f"{nom} : pas de réponse en vert dans l’énoncé")


def suit(pts, x_de, y_de, dates_, quoi, tol=0.0006):
    """Courbe recalculée point par point : abscisse de chaque date et ordonnée exacte."""
    ok(len(pts) == len(dates_), f"{quoi} : {len(pts)} points pour {len(dates_)} dates")
    for (x, y), d_ in zip(pts, dates_):
        ok(proche(x, x_de(d_), tol) and proche(y, y_de(d_), tol), f"{quoi} : point ({x}, {y}) à la date {float(d_)}")


def axe(c_, quoi, xs, x_de, ys, y_de, xd=0, yd=0):
    """Graduations d'un repère de figures.py (« Graphe ») : chaque valeur à sa place."""
    for v in xs:
        tx = "$0$" if v == 0 else f"${fr(v, xd)}$"
        ok(any(n_[3] == tx and "anchor=north," in n_[0] and proche(n_[1], x_de(v)) and proche(n_[2], -0.08) for n_ in noeuds(c_)), f"{quoi} : graduation {tx} (temps)")
    for v in ys:
        ty = "$0$" if v == 0 else f"${fr(v, yd)}$"
        ok(any(n_[3] == ty and "anchor=east," in n_[0] and proche(n_[1], -0.08) and proche(n_[2], y_de(v)) for n_ in noeuds(c_)), f"{quoi} : graduation {ty}")


def pointilles(c_, coul):
    return [s_ for s_ in segments(c_) if s_[0] == f"{coul}, line width=0.6pt, dash pattern=on 2.5pt off 2pt"]


R3_ = lambda *v: tuple(round(float(x_), 3) for x_ in v)                     # noqa: E731


def memes(a, b, tol=0.0011):
    """Mêmes listes de points ou de segments, au millième près (coordonnées arrondies par figures.py)."""
    a, b = sorted(a), sorted(b)
    return len(a) == len(b) and all(len(p_) == len(q_) and all(proche(x, y, tol) for x, y in zip(p_, q_)) for p_, q_ in zip(a, b))


def lecture(c_, coul, pts, quoi, vertical=True, horizontal=True):
    """Pointillés de lecture : de l'axe des ordonnées jusqu'au point lu, puis (si vertical) du point jusqu'à l'axe des abscisses."""
    attendu = ([R3_(0, y, x, y) for x, y in pts] if horizontal else []) + ([R3_(x, y, x, 0) for x, y in pts] if vertical else [])
    ok(memes([(s_[1], s_[2], s_[3], s_[4]) for s_ in pointilles(c_, coul)], attendu), quoi)


def points_(c_, coul):
    return [(x, y) for o, x, y, _ in cercles(c_) if o == coul]


def grille(c_, n_x, n_y, quoi):
    """Quadrillage d'un repère : n_x traits verticaux et n_y horizontaux."""
    g_ = [s_ for s_ in segments(c_) if s_[0] == "otRule, line width=0.4pt"]
    ok(sum(proche(s_[1], s_[3]) for s_ in g_) == n_x and sum(proche(s_[2], s_[4]) for s_ in g_) == n_y, f"{quoi} : quadrillage {n_x} × {n_y}")


def chaine_ok(c_, coul, n, quoi):
    """Calcul en chaîne : n boîtes alignées de haut en bas, une flèche verte vers le bas entre deux boîtes, texte à droite de la flèche."""
    bx = sorted([r_ for r_ in rectangles(c_) if r_[0] == f"{coul}, line width=0.9pt, fill={coul}!8, rounded corners=4pt"], key=lambda r_: -r_[2])
    fl = sorted([s_ for s_ in segments(c_) if s_[0].startswith("otGreenDark, line width=1.0pt, -{Stealth")], key=lambda s_: -s_[2])
    ok(len(bx) == n and len(fl) == n - 1, f"{quoi} : {len(bx)} boîtes, {len(fl)} flèches")
    for i_, s_ in enumerate(fl[:len(bx) - 1]):
        a_, b_ = bx[i_], bx[i_ + 1]
        ok(proche(s_[1], s_[3]) and a_[1] < s_[1] < a_[3] and proche(s_[2], a_[2] - 0.06) and proche(s_[4], b_[4] + 0.06) and s_[4] < s_[2],
           f"{quoi} : flèche {i_ + 1} de la boîte {i_ + 1} vers la boîte {i_ + 2}")
    ok(all(proche(r_[1], bx[0][1]) and proche(r_[3], bx[0][3]) for r_ in bx), f"{quoi} : boîtes alignées")


def fils(c_):
    """Fils des circuits (polylignes noires de 0,9 pt), au millième."""
    return sorted(tuple(R3_(float(a_), float(b_)) for a_, b_ in re.findall(PT, m.group(1)))
                  for m in re.finditer(r"\\draw\[otInk, line width=0\.9pt\] ((?:\(-?\d+\.\d+,-?\d+\.\d+\)(?: -- )?)+);", c_))


def attendus(*polys):
    return sorted(tuple(R3_(*p_) for p_ in pl) for pl in polys)


def meme_cablage(c_, polys, quoi):
    vus, att = fils(c_), attendus(*polys)
    ok(len(vus) == len(att) and all(len(a_) == len(b_) and all(proche(p_[0], q_[0]) and proche(p_[1], q_[1]) for p_, q_ in zip(a_, b_))
                                    for a_, b_ in zip(vus, att)), f"{quoi} : fils du circuit ({len(vus)} tracés pour {len(att)} attendus)")


def noeuds_ronds(c_):
    """Points de connexion (2 pt)."""
    return sorted(R3_(float(a_), float(b_)) for a_, b_ in re.findall(rf"\\fill\[otInk\] {PT} circle \(2pt\);", c_))


def fleche_seule(c_, coul, quoi):
    fl_ = fleches(c_, coul)
    ok(len(fl_) >= 1, f"{quoi} : flèche absente")
    return fl_


def vertical(s_):
    return proche(s_[1], s_[3])


def horizontal(s_):
    return proche(s_[2], s_[4])


# --- Ex1, énoncé : la sonde dans la jardinière
c_ = CODE[0]
bac = re.findall(rf"\\draw\[cBac, line width=1\.6pt\] {PT} -- {PT} -- {PT} -- {PT};", c_)
ok(len(bac) == 1, "énoncé Ex1 : jardinière")
terre = pleins(c_, "cTerre!35")
carte_ = [r_ for r_ in rectangles(c_) if r_[0] == "otInk!70, line width=0.7pt, fill=cCarte!35"]
pistes = sorted(pleins(c_, "cCuivre"), key=lambda r_: r_[1])
vernis = [r_ for r_ in rectangles(c_) if r_[0] == "cVernis!80!black, line width=0.5pt"]
module = [r_ for r_ in rectangles(c_) if r_[0] == "otNavy, line width=0.9pt, fill=otNavy!6, rounded corners=4pt"]
ok(len(terre) == 1 and len(carte_) == 1 and len(pistes) == 2 and len(vernis) == 1 and len(module) == 1, "énoncé Ex1 : terre, carte, deux pistes, vernis, module")
if len(bac) == 1 and len(terre) == 1 and len(carte_) == 1 and len(pistes) == 2 and len(vernis) == 1 and len(module) == 1:
    b_ = [float(v) for v in bac[0]]
    X0, H0, X1, SOL_ = b_[0], b_[1], b_[4], terre[0][4]
    ok(proche(b_[0], b_[2]) and proche(b_[3], 0) and proche(b_[5], 0) and proche(b_[4], b_[6]) and proche(b_[1], b_[7]) and SOL_ < H0,
       "énoncé Ex1 : jardinière ouverte en haut, terre sous le bord")
    ok(X0 < terre[0][1] < terre[0][3] < X1 and 0 < terre[0][2] < 0.1, "énoncé Ex1 : terre dans la jardinière")
    K_ = carte_[0]
    ok(K_[2] < SOL_ < K_[4] and X0 < K_[1] < K_[3] < X1, "énoncé Ex1 : sonde plantée dans la terre, dépassant de la surface")
    p1_, p2_ = pistes
    ok(proche(p1_[2], p2_[2]) and proche(p1_[4], p2_[4]) and K_[1] < p1_[1] < p1_[3] < p2_[1] < p2_[3] < K_[3] and K_[2] < p1_[2] < SOL_ - 0.5
       and p1_[4] < K_[4], "énoncé Ex1 : deux pistes côte à côte sur la carte, descendant dans la terre")
    V_ = vernis[0]
    ok(V_[1] < p1_[1] and p2_[3] < V_[3] and V_[2] < p1_[2] and p1_[4] < V_[4] and K_[1] < V_[1] and V_[3] < K_[3], "énoncé Ex1 : vernis sur les deux pistes")
    M_ = module[0]
    ok(M_[2] > SOL_ and M_[1] > K_[3], "énoncé Ex1 : module hors de la terre, à côté de la sonde")
    fl_ = fils(c_)
    ok(len(fl_) == 2 and sorted(round((pl_[0][0] - (p_[1] + p_[3]) / 2), 3) for pl_, p_ in zip(sorted(fl_), (p1_, p2_))) == [0.0, 0.0]
       and all(len(pl_) == 3 and proche(pl_[0][1], K_[4]) and proche(pl_[0][0], pl_[1][0]) and proche(pl_[1][1], pl_[2][1]) and proche(pl_[2][0], M_[1])
               and M_[2] < pl_[2][1] < M_[4] for pl_ in fl_) and not proche(fl_[0][2][1], fl_[1][2][1]),
       "énoncé Ex1 : un fil du haut de chaque piste jusqu’au module")
    tige = [s_ for s_ in segments(c_) if s_[0] == "cFeuille!70!black, line width=1.4pt"]
    ok(len(tige) == 1 and proche(tige[0][2], SOL_) and tige[0][4] > SOL_ and X0 < tige[0][1] < X1 and tige[0][1] > M_[3], "énoncé Ex1 : plante sur la terre")
    lien_ = [s_ for s_ in segments(c_) if s_[0] == "cCuivre!70!black, line width=0.6pt"]
    ok(len(lien_) == 1 and proche(lien_[0][3], p2_[3]) and p1_[2] < lien_[0][2] < SOL_, "énoncé Ex1 : légende des pistes reliée aux pistes, dans la terre")
    d_ = re.findall(r"\\node\[anchor=south, draw=otInk!60[^\]]*\] at \((-?\d+\.\d+),(-?\d+\.\d+)\) \{\$\\Delta t = \d+\$ µs\};", c_)
    ok(len(d_) == 1 and M_[1] < float(d_[0][0]) < M_[3] and M_[2] < float(d_[0][1]) < M_[4], "énoncé Ex1 : affichage de Δt sur le module")
# --- Ex1 Q1 : la sonde vue comme un condensateur (coupe)
c_ = CODE[1]
pc_ = sorted(pleins(c_, "cCuivre"), key=lambda r_: r_[1])
cc_ = [r_ for r_ in rectangles(c_) if r_[0] == "otInk!70, line width=0.7pt, fill=cCarte!45"]
vc_ = pleins(c_, "cVernis!70")
tc_ = pleins(c_, "cTerre!25")
ok(len(pc_) == 2 and len(cc_) == 1 and len(vc_) == 1 and len(tc_) == 1, "Ex1 Q1 : carte, deux pistes, vernis, terre")
if len(pc_) == 2 and len(cc_) == 1 and len(vc_) == 1 and len(tc_) == 1:
    PP, PM = pc_
    ok(all(proche(p_[2], cc_[0][4]) for p_ in pc_) and all(p_[4] < vc_[0][4] for p_ in pc_) and proche(vc_[0][2], cc_[0][4])
       and vc_[0][1] < PP[1] and PM[3] < vc_[0][3] and proche(tc_[0][2], vc_[0][4]), "Ex1 Q1 : pistes posées sur la carte, sous le vernis, terre au-dessus")
    arcs = [(float(x), float(y), float(r)) for x, y, r in re.findall(rf"\\draw\[otNavy!70, line width=0\.7pt, dash pattern=on 3pt off 2pt\] {PT} arc\[start angle=180, "
                                                                     rf"end angle=0, radius={NBX}\];", c_)]
    fl_ = fleches(c_, "otNavy!70")
    ok(len(arcs) == 3 and len(fl_) == 3, "Ex1 Q1 : trois lignes de champ fléchées")
    for x, y, r in arcs:
        ok(PP[1] - 0.001 <= x < PP[3] and PM[1] < x + 2 * r <= PM[3] + 0.001 and proche(y, PP[4]) and y + r > vc_[0][4] and y + r < tc_[0][4],
           f"Ex1 Q1 : ligne de champ de rayon {r} de la piste + à la piste −, à travers la terre")
        ok(any(proche(s_[2], y + r) and proche(s_[4], y + r) and s_[3] > s_[1] and abs((s_[1] + s_[3]) / 2 - (x + r)) < 0.05 for s_ in fl_),
           f"Ex1 Q1 : flèche au sommet de la ligne de rayon {r}, de + vers −")
    n_p, n_m = noeud(c_, "piste $+q$"), noeud(c_, "piste $-q$")
    ok(proche(n_p[1], (PP[1] + PP[3]) / 2) and proche(n_m[1], (PM[1] + PM[3]) / 2) and n_p[2] < 0 and n_m[2] < 0, "Ex1 Q1 : +q sous la piste de gauche, −q sous celle de droite")
    tu_ = fleches(c_, "cTension")
    ok(len(tu_) == 1 and horizontal(tu_[0]) and proche(tu_[0][1], n_m[1]) and proche(tu_[0][3], n_p[1]) and tu_[0][2] < n_p[2],
       "Ex1 Q1 : flèche de tension u vers la piste + (potentiel le plus haut)")
# --- Ex1 Q2 : droites de charge à intensité constante (0,05 cm par µs, 1,2 cm par V)
X2_, Y2_ = (lambda d_: float(d_) * 7.0 / 140), (lambda u_: float(u_) * 3.6 / 3)
c_ = CODE[2]
for coul, cap_, dt_ in (("cSec", CS1, DTS1), ("cArrosee", CA1, DTA1)):
    cs = courbes(c_, coul)
    pente = I1 / (cap_ * PF) * MU                                     # V par µs : u = I t / C
    ok(len(cs) == 1 and memes(cs[0], [(0, 0), (X2_(U1 / pente), Y2_(U1))]) and U1 / pente == dt_, f"Ex1 Q2 : droite {coul} de pente I/C, issue de l’origine")
    ok(memes(points_(c_, coul), [(X2_(dt_), Y2_(U1))]), f"Ex1 Q2 : point {coul} à {float(dt_)} µs")
    ok(memes([(s_[1], s_[2], s_[3], s_[4]) for s_ in pointilles(c_, coul)], [R3_(X2_(dt_), Y2_(U1), X2_(dt_), 0)]), f"Ex1 Q2 : pointillé {coul}")
ok(memes([(s_[1], s_[2], s_[3], s_[4]) for s_ in pointilles(c_, "otMuted")], [R3_(0, Y2_(U1), X2_(DTA1), Y2_(U1))]), "Ex1 Q2 : pointillé de 2,5 V")
axe(c_, "Ex1 Q2", range(0, 141, 20), X2_, [F(j, 2) for j in range(7)], Y2_, yd=1)
grille(c_, 15, 13, "Ex1 Q2")
# --- Ex1 Q3 : échelle des capacités (0,028 cm par pF), zone d'arrosage sous le seuil
c_ = CODE[3]
KC_ = 0.028
graduations(c_, "Ex1 Q3", [(v, f"${v}$") for v in range(0, 251, 50)], lambda v: v * KC_, y=-0.12)
zone_ = pleins(c_, "cSeuilArrosage!18")
ok(len(zone_) == 1 and proche(zone_[0][1], 0) and proche(zone_[0][3], float(SE1) * KC_), "Ex1 Q3 : zone d’arrosage de 0 au seuil")
for v, coul, texte in ((CS1, "cSec", "terre sèche"), (SE1, "cSeuilArrosage", "seuil"), (CJ1, "otGreenDark", f"aujourd’hui : ${fr(CJ1)}$ pF"),
                       (CA1, "cArrosee", "terre arrosée")):
    tr_ = [s_ for s_ in segments(c_) if s_[0] == f"{coul}, line width=1.2pt"]
    ok(len(tr_) == 1 and vertical(tr_[0]) and proche(tr_[0][1], float(v) * KC_) and proche(tr_[0][2], 0), f"Ex1 Q3 : repère {texte} à {float(v)} pF")
    ok(memes([(x, y) for o, x, y, r in cercles(c_) if o == coul], [(float(v) * KC_, 0)]), f"Ex1 Q3 : point {texte} sur l’axe")
    n_ = noeud(c_, texte)
    ok(proche(n_[1], float(v) * KC_) and tr_ and n_[2] > tr_[0][4], f"Ex1 Q3 : « {texte} » au-dessus de son repère")
# --- Ex1 Q4 : barres des permittivités à la même échelle (0,075 cm par ε₀)
c_ = CODE[4]
for v, coul in ((1, "otMuted"), (CS1 / CAIR1, "cSec"), (EJ1, "otGreenDark"), (EPSE1, "cEau")):
    b_ = pleins(c_, coul)
    ok(len(b_) == 1 and proche(b_[0][1], 0) and proche(b_[0][3], float(v) * 0.075) and proche(b_[0][4] - b_[0][2], 0.4), f"Ex1 Q4 : barre {coul} de {float(v)} ε₀")
    n_ = noeud(c_, f"${fr(v)}\\,\\varepsilon_0$")
    ok(b_ and proche(n_[1], b_[0][3] + 0.1) and proche(n_[2], (b_[0][2] + b_[0][4]) / 2), f"Ex1 Q4 : valeur {float(v)} ε₀ au bout de sa barre")


# --- Ex2 : circuit de charge (générateur à gauche, R en haut, C à droite)
def circuit_charge(c_, quoi, declencheur, u_r):
    fin_ = [s_ for s_ in segments(c_) if s_[0] == "otInk, line width=0.9pt" and horizontal(s_) and proche(s_[3] - s_[1], 0.6)]
    epais = [s_ for s_ in segments(c_) if s_[0] == "otInk, line width=2.4pt"]
    R_ = [r_ for r_ in rectangles(c_) if r_[0] == "otInk, line width=0.9pt, fill=white"]
    arm = sorted([s_ for s_ in segments(c_) if s_[0] == "otInk, line width=2pt"], key=lambda s_: -s_[2])
    ok(len(fin_) == 1 and len(epais) == 1 and len(R_) == 1 and len(arm) == 2, f"{quoi} : générateur, résistance, condensateur")
    if not (len(fin_) == 1 and len(epais) == 1 and len(R_) == 1 and len(arm) == 2):
        return
    G1, G2, RR = fin_[0], epais[0], R_[0]
    xg, yp, ym = (G1[1] + G1[3]) / 2, G1[2], G2[2]
    ok(proche(xg, (G2[1] + G2[3]) / 2) and proche(G2[3] - G2[1], 0.3) and yp > ym, f"{quoi} : pôle + (grand trait fin) au-dessus du pôle − (petit trait épais)")
    plus = noeud(c_, "$+$")
    ok(plus[2] > yp and plus[1] > xg, f"{quoi} : « + » à côté du pôle +")
    H_ = (RR[2] + RR[4]) / 2
    xc = (arm[0][1] + arm[0][3]) / 2
    ok(proche(xc, (arm[1][1] + arm[1][3]) / 2) and all(horizontal(a_) for a_ in arm) and proche(arm[0][2] - arm[1][2], 0.2) and xc > RR[3],
       f"{quoi} : condensateur (deux armatures face à face) à droite de la résistance")
    polys = [[(xg, yp), (xg, H_), (RR[1], H_)], [(RR[3], H_), (xc, H_), (xc, arm[0][2])], [(xc, arm[1][2]), (xc, 0), (xg, 0), (xg, ym)], [(G1[1], yp), (G1[3], yp)]]
    if declencheur:
        bt = [r_ for r_ in rectangles(c_) if r_[0] == "otNavy, line width=0.9pt, fill=otNavy!6, rounded corners=4pt"]
        ok(len(bt) == 1 and bt[0][1] > xc, f"{quoi} : déclencheur à droite du condensateur")
        if bt:
            xd = (bt[0][1] + bt[0][3]) / 2
            polys += [[(xc, H_), (xd, H_), (xd, bt[0][4])], [(xc, 0), (xd, 0), (xd, bt[0][2])]]
        ok(noeuds_ronds(c_) == sorted([R3_(xc, H_), R3_(xc, 0)]), f"{quoi} : déclencheur branché aux bornes du condensateur")
    else:
        ok(noeuds_ronds(c_) == [], f"{quoi} : pas de dérivation")
    meme_cablage(c_, polys, quoi)
    var_ = [s_ for s_ in segments(c_) if s_[0].startswith("otInk, line width=0.8pt, -{Stealth")]
    ok(len(var_) == 1 and var_[0][1] < RR[1] and var_[0][3] > RR[3] and var_[0][2] < RR[2] and var_[0][4] > RR[4], f"{quoi} : résistance réglable (flèche oblique)")
    i_ = fleches(c_, "cCourant")
    ok(len(i_) == 1 and horizontal(i_[0]) and proche(i_[0][2], H_) and xg < i_[0][1] < i_[0][3] < RR[1],
       f"{quoi} : courant i sur le fil du haut, sortant de la borne + vers la résistance")
    tu_ = fleches(c_, "cTension")
    e_ = [s_ for s_ in tu_ if vertical(s_) and s_[1] < xg]
    ok(len(e_) == 1 and e_[0][4] > e_[0][2] and e_[0][2] < ym and e_[0][4] > yp, f"{quoi} : flèche E vers la borne + (convention générateur)")
    u_ = [s_ for s_ in tu_ if vertical(s_) and RR[3] < s_[1] < xc]
    ok(len(u_) == 1 and u_[0][4] > u_[0][2] and u_[0][2] < arm[1][2] and u_[0][4] > arm[0][2],
       f"{quoi} : flèche u vers l’armature qui reçoit le courant (convention récepteur)")
    ur_ = [s_ for s_ in tu_ if horizontal(s_) and s_[2] > RR[4]]
    ok(len(ur_) == (1 if u_r else 0) and all(s_[3] < s_[1] and s_[3] < RR[1] and s_[1] > RR[3] for s_ in ur_),
       f"{quoi} : flèche u_R opposée au courant (convention récepteur)")
    ok(len(tu_) == 2 + u_r, f"{quoi} : flèches de tension")
    for tx, coul in (("$E$", e_), ("$u$", u_)):
        n_ = noeud(c_, tx)
        ok(coul and n_[1] < coul[0][1] and proche(n_[2], (coul[0][2] + coul[0][4]) / 2), f"{quoi} : « {tx} » à gauche de sa flèche")
    n_ = noeud(c_, "$R$")
    ok(proche(n_[1], (RR[1] + RR[3]) / 2) and n_[2] < RR[2], f"{quoi} : « R » sous la résistance")
    n_ = noeud(c_, "$C$")
    ok(n_[1] > arm[0][3] and proche(n_[2], (arm[0][2] + arm[1][2]) / 2), f"{quoi} : « C » à droite du condensateur")


circuit_charge(CODE[5], "énoncé Ex2", True, False)
circuit_charge(CODE[6], "Ex2 Q1", False, True)
# --- Ex2 Q2 : charge (0,35 cm par s, 0,275 cm par V), tangente à l'origine jusqu'à (τ, E)
X7_, Y7_ = (lambda d_: float(d_) * 7.0 / 20), (lambda u_: float(u_) * 3.85 / 14)
fch2 = lambda d_: E2 * (1 - ex_(-F(d_) / TAU2))                       # noqa: E731
c_ = CODE[7]
cs = courbes(c_, "cEssuie")
suit(cs[0] if len(cs) == 1 else [], X7_, lambda d_: Y7_(fch2(d_)), [F(j, 4) for j in range(81)], "Ex2 Q2 : courbe de charge")
tg_ = [s_ for s_ in segments(c_) if s_[0] == "otGreenDark, line width=0.9pt, dash pattern=on 4pt off 2pt"]
ok(len(tg_) == 1 and memes([R3_(*tg_[0][1:])], [R3_(0, 0, X7_(TAU2), Y7_(E2))]), "Ex2 Q2 : tangente à l’origine, de pente E/τ, qui atteint E à t = τ")
ok(memes(points_(c_, "otGreenDark"), [(X7_(TAU2), Y7_(UTAU2))]), "Ex2 Q2 : point (τ ; 63 % de E)")
lecture(c_, "otGreenDark", [(X7_(TAU2), Y7_(UTAU2))], "Ex2 Q2 : pointillés de lecture de τ")
ok(memes([(s_[1], s_[2], s_[3], s_[4]) for s_ in pointilles(c_, "otMuted")], [R3_(0, Y7_(E2), X7_(20), Y7_(E2))]), "Ex2 Q2 : asymptote u = E")
axe(c_, "Ex2 Q2", range(0, 21, 2), X7_, range(0, 15, 2), Y7_)
grille(c_, 21, 15, "Ex2 Q2")
# --- Ex2 Q3 : durée de la pause (0,7 cm par s)
X8_, Y8_ = (lambda d_: float(d_) * 7.0 / 10), Y7_
c_ = CODE[8]
cs = courbes(c_, "cEssuie")
suit(cs[0] if len(cs) == 1 else [], X8_, lambda d_: Y8_(fch2(d_)), [F(j, 6) for j in range(61)], "Ex2 Q3 : courbe de charge")
se_ = [s_ for s_ in segments(c_) if s_[0] == "cSeuil, line width=1.0pt, dash pattern=on 4pt off 2pt"]
ok(len(se_) == 1 and horizontal(se_[0]) and proche(se_[0][2], Y8_(US2)) and proche(se_[0][1], 0) and proche(se_[0][3], X8_(10)), "Ex2 Q3 : seuil u_s")
ok(abs(fch2(TS2) - US2) < F(1, 10 ** 30) and memes(points_(c_, "otGreenDark"), [(X8_(TS2), Y8_(US2))]), "Ex2 Q3 : la courbe atteint le seuil à t_s")
lecture(c_, "otGreenDark", [(X8_(TS2), Y8_(US2))], "Ex2 Q3 : pointillé de t_s", horizontal=False)
ct_ = cotes(c_)
ok(len(ct_) == 1 and proche(ct_[0][1], 0) and proche(ct_[0][3], X8_(TS2)) and ct_[0][2] < 0, "Ex2 Q3 : cote de la pause, de 0 à t_s")
axe(c_, "Ex2 Q3", range(0, 11), X8_, range(0, 15, 2), Y8_)
grille(c_, 21, 15, "Ex2 Q3")
# --- Ex2 Q4 : pause proportionnelle à R (0,035 cm par kΩ, 0,175 cm par s)
X9_, Y9_ = (lambda r_: float(r_) * 7.0 / 200), (lambda t_: float(t_) * 3.85 / 22)
c_ = CODE[9]
PENTE2 = C2 * MU * 1000 * LN3                                         # secondes par kΩ
ok(TMIN2 / RMIN2 == TMAX2 / RMAX2 == PENTE2 and abs(RP2 / 1000 * PENTE2 - P2) < F(1, 10 ** 30), "Ex2 Q4 : t_s = RC ln 3, proportionnelle à R")
pr_ = [s_ for s_ in segments(c_) if s_[0] == "cEssuie!45, line width=0.8pt, dash pattern=on 3pt off 2pt"]
ok(len(pr_) == 1 and memes([R3_(*pr_[0][1:])], [R3_(0, 0, X9_(200), Y9_(200 * PENTE2))]), "Ex2 Q4 : droite issue de l’origine")
cs = courbes(c_, "cEssuie")
ok(len(cs) == 1 and memes(cs[0], [(X9_(RMIN2), Y9_(TMIN2)), (X9_(RMAX2), Y9_(TMAX2))]), "Ex2 Q4 : plage de réglage de 18 à 180 kΩ")
ok(memes(points_(c_, "cEssuie"), [(X9_(RMIN2), Y9_(TMIN2)), (X9_(RMAX2), Y9_(TMAX2))]), "Ex2 Q4 : pauses extrêmes")
ok(memes(points_(c_, "otGreenDark"), [(X9_(RP2 / 1000), Y9_(P2))]), "Ex2 Q4 : point de la pause de 10 s")
lecture(c_, "otGreenDark", [(X9_(RP2 / 1000), Y9_(P2))], "Ex2 Q4 : pointillés de lecture de R")
axe(c_, "Ex2 Q4", range(0, 201, 40), X9_, range(0, 21, 4), Y9_)
grille(c_, 21, 12, "Ex2 Q4")
# --- Ex3 : décharge (0,008 cm par s, 0,7 cm par V)
X10_, Y10_ = (lambda d_: float(d_) * 7.2 / 900), (lambda u_: float(u_) * 3.85 / F(11, 2))
fdech3 = lambda d_: U03 * ex_(-F(d_) / TAU3)                          # noqa: E731
for i in (10, 12, 14):
    c_ = CODE[i]
    cs = courbes(c_, "cFeu")
    suit(cs[0] if len(cs) == 1 else [], X10_, lambda d_: Y10_(fdech3(d_)), [10 * j for j in range(91)], f"{NOM[i]} : courbe de décharge")
    axe(c_, NOM[i], range(0, 901, 90), X10_, range(0, 6), Y10_)
    grille(c_, 31, 12, NOM[i])
ok(not cercles(CODE[10]) and not pointilles(CODE[10], "otMuted") and [s_ for s_ in segments(CODE[10]) if "dash pattern" in s_[0]] == [],
   "énoncé Ex3 : ni point, ni tangente, ni lecture sur la courbe")


# --- Ex3 Q1 : circuit de décharge (C à gauche, feu à droite)
def circuit_decharge(c_, quoi):
    arm = sorted([s_ for s_ in segments(c_) if s_[0] == "otInk, line width=2pt"], key=lambda s_: -s_[2])
    R_ = [r_ for r_ in rectangles(c_) if r_[0] == "otInk, line width=0.9pt, fill=white"]
    ok(len(arm) == 2 and len(R_) == 1 and not [s_ for s_ in segments(c_) if s_[0] == "otInk, line width=2.4pt"], f"{quoi} : condensateur et feu, sans générateur")
    if not (len(arm) == 2 and len(R_) == 1):
        return
    RR = R_[0]
    xc, xr = (arm[0][1] + arm[0][3]) / 2, (RR[1] + RR[3]) / 2
    ok(proche(arm[0][2] - arm[1][2], 0.2) and xr > xc and proche(RR[3] - RR[1], 0.3) and proche(RR[4] - RR[2], 0.84), f"{quoi} : feu (résistance verticale) à droite")
    H_ = max(p_[1] for pl in fils(c_) for p_ in pl) if fils(c_) else 0
    meme_cablage(c_, [[(xc, arm[0][2]), (xc, H_), (xr, H_), (xr, RR[4])], [(xc, arm[1][2]), (xc, 0), (xr, 0), (xr, RR[2])]], quoi)
    i_ = fleches(c_, "cCourant")
    ok(len(i_) == 1 and horizontal(i_[0]) and proche(i_[0][2], H_) and xc < i_[0][3] < i_[0][1] < xr, f"{quoi} : i orienté vers l’armature + (en haut)")
    tu_ = fleches(c_, "cTension")
    u_ = [s_ for s_ in tu_ if vertical(s_) and s_[1] < xc]
    ur_ = [s_ for s_ in tu_ if vertical(s_) and s_[1] > xr]
    ok(len(tu_) == 2 and len(u_) == 1 and u_[0][4] > u_[0][2] and u_[0][2] < arm[1][2] and u_[0][4] > arm[0][2],
       f"{quoi} : flèche u vers l’armature + (convention récepteur, i entre par le haut)")
    ok(len(ur_) == 1 and ur_[0][4] < ur_[0][2] and ur_[0][4] < RR[2] and ur_[0][2] > RR[4],
       f"{quoi} : flèche u_R vers le bas, opposée à i qui monte dans le feu (convention récepteur)")
    for tx, f_, cote_ in (("$u$", u_, -1), ("$u_R$", ur_, 1)):
        n_ = noeud(c_, tx)
        ok(f_ and (n_[1] - f_[0][1]) * cote_ > 0 and proche(n_[2], (f_[0][2] + f_[0][4]) / 2), f"{quoi} : « {tx} » à côté de sa flèche")
    n_ = noeud(c_, "feu arrière")
    ok(n_[1] > xr, f"{quoi} : « feu arrière » à côté du feu")


circuit_decharge(CODE[11], "Ex3 Q1")
# --- Ex3 Q2 : tangente à l'origine jusqu'à (τ, 0) ; 37 % de U₀ à t = τ
c_ = CODE[12]
tg_ = [s_ for s_ in segments(c_) if s_[0] == "otGreenDark, line width=0.9pt, dash pattern=on 4pt off 2pt"]
ok(len(tg_) == 1 and memes([R3_(*tg_[0][1:])], [R3_(0, Y10_(U03), X10_(TAU3), 0)]), "Ex3 Q2 : tangente à l’origine, de pente −U₀/τ, qui coupe l’axe à τ")
ok(memes(points_(c_, "otGreenDark"), [(X10_(TAU3), Y10_(UT3))]) and abs(fdech3(TAU3) - UT3) < F(1, 10 ** 40), "Ex3 Q2 : point (τ ; 37 % de U₀) sur la courbe")
lecture(c_, "otGreenDark", [(X10_(TAU3), Y10_(UT3))], "Ex3 Q2 : pointillés de lecture")
# --- Ex3 Q3 : intensité négative (axe des temps en haut ; 0,18 cm par mA)
X13_, Y13_ = (lambda d_: float(d_) * 7.2 / 900), (lambda i_: 3.6 * (1 + float(i_) / 20))
c_ = CODE[13]
cs = courbes(c_, "cFeu")
suit(cs[0] if len(cs) == 1 else [], X13_, lambda d_: Y13_(I03 * 1000 * ex_(-F(d_) / TAU3)), [10 * j for j in range(91)], "Ex3 Q3 : intensité i(t)")
ok(cs and all(y < 3.6 for _, y in cs[0]), "Ex3 Q3 : intensité négative, sous l’axe des temps")
ax_ = [s_ for s_ in segments(c_) if s_[0].startswith("otMuted, line width=0.7pt, -{Stealth")]
ok(len(ax_) == 2 and any(horizontal(s_) and proche(s_[2], Y13_(0)) and s_[3] > s_[1] for s_ in ax_), "Ex3 Q3 : axe des temps à i = 0")
ok(memes(points_(c_, "otGreenDark"), [(X13_(0), Y13_(I03 * 1000)), (X13_(TAU3), Y13_(IT3 * 1000))]), "Ex3 Q3 : i(0) et i(τ)")
ok(memes([(s_[1], s_[2], s_[3], s_[4]) for s_ in pointilles(c_, "otGreenDark")], [R3_(X13_(TAU3), Y13_(IT3 * 1000), X13_(TAU3), Y13_(0))]),
   "Ex3 Q3 : pointillé de τ jusqu’à l’axe des temps")
for v in range(-20, 1, 5):
    ok(any(n_[3] == ("$0$" if v == 0 else f"${v}$") and "anchor=east," in n_[0] and proche(n_[2], Y13_(v)) for n_ in noeuds(c_)), f"Ex3 Q3 : graduation {v} mA")
for v in range(90, 901, 90):
    ok(any(n_[3] == f"${v}$" and "anchor=south," in n_[0] and proche(n_[1], X13_(v)) and proche(n_[2], Y13_(0) + 0.08) for n_ in noeuds(c_)),
       f"Ex3 Q3 : graduation {v} s")
grille(c_, 31, 11, "Ex3 Q3")
# --- Ex3 Q4 : seuil de 2,0 V atteint à t = τ ln 2,5
c_ = CODE[14]
se_ = [s_ for s_ in segments(c_) if s_[0] == "cSeuil, line width=1.0pt, dash pattern=on 4pt off 2pt"]
ok(len(se_) == 1 and horizontal(se_[0]) and proche(se_[0][2], Y10_(US3)), "Ex3 Q4 : seuil de visibilité")
ok(abs(fdech3(D3) - US3) < F(1, 10 ** 30) and memes(points_(c_, "otGreenDark"), [(X10_(D3), Y10_(US3))]), "Ex3 Q4 : la courbe atteint le seuil à t")
lecture(c_, "otGreenDark", [(X10_(D3), Y10_(US3))], "Ex3 Q4 : pointillé de t", horizontal=False)
ct_ = cotes(c_)
ok(len(ct_) == 1 and proche(ct_[0][1], 0) and proche(ct_[0][3], X10_(D3)), "Ex3 Q4 : cote de la durée d’éclairage")
# --- Ex4, énoncé : cellule de mémoire vive
c_ = CODE[15]
nv_ = [s_ for s_ in segments(c_) if s_[0] == "otNavy, line width=1.6pt"]
bit_ = [s_ for s_ in nv_ if vertical(s_)]
mot_ = [s_ for s_ in nv_ if horizontal(s_)]
arm = sorted([s_ for s_ in segments(c_) if s_[0] == "cMemoire, line width=2pt"], key=lambda s_: -s_[2])
rf_ = [r_ for r_ in rectangles(c_) if r_[0] == "otMuted, line width=0.9pt, fill=white, dash pattern=on 2.5pt off 1.5pt"]
lame = [s_ for s_ in segments(c_) if s_[0] == "otInk, line width=0.9pt" and not horizontal(s_) and not vertical(s_)]
ok(len(bit_) == 1 and len(mot_) == 1 and len(arm) == 2 and len(rf_) == 1 and len(lame) == 1, "énoncé Ex4 : ligne de bit, ligne de mot, condensateur, fuites, transistor")
if len(bit_) == 1 and len(mot_) == 1 and len(arm) == 2 and len(rf_) == 1 and len(lame) == 1:
    xb_, k1_, xc_, RF_ = bit_[0][1], lame[0][1], (arm[0][1] + arm[0][3]) / 2, rf_[0]
    yk_ = lame[0][2]
    ouvert = re.findall(rf"\\draw\[otInk, line width=0\.9pt, fill=white\] {PT} circle \(2pt\);", c_)
    ok(len(ouvert) == 1 and proche(float(ouvert[0][1]), yk_) and float(ouvert[0][0]) > k1_ and lame[0][4] > yk_, "énoncé Ex4 : transistor en interrupteur ouvert")
    k2_ = float(ouvert[0][0]) if ouvert else 0
    xf_, ym_ = (RF_[1] + RF_[3]) / 2, min(p_[1] for pl in fils(c_) for p_ in pl if len(pl) == 4) if fils(c_) else 0
    ok(xb_ < k1_ < k2_ < xc_ < xf_ and arm[1][2] < arm[0][2] < yk_ and ym_ < RF_[2] < RF_[4] < yk_, "énoncé Ex4 : bit → transistor → condensateur, fuites à côté")
    masse_ = sorted([s_ for s_ in fils(c_) if len(s_) == 2 and proche(s_[0][1], s_[1][1]) and abs(s_[0][0] - s_[1][0]) < 0.4 and s_[0][1] < ym_],
                    key=lambda s_: -s_[0][1])
    meme_cablage(c_, [[(xb_, yk_), (k1_, yk_)], [(k2_, yk_), (xf_, yk_), (xf_, RF_[4])], [(xc_, yk_), (xc_, arm[0][2])],
                      [(xc_, arm[1][2]), (xc_, ym_), (xf_, ym_), (xf_, RF_[2])], [(xc_, ym_), (xc_, ym_ - 0.12)], [(k1_, yk_), lame[0][3:5]]]
                 + [[(xc_ - l_ / 2, ym_ - 0.12 - 0.1 * j_), (xc_ + l_ / 2, ym_ - 0.12 - 0.1 * j_)] for j_, l_ in enumerate((0.36, 0.24, 0.12))],
                 "énoncé Ex4 : condensateur et résistance de fuite en parallèle, entre le transistor et la masse")
    ok(noeuds_ronds(c_) == sorted([R3_(xb_, yk_), R3_(k1_, yk_), R3_(xc_, yk_), R3_(xc_, ym_)]), "énoncé Ex4 : points de connexion")
    cde_ = [s_ for s_ in segments(c_) if s_[0] == "otNavy, line width=0.7pt, dash pattern=on 2pt off 1.5pt"]
    ok(len(cde_) == 1 and vertical(cde_[0]) and proche(cde_[0][1], (k1_ + k2_) / 2) and proche(cde_[0][4], mot_[0][2]) and cde_[0][2] > yk_
       and mot_[0][1] < cde_[0][1] < mot_[0][3], "énoncé Ex4 : la ligne de mot commande le transistor")
    ok(bit_[0][2] < yk_ < bit_[0][4] and mot_[0][2] > yk_, "énoncé Ex4 : lignes de bit et de mot")
    n_ = noeud(c_, "$C$")
    ok(n_[1] < xc_ and proche(n_[2], (arm[0][2] + arm[1][2]) / 2), "énoncé Ex4 : « C » à côté du condensateur")
    n_ = noeud(c_, "$R_f$ :")
    ok(n_[1] > RF_[3] and RF_[2] < n_[2] < RF_[4], "énoncé Ex4 : « R_f » à côté de la résistance de fuite")
# --- Ex4 Q1 : calcul en chaîne
chaine_ok(CODE[16], "cMemoire", 3, "Ex4 Q1")
# --- Ex4 Q2 : écriture d'un bit (7/0,6 cm par ns, 3,6/1,4 cm par V)
X17_, Y17_ = (lambda d_: float(d_) * 7.0 / F(6, 10)), (lambda u_: float(u_) * 3.6 / F(14, 10))
T4NS = TAU4 * 10 ** 9
fch4 = lambda d_: E4 * (1 - ex_(-F(d_) / T4NS))                       # noqa: E731
c_ = CODE[17]
cs = courbes(c_, "cMemoire")
suit(cs[0] if len(cs) == 1 else [], X17_, lambda d_: Y17_(fch4(d_)), [F(j, 100) for j in range(61)], "Ex4 Q2 : charge de la cellule")
ok(memes(points_(c_, "otGreenDark"), [(X17_(T4NS), Y17_(fch4(T4NS))), (X17_(5 * T4NS), Y17_(fch4(5 * T4NS)))]), "Ex4 Q2 : points à τ et à 5τ")
lecture(c_, "otGreenDark", [(X17_(T4NS), Y17_(fch4(T4NS))), (X17_(5 * T4NS), Y17_(fch4(5 * T4NS)))], "Ex4 Q2 : pointillés de τ et 5τ", horizontal=False)
ok(memes([(s_[1], s_[2], s_[3], s_[4]) for s_ in pointilles(c_, "otMuted")], [R3_(0, Y17_(E4), X17_(F(6, 10)), Y17_(E4))]), "Ex4 Q2 : asymptote u = E")
axe(c_, "Ex4 Q2", [F(j, 10) for j in range(7)], X17_, [F(j, 5) for j in range(8)], Y17_, xd=1, yd=1)
grille(c_, 13, 15, "Ex4 Q2")
# --- Ex4 Q3 : fuites et rafraîchissement (0,045 cm par ms)
X18_, Y18_ = (lambda d_: float(d_) * 7.2 / 160), Y17_
TF4MS, TL4MS = TF4 * 1000, TL4 * 1000
fuite = lambda d_: E4 * ex_(-F(d_) / TF4MS)                           # noqa: E731
c_ = CODE[18]
cs = sorted(courbes(c_, "cMemoire"), key=lambda p_: p_[0][0])
ok(len(cs) == 2, "Ex4 Q3 : deux décharges entre trois écritures")
for k_, pts_ in enumerate(cs[:2]):
    suit(pts_, lambda d_: X18_(k_ * RAF4 + d_), lambda d_: Y18_(fuite(d_)), [2 * j for j in range(33)], f"Ex4 Q3 : décharge n° {k_ + 1}")
sauts = [s_ for s_ in segments(c_) if s_[0] == "cMemoire, line width=1.3pt"]
ok(memes([R3_(*s_[1:]) for s_ in sauts], [R3_(X18_(k_ * RAF4), Y18_(UR4), X18_(k_ * RAF4), Y18_(E4)) for k_ in (1, 2)]) and abs(fuite(RAF4) - UR4) < F(1, 10 ** 40),
   "Ex4 Q3 : chaque rafraîchissement remet la tension à E")
cs_ = courbes(c_, "cMemoire!45")
suit(cs_[0] if len(cs_) == 1 else [], X18_, lambda d_: Y18_(fuite(d_)), [RAF4 + (TL4MS - RAF4) * j / 10 for j in range(11)],
     "Ex4 Q3 : décharge sans rafraîchissement", tol=0.0011)
se_ = [s_ for s_ in segments(c_) if s_[0] == "cSeuil, line width=1.0pt, dash pattern=on 4pt off 2pt"]
ok(len(se_) == 1 and horizontal(se_[0]) and proche(se_[0][2], Y18_(US4)), "Ex4 Q3 : seuil de lecture")
ok(abs(fuite(TL4MS) - US4) < F(1, 10 ** 30) and memes(points_(c_, "cMemoire!60"), [(X18_(TL4MS), Y18_(US4))]), "Ex4 Q3 : seuil atteint à 83 ms")
ok(memes([(s_[1], s_[2], s_[3], s_[4]) for s_ in pointilles(c_, "cMemoire!60")], [R3_(X18_(TL4MS), Y18_(US4), X18_(TL4MS), 0)]), "Ex4 Q3 : pointillé de 83 ms")
ok(memes(points_(c_, "otGreenDark"), [(X18_(RAF4), Y18_(UR4))]), "Ex4 Q3 : tension au premier rafraîchissement")
axe(c_, "Ex4 Q3", range(0, 161, 32), X18_, [F(j, 5) for j in range(8)], Y18_, yd=1)
grille(c_, 21, 15, "Ex4 Q3")
# --- Ex4 Q4 : à 85 °C et à 95 °C (0,06 cm par ms)
X19_ = lambda d_: float(d_) * 7.2 / 120                                # noqa: E731
c_ = CODE[19]
for coul, tau_, tl_ in (("cMemoire", TF4MS, TL4MS), ("cChaud", TF95 * 1000, TL95 * 1000)):
    cs = courbes(c_, coul)
    suit(cs[0] if len(cs) == 1 else [], X19_, lambda d_: Y17_(E4 * ex_(-F(d_) / tau_)), [2 * j for j in range(61)], f"Ex4 Q4 : décharge {coul}")
    ok(memes([(s_[1], s_[2], s_[3], s_[4]) for s_ in pointilles(c_, coul)], [R3_(X19_(tl_), Y17_(US4), X19_(tl_), 0)])
       and abs(E4 * ex_(-tl_ / tau_) - US4) < F(1, 10 ** 30), f"Ex4 Q4 : seuil atteint à {float(tl_):.1f} ms ({coul})")
ok(memes(points_(c_, "otGreenDark"), [(X19_(TL4MS), Y17_(US4)), (X19_(TL95 * 1000), Y17_(US4))]), "Ex4 Q4 : points sur le seuil")
ok(TF95 * 2 == TF4, "Ex4 Q4 : fuite deux fois plus rapide à 95 °C")
se_ = [s_ for s_ in segments(c_) if s_[0] == "cSeuil, line width=1.0pt, dash pattern=on 4pt off 2pt"]
ok(len(se_) == 1 and horizontal(se_[0]) and proche(se_[0][2], Y17_(US4)) and proche(se_[0][1], 0) and proche(se_[0][3], X19_(120)), "Ex4 Q4 : seuil de lecture")
axe(c_, "Ex4 Q4", range(0, 113, 16), X19_, [F(j, 5) for j in range(8)], Y17_, yd=1)
grille(c_, 16, 15, "Ex4 Q4")
# --- carte : titres des exercices, courbe de charge
th_ = [th.strip() for _, th in re.findall(r"^\| (\d) \| ([^|]+) \| [^|]+ \|$", CORPS, re.M)]
ok(len(th_) == 4 and [th_[0], th_[1], th_[2].removesuffix(" à l’arrêt"), f"Type bac : {th_[3][0].lower()}{th_[3][1:]}"]
   == [t_ for t_ in re.findall(r"\{([^{}]*)\};", CODE[20])][2:6], "carte : titres des exercices")
cs = re.findall(r"\\draw\[cEssuie, line width=1.2pt, line join=round\] plot coordinates \{([^{}]*)\};", CODE[20])
suit([(float(x), float(y)) for x, y in re.findall(PT, cs[0])] if len(cs) == 1 else [], lambda d_: 6.9 + float(d_) / 5 * 1.6,
     lambda d_: 3.45 + (1 - math.exp(-float(d_))) * 0.85, [F(j, 8) for j in range(41)], "carte : courbe de charge")
# une couleur par objet, propre à son exercice ; courant, tension et seuils partagés (la carte reprend la couleur de l'essuie-glace)
PROPRES_COUL = {1: {"cCuivre", "cVernis", "cCarte", "cTerre", "cBac", "cFeuille", "cSec", "cArrosee", "cSeuilArrosage", "cEau"}, 2: {"cEssuie"}, 3: {"cFeu"},
                4: {"cMemoire", "cChaud"}}
COMMUNES = {"cCourant", "cTension", "cSeuil"}
DEFINIES = set(re.findall(r"\\definecolor\{(c[A-Z]\w*)\}", FIG.PREAMBULE_EXTRA))
ok(DEFINIES == set().union(*PROPRES_COUL.values()) | COMMUNES, "couleurs définies = couleurs des exercices")
ok(len(set(re.findall(r"\\definecolor\{c[A-Z]\w*\}\{HTML\}\{(\w{6})\}", FIG.PREAMBULE_EXTRA))) == len(DEFINIES), "couleurs toutes différentes")
for nom, c_ in code.items():
    utilisees = set(re.findall(r"\b(c[A-Z][A-Za-z]*)\b", c_))
    ok(utilisees <= DEFINIES, f"{nom} : couleur inconnue {utilisees - DEFINIES}")
    ex_n = noms_fig.index(nom) // 5 + 1 if nom != INFO["vignette"] else 2
    autres_c = set().union(*(v_ for e_, v_ in PROPRES_COUL.items() if e_ != ex_n))
    ok(not utilisees & autres_c, f"{nom} : couleur d’un autre exercice {utilisees & autres_c}")
ok(all(COURANT_ in CODE[i] for i, COURANT_ in ((5, "cCourant"), (6, "cCourant"), (11, "cCourant"))) and "cTension" in CODE[1], "courant et tensions dans les circuits")

# --- descriptions des images (exactes)
ALTS_ATTENDUS = [
    'Une sonde plantée dans la terre d’une jardinière : deux pistes de cuivre côte à côte, sous un vernis isolant, reliées à un module de mesure qui charge la sonde à I = 5,0 µA et affiche Δt = 80 µs',
    'Coupe de la sonde : la piste de gauche porte la charge +q, celle de droite −q ; les lignes de champ électrique passent dans la terre, l’isolant du condensateur ; sous u = 2,5 V, q = C u = 1,25 × 10⁻¹⁰ C',
    'Tension aux bornes de la sonde en fonction du temps, à intensité constante : deux droites issues de l’origine ; 2,5 V sont atteints en 25 µs dans la terre sèche, 50 pF, et en 125 µs dans la terre arrosée, 250 pF',
    'Échelle des capacités de la sonde : terre sèche 50 pF, seuil d’arrosage 100 pF, aujourd’hui 160 pF, terre arrosée 250 pF ; l’arrosage se déclenche sous le seuil',
    'Barres à la même échelle : permittivité de l’air, ε₀, de la terre sèche, 5 ε₀, de la terre aujourd’hui, 16 ε₀, et de l’eau, 80 ε₀',
    'Circuit de l’essuie-glace intermittent : la batterie de tension E, la résistance réglable R et le condensateur C sont en série ; le déclencheur du balayage est branché aux bornes du condensateur, de tension u ; le courant i sort de la borne + de la batterie',
    'Le circuit de charge avec ses trois tensions E, u_R et u : la loi des mailles E = u_R + u donne l’équation différentielle RC du/dt + u = E',
    'Charge du condensateur pour R = 39 kΩ : la tension monte de 0 vers E = 12 V ; la tangente à l’origine atteint 12 V à t = τ = 3,9 s, instant où u vaut 63 % de E, 7,6 V',
    'La courbe de charge coupe le seuil u_s = 8,0 V à t_s ≈ 4,3 s : c’est la durée de la pause avant le balayage',
    'Durée de la pause en fonction de la résistance : une droite qui passe par l’origine ; 2,0 s pour 18 kΩ, 19,8 s pour 180 kΩ et 10 s pour R ≈ 91 kΩ',
    'Tension aux bornes du condensateur du feu arrière en fonction du temps, de 0 à 900 s, sur un quadrillage : elle part de 5,0 V à l’arrêt du vélo et décroît vers 0',
    'Circuit de décharge : le condensateur C et le feu arrière, de résistance R, forment une seule maille ; u + u_R = 0 donne RC du/dt + u = 0',
    'Courbe de décharge : la tangente à l’origine coupe l’axe des temps à τ = 270 s, instant où la tension ne vaut plus que 37 % de 5,0 V, 1,84 V',
    'Intensité du courant pendant la décharge, négative : −18,5 mA à l’arrêt du vélo, −6,8 mA à t = τ = 270 s, puis elle tend vers 0',
    'La tension du condensateur descend à 2,0 V au bout de t ≈ 247 s, environ 4 min : jusque-là, le feu reste bien visible',
    'Une cellule de mémoire vive : la ligne de bit est reliée au condensateur C par un transistor, commandé par la ligne de mot ; une résistance R_f, en pointillés, modélise les fuites du condensateur',
    'Calcul en deux étapes : un condensateur de 20 fF chargé sous 1,2 V porte q = C E = 2,4 × 10⁻¹⁴ C ; divisée par e = 1,60 × 10⁻¹⁹ C, cette charge donne N = 1,5 × 10⁵ électrons',
    'Écriture d’un bit : la tension du condensateur monte de 0 vers 1,2 V ; τ = 0,10 ns et la charge est terminée à 5τ = 0,50 ns, moins d’une nanoseconde',
    'Tension d’une cellule entre deux rafraîchissements : elle décroît de 1,2 V à 0,70 V en 64 ms, puis le rafraîchissement la remet à 1,2 V ; sans rafraîchissement, elle passerait sous le seuil de lecture, 0,60 V, à 83 ms',
    'Décroissance de la tension d’une cellule à 85 °C, τ_f = 120 ms, et à 95 °C, τ_f = 60 ms : le seuil de 0,60 V est atteint à 83 ms et à 42 ms',
    'Aperçu : exercices corrigés sur le circuit RC et le condensateur en Terminale, avec la courbe de charge d’un condensateur',
]
ok([f["alt"] for f in INFO["figures"]] == ALTS_ATTENDUS, "descriptions des images ≠ attendues")


def txt(x, d=None):
    return fr(x, d).replace("\\,", " ").replace("{,}", ",")


EXP_U = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")


def txt_sci(x, d):
    m_, e = expo(arr_sci(x, d))
    return f"{txt(m_, d)} × 10{str(e).translate(EXP_U)}"


A_ = {f["nom"]: f["alt"] for f in INFO["figures"]}
for i, m_ in ((0, f"charge la sonde à I = {txt(I1 / MU, 1)} µA et affiche Δt = {txt(DT1)} µs"),
              (1, f"sous u = {txt(U1)} V, q = C u = {txt_sci(Q1, 2)} C"),
              (2, f"{txt(U1)} V sont atteints en {txt(DTS1)} µs dans la terre sèche, {txt(CS1)} pF, et en {txt(DTA1)} µs dans la terre arrosée, {txt(CA1)} pF"),
              (3, f"terre sèche {txt(CS1)} pF, seuil d’arrosage {txt(SE1)} pF, aujourd’hui {txt(CJ1)} pF, terre arrosée {txt(CA1)} pF ; l’arrosage se "
                  "déclenche sous le seuil"),
              (4, f"de la terre sèche, {txt(CS1 / CAIR1)} ε₀, de la terre aujourd’hui, {txt(EJ1)} ε₀, et de l’eau, {txt(EPSE1)} ε₀"),
              (5, "le déclencheur du balayage est branché aux bornes du condensateur, de tension u ; le courant i sort de la borne + de la batterie"),
              (6, "la loi des mailles E = u_R + u donne l’équation différentielle RC du/dt + u = E"),
              (7, f"pour R = {txt(R2)} kΩ : la tension monte de 0 vers E = {txt(E2)} V ; la tangente à l’origine atteint {txt(E2)} V à t = τ = {txt(TAU2)} s, "
                  f"instant où u vaut 63 % de E, {txt(UTAU2, 1)} V"),
              (8, f"coupe le seuil u_s = {txt(US2, 1)} V à t_s ≈ {txt(TS2, 1)} s"),
              (9, f"{txt(TMIN2, 1)} s pour {txt(RMIN2)} kΩ, {txt(TMAX2, 1)} s pour {txt(RMAX2)} kΩ et {txt(P2)} s pour R ≈ {txt(arr_sci(RP2, 1) / 1000)} kΩ"),
              (10, f"de 0 à 900 s, sur un quadrillage : elle part de {txt(U03, 1)} V à l’arrêt du vélo et décroît vers 0"),
              (11, "u + u_R = 0 donne RC du/dt + u = 0"),
              (12, f"coupe l’axe des temps à τ = {txt(TAU3)} s, instant où la tension ne vaut plus que 37 % de {txt(U03, 1)} V, {txt(UT3, 2)} V"),
              (13, f"−{txt(-I03 * 1000, 1)} mA à l’arrêt du vélo, −{txt(-IT3 * 1000, 1)} mA à t = τ = {txt(TAU3)} s"),
              (14, f"descend à {txt(US3, 1)} V au bout de t ≈ {txt(D3, 0)} s, environ 4 min"),
              (15, "une résistance R_f, en pointillés, modélise les fuites du condensateur"),
              (16, f"un condensateur de {txt(C4)} fF chargé sous {txt(E4)} V porte q = C E = {txt_sci(Q4, 1)} C ; divisée par e = {txt_sci(QE, 2)} C, "
                   f"cette charge donne N = {txt_sci(N4, 1)} électrons"),
              (17, f"de 0 vers {txt(E4)} V ; τ = {txt(T4NS, 2)} ns et la charge est terminée à 5τ = {txt(5 * T4NS, 2)} ns"),
              (18, f"elle décroît de {txt(E4)} V à {txt(UR4, 2)} V en {txt(RAF4)} ms, puis le rafraîchissement la remet à {txt(E4)} V ; sans rafraîchissement, "
                   f"elle passerait sous le seuil de lecture, {txt(US4, 2)} V, à {txt(TL4MS, 0)} ms"),
              (19, f"à {T4} °C, τ_f = {txt(TF4MS)} ms, et à {T4C} °C, τ_f = {txt(TF95 * 1000)} ms : le seuil de {txt(US4, 2)} V est atteint à {txt(TL4MS, 0)} ms et "
                   f"à {txt(TL95 * 1000, 0)} ms")):
    ok(m_ in A_.get(NOM[i], ""), f"{NOM[i]} : description « {m_[:60]} » absente ou fausse")
FAQ_ATTENDUE = [
    ['Comment calculer le temps caractéristique d’un circuit RC ?',
     'Le temps caractéristique d’un circuit RC série vaut τ = R × C, avec R en ohms et C en farads : τ est alors en secondes. Il fixe la rapidité de la charge et de la décharge, pas la tension finale. Avec R = 2,2 kΩ et C = 470 µF, τ = 2,2 × 10³ × 470 × 10⁻⁶ ≈ 1,03 s.'],
    ['Comment lire le temps caractéristique sur une courbe de charge ou de décharge ?',
     'La tangente à la courbe à l’origine coupe l’asymptote, pour une charge, ou l’axe des temps, pour une décharge, à l’instant t = τ. On peut aussi chercher l’instant où la tension atteint 63 % de sa valeur finale, en charge, ou ne vaut plus que 37 % de sa valeur initiale, en décharge. Pour une charge sous 6,0 V, τ est l’instant où u = 3,8 V.'],
    ['Comment établir l’équation différentielle de la charge d’un condensateur ?',
     'On écrit la loi des mailles, E = u_R + u, puis la loi d’Ohm, u_R = R i, et la relation i = C du/dt du condensateur en convention récepteur. On obtient RC du/dt + u = E. Pour un condensateur déchargé au départ, la solution est u(t) = E(1 − e^(−t/τ)), avec τ = RC.'],
    ['Comment calculer l’instant où la tension d’un condensateur atteint une valeur donnée ?',
     'On isole l’exponentielle, puis on prend le logarithme népérien. En charge, E(1 − e^(−t/τ)) = u donne t = τ × ln(E / (E − u)) ; en décharge, U₀ e^(−t/τ) = u donne t = τ × ln(U₀ / u). Un condensateur atteint ainsi 90 % de sa tension finale au bout de τ × ln 10, environ 2,3 τ.'],
    ['Au bout de combien de temps un condensateur est-il chargé ?',
     'La tension tend vers E sans jamais l’atteindre exactement. À t = τ, le condensateur est chargé à 63 % ; à t = 3τ, à 95 % ; à t = 5τ, à plus de 99 % : on considère alors la charge terminée. Avec τ = 2,0 ms, la charge est pratiquement finie au bout de 10 ms.'],
    ['Comment fonctionne un capteur capacitif ?',
     'La capacité d’un condensateur plan, C = ε S / e, dépend de la surface S des armatures, de leur distance e et de la permittivité ε de l’isolant qui les sépare. Un capteur capacitif traduit une grandeur physique, comme un toucher, un niveau, une pression ou une humidité, en variation de S, de e ou de ε, donc de C, que l’électronique mesure par un temps de charge. Si e est divisée par 3, la capacité est multipliée par 3.'],
]
ok(INFO["faq"] == FAQ_ATTENDUE, "FAQ ≠ attendue")
# exemples de la FAQ recalculés : τ = 2,2 kΩ × 470 µF ≈ 1,03 s ; 63 % de 6,0 V ≈ 3,8 V ; 90 % à τ ln 10 ≈ 2,3 τ ; 95 % à 3τ ; 5 × 2,0 ms = 10 ms
ok(arr(F(22, 10) * 10 ** 3 * 470 * MU, 2) == F(103, 100) and arr(6 * (1 - ex_(-1)), 1) == F(38, 10) and arr(ln_(10), 1) == F(23, 10)
   and arr(100 * (1 - ex_(-3)), 0) == 95 and 5 * F(2) == 10, "FAQ : exemples recalculés")
PLAT = re.sub(r"\\[,;]", " ", CORPS.replace("{,}", ",")).replace("$", "")
# exemples de la FAQ absents des exercices
for deja in ("2,2", "470", "1,03", "6,0 V", "3,8", "90 %", "2,3", "3\\tau", "95 %", "2,0 ms", "10 ms", "divisée par 3"):
    ok(not re.search(rf"(?<![\w,]){re.escape(deja)}(?![\w,])", PLAT), f"exemple de la FAQ repris dans les exercices : {deja}")
# une question de la FAQ par page : pas déjà posée ailleurs sur le site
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
ok(INFO["niveaux"] == ["Lycée"] and INFO["theme"] == "Terminale · Circuit RC et condensateur" and INFO.get("section") == "terminale" and "chapitresLies" not in INFO
   and "anciennesAdresses" not in INFO, "niveau, thème et classe")
ok(ICI.parent.name == "exercices-corriges-physique-chimie" and INFO["slug"] == SLUG == "circuit-rc-condensateur-terminale"
   and INFO["titreCourt"] == "Circuit RC et condensateur", "rubrique, adresse et titre court")
ok(INFO["titre"] == "Circuit RC et condensateur : exercices corrigés (Terminale)" and "brevet" not in TEXTE.lower(), "titre ; pas de brevet au lycée")
ok(INFO["titreSeo"] == "Circuit RC et condensateur : charge, décharge, exercices corrigés", "titre pour les moteurs de recherche")
ok(INFO["chapo"] == "Relier la charge et la tension d’un condensateur, établir l’équation différentielle d’un circuit RC, exploiter une courbe de charge ou de "
   "décharge et son temps caractéristique, puis un exercice type bac sur la mémoire vive d’un ordinateur : 4 exercices de physique-chimie de Terminale corrigés "
   "pas à pas, avec un schéma à chaque question."
   and INFO["resume"] == "4 exercices : capteur capacitif, charge, décharge, type bac", "chapeau et résumé")
ok(INFO["description"] == "4 exercices corrigés sur le circuit RC en Terminale : condensateur, charge et décharge, équation différentielle, temps caractéristique, "
   "capteur, type bac.", "description")
ok(INFO["ordre"] == 21 and INFO["vignette"] == "carte-exercices-circuit-rc", "ordre et vignette")
ordres = {json.loads(p_.read_text(encoding="utf-8").split("\n---\n")[0].removeprefix("---\n")).get("ordre")
          for p_ in (FRONT / "contenu" / "exercices-corriges-physique-chimie").glob("*/formulaire.md") if p_.parent.name != SLUG}
ok(INFO["ordre"] not in ordres, f"ordre déjà pris par une autre page ({sorted(o for o in ordres if o is not None)})")
ok(len(INFO["motsCles"]) == len(set(INFO["motsCles"])) >= 10 and INFO["motsCles"][0] == "exercices corrigés circuit RC"
   and {"charge d’un condensateur", "décharge d’un condensateur", "capacité d’un condensateur", "relation q = Cu", "temps caractéristique",
        "constante de temps τ = RC", "équation différentielle circuit RC", "capteur capacitif", "circuit RC type bac"} <= set(INFO["motsCles"]), "mots-clés")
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
    '*Relation q = Cu, charge à intensité constante, capteur capacitif · Facile · 15 minutes*',
    '*Équation différentielle, charge d’un condensateur, temps caractéristique, logarithme · Moyen · 25 minutes*',
    '*Décharge d’un condensateur, tangente à l’origine, intensité, logarithme · Moyen · 25 minutes*',
    '*Relation q = Cu, charge et décharge d’un circuit RC, temps caractéristique · Type bac · 40 minutes*',
]
ok(re.findall(r"^\*[^*\n]+\*$", CORPS, re.M) == THEMES, "lignes de thème des exercices")
ok([int(m_) for m_ in re.findall(r"· (\d+) minutes\*$", CORPS, re.M)] == [15, 25, 25, 40], "durées conseillées : 15, 25, 25 et 40 minutes")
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
        ok(re.search(r"\$[^$]*\d[^$]*(?:\\times|\\div|=|\\approx|<|>|\^|\\longrightarrow)[^$]*\$", attention) is not None,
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
ok(INFO["liees"] == ["physique-chimie/lois-de-l-electricite", "exercices-corriges-physique-chimie/decroissance-radioactive-terminale",
                     "exercices-corriges/equations-differentielles-terminale", "exercices-corriges/logarithme-terminale"], "pages liées")
for chemin in INFO["liees"]:
    ok((FRONT / "contenu" / chemin / "formulaire.md").exists(), f"page liée introuvable : {chemin}")
# liens retour : la page des lois de l'électricité (qui portait le chapitre) et les exercices de décroissance radioactive
LIEN_LOIS = (f"Pour s’entraîner, les [exercices corrigés sur le circuit RC et le condensateur](/ressources-gratuites/exercices-corriges-physique-chimie/{SLUG}/) "
             "vont de la relation $q = C\\,u$ jusqu’à un exercice type bac sur la mémoire vive d’un ordinateur.")
LIEN_DR = (f"Les [exercices corrigés sur le circuit RC et le condensateur](/ressources-gratuites/exercices-corriges-physique-chimie/{SLUG}/) appliquent la même "
           "loi exponentielle à la décharge d’un condensateur, avec un temps caractéristique $\\tau = RC$ au lieu d’une demi-vie.")
RETOURS = {"physique-chimie/lois-de-l-electricite": LIEN_LOIS, "exercices-corriges-physique-chimie/decroissance-radioactive-terminale": LIEN_DR}
for chemin, phrase in RETOURS.items():
    t_ = (FRONT / "contenu" / chemin / "formulaire.md").read_text(encoding="utf-8")
    retour = json.loads(t_.split("\n---\n")[0].removeprefix("---\n"))
    ok(f"exercices-corriges-physique-chimie/{SLUG}" in retour.get("liees", []), f"lien retour absent : {chemin}")
    ok(phrase in t_.split("<!-- optitab:1 -->", 1)[1] and t_.count(f"/exercices-corriges-physique-chimie/{SLUG}/") == 1, f"lien dans le texte absent : {chemin}")
for lien in re.findall(r"\]\((/ressources-gratuites/[^)]*)\)", CORPS):
    ok(lien.endswith("/"), f"lien sans « / » final : {lien}")
    ok((FRONT / "contenu" / lien.removeprefix("/ressources-gratuites/").strip("/") / "formulaire.md").exists(), f"lien mort : {lien}")
ok(len(re.findall(r"\]\((/ressources-gratuites/[^)]*)\)", CORPS)) == 3, "trois liens dans le texte")
# redirection de l'ancien chapitre « circuit RC et capteurs capacitifs » (Terminale)
retraits = (FRONT / "scripts" / "ressources" / "retraits.mjs").read_text(encoding="utf-8")
bloc_r = re.search(rf"'{SLUG}': \[(.*?)\]", retraits, re.S)
CHAP = {"terminale/circuit-rc-et-capteurs-capacitifs"}
ok(bloc_r is not None and set(re.findall(r"'([^']+)'", bloc_r.group(1))) == CHAP, "retraits.mjs : le chapitre du circuit RC n’est pas redirigé vers la page")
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
ok(len(formules) >= 359, f"formules lues : {len(formules)}")
for f_ in formules:
    ok(not re.search(r"(?<![\\A-Za-z])(imes|frac|dfrac|times|div|approx|text|mathrm|qquad|quad|left|right|sqrt|longrightarrow|ln|cdot|iff|tau|varepsilon|Omega|Delta|"
                     r"geqslant|leqslant)\b", f_), f"commande LaTeX sans antislash : {f_[:40]}")
    ok(f_.count("{") == f_.count("}") and len(re.findall(r"\\left(?![a-z])", f_)) == len(re.findall(r"\\right(?![a-z])", f_)),
       f"accolades ou parenthèses déséquilibrées : {f_[:40]}")
# unités : une charge, une durée, une tension, une capacité ou une résistance n'est jamais écrite sans son unité dans un encadré « résultat »
UNITES_TXT = r"(?:C|µs|pF|F|V|s|kΩ|Ω|mA|A|ns|ms|minutes|électrons|°C|%)"
AVEC_UNITE = {Q1, DTS1, DTA1, CJ1, TAU2, arr(UTAU2, 1), arr(TS2, 1), arr(TMIN2, 1), arr(TMAX2, 1), arr(RP2 / 1000, 0), TAU3, R3, arr(-I03 * 1000, 1),
              arr(D3, 0), Q4, arr_sci(N4, 1), TAU4, TAU4 * 10 ** 9, 5 * TAU4 * 10 ** 9, TF4, arr(TL4 * 1000, 0), arr(UR4, 2), TF95, arr(TL95 * 1000, 0)}
for k in sorted(CO):
    for r_ in boites(CO[k], "resultat"):
        for m in re.finditer(r"\$([^$]*\d[^$]*)\$(?!\s*" + UNITES_TXT + r"(?![\w]))", r_):
            nums_ = [t_[1][0] for t_ in jetons(m.group(1)) if t_[0] == "num"]
            ok(not nums_ or nums_[-1] not in AVEC_UNITE, f"Ex{k} : résultat sans unité ({m.group(1)})")
# contextes : pas déjà dans les pages liées, les autres exercices de physique-chimie ni les chapitres du site
CHANTIER = FRONT / "cours" / "format_v1" / "chantier"
chapitres = []
for dossier, num in (("terminale-pc", "457"), ("premiere-pc", "491")):
    d_ = next(CHANTIER.joinpath(dossier).glob(f"{num}_*"), None)
    ok(d_ is not None, f"chapitre {num} introuvable")
    if d_:
        chapitres += [p_.read_text(encoding="utf-8") for p_ in d_.glob("*.txt")]
ok(len(chapitres) >= 6, f"chapitres du site : cours, fiches et exercices lus ({len(chapitres)})")
autres = [(FRONT / "contenu" / chemin / "formulaire.md").read_text(encoding="utf-8") for chemin in INFO["liees"]]
autres += [p_.read_text(encoding="utf-8") for p_ in (FRONT / "contenu" / "exercices-corriges-physique-chimie").glob("*/formulaire.md") if p_.parent.name != SLUG]
autres += [p_.read_text(encoding="utf-8") for p_ in (FRONT / "contenu" / "physique-chimie").glob("*/formulaire.md") if p_.parent.name != "tableau-periodique"]
for autre in autres + chapitres:
    autre = autre.replace(LIEN_LOIS, "").replace(LIEN_DR, "")
    for propre in ("jardinière", "sonde capacitive", "terre arrosée", "essuie-glace", "Kearns", "balayage", "feu arrière", "dynamo", "mémoire vive",
                   "rafraîchissement", "ligne de bit", "ligne de mot", "barrette", "cellule de mémoire"):
        ok(not re.search(rf"(?<![\w]){re.escape(propre)}(?![\w])", autre, re.I), f"contexte déjà présent dans une page voisine ou un chapitre : {propre}")
for mot in ("flash", "défibrillateur", "tactile", "accéléromètre", "jauge", "minuterie", "microphone", "capteur d’humidité", "Python", "lampe", "smartphone",
            "téléphone", "réservoir", "photo", "vélo électrique", "bouilloire", "orage", "nuage"):
    ok(not re.search(rf"(?<![\w-]){re.escape(mot)}(?![\w])", PLAT, re.I), f"contexte repris d’un chapitre du site : {mot}")


# --- symboles écrits en \mathrm (figé) : d de la dérivée, e de l'exponentielle
def mathrm_tous(t):
    res, i = [], 0
    while True:
        i = t.find("\\mathrm{", i)
        if i < 0:
            return res
        j = accolade(t, i + 7)
        res.append(t[i + 8:j])
        i = j + 1


CHIMIE_ATTENDUE = ['d', 'd', 'd', 'd', 'd', 'd', 'd', 'd', 'd', 'd', 'd', 'd', 'd', 'd', 'd', 'd', 'd', 'd', 'd', 'd', 'd', 'd', 'd', 'd', 'd', 'd',
                   'd', 'd', 'd', 'd', 'd', 'd', 'd', 'd', 'd', 'd', 'd', 'd', 'd', 'd', 'd', 'd', 'd', 'd', 'e', 'e', 'e', 'e', 'e', 'e', 'e', 'e',
                   'e', 'e', 'e', 'e', 'e', 'e', 'e', 'e', 'e', 'e', 'e', 'e', 'e', 'e', 'e', 'e', 'e', 'e', 'e', 'e']
ok(sorted(mathrm_tous(CORPS)) == CHIMIE_ATTENDUE and set(CHIMIE_ATTENDUE) == {"d", "e"}, "symboles écrits en \\mathrm dans la page ≠ attendus")
STATS_MIN = {'egalites': 133, 'arrondis': 33, 'comparaisons': 4, 'unites': 66, 'symboles': 260, 'nommees': 62, 'logarithmes': 31, 'puissances': 13}
ok(all(stats[k_] >= v_ for k_, v_ in STATS_MIN.items()), f"relations lues : {stats}")
print(f"{controles} contrôles ({stats['egalites']} égalités, {stats['arrondis']} arrondis, {stats['comparaisons']} comparaisons, "
      f"{stats['unites']} avec unités des deux côtés, {stats['symboles']} unités de grandeurs nommées, {stats['nommees']} relations entre grandeurs nommées, "
      f"{stats['logarithmes']} avec un logarithme, {stats['puissances']} avec une puissance de 10 calculée), {len(erreurs)} erreur(s)")
for e_ in erreurs[:40]:
    print("  ✗", e_)
sys.exit(1 if erreurs else 0)
