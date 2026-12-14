# -*- coding: utf-8 -*-
"""Vérification de la page « Oxydoréduction : exercices corrigés (Première) ».

    python -X utf8 contenu/exercices-corriges-physique-chimie/oxydoreduction-premiere/verifier.py

1. Chaque relation entre grandeurs écrite dans la page, la FAQ, les textes des
   images et les schémas (« = », « ≈ », « < », « > ») est recalculée en
   fractions exactes, AVEC SES UNITÉS (g, mg, L, mL, mol, mol/L, g/mol, cm,
   mm, cm², cm³, g/cm³, L/mol, mg/kg). Une égalité doit être exacte, un « ≈ »
   l'arrondi au dernier chiffre écrit, une comparaison vraie. Une grandeur
   nommée (m, M, n, c, V, V_E, V_m, S, p, ρ, x_max…) impose sa dimension ;
   dans chaque question, elle reçoit sa valeur et chaque relation qui la cite
   est recalculée, hors erreur fréquente, qui écrit exprès des valeurs fausses.
2. La chimie : chaque demi-équation et chaque équation de la page, des images
   et de la FAQ est relue atome par atome et charge par charge ; elle doit être
   équilibrée, sauf les équations fausses des erreurs fréquentes, qui doivent
   bien être déséquilibrées. Chaque équation de réaction est la somme des
   demi-équations multipliées (électrons cédés = électrons captés, plus petit
   multiple commun), sans électron restant ; les masses molaires sont refaites
   à partir de celles des atomes.
3. Les données sont les mêmes dans les énoncés et dans figures.py, et
   conformes à la réalité (masses molaires, masse volumique du cuivre, volume
   molaire à 20 °C, recommandation de l'OMS de 20 à 40 mg d'iode par kg de sel,
   Scheele en 1774, dichlore plus dense que l'air) ; chaque énoncé, chaque
   étape, chaque résultat et chaque erreur fréquente est réécrit à partir des
   seules données ; chaque nombre écrit dans un exercice est une donnée, un
   résultat ou une conversion de cet exercice.
4. Les schémas sont fidèles : cuillère posée sur la feuille (fond du cuilleron
   et bout du manche), électrons qui vont de l'aluminium à la couche noire par
   le contact, bulles qui montent des traits à nu, gaz recueilli au fond du
   flacon, burette au-dessus de l'erlenmeyer, barres à la même échelle,
   couleurs des solutions ; textes et descriptions des images exacts ; les
   images des énoncés ne donnent pas les réponses.
5. Référencement et forme de la page (4 exercices, « Type bac » en dernier),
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


MASSE, LONG, MOLE, AUTRE1, AUTRE2, AUTRE3 = ((1, 0, 0, 0, 0, 0), (0, 1, 0, 0, 0, 0), (0, 0, 1, 0, 0, 0), (0, 0, 0, 1, 0, 0),
                                          (0, 0, 0, 0, 1, 0), (0, 0, 0, 0, 0, 1))
ZERO = (0, 0, 0, 0, 0, 0)


def dim(*parts):
    return tuple(sum(p[i] * e for p, e in parts) for i in range(6))


SURFACE = dim((LONG, 2))
VOLUME = dim((LONG, 3))
CONC = dim((MOLE, 1), (LONG, -3))                     # mol/L
MASSE_VOL = dim((MASSE, 1), (LONG, -3))               # g/cm³ : masse volumique
MOLAIRE = dim((MASSE, 1), (MOLE, -1))                 # g/mol
VOL_MOLAIRE = dim((LONG, 3), (MOLE, -1))              # L/mol : volume molaire d'un gaz


UNITES = {"g": (F(1, 1000), MASSE), "mg": (F(1, 10 ** 6), MASSE), "kg": (F(1), MASSE), "L": (F(1, 1000), VOLUME), "mL": (F(1, 10 ** 6), VOLUME),
          "mol": (F(1), MOLE), "molparL": (F(1000), CONC), "gparmol": (F(1, 1000), MOLAIRE), "cm": (F(1, 100), LONG), "mm": (F(1, 1000), LONG),
          "cm2": (F(1, 10 ** 4), SURFACE), "cm3": (F(1, 10 ** 6), VOLUME), "gparcm3": (F(1000), MASSE_VOL), "Lparmol": (F(1, 1000), VOL_MOLAIRE),
          "mgparkg": (F(1, 10 ** 6), ZERO)}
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
    # unités composées et symboles grecs, avant toute autre transformation
    s = s.replace("g/cm³", " gparcm3 ").replace("mg/kg", " mgparkg ")
    s = re.sub(r"\\text\{cm\}\^3|cm³", " cm3 ", s).replace("cm²", " cm2 ")
    s = s.replace("\\rho", " rho ").replace("ρ", " rho ")
    s = re.sub(r"x_\{\\max\}|xmax", " xmax ", s)
    s = re.sub(r"\\[ ,;]\s*\\%", r"\\%", s)                                # « 0{,}7\ \% » : le pourcentage colle au nombre
    s = re.sub(r"\\mathrm\{e\}", " ℯ ", s)                                                  # constante e
    s = re.sub(r"\\\\\s*(?=[^&\s])", " ⁞ ", s)          # nouvelle ligne d'un bloc aligned qui ne commence pas par « & » : nouvelle relation
    s = s.translate(INDICES_U)
    s = re.sub(r"\\log\b|(?<![A-Za-z])log\b", " ㏒ ", s)                                     # logarithme décimal
    s = re.sub(r"\\ln\b|(?<![A-Za-z])ln\b", " ㏑ ", s)                                       # logarithme népérien
    s = re.sub(r"\\(?:begin|end)\{aligned\}", " ", s).replace("&", " ").replace("\\\\", " ")
    s = re.sub(r"\\q?quad\b", " ", s)
    s = racines(s).replace("½", "((1)/(2))")
    s = indices(s)
    s = dfrac(s)
    s = re.sub(r"\\text\{\s*([^{}]*?)\s*\}", r" \1 ", s)
    for u_, n_ in (("mol/L", "molparL"), ("g/mol", "gparmol"), ("L/mol", "Lparmol")):
        s = s.replace(u_, f" {n_} ")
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
        if t == ("op", "+"):                          # « = +6 » : signe plus d'une charge
            prendre()
            return facteur()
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


SYMB_DIM = {"m": MASSE, "M": MOLAIRE, "n": MOLE, "ni": MOLE, "x": MOLE, "xmax": MOLE, "c": CONC, "V": VOLUME, "VE": VOLUME, "Vgaz": VOLUME,
            "Vm": VOL_MOLAIRE, "S": SURFACE, "p": LONG, "rho": MASSE_VOL}


def dims_(nom):
    """Dimensions permises pour une grandeur nommée (c : une concentration en quantité de matière ou en masse)."""
    v_ = SYMB_DIM[nom]
    return v_ if isinstance(v_, list) else [v_]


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
                chaine = (f"{val}^{n}", [tuple(x * n for x in d_) for d_ in dims_(val)])
            elif val in SYMB_DIM and suiv[0] == "rel" and prec[0] == "autre" and prec[1] in SYMB_DIM:
                j_ = i - 1                                     # produit implicite : « k c », « ε ℓ c »
                while j_ >= 1 and toks[j_ - 1][0] == "autre" and toks[j_ - 1][1] in SYMB_DIM:
                    j_ -= 1
                noms_ = [t[1] for t in toks[j_:i]] + [val]
                combis_ = [ZERO]
                for n_ in noms_:
                    combis_ = [dim((a_, 1), (b_, 1)) for a_ in combis_ for b_ in dims_(n_)]
                chaine = (" ".join(noms_), combis_)
            elif val in SYMB_DIM and suiv[0] == "rel" and prec[0] != "op":
                chaine = (val, dims_(val))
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
                    ok(c_.d in chaine[1], f"{ou} : unité qui ne convient pas à {chaine[0]} ({lisible(r_)})")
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


V = {}


def T(modele):
    """Texte attendu : chaque «clé» est remplacée par la valeur recalculée V[clé]."""
    def r_(m):
        ok(m.group(1) in V, f"valeur inconnue «{m.group(1)}»")
        return V.get(m.group(1), "?")
    return re.sub(r"«(\w+)»", r_, modele)


# ---------------------------------------------------------------- Chimie : formules, demi-équations et équations
ATOMES = {"Ag", "S", "Al", "N", "O", "H", "Cu", "Mn", "Cl", "I", "K", "Br", "Fe", "Zn", "Mg"}


def formule(f):
    """« S_2O_3^{2-} » → (Counter des atomes, charge) ; « e^- » : un électron (aucun atome, charge −1)."""
    charge = 0
    mc = re.search(r"\^(?:\{(\d*)([+-])\}|([+-]))$", f)
    if mc:
        charge = (int(mc.group(1)) if mc.group(1) else 1) * (1 if (mc.group(2) or mc.group(3)) == "+" else -1)
        f = f[:mc.start()]
    if f == "e":
        ok(charge == -1, "l’électron porte une charge −1")
        return Counter(), charge
    atomes, pos = Counter(), 0
    for mm in re.finditer(r"([A-Z][a-z]?)(?:_(?:\{(\d+)\}|(\d)))?", f):
        if mm.start() != pos:
            break
        atomes[mm.group(1)] += int(mm.group(2) or mm.group(3) or 1)
        pos = mm.end()
    ok(pos == len(f) and f and set(atomes) <= ATOMES, f"formule illisible « {f} »")
    return atomes, charge


def eq(plat):
    """« 3 Ag_2S + 2 Al → 6 Ag + … » → (signe, Counter des espèces à gauche, à droite)."""
    parts = re.split(r" (=|→) ", plat)
    if len(parts) != 3:
        ok(False, f"équation illisible « {plat} »")
        return ("?", Counter(), Counter())
    membres_ = []
    for cote_ in (parts[0], parts[2]):
        c_ = Counter()
        for terme in cote_.split(" + "):
            m = re.fullmatch(r"(?:(\d+) )?(\S+)", terme.strip())
            ok(m is not None and (m.group(1) is None or int(m.group(1)) > 1), f"terme illisible « {terme} » dans « {plat} »")
            if m:
                c_[m.group(2)] += int(m.group(1) or 1)
        membres_.append(c_)
    return (parts[1], membres_[0], membres_[1])


def bilan_(c_):
    """Atomes (sans les électrons) et charge d'un membre."""
    at, ch = Counter(), 0
    for f, n in c_.items():
        a_, q_ = formule(f)
        for el, k in a_.items():
            at[el] += n * k
        ch += n * q_
    return at, ch


def equilibree(e_):
    (ag, cg), (ad, cd) = bilan_(e_[1]), bilan_(e_[2])
    return ag == ad and cg == cd


def electrons(e_):
    return e_[1]["e^-"] + e_[2]["e^-"]


def inverse(e_):
    return (e_[0], e_[2], e_[1])


def fois(k, e_):
    return (e_[0], Counter({f: k * n for f, n in e_[1].items()}), Counter({f: k * n for f, n in e_[2].items()}))


def somme(*paires):
    """Somme membre à membre de demi-équations multipliées ; les espèces présentes des deux côtés se simplifient."""
    G, D = Counter(), Counter()
    for k, e_ in paires:
        G.update({f: k * n for f, n in e_[1].items()})
        D.update({f: k * n for f, n in e_[2].items()})
    for f in set(G) & set(D):
        m = min(G[f], D[f])
        G[f] -= m
        D[f] -= m
    return +G, +D


def meme(e_, f_):
    """Mêmes espèces, mêmes coefficients (le signe = ou → n'entre pas en compte)."""
    return (+e_[1], +e_[2]) == (+f_[1], +f_[2])


def pgcd_(e_):
    return math.gcd(*(list(e_[1].values()) + list(e_[2].values())))


HORS_OK = re.compile(r"(?:\s|&|\\\\|=|\+|\\longrightarrow|\\quad|\\;|\\,|\\textcolor\{otGreenDark\}\{|[{}]|\\(?:begin|end)\{aligned\})*")


def plat_chimie(seg):
    """Formule LaTeX faite seulement de \\mathrm{…} et d'opérateurs → texte chimique plat ; sinon None."""
    morceaux, hors, i = [], [], 0
    while True:
        j = seg.find("\\mathrm{", i)
        if j < 0:
            hors.append(seg[i:])
            break
        k = accolade(seg, j + 7)
        hors.append(seg[i:j])
        morceaux.append(seg[j + 8:k])
        i = k + 1
    if not all(HORS_OK.fullmatch(h) for h in hors) or not (morceaux or re.search(r"=|\+|longrightarrow", "".join(hors))):
        return None
    hors = [re.sub(r"\\textcolor\{otGreenDark\}\{|\\(?:begin|end)\{aligned\}|\\\\|[&{}]", " ", h) for h in hors]
    plat = " ".join(h_ + " " + m_ for h_, m_ in zip(hors, morceaux + [""]))
    plat = plat.replace("\\longrightarrow", " → ").replace("\\quad", " ").replace("\\;", " ").replace("\\,", " ")
    return re.sub(r"\s+", " ", plat).strip()


def lignes_maths(txt):
    """Formules d'un texte, une par ligne de calcul : une ligne d'un bloc aligned qui commence par = ou → prolonge la précédente."""
    res = []
    for m in re.finditer(r"\$\$(.+?)\$\$|\$([^$]+)\$", txt, re.S):
        if m.group(1) is not None:
            lignes = []
            for l_ in re.split(r"\\\\", re.sub(r"\\(?:begin|end)\{aligned\}", "", m.group(1))):
                if lignes and re.match(r"\s*&?\s*(?:=|\\longrightarrow)", l_):
                    lignes[-1] += " " + l_
                else:
                    lignes.append(l_)
            res += lignes
        else:
            res.append(m.group(2))
    return res


def equations_de(txt):
    res = []
    for seg in lignes_maths(txt):
        p_ = plat_chimie(seg)
        if p_ and re.search(r" (?:=|→) ", f" {p_} "):
            res.append(p_)
    return res


SUP_ = dict(zip("⁰¹²³⁴⁵⁶⁷⁸⁹", "0123456789"))


def depuis_unicode(t):
    """« BrO₃⁻ + 6 H⁺ » → « BrO_3^- + 6 H^+ »."""
    t = re.sub(r"[₀-₉]+", lambda m: "_" + m.group(0).translate(str.maketrans("₀₁₂₃₄₅₆₇₈₉", "0123456789")), t)
    return re.sub(r"([⁰¹²³⁴⁵⁶⁷⁸⁹]*)([⁺⁻])", lambda m: "^" + ("{" + "".join(SUP_[c] for c in m.group(1)) + ("+" if m.group(2) == "⁺" else "-") + "}"
                                                         if m.group(1) else ("+" if m.group(2) == "⁺" else "-")), t)


# équations de la page : hors erreurs fréquentes, toutes équilibrées ; dans les erreurs, déséquilibrées (sauf le couple H⁺/H₂, cité à juste titre)
EQ_PAGE = equations_de(sans_erreur(CORPS))
EQ_ERR = equations_de(" ".join(boites(CORPS, "attention Erreur fréquente")))
E1_AG, E1_AL, E1_OX = "Ag_2S + 2 e^- = 2 Ag + S^{2-}", "Al^{3+} + 3 e^- = Al", "Al → Al^{3+} + 3 e^-"
E1_MAG, E1_MAL, E1_ = "3 Ag_2S + 6 e^- = 6 Ag + 3 S^{2-}", "2 Al = 2 Al^{3+} + 6 e^-", "3 Ag_2S + 2 Al → 6 Ag + 2 Al^{3+} + 3 S^{2-}"
E2_NO3, E2_CU, E2_OX = "NO_3^- + 4 H^+ + 3 e^- = NO + 2 H_2O", "Cu^{2+} + 2 e^- = Cu", "Cu → Cu^{2+} + 2 e^-"
E2_MCU, E2_MNO3 = "3 Cu = 3 Cu^{2+} + 6 e^-", "2 NO_3^- + 8 H^+ + 6 e^- = 2 NO + 4 H_2O"
E2_, E2_NO2, E2_H2 = "3 Cu + 2 NO_3^- + 8 H^+ → 3 Cu^{2+} + 2 NO + 4 H_2O", "2 NO + O_2 → 2 NO_2", "2 H^+ + 2 e^- = H_2"
E3_MN, E3_CL, E3_OX = "MnO_2 + 4 H^+ + 2 e^- = Mn^{2+} + 2 H_2O", "Cl_2 + 2 e^- = 2 Cl^-", "2 Cl^- → Cl_2 + 2 e^-"
E3_ = "MnO_2 + 4 H^+ + 2 Cl^- → Mn^{2+} + Cl_2 + 2 H_2O"
E4_T, E4_IO3, E4_I2, E4_MI = "I_2 + 2 S_2O_3^{2-} → 2 I^- + S_4O_6^{2-}", "2 IO_3^- + 12 H^+ + 10 e^- = I_2 + 6 H_2O", "I_2 + 2 e^- = 2 I^-", "10 I^- = 5 I_2 + 10 e^-"
E4_X2, E4_ = "2 IO_3^- + 10 I^- + 12 H^+ → 6 I_2 + 6 H_2O", "IO_3^- + 5 I^- + 6 H^+ → 3 I_2 + 3 H_2O"
FAUSSES = ["Ag_2S = 2 Ag + S^{2-} + 2 e^-", "Al^{3+} = Al + 3 e^-", "Ag_2S + Al → 2 Ag + Al^{3+} + S^{2-}", "NO_3^- + 4 H^+ = NO + 2 H_2O",
           "Cu + NO_3^- + 4 H^+ → Cu^{2+} + NO + 2 H_2O", "MnO_2 + 2 e^- = Mn^{2+} + 2 H_2O", "MnO_2 + 4 H^+ → Mn^{2+} + 2 H_2O"]
JUSTES = [E1_AG, E1_AL, E1_OX, E1_MAG, E1_MAL, E1_, E2_NO3, E2_CU, E2_OX, E2_MCU, E2_MNO3, E2_, E2_NO2, E3_MN, E3_CL, E3_OX, E3_, E4_T, E4_IO3, E4_I2,
          E4_MI, E4_X2, E4_]
ok(set(EQ_PAGE) == set(JUSTES), f"équations de la page ≠ attendues : {sorted(set(EQ_PAGE) ^ set(JUSTES))[:4]}")
ok(set(EQ_ERR) == set(FAUSSES) | {E2_H2}, f"équations des erreurs fréquentes ≠ attendues : {sorted(set(EQ_ERR) ^ (set(FAUSSES) | {E2_H2}))[:4]}")
ok(len(EQ_PAGE) >= 30, f"équations lues dans la page : {len(EQ_PAGE)}")
for p_ in EQ_PAGE + [E2_H2]:
    ok(equilibree(eq(p_)), f"équation non équilibrée (éléments ou charge) : {p_}")
for p_ in FAUSSES:
    ok(not equilibree(eq(p_)), f"l’équation fausse d’une erreur fréquente est équilibrée : {p_}")
# demi-équations des couples : écrites Ox + n e⁻ = Red, électrons à gauche, du côté de l'oxydant
for p_ in (E1_AG, E1_AL, E2_NO3, E2_CU, E3_MN, E3_CL, E4_IO3, E4_I2, E2_H2):
    e_ = eq(p_)
    ok(e_[0] == "=" and e_[1]["e^-"] > 0 and e_[2]["e^-"] == 0, f"demi-équation à écrire Ox + n e⁻ = Red : {p_}")
# équations de réaction : pas d'électron, sauf pour écrire une oxydation seule
for p_ in (E1_, E2_, E2_NO2, E3_, E4_T, E4_X2, E4_):
    ok(eq(p_)[0] == "→" and electrons(eq(p_)) == 0, f"électron dans l’équation d’une réaction : {p_}")
for p_, couple in ((E1_OX, E1_AL), (E2_OX, E2_CU), (E3_OX, E3_CL)):
    ok(meme(eq(p_), inverse(eq(couple))), f"oxydation : la demi-équation lue de droite à gauche ({p_})")
# chaque équation est la somme des demi-équations multipliées, sans électron restant, à coefficients premiers entre eux
EAG, EAL, ENO3, ECU, EMN, ECL, EIO3, EI2 = (eq(p_) for p_ in (E1_AG, E1_AL, E2_NO3, E2_CU, E3_MN, E3_CL, E4_IO3, E4_I2))
PPCM1 = math.lcm(electrons(EAG), electrons(EAL))
PPCM2 = math.lcm(electrons(ECU), electrons(ENO3))
K1AG, K1AL, K2CU, K2NO3 = PPCM1 // electrons(EAG), PPCM1 // electrons(EAL), PPCM2 // electrons(ECU), PPCM2 // electrons(ENO3)
K4 = electrons(EIO3) // electrons(EI2)
ok(meme(eq(E1_MAG), fois(K1AG, EAG)) and meme(eq(E1_MAL), fois(K1AL, inverse(EAL))) and somme((K1AG, EAG), (K1AL, inverse(EAL))) == (+eq(E1_)[1], +eq(E1_)[2]),
   "Ex1 : 3 × (Ag₂S) + 2 × (Al) donne l’équation, sans électron")
ok(meme(eq(E2_MCU), fois(K2CU, inverse(ECU))) and meme(eq(E2_MNO3), fois(K2NO3, ENO3)) and somme((K2CU, inverse(ECU)), (K2NO3, ENO3)) == (+eq(E2_)[1], +eq(E2_)[2]),
   "Ex2 : 3 × (Cu) + 2 × (NO₃⁻) donne l’équation, sans électron")
ok(electrons(EMN) == electrons(ECL) and somme((1, EMN), (1, inverse(ECL))) == (+eq(E3_)[1], +eq(E3_)[2]), "Ex3 : 2 électrons de chaque côté, somme directe")
ok(electrons(EIO3) % electrons(EI2) == 0 and meme(eq(E4_MI), fois(K4, inverse(EI2))) and somme((1, EIO3), (K4, inverse(EI2))) == (+eq(E4_X2)[1], +eq(E4_X2)[2])
   and pgcd_(eq(E4_X2)) == 2 and meme(eq(E4_X2), fois(2, eq(E4_))), "Ex4 : 1 × (IO₃⁻) + 5 × (I⁻), puis division par 2")
ok(all(pgcd_(eq(p_)) == 1 for p_ in (E1_, E2_, E3_, E4_, E4_T, E2_NO2)), "équations : coefficients les plus petits possibles")
# les équations fausses : ce que disent les erreurs fréquentes
F_ = [eq(p_) for p_ in FAUSSES]
for i_ in (0, 1, 2, 3, 4, 6):
    ok(bilan_(F_[i_][1])[0] == bilan_(F_[i_][2])[0], f"erreur fréquente : les éléments de « {FAUSSES[i_]} » sont équilibrés, seule la charge est fausse")
ok(bilan_(F_[5][1])[0]["H"] == 0 and bilan_(F_[5][2])[0]["H"] == 4, "Ex3 Q1, erreur : aucun hydrogène à gauche, 4 à droite")
S1_, S2_ = somme((1, EAG), (1, inverse(EAL))), somme((1, inverse(ECU)), (1, ENO3))


def sans_e(s_):
    return (s_[0] - Counter({"e^-": s_[0]["e^-"]}), s_[1] - Counter({"e^-": s_[1]["e^-"]}))


ok(S1_[0]["e^-"] + S1_[1]["e^-"] == S2_[0]["e^-"] + S2_[1]["e^-"] == 1 and meme(F_[2], (None, *sans_e(S1_))) and meme(F_[4], (None, *sans_e(S2_))),
   "erreurs : les demi-équations additionnées sans être multipliées, un électron en trop")
ok(meme(F_[3], (None, ENO3[1] - Counter({"e^-": 3}), ENO3[2])) and meme(F_[5], (None, EMN[1] - Counter({"H^+": 4}), EMN[2]))
   and meme(F_[6], (None, EMN[1] - Counter({"e^-": 2}), EMN[2])), "erreurs : demi-équations sans les électrons ou sans les H⁺")
# masses molaires recalculées à partir des atomes
MASSES = {"Ag": F(FIG.M_AG), "S": F(FIG.M_S), "Al": F(FIG.M_AL), "Cu": F(FIG.M_CU), "Mn": F(FIG.M_MN), "O": F(FIG.M_O), "I": F(FIG.M_I)}


def M_(f):
    return sum(MASSES[el] * n for el, n in formule(f)[0].items())


# réalité : masses molaires (tableau périodique), masse volumique du cuivre, volume molaire à 20 °C et 1 bar ;
# le dichlore (71 g/mol) est plus dense que l'air (29 g/mol) : on le recueille au fond d'un flacon droit, en chassant l'air par le haut
ok(MASSES == {"Ag": F(1079, 10), "S": F(321, 10), "Al": 27, "Cu": F(635, 10), "Mn": F(549, 10), "O": 16, "I": F(1269, 10)} and FIG.EX2_RHO == F(896, 100)
   and FIG.VM == 24, "données réelles : masses molaires, masse volumique du cuivre, volume molaire")
ok(2 * F(355, 10) > 29, "le dichlore est plus dense que l’air")

