# -*- coding: utf-8 -*-
"""Vérification de la page « Cinétique chimique : exercices corrigés (Terminale) ».

    python -X utf8 contenu/exercices-corriges-physique-chimie/cinetique-chimique-terminale/verifier.py

1. Chaque relation entre grandeurs écrite dans la page, la FAQ, les textes des
   images et les schémas (« = », « ≈ », « < », « > ») est recalculée en
   fractions exactes, AVEC SES UNITÉS (min, s, ms, h, mol/L, mmol/L,
   mol·L⁻¹·min⁻¹, mmol·L⁻¹·min⁻¹, min⁻¹, s⁻¹, nm, °C) ; le logarithme népérien
   (ln) et l'exponentielle (e^(−kt)) sont calculés à 60 chiffres ; « n % »
   vaut n × 10⁻² au pas du dernier chiffre écrit. Une égalité doit être exacte,
   un « ≈ » l'arrondi au dernier chiffre écrit, une comparaison vraie. Une
   grandeur nommée en tête de chaîne (t, t½, v, v₀, k, k′, A…) impose sa
   dimension ; dans chaque question, les grandeurs nommées reçoivent leur
   valeur et chaque relation qui les cite est recalculée (hors erreur
   fréquente, qui écrit exprès des valeurs fausses).
2. Les données sont les mêmes dans les énoncés et dans figures.py, et
   conformes à la réalité (énergie d'activation du bâton lumineux et de
   l'inversion du saccharose tirée des temps de demi-réaction, bétanine E162 :
   coefficient d'absorption et demi-vie à 80 °C, hydratation du dioxyde de
   carbone à 37 °C, traversée d'un capillaire, électronégativités) ; les
   tableaux de mesures suivent la loi d'ordre 1 ; chaque énoncé, chaque étape,
   chaque résultat et chaque erreur fréquente est réécrit à partir des seules
   données ; chaque nombre écrit dans un exercice est une donnée, un résultat
   ou une conversion de cet exercice.
3. Les schémas sont fidèles : courbes de décroissance recalculées point par
   point, tangentes (elles coupent l'axe des temps 1/k plus tard), points des
   tableaux, barres à la même échelle, axe logarithmique, cycle du catalyseur
   dans le sens des actes, schémas de Lewis (liaisons, doublets non liants,
   charges) et flèches courbes d'un doublet vers un site accepteur ; textes et
   descriptions des images exacts ; les images des énoncés ne donnent pas les
   réponses.
4. Référencement et forme de la page (4 exercices, « Type bac » en dernier),
   redirection des anciens chapitres, lien retour, contextes absents des
   pages voisines et des chapitres du site, équations et actes élémentaires
   équilibrés, catalyseurs et intermédiaires.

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


MASSE, LONG, DUREE, MOLE, SIEMENS, TEMP = ((1, 0, 0, 0, 0, 0), (0, 1, 0, 0, 0, 0), (0, 0, 1, 0, 0, 0), (0, 0, 0, 1, 0, 0), (0, 0, 0, 0, 1, 0),
                                          (0, 0, 0, 0, 0, 1))
ZERO = (0, 0, 0, 0, 0, 0)


def dim(*parts):
    return tuple(sum(p[i] * e for p, e in parts) for i in range(6))


VOLUME = dim((LONG, 3))
VITESSE = dim((MOLE, 1), (LONG, -3), (DUREE, -1))     # mol·L⁻¹·min⁻¹
INV = dim((DUREE, -1))                                # min⁻¹, s⁻¹
CONCM = dim((MASSE, 1), (LONG, -3))                   # g/L
CONC = dim((MOLE, 1), (LONG, -3))                     # mol/L
MOLAIRE = dim((MASSE, 1), (MOLE, -1))                 # g/mol
COND = dim((SIEMENS, 1), (LONG, -1))                  # mS/m
LAMBDA = dim((SIEMENS, 1), (LONG, 2), (MOLE, -1))     # mS·m²/mol


UNITES = {"kg": (F(1), MASSE), "g": (F(1, 1000), MASSE), "L": (F(1, 1000), VOLUME), "mL": (F(1, 10 ** 6), VOLUME), "mol": (F(1), MOLE),
          "molparL": (F(1000), CONC), "mmolparL": (F(1), CONC), "gparmol": (F(1, 1000), MOLAIRE), "degC": (F(1), TEMP), "nm": (F(1, 10 ** 9), LONG),
          "min": (F(60), DUREE), "s": (F(1), DUREE), "ms": (F(1, 1000), DUREE), "h": (F(3600), DUREE), "parmin": (F(1, 60), INV), "pars": (F(1), INV),
          "molparLparmin": (F(1000, 60), VITESSE), "mmolparLparmin": (F(1, 60), VITESSE)}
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
    # unités composées (LaTeX, Unicode, textes des schémas « mol·L ^{-1}·min ^{-1} »), avant toute autre transformation
    s = re.sub(r"\\text\{(m?mol)\}\s*\\cdot\s*\\text\{L\}\^\{-1\}\s*\\cdot\s*\\text\{min\}\^\{-1\}", r" \1parLparmin ", s)
    s = re.sub(r"(m?mol)\s*·\s*L\s*(?:\^\{-1\}|⁻¹)\s*·\s*min\s*(?:\^\{-1\}|⁻¹)", r" \1parLparmin ", s)
    s = re.sub(r"\\text\{min\}\^\{-1\}|(?<![A-Za-z])min\s*(?:\^\{-1\}|⁻¹)", " parmin ", s)
    s = re.sub(r"\\text\{s\}\^\{-1\}|(?<![A-Za-z])s\s*(?:\^\{-1\}|⁻¹)", " pars ", s)
    s = s.replace("t′₁/₂", " t'demi ").replace("t₁/₂", " tdemi ").replace("]₀", "]i0")
    s = re.sub(r"\\mathrm\{e\}", " ℯ ", s)                                                  # constante e
    s = re.sub(r"\\\\\s*(?=[^&\s])", " ⁞ ", s)          # nouvelle ligne d'un bloc aligned qui ne commence pas par « & » : nouvelle relation
    s = s.translate(INDICES_U)
    s = s.replace("\\mathrm{pH}", " pH ").replace("\\mathrm{p}K_", "pK_").replace("\\tau", " τ ").replace("_{\\max}", "max")
    s = re.sub(r"(?<![A-Za-z\\])m\s*(?:\^\s*\{?3\}?|³)(?![\d])", " mcube ", s)              # m³, m$^3$
    s = re.sub(r"\\log\b|(?<![A-Za-z])log\b", " ㏒ ", s)                                     # logarithme décimal
    s = re.sub(r"\\ln\b|(?<![A-Za-z])ln\b", " ㏑ ", s)                                       # logarithme népérien
    s = re.sub(r"\\(?:begin|end)\{aligned\}", " ", s).replace("&", " ").replace("\\\\", " ")
    s = re.sub(r"\\q?quad\b", " ", s)
    s = racines(s).replace("½", "((1)/(2))")
    s = indices(s)
    s = dfrac(s)
    s = re.sub(r"\\text\{\s*([^{}]*?)\s*\}", r" \1 ", s)
    for u_, n_ in (("mmol/L", "mmolparL"), ("g/mol", "gparmol"), ("mol/L", "molparL"), ("°C", "degC")):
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
    s = re.sub(r"\^\{([^{}]*)\}", r"^(\1)", s)                               # 10^{-4,70}, 10^{5,0 - 5,5} : exposant calculé
    s = re.sub(r"\\[,;:! ]", " ", s)
    s = s.replace("{", " ").replace("}", " ")
    s = re.sub(r"(\d+(?:\.\d+)?)\s*\*\s*10\^(-?\d+)", lambda m: f" ⟦{m.group(1)}|{m.group(2)}⟧ ", s)
    s = re.sub(r"(?<![\d.])10\^(-?\d+)", lambda m: f" ⟦1|{m.group(1)}|p⟧ ", s)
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

    def terme():
        g = facteur()
        while voir() in (("op", "*"), ("op", "/")):
            op = prendre()[1]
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
        if sens > 0:
            calcul = bord in BINAIRES or bord == ("op", "(")
        else:   # « −1 + 1 » après un mot : signe moins ; « c − 3,6 » ou « [AH] − 3,6 » : soustraction
            calcul = (bord in BINAIRES and bord != ("op", "-")) or bord == ("op", ")") or (bord == ("op", "-") and (toks[j][1] in SYMB_DIM or toks[j][1] in "])"))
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


SYMB_DIM = {"t": DUREE, "tdemi": DUREE, "t'demi": DUREE, "t60": DUREE, "t70": DUREE, "t80": DUREE, "v": VITESSE, "v0": VITESSE, "v20": VITESSE,
            "v40": VITESSE, "k": INV, "k'": INV, "A": ZERO}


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


def dfr(a, b):
    return f"\\dfrac{{{a}}}{{{b}}}"


def heures(minutes):
    return f"${int(minutes) // 60}$ h ${int(minutes) % 60}$ min"


LN2 = ln_(2)
UV = "\\ \\text{mol}\\cdot\\text{L}^{-1}\\cdot\\text{min}^{-1}"
UVM = "\\ \\text{mmol}\\cdot\\text{L}^{-1}\\cdot\\text{min}^{-1}"
TV, TVM = "mol·L⁻¹·min⁻¹", "mmol·L⁻¹·min⁻¹"
R_GAZ = F("8.314")

# rappel du cours et conseils : textes relus, lois vérifiées
RAPPEL = boites(CORPS, "rappel")
ok(len(RAPPEL) == 1, "un seul rappel du cours")
pareil(RAPPEL[0] if RAPPEL else "", '- **Vitesse volumique** : de disparition d’un réactif $\\mathrm{R}$, $v = -\\dfrac{\\mathrm{d}[\\mathrm{R}]}{\\mathrm{d}t}$ ; d’apparition d’un produit $\\mathrm{P}$, $v = \\dfrac{\\mathrm{d}[\\mathrm{P}]}{\\mathrm{d}t}$. À une date donnée, $\\dfrac{\\mathrm{d}[\\mathrm{R}]}{\\mathrm{d}t}$ est le coefficient directeur de la tangente à la courbe de $[\\mathrm{R}]$ en fonction du temps.\n- **Temps de demi-réaction** $t_{1/2}$ : durée au bout de laquelle l’avancement atteint la moitié de sa valeur finale. Si le réactif limitant $\\mathrm{R}$ est entièrement consommé, $[\\mathrm{R}] = \\dfrac{[\\mathrm{R}]_0}{2}$ à la date $t_{1/2}$.\n- **Loi de vitesse d’ordre 1** : $v = k \\times [\\mathrm{R}]$, où $k$ est la constante de vitesse. Alors $[\\mathrm{R}] = [\\mathrm{R}]_0 \\times \\mathrm{e}^{-kt}$, et $t_{1/2} = \\dfrac{\\ln 2}{k}$ ne dépend pas de $[\\mathrm{R}]_0$ : la concentration est divisée par deux à chaque durée $t_{1/2}$.\n- **Facteurs cinétiques** : la température, la concentration des réactifs et la présence d’un catalyseur. Une réaction a lieu lors de chocs efficaces entre entités réactives, plus fréquents quand la température ou les concentrations augmentent.\n- **Catalyseur** : il accélère une réaction sans figurer dans son équation ; consommé dans un acte élémentaire, il est régénéré dans un autre. Un **intermédiaire réactionnel**, lui, est formé dans un acte puis consommé dans un autre.\n- **Flèche courbe** : elle représente le déplacement d’un doublet d’électrons, d’un site donneur (doublet non liant ou liaison) vers un site accepteur (atome qui porte une charge positive, entière ou partielle).', "rappel du cours")
CONSEIL = boites(CORPS, "conseil")
ok(len(CONSEIL) == 1, "un seul encadré de conseils")
pareil(CONSEIL[0] if CONSEIL else "", '- Les exercices vont du **temps de demi-réaction** aux **mécanismes réactionnels** : le bâton lumineux, la couleur de la betterave à la cuisson, l’enzyme qui transforme le dioxyde de carbone dans le sang puis, pour finir, un exercice type bac sur le sucre inverti des pâtissiers.\n- Cherchez chaque exercice **seul, au brouillon**, puis ouvrez la correction détaillée : elle donne la méthode, chaque étape, le résultat et l’erreur fréquente à éviter.\n- Une vitesse volumique se lit sur une **tangente**, jamais sur deux points de la courbe. Une durée tirée de la loi d’ordre 1 se calcule avec le **logarithme népérien**, sans arrondir la constante de vitesse en cours de calcul.', "conseils de l’introduction")
for morceau in ("$t_{1/2} = \\dfrac{\\ln 2}{k}$ ne dépend pas de $[\\mathrm{R}]_0$", "$[\\mathrm{R}] = [\\mathrm{R}]_0 \\times \\mathrm{e}^{-kt}$",
                "$v = k \\times [\\mathrm{R}]$", "$[\\mathrm{R}] = \\dfrac{[\\mathrm{R}]_0}{2}$ à la date $t_{1/2}$", "$v = -\\dfrac{\\mathrm{d}[\\mathrm{R}]}{\\mathrm{d}t}$"):
    ok(morceau in (RAPPEL[0] if RAPPEL else ""), f"rappel : loi « {morceau[:40]} »")
# ordre 1 : e^(−k t½) = 1/2 ; la concentration est divisée par 2ⁿ après n durées t½
ok(abs(puiss(E_, -LN2) - F(1, 2)) < F(1, 10 ** 40) and all(abs(puiss(E_, -n * LN2) - F(1, 2 ** n)) < F(1, 10 ** 40) for n in range(1, 5)),
   "loi d’ordre 1 : e^(−k t½) = 1/2")

# ---------------------------------------------------------------- Exercice 1 : le bâton lumineux
T0, T20, T40 = sorted(FIG.EX1_T12)
E01, H1, TT1, FRAC1 = F(FIG.EX1_E0), {T: F(v_) for T, v_ in FIG.EX1_T12.items()}, {T: F(v_) for T, v_ in FIG.EX1_TT.items()}, FIG.EX1_FRACTION
GRAPHE1 = 360                                                          # durée représentée sur le graphique de l'énoncé (min)
pareil(contexte(1), "Quand on plie un bâton lumineux, une ampoule de verre se brise à l’intérieur : deux solutions se mélangent et une réaction chimique "
       "produit de la lumière. Plus cette réaction est rapide, plus le bâton brille.\n\n"
       f"On active en même temps trois bâtons identiques, que l’on plonge dans trois bains d’eau, à ${T0}$ °C, ${T20}$ °C et ${T40}$ °C. Un capteur de "
       "lumière relié à un ordinateur permet de suivre la concentration $[\\mathrm{E}]$ du réactif limitant $\\mathrm{E}$, un ester, entièrement consommé "
       f"en fin de réaction. Au départ, $[\\mathrm{{E}}]_0 = {fr(E01)}$ mmol/L dans chaque bâton. Sur le graphique, on a tracé les tangentes $T_{{{T20}}}$ et "
       f"$T_{{{T40}}}$ aux courbes à ${T20}$ °C et à ${T40}$ °C, à la date $t = 0$.\n\n[IMAGE_1]", "Ex1 : énoncé")
ok((T0, T20, T40) == (0, 20, 40) and set(TT1) == {T20, T40} and FRAC1 == 2 ** 3, "Ex1 : trois bains, deux tangentes, un huitième = 1 / 2³")
# lectures du graphique : t½ et tangentes d'une loi d'ordre 1 (la tangente à t = 0 coupe l'axe à t½ / ln 2)
ok(all(arr(H1[T] / LN2, 0) == TT1[T] for T in TT1) and H1[T0] / H1[T20] == H1[T20] / H1[T40] == 3, "Ex1 : tangentes et t½ du graphique cohérents")
# réalité : bâton lumineux (réaction des esters oxaliques) ; énergie d'activation tirée du rapport des t½ entre 0, 20 et 40 °C
EA1 = [R_GAZ * ln_(H1[a] / H1[b]) / (F(1) / (F(a) + F("273.15")) - F(1) / (F(b) + F("273.15"))) / 1000 for a, b in ((T0, T20), (T20, T40))]
ok(all(30 < e_ < 50 for e_ in EA1) and 120 <= H1[T20] * 3 <= 600, "Ex1 : énergie d’activation de 30 à 50 kJ/mol, éclairage utile de quelques heures à 20 °C")
V1 = {T20: arr(E01 / TT1[T20], 2), T40: arr(E01 / TT1[T40], 1)}
R1 = arr(V1[T40] / V1[T20], 0)
D1 = {T: 3 * H1[T] for T in (T20, T40)}
ok(R1 == 3 and E01 / 2 ** 3 == E01 / FRAC1 and FIG.e_ex1(T20, GRAPHE1 / 2) == E01 / 4 and GRAPHE1 / 2 == 2 * H1[T20], "Ex1 : facteur 3, huitième, quart à 180 min")
ok(all(FIG.e_ex1(T20, n * H1[T20]) == E01 / 2 ** n for n in range(4)), "Ex1 : [E] divisée par deux toutes les 90 min (courbe de figures.py)")
pareil(etapes(1, 1), [f"$$\n{dfr('[\\mathrm{E}]_0', 2)} = {dfr(fr(E01), 2)} = {fr(E01 / 2)}\\ \\text{{mmol/L}}\n$$",
                      f"La droite horizontale $[\\mathrm{{E}}] = {fr(E01 / 2)}$ mmol/L coupe la courbe à ${T20}$ °C à la date $t = {fr(H1[T20])}$ min."], "Ex1 Q1 : étapes")
pareil(resultat(1, 1), "Le temps de demi-réaction est la durée au bout de laquelle l’avancement atteint la moitié de sa valeur finale. "
       f"À ${T20}$ °C, $t_{{1/2}} = {fr(H1[T20])}$ min : la moitié du réactif $\\mathrm{{E}}$ est alors consommée.", "Ex1 Q1 : résultat")
pareil(erreur(1, 1), f"Confondre le temps de demi-réaction avec la moitié de la durée du graphique, ${dfr(GRAPHE1, 2)} = {fr(F(GRAPHE1, 2))}$ min. "
       f"À la date ${fr(F(GRAPHE1, 2))}$ min, à ${T20}$ °C, il ne reste que ${fr(E01 / 4)}$ mmol/L de $\\mathrm{{E}}$ : le quart de $[\\mathrm{{E}}]_0$, pas la moitié.",
       "Ex1 Q1 : erreur fréquente")
pareil(etapes(1, 2), [f"À ${T0}$ °C, $[\\mathrm{{E}}] = {fr(E01 / 2)}$ mmol/L à la date $t = {fr(H1[T0])}$ min : $t_{{1/2}} = {fr(H1[T0])}$ min, c’est-à-dire "
                      f"{heures(H1[T0])}. À ${T40}$ °C, $t_{{1/2}} = {fr(H1[T40])}$ min.",
                      f"${dfr(fr(H1[T0]), fr(H1[T20]))} = {fr(H1[T0] / H1[T20])}$ et ${dfr(fr(H1[T20]), fr(H1[T40]))} = {fr(H1[T20] / H1[T40])}$ : chaque fois que la "
                      f"température augmente de ${T20 - T0}$ °C, le temps de demi-réaction est divisé par ${fr(H1[T20] / H1[T40])}$. La température est un "
                      "facteur cinétique : la réaction est d’autant plus rapide que la température est élevée.",
                      "Plus la température est élevée, plus les entités sont agitées : les chocs entre entités réactives sont plus fréquents, et une plus "
                      "grande part d’entre eux est efficace, c’est-à-dire assez énergique pour transformer les réactifs."], "Ex1 Q2 : étapes")
pareil(resultat(1, 2), f"$t_{{1/2}} = {fr(H1[T0])}$ min à ${T0}$ °C, ${fr(H1[T20])}$ min à ${T20}$ °C et ${fr(H1[T40])}$ min à ${T40}$ °C : la température est "
       "un facteur cinétique. Plus elle est élevée, plus les chocs efficaces sont fréquents et plus la réaction est rapide.", "Ex1 Q2 : résultat")
pareil(erreur(1, 2), f"Croire que $t_{{1/2}}$ est inversement proportionnel à la température en degrés Celsius : de ${T20}$ °C à ${T40}$ °C, on diviserait "
       f"$t_{{1/2}}$ par ${dfr(T40, T20)} = {fr(F(T40, T20))}$, alors qu’on mesure ${dfr(fr(H1[T20]), fr(H1[T40]))} = {fr(H1[T20] / H1[T40])}$. À ${T0}$ °C, "
       f"la réaction ne serait même jamais finie, alors que $t_{{1/2}} = {fr(H1[T0])}$ min.", "Ex1 Q2 : erreur fréquente")
ok(F(T40, T20) != H1[T20] / H1[T40], "Ex1 Q2 : l’erreur donne bien un autre facteur")
pareil(etapes(1, 3), [f"La tangente $T_{{{T20}}}$ part du point de coordonnées $(0 ; {fr(E01)})$ et coupe l’axe des temps vers $t = {fr(TT1[T20])}$ min ; la "
                      f"tangente $T_{{{T40}}}$ part du même point et coupe l’axe vers $t = {fr(TT1[T40])}$ min.",
                      f"$$\n\\begin{{aligned}}\nv_{{{T20}}} &= {dfr(fr(E01) + '\\ \\text{mmol/L}', fr(TT1[T20]) + '\\ \\text{min}')} \\\\\n"
                      f"&\\approx {fr(V1[T20], 2)}{UVM} \\\\\nv_{{{T40}}} &= {dfr(fr(E01) + '\\ \\text{mmol/L}', fr(TT1[T40]) + '\\ \\text{min}')} \\\\\n"
                      f"&\\approx {fr(V1[T40], 1)}{UVM}\n\\end{{aligned}}\n$$",
                      f"${dfr(fr(V1[T40], 1), fr(V1[T20], 2))} \\approx {fr(R1)}$ : au début, la réaction est environ trois fois plus rapide à ${T40}$ °C qu’à "
                      f"${T20}$ °C."], "Ex1 Q3 : étapes")
pareil(resultat(1, 3), f"Au début, $\\mathrm{{E}}$ disparaît à environ ${fr(V1[T20], 2)}$ {TVM} à ${T20}$ °C et ${fr(V1[T40], 1)}$ {TVM} à ${T40}$ °C. "
       f"La lumière vient de la réaction : plus elle est rapide, plus le bâton brille, d’où l’éclat du bâton plongé dans l’eau à ${T40}$ °C.", "Ex1 Q3 : résultat")
pareil(erreur(1, 3), f"Calculer la vitesse avec le temps de demi-réaction : ${dfr(fr(E01), fr(H1[T20]))} \\approx {fr(E01 / H1[T20], 2)}$ {TVM}. La tangente "
       f"$T_{{{T20}}}$ coupe l’axe des temps à ${fr(TT1[T20])}$ min, pas à ${fr(H1[T20])}$ min : la vitesse au début vaut ${dfr(fr(E01), fr(TT1[T20]))} \\approx "
       f"{fr(V1[T20], 2)}$ {TVM}.", "Ex1 Q3 : erreur fréquente")
pareil(etapes(1, 4), [f"À la date ${fr(H1[T20])}$ min, $[\\mathrm{{E}}] = {fr(E01 / 2)}$ mmol/L ; à ${fr(2 * H1[T20])}$ min, ${fr(E01 / 4)}$ mmol/L ; à "
                      f"${fr(3 * H1[T20])}$ min, ${fr(E01 / 8)}$ mmol/L. La concentration est bien divisée par deux toutes les ${fr(H1[T20])}$ min.",
                      f"Le huitième de $[\\mathrm{{E}}]_0$ vaut ${dfr(fr(E01), FRAC1)} = {fr(E01 / FRAC1)}$ mmol/L, atteint au bout de $3\\,t_{{1/2}}$. À ${T20}$ °C : "
                      f"$3 \\times {fr(H1[T20])} = {fr(D1[T20])}$ min, c’est-à-dire {heures(D1[T20])}. À ${T40}$ °C : $3 \\times {fr(H1[T40])} = {fr(D1[T40])}$ min.",
                      f"Au congélateur, vers $-18$ °C, la température est bien plus basse qu’à ${T0}$ °C : la réaction devient extrêmement lente, presque arrêtée. "
                      "Le réactif $\\mathrm{E}$ restant est conservé, et la réaction reprend quand le bâton se réchauffe."], "Ex1 Q4 : étapes")
pareil(resultat(1, 4), f"À ${T20}$ °C, $[\\mathrm{{E}}]$ passe de ${fr(E01)}$ à ${fr(E01 / 2)}$, ${fr(E01 / 4)}$ puis ${fr(E01 / 8)}$ mmol/L toutes les "
       f"${fr(H1[T20])}$ min : le bâton éclaire assez pendant ${fr(D1[T20])}$ min, c’est-à-dire {heures(D1[T20])}, contre ${fr(D1[T40])}$ min seulement à "
       f"${T40}$ °C. Au congélateur, la réaction est presque arrêtée : le bâton se conserve pour une autre fois.", "Ex1 Q4 : résultat")
pareil(erreur(1, 4), f"Croire que la concentration baisse de ${fr(E01 / 2)}$ mmol/L à chaque durée $t_{{1/2}}$ : le réactif $\\mathrm{{E}}$ serait épuisé à la "
       f"date $2 \\times {fr(H1[T20])} = {fr(2 * H1[T20])}$ min. La concentration est divisée par deux, pas diminuée de ${fr(E01 / 2)}$ mmol/L : à "
       f"${fr(2 * H1[T20])}$ min, il en reste ${dfr(fr(E01 / 2), 2)} = {fr(E01 / 4)}$ mmol/L.", "Ex1 Q4 : erreur fréquente")
ok(E01 - 2 * (E01 / 2) == 0, "Ex1 Q4 : la baisse de 30 mmol/L épuiserait E en deux fois")

# ---------------------------------------------------------------- Exercice 2 : la couleur de la betterave
TC2, LAMBDA2 = 80, 535
A02, EPS2, K2, DATES2, A2, TT2, GARDE2 = F(FIG.EX2_A0), F(FIG.EX2_EPS), F(FIG.EX2_K), FIG.EX2_DATES, [F(a_) for a_ in FIG.EX2_A], FIG.EX2_TT, FIG.EX2_GARDE
TABLE2 = "\n".join(f"| ${d_}$ | ${fr(a_, 3)}$ |" for d_, a_ in zip(DATES2, A2))
pareil(contexte(2), "La couleur rouge de la betterave est due à la bétanine, un pigment aussi utilisé comme colorant alimentaire sous le code E162. La "
       "chaleur la dégrade : une soupe de betterave chauffée trop longtemps perd sa couleur et brunit.\n\n"
       f"Au laboratoire, on maintient à ${TC2}$ °C une solution de bétanine, notée $\\mathrm{{B}}$. À différentes dates, on prélève un peu de solution, on la "
       f"refroidit aussitôt et on mesure son absorbance $A$ à la longueur d’onde de ${LAMBDA2}$ nm. La loi de Beer-Lambert s’écrit ici "
       f"$A = {sci(EPS2, 1)} \\times [\\mathrm{{B}}]$, avec $[\\mathrm{{B}}]$ en mol/L. On admet que la bétanine finit par disparaître entièrement.\n\n"
       f"| $t$ (min) | $A$ |\n|---|---|\n{TABLE2}\n\n[IMAGE_6]", "Ex2 : énoncé")
ok(lire(2, r"coupent l’axe des temps à \$(\d+)\$ min et à \$\d+\$ min", "tangente T0") == TT2[0]
   and lire(2, r"coupent l’axe des temps à \$\d+\$ min et à \$(\d+)\$ min", "tangente T20") == TT2[1]
   and lire(2, r"veut garder au moins \$(\d+)\$ % de la bétanine d’une soupe chauffée à \$\d+\$ °C", "80 %") == GARDE2
   and lire(2, r"d’une soupe chauffée à \$(\d+)\$ °C", "température de la soupe") == TC2, "Ex2 : données des questions ≠ figures.py")
# le tableau suit une loi d'ordre 1 de constante k = 0,040 min⁻¹ (valeurs arrondies au millième) ; tangentes d'une exponentielle
ok(A2[0] == A02 and list(DATES2) == list(range(0, 61, 10)) and all(arr(A02 * puiss(E_, -K2 * d_), 3) == a_ for d_, a_ in zip(DATES2, A2)),
   "Ex2 : absorbances du tableau = A₀ e^(−kt) arrondies")
ok(TT2[0] == 1 / K2 and TT2[1] == 20 + 1 / K2, "Ex2 : tangentes T₀ et T₂₀ d’une loi d’ordre 1 (elles coupent l’axe 1/k plus tard)")
# réalité : bétanine (E162), ε ≈ 6 × 10⁴ L/mol à 535-538 nm, dégradation thermique d'ordre 1 de demi-vie de l'ordre de 10 à 30 min vers 80 °C
B02 = A02 / EPS2
B202 = arr_sci(A2[2] / EPS2, 1)
V02, V202 = B02 / (TT2[0] - 0), B202 / (TT2[1] - 20)
T122 = LN2 / K2
T802 = -ln_(F(GARDE2, 100)) / K2
ok(5 * 10 ** 4 <= EPS2 <= 7 * 10 ** 4 and 530 <= LAMBDA2 <= 540 and 10 < T122 < 30 and A02 <= F(15, 10), "Ex2 : bétanine réelle (ε, longueur d’onde, demi-vie)")
ok(V02 / B02 == V202 / B202 == K2 and arr_sci(V02, 1) == V02 and arr_sci(V202, 1) == V202, "Ex2 : v / [B] = k aux deux dates")
pareil(etapes(2, 1), [f"$$\n\\begin{{aligned}}\n{{[\\mathrm{{B}}]_0}} &= {dfr(fr(A02, 3), sci(EPS2, 1))} \\\\\n&= {sci(B02, 1)}\\ \\text{{mol/L}}\n\\end{{aligned}}\n$$",
                      f"À la date $t_{{1/2}}$, l’absorbance vaut ${dfr(fr(A02, 3), 2)} = {fr(A02 / 2, 3)}$. Sur la courbe, $A = {fr(A02 / 2, 3)}$ à la date "
                      f"$t \\approx {fr(arr(T122, 0))}$ min."], "Ex2 Q1 : étapes")
pareil(resultat(2, 1), f"$[\\mathrm{{B}}]_0 = {sci(B02, 1)}$ mol/L. L’absorbance, donc la concentration de bétanine, est divisée par deux au bout de "
       f"$t_{{1/2}} \\approx {fr(arr(T122, 0))}$ min.", "Ex2 Q1 : résultat")
M2, X2 = expo(EPS2)
pareil(erreur(2, 1), f"Oublier la puissance de dix : ${dfr(fr(A02, 3), fr(M2, 1))} = {fr(A02 / M2, 2)}$ mol/L, une concentration dix mille fois trop grande. "
       f"Avec ${sci(EPS2, 1)}$ au dénominateur, on trouve bien ${sci(B02, 1)}$ mol/L.", "Ex2 Q1 : erreur fréquente")
ok((A02 / M2) / B02 == 10 ** X2 == 10 ** 4, "Ex2 Q1 : dix mille fois trop grande")
pareil(etapes(2, 2), [f"La tangente $T_0$ part de $A = {fr(A02, 3)}$, c’est-à-dire de $[\\mathrm{{B}}]_0 = {sci(B02, 1)}$ mol/L, et coupe l’axe des temps à "
                      f"${TT2[0]}$ min :\n$$\n\\begin{{aligned}}\nv_0 &= {dfr(sci(B02, 1), f'{TT2[0]} - 0')} \\\\\n&= {sci(V02, 1)}{UV}\n\\end{{aligned}}\n$$",
                      f"$A = {fr(A2[2], 3)}$ donne $[\\mathrm{{B}}] = {dfr(fr(A2[2], 3), sci(EPS2, 1))} \\approx {sci(B202, 1)}$ mol/L ; la tangente $T_{{20}}$ coupe "
                      f"l’axe des temps à ${TT2[1]}$ min :\n$$\n\\begin{{aligned}}\nv_{{20}} &= {dfr(sci(B202, 1), f'{TT2[1]} - 20')} \\\\\n&= {sci(V202, 1)}{UV}\n"
                      "\\end{aligned}\n$$"], "Ex2 Q2 : étapes")
ok(DATES2[2] == 20, "Ex2 Q2 : la troisième mesure est à la date 20 min")
pareil(resultat(2, 2), f"$v_0 = {sci(V02, 1)}$ {TV} et $v_{{20}} = {sci(V202, 1)}$ {TV} : la dégradation ralentit à mesure que la bétanine disparaît.",
       "Ex2 Q2 : résultat")
pareil(erreur(2, 2), f"Calculer la vitesse avec l’absorbance au lieu de la concentration : ${dfr(fr(A02, 3), TT2[0])} = {sci(A02 / TT2[0], 1)}$, un nombre qui "
       f"n’est pas en {TV}. Il faut encore diviser par ${sci(EPS2, 1)}$ : ${dfr(sci(A02 / TT2[0], 1), sci(EPS2, 1))} = {sci(V02, 1)}$ {TV}.",
       "Ex2 Q2 : erreur fréquente")
pareil(etapes(2, 3), [f"$$\n\\begin{{aligned}}\n{dfr('v_0', '[\\mathrm{B}]_0')} &= {dfr(sci(V02, 1), sci(B02, 1))} \\\\\n&= {fr(K2, 3)}\\ \\text{{min}}^{{-1}} \\\\\n"
                      f"{dfr('v_{20}', '[\\mathrm{B}]_{20}')} &= {dfr(sci(V202, 1), sci(B202, 1))} \\\\\n&= {fr(K2, 3)}\\ \\text{{min}}^{{-1}}\n\\end{{aligned}}\n$$",
                      f"Le quotient vaut ${fr(K2, 3)}$ min⁻¹ aux deux dates : $v = k \\times [\\mathrm{{B}}]$, la loi de vitesse est d’ordre 1, avec "
                      f"$k = {sci(K2, 1)}$ min⁻¹. Alors :\n$$\nt_{{1/2}} = {dfr('\\ln 2', fr(K2, 3))} \\approx {fr(arr(T122, 0))}\\ \\text{{min}}\n$$\n"
                      "en accord avec la lecture de la question 1."], "Ex2 Q3 : étapes")
pareil(resultat(2, 3), "$\\dfrac{v}{[\\mathrm{B}]}$ garde la même valeur aux deux dates : la dégradation de la bétanine suit une loi de vitesse d’ordre 1, "
       f"de constante $k = {sci(K2, 1)}$ min⁻¹. On retrouve $t_{{1/2}} = {dfr('\\ln 2', 'k')} \\approx {fr(arr(T122, 0))}$ min.", "Ex2 Q3 : résultat")
MV2, _ = expo(V02)
MV202, _ = expo(V202)
pareil(erreur(2, 3), "Conclure à l’ordre 1 parce que la vitesse diminue : $v_{20} < v_0$ ne suffit pas. Il faut que la vitesse et la concentration soient "
       f"divisées par le même nombre : ${dfr(fr(MV2, 1), fr(MV202, 1))} \\approx {fr(arr(V02 / V202, 1), 1)}$ et "
       f"${dfr(fr(B02 * 10 ** 6), fr(B202 * 10 ** 6, 1))} \\approx {fr(arr(B02 / B202, 1), 1)}$.", "Ex2 Q3 : erreur fréquente")
ok(V202 < V02 and arr(V02 / V202, 1) == arr(B02 / B202, 1) and V02 / V202 == B02 / B202, "Ex2 Q3 : même facteur pour la vitesse et la concentration")
pareil(etapes(2, 4), [f"$$\n\\begin{{aligned}}\n\\mathrm{{e}}^{{-kt}} = {fr(F(GARDE2, 100), 2)} &\\iff -kt = \\ln {fr(F(GARDE2, 100), 2)} \\\\\n"
                      f"&\\iff t = -{dfr(f'\\ln {fr(F(GARDE2, 100), 2)}', 'k')}\n\\end{{aligned}}\n$$",
                      f"$$\nt = -{dfr(f'\\ln {fr(F(GARDE2, 100), 2)}', fr(K2, 3))} \\approx {fr(arr(T802, 1), 1)}\\ \\text{{min}}\n$$\n"
                      f"Avant cette date, $\\mathrm{{e}}^{{-kt}} > {fr(F(GARDE2, 100), 2)}$ : il reste plus de ${GARDE2}$ % de la bétanine."], "Ex2 Q4 : étapes")
pareil(resultat(2, 4), f"Le cuisinier ne doit pas chauffer la soupe plus de ${fr(arr(T802, 1), 1)}$ min environ à ${TC2}$ °C : au-delà, il reste moins de "
       f"${GARDE2}$ % de la bétanine.", "Ex2 Q4 : résultat")
LIN2 = F(100 - GARDE2, 100) * B02 / V02
pareil(erreur(2, 4), f"Raisonner comme si la bétanine disparaissait à la vitesse constante $v_0$ : "
       f"${dfr(f'{fr(F(100 - GARDE2, 100), 2)} \\times {sci(B02, 1)}', sci(V02, 1))} = {fr(LIN2, 1)}$ min. La vitesse diminue avec $[\\mathrm{{B}}]$ : la durée "
       f"exacte, ${fr(arr(T802, 1), 1)}$ min, est un peu plus longue.", "Ex2 Q4 : erreur fréquente")
ok(LIN2 < T802 < T122 and abs(puiss(E_, -K2 * T802) - F(GARDE2, 100)) < F(1, 10 ** 30), "Ex2 Q4 : durée exacte, plus longue que le calcul à vitesse constante")

# ---------------------------------------------------------------- Exercice 3 : l'anhydrase carbonique
TC3 = 37
K3, TRAV3, FAC3, PART3, CHI3 = F(FIG.EX3_K), F(FIG.EX3_TRAVERSEE), F(FIG.EX3_FACTEUR), FIG.EX3_PART, FIG.EX3_CHI
pareil(contexte(3), "Les muscles qui travaillent produisent du dioxyde de carbone, qui passe dans le sang. Dans les globules rouges, il réagit avec l’eau "
       "en formant des ions hydrogénocarbonate, transportés jusqu’aux poumons :\n\n$$\n\\mathrm{CO_2 + H_2O \\longrightarrow HCO_3^- + H^+}\n$$\n\n"
       "L’ion $\\mathrm{H^+}$ formé est aussitôt capté par d’autres espèces du sang. Données :\n"
       f"- sans catalyseur, à ${TC3}$ °C, cette réaction suit une loi de vitesse d’ordre 1 par rapport à $\\mathrm{{CO_2}}$, de constante de vitesse "
       f"$k = {fr(K3, 2)}$ s⁻¹ ;\n- le sang traverse un capillaire du muscle en ${fr(TRAV3, 1)}$ s environ ;\n- dans les globules rouges, une enzyme, "
       f"l’anhydrase carbonique, multiplie la constante de vitesse par ${sci(FAC3, 1)}$ ;\n- électronégativités : $\\chi(\\mathrm{{H}}) = {fr(CHI3['H'], 2)}$ ; "
       f"$\\chi(\\mathrm{{C}}) = {fr(CHI3['C'], 2)}$ ; $\\chi(\\mathrm{{O}}) = {fr(CHI3['O'], 2)}$.\n\n"
       "L’enzyme, notée $\\mathrm{E}$, porte un ion zinc sur lequel est fixé un ion hydroxyde : on note $\\mathrm{E{-}HO^-}$ cet ensemble. On propose le "
       "mécanisme suivant, en trois actes élémentaires :\n- acte 1 : $\\mathrm{E{-}HO^- + CO_2 \\longrightarrow E{-}HCO_3^-}$\n"
       "- acte 2 : $\\mathrm{E{-}HCO_3^- + H_2O \\longrightarrow E{-}H_2O + HCO_3^-}$\n- acte 3 : $\\mathrm{E{-}H_2O \\longrightarrow E{-}HO^- + H^+}$\n\n"
       "[IMAGE_11]", "Ex3 : énoncé")
ok(lire(3, r"la durée nécessaire pour transformer \$(\d+)\$ % du dioxyde de carbone", "99 %") == PART3, "Ex3 : 99 % ≠ figures.py")
# réalité : hydratation non catalysée du CO₂ vers 37 °C (k de l'ordre de 0,1 s⁻¹), traversée d'un capillaire en 0,5 à 1 s, accélération ~10⁴ dans le
# globule rouge, électronégativités de Pauling
ok(F(3, 100) <= K3 <= F(2, 10) and F(1, 2) <= TRAV3 <= 1 and FAC3 == 10 ** 4 and CHI3 == {"H": F("2.20"), "C": F("2.55"), "O": F("3.44")},
   "Ex3 : données réelles (constante de vitesse, capillaire, enzyme, électronégativités)")
T123 = LN2 / K3
RESTE3 = puiss(E_, -K3 * TRAV3)
K23 = K3 * FAC3
T12E3 = LN2 / K23
T993 = ln_(F(100, 100 - PART3)) / K23
RAP3 = TRAV3 / arr_sci(T993, 1)
ok(arr(RESTE3, 3) + arr(1 - RESTE3, 3) == 1 and T993 < TRAV3 < T123 and arr_sci(RAP3, 0) == 200, "Ex3 : part restante et transformée, durées comparées")
pareil(etapes(3, 1), [f"$$\nt_{{1/2}} = {dfr('\\ln 2', fr(K3, 2))} \\approx {fr(arr(T123, 1), 1)}\\ \\text{{s}}\n$$",
                      f"$$\n\\begin{{aligned}}\n1 - \\mathrm{{e}}^{{-kt}} &= 1 - \\mathrm{{e}}^{{-{fr(K3, 2)} \\times {fr(TRAV3, 1)}}} \\\\\n&\\approx "
                      f"{fr(arr(1 - RESTE3, 3), 3)}\n\\end{{aligned}}\n$$\nsoit ${fr(arr(1 - RESTE3, 3) * 100, 1)}$ % du dioxyde de carbone."], "Ex3 Q1 : étapes")
pareil(resultat(3, 1), f"Sans enzyme, $t_{{1/2}} \\approx {fr(arr(T123, 1), 1)}$ s : pendant la traversée du capillaire, qui dure ${fr(TRAV3, 1)}$ s, seuls "
       f"${fr(arr(1 - RESTE3, 3) * 100, 1)}$ % environ du dioxyde de carbone sont transformés. La réaction est bien trop lente pour évacuer le dioxyde de "
       "carbone produit par les muscles.", "Ex3 Q1 : résultat")
pareil(erreur(3, 1), f"Confondre la part restante et la part transformée : $\\mathrm{{e}}^{{-{fr(K3 * TRAV3, 2)}}} \\approx {fr(arr(RESTE3, 3), 3)}$ est la part qui "
       f"reste, ${fr(arr(RESTE3, 3) * 100, 1)}$ % du dioxyde de carbone. Il n’en est transformé que $100 - {fr(arr(RESTE3, 3) * 100, 1)} = "
       f"{fr(100 - arr(RESTE3, 3) * 100, 1)}$ %.", "Ex3 Q1 : erreur fréquente")
pareil(etapes(3, 2), [f"$k' = {sci(FAC3, 1)} \\times {fr(K3, 2)} = {sci(K23, 1)}$ s⁻¹, et le temps de demi-réaction devient "
                      f"$t'_{{1/2}} = {dfr('\\ln 2', 'k' + chr(39))} \\approx {sci(arr_sci(T12E3, 1), 1)}$ s.",
                      f"$$\n\\begin{{aligned}}\nt &= {dfr('\\ln 100', sci(K23, 1))} \\\\\n&\\approx {sci(arr_sci(T993, 1), 1)}\\ \\text{{s}}\n\\end{{aligned}}\n$$\n"
                      f"c’est-à-dire ${fr(arr_sci(T993, 1) * 1000, 1)}$ ms : ${dfr(fr(TRAV3, 1), sci(arr_sci(T993, 1), 1))} \\approx {sci(RAP3, 0)}$, environ deux cents "
                      "fois moins que la durée de la traversée du capillaire."], "Ex3 Q2 : étapes")
ok(F(100, 100 - PART3) == 100, "Ex3 Q2 : laisser 1 % ⇔ ln 100")
pareil(resultat(3, 2), f"Avec l’enzyme, $k' = {sci(K23, 1)}$ s⁻¹ : ${PART3}$ % du dioxyde de carbone sont transformés en ${sci(arr_sci(T993, 1), 1)}$ s, "
       f"c’est-à-dire ${fr(arr_sci(T993, 1) * 1000, 1)}$ ms, bien moins que la seconde que dure la traversée du capillaire. L’enzyme rend la transformation "
       "assez rapide.", "Ex3 Q2 : résultat")
pareil(erreur(3, 2), f"Croire que ${PART3}$ % sont transformés au bout de $2\\,t'_{{1/2}}$, c’est-à-dire $2 \\times {sci(arr_sci(T12E3, 1), 1)} \\approx "
       f"{sci(2 * arr_sci(T12E3, 1), 1)}$ s. Au bout de $2\\,t'_{{1/2}}$, il reste encore ${fr(F(100, 2 ** 2))}$ % du dioxyde de carbone : il faut "
       f"${dfr('\\ln 100', '\\ln 2')} \\approx {fr(arr(ln_(100) / LN2, 1), 1)}$ durées $t'_{{1/2}}$ pour n’en laisser que ${100 - PART3}$ %.",
       "Ex3 Q2 : erreur fréquente")
pareil(etapes(3, 3), ["Les espèces $\\mathrm{E{-}HO^-}$, $\\mathrm{E{-}HCO_3^-}$ et $\\mathrm{E{-}H_2O}$ figurent une fois de chaque côté de la somme : elles "
                      "s’éliminent. Il reste :\n$$\n\\mathrm{CO_2 + H_2O \\longrightarrow HCO_3^- + H^+}\n$$\nC’est l’équation de la réaction. La charge est "
                      "conservée : $0 + 0 = 0$ à gauche et $-1 + 1 = 0$ à droite.",
                      "$\\mathrm{E{-}HO^-}$ est consommé à l’acte 1 et régénéré à l’acte 3 : c’est le catalyseur. $\\mathrm{E{-}HCO_3^-}$, formé à l’acte 1 et "
                      "consommé à l’acte 2, et $\\mathrm{E{-}H_2O}$, formé à l’acte 2 et consommé à l’acte 3, sont des intermédiaires réactionnels."],
       "Ex3 Q3 : étapes")
pareil(resultat(3, 3), "La somme des trois actes donne $\\mathrm{CO_2 + H_2O \\longrightarrow HCO_3^- + H^+}$. L’enzyme, sous la forme $\\mathrm{E{-}HO^-}$, "
       "est le catalyseur : consommée puis régénérée, elle ne figure pas dans l’équation. $\\mathrm{E{-}HCO_3^-}$ et $\\mathrm{E{-}H_2O}$ sont les "
       "intermédiaires réactionnels.", "Ex3 Q3 : résultat")
pareil(erreur(3, 3), "Confondre catalyseur et intermédiaire : $\\mathrm{E{-}HCO_3^-}$ est absent au début, formé à l’acte 1 puis consommé à l’acte 2 ; "
       "c’est un intermédiaire. Le catalyseur, lui, est présent dès le début, et le bilan de $\\mathrm{E{-}HO^-}$ est nul : $1 - 1 = 0$.",
       "Ex3 Q3 : erreur fréquente")
pareil(etapes(3, 4), ["L’atome d’oxygène de l’ion hydroxyde porte trois doublets non liants et la charge $-1$ : c’est le site donneur. Dans $\\mathrm{CO_2}$, "
                      f"${fr(CHI3['O'], 2)} - {fr(CHI3['C'], 2)} = {fr(CHI3['O'] - CHI3['C'], 2)}$ : l’oxygène est nettement plus électronégatif que le carbone. "
                      "Chaque liaison $\\mathrm{C{=}O}$ est polarisée, le carbone porte une charge partielle $\\delta^+$ : c’est le site accepteur.",
                      "Une première flèche part d’un doublet non liant de l’oxygène de l’ion hydroxyde et pointe vers l’atome de carbone : elle forme la nouvelle "
                      "liaison $\\mathrm{O{-}C}$. Le carbone ne peut pas former une cinquième liaison : une seconde flèche part de l’une des liaisons "
                      "$\\mathrm{C{=}O}$ et pointe vers l’atome d’oxygène, qui garde ce doublet et porte la charge $-1$ de l’ion $\\mathrm{HCO_3^-}$."],
       "Ex3 Q4 : étapes")
ok(CHI3["O"] - CHI3["C"] > F(4, 10) and CHI3["C"] > CHI3["H"], "Ex3 Q4 : liaisons C=O polarisées (écart > 0,4)")
pareil(resultat(3, 4), "Le site donneur est un doublet non liant de l’oxygène de l’ion hydroxyde ; le site accepteur est l’atome de carbone de "
       "$\\mathrm{CO_2}$, de charge partielle $\\delta^+$. Une flèche va du doublet de l’oxygène vers le carbone, une autre va d’une liaison $\\mathrm{C{=}O}$ "
       "vers l’atome d’oxygène.", "Ex3 Q4 : résultat")
pareil(erreur(3, 4), "Dessiner la flèche du carbone vers l’oxygène de l’ion hydroxyde. Une flèche courbe suit le déplacement d’un doublet, du site riche "
       "en électrons vers le site pauvre : le carbone, lié à deux atomes plus électronégatifs que lui, "
       f"${fr(CHI3['O'], 2)} > {fr(CHI3['C'], 2)}$, n’a pas de doublet à céder.", "Ex3 Q4 : erreur fréquente")

# ---------------------------------------------------------------- Exercice 4 : le sucre inverti (type bac)
S04, DATES4, S4, H4, PART4, LIM4 = F(FIG.EX4_S0), FIG.EX4_DATES, [F(s_) for s_ in FIG.EX4_S], {T: F(v_) for T, v_ in FIG.EX4_T12.items()}, FIG.EX4_PART, \
    FIG.EX4_LIMITE
T60, T70, T80 = sorted(H4)
TABLE4 = "\n".join(f"| ${d_}$ | ${fr(s_, 3)}$ |" for d_, s_ in zip(DATES4, S4))
pareil(contexte(4), "**Document 1 : le sucre inverti**\n\nLes pâtissiers et les fabricants de glaces utilisent du sucre inverti : il ne cristallise pas "
       "et garde les desserts moelleux. On l’obtient en chauffant un sirop de saccharose avec un peu d’acide. Le saccharose, noté $\\mathrm{S}$, est "
       "transformé en un mélange de glucose et de fructose, deux sucres de même formule brute :\n\n$$\n"
       "\\mathrm{C_{12}H_{22}O_{11} + H_2O \\longrightarrow C_6H_{12}O_6 + C_6H_{12}O_6}\n$$\n\nSans acide, à ces températures, la transformation est "
       "extrêmement lente.\n\n**Document 2 : une loi historique**\n\nEn 1850, le chimiste allemand Ludwig Wilhelmy étudie cette transformation et établit "
       "la première loi de vitesse de l’histoire de la chimie : la vitesse de disparition du saccharose est proportionnelle à sa concentration.\n\n"
       "**Document 3 : un mécanisme simplifié**\n\nOn note $\\mathrm{R{-}O{-}R'}$ le saccharose : $\\mathrm{R}$ désigne la partie fructose, "
       "$\\mathrm{R'}$ la partie glucose, liées par un atome d’oxygène. Le mécanisme proposé comporte quatre actes élémentaires :\n"
       "- acte 1 : $\\mathrm{R{-}O{-}R' + H^+ \\longrightarrow [R{-}OH{-}R']^+}$\n- acte 2 : $\\mathrm{[R{-}OH{-}R']^+ \\longrightarrow R^+ + HO{-}R'}$\n"
       "- acte 3 : $\\mathrm{R^+ + H_2O \\longrightarrow [R{-}OH_2]^+}$\n- acte 4 : $\\mathrm{[R{-}OH_2]^+ \\longrightarrow R{-}OH + H^+}$\n\n"
       f"**Document 4 : suivi à {T60} °C**\n\nUn pâtissier chauffe à ${T60}$ °C, avec un peu d’acide, un sirop de concentration initiale en saccharose "
       f"$[\\mathrm{{S}}]_0 = {fr(S04, 3)}$ mol/L. On mesure la concentration du saccharose restant au cours du temps :\n\n"
       f"| $t$ (min) | $[\\mathrm{{S}}]$ (mol/L) |\n|---|---|\n{TABLE4}\n\n**Document 5 : l’effet de la température**\n\nAvec la même quantité d’acide, "
       f"le temps de demi-réaction vaut ${fr(H4[T70])}$ min à ${T70}$ °C et ${fr(H4[T80], 1)}$ min à ${T80}$ °C. Plus le sirop est chaud, plus il brunit "
       "vite.\n\n[IMAGE_16]", "Ex4 : énoncé")
ok(lire(4, r"transformer au moins \$(\d+)\$ % du saccharose en moins d’une heure", "90 %") == PART4 and LIM4 == 60
   and re.search(rf"Quelle température doit-il choisir parmi \${T60}\$ °C, \${T70}\$ °C et \${T80}\$ °C \?", EN[4]) is not None, "Ex4 : données des questions")
# le tableau suit une loi d'ordre 1 de demi-vie 40 min (valeurs arrondies au millième) ; t½ lu = 40 min
ok(S4[0] == S04 and list(DATES4) == list(range(0, 121, 20)) and all(arr(S04 * puiss(2, -F(d_) / H4[T60]), 3) == s_ for d_, s_ in zip(DATES4, S4))
   and [S4[DATES4.index(n * 40)] for n in range(4)] == [S04 / 2 ** n for n in range(4)] and H4[T60] == 40, "Ex4 : tableau = loi d’ordre 1, t½ = 40 min")
# réalité : inversion du saccharose catalysée par les acides, Ea ≈ 100 à 110 kJ/mol ; Wilhelmy, 1850
EA4 = [R_GAZ * ln_(H4[a] / H4[b]) / (F(1) / (F(a) + F("273.15")) - F(1) / (F(b) + F("273.15"))) / 1000 for a, b in ((T60, T70), (T70, T80))]
ok(all(95 < e_ < 115 for e_ in EA4), f"Ex4 : énergie d’activation réelle de l’inversion du saccharose ({[round(float(e_)) for e_ in EA4]} kJ/mol)")
K4 = LN2 / H4[T60]
V04, V404 = K4 * S04, K4 * S04 / 2
N4 = ln_(10) / LN2
D4 = {T: arr(N4, 2) * H4[T] for T in H4}
CHOIX4 = min(T for T in H4 if D4[T] < LIM4)
ok(CHOIX4 == T70 and D4[T60] > LIM4 and all(arr(D4[T], 1) == F(FIG.EX4_DUREES[T]) for T in H4), "Ex4 : 70 °C, la plus basse température qui convient")
# la constante de vitesse n'est pas arrondie en cours de calcul : avec 1,73 × 10⁻², v₀ serait 1,38 × 10⁻²
ok(arr_sci(V04, 2) == F("1.39e-2") and arr_sci(arr_sci(K4, 2) * S04, 2) == F("1.38e-2"), "Ex4 : k gardée sans arrondi")
pareil(etapes(4, 1), [f"De ${fr(S04, 3)}$ à ${fr(S04 / 2, 3)}$ mol/L : de la date $0$ à la date ${fr(H4[T60])}$ min. De ${fr(S04 / 2, 3)}$ à ${fr(S04 / 4, 3)}$ "
                      f"mol/L : de ${fr(H4[T60])}$ à ${fr(2 * H4[T60])}$ min. De ${fr(S04 / 4, 3)}$ à ${fr(S04 / 8, 3)}$ mol/L : de ${fr(2 * H4[T60])}$ à "
                      f"${fr(3 * H4[T60])}$ min. Chaque fois, la concentration est divisée par deux en ${fr(H4[T60])}$ min, quelle que soit la concentration "
                      "de départ.",
                      f"Le temps de demi-réaction ne dépend pas de la concentration de départ, $t_{{1/2}} = {fr(H4[T60])}$ min : la loi de vitesse est d’ordre 1, "
                      "$v = k \\times [\\mathrm{S}]$, comme l’avait établi Wilhelmy.\n$$\n\\begin{aligned}\n"
                      f"k &= {dfr('\\ln 2', 't_{1/2}')} = {dfr('\\ln 2', fr(H4[T60]))} \\\\\n&\\approx {sci(K4, 2)}\\ \\text{{min}}^{{-1}}\n\\end{{aligned}}\n$$"],
       "Ex4 Q1 : étapes")
pareil(resultat(4, 1), f"La concentration du saccharose est divisée par deux toutes les ${fr(H4[T60])}$ min, quelle que soit sa valeur : la transformation "
       f"suit une loi de vitesse d’ordre 1, avec $t_{{1/2}} = {fr(H4[T60])}$ min et $k \\approx {sci(K4, 2)}$ min⁻¹ à ${T60}$ °C.", "Ex4 Q1 : résultat")
pareil(erreur(4, 1), f"Lire une seule demi-réaction, de ${fr(S04, 3)}$ à ${fr(S04 / 2, 3)}$ mol/L, et conclure à l’ordre 1 : une seule durée ne prouve rien. "
       f"C’est l’égalité des durées successives qui caractérise l’ordre 1 : ${fr(2 * H4[T60])} - {fr(H4[T60])} = {fr(3 * H4[T60])} - {fr(2 * H4[T60])} = "
       f"{fr(H4[T60])}$ min, comme de $0$ à ${fr(H4[T60])}$ min.", "Ex4 Q1 : erreur fréquente")
pareil(etapes(4, 2), [f"$$\n\\begin{{aligned}}\nv_0 &= {dfr('\\ln 2', fr(H4[T60]))} \\times {fr(S04, 3)} \\\\\n&\\approx {sci(V04, 2)}{UV}\n\\end{{aligned}}\n$$\n"
                      f"On garde $k = {dfr('\\ln 2', fr(H4[T60]))}$ sans l’arrondir.",
                      f"$[\\mathrm{{S}}] = {fr(S04 / 2, 3)}$ mol/L, la moitié de $[\\mathrm{{S}}]_0$ : la vitesse est divisée par deux.\n$$\n\\begin{{aligned}}\n"
                      f"v_{{{fr(H4[T60])}}} &= {dfr('\\ln 2', fr(H4[T60]))} \\times {fr(S04 / 2, 3)} \\\\\n&\\approx {sci(V404, 2)}{UV}\n\\end{{aligned}}\n$$",
                      f"Chaque molécule de saccharose transformée donne une molécule de glucose : le glucose apparaît à ${sci(V04, 2)}$ {TV} à la date $0$, puis à "
                      f"${sci(V404, 2)}$ {TV} à la date ${fr(H4[T60])}$ min."], "Ex4 Q2 : étapes")
pareil(resultat(4, 2), f"$v_0 \\approx {sci(V04, 2)}$ {TV} et $v_{{{fr(H4[T60])}}} \\approx {sci(V404, 2)}$ {TV} : la vitesse diminue au cours du temps, comme la "
       "concentration du saccharose. Le glucose apparaît à la même vitesse que le saccharose disparaît.", "Ex4 Q2 : résultat")
pareil(erreur(4, 2), f"Doubler la vitesse d’apparition parce qu’il se forme deux sucres : $2 \\times {sci(V04, 2)} = {sci(2 * arr_sci(V04, 2), 2)}$ {TV}. Une "
       "molécule de saccharose donne une molécule de glucose et une molécule de fructose : chacun de ces sucres apparaît à la vitesse $v_0$.",
       "Ex4 Q2 : erreur fréquente")
pareil(etapes(4, 3), ["L’ion $\\mathrm{H^+}$ est consommé à l’acte 1 et régénéré à l’acte 4. En additionnant les quatre actes, $\\mathrm{H^+}$, "
                      "$\\mathrm{[R{-}OH{-}R']^+}$, $\\mathrm{R^+}$ et $\\mathrm{[R{-}OH_2]^+}$ s’éliminent. Il reste, sans $\\mathrm{H^+}$ :\n$$\n"
                      "\\begin{aligned}\n&\\mathrm{R{-}O{-}R' + H_2O} \\\\\n&\\longrightarrow \\mathrm{R{-}OH + HO{-}R'}\n\\end{aligned}\n$$\nL’ion $\\mathrm{H^+}$ est un catalyseur, apporté par "
                      "l’acide : sans lui, d’après le document 1, la transformation est extrêmement lente.",
                      "Le site donneur est un doublet non liant de l’atome d’oxygène de $\\mathrm{R{-}O{-}R'}$ ; le site accepteur est l’ion $\\mathrm{H^+}$, qui "
                      "n’a aucun électron. La flèche va du doublet de l’oxygène vers $\\mathrm{H^+}$ : elle forme la liaison $\\mathrm{O{-}H}$, et l’oxygène, "
                      "désormais lié trois fois, porte la charge $+1$.",
                      "Le site donneur est un doublet non liant de l’atome d’oxygène de l’eau ; le site accepteur est l’atome de carbone de $\\mathrm{R^+}$, qui "
                      "porte la charge $+1$ et n’a que trois liaisons. La flèche va du doublet de l’oxygène vers ce carbone."], "Ex4 Q3 : étapes")
pareil(resultat(4, 3), "L’ion $\\mathrm{H^+}$, consommé à l’acte 1 et régénéré à l’acte 4, est un catalyseur : il n’apparaît pas dans l’équation de la "
       "réaction. Dans l’acte 1, la flèche courbe va d’un doublet non liant de l’oxygène vers $\\mathrm{H^+}$ ; dans l’acte 3, d’un doublet non liant de "
       "l’oxygène de l’eau vers le carbone de $\\mathrm{R^+}$.", "Ex4 Q3 : résultat")
pareil(erreur(4, 3), "Faire partir la flèche de l’acte 1 de l’ion $\\mathrm{H^+}$ : il a perdu le seul électron de l’atome d’hydrogène, $1 - 1 = 0$, et ne "
       "peut donner aucun doublet. Une flèche courbe part toujours d’un doublet d’électrons.", "Ex4 Q3 : erreur fréquente")
pareil(etapes(4, 4), [f"${dfr('\\ln 10', '\\ln 2')} \\approx {fr(arr(N4, 2), 2)}$ : il faut environ ${fr(arr(N4, 2), 2)}$ temps de demi-réaction pour transformer "
                      f"${PART4}$ % du saccharose.",
                      f"$$\n\\begin{{aligned}}\nt_{{{T60}}} &\\approx {fr(arr(N4, 2), 2)} \\times {fr(H4[T60])} \\approx {fr(arr(D4[T60], 0))}\\ \\text{{min}} \\\\\n"
                      f"t_{{{T70}}} &\\approx {fr(arr(N4, 2), 2)} \\times {fr(H4[T70])} \\approx {fr(arr(D4[T70], 1), 1)}\\ \\text{{min}} \\\\\n"
                      f"t_{{{T80}}} &\\approx {fr(arr(N4, 2), 2)} \\times {fr(H4[T80], 1)} = {fr(D4[T80], 1)}\\ \\text{{min}}\n\\end{{aligned}}\n$$",
                      f"À ${T60}$ °C, ${fr(arr(D4[T60], 0))}$ min dépassent une heure. À ${T70}$ °C, ${fr(arr(D4[T70], 1), 1)}$ min $< {LIM4}$ min : l’objectif est "
                      f"atteint. À ${T80}$ °C aussi, mais le sirop serait plus chaud et brunirait plus vite."], "Ex4 Q4 : étapes")
ok(F(100, 100 - PART4) == 10 and D4[T80] == arr(D4[T80], 1), "Ex4 Q4 : laisser 10 % ⇔ ln 10 ; 3,32 × 5,0 exact")
pareil(resultat(4, 4), f"Il faut environ ${fr(arr(N4, 2), 2)}$ temps de demi-réaction pour transformer ${PART4}$ % du saccharose : ${fr(arr(D4[T60], 0))}$ min à "
       f"${T60}$ °C, trop long, ${fr(arr(D4[T70], 1), 1)}$ min à ${T70}$ °C et ${fr(D4[T80], 1)}$ min à ${T80}$ °C. Le pâtissier choisit ${CHOIX4}$ °C, la "
       "température la plus basse qui convient.", "Ex4 Q4 : résultat")
pareil(erreur(4, 4), f"Croire que ${PART4}$ % du saccharose sont transformés au bout de deux temps de demi-réaction : à ${T60}$ °C, "
       f"$2 \\times {fr(H4[T60])} = {fr(2 * H4[T60])}$ min suffiraient. Après deux demi-réactions, il reste le quart du saccharose, "
       f"${dfr(fr(S04, 3), 4)} = {fr(S04 / 4, 3)}$ mol/L : seuls ${fr(100 - F(100, 4))}$ % sont transformés.", "Ex4 Q4 : erreur fréquente")

# grandeurs nommées : leur valeur dans chaque question, relue dans chaque relation qui les cite (hors erreur fréquente)
METHODES = [
    'Le temps de demi-réaction $t_{1/2}$ est la durée au bout de laquelle l’avancement atteint la moitié de sa valeur finale. Le réactif limitant $\\mathrm{E}$ est entièrement consommé en fin de réaction : à la date $t_{1/2}$, il en reste la moitié, $[\\mathrm{E}] = \\dfrac{[\\mathrm{E}]_0}{2}$. On lit cette date sur la courbe.',
    'On lit $t_{1/2}$ sur chaque courbe, à la date où $[\\mathrm{E}] = 30$ mmol/L, puis on compare : seule la température du bain change d’un bâton à l’autre. À l’échelle microscopique, la réaction a lieu lors de chocs efficaces entre entités réactives.',
    'La vitesse volumique de disparition de $\\mathrm{E}$ est $v = -\\dfrac{\\mathrm{d}[\\mathrm{E}]}{\\mathrm{d}t}$ : à une date donnée, c’est l’opposé du coefficient directeur de la tangente à la courbe. Une tangente qui part de $[\\mathrm{E}]_0$ et coupe l’axe des temps à la date $t_T$ a pour coefficient directeur $-\\dfrac{[\\mathrm{E}]_0}{t_T}$.',
    'Sur la courbe à $20$ °C, on lit $[\\mathrm{E}]$ aux dates $t_{1/2}$, $2\\,t_{1/2}$ et $3\\,t_{1/2}$. Si la concentration est divisée par deux à chaque durée $t_{1/2}$, il reste $\\dfrac{[\\mathrm{E}]_0}{2^n}$ après $n$ demi-réactions : le huitième, $\\dfrac{1}{8} = \\dfrac{1}{2^3}$, est atteint au bout de $3\\,t_{1/2}$.',
    'La loi de Beer-Lambert donne $[\\mathrm{B}] = \\dfrac{A}{6{,}0 \\times 10^{4}}$. La bétanine finit par disparaître entièrement : à la date $t_{1/2}$, il en reste la moitié. L’absorbance étant proportionnelle à $[\\mathrm{B}]$, elle vaut alors la moitié de sa valeur initiale.',
    '$v = -\\dfrac{\\mathrm{d}[\\mathrm{B}]}{\\mathrm{d}t}$ : c’est l’opposé du coefficient directeur de la tangente à la courbe de $[\\mathrm{B}]$. Une tangente qui part de la concentration $[\\mathrm{B}]$ à la date $t$ et coupe l’axe des temps à la date $t_T$ donne $v = \\dfrac{[\\mathrm{B}]}{t_T - t}$.',
    'La loi de vitesse est d’ordre 1 si $v = k \\times [\\mathrm{B}]$ : le quotient $\\dfrac{v}{[\\mathrm{B}]}$ garde la même valeur à toutes les dates, et cette valeur est $k$. On a alors $t_{1/2} = \\dfrac{\\ln 2}{k}$.',
    'Pour une loi d’ordre 1, $[\\mathrm{B}] = [\\mathrm{B}]_0 \\times \\mathrm{e}^{-kt}$. Garder $80$ % de la bétanine, c’est $\\dfrac{[\\mathrm{B}]}{[\\mathrm{B}]_0} \\geqslant 0{,}80$ : on cherche la date où $\\mathrm{e}^{-kt} = 0{,}80$, en isolant $t$ avec le logarithme népérien.',
    'Pour une loi d’ordre 1, $t_{1/2} = \\dfrac{\\ln 2}{k}$ et $[\\mathrm{CO_2}] = [\\mathrm{CO_2}]_0 \\times \\mathrm{e}^{-kt}$ : au bout d’une durée $t$, la part restante est $\\mathrm{e}^{-kt}$, la part transformée $1 - \\mathrm{e}^{-kt}$.',
    "L’enzyme multiplie $k$ par $1{,}0 \\times 10^{4}$. Transformer $99$ % du dioxyde de carbone, c’est n’en laisser que $1$ % : $\\mathrm{e}^{-k't} = 0{,}01$, d’où $t = \\dfrac{\\ln 100}{k'}$.",
    'On additionne les trois actes élémentaires, puis on simplifie les espèces présentes des deux côtés. Un catalyseur est consommé dans un acte puis régénéré dans un autre : il est présent au début et à la fin. Un intermédiaire réactionnel est formé dans un acte puis consommé dans un autre : il n’existe ni au début, ni à la fin.',
    'Une flèche courbe part d’un site donneur de doublet d’électrons, un doublet non liant ou une liaison, et pointe vers un site accepteur, un atome qui porte une charge positive, entière ou partielle. Les électronégativités indiquent les charges partielles d’une liaison.',
    'Une transformation suit une loi de vitesse d’ordre 1 si son temps de demi-réaction ne dépend pas de la concentration de départ : la concentration est alors divisée par deux toujours au bout de la même durée $t_{1/2}$, et $k = \\dfrac{\\ln 2}{t_{1/2}}$.',
    'Avec une loi d’ordre 1, la vitesse volumique de disparition du saccharose vaut $v = k \\times [\\mathrm{S}]$. D’après l’équation, il se forme une molécule de glucose pour chaque molécule de saccharose transformée : la vitesse d’apparition du glucose est égale à la vitesse de disparition du saccharose.',
    'Un catalyseur est consommé dans un acte élémentaire puis régénéré dans un autre : il accélère la transformation sans apparaître dans son équation. Une flèche courbe part d’un site donneur de doublet, doublet non liant ou liaison, et pointe vers un site accepteur, un atome qui porte une charge positive ou qui n’a pas d’électrons à partager.',
    'Transformer $90$ % du saccharose, c’est n’en laisser que $10$ % : $\\mathrm{e}^{-kt} = 0{,}10$, d’où $t = \\dfrac{\\ln 10}{k} = \\dfrac{\\ln 10}{\\ln 2} \\times t_{1/2}$. On calcule cette durée à chaque température.',
]
TITRES_ETAPES = [
    'La concentration à la date $t_{1/2}$',
    'Lire la date sur la courbe à 20 °C',
    'Lire les deux temps de demi-réaction',
    'Comparer',
    'Interpréter à l’échelle microscopique',
    'Lire les tangentes',
    'Calculer les deux vitesses',
    'Comparer',
    'Vérifier sur la courbe à 20 °C',
    'Calculer les durées d’éclairage',
    'Le rôle du congélateur',
    'La concentration initiale',
    'L’absorbance à la date $t_{1/2}$',
    'À la date $t = 0$',
    'À la date $t = 20$ min',
    'Le quotient aux deux dates',
    'Conclure et vérifier $t_{1/2}$',
    'Isoler la durée',
    'Calculer',
    'Le temps de demi-réaction',
    'La part transformée en $1{,}0$ s',
    'La nouvelle constante de vitesse',
    'La durée pour transformer $99$ %',
    'Additionner les trois actes',
    'Catalyseur et intermédiaires',
    'Les sites donneur et accepteur',
    'Les deux flèches',
    'Les divisions par deux successives',
    'Conclure et calculer $k$',
    'À la date $t = 0$',
    'À la date $t = 40$ min',
    'La vitesse d’apparition du glucose',
    'L’ion $\\mathrm{H^+}$, catalyseur',
    'L’acte 1',
    'L’acte 3',
    'Le nombre de temps de demi-réaction',
    'Les trois durées',
    'Choisir',
]
QUESTIONS_POSEES = [
    '1. Définir le temps de demi-réaction $t_{1/2}$, puis le déterminer pour le bâton plongé dans l’eau à $20$ °C.',
    '2. Déterminer $t_{1/2}$ à $0$ °C et à $40$ °C. Quel facteur cinétique cette expérience met-elle en évidence ? Interpréter son effet à l’échelle microscopique.',
    '3. À l’aide des tangentes $T_{20}$ et $T_{40}$, calculer la vitesse volumique de disparition de $\\mathrm{E}$ à la date $t = 0$, à $20$ °C puis à $40$ °C. Pourquoi le bâton plongé dans l’eau à $40$ °C brille-t-il davantage au début ?',
    '4. Vérifier sur le graphique qu’à $20$ °C, $[\\mathrm{E}]$ est divisée par deux à chaque nouvelle durée $t_{1/2}$. On admet que le bâton éclaire assez pour lire tant que $[\\mathrm{E}]$ reste supérieure au huitième de sa valeur initiale : calculer cette durée d’éclairage à $20$ °C et à $40$ °C. Pourquoi range-t-on au congélateur un bâton que l’on veut réutiliser ?',
    '1. Calculer la concentration initiale $[\\mathrm{B}]_0$ de la bétanine, puis déterminer graphiquement le temps de demi-réaction.',
    '2. Les tangentes $T_0$ et $T_{20}$ à la courbe, aux dates $0$ et $20$ min, coupent l’axe des temps à $25$ min et à $45$ min. En déduire la vitesse volumique de disparition de la bétanine à ces deux dates.',
    '3. Montrer que la vitesse volumique est proportionnelle à $[\\mathrm{B}]$. La dégradation suit-elle une loi de vitesse d’ordre 1 ? Calculer sa constante de vitesse $k$, puis vérifier la valeur de $t_{1/2}$.',
    '4. Un cuisinier veut garder au moins $80$ % de la bétanine d’une soupe chauffée à $80$ °C. Quelle durée de chauffage ne doit-il pas dépasser ?',
    '1. Sans catalyseur, calculer le temps de demi-réaction de la transformation du dioxyde de carbone. Quel pourcentage du dioxyde de carbone est transformé pendant la traversée d’un capillaire ? Conclure.',
    '2. Calculer la constante de vitesse en présence de l’enzyme, puis la durée nécessaire pour transformer $99$ % du dioxyde de carbone. L’enzyme suffit-elle ?',
    '3. Montrer que le mécanisme proposé conduit à l’équation de la réaction. Identifier le catalyseur et les intermédiaires réactionnels, en justifiant.',
    '4. Dans l’acte 1, l’atome d’oxygène de l’ion hydroxyde se lie à l’atome de carbone de $\\mathrm{CO_2}$. À l’aide des électronégativités, identifier le site donneur et le site accepteur de doublet d’électrons, puis représenter les flèches courbes de l’acte 1.',
    '1. Montrer, à l’aide du document 4, que la concentration du saccharose est divisée par deux toujours au bout de la même durée. Que peut-on en conclure ? Calculer la constante de vitesse $k$ à $60$ °C.',
    '2. Calculer la vitesse volumique de disparition du saccharose à la date $t = 0$, puis à la date $t = 40$ min. En déduire la vitesse volumique d’apparition du glucose à ces deux dates.',
    '3. Montrer que l’ion $\\mathrm{H^+}$ est un catalyseur de la transformation. Représenter les flèches courbes des actes 1 et 3, en précisant à chaque fois le site donneur et le site accepteur de doublet d’électrons.',
    '4. Le pâtissier veut transformer au moins $90$ % du saccharose en moins d’une heure, en chauffant le moins possible. Quelle température doit-il choisir parmi $60$ °C, $70$ °C et $80$ °C ? Justifier par un calcul.',
]
TITRES_QUESTIONS = [
    'Le temps de demi-réaction à 20 °C',
    'L’effet de la température',
    'Les vitesses au début de l’expérience',
    'La durée d’éclairage',
    'Concentration initiale et demi-réaction',
    'Les vitesses par les tangentes',
    'La loi de vitesse',
    'Une soupe qui garde sa couleur',
    'Sans l’enzyme',
    'Avec l’enzyme',
    'Le mécanisme',
    'Les flèches courbes de l’acte 1',
    'Une loi d’ordre 1',
    'Les vitesses volumiques',
    'Le rôle de l’acide et les flèches courbes',
    'Le choix de la température',
]
ok(re.findall(r"^::: methode\n(.*?)\n:::", CORPS, re.S | re.M) == METHODES, "méthodes ≠ attendues")
ok(re.findall(r"^::: etape (.*)$", CORPS, re.M) == TITRES_ETAPES, "titres des étapes ≠ attendus")
ok(re.findall(r"^(\d+\. .*)$", CORPS, re.M) == QUESTIONS_POSEES, "questions posées ≠ attendues")
ok(re.findall(r"^#### Question \d+ : (.*)$", CORPS, re.M) == TITRES_QUESTIONS, "titres des questions corrigées ≠ attendus")
ok(len(METHODES) == len(QUESTIONS_POSEES) == 16 and len(TITRES_ETAPES) >= 32, "16 méthodes, au moins 32 étapes, 16 questions")


def G_(v, u=None):
    if u is None:
        return Grandeur(F(v), F(v), None)
    fac, d = UNITES[u]
    return Grandeur(F(v) * fac, F(v), d)


VALEURS = {
    (1, 1): {}, (1, 2): {}, (1, 3): {}, (1, 4): {},
    (2, 1): {}, (2, 2): {}, (2, 3): {"k": G_(K2, "parmin")}, (2, 4): {"k": G_(K2, "parmin")},
    (3, 1): {"k": G_(K3, "pars")}, (3, 2): {"k'": G_(K23, "pars")}, (3, 3): {}, (3, 4): {},
    (4, 1): {"tdemi": G_(H4[T60], "min")}, (4, 2): {"k": G_(K4, "parmin")}, (4, 3): {}, (4, 4): {},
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


CONVERSIONS = [(0, None), (1, None), (2, None), (100, None)]
NOMBRES = {
    1: deux((T0, "degC"), (T20, "degC"), (T40, "degC"), (18, "degC"), (E01, "mmolparL"), (E01 / 2, "mmolparL"), (E01 / 4, "mmolparL"), (E01 / 8, "mmolparL"),
            (H1[T0], "min"), (H1[T20], "min"), (H1[T40], "min"), (4, "h"), (H1[T0] % 60, "min"), (TT1[T20], "min"), (TT1[T40], "min"),
            (V1[T20], "mmolparLparmin"), (V1[T40], "mmolparLparmin"), (arr(E01 / H1[T20], 2), "mmolparLparmin"), (R1, None), (GRAPHE1, "min"),
            (F(GRAPHE1, 2), "min"), (FRAC1, None), (3, None), (D1[T20], "min"), (D1[T40], "min")),
    2: deux((TC2, "degC"), (LAMBDA2, "nm"), (EPS2, None), (M2, None), (A02 / 2, None), (arr(T122, 0), "min"), (B02, "molparL"), (A02 / M2, "molparL"),
            (TT2[0], "min"), (TT2[1], "min"), (20, "min"), (B202, "molparL"), (V02, "molparLparmin"), (V202, "molparLparmin"), (A02 / TT2[0], None),
            (K2, "parmin"), (MV2, None), (MV202, None), (arr(V02 / V202, 1), None), (B02 * 10 ** 6, None), (B202 * 10 ** 6, None), (GARDE2, None),
            (F(GARDE2, 100), None), (arr(T802, 1), "min"), (F(100 - GARDE2, 100), None), (LIN2, "min"))
       + [(d_, "min") for d_ in DATES2] + [(d_, None) for d_ in DATES2] + [(a_, None) for a_ in A2],
    3: deux((TC3, "degC"), (K3, "pars"), (TRAV3, "s"), (FAC3, None), (CHI3["H"], None), (CHI3["C"], None), (CHI3["O"], None), (CHI3["O"] - CHI3["C"], None),
            (arr(T123, 1), "s"), (arr(1 - RESTE3, 3), None), (arr(1 - RESTE3, 3) * 100, None), (arr(RESTE3, 3), None), (arr(RESTE3, 3) * 100, None),
            (K23, "pars"), (arr_sci(T12E3, 1), "s"), (arr_sci(T993, 1), "s"), (PART3, None), (100 - PART3, None), (F(100 - PART3, 100), None), (arr_sci(RAP3, 0), None),
            (arr_sci(2 * arr_sci(T12E3, 1), 1), "s"), (F(100, 4), None), (arr(ln_(100) / LN2, 1), None)),
    4: deux((T60, "degC"), (T70, "degC"), (T80, "degC"), (1850, None), (S04, "molparL"), (S04 / 2, "molparL"), (S04 / 4, "molparL"), (S04 / 8, "molparL"),
            (H4[T60], "min"), (H4[T70], "min"), (H4[T80], "min"), (2 * H4[T60], "min"), (3 * H4[T60], "min"), (K4, None), (arr_sci(K4, 2), "parmin"),
            (arr_sci(V04, 2), "molparLparmin"), (arr_sci(V404, 2), "molparLparmin"), (arr_sci(2 * arr_sci(V04, 2), 2), "molparLparmin"), (arr(N4, 2), None),
            (arr(D4[T60], 0), "min"), (arr(D4[T70], 1), "min"), (D4[T80], "min"), (PART4, None), (100 - PART4, None), (LIM4, "min"), (4, None), (100 - F(100, 4), None))
       + [(d_, "min") for d_ in DATES4] + [(d_, None) for d_ in DATES4] + [(s_, "molparL") for s_ in S4] + [(s_, None) for s_ in S4],
}


def sans_mathrm(t):
    """Formules chimiques effacées (indices et charges ne sont pas des nombres de l'exercice)."""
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
    zone = re.sub(r"questions? \d(?: et \d)?|document \d|exercice \d|actes? \d(?: et \d)?|ordre 1\b", " ", zone)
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


LUS_MIN = {1: 149, 2: 110, 3: 90, 4: 139}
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
LIENS = ("Les [exercices corrigés sur le logarithme népérien](/ressources-gratuites/exercices-corriges/logarithme-terminale/) entraînent au calcul avec "
         "$\\ln$, utilisé dans les exercices 2 à 4, les [exercices corrigés sur les équations différentielles]"
         "(/ressources-gratuites/exercices-corriges/equations-differentielles-terminale/) résolvent l’équation $y' = ay$, dont la loi de vitesse d’ordre 1 "
         "est un exemple, et les [exercices corrigés sur le pH et les acides-bases](/ressources-gratuites/exercices-corriges-physique-chimie/"
         "ph-acides-bases-terminale/) reprennent l’ion hydrogénocarbonate de l’exercice 3.")
ok(LIENS in CORPS, "paragraphe des liens : texte des liens")
ok(not re.findall(r"\b(Seconde|2de|Première|1re|Terminale|\de)\b", CORPS.replace(LIENS, "")), "classes citées dans la page")
ok("\\ln" in CO[2] + CO[3] + CO[4] and "\\ln" not in CO[1] and "HCO_3^-" in EN[3], "liens : ln dans les exercices 2 à 4, ion hydrogénocarbonate dans l’exercice 3")
# ordres de grandeur écrits en lettres
ok("environ trois fois plus rapide" in CO[1] and R1 == 3 and "dix mille fois trop grande" in CO[2] and (A02 / M2) / B02 == 10 ** 4
   and "environ deux cents fois moins" in CO[3] and arr_sci(RAP3, 0) == 200 and "la vitesse est divisée par deux" in CO[4] and V04 / V404 == 2,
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
    'concentration-de-e-dans-trois-batons': ['$0$', '$60$', '$120$', '$180$', '$240$', '$300$', '$360$', '$0$', '$10$', '$20$', '$30$', '$40$',
                                             '$50$', '$60$', '$t$ (min)', '$[\\mathrm{E}]$ (mmol/L)', '$T_{40}$', '$T_{20}$', 'eau à $0$ °C',
                                             'eau à $20$ °C', 'eau à $40$ °C'],
    'temps-de-demi-reaction-a-20-degres': ['$0$', '$90$', '$180$', '$270$', '$360$', '$0$', '$10$', '$20$', '$30$', '$40$', '$50$', '$60$',
                                           '$t$ (min)', '$[\\mathrm{E}]$ (mmol/L)', '$[\\mathrm{E}] = 30$ mmol/L, moitié de $60$ mmol/L',
                                           '$t_{1/2} = 90$ min', 'bain à $20$ °C'],
    'temps-de-demi-reaction-selon-la-temperature': ['$0$ °C', '$270$ min', '$20$ °C', '$90$ min', '$40$ °C', '$30$ min', '$\\div\\, 3$',
                                                    '$\\div\\, 3$', '$t_{1/2}$ divisé par $3$ tous les $20$ °C'],
    'tangentes-a-l-origine': ['$0$', '$30$', '$60$', '$90$', '$120$', '$150$', '$0$', '$10$', '$20$', '$30$', '$40$', '$50$', '$60$', '$t$ (min)',
                              '$[\\mathrm{E}]$ (mmol/L)', '$\\approx 130$', '$\\approx 43$', '$T_{40}$', '$T_{20}$',
                              'à $20$ °C : $v \\approx 60 / 130 \\approx 0{,}46$ mmol·L$^{-1}$·min$^{-1}$',
                              'à $40$ °C : $v \\approx 60 / 43 \\approx 1{,}4$ mmol·L$^{-1}$·min$^{-1}$'],
    'concentration-divisee-par-deux': ['$0$', '$90$', '$180$', '$270$', '$360$', '$0$', '$15$', '$30$', '$45$', '$60$', '$t$ (min)',
                                       '$[\\mathrm{E}]$ (mmol/L)', '$7{,}5$', '$\\div\\, 2$', '$\\div\\, 2$', '$\\div\\, 2$',
                                       'huitième : $7{,}5$ mmol/L', 'éclairage utile : $3\\,t_{1/2} = 270$ min'],
    'absorbance-de-la-betanine': ['$0$', '$10$', '$20$', '$30$', '$40$', '$50$', '$60$', '$0$', '$0{,}2$', '$0{,}4$', '$0{,}6$', '$0{,}8$',
                                  '$1{,}0$', '$1{,}2$', '$t$ (min)', '$A$', '$T_0$', '$T_{20}$'],
    'demi-reaction-de-la-betanine': ['$0$', '$10$', '$20$', '$30$', '$40$', '$50$', '$60$', '$0$', '$0{,}2$', '$0{,}4$', '$0{,}6$', '$0{,}8$',
                                     '$1{,}0$', '$1{,}2$', '$t$ (min)', '$A$', '$\\dfrac{A_0}{2} = 0{,}600$', '$t_{1/2} \\approx 17$ min',
                                     '$[\\mathrm{B}]_0 = 1{,}200 / (6{,}0 \\times 10^{4}) = 2{,}0 \\times 10^{-5}$ mol/L'],
    'vitesses-par-les-tangentes': ['$0$', '$10$', '$20$', '$30$', '$40$', '$50$', '$60$', '$0$', '$0{,}2$', '$0{,}4$', '$0{,}6$', '$0{,}8$',
                                   '$1{,}0$', '$1{,}2$', '$1{,}4$', '$t$ (min)', '$A$', '$25$ min', '$1{,}200$', '$25$ min', '$0{,}539$',
                                   '$T_0$ : $v_0 = 8{,}0 \\times 10^{-7}$ mol·L$^{-1}$·min$^{-1}$',
                                   '$T_{20}$ : $v_{20} = 3{,}6 \\times 10^{-7}$ mol·L$^{-1}$·min$^{-1}$'],
    'vitesse-proportionnelle-a-la-concentration': ['$0$', '$5$', '$10$', '$15$', '$20$', '$25$', '$0$', '$2$', '$4$', '$6$', '$8$', '$10$',
                                                   '$[\\mathrm{B}]$ ($10^{-6}$ mol/L)', '$v$ ($10^{-7}$ mol·L$^{-1}$·min$^{-1}$)', '$t = 0$',
                                                   '$t = 20$ min', '$k = 0{,}040$ min$^{-1}$'],
    'duree-pour-garder-80-pour-cent': ['$0$', '$5$', '$10$', '$15$', '$20$', '$0$', '$20$', '$40$', '$60$', '$80$', '$100$', '$t$ (min)',
                                       'bétanine restante (\\%)', 'il reste $80$ \\% de la bétanine', '$t \\approx 5{,}6$ min'],
    'capillaire-et-globules-rouges': ['cellule de muscle', '$\\mathrm{CO_2}$', '$\\mathrm{CO_2}$', '$\\mathrm{CO_2}$', '$\\mathrm{CO_2}$',
                                      'globule rouge, qui contient l’anhydrase carbonique', 'sang : traversée du capillaire en $1{,}0$ s',
                                      'schéma sans échelle'],
    'dioxyde-de-carbone-restant-sans-enzyme': ['$0$', '$5$', '$10$', '$15$', '$20$', '$0$', '$20$', '$40$', '$60$', '$80$', '$100$', '$t$ (s)',
                                               '$\\mathrm{CO_2}$ restant (\\%)', '$t_{1/2} \\approx 6{,}9$ s',
                                               '$90{,}5$ \\% restant, soit $9{,}5$ \\% transformés', 'de $0$ à $1{,}0$ s : traversée du capillaire'],
    'durees-avec-et-sans-enzyme': ['$10^{-4}$', '$10^{-3}$', '$10^{-2}$', '$10^{-1}$', '$1$', '$10^{1}$', '$10^{2}$',
                                   'durée (s), échelle logarithmique', 'avec l’enzyme', "$t'_{1/2} \\approx 6{,}9 \\times 10^{-4}$ s",
                                   '$99$ \\% : $4{,}6 \\times 10^{-3}$ s', 'traversée du capillaire : $1{,}0$ s', '$t_{1/2} \\approx 6{,}9$ s',
                                   'sans enzyme', 'environ $2 \\times 10^{2}$ fois moins'],
    'cycle-de-l-anhydrase-carbonique': ['$\\mathrm{E{-}HO^-}$', '$\\mathrm{E{-}HCO_3^-}$', '$\\mathrm{E{-}H_2O}$', 'acte 1 :',
                                        'fixe $\\mathrm{CO_2}$', 'acte 2 :', 'l’eau entre,', '$\\mathrm{HCO_3^-}$ sort', 'acte 3 :',
                                        'libère $\\mathrm{H^+}$', 'catalyseur : consommé puis régénéré', 'intermédiaire', 'intermédiaire'],
    'fleches-courbes-acte-1': ['$\\mathrm{O}$', '$\\mathrm{C}$', '$\\mathrm{O}$', '$\\mathrm{O}$', '$\\mathrm{H}$', '$\\ominus$', '$\\mathrm{E}$',
                               '$\\delta^+$', '$\\delta^-$', '$\\delta^-$', 'site accepteur :', 'atome C, $\\delta^+$', 'site donneur :',
                               'doublet non liant de O', '$\\chi(\\mathrm{O}) - \\chi(\\mathrm{C}) = 3{,}44 - 2{,}55 = 0{,}89$'],
    'saccharose-glucose-et-fructose': ['$\\mathrm{O}$', 'saccharose', '$+$', '$\\mathrm{H_2O}$', 'eau', 'acide, chauffage', 'glucose', '$+$',
                                       'fructose'],
    'demi-reactions-successives-du-saccharose': ['$0$', '$20$', '$40$', '$60$', '$80$', '$100$', '$120$', '$0$', '$0{,}1$', '$0{,}2$', '$0{,}3$',
                                                 '$0{,}4$', '$0{,}5$', '$0{,}6$', '$0{,}7$', '$0{,}8$', '$t$ (min)', '$[\\mathrm{S}]$ (mol/L)',
                                                 '$\\div\\, 2$', '$40$ min', '$\\div\\, 2$', '$40$ min', '$\\div\\, 2$', '$40$ min'],
    'vitesses-du-saccharose': ['$0$', '$20$', '$40$', '$60$', '$80$', '$100$', '$120$', '$0$', '$0{,}1$', '$0{,}2$', '$0{,}3$', '$0{,}4$', '$0{,}5$',
                               '$0{,}6$', '$0{,}7$', '$0{,}8$', '$t$ (min)', '$[\\mathrm{S}]$ (mol/L)', '$T_0$', '$T_{40}$',
                               'à $t = 0$ : $v_0 \\approx 1{,}39 \\times 10^{-2}$ mol·L$^{-1}$·min$^{-1}$',
                               'à $t = 40$ min : $v_{40} \\approx 6{,}93 \\times 10^{-3}$ mol·L$^{-1}$·min$^{-1}$'],
    'fleches-courbes-actes-1-et-3': ['acte 1', '$\\mathrm{R}$', '$\\mathrm{O}$', "$\\mathrm{R'}$", '$+$', '$\\mathrm{H^+}$',
                                     "$\\longrightarrow \\mathrm{[R{-}OH{-}R']^+}$",
                                     'donneur : doublet non liant de O ; accepteur : $\\mathrm{H^+}$', 'acte 3', '$\\mathrm{H}$', '$\\mathrm{O}$',
                                     '$\\mathrm{H}$', '$\\mathrm{C}$', '$\\oplus$', '$+$', '$\\mathrm{R^+}$ (partie fructose)',
                                     '$\\longrightarrow \\mathrm{[R{-}OH_2]^+}$',
                                     'donneur : doublet non liant de O ; accepteur : C de $\\mathrm{R^+}$'],
    'duree-pour-inverser-90-pour-cent': ['$60$ °C : $133$ min', '$70$ °C : $46{,}5$ min', '$80$ °C : $16{,}6$ min', 'une heure : $60$ min', '$0$',
                                         '$30$', '$60$', '$90$', '$120$', '$150$', 'durée (min)', '$70$ °C : la plus basse température qui convient'],
    'carte-exercices-cinetique-chimique': ['Cinétique chimique', 'Exercices corrigés · Terminale', 'Le bâton lumineux',
                                           'La couleur de la betterave à la cuisson', 'L’enzyme qui transforme le dioxyde de carbone',
                                           'Type bac : le sucre inverti des pâtissiers'],
}
ok(list(TEXTES) == noms_fig, "figures : liste ou ordre ≠ TEXTES")
for nom, attendus in TEXTES.items():
    ok(textes(code.get(nom, "")) == attendus, f"{nom} : textes du schéma ≠ attendus ({textes(code.get(nom, ''))[:4]}…)")
T_ = TEXTES
CODE = [code.get(n_, "") for n_ in noms_fig] + [""] * (21 - len(noms_fig))
NOM = noms_fig + [""] * (21 - len(noms_fig))


def dans_texte(i, morceau):
    ok(morceau in T_.get(NOM[i], []), f"{NOM[i]} : texte « {morceau} » absent ou faux")


# --- textes des schémas recalculés
for i, m_ in ((1, f"$[\\mathrm{{E}}] = {fr(E01 / 2)}$ mmol/L, moitié de ${fr(E01)}$ mmol/L"), (1, f"$t_{{1/2}} = {fr(H1[T20])}$ min"),
              (1, f"bain à ${T20}$ °C"), (2, f"${fr(H1[T0])}$ min"), (2, f"${fr(H1[T20])}$ min"), (2, f"${fr(H1[T40])}$ min"),
              (2, f"$t_{{1/2}}$ divisé par ${fr(H1[T20] / H1[T40])}$ tous les ${T20 - T0}$ °C"), (3, f"$\\approx {fr(TT1[T20])}$"), (3, f"$\\approx {fr(TT1[T40])}$"),
              (3, f"à ${T20}$ °C : $v \\approx {fr(E01)} / {fr(TT1[T20])} \\approx {fr(V1[T20], 2)}$ mmol·L$^{{-1}}$·min$^{{-1}}$"),
              (3, f"à ${T40}$ °C : $v \\approx {fr(E01)} / {fr(TT1[T40])} \\approx {fr(V1[T40], 1)}$ mmol·L$^{{-1}}$·min$^{{-1}}$"),
              (4, f"huitième : ${fr(E01 / FRAC1)}$ mmol/L"), (4, f"éclairage utile : $3\\,t_{{1/2}} = {fr(D1[T20])}$ min"),
              (6, f"$\\dfrac{{A_0}}{{2}} = {fr(A02 / 2, 3)}$"), (6, f"$t_{{1/2}} \\approx {fr(arr(T122, 0))}$ min"),
              (6, f"$[\\mathrm{{B}}]_0 = {fr(A02, 3)} / ({sci(EPS2, 1)}) = {sci(B02, 1)}$ mol/L"), (7, f"${TT2[0]}$ min"), (7, f"${fr(A02, 3)}$"),
              (7, f"${TT2[1] - 20}$ min"), (7, f"${fr(A2[2], 3)}$"), (7, f"$T_0$ : $v_0 = {sci(V02, 1)}$ mol·L$^{{-1}}$·min$^{{-1}}$"),
              (7, f"$T_{{20}}$ : $v_{{20}} = {sci(V202, 1)}$ mol·L$^{{-1}}$·min$^{{-1}}$"), (8, f"$k = {fr(K2, 3)}$ min$^{{-1}}$"),
              (9, f"il reste ${GARDE2}$ \\% de la bétanine"), (9, f"$t \\approx {fr(arr(T802, 1), 1)}$ min"),
              (10, f"sang : traversée du capillaire en ${fr(TRAV3, 1)}$ s"), (11, f"$t_{{1/2}} \\approx {fr(arr(T123, 1), 1)}$ s"),
              (11, f"${fr(arr(RESTE3, 3) * 100, 1)}$ \\% restant, soit ${fr(arr(1 - RESTE3, 3) * 100, 1)}$ \\% transformés"),
              (11, f"de $0$ à ${fr(TRAV3, 1)}$ s : traversée du capillaire"), (12, f"$t'_{{1/2}} \\approx {sci(arr_sci(T12E3, 1), 1)}$ s"),
              (12, f"${PART3}$ \\% : ${sci(arr_sci(T993, 1), 1)}$ s"), (12, f"traversée du capillaire : ${fr(TRAV3, 1)}$ s"),
              (12, f"$t_{{1/2}} \\approx {fr(arr(T123, 1), 1)}$ s"), (12, f"environ ${sci(RAP3, 0)}$ fois moins"),
              (14, f"$\\chi(\\mathrm{{O}}) - \\chi(\\mathrm{{C}}) = {fr(CHI3['O'], 2)} - {fr(CHI3['C'], 2)} = {fr(CHI3['O'] - CHI3['C'], 2)}$"),
              (17, f"à $t = 0$ : $v_0 \\approx {sci(V04, 2)}$ mol·L$^{{-1}}$·min$^{{-1}}$"),
              (17, f"à $t = {fr(H4[T60])}$ min : $v_{{{fr(H4[T60])}}} \\approx {sci(V404, 2)}$ mol·L$^{{-1}}$·min$^{{-1}}$"),
              (19, f"${T60}$ °C : ${fr(arr(D4[T60], 0))}$ min"), (19, f"${T70}$ °C : ${fr(arr(D4[T70], 1), 1)}$ min"), (19, f"${T80}$ °C : ${fr(D4[T80], 1)}$ min"),
              (19, f"une heure : ${LIM4}$ min"), (19, f"${CHOIX4}$ °C : la plus basse température qui convient")):
    dans_texte(i, m_)
ok(T_.get(NOM[0], [])[-3:] == [f"eau à ${T}$ °C" for T in (T0, T20, T40)] and T_.get(NOM[16], []).count(f"${fr(H4[T60])}$ min") == 3,
   "légende des bains ; trois durées de 40 min")
# les images des énoncés ne donnent pas les réponses
REPONSES = {
    NOM[0]: ["90", "270", "130", "43", "0,46", "0{,}46", "1,4", "1{,}4", "t_{1/2}", "t₁/₂", "demi", "7,5", "7{,}5", "huitième", "divisé"],
    NOM[5]: ["17", "2,0", "2{,}0", "10^{-5}", "8,0", "8{,}0", "3,6", "3{,}6", "0,040", "0{,}040", "k =", "5,6", "5{,}6", "0,600", "0{,}600", "demi", "ordre"],
    NOM[10]: ["6,9", "6{,}9", "9,5", "9{,}5", "90,5", "90{,}5", "4,6", "4{,}6", "10^{3}", "10³", "catalyseur", "intermédiaire", "99", "donneur", "accepteur"],
    NOM[15]: ["40", "1,73", "1{,}73", "1,39", "1{,}39", "6,93", "6{,}93", "3,32", "3{,}32", "133", "46,5", "46{,}5", "16,6", "16{,}6", "catalyseur", "ordre"],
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


def sur_droite(seg, x, y, tol=0.003):
    """Le point (x, y) est sur la droite du segment."""
    _, x1, y1, x2, y2 = seg
    return abs((x2 - x1) * (y - y1) - (y2 - y1) * (x - x1)) / math.hypot(x2 - x1, y2 - y1) <= tol


def trace(c_, coul, epais):
    """Traits simples (sans flèche ni pointillé) d'une couleur et d'une épaisseur."""
    return [s_ for s_ in segments(c_) if s_[0] == f"{coul}, line width={epais}pt"]


def pointilles(c_, coul):
    return [s_ for s_ in segments(c_) if s_[0] == f"{coul}, line width=0.6pt, dash pattern=on 2.5pt off 2pt"]


def lecture(c_, coul, pts, quoi):
    """Pointillés de lecture : de l'axe des ordonnées jusqu'au point lu, puis du point jusqu'à l'axe des abscisses."""
    ok(sorted((s_[1], s_[2], s_[3], s_[4]) for s_ in pointilles(c_, coul)) == sorted([R3(0, y, x, y) for x, y in pts] + [R3(x, y, x, 0) for x, y in pts]), quoi)


def points_(c_, coul):
    return [(x, y) for o, x, y, _ in cercles(c_) if o == coul]


BAINS_C = {T0: "cBainFroid", T20: "cBainTiede", T40: "cBainChaud"}
fE = lambda T: (lambda d_: E01 * puiss(2, -F(d_) / H1[T]))                    # noqa: E731
# --- Ex1, énoncé : trois courbes recalculées point par point (0,02 cm/min, 0,06 cm par mmol/L), tangentes à t = 0
X1, Y1 = (lambda v: float(v) * 0.02), (lambda v: float(v) * 0.06)
c_ = CODE[0]
for T, coul in BAINS_C.items():
    cs = courbes(c_, coul)
    ok(len(cs) == 1, f"énoncé Ex1 : une courbe à {T} °C")
    suit(cs[0] if cs else [], X1, lambda d_, T=T: Y1(fE(T)(d_)), [3 * i for i in range(121)], f"énoncé Ex1, courbe à {T} °C")
for T in (T20, T40):
    tg = trace(c_, BAINS_C[T], "0.8")
    ok(len(tg) == 1 and proche(tg[0][1], 0) and proche(tg[0][2], Y1(E01)) and proche(tg[0][3], X1(H1[T] / LN2), 0.0011) and proche(tg[0][4], 0),
       f"énoncé Ex1 : tangente à {T} °C de (0 ; 60) à (t½ / ln 2 ; 0)")
axe(c_, "énoncé Ex1", range(0, 361, 60), X1, range(0, 61, 10), Y1)
# --- Ex1 Q1 : demi-réaction à 20 °C
c_ = CODE[1]
cs = courbes(c_, "cBainTiede")
suit(cs[0] if len(cs) == 1 else [], X1, lambda d_: Y1(fE(T20)(d_)), [3 * i for i in range(121)], "Ex1 Q1, courbe à 20 °C")
ok(points_(c_, "otGreenDark") == [(round(X1(H1[T20]), 3), round(Y1(E01 / 2), 3))], "Ex1 Q1 : point (t½ ; [E]₀ / 2)")
R3 = lambda *v: tuple(round(float(x_), 3) for x_ in v)                     # noqa: E731
ok(sorted((s_[1], s_[2], s_[3], s_[4]) for s_ in pointilles(c_, "otGreenDark")) == sorted([R3(0, Y1(E01 / 2), X1(H1[T20]), Y1(E01 / 2)),
                                                                                           R3(X1(H1[T20]), Y1(E01 / 2), X1(H1[T20]), 0)]), "Ex1 Q1 : pointillés")
axe(c_, "Ex1 Q1", range(0, 361, 90), X1, range(0, 61, 10), Y1)
# --- Ex1 Q2 : barres à la même échelle (0,018 cm/min)
c_ = CODE[2]
for T, coul in BAINS_C.items():
    b_ = pleins(c_, f"{coul}!30")
    ok(len(b_) == 1 and proche(b_[0][1], 0) and proche(b_[0][3], float(H1[T]) * 0.018) and proche(b_[0][4] - b_[0][2], 0.5), f"Ex1 Q2 : barre de {T} °C")
fl_ = fleches(c_, "otGreenDark")
ok(len(fl_) == 2 and all(s_[2] > s_[4] for s_ in fl_), "Ex1 Q2 : deux flèches ÷ 3, de haut en bas")
# --- Ex1 Q3 : tangentes (0,04 cm/min)
c_ = CODE[3]
X3 = lambda v: float(v) * 0.04                                            # noqa: E731
for T in (T20, T40):
    cs = courbes(c_, BAINS_C[T])
    suit(cs[0] if len(cs) == 1 else [], X3, lambda d_, T=T: Y1(fE(T)(d_)), [F(5, 2) * i for i in range(61)], f"Ex1 Q3, courbe à {T} °C")
    tg = trace(c_, BAINS_C[T], "0.8")
    xt = X3(H1[T] / LN2)
    ok(len(tg) == 1 and (tg[0][1], tg[0][2], tg[0][4]) == (0, round(Y1(E01), 3), 0) and proche(tg[0][3], xt, 0.0011), f"Ex1 Q3 : tangente à {T} °C")
    ok(any(proche(x, xt, 0.0011) and y == 0 for x, y in points_(c_, BAINS_C[T])), f"Ex1 Q3 : point d’intersection à {T} °C")
    ok(any(n_[3] == f"$\\approx {fr(TT1[T])}$" and proche(n_[1], xt, 0.0011) for n_ in noeuds(c_)), f"Ex1 Q3 : lecture ≈ {TT1[T]} sous le point")
axe(c_, "Ex1 Q3", range(0, 151, 30), X3, range(0, 61, 10), Y1)
# --- Ex1 Q4 : divisions par deux
c_ = CODE[4]
cs = courbes(c_, "cBainTiede")
suit(cs[0] if len(cs) == 1 else [], X1, lambda d_: Y1(fE(T20)(d_)), [3 * i for i in range(121)], "Ex1 Q4, courbe à 20 °C")
ok(sorted(points_(c_, "cBainTiede")) == sorted((round(X1(n * H1[T20]), 3), round(Y1(E01 / 2 ** n), 3)) for n in range(4)), "Ex1 Q4 : points 60, 30, 15, 7,5")
ok([(s_[1], s_[2], s_[3], s_[4]) for s_ in pointilles(c_, "otGreenDark")] == [R3(0, Y1(E01 / FRAC1), X1(GRAPHE1), Y1(E01 / FRAC1))],
   "Ex1 Q4 : ligne du huitième")
fl_ = fleches(c_, "otGreenDark")
ok(len(fl_) == 1 and fl_[0][1] == fl_[0][3] == round(X1(D1[T20]), 3) and proche(fl_[0][4], Y1(E01 / FRAC1) + 0.12), "Ex1 Q4 : flèche à 270 min")
axe(c_, "Ex1 Q4", range(0, 361, 90), X1, range(0, 61, 15), Y1)
# --- Ex2 : absorbance (0,1 cm/min, 3 cm par unité d'absorbance) ; points du tableau ; tangentes
fA = lambda d_: A02 * puiss(E_, -K2 * F(d_))                                # noqa: E731
X6 = lambda v: float(v) * 0.1                                             # noqa: E731
for i, sy in ((5, 3.0), (6, 3.0), (7, 2.5)):
    c_ = CODE[i]
    cs = courbes(c_, "cBetanine")
    suit(cs[0] if len(cs) == 1 else [], X6, lambda d_, sy=sy: float(fA(d_)) * sy, range(61), f"{NOM[i]} : courbe")
    ok(sorted(points_(c_, "cBetanine")) == sorted((round(X6(d_), 3), round(float(a_) * sy, 3)) for d_, a_ in zip(DATES2, A2)), f"{NOM[i]} : points du tableau")
    axe(c_, NOM[i], range(0, 61, 10), X6, [F(2 * j, 10) for j in range(7 if sy == 3.0 else 8)], lambda v, sy=sy: float(v) * sy, yd=1)
    if i != 6:
        t0 = trace(c_, "cTangenteDepart", "0.9")
        t20 = trace(c_, "cTangenteVingt", "0.9")
        ok(len(t0) == 1 and (t0[0][1], t0[0][4]) == (0, 0) and proche(t0[0][2], float(A02) * sy) and proche(t0[0][3], X6(TT2[0])), f"{NOM[i]} : tangente T₀")
        ok(len(t20) == 1 and proche(t20[0][3], X6(TT2[1])) and t20[0][4] == 0 and sur_droite(t20[0], X6(20), float(fA(20)) * sy),
           f"{NOM[i]} : tangente T₂₀ par le point de la courbe à 20 min")
c_ = CODE[6]
ok(points_(c_, "otGreenDark") == [(round(X6(T122), 3), round(float(A02 / 2) * 3, 3))], "Ex2 Q1 : point (t½ ; A₀ / 2)")
lecture(c_, "otGreenDark", [(X6(T122), A02 / 2 * 3)], "Ex2 Q1 : pointillés de lecture")
c_ = CODE[7]
tri = sorted((s_[0].split(",")[0], s_[1], s_[2], s_[3], s_[4]) for s_ in pointilles(c_, "cTangenteDepart") + pointilles(c_, "cTangenteVingt"))
ok(tri == sorted([("cTangenteDepart",) + R3(0, float(A02) * 2.5, X6(TT2[0]), float(A02) * 2.5), ("cTangenteDepart",) + R3(X6(TT2[0]), float(A02) * 2.5, X6(TT2[0]), 0),
                  ("cTangenteVingt",) + R3(X6(20), float(fA(20)) * 2.5, X6(TT2[1]), float(fA(20)) * 2.5),
                  ("cTangenteVingt",) + R3(X6(TT2[1]), float(fA(20)) * 2.5, X6(TT2[1]), 0)]), "Ex2 Q2 : triangles des tangentes")
# --- Ex2 Q3 : v en fonction de [B] (0,2 cm par 10⁻⁶ mol/L, 0,3 cm par 10⁻⁷ mol·L⁻¹·min⁻¹) : droite de pente k par l'origine
c_ = CODE[8]
d8 = trace(c_, "cBetanine", "1.3")
ok(len(d8) == 1 and (d8[0][1], d8[0][2]) == (0, 0) and F(str(round(d8[0][4] / 0.3, 6))) * F(1, 10 ** 7) / (F(str(round(d8[0][3] / 0.2, 6))) * F(1, 10 ** 6)) == K2, "Ex2 Q3 : droite v = k [B]")
for b_, v_, coul in ((B02, V02, "cTangenteDepart"), (B202, V202, "cTangenteVingt")):
    ok(points_(c_, coul) == [(round(float(b_ * 10 ** 6) * 0.2, 3), round(float(v_ * 10 ** 7) * 0.3, 3))] and v_ / b_ == K2, f"Ex2 Q3 : point {coul}")
axe(c_, "Ex2 Q3", range(0, 26, 5), lambda v: v * 0.2, range(0, 11, 2), lambda v: v * 0.3)
# --- Ex2 Q4 : pourcentage restant (0,3 cm/min, 0,03 cm par %)
c_ = CODE[9]
cs = courbes(c_, "cBetanine")
suit(cs[0] if len(cs) == 1 else [], lambda v: float(v) * 0.3, lambda d_: float(100 * puiss(E_, -K2 * d_)) * 0.03, [F(j, 2) for j in range(41)], "Ex2 Q4 : courbe")
ok(points_(c_, "otGreenDark") == [(round(float(T802) * 0.3, 3), round(GARDE2 * 0.03, 3))], "Ex2 Q4 : point (5,6 min ; 80 %)")
lecture(c_, "otGreenDark", [(float(T802) * 0.3, GARDE2 * 0.03)], "Ex2 Q4 : pointillés de lecture")
axe(c_, "Ex2 Q4", range(0, 21, 5), lambda v: v * 0.3, range(0, 101, 20), lambda v: v * 0.03)
# --- Ex3, énoncé : globules rouges dans le capillaire, CO₂ du muscle vers le sang
c_ = CODE[10]
glob = [(float(x), float(y), float(a), float(b)) for x, y, a, b in re.findall(rf"\\draw\[cSang, [^\]]*\] {PT} ellipse \({NBX} and {NBX}\);", c_)]
parois = sorted(s_[2] for s_ in trace(c_, "cSang", "1.0"))
ok(len(glob) == 5 and parois == [1.5, 2.2] and all(1.5 < y - b and y + b < 2.2 for _, y, _, b in glob), "Ex3 énoncé : globules rouges dans le capillaire")
co2 = fleches(c_, "cDioxyde")
ok(len(co2) == 4 and all(0.8 < s_[2] < s_[4] < 1.5 and s_[1] == s_[3] for s_ in co2), "Ex3 énoncé : CO₂ du muscle (y < 0,8) vers le capillaire (y > 1,5)")
ok([(s_[1], s_[3]) for s_ in fleches(c_, "cSang")] == [(0.3, 7.3)], "Ex3 énoncé : sens du sang")
# --- Ex3 Q1 : pourcentage de CO₂ restant (0,3 cm/s, 0,03 cm par %), traversée du capillaire de 0 à 1,0 s
c_ = CODE[11]
cs = courbes(c_, "cDioxyde")
suit(cs[0] if len(cs) == 1 else [], lambda v: float(v) * 0.3, lambda d_: float(100 * puiss(E_, -K3 * d_)) * 0.03, [F(j, 2) for j in range(41)], "Ex3 Q1 : courbe")
ok(points_(c_, "otGreenDark") == [(round(float(T123) * 0.3, 3), 1.5)] and points_(c_, "cSang") == [(round(float(TRAV3) * 0.3, 3), round(float(RESTE3) * 3, 3))]
   and [(r_[1], r_[3]) for r_ in pleins(c_, "cSang!15")] == [(0, float(TRAV3) * 0.3)], "Ex3 Q1 : t½, part restante à 1,0 s, bande de la traversée")
lecture(c_, "otGreenDark", [(float(T123) * 0.3, 1.5)], "Ex3 Q1 : pointillés de lecture")
axe(c_, "Ex3 Q1", range(0, 21, 5), lambda v: v * 0.3, range(0, 101, 20), lambda v: v * 0.03)
# --- Ex3 Q2 : axe logarithmique (1,1 cm par puissance de 10, origine 10⁻⁴ s)
c_ = CODE[12]
XL = lambda v: (float(lg(v)) + 4) * 1.1                                     # noqa: E731
for e_ in range(-4, 3):
    ok(any(n_[3] == ("$1$" if e_ == 0 else f"$10^{{{e_}}}$") and proche(n_[1], (e_ + 4) * 1.1) for n_ in noeuds(c_)), f"Ex3 Q2 : graduation 10^{e_}")
fe = sorted(s_[1] for s_ in fleches(c_, "cEnzyme"))
ok(len(fe) == 2 and proche(fe[0], XL(T12E3), 0.0011) and proche(fe[1], XL(T993), 0.0011), "Ex3 Q2 : t′½ et durée pour 99 % à leur place")
ok([s_[1] for s_ in fleches(c_, "cDioxyde")] == [round(XL(T123), 3)] and [s_[1] for s_ in pointilles(c_, "cSang")] == [round(XL(TRAV3), 3)],
   "Ex3 Q2 : t½ sans enzyme et traversée du capillaire à leur place")
ok([(s_[1], s_[3]) for s_ in cotes(c_)] == [(round(XL(T993), 3), round(XL(TRAV3), 3))] and arr_sci(10 ** ((XL(TRAV3) - XL(T993)) / 1.1), 0) == 200,
   "Ex3 Q2 : cote de 4,6 ms à 1,0 s, environ 2 × 10² fois")
# --- Ex3 Q3 : cycle du catalyseur (E–HO⁻ → E–HCO₃⁻ → E–H₂O → E–HO⁻)
c_ = CODE[13]
boites_ = [(r_[1], r_[2], r_[3], r_[4]) for r_ in rectangles(c_) if r_[0].startswith("cEnzyme,")]
noms_b = [next((n_[3] for n_ in noeuds(c_) if a < n_[1] < b and c < n_[2] < d), "") for a, c, b, d in boites_]
ok(noms_b == ["$\\mathrm{E{-}HO^-}$", "$\\mathrm{E{-}HCO_3^-}$", "$\\mathrm{E{-}H_2O}$"], f"Ex3 Q3 : espèces du cycle {noms_b}")
ACTES3 = re.findall(r"- acte (\d) : \$\\mathrm\{(.*?) \\longrightarrow (.*?)\}\$", EN[3])
ok([a_ for a_, _, _ in ACTES3] == ["1", "2", "3"] and [g_.split(" + ")[0] for _, g_, _ in ACTES3] == [n_[9:-2] for n_ in noms_b], "Ex3 Q3 : un acte par espèce")


def loin(p, b):
    a, c, b2, d = b
    return math.hypot(max(a - p[0], 0, p[0] - b2), max(c - p[1], 0, p[1] - d))


f13 = fleches(c_, "cEnzyme")
ok(len(f13) == 3 and len(boites_) == 3 and all(loin((s_[1], s_[2]), boites_[i]) < 0.15 and loin((s_[3], s_[4]), boites_[(i + 1) % 3]) < 0.15
                                               and loin((s_[1], s_[2]), boites_[(i + 1) % 3]) > 1 for i, s_ in enumerate(f13)), "Ex3 Q3 : flèches dans le sens du cycle")
ok(T_.get(NOM[13], []).count("intermédiaire") == 2 and "catalyseur : consommé puis régénéré" in T_.get(NOM[13], []), "Ex3 Q3 : catalyseur et intermédiaires")
# --- Ex3 Q4 et Ex4 Q3 : schémas de Lewis (liaisons, doublets non liants) et flèches courbes


def atomes_fig(c_):
    return [(n_[3], n_[1], n_[2]) for n_ in noeuds(c_) if "fontsize{12}" in n_[0]]


def doublets(c_, at):
    """Doublets non liants de l'atome placé en at : traits de 0,22 cm, dont le milieu est à 0,27 cm du centre."""
    return [s_ for s_ in trace(c_, "otInk", "1.1") if proche(math.hypot((s_[1] + s_[3]) / 2 - at[0], (s_[2] + s_[4]) / 2 - at[1]), 0.27, 0.002)
            and proche(math.hypot(s_[3] - s_[1], s_[4] - s_[2]), 0.22, 0.002)]


def liaisons(c_, a, b):
    """Traits de liaison entre les atomes a et b (raccourcis de 0,2 cm à chaque bout)."""
    L = math.hypot(b[0] - a[0], b[1] - a[1])
    return [s_ for s_ in trace(c_, "otInk", "1.0") if sur_droite(("", a[0], a[1], b[0], b[1]), (s_[1] + s_[3]) / 2, (s_[2] + s_[4]) / 2, 0.06)
            and proche(math.hypot(s_[3] - s_[1], s_[4] - s_[2]), L - 0.4, 0.002)
            and min(math.hypot(s_[1] - a[0], s_[2] - a[1]), math.hypot(s_[3] - a[0], s_[4] - a[1])) < 0.21
            and min(math.hypot(s_[1] - b[0], s_[2] - b[1]), math.hypot(s_[3] - b[0], s_[4] - b[1])) < 0.21]


def courbes_fl(c_, coul):
    return [tuple(map(float, m.groups())) for m in re.finditer(rf"\\draw\[{coul}, [^\]]*Stealth\[[^\]]*\]\}}\] {PT} \.\. controls {PT} and {PT} \.\. {PT};", c_)]


c_ = CODE[14]
at15 = atomes_fig(c_)
ok([a_[0] for a_ in at15] == ["$\\mathrm{O}$", "$\\mathrm{C}$", "$\\mathrm{O}$", "$\\mathrm{O}$", "$\\mathrm{H}$"], "Ex3 Q4 : atomes O, C, O, O, H")
if len(at15) == 5:
    OA, C15, OB, OH, H15 = [(x, y) for _, x, y in at15]
    ok(len(liaisons(c_, OA, C15)) == len(liaisons(c_, C15, OB)) == 2 and len(liaisons(c_, H15, OH)) == 1 and OA[1] == C15[1] == OB[1], "Ex3 Q4 : O=C=O et H–O")
    ok([len(doublets(c_, p)) for p in (OA, C15, OB, OH, H15)] == [2, 0, 2, 3, 0], "Ex3 Q4 : doublets non liants (2 sur chaque O de CO₂, 3 sur HO⁻)")
    # électrons de valence : CO₂ 4 + 2 × 6 = 16 = 2 × (4 liaisons + 4 doublets non liants) ; HO⁻ 6 + 1 + 1 = 8 = 2 × (1 liaison + 3 doublets)
    ok(2 * (4 + 2 + 2) == 4 + 2 * 6 and 2 * (1 + 3) == 6 + 1 + 1, "Ex3 Q4 : électrons de valence")
    fl15 = courbes_fl(c_, "cDoublet")
    mil = [((s_[1] + s_[3]) / 2, (s_[2] + s_[4]) / 2) for s_ in doublets(c_, OH)]
    ok(len(fl15) == 2 and any(math.hypot(fl15[0][0] - x, fl15[0][1] - y) < 0.1 for x, y in mil) and math.hypot(fl15[0][6] - C15[0], fl15[0][7] - C15[1]) < 0.3,
       "Ex3 Q4 : flèche 1, d’un doublet de l’oxygène de HO⁻ vers le carbone")
    ok(len(fl15) == 2 and C15[0] + 0.2 < fl15[1][0] < OB[0] - 0.2 and abs(fl15[1][1] - C15[1]) < 0.1 and math.hypot(fl15[1][6] - OB[0], fl15[1][7] - OB[1]) < 0.3,
       "Ex3 Q4 : flèche 2, de la liaison C=O vers l’oxygène")
    dd = {n_[3]: (n_[1], n_[2]) for n_ in noeuds(c_) if "delta" in n_[3]}
    ok(len([n_ for n_ in noeuds(c_) if n_[3] == "$\\delta^-$"]) == 2 and dd.get("$\\delta^+$", (0, 0))[0] == C15[0], "Ex3 Q4 : δ+ sur C, δ− sur chaque O")
# --- Ex4, énoncé : saccharose (cycle à 6 côtés du glucose, à 5 côtés du fructose) → glucose + fructose
c_ = CODE[15]
poly = [(m.group(1), len(re.findall(PT, m.group(2)))) for m in re.finditer(r"\\draw\[(c\w+), line width=1\.0pt, fill=c\w+!25, line join=round\] (.*?) -- cycle;", c_)]
ok(sorted(poly) == sorted([("cGlucose", 6), ("cFructose", 5), ("cGlucose", 6), ("cFructose", 5)]), "Ex4 énoncé : deux cycles à 6 côtés, deux à 5 côtés")
ok([(s_[2] > s_[4]) for s_ in fleches(c_, "otInk")] == [True], "Ex4 énoncé : une flèche des réactifs vers les produits")
# --- Ex4 Q1 et Q2 : concentration du saccharose (0,05 cm/min, 4 cm par mol/L)
fS = lambda d_: S04 * puiss(2, -F(d_) / H4[T60])                           # noqa: E731
X17, Y17 = (lambda v: float(v) * 0.05), (lambda v: float(v) * 4)
for i in (16, 17):
    c_ = CODE[i]
    cs = courbes(c_, "cSaccharose")
    suit(cs[0] if len(cs) == 1 else [], X17, lambda d_: Y17(fS(d_)), range(121), f"{NOM[i]} : courbe")
    ok(sorted(points_(c_, "cSaccharose")) == sorted((round(X17(d_), 3), round(Y17(s_), 3)) for d_, s_ in zip(DATES4, S4)), f"{NOM[i]} : points du tableau")
    axe(c_, NOM[i], range(0, 121, 20), X17, [F(j, 10) for j in range(9)], Y17, yd=1)
c_ = CODE[16]
ok(sorted(points_(c_, "otGreenDark")) == sorted((round(X17(n * H4[T60]), 3), round(Y17(S04 / 2 ** n), 3)) for n in range(1, 4))
   and sorted((s_[1], s_[3]) for s_ in cotes(c_)) == [R3(X17(n * H4[T60]), X17((n + 1) * H4[T60])) for n in range(3)], "Ex4 Q1 : trois demi-réactions de 40 min")
lecture(c_, "otGreenDark", [(X17(n * H4[T60]), Y17(S04 / 2 ** n)) for n in range(1, 4)], "Ex4 Q1 : pointillés de lecture")
c_ = CODE[17]
tg = sorted(trace(c_, "cTangenteSirop", "0.9"), key=lambda s_: s_[3])
ok(len(tg) == 2 and (tg[0][1], tg[0][4]) == (0, 0) and proche(tg[0][2], Y17(S04)) and proche(tg[0][3], X17(1 / K4), 0.0011)
   and proche(tg[1][3], X17(H4[T60] + 1 / K4), 0.0011) and tg[1][4] == 0 and sur_droite(tg[1], X17(H4[T60]), Y17(S04 / 2)), "Ex4 Q2 : tangentes à 0 et à 40 min")
ok(sorted(points_(c_, "cTangenteSirop")) == [(0, round(Y17(S04), 3)), (round(X17(H4[T60]), 3), round(Y17(S04 / 2), 3))], "Ex4 Q2 : points de contact")
# --- Ex4 Q3 : actes 1 et 3
c_ = CODE[18]
at19 = atomes_fig(c_)
ok([a_[0] for a_ in at19] == ["$\\mathrm{R}$", "$\\mathrm{O}$", "$\\mathrm{R'}$", "$\\mathrm{H^+}$", "$\\mathrm{H}$", "$\\mathrm{O}$", "$\\mathrm{H}$",
                              "$\\mathrm{C}$"], "Ex4 Q3 : atomes des actes 1 et 3")
if len(at19) == 8:
    R19, O19, RP19, HP19, H1_19, O3_19, H2_19, C19 = [(x, y) for _, x, y in at19]
    ok(len(liaisons(c_, R19, O19)) == len(liaisons(c_, O19, RP19)) == len(liaisons(c_, H1_19, O3_19)) == len(liaisons(c_, O3_19, H2_19)) == 1,
       "Ex4 Q3 : R–O–R′ et H–O–H")
    ok([len(doublets(c_, p)) for p in (O19, O3_19, HP19, C19)] == [2, 2, 0, 0], "Ex4 Q3 : deux doublets non liants sur chaque O, aucun sur H⁺ ni sur C⁺")
    br = [s_ for s_ in trace(c_, "cFructose", "1.0") if proche(math.hypot(s_[1] - C19[0], s_[2] - C19[1]), 0.2, 0.002)]
    ok(len(br) == 3 and any(n_[3] == "$\\oplus$" and proche(math.hypot(n_[1] - C19[0], n_[2] - C19[1]), 0.4) for n_ in noeuds(c_)),
       "Ex4 Q3 : le carbone de R⁺ a trois liaisons et la charge +")
    fl19 = courbes_fl(c_, "cFlecheSucre")
    for (o_, cible, quoi), fl in zip(((O19, HP19, "acte 1 : du doublet de O vers H⁺"), (O3_19, C19, "acte 3 : du doublet de O vers C⁺")), fl19):
        mil = [((s_[1] + s_[3]) / 2, (s_[2] + s_[4]) / 2) for s_ in doublets(c_, o_)]
        ok(any(math.hypot(fl[0] - x, fl[1] - y) < 0.1 for x, y in mil) and math.hypot(fl[6] - cible[0], fl[7] - cible[1]) < 0.3, f"Ex4 Q3 : flèche {quoi}")
    ok(len(fl19) == 2, "Ex4 Q3 : deux flèches courbes")
# --- Ex4 Q4 : durées à la même échelle (0,04 cm/min), une heure marquée
c_ = CODE[19]
bars = [r_ for r_ in rectangles(c_) if "fill=cSaccharose!25" in r_[0] or "fill=otGreen!35" in r_[0]]
ok([("otGreen" in r_[0], r_[1], round(r_[3], 3)) for r_ in bars] == [(T == CHOIX4, 0, round(float(arr(D4[T], 1)) * 0.04, 3)) for T in (T60, T70, T80)],
   "Ex4 Q4 : barres des trois durées, 70 °C en vert")
ok([s_[1] for s_ in pointilles(c_, "otOrange")] == [round(LIM4 * 0.04, 3)] and float(D4[T70]) * 0.04 < LIM4 * 0.04 < float(D4[T60]) * 0.04, "Ex4 Q4 : ligne d’une heure")
for m_ in range(0, 151, 30):
    ok(any(n_[3] == f"${m_}$" and proche(n_[1], m_ * 0.04) for n_ in noeuds(c_)), f"Ex4 Q4 : graduation {m_} min")
# --- carte : titres des exercices, courbes des trois bains
ok([th.strip() if k != "4" else f"Type bac : {th.strip()[0].lower()}{th.strip()[1:]}" for k, th in re.findall(r"^\| (\d) \| ([^|]+) \| [^|]+ \|$", CORPS, re.M)]
   == [t_ for t_ in re.findall(r"\{([^{}]*)\};", CODE[20])][2:6], "carte : titres des exercices")
for T, coul in BAINS_C.items():
    cs = re.findall(rf"\\draw\[{coul}, line width=1.2pt, line join=round\] plot coordinates \{{([^{{}}]*)\}};", CODE[20])
    pts = [(float(x), float(y)) for x, y in re.findall(PT, cs[0])] if len(cs) == 1 else []
    suit(pts, lambda d_: 6.5 + float(d_) / 360 * 2, lambda d_, T=T: 3.75 + float(fE(T)(d_) / E01) * 1.5, [6 * j for j in range(61)], f"carte : courbe à {T} °C")
# une couleur par espèce ou par objet, propre à son exercice (la carte reprend les bains de l'exercice 1)
PROPRES_COUL = {1: {"cBainFroid", "cBainTiede", "cBainChaud"}, 2: {"cBetanine", "cTangenteDepart", "cTangenteVingt"},
                3: {"cDioxyde", "cSang", "cMuscle", "cEnzyme", "cDoublet"}, 4: {"cSaccharose", "cGlucose", "cFructose", "cIonHydrogene", "cFlecheSucre", "cTangenteSirop"}}
DEFINIES = set(re.findall(r"\\definecolor\{(c[A-Z]\w*)\}", FIG.PREAMBULE_EXTRA))
ok(DEFINIES == set().union(*PROPRES_COUL.values()), "couleurs définies = couleurs des exercices")
ok(len(set(re.findall(r"\\definecolor\{c[A-Z]\w*\}\{HTML\}\{(\w{6})\}", FIG.PREAMBULE_EXTRA))) == len(DEFINIES), "couleurs toutes différentes")
for nom, c_ in code.items():
    utilisees = set(re.findall(r"\b(c[A-Z][A-Za-z]*)\b", c_))
    ok(utilisees <= DEFINIES, f"{nom} : couleur inconnue {utilisees - DEFINIES}")
    ex_ = noms_fig.index(nom) // 5 + 1 if nom != INFO["vignette"] else 1
    autres_c = set().union(*(v_ for e_, v_ in PROPRES_COUL.items() if e_ != ex_))
    ok(not utilisees & autres_c, f"{nom} : couleur d’un autre exercice {utilisees & autres_c}")

# --- descriptions des images (exactes)
ALTS_ATTENDUS = [
    'Concentration [E] du réactif E en fonction du temps, de 0 à 360 min, pour trois bâtons lumineux plongés dans l’eau à 0 °C, 20 °C et 40 °C : les trois courbes partent de 60 mmol/L et descendent d’autant plus vite que l’eau est chaude ; les tangentes T₂₀ et T₄₀ sont tracées à la date t = 0',
    'Courbe de [E] à 20 °C : la droite horizontale [E] = 30 mmol/L, moitié de 60 mmol/L, coupe la courbe à la date t = 90 min, le temps de demi-réaction',
    'Trois barres à la même échelle : t₁/₂ = 270 min à 0 °C, 90 min à 20 °C et 30 min à 40 °C ; le temps de demi-réaction est divisé par 3 chaque fois que la température augmente de 20 °C',
    'Les tangentes à la date t = 0 partent de 60 mmol/L : T₂₀ coupe l’axe des temps vers 130 min, d’où v ≈ 0,46 mmol·L⁻¹·min⁻¹ à 20 °C ; T₄₀ le coupe vers 43 min, d’où v ≈ 1,4 mmol·L⁻¹·min⁻¹ à 40 °C, environ trois fois plus',
    'Courbe de [E] à 20 °C : 60, 30, 15 puis 7,5 mmol/L aux dates 0, 90, 180 et 270 min ; la concentration est divisée par deux toutes les 90 min et atteint le huitième de 60 mmol/L à 270 min, fin de l’éclairage utile',
    'Absorbance A de la solution de bétanine à 80 °C en fonction du temps, de 0 à 60 min : sept points mesurés, de 1,200 à 0,109, reliés par une courbe ; la tangente T₀ à la date 0 coupe l’axe des temps à 25 min, la tangente T₂₀ à la date 20 min le coupe à 45 min',
    'Courbe de l’absorbance : la moitié de A₀ = 1,200, c’est-à-dire 0,600, est atteinte vers t = 17 min ; [B]₀ = 1,200 / (6,0 × 10⁴) = 2,0 × 10⁻⁵ mol/L',
    'Les deux tangentes et leurs triangles : T₀ descend de A = 1,200 en 25 min, d’où v₀ = 8,0 × 10⁻⁷ mol·L⁻¹·min⁻¹ ; T₂₀ descend de A = 0,539 en 25 min, d’où v₂₀ = 3,6 × 10⁻⁷ mol·L⁻¹·min⁻¹',
    'La vitesse v en fonction de [B] : les points (2,0 × 10⁻⁵ mol/L ; 8,0 × 10⁻⁷ mol·L⁻¹·min⁻¹) et (9,0 × 10⁻⁶ mol/L ; 3,6 × 10⁻⁷ mol·L⁻¹·min⁻¹) sont sur une même droite qui passe par l’origine, de coefficient directeur k = 0,040 min⁻¹',
    'Pourcentage de bétanine restant en fonction du temps à 80 °C, de 0 à 20 min : 100 % au départ, 80 % à la date t ≈ 5,6 min, durée de chauffage à ne pas dépasser',
    'Un capillaire sanguin longe une cellule de muscle : le dioxyde de carbone produit par le muscle passe dans le sang, où les globules rouges contiennent l’anhydrase carbonique ; le sang traverse le capillaire en 1,0 s',
    'Pourcentage de dioxyde de carbone restant sans enzyme, en fonction du temps, de 0 à 20 s : il vaut 50 % à t₁/₂ ≈ 6,9 s ; pendant la traversée du capillaire, de 0 à 1,0 s, il ne descend qu’à 90,5 % : 9,5 % seulement sont transformés',
    'Axe des durées gradué en puissances de 10, de 10⁻⁴ à 10² s : avec l’enzyme, t′₁/₂ ≈ 6,9 × 10⁻⁴ s et 99 % du dioxyde de carbone transformés en 4,6 × 10⁻³ s, bien avant la fin de la traversée du capillaire, 1,0 s ; sans enzyme, t₁/₂ ≈ 6,9 s',
    'Cycle du catalyseur : E–HO⁻ fixe CO₂ et devient E–HCO₃⁻ (acte 1) ; l’eau remplace l’ion HCO₃⁻, libéré, et forme E–H₂O (acte 2) ; E–H₂O libère un ion H⁺ et redonne E–HO⁻ (acte 3) ; E–HO⁻ est le catalyseur, E–HCO₃⁻ et E–H₂O sont des intermédiaires',
    'Acte 1 en schémas de Lewis : une flèche courbe part d’un doublet non liant de l’oxygène de l’ion hydroxyde, fixé sur l’enzyme, et pointe vers l’atome de carbone de CO₂, de charge partielle δ+ ; une seconde flèche part d’une liaison C=O et pointe vers l’atome d’oxygène',
    'Une molécule de saccharose, formée d’une partie glucose et d’une partie fructose liées par un atome d’oxygène, réagit avec l’eau, en présence d’acide et en chauffant, en donnant une molécule de glucose et une molécule de fructose',
    'Concentration du saccharose en fonction du temps à 60 °C, de 0 à 120 min : 0,800, 0,400, 0,200 puis 0,100 mol/L aux dates 0, 40, 80 et 120 min ; chaque division par deux dure 40 min',
    'Courbe de [S] à 60 °C et deux tangentes : à t = 0, la tangente part de 0,800 mol/L, v₀ ≈ 1,39 × 10⁻² mol·L⁻¹·min⁻¹ ; à t = 40 min, elle part de 0,400 mol/L, v₄₀ ≈ 6,93 × 10⁻³ mol·L⁻¹·min⁻¹, deux fois moins',
    'Actes 1 et 3 en schémas de Lewis : dans l’acte 1, la flèche courbe part d’un doublet non liant de l’oxygène de R–O–R′ et pointe vers l’ion H⁺ ; dans l’acte 3, elle part d’un doublet non liant de l’oxygène de l’eau et pointe vers le carbone de R⁺',
    'Durée pour transformer 90 % du saccharose, barres à la même échelle : 133 min à 60 °C, 46,5 min à 70 °C et 16,6 min à 80 °C ; une ligne marque une heure, 60 min : 70 °C est la température la plus basse qui convient',
    'Aperçu : exercices corrigés de cinétique chimique en Terminale, avec la décroissance d’une concentration au cours du temps',
]
ok([f["alt"] for f in INFO["figures"]] == ALTS_ATTENDUS, "descriptions des images ≠ attendues")


def txt(x, d=None):
    return fr(x, d).replace("\\,", " ").replace("{,}", ",")


def txt_sci(x, d):
    m_, e = expo(arr_sci(x, d))
    return f"{txt(m_, d)} × 10{str(e).translate(str.maketrans('-0123456789', '⁻⁰¹²³⁴⁵⁶⁷⁸⁹'))}"


A_ = {f["nom"]: f["alt"] for f in INFO["figures"]}
for i, m_ in ((0, f"de 0 à {GRAPHE1} min, pour trois bâtons lumineux plongés dans l’eau à {T0} °C, {T20} °C et {T40} °C : les trois courbes partent de "
                  f"{txt(E01)} mmol/L"), (0, f"les tangentes T₂₀ et T₄₀ sont tracées à la date t = 0"),
              (1, f"[E] = {txt(E01 / 2)} mmol/L, moitié de {txt(E01)} mmol/L, coupe la courbe à la date t = {txt(H1[T20])} min"),
              (2, f"t₁/₂ = {txt(H1[T0])} min à {T0} °C, {txt(H1[T20])} min à {T20} °C et {txt(H1[T40])} min à {T40} °C ; le temps de demi-réaction est divisé par "
                  f"{txt(H1[T20] / H1[T40])} chaque fois que la température augmente de {T20 - T0} °C"),
              (3, f"partent de {txt(E01)} mmol/L : T₂₀ coupe l’axe des temps vers {txt(TT1[T20])} min, d’où v ≈ {txt(V1[T20], 2)} {TVM} à {T20} °C ; T₄₀ le coupe "
                  f"vers {txt(TT1[T40])} min, d’où v ≈ {txt(V1[T40], 1)} {TVM} à {T40} °C, environ trois fois plus"),
              (4, f"{txt(E01)}, {txt(E01 / 2)}, {txt(E01 / 4)} puis {txt(E01 / 8)} mmol/L aux dates 0, {txt(H1[T20])}, {txt(2 * H1[T20])} et {txt(3 * H1[T20])} min ; la "
                  f"concentration est divisée par deux toutes les {txt(H1[T20])} min et atteint le huitième de {txt(E01)} mmol/L à {txt(D1[T20])} min"),
              (5, f"à {TC2} °C en fonction du temps, de 0 à 60 min : sept points mesurés, de {txt(A2[0], 3)} à {txt(A2[-1], 3)}"),
              (5, f"la tangente T₀ à la date 0 coupe l’axe des temps à {TT2[0]} min, la tangente T₂₀ à la date 20 min le coupe à {TT2[1]} min"),
              (6, f"la moitié de A₀ = {txt(A02, 3)}, c’est-à-dire {txt(A02 / 2, 3)}, est atteinte vers t = {txt(arr(T122, 0))} min ; [B]₀ = {txt(A02, 3)} / "
                  f"({txt_sci(EPS2, 1)}) = {txt_sci(B02, 1)} mol/L"),
              (7, f"T₀ descend de A = {txt(A02, 3)} en {TT2[0]} min, d’où v₀ = {txt_sci(V02, 1)} {TV} ; T₂₀ descend de A = {txt(A2[2], 3)} en {TT2[1] - 20} min, "
                  f"d’où v₂₀ = {txt_sci(V202, 1)} {TV}"),
              (8, f"les points ({txt_sci(B02, 1)} mol/L ; {txt_sci(V02, 1)} {TV}) et ({txt_sci(B202, 1)} mol/L ; {txt_sci(V202, 1)} {TV}) sont sur une même droite qui "
                  f"passe par l’origine, de coefficient directeur k = {txt(K2, 3)} min⁻¹"),
              (9, f"à {TC2} °C, de 0 à 20 min : 100 % au départ, {GARDE2} % à la date t ≈ {txt(arr(T802, 1), 1)} min"),
              (10, f"le sang traverse le capillaire en {txt(TRAV3, 1)} s"),
              (11, f"il vaut 50 % à t₁/₂ ≈ {txt(arr(T123, 1), 1)} s ; pendant la traversée du capillaire, de 0 à {txt(TRAV3, 1)} s, il ne descend qu’à "
                   f"{txt(arr(RESTE3, 3) * 100, 1)} % : {txt(arr(1 - RESTE3, 3) * 100, 1)} % seulement sont transformés"),
              (12, f"avec l’enzyme, t′₁/₂ ≈ {txt_sci(T12E3, 1)} s et {PART3} % du dioxyde de carbone transformés en {txt_sci(T993, 1)} s, bien avant la fin de la "
                   f"traversée du capillaire, {txt(TRAV3, 1)} s ; sans enzyme, t₁/₂ ≈ {txt(arr(T123, 1), 1)} s"),
              (16, f"{txt(S04, 3)}, {txt(S04 / 2, 3)}, {txt(S04 / 4, 3)} puis {txt(S04 / 8, 3)} mol/L aux dates 0, {txt(H4[T60])}, {txt(2 * H4[T60])} et "
                   f"{txt(3 * H4[T60])} min ; chaque division par deux dure {txt(H4[T60])} min"), (16, f"à {T60} °C, de 0 à 120 min"),
              (17, f"à t = 0, la tangente part de {txt(S04, 3)} mol/L, v₀ ≈ {txt_sci(V04, 2)} {TV} ; à t = {txt(H4[T60])} min, elle part de {txt(S04 / 2, 3)} mol/L, "
                   f"v₄₀ ≈ {txt_sci(V404, 2)} {TV}, deux fois moins"),
              (19, f"Durée pour transformer {PART4} % du saccharose, barres à la même échelle : {txt(arr(D4[T60], 0))} min à {T60} °C, {txt(arr(D4[T70], 1), 1)} min "
                   f"à {T70} °C et {txt(D4[T80], 1)} min à {T80} °C ; une ligne marque une heure, {LIM4} min : {CHOIX4} °C est la température la plus basse qui "
                   "convient")):
    ok(m_ in A_.get(NOM[i], ""), f"{NOM[i]} : description « {m_[:60]} » absente ou fausse")
ok(GRAPHE1 == 360 and DATES2[-1] == 60 and DATES4[-1] == 120 and arr(1 - RESTE3, 3) * 100 + arr(RESTE3, 3) * 100 == 100, "descriptions : bornes des graphiques")
FAQ_ATTENDUE = [
    ['Comment calculer un temps de demi-réaction ?',
     'Sur une courbe, on lit la date à laquelle l’avancement atteint la moitié de sa valeur finale ; si le réactif limitant est entièrement consommé, c’est la date où sa concentration vaut la moitié de sa concentration initiale. Pour une loi de vitesse d’ordre 1, on peut aussi le calculer : t₁/₂ = ln 2 / k. Avec k = 0,25 min⁻¹, t₁/₂ = ln 2 / 0,25 ≈ 2,8 min.'],
    ['Comment déterminer une vitesse volumique avec une tangente ?',
     'On trace la tangente à la courbe de concentration à la date voulue, puis on calcule son coefficient directeur avec deux points de cette tangente, pris loin l’un de l’autre. La vitesse volumique de disparition d’un réactif en est l’opposé. Si la tangente à la date 0 part de 0,60 mol/L et coupe l’axe des temps à 7,0 min, v = 0,60 / 7,0 ≈ 8,6 × 10⁻² mol·L⁻¹·min⁻¹.'],
    ['Comment savoir si une réaction suit une loi de vitesse d’ordre 1 ?',
     'Trois tests reviennent au même : la vitesse volumique est proportionnelle à la concentration du réactif, v / [R] reste constant ; le temps de demi-réaction ne dépend pas de la concentration de départ ; ln([R] / c°) est une fonction affine du temps. Une concentration qui passe de 0,64 à 0,32 mol/L en 12 min, puis de 0,32 à 0,16 mol/L en 12 min encore, suit une loi d’ordre 1, de constante k = ln 2 / 12 ≈ 5,8 × 10⁻² min⁻¹.'],
    ['Quels sont les facteurs cinétiques d’une réaction ?',
     'Ce sont les paramètres qui modifient la vitesse d’une réaction : la température, la concentration des réactifs et la présence d’un catalyseur. Une température plus élevée ou des réactifs plus concentrés rendent les chocs efficaces entre entités réactives plus fréquents. Inversement, refroidir brutalement un mélange ralentit tellement la réaction qu’on peut ensuite l’analyser : c’est une trempe.'],
    ['Quelle est la différence entre un catalyseur et un intermédiaire réactionnel ?',
     'Aucun des deux n’apparaît dans l’équation de la réaction, mais pas pour la même raison. Le catalyseur est présent au départ : consommé dans un acte élémentaire, il est régénéré dans un autre, et on le retrouve intact à la fin. L’intermédiaire réactionnel est absent au départ : formé dans un acte élémentaire, il est consommé dans un autre, et il n’existe que pendant la transformation.'],
    ['Comment représenter une flèche courbe dans un mécanisme réactionnel ?',
     'Une flèche courbe représente le déplacement d’un doublet d’électrons : elle part d’un doublet non liant ou d’une liaison, et pointe vers un site accepteur, un atome qui porte une charge positive, entière ou partielle. Quand une molécule d’eau capte un ion H⁺ pour former l’ion H₃O⁺, la flèche part d’un doublet non liant de l’atome d’oxygène et pointe vers l’ion H⁺, jamais l’inverse.'],
]
ok(INFO["faq"] == FAQ_ATTENDUE, "FAQ ≠ attendue")
# exemples de la FAQ recalculés : t½ = ln 2 / 0,25 ; v = 0,60 / 7,0 ; 0,64 → 0,32 → 0,16 en 12 min chaque fois, k = ln 2 / 12
ok(arr(LN2 / F("0.25"), 1) == F("2.8") and arr_sci(F("0.60") / F("7.0"), 1) == F("8.6e-2") and F("0.64") / 2 == F("0.32") and F("0.32") / 2 == F("0.16")
   and arr_sci(LN2 / 12, 1) == F("5.8e-2"), "FAQ : exemples recalculés")
PLAT = re.sub(r"\\[,;]", " ", CORPS.replace("{,}", ",")).replace("$", "")
# exemples de la FAQ absents des exercices
for deja in ("0,25", "2,8", "0,60", "7,0", "8,6", "0,64", "0,32", "0,16", "5,8"):
    ok(not re.search(rf"(?<![\w,]){re.escape(deja)}(?![\w,])", PLAT), f"exemple de la FAQ repris dans les exercices : {deja}")
ok("H_3O^+" not in CORPS and "trempe" not in CORPS, "exemples de la FAQ (ion oxonium, trempe) absents des exercices")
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
ok(INFO["niveaux"] == ["Lycée"] and INFO["theme"] == "Terminale · Cinétique chimique" and INFO.get("section") == "terminale" and "chapitresLies" not in INFO
   and "anciennesAdresses" not in INFO, "niveau, thème et classe")
ok(ICI.parent.name == "exercices-corriges-physique-chimie" and INFO["slug"] == SLUG == "cinetique-chimique-terminale" and INFO["titreCourt"] == "Cinétique chimique",
   "rubrique, adresse et titre court")
ok(INFO["titre"] == "Cinétique chimique : exercices corrigés (Terminale)" and "brevet" not in TEXTE.lower(), "titre ; pas de brevet au lycée")
ok(INFO["titreSeo"] == "Cinétique chimique, demi-réaction, ordre 1 : exercices corrigés", "titre pour les moteurs de recherche")
ok(INFO["chapo"] == "Déterminer un temps de demi-réaction, calculer une vitesse volumique à l’aide d’une tangente, reconnaître une loi de vitesse d’ordre 1, "
   "étudier un facteur cinétique et une catalyse, représenter les flèches courbes d’un mécanisme, puis un exercice type bac sur le sucre inverti : "
   "4 exercices de chimie de Terminale corrigés pas à pas, avec un schéma à chaque question."
   and INFO["resume"] == "4 exercices : demi-réaction, ordre 1, catalyse, type bac", "chapeau et résumé")
ok(INFO["description"] == "4 exercices corrigés de cinétique chimique en Terminale : temps de demi-réaction, vitesse volumique, loi d’ordre 1, catalyse, "
   "flèches courbes, type bac.", "description")
ok(INFO["ordre"] == 19 and INFO["vignette"] == "carte-exercices-cinetique-chimique", "ordre et vignette")
ordres = {json.loads(p_.read_text(encoding="utf-8").split("\n---\n")[0].removeprefix("---\n")).get("ordre")
          for p_ in (FRONT / "contenu" / "exercices-corriges-physique-chimie").glob("*/formulaire.md") if p_.parent.name != SLUG}
ok(INFO["ordre"] not in ordres, f"ordre déjà pris par une autre page ({sorted(o for o in ordres if o is not None)})")
ok(len(INFO["motsCles"]) == len(set(INFO["motsCles"])) >= 10 and INFO["motsCles"][0] == "exercices corrigés cinétique chimique"
   and {"temps de demi-réaction", "vitesse volumique de disparition", "loi de vitesse d’ordre 1", "catalyseur", "mécanisme réactionnel", "flèches courbes",
        "cinétique chimique type bac"} <= set(INFO["motsCles"]), "mots-clés")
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
    '*Temps de demi-réaction, facteur cinétique, vitesse volumique, chocs efficaces · Facile · 15 minutes*',
    '*Suivi par spectrophotométrie, vitesse volumique, loi de vitesse d’ordre 1 · Moyen · 25 minutes*',
    '*Loi de vitesse d’ordre 1, catalyse enzymatique, mécanisme réactionnel, flèches courbes · Moyen · 25 minutes*',
    '*Loi de vitesse d’ordre 1, vitesse volumique, catalyse, flèches courbes · Type bac · 40 minutes*',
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
ok(INFO["liees"] == ["exercices-corriges-physique-chimie/ph-acides-bases-terminale", "exercices-corriges-physique-chimie/tableau-d-avancement-premiere",
                     "exercices-corriges/equations-differentielles-terminale",
                     "exercices-corriges-physique-chimie/decroissance-radioactive-terminale"], "pages liées")
ok("Les [exercices corrigés de décroissance radioactive](/ressources-gratuites/exercices-corriges-physique-chimie/decroissance-radioactive-terminale/) "
   "appliquent la même loi exponentielle à des noyaux radioactifs, avec une demi-vie au lieu d’un temps de demi-réaction." in CORPS,
   "lien dans le texte : exercices corrigés de décroissance radioactive")
for chemin in INFO["liees"]:
    ok((FRONT / "contenu" / chemin / "formulaire.md").exists(), f"page liée introuvable : {chemin}")
ph_ = (FRONT / "contenu" / "exercices-corriges-physique-chimie" / "ph-acides-bases-terminale" / "formulaire.md").read_text(encoding="utf-8")
retour = json.loads(ph_.split("\n---\n")[0].removeprefix("---\n"))
ok(f"exercices-corriges-physique-chimie/{SLUG}" in retour.get("liees", []), "lien retour absent : exercices corrigés sur le pH")
ok(f"Les [exercices corrigés de cinétique chimique](/ressources-gratuites/exercices-corriges-physique-chimie/{SLUG}/) étudient la vitesse des réactions, dont "
   "celle qui forme l’ion hydrogénocarbonate dans le sang." in ph_.split("<!-- optitab:1 -->", 1)[1]
   and ph_.count(f"/exercices-corriges-physique-chimie/{SLUG}/") == 1, "lien dans le texte absent : page sur le pH")
for lien in re.findall(r"\]\((/ressources-gratuites/[^)]*)\)", CORPS):
    ok(lien.endswith("/"), f"lien sans « / » final : {lien}")
    ok((FRONT / "contenu" / lien.removeprefix("/ressources-gratuites/").strip("/") / "formulaire.md").exists(), f"lien mort : {lien}")
ok(len(re.findall(r"\]\((/ressources-gratuites/[^)]*)\)", CORPS)) == 4, "quatre liens dans le texte")
# redirection des anciens chapitres « cinétique chimique » et « mécanismes réactionnels » (Terminale)
retraits = (FRONT / "scripts" / "ressources" / "retraits.mjs").read_text(encoding="utf-8")
bloc_r = re.search(rf"'{SLUG}': \[(.*?)\]", retraits, re.S)
CHAP = {"terminale/cinetique-chimique", "terminale/mecanismes-reactionnels"}
ok(bloc_r is not None and set(re.findall(r"'([^']+)'", bloc_r.group(1))) == CHAP, "retraits.mjs : les chapitres de cinétique ne sont pas redirigés vers la page")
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
ok(len(formules) >= 485, f"formules lues : {len(formules)}")
for f_ in formules:
    ok(not re.search(r"(?<![\\A-Za-z])(imes|frac|dfrac|times|div|approx|text|mathrm|qquad|quad|left|right|sqrt|longrightarrow|ln|cdot|iff|chi|delta|geqslant)\b",
                     f_), f"commande LaTeX sans antislash : {f_[:40]}")
    ok(f_.count("{") == f_.count("}") and len(re.findall(r"\\left(?![a-z])", f_)) == len(re.findall(r"\\right(?![a-z])", f_)),
       f"accolades ou parenthèses déséquilibrées : {f_[:40]}")
# unités : une durée, une vitesse, une concentration ou une constante de vitesse n'est jamais écrite sans son unité dans un encadré « résultat »
UNITES_TXT = r"(?:mol/L|mmol/L|mol·L⁻¹·min⁻¹|mmol·L⁻¹·min⁻¹|min⁻¹|s⁻¹|min|ms|s|h|%|°C|fois)"
AVEC_UNITE = {H1[T20], H1[T0], V1[T20], V1[T40], D1[T40], B02, arr(T122, 0), V02, V202, arr(T802, 1), arr(T123, 1), K23, arr_sci(T993, 1),
              arr_sci(K4, 2), arr_sci(V04, 2), arr_sci(V404, 2), arr(D4[T60], 0), arr(D4[T70], 1), D4[T80]}
for k in sorted(CO):
    for r_ in boites(CO[k], "resultat"):
        for m in re.finditer(r"\$([^$]*\d[^$]*)\$(?!\s*" + UNITES_TXT + r"(?![\w]))", r_):
            nums_ = [t_[1][0] for t_ in jetons(m.group(1)) if t_[0] == "num"]
            ok(not nums_ or nums_[-1] not in AVEC_UNITE, f"Ex{k} : résultat sans unité ({m.group(1)})")
# contextes : pas déjà dans les pages liées, les autres exercices de physique-chimie ni les chapitres du site
CHANTIER = FRONT / "cours" / "format_v1" / "chantier"
chapitres = []
for dossier, num in (("terminale-pc", "435"), ("terminale-pc", "436"), ("terminale-pc", "437"), ("terminale-pc", "433"), ("terminale-pc", "438")):
    d_ = next(CHANTIER.joinpath(dossier).glob(f"{num}_*"), None)
    ok(d_ is not None, f"chapitre {num} introuvable")
    if d_:
        chapitres += [p_.read_text(encoding="utf-8") for p_ in d_.glob("*.txt")]
ok(len(chapitres) >= 15, f"chapitres du site : cours, fiches et exercices lus ({len(chapitres)})")
autres = [(FRONT / "contenu" / chemin / "formulaire.md").read_text(encoding="utf-8") for chemin in INFO["liees"]]
autres += [p_.read_text(encoding="utf-8") for p_ in (FRONT / "contenu" / "exercices-corriges-physique-chimie").glob("*/formulaire.md") if p_.parent.name != SLUG]
autres += [p_.read_text(encoding="utf-8") for p_ in (FRONT / "contenu" / "physique-chimie").glob("*/formulaire.md")]
for autre in autres + chapitres:
    for propre in ("bâton lumineux", "bâtons lumineux", "betterave", "bétanine", "E162", "anhydrase carbonique", "capillaire", "globules rouges", "sucre inverti",
                   "saccharose", "Wilhelmy", "pâtissiers", "fructose", "congélateur"):
        ok(not re.search(rf"(?<![\w]){re.escape(propre)}(?![\w])", autre, re.I), f"contexte déjà présent dans une page voisine ou un chapitre : {propre}")
for mot in ("eau oxygénée", "peroxyde", "iodure", "thiosulfate", "permanganate", "oxalique", "catalase", "pot catalytique", "ozone", "caféine", "saponification",
            "réfrigérateur", "Fehling", "levure", "polarimètre", "tert-butyle", "estérification", "aspirine", "éthylotest"):
    ok(not re.search(rf"(?<![\w-]){re.escape(mot)}(?![\w])", PLAT, re.I), f"contexte repris d’un chapitre du site : {mot}")


# --- chimie : chaque formule écrite en \mathrm (figée), chaque équation équilibrée (atomes et charges), y compris les actes des mécanismes
def mathrm_tous(t):
    res, i = [], 0
    while True:
        i = t.find("\\mathrm{", i)
        if i < 0:
            return res
        j = accolade(t, i + 7)
        res.append(t[i + 8:j])
        i = j + 1


def atomes(f):
    """C_6H_{12}O_6 → (Counter des atomes, charge) ; E (enzyme), R et R' (parties du saccharose) comptent comme des atomes ; [ ] et {-} ignorés."""
    f = f.replace("{-}", "").replace("{=}", "").strip()
    charge = 0
    m = re.search(r"\^\{?(\d*)([+-])\}?$", f)
    if m:
        charge = (int(m.group(1)) if m.group(1) else 1) * (1 if m.group(2) == "+" else -1)
        f = f[:m.start()]
    f = f.replace("[", "").replace("]", "")

    def nombre(t, i):
        m_ = re.match(r"_\{(\d+)\}|_(\d)", t[i:])
        return (int(m_.group(1) or m_.group(2)), i + m_.end()) if m_ else (1, i)

    c, i = Counter(), 0
    while i < len(f):
        m_ = re.match(r"[A-Z][a-z]?'?", f[i:])
        if not m_:
            raise ValueError(f)
        i += m_.end()
        n_, i = nombre(f, i)
        c[m_.group(0)] += n_
    return c, charge


def membre(t):
    tot, q = Counter(), 0
    for terme in t.strip().split(" + "):
        a_, c_ = atomes(terme.strip())
        for e_, v_ in a_.items():
            tot[e_] += v_
        q += c_
    return tot, q


CHIMIE_ATTENDUE = ['B', 'B', 'B', 'B', 'B', 'B', 'B', 'B', 'B', 'B', 'B', 'B', 'B', 'B', 'B', 'B', 'B', 'B', 'B', 'B', 'B', 'B', 'B', 'B', 'B', 'B',
                   'C', 'CO_2', 'CO_2', 'CO_2', 'CO_2', 'CO_2', 'CO_2', 'CO_2 + H_2O \\longrightarrow HCO_3^- + H^+',
                   'CO_2 + H_2O \\longrightarrow HCO_3^- + H^+', 'CO_2 + H_2O \\longrightarrow HCO_3^- + H^+',
                   'C_{12}H_{22}O_{11} + H_2O \\longrightarrow C_6H_{12}O_6 + C_6H_{12}O_6', 'C{=}O', 'C{=}O', 'C{=}O', 'E', 'E', 'E', 'E', 'E', 'E',
                   'E', 'E', 'E', 'E', 'E', 'E', 'E', 'E', 'E', 'E', 'E', 'E', 'E', 'E', 'E', 'E', 'E', 'E', 'E', 'E', 'E', 'E', 'E', 'E{-}HCO_3^-',
                   'E{-}HCO_3^-', 'E{-}HCO_3^-', 'E{-}HCO_3^-', 'E{-}HCO_3^- + H_2O \\longrightarrow E{-}H_2O + HCO_3^-', 'E{-}HO^-', 'E{-}HO^-',
                   'E{-}HO^-', 'E{-}HO^-', 'E{-}HO^-', 'E{-}HO^- + CO_2 \\longrightarrow E{-}HCO_3^-', 'E{-}H_2O', 'E{-}H_2O', 'E{-}H_2O',
                   'E{-}H_2O \\longrightarrow E{-}HO^- + H^+', 'H', 'HCO_3^-', 'H^+', 'H^+', 'H^+', 'H^+', 'H^+', 'H^+', 'H^+', 'H^+', 'H^+', 'H^+',
                   'H^+', 'H^+', 'O', 'O{-}C', 'O{-}H', 'P', 'P', 'R', 'R', 'R', 'R', 'R', 'R', 'R', 'R', 'R', 'R', 'R', 'R', "R'", 'R^+', 'R^+',
                   'R^+', 'R^+ + H_2O \\longrightarrow [R{-}OH_2]^+', "R{-}OH + HO{-}R'", "R{-}O{-}R'", "R{-}O{-}R'",
                   "R{-}O{-}R' + H^+ \\longrightarrow [R{-}OH{-}R']^+", "R{-}O{-}R' + H_2O", 'S', 'S', 'S', 'S', 'S', 'S', 'S', '[R{-}OH_2]^+',
                   '[R{-}OH_2]^+ \\longrightarrow R{-}OH + H^+', "[R{-}OH{-}R']^+", "[R{-}OH{-}R']^+ \\longrightarrow R^+ + HO{-}R'", 'd', 'd', 'd',
                   'd', 'd', 'd', 'd', 'd', 'd', 'd', 'e', 'e', 'e', 'e', 'e', 'e', 'e', 'e', 'e', 'e', 'e', 'e', 'e']
ok(sorted(mathrm_tous(CORPS)) == CHIMIE_ATTENDUE, "formules chimiques écrites dans la page ≠ attendues")
ERREURS_TXT = "\n".join(re.findall(r"^::: attention Erreur fréquente\n(.*?)\n:::", CORPS, re.S | re.M))
HORS_ERREURS = re.sub(r"^::: attention Erreur fréquente\n.*?\n:::", "", CORPS, flags=re.S | re.M)
def jointes(t):
    """Équation coupée sur deux lignes d'un bloc aligned (« &\\mathrm{A} \\\\ &\\longrightarrow \\mathrm{B} ») : relue comme \\mathrm{A \\longrightarrow B}."""
    return re.sub(r"&\\mathrm\{([^$\n]*?)\} \\\\\n&\\longrightarrow \\mathrm\{([^$\n]*?)\}\n", lambda m: "\\mathrm{" + m.group(1) + " \\longrightarrow " + m.group(2) + "}\n", t)


ok(jointes("&\\mathrm{A + B} \\\\\n&\\longrightarrow \\mathrm{C}\n") == "\\mathrm{A + B \\longrightarrow C}\n", "relecture d’une équation coupée")
equations = [e_ for e_ in mathrm_tous(jointes(HORS_ERREURS)) if "\\longrightarrow" in e_]
ok(len(equations) == 12, f"équations lues hors erreurs fréquentes : {len(equations)}")
for e_ in equations:
    g_, d_ = e_.split("\\longrightarrow")
    try:
        ok(membre(g_) == membre(d_), f"équation non équilibrée : {e_}")
    except ValueError:
        ok(False, f"équation illisible : {e_}")
ok(sorted(set(equations)) == sorted({"CO_2 + H_2O \\longrightarrow HCO_3^- + H^+", "C_{12}H_{22}O_{11} + H_2O \\longrightarrow C_6H_{12}O_6 + C_6H_{12}O_6",
                                     "E{-}HO^- + CO_2 \\longrightarrow E{-}HCO_3^-", "E{-}HCO_3^- + H_2O \\longrightarrow E{-}H_2O + HCO_3^-",
                                     "E{-}H_2O \\longrightarrow E{-}HO^- + H^+", "R{-}O{-}R' + H^+ \\longrightarrow [R{-}OH{-}R']^+",
                                     "[R{-}OH{-}R']^+ \\longrightarrow R^+ + HO{-}R'", "R^+ + H_2O \\longrightarrow [R{-}OH_2]^+",
                                     "[R{-}OH_2]^+ \\longrightarrow R{-}OH + H^+", "R{-}O{-}R' + H_2O \\longrightarrow R{-}OH + HO{-}R'"}),
   "équations de la page")
ok(not [e_ for e_ in mathrm_tous(ERREURS_TXT) if "\\longrightarrow" in e_], "pas d’équation dans les erreurs fréquentes")


def somme_actes(actes):
    """Somme des actes élémentaires, espèces communes aux deux membres éliminées : (réactifs, produits)."""
    g_, d_ = Counter(), Counter()
    for a_ in actes:
        gg, dd = a_.split("\\longrightarrow")
        g_.update(x_.strip() for x_ in gg.split(" + "))
        d_.update(x_.strip() for x_ in dd.split(" + "))
    commun = g_ & d_
    return g_ - commun, d_ - commun


ACTES3 = [e_ for _, e_ in re.findall(r"- acte (\d) : \$\\mathrm\{(.*?)\}\$", EN[3])]
ACTES4 = [e_ for _, e_ in re.findall(r"- acte (\d) : \$\\mathrm\{(.*?)\}\$", EN[4])]
ok(somme_actes(ACTES3) == (Counter({"CO_2": 1, "H_2O": 1}), Counter({"HCO_3^-": 1, "H^+": 1})), "Ex3 : la somme des trois actes donne l’équation")
ok(somme_actes(ACTES4) == (Counter({"R{-}O{-}R'": 1, "H_2O": 1}), Counter({"R{-}OH": 1, "HO{-}R'": 1})), "Ex4 : la somme des quatre actes donne l’équation")
# catalyseur : réactif d'un acte et produit d'un acte suivant, absent du bilan ; intermédiaires : produits puis réactifs
for actes_, cata, inter in ((ACTES3, "E{-}HO^-", {"E{-}HCO_3^-", "E{-}H_2O"}), (ACTES4, "H^+", {"[R{-}OH{-}R']^+", "R^+", "[R{-}OH_2]^+"})):
    reac = [[x_.strip() for x_ in a_.split("\\longrightarrow")[0].split(" + ")] for a_ in actes_]
    prod = [[x_.strip() for x_ in a_.split("\\longrightarrow")[1].split(" + ")] for a_ in actes_]
    ok(cata in reac[0] and cata in prod[-1], f"catalyseur {cata} : consommé au premier acte, régénéré au dernier")
    for x_ in inter:
        i_p = next((i for i, p_ in enumerate(prod) if x_ in p_), None)
        i_r = next((i for i, r_ in enumerate(reac) if x_ in r_), None)
        ok(i_p is not None and i_r is not None and i_p < i_r, f"intermédiaire {x_} : formé puis consommé")
# formules brutes : saccharose C₁₂H₂₂O₁₁, glucose et fructose C₆H₁₂O₆ (même formule brute) ; charges des ions
ok(atomes("C_{12}H_{22}O_{11}")[0] == Counter({"C": 12, "H": 22, "O": 11}) and atomes("C_6H_{12}O_6")[0] == Counter({"C": 6, "H": 12, "O": 6})
   and membre("HCO_3^-")[1] == -1 and membre("H^+")[1] == 1 and membre("[R{-}OH_2]^+")[1] == 1, "formules brutes et charges")

STATS_MIN = {'egalites': 63, 'arrondis': 46, 'comparaisons': 3, 'unites': 13, 'symboles': 135, 'nommees': 10, 'logarithmes': 23, 'puissances': 3}
ok(all(stats[k_] >= v_ for k_, v_ in STATS_MIN.items()), f"relations lues : {stats}")
print(f"{controles} contrôles ({stats['egalites']} égalités, {stats['arrondis']} arrondis, {stats['comparaisons']} comparaisons, "
      f"{stats['unites']} avec unités des deux côtés, {stats['symboles']} unités de grandeurs nommées, {stats['nommees']} relations entre grandeurs nommées, "
      f"{stats['logarithmes']} avec un logarithme, {stats['puissances']} avec une puissance de 10 calculée), {len(erreurs)} erreur(s)")
for e_ in erreurs[:40]:
    print("  ✗", e_)
sys.exit(1 if erreurs else 0)
