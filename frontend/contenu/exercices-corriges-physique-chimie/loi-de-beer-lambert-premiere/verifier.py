# -*- coding: utf-8 -*-
"""Vérification de la page « Loi de Beer-Lambert : exercices corrigés (Première) ».

    python -X utf8 contenu/exercices-corriges-physique-chimie/loi-de-beer-lambert-premiere/verifier.py

1. Chaque relation entre grandeurs écrite dans la page, la FAQ, les textes des
   images et les schémas (« = », « ≈ », « < », « > ») est recalculée en
   fractions exactes, AVEC SES UNITÉS (g, mg, L, mL, mol, mol/L, g/L, mg/L,
   g/mol, nm, cm, L·mol⁻¹·cm⁻¹, L/mol, L/mg). Une égalité doit être exacte, un
   « ≈ » l'arrondi au dernier chiffre écrit, une comparaison vraie. Une
   grandeur nommée en tête de chaîne (A, c, c_m, c_dil, c_amp, ε, ℓ, λ, k, m,
   M, n, V, V₀, F…) impose sa dimension : ε ℓ c est une absorbance, sans
   unité ; k c aussi. Dans chaque question, les grandeurs nommées reçoivent
   leur valeur et chaque relation qui les cite est recalculée, produits
   implicites compris (« ε ℓ c », « k c' »), hors erreur fréquente, qui écrit
   exprès des valeurs fausses.
2. Les données sont les mêmes dans les énoncés et dans figures.py, et
   conformes à la réalité (phycocyanine de la spiruline vers 620 nm,
   curcumine vers 425 nm, riboflavine : M = 376 g/mol, ε = 1,22 × 10⁴
   L·mol⁻¹·cm⁻¹ à 445 nm, 1,4 mg par jour ; réactif de Griess vers 540 nm ;
   méthode à la DPD vers 515 nm ; chlore libre de 0,4 à 1,4 mg/L, chlore
   combiné au plus 0,6 mg/L) ; les spectres sont recalculés à 60 chiffres
   (maximum, largeur à mi-hauteur, couleur transmise) ; chaque énoncé, chaque
   étape, chaque résultat et chaque erreur fréquente est réécrit à partir des
   seules données ; chaque nombre écrit dans un exercice est une donnée, un
   résultat ou une conversion de cet exercice.
3. Les schémas sont fidèles : spectres recalculés point par point, lectures
   du maximum, bandes des domaines de couleur, cercle chromatique (couleurs
   complémentaires diamétralement opposées, teinte de chaque couleur à son
   angle, couleur de chaque solution complémentaire de la lumière absorbée),
   faisceau du spectrophotomètre qui traverse la solution, verrerie de la
   dilution (pipette dans le bécher, niveaux et traits de jauge), droites
   d'étalonnage et points, lectures, barres à la même échelle et seuils ;
   textes et descriptions des images exacts ; les images des énoncés ne
   donnent pas les réponses.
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


MASSE, LONG, MOLE, AUTRE1, AUTRE2, AUTRE3 = ((1, 0, 0, 0, 0, 0), (0, 1, 0, 0, 0, 0), (0, 0, 1, 0, 0, 0), (0, 0, 0, 1, 0, 0),
                                          (0, 0, 0, 0, 1, 0), (0, 0, 0, 0, 0, 1))
ZERO = (0, 0, 0, 0, 0, 0)


def dim(*parts):
    return tuple(sum(p[i] * e for p, e in parts) for i in range(6))


VOLUME = dim((LONG, 3))
CONC = dim((MOLE, 1), (LONG, -3))                     # mol/L
CONCM = dim((MASSE, 1), (LONG, -3))                   # g/L, mg/L
MOLAIRE = dim((MASSE, 1), (MOLE, -1))                 # g/mol
EPSDIM = dim((LONG, 2), (MOLE, -1))                   # L·mol⁻¹·cm⁻¹ : coefficient d'absorption molaire
PENTE_MOL = dim((LONG, 3), (MOLE, -1))                # L/mol : ε ℓ, ou k pour une concentration en mol/L
PENTE_MASSE = dim((LONG, 3), (MASSE, -1))             # L/mg : k pour une concentration en masse


UNITES = {"g": (F(1, 1000), MASSE), "mg": (F(1, 10 ** 6), MASSE), "L": (F(1, 1000), VOLUME), "mL": (F(1, 10 ** 6), VOLUME), "mol": (F(1), MOLE),
          "molparL": (F(1000), CONC), "mmolparL": (F(1), CONC), "gparL": (F(1), CONCM), "mgparL": (F(1, 1000), CONCM), "gparmol": (F(1, 1000), MOLAIRE),
          "nm": (F(1, 10 ** 9), LONG), "cm": (F(1, 100), LONG), "Lparmolparcm": (F(1, 10), EPSDIM), "Lparmol": (F(1, 1000), PENTE_MOL),
          "Lparmg": (F(1000), PENTE_MASSE)}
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
    s = s.replace("L·mol⁻¹·cm⁻¹", " Lparmolparcm ")
    s = re.sub(r"\\lambda_\{\\max\}|λ_?max", " lambdamax ", s)
    s = s.replace("\\lambda", " lambda ").replace("λ", " lambda ")
    s = s.replace("\\varepsilon", " eps ").replace("ε", " eps ")
    s = re.sub(r"\\ell(?![a-z])", " ell ", s).replace("ℓ", " ell ")
    s = re.sub(r"(?<![A-Za-z\\])c_m(?![A-Za-z{])", " cmasse ", s)          # concentration en masse (et non le centimètre)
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
    for u_, n_ in (("mmol/L", "mmolparL"), ("mol/L", "molparL"), ("mg/L", "mgparL"), ("g/L", "gparL"), ("g/mol", "gparmol"), ("L/mg", "Lparmg"),
                   ("L/mol", "Lparmol")):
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


SYMB_DIM = {"A": ZERO, "A1": ZERO, "A3": ZERO, "A'": ZERO, "Avert": ZERO, "Ableu": ZERO, "Adil": ZERO, "F": ZERO,
            "c": [CONC, CONCM], "cvert": [CONC, CONCM], "cbleu": [CONC, CONCM], "cdil": CONC, "camp": CONC, "cmasse": CONCM,
            "c0": CONCM, "c1": CONCM, "c'": CONCM, "clibre": CONCM, "ctotal": CONCM, "ccombiné": CONCM,
            "eps": EPSDIM, "ell": LONG, "k": [PENTE_MASSE, PENTE_MOL], "lambda": LONG, "lambdamax": LONG,
            "m": MASSE, "M": MOLAIRE, "n": MOLE, "V": VOLUME, "V0": VOLUME, "V1": VOLUME, "Vfiole": VOLUME, "Vpipette": VOLUME}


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


def dfr(a, b):
    return f"\\dfrac{{{a}}}{{{b}}}"


def al(*lignes):
    """Bloc de calcul centré, aligné sur « & »."""
    return "$$\n\\begin{aligned}\n" + " \\\\\n".join(lignes) + "\n\\end{aligned}\n$$"


def bloc(ligne):
    return f"$$\n{ligne}\n$$"


def gauss(lam, bande, a):
    """Bande d'absorption de figures.py, recalculée à 60 chiffres."""
    centre, largeur = bande
    return F(a) * puiss(E_, -F(F(lam) - centre) ** 2 / (2 * largeur ** 2))


# rappel du cours et conseils : textes relus, lois vérifiées
RAPPEL = boites(CORPS, "rappel")
ok(len(RAPPEL) == 1, "un seul rappel du cours")
pareil(RAPPEL[0] if RAPPEL else "", '- **Absorbance** : un spectrophotomètre mesure l’absorbance $A$ d’une solution à une longueur d’onde $\\lambda$ choisie ; $A$ n’a pas d’unité et augmente avec la quantité de lumière absorbée.\n- **Spectre et couleur** : le spectre d’absorption donne $A$ en fonction de $\\lambda$. Une solution absorbe surtout autour de son maximum d’absorption $\\lambda_{\\max}$ ; elle a la couleur complémentaire de la lumière absorbée, diamétralement opposée sur le cercle chromatique.\n- **Loi de Beer-Lambert** : pour une solution assez diluée, $A = \\varepsilon\\,\\ell\\,c$, où $\\ell$ est l’épaisseur de solution traversée, en cm, $c$ la concentration de l’espèce colorée, en mol/L, et $\\varepsilon$ son coefficient d’absorption molaire, en L·mol⁻¹·cm⁻¹, qui dépend de l’espèce, de $\\lambda$ et du solvant. À $\\lambda$ et $\\ell$ fixées, $A = k\\,c$ : l’absorbance est proportionnelle à la concentration, en quantité de matière ou en masse ; $k$ s’exprime alors en L/mol ou en L/mg.\n- **Dosage par étalonnage** : on mesure l’absorbance de solutions étalons de concentrations connues, on trace la droite d’étalonnage $A = f(c)$, puis on y reporte l’absorbance de la solution à doser.\n- **Dilution** : la quantité de soluté se conserve, $c_0\\,V_0 = c_1\\,V_1$ ; le facteur de dilution $F = \\dfrac{c_0}{c_1} = \\dfrac{V_1}{V_0}$ est supérieur à $1$.\n- **Concentrations** : concentration en masse $c_m = \\dfrac{m}{V}$, en quantité de matière $c = \\dfrac{n}{V}$, reliées par $c_m = c \\times M$.', "rappel du cours")
CONSEIL = boites(CORPS, "conseil")
ok(len(CONSEIL) == 1, "un seul encadré de conseils")
pareil(CONSEIL[0] if CONSEIL else "", '- Les exercices vont du **spectre d’absorption** au **dosage par étalonnage** : les bonbons bleus à la spiruline, la vitamine B2 d’une ampoule buvable, les nitrites d’un bassin aux carpes koï puis, pour finir, un exercice type bac sur le chlore d’une piscine.\n- Cherchez chaque exercice **seul, au brouillon**, puis ouvrez la correction détaillée : elle donne la méthode, chaque étape, le résultat et l’erreur fréquente à éviter.\n- Vérifiez les **unités** avant tout calcul : avec $\\varepsilon$ en L·mol⁻¹·cm⁻¹ et $\\ell$ en cm, la concentration $c$ est en mol/L. L’absorbance n’a pas d’unité.', "conseils de l’introduction")
for morceau in ("$A = \\varepsilon\\,\\ell\\,c$", "$A = k\\,c$", "$A = f(c)$", "$c_0\\,V_0 = c_1\\,V_1$", "$F = \\dfrac{c_0}{c_1} = \\dfrac{V_1}{V_0}$",
                "$c_m = \\dfrac{m}{V}$", "$c = \\dfrac{n}{V}$", "$c_m = c \\times M$", "diamétralement opposée sur le cercle chromatique",
                "en L·mol⁻¹·cm⁻¹", "en L/mol ou en L/mg", "$\\lambda_{\\max}$"):
    ok(morceau in (RAPPEL[0] if RAPPEL else ""), f"rappel : loi « {morceau[:40]} »")
for morceau in ("avec $\\varepsilon$ en L·mol⁻¹·cm⁻¹ et $\\ell$ en cm, la concentration $c$ est en mol/L", "L’absorbance n’a pas d’unité"):
    ok(morceau in (CONSEIL[0] if CONSEIL else ""), f"conseils : « {morceau} »")
# unités de la loi : (L·mol⁻¹·cm⁻¹) × cm × (mol/L) donne un nombre sans unité ; (L/mg) × (mg/L) aussi
ok(dim((UNITES["Lparmolparcm"][1], 1), (UNITES["cm"][1], 1), (UNITES["molparL"][1], 1)) == ZERO
   and UNITES["Lparmolparcm"][0] * UNITES["cm"][0] * UNITES["molparL"][0] == 1
   and dim((UNITES["Lparmg"][1], 1), (UNITES["mgparL"][1], 1)) == ZERO and UNITES["Lparmg"][0] * UNITES["mgparL"][0] == 1, "unités de A = ε ℓ c et de A = k c")

# ---------------------------------------------------------------- Exercice 1 : les bonbons bleus à la spiruline
SPIR, CURC, AB1, AV1, AC1, EAU1, CUVE_ = FIG.EX1_SPIR, FIG.EX1_CURC, F(FIG.EX1_A_BLEU), F(FIG.EX1_A_VERT), F(FIG.EX1_A_CURC), FIG.EX1_EAU, F(FIG.CUVE)
DOM = FIG.EX1_DOMAINES
ok([d_[2] for d_ in DOM] == ["violet", "bleu", "vert", "jaune", "orange", "rouge"] and all(DOM[i][1] == DOM[i + 1][0] for i in range(5))
   and DOM[0][0] == 400 and DOM[-1][1] == 750, "Ex1 : domaines de couleur contigus, de 400 à 750 nm")


def domaine(lam):
    return next(d_[2] for d_ in DOM if d_[0] <= lam < d_[1])


bleu1 = lambda l_: gauss(l_, SPIR, AB1)                                    # noqa: E731
vert1 = lambda l_: gauss(l_, SPIR, AV1) + gauss(l_, CURC, AC1)             # noqa: E731
MI_C = [CURC[0] - CURC[1] * rac(2 * ln_(2)), CURC[0] + CURC[1] * rac(2 * ln_(2))]       # largeur à mi-hauteur
MI_S = [SPIR[0] - SPIR[1] * rac(2 * ln_(2)), SPIR[0] + SPIR[1] * rac(2 * ln_(2))]
BV = FIG.BANDES_VERT
ok(BV[0] == (400, arr(MI_C[1], -1)) and MI_C[0] < 400 and BV[2] == (arr(MI_S[0], -1), arr(MI_S[1], -1)), "Ex1 Q3 : bandes absorbées à mi-hauteur, arrondies à 10 nm")
ok(all(vert1(l_) < F(1, 10) for l_ in range(BV[1][0], BV[1][1] + 1)) and vert1(BV[1][0] - 10) > F(1, 10) and vert1(BV[1][1] + 10) > F(1, 10),
   "Ex1 Q3 : absorbance inférieure à 0,1 de 490 à 550 nm, au-dessus juste en dehors")
ok(domaine(BV[1][0]) == domaine(BV[1][1]) == "vert" and domaine(SPIR[0]) == "orange" and domaine(CURC[0]) == "violet", "Ex1 : vert transmis, orange et violet absorbés")
ok(max(range(400, 751), key=lambda l_: bleu1(l_)) == SPIR[0] and abs(bleu1(SPIR[0]) - AB1) < F(1, 10 ** 40), "Ex1 Q1 : maximum du bonbon bleu à 620 nm, A = 0,72")
ok(abs(vert1(SPIR[0]) - AV1) < F(1, 10 ** 8) and gauss(SPIR[0], CURC, AC1) < F(1, 10 ** 8) and gauss(520, CURC, AC1) < F(5, 1000),
   "Ex1 Q4 : à 620 nm, la curcumine n’absorbe pas ; presque plus rien dès 520 nm")
L550, A550 = 550, arr(bleu1(550), 2)
ok(A550 == F(1, 10) and bleu1(460) < F(1, 10 ** 4) and arr(AB1 / A550, 0) == 7, "Ex1 : lectures des erreurs fréquentes (0,10 à 550 nm, presque rien à 460 nm)")
R1 = AV1 / AB1
# réalité : phycocyanine de la spiruline, maximum vers 615-620 nm (colorant bleu des confiseries) ; curcumine, maximum vers 420-430 nm (jaune)
ok(615 <= SPIR[0] <= 625 and 420 <= CURC[0] <= 430 and AB1 < 1 and AC1 < 1, "Ex1 : données réelles (spiruline, curcumine), absorbances mesurables")
pareil(contexte(1), "Pour colorer ses bonbons sans colorant de synthèse, une confiserie utilise un extrait de spiruline, une micro-algue dont le pigment, la "
       "phycocyanine, est bleu. Ses bonbons verts contiennent le même extrait, mélangé à de la curcumine, le pigment jaune du curcuma.\n\nUne élève dissout "
       f"un bonbon bleu dans ${EAU1}$ mL d’eau, puis un bonbon vert, de même masse, dans ${EAU1}$ mL d’eau. Elle trace au spectrophotomètre le spectre "
       f"d’absorption de chaque solution, dans une cuve de ${fr(CUVE_, 2)}$ cm.\n\n[IMAGE_1]\n\nDonnées : domaines de couleur de la lumière visible.\n\n"
       "| Couleur | Longueurs d’onde (nm) |\n|---|---|\n" + "\n".join(f"| {n_} | de ${a_}$ à ${b_}$ |" for a_, b_, n_, _ in DOM)
       + "\n\nSur le cercle chromatique, deux couleurs complémentaires sont diamétralement opposées : rouge et cyan, jaune et bleu, vert et magenta. "
       "L’orange se trouve entre le rouge et le jaune.", "Ex1 : énoncé")
pareil(posees(1), ["1. Lire la longueur d’onde $\\lambda_{\\max}$ du maximum d’absorption de la solution du bonbon bleu. Dans quel domaine de couleur "
                   "se trouve-t-elle ?",
                   "2. En déduire, à l’aide du cercle chromatique, la couleur de la solution du bonbon bleu.",
                   "3. Expliquer pourquoi la solution du bonbon vert paraît verte.",
                   f"4. En se plaçant à ${SPIR[0]}$ nm, comparer la quantité d’extrait de spiruline dans un bonbon vert et dans un bonbon bleu. Pourquoi "
                   "cette longueur d’onde convient-elle ?"], "Ex1 : questions")
D_OR = next(d_ for d_ in DOM if d_[2] == "orange")
pareil(etapes(1, 1), [f"Le spectre du bonbon bleu n’a qu’une bande. Son sommet est à $A = {fr(AB1, 2)}$, pour $\\lambda_{{\\max}} = {SPIR[0]}$ nm.",
                      f"${D_OR[0]} < {SPIR[0]} < {D_OR[1]}$ : cette longueur d’onde appartient au domaine de l’orange."], "Ex1 Q1 : étapes")
pareil(resultat(1, 1), f"$\\lambda_{{\\max}} = {SPIR[0]}$ nm : la solution du bonbon bleu absorbe surtout la lumière orange.", "Ex1 Q1 : résultat")
pareil(erreur(1, 1), f"Prendre pour $\\lambda_{{\\max}}$ le pied de la bande, vers ${L550}$ nm, dans le vert : l’absorbance n’y vaut qu’environ "
       f"${fr(A550, 2)}$, et ${fr(AB1, 2)} \\div {fr(A550, 2)} \\approx {fr(AB1 / A550, 0)}$ : le sommet absorbe sept fois plus. On lit l’abscisse du sommet.",
       "Ex1 Q1 : erreur fréquente")
ok(domaine(L550) == "vert", "Ex1 Q1 : 550 nm est dans le vert")
pareil(etapes(1, 2), ["L’orange se trouve entre le rouge et le jaune. Le cyan est opposé au rouge, le bleu est opposé au jaune.",
                      "L’opposé de l’orange se trouve donc entre le cyan et le bleu : c’est un bleu-cyan."], "Ex1 Q2 : étapes")
pareil(resultat(1, 2), "La solution du bonbon bleu absorbe l’orange et paraît bleu-cyan, la couleur complémentaire de l’orange : c’est bien la couleur "
       "de la spiruline.", "Ex1 Q2 : résultat")
pareil(erreur(1, 2), "Croire que la solution paraît orange, la couleur qu’elle absorbe. C’est l’inverse : la lumière orange est retenue par la solution. "
       f"Dans le bleu, vers $460$ nm, l’absorbance reste sous ${fr(F(1, 100), 2)}$ : elle est plus de ${fr(AB1, 2)} \\div {fr(F(1, 100), 2)} = {fr(AB1 * 100)}$ fois plus "
       f"petite qu’à ${SPIR[0]}$ nm, et le bleu traverse la cuve jusqu’à l’œil.", "Ex1 Q2 : erreur fréquente")
ok(domaine(460) == "bleu" and bleu1(460) < F(1, 100), "Ex1 Q2 : 460 nm est dans le bleu, où l’absorbance reste sous 0,01")
pareil(etapes(1, 3), [f"Le spectre a deux bandes. La première, due à la curcumine, absorbe le violet et le bleu, de ${BV[0][0]}$ à ${BV[0][1]}$ nm environ. "
                      f"La seconde, due à la spiruline, est centrée sur ${SPIR[0]}$ nm et absorbe l’orange et le rouge, de ${BV[2][0]}$ à ${BV[2][1]}$ nm environ.",
                      f"De ${BV[1][0]}$ à ${BV[1][1]}$ nm, dans le vert, l’absorbance reste inférieure à ${fr(F(1, 10), 1)}$ : la solution laisse passer cette "
                      "lumière."], "Ex1 Q3 : étapes")