# rappel du cours et conseils : textes relus, lois vérifiées
RAPPEL = boites(CORPS, "rappel")
ok(len(RAPPEL) == 1, "un seul rappel du cours")
pareil(RAPPEL[0] if RAPPEL else "", '- **Oxydant et réducteur** : un oxydant capte des électrons, un réducteur en cède. Les deux formes d’un même élément forment un couple oxydant/réducteur, noté $\\mathrm{Ox/Red}$, relié par une demi-équation : $\\mathrm{Ox} + n\\,\\mathrm{e^-} = \\mathrm{Red}$.\n- **Oxydation et réduction** : le réducteur, qui cède des électrons, subit une oxydation ; l’oxydant, qui en capte, subit une réduction.\n- **Demi-équation en milieu acide** : on équilibre l’élément autre que O et H, puis l’oxygène avec des molécules $\\mathrm{H_2O}$, l’hydrogène avec des ions $\\mathrm{H^+}$, et enfin la charge avec des électrons, placés du côté de l’oxydant.\n- **Réaction d’oxydoréduction** : des électrons passent du réducteur d’un couple à l’oxydant d’un autre couple. On multiplie les demi-équations pour que les électrons cédés et captés soient en même nombre, puis on les additionne : les électrons n’apparaissent pas dans l’équation.\n- **Bilan de matière** : $n = \\dfrac{m}{M}$, $n = c\\,V$ et, pour un gaz, $V = n\\,V_m$. Le réactif limitant est celui dont la quantité initiale, divisée par son coefficient, est la plus petite ; ce quotient est l’avancement maximal $x_{\\max}$.\n- **Titrage** : à l’équivalence, les réactifs ont été introduits dans les proportions de l’équation de la réaction support du titrage.', "rappel du cours")
CONSEIL = boites(CORPS, "conseil")
ok(len(CONSEIL) == 1, "un seul encadré de conseils")
pareil(CONSEIL[0] if CONSEIL else "", '- Les exercices vont du **couple oxydant/réducteur** au **titrage** : l’argenterie noircie nettoyée sur une feuille d’aluminium, la gravure d’une plaque de cuivre à l’eau-forte, le dichlore préparé par Scheele puis, pour finir, un exercice type bac sur l’iode du sel de table.\n- Cherchez chaque exercice **seul, au brouillon**, puis ouvrez la correction détaillée : elle donne la méthode, chaque étape, le résultat et l’erreur fréquente à éviter.\n- Vérifiez **chaque demi-équation** avant de l’utiliser : mêmes éléments et même charge de chaque côté. Dans une équation, les électrons cédés et captés sont en même nombre.', "conseils de l’introduction")
for morceau in ("$\\mathrm{Ox} + n\\,\\mathrm{e^-} = \\mathrm{Red}$", "un oxydant capte des électrons, un réducteur en cède", "subit une oxydation",
                "subit une réduction", "l’oxygène avec des molécules $\\mathrm{H_2O}$, l’hydrogène avec des ions $\\mathrm{H^+}$",
                "les électrons n’apparaissent pas dans l’équation", "$n = \\dfrac{m}{M}$", "$n = c\\,V$", "$V = n\\,V_m$", "$x_{\\max}$"):
    ok(morceau in (RAPPEL[0] if RAPPEL else ""), f"rappel : « {morceau[:40]} »")
for morceau in ("mêmes éléments et même charge de chaque côté", "les électrons cédés et captés sont en même nombre"):
    ok(morceau in (CONSEIL[0] if CONSEIL else ""), f"conseils : « {morceau} »")

# ---------------------------------------------------------------- Exercice 1 : l'argenterie noircie
MAG, MS, MAL = MASSES["Ag"], MASSES["S"], MASSES["Al"]
M1 = F(FIG.EX1_M)                                        # mg de sulfure d'argent
MAG2S = M_("Ag_2S")
N1 = M1 / 1000 / MAG2S
N1R = arr_sci(N1, 2)
NAL1 = F(K1AL, K1AG) * N1R
NAL1R = arr_sci(NAL1, 2)
MAL1 = NAL1R * MAL                                       # g
AT_AG, AT_S = formule("Ag_2S")[0]["Ag"], formule("Ag_2S")[0]["S"]
NAG1 = AT_AG * N1R
MAG1 = NAG1 * MAG                                        # g
ERR14 = N1R * MAL
ok(FIG.M_AG2S == MAG2S and FIG.EX1_N == N1 and FIG.EX1_N_AL == NAL1 and FIG.EX1_M_AL == MAL1 * 1000 and FIG.EX1_N_AG == NAG1 and FIG.EX1_M_AG == MAG1 * 1000,
   "Ex1 : grandeurs calculées par figures.py")
ok(eq(E1_)[2]["Ag"] == K1AG * AT_AG and arr(ERR14 * 1000, 2) / arr(MAL1 * 1000, 2) == F(3, 2), "Ex1 Q4 : deux atomes d’argent par Ag₂S ; l’erreur, une fois et demie trop")
G1, D1 = bilan_(eq(E1_)[1]), bilan_(eq(E1_)[2])
CH_S = formule("S^{2-}")[1]
V.update(mag=fr(MAG, 1), ms=fr(MS, 1), mal=fr(MAL, 1), m1=fr(M1, 1), mag2s=fr(MAG2S, 1), n1=sci(N1, 2), nal1=sci(NAL1, 2), mal1=sci(MAL1, 1),
         mal1mg=fr(MAL1 * 1000, 2), nag1=sci(NAG1, 2), magg=sci(MAG1, 2), magmg=fr(MAG1 * 1000, 1), err14=sci(ERR14, 2), err14mg=fr(ERR14 * 1000, 2),
         at_ag=str(AT_AG), at_s=str(AT_S), ch_s=str(CH_S), e_ag=str(electrons(EAG)), e_al=str(electrons(EAL)), ppcm1=str(PPCM1), k1ag=str(K1AG),
         k1al=str(K1AL), n1ag=str(G1[0]["Ag"]), n1s=str(G1[0]["S"]), n1al=str(G1[0]["Al"]), err11=str(bilan_(F_[0][2])[1]), err13=str(bilan_(F_[2][2])[1]))
ok(bilan_(F_[0][1])[1] == 0 and bilan_(F_[0][2])[1] == CH_S - electrons(EAG) and bilan_(F_[2][2])[1] == electrons(EAL) - electrons(EAG) == 1
   and bilan_(F_[1][1])[1] == electrons(EAL) and bilan_(F_[1][2])[1] == -electrons(EAL) and G1 == D1 and D1[1] == K1AL * electrons(EAL) + K1AG * CH_S == 0,
   "Ex1 : charges écrites dans les erreurs et dans le contrôle de l’équation")
pareil(contexte(1), T(r"""Une cuillère en argent a noirci : sa surface s’est couverte d’une fine couche de sulfure d’argent $\mathrm{Ag_2S}$, formée avec les traces de composés soufrés de l’air. Pour lui rendre son éclat sans la frotter, on tapisse le fond d’un bac en plastique d’une feuille d’aluminium, on verse de l’eau très chaude additionnée de bicarbonate de sodium, puis on pose la cuillère sur la feuille, en contact avec elle. En quelques minutes, la cuillère redevient brillante, la feuille d’aluminium se ternit et une odeur d’œuf pourri se dégage.

[IMAGE_1]

Données : couples $\mathrm{Ag_2S/Ag}$ et $\mathrm{Al^{3+}/Al}$ ; la demi-équation du couple $\mathrm{Ag_2S/Ag}$ fait aussi apparaître l’ion sulfure $\mathrm{S^{2-}}$. Masses molaires : $M(\mathrm{Ag}) = «mag»$ g/mol, $M(\mathrm{S}) = «ms»$ g/mol et $M(\mathrm{Al}) = «mal»$ g/mol."""), "Ex1 : énoncé")
pareil(posees(1), [T(r"1. Écrire la demi-équation du couple $\mathrm{Ag_2S/Ag}$. Le sulfure d’argent est-il un oxydant ou un réducteur ?"),
                   T(r"2. Écrire la demi-équation du couple $\mathrm{Al^{3+}/Al}$. L’aluminium est-il oxydé ou réduit ?"),
                   T(r"3. Établir l’équation de la réaction et vérifier qu’elle conserve les éléments et la charge."),
                   T(r"4. La couche noire de la cuillère contient $«m1»$ mg de sulfure d’argent. Calculer la masse d’aluminium consommée et la masse d’argent qui se reforme sur la cuillère.")],
       "Ex1 : questions")
pareil(etapes(1, 1), [T(r"Le sulfure d’argent contient $«at_ag»$ atomes d’argent et $«at_s»$ atome de soufre. Il donne $«at_ag»$ atomes d’argent, et le soufre se retrouve dans l’ion sulfure : à gauche $\mathrm{Ag_2S}$, à droite $\mathrm{2\,Ag}$ et $\mathrm{S^{2-}}$."),
                      T(r"""La charge est nulle à gauche et vaut $«ch_s»$ à droite : on ajoute $«e_ag»$ électrons à gauche.
$$
\mathrm{Ag_2S + 2\,e^- = 2\,Ag + S^{2-}}
$$""")], "Ex1 Q1 : étapes")
pareil(resultat(1, 1), T(r"$\mathrm{Ag_2S + 2\,e^- = 2\,Ag + S^{2-}}$ : le sulfure d’argent capte des électrons, c’est l’oxydant du couple ; l’argent en est le réducteur."),
       "Ex1 Q1 : résultat")
pareil(erreur(1, 1), T(r"Placer les électrons du côté de l’argent : $\mathrm{Ag_2S = 2\,Ag + S^{2-} + 2\,e^-}$. La charge vaudrait $0$ à gauche et $«ch_s» - «e_ag» = «err11»$ à droite. Les électrons se placent toujours du côté de l’oxydant."),
       "Ex1 Q1 : erreur fréquente")
pareil(etapes(1, 2), [T(r"""L’ion $\mathrm{Al^{3+}}$ porte $«e_al»$ charges positives : il capte $«e_al»$ électrons pour redevenir un atome d’aluminium.
$$
\mathrm{Al^{3+} + 3\,e^- = Al}
$$"""),
                      T(r"La feuille se ternit : l’aluminium disparaît et passe dans l’eau sous forme d’ions $\mathrm{Al^{3+}}$. La demi-équation a lieu de droite à gauche : chaque atome d’aluminium cède $«e_al»$ électrons, $\mathrm{Al \longrightarrow Al^{3+} + 3\,e^-}$.")],
       "Ex1 Q2 : étapes")
ok(formule("Al^{3+}")[1] == electrons(EAL), "Ex1 Q2 : l’ion Al³⁺ capte autant d’électrons qu’il porte de charges")
pareil(resultat(1, 2), T(r"$\mathrm{Al^{3+} + 3\,e^- = Al}$ : l’aluminium cède des électrons, c’est le réducteur du couple ; il est oxydé en ions $\mathrm{Al^{3+}}$."),
       "Ex1 Q2 : résultat")
pareil(erreur(1, 2), T(r"Écrire $\mathrm{Al^{3+} = Al + 3\,e^-}$ : la charge vaudrait $+«e_al»$ à gauche et $0 - «e_al» = -«e_al»$ à droite. L’ion $\mathrm{Al^{3+}}$, auquel il manque $«e_al»$ électrons, doit en capter $«e_al»$ pour redevenir un atome."),
       "Ex1 Q2 : erreur fréquente")
pareil(etapes(1, 3), [T(r"""Chaque $\mathrm{Ag_2S}$ capte $«e_ag»$ électrons, chaque $\mathrm{Al}$ en cède $«e_al»$. Le plus petit multiple commun de $«e_ag»$ et de $«e_al»$ est $«ppcm1»$ : on multiplie la première demi-équation par $«k1ag»$ et la seconde par $«k1al»$.
$$
\begin{aligned}
\mathrm{3\,Ag_2S + 6\,e^-} &= \mathrm{6\,Ag + 3\,S^{2-}} \\
\mathrm{2\,Al} &= \mathrm{2\,Al^{3+} + 6\,e^-}
\end{aligned}
$$"""),
                      T(r"""On additionne membre à membre ; les $«ppcm1»$ électrons s’éliminent.
$$
\begin{aligned}
&\mathrm{3\,Ag_2S + 2\,Al} \\
&\longrightarrow \mathrm{6\,Ag + 2\,Al^{3+} + 3\,S^{2-}}
\end{aligned}
$$
Il y a $«n1ag»$ atomes d’argent, $«n1s»$ de soufre et $«n1al»$ d’aluminium de chaque côté. La charge est nulle à gauche et vaut $«k1al» \times «e_al» - «k1ag» \times «e_ag» = 0$ à droite.""")],
       "Ex1 Q3 : étapes")
pareil(resultat(1, 3), T(r"""$$
\begin{aligned}
&\mathrm{3\,Ag_2S + 2\,Al} \\
&\longrightarrow \mathrm{6\,Ag + 2\,Al^{3+} + 3\,S^{2-}}
\end{aligned}
$$
Les $«ppcm1»$ électrons passent de l’aluminium à l’argent par le contact entre la feuille et la cuillère. Les ions sulfure libérés réagissent avec l’eau et donnent un peu de sulfure d’hydrogène, à l’odeur d’œuf pourri."""), "Ex1 Q3 : résultat")
pareil(erreur(1, 3), T(r"Additionner les demi-équations sans les multiplier : $\mathrm{Ag_2S + Al \longrightarrow 2\,Ag + Al^{3+} + S^{2-}}$. L’argent et le soufre sont équilibrés, mais la charge passe de $0$ à $«e_al» - «e_ag» = «err13»$ : un électron resterait libre, ce qui est impossible."),
       "Ex1 Q3 : erreur fréquente")
pareil(etapes(1, 4), [T(r"""$M(\mathrm{Ag_2S}) = «at_ag» \times «mag» + «ms» = «mag2s»$ g/mol et $m = «m1» \times 10^{-3}$ g :
$$
\begin{aligned}
n &= \dfrac{«m1» \times 10^{-3}}{«mag2s»} \\
&\approx «n1»\ \text{mol}
\end{aligned}
$$"""),
                      T(r"""Il faut $«k1al»$ $\mathrm{Al}$ pour $«k1ag»$ $\mathrm{Ag_2S}$ :
$$
\begin{aligned}
n(\mathrm{Al}) &= \dfrac{«k1al»}{«k1ag»} \times «n1» \\
&\approx «nal1»\ \text{mol} \\
m(\mathrm{Al}) &= «nal1» \times «mal» \\
&\approx «mal1»\ \text{g}
\end{aligned}
$$"""),
                      T(r"""Chaque $\mathrm{Ag_2S}$ redonne $«at_ag»$ atomes d’argent :
$$
\begin{aligned}
n(\mathrm{Ag}) &= «at_ag» \times «n1» \\
&= «nag1»\ \text{mol} \\
m(\mathrm{Ag}) &= «nag1» \times «mag» \\
&\approx «magg»\ \text{g}
\end{aligned}
$$""")], "Ex1 Q4 : étapes")
pareil(resultat(1, 4), T(r"La réaction consomme environ $«mal1mg»$ mg d’aluminium, une infime partie de la feuille, et reforme environ $«magmg»$ mg d’argent sur la cuillère : l’argent de la couche noire n’est pas perdu, alors qu’un polissage l’arracherait."),
       "Ex1 Q4 : résultat")
pareil(erreur(1, 4), T(r"""Prendre autant d’aluminium que de sulfure d’argent :
$$
\begin{aligned}
m &= «n1» \times «mal» \\
&= «err14»\ \text{g}
\end{aligned}
$$
soit $«err14mg»$ mg, une fois et demie trop. L’équation donne $«k1al»$ atomes d’aluminium pour $«k1ag»$ $\mathrm{Ag_2S}$."""),
       "Ex1 Q4 : erreur fréquente")
ok(arr_sci(MAL1, 1) * 1000 == arr(MAL1 * 1000, 2) and arr_sci(MAG1, 2) * 1000 == arr(MAG1 * 1000, 1) and arr_sci(ERR14, 2) == ERR14,
   "Ex1 Q4 : mêmes arrondis en g et en mg")

# ---------------------------------------------------------------- Exercice 2 : l'eau-forte du graveur
MCU, RHO, VM_ = MASSES["Cu"], F(FIG.EX2_RHO), F(FIG.VM)
S2, P2 = F(FIG.EX2_S), F(FIG.EX2_P)                      # cm², mm
P2CM = P2 / 10
VOL2 = S2 * P2CM                                         # cm³
MAS2 = RHO * VOL2                                        # g
MAS2R = arr(MAS2, 3)
N2 = MAS2R / MCU
N2R = arr_sci(N2, 2)
C_NO, C_CU = eq(E2_)[2]["NO"], eq(E2_)[1]["Cu"]
NNO = F(C_NO, C_CU) * N2R
VNO = NNO * VM_
ERR24 = N2R * VM_
ok(FIG.EX2_VOL == VOL2 and FIG.EX2_MASSE == MAS2 and FIG.EX2_N == N2 and FIG.EX2_N_NO == NNO and FIG.EX2_V_NO == VNO, "Ex2 : grandeurs calculées par figures.py")
ok(arr_sci(NNO, 2) == NNO and arr(ERR24, 3) / arr(VNO, 3) == F(3, 2), "Ex2 Q4 : 2/3 de 8,88 × 10⁻³ tombe juste ; l’erreur, une fois et demie trop")
G21, D21 = bilan_(ENO3[1] - Counter({"e^-": 3})), bilan_(ENO3[2])
G2, D2 = bilan_(eq(E2_)[1]), bilan_(eq(E2_)[2])
V.update(mcu=fr(MCU, 1), rho=fr(RHO, 2), vm=fr(VM_, 1), s2=fr(S2, 2), p2=fr(P2, 3), p2cm=fr(P2CM, 4), vol2=fr(VOL2, 4), mas2=fr(MAS2, 3), n2=sci(N2, 2),
         nno=sci(NNO, 2), vno=fr(VNO, 3), err24=fr(ERR24, 3), o_no3=str(formule("NO_3^-")[0]["O"]), h2o_21=str(ENO3[2]["H_2O"]),
         h_21=str(ENO3[1]["H^+"]), c_21=str(G21[1]), e_no3=str(electrons(ENO3)), e_cu=str(electrons(ECU)), k2cu=str(K2CU), k2no3=str(K2NO3),
         ppcm2=str(PPCM2), h2=str(eq(E2_)[1]["H^+"]), c2=str(G2[1]), c_no=str(C_NO), c_cu=str(C_CU))
ok(formule("NO_3^-")[0]["O"] - formule("NO")[0]["O"] == ENO3[2]["H_2O"] and 2 * ENO3[2]["H_2O"] == ENO3[1]["H^+"] and G21[1] == electrons(ENO3) and D21[1] == 0
   and G2[1] == D2[1] == K2CU * electrons(ECU) == K2NO3 * -1 + eq(E2_)[1]["H^+"], "Ex2 : étapes de la demi-équation de l’ion nitrate ; charge +6 de chaque côté")
ok(bilan_(F_[4][1])[1] == G21[1] and bilan_(F_[4][2])[1] == electrons(ECU) and bilan_(F_[3][1])[1] == G21[1] and bilan_(F_[3][2])[1] == 0,
   "Ex2 : charges écrites dans les erreurs")
pareil(contexte(2), T(r"""Pour réaliser une estampe à l’eau-forte, un graveur couvre une plaque de cuivre d’un vernis qui résiste aux acides, puis il y trace son dessin à la pointe d’acier, qui met le cuivre à nu. Il plonge ensuite la plaque dans de l’acide nitrique dilué, l’eau-forte des anciens chimistes. Le cuivre à nu est attaqué et le dessin se creuse ; la solution bleuit peu à peu, et de fines bulles d’un gaz incolore montent des traits du dessin. Au-dessus du liquide, au contact de l’air, ce gaz devient roux.

[IMAGE_6]

Données : couples $\mathrm{NO_3^-/NO}$ et $\mathrm{Cu^{2+}/Cu}$ ; l’acide nitrique apporte des ions $\mathrm{H^+}$ et des ions nitrate $\mathrm{NO_3^-}$. Le monoxyde d’azote $\mathrm{NO}$, incolore, réagit avec le dioxygène de l’air et forme du dioxyde d’azote $\mathrm{NO_2}$, roux et toxique. Les ions $\mathrm{Cu^{2+}}$ colorent une solution en bleu. Masse molaire du cuivre, $M = «mcu»$ g/mol ; masse volumique du cuivre, $\rho = «rho»$ g/cm³ ; volume molaire des gaz, $V_m = «vm»$ L/mol."""), "Ex2 : énoncé")
pareil(posees(2), [T(r"1. Écrire la demi-équation du couple $\mathrm{NO_3^-/NO}$ en milieu acide."),
                   T(r"2. Écrire la demi-équation du couple $\mathrm{Cu^{2+}/Cu}$, puis l’équation de la réaction entre le cuivre et l’acide nitrique. Vérifier la conservation de la charge."),
                   T(r"3. Interpréter les observations : le dessin qui se creuse, la couleur bleue de la solution et le gaz qui roussit à l’air."),
                   T(r"4. Les traits gravés couvrent $«s2»$ cm² et ont une profondeur moyenne de $«p2»$ mm. Calculer la quantité de cuivre dissoute, puis le volume de monoxyde d’azote formé. Pourquoi le graveur travaille-t-il sous une hotte ?")],
       "Ex2 : questions")
pareil(etapes(2, 1), [T(r"Il y a un atome d’azote de chaque côté. L’ion $\mathrm{NO_3^-}$ porte $«o_no3»$ atomes d’oxygène et $\mathrm{NO}$ un seul : on ajoute $«h2o_21»$ molécules d’eau à droite."),
                      T(r"Les $«h2o_21»$ molécules d’eau contiennent $«h_21»$ atomes d’hydrogène : on ajoute $«h_21»$ ions $\mathrm{H^+}$ à gauche."),
                      T(r"""La charge vaut $-1 + «h_21» = +«c_21»$ à gauche et $0$ à droite : on ajoute $«e_no3»$ électrons à gauche.
$$
\mathrm{NO_3^- + 4\,H^+ + 3\,e^- = NO + 2\,H_2O}
$$""")], "Ex2 Q1 : étapes")
pareil(resultat(2, 1), T(r"""L’ion nitrate capte $«e_no3»$ électrons : c’est l’oxydant du couple.
$$
\mathrm{NO_3^- + 4\,H^+ + 3\,e^- = NO + 2\,H_2O}
$$"""), "Ex2 Q1 : résultat")
pareil(erreur(2, 1), T(r"Oublier les électrons : dans $\mathrm{NO_3^- + 4\,H^+ = NO + 2\,H_2O}$, les éléments sont équilibrés, mais la charge vaut $-1 + «h_21» = +«c_21»$ à gauche et $0$ à droite. Ce sont les $«e_no3»$ électrons qui rétablissent l’égalité."),
       "Ex2 Q1 : erreur fréquente")
pareil(etapes(2, 2), [T(r"$\mathrm{Cu^{2+} + 2\,e^- = Cu}$. Le cuivre est attaqué : chaque atome cède $«e_cu»$ électrons, $\mathrm{Cu \longrightarrow Cu^{2+} + 2\,e^-}$."),
                      T(r"""Le cuivre cède $«e_cu»$ électrons, l’ion nitrate en capte $«e_no3»$ : on multiplie par $«k2cu»$ et par $«k2no3»$ : $«ppcm2»$ électrons sont échangés.
$$
\begin{aligned}
&\mathrm{3\,Cu = 3\,Cu^{2+} + 6\,e^-} \\
&\mathrm{2\,NO_3^- + 8\,H^+ + 6\,e^-} \\
&= \mathrm{2\,NO + 4\,H_2O}
\end{aligned}
$$"""),
                      T(r"""Les $«ppcm2»$ électrons s’éliminent :
$$
\begin{aligned}
&\mathrm{3\,Cu + 2\,NO_3^- + 8\,H^+} \\
&\longrightarrow \mathrm{3\,Cu^{2+} + 2\,NO + 4\,H_2O}
\end{aligned}
$$
La charge vaut $«k2no3» \times (-1) + «h2» = +«c2»$ à gauche et $«k2cu» \times «e_cu» = +«c2»$ à droite.""")], "Ex2 Q2 : étapes")
pareil(resultat(2, 2), T(r"""$$
\begin{aligned}
&\mathrm{3\,Cu + 2\,NO_3^- + 8\,H^+} \\
&\longrightarrow \mathrm{3\,Cu^{2+} + 2\,NO + 4\,H_2O}
\end{aligned}
$$
La charge vaut $+«c2»$ de chaque côté : elle est conservée."""), "Ex2 Q2 : résultat")
pareil(erreur(2, 2), T(r"""Additionner sans multiplier :
$$
\begin{aligned}
&\mathrm{Cu + NO_3^- + 4\,H^+} \\
&\longrightarrow \mathrm{Cu^{2+} + NO + 2\,H_2O}
\end{aligned}
$$
Les éléments sont équilibrés, mais la charge vaut $-1 + «h_21» = +«c_21»$ à gauche et $+«e_cu»$ à droite : un électron resterait libre."""), "Ex2 Q2 : erreur fréquente")
pareil(etapes(2, 3), [T(r"Le cuivre à nu est oxydé : ses atomes passent en solution sous forme d’ions $\mathrm{Cu^{2+}}$, qui colorent la solution en bleu. Sous le vernis, l’acide n’atteint pas le cuivre, qui reste intact."),
                      T(r"Le gaz incolore est le monoxyde d’azote $\mathrm{NO}$, formé par la réduction des ions nitrate. Au contact de l’air, il réagit avec le dioxygène et forme du dioxyde d’azote, roux : $\mathrm{2\,NO + O_2 \longrightarrow 2\,NO_2}$.")],
       "Ex2 Q3 : étapes")
pareil(resultat(2, 3), T(r"Le cuivre est oxydé en ions $\mathrm{Cu^{2+}}$, bleus, là où le vernis l’a laissé à nu ; les ions nitrate sont réduits en monoxyde d’azote, incolore, qui devient du dioxyde d’azote roux au contact de l’air."),
       "Ex2 Q3 : résultat")
pareil(erreur(2, 3), T(r"Croire que le gaz est du dihydrogène, comme lorsqu’un métal réagit avec un acide. Le couple $\mathrm{H^+/H_2}$, de demi-équation $\mathrm{2\,H^+ + 2\,e^- = H_2}$, n’intervient pas : ce sont les ions nitrate qui captent les électrons du cuivre, et les ions $\mathrm{H^+}$ servent à former l’eau."),
       "Ex2 Q3 : erreur fréquente")
ok(eq(E2_)[2]["H_2"] == 0 and eq(E2_)[2]["NO"] > 0 and eq(E2_)[1]["H^+"] == 2 * eq(E2_)[2]["H_2O"], "Ex2 Q3 : pas de dihydrogène ; les H⁺ forment l’eau")
pareil(etapes(2, 4), [T(r"""$S = «s2»$ cm² et $p = «p2»$ mm $= «p2cm»$ cm :
$$
\begin{aligned}
V &= «s2» \times «p2cm» = «vol2»\ \text{cm}^3 \\
m &= «rho» \times «vol2» \approx «mas2»\ \text{g} \\
n(\mathrm{Cu}) &= \dfrac{«mas2»}{«mcu»} \approx «n2»\ \text{mol}
\end{aligned}
$$"""),
                      T(r"""Il se forme $«c_no»$ $\mathrm{NO}$ pour $«c_cu»$ $\mathrm{Cu}$ :
$$
\begin{aligned}
n(\mathrm{NO}) &= \dfrac{«c_no»}{«c_cu»} \times «n2» \\
&= «nno»\ \text{mol} \\
V_{\text{gaz}} &= «nno» \times «vm» \\
&\approx «vno»\ \text{L}
\end{aligned}
$$""")], "Ex2 Q4 : étapes")
pareil(resultat(2, 4), T(r"Environ $«n2»$ mol de cuivre, soit $«mas2»$ g, passent en solution, et la réaction forme environ $«vno»$ L de monoxyde d’azote. Au contact de l’air, ce gaz devient du dioxyde d’azote, toxique : le graveur travaille sous une hotte."),
       "Ex2 Q4 : résultat")
pareil(erreur(2, 4), T(r"Prendre autant de monoxyde d’azote que de cuivre : $«n2» \times «vm» \approx «err24»$ L, une fois et demie trop. L’équation donne $«c_no»$ molécules $\mathrm{NO}$ pour $«c_cu»$ atomes de cuivre."),
       "Ex2 Q4 : erreur fréquente")

# ---------------------------------------------------------------- Exercice 3 : le dichlore de Scheele
MMN, MO = MASSES["Mn"], MASSES["O"]
M3, C3, V3 = F(FIG.EX3_M), F(FIG.EX3_C), F(FIG.EX3_V)    # g ; mol/L ; mL
MMNO2 = M_("MnO_2")
N3 = M3 / MMNO2
X3 = arr_sci(N3, 2)
NH3 = C3 * V3 / 1000
A_MN, A_H, A_CL = eq(E3_)[1]["MnO_2"], eq(E3_)[1]["H^+"], eq(E3_)[1]["Cl^-"]
Q3 = (X3 / A_MN, NH3 / A_H, NH3 / A_CL)
FIN3 = (0, NH3 - A_H * X3, NH3 - A_CL * X3, eq(E3_)[2]["Mn^{2+}"] * X3, eq(E3_)[2]["Cl_2"] * X3)
VCL2 = eq(E3_)[2]["Cl_2"] * X3 * VM_
ERR33 = C3 * V3
ERR34 = NH3 * VM_
ok(FIG.M_MNO2 == MMNO2 and FIG.EX3_N == N3 and FIG.EX3_NH == NH3 and FIG.EX3_X == X3 and FIG.EX3_QUOTIENTS == Q3 and FIG.EX3_FINAL == FIN3
   and FIG.EX3_V_CL2 == VCL2, "Ex3 : grandeurs calculées par figures.py")
ok(min(Q3) == Q3[0] and A_MN == 1 and FIN3[1] > 0 and FIN3[2] > 0 and ERR33 / NH3 == 1000 and 8 < ERR34 / VCL2 < 9,
   "Ex3 : MnO₂ limitant, acide en excès ; l’erreur, mille fois trop puis plus de huit fois trop")
O_MN, H31 = formule("MnO_2")[0]["O"], EMN[1]["H^+"]
CH_MN = formule("Mn^{2+}")[1]
ok(EMN[2]["H_2O"] == O_MN and H31 == 2 * O_MN and H31 - electrons(EMN) == CH_MN and bilan_(F_[5][1])[1] == -electrons(EMN) and bilan_(F_[6][1])[1] == H31
   and bilan_(F_[6][2])[1] == CH_MN, "Ex3 : étapes de la demi-équation de MnO₂ ; charges écrites dans les erreurs")
V.update(m3=fr(M3, 2), c3=fr(C3, 1), v3=fr(V3, 1), mmn=fr(MMN, 1), mo=fr(MO, 1), mmno2=fr(MMNO2, 1), n3=sci(N3, 2), nh3=fr(NH3, 3), x3=fr(X3, 4),
         q1=fr(Q3[0], 4), q2=fr(Q3[1], 4), q3=fr(Q3[2], 3), a_mno2=str(A_MN), a_h=str(A_H), a_cl=str(A_CL), f_h=fr(FIN3[1], 3), f_cl=fr(FIN3[2], 3),
         vcl2=fr(VCL2, 3), err33=fr(ERR33), err34=fr(ERR34, 2), o_mno2=str(O_MN), h_31=str(H31), ch_mn=str(CH_MN), e_mn=str(electrons(EMN)))
ok(ERR33 == 250 and arr(Q3[1], 4) == Q3[1] and arr(Q3[2], 3) == Q3[2] and arr(VCL2, 3) == VCL2, "Ex3 : quotients et volume tombent juste")
pareil(contexte(3), T(r"""En 1774, le chimiste suédois Carl Wilhelm Scheele verse de l’acide chlorhydrique sur de la pyrolusite, un minerai noir de dioxyde de manganèse $\mathrm{MnO_2}$. Il obtient un gaz jaune-vert, à l’odeur suffocante : le dichlore $\mathrm{Cl_2}$. On refait l’expérience sous une hotte. Dans un ballon, on place $«m3»$ g de dioxyde de manganèse, puis on verse $«v3»$ mL d’acide chlorhydrique concentré, qui contient $«c3»$ mol/L d’ions $\mathrm{H^+}$ et autant d’ions $\mathrm{Cl^-}$. Le gaz formé est recueilli dans un flacon.

[IMAGE_11]

Données : couples $\mathrm{MnO_2/Mn^{2+}}$ et $\mathrm{Cl_2/Cl^-}$ ; masses molaires $M(\mathrm{Mn}) = «mmn»$ g/mol et $M(\mathrm{O}) = «mo»$ g/mol ; volume molaire des gaz, $V_m = «vm»$ L/mol. On admet que la transformation est totale et on néglige le dichlore qui reste dissous dans la solution."""), "Ex3 : énoncé")
pareil(posees(3), [T(r"1. Écrire la demi-équation du couple $\mathrm{MnO_2/Mn^{2+}}$ en milieu acide."),
                   T(r"2. Écrire la demi-équation du couple $\mathrm{Cl_2/Cl^-}$, puis l’équation de la réaction. Quelle espèce est oxydée ?"),
                   T(r"3. Calculer les quantités initiales des réactifs et déterminer le réactif limitant."),
                   T(r"4. Calculer le volume de dichlore formé et décrire l’état final du système.")], "Ex3 : questions")
pareil(etapes(3, 1), [T(r"Il y a un atome de manganèse de chaque côté. Les $«o_mno2»$ atomes d’oxygène de $\mathrm{MnO_2}$ forment $«o_mno2»$ molécules d’eau à droite."),
                      T(r"""Les $«o_mno2»$ molécules d’eau contiennent $«h_31»$ atomes d’hydrogène : $«h_31»$ ions $\mathrm{H^+}$ à gauche. La charge vaut alors $+«h_31»$ à gauche et $+«ch_mn»$ à droite : on ajoute $«e_mn»$ électrons à gauche.
$$
\begin{aligned}
&\mathrm{MnO_2 + 4\,H^+ + 2\,e^-} \\
&= \mathrm{Mn^{2+} + 2\,H_2O}
\end{aligned}
$$""")], "Ex3 Q1 : étapes")
pareil(resultat(3, 1), T(r"""Le dioxyde de manganèse capte $«e_mn»$ électrons : c’est l’oxydant du couple.
$$
\begin{aligned}
&\mathrm{MnO_2 + 4\,H^+ + 2\,e^-} \\
&= \mathrm{Mn^{2+} + 2\,H_2O}
\end{aligned}
$$"""),
       "Ex3 Q1 : résultat")
pareil(erreur(3, 1), T(r"Oublier les ions $\mathrm{H^+}$ : $\mathrm{MnO_2 + 2\,e^- = Mn^{2+} + 2\,H_2O}$ compte $«h_31»$ atomes d’hydrogène à droite et aucun à gauche, et sa charge vaut $-«e_mn»$ à gauche et $+«ch_mn»$ à droite."),
       "Ex3 Q1 : erreur fréquente")
pareil(etapes(3, 2), [T(r"$\mathrm{Cl_2 + 2\,e^- = 2\,Cl^-}$. Les ions chlorure de l’acide forment le dichlore : ils cèdent des électrons, $\mathrm{2\,Cl^- \longrightarrow Cl_2 + 2\,e^-}$."),
                      T(r"""Les deux demi-équations échangent chacune $«e_mn»$ électrons : on les additionne sans les multiplier.
$$
\begin{aligned}
&\mathrm{MnO_2 + 4\,H^+ + 2\,Cl^-} \\
&\longrightarrow \mathrm{Mn^{2+} + Cl_2 + 2\,H_2O}
\end{aligned}
$$
La charge vaut $«h_31» - «e_mn» = +«ch_mn»$ à gauche et $+«ch_mn»$ à droite.""")], "Ex3 Q2 : étapes")
pareil(resultat(3, 2), T(r"""$$
\begin{aligned}
&\mathrm{MnO_2 + 4\,H^+ + 2\,Cl^-} \\
&\longrightarrow \mathrm{Mn^{2+} + Cl_2 + 2\,H_2O}
\end{aligned}
$$
Les ions chlorure cèdent des électrons : ils sont oxydés en dichlore. Le dioxyde de manganèse est réduit en ions $\mathrm{Mn^{2+}}$."""), "Ex3 Q2 : résultat")
pareil(erreur(3, 2), T(r"Oublier que l’acide chlorhydrique apporte aussi le réducteur, les ions $\mathrm{Cl^-}$ : $\mathrm{MnO_2 + 4\,H^+ \longrightarrow Mn^{2+} + 2\,H_2O}$ ne forme pas de dichlore, et sa charge passe de $+«h_31»$ à $+«ch_mn»$."),
       "Ex3 Q2 : erreur fréquente")
pareil(etapes(3, 3), [T(r"""$M(\mathrm{MnO_2}) = «mmn» + «o_mno2» \times «mo» = «mmno2»$ g/mol, et $V = «v3» \times 10^{-3}$ L :
$$
\begin{aligned}
n(\mathrm{MnO_2}) &= \dfrac{«m3»}{«mmno2»} \approx «n3»\ \text{mol} \\
n(\mathrm{H^+}) &= «c3» \times «v3» \times 10^{-3} \\
&= «nh3»\ \text{mol}
\end{aligned}
$$
De même, $n(\mathrm{Cl^-}) = «nh3»$ mol."""),
                      T(r"""On divise chaque quantité initiale par le coefficient du réactif :

| Réactif | $n_i$ (mol) | Coefficient | $n_i \div$ coefficient (mol) |
|---|---|---|---|
| $\mathrm{MnO_2}$ | $«x3»$ | $«a_mno2»$ | $«q1»$ |
| $\mathrm{H^+}$ | $«nh3»$ | $«a_h»$ | $«q2»$ |
| $\mathrm{Cl^-}$ | $«nh3»$ | $«a_cl»$ | $«q3»$ |

Le plus petit quotient est celui du dioxyde de manganèse.""")], "Ex3 Q3 : étapes")
pareil(resultat(3, 3), T(r"Le dioxyde de manganèse est le réactif limitant : $x_{\max} = «n3»$ mol. Les ions $\mathrm{H^+}$ et $\mathrm{Cl^-}$ sont en excès."), "Ex3 Q3 : résultat")
pareil(erreur(3, 3), T(r"Multiplier la concentration par le volume en millilitres : $«c3» \times «v3» = «err33»$ mol, mille fois trop. Le volume s’exprime en litres, $«v3»$ mL $= «v3» \times 10^{-3}$ L."),
       "Ex3 Q3 : erreur fréquente")
pareil(etapes(3, 4), [T(r"""Il reste $«nh3» - «a_h» \times «x3» = «f_h»$ mol d’ions $\mathrm{H^+}$ et $«nh3» - «a_cl» \times «x3» = «f_cl»$ mol d’ions $\mathrm{Cl^-}$ ; il s’est formé $«x3»$ mol d’ions $\mathrm{Mn^{2+}}$ et autant de dichlore.

| Espèce | $\mathrm{MnO_2}$ | $\mathrm{H^+}$ | $\mathrm{Cl^-}$ | $\mathrm{Mn^{2+}}$ | $\mathrm{Cl_2}$ |
|---|---|---|---|---|---|
| État final (mol) | $0$ | $«f_h»$ | $«f_cl»$ | $«x3»$ | $«x3»$ |"""),
                      T(r"""$$
\begin{aligned}
V &= «n3» \times «vm» \\
&= «vcl2»\ \text{L}
\end{aligned}
$$""")], "Ex3 Q4 : étapes")
ok(FIN3[3] == FIN3[4] == X3, "Ex3 Q4 : autant d’ions Mn²⁺ que de dichlore, x_max")
pareil(resultat(3, 4), T(r"La réaction forme $«vcl2»$ L de dichlore. À l’état final, il ne reste plus de dioxyde de manganèse ; la solution contient $«f_h»$ mol d’ions $\mathrm{H^+}$, $«f_cl»$ mol d’ions $\mathrm{Cl^-}$ et $«x3»$ mol d’ions $\mathrm{Mn^{2+}}$."),
       "Ex3 Q4 : résultat")
pareil(erreur(3, 4), T(r"Calculer le volume de gaz avec la quantité d’acide : $«nh3» \times «vm» = «err34»$ L, plus de huit fois trop. Seul $x_{\max}$ fixe la quantité de dichlore : une molécule $\mathrm{Cl_2}$ par $\mathrm{MnO_2}$ consommé."),
       "Ex3 Q4 : erreur fréquente")

# ---------------------------------------------------------------- Exercice 4 : l'iode du sel de table (type bac)
MI = MASSES["I"]
SEL, C4, VE4, OMS = F(FIG.EX4_SEL), F(FIG.EX4_C), F(FIG.EX4_VE), FIG.EX4_OMS
C_S = eq(E4_T)[1]["S_2O_3^{2-}"]
C_I2_4, C_I_4, C_H_4 = eq(E4_)[2]["I_2"], eq(E4_)[1]["I^-"], eq(E4_)[1]["H^+"]
NS = C4 * VE4 / 1000
NI2 = NS / C_S
NIO3 = NI2 / C_I2_4
NIO3R = arr_sci(NIO3, 3)
MI4 = NIO3R * MI                                          # g
MI4MG = arr(MI4 * 1000, 3)
FACT = 1000 / SEL
TEN = MI4MG * FACT
ERR44 = NI2 * MI
ERR44KG = arr_sci(ERR44, 2) * 1000 * FACT
ok(FIG.EX4_N_S == NS and FIG.EX4_N_I2 == NI2 and FIG.EX4_N_IO3 == NIO3 and FIG.EX4_M_I == MI4 * 1000 and FIG.EX4_TENEUR == TEN, "Ex4 : grandeurs calculées par figures.py")
# réalité : recommandation de l'OMS (sel iodé) de 20 à 40 mg d'iode par kg de sel ; sel conforme ; l'erreur, environ trois fois trop
ok(OMS == (20, 40) and OMS[0] < arr(TEN, 1) < OMS[1] and arr(ERR44KG, 0) > OMS[1] and round(arr(ERR44KG, 0) / arr(TEN, 1)) == 3 and FACT == 20,
   "Ex4 : sel conforme à la recommandation de l’OMS ; l’erreur, trois fois trop")
O_IO3 = formule("IO_3^-")[0]["O"]
C_IO3, AT_I2 = EIO3[1]["IO_3^-"], formule("I_2")[0]["I"]
ok(C_IO3 == AT_I2 == 2 and EIO3[2]["H_2O"] == C_IO3 * O_IO3 and EIO3[1]["H^+"] == 2 * EIO3[2]["H_2O"] and EIO3[1]["H^+"] - C_IO3 == electrons(EIO3)
   and EI2[2]["I^-"] == AT_I2 and -electrons(EI2) == bilan_(EI2[2])[1] and pgcd_(eq(E4_X2)) == 2 and 1 + C_I_4 == C_I2_4 * AT_I2
   and -1 - C_I_4 + C_H_4 == 0, "Ex4 : étapes des demi-équations et de l’équation")
V.update(oms0=str(OMS[0]), oms1=str(OMS[1]), sel=fr(SEL, 1), c4=sci(C4, 2), ve=fr(VE4, 1), mi=fr(MI, 1), ns=sci(NS, 2), ni2=sci(NI2, 2), nio3=sci(NIO3, 3),
         mi4=sci(MI4, 3), mi4mg=fr(MI4MG, 3), fact=fr(FACT), ten=fr(TEN, 1), err44=sci(ERR44, 2), err44kg=fr(ERR44KG, 0), c_s=str(C_S),
         c_io3=str(C_IO3), at_i2=str(AT_I2), o_41=str(EIO3[2]["H_2O"]), h_41=str(EIO3[1]["H^+"]), e_io3=str(electrons(EIO3)), e_i2=str(electrons(EI2)),
         o_io3=str(O_IO3), k4=str(K4), pgcd4=str(pgcd_(eq(E4_X2))), c_i_4=str(C_I_4), c_h_4=str(C_H_4), c_i2_4=str(C_I2_4), at_i_4=str(C_I2_4 * AT_I2))
pareil(contexte(4), T(r"""**Document 1 : le sel iodé**

L’iode est indispensable à la glande thyroïde ; une carence provoque un goitre et, chez l’enfant, des retards de développement. Pour la prévenir, l’Organisation mondiale de la santé recommande d’enrichir le sel de table en iode : de $«oms0»$ à $«oms1»$ mg d’iode, l’élément I, par kilogramme de sel. Le fabricant d’un sel iodé y ajoute de l’iodate de potassium $\mathrm{KIO_3}$, qui apporte des ions iodate $\mathrm{IO_3^-}$.

**Document 2 : le protocole**

Étape 1 : on dissout $«sel»$ g de sel dans environ $100$ mL d’eau distillée, dans un erlenmeyer. On ajoute un peu d’acide sulfurique, qui apporte des ions $\mathrm{H^+}$, et de l’iodure de potassium $\mathrm{KI}$ en excès. Tous les ions iodate sont transformés en diiode $\mathrm{I_2}$ : la solution devient jaune-brun.

Étape 2 : on titre le diiode formé par une solution de thiosulfate de sodium de concentration $c = «c4»$ mol/L. Quand la solution n’est plus que jaune pâle, on ajoute quelques gouttes d’empois d’amidon : elle devient bleu-noir. On poursuit l’ajout goutte à goutte ; la couleur disparaît pour $V_E = «ve»$ mL.

[IMAGE_16]

**Document 3 : la réaction support du titrage**

$$
\begin{aligned}
&\mathrm{I_2 + 2\,S_2O_3^{2-}} \\
&\longrightarrow \mathrm{2\,I^- + S_4O_6^{2-}}
\end{aligned}
$$

Les ions thiosulfate $\mathrm{S_2O_3^{2-}}$ et tétrathionate $\mathrm{S_4O_6^{2-}}$ sont incolores. L’empois d’amidon colore en bleu-noir les solutions qui contiennent du diiode, même en très petite quantité.

Données : couples $\mathrm{IO_3^-/I_2}$ et $\mathrm{I_2/I^-}$ ; masse molaire de l’iode, $M(\mathrm{I}) = «mi»$ g/mol."""), "Ex4 : énoncé")
pareil(posees(4), [T(r"1. Écrire la demi-équation du couple $\mathrm{IO_3^-/I_2}$ en milieu acide, puis celle du couple $\mathrm{I_2/I^-}$."),
                   T(r"2. En déduire l’équation de la réaction de l’étape 1. Pourquoi l’iodure de potassium doit-il être en excès ?"),
                   T(r"3. Expliquer comment la couleur permet de repérer l’équivalence, puis calculer la quantité de diiode titrée."),
                   T(r"4. Calculer la masse d’iode contenue dans un kilogramme de ce sel. Est-il conforme à la recommandation de l’Organisation mondiale de la santé ?")],
       "Ex4 : questions")
pareil(etapes(4, 1), [T(r"Il faut $«c_io3»$ ions $\mathrm{IO_3^-}$ pour former une molécule $\mathrm{I_2}$. Ils apportent $«o_41»$ atomes d’oxygène : $«o_41»$ molécules d’eau à droite."),
                      T(r"""Les $«o_41»$ molécules d’eau contiennent $«h_41»$ atomes d’hydrogène : $«h_41»$ ions $\mathrm{H^+}$ à gauche. La charge vaut $-«c_io3» + «h_41» = +«e_io3»$ à gauche et $0$ à droite : $«e_io3»$ électrons à gauche.
$$
\begin{aligned}
&\mathrm{2\,IO_3^- + 12\,H^+ + 10\,e^-} \\
&= \mathrm{I_2 + 6\,H_2O}
\end{aligned}
$$"""),
                      T(r"$\mathrm{I_2 + 2\,e^- = 2\,I^-}$ : $«at_i2»$ atomes d’iode et une charge $-«e_i2»$ de chaque côté.")], "Ex4 Q1 : étapes")
pareil(resultat(4, 1), T(r"""$$
\begin{aligned}
&\mathrm{2\,IO_3^- + 12\,H^+ + 10\,e^-} \\
&= \mathrm{I_2 + 6\,H_2O}
\end{aligned}
$$
et $\mathrm{I_2 + 2\,e^- = 2\,I^-}$ : l’ion iodate et le diiode sont les oxydants de leur couple."""), "Ex4 Q1 : résultat")
pareil(erreur(4, 1), T(r"Garder un seul ion iodate : $\mathrm{IO_3^-}$ ne contient qu’un atome d’iode et $\mathrm{I_2}$ en contient $«at_i2»$. Il faut $1 \times «at_i2» = «c_io3»$ ions iodate, donc $«c_io3» \times «o_io3» = «o_41»$ atomes d’oxygène à placer dans l’eau."),
       "Ex4 Q1 : erreur fréquente")
pareil(etapes(4, 2), [T(r"Les $«c_io3»$ ions iodate captent $«e_io3»$ électrons ; $«at_i2»$ ions iodure en cèdent $«e_i2»$. On multiplie la demi-équation de l’iodure par $«k4»$ : $\mathrm{10\,I^- = 5\,I_2 + 10\,e^-}$."),
                      T(r"""Les $«e_io3»$ électrons s’éliminent :
$$
\begin{aligned}
&\mathrm{2\,IO_3^- + 10\,I^- + 12\,H^+} \\
&\longrightarrow \mathrm{6\,I_2 + 6\,H_2O}
\end{aligned}
$$
Tous les coefficients sont pairs : on les divise par $«pgcd4»$.
$$
\begin{aligned}
&\mathrm{IO_3^- + 5\,I^- + 6\,H^+} \\
&\longrightarrow \mathrm{3\,I_2 + 3\,H_2O}
\end{aligned}
$$
La charge vaut $-1 - «c_i_4» + «c_h_4» = 0$ à gauche, comme à droite.""")], "Ex4 Q2 : étapes")
pareil(resultat(4, 2), T(r"""$$
\begin{aligned}
&\mathrm{IO_3^- + 5\,I^- + 6\,H^+} \\
&\longrightarrow \mathrm{3\,I_2 + 3\,H_2O}
\end{aligned}
$$
Chaque ion iodate donne $«c_i2_4»$ molécules de diiode. L’iodure est en excès pour que tous les ions iodate réagissent : l’ion iodate est le réactif limitant, et $n(\mathrm{I_2}) = «c_i2_4»\,n(\mathrm{IO_3^-})$."""), "Ex4 Q2 : résultat")
pareil(erreur(4, 2), T(r"Penser qu’un ion iodate donne une seule molécule de diiode, comme dans la demi-équation de son couple. Les ions iodure, oxydés, en fournissent aussi : les $«c_i2_4»$ molécules $\mathrm{I_2}$ contiennent $1 + «c_i_4» = «at_i_4»$ atomes d’iode, dont $«c_i_4»$ viennent des ions iodure."),
       "Ex4 Q2 : erreur fréquente")
pareil(etapes(4, 3), [T(r"Avant l’équivalence, le thiosulfate versé est entièrement consommé et il reste du diiode : avec l’empois d’amidon, la solution est bleu-noir. À l’équivalence, le dernier diiode disparaît : la solution devient incolore, car les autres espèces le sont."),
                      T(r"""Avec $c = «c4»$ mol/L et $V_E = «ve» \times 10^{-3}$ L :
$$
\begin{aligned}
n(\mathrm{S_2O_3^{2-}}) &= c \times V_E \\
&= «ns»\ \text{mol} \\
n(\mathrm{I_2}) &= \dfrac{«ns»}{«c_s»} \\
&= «ni2»\ \text{mol}
\end{aligned}
$$""")], "Ex4 Q3 : étapes")
pareil(resultat(4, 3), T(r"L’équivalence est repérée par la disparition de la couleur bleu-noir, pour $V_E = «ve»$ mL. La solution contenait $«ni2»$ mol de diiode."), "Ex4 Q3 : résultat")
pareil(erreur(4, 3), T(r"Oublier le coefficient $«c_s»$ de l’équation et prendre $n(\mathrm{I_2}) = c\,V_E = «ns»$ mol, deux fois trop. Une molécule de diiode réagit avec $«c_s»$ ions thiosulfate."),
       "Ex4 Q3 : erreur fréquente")
ok(C_S == 2 and eq(E4_T)[1]["I_2"] == 1, "Ex4 Q3 : deux fois trop")
pareil(etapes(4, 4), [T(r"""$$
\begin{aligned}
n(\mathrm{IO_3^-}) &= \dfrac{«ni2»}{«c_i2_4»} \\
&\approx «nio3»\ \text{mol} \\
m &= «nio3» \times «mi» \\
&\approx «mi4»\ \text{g}
\end{aligned}
$$"""),
                      T(r"L’échantillon de $«sel»$ g contient $«mi4mg»$ mg d’iode. Un kilogramme de sel en contient $\dfrac{1\,000}{«sel»} = «fact»$ fois plus : $«mi4mg» \times «fact» \approx «ten»$ mg.")],
       "Ex4 Q4 : étapes")
ok(arr_sci(MI4, 3) * 1000 == MI4MG, "Ex4 Q4 : même arrondi en g et en mg")
pareil(resultat(4, 4), T(r"Ce sel contient environ $«ten»$ mg d’iode par kilogramme : c’est bien entre $«oms0»$ et $«oms1»$ mg/kg, il est conforme à la recommandation de l’Organisation mondiale de la santé."),
       "Ex4 Q4 : résultat")
pareil(erreur(4, 4), T(r"""Oublier le facteur $«c_i2_4»$ entre l’ion iodate et le diiode :
$$
\begin{aligned}
m &= «ni2» \times «mi» \\
&\approx «err44»\ \text{g}
\end{aligned}
$$
d’iode dans $«sel»$ g de sel, donc environ $«err44kg»$ mg/kg, trois fois trop ; le sel semblerait bien trop iodé."""),
       "Ex4 Q4 : erreur fréquente")