ok({domaine(l_) for l_ in range(BV[0][0], BV[0][1])} == {"violet", "bleu"} and {domaine(l_) for l_ in range(BV[2][0], BV[2][1])} == {"jaune", "orange", "rouge"}
   and BV[2][0] + 10 >= next(d_[0] for d_ in DOM if d_[2] == "orange"), "Ex1 Q3 : couleurs absorbées (le jaune n’est touché que sur 10 nm)")
pareil(resultat(1, 3), "La solution du bonbon vert absorbe le violet, le bleu, l’orange et le rouge, et transmet le vert : elle paraît verte. C’est le mélange "
       "d’un pigment jaune, la curcumine, qui absorbe le bleu, et d’un pigment bleu, la spiruline, qui absorbe l’orange et le rouge.", "Ex1 Q3 : résultat")
pareil(erreur(1, 3), f"Appliquer la règle de la couleur complémentaire au seul sommet le plus haut : ${fr(AC1, 2)} > {fr(AV1, 2)}$, le maximum serait celui de "
       f"la curcumine, à ${CURC[0]}$ nm, et la solution paraîtrait jaune comme le curcuma. Avec deux bandes, il faut chercher la lumière transmise : le vert.",
       "Ex1 Q3 : erreur fréquente")
ok(max(range(400, 751), key=lambda l_: vert1(l_)) == CURC[0] and AC1 > AV1, "Ex1 Q3 : le plus haut sommet du bonbon vert est celui de la curcumine")
pareil(etapes(1, 4), [f"À ${SPIR[0]}$ nm, la curcumine n’absorbe pas : son absorbance est déjà presque nulle à $520$ nm. L’absorbance du bonbon vert, "
                      f"${fr(AV1, 2)}$, est due à la seule spiruline, comme celle du bonbon bleu, ${fr(AB1, 2)}$.",
                      "Les deux bonbons sont dissous dans le même volume d’eau :\n"
                      + bloc(f"\\dfrac{{c_{{\\text{{vert}}}}}}{{c_{{\\text{{bleu}}}}}} = \\dfrac{{A_{{\\text{{vert}}}}}}{{A_{{\\text{{bleu}}}}}} = "
                             f"{dfr(fr(AV1, 2), fr(AB1, 2))} \\approx {fr(R1, 2)}")], "Ex1 Q4 : étapes")
pareil(resultat(1, 4), f"Un bonbon vert contient environ ${fr(R1, 2)}$ fois, soit les deux tiers, de l’extrait de spiruline d’un bonbon bleu. La mesure se "
       f"fait à ${SPIR[0]}$ nm, au maximum d’absorption de la spiruline, parce que la curcumine n’y absorbe pas.", "Ex1 Q4 : résultat")
ok(R1 == F(2, 3), "Ex1 Q4 : les deux tiers")
pareil(erreur(1, 4), f"Comparer les deux sommets les plus hauts : ${fr(AC1, 2)} \\div {fr(AB1, 2)} \\approx {fr(AC1 / AB1, 2)}$. Le sommet du bonbon vert, à "
       f"${CURC[0]}$ nm, est celui de la curcumine : on comparerait deux pigments différents.", "Ex1 Q4 : erreur fréquente")

# ---------------------------------------------------------------- Exercice 2 : la vitamine B2 d'une ampoule buvable
MN2, V2, MM2, EPS2, LAM2, L2, A2, LIM2 = (F(FIG.EX2_NOTICE), F(FIG.EX2_V), F(FIG.EX2_MM), F(FIG.EX2_EPS), FIG.EX2_LAMBDA, F(FIG.EX2_L), F(FIG.EX2_A),
                                          F(FIG.EX2_A_LIMITE))
PIP2, FIO2 = F(FIG.EX2_PIPETTE), F(FIG.EX2_FIOLE)
CM2 = MN2 / V2                                   # g/L (mg/mL)
C2 = CM2 / MM2                                   # mol/L
C2R = arr_sci(C2, 2)                             # 3,72 × 10⁻⁴, valeur arrondie reprise à la question 2
APUR2 = EPS2 * L2 * C2R
F2 = FIO2 / PIP2
ADIL2 = arr(APUR2, 2) / F2
CDIL2 = A2 / (EPS2 * L2)
CDIL2R = arr_sci(CDIL2, 2)
CAMP2 = F2 * CDIL2R                              # calculée avec la valeur arrondie de c_dil
N2 = CAMP2 * V2 / 1000
M2 = N2 * MM2                                    # g
ECART2 = (MN2 - arr(M2 * 1000, 2)) / MN2
ok(FIG.EX2_CM == CM2 and FIG.EX2_C == C2 and FIG.EX2_F == F2 and FIG.EX2_C_DIL == CDIL2 and FIG.EX2_C_AMP == F2 * CDIL2
   and FIG.EX2_MASSE == F2 * CDIL2 * MM2 * V2, "Ex2 : grandeurs calculées par figures.py")
ok(L2 == CUVE_ and FIG.EX2_PIPETTES == (5, 10, 20) and FIG.EX2_FIOLES == (50, 100) and PIP2 in FIG.EX2_PIPETTES and FIO2 in FIG.EX2_FIOLES
   and [(p_, f_) for p_ in FIG.EX2_PIPETTES for f_ in FIG.EX2_FIOLES if F(f_, p_) == 20] == [(PIP2, FIO2)], "Ex2 : une seule façon de diluer 20 fois")
# réalité : riboflavine, M = 376,4 g/mol ; maximum vers 444-445 nm ; ε ≈ 1,22 à 1,23 × 10⁴ L·mol⁻¹·cm⁻¹ ; 1,4 mg = la valeur nutritionnelle
# de référence (VNR) d'un adulte ; un spectrophotomètre de lycée mesure bien jusqu'à A ≈ 2
ok(MM2 == 376 and 444 <= LAM2 <= 446 and F(121, 100) * 10 ** 4 <= EPS2 <= F(123, 100) * 10 ** 4 and MN2 == F(14, 10) and LIM2 == 2,
   "Ex2 : données réelles (riboflavine, VNR, limite du spectrophotomètre)")
ok(APUR2 > LIM2 and ADIL2 < LIM2 and abs(arr(M2 * 1000, 2) - MN2) / MN2 < F(1, 100) and domaine(LAM2) == "bleu", "Ex2 : dilution nécessaire ; notice respectée à moins de 1 %")
pareil(contexte(2), f"Une ampoule buvable de ${fr(V2, 1)}$ mL contient, d’après sa notice, ${fr(MN2)}$ mg de vitamine B2, ou riboflavine, qui donne à la "
       "solution sa couleur jaune. Pour le vérifier, on mesure l’absorbance de la solution au "
       f"spectrophotomètre, à ${LAM2}$ nm, le maximum d’absorption de la riboflavine.\n\n[IMAGE_6]\n\nDonnées : masse molaire de la riboflavine, "
       f"$M = {fr(MM2)}$ g/mol ; son coefficient d’absorption molaire à ${LAM2}$ nm, $\\varepsilon = {sci(EPS2, 2)}$ L·mol⁻¹·cm⁻¹ ; largeur de la cuve, "
       f"$\\ell = {fr(L2, 2)}$ cm. Le spectrophotomètre ne donne une mesure fiable que si $A < {fr(LIM2)}$. Verrerie disponible : pipettes jaugées de "
       f"${fr(5, 2)}$ mL, ${fr(10, 1)}$ mL et ${fr(20, 1)}$ mL ; fioles jaugées de ${fr(50, 1)}$ mL et ${fr(100, 1)}$ mL.", "Ex2 : énoncé")
pareil(posees(2), ["1. Calculer la concentration en masse $c_m$ de vitamine B2 annoncée par la notice, puis sa concentration en quantité de matière $c$.",
                   f"2. Calculer l’absorbance qu’aurait la solution de l’ampoule. Peut-on la mesurer telle quelle ? On dilue la solution "
                   f"${fr(F2)}$ fois : choisir la verrerie et calculer l’absorbance attendue.",
                   f"3. Après la dilution, le spectrophotomètre affiche $A = {fr(A2, 3)}$. En déduire la concentration $c_{{\\text{{dil}}}}$ de la solution "
                   "diluée, puis la concentration $c_{\\text{amp}}$ de la solution de l’ampoule.",
                   "4. Calculer la masse de vitamine B2 contenue dans l’ampoule et la comparer à la notice."], "Ex2 : questions")
pareil(etapes(2, 1), [f"$m = {fr(MN2)}$ mg $= {fr(MN2)} \\times 10^{{-3}}$ g et $V = {fr(V2, 1)}$ mL $= {fr(V2, 1)} \\times 10^{{-3}}$ L :\n"
                      + al(f"c_m &= {dfr(f'{fr(MN2)} \\times 10^{{-3}}', f'{fr(V2, 1)} \\times 10^{{-3}}')}", f"&= {fr(CM2)}\\ \\text{{g/L}}"),
                      bloc(f"c = \\dfrac{{c_m}}{{M}} = {dfr(fr(CM2), fr(MM2))} \\approx {sci(C2, 2)}\\ \\text{{mol/L}}")], "Ex2 Q1 : étapes")
pareil(resultat(2, 1), f"D’après la notice, $c_m = {fr(CM2)}$ g/L et $c \\approx {sci(C2, 2)}$ mol/L.", "Ex2 Q1 : résultat")
ERR21 = MN2 / (V2 / 1000)
pareil(erreur(2, 1), f"Diviser des milligrammes par des litres sans changer d’unité : ${fr(MN2)} \\div {fr(V2 / 1000, 4)} = {fr(ERR21)}$ donne ${fr(ERR21)}$ mg/L, "
       f"soit ${fr(CM2)}$ g/L, et non ${fr(ERR21)}$ g/L, une concentration mille fois trop grande.", "Ex2 Q1 : erreur fréquente")
ok(ERR21 / CM2 == 1000, "Ex2 Q1 : mille fois trop")
pareil(etapes(2, 2), [al("A &= \\varepsilon\\,\\ell\\,c", f"&= {sci(EPS2, 2)} \\times {fr(L2, 2)} \\times {sci(C2R, 2)}", f"&\\approx {fr(APUR2, 2)}")
                      + f"\n${fr(APUR2, 2)} > {fr(LIM2)}$ : la mesure ne serait pas fiable.",
                      f"${dfr(fr(FIO2, 1), fr(PIP2, 2))} = {fr(F2)}$ : on prélève ${fr(PIP2, 2)}$ mL de la solution de l’ampoule avec la pipette jaugée de "
                      f"${fr(PIP2, 2)}$ mL, on les verse dans la fiole jaugée de ${fr(FIO2, 1)}$ mL, on complète avec de l’eau distillée jusqu’au trait de "
                      "jauge, puis on bouche et on agite.",
                      bloc(f"A_{{\\text{{dil}}}} = {dfr(fr(APUR2, 2), fr(F2))} \\approx {fr(ADIL2, 2)}")], "Ex2 Q2 : étapes")
pareil(resultat(2, 2), f"Sans dilution, $A \\approx {fr(APUR2, 2)} > {fr(LIM2)}$ : on ne peut pas mesurer l’absorbance de la solution de l’ampoule. Diluée "
       f"${fr(F2)}$ fois avec la pipette jaugée de ${fr(PIP2, 2)}$ mL et la fiole jaugée de ${fr(FIO2, 1)}$ mL, elle doit donner $A_{{\\text{{dil}}}} \\approx {fr(ADIL2, 2)}$.",
       "Ex2 Q2 : résultat")
pareil(erreur(2, 2), f"Inverser le facteur de dilution : ${fr(PIP2, 2)} \\div {fr(FIO2, 1)} = {fr(PIP2 / FIO2, 2)}$ n’est pas un facteur de dilution. "
       f"$F = {fr(FIO2, 1)} \\div {fr(PIP2, 2)} = {fr(F2)}$ est toujours supérieur à $1$ : la solution fille est moins concentrée que la solution mère.",
       "Ex2 Q2 : erreur fréquente")
pareil(etapes(2, 3), [al(f"c_{{\\text{{dil}}}} &= \\dfrac{{A}}{{\\varepsilon\\,\\ell}} = {dfr(fr(A2, 3), f'{sci(EPS2, 2)} \\times {fr(L2, 2)}')}",
                         f"&\\approx {sci(CDIL2, 2)}\\ \\text{{mol/L}}"),
                      al(f"c_{{\\text{{amp}}}} &= {fr(F2)} \\times c_{{\\text{{dil}}}} \\approx {fr(F2)} \\times {sci(CDIL2R, 2)}",
                         f"&= {sci(CAMP2, 2)}\\ \\text{{mol/L}}")], "Ex2 Q3 : étapes")
ok(arr_sci(F2 * CDIL2, 2) == CAMP2, "Ex2 Q3 : même arrondi, que l’on parte de c_dil arrondie ou non")
pareil(resultat(2, 3), f"La solution diluée a une concentration $c_{{\\text{{dil}}}} \\approx {sci(CDIL2, 2)}$ mol/L, et la solution de l’ampoule "
       f"$c_{{\\text{{amp}}}} \\approx {sci(CAMP2, 2)}$ mol/L.", "Ex2 Q3 : résultat")
ERR23 = CDIL2R * MM2 * V2 / 1000
pareil(erreur(2, 3), "Oublier le facteur de dilution et calculer la masse avec $c_{\\text{dil}}$ :\n"
       + al(f"m &= {sci(CDIL2R, 2)} \\times {fr(V2 / 1000, 4)} \\times {fr(MM2)}", f"&\\approx {sci(ERR23, 1)}\\ \\text{{g}} = {fr(ERR23 * 1000, 3)}\\ \\text{{mg}}")
       + f"\nau lieu des ${fr(MN2)}$ mg annoncés : une masse vingt fois trop petite.", "Ex2 Q3 : erreur fréquente")
ok(F2 == 20 and CAMP2 / CDIL2R == 20, "Ex2 Q3 : vingt fois trop petite")
ok(arr(ERR23 * 1000, 3) == F(7, 100) and arr_sci(ERR23, 1) * 1000 == arr(ERR23 * 1000, 3), "Ex2 Q3 : 0,070 mg, vingt fois trop peu")
pareil(etapes(2, 4), [al("n &= c_{\\text{amp}} \\times V", f"&= {sci(CAMP2, 2)} \\times {fr(V2, 1)} \\times 10^{{-3}}", f"&= {sci(N2, 2)}\\ \\text{{mol}}"),
                      al(f"m &= n \\times M = {sci(N2, 2)} \\times {fr(MM2)}", f"&\\approx {sci(M2, 2)}\\ \\text{{g}} = {fr(M2 * 1000, 2)}\\ \\text{{mg}}"),
                      bloc(f"{dfr(f'{fr(MN2)} - {fr(M2 * 1000, 2)}', fr(MN2))} \\approx {fr(ECART2, 3)} = {fr(ECART2 * 100, 1)}\\ \\%")], "Ex2 Q4 : étapes")
ok(arr_sci(M2, 2) * 1000 == arr(M2 * 1000, 2) and arr(ECART2, 3) * 100 == arr(ECART2 * 100, 1), "Ex2 Q4 : mêmes arrondis en g et en mg, en fraction et en %")
pareil(resultat(2, 4), f"L’ampoule contient $m \\approx {fr(M2 * 1000, 2)}$ mg de vitamine B2 : l’écart avec les ${fr(MN2)}$ mg de la notice, "
       f"${fr(ECART2 * 100, 1)}$ %, est inférieur à $1$ % : la notice est respectée.", "Ex2 Q4 : résultat")
ERR24 = CAMP2 * FIO2 / 1000 * MM2
pareil(erreur(2, 4), f"Prendre le volume de la fiole, ${fr(FIO2, 1)}$ mL, au lieu de celui de l’ampoule :\n"
       + al(f"m &= {sci(CAMP2, 2)} \\times {fr(FIO2 / 1000, 4)} \\times {fr(MM2)}", f"&\\approx {sci(ERR24, 2)}\\ \\text{{g}} = {fr(ERR24 * 1000, 1)}\\ \\text{{mg}}")
       + f"\ndix fois trop. La concentration $c_{{\\text{{amp}}}}$ est celle de "
       f"l’ampoule, de volume ${fr(V2, 1)}$ mL.", "Ex2 Q4 : erreur fréquente")
ok(FIO2 / V2 == 10 and arr_sci(ERR24, 2) * 1000 == arr(ERR24 * 1000, 1), "Ex2 Q4 : dix fois trop")

# ---------------------------------------------------------------- Exercice 3 : les nitrites du bassin aux carpes koï
C03, VF3, ET3, A3, LAM3, AB3, SE3, RN3 = (F(FIG.EX3_C0), F(FIG.EX3_VF), [F(c_) for c_ in FIG.EX3_ETALONS], [F(a_) for a_ in FIG.EX3_A], FIG.EX3_LAMBDA,
                                          F(FIG.EX3_A_BASSIN), F(FIG.EX3_SEUIL), F(FIG.EX3_RENOUV))
K3 = sum(c_ * a_ for c_, a_ in zip(ET3, A3)) / sum(c_ * c_ for c_ in ET3)       # droite des moindres carrés passant par l'origine
K3R = arr(A3[-1] / ET3[-1], 2)                                                  # pente lue avec le dernier point
V03 = ET3[1] * VF3 / C03
CB3 = AB3 / K3R
CA3 = (1 - RN3) * CB3
AA3 = K3R * CA3
ok(FIG.EX3_K == K3 and K3 == K3R and FIG.EX3_V0 == tuple(c_ * VF3 / C03 for c_ in ET3) and FIG.EX3_C_BASSIN == AB3 / K3 and FIG.EX3_C_APRES == CA3
   and FIG.EX3_A_APRES == K3 * CA3, "Ex3 : grandeurs calculées par figures.py (droite des moindres carrés : k = 0,760 L/mg)")
ok(all(abs(a_ - K3 * c_) <= F(5, 1000) for c_, a_ in zip(ET3, A3)) and [arr(a_ / c_, 2) for c_, a_ in zip(ET3, A3)] == [F(75, 100), F(77, 100), F(76, 100),
   F(76, 100), F(76, 100)], "Ex3 : points à moins de 0,005 de la droite ; quotients A/c de 0,75 à 0,77")
ok(all(v_ in (5, 10, 20, 30, 40) for v_ in FIG.EX3_V0) and V03 == 10, "Ex3 : volumes à prélever mesurables à la pipette jaugée")
# réalité : réactif de Griess, espèce rose de maximum vers 540 nm ; nitrites dangereux pour les carpes koï au-delà de 0,2 à 0,5 mg/L
ok(535 <= LAM3 <= 545 and domaine(LAM3) == "vert" and F(2, 10) <= SE3 <= F(5, 10) and CB3 > SE3 > CA3 and ET3[0] < CB3 < ET3[1], "Ex3 : données réelles ; "
   "seuil dépassé, puis respecté ; bassin dans la gamme")
TAB3 = "| Étalon | $c$ (mg/L) | $A$ |\n|---|---|---|\n" + "\n".join(f"| {i + 1} | ${fr(c_, 2)}$ | ${fr(a_, 3)}$ |" for i, (c_, a_) in enumerate(zip(ET3, A3)))
pareil(contexte(3), "Dans un bassin de jardin, les déjections des carpes koï libèrent de l’ammoniac, que des bactéries transforment en ions nitrite "
       "$\\mathrm{NO_2^-}$, toxiques pour les poissons. Un élève, dont la famille entretient le bassin, dose ces ions au laboratoire du lycée.\n\nLes ions "
       "nitrite sont incolores. On ajoute à chaque solution du réactif de Griess, en poudre et en excès, qui forme avec eux une espèce rose de maximum "
       f"d’absorption ${LAM3}$ nm ; ce réactif ne change pas le volume des solutions.\n\nL’élève dispose d’une solution mère $S_0$ d’ions nitrite, de "
       f"concentration en masse $c_0 = {fr(C03, 2)}$ mg/L, de fioles jaugées de ${fr(VF3, 1)}$ mL et de pipettes jaugées. Il prépare cinq solutions étalons, "
       f"ajoute le réactif à chacune, ainsi qu’à un échantillon d’eau du bassin, puis mesure les absorbances à ${LAM3}$ nm.\n\n[IMAGE_11]\n\n{TAB3}\n\n"
       f"L’échantillon d’eau du bassin donne $A = {fr(AB3, 3)}$. Le kit d’analyse du bassin conseille d’agir dès que la concentration en ions nitrite "
       f"dépasse ${fr(SE3, 2)}$ mg/L.", "Ex3 : énoncé")