# grandeurs nommées : leur valeur dans chaque question, relue dans chaque relation qui les cite (hors erreur fréquente)
METHODES = [
    'Une demi-équation s’écrit $\\mathrm{Ox} + n\\,\\mathrm{e^-} = \\mathrm{Red}$ : on équilibre les éléments, puis la charge avec des électrons, placés du côté de l’oxydant. L’oxydant est la forme du couple qui capte les électrons.',
    'On écrit la demi-équation dans le sens $\\mathrm{Ox} + n\\,\\mathrm{e^-} = \\mathrm{Red}$, puis on cherche dans quel sens elle a lieu : la forme qui cède des électrons est le réducteur, elle est oxydée.',
    'Les électrons cédés par le réducteur d’un couple sont captés par l’oxydant de l’autre. On multiplie les demi-équations pour que les électrons cédés et captés soient en même nombre, puis on les additionne : les électrons se compensent.',
    'On calcule la quantité de matière du réactif connu, $n = \\dfrac{m}{M}$, puis on lit les proportions dans l’équation : $3$ $\\mathrm{Ag_2S}$ réagissent avec $2$ $\\mathrm{Al}$ et donnent $6$ $\\mathrm{Ag}$. Enfin $m = n \\times M$.',
    'En milieu acide, on équilibre dans l’ordre l’élément autre que O et H, l’oxygène avec des molécules d’eau, l’hydrogène avec des ions $\\mathrm{H^+}$, puis la charge avec des électrons, placés du côté de l’oxydant.',
    'On écrit la demi-équation du cuivre, on multiplie chaque demi-équation pour que les électrons cédés par le cuivre soient tous captés par les ions nitrate, puis on additionne.',
    'Chaque observation révèle une espèce : on relie la disparition d’un réactif ou l’apparition d’un produit à l’équation de la réaction.',
    'Le volume gravé vaut $V = S \\times p$, sa masse $m = \\rho \\times V$ et sa quantité de matière $n = \\dfrac{m}{M}$. L’équation donne $2$ $\\mathrm{NO}$ pour $3$ $\\mathrm{Cu}$, et le volume d’un gaz vaut $V_{\\text{gaz}} = n \\times V_m$.',
    'On applique les quatre étapes du milieu acide : le manganèse, l’oxygène avec $\\mathrm{H_2O}$, l’hydrogène avec $\\mathrm{H^+}$, puis la charge avec des électrons, du côté de l’oxydant.',
    'On écrit la demi-équation de l’autre couple dans le sens où il cède des électrons, on égalise les électrons échangés, puis on additionne les deux demi-équations.',
    'On calcule les quantités initiales, $n = \\dfrac{m}{M}$ pour le solide et $n = c\\,V$ pour les ions. Le réactif limitant est celui dont la quantité initiale, divisée par son coefficient dans l’équation, est la plus petite.',
    'On remplit la ligne de l’état final du tableau d’avancement avec $x = x_{\\max}$ : il reste $n_i - a\\,x_{\\max}$ de chaque réactif de coefficient $a$, et il se forme $b\\,x_{\\max}$ de chaque produit de coefficient $b$. Puis $V = n \\times V_m$ pour le gaz.',
    'Pour le couple de l’ion iodate, on équilibre l’iode, puis l’oxygène avec $\\mathrm{H_2O}$, l’hydrogène avec $\\mathrm{H^+}$ et la charge avec des électrons. Le couple $\\mathrm{I_2/I^-}$ ne demande que l’iode et la charge.',
    'Les ions iodure cèdent des électrons, les ions iodate en captent : on multiplie la demi-équation de l’iodure pour égaliser les électrons, on additionne, puis on simplifie si tous les coefficients sont pairs.',
    'À l’équivalence, le diiode et les ions thiosulfate ont été introduits dans les proportions de l’équation : $n(\\mathrm{I_2}) = \\dfrac{n(\\mathrm{S_2O_3^{2-}})}{2}$, avec $n(\\mathrm{S_2O_3^{2-}}) = c\\,V_E$.',
    'On remonte du diiode aux ions iodate, $n(\\mathrm{IO_3^-}) = \\dfrac{n(\\mathrm{I_2})}{3}$. Chaque ion iodate contient un atome d’iode : la masse d’iode vaut $m = n(\\mathrm{IO_3^-}) \\times M(\\mathrm{I})$, qu’on rapporte ensuite à un kilogramme de sel. On garde un chiffre de plus dans les calculs intermédiaires.',
]
TITRES_ETAPES = [
    'Équilibrer les éléments',
    'Équilibrer la charge',
    'Écrire la demi-équation',
    'Trouver le sens de la transformation',
    'Égaliser les électrons',
    'Additionner et contrôler',
    'La quantité de sulfure d’argent',
    'L’aluminium consommé',
    'L’argent reformé',
    'L’azote et l’oxygène',
    'L’hydrogène',
    'La charge',
    'La demi-équation du cuivre',
    'Égaliser les électrons',
    'Additionner et contrôler',
    'Le dessin qui se creuse et la solution bleue',
    'Le gaz qui roussit',
    'Le cuivre dissous',
    'Le monoxyde d’azote',
    'Le manganèse et l’oxygène',
    'L’hydrogène et la charge',
    'Le couple du dichlore',
    'Additionner et contrôler',
    'Les quantités initiales',
    'Comparer les réactifs',
    'L’état final',
    'Le volume de dichlore',
    'L’iode et l’oxygène',
    'L’hydrogène et la charge',
    'Le couple du diiode',
    'Égaliser les électrons',
    'Additionner et simplifier',
    'Repérer l’équivalence',
    'La quantité de diiode',
    'Les ions iodate et l’iode',
    'Ramener à un kilogramme',
]
QUESTIONS_POSEES = [
    '1. Écrire la demi-équation du couple $\\mathrm{Ag_2S/Ag}$. Le sulfure d’argent est-il un oxydant ou un réducteur ?',
    '2. Écrire la demi-équation du couple $\\mathrm{Al^{3+}/Al}$. L’aluminium est-il oxydé ou réduit ?',
    '3. Établir l’équation de la réaction et vérifier qu’elle conserve les éléments et la charge.',
    '4. La couche noire de la cuillère contient $12{,}4$ mg de sulfure d’argent. Calculer la masse d’aluminium consommée et la masse d’argent qui se reforme sur la cuillère.',
    '1. Écrire la demi-équation du couple $\\mathrm{NO_3^-/NO}$ en milieu acide.',
    '2. Écrire la demi-équation du couple $\\mathrm{Cu^{2+}/Cu}$, puis l’équation de la réaction entre le cuivre et l’acide nitrique. Vérifier la conservation de la charge.',
    '3. Interpréter les observations : le dessin qui se creuse, la couleur bleue de la solution et le gaz qui roussit à l’air.',
    '4. Les traits gravés couvrent $4{,}20$ cm² et ont une profondeur moyenne de $0{,}150$ mm. Calculer la quantité de cuivre dissoute, puis le volume de monoxyde d’azote formé. Pourquoi le graveur travaille-t-il sous une hotte ?',
    '1. Écrire la demi-équation du couple $\\mathrm{MnO_2/Mn^{2+}}$ en milieu acide.',
    '2. Écrire la demi-équation du couple $\\mathrm{Cl_2/Cl^-}$, puis l’équation de la réaction. Quelle espèce est oxydée ?',
    '3. Calculer les quantités initiales des réactifs et déterminer le réactif limitant.',
    '4. Calculer le volume de dichlore formé et décrire l’état final du système.',
    '1. Écrire la demi-équation du couple $\\mathrm{IO_3^-/I_2}$ en milieu acide, puis celle du couple $\\mathrm{I_2/I^-}$.',
    '2. En déduire l’équation de la réaction de l’étape 1. Pourquoi l’iodure de potassium doit-il être en excès ?',
    '3. Expliquer comment la couleur permet de repérer l’équivalence, puis calculer la quantité de diiode titrée.',
    '4. Calculer la masse d’iode contenue dans un kilogramme de ce sel. Est-il conforme à la recommandation de l’Organisation mondiale de la santé ?',
]
TITRES_QUESTIONS = [
    'Le couple du sulfure d’argent',
    'Le couple de l’aluminium',
    'L’équation de la réaction',
    'Les masses d’aluminium et d’argent',
    'La demi-équation de l’ion nitrate',
    'L’équation de la réaction',
    'Les observations',
    'Le cuivre dissous et le gaz formé',
    'La demi-équation du dioxyde de manganèse',
    'L’équation de la réaction',
    'Le réactif limitant',
    'Le dichlore et l’état final',
    'Les deux demi-équations',
    'La formation du diiode',
    'L’équivalence',
    'La teneur en iode du sel',
]
ok(re.findall(r"^::: methode\n(.*?)\n:::", CORPS, re.S | re.M) == METHODES, "méthodes ≠ attendues")
ok(re.findall(r"^::: etape (.*)$", CORPS, re.M) == TITRES_ETAPES, "titres des étapes ≠ attendus")
ok(re.findall(r"^(\d+\. .*)$", CORPS, re.M) == QUESTIONS_POSEES, "questions posées ≠ attendues")
ok(re.findall(r"^#### Question \d+ : (.*)$", CORPS, re.M) == TITRES_QUESTIONS, "titres des questions corrigées ≠ attendus")
ok(len(METHODES) == len(QUESTIONS_POSEES) == 16 and len(TITRES_ETAPES) >= 32, "16 méthodes, au moins 32 étapes, 16 questions")
# méthodes : les proportions qu'elles citent sont celles des équations de la page
ok(f"${K1AG}$ $\\mathrm{{Ag_2S}}$ réagissent avec ${K1AL}$ $\\mathrm{{Al}}$ et donnent ${eq(E1_)[2]['Ag']}$ $\\mathrm{{Ag}}$" in METHODES[3]
   and f"L’équation donne ${C_NO}$ $\\mathrm{{NO}}$ pour ${C_CU}$ $\\mathrm{{Cu}}$" in METHODES[7]
   and f"\\dfrac{{n(\\mathrm{{S_2O_3^{{2-}}}})}}{{{C_S}}}" in METHODES[14] and f"\\dfrac{{n(\\mathrm{{I_2}})}}{{{C_I2_4}}}" in METHODES[15]
   and "$V = S \\times p$" in METHODES[7] and "$m = \\rho \\times V$" in METHODES[7] and "il reste $n_i - a\\,x_{\\max}$" in METHODES[11]
   and "électrons, placés du côté de l’oxydant" in METHODES[0] and "la forme qui cède des électrons est le réducteur, elle est oxydée" in METHODES[1],
   "méthodes : proportions et lois")


def G_(v, u=None):
    if u is None:
        return Grandeur(F(v), F(v), ZERO)
    fac, d = UNITES[u]
    return Grandeur(F(v) * fac, F(v), d)