pareil(posees(3), [f"1. Calculer le volume $V_0$ de solution mère à prélever pour préparer ${fr(VF3, 1)}$ mL de l’étalon 2. Décrire le protocole.",
                   "2. Tracer la droite d’étalonnage $A = f(c)$. La loi de Beer-Lambert est-elle vérifiée ? Déterminer le coefficient directeur $k$ de la "
                   "droite.",
                   "3. Déterminer la concentration en ions nitrite de l’eau du bassin. Faut-il agir ?",
                   f"4. La famille remplace ${fr(RN3 * 100)}$ % de l’eau du bassin par une eau sans nitrites. Calculer la nouvelle concentration en ions "
                   "nitrite et l’absorbance que donnerait un nouvel échantillon."], "Ex3 : questions")
pareil(etapes(3, 1), [f"Pour l’étalon 2, $c_1 = {fr(ET3[1], 2)}$ mg/L et $V_1 = {fr(VF3, 1)}$ mL :\n"
                      + al(f"V_0 &= \\dfrac{{c_1\\,V_1}}{{c_0}} = {dfr(f'{fr(ET3[1], 2)} \\times {fr(VF3, 1)}', fr(C03, 2))}", f"&= {fr(V03, 1)}\\ \\text{{mL}}"),
                      f"On verse un peu de $S_0$ dans un bécher, on en prélève ${fr(V03, 1)}$ mL avec une pipette jaugée, on les verse dans la fiole jaugée de "
                      f"${fr(VF3, 1)}$ mL, on complète avec de l’eau distillée jusqu’au trait de jauge, puis on bouche et on agite."], "Ex3 Q1 : étapes")
pareil(resultat(3, 1), f"$V_0 = {fr(V03, 1)}$ mL : on prélève ${fr(V03, 1)}$ mL de $S_0$ à la pipette jaugée et on complète à ${fr(VF3, 1)}$ mL dans une fiole "
       f"jaugée. La solution mère est diluée ${fr(C03 / ET3[1])}$ fois.", "Ex3 Q1 : résultat")
ERR31 = C03 * VF3 / ET3[1]
pareil(erreur(3, 1), f"Inverser le rapport : $V_0 = {dfr(f'{fr(C03, 2)} \\times {fr(VF3, 1)}', fr(ET3[1], 2))} = {fr(ERR31)}$ mL, plus que le volume de la "
       f"fiole ! L’étalon est moins concentré que $S_0$ : $V_0$ doit être plus petit que ${fr(VF3, 1)}$ mL.", "Ex3 Q1 : erreur fréquente")
ok(ERR31 > VF3 and C03 / ET3[1] == VF3 / V03, "Ex3 Q1 : l’erreur dépasse le volume de la fiole ; facteur de dilution 5")
pareil(etapes(3, 2), [f"Les cinq points sont alignés sur une droite qui passe par l’origine : l’absorbance est proportionnelle à la concentration, la loi de "
                      f"Beer-Lambert est vérifiée de $0$ à ${fr(ET3[-1], 2)}$ mg/L.",
                      f"La droite passe par le point $({fr(ET3[-1], 2)}\\,;\\,{fr(A3[-1], 3)})$ :\n"
                      + bloc(f"k = {dfr(fr(A3[-1], 3), fr(ET3[-1], 2))} \\approx {fr(K3R, 2)}\\ \\text{{L/mg}}")
                      + f"\nLes quotients $\\dfrac{{A}}{{c}}$ des cinq étalons sont tous compris entre ${fr(F(75, 100), 2)}$ et ${fr(F(77, 100), 2)}$ L/mg."],
        "Ex3 Q2 : étapes")
pareil(resultat(3, 2), f"La loi de Beer-Lambert est vérifiée : $A = k\\,c$, avec $k \\approx {fr(K3R, 2)}$ L/mg, $c$ en mg/L.", "Ex3 Q2 : résultat")
pareil(erreur(3, 2), f"Calculer $k$ avec le seul premier étalon : ${fr(A3[0], 3)} \\div {fr(ET3[0], 2)} = {fr(A3[0] / ET3[0], 2)}$. Un point proche de l’origine "
       "porte la plus grande erreur relative : on utilise la droite tracée au plus près de tous les points.", "Ex3 Q2 : erreur fréquente")
pareil(etapes(3, 3), [bloc(f"c = \\dfrac{{A}}{{k}} = {dfr(fr(AB3, 3), fr(K3R, 2))} = {fr(CB3, 2)}\\ \\text{{mg/L}}"),
                      f"${fr(CB3, 2)} > {fr(SE3, 2)}$ : la concentration dépasse le seuil d’alerte du kit."], "Ex3 Q3 : étapes")
ok(arr(CB3, 2) == CB3, "Ex3 Q3 : 0,266 ÷ 0,76 tombe juste")
pareil(resultat(3, 3), f"L’eau du bassin contient environ ${fr(CB3, 2)}$ mg/L d’ions nitrite, plus que les ${fr(SE3, 2)}$ mg/L du seuil d’alerte : il faut agir.",
       "Ex3 Q3 : résultat")
pareil(erreur(3, 3), f"Multiplier au lieu de diviser : ${fr(K3R, 2)} \\times {fr(AB3, 3)} \\approx {fr(K3R * AB3, 2)}$ mg/L, et l’eau semblerait saine. Comme "
       "$A = k\\,c$, on a $c = \\dfrac{A}{k}$ ; avec $k < 1$ L/mg, la concentration est plus grande que le nombre lu pour l’absorbance.", "Ex3 Q3 : erreur fréquente")
ok(K3R * AB3 < SE3 and K3R < 1 and CB3 > AB3, "Ex3 Q3 : l’erreur fait passer sous le seuil")
pareil(etapes(3, 4), [bloc(f"c' = {fr(1 - RN3, 2)} \\times {fr(CB3, 2)} = {fr(CA3, 2)}\\ \\text{{mg/L}}")
                      + f"\n${fr(CA3, 2)} < {fr(SE3, 2)}$ : la concentration repasse sous le seuil d’alerte.",
                      bloc(f"A' = k\\,c' = {fr(K3R, 2)} \\times {fr(CA3, 2)} \\approx {fr(AA3, 2)}")], "Ex3 Q4 : étapes")
pareil(resultat(3, 4), f"Après le renouvellement, l’eau contient environ ${fr(CA3, 2)}$ mg/L d’ions nitrite, sous le seuil d’alerte ; un nouvel échantillon "
       f"donnerait $A \\approx {fr(AA3, 2)}$.", "Ex3 Q4 : résultat")
pareil(erreur(3, 4), f"Retirer ${fr(RN3 * 100)}$ % comme une valeur absolue : ${fr(CB3, 2)} - {fr(RN3, 2)} < 0$, une concentration négative. Les "
       f"${fr(RN3 * 100)}$ % portent sur le volume d’eau : il reste ${fr(1 - RN3, 2)} \\times {fr(CB3, 2)} = {fr(CA3, 2)}$ mg/L.", "Ex3 Q4 : erreur fréquente")

# ---------------------------------------------------------------- Exercice 4 : le chlore d'une piscine (type bac)
BD4, ET4, A4, A14, A34, LIB4, CMAX4 = (FIG.EX4_BANDE, [F(c_) for c_ in FIG.EX4_ETALONS], [F(a_) for a_ in FIG.EX4_A], F(FIG.EX4_A1), F(FIG.EX4_A3),
                                       (F(FIG.EX4_LIBRE[0]), F(FIG.EX4_LIBRE[1])), F(FIG.EX4_COMBINE_MAX))
K4 = sum(c_ * a_ for c_, a_ in zip(ET4, A4)) / sum(c_ * c_ for c_ in ET4)
K4R = A4[-1] / ET4[-1]
CL4, CT4 = A14 / K4R, A34 / K4R
CC4 = CT4 - CL4
dpd = lambda l_: gauss(l_, BD4, A4[3])                                     # noqa: E731
A600 = arr(dpd(600), 3)
ok(FIG.EX4_K == K4 and K4 == K4R and FIG.EX4_C_LIBRE == CL4 and FIG.EX4_C_TOTAL == CT4 and FIG.EX4_C_COMBINE == CC4, "Ex4 : grandeurs calculées par figures.py")
ok(all(abs(a_ - K4 * c_) <= F(3, 1000) for c_, a_ in zip(ET4, A4)) and max(range(400, 751), key=lambda l_: dpd(l_)) == BD4[0]
   and domaine(BD4[0]) == "vert" and A600 == F(16, 1000) and arr(A4[3] / A600, 0) == 35, "Ex4 : points sur la droite ; maximum dans le vert ; lecture à 600 nm")
# réalité : méthode DPD (espèce rose, mesure vers 510-530 nm) ; pastille n° 1 : chlore libre, n° 3 : chlore total ; valeurs usuelles des piscines
# publiques : chlore libre de 0,4 à 1,4 mg/L, chlore combiné au plus 0,6 mg/L (chloramines : odeur, irritation des yeux)
ok(505 <= BD4[0] <= 530 and LIB4 == (F(4, 10), F(14, 10)) and CMAX4 == F(6, 10) and LIB4[0] < CL4 < LIB4[1] and CC4 > CMAX4 and ET4[0] < CL4 < CT4 < ET4[-1],
   "Ex4 : données réelles ; chlore libre conforme, chlore combiné non conforme ; mesures dans la gamme")
TAB4 = "| $c$ (mg/L) | $A$ |\n|---|---|\n" + "\n".join(f"| ${fr(c_, 2)}$ | ${fr(a_, 3)}$ |" for c_, a_ in zip(ET4, A4))
VERT_ = next(d_ for d_ in DOM if d_[2] == "vert")
pareil(contexte(4), "**Document 1 : le chlore d’une piscine**\n\nL’eau d’une piscine publique est désinfectée au chlore. Le chlore libre, qui désinfecte, "
       "réagit avec la sueur et l’urine des baigneurs : il forme des chloramines, appelées chlore combiné, responsables de l’odeur de piscine et des yeux "
       f"qui piquent. Les valeurs de référence affichées par l’exploitant sont : chlore libre de ${fr(LIB4[0], 1)}$ à ${fr(LIB4[1], 1)}$ mg/L ; chlore "
       f"combiné au plus ${fr(CMAX4, 1)}$ mg/L.\n\n**Document 2 : la méthode à la DPD**\n\nDans un échantillon d’eau, une pastille de DPD n° 1 réagit avec le "
       "chlore libre et forme une espèce rose ; l’absorbance de la solution, mesurée à une longueur d’onde bien choisie, donne la concentration en chlore "
       "libre. Une pastille de DPD n° 3, ajoutée ensuite au même échantillon, fait réagir aussi le chlore combiné : la nouvelle absorbance donne le chlore "
       "total, somme du chlore libre et du chlore combiné. Les pastilles ne changent pas le volume de l’échantillon.\n\n**Document 3 : le spectre de la "
       "solution rose**\n\n[IMAGE_16]\n\n**Document 4 : l’étalonnage**\n\nDes solutions étalons de chlore, traitées par la DPD, donnent dans une cuve de "
       f"${fr(CUVE_, 2)}$ cm, à la longueur d’onde choisie :\n\n{TAB4}\n\nCe matin, l’échantillon d’eau de la piscine donne $A_1 = {fr(A14, 3)}$ avec la "
       f"pastille n° 1, puis $A_3 = {fr(A34, 3)}$ après l’ajout de la pastille n° 3.\n\nDonnées : le vert s’étend de ${VERT_[0]}$ à ${VERT_[1]}$ nm ; sur le "
       "cercle chromatique, le vert et le magenta sont des couleurs complémentaires.", "Ex4 : énoncé")
pareil(posees(4), ["1. À l’aide du document 3, justifier la couleur rose de la solution et le choix de la longueur d’onde de mesure.",
                   "2. Tracer la droite d’étalonnage. Montrer que la loi de Beer-Lambert est vérifiée et déterminer le coefficient $k$ de la relation "
                   "$A = k\\,c$.",
                   "3. Déterminer la concentration en chlore libre de l’eau. Est-elle conforme aux valeurs de référence ?",
                   "4. Déterminer la concentration en chlore combiné. L’eau est-elle conforme ? Des baigneurs se plaignent de l’odeur : proposer une "
                   "explication."], "Ex4 : questions")
pareil(etapes(4, 1), [f"Le spectre culmine à $A = {fr(A4[3], 3)}$ pour $\\lambda_{{\\max}} = {BD4[0]}$ nm. ${VERT_[0]} < {BD4[0]} < {VERT_[1]}$ : la "
                      "solution absorbe surtout le vert.",
                      "La couleur complémentaire du vert est le magenta : la solution paraît magenta, c’est-à-dire rose.",
                      f"À ${BD4[0]}$ nm, l’absorbance est la plus grande : la mesure est la plus sensible. Le sommet du spectre est plat : un petit écart de "
                      "réglage change peu l’absorbance."], "Ex4 Q1 : étapes")
ok(abs(dpd(BD4[0]) - A4[3]) < F(1, 10 ** 40), "Ex4 Q1 : le sommet du spectre est l’absorbance de l’étalon à 2,00 mg/L")
pareil(resultat(4, 1), f"La solution absorbe le vert, autour de $\\lambda_{{\\max}} = {BD4[0]}$ nm, et paraît rose-magenta, la couleur complémentaire du vert. "
       f"On mesure les absorbances à ${BD4[0]}$ nm, au maximum d’absorption.", "Ex4 Q1 : résultat")
pareil(erreur(4, 1), f"Mesurer à une longueur d’onde où la solution absorbe peu : vers $600$ nm, l’absorbance de l’étalon à ${fr(ET4[3], 2)}$ mg/L ne vaut plus "
       f"qu’environ ${fr(A600, 3)}$, et ${fr(A4[3], 3)} \\div {fr(A600, 3)} \\approx {fr(A4[3] / A600, 0)}$ : elle est ${fr(A4[3] / A600, 0)}$ fois plus petite "
       "qu’au maximum. La moindre erreur de lecture fausserait alors le résultat.", "Ex4 Q1 : erreur fréquente")
pareil(etapes(4, 2), ["Les cinq points sont alignés sur une droite qui passe par l’origine : l’absorbance est proportionnelle à la concentration.",
                      f"La droite passe par le point $({fr(ET4[-1], 2)}\\,;\\,{fr(A4[-1], 3)})$ :\n"
                      + bloc(f"k = {dfr(fr(A4[-1], 3), fr(ET4[-1], 2))} = {fr(K4R, 3)}\\ \\text{{L/mg}}")], "Ex4 Q2 : étapes")
pareil(resultat(4, 2), f"La loi de Beer-Lambert est vérifiée de $0$ à ${fr(ET4[-1], 2)}$ mg/L : $A = k\\,c$, avec $k = {fr(K4R, 3)}$ L/mg.",
       "Ex4 Q2 : résultat")
pareil(erreur(4, 2), f"Calculer le coefficient à l’envers : ${fr(ET4[-1], 2)} \\div {fr(A4[-1], 3)} \\approx {fr(ET4[-1] / A4[-1], 2)}$ donne la relation "
       f"$c = {fr(ET4[-1] / A4[-1], 2)}\\,A$, et non $A = k\\,c$. L’absorbance est en ordonnée, la concentration en abscisse.", "Ex4 Q2 : erreur fréquente")
pareil(etapes(4, 3), [bloc(f"c_{{\\text{{libre}}}} = \\dfrac{{A_1}}{{k}} = {dfr(fr(A14, 3), fr(K4R, 3))} = {fr(CL4, 2)}\\ \\text{{mg/L}}"),
                      f"${fr(LIB4[0], 1)} < {fr(CL4, 2)} < {fr(LIB4[1], 1)}$ : la concentration en chlore libre est dans l’intervalle de référence."],
        "Ex4 Q3 : étapes")
pareil(resultat(4, 3), f"L’eau contient ${fr(CL4, 2)}$ mg/L de chlore libre : c’est conforme, entre ${fr(LIB4[0], 1)}$ et ${fr(LIB4[1], 1)}$ mg/L. L’eau est bien "
       "désinfectée.", "Ex4 Q3 : résultat")
pareil(erreur(4, 3), f"Utiliser l’absorbance $A_3$ : ${fr(A34, 3)} \\div {fr(K4R, 3)} = {fr(CT4, 2)}$ mg/L est la concentration en chlore total, libre et "
       "combiné. Le chlore libre se mesure avec la seule pastille n° 1.", "Ex4 Q3 : erreur fréquente")
pareil(etapes(4, 4), [bloc(f"c_{{\\text{{total}}}} = \\dfrac{{A_3}}{{k}} = {dfr(fr(A34, 3), fr(K4R, 3))} = {fr(CT4, 2)}\\ \\text{{mg/L}}"),
                      al("c_{\\text{combiné}} &= c_{\\text{total}} - c_{\\text{libre}}", f"&= {fr(CT4, 2)} - {fr(CL4, 2)} = {fr(CC4, 2)}\\ \\text{{mg/L}}")
                      + f"\n${fr(CC4, 2)} > {fr(CMAX4, 1)}$ : la limite est dépassée.",
                      "Le chlore combiné est formé de chloramines, responsables de l’odeur de piscine : en excès, elles expliquent la plainte des baigneurs."],
        "Ex4 Q4 : étapes")
pareil(resultat(4, 4), f"L’eau contient ${fr(CC4, 2)}$ mg/L de chlore combiné, plus que les ${fr(CMAX4, 1)}$ mg/L autorisés : elle n’est pas conforme, malgré "
       "un chlore libre correct. L’excès de chloramines explique l’odeur ; l’exploitant doit renouveler une partie de l’eau et rappeler aux baigneurs la "
       "douche avant la baignade.", "Ex4 Q4 : résultat")
pareil(erreur(4, 4), f"Soustraire les absorbances et les comparer à la limite : ${fr(A34, 3)} - {fr(A14, 3)} = {fr(A34 - A14, 3)} < {fr(CMAX4, 1)}$, et l’eau "
       f"semblerait conforme. On ne compare que des concentrations : ${fr(A34 - A14, 3)} \\div {fr(K4R, 3)} = {fr(CC4, 2)}$ mg/L.", "Ex4 Q4 : erreur fréquente")
ok((A34 - A14) / K4R == CC4 and A34 - A14 < CMAX4 < CC4, "Ex4 Q4 : l’erreur fait croire l’eau conforme")
# grandeurs nommées : leur valeur dans chaque question, relue dans chaque relation qui les cite (hors erreur fréquente)
METHODES = [
    'Le maximum d’absorption est le sommet du spectre : on lit son abscisse $\\lambda_{\\max}$, puis on la place dans le tableau des domaines de couleur.',
    'Une solution colorée absorbe une partie de la lumière blanche ; l’œil reçoit le reste de la lumière et perçoit la couleur complémentaire de la couleur absorbée, diamétralement opposée sur le cercle chromatique.',
    'Quand le spectre a plusieurs bandes, on ne raisonne plus sur un seul maximum : la solution prend la couleur de la lumière qu’elle laisse passer, là où l’absorbance est presque nulle.',
    'D’après la loi de Beer-Lambert, $A = \\varepsilon\\,\\ell\\,c$ : à une même longueur d’onde et dans la même cuve, l’absorbance due à un pigment est proportionnelle à sa concentration. Il faut une longueur d’onde où seule la spiruline absorbe.',
    'La concentration en masse vaut $c_m = \\dfrac{m}{V}$, avec $V$ en litres ; la concentration en quantité de matière s’en déduit par $c = \\dfrac{c_m}{M}$.',
    'La loi de Beer-Lambert donne l’absorbance : $A = \\varepsilon\\,\\ell\\,c$. Diluer $F$ fois divise la concentration, donc l’absorbance, par $F$ ; le facteur de dilution vaut $F = \\dfrac{V_{\\text{fiole}}}{V_{\\text{pipette}}}$.',
    'On inverse la loi de Beer-Lambert : $c = \\dfrac{A}{\\varepsilon\\,\\ell}$. La solution de l’ampoule est $20$ fois plus concentrée que la solution diluée.',
    'La quantité de matière de vitamine B2 dans l’ampoule vaut $n = c_{\\text{amp}} \\times V$, avec $V$ le volume de l’ampoule ; sa masse vaut $m = n \\times M$. On compare ensuite à la notice par l’écart relatif.',
    'Lors d’une dilution, la masse de soluté prélevée se retrouve dans la fiole : $c_0\\,V_0 = c_1\\,V_1$, d’où $V_0 = \\dfrac{c_1\\,V_1}{c_0}$.',
    'La loi de Beer-Lambert, $A = k\\,c$, est vérifiée si les points $(c\\,;\\,A)$ sont alignés sur une droite qui passe par l’origine. Son coefficient directeur $k$ se calcule avec un point de la droite tracée, loin de l’origine.',
    'On reporte l’absorbance de l’échantillon sur la droite d’étalonnage, ou l’on calcule $c = \\dfrac{A}{k}$, puis on compare au seuil du kit.',
    'Remplacer $40$ % de l’eau par une eau sans nitrites garde $60$ % des ions nitrite dans le même volume : la concentration est multipliée par $1 - 0{,}40 = 0{,}60$. L’absorbance, proportionnelle à la concentration, aussi.',
    'On lit $\\lambda_{\\max}$ sur le spectre et on la place dans les domaines de couleur : la solution a la couleur complémentaire de la couleur absorbée. On mesure au maximum d’absorption.',
    'La loi de Beer-Lambert est vérifiée si les points $(c\\,;\\,A)$ sont alignés sur une droite qui passe par l’origine. Le coefficient $k$ est le coefficient directeur de cette droite.',
    'La pastille n° 1 ne fait réagir que le chlore libre : sa concentration vaut $c = \\dfrac{A_1}{k}$. On la compare aux valeurs de référence.',
    'La pastille n° 3 fait réagir tout le chlore : $A_3$ donne le chlore total. Le chlore combiné est la différence entre le chlore total et le chlore libre.',
]
TITRES_ETAPES = [
    'Lire le sommet du spectre',
    'Trouver le domaine de couleur',
    'Placer la couleur absorbée',
    'Lire la couleur opposée',
    'Repérer les couleurs absorbées',
    'Repérer la couleur transmise',
    'Choisir la longueur d’onde',
    'Comparer les concentrations',
    'La concentration en masse',
    'La concentration en quantité de matière',
    'L’absorbance de la solution de l’ampoule',
    'Choisir la verrerie',
    'L’absorbance attendue',
    'La solution diluée',
    'La solution de l’ampoule',
    'La quantité de matière',
    'La masse',
    'Comparer à la notice',
    'Calculer le volume à prélever',
    'Décrire le protocole',
    'Tracer la droite',
    'Calculer le coefficient directeur',
    'Calculer la concentration',
    'Comparer au seuil',
    'La nouvelle concentration',
    'La nouvelle absorbance',
    'Lire le maximum d’absorption',
    'En déduire la couleur',
    'Choisir la longueur d’onde',
    'Tracer la droite',
    'Calculer le coefficient directeur',
    'Calculer la concentration',
    'Comparer aux valeurs de référence',
    'Le chlore total',
    'Le chlore combiné',
    'Expliquer l’odeur',
]
QUESTIONS_POSEES = [
    '1. Lire la longueur d’onde $\\lambda_{\\max}$ du maximum d’absorption de la solution du bonbon bleu. Dans quel domaine de couleur se trouve-t-elle ?',
    '2. En déduire, à l’aide du cercle chromatique, la couleur de la solution du bonbon bleu.',
    '3. Expliquer pourquoi la solution du bonbon vert paraît verte.',
    '4. En se plaçant à $620$ nm, comparer la quantité d’extrait de spiruline dans un bonbon vert et dans un bonbon bleu. Pourquoi cette longueur d’onde convient-elle ?',
    '1. Calculer la concentration en masse $c_m$ de vitamine B2 annoncée par la notice, puis sa concentration en quantité de matière $c$.',
    '2. Calculer l’absorbance qu’aurait la solution de l’ampoule. Peut-on la mesurer telle quelle ? On dilue la solution $20$ fois : choisir la verrerie et calculer l’absorbance attendue.',
    '3. Après la dilution, le spectrophotomètre affiche $A = 0{,}226$. En déduire la concentration $c_{\\text{dil}}$ de la solution diluée, puis la concentration $c_{\\text{amp}}$ de la solution de l’ampoule.',
    '4. Calculer la masse de vitamine B2 contenue dans l’ampoule et la comparer à la notice.',
    '1. Calculer le volume $V_0$ de solution mère à prélever pour préparer $50{,}0$ mL de l’étalon 2. Décrire le protocole.',
    '2. Tracer la droite d’étalonnage $A = f(c)$. La loi de Beer-Lambert est-elle vérifiée ? Déterminer le coefficient directeur $k$ de la droite.',
    '3. Déterminer la concentration en ions nitrite de l’eau du bassin. Faut-il agir ?',
    '4. La famille remplace $40$ % de l’eau du bassin par une eau sans nitrites. Calculer la nouvelle concentration en ions nitrite et l’absorbance que donnerait un nouvel échantillon.',
    '1. À l’aide du document 3, justifier la couleur rose de la solution et le choix de la longueur d’onde de mesure.',
    '2. Tracer la droite d’étalonnage. Montrer que la loi de Beer-Lambert est vérifiée et déterminer le coefficient $k$ de la relation $A = k\\,c$.',
    '3. Déterminer la concentration en chlore libre de l’eau. Est-elle conforme aux valeurs de référence ?',
    '4. Déterminer la concentration en chlore combiné. L’eau est-elle conforme ? Des baigneurs se plaignent de l’odeur : proposer une explication.',
]
TITRES_QUESTIONS = [
    'Le maximum d’absorption',
    'La couleur du bonbon bleu',
    'La couleur du bonbon vert',
    'La spiruline des deux bonbons',
    'La concentration annoncée',
    'Une dilution nécessaire',
    'La concentration mesurée',
    'La vitamine B2 de l’ampoule',
    'Préparer un étalon',
    'La droite d’étalonnage',
    'Les nitrites du bassin',
    'Après le renouvellement de l’eau',
    'La couleur et la longueur d’onde',
    'La droite d’étalonnage du chlore',
    'Le chlore libre',
    'Le chlore combiné',
]
ok(re.findall(r"^::: methode\n(.*?)\n:::", CORPS, re.S | re.M) == METHODES, "méthodes ≠ attendues")
ok(re.findall(r"^::: etape (.*)$", CORPS, re.M) == TITRES_ETAPES, "titres des étapes ≠ attendus")
ok(re.findall(r"^(\d+\. .*)$", CORPS, re.M) == QUESTIONS_POSEES, "questions posées ≠ attendues")
ok(re.findall(r"^#### Question \d+ : (.*)$", CORPS, re.M) == TITRES_QUESTIONS, "titres des questions corrigées ≠ attendus")
ok(len(METHODES) == len(QUESTIONS_POSEES) == 16 and len(TITRES_ETAPES) >= 32, "16 méthodes, au moins 32 étapes, 16 questions")
# méthodes : les données qu'elles citent sont celles de l'exercice
ok(f"Remplacer ${fr(RN3 * 100)}$ % de l’eau" in METHODES[11] and f"garde ${fr((1 - RN3) * 100)}$ % des ions nitrite" in METHODES[11]
   and f"$1 - {fr(RN3, 2)} = {fr(1 - RN3, 2)}$" in METHODES[11] and "$V_0 = \\dfrac{c_1\\,V_1}{c_0}$" in METHODES[8]
   and "$F = \\dfrac{V_{\\text{fiole}}}{V_{\\text{pipette}}}$" in METHODES[5] and f"${fr(F2)}$ fois plus concentrée" in METHODES[6]
   and "$c = \\dfrac{A_1}{k}$" in METHODES[14] and "La pastille n° 3 fait réagir tout le chlore" in METHODES[15], "méthodes : données de l’exercice")


def G_(v, u=None):
    if u is None:
        return Grandeur(F(v), F(v), ZERO)
    fac, d = UNITES[u]
    return Grandeur(F(v) * fac, F(v), d)