VALEURS = {
    (1, 1): {}, (1, 2): {}, (1, 3): {},
    (1, 4): {"n": G_(N1, "mol"), "m": G_(M1, "mg"), "M": G_(MAG2S, "gparmol")},
    (2, 1): {}, (2, 2): {}, (2, 3): {},
    (2, 4): {"V": G_(VOL2, "cm3"), "S": G_(S2, "cm2"), "p": G_(P2CM, "cm"), "rho": G_(RHO, "gparcm3"), "m": G_(MAS2, "g"), "M": G_(MCU, "gparmol"),
             "Vm": G_(VM_, "Lparmol"), "Vgaz": G_(VNO, "L")},
    (3, 1): {}, (3, 2): {},
    (3, 3): {"m": G_(M3, "g"), "M": G_(MMNO2, "gparmol"), "c": G_(C3, "molparL"), "V": G_(V3 / 1000, "L")},
    (3, 4): {"xmax": G_(X3, "mol"), "Vm": G_(VM_, "Lparmol"), "V": G_(VCL2, "L")},
    (4, 1): {}, (4, 2): {},
    (4, 3): {"c": G_(C4, "molparL"), "VE": G_(VE4, "mL")},
    (4, 4): {"m": G_(NIO3R * MI, "g")},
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


# nombres d'atomes, coefficients, charges et électrons : ceux des équations de chaque exercice
def entiers(*eqs):
    res = {0, 1}
    for p_ in eqs:
        e_ = eq(p_)
        res |= set(e_[1].values()) | set(e_[2].values())
        for c_ in (e_[1], e_[2]):
            at, ch = bilan_(c_)
            res |= {abs(ch)} | set(at.values())
            for f_ in c_:
                a_, q_ = formule(f_)
                res |= {abs(q_)} | set(a_.values())
    return sorted(res)


CONVERSIONS = [(0, None), (1, None)]
NOMBRES = {
    1: deux((MAG, "gparmol"), (MS, "gparmol"), (MAL, "gparmol"), (MAG2S, "gparmol"), (M1, "mg"), (M1 / 1000, "g"), (N1R, "mol"), (NAL1R, "mol"),
            (arr_sci(MAL1, 1), "g"), (arr(MAL1 * 1000, 2), "mg"), (NAG1, "mol"), (arr_sci(MAG1, 2), "g"), (arr(MAG1 * 1000, 1), "mg"), (ERR14, "g"),
            (arr(ERR14 * 1000, 2), "mg"))
       + nus(*entiers(E1_AG, E1_AL, E1_, E1_MAG, E1_MAL), PPCM1, abs(CH_S - electrons(EAG))),
    2: deux((MCU, "gparmol"), (RHO, "gparcm3"), (VM_, "Lparmol"), (S2, "cm2"), (P2, "mm"), (P2CM, "cm"), (VOL2, "cm3"), (MAS2R, "g"), (N2R, "mol"),
            (NNO, "mol"), (arr(VNO, 3), "L"), (arr(ERR24, 3), "L"))
       + nus(*entiers(E2_NO3, E2_CU, E2_, E2_MCU, E2_MNO3, E2_NO2, E2_H2), PPCM2, G21[1], G2[1]),
    3: deux((M3, "g"), (V3, "mL"), (V3 / 1000, "L"), (C3, "molparL"), (MMN, "gparmol"), (MO, "gparmol"), (MMNO2, "gparmol"), (VM_, "Lparmol"),
            (X3, "mol"), (NH3, "mol"), (Q3[0], "mol"), (Q3[1], "mol"), (Q3[2], "mol"), (FIN3[1], "mol"), (FIN3[2], "mol"), (VCL2, "L"), (ERR33, "mol"),
            (ERR34, "L"))
       + nus(*entiers(E3_MN, E3_CL, E3_), 1774),
    4: deux((OMS[0], "mgparkg"), (OMS[1], "mgparkg"), (OMS[1], "mg"), (100, "mL"), (SEL, "g"), (C4, "molparL"), (VE4, "mL"), (VE4 / 1000, "L"),
            (MI, "gparmol"), (NS, "mol"), (NI2, "mol"), (NIO3R, "mol"), (arr_sci(MI4, 3), "g"), (MI4MG, "mg"), (arr(TEN, 1), "mg"),
            (arr_sci(ERR44, 2), "g"), (arr(ERR44KG, 0), "mgparkg"))
       + nus(*entiers(E4_T, E4_IO3, E4_I2, E4_MI, E4_X2, E4_), OMS[0], 1000, FACT, C_I2_4 * AT_I2),
}


def sans_mathrm(t):
    """\\mathrm{Ag_2S} effacé (une formule chimique, pas une donnée)."""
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
    zone = re.sub(r"questions? \d|[ÉéEe]tape \d|exercices? \d", " ", zone)
    lus = 0
    for ligne in une_ligne(zone).splitlines():
        toks = jetons(ligne)
        for i_, t_ in enumerate(toks):
            if t_[0] != "num" or (i_ and toks[i_ - 1] == ("op", "^")) or t_[1][3] == "e":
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


LUS_MIN = {1: 75, 2: 68, 3: 74, 4: 78}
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
LIENS = ("Les [exercices corrigés sur le tableau d’avancement](/ressources-gratuites/exercices-corriges-physique-chimie/tableau-d-avancement-premiere/) "
         "détaillent la recherche du réactif limitant, les [exercices corrigés sur les titrages](/ressources-gratuites/exercices-corriges-physique-chimie/"
         "titrage-terminale/) présentent les autres manières de repérer une équivalence, et les [exercices corrigés d’électrochimie et de corrosion]"
         "(/ressources-gratuites/exercices-corriges-chimie-superieur/electrochimie-corrosion/) prolongent l’oxydoréduction vers les piles, les potentiels "
         "d’électrode et la corrosion des métaux, après le bac.")
ok(LIENS in CORPS, "paragraphe des liens : texte des liens")
ok(not re.findall(r"\b(Seconde|2de|Première|1re|Terminale|\de)\b", CORPS.replace(LIENS, "")), "classes citées dans la page")
# ce que les liens annoncent : le réactif limitant, d'autres repérages de l'équivalence, les piles, les potentiels et la corrosion
PAGE_ = lambda s_: (FRONT / "contenu" / "exercices-corriges-physique-chimie" / s_ / "formulaire.md").read_text(encoding="utf-8")     # noqa: E731
TA_, TI_, EC_ = PAGE_("tableau-d-avancement-premiere"), PAGE_("titrage-terminale"), (FRONT / "contenu" / "exercices-corriges-chimie-superieur" / "electrochimie-corrosion" / "formulaire.md").read_text(encoding="utf-8")
ok("réactif limitant" in TA_ and "indicateur coloré" in TI_ and "conductimétrique" in TI_ and "pH-métrique" in TI_
   and "pile" in EC_ and "Nernst" in EC_ and "potentiel" in EC_ and "corrosion" in EC_, "liens : contenu des pages liées")
# couleurs et états des espèces, comme dans les observations : Cu²⁺ bleu, NO incolore, NO₂ roux, Cl₂ jaune-vert, MnO₂ noir, I₂ jaune-brun,
# diiode et amidon bleu-noir, thiosulfate et tétrathionate incolores ; le dichlore est recueilli au fond d'un flacon droit (plus dense que l'air)
for morceau, ou_ in (("colorent la solution en bleu", CO[2]), ("gaz incolore est le monoxyde d’azote", CO[2]), ("dioxyde d’azote, roux", CO[2]),
                     ("un gaz jaune-vert", EN[3]), ("un minerai noir de dioxyde de manganèse", EN[3]), ("la solution devient jaune-brun", EN[4]),
                     ("elle devient bleu-noir", EN[4]), ("sont incolores", EN[4]), ("la solution devient incolore", CO[4])):
    ok(morceau in ou_, f"couleurs des espèces : « {morceau} »")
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
    'argenterie-sur-la-feuille-d-aluminium': ['feuille d’aluminium', 'cuillère en argent\\\\noircie', 'eau très chaude et\\\\bicarbonate de sodium',
                                              'bac en plastique'],
    'demi-equation-du-sulfure-d-argent': ['$\\mathrm{Ag_2S}$', '$\\;+\\;$', '$\\mathrm{2\\,e^-}$', '$\\;=\\;$', '$\\mathrm{2\\,Ag}$', '$\\;+\\;$',
                                          '$\\mathrm{S^{2-}}$', 'oxydant', 'réducteur', 'capte $2$ électrons', 'de chaque côté :',
                                          'argent : $2 = 2$', 'soufre : $1 = 1$', 'charge : $0 - 2 = -2$'],
    'l-aluminium-cede-trois-electrons': ['feuille d’aluminium', '$\\mathrm{Al}$', '$\\mathrm{Al^{3+}}$', 'passe dans l’eau',
                                         '$\\mathrm{3\\,e^-}$, vers la cuillère', '$\\mathrm{Al}$', '$\\;\\longrightarrow\\;$',
                                         '$\\mathrm{Al^{3+}}$', '$\\;+\\;$', '$\\mathrm{3\\,e^-}$', 'oxydation : le réducteur cède $3$ électrons'],
    'six-electrons-de-l-aluminium-vers-l-argent': ['aluminium', 'argent', 'couche noire :\\\\$\\mathrm{Ag_2S}$', '$\\mathrm{6\\,e^-}$',
                                                   '$\\mathrm{Al^{3+}}$', '$\\mathrm{Al^{3+}}$', '$\\mathrm{S^{2-}}$',
                                                   '$\\mathrm{2\\,Al \\longrightarrow 2\\,Al^{3+} + 6\\,e^-}$',
                                                   '$\\mathrm{3\\,Ag_2S + 6\\,e^- \\longrightarrow 6\\,Ag + 3\\,S^{2-}}$', 'oxydation', 'réduction'],
    'masses-d-aluminium-et-d-argent': ['$m(\\mathrm{Ag_2S}) = 12{,}4$ mg', '$n \\approx 5{,}00 \\times 10^{-5}$ mol',
                                       '$\\div\\, M$, avec $M = 247{,}9$ g/mol', '$n(\\mathrm{Al}) \\approx 3{,}33 \\times 10^{-5}$ mol',
                                       '$m(\\mathrm{Al}) \\approx 0{,}90$ mg', '$\\times\\, \\dfrac{2}{3}$', '$\\times\\, 27{,}0$ g/mol',
                                       '$n(\\mathrm{Ag}) = 1{,}00 \\times 10^{-4}$ mol', '$m(\\mathrm{Ag}) \\approx 10{,}8$ mg', '$\\times\\, 2$',
                                       '$\\times\\, 107{,}9$ g/mol', 'aluminium consommé', 'argent reformé'],
    'plaque-de-cuivre-dans-l-eau-forte': ['acide nitrique dilué', 'plaque de cuivre', 'vernis', 'bulles de\\\\gaz incolore',
                                          'le gaz roussit\\\\à l’air'],
    'demi-equation-de-l-ion-nitrate': ['azote :\\\\$1 = 1$', '$\\mathrm{NO_3^-} \\quad\\cdots\\quad \\mathrm{NO}$',
                                       'oxygène :\\\\$+\\,2\\,\\mathrm{H_2O}$ à droite',
                                       '$\\mathrm{NO_3^-} \\quad\\cdots\\quad \\mathrm{NO} + \\textcolor{otGreenDark}{\\mathrm{2\\,H_2O}}$',
                                       'hydrogène :\\\\$+\\,4\\,\\mathrm{H^+}$ à gauche',
                                       '$\\mathrm{NO_3^-} + \\textcolor{otGreenDark}{\\mathrm{4\\,H^+}} \\quad\\cdots\\quad \\mathrm{NO + 2\\,H_2O}$',
                                       'charge :\\\\$+\\,3\\,\\mathrm{e^-}$ à gauche',
                                       '$\\mathrm{NO_3^- + 4\\,H^+} + \\textcolor{otGreenDark}{\\mathrm{3\\,e^-}} = \\mathrm{NO + 2\\,H_2O}$',
                                       'charge : $-1 + 4 - 3 = 0$ à gauche, $0$ à droite'],
    'trois-cuivre-pour-deux-ions-nitrate': ['$\\times\\,3$', '$\\mathrm{3\\,Cu = 3\\,Cu^{2+} + 6\\,e^-}$', '$\\times\\,2$',
                                            '$\\mathrm{2\\,NO_3^- + 8\\,H^+ + 6\\,e^- = 2\\,NO + 4\\,H_2O}$',
                                            '$\\mathrm{3\\,Cu + 2\\,NO_3^- + 8\\,H^+}$',
                                            '$\\quad\\longrightarrow \\mathrm{3\\,Cu^{2+} + 2\\,NO + 4\\,H_2O}$',
                                            '$6$ électrons cédés, $6$ électrons captés', 'charge : $2 \\times (-1) + 8 = +6$ et $3 \\times 2 = +6$'],
    'trait-creuse-dans-la-plaque': ['vernis', 'cuivre', '$\\mathrm{Cu^{2+}}$', '$\\mathrm{Cu^{2+}}$', 'ions $\\mathrm{Cu^{2+}}$ :\\\\solution bleue',
                                    '$\\mathrm{NO}$, incolore', '$\\mathrm{NO_2}$, roux', '$\\mathrm{O_2}$ de l’air',
                                    '$\\mathrm{Cu \\longrightarrow Cu^{2+} + 2\\,e^-}$ : oxydation du cuivre',
                                    '$\\mathrm{NO_3^- + 4\\,H^+ + 3\\,e^- \\longrightarrow NO + 2\\,H_2O}$ : réduction',
                                    '$\\mathrm{2\\,NO + O_2 \\longrightarrow 2\\,NO_2}$ : au contact de l’air'],
    'cuivre-dissous-et-monoxyde-d-azote': ['$V = 4{,}20 \\times 0{,}0150 = 0{,}0630$ cm³', '$m \\approx 0{,}564$ g de cuivre',
                                           '$n(\\mathrm{Cu}) \\approx 8{,}88 \\times 10^{-3}$ mol', '$n(\\mathrm{NO}) = 5{,}92 \\times 10^{-3}$ mol',
                                           '$V_{\\text{gaz}} \\approx 0{,}142$ L de monoxyde d’azote',
                                           '$\\times\\, \\rho$, avec $\\rho = 8{,}96$ g/cm³', '$\\div\\, M$, avec $M = 63{,}5$ g/mol',
                                           '$\\times\\, \\dfrac{2}{3}$ : $2$ $\\mathrm{NO}$ pour $3$ $\\mathrm{Cu}$',
                                           '$\\times\\, V_m$, avec $V_m = 24{,}0$ L/mol'],
    'appareil-de-scheele': ['air chassé', 'gaz formé', 'flacon', 'ballon : poudre noire de\\\\dioxyde de manganèse', 'acide\\\\chlorhydrique',
                            'montage placé sous une hotte'],
    'demi-equation-du-dioxyde-de-manganese': ['manganèse :\\\\$1 = 1$', '$\\mathrm{MnO_2} \\quad\\cdots\\quad \\mathrm{Mn^{2+}}$',
                                              'oxygène :\\\\$+\\,2\\,\\mathrm{H_2O}$ à droite',
                                              '$\\mathrm{MnO_2} \\quad\\cdots\\quad \\mathrm{Mn^{2+}} + \\textcolor{otGreenDark}{\\mathrm{2\\,H_2O}}$',
                                              'hydrogène :\\\\$+\\,4\\,\\mathrm{H^+}$ à gauche',
                                              '$\\mathrm{MnO_2} + \\textcolor{otGreenDark}{\\mathrm{4\\,H^+}} \\quad\\cdots\\quad \\mathrm{Mn^{2+} + 2\\,H_2O}$',
                                              'charge :\\\\$+\\,2\\,\\mathrm{e^-}$ à gauche',
                                              '$\\mathrm{MnO_2 + 4\\,H^+} + \\textcolor{otGreenDark}{\\mathrm{2\\,e^-}} = \\mathrm{Mn^{2+} + 2\\,H_2O}$',
                                              'charge : $4 - 2 = +2$ à gauche, $+2$ à droite'],
    'les-ions-chlorure-cedent-deux-electrons': ['$\\times\\,1$', '$\\mathrm{MnO_2 + 4\\,H^+ + 2\\,e^- = Mn^{2+} + 2\\,H_2O}$', '$\\times\\,1$',
                                                '$\\mathrm{2\\,Cl^- = Cl_2 + 2\\,e^-}$', '$\\mathrm{MnO_2 + 4\\,H^+ + 2\\,Cl^-}$',
                                                '$\\quad\\longrightarrow \\mathrm{Mn^{2+} + Cl_2 + 2\\,H_2O}$',
                                                '$2$ électrons cédés, $2$ captés : rien à multiplier',
                                                'charge : $4 - 2 = +2$ à gauche, $+2$ à droite'],
    'reactif-limitant-de-scheele': ['$0$', '$0{,}02$', '$0{,}04$', '$0{,}06$', '$0{,}08$', '$0{,}10$', '$0{,}12$', '$0{,}14$',
                                    '$n_i \\div$ coefficient (mol)', '$0{,}0300$', '$\\mathrm{MnO_2}$\\\\$\\dfrac{0{,}0300}{1}$', '$0{,}0625$',
                                    '$\\mathrm{H^+}$\\\\$\\dfrac{0{,}250}{4}$', '$0{,}125$', '$\\mathrm{Cl^-}$\\\\$\\dfrac{0{,}250}{2}$',
                                    '$x_{\\max} = 3{,}00 \\times 10^{-2}$ mol'],
    'etat-final-et-volume-de-dichlore': ['$0$', '$0{,}05$', '$0{,}10$', '$0{,}15$', '$0{,}20$', 'état final : $n$ (mol)', '$0$', '$\\mathrm{MnO_2}$',
                                         '$0{,}130$', '$\\mathrm{H^+}$', '$0{,}190$', '$\\mathrm{Cl^-}$', '$0{,}0300$', '$\\mathrm{Mn^{2+}}$',
                                         '$0{,}0300$', '$\\mathrm{Cl_2}$', '$V = 0{,}720$ L'],
    'titrage-du-diiode-libere-par-le-sel': ['étape 1 : sel dissous,\\\\acide, iodure de\\\\potassium en excès',
                                            'étape 2 : titrage, sur\\\\un agitateur magnétique',
                                            'thiosulfate de sodium\\\\$c = 5{,}00 \\times 10^{-3}$ mol/L', 'solution jaune-brun'],
    'demi-equation-de-l-ion-iodate': ['iode :\\\\$2\\,\\mathrm{IO_3^-}$ pour un $\\mathrm{I_2}$',
                                      '$\\mathrm{2\\,IO_3^-} \\quad\\cdots\\quad \\mathrm{I_2}$', 'oxygène :\\\\$+\\,6\\,\\mathrm{H_2O}$ à droite',
                                      '$\\mathrm{2\\,IO_3^-} \\quad\\cdots\\quad \\mathrm{I_2} + \\textcolor{otGreenDark}{\\mathrm{6\\,H_2O}}$',
                                      'hydrogène :\\\\$+\\,12\\,\\mathrm{H^+}$ à gauche',
                                      '$\\mathrm{2\\,IO_3^-} + \\textcolor{otGreenDark}{\\mathrm{12\\,H^+}} \\quad\\cdots\\quad \\mathrm{I_2 + 6\\,H_2O}$',
                                      'charge :\\\\$+\\,10\\,\\mathrm{e^-}$ à gauche',
                                      '$\\mathrm{2\\,IO_3^- + 12\\,H^+} + \\textcolor{otGreenDark}{\\mathrm{10\\,e^-}} = \\mathrm{I_2 + 6\\,H_2O}$',
                                      'charge : $-2 + 12 - 10 = 0$ à gauche, $0$ à droite'],
    'un-ion-iodate-donne-trois-diiodes': ['$\\times\\,1$', '$\\mathrm{2\\,IO_3^- + 12\\,H^+ + 10\\,e^- = I_2 + 6\\,H_2O}$', '$\\times\\,5$',
                                          '$\\mathrm{10\\,I^- = 5\\,I_2 + 10\\,e^-}$',
                                          '$\\mathrm{2\\,IO_3^- + 10\\,I^- + 12\\,H^+ \\longrightarrow 6\\,I_2 + 6\\,H_2O}$', '$\\div\\,2$',
                                          '$\\mathrm{IO_3^- + 5\\,I^- + 6\\,H^+ \\longrightarrow 3\\,I_2 + 3\\,H_2O}$',
                                          'un ion iodate donne $3$ molécules de diiode'],
    'equivalence-reperee-par-l-empois-d-amidon': ['thiosulfate', '$+$ empois\\\\d’amidon', 'goutte\\\\à goutte', 'jaune-brun :\\\\au début',
                                                  'jaune pâle :\\\\diiode restant', 'bleu-noir :\\\\amidon ajouté', 'incolore :\\\\équivalence',
                                                  '$V_E = 13{,}6$ mL'],
    'teneur-en-iode-du-sel': ['$n(\\mathrm{S_2O_3^{2-}}) = 6{,}80 \\times 10^{-5}$ mol', '$n(\\mathrm{I_2}) = 3{,}40 \\times 10^{-5}$ mol',
                              '$n(\\mathrm{IO_3^-}) \\approx 1{,}133 \\times 10^{-5}$ mol', '$m(\\mathrm{I}) \\approx 1{,}438$ mg dans $50{,}0$ g',
                              '$28{,}8$ mg d’iode par kg', '$\\div\\, 2$', '$\\div\\, 3$', '$\\times\\, M(\\mathrm{I})$', '$\\times\\, 20$', '$0$',
                              '$10$', '$20$', '$30$', '$40$', '$50$', 'mg/kg', '$28{,}8$', 'OMS :\\\\$20$ à $40$'],
    'carte-exercices-oxydoreduction': ['Oxydoréduction', 'Exercices corrigés · Première', 'L’argenterie noircie', 'L’eau-forte du graveur',
                                       'Le dichlore de Scheele', 'Type bac : l’iode du sel de table', '$\\mathrm{Red}$', '$\\mathrm{Ox}$',
                                       '$\\mathrm{e^-}$'],
}
TEXTES = {
    'argenterie-sur-la-feuille-d-aluminium': ['feuille d’aluminium', 'cuillère en argent\\\\noircie', 'eau très chaude et\\\\bicarbonate de sodium',
                                              'bac en plastique'],
    'demi-equation-du-sulfure-d-argent': ['$\\mathrm{Ag_2S}$', '$\\;+\\;$', '$\\mathrm{2\\,e^-}$', '$\\;=\\;$', '$\\mathrm{2\\,Ag}$', '$\\;+\\;$',
                                          '$\\mathrm{S^{2-}}$', 'oxydant', 'réducteur', 'capte $2$ électrons', 'de chaque côté :',
                                          'argent : $2 = 2$', 'soufre : $1 = 1$', 'charge : $0 - 2 = -2$'],
    'l-aluminium-cede-trois-electrons': ['feuille d’aluminium', '$\\mathrm{Al}$', '$\\mathrm{Al^{3+}}$', 'passe dans l’eau',
                                         '$\\mathrm{3\\,e^-}$, vers la cuillère', '$\\mathrm{Al}$', '$\\;\\longrightarrow\\;$',
                                         '$\\mathrm{Al^{3+}}$', '$\\;+\\;$', '$\\mathrm{3\\,e^-}$', 'oxydation : le réducteur cède $3$ électrons'],
    'six-electrons-de-l-aluminium-vers-l-argent': ['aluminium', 'argent', 'couche noire :\\\\$\\mathrm{Ag_2S}$', '$\\mathrm{6\\,e^-}$',
                                                   '$\\mathrm{Al^{3+}}$', '$\\mathrm{Al^{3+}}$', '$\\mathrm{S^{2-}}$',
                                                   '$\\mathrm{2\\,Al \\longrightarrow 2\\,Al^{3+} + 6\\,e^-}$',
                                                   '$\\mathrm{3\\,Ag_2S + 6\\,e^- \\longrightarrow 6\\,Ag + 3\\,S^{2-}}$', 'oxydation', 'réduction'],
    'masses-d-aluminium-et-d-argent': ['$m(\\mathrm{Ag_2S}) = 12{,}4$ mg', '$n \\approx 5{,}00 \\times 10^{-5}$ mol',
                                       '$\\div\\, M$, avec $M = 247{,}9$ g/mol', '$n(\\mathrm{Al}) \\approx 3{,}33 \\times 10^{-5}$ mol',
                                       '$m(\\mathrm{Al}) \\approx 0{,}90$ mg', '$\\times\\, \\dfrac{2}{3}$', '$\\times\\, 27{,}0$ g/mol',
                                       '$n(\\mathrm{Ag}) = 1{,}00 \\times 10^{-4}$ mol', '$m(\\mathrm{Ag}) \\approx 10{,}8$ mg', '$\\times\\, 2$',
                                       '$\\times\\, 107{,}9$ g/mol', 'aluminium consommé', 'argent reformé'],
    'plaque-de-cuivre-dans-l-eau-forte': ['acide nitrique dilué', 'plaque de cuivre', 'vernis', 'bulles de\\\\gaz incolore',
                                          'le gaz roussit\\\\à l’air'],
    'demi-equation-de-l-ion-nitrate': ['azote :\\\\$1 = 1$', '$\\mathrm{NO_3^-} \\quad\\cdots\\quad \\mathrm{NO}$',
                                       'oxygène :\\\\$+\\,2\\,\\mathrm{H_2O}$ à droite',
                                       '$\\mathrm{NO_3^-} \\quad\\cdots\\quad \\mathrm{NO} + \\textcolor{otGreenDark}{\\mathrm{2\\,H_2O}}$',
                                       'hydrogène :\\\\$+\\,4\\,\\mathrm{H^+}$ à gauche',
                                       '$\\mathrm{NO_3^-} + \\textcolor{otGreenDark}{\\mathrm{4\\,H^+}} \\quad\\cdots\\quad \\mathrm{NO + 2\\,H_2O}$',
                                       'charge :\\\\$+\\,3\\,\\mathrm{e^-}$ à gauche',
                                       '$\\mathrm{NO_3^- + 4\\,H^+} + \\textcolor{otGreenDark}{\\mathrm{3\\,e^-}} = \\mathrm{NO + 2\\,H_2O}$',
                                       'charge : $-1 + 4 - 3 = 0$ à gauche, $0$ à droite'],
    'trois-cuivre-pour-deux-ions-nitrate': ['$\\times\\,3$', '$\\mathrm{3\\,Cu = 3\\,Cu^{2+} + 6\\,e^-}$', '$\\times\\,2$',
                                            '$\\mathrm{2\\,NO_3^- + 8\\,H^+ + 6\\,e^- = 2\\,NO + 4\\,H_2O}$',
                                            '$\\mathrm{3\\,Cu + 2\\,NO_3^- + 8\\,H^+}$',
                                            '$\\quad\\longrightarrow \\mathrm{3\\,Cu^{2+} + 2\\,NO + 4\\,H_2O}$',
                                            '$6$ électrons cédés, $6$ électrons captés', 'charge : $2 \\times (-1) + 8 = +6$ et $3 \\times 2 = +6$'],
    'trait-creuse-dans-la-plaque': ['vernis', 'cuivre', '$\\mathrm{Cu^{2+}}$', '$\\mathrm{Cu^{2+}}$', 'ions $\\mathrm{Cu^{2+}}$ :\\\\solution bleue',
                                    '$\\mathrm{NO}$, incolore', '$\\mathrm{NO_2}$, roux', '$\\mathrm{O_2}$ de l’air',
                                    '$\\mathrm{Cu \\longrightarrow Cu^{2+} + 2\\,e^-}$ : oxydation du cuivre',
                                    '$\\mathrm{NO_3^- + 4\\,H^+ + 3\\,e^- \\longrightarrow NO + 2\\,H_2O}$ : réduction',
                                    '$\\mathrm{2\\,NO + O_2 \\longrightarrow 2\\,NO_2}$ : au contact de l’air'],
    'cuivre-dissous-et-monoxyde-d-azote': ['$V = 4{,}20 \\times 0{,}0150 = 0{,}0630$ cm³', '$m \\approx 0{,}564$ g de cuivre',
                                           '$n(\\mathrm{Cu}) \\approx 8{,}88 \\times 10^{-3}$ mol', '$n(\\mathrm{NO}) = 5{,}92 \\times 10^{-3}$ mol',
                                           '$V_{\\text{gaz}} \\approx 0{,}142$ L de monoxyde d’azote',
                                           '$\\times\\, \\rho$, avec $\\rho = 8{,}96$ g/cm³', '$\\div\\, M$, avec $M = 63{,}5$ g/mol',
                                           '$\\times\\, \\dfrac{2}{3}$ : $2$ $\\mathrm{NO}$ pour $3$ $\\mathrm{Cu}$',
                                           '$\\times\\, V_m$, avec $V_m = 24{,}0$ L/mol'],
    'appareil-de-scheele': ['air chassé', 'gaz formé', 'flacon', 'ballon : poudre noire de\\\\dioxyde de manganèse', 'acide\\\\chlorhydrique',
                            'montage placé sous une hotte'],
    'demi-equation-du-dioxyde-de-manganese': ['manganèse :\\\\$1 = 1$', '$\\mathrm{MnO_2} \\quad\\cdots\\quad \\mathrm{Mn^{2+}}$',
                                              'oxygène :\\\\$+\\,2\\,\\mathrm{H_2O}$ à droite',
                                              '$\\mathrm{MnO_2} \\quad\\cdots\\quad \\mathrm{Mn^{2+}} + \\textcolor{otGreenDark}{\\mathrm{2\\,H_2O}}$',
                                              'hydrogène :\\\\$+\\,4\\,\\mathrm{H^+}$ à gauche',
                                              '$\\mathrm{MnO_2} + \\textcolor{otGreenDark}{\\mathrm{4\\,H^+}} \\quad\\cdots\\quad \\mathrm{Mn^{2+} + 2\\,H_2O}$',
                                              'charge :\\\\$+\\,2\\,\\mathrm{e^-}$ à gauche',
                                              '$\\mathrm{MnO_2 + 4\\,H^+} + \\textcolor{otGreenDark}{\\mathrm{2\\,e^-}} = \\mathrm{Mn^{2+} + 2\\,H_2O}$',
                                              'charge : $4 - 2 = +2$ à gauche, $+2$ à droite'],
    'les-ions-chlorure-cedent-deux-electrons': ['$\\times\\,1$', '$\\mathrm{MnO_2 + 4\\,H^+ + 2\\,e^- = Mn^{2+} + 2\\,H_2O}$', '$\\times\\,1$',
                                                '$\\mathrm{2\\,Cl^- = Cl_2 + 2\\,e^-}$', '$\\mathrm{MnO_2 + 4\\,H^+ + 2\\,Cl^-}$',
                                                '$\\quad\\longrightarrow \\mathrm{Mn^{2+} + Cl_2 + 2\\,H_2O}$',
                                                '$2$ électrons cédés, $2$ captés : rien à multiplier',
                                                'charge : $4 - 2 = +2$ à gauche, $+2$ à droite'],
    'reactif-limitant-de-scheele': ['$0$', '$0{,}02$', '$0{,}04$', '$0{,}06$', '$0{,}08$', '$0{,}10$', '$0{,}12$', '$0{,}14$',
                                    '$n_i \\div$ coefficient (mol)', '$0{,}0300$', '$\\mathrm{MnO_2}$\\\\$\\dfrac{0{,}0300}{1}$', '$0{,}0625$',
                                    '$\\mathrm{H^+}$\\\\$\\dfrac{0{,}250}{4}$', '$0{,}125$', '$\\mathrm{Cl^-}$\\\\$\\dfrac{0{,}250}{2}$',
                                    '$x_{\\max} = 3{,}00 \\times 10^{-2}$ mol'],
    'etat-final-et-volume-de-dichlore': ['$0$', '$0{,}05$', '$0{,}10$', '$0{,}15$', '$0{,}20$', 'état final : $n$ (mol)', '$0$', '$\\mathrm{MnO_2}$',
                                         '$0{,}130$', '$\\mathrm{H^+}$', '$0{,}190$', '$\\mathrm{Cl^-}$', '$0{,}0300$', '$\\mathrm{Mn^{2+}}$',
                                         '$0{,}0300$', '$\\mathrm{Cl_2}$', '$V = 0{,}720$ L'],
    'titrage-du-diiode-libere-par-le-sel': ['étape 1 : sel dissous,\\\\acide, iodure de\\\\potassium en excès',
                                            'étape 2 : titrage, sur\\\\un agitateur magnétique',
                                            'thiosulfate de sodium\\\\$c = 5{,}00 \\times 10^{-3}$ mol/L', 'solution jaune-brun'],
    'demi-equation-de-l-ion-iodate': ['iode :\\\\$2\\,\\mathrm{IO_3^-}$ pour un $\\mathrm{I_2}$',
                                      '$\\mathrm{2\\,IO_3^-} \\quad\\cdots\\quad \\mathrm{I_2}$', 'oxygène :\\\\$+\\,6\\,\\mathrm{H_2O}$ à droite',
                                      '$\\mathrm{2\\,IO_3^-} \\quad\\cdots\\quad \\mathrm{I_2} + \\textcolor{otGreenDark}{\\mathrm{6\\,H_2O}}$',
                                      'hydrogène :\\\\$+\\,12\\,\\mathrm{H^+}$ à gauche',
                                      '$\\mathrm{2\\,IO_3^-} + \\textcolor{otGreenDark}{\\mathrm{12\\,H^+}} \\quad\\cdots\\quad \\mathrm{I_2 + 6\\,H_2O}$',
                                      'charge :\\\\$+\\,10\\,\\mathrm{e^-}$ à gauche',
                                      '$\\mathrm{2\\,IO_3^- + 12\\,H^+} + \\textcolor{otGreenDark}{\\mathrm{10\\,e^-}} = \\mathrm{I_2 + 6\\,H_2O}$',
                                      'charge : $-2 + 12 - 10 = 0$ à gauche, $0$ à droite'],
    'un-ion-iodate-donne-trois-diiodes': ['$\\times\\,1$', '$\\mathrm{2\\,IO_3^- + 12\\,H^+ + 10\\,e^- = I_2 + 6\\,H_2O}$', '$\\times\\,5$',
                                          '$\\mathrm{10\\,I^- = 5\\,I_2 + 10\\,e^-}$',
                                          '$\\mathrm{2\\,IO_3^- + 10\\,I^- + 12\\,H^+ \\longrightarrow 6\\,I_2 + 6\\,H_2O}$', '$\\div\\,2$',
                                          '$\\mathrm{IO_3^- + 5\\,I^- + 6\\,H^+ \\longrightarrow 3\\,I_2 + 3\\,H_2O}$',
                                          'un ion iodate donne $3$ molécules de diiode'],
    'equivalence-reperee-par-l-empois-d-amidon': ['thiosulfate', '$+$ empois\\\\d’amidon', 'goutte\\\\à goutte', 'jaune-brun :\\\\au début',
                                                  'jaune pâle :\\\\diiode restant', 'bleu-noir :\\\\amidon ajouté', 'incolore :\\\\équivalence',
                                                  '$V_E = 13{,}6$ mL'],
    'teneur-en-iode-du-sel': ['$n(\\mathrm{S_2O_3^{2-}}) = 6{,}80 \\times 10^{-5}$ mol', '$n(\\mathrm{I_2}) = 3{,}40 \\times 10^{-5}$ mol',
                              '$n(\\mathrm{IO_3^-}) \\approx 1{,}133 \\times 10^{-5}$ mol', '$m(\\mathrm{I}) \\approx 1{,}438$ mg dans $50{,}0$ g',
                              '$28{,}8$ mg d’iode par kg', '$\\div\\, 2$', '$\\div\\, 3$', '$\\times\\, M(\\mathrm{I})$', '$\\times\\, 20$', '$0$',
                              '$10$', '$20$', '$30$', '$40$', '$50$', 'mg/kg', '$28{,}8$', 'OMS :\\\\$20$ à $40$'],
    'carte-exercices-oxydoreduction': ['Oxydoréduction', 'Exercices corrigés · Première', 'L’argenterie noircie', 'L’eau-forte du graveur',
                                       'Le dichlore de Scheele', 'Type bac : l’iode du sel de table', '$\\mathrm{Red}$', '$\\mathrm{Ox}$',
                                       '$\\mathrm{e^-}$'],
}
ok(list(TEXTES) == noms_fig, "figures : liste ou ordre ≠ TEXTES")
for nom, attendus in TEXTES.items():
    ok(textes(code.get(nom, "")) == attendus, f"{nom} : textes du schéma ≠ attendus ({textes(code.get(nom, ''))[:4]}…)")
T_ = TEXTES
CODE = [code.get(n_, "") for n_ in noms_fig] + [""] * (21 - len(noms_fig))
NOM = noms_fig + [""] * (21 - len(noms_fig))
ok(len(noms_fig) == 21, "21 figures")
VERT, GRIS = "otGreenDark", "otMuted"                                     # couleurs des réponses et des repères


def dans_texte(i, morceau):
    ok(morceau in T_.get(NOM[i], []), f"{NOM[i]} : texte « {morceau} » absent ou faux")


EAU_, f2 = FIG.EAU, FIG.f2
R3_ = lambda *v: tuple(round(float(x_), 3) for x_ in v)                     # noqa: E731


def memes(a, b, tol=0.0011):
    """Mêmes listes de points ou de segments, au millième près (coordonnées arrondies par figures.py)."""
    a, b = sorted(a), sorted(b)
    return len(a) == len(b) and all(len(p_) == len(q_) and all(proche(x, y, tol) for x, y in zip(p_, q_)) for p_, q_ in zip(a, b))


def vertical(s_):
    return proche(s_[1], s_[3])


def horizontal(s_):
    return proche(s_[2], s_[4])


def barres(c_, coul):
    return sorted((r_[1], r_[2], r_[3], r_[4]) for r_ in pleins(c_, coul))


def chaine_ok(c_, coul, n, quoi):
    """Calcul en chaîne : n boîtes alignées de haut en bas, une flèche verte vers le bas entre deux boîtes."""
    bx = sorted([r_ for r_ in rectangles(c_) if r_[0] == f"{coul}, line width=0.9pt, fill={coul}!8, rounded corners=4pt"], key=lambda r_: -r_[2])
    fl = sorted([s_ for s_ in segments(c_) if s_[0].startswith("otGreenDark, line width=1.0pt, -{Stealth")], key=lambda s_: -s_[2])
    ok(len(bx) == n and len(fl) == n - 1, f"{quoi} : {len(bx)} boîtes, {len(fl)} flèches")
    for i_, s_ in enumerate(fl[:len(bx) - 1]):
        a_, b_ = bx[i_], bx[i_ + 1]
        ok(proche(s_[1], s_[3]) and a_[1] < s_[1] < a_[3] and proche(s_[2], a_[2] - 0.06) and proche(s_[4], b_[4] + 0.06) and s_[4] < s_[2],
           f"{quoi} : flèche {i_ + 1} de la boîte {i_ + 1} vers la boîte {i_ + 2}")
    ok(all(proche(r_[1], bx[0][1]) and proche(r_[3], bx[0][3]) for r_ in bx), f"{quoi} : boîtes alignées")
    return bx


# --- équations dessinées : les termes écrits nœud par nœud (rangée, somme sur deux lignes) sont réunis, puis relus comme ceux de la page
OPS_D = re.compile(r"(?:\\;|\\quad|\s)*(?:\+|=|\\longrightarrow)")
OPS_F = re.compile(r"(?:\+|=|\\longrightarrow)(?:\\;|\\quad|\s)*$")


def formules_figure(c_):
    res, cur = [], None
    for t_ in textes(c_):
        m = re.fullmatch(r"\$([^$]*)\$", t_)
        if not m:
            if cur is not None:
                res.append(cur)
                cur = None
            res += lignes_maths(t_)
            continue
        if cur is not None and (OPS_D.match(m.group(1)) or OPS_F.search(cur)):
            cur += " " + m.group(1)
        else:
            if cur is not None:
                res.append(cur)
            cur = m.group(1)
    if cur is not None:
        res.append(cur)
    return res


def equations_figure(i):
    return [p_ for p_ in (plat_chimie(f_) for f_ in formules_figure(CODE[i])) if p_ and re.search(r" (?:=|→) ", f" {p_} ")]


E1_OX6, E1_RED6, E2_RED, E3_OX2 = "2 Al → 2 Al^{3+} + 6 e^-", "3 Ag_2S + 6 e^- → 6 Ag + 3 S^{2-}", "NO_3^- + 4 H^+ + 3 e^- → NO + 2 H_2O", "2 Cl^- = Cl_2 + 2 e^-"
EQ_FIG = {1: [E1_AG], 2: [E1_OX], 3: [E1_OX6, E1_RED6], 6: [E2_NO3], 7: [E2_MCU, E2_MNO3, E2_], 8: [E2_OX, E2_RED, E2_NO2], 11: [E3_MN],
          12: [E3_MN, E3_OX2, E3_], 16: [E4_IO3], 17: [E4_IO3, E4_MI, E4_X2, E4_]}
for i in range(21):
    lues = equations_figure(i)
    ok(lues == EQ_FIG.get(i, []), f"{NOM[i]} : équations dessinées {lues} ≠ {EQ_FIG.get(i, [])}")
    for p_ in lues:
        ok(equilibree(eq(p_)), f"{NOM[i]} : équation non équilibrée {p_}")
ok(meme(eq(E1_OX6), fois(K1AL, inverse(EAL))) and meme(eq(E1_RED6), fois(K1AG, EAG)) and meme(eq(E2_RED), ENO3) and meme(eq(E3_OX2), inverse(ECL)),
   "schémas : demi-équations multipliées ou lues dans le sens de la transformation")
ok(eq(E1_OX6)[2]["e^-"] > 0 and eq(E1_RED6)[1]["e^-"] > 0 and eq(E2_OX)[2]["e^-"] > 0 and eq(E2_RED)[1]["e^-"] > 0,
   "schémas : électrons cédés à droite (oxydation), captés à gauche (réduction)")
# les étiquettes « oxydation » et « réduction » suivent la bonne équation
ok(re.search(r"a1\.base east\) \{oxydation\};", CODE[3]) and re.search(r"a2\.base east\) \{réduction\};", CODE[3])
   and "(a1) at (0.150,3.950) {$\\mathrm{2\\,Al \\longrightarrow" in CODE[3] and "(a2) at (0.150,4.500) {$\\mathrm{3\\,Ag_2S" in CODE[3],
   "Ex1 Q3 : oxydation de l’aluminium, réduction du sulfure d’argent")