LITRE2 = F(V2, 1000)                                  # volume de l'ampoule, en litres comme dans les calculs
VALEURS = {
    (1, 1): {"A": G_(AB1), "lambdamax": G_(SPIR[0], "nm")},
    (1, 2): {},
    (1, 3): {},
    (1, 4): {"Avert": G_(AV1), "Ableu": G_(AB1)},
    (2, 1): {"m": G_(MN2, "mg"), "V": G_(LITRE2, "L"), "cmasse": G_(CM2, "gparL"), "M": G_(MM2, "gparmol"), "c": G_(C2, "molparL")},
    (2, 2): {"eps": G_(EPS2, "Lparmolparcm"), "ell": G_(L2, "cm"), "c": G_(C2R, "molparL"), "A": G_(APUR2), "F": G_(F2), "Adil": G_(ADIL2),
             "Vfiole": G_(FIO2, "mL"), "Vpipette": G_(PIP2, "mL")},
    (2, 3): {"A": G_(A2), "eps": G_(EPS2, "Lparmolparcm"), "ell": G_(L2, "cm"), "cdil": G_(CDIL2, "molparL"), "camp": G_(F2 * CDIL2, "molparL")},
    (2, 4): {"camp": G_(CAMP2, "molparL"), "V": G_(LITRE2, "L"), "n": G_(N2, "mol"), "M": G_(MM2, "gparmol"), "m": G_(M2, "g")},
    (3, 1): {"c0": G_(C03, "mgparL"), "c1": G_(ET3[1], "mgparL"), "V1": G_(VF3, "mL"), "V0": G_(V03, "mL")},
    (3, 2): {"k": G_(A3[-1] / ET3[-1], "Lparmg")},
    (3, 3): {"A": G_(AB3), "k": G_(K3R, "Lparmg"), "c": G_(CB3, "mgparL")},
    (3, 4): {"k": G_(K3R, "Lparmg"), "c'": G_(CA3, "mgparL"), "A'": G_(AA3)},
    (4, 1): {"A": G_(A4[3]), "lambdamax": G_(BD4[0], "nm")},
    (4, 2): {"k": G_(K4R, "Lparmg")},
    (4, 3): {"A1": G_(A14), "k": G_(K4R, "Lparmg"), "clibre": G_(CL4, "mgparL")},
    (4, 4): {"A3": G_(A34), "k": G_(K4R, "Lparmg"), "ctotal": G_(CT4, "mgparL"), "clibre": G_(CL4, "mgparL"), "ccombiné": G_(CC4, "mgparL")},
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


CONVERSIONS = [(0, None), (1, None), (2, None), (100, None)]
NOMBRES = {
    1: deux((EAU1, "mL"), (CUVE_, "cm"), (SPIR[0], "nm"), (CURC[0], "nm"), (L550, "nm"), (460, "nm"), (520, "nm"))
       + deux(*[(v_, "nm") for d_ in DOM for v_ in d_[:2]]) + deux(*[(v_, "nm") for b_ in BV for v_ in b_])
       + nus(AB1, AV1, AC1, A550, arr(AB1 / A550, 0), F(1, 10), F(1, 100), AB1 * 100, arr(R1, 2), arr(AC1 / AB1, 2)),
    2: deux((V2, "mL"), (LITRE2, "L"), (MN2, "mg"), (MN2 / 1000, "g"), (LAM2, "nm"), (MM2, "gparmol"), (EPS2, "Lparmolparcm"), (L2, "cm"),
            (CM2, "gparL"), (ERR21, "mgparL"), (ERR21, "gparL"), (arr_sci(C2, 2), "molparL"), (PIP2, "mL"), (FIO2, "mL"), (FIO2 / 1000, "L"),
            (CDIL2R, "molparL"), (CAMP2, "molparL"), (N2, "mol"), (arr_sci(M2, 2), "g"), (arr(M2 * 1000, 2), "mg"), (arr_sci(ERR23, 1), "g"),
            (arr(ERR23 * 1000, 3), "mg"), (arr_sci(ERR24, 2), "g"), (arr(ERR24 * 1000, 1), "mg"))
       + deux(*[(v_, "mL") for v_ in FIG.EX2_PIPETTES + FIG.EX2_FIOLES])
       + nus(LIM2, A2, F2, arr(APUR2, 2), arr(ADIL2, 2), PIP2 / FIO2, arr(ECART2, 3), arr(ECART2 * 100, 1)),
    3: deux((LAM3, "nm"), (C03, "mgparL"), (VF3, "mL"), (V03, "mL"), (ERR31, "mL"), (SE3, "mgparL"), (CB3, "mgparL"), (CA3, "mgparL"),
            (K3R, "Lparmg"), (1, "Lparmg"), (arr(K3 * AB3, 2), "mgparL"), (F(75, 100), "Lparmg"), (F(77, 100), "Lparmg"))
       + deux(*[(c_, "mgparL") for c_ in ET3]) + nus(*A3)
       + nus(5, AB3, RN3 * 100, (1 - RN3) * 100, RN3, 1 - RN3, arr(AA3, 2), arr(A3[0] / ET3[0], 2)),
    4: deux((LIB4[0], "mgparL"), (LIB4[1], "mgparL"), (CMAX4, "mgparL"), (CUVE_, "cm"), (VERT_[0], "nm"), (VERT_[1], "nm"), (BD4[0], "nm"), (600, "nm"),
            (K4R, "Lparmg"), (CL4, "mgparL"), (CT4, "mgparL"), (CC4, "mgparL"))
       + deux(*[(c_, "mgparL") for c_ in ET4]) + nus(*A4)
       + nus(A14, A34, A600, arr(A4[3] / A600, 0), arr(ET4[-1] / A4[-1], 2), A34 - A14),
}


def sans_mathrm(t):
    """\\mathrm{NO_2^-} effacé (une formule chimique, pas une donnée)."""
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
    zone = re.sub(r"questions? \d(?: et \d)?|document \d|exercices? \d(?: à \d)?|étalon \d|n° [13]", " ", zone)
    zone = re.sub(r"^\| \d \|", "| |", zone, flags=re.M)                          # numéros des étalons du tableau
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


LUS_MIN = {1: 57, 2: 104, 3: 87, 4: 74}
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
LIENS = ("Les [formules de chimie du lycée](/ressources-gratuites/physique-chimie/quantite-de-matiere-concentration/) rappellent la loi de Beer-Lambert, le "
         "cercle chromatique et les relations entre concentrations, les [exercices corrigés sur la dilution](/ressources-gratuites/"
         "exercices-corriges-physique-chimie/dilution-seconde/) détaillent la préparation d’une solution fille, et les [exercices corrigés sur les "
         "titrages](/ressources-gratuites/exercices-corriges-physique-chimie/titrage-terminale/) présentent l’autre grande méthode de dosage, par une "
         "réaction chimique.")
ok(LIENS in CORPS, "paragraphe des liens : texte des liens")
ok(not re.findall(r"\b(Seconde|2de|Première|1re|Terminale|\de)\b", CORPS.replace(LIENS, "")), "classes citées dans la page")
# ce que les liens annoncent : la page des formules rappelle bien la loi de Beer-Lambert et le cercle chromatique, celle des titrages fait un dosage
FORM_ = (FRONT / "contenu" / "physique-chimie" / "quantite-de-matiere-concentration" / "formulaire.md").read_text(encoding="utf-8")
ok("Beer-Lambert" in FORM_ and "cercle chromatique" in FORM_ and "solution fille" in (FRONT / "contenu" / "exercices-corriges-physique-chimie" / "dilution-seconde"
   / "formulaire.md").read_text(encoding="utf-8") and "équivalence" in (FRONT / "contenu" / "exercices-corriges-physique-chimie" / "titrage-terminale"
   / "formulaire.md").read_text(encoding="utf-8"), "liens : contenu des pages liées")
# ordres de grandeur écrits en lettres
ok("le sommet absorbe sept fois plus" in CO[1] and arr(AB1 / A550, 0) == 7 and "soit les deux tiers" in CO[1] and R1 == F(2, 3)
   and "une concentration mille fois trop grande" in CO[2] and ERR21 / CM2 == 1000 and "dix fois trop" in CO[2] and arr(ERR24 * 1000, 1) / arr(M2 * 1000, 2) == 10
   and "plus que le volume de la fiole" in CO[3] and ERR31 > VF3 and "une concentration négative" in CO[3] and CB3 - RN3 < 0
   and "fois plus petite qu’au maximum" in CO[4] and A600 < A4[3] / 30 and "La solution mère est diluée" in CO[3]
   and "la concentration est plus grande que le nombre lu pour l’absorbance" in CO[3] and CB3 > AB3, "ordres de grandeur écrits en lettres")
# la couleur des solutions : jaune pour la riboflavine (absorbe le bleu à 445 nm), rose pour les espèces des exercices 3 et 4 (absorbent le vert)
OPPOSEE = {"violet": "jaune", "bleu": "jaune", "vert": "magenta", "jaune": "bleu", "orange": "bleu-cyan", "rouge": "cyan"}
ok(OPPOSEE[domaine(LAM2)] == "jaune" and "sa couleur jaune" in EN[2] and OPPOSEE[domaine(LAM3)] == "magenta" and "une espèce rose" in EN[3]
   and OPPOSEE[domaine(BD4[0])] == "magenta" and "forme une espèce rose" in EN[4] and OPPOSEE[domaine(SPIR[0])] == "bleu-cyan", "couleurs des solutions")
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
    'spectres-des-bonbons-bleu-et-vert': ['bonbon bleu', 'bonbon vert', '$400$', '$450$', '$500$', '$550$', '$600$', '$650$', '$700$', '$750$',
                                          '$0$', '$0{,}2$', '$0{,}4$', '$0{,}6$', '$0{,}8$', '$1{,}0$', '$\\lambda$ (nm)', '$A$', 'bonbon bleu',
                                          'bonbon vert'],
    'longueur-d-onde-absorbee-par-la-spiruline': ['orange : de $590$ à $630$ nm', '$\\lambda_{\\max} = 620$ nm', '$400$', '$450$', '$500$', '$550$',
                                                  '$600$', '$650$', '$700$', '$750$', '$0$', '$0{,}2$', '$0{,}4$', '$0{,}6$', '$0{,}8$', '$1{,}0$',
                                                  '$\\lambda$ (nm)', '$A$', 'orange : de $590$ à $630$ nm', '$\\lambda_{\\max} = 620$ nm'],
    'cercle-chromatique-du-bonbon-bleu': ['rouge', 'jaune', 'vert', 'cyan', 'bleu', 'magenta', 'absorbé :\\\\orange, $620$ nm',
                                          'perçu :\\\\bleu-cyan'],
    'spectre-du-bonbon-vert': ['absorbés :\\\\violet, bleu', 'transmis :\\\\vert', 'absorbés :\\\\orange, rouge', 'curcumine', 'spiruline', '$400$',
                               '$450$', '$500$', '$550$', '$600$', '$650$', '$700$', '$750$', '$0$', '$0{,}2$', '$0{,}4$', '$0{,}6$', '$0{,}8$',
                               '$1{,}0$', '$\\lambda$ (nm)', '$A$', 'absorbés :\\\\violet, bleu', 'transmis :\\\\vert',
                               'absorbés :\\\\orange, rouge', 'curcumine', 'spiruline'],
    'spiruline-des-deux-bonbons-a-620-nm': ['bonbon bleu : $0{,}72$', 'bonbon vert : $0{,}48$', '$620$ nm',
                                            '$\\dfrac{0{,}48}{0{,}72} \\approx 0{,}67$', '$400$', '$450$', '$500$', '$550$', '$600$', '$650$',
                                            '$700$', '$750$', '$0$', '$0{,}2$', '$0{,}4$', '$0{,}6$', '$0{,}8$', '$1{,}0$', '$\\lambda$ (nm)', '$A$',
                                            'bonbon bleu : $0{,}72$', 'bonbon vert : $0{,}48$', '$620$ nm',
                                            '$\\dfrac{0{,}48}{0{,}72} \\approx 0{,}67$'],
    'mesure-au-spectrophotometre': ['lampe', 'monochromateur', '$445$ nm', '$\\ell = 1{,}00$ cm', 'cuve', 'détecteur', '$A = 0{,}226$'],
    'concentration-annoncee-par-la-notice': ['$m = 1{,}4$ mg dans $V = 10{,}0$ mL', '$c_m = 0{,}14$ g/L',
                                             '$c \\approx 3{,}72 \\times 10^{-4}$ mol/L', '$\\div\\, V$, avec $V = 10{,}0 \\times 10^{-3}$ L',
                                             '$\\div\\, M$, avec $M = 376$ g/mol'],
    'absorbance-trop-grande-sans-dilution': ['$0$', '$1$', '$2$', '$3$', '$4$', '$5$', '$A$', 'limite de mesure', '$A \\approx 4{,}54$',
                                             '$A \\approx 0{,}23$', 'ampoule pure', 'diluée $20$ fois'],
    'droite-de-beer-lambert-de-la-vitamine-b2': ['pente : $\\varepsilon\\,\\ell = 1{,}22 \\times 10^{4}$ L/mol',
                                                 '$c \\approx 1{,}85 \\times 10^{-5}$ mol/L', '$0$', '$0{,}5$', '$1{,}0$', '$1{,}5$', '$2{,}0$',
                                                 '$2{,}5$', '$3{,}0$', '$0$', '$0{,}05$', '$0{,}10$', '$0{,}15$', '$0{,}20$', '$0{,}25$', '$0{,}30$',
                                                 '$0{,}35$', '$0{,}40$', '$c$ ($10^{-5}$ mol/L)', '$A$',
                                                 'pente : $\\varepsilon\\,\\ell = 1{,}22 \\times 10^{4}$ L/mol',
                                                 '$c \\approx 1{,}85 \\times 10^{-5}$ mol/L'],
    'masse-de-vitamine-b2-dans-l-ampoule': ['solution diluée : $c \\approx 1{,}85 \\times 10^{-5}$ mol/L',
                                            'ampoule : $c \\approx 3{,}70 \\times 10^{-4}$ mol/L', '$m \\approx 1{,}39$ mg, notice : $1{,}4$ mg',
                                            '$\\times\\, 20$, le facteur de dilution',
                                            '$\\times\\, V \\times M$, avec $V = 10{,}0 \\times 10^{-3}$ L'],
    'gamme-de-nitrites-et-eau-du-bassin': ['$0{,}20$', '$0{,}40$', '$0{,}80$', '$1{,}20$', '$1{,}60$', 'bassin',
                                           'étalons : $c$ en mg/L, après ajout du réactif'],
    'preparer-un-etalon-par-dilution': ['$S_0$', 'étalon : $0{,}40$ mg/L',
                                        'prélever\\\\\\textcolor{otGreenDark}{$V_0 = 10{,}0$ mL} de $S_0$\\\\à la pipette jaugée',
                                        'les verser dans\\\\la fiole jaugée\\\\de $50{,}0$ mL',
                                        'compléter à l’eau\\\\jusqu’au trait,\\\\boucher, agiter'],
    'droite-d-etalonnage-des-nitrites': ['droite moyenne : $A = k\\,c$\\\\avec $k \\approx 0{,}76$ L/mg', '$0$', '$0{,}2$', '$0{,}4$', '$0{,}6$',
                                         '$0{,}8$', '$1{,}0$', '$1{,}2$', '$1{,}4$', '$1{,}6$', '$1{,}8$', '$0$', '$0{,}2$', '$0{,}4$', '$0{,}6$',
                                         '$0{,}8$', '$1{,}0$', '$1{,}2$', '$1{,}4$', '$c$ (mg/L)', '$A$',
                                         'droite moyenne : $A = k\\,c$\\\\avec $k \\approx 0{,}76$ L/mg'],
    'nitrites-du-bassin-sur-la-droite': ['seuil d’alerte : $0{,}30$ mg/L', 'bassin : $c \\approx 0{,}35$ mg/L', '$0$', '$0{,}2$', '$0{,}4$',
                                         '$0{,}6$', '$0{,}8$', '$1{,}0$', '$1{,}2$', '$1{,}4$', '$1{,}6$', '$1{,}8$', '$0$', '$0{,}2$', '$0{,}4$',
                                         '$0{,}6$', '$0{,}8$', '$1{,}0$', '$1{,}2$', '$1{,}4$', '$c$ (mg/L)', '$A$',
                                         'seuil d’alerte : $0{,}30$ mg/L', 'bassin : $c \\approx 0{,}35$ mg/L'],
    'nitrites-apres-le-renouvellement': ['$0$', '$0{,}10$', '$0{,}20$', '$0{,}30$', '$0{,}40$', '$c$ (mg/L)', 'seuil d’alerte', '$0{,}35$ mg/L',
                                         '$0{,}21$ mg/L', 'avant', 'après : $40$ \\% d’eau neuve'],
    'spectre-de-la-solution-rose': ['étalon à $2{,}00$ mg/L', '$400$', '$450$', '$500$', '$550$', '$600$', '$650$', '$700$', '$750$', '$0$',
                                    '$0{,}1$', '$0{,}2$', '$0{,}3$', '$0{,}4$', '$0{,}5$', '$0{,}6$', '$0{,}7$', '$\\lambda$ (nm)', '$A$',
                                    'étalon à $2{,}00$ mg/L'],
    'choix-de-la-longueur-d-onde-515-nm': ['vert : de $490$ à $570$ nm', '$\\lambda_{\\max} = 515$ nm', 'couleur perçue :\\\\magenta (rose)',
                                           '$400$', '$450$', '$500$', '$550$', '$600$', '$650$', '$700$', '$750$', '$0$', '$0{,}1$', '$0{,}2$',
                                           '$0{,}3$', '$0{,}4$', '$0{,}5$', '$0{,}6$', '$0{,}7$', '$\\lambda$ (nm)', '$A$',
                                           'vert : de $490$ à $570$ nm', '$\\lambda_{\\max} = 515$ nm', 'couleur perçue :\\\\magenta (rose)'],
    'droite-d-etalonnage-du-chlore': ['$A = k\\,c$, avec $k = 0{,}280$ L/mg', '$0$', '$0{,}5$', '$1{,}0$', '$1{,}5$', '$2{,}0$', '$2{,}5$',
                                      '$3{,}0$', '$0$', '$0{,}1$', '$0{,}2$', '$0{,}3$', '$0{,}4$', '$0{,}5$', '$0{,}6$', '$0{,}7$', '$0{,}8$',
                                      '$0{,}9$', '$c$ (mg/L)', '$A$', '$A = k\\,c$, avec $k = 0{,}280$ L/mg'],
    'chlore-libre-de-la-piscine': ['autorisé : de $0{,}4$ à $1{,}4$ mg/L', 'chlore libre : $0{,}85$ mg/L', '$0$', '$0{,}5$', '$1{,}0$', '$1{,}5$',
                                   '$2{,}0$', '$2{,}5$', '$3{,}0$', '$0$', '$0{,}1$', '$0{,}2$', '$0{,}3$', '$0{,}4$', '$0{,}5$', '$0{,}6$',
                                   '$0{,}7$', '$0{,}8$', '$0{,}9$', '$c$ (mg/L)', '$A$', 'autorisé : de $0{,}4$ à $1{,}4$ mg/L',
                                   'chlore libre : $0{,}85$ mg/L'],
    'chlore-libre-et-chlore-combine': ['$0$', '$0{,}2$', '$0{,}4$', '$0{,}6$', '$0{,}8$', '$1{,}0$', '$1{,}2$', '$1{,}4$', '$1{,}6$', '$c$ (mg/L)',
                                       '$1{,}4$', '$0{,}4$', '$0{,}6$', '$0{,}85$', '$0{,}70$', '$1{,}55$', 'libre', 'combiné', 'total'],
    'carte-exercices-beer-lambert': ['Loi de Beer-Lambert', 'Exercices corrigés · Première', 'Les bonbons bleus à la spiruline',
                                     'La vitamine B2 d’une ampoule buvable', 'Les nitrites du bassin aux carpes koï',
                                     'Type bac : le chlore d’une piscine'],
}
TEXTES = {
    'spectres-des-bonbons-bleu-et-vert': ['bonbon bleu', 'bonbon vert', '$400$', '$450$', '$500$', '$550$', '$600$', '$650$', '$700$', '$750$',
                                          '$0$', '$0{,}2$', '$0{,}4$', '$0{,}6$', '$0{,}8$', '$1{,}0$', '$\\lambda$ (nm)', '$A$', 'bonbon bleu',
                                          'bonbon vert'],
    'longueur-d-onde-absorbee-par-la-spiruline': ['orange : de $590$ à $630$ nm', '$\\lambda_{\\max} = 620$ nm', '$400$', '$450$', '$500$', '$550$',
                                                  '$600$', '$650$', '$700$', '$750$', '$0$', '$0{,}2$', '$0{,}4$', '$0{,}6$', '$0{,}8$', '$1{,}0$',
                                                  '$\\lambda$ (nm)', '$A$', 'orange : de $590$ à $630$ nm', '$\\lambda_{\\max} = 620$ nm'],
    'cercle-chromatique-du-bonbon-bleu': ['rouge', 'jaune', 'vert', 'cyan', 'bleu', 'magenta', 'absorbé :\\\\orange, $620$ nm',
                                          'perçu :\\\\bleu-cyan'],
    'spectre-du-bonbon-vert': ['absorbés :\\\\violet, bleu', 'transmis :\\\\vert', 'absorbés :\\\\orange, rouge', 'curcumine', 'spiruline', '$400$',
                               '$450$', '$500$', '$550$', '$600$', '$650$', '$700$', '$750$', '$0$', '$0{,}2$', '$0{,}4$', '$0{,}6$', '$0{,}8$',
                               '$1{,}0$', '$\\lambda$ (nm)', '$A$', 'absorbés :\\\\violet, bleu', 'transmis :\\\\vert',
                               'absorbés :\\\\orange, rouge', 'curcumine', 'spiruline'],
    'spiruline-des-deux-bonbons-a-620-nm': ['bonbon bleu : $0{,}72$', 'bonbon vert : $0{,}48$', '$620$ nm',
                                            '$\\dfrac{0{,}48}{0{,}72} \\approx 0{,}67$', '$400$', '$450$', '$500$', '$550$', '$600$', '$650$',
                                            '$700$', '$750$', '$0$', '$0{,}2$', '$0{,}4$', '$0{,}6$', '$0{,}8$', '$1{,}0$', '$\\lambda$ (nm)', '$A$',
                                            'bonbon bleu : $0{,}72$', 'bonbon vert : $0{,}48$', '$620$ nm',
                                            '$\\dfrac{0{,}48}{0{,}72} \\approx 0{,}67$'],
    'mesure-au-spectrophotometre': ['lampe', 'monochromateur', '$445$ nm', '$\\ell = 1{,}00$ cm', 'cuve', 'détecteur', '$A = 0{,}226$'],
    'concentration-annoncee-par-la-notice': ['$m = 1{,}4$ mg dans $V = 10{,}0$ mL', '$c_m = 0{,}14$ g/L',
                                             '$c \\approx 3{,}72 \\times 10^{-4}$ mol/L', '$\\div\\, V$, avec $V = 10{,}0 \\times 10^{-3}$ L',
                                             '$\\div\\, M$, avec $M = 376$ g/mol'],
    'absorbance-trop-grande-sans-dilution': ['$0$', '$1$', '$2$', '$3$', '$4$', '$5$', '$A$', 'limite de mesure', '$A \\approx 4{,}54$',
                                             '$A \\approx 0{,}23$', 'ampoule pure', 'diluée $20$ fois'],
    'droite-de-beer-lambert-de-la-vitamine-b2': ['pente : $\\varepsilon\\,\\ell = 1{,}22 \\times 10^{4}$ L/mol',
                                                 '$c \\approx 1{,}85 \\times 10^{-5}$ mol/L', '$0$', '$0{,}5$', '$1{,}0$', '$1{,}5$', '$2{,}0$',
                                                 '$2{,}5$', '$3{,}0$', '$0$', '$0{,}05$', '$0{,}10$', '$0{,}15$', '$0{,}20$', '$0{,}25$', '$0{,}30$',
                                                 '$0{,}35$', '$0{,}40$', '$c$ ($10^{-5}$ mol/L)', '$A$',
                                                 'pente : $\\varepsilon\\,\\ell = 1{,}22 \\times 10^{4}$ L/mol',
                                                 '$c \\approx 1{,}85 \\times 10^{-5}$ mol/L'],
    'masse-de-vitamine-b2-dans-l-ampoule': ['solution diluée : $c \\approx 1{,}85 \\times 10^{-5}$ mol/L',
                                            'ampoule : $c \\approx 3{,}70 \\times 10^{-4}$ mol/L', '$m \\approx 1{,}39$ mg, notice : $1{,}4$ mg',
                                            '$\\times\\, 20$, le facteur de dilution',
                                            '$\\times\\, V \\times M$, avec $V = 10{,}0 \\times 10^{-3}$ L'],
    'gamme-de-nitrites-et-eau-du-bassin': ['$0{,}20$', '$0{,}40$', '$0{,}80$', '$1{,}20$', '$1{,}60$', 'bassin',
                                           'étalons : $c$ en mg/L, après ajout du réactif'],
    'preparer-un-etalon-par-dilution': ['$S_0$', 'étalon : $0{,}40$ mg/L',
                                        'prélever\\\\\\textcolor{otGreenDark}{$V_0 = 10{,}0$ mL} de $S_0$\\\\à la pipette jaugée',
                                        'les verser dans\\\\la fiole jaugée\\\\de $50{,}0$ mL',
                                        'compléter à l’eau\\\\jusqu’au trait,\\\\boucher, agiter'],
    'droite-d-etalonnage-des-nitrites': ['droite moyenne : $A = k\\,c$\\\\avec $k \\approx 0{,}76$ L/mg', '$0$', '$0{,}2$', '$0{,}4$', '$0{,}6$',
                                         '$0{,}8$', '$1{,}0$', '$1{,}2$', '$1{,}4$', '$1{,}6$', '$1{,}8$', '$0$', '$0{,}2$', '$0{,}4$', '$0{,}6$',
                                         '$0{,}8$', '$1{,}0$', '$1{,}2$', '$1{,}4$', '$c$ (mg/L)', '$A$',
                                         'droite moyenne : $A = k\\,c$\\\\avec $k \\approx 0{,}76$ L/mg'],
    'nitrites-du-bassin-sur-la-droite': ['seuil d’alerte : $0{,}30$ mg/L', 'bassin : $c \\approx 0{,}35$ mg/L', '$0$', '$0{,}2$', '$0{,}4$',
                                         '$0{,}6$', '$0{,}8$', '$1{,}0$', '$1{,}2$', '$1{,}4$', '$1{,}6$', '$1{,}8$', '$0$', '$0{,}2$', '$0{,}4$',
                                         '$0{,}6$', '$0{,}8$', '$1{,}0$', '$1{,}2$', '$1{,}4$', '$c$ (mg/L)', '$A$',
                                         'seuil d’alerte : $0{,}30$ mg/L', 'bassin : $c \\approx 0{,}35$ mg/L'],
    'nitrites-apres-le-renouvellement': ['$0$', '$0{,}10$', '$0{,}20$', '$0{,}30$', '$0{,}40$', '$c$ (mg/L)', 'seuil d’alerte', '$0{,}35$ mg/L',
                                         '$0{,}21$ mg/L', 'avant', 'après : $40$ \\% d’eau neuve'],
    'spectre-de-la-solution-rose': ['étalon à $2{,}00$ mg/L', '$400$', '$450$', '$500$', '$550$', '$600$', '$650$', '$700$', '$750$', '$0$',
                                    '$0{,}1$', '$0{,}2$', '$0{,}3$', '$0{,}4$', '$0{,}5$', '$0{,}6$', '$0{,}7$', '$\\lambda$ (nm)', '$A$',
                                    'étalon à $2{,}00$ mg/L'],
    'choix-de-la-longueur-d-onde-515-nm': ['vert : de $490$ à $570$ nm', '$\\lambda_{\\max} = 515$ nm', 'couleur perçue :\\\\magenta (rose)',
                                           '$400$', '$450$', '$500$', '$550$', '$600$', '$650$', '$700$', '$750$', '$0$', '$0{,}1$', '$0{,}2$',
                                           '$0{,}3$', '$0{,}4$', '$0{,}5$', '$0{,}6$', '$0{,}7$', '$\\lambda$ (nm)', '$A$',
                                           'vert : de $490$ à $570$ nm', '$\\lambda_{\\max} = 515$ nm', 'couleur perçue :\\\\magenta (rose)'],
    'droite-d-etalonnage-du-chlore': ['$A = k\\,c$, avec $k = 0{,}280$ L/mg', '$0$', '$0{,}5$', '$1{,}0$', '$1{,}5$', '$2{,}0$', '$2{,}5$',
                                      '$3{,}0$', '$0$', '$0{,}1$', '$0{,}2$', '$0{,}3$', '$0{,}4$', '$0{,}5$', '$0{,}6$', '$0{,}7$', '$0{,}8$',
                                      '$0{,}9$', '$c$ (mg/L)', '$A$', '$A = k\\,c$, avec $k = 0{,}280$ L/mg'],
    'chlore-libre-de-la-piscine': ['autorisé : de $0{,}4$ à $1{,}4$ mg/L', 'chlore libre : $0{,}85$ mg/L', '$0$', '$0{,}5$', '$1{,}0$', '$1{,}5$',
                                   '$2{,}0$', '$2{,}5$', '$3{,}0$', '$0$', '$0{,}1$', '$0{,}2$', '$0{,}3$', '$0{,}4$', '$0{,}5$', '$0{,}6$',
                                   '$0{,}7$', '$0{,}8$', '$0{,}9$', '$c$ (mg/L)', '$A$', 'autorisé : de $0{,}4$ à $1{,}4$ mg/L',
                                   'chlore libre : $0{,}85$ mg/L'],
    'chlore-libre-et-chlore-combine': ['$0$', '$0{,}2$', '$0{,}4$', '$0{,}6$', '$0{,}8$', '$1{,}0$', '$1{,}2$', '$1{,}4$', '$1{,}6$', '$c$ (mg/L)',
                                       '$1{,}4$', '$0{,}4$', '$0{,}6$', '$0{,}85$', '$0{,}70$', '$1{,}55$', 'libre', 'combiné', 'total'],
    'carte-exercices-beer-lambert': ['Loi de Beer-Lambert', 'Exercices corrigés · Première', 'Les bonbons bleus à la spiruline',
                                     'La vitamine B2 d’une ampoule buvable', 'Les nitrites du bassin aux carpes koï',
                                     'Type bac : le chlore d’une piscine'],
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


# --- textes des schémas recalculés
LMAX_ = "$\\lambda_{\\max} = "
for i, m_ in ((0, "bonbon bleu"), (0, "bonbon vert"),
              (1, f"{D_OR[2]} : de ${D_OR[0]}$ à ${D_OR[1]}$ nm"), (1, f"{LMAX_}{SPIR[0]}$ nm"),
              (2, f"absorbé :\\\\{D_OR[2]}, ${SPIR[0]}$ nm"), (2, "perçu :\\\\bleu-cyan"),
              (3, "absorbés :\\\\violet, bleu"), (3, "transmis :\\\\vert"), (3, "absorbés :\\\\orange, rouge"), (3, "curcumine"), (3, "spiruline"),
              (4, f"bonbon bleu : ${fr(AB1, 2)}$"), (4, f"bonbon vert : ${fr(AV1, 2)}$"), (4, f"${SPIR[0]}$ nm"),
              (4, f"$\\dfrac{{{fr(AV1, 2)}}}{{{fr(AB1, 2)}}} \\approx {fr(R1, 2)}$"),
              (5, "lampe"), (5, "monochromateur"), (5, f"${LAM2}$ nm"), (5, f"$\\ell = {fr(L2, 2)}$ cm"), (5, "cuve"), (5, "détecteur"), (5, f"$A = {fr(A2, 3)}$"),
              (6, f"$m = {fr(MN2)}$ mg dans $V = {fr(V2, 1)}$ mL"), (6, f"$c_m = {fr(CM2)}$ g/L"), (6, f"$c \\approx {sci(C2, 2)}$ mol/L"),
              (6, f"$\\div\\, V$, avec $V = {fr(V2, 1)} \\times 10^{{-3}}$ L"), (6, f"$\\div\\, M$, avec $M = {fr(MM2)}$ g/mol"),
              (7, "limite de mesure"), (7, f"$A \\approx {fr(APUR2, 2)}$"), (7, f"$A \\approx {fr(APUR2 / F2, 2)}$"), (7, "ampoule pure"),
              (7, f"diluée ${fr(F2)}$ fois"),
              (8, f"pente : $\\varepsilon\\,\\ell = {sci(EPS2 * L2, 2)}$ L/mol"), (8, f"$c \\approx {sci(CDIL2, 2)}$ mol/L"),
              (9, f"solution diluée : $c \\approx {sci(CDIL2, 2)}$ mol/L"), (9, f"ampoule : $c \\approx {sci(CAMP2, 2)}$ mol/L"),
              (9, f"$m \\approx {fr(M2 * 1000, 2)}$ mg, notice : ${fr(MN2)}$ mg"), (9, f"$\\times\\, {fr(F2)}$, le facteur de dilution"),
              (9, f"$\\times\\, V \\times M$, avec $V = {fr(V2, 1)} \\times 10^{{-3}}$ L"),
              (10, "bassin"), (10, "étalons : $c$ en mg/L, après ajout du réactif"),
              (11, "$S_0$"), (11, f"étalon : ${fr(ET3[1], 2)}$ mg/L"),
              (11, f"prélever\\\\\\textcolor{{otGreenDark}}{{$V_0 = {fr(V03, 1)}$ mL}} de $S_0$\\\\à la pipette jaugée"),
              (11, f"les verser dans\\\\la fiole jaugée\\\\de ${fr(VF3, 1)}$ mL"), (11, "compléter à l’eau\\\\jusqu’au trait,\\\\boucher, agiter"),
              (12, f"droite moyenne : $A = k\\,c$\\\\avec $k \\approx {fr(K3R, 2)}$ L/mg"),
              (13, f"seuil d’alerte : ${fr(SE3, 2)}$ mg/L"), (13, f"bassin : $c \\approx {fr(CB3, 2)}$ mg/L"),
              (14, "seuil d’alerte"), (14, f"${fr(CB3, 2)}$ mg/L"), (14, f"${fr(CA3, 2)}$ mg/L"), (14, "avant"), (14, f"après : ${fr(RN3 * 100)}$ \\% d’eau neuve"),
              (15, f"étalon à ${fr(ET4[3], 2)}$ mg/L"),
              (16, f"vert : de ${VERT_[0]}$ à ${VERT_[1]}$ nm"), (16, f"{LMAX_}{BD4[0]}$ nm"), (16, "couleur perçue :\\\\magenta (rose)"),
              (17, f"$A = k\\,c$, avec $k = {fr(K4R, 3)}$ L/mg"),
              (18, f"autorisé : de ${fr(LIB4[0], 1)}$ à ${fr(LIB4[1], 1)}$ mg/L"), (18, f"chlore libre : ${fr(CL4, 2)}$ mg/L"),
              (19, f"${fr(LIB4[1], 1)}$"), (19, f"${fr(LIB4[0], 1)}$"), (19, f"${fr(CMAX4, 1)}$"), (19, f"${fr(CL4, 2)}$"), (19, f"${fr(CC4, 2)}$"),
              (19, f"${fr(CT4, 2)}$"), (19, "libre"), (19, "combiné"), (19, "total")):
    dans_texte(i, m_)
ok([t_ for t_ in T_.get(NOM[10], []) if t_.startswith("$")] == [f"${fr(c_, 2)}$" for c_ in ET3], "Ex3, énoncé : concentrations des cinq étalons")
ok(ET4[3] == 2, "Ex4, énoncé : le spectre est celui de l’étalon à 2,00 mg/L")
# les images des énoncés ne donnent pas les réponses
REPONSES = {
    NOM[0]: ["620", "425", "\\lambda_{\\max}", "λmax", "orange", "cyan", "0{,}72", "0,72", "0{,}48", "0,48", "0{,}55", "0,55", "0{,}67", "0,67", "spiruline",
             "curcumine", "transmis", "absorbé", "absorbés"],
    NOM[5]: ["4{,}54", "4,54", "0{,}23", "0,23", "1{,}85", "1,85", "3{,}72", "3,72", "3{,}70", "3,70", "1{,}39", "1,39", "0{,}14", "0,14", "20", "diluée", "dilution",
             "fiole", "pipette"],
    NOM[10]: ["0{,}35", "0,35", "0{,}76", "0,76", "10{,}0", "10,0", "0{,}21", "0,21", "0{,}16", "0,16", "k", "droite", "seuil", "V_0", "V₀"],
    NOM[15]: ["515", "\\lambda_{\\max}", "λmax", "vert", "magenta", "0{,}280", "0,280", "0{,}85", "0,85", "1{,}55", "1,55", "0{,}70", "0,70", "0{,}558",
              "0,558"],
}
for nom, reps in REPONSES.items():
    tout = " ".join(textes(code.get(nom, ""))) + " " + next((f["alt"] for f in INFO["figures"] if f["nom"] == nom), "")
    for rep in reps:
        ok(not re.search(rf"(?<![\w,{{}}]){re.escape(rep)}(?![\w,{{}}])", tout), f"{nom} : l’énoncé donne une réponse ({rep})")
    ok("otGreenDark" not in code.get(nom, "otGreenDark") and "otGreen!" not in code.get(nom, ""), f"{nom} : pas de réponse en vert dans l’énoncé")


def suit(pts, x_de, y_de, dates_, quoi, tol=0.0006):
    """Courbe recalculée point par point : abscisse et ordonnée exactes de chaque point."""
    ok(len(pts) == len(dates_), f"{quoi} : {len(pts)} points pour {len(dates_)} valeurs")
    for (x, y), d_ in zip(pts, dates_):
        ok(proche(x, x_de(d_), tol) and proche(y, y_de(d_), tol), f"{quoi} : point ({x}, {y}) pour {float(d_)}")


def axe(c_, quoi, xs, x_de, ys, y_de, xd=0, yd=0):
    """Graduations d'un repère de figures.py (« Graphe ») : chaque valeur à sa place."""
    for v in xs:
        tx = "$0$" if v == 0 else f"${fr(v, xd)}$"
        ok(any(n_[3] == tx and "anchor=north," in n_[0] and proche(n_[1], x_de(v)) and proche(n_[2], -0.08) for n_ in noeuds(c_)), f"{quoi} : graduation {tx} (abscisses)")
    for v in ys:
        ty = "$0$" if v == 0 else f"${fr(v, yd)}$"
        ok(any(n_[3] == ty and "anchor=east," in n_[0] and proche(n_[1], -0.08) and proche(n_[2], y_de(v)) for n_ in noeuds(c_)), f"{quoi} : graduation {ty}")


def fleches_axes(c_, lx, ly, quoi):
    fl_ = sorted((round(s_[1], 3), round(s_[2], 3), round(s_[3], 3), round(s_[4], 3)) for s_ in fleches(c_, "otMuted"))
    ok(fl_ == sorted([(0, 0, round(lx + 0.35, 3), 0), (0, 0, 0, round(ly + 0.35, 3))]), f"{quoi} : axes")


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
    return bx


def vertical(s_):
    return proche(s_[1], s_[3])


def horizontal(s_):
    return proche(s_[2], s_[4])


def seuils(c_):
    return [s_ for s_ in segments(c_) if s_[0] == "cSeuil, line width=1.0pt, dash pattern=on 4pt off 2pt"]


def croix(c_, coul):
    """Points d'étalonnage dessinés en croix : centre de chaque paire de segments."""
    s_ = [s_ for s_ in segments(c_) if s_[0] == f"{coul}, line width=1.1pt"]
    ok(len(s_) % 2 == 0 and all(proche(abs(a[3] - a[1]), 0.14) and proche(abs(a[4] - a[2]), 0.14) for a in s_), f"croix {coul} : branches de 0,14 cm")
    return sorted(R3_((a[1] + a[3]) / 2, (a[2] + a[4]) / 2) for a in s_[::2])


def barres(c_, coul):
    return sorted((r_[1], r_[2], r_[3], r_[4]) for r_ in pleins(c_, coul))


def sur_droite(pt, fin_, quoi):
    """Point lu sur une droite qui part de l'origine et passe par fin_."""
    ok(abs(pt[0] * fin_[1] - pt[1] * fin_[0]) <= 0.004 * max(1.0, fin_[0]), f"{quoi} : point lu hors de la droite")


# --- spectres : repère de 7,0 cm pour 350 nm (0,02 cm par nm) ; 3,6 cm pour A = 1 (Ex1) ou A = 0,7 (Ex4)
GF = lambda l_, b_, a_: float(a_) * math.exp(-((float(l_) - b_[0]) ** 2) / (2 * b_[1] ** 2))      # noqa: E731
XS = lambda l_: (float(l_) - 400) * 7.0 / 350                                                    # noqa: E731
YS1 = lambda a_: float(a_) * 3.6                                                                  # noqa: E731
YS4 = lambda a_: float(a_) * 3.6 / 0.7                                                            # noqa: E731
SP_BLEU = lambda l_: GF(l_, SPIR, AB1)                                                            # noqa: E731
SP_VERT = lambda l_: GF(l_, SPIR, AV1) + GF(l_, CURC, AC1)                                        # noqa: E731
SP_DPD = lambda l_: GF(l_, BD4, A4[3])                                                            # noqa: E731
LAMS = list(range(400, 751, 5))
ok(FIG.LAMBDAS == LAMS, "spectres : un point tous les 5 nm, de 400 à 750 nm")


def repere_spectre(i, ys, y_de, n_y, quoi):
    grille(CODE[i], 15, n_y, quoi)
    axe(CODE[i], quoi, range(400, 751, 50), XS, ys, y_de, 0, 1)
    fleches_axes(CODE[i], 7.0, 3.6, quoi)
    ok("$\\lambda$ (nm)" in T_.get(NOM[i], []) and "$A$" in T_.get(NOM[i], []), f"{quoi} : noms des axes")


def spectre(i, coul, f_, y_de, quoi):
    cs_ = courbes(CODE[i], coul)
    ok(len(cs_) == 1, f"{quoi} : {len(cs_)} courbe(s) {coul}")
    suit(cs_[0] if cs_ else [], XS, lambda l_: y_de(f_(l_)), LAMS, quoi)


Y1_ = [F(j, 5) for j in range(6)]
Y4_ = [F(j, 10) for j in range(8)]
for i in range(5):
    if i != 2:
        repere_spectre(i, Y1_, YS1, 11, f"Ex1, figure {i + 1}")
for i in (15, 16):
    repere_spectre(i, Y4_, YS4, 15, f"Ex4, figure {i - 14}")
for i, coul, f_ in ((0, "cSpiruline", SP_BLEU), (0, "cBonbonVert", SP_VERT), (1, "cSpiruline", SP_BLEU), (3, "cBonbonVert", SP_VERT), (4, "cSpiruline", SP_BLEU),
                    (4, "cBonbonVert", SP_VERT)):
    spectre(i, coul, f_, YS1, f"{NOM[i]} : spectre {coul}")
for i in (15, 16):
    spectre(i, "cDPD", SP_DPD, YS4, f"{NOM[i]} : spectre de la solution rose")
ok(not courbes(CODE[1], "cBonbonVert") and not courbes(CODE[3], "cSpiruline"), "Ex1 : un seul spectre par question 1 et 3")
# Ex1 Q1 : sommet à 620 nm (lecture verte), domaine orange en bande de couleur
P620 = (XS(SPIR[0]), YS1(AB1))
lecture(CODE[1], VERT, [P620], "Ex1 Q1 : lecture du maximum à 620 nm", horizontal=False)
ok(memes(points_(CODE[1], VERT), [P620]), "Ex1 Q1 : point du maximum")
COUL_DOM = {d_[2]: d_[3] for d_ in DOM}
ok(memes(barres(CODE[1], f"{COUL_DOM['orange']}!20"), [(XS(D_OR[0]), 0, XS(D_OR[1]), 3.6)]), "Ex1 Q1 : bande du domaine orange, de 590 à 630 nm")
# Ex1 Q3 : bandes absorbées et transmise
for (a_, b_), coul in zip(BV, (COUL_DOM["violet"] + "!15", COUL_DOM["vert"] + "!20", COUL_DOM["orange"] + "!20")):
    ok(memes(barres(CODE[3], coul), [(XS(a_), 0, XS(b_), 3.6)]), f"Ex1 Q3 : bande {coul} de {a_} à {b_} nm")
n_ = {t_[3]: t_ for t_ in noeuds(CODE[3])}
ok(n_.get("curcumine", ("", 9))[1] < XS(BV[0][1]) and n_.get("spiruline", ("", 0))[1] > XS(SPIR[0]) and XS(BV[1][0]) < n_.get("transmis :\\\\vert", ("", 0))[1]
   < XS(BV[1][1]), "Ex1 Q3 : chaque étiquette sur sa bande")
# Ex1 Q4 : lectures à 620 nm
lecture(CODE[4], VERT, [(XS(SPIR[0]), YS1(AB1)), (XS(SPIR[0]), YS1(AV1))], "Ex1 Q4 : lectures des deux absorbances", vertical=False)
lecture(CODE[4], GRIS, [P620], "Ex1 Q4 : repère de 620 nm", horizontal=False)
ok(memes(points_(CODE[4], "cSpiruline"), [P620]) and memes(points_(CODE[4], "cBonbonVert"), [(XS(SPIR[0]), YS1(AV1))]), "Ex1 Q4 : points lus")

# --- Ex1 Q2 : cercle chromatique (rayon 1,3 cm), couleurs complémentaires diamétralement opposées
SECT = {m.group(1): int(m.group(4)) + 30 for m in re.finditer(r"\\fill\[(c\w+)\] \(0\.000,0\.000\) -- \((-?[\d.]+),(-?[\d.]+)\) arc\[start angle=(-?\d+), "
                                                             r"end angle=(-?\d+), radius=1\.300\] -- cycle;", CODE[2])
        if int(m.group(5)) - int(m.group(4)) == 60 and proche(float(m.group(2)), 1.3 * math.cos(math.radians(int(m.group(4)))))
        and proche(float(m.group(3)), 1.3 * math.sin(math.radians(int(m.group(4)))))}
NOMS_C = {"rouge": "cRouge", "jaune": "cJaune", "vert": "cVert", "cyan": "cCyan", "bleu": "cBleu", "magenta": "cMagenta"}
ok(set(SECT) == set(NOMS_C.values()) and sorted(SECT.values()) == list(range(0, 360, 60)), "Ex1 Q2 : six secteurs de 60° qui couvrent le cercle")
A_ = lambda n: SECT.get(NOMS_C[n], -999)                                    # noqa: E731
ok(all((A_(a) - A_(b)) % 360 == 180 for a, b in (("rouge", "cyan"), ("jaune", "bleu"), ("vert", "magenta"))), "Ex1 Q2 : couleurs complémentaires opposées")
ok([A_(n) for n in ("rouge", "jaune", "vert", "cyan", "bleu", "magenta")] == [0, 60, 120, 180, 240, 300], "Ex1 Q2 : ordre des couleurs sur le cercle")
for nom_c in NOMS_C:
    x_, y_ = 1.42 * math.cos(math.radians(A_(nom_c))), 1.42 * math.sin(math.radians(A_(nom_c)))
    ok(any(t_[3] == nom_c and proche(t_[1], x_) and proche(t_[2], y_) for t_ in noeuds(CODE[2])), f"Ex1 Q2 : nom « {nom_c} » à sa place, hors du disque")
AOR = (A_("rouge") + A_("jaune")) / 2                                       # l'orange, entre le rouge et le jaune
ROND = {o: (x, y) for o, x, y, r in cercles(CODE[2]) if proche(r, 0.12)}
pc_ = (1.3 * math.cos(math.radians(AOR)), 1.3 * math.sin(math.radians(AOR)))
ok(memes([ROND.get("otInk, line width=0.8pt, fill=cOrange", (9, 9))], [pc_]) and memes([ROND.get("otInk, line width=0.8pt, fill=white", (9, 9))], [(-pc_[0], -pc_[1])])
   and A_("cyan") < AOR + 180 < A_("bleu"), "Ex1 Q2 : orange absorbé et couleur perçue (entre le cyan et le bleu), diamétralement opposés")
fl_ = fleches(CODE[2], VERT)
ok(len(fl_) == 1 and memes([fl_[0][1:]], [(1.14 * math.cos(math.radians(AOR)), 1.14 * math.sin(math.radians(AOR)), -1.14 * math.cos(math.radians(AOR)),
                                           -1.14 * math.sin(math.radians(AOR)))]), "Ex1 Q2 : flèche de l’orange vers son opposé, par le centre")

# --- teintes : couleurs du cercle à leur angle, couleur de chaque solution complémentaire de la lumière absorbée
import colorsys  # noqa: E402
HEX = dict(re.findall(r"\\definecolor\{(c[A-Z]\w*)\}\{HTML\}\{(\w{6})\}", FIG.PREAMBULE_EXTRA))


def teinte_(nom_c):
    h_ = HEX.get(nom_c, "000000")
    return colorsys.rgb_to_hls(*(int(h_[j:j + 2], 16) / 255 for j in (0, 2, 4)))[0] * 360


def ecart_(a, b):
    return abs((a - b + 180) % 360 - 180)


ok(all(ecart_(teinte_(c_), A_(n)) <= 40 for n, c_ in NOMS_C.items()) and 0 < teinte_("cOrange") < 60, "couleurs du cercle : teinte à leur angle")
ok(ecart_(teinte_("cSpiruline"), AOR + 180) <= 30 and ecart_(teinte_("cRiboflavine"), A_("jaune")) <= 25 and ecart_(teinte_("cCurcumine"), A_("jaune")) <= 25
   and ecart_(teinte_("cBonbonVert"), A_("vert")) <= 40 and ecart_(teinte_("cNitrite"), A_("magenta")) <= 45 and ecart_(teinte_("cDPD"), A_("magenta")) <= 45,
   "couleur de chaque solution : la complémentaire de la lumière absorbée")

# --- Ex2, énoncé : spectrophotomètre (faisceau horizontal, cuve traversée dans la solution)
S_ = FIG.SPECTRO
yb_ = S_["y"]
FAISCEAU = sorted(s_[1:] for s_ in segments(CODE[5]) if horizontal(s_) and proche(s_[2], yb_) and not s_[0].startswith("otInk!60,"))
ok(memes(FAISCEAU, [(S_["lampe"] + 0.55, yb_, S_["mono"][0], yb_), (S_["mono"][1], yb_, S_["cuve"][0], yb_), (S_["cuve"][0], yb_, S_["cuve"][1], yb_),
                    (S_["cuve"][1], yb_, S_["detect"][0], yb_), (S_["detect"][1], yb_, S_["ecran"][0], yb_)]), "Ex2 : faisceau de la lampe à l’écran, sans coupure")
ok(sum(1 for s_ in fleches(CODE[5], COUL_DOM[domaine(LAM2)]) if proche(s_[2], yb_)) == 1, "Ex2 : lumière de 445 nm dessinée en bleu après le monochromateur")
ok(memes(barres(CODE[5], "cRiboflavine!45"), [(S_["cuve"][0] + S_["paroi"], S_["bas"] + S_["paroi"], S_["cuve"][1] - S_["paroi"], S_["liquide"])])
   and S_["bas"] + S_["paroi"] < yb_ < S_["liquide"] < S_["haut"], "Ex2 : la lumière traverse la solution jaune, sous sa surface")
ok(memes([c_[1:] for c_ in cotes(CODE[5])], [(S_["cuve"][0] + S_["paroi"], S_["bas"] - 0.25, S_["cuve"][1] - S_["paroi"], S_["bas"] - 0.25)]),
   "Ex2 : la cote ℓ mesure l’épaisseur de solution traversée")
# Ex2 Q1 et Q4 : calculs en chaîne
chaine_ok(CODE[6], "cRiboflavine", 3, "Ex2 Q1")
chaine_ok(CODE[9], "cRiboflavine", 3, "Ex2 Q4")
# Ex2 Q2 : barres à la même échelle (0,72 cm par unité d'absorbance), limite de mesure
K2_ = FIG.BARRES2["k"]
x1_, x2_ = FIG.BARRES2["x"]
w2_ = FIG.BARRES2["w"]
ok(memes(barres(CODE[7], "cRiboflavine!70"), [(x1_ - w2_ / 2, 0, x1_ + w2_ / 2, float(FIG.EX2_A_PUR) * K2_), (x2_ - w2_ / 2, 0, x2_ + w2_ / 2, float(FIG.EX2_A_PUR / F2) * K2_)])
   and FIG.EX2_A_PUR == EPS2 * L2 * C2, "Ex2 Q2 : hauteur des barres proportionnelle à l’absorbance")
ok(memes([s_[1:] for s_ in seuils(CODE[7])], [(0, float(LIM2) * K2_, FIG.BARRES2["largeur"], float(LIM2) * K2_)]), "Ex2 Q2 : limite de mesure A = 2")
ok(all(any(t_[3] == ("$0$" if v == 0 else f"${v}$") and proche(t_[2], v * K2_) for t_ in noeuds(CODE[7])) for v in range(6)), "Ex2 Q2 : graduations de 0 à 5")
# Ex2 Q3 : droite A = ε ℓ c (abscisses en 10⁻⁵ mol/L : 7/3 cm par unité ; 9 cm par unité d'absorbance)
X8 = lambda c_: float(c_) * 7.0 / 3                                          # noqa: E731
Y8 = lambda a_: float(a_) * 9.0                                              # noqa: E731
grille(CODE[8], 13, 17, "Ex2 Q3")
axe(CODE[8], "Ex2 Q3", [F(j, 2) for j in range(7)], X8, [F(j, 20) for j in range(9)], Y8, 1, 2)
fleches_axes(CODE[8], 7.0, 3.6, "Ex2 Q3")
d8 = courbes(CODE[8], "cRiboflavine")
ok(len(d8) == 1 and memes(d8[0], [(0, 0), (X8(3), Y8(3 * EPS2 * L2 / 10 ** 5))]), "Ex2 Q3 : droite de pente ε ℓ")
P8 = (X8(CDIL2 * 10 ** 5), Y8(A2))
lecture(CODE[8], VERT, [P8], "Ex2 Q3 : lecture de c pour A = 0,226")
ok(memes(points_(CODE[8], VERT), [P8]), "Ex2 Q3 : point lu")
sur_droite(P8, (X8(3), Y8(3 * EPS2 * L2 / 10 ** 5)), "Ex2 Q3")

# --- Ex3, énoncé : cinq fioles d'étalons et l'échantillon, d'autant plus roses que la concentration est grande
FIOLES3 = [(float(x_) + FIG.FIOLE["col"], int(t_)) for t_, x_ in re.findall(r"\\fill\[cNitrite!(\d+)\] \((-?[\d.]+),2\.150\)", CODE[10])]
TEINTE_ = lambda c_: int(12 + 50 * float(c_) / 1.6 + 0.5)                   # noqa: E731
ok(memes([(x, 0) for x, _ in FIOLES3], [(FIG.GAMME["x0"] + i * FIG.GAMME["pas"], 0) for i in range(5)] + [(FIG.GAMME["x0"] + 5 * FIG.GAMME["pas"] + 0.35, 0)])
   and [t_ for _, t_ in FIOLES3] == [TEINTE_(c_) for c_ in ET3] + [TEINTE_(CB3)], "Ex3 : cinq étalons et l’échantillon, teintes selon la concentration")
ok(all(a < b for a, b in zip([t_ for _, t_ in FIOLES3][:5], [t_ for _, t_ in FIOLES3][1:5])) and TEINTE_(ET3[0]) < TEINTE_(CB3) < TEINTE_(ET3[1]),
   "Ex3 : rose de plus en plus soutenu ; l’échantillon entre les étalons 1 et 2")
ok(all(any(t_[3] == f"${fr(c_, 2)}$" and proche(t_[1], FIG.GAMME["x0"] + i * FIG.GAMME["pas"]) for t_ in noeuds(CODE[10])) for i, c_ in enumerate(ET3)),
   "Ex3 : concentration sous chaque fiole")
# Ex3 Q1 : la dilution (pipette dans le bécher de S₀, fiole à moitié vide, puis complétée au trait)
DI_ = FIG.DILUTION
x1d, x2d, x3d = DI_["x"]
HAUTS = sorted(float(h_) for h_ in re.findall(r"\\clip \((?:-?[\d.]+),-0\.02\) rectangle \((?:-?[\d.]+),([\d.]+)\);", CODE[11]))
JAUGE_F = FIG.FIOLE["jauge"]
JAUGE_P = DI_["bas"] + FIG.PIPETTE["jauge"]
ok(memes([(h,) for h in HAUTS], [(DI_["verse"],), (JAUGE_F,), (JAUGE_P,)]), "Ex3 Q1 : niveaux (fiole avec V₀, fiole complétée au trait, pipette remplie au trait)")
traits_j = [s_ for s_ in segments(CODE[11]) if s_[0] == "otInk, line width=0.8pt" and horizontal(s_)]
ok(memes([(round((s_[1] + s_[3]) / 2, 3), s_[2]) for s_ in traits_j], [(x2d, JAUGE_F), (x3d, JAUGE_F), (x1d, JAUGE_P)]), "Ex3 Q1 : traits de jauge")
xa_b, xb_b, ya_b, yb_b = DI_["becher"]
ok(xa_b < x1d < xb_b and DI_["bas"] < DI_["niveau"] < yb_b and memes(barres(CODE[11], "otNavy!8"), [(xa_b + 0.04, ya_b + 0.04, xb_b - 0.04, DI_["niveau"])]),
   "Ex3 Q1 : la pointe de la pipette plonge dans la solution S₀ du bécher")
ok(DI_["verse"] / JAUGE_F < F(1, 2) and V03 / VF3 < F(1, 2), "Ex3 Q1 : la fiole ne contient d’abord que les 10,0 mL prélevés")
fl3 = sorted(s_[1:] for s_ in fleches(CODE[11], "otInk!70"))
ok(len(fl3) == 2 and fl3[0][2] < x2d < fl3[1][0] and fl3[1][2] < x3d and fl3[0][0] > xb_b and all(s_[0] < s_[2] for s_ in fl3),
   "Ex3 Q1 : flèches dans l’ordre des étapes, de gauche à droite")
FI_, PI_ = FIG.FIOLE, FIG.PIPETTE
ok(FI_["epaule"] < FI_["jauge"] < FI_["haut"] and PI_["bulbe"][0] + PI_["bulbe"][2] < PI_["jauge"] < PI_["haut"] and PI_["cone"] < PI_["bulbe"][0] - PI_["bulbe"][2],
   "verrerie : trait de jauge sur le col de la fiole et au-dessus du renflement de la pipette")
# Ex3 Q2 et Q3 : droite d'étalonnage (4 cm par mg/L ; 3,6/1,4 cm par unité d'absorbance)
X3 = lambda c_: float(c_) * 4.0                                              # noqa: E731
Y3 = lambda a_: float(a_) * 3.6 / 1.4                                        # noqa: E731
FIN3 = (X3(F(18, 10)), Y3(K3 * F(18, 10)))
for i, coul in ((12, VERT), (13, "cNitrite")):
    grille(CODE[i], 19, 15, NOM[i])
    axe(CODE[i], NOM[i], [F(j, 5) for j in range(10)], X3, [F(j, 5) for j in range(8)], Y3, 1, 1)
    fleches_axes(CODE[i], 7.2, 3.6, NOM[i])
    d_ = courbes(CODE[i], coul)
    ok(len(d_) == 1 and memes(d_[0], [(0, 0), FIN3]), f"{NOM[i]} : droite A = k c, k = 0,760 L/mg")
    ok(memes(croix(CODE[i], "cNitrite"), [R3_(X3(c_), Y3(a_)) for c_, a_ in zip(ET3, A3)]), f"{NOM[i]} : cinq points d’étalonnage")
P14 = (X3(CB3), Y3(AB3))
lecture(CODE[13], VERT, [P14], "Ex3 Q3 : lecture de l’eau du bassin")
ok(memes(points_(CODE[13], VERT), [P14]), "Ex3 Q3 : point lu")
sur_droite(P14, FIN3, "Ex3 Q3")
ok(memes([s_[1:] for s_ in seuils(CODE[13])], [(X3(SE3), 0, X3(SE3), 3.6)]) and X3(SE3) < P14[0], "Ex3 Q3 : seuil d’alerte à 0,30 mg/L, dépassé")
# Ex3 Q4 : barres à la même échelle (8 cm par mg/L)
K3_ = FIG.BARRES3["k"]
x31, x32 = FIG.BARRES3["x"]
w3_ = FIG.BARRES3["w"]
ok(memes(barres(CODE[14], "cNitrite!60"), [(x31 - w3_ / 2, 0, x31 + w3_ / 2, float(CB3) * K3_)])
   and memes(barres(CODE[14], "cNitrite!35"), [(x32 - w3_ / 2, 0, x32 + w3_ / 2, float(CA3) * K3_)]), "Ex3 Q4 : barres avant et après")
ok(memes([s_[1:] for s_ in seuils(CODE[14])], [(0, float(SE3) * K3_, FIG.BARRES3["largeur"], float(SE3) * K3_)]), "Ex3 Q4 : seuil d’alerte")
ok(all(any(t_[3] == ("$0$" if v == 0 else f"${fr(v, 2)}$") and proche(t_[2], float(v) * K3_) for t_ in noeuds(CODE[14])) for v in (F(j, 10) for j in range(5))),
   "Ex3 Q4 : graduations de 0 à 0,40 mg/L")

# --- Ex4 Q1 : maximum à 515 nm, domaine vert
P17 = (XS(BD4[0]), YS4(A4[3]))
lecture(CODE[16], VERT, [P17], "Ex4 Q1 : lecture du maximum", horizontal=False)
ok(memes(points_(CODE[16], VERT), [P17]), "Ex4 Q1 : point du maximum")
ok(memes(barres(CODE[16], f"{COUL_DOM['vert']}!20"), [(XS(VERT_[0]), 0, XS(VERT_[1]), 3.6)]), "Ex4 Q1 : bande du vert, de 490 à 570 nm")
# Ex4 Q2 et Q3 : droite d'étalonnage du chlore (2,4 cm par mg/L ; 4 cm par unité d'absorbance)
X4 = lambda c_: float(c_) * 2.4                                              # noqa: E731
Y4 = lambda a_: float(a_) * 4.0                                              # noqa: E731
FIN4 = (X4(3), Y4(3 * K4))
for i, coul in ((17, VERT), (18, "cDPD")):
    grille(CODE[i], 13, 19, NOM[i])
    axe(CODE[i], NOM[i], [F(j, 2) for j in range(7)], X4, [F(j, 10) for j in range(10)], Y4, 1, 1)
    fleches_axes(CODE[i], 7.2, 3.6, NOM[i])
    d_ = courbes(CODE[i], coul)
    ok(len(d_) == 1 and memes(d_[0], [(0, 0), FIN4]), f"{NOM[i]} : droite A = k c, k = 0,280 L/mg")
ok(memes(croix(CODE[17], "cDPD"), [R3_(X4(c_), Y4(a_)) for c_, a_ in zip(ET4, A4)]), "Ex4 Q2 : cinq points d’étalonnage")
P19 = (X4(CL4), Y4(A14))
lecture(CODE[18], VERT, [P19], "Ex4 Q3 : lecture du chlore libre")
ok(memes(points_(CODE[18], VERT), [P19]), "Ex4 Q3 : point lu")
sur_droite(P19, FIN4, "Ex4 Q3")
ok(memes(barres(CODE[18], "cChloreLibre!14"), [(X4(LIB4[0]), 0, X4(LIB4[1]), 3.6)]) and X4(LIB4[0]) < P19[0] < X4(LIB4[1]), "Ex4 Q3 : intervalle de référence")
# Ex4 Q4 : barres à la même échelle (2,2 cm par mg/L) ; le total est la somme du libre et du combiné
K4_ = FIG.BARRES4["k"]
x41, x42, x43 = FIG.BARRES4["x"]
w4_ = FIG.BARRES4["w"]
ok(memes(barres(CODE[19], "cChloreLibre!60"), [(x41 - w4_ / 2, 0, x41 + w4_ / 2, float(CL4) * K4_), (x43 - w4_ / 2, 0, x43 + w4_ / 2, float(CL4) * K4_)])
   and memes(barres(CODE[19], "cChloreCombine!60"), [(x42 - w4_ / 2, 0, x42 + w4_ / 2, float(CC4) * K4_),
                                                     (x43 - w4_ / 2, float(CL4) * K4_, x43 + w4_ / 2, float(CT4) * K4_)]), "Ex4 Q4 : barres libre, combiné et total empilé")
ok(memes([s_[1:] for s_ in seuils(CODE[19])], [(x41 - w4_ / 2 - 0.15, float(v) * K4_, x41 + w4_ / 2 + 0.15, float(v) * K4_) for v in LIB4]
         + [(x42 - w4_ / 2 - 0.15, float(CMAX4) * K4_, x42 + w4_ / 2 + 0.15, float(CMAX4) * K4_)]), "Ex4 Q4 : limites de référence au niveau de chaque barre")
ok(all(any(t_[3] == ("$0$" if v == 0 else f"${fr(v, 1)}$") and proche(t_[2], float(v) * K4_) for t_ in noeuds(CODE[19])) for v in (F(j, 5) for j in range(9))),
   "Ex4 Q4 : graduations de 0 à 1,6 mg/L")
for x_, v_ in ((x41, CL4), (x42, CC4), (x43, CT4)):
    ok(any(t_[3] == f"${fr(v_, 2)}$" and proche(t_[1], x_) and proche(t_[2], float(v_) * K4_ + 0.06) for t_ in noeuds(CODE[19])), f"Ex4 Q4 : valeur {fr(v_, 2)} en haut de sa barre")

# --- carte : titres des exercices, spectre de la spiruline
th_ = [th.strip() for _, th in re.findall(r"^\| (\d) \| ([^|]+) \| [^|]+ \|$", CORPS.split("| Exercice | Thème | Niveau |", 1)[-1].split("\n\n", 1)[0], re.M)]
ok(len(th_) == 4 and th_[:3] + [f"Type bac : {th_[3][0].lower()}{th_[3][1:]}"] == [t_ for t_ in re.findall(r"\{([^{}]*)\};", CODE[20])][2:6]
   and "{Exercices corrigés · Première};" in CODE[20], "carte : titres des exercices et classe")
cs = courbes(CODE[20], "cSpiruline")
suit(cs[0] if len(cs) == 1 else [], lambda l_: 6.9 + (l_ - 400) / 350 * 1.6, lambda l_: 3.45 + GF(l_, SPIR, 1) * 0.85, LAMS, "carte : spectre")
# une couleur par objet, propre à son exercice ; couleurs du spectre et seuils partagés (la carte reprend la couleur de la spiruline)
PROPRES_COUL = {1: {"cSpiruline", "cBonbonVert", "cCurcumine"}, 2: {"cRiboflavine"}, 3: {"cNitrite"}, 4: {"cDPD", "cChloreLibre", "cChloreCombine"}}
COMMUNES = {"cRouge", "cOrange", "cJaune", "cVert", "cCyan", "cBleu", "cViolet", "cMagenta", "cSeuil"}
DEFINIES = set(re.findall(r"\\definecolor\{(c[A-Z]\w*)\}", FIG.PREAMBULE_EXTRA))
ok(DEFINIES == set().union(*PROPRES_COUL.values()) | COMMUNES, "couleurs définies = couleurs des exercices")
ok(len(set(re.findall(r"\\definecolor\{c[A-Z]\w*\}\{HTML\}\{(\w{6})\}", FIG.PREAMBULE_EXTRA))) == len(DEFINIES), "couleurs toutes différentes")
for nom, c_ in code.items():
    utilisees = set(re.findall(r"\b(c[A-Z][A-Za-z]*)\b", c_))
    ok(utilisees <= DEFINIES, f"{nom} : couleur inconnue {utilisees - DEFINIES}")
    ex_n = noms_fig.index(nom) // 5 + 1 if nom != INFO["vignette"] else 1
    autres_c = set().union(*(v_ for e_, v_ in PROPRES_COUL.items() if e_ != ex_n))
    ok(not utilisees & autres_c, f"{nom} : couleur d’un autre exercice {utilisees & autres_c}")
ok(DOM == tuple((a_, b_, n_, f"c{n_.capitalize()}") for a_, b_, n_, _ in DOM), "domaines de couleur : chacun dessiné de sa couleur")

# --- descriptions des images (exactes)
ALTS_ATTENDUS = [
    'Spectres d’absorption des solutions d’un bonbon bleu et d’un bonbon vert : l’absorbance A en fonction de la longueur d’onde, de 400 à 750 nm, sur un quadrillage ; une bande pour le bonbon bleu, deux bandes pour le bonbon vert',
    'Spectre du bonbon bleu : le maximum, A = 0,72, est atteint à λmax = 620 nm, dans le domaine orange, de 590 à 630 nm',
    'Cercle chromatique : rouge, jaune, vert, cyan, bleu et magenta ; l’orange absorbé, entre le rouge et le jaune, est diamétralement opposé au bleu-cyan, la couleur perçue',
    'Spectre du bonbon vert : la curcumine absorbe le violet et le bleu, de 400 à 460 nm, la spiruline l’orange et le rouge, de 580 à 660 nm ; de 490 à 550 nm, l’absorbance reste inférieure à 0,1 : le vert est transmis',
    'À 620 nm, la solution du bonbon bleu a une absorbance de 0,72 et celle du bonbon vert de 0,48 ; leur rapport, 0,48 ÷ 0,72, vaut environ 0,67',
    'Principe du spectrophotomètre : la lumière d’une lampe traverse un monochromateur, qui ne laisse passer que 445 nm, puis une cuve de largeur ℓ = 1,00 cm remplie de la solution jaune ; un détecteur reçoit la lumière transmise et l’écran affiche A = 0,226',
    'Calcul en deux étapes : 1,4 mg dans 10,0 mL donnent une concentration en masse de 0,14 g/L ; divisée par M = 376 g/mol, elle donne c ≈ 3,72 × 10⁻⁴ mol/L',
    'Barres à la même échelle : la solution de l’ampoule aurait une absorbance de 4,54, au-dessus de la limite de mesure A = 2 ; diluée 20 fois, elle donne 0,23',
    'Droite de Beer-Lambert de la vitamine B2 à 445 nm, de pente ε ℓ = 1,22 × 10⁴ L/mol : l’absorbance 0,226 correspond à c ≈ 1,85 × 10⁻⁵ mol/L',
    'Calcul en deux étapes : 1,85 × 10⁻⁵ mol/L dans la solution diluée, multipliés par 20, donnent 3,70 × 10⁻⁴ mol/L dans l’ampoule ; multipliés par V = 10,0 mL et M = 376 g/mol, ils donnent m ≈ 1,39 mg, pour 1,4 mg annoncés',
    'Cinq fioles jaugées d’étalons roses, de plus en plus foncés, à 0,20, 0,40, 0,80, 1,20 et 1,60 mg/L d’ions nitrite après ajout du réactif, et l’échantillon d’eau du bassin',
    'Préparation de l’étalon à 0,40 mg/L en trois étapes : prélever V₀ = 10,0 mL de S₀ à la pipette jaugée, les verser dans la fiole jaugée de 50,0 mL, compléter à l’eau jusqu’au trait de jauge, boucher et agiter',
    'Les cinq points d’étalonnage des nitrites sont alignés sur une droite qui passe par l’origine : A = k c, avec k ≈ 0,76 L/mg',
    'L’absorbance de l’eau du bassin, 0,266, reportée sur la droite d’étalonnage, donne c ≈ 0,35 mg/L, au-delà du seuil d’alerte de 0,30 mg/L',
    'Barres à la même échelle : 0,35 mg/L d’ions nitrite avant, au-dessus du seuil d’alerte de 0,30 mg/L, et 0,21 mg/L après le remplacement de 40 % de l’eau, en dessous',
    'Spectre d’absorption de la solution rose obtenue avec l’étalon à 2,00 mg/L de chlore : l’absorbance A en fonction de la longueur d’onde, de 400 à 750 nm, sur un quadrillage ; une seule bande',
    'Spectre de la solution rose : le maximum, A = 0,558, est atteint à λmax = 515 nm, dans le vert, de 490 à 570 nm ; la solution absorbe le vert et paraît magenta, c’est-à-dire rose',
    'Les cinq points d’étalonnage du chlore sont alignés sur une droite qui passe par l’origine : A = k c, avec k = 0,280 L/mg',
    'L’absorbance A₁ = 0,238 reportée sur la droite d’étalonnage donne 0,85 mg/L de chlore libre, dans l’intervalle de référence, de 0,4 à 1,4 mg/L',
    'Barres à la même échelle : chlore libre 0,85 mg/L, entre les limites 0,4 et 1,4 mg/L ; chlore combiné 0,70 mg/L, au-dessus de la limite de 0,6 mg/L ; chlore total 1,55 mg/L, somme des deux',
    'Aperçu : exercices corrigés sur la loi de Beer-Lambert en Première, avec un spectre d’absorption',
]
ok([f["alt"] for f in INFO["figures"]] == ALTS_ATTENDUS, "descriptions des images ≠ attendues")


def txt(x, d=None):
    return fr(x, d).replace("\\,", " ").replace("{,}", ",")


EXP_U = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")


def txt_sci(x, d):
    m_, e = expo(arr_sci(x, d))
    return f"{txt(m_, d)} × 10{str(e).translate(EXP_U)}"


AL_ = {f["nom"]: f["alt"] for f in INFO["figures"]}
for i, m_ in ((0, "l’absorbance A en fonction de la longueur d’onde, de 400 à 750 nm, sur un quadrillage"),
              (1, f"le maximum, A = {txt(AB1, 2)}, est atteint à λmax = {SPIR[0]} nm, dans le domaine orange, de {D_OR[0]} à {D_OR[1]} nm"),
              (2, "rouge, jaune, vert, cyan, bleu et magenta ; l’orange absorbé, entre le rouge et le jaune, est diamétralement opposé au bleu-cyan, la couleur perçue"),
              (3, f"la curcumine absorbe le violet et le bleu, de {BV[0][0]} à {BV[0][1]} nm, la spiruline l’orange et le rouge, de {BV[2][0]} à {BV[2][1]} nm ; "
                  f"de {BV[1][0]} à {BV[1][1]} nm, l’absorbance reste inférieure à 0,1 : le vert est transmis"),
              (4, f"À {SPIR[0]} nm, la solution du bonbon bleu a une absorbance de {txt(AB1, 2)} et celle du bonbon vert de {txt(AV1, 2)} ; leur rapport, "
                  f"{txt(AV1, 2)} ÷ {txt(AB1, 2)}, vaut environ {txt(R1, 2)}"),
              (5, f"qui ne laisse passer que {LAM2} nm, puis une cuve de largeur ℓ = {txt(L2, 2)} cm remplie de la solution jaune ; un détecteur reçoit la lumière "
                  f"transmise et l’écran affiche A = {txt(A2, 3)}"),
              (6, f"{txt(MN2)} mg dans {txt(V2, 1)} mL donnent une concentration en masse de {txt(CM2)} g/L ; divisée par M = {txt(MM2)} g/mol, elle donne "
                  f"c ≈ {txt_sci(C2, 2)} mol/L"),
              (7, f"la solution de l’ampoule aurait une absorbance de {txt(APUR2, 2)}, au-dessus de la limite de mesure A = {txt(LIM2)} ; diluée {txt(F2)} fois, "
                  f"elle donne {txt(APUR2 / F2, 2)}"),
              (8, f"à {LAM2} nm, de pente ε ℓ = {txt_sci(EPS2 * L2, 2)} L/mol : l’absorbance {txt(A2, 3)} correspond à c ≈ {txt_sci(CDIL2, 2)} mol/L"),
              (9, f"{txt_sci(CDIL2, 2)} mol/L dans la solution diluée, multipliés par {txt(F2)}, donnent {txt_sci(CAMP2, 2)} mol/L dans l’ampoule ; multipliés par "
                  f"V = {txt(V2, 1)} mL et M = {txt(MM2)} g/mol, ils donnent m ≈ {txt(M2 * 1000, 2)} mg, pour {txt(MN2)} mg annoncés"),
              (10, "à " + ", ".join(txt(c_, 2) for c_ in ET3[:-1]) + f" et {txt(ET3[-1], 2)} mg/L d’ions nitrite après ajout du réactif"),
              (11, f"Préparation de l’étalon à {txt(ET3[1], 2)} mg/L en trois étapes : prélever V₀ = {txt(V03, 1)} mL de S₀ à la pipette jaugée, les verser dans la "
                   f"fiole jaugée de {txt(VF3, 1)} mL, compléter à l’eau jusqu’au trait de jauge"),
              (12, f"A = k c, avec k ≈ {txt(K3R, 2)} L/mg"),
              (13, f"L’absorbance de l’eau du bassin, {txt(AB3, 3)}, reportée sur la droite d’étalonnage, donne c ≈ {txt(CB3, 2)} mg/L, au-delà du seuil d’alerte de "
                   f"{txt(SE3, 2)} mg/L"),
              (14, f"{txt(CB3, 2)} mg/L d’ions nitrite avant, au-dessus du seuil d’alerte de {txt(SE3, 2)} mg/L, et {txt(CA3, 2)} mg/L après le remplacement de "
                   f"{txt(RN3 * 100)} % de l’eau, en dessous"),
              (15, f"obtenue avec l’étalon à {txt(ET4[3], 2)} mg/L de chlore : l’absorbance A en fonction de la longueur d’onde, de 400 à 750 nm"),
              (16, f"le maximum, A = {txt(A4[3], 3)}, est atteint à λmax = {BD4[0]} nm, dans le vert, de {VERT_[0]} à {VERT_[1]} nm ; la solution absorbe le vert et "
                   "paraît magenta, c’est-à-dire rose"),
              (17, f"A = k c, avec k = {txt(K4R, 3)} L/mg"),
              (18, f"L’absorbance A₁ = {txt(A14, 3)} reportée sur la droite d’étalonnage donne {txt(CL4, 2)} mg/L de chlore libre, dans l’intervalle de référence, "
                   f"de {txt(LIB4[0], 1)} à {txt(LIB4[1], 1)} mg/L"),
              (19, f"chlore libre {txt(CL4, 2)} mg/L, entre les limites {txt(LIB4[0], 1)} et {txt(LIB4[1], 1)} mg/L ; chlore combiné {txt(CC4, 2)} mg/L, au-dessus de "
                   f"la limite de {txt(CMAX4, 1)} mg/L ; chlore total {txt(CT4, 2)} mg/L, somme des deux")):
    ok(m_ in AL_.get(NOM[i], ""), f"{NOM[i]} : description « {m_[:60]} » absente ou fausse")
FAQ_ATTENDUE = [
    ['Que dit la loi de Beer-Lambert ?',
     'Pour une solution assez diluée, l’absorbance A d’une espèce colorée est proportionnelle à sa concentration c : A = ε ℓ c, où ℓ est l’épaisseur de solution traversée par la lumière, en cm, et ε le coefficient d’absorption molaire, en L·mol⁻¹·cm⁻¹, qui dépend de l’espèce, de la longueur d’onde et du solvant. Si la concentration triple, l’absorbance triple : une solution d’absorbance 0,12 donne 0,36 à concentration triple.'],
    ['Quelle est l’unité de l’absorbance ?',
     'L’absorbance n’a pas d’unité. Le spectrophotomètre compare l’intensité I₀ de la lumière qui entre dans la cuve à l’intensité I de celle qui en sort : A = log(I₀ / I). Plus la solution absorbe, plus A est grande ; une solution d’absorbance 1 ne laisse passer que le dixième de la lumière.'],
    ['À quelle longueur d’onde mesurer l’absorbance d’une solution ?',
     'On se place au maximum d’absorption λmax de l’espèce dosée : l’absorbance y est la plus grande, donc la mesure la plus sensible, et le spectre y est plat, si bien qu’un petit écart de réglage change peu le résultat. Si une autre espèce absorbe aussi, on choisit une longueur d’onde où seule l’espèce dosée absorbe. Une solution violette, qui absorbe surtout le vert, se mesure ainsi vers 530 nm.'],
    ['Comment réaliser un dosage par étalonnage ?',
     'On prépare par dilution une gamme de solutions étalons de concentrations connues, on mesure leur absorbance à la même longueur d’onde et on trace A en fonction de c. Si les points sont alignés avec l’origine, A = k c. On mesure enfin l’absorbance de la solution à doser et on en déduit c = A / k. Avec A = 1,8 c, c en mmol/L, une absorbance de 0,81 donne c = 0,45 mmol/L.'],
    ['Pourquoi diluer une solution trop concentrée avant de mesurer son absorbance ?',
     'La loi de Beer-Lambert ne vaut que pour des solutions assez diluées, et un spectrophotomètre de lycée mesure mal les absorbances supérieures à 2 environ, car presque toute la lumière est absorbée. On dilue la solution d’un facteur connu F, on mesure, puis on multiplie la concentration trouvée par F. Une absorbance attendue de 3,2 devient 0,32 après une dilution au dixième.'],
    ['Comment trouver la couleur d’une solution à partir de son spectre ?',
     'On lit la longueur d’onde du maximum d’absorption, on en déduit la couleur absorbée, puis on prend sa couleur complémentaire, diamétralement opposée sur le cercle chromatique : c’est la couleur perçue. Une solution qui absorbe surtout vers 470 nm, dans le bleu, paraît jaune. Si le spectre a plusieurs bandes, la solution prend la couleur de la lumière qu’elle laisse passer.'],
]
ok(INFO["faq"] == FAQ_ATTENDUE, "FAQ ≠ attendue")
# exemples de la FAQ recalculés : 0,12 × 3 = 0,36 ; A = 1 laisse passer 10⁻¹ de la lumière ; une solution qui absorbe vers 530 nm, dans le vert,
# paraît violet-magenta ; 0,81 ÷ 1,8 = 0,45 ; 3,2 ÷ 10 = 0,32 ; 470 nm est dans le bleu, de complémentaire le jaune
ok(F(12, 100) * 3 == F(36, 100) and F(1, 10) == F(10) ** -1 and domaine(530) == "vert" and F(81, 100) / F(18, 10) == F(45, 100) and F(32, 10) / 10 == F(32, 100)
   and domaine(470) == "bleu" and OPPOSEE["bleu"] == "jaune" and OPPOSEE["vert"] == "magenta", "FAQ : exemples recalculés")
PLAT = re.sub(r"\\[,;]", " ", CORPS.replace("{,}", ",")).replace("$", "")
# exemples de la FAQ absents des exercices
for deja in ("0,12", "0,36", "530", "1,8", "0,81", "0,45", "3,2", "0,32", "470", "triple", "dixième", "violette"):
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
ok(INFO["niveaux"] == ["Lycée"] and INFO["theme"] == "1re · Loi de Beer-Lambert" and INFO.get("section") == "premiere" and "chapitresLies" not in INFO
   and "anciennesAdresses" not in INFO, "niveau, thème et classe")
ok(ICI.parent.name == "exercices-corriges-physique-chimie" and INFO["slug"] == SLUG == "loi-de-beer-lambert-premiere"
   and INFO["titreCourt"] == "Loi de Beer-Lambert", "rubrique, adresse et titre court")
ok(INFO["titre"] == "Loi de Beer-Lambert : exercices corrigés (Première)" and "brevet" not in TEXTE.lower(), "titre ; pas de brevet au lycée")
ok(INFO["titreSeo"] == "Loi de Beer-Lambert : exercices corrigés 1re, absorbance, dosage", "titre pour les moteurs de recherche")
ok(INFO["chapo"] == "Lire un spectre d’absorption et prévoir la couleur d’une solution, appliquer la loi de Beer-Lambert, diluer une solution trop absorbante, "
   "réaliser un dosage par étalonnage, puis un exercice type bac sur le chlore d’une piscine : 4 exercices de physique-chimie de Première corrigés pas à pas, "
   "avec un schéma à chaque question."
   and INFO["resume"] == "4 exercices : spectre et couleur, vitamine B2, nitrites, type bac", "chapeau et résumé")
ok(INFO["description"] == "4 exercices corrigés sur la loi de Beer-Lambert en Première : spectre et couleur d’une solution, absorbance, dilution, dosage par "
   "étalonnage, type bac.", "description")
ok(INFO["ordre"] == 22 and INFO["vignette"] == "carte-exercices-beer-lambert", "ordre et vignette")
ordres = {json.loads(p_.read_text(encoding="utf-8").split("\n---\n")[0].removeprefix("---\n")).get("ordre")
          for p_ in (FRONT / "contenu" / "exercices-corriges-physique-chimie").glob("*/formulaire.md") if p_.parent.name != SLUG}
ok(INFO["ordre"] not in ordres, f"ordre déjà pris par une autre page ({sorted(o for o in ordres if o is not None)})")
ok(len(INFO["motsCles"]) == len(set(INFO["motsCles"])) >= 10 and INFO["motsCles"][0] == "loi de Beer-Lambert exercice corrigé"
   and {"exercices corrigés loi de Beer-Lambert", "loi de Beer-Lambert première", "absorbance exercice corrigé", "spectrophotométrie exercice corrigé",
        "dosage par étalonnage exercice corrigé", "droite d’étalonnage absorbance", "spectre d’absorption exercice", "couleur complémentaire exercice",
        "coefficient d’absorption molaire", "dosage spectrophotométrique type bac"} <= set(INFO["motsCles"]), "mots-clés")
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
    '*Spectre d’absorption, couleur perçue, cercle chromatique, loi de Beer-Lambert · Facile · 15 minutes*',
    '*Concentration en masse et en quantité de matière, loi de Beer-Lambert, dilution · Moyen · 25 minutes*',
    '*Dilution, gamme étalon, droite d’étalonnage, loi de Beer-Lambert · Moyen · 25 minutes*',
    '*Spectre et couleur, droite d’étalonnage, loi de Beer-Lambert, conformité · Type bac · 40 minutes*',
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
ok(INFO["liees"] == ["physique-chimie/quantite-de-matiere-concentration", "exercices-corriges-physique-chimie/dilution-seconde",
                     "exercices-corriges-physique-chimie/titrage-terminale", "exercices-corriges-physique-chimie/tableau-d-avancement-premiere"], "pages liées")
for chemin in INFO["liees"]:
    ok((FRONT / "contenu" / chemin / "formulaire.md").exists(), f"page liée introuvable : {chemin}")
# liens retour : la page des formules de chimie (partie X, qui portait le chapitre) et les exercices sur la dilution
LIEN_QMC = (f"Pour s’entraîner, les [exercices corrigés sur la loi de Beer-Lambert](/ressources-gratuites/exercices-corriges-physique-chimie/{SLUG}/) relient le "
            "spectre d’une solution à sa couleur, puis vont de la dilution d’une solution trop absorbante jusqu’à un dosage par étalonnage type bac.")
LIEN_DL = (f"Les [exercices corrigés sur la loi de Beer-Lambert](/ressources-gratuites/exercices-corriges-physique-chimie/{SLUG}/) se servent de la dilution "
           "pour ramener une solution trop absorbante dans le domaine de mesure du spectrophotomètre, puis pour préparer une gamme étalon.")
RETOURS = {"physique-chimie/quantite-de-matiere-concentration": LIEN_QMC, "exercices-corriges-physique-chimie/dilution-seconde": LIEN_DL}
for chemin, phrase in RETOURS.items():
    t_ = (FRONT / "contenu" / chemin / "formulaire.md").read_text(encoding="utf-8")
    retour = json.loads(t_.split("\n---\n")[0].removeprefix("---\n"))
    ok(f"exercices-corriges-physique-chimie/{SLUG}" in retour.get("liees", []), f"lien retour absent : {chemin}")
    ok(phrase in t_.split("<!-- optitab:1 -->", 1)[1] and t_.count(f"/exercices-corriges-physique-chimie/{SLUG}/") == 1, f"lien dans le texte absent : {chemin}")
QMC_ = (FRONT / "contenu" / "physique-chimie" / "quantite-de-matiere-concentration" / "formulaire.md").read_text(encoding="utf-8")
partie_x = QMC_.split("## X. Couleur, absorbance et loi de Beer-Lambert {Lycée}", 1)[-1].split("## XI.", 1)[0]
ok(partie_x.rstrip().endswith(LIEN_QMC) and "## X. Couleur, absorbance" in QMC_, "lien retour : à la fin de la partie X des formules de chimie")
for lien in re.findall(r"\]\((/ressources-gratuites/[^)]*)\)", CORPS):
    ok(lien.endswith("/"), f"lien sans « / » final : {lien}")
    ok((FRONT / "contenu" / lien.removeprefix("/ressources-gratuites/").strip("/") / "formulaire.md").exists(), f"lien mort : {lien}")
ok(len(re.findall(r"\]\((/ressources-gratuites/[^)]*)\)", CORPS)) == 3, "trois liens dans le texte")
# redirection de l'ancien chapitre « absorbance et dosage par étalonnage » (Première)
retraits = (FRONT / "scripts" / "ressources" / "retraits.mjs").read_text(encoding="utf-8")
bloc_r = re.search(rf"'{SLUG}': \[(.*?)\]", retraits, re.S)
CHAP = {"premiere/absorbance-et-dosage-par-etalonnage"}
ok(bloc_r is not None and set(re.findall(r"'([^']+)'", bloc_r.group(1))) == CHAP, "retraits.mjs : le chapitre de l’absorbance n’est pas redirigé vers la page")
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
ok(len(formules) >= 290, f"formules lues : {len(formules)}")
for f_ in formules:
    ok(not re.search(r"(?<![\\A-Za-z])(imes|frac|dfrac|times|div|approx|text|mathrm|qquad|quad|left|right|sqrt|longrightarrow|ln|log|cdot|iff|lambda|varepsilon|"
                     r"ell|max|geqslant|leqslant)\b", f_), f"commande LaTeX sans antislash : {f_[:40]}")
    ok(f_.count("{") == f_.count("}") and len(re.findall(r"\\left(?![a-z])", f_)) == len(re.findall(r"\\right(?![a-z])", f_)),
       f"accolades ou parenthèses déséquilibrées : {f_[:40]}")
# unités : une longueur d'onde, une concentration, un volume, une masse ou un coefficient n'est jamais écrit sans son unité dans un encadré « résultat »
UNITES_TXT = r"(?:nm|mL|mg/L|g/L|mol/L|L/mg|L/mol|mg|g|mol|L|cm|%|fois)"
AVEC_UNITE = {SPIR[0], CM2, arr_sci(C2, 2), PIP2, FIO2, CDIL2R, CAMP2, arr(M2 * 1000, 2), MN2, V03, VF3, K3R, CB3, SE3, CA3, BD4[0], K4R, CL4, LIB4[1], CC4, CMAX4}
for k in sorted(CO):
    for r_ in boites(CO[k], "resultat"):
        for m in re.finditer(r"\$([^$]*\d[^$]*)\$(?!\s*" + UNITES_TXT + r"(?![\w]))", r_):
            nums_ = [t_[1][0] for t_ in jetons(m.group(1)) if t_[0] == "num"]
            ok(not nums_ or nums_[-1] not in AVEC_UNITE, f"Ex{k} : résultat sans unité ({m.group(1)})")
# contextes : pas déjà dans les pages liées, les autres exercices de physique-chimie ni les chapitres du site
CHANTIER = FRONT / "cours" / "format_v1" / "chantier"
chapitres = []
for dossier, num in (("premiere-pc", "479"), ("terminale-pc", "433"), ("premiere-pc", "496")):
    d_ = next(CHANTIER.joinpath(dossier).glob(f"{num}_*"), None)
    ok(d_ is not None, f"chapitre {num} introuvable")
    if d_:
        chapitres += [p_.read_text(encoding="utf-8") for p_ in d_.glob("*.txt")]
ok(len(chapitres) >= 9, f"chapitres du site : cours, fiches et exercices lus ({len(chapitres)})")
ok(any("permanganate" in c_ for c_ in chapitres) and any("tartrazine" in c_ for c_ in chapitres), "chapitres du site : celui de l’absorbance est bien lu")
autres = [(FRONT / "contenu" / chemin / "formulaire.md").read_text(encoding="utf-8") for chemin in INFO["liees"]]
autres += [p_.read_text(encoding="utf-8") for p_ in (FRONT / "contenu" / "exercices-corriges-physique-chimie").glob("*/formulaire.md") if p_.parent.name != SLUG]
autres += [p_.read_text(encoding="utf-8") for p_ in (FRONT / "contenu" / "physique-chimie").glob("*/formulaire.md") if p_.parent.name != "tableau-periodique"]
for autre in autres + chapitres:
    autre = autre.replace(LIEN_QMC, "").replace(LIEN_DL, "")
    for propre in ("spiruline", "phycocyanine", "curcumine", "curcuma", "bonbon", "bonbons", "confiserie", "riboflavine", "vitamine B2", "ampoule buvable",
                   "nitrite", "nitrites", "Griess", "koï", "carpes", "DPD", "chloramines", "chlore combiné", "chlore libre", "micro-algue", "baigneurs"):
        ok(not re.search(rf"(?<![\w]){re.escape(propre)}(?![\w])", autre, re.I), f"contexte déjà présent dans une page voisine ou un chapitre : {propre}")
for mot in ("permanganate", "tartrazine", "sirop", "bouillon", "diiode", "antiseptique", "sérum", "boisson", "eau de mer", "salinité", "Python", "menthe",
            "eau minérale", "comprimé", "arôme", "banane", "isomères", "écran", "pixels", "projecteurs", "filtres", "daltonisme", "théâtre", "musée",
            "impression", "glucose", "cuivre", "sang", "chlorophylle", "aquarium", "bleu patenté", "méthylène"):
    ok(not re.search(rf"(?<![\w-]){re.escape(mot)}(?![\w])", PLAT, re.I), f"contexte repris d’un chapitre du site : {mot}")


# --- symboles écrits en \mathrm (figé) : la formule de l'ion nitrite
def mathrm_tous(t):
    res, i = [], 0
    while True:
        i = t.find("\\mathrm{", i)
        if i < 0:
            return res
        j = accolade(t, i + 7)
        res.append(t[i + 8:j])
        i = j + 1


CHIMIE_ATTENDUE = ['NO_2^-']
ok(sorted(mathrm_tous(CORPS)) == CHIMIE_ATTENDUE and set(CHIMIE_ATTENDUE) == {"NO_2^-"}, "symboles écrits en \\mathrm dans la page ≠ attendus")
STATS_MIN = {'egalites': 94, 'arrondis': 35, 'comparaisons': 25, 'unites': 46, 'symboles': 188, 'nommees': 59}
ok(all(stats[k_] >= v_ for k_, v_ in STATS_MIN.items()), f"relations lues : {stats}")
print(f"{controles} contrôles ({stats['egalites']} égalités, {stats['arrondis']} arrondis, {stats['comparaisons']} comparaisons, "
      f"{stats['unites']} avec unités des deux côtés, {stats['symboles']} unités de grandeurs nommées, {stats['nommees']} relations entre grandeurs nommées, "
      f"{stats['puissances']} avec une puissance de 10 calculée), {len(erreurs)} erreur(s)")
for e_ in erreurs[:40]:
    print("  ✗", e_)
sys.exit(1 if erreurs else 0)