# Ex1 Q1 : « oxydant » sous Ag₂S, « réducteur » sous Ag ; la flèche des électrons va du terme e⁻ vers l'oxydant
ok(re.search(r"\(a\) at \([\d.]+,[\d.]+\) \{\$\\mathrm\{Ag_2S\}\$\};", CODE[1]) and "(b) at (eg.base east) {$\\mathrm{2\\,Ag}$};" in CODE[1]
   and "(e) at (p1.base east) {$\\mathrm{2\\,e^-}$};" in CODE[1] and "at ([yshift=-0.08cm]a.south) {oxydant};" in CODE[1]
   and "at ([yshift=-0.08cm]b.south) {réducteur};" in CODE[1]
   and re.search(r"\\draw\[otGreenDark, line width=0\.9pt, -\{Stealth[^\n]*\] \(\[yshift=0\.05cm\]e\.north\) to\[bend right=50\] \(\[yshift=0\.05cm\]a\.north\);", CODE[1]),
   "Ex1 Q1 : oxydant sous Ag₂S, réducteur sous Ag ; les électrons vont vers l’oxydant")
for morceau in ("$\\mathrm{Cu \\longrightarrow Cu^{2+} + 2\\,e^-}$ : oxydation du cuivre", "$\\mathrm{NO_3^- + 4\\,H^+ + 3\\,e^- \\longrightarrow NO + 2\\,H_2O}$ : réduction",
                "$\\mathrm{2\\,NO + O_2 \\longrightarrow 2\\,NO_2}$ : au contact de l’air"):
    dans_texte(8, morceau)

# --- textes des schémas recalculés
EAG_G, EAG_D = bilan_(EAG[1]), bilan_(EAG[2])
for i, m_ in ((0, "feuille d’aluminium"), (0, "cuillère en argent\\\\noircie"), (0, "eau très chaude et\\\\bicarbonate de sodium"), (0, "bac en plastique"),
              (1, "oxydant"), (1, "réducteur"), (1, f"capte ${electrons(EAG)}$ électrons"), (1, f"argent : ${EAG_G[0]['Ag']} = {EAG_D[0]['Ag']}$"),
              (1, f"soufre : ${EAG_G[0]['S']} = {EAG_D[0]['S']}$"), (1, f"charge : $0 - {electrons(EAG)} = {EAG_D[1]}$"),
              (2, f"$\\mathrm{{{electrons(EAL)}\\,e^-}}$, vers la cuillère"), (2, f"oxydation : le réducteur cède ${electrons(EAL)}$ électrons"),
              (2, "passe dans l’eau"), (3, f"$\\mathrm{{{PPCM1}\\,e^-}}$"), (3, "couche noire :\\\\$\\mathrm{Ag_2S}$"),
              (4, f"$m(\\mathrm{{Ag_2S}}) = {fr(M1, 1)}$ mg"), (4, f"$n \\approx {sci(N1, 2)}$ mol"), (4, f"$\\div\\, M$, avec $M = {fr(MAG2S, 1)}$ g/mol"),
              (4, f"$n(\\mathrm{{Al}}) \\approx {sci(NAL1, 2)}$ mol"), (4, f"$m(\\mathrm{{Al}}) \\approx {fr(MAL1 * 1000, 2)}$ mg"),
              (4, f"$\\times\\, \\dfrac{{{K1AL}}}{{{K1AG}}}$"), (4, f"$\\times\\, {fr(MAL, 1)}$ g/mol"), (4, f"$n(\\mathrm{{Ag}}) = {sci(NAG1, 2)}$ mol"),
              (4, f"$m(\\mathrm{{Ag}}) \\approx {fr(MAG1 * 1000, 1)}$ mg"), (4, f"$\\times\\, {AT_AG}$"), (4, f"$\\times\\, {fr(MAG, 1)}$ g/mol"),
              (4, "aluminium consommé"), (4, "argent reformé"),
              (5, "acide nitrique dilué"), (5, "plaque de cuivre"), (5, "vernis"), (5, "bulles de\\\\gaz incolore"), (5, "le gaz roussit\\\\à l’air"),
              (7, f"$\\times\\,{K2CU}$"), (7, f"$\\times\\,{K2NO3}$"), (7, f"${PPCM2}$ électrons cédés, ${PPCM2}$ électrons captés"),
              (7, f"charge : ${K2NO3} \\times (-1) + {eq(E2_)[1]['H^+']} = +{G2[1]}$ et ${K2CU} \\times {electrons(ECU)} = +{D2[1]}$"),
              (8, "ions $\\mathrm{Cu^{2+}}$ :\\\\solution bleue"), (8, "$\\mathrm{NO}$, incolore"), (8, "$\\mathrm{NO_2}$, roux"), (8, "$\\mathrm{O_2}$ de l’air"),
              (9, f"$V = {fr(S2, 2)} \\times {fr(P2CM, 4)} = {fr(VOL2, 4)}$ cm³"), (9, f"$m \\approx {fr(MAS2, 3)}$ g de cuivre"),
              (9, f"$n(\\mathrm{{Cu}}) \\approx {sci(N2, 2)}$ mol"), (9, f"$n(\\mathrm{{NO}}) = {sci(NNO, 2)}$ mol"),
              (9, f"$V_{{\\text{{gaz}}}} \\approx {fr(VNO, 3)}$ L de monoxyde d’azote"), (9, f"$\\times\\, \\rho$, avec $\\rho = {fr(RHO, 2)}$ g/cm³"),
              (9, f"$\\div\\, M$, avec $M = {fr(MCU, 1)}$ g/mol"), (9, f"$\\times\\, \\dfrac{{{C_NO}}}{{{C_CU}}}$ : ${C_NO}$ $\\mathrm{{NO}}$ pour ${C_CU}$ $\\mathrm{{Cu}}$"),
              (9, f"$\\times\\, V_m$, avec $V_m = {fr(VM_, 1)}$ L/mol"),
              (10, "air chassé"), (10, "gaz formé"), (10, "flacon"), (10, "ballon : poudre noire de\\\\dioxyde de manganèse"), (10, "acide\\\\chlorhydrique"),
              (10, "montage placé sous une hotte"),
              (12, "$\\times\\,1$"), (12, f"${electrons(ECL)}$ électrons cédés, ${electrons(EMN)}$ captés : rien à multiplier"),
              (12, f"charge : ${H31} - {electrons(EMN)} = +{CH_MN}$ à gauche, $+{CH_MN}$ à droite"),
              (13, "$n_i \\div$ coefficient (mol)"), (13, f"$x_{{\\max}} = {sci(X3, 2)}$ mol"), (13, f"${fr(Q3[0], 4)}$"), (13, f"${fr(Q3[1], 4)}$"),
              (13, f"${fr(Q3[2], 3)}$"), (13, f"$\\mathrm{{MnO_2}}$\\\\$\\dfrac{{{fr(X3, 4)}}}{{{A_MN}}}$"),
              (13, f"$\\mathrm{{H^+}}$\\\\$\\dfrac{{{fr(NH3, 3)}}}{{{A_H}}}$"), (13, f"$\\mathrm{{Cl^-}}$\\\\$\\dfrac{{{fr(NH3, 3)}}}{{{A_CL}}}$"),
              (14, "état final : $n$ (mol)"), (14, f"${fr(FIN3[1], 3)}$"), (14, f"${fr(FIN3[2], 3)}$"), (14, f"${fr(FIN3[3], 4)}$"), (14, f"$V = {fr(VCL2, 3)}$ L"),
              (15, f"thiosulfate de sodium\\\\$c = {sci(C4, 2)}$ mol/L"), (15, "solution jaune-brun"),
              (15, "étape 1 : sel dissous,\\\\acide, iodure de\\\\potassium en excès"), (15, "étape 2 : titrage, sur\\\\un agitateur magnétique"),
              (17, "$\\times\\,1$"), (17, f"$\\times\\,{K4}$"), (17, f"$\\div\\,{pgcd_(eq(E4_X2))}$"), (17, f"un ion iodate donne ${C_I2_4}$ molécules de diiode"),
              (18, "thiosulfate"), (18, "$+$ empois\\\\d’amidon"), (18, "goutte\\\\à goutte"), (18, f"$V_E = {fr(VE4, 1)}$ mL"),
              (19, f"$n(\\mathrm{{S_2O_3^{{2-}}}}) = {sci(NS, 2)}$ mol"), (19, f"$n(\\mathrm{{I_2}}) = {sci(NI2, 2)}$ mol"),
              (19, f"$n(\\mathrm{{IO_3^-}}) \\approx {sci(NIO3, 3)}$ mol"), (19, f"$m(\\mathrm{{I}}) \\approx {fr(MI4MG, 3)}$ mg dans ${fr(SEL, 1)}$ g"),
              (19, f"${fr(TEN, 1)}$ mg d’iode par kg"), (19, f"$\\div\\, {C_S}$"), (19, f"$\\div\\, {C_I2_4}$"), (19, "$\\times\\, M(\\mathrm{I})$"),
              (19, f"$\\times\\, {fr(FACT)}$"), (19, f"${fr(TEN, 1)}$"), (19, f"OMS :\\\\${OMS[0]}$ à ${OMS[1]}$"), (19, "mg/kg")):
    dans_texte(i, m_)
ok(T_.get(NOM[12], []).count("$\\times\\,1$") == 2 and electrons(EMN) == electrons(ECL), "Ex3 Q2 : les deux demi-équations multipliées par 1")
ok(T_.get(NOM[14], []).count(f"${fr(X3, 4)}$") == 2, "Ex3 Q4 : autant de Mn²⁺ que de Cl₂")


# construction d'une demi-équation en milieu acide : l'élément, puis H₂O, puis H⁺, puis les électrons (l'ajout de chaque étape en vert)
def etapes_ok(i, e_, element, quoi):
    eqs = [t_ for t_ in T_.get(NOM[i], []) if t_.startswith("$\\mathrm{")]
    ajouts = [re.findall(r"\\textcolor\{otGreenDark\}\{\\mathrm\{([^{}]*(?:\{[^{}]*\})?[^{}]*)\}\}", t_) for t_ in eqs]
    h2o, h, e = e_[2]["H_2O"], e_[1]["H^+"], electrons(e_)
    ok(len(eqs) == 4 and ajouts == [[], [f"{h2o}\\,H_2O"], [f"{h}\\,H^+"], [f"{e}\\,e^-"]], f"{quoi} : ajouts des étapes {ajouts}")
    ok(all("\\cdots" in t_ for t_ in eqs[:3]) and "\\cdots" not in eqs[3] and plat_chimie(eqs[3][1:-1]) is not None
       and equilibree(eq(plat_chimie(eqs[3][1:-1]))), f"{quoi} : seule la dernière ligne est une demi-équation, équilibrée")
    for m_ in (f"oxygène :\\\\$+\\,{h2o}\\,\\mathrm{{H_2O}}$ à droite", f"hydrogène :\\\\$+\\,{h}\\,\\mathrm{{H^+}}$ à gauche",
               f"charge :\\\\$+\\,{e}\\,\\mathrm{{e^-}}$ à gauche", element):
        dans_texte(i, m_)
    ok(f"draw={VERT}" in CODE[i] and len(fleches(CODE[i], GRIS)) == 3, f"{quoi} : demi-équation finale encadrée, trois flèches")
    G_e, D_e = bilan_(e_[1] - Counter({"e^-": e})), bilan_(e_[2])
    return G_e, D_e


G6, D6 = etapes_ok(6, ENO3, "azote :\\\\$1 = 1$", "Ex2 Q1")
dans_texte(6, f"charge : $-1 + {ENO3[1]['H^+']} - {electrons(ENO3)} = 0$ à gauche, ${D6[1]}$ à droite")
ok(G6[1] - electrons(ENO3) == D6[1] == 0 and G6[0]["N"] == D6[0]["N"] == 1, "Ex2 Q1 : charge et azote")
G11, D11 = etapes_ok(11, EMN, "manganèse :\\\\$1 = 1$", "Ex3 Q1")
dans_texte(11, f"charge : ${G11[1]} - {electrons(EMN)} = +{CH_MN}$ à gauche, $+{D11[1]}$ à droite")
G16, D16 = etapes_ok(16, EIO3, f"iode :\\\\${C_IO3}\\,\\mathrm{{IO_3^-}}$ pour un $\\mathrm{{I_2}}$", "Ex4 Q1")
dans_texte(16, f"charge : $-{C_IO3} + {EIO3[1]['H^+']} - {electrons(EIO3)} = 0$ à gauche, ${D16[1]}$ à droite")
ok(G16[1] - electrons(EIO3) == D16[1] == 0, "Ex4 Q1 : charge nulle de chaque côté")


# bilans des électrons : chaque facteur sur la ligne de sa demi-équation, la somme sous le trait, en vert
def ligne_de(i, texte):
    return [n_[2] for n_ in noeuds(CODE[i]) if n_[3] == texte]


for i, paires in ((7, ((f"$\\times\\,{K2CU}$", "$\\mathrm{3\\,Cu = 3\\,Cu^{2+} + 6\\,e^-}$"), (f"$\\times\\,{K2NO3}$", "$\\mathrm{2\\,NO_3^- + 8\\,H^+ + 6\\,e^- = 2\\,NO + 4\\,H_2O}$"))),
                  (12, (("$\\times\\,1$", "$\\mathrm{MnO_2 + 4\\,H^+ + 2\\,e^- = Mn^{2+} + 2\\,H_2O}$"), ("$\\times\\,1$", "$\\mathrm{2\\,Cl^- = Cl_2 + 2\\,e^-}$"))),
                  (17, (("$\\times\\,1$", "$\\mathrm{2\\,IO_3^- + 12\\,H^+ + 10\\,e^- = I_2 + 6\\,H_2O}$"), (f"$\\times\\,{K4}$", "$\\mathrm{10\\,I^- = 5\\,I_2 + 10\\,e^-}$")))):
    for fac_, eq_ in paires:
        ok(any(proche(a_, b_) for a_ in ligne_de(i, fac_) for b_ in ligne_de(i, eq_)), f"{NOM[i]} : facteur {fac_} sur la ligne de sa demi-équation")
    regle = [s_ for s_ in segments(CODE[i]) if s_[0] == "otInk!70, line width=0.8pt" and horizontal(s_)]
    somme_ = [n_ for n_ in noeuds(CODE[i]) if f"text={VERT}" in n_[0] and n_[3].startswith(("$\\mathrm", "$\\quad\\longrightarrow"))]
    ok(len(regle) == 1 and somme_ and all(n_[2] < regle[0][2] < min(ligne_de(i, paires[-1][1])) for n_ in somme_), f"{NOM[i]} : somme sous le trait, en vert")
ok(re.search(r"draw=otGreenDark[^\]]*\] at \(0\.68,(-?[\d.]+)\) \{\$\\mathrm\{IO_3\^- \+ 5\\,I\^- \+ 6\\,H\^\+ \\longrightarrow 3\\,I_2 \+ 3\\,H_2O\}\$\};", CODE[17])
   is not None, "Ex4 Q2 : équation simplifiée encadrée")


# --- Ex1, énoncé : la feuille tapisse le fond du bac ; la cuillère y repose par le fond du cuilleron et le bout du manche, sous l'eau
def coords(chemin):
    return [(float(a), float(b)) for a, b in re.findall(PT, chemin)]


B1 = FIG.BAC1
CUIL = re.search(r"\\draw\[otInk!70, line width=0\.7pt, fill=cArgent\] (.*?) -- cycle;", CODE[0])
P_C = coords(CUIL.group(1)) if CUIL else []
yf = B1["feuille"][1]
ok(len(P_C) == 16 and proche(min(y for _, y in P_C), yf) and R3_(B1["contact"], yf) in [R3_(*p_) for p_ in P_C] and (round(B1["contact"] + FIG.MANCHE, 3), yf) in [R3_(*p_) for p_ in P_C],
   "Ex1 : la cuillère touche la feuille par le fond du cuilleron et par le bout du manche")
ok(P_C and 0.06 < min(x for x, _ in P_C) and max(x for x, _ in P_C) < B1["l"] - 0.06 and max(y for _, y in P_C) < B1["eau"],
   "Ex1 : cuillère posée sur la feuille, entièrement sous l’eau")
ok(memes(barres(CODE[0], "cAlu"), [(0.06, B1["feuille"][0], B1["l"] - 0.06, yf)]) and B1["feuille"][0] < 0.06, "Ex1 : la feuille tapisse le fond du bac")
ok(memes(barres(CODE[0], EAU_), [(0.06, 0.06, B1["l"] - 0.06, B1["eau"])]) and B1["eau"] < B1["h"], "Ex1 : l’eau remplit le bac sans déborder")
ok(len(re.findall(r"\\draw\[cNoirci, line width=2\.2pt", CODE[0])) == 2, "Ex1 : la face supérieure de la cuillère est noircie")
fumee = [float(y_) for y_ in re.findall(r"\\draw\[otMuted, line width=0\.6pt\] \((?:[\d.]+),([\d.]+)\) \.\. controls", CODE[0])]
ok(len(fumee) == 4 and all(proche(y_, B1["eau"] + 0.12) for y_ in fumee), "Ex1 : l’eau très chaude fume, au-dessus de sa surface")

# --- Ex1 Q2 : l'atome d'aluminium quitte la surface de la feuille et passe dans l'eau ; les électrons restent dans le métal
c2_ = {t_[3]: t_ for t_ in noeuds(CODE[2])}
R2 = {o_.split("fill=")[-1]: (x, y, r) for o_, x, y, r in cercles(CODE[2]) if "fill=" in o_}
ok(memes(barres(CODE[2], "cAlu"), [(0, 0, 8.2, 0.6)]) and proche(R2.get("cAlu", (0, 0, 0))[1] - R2.get("cAlu", (0, 0, 0))[2], 0.6)
   and 0.6 < R2.get("otNavy!25", (0, 0, 0))[1] - R2["otNavy!25"][2] and R2["otNavy!25"][1] + R2["otNavy!25"][2] < 3.0, "Ex1 Q2 : atome à la surface, ion dans l’eau")
fl2 = fleches(CODE[2], VERT)
ok(len(fl2) == electrons(EAL) and all(0 < s_[2] < 0.6 and proche(s_[2], s_[4]) and s_[3] > s_[1] > R2["cAlu"][0] for s_ in fl2),
   "Ex1 Q2 : trois électrons qui restent dans la feuille")
ok(any(proche(s_[1], s_[3]) and s_[4] > s_[2] for s_ in fleches(CODE[2], "otInk!70")), "Ex1 Q2 : l’ion monte dans l’eau")

# --- Ex1 Q3 : les électrons vont de l'aluminium à la couche noire par le point de contact
C4_ = FIG.CONTACT4
xc4, yb4 = C4_["xc"], C4_["feuille"]


def bez(p0, p1, p2, p3, t):
    return tuple((1 - t) ** 3 * a + 3 * (1 - t) ** 2 * t * b + 3 * (1 - t) * t ** 2 * c + t ** 3 * d for a, b, c, d in zip(p0, p1, p2, p3))


def y_sur(courbe, x):
    """Ordonnée d'une courbe de Bézier (abscisse croissante ou décroissante) à l'abscisse x, par dichotomie."""
    a, b = 0.0, 1.0
    croissant = bez(*courbe, 1)[0] > bez(*courbe, 0)[0]
    for _ in range(60):
        m = (a + b) / 2
        if (bez(*courbe, m)[0] < x) == croissant:
            a = m
        else:
            b = m
    return bez(*courbe, (a + b) / 2)[1]


BOL = re.search(r"\\draw\[otInk!70, line width=0\.7pt, fill=cArgent\] (.*?) -- cycle;", CODE[3])
P4 = coords(BOL.group(1)) if BOL else [(0, 0)] * 14
DESSOUS, DESSUS = (P4[3], P4[4], P4[5], P4[6]), (P4[7], P4[8], P4[9], P4[10])
ok(len(P4) == 14 and memes([P4[3]], [(xc4, yb4)]) and min(y for _, y in P4) == yb4, "Ex1 Q3 : le cuilleron touche la feuille en un point")
fl3 = fleches(CODE[3], VERT)
h3 = [s_ for s_ in fl3 if horizontal(s_)]
v3 = [s_ for s_ in fl3 if vertical(s_)]
cb = re.search(rf"\\draw\[{VERT}, line width=1\.1pt, {OPT}\] {PT} \.\. controls {PT} and {PT} \.\. {PT};", CODE[3])
fin3 = (float(cb.group(7)), float(cb.group(8))) if cb else (0, 0)
ok(len(h3) == len(v3) == 1 and 0 < h3[0][2] < yb4 and h3[0][3] > h3[0][1] and abs(v3[0][1] - xc4) <= 0.15 and v3[0][2] < yb4 < v3[0][4]
   and h3[0][3] < v3[0][1] and cb and memes([(float(cb.group(1)), float(cb.group(2)))], [(v3[0][3], v3[0][4])]),
   "Ex1 Q3 : électrons dans l’aluminium, puis à travers le point de contact")
ok(y_sur(DESSOUS, fin3[0]) < fin3[1] < y_sur(DESSUS, fin3[0]) and y_sur(DESSUS, fin3[0]) - fin3[1] < 0.2 and v3[0][4] < y_sur(DESSUS, v3[0][1]),
   "Ex1 Q3 : les électrons traversent l’argent jusque sous la couche noire")
R3c = [(x, y, r) for o_, x, y, r in cercles(CODE[3]) if "fill=otNavy!25" in o_]
ok(len(R3c) == K1AL and all(x < xc4 - 2.0 and yb4 < y - r and y + r < C4_["eau"] for x, y, r in R3c), "Ex1 Q3 : deux ions Al³⁺ dans l’eau, au-dessus de la feuille")
S3c = [(x, y, r) for o_, x, y, r in cercles(CODE[3]) if "fill=otMuted!30" in o_]
dep_s = [s_ for s_ in fleches(CODE[3], "otInk!70") if s_[1] > xc4]
ok(len(S3c) == 1 and len(dep_s) == 1 and abs(y_sur(DESSUS, dep_s[0][1]) - dep_s[0][2]) < 0.15 and S3c[0][1] - S3c[0][2] > dep_s[0][4] - 0.05
   and S3c[0][1] + S3c[0][2] < C4_["eau"], "Ex1 Q3 : l’ion sulfure quitte la couche noire et passe dans l’eau")

# --- Ex1 Q4 : calcul en deux branches
bx4 = [r_ for r_ in rectangles(CODE[4]) if "rounded corners=4pt" in r_[0]]
fl4 = fleches(CODE[4], VERT)
ok(len(bx4) == 6 and sum("otNavy," in r_[0] for r_ in bx4) == 4 and sum(r_[0].startswith(VERT) for r_ in bx4) == 2 and len(fl4) == 5
   and all(vertical(s_) and s_[4] < s_[2] for s_ in fl4), "Ex1 Q4 : six boîtes, cinq flèches vers le bas, résultats en vert")
for s_ in fl4:
    ok(any(r_[1] < s_[1] < r_[3] and proche(s_[2], r_[2] - 0.06) for r_ in bx4) and any(r_[1] < s_[3] < r_[3] and proche(s_[4], r_[4] + 0.06) for r_ in bx4),
       f"Ex1 Q4 : flèche de boîte à boîte ({s_[1]}, {s_[2]})")

# --- Ex2, énoncé : plaque posée au fond, vernis ouvert sur les traits, bulles au-dessus des traits et sous la surface, gaz roux au-dessus
C2_ = FIG.CUVE2
x0p, x1p, y0p, y1p, y2p = C2_["plaque"]
ok(memes(barres(CODE[5], "cCuivre"), [(x0p, y0p, x1p, y1p)]) and y0p < 0.06, "Ex2 : plaque de cuivre posée au fond de la cuve")
bords_ = [x0p] + [v for x in C2_["traits"] for v in (x, x + C2_["largeur"])] + [x1p]
ok(memes(barres(CODE[5], "cVernis"), [(a, y1p, b, y2p) for a, b in zip(bords_[::2], bords_[1::2])]), "Ex2 : vernis ouvert sur les quatre traits")
bul = [(x, y, r) for o_, x, y, r in cercles(CODE[5]) if "fill=white" in o_]
ok(len(bul) == 3 * len(C2_["traits"]), "Ex2 : trois bulles par trait")
for x_t in C2_["traits"]:
    b_ = sorted((y, r) for x, y, r in bul if abs(x - (x_t + C2_["largeur"] / 2)) <= 0.07)
    ok(len(b_) == 3 and all(b_[j][1] < b_[j + 1][1] for j in range(2)) and b_[0][0] - b_[0][1] > y2p and b_[-1][0] + b_[-1][1] < C2_["acide"],
       f"Ex2 : bulles au-dessus du trait {x_t}, qui grossissent en montant, sous la surface")
roux = [float(y_) for y_ in re.findall(r"\\draw\[cRoux!75, line width=1\.6pt, line cap=round\] \((?:[\d.]+),([\d.]+)\)", CODE[5])]
ok(len(roux) == 3 and all(y_ > C2_["acide"] for y_ in roux), "Ex2 : le gaz roussit au-dessus du liquide, à l’air")

# --- Ex2 Q3 : le trait creusé ; ions Cu²⁺ qui partent des parois, bulles de NO qui montent, NO₂ roux au-dessus du liquide
ok("(0,0) -- (6,0) -- (6,1.2) -- (3.9,1.2) -- (3.6,0.6) -- (2.4,0.6) -- (2.1,1.2) -- (0,1.2) -- cycle;" in CODE[8]
   and memes(barres(CODE[8], "cVernis"), [(0, 1.2, 2.0, 1.45), (4.0, 1.2, 6.0, 1.45)]), "Ex2 Q3 : sillon creusé sous l’ouverture du vernis")
ok(memes(barres(CODE[8], "cBleuCu!22"), [(0, 1.45, 6.0, 3.4), (2.0, 1.15, 4.0, 1.46)]), "Ex2 Q3 : la solution bleue remplit l’ouverture et le sillon")
dep_cu = [s_ for s_ in fleches(CODE[8], "otInk!70") if s_[2] < 1.2]
ok(len(dep_cu) == 2 and all(2.1 < s_[1] < 3.9 and s_[4] > 1.45 for s_ in dep_cu) and dep_cu[0][3] < 2.0 < 4.0 < dep_cu[1][3] if len(dep_cu) == 2 else False,
   "Ex2 Q3 : les ions Cu²⁺ partent des parois du sillon vers la solution")
ions8 = [(x, y, r) for o_, x, y, r in cercles(CODE[8]) if "fill=cBleuCu!35" in o_]
ok(len(ions8) == 2 and all(1.45 < y - r and y + r < 3.4 for x, y, r in ions8), "Ex2 Q3 : ions Cu²⁺ dans la solution")
bul8 = sorted((y, r) for o_, x, y, r in cercles(CODE[8]) if "fill=white" in o_ and proche(x, 3.0))
ok(len(bul8) == 4 and bul8[0][0] - bul8[0][1] > 0.6 and bul8[-1][0] + bul8[-1][1] < 3.4 and all(bul8[j][1] < bul8[j + 1][1] for j in range(3)),
   "Ex2 Q3 : bulles de NO qui montent du fond du sillon et grossissent, sous la surface")
ok("\\fill[cRoux!55] (3.0,4.0) ellipse (0.7 and 0.3);" in CODE[8] and 4.0 - 0.3 > 3.4
   and any(proche(s_[2], 4.0) and s_[3] < 3.0 - 0.7 for s_ in fleches(CODE[8], "otInk!70")), "Ex2 Q3 : NO₂ au-dessus du liquide, au contact du dioxygène")
chaine_ok(CODE[9], "cCuivre", 5, "Ex2 Q4")

# --- Ex3, énoncé : le tube amène le gaz au fond d'un flacon droit (dichlore plus dense que l'air), l'air sort par le haut ; ballon sur un valet
BA, AM, TU, FL = FIG.BALLON, FIG.AMPOULE, FIG.TUBE, FIG.FLACON
tube_ = re.search(r"\\draw\[otInk!80, line width=1\.6pt, line join=round\] " + " -- ".join([PT] * 4) + ";", CODE[10])
TP = [(float(tube_.group(j)), float(tube_.group(j + 1))) for j in range(1, 9, 2)] if tube_ else [(0, 0)] * 4
ok(BA["x"] - BA["col"] < TP[0][0] < BA["x"] + BA["col"] and proche(TP[0][1], BA["bouchon"][0] + 0.05) and FL["col"][0] < TP[3][0] < FL["col"][1]
   and proche(TP[1][1], TP[2][1]) and TP[1][1] > FL["haut"] and TP[3][1] < FL["gaz"] and TP[3][1] < FL["epaule"] / 5,
   "Ex3 : le tube part du bouchon du ballon et descend par le col jusqu’au fond du flacon")
ok(memes(barres(CODE[10], "cChlore!45"), [(FL["x0"] + 0.03, 0.03, FL["x1"] - 0.03, FL["gaz"])]) and FL["gaz"] < FL["epaule"],
   "Ex3 : le gaz formé s’accumule au fond du flacon")
fl10 = [s_ for s_ in fleches(CODE[10], GRIS)]
ok(len(fl10) == 1 and FL["col"][0] < fl10[0][1] < FL["col"][1] and fl10[0][2] > FL["haut"] and fl10[0][4] > fl10[0][2], "Ex3 : l’air est chassé par le haut du flacon")
ok(BA["x"] - BA["col"] < AM["x"] - 0.04 and AM["x"] + 0.04 < BA["x"] + BA["col"] and BA["y"] - BA["r"] + BA["acide"] < AM["tige"] < BA["y"] + math.sqrt(BA["r"] ** 2 - BA["col"] ** 2),
   "Ex3 : la tige de l’ampoule entre par le col et s’arrête dans le ballon")
ok(BA["poudre"] * 0.45 < BA["acide"] and "\\fill[cManganese]" in CODE[10], "Ex3 : poudre noire au fond, sous l’acide")
VL = FIG.VALET
ok(f"({f2(BA['x'] - VL[0])},0) -- ({f2(BA['x'] + VL[0])},0)" in CODE[10] and abs(math.sqrt(BA["r"] ** 2 - (BA["r"] - (VL[2] - (BA["y"] - BA["r"]))) ** 2) - VL[1]) < 0.03,
   "Ex3 : le ballon repose sur un valet posé sur la paillasse")
# --- Ex3 Q3 et Q4 : barres à la même échelle
K3_, W3_, X3_ = FIG.BARRES3["k"], FIG.BARRES3["w"], FIG.BARRES3["x"]
ok(memes(barres(CODE[13], "otGreen!70"), [(X3_[0] - W3_ / 2, 0, X3_[0] + W3_ / 2, float(Q3[0]) * K3_)])
   and memes(barres(CODE[13], "otNavy!35"), [(X3_[j] - W3_ / 2, 0, X3_[j] + W3_ / 2, float(Q3[j]) * K3_) for j in (1, 2)])
   and X3_[-1] + W3_ / 2 < FIG.BARRES3["largeur"], "Ex3 Q3 : barres proportionnelles aux quotients, la plus petite en vert")
ok(memes([s_[1:] for s_ in segments(CODE[13]) if s_[0] == f"{VERT}, line width=0.6pt, dash pattern=on 2.5pt off 2pt"],
         [(0, float(X3) * K3_, FIG.BARRES3["largeur"], float(X3) * K3_)]), "Ex3 Q3 : x_max au niveau de la plus petite barre")
ok(all(any(n_[3] == ("$0$" if v == 0 else f"${fr(v, 2)}$") and proche(n_[2], float(v) * K3_) for n_ in noeuds(CODE[13])) for v in (F(j, 50) for j in range(8))),
   "Ex3 Q3 : graduations de 0 à 0,14 mol")
for j, v_ in enumerate(Q3):
    ok(any(proche(n_[1], X3_[j]) and proche(n_[2], float(v_) * K3_ + 0.06) for n_ in noeuds(CODE[13])), f"Ex3 Q3 : valeur en haut de la barre {j + 1}")
K3F, W3F, X3F = FIG.BARRES3F["k"], FIG.BARRES3F["w"], FIG.BARRES3F["x"]
COUL3F = ("cManganese!60", "otNavy!35", "otNavy!35", "otNavy!35", "cChlore!70")
ok(not barres(CODE[14], COUL3F[0]) and memes(barres(CODE[14], "otNavy!35"), [(X3F[j] - W3F / 2, 0, X3F[j] + W3F / 2, float(FIN3[j]) * K3F) for j in (1, 2, 3)])
   and memes(barres(CODE[14], "cChlore!70"), [(X3F[4] - W3F / 2, 0, X3F[4] + W3F / 2, float(FIN3[4]) * K3F)]) and X3F[-1] + W3F / 2 < FIG.BARRES3F["largeur"],
   "Ex3 Q4 : barres de l’état final ; plus de MnO₂")
ok(all(any(n_[3] == ("$0$" if v == 0 else f"${fr(v, 2)}$") and proche(n_[2], float(v) * K3F) for n_ in noeuds(CODE[14])) for v in (F(j, 20) for j in range(5))),
   "Ex3 Q4 : graduations de 0 à 0,20 mol")
ren14 = [s_ for s_ in segments(CODE[14]) if s_[0] == f"{VERT}, line width=0.6pt"]
ok(len(ren14) == 1 and proche(ren14[0][3], X3F[4]) and ren14[0][4] > float(FIN3[4]) * K3F, "Ex3 Q4 : le volume désigne la barre du dichlore")

# --- Ex4, énoncé : l'erlenmeyer repose sur l'agitateur, barreau au fond du liquide, burette au-dessus du col
BU, ER, AG = FIG.BURETTE, FIG.ERLEN, FIG.AGIT
ok(memes(barres(CODE[15], "otMuted!25"), [(BU["x"] - AG[0], 0, BU["x"] + AG[0], AG[1])]) and f"({f2(BU['x'] - ER['col'])},{f2(AG[1] + ER['haut'])})" in CODE[15]
   and memes(barres(CODE[15], "otInk!70"), [(BU["x"] - 0.22, AG[1] + 0.05, BU["x"] + 0.22, AG[1] + 0.12)]) and 0.12 < ER["niveau"]
   and 0.22 < ER["base"] - 0.07, "Ex4 : erlenmeyer posé sur l’agitateur, barreau aimanté au fond du liquide")
ok(AG[1] + ER["haut"] < BU["bas"] < AG[1] + ER["haut"] + 0.5 and memes(barres(CODE[15], EAU_), [(BU["x"] - BU["r"], BU["tube"][0], BU["x"] + BU["r"], BU["niveau"])]),
   "Ex4 : la pointe de la burette juste au-dessus du col, burette remplie de thiosulfate incolore")
ok(f"({f2(1.2 - ER['col'])},{f2(ER['haut'])})" in CODE[15] and len(re.findall(r"\\fill\[cIode!80\]", CODE[15])) == 2, "Ex4 : deux erlenmeyers jaune-brun")
# --- Ex4 Q3 : quatre erlenmeyers, de gauche à droite dans l'ordre du titrage
coul18 = [(round(float(x_) + ER["col"], 3), c_) for c_, x_ in re.findall(r"\\fill\[([^\]]+)\] \((-?[\d.]+),[\d.]+\) -- ", CODE[18])]
ok(coul18 == [(0.8, "cIode!80"), (3.1, "cJaunePale!80"), (5.4, "cBleuNoir!90"), (7.7, EAU_)], f"Ex4 Q3 : couleurs des quatre erlenmeyers {coul18}")
for x_, t_ in ((0.8, "jaune-brun :\\\\au début"), (3.1, "jaune pâle :\\\\diiode restant"), (5.4, "bleu-noir :\\\\amidon ajouté"), (7.7, "incolore :\\\\équivalence"),
               (7.7, f"$V_E = {fr(VE4, 1)}$ mL")):
    ok(any(n_[3] == t_ and proche(n_[1], x_) for n_ in noeuds(CODE[18])), f"Ex4 Q3 : « {t_} » sous son erlenmeyer")
# --- Ex4 Q4 : calcul en chaîne, puis jauge de 0 à 50 mg/kg, intervalle de l'OMS, teneur trouvée
chaine_ok(CODE[19], "otNavy", 5, "Ex4 Q4")
JG = FIG.JAUGE4
ok(memes(barres(CODE[19], "otGreen!35"), [(JG["x"] - 0.19, OMS[0] * JG["k"], JG["x"] + 0.19, OMS[1] * JG["k"])])
   and memes(barres(CODE[19], "white"), [(JG["x"] - 0.2, 0, JG["x"] + 0.2, JG["vmax"] * JG["k"])]), "Ex4 Q4 : jauge et intervalle recommandé par l’OMS")
ok(all(any(n_[3] == f"${v}$" and proche(n_[2], v * JG["k"]) for n_ in noeuds(CODE[19])) for v in range(0, JG["vmax"] + 1, 10)), "Ex4 Q4 : graduations de la jauge")
fl19 = [s_ for s_ in fleches(CODE[19], VERT) if horizontal(s_)]
ok(len(fl19) == 1 and proche(fl19[0][2], float(TEN) * JG["k"]) and proche(fl19[0][3], JG["x"] - 0.22), "Ex4 Q4 : la teneur trouvée pointée sur la jauge")

# --- carte : titres des exercices, classe
th_ = [th.strip() for _, th in re.findall(r"^\| (\d) \| ([^|]+) \| [^|]+ \|$", CORPS.split("| Exercice | Thème | Niveau |", 1)[-1].split("\n\n", 1)[0], re.M)]
ok(len(th_) == 4 and th_[:3] + [f"Type bac : {th_[3][0].lower()}{th_[3][1:]}"] == [t_ for t_ in re.findall(r"\{([^{}]*)\};", CODE[20])][2:6]
   and "{Exercices corrigés · Première};" in CODE[20], "carte : titres des exercices et classe")
ok("$\\mathrm{Red}$" in T_.get(NOM[20], []) and "$\\mathrm{Ox}$" in T_.get(NOM[20], []) and "$\\mathrm{e^-}$" in T_.get(NOM[20], [])
   and "(6.85,3.78) to[bend left=45] (8.05,3.78);" in CODE[20], "carte : un électron du réducteur vers l’oxydant")

# les images des énoncés ne donnent pas les réponses
REPONSES = {
    NOM[0]: ["Al^{3+}", "Al³⁺", "S^{2-}", "S²⁻", "électron", "électrons", "oxydant", "réducteur", "oxydation", "réduction", "oxydé", "réduit", "0{,}90", "0,90",
             "10{,}8", "10,8", "5{,}00", "5,00"],
    NOM[5]: ["Cu^{2+}", "Cu²⁺", "NO", "NO_2", "NO₂", "monoxyde", "dioxyde", "bleu", "bleue", "ions", "électron", "électrons", "oxydation", "réduction",
             "0{,}564", "0,564", "0{,}142", "0,142", "8{,}88", "8,88"],
    NOM[10]: ["Cl_2", "Cl₂", "dichlore", "Mn^{2+}", "Mn²⁺", "limitant", "x_{\\max}", "xmax", "0{,}720", "0,720", "0{,}0300", "0,0300", "électron", "électrons"],
    NOM[15]: ["13{,}6", "13,6", "V_E", "VE", "équivalence", "incolore", "bleu", "bleu-noir", "amidon", "28{,}8", "28,8", "3{,}40", "3,40", "I_2", "I₂", "diiode"],
}
for nom, reps in REPONSES.items():
    tout = " ".join(textes(code.get(nom, ""))) + " " + next((f["alt"] for f in INFO["figures"] if f["nom"] == nom), "")
    for rep in reps:
        ok(not re.search(rf"(?<![\w,{{}}]){re.escape(rep)}(?![\w,{{}}])", tout), f"{nom} : l’énoncé donne une réponse ({rep})")
    ok("otGreenDark" not in code.get(nom, "otGreenDark") and "otGreen!" not in code.get(nom, ""), f"{nom} : pas de réponse en vert dans l’énoncé")

# --- couleurs : une par espèce, propre à son exercice, de la teinte observée
PROPRES_COUL = {1: {"cAlu", "cArgent", "cNoirci"}, 2: {"cCuivre", "cVernis", "cBleuCu", "cRoux"}, 3: {"cManganese", "cChlore"}, 4: {"cIode", "cJaunePale", "cBleuNoir"}}
DEFINIES = set(re.findall(r"\\definecolor\{(c[A-Z]\w*)\}", FIG.PREAMBULE_EXTRA))
ok(DEFINIES == set().union(*PROPRES_COUL.values()), "couleurs définies = couleurs des exercices")
ok(len(set(re.findall(r"\\definecolor\{c[A-Z]\w*\}\{HTML\}\{(\w{6})\}", FIG.PREAMBULE_EXTRA))) == len(DEFINIES), "couleurs toutes différentes")
for nom, c_ in code.items():
    utilisees = set(re.findall(r"\b(c[A-Z][A-Za-z]*)\b", c_))
    ok(utilisees <= DEFINIES, f"{nom} : couleur inconnue {utilisees - DEFINIES}")
    ex_n = noms_fig.index(nom) // 5 + 1 if nom != INFO["vignette"] else 1
    autres_c = set().union(*(v_ for e_, v_ in PROPRES_COUL.items() if e_ != ex_n))
    ok(not utilisees & autres_c, f"{nom} : couleur d’un autre exercice {utilisees & autres_c}")
import colorsys  # noqa: E402
HEX = dict(re.findall(r"\\definecolor\{(c[A-Z]\w*)\}\{HTML\}\{(\w{6})\}", FIG.PREAMBULE_EXTRA))


def hls(nom_c):
    h_ = HEX.get(nom_c, "000000")
    h, l_, s = colorsys.rgb_to_hls(*(int(h_[j:j + 2], 16) / 255 for j in (0, 2, 4)))
    return h * 360, l_, s


TEINTES = {"cBleuCu": (190, 230, 0.35, 0.75), "cRoux": (5, 30, 0.2, 0.5), "cChlore": (55, 90, 0.35, 0.8), "cIode": (20, 40, 0.25, 0.5),
           "cJaunePale": (40, 60, 0.6, 0.9), "cBleuNoir": (210, 250, 0.1, 0.3), "cCuivre": (15, 30, 0.35, 0.6), "cVernis": (15, 35, 0.15, 0.35)}
for c_, (h0, h1, l0, l1) in TEINTES.items():
    h, l_, _ = hls(c_)
    ok(h0 <= h <= h1 and l0 <= l_ <= l1, f"{c_} : teinte {h:.0f}°, clarté {l_:.2f}, hors de la couleur observée")
ok(hls("cNoirci")[1] < 0.2 and hls("cManganese")[1] < 0.2 and hls("cArgent")[2] < 0.25 and hls("cAlu")[2] < 0.25 and hls("cAlu")[1] > hls("cArgent")[1] > 0.5,
   "couleurs : sulfure d’argent et dioxyde de manganèse noirs ; argent et aluminium gris clair")

# --- descriptions des images (exactes)
ALTS_ATTENDUS = [
    'Bac en plastique vu en coupe : une feuille d’aluminium tapisse le fond ; une cuillère en argent, noircie par une couche de sulfure d’argent, est posée sur la feuille, en contact avec elle, dans de l’eau très chaude additionnée de bicarbonate de sodium',
    'Demi-équation du couple Ag₂S/Ag : le sulfure d’argent, l’oxydant, capte 2 électrons et donne 2 atomes d’argent et un ion sulfure ; de chaque côté, 2 atomes d’argent, 1 atome de soufre et une charge −2',
    'Couple Al³⁺/Al : dans la cuve, chaque atome d’aluminium de la feuille, le réducteur, cède 3 électrons et passe dans l’eau sous forme d’ion Al³⁺ ; c’est une oxydation',
    'Coupe du point de contact entre la feuille et la cuillère : 2 atomes d’aluminium cèdent 6 électrons, qui traversent le contact et la cuillère jusqu’à la couche noire ; 3 Ag₂S les captent et donnent 6 atomes d’argent ; les ions Al³⁺ et S²⁻ passent dans l’eau',
    'Calcul en chaîne : 12,4 mg de sulfure d’argent, soit n ≈ 5,00 × 10⁻⁵ mol ; deux tiers de n en aluminium, soit m ≈ 0,90 mg consommés ; deux fois n en argent, soit m ≈ 10,8 mg reformés sur la cuillère',
    'Cuve d’acide nitrique dilué vue en coupe : au fond, une plaque de cuivre couverte de vernis, où les traits du dessin laissent le cuivre à nu ; de fines bulles incolores montent des traits, et au-dessus du liquide le gaz devient roux',
    'Les quatre étapes de la demi-équation du couple NO₃⁻/NO : un atome d’azote de chaque côté, 2 H₂O à droite pour l’oxygène, 4 H⁺ à gauche pour l’hydrogène, 3 électrons à gauche pour la charge ; la charge est nulle de chaque côté',
    'Bilan des électrons : la demi-équation du cuivre multipliée par 3 et celle de l’ion nitrate multipliée par 2 échangent chacune 6 électrons ; l’équation obtenue porte une charge +6 de chaque côté',
    'Coupe d’un trait du dessin : le cuivre à nu passe en solution sous forme d’ions Cu²⁺, qui bleuissent l’acide ; les bulles de monoxyde d’azote, incolore, montent et deviennent du dioxyde d’azote, roux, au contact du dioxygène de l’air',
    'Calcul en chaîne : volume gravé 0,0630 cm³, masse de cuivre ≈ 0,564 g, n(Cu) ≈ 8,88 × 10⁻³ mol, n(NO) = 2/3 de n(Cu) ≈ 5,92 × 10⁻³ mol, volume de monoxyde d’azote ≈ 0,142 L',
    'Montage sous une hotte : un ballon contient la poudre noire de dioxyde de manganèse ; une ampoule de coulée y verse l’acide chlorhydrique ; un tube conduit le gaz formé jusqu’au fond d’un flacon droit, d’où l’air est chassé par le haut',
    'Les quatre étapes de la demi-équation du couple MnO₂/Mn²⁺ : un atome de manganèse de chaque côté, 2 H₂O à droite pour l’oxygène, 4 H⁺ à gauche pour l’hydrogène, 2 électrons à gauche pour la charge ; la charge vaut +2 de chaque côté',
    'Bilan des électrons : 2 ions chlorure cèdent 2 électrons et forment une molécule de dichlore ; le dioxyde de manganèse capte ces 2 électrons ; l’équation obtenue porte une charge +2 de chaque côté',
    'Barres à la même échelle : quantité initiale de chaque réactif divisée par son coefficient, 0,0300 mol pour MnO₂, 0,0625 mol pour H⁺ et 0,125 mol pour Cl⁻ ; la plus petite, celle du dioxyde de manganèse, donne xmax = 3,00 × 10⁻² mol',
    'Barres à la même échelle de l’état final : MnO₂ 0 mol, H⁺ 0,130 mol, Cl⁻ 0,190 mol, Mn²⁺ 0,0300 mol et Cl₂ 0,0300 mol ; le dichlore occupe 0,720 L',
    'Les deux étapes du dosage : le sel dissous, additionné d’acide et d’iodure de potassium en excès, devient jaune-brun ; puis une burette de thiosulfate de sodium à 5,00 × 10⁻³ mol/L verse sa solution dans l’erlenmeyer posé sur un agitateur magnétique',
    'Les quatre étapes de la demi-équation du couple IO₃⁻/I₂ : 2 IO₃⁻ pour l’iode, 6 H₂O à droite pour l’oxygène, 12 H⁺ à gauche pour l’hydrogène, 10 électrons à gauche pour la charge ; la charge est nulle de chaque côté',
    'Bilan des électrons : 2 ions iodate captent 10 électrons, cédés par 10 ions iodure ; après division par 2, un ion iodate et 5 ions iodure donnent 3 molécules de diiode',
    'Quatre erlenmeyers : jaune-brun au début du titrage, jaune pâle avant l’équivalence, bleu-noir après l’ajout d’empois d’amidon, incolore à l’équivalence, pour VE = 13,6 mL',
    'Calcul en chaîne : 6,80 × 10⁻⁵ mol de thiosulfate, 3,40 × 10⁻⁵ mol de diiode, 1,133 × 10⁻⁵ mol d’ions iodate, 1,438 mg d’iode dans 50,0 g de sel, soit 28,8 mg/kg ; sur la jauge, 28,8 mg/kg est entre les 20 et 40 mg/kg recommandés',
    'Aperçu : exercices corrigés d’oxydoréduction en Première, avec une demi-équation',
]
ok([f["alt"] for f in INFO["figures"]] == ALTS_ATTENDUS, "descriptions des images ≠ attendues")


def txt(x, d=None):
    return fr(x, d).replace("\\,", " ").replace("{,}", ",")


EXP_U = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")


def txt_sci(x, d):
    m_, e = expo(arr_sci(x, d))
    return f"{txt(m_, d)} × 10{str(e).translate(EXP_U)}"


AL_ = {f["nom"]: f["alt"] for f in INFO["figures"]}
for i, m_ in ((1, f"capte {electrons(EAG)} électrons et donne {AT_AG} atomes d’argent et un ion sulfure ; de chaque côté, {EAG_D[0]['Ag']} atomes d’argent, "
                  f"{EAG_D[0]['S']} atome de soufre et une charge −{-EAG_D[1]}"),
              (2, f"le réducteur, cède {electrons(EAL)} électrons et passe dans l’eau sous forme d’ion Al³⁺ ; c’est une oxydation"),
              (3, f"{K1AL} atomes d’aluminium cèdent {PPCM1} électrons, qui traversent le contact et la cuillère jusqu’à la couche noire ; {K1AG} Ag₂S les captent "
                  f"et donnent {eq(E1_)[2]['Ag']} atomes d’argent"),
              (4, f"{txt(M1, 1)} mg de sulfure d’argent, soit n ≈ {txt_sci(N1, 2)} mol ; deux tiers de n en aluminium, soit m ≈ {txt(MAL1 * 1000, 2)} mg consommés ; "
                  f"deux fois n en argent, soit m ≈ {txt(MAG1 * 1000, 1)} mg reformés"),
              (6, f"{ENO3[2]['H_2O']} H₂O à droite pour l’oxygène, {ENO3[1]['H^+']} H⁺ à gauche pour l’hydrogène, {electrons(ENO3)} électrons à gauche pour la charge ; "
                  "la charge est nulle de chaque côté"),
              (7, f"multipliée par {K2CU} et celle de l’ion nitrate multipliée par {K2NO3} échangent chacune {PPCM2} électrons ; l’équation obtenue porte une "
                  f"charge +{G2[1]} de chaque côté"),
              (9, f"volume gravé {txt(VOL2, 4)} cm³, masse de cuivre ≈ {txt(MAS2, 3)} g, n(Cu) ≈ {txt_sci(N2, 2)} mol, n(NO) = 2/3 de n(Cu) ≈ {txt_sci(NNO, 2)} mol, "
                  f"volume de monoxyde d’azote ≈ {txt(VNO, 3)} L"),
              (11, f"{EMN[2]['H_2O']} H₂O à droite pour l’oxygène, {H31} H⁺ à gauche pour l’hydrogène, {electrons(EMN)} électrons à gauche pour la charge ; "
                   f"la charge vaut +{CH_MN} de chaque côté"),
              (12, f"2 ions chlorure cèdent {electrons(ECL)} électrons et forment une molécule de dichlore ; le dioxyde de manganèse capte ces {electrons(EMN)} "
                   f"électrons ; l’équation obtenue porte une charge +{CH_MN} de chaque côté"),
              (13, f"{txt(Q3[0], 4)} mol pour MnO₂, {txt(Q3[1], 4)} mol pour H⁺ et {txt(Q3[2], 3)} mol pour Cl⁻ ; la plus petite, celle du dioxyde de manganèse, "
                   f"donne xmax = {txt_sci(X3, 2)} mol"),
              (14, f"MnO₂ 0 mol, H⁺ {txt(FIN3[1], 3)} mol, Cl⁻ {txt(FIN3[2], 3)} mol, Mn²⁺ {txt(FIN3[3], 4)} mol et Cl₂ {txt(FIN3[4], 4)} mol ; le dichlore occupe "
                   f"{txt(VCL2, 3)} L"),
              (15, f"une burette de thiosulfate de sodium à {txt_sci(C4, 2)} mol/L verse sa solution dans l’erlenmeyer posé sur un agitateur magnétique"),
              (16, f"{C_IO3} IO₃⁻ pour l’iode, {EIO3[2]['H_2O']} H₂O à droite pour l’oxygène, {EIO3[1]['H^+']} H⁺ à gauche pour l’hydrogène, {electrons(EIO3)} "
                   "électrons à gauche pour la charge ; la charge est nulle de chaque côté"),
              (17, f"{C_IO3} ions iodate captent {electrons(EIO3)} électrons, cédés par {K4 * AT_I2} ions iodure ; après division par {pgcd_(eq(E4_X2))}, un ion "
                   f"iodate et {C_I_4} ions iodure donnent {C_I2_4} molécules de diiode"),
              (18, f"incolore à l’équivalence, pour VE = {txt(VE4, 1)} mL"),
              (19, f"{txt_sci(NS, 2)} mol de thiosulfate, {txt_sci(NI2, 2)} mol de diiode, {txt_sci(NIO3, 3)} mol d’ions iodate, {txt(MI4MG, 3)} mg d’iode dans "
                   f"{txt(SEL, 1)} g de sel, soit {txt(TEN, 1)} mg/kg ; sur la jauge, {txt(TEN, 1)} mg/kg est entre les {OMS[0]} et {OMS[1]} mg/kg recommandés")):
    ok(m_ in AL_.get(NOM[i], ""), f"{NOM[i]} : description « {m_[:60]} » absente ou fausse")
FAQ_ATTENDUE = [
    ['Quelle est la différence entre un oxydant et un réducteur ?',
     'Un oxydant est une espèce capable de capter un ou plusieurs électrons ; un réducteur, une espèce capable d’en céder. Les deux formes d’un même élément, reliées par une demi-équation, forment un couple oxydant/réducteur, noté Ox/Red. Dans le couple Fe³⁺/Fe²⁺, de demi-équation Fe³⁺ + e⁻ = Fe²⁺, l’ion fer(III) est l’oxydant et l’ion fer(II) le réducteur.'],
    ['Qu’appelle-t-on oxydation et réduction ?',
     'Une oxydation est une perte d’électrons, subie par un réducteur ; une réduction est un gain d’électrons, subi par un oxydant. Les deux ont lieu en même temps : les électrons cédés par le réducteur d’un couple sont captés par l’oxydant d’un autre couple. Quand un ruban de magnésium brûle dans l’air, le magnésium est oxydé en ions Mg²⁺ et le dioxygène est réduit.'],
    ['Comment écrire une demi-équation en milieu acide ?',
     'On équilibre d’abord l’élément autre que O et H, puis l’oxygène avec des molécules d’eau H₂O, ensuite l’hydrogène avec des ions H⁺, et enfin la charge avec des électrons, toujours placés du côté de l’oxydant. Pour le couple de l’ion bromate, BrO₃⁻/Br⁻, on obtient ainsi BrO₃⁻ + 6 H⁺ + 6 e⁻ = Br⁻ + 3 H₂O.'],
    ['Comment écrire l’équation d’une réaction d’oxydoréduction ?',
     'On écrit la demi-équation de chaque couple, on les multiplie pour que les électrons cédés par le réducteur soient aussi nombreux que ceux captés par l’oxydant, puis on les additionne : les électrons disparaissent, et on simplifie les H⁺ et H₂O présents des deux côtés. Le zinc et les ions fer(III) donnent ainsi Zn + 2 Fe³⁺ → Zn²⁺ + 2 Fe²⁺.'],
    ['Comment repérer l’équivalence d’un titrage d’oxydoréduction ?',
     'Par un changement de couleur, quand une espèce du titrage est colorée. Le diiode, brun, devient bleu-noir avec l’empois d’amidon : la couleur disparaît quand tout le diiode a réagi. Si c’est l’espèce versée qui est colorée, sa couleur persiste dès la première goutte versée après l’équivalence, puisqu’elle ne réagit plus.'],
    ['Pourquoi les électrons n’apparaissent-ils pas dans l’équation de la réaction ?',
     'Les électrons cédés par le réducteur sont aussitôt captés par l’oxydant : il n’y a pas d’électrons libres en solution. On multiplie donc les demi-équations pour que les électrons cédés et captés soient en même nombre, et ils se compensent dans la somme. Un réducteur qui cède 4 électrons face à un oxydant qui en capte 7 impose de multiplier par 7 et par 4 : 28 électrons sont échangés.'],
]
ok(INFO["faq"] == FAQ_ATTENDUE, "FAQ ≠ attendue")
# exemples de la FAQ : équations équilibrées, recalculées ; 4 et 7 électrons → multiplier par 7 et par 4, 28 électrons échangés
REP_FAQ = " ".join(r_ for _, r_ in INFO["faq"])
for u_ in ("Fe³⁺ + e⁻ = Fe²⁺", "BrO₃⁻ + 6 H⁺ + 6 e⁻ = Br⁻ + 3 H₂O", "Zn + 2 Fe³⁺ → Zn²⁺ + 2 Fe²⁺"):
    ok(u_ in REP_FAQ and equilibree(eq(depuis_unicode(u_))), f"FAQ : équation {u_} absente ou non équilibrée")
ok(somme((1, inverse(eq("Zn^{2+} + 2 e^- = Zn"))), (2, eq(depuis_unicode("Fe³⁺ + e⁻ = Fe²⁺")))) == (+eq(depuis_unicode("Zn + 2 Fe³⁺ → Zn²⁺ + 2 Fe²⁺"))[1],
   +eq(depuis_unicode("Zn + 2 Fe³⁺ → Zn²⁺ + 2 Fe²⁺"))[2]) and math.lcm(4, 7) == 28 and "multiplier par 7 et par 4 : 28 électrons" in REP_FAQ
   and formule(depuis_unicode("Mg²⁺"))[1] == 2 and "magnésium est oxydé en ions Mg²⁺" in REP_FAQ, "FAQ : exemples recalculés")
PLAT = re.sub(r"\\[,;]", " ", CORPS.replace("{,}", ",")).replace("$", "")
# exemples de la FAQ absents des exercices
for deja in ("Fe", "Br", "BrO_3", "Zn", "Mg", "bromate", "fer", "zinc", "magnésium", "28", "brûle"):
    ok(not re.search(rf"(?<![\w,^{{]){re.escape(deja)}(?![\w,])", PLAT), f"exemple de la FAQ repris dans les exercices : {deja}")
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
ok(INFO["niveaux"] == ["Lycée"] and INFO["theme"] == "1re · Oxydoréduction" and INFO.get("section") == "premiere" and "chapitresLies" not in INFO
   and "anciennesAdresses" not in INFO, "niveau, thème et classe")
ok(ICI.parent.name == "exercices-corriges-physique-chimie" and INFO["slug"] == SLUG == "oxydoreduction-premiere"
   and INFO["titreCourt"] == "Oxydoréduction", "rubrique, adresse et titre court")
ok(INFO["titre"] == "Oxydoréduction : exercices corrigés (Première)" and "brevet" not in TEXTE.lower(), "titre ; pas de brevet au lycée")
ok(INFO["titreSeo"] == "Oxydoréduction : exercices corrigés 1re, demi-équations", "titre pour les moteurs de recherche")
ok(INFO["chapo"] == "Reconnaître un oxydant et un réducteur, écrire une demi-équation, y compris en milieu acide, établir l’équation d’une réaction "
   "d’oxydoréduction, trouver le réactif limitant, puis un exercice type bac sur l’iode du sel de table : 4 exercices de physique-chimie de Première "
   "corrigés pas à pas, avec un schéma à chaque question."
   and INFO["resume"] == "4 exercices : argenterie, eau-forte, dichlore, type bac", "chapeau et résumé")
ok(INFO["description"] == "4 exercices corrigés d’oxydoréduction en Première : oxydant et réducteur, demi-équations en milieu acide, équation, réactif "
   "limitant, titrage type bac.", "description")
ok(INFO["ordre"] == 23 and INFO["vignette"] == "carte-exercices-oxydoreduction", "ordre et vignette")
ordres = {json.loads(p_.read_text(encoding="utf-8").split("\n---\n")[0].removeprefix("---\n")).get("ordre")
          for p_ in (FRONT / "contenu" / "exercices-corriges-physique-chimie").glob("*/formulaire.md") if p_.parent.name != SLUG}
ok(INFO["ordre"] not in ordres, f"ordre déjà pris par une autre page ({sorted(o for o in ordres if o is not None)})")
ok(len(INFO["motsCles"]) == len(set(INFO["motsCles"])) >= 10 and INFO["motsCles"][0] == "oxydoréduction exercice corrigé"
   and {"exercices corrigés oxydoréduction", "oxydoréduction première", "demi-équation électronique exercice", "demi-équation en milieu acide",
        "équilibrer une équation d’oxydoréduction", "oxydant et réducteur exercice", "couple oxydant réducteur", "réaction d’oxydoréduction exercice corrigé",
        "réactif limitant oxydoréduction", "titrage d’oxydoréduction exercice corrigé", "oxydoréduction type bac"} <= set(INFO["motsCles"]), "mots-clés")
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
    '*Oxydant, réducteur, couple, demi-équation, équation d’oxydoréduction · Facile · 15 minutes*',
    '*Demi-équation en milieu acide, équation d’oxydoréduction, quantité de matière, volume de gaz · Moyen · 25 minutes*',
    '*Demi-équations en milieu acide, équation, tableau d’avancement, réactif limitant, volume de gaz · Moyen · 25 minutes*',
    '*Demi-équations en milieu acide, équation, titrage, équivalence, conformité · Type bac · 40 minutes*',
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
ok(INFO["liees"] == ["exercices-corriges-physique-chimie/tableau-d-avancement-premiere", "exercices-corriges-physique-chimie/titrage-terminale",
                     "exercices-corriges-chimie-superieur/electrochimie-corrosion", "physique-chimie/ions-courants"], "pages liées")
for chemin in INFO["liees"]:
    ok((FRONT / "contenu" / chemin / "formulaire.md").exists(), f"page liée introuvable : {chemin}")
# liens retour : la page des ions (couleurs des ions en solution) et les exercices d'électrochimie (fin de la partie I)
LIEN_IONS = (f"Les [exercices corrigés d’oxydoréduction](/ressources-gratuites/exercices-corriges-physique-chimie/{SLUG}/) se servent de ces couleurs : le "
             "bleu des ions cuivre II, qui apparaît quand un acide attaque le cuivre, et la teinte du diiode, qui disparaît à l’équivalence d’un titrage.")
LIEN_EC = ("Pour revoir d’abord les bases de Première, demi-équations en milieu acide, équation d’une réaction d’oxydoréduction et réactif limitant, les "
           f"[exercices corrigés d’oxydoréduction](/ressources-gratuites/exercices-corriges-physique-chimie/{SLUG}/) reprennent chaque méthode pas à pas.")
RETOURS = {"physique-chimie/ions-courants": LIEN_IONS, "exercices-corriges-chimie-superieur/electrochimie-corrosion": LIEN_EC}
for chemin, phrase in RETOURS.items():
    t_ = (FRONT / "contenu" / chemin / "formulaire.md").read_text(encoding="utf-8")
    retour = json.loads(t_.split("\n---\n")[0].removeprefix("---\n"))
    ok(f"exercices-corriges-physique-chimie/{SLUG}" in retour.get("liees", []), f"lien retour absent : {chemin}")
    ok(phrase in t_.split("<!-- optitab:1 -->", 1)[1] and t_.count(f"/exercices-corriges-physique-chimie/{SLUG}/") == 1, f"lien dans le texte absent : {chemin}")
IONS_ = (FRONT / "contenu" / "physique-chimie" / "ions-courants" / "formulaire.md").read_text(encoding="utf-8")
GEN_ = (FRONT / "contenu" / "physique-chimie" / "ions-courants" / "generer.py").read_text(encoding="utf-8")
partie_vi = IONS_.split("## VI. Les couleurs des ions en solution {Lycée}", 1)[-1]
ok(partie_vi.rstrip().endswith(LIEN_IONS) and "| ion cuivre II | $\\mathrm{Cu^{2+}}$ | bleu |" in partie_vi and LIEN_IONS in GEN_
   and f'"exercices-corriges-physique-chimie/{SLUG}"' in GEN_, "lien retour : à la fin de la partie VI des ions (et dans son générateur)")
EC_T = (FRONT / "contenu" / "exercices-corriges-chimie-superieur" / "electrochimie-corrosion" / "formulaire.md").read_text(encoding="utf-8")
ok(EC_T.split("## II. Exercice 1", 1)[0].rstrip().endswith(LIEN_EC), "lien retour : à la fin de la partie I de l’électrochimie")
for lien in re.findall(r"\]\((/ressources-gratuites/[^)]*)\)", CORPS):
    ok(lien.endswith("/"), f"lien sans « / » final : {lien}")
    ok((FRONT / "contenu" / lien.removeprefix("/ressources-gratuites/").strip("/") / "formulaire.md").exists(), f"lien mort : {lien}")
ok(len(re.findall(r"\]\((/ressources-gratuites/[^)]*)\)", CORPS)) == 3, "trois liens dans le texte")
# redirection de l'ancien chapitre « réactions d'oxydoréduction » (Première), retiré de la page d'électrochimie
retraits = (FRONT / "scripts" / "ressources" / "retraits.mjs").read_text(encoding="utf-8")
bloc_r = re.search(rf"'{SLUG}': \[(.*?)\]", retraits, re.S)
CHAP = {"premiere/reactions-d-oxydoreduction"}
ok(bloc_r is not None and set(re.findall(r"'([^']+)'", bloc_r.group(1))) == CHAP, "retraits.mjs : le chapitre d’oxydoréduction n’est pas redirigé vers la page")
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
ok(len(formules) >= 360, f"formules lues : {len(formules)}")
for f_ in formules:
    ok(not re.search(r"(?<![\\A-Za-z])(imes|frac|dfrac|times|div|approx|text|mathrm|qquad|quad|left|right|sqrt|longrightarrow|cdot|rho|max|textcolor)\b", f_),
       f"commande LaTeX sans antislash : {f_[:40]}")
    ok(f_.count("{") == f_.count("}") and len(re.findall(r"\\left(?![a-z])", f_)) == len(re.findall(r"\\right(?![a-z])", f_)),
       f"accolades ou parenthèses déséquilibrées : {f_[:40]}")
# unités : une masse, une quantité de matière, un volume ou une teneur n'est jamais écrit sans son unité dans un encadré « résultat »
UNITES_TXT = r"(?:mg/kg|g/mol|mol/L|mg|g|mol|mL|L|cm³|fois)"
AVEC_UNITE = {arr(MAL1 * 1000, 2), arr(MAG1 * 1000, 1), N2R, MAS2R, arr(VNO, 3), X3, VCL2, FIN3[1], FIN3[2], VE4, NI2, arr(TEN, 1)}
for k in sorted(CO):
    for r_ in boites(CO[k], "resultat"):
        for m in re.finditer(r"\$([^$]*\d[^$]*)\$(?!\s*" + UNITES_TXT + r"(?![\w]))", r_):
            nums_ = [t_[1][0] for t_ in jetons(m.group(1)) if t_[0] == "num"]
            ok(not nums_ or nums_[-1] not in AVEC_UNITE, f"Ex{k} : résultat sans unité ({m.group(1)})")
# contextes : pas déjà dans les pages liées, les autres pages de physique-chimie ni les chapitres d'oxydoréduction du site
CHANTIER = FRONT / "cours" / "format_v1" / "chantier"
chapitres = []
for dossier, num in (("premiere-pc", "480"), ("premiere-pc", "481"), ("premiere-pc", "482"), ("terminale-pc", "433"), ("terminale-pc", "439")):
    d_ = next(CHANTIER.joinpath(dossier).glob(f"{num}_*"), None)
    ok(d_ is not None, f"chapitre {num} introuvable")
    if d_:
        chapitres += [p_.read_text(encoding="utf-8") for p_ in d_.glob("*.txt")]
ok(len(chapitres) >= 15, f"chapitres du site : cours, fiches et exercices lus ({len(chapitres)})")
ok(any("demi-équation" in c_ for c_ in chapitres) and any("thiosulfate" in c_ for c_ in chapitres), "chapitres du site : ceux de l’oxydoréduction sont bien lus")
autres = [(FRONT / "contenu" / chemin / "formulaire.md").read_text(encoding="utf-8") for chemin in INFO["liees"]]
autres += [p_.read_text(encoding="utf-8") for p_ in (FRONT / "contenu" / "exercices-corriges-physique-chimie").glob("*/formulaire.md") if p_.parent.name != SLUG]
autres += [p_.read_text(encoding="utf-8") for p_ in (FRONT / "contenu" / "physique-chimie").glob("*/formulaire.md")]
for autre in autres + chapitres:
    autre = autre.replace(LIEN_IONS, "").replace(LIEN_EC, "")
    for propre in ("argenterie", "sulfure d’argent", "Ag_2S", "œuf pourri", "eau-forte", "graveur", "estampe", "Scheele", "pyrolusite", "MnO_2", "iodate",
                   "IO_3", "sel iodé", "thyroïde", "goitre", "sel de table"):
        ok(not re.search(rf"(?<![\w]){re.escape(propre)}(?![\w])", autre, re.I), f"contexte déjà présent dans une page voisine ou un chapitre : {propre}")
for mot in ("Javel", "dichromate", "eau oxygénée", "éthanol", "permanganate", "vitamine C", "ascorbique", "rouille", "vin", "dioxyde de soufre", "fer", "zinc",
            "magnésium", "piscine", "aspirine", "calcaire", "Bétadine", "Lugol", "pile", "électrolyse", "corrosion"):
    ok(not re.search(rf"(?<![\w-]){re.escape(mot)}(?![\w])", PLAT.replace(LIENS, ""), re.I), f"contexte repris d’un chapitre ou d’une page voisine : {mot}")


# --- formules chimiques écrites en \mathrm : figées, chaque espèce lisible (éléments, indices, charge)
def mathrm_tous(t):
    res, i = [], 0
    while True:
        i = t.find("\\mathrm{", i)
        if i < 0:
            return res
        j = accolade(t, i + 7)
        res.append(t[i + 8:j])
        i = j + 1


CHIMIE_ATTENDUE = ['10\\,I^- = 5\\,I_2 + 10\\,e^-', '2\\,Ag', '2\\,Al', '2\\,Al^{3+} + 6\\,e^-', '2\\,Cl^- \\longrightarrow Cl_2 + 2\\,e^-',
                   '2\\,H^+ + 2\\,e^- = H_2', '2\\,IO_3^- + 10\\,I^- + 12\\,H^+', '2\\,IO_3^- + 12\\,H^+ + 10\\,e^-',
                   '2\\,IO_3^- + 12\\,H^+ + 10\\,e^-', '2\\,I^- + S_4O_6^{2-}', '2\\,NO + 4\\,H_2O', '2\\,NO + O_2 \\longrightarrow 2\\,NO_2',
                   '2\\,NO_3^- + 8\\,H^+ + 6\\,e^-', '3\\,Ag_2S + 2\\,Al', '3\\,Ag_2S + 2\\,Al', '3\\,Ag_2S + 6\\,e^-',
                   '3\\,Cu + 2\\,NO_3^- + 8\\,H^+', '3\\,Cu + 2\\,NO_3^- + 8\\,H^+', '3\\,Cu = 3\\,Cu^{2+} + 6\\,e^-',
                   '3\\,Cu^{2+} + 2\\,NO + 4\\,H_2O', '3\\,Cu^{2+} + 2\\,NO + 4\\,H_2O', '3\\,I_2 + 3\\,H_2O', '3\\,I_2 + 3\\,H_2O',
                   '6\\,Ag + 2\\,Al^{3+} + 3\\,S^{2-}', '6\\,Ag + 2\\,Al^{3+} + 3\\,S^{2-}', '6\\,Ag + 3\\,S^{2-}', '6\\,I_2 + 6\\,H_2O', 'Ag', 'Ag',
                   'Ag', 'Ag', 'Ag_2S', 'Ag_2S', 'Ag_2S', 'Ag_2S', 'Ag_2S', 'Ag_2S', 'Ag_2S', 'Ag_2S', 'Ag_2S + 2\\,e^- = 2\\,Ag + S^{2-}',
                   'Ag_2S + 2\\,e^- = 2\\,Ag + S^{2-}', 'Ag_2S + Al \\longrightarrow 2\\,Ag + Al^{3+} + S^{2-}', 'Ag_2S = 2\\,Ag + S^{2-} + 2\\,e^-',
                   'Ag_2S/Ag', 'Ag_2S/Ag', 'Ag_2S/Ag', 'Al', 'Al', 'Al', 'Al', 'Al', 'Al', 'Al \\longrightarrow Al^{3+} + 3\\,e^-', 'Al^{3+}',
                   'Al^{3+}', 'Al^{3+}', 'Al^{3+}', 'Al^{3+} + 3\\,e^- = Al', 'Al^{3+} + 3\\,e^- = Al', 'Al^{3+} = Al + 3\\,e^-', 'Al^{3+}/Al',
                   'Al^{3+}/Al', 'Cl^-', 'Cl^-', 'Cl^-', 'Cl^-', 'Cl^-', 'Cl^-', 'Cl^-', 'Cl^-', 'Cl_2', 'Cl_2', 'Cl_2', 'Cl_2 + 2\\,e^- = 2\\,Cl^-',
                   'Cl_2/Cl^-', 'Cl_2/Cl^-', 'Cu', 'Cu', 'Cu', 'Cu + NO_3^- + 4\\,H^+', 'Cu \\longrightarrow Cu^{2+} + 2\\,e^-', 'Cu^{2+}',
                   'Cu^{2+}', 'Cu^{2+}', 'Cu^{2+} + 2\\,e^- = Cu', 'Cu^{2+} + NO + 2\\,H_2O', 'Cu^{2+}/Cu', 'Cu^{2+}/Cu', 'H^+', 'H^+', 'H^+', 'H^+',
                   'H^+', 'H^+', 'H^+', 'H^+', 'H^+', 'H^+', 'H^+', 'H^+', 'H^+', 'H^+', 'H^+', 'H^+', 'H^+', 'H^+', 'H^+/H_2', 'H_2O', 'H_2O',
                   'H_2O', 'I', 'I', 'IO_3^-', 'IO_3^-', 'IO_3^-', 'IO_3^-', 'IO_3^-', 'IO_3^-', 'IO_3^-', 'IO_3^- + 5\\,I^- + 6\\,H^+',
                   'IO_3^- + 5\\,I^- + 6\\,H^+', 'IO_3^-/I_2', 'IO_3^-/I_2', 'I_2', 'I_2', 'I_2', 'I_2', 'I_2', 'I_2', 'I_2', 'I_2', 'I_2',
                   'I_2 + 2\\,S_2O_3^{2-}', 'I_2 + 2\\,e^- = 2\\,I^-', 'I_2 + 2\\,e^- = 2\\,I^-', 'I_2 + 6\\,H_2O', 'I_2 + 6\\,H_2O', 'I_2/I^-',
                   'I_2/I^-', 'I_2/I^-', 'KI', 'KIO_3', 'Mn', 'MnO_2', 'MnO_2', 'MnO_2', 'MnO_2', 'MnO_2', 'MnO_2', 'MnO_2',
                   'MnO_2 + 2\\,e^- = Mn^{2+} + 2\\,H_2O', 'MnO_2 + 4\\,H^+ + 2\\,Cl^-', 'MnO_2 + 4\\,H^+ + 2\\,Cl^-', 'MnO_2 + 4\\,H^+ + 2\\,e^-',
                   'MnO_2 + 4\\,H^+ + 2\\,e^-', 'MnO_2 + 4\\,H^+ \\longrightarrow Mn^{2+} + 2\\,H_2O', 'MnO_2/Mn^{2+}', 'MnO_2/Mn^{2+}', 'Mn^{2+}',
                   'Mn^{2+}', 'Mn^{2+}', 'Mn^{2+}', 'Mn^{2+} + 2\\,H_2O', 'Mn^{2+} + 2\\,H_2O', 'Mn^{2+} + Cl_2 + 2\\,H_2O',
                   'Mn^{2+} + Cl_2 + 2\\,H_2O', 'NO', 'NO', 'NO', 'NO', 'NO', 'NO', 'NO', 'NO_2', 'NO_3^-', 'NO_3^-',
                   'NO_3^- + 4\\,H^+ + 3\\,e^- = NO + 2\\,H_2O', 'NO_3^- + 4\\,H^+ + 3\\,e^- = NO + 2\\,H_2O', 'NO_3^- + 4\\,H^+ = NO + 2\\,H_2O',
                   'NO_3^-/NO', 'NO_3^-/NO', 'O', 'Ox', 'Ox', 'Ox', 'Ox/Red', 'Red', 'Red', 'Red', 'S', 'S^{2-}', 'S^{2-}', 'S_2O_3^{2-}',
                   'S_2O_3^{2-}', 'S_2O_3^{2-}', 'S_2O_3^{2-}', 'S_4O_6^{2-}', 'e^-', 'e^-', 'e^-']
ok(sorted(mathrm_tous(CORPS)) == CHIMIE_ATTENDUE, "symboles écrits en \\mathrm dans la page ≠ attendus")
ESPECES = set()
for m_ in mathrm_tous(CORPS):
    for terme in re.split(r"\s+\+\s+|\s*=\s*|\s*\\longrightarrow\s*|/", re.sub(r"\\[,;]|\\quad", " ", m_)):
        terme = re.sub(r"^\d+\s+", "", terme.strip())
        if terme and terme not in ("Ox", "Red"):
            ESPECES.add(terme)
for f_ in sorted(ESPECES):
    formule(f_)
ok(ESPECES == {"Ag_2S", "Ag", "S^{2-}", "Al^{3+}", "Al", "e^-", "H_2O", "H^+", "NO_3^-", "NO", "Cu^{2+}", "Cu", "NO_2", "O_2", "H_2", "MnO_2", "Mn^{2+}",
               "Cl_2", "Cl^-", "IO_3^-", "I_2", "I^-", "S_2O_3^{2-}", "S_4O_6^{2-}", "KIO_3", "KI", "I", "O", "S", "Mn"},
   f"espèces chimiques de la page : {sorted(ESPECES)}")
STATS_MIN = {"egalites": 78, "arrondis": 22, "unites": 12, "symboles": 75, "nommees": 14}
ok(all(stats[k_] >= v_ for k_, v_ in STATS_MIN.items()), f"relations lues : {stats}")
print(f"{controles} contrôles ({stats['egalites']} égalités, {stats['arrondis']} arrondis, {stats['comparaisons']} comparaisons, "
      f"{stats['unites']} avec unités des deux côtés, {stats['symboles']} unités de grandeurs nommées, {stats['nommees']} relations entre grandeurs nommées, "
      f"{stats['puissances']} avec une puissance de 10 calculée ; {len(EQ_PAGE) + len(EQ_ERR)} équations chimiques relues), {len(erreurs)} erreur(s)")
for e_ in erreurs[:40]:
    print("  ✗", e_)
sys.exit(1 if erreurs else 0)
