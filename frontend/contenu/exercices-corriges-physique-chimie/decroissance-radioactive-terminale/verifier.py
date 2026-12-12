# -*- coding: utf-8 -*-
"""Vérification de la page « Décroissance radioactive : exercices corrigés (Terminale) ».

    python -X utf8 contenu/exercices-corriges-physique-chimie/decroissance-radioactive-terminale/verifier.py

1. Chaque relation entre grandeurs écrite dans la page, la FAQ, les textes des
   images et les schémas (« = », « ≈ », « < », « > ») est recalculée en
   fractions exactes, AVEC SES UNITÉS (an, s, h, jours, an⁻¹, s⁻¹, h⁻¹, Bq,
   kBq, Bq/kg, g, mg, µg, kg, mol, g/mol, mol⁻¹, 1 an = 3,156 × 10⁷ s) ; le
   logarithme népérien (ln) et l'exponentielle (e^(−λt)) sont calculés à 60
   chiffres. Une égalité doit être exacte, un « ≈ » l'arrondi au dernier
   chiffre écrit, une comparaison vraie. Une grandeur nommée en tête de chaîne
   (t, t½, λ, A, A₀, N, n, m, M, N_A) impose sa dimension ; dans chaque
   question, les grandeurs nommées reçoivent leur valeur et chaque relation qui
   les cite est recalculée (hors erreur fréquente, qui écrit exprès des
   valeurs fausses).
2. Les données sont les mêmes dans les énoncés et dans figures.py, et
   conformes à la réalité (américium 241 des détecteurs de fumée, potassium
   naturel et potassium 40, potassium d'une banane et du corps humain,
   carbone 14 et Ötzi, césium 137, Tchernobyl, limite de vente allemande) ;
   chaque énoncé, chaque étape, chaque résultat et chaque erreur fréquente est
   réécrit à partir des seules données ; chaque nombre écrit dans un exercice
   est une donnée, un résultat ou une conversion de cet exercice.
3. Les schémas sont fidèles : chambre d'ionisation (bornes de la pile, sens
   des ions), courbes de décroissance recalculées point par point, demi-vies
   et lectures, barres à la même échelle, cases du diagramme (N, Z) (A = N + Z,
   numéros atomiques, flèche β⁻ en diagonale), grille de 333 cases, frise,
   coupe du sol, niveaux d'énergie du césium et du baryum ; textes et
   descriptions des images exacts ; les images des énoncés ne donnent pas les
   réponses.
4. Référencement et forme de la page (4 exercices, « Type bac » en dernier),
   redirection de l'ancien chapitre, lien retour, contextes absents des pages
   voisines et des chapitres du site, équations nucléaires (conservation du
   nombre de nucléons et du nombre de charge, numéros atomiques).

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


INV = dim((DUREE, -1))                                # s⁻¹, an⁻¹, Bq
MOLAIRE = dim((MASSE, 1), (MOLE, -1))                 # g/mol
PARMOL = dim((MOLE, -1))                              # mol⁻¹ (constante d'Avogadro)
MASSIQUE = dim((DUREE, -1), (MASSE, -1))              # Bq/kg
AN_S = F(3156, 1000) * 10 ** 7                        # 1 an = 3,156 × 10⁷ s, comme dans la page


UNITES = {"kg": (F(1), MASSE), "g": (F(1, 1000), MASSE), "mg": (F(1, 10 ** 6), MASSE), "microg": (F(1, 10 ** 9), MASSE), "mol": (F(1), MOLE),
          "gparmol": (F(1, 1000), MOLAIRE), "parmol": (F(1), PARMOL), "s": (F(1), DUREE), "h": (F(3600), DUREE), "jours": (F(86400), DUREE),
          "an": (AN_S, DUREE), "ans": (AN_S, DUREE), "pars": (F(1), INV), "parAn": (1 / AN_S, INV), "Bq": (F(1), INV), "kBq": (F(1000), INV), "parh": (F(1, 3600), INV),
          "Bqparkg": (F(1), MASSIQUE)}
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
    s = re.sub(r"\\text\{an\}\^\{-1\}|(?<![A-Za-z])an\s*(?:\^\{-1\}|⁻¹)", " parAn ", s)
    s = re.sub(r"\\text\{mol\}\^\{-1\}|(?<![A-Za-z])mol\s*(?:\^\{-1\}|⁻¹)", " parmol ", s)
    s = re.sub(r"\\text\{s\}\^\{-1\}|(?<![A-Za-z])s\s*(?:\^\{-1\}|⁻¹)", " pars ", s)
    s = re.sub(r"\\text\{h\}\^\{-1\}|(?<![A-Za-z])h\s*(?:\^\{-1\}|⁻¹)", " parh ", s)
    s = s.replace("\\lambda", " lambda ").replace("µg", " microg ").replace("Bq/kg", " Bqparkg ")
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
    for u_, n_ in (("g/mol", "gparmol"),):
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


SYMB_DIM = {"t": DUREE, "tdemi": DUREE, "lambda": INV, "A": INV, "A0": INV, "Acorps": INV, "N": ZERO, "N0": ZERO, "n": MOLE, "m": MASSE, "M": MOLAIRE,
            "NA": PARMOL, "Z": ZERO}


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


def dfr(a, b):
    return f"\\dfrac{{{a}}}{{{b}}}"


def al(*lignes):
    """Bloc de calcul centré, aligné sur « & »."""
    return "$$\n\\begin{aligned}\n" + " \\\\\n".join(lignes) + "\n\\end{aligned}\n$$"


def bloc(ligne):
    return f"$$\n{ligne}\n$$"


LN2 = ln_(2)
LN = "\\ln 2"
AN, NA = F(FIG.AN), F(FIG.NA)
SAN, SNA = sci(AN, 3), sci(NA, 2)
US, UAN = "\\ \\text{s}^{-1}", "\\ \\text{an}^{-1}"
DONNEES_COMMUNES = f"$N_A = {SNA}$ mol⁻¹ ; $1$ an $= {SAN}$ s"
ok(AN == F(3156, 1000) * 10 ** 7 and AN == AN_S and abs(AN / (F(36525, 100) * 86400) - 1) < F(1, 1000) and NA == F(602, 100) * 10 ** 23,
   "1 an = 3,156 × 10⁷ s (365,25 jours) et N_A = 6,02 × 10²³ mol⁻¹, comme dans le moteur")

# numéros atomiques réels (relus dans chaque équation et dans les données)
Z_REEL = {"He": 2, "C": 6, "N": 7, "Ar": 18, "K": 19, "Ca": 20, "Xe": 54, "Cs": 55, "Ba": 56, "Pb": 82, "Po": 84, "Pa": 91, "U": 92, "Np": 93, "Pu": 94,
          "Am": 95}
NOMS = {"U": "uranium", "Np": "neptunium", "Pu": "plutonium", "Ar": "argon", "Ca": "calcium", "Xe": "xénon", "Ba": "baryum"}


def donnees_z(dico):
    """« de l’uranium $\\mathrm{U}$, $Z = 92$, du neptunium … » ; « et » devant le dernier quand il n'y en a que deux."""
    morceaux = [f"{'de l’' if NOMS[s][0] in 'aeiouyéè' else 'du '}{NOMS[s]} $\\mathrm{{{s}}}$, $Z = {z}$" for z, s in sorted(dico.items())]
    ok(all(Z_REEL[s] == z for z, s in dico.items()), f"numéros atomiques des données ≠ réalité : {dico}")
    return ", et ".join(morceaux) if len(morceaux) == 2 else ", ".join(morceaux)


def desint(pere, *fils):
    """Les nombres de nucléons et de charge se conservent ; chaque symbole a le bon numéro atomique."""
    ok(pere[0] == sum(f_[0] for f_ in fils) and pere[1] == sum(f_[1] for f_ in fils), f"conservation de A et Z : {pere} → {fils}")
    ok(all(Z_REEL.get(n_[2], n_[1]) == n_[1] for n_ in (pere,) + fils if n_[2] != "e"), f"numéros atomiques : {pere} → {fils}")


# rappel du cours et conseils : textes relus, lois vérifiées
RAPPEL = boites(CORPS, "rappel")
ok(len(RAPPEL) == 1, "un seul rappel du cours")
pareil(RAPPEL[0] if RAPPEL else "", '- **Désintégrations** : un noyau radioactif $\\alpha$ émet un noyau d’hélium ${}^{4}_{2}\\mathrm{He}$ ; un noyau radioactif $\\beta^-$ émet un électron ${}^{0}_{-1}\\mathrm{e}$, un neutron du noyau devenant un proton ; un noyau radioactif $\\beta^+$ émet un positon ${}^{0}_{1}\\mathrm{e}$. Un noyau dans un état excité, noté avec un astérisque, revient à son état fondamental en émettant un rayonnement $\\gamma$, sans changer de nombre de nucléons ni de nombre de charge.\n- **Lois de conservation** : au cours d’une désintégration, le nombre de nucléons $A$ et le nombre de charge $Z$ se conservent.\n- **Loi de décroissance** : le nombre $N$ de noyaux radioactifs vérifie $\\dfrac{\\mathrm{d}N}{\\mathrm{d}t} = -\\lambda N$, où $\\lambda$ est la constante radioactive. Alors $N(t) = N_0 \\times \\mathrm{e}^{-\\lambda t}$.\n- **Demi-vie** : durée $t_{1/2}$ au bout de laquelle la moitié des noyaux radioactifs se sont désintégrés, $t_{1/2} = \\dfrac{\\ln 2}{\\lambda}$. Après $n$ demi-vies, il reste $\\dfrac{N_0}{2^n}$ noyaux.\n- **Activité** : nombre de désintégrations par seconde, en becquerels (Bq), $A = \\lambda N$ avec $\\lambda$ en s⁻¹. Elle décroît comme $N$ : $A(t) = A_0 \\times \\mathrm{e}^{-\\lambda t}$.', "rappel du cours")
CONSEIL = boites(CORPS, "conseil")
ok(len(CONSEIL) == 1, "un seul encadré de conseils")
pareil(CONSEIL[0] if CONSEIL else "", '- Les exercices vont de l’**équation de désintégration** à la **datation** : le détecteur de fumée, la radioactivité d’une banane, l’âge d’Ötzi, l’homme des glaces puis, pour finir, un exercice type bac sur les sangliers de Bavière, encore contaminés par le césium de Tchernobyl.\n- Cherchez chaque exercice **seul, au brouillon**, puis ouvrez la correction détaillée : elle donne la méthode, chaque étape, le résultat et l’erreur fréquente à éviter.\n- Pour obtenir une activité en becquerels, la constante radioactive doit être en **s⁻¹** : convertissez la demi-vie en secondes. Une durée tirée de la loi de décroissance se calcule avec le **logarithme népérien**.', "conseils de l’introduction")
for morceau in ("$N(t) = N_0 \\times \\mathrm{e}^{-\\lambda t}$", "$t_{1/2} = \\dfrac{\\ln 2}{\\lambda}$", "il reste $\\dfrac{N_0}{2^n}$ noyaux",
                "$A = \\lambda N$ avec $\\lambda$ en s⁻¹", "$A(t) = A_0 \\times \\mathrm{e}^{-\\lambda t}$", "$\\dfrac{\\mathrm{d}N}{\\mathrm{d}t} = -\\lambda N$",
                "$\\alpha$ émet un noyau d’hélium ${}^{4}_{2}\\mathrm{He}$", "$\\beta^-$ émet un électron ${}^{0}_{-1}\\mathrm{e}$",
                "$\\beta^+$ émet un positon ${}^{0}_{1}\\mathrm{e}$", "le nombre de nucléons $A$ et le nombre de charge $Z$ se conservent"):
    ok(morceau in (RAPPEL[0] if RAPPEL else ""), f"rappel : loi « {morceau[:40]} »")
# e^(−λ t½) = 1/2 ; après n demi-vies, il reste N₀ / 2ⁿ
ok(abs(puiss(E_, -LN2) - F(1, 2)) < F(1, 10 ** 40) and all(abs(puiss(E_, -n * LN2) - F(1, 2 ** n)) < F(1, 10 ** 40) for n in range(1, 11)),
   "loi de décroissance : e^(−λ t½) = 1/2, N₀ / 2ⁿ après n demi-vies")
ok(Z_REEL["Po"] - 2 == Z_REEL["Pb"], "FAQ : le polonium 210 (α) donne du plomb 206")

# ---------------------------------------------------------------- Exercice 1 : le détecteur de fumée à l'américium
P1, AL1, FI1 = FIG.EX1_PERE, FIG.EX1_ALPHA, FIG.EX1_FILS
A01, T1, D1, M1 = F(FIG.EX1_A0), F(FIG.EX1_T12), F(FIG.EX1_DUREE), F(FIG.EX1_M)
desint(P1, FI1, AL1)
ok(FI1[2] == FIG.EX1_ELEMENTS[FI1[1]] and AL1 == (4, 2, "He") and P1 == (241, 95, "Am") and M1 == P1[0], "Ex1 : α, neptunium, masse molaire = 241 g/mol")
pareil(contexte(1), f"Certains détecteurs de fumée contiennent une petite source radioactive d’américium {P1[0]}, ${FIG.nuc(P1)}$, émetteur $\\alpha$. "
       "Les particules $\\alpha$ arrachent des électrons aux molécules de l’air d’une petite chambre, placée entre deux plaques reliées à une pile : un "
       "faible courant électrique passe. Quand de la fumée entre dans la chambre, ses particules captent les ions, le courant diminue et l’alarme se "
       f"déclenche.\n\n[IMAGE_1]\n\nÀ la fabrication, l’activité de la source vaut $A_0 = {fr(A01)}$ kBq. La demi-vie de l’américium {P1[0]} vaut "
       f"$t_{{1/2}} = {fr(T1)}$ ans. Le fabricant conseille de remplacer le détecteur au bout de ${fr(D1)}$ ans.\n\n"
       f"Données : numéros atomiques {donnees_z(FIG.EX1_ELEMENTS)} ; $1$ an $= {SAN}$ s ; $N_A = {SNA}$ mol⁻¹ ; masse molaire de l’américium {P1[0]} : "
       f"$M = {fr(M1)}$ g/mol.", "Ex1 : énoncé")
# réalité : américium 241 (t½ = 432,2 ans), source de 37 kBq (1 µCi) dans les détecteurs à ionisation, remplacés au bout de 10 ans
L1A, L1S = LN2 / T1, LN2 / (T1 * AN)
FAC1 = puiss(E_, -L1A * D1)
A101 = A01 * arr(FAC1, 3)
BAISSE1 = 1 - arr(FAC1, 3)
N1 = A01 * 1000 / L1S
N1R = arr_sci(N1, 1)
NM1 = N1R / NA
M1G = arr_sci(NM1, 1) * M1
ok(A01 == 37 and 431 <= T1 <= 433 and D1 == 10 and arr_sci(N1 / NA * M1 * 10 ** 6, 1) == F(29, 100), "Ex1 : source réelle de 37 kBq, 0,29 µg d’américium")
pareil(etapes(1, 1), [f"Nombre de nucléons du noyau formé : ${P1[0]} - {AL1[0]} = {FI1[0]}$. Nombre de charge : ${P1[1]} - {AL1[1]} = {FI1[1]}$.",
                      f"L’élément de numéro atomique $Z = {FI1[1]}$ est le neptunium :\n"
                      + bloc(f"{FIG.nuc(P1)} \\longrightarrow {FIG.nuc(FI1)} + {FIG.nuc(AL1)}")], "Ex1 Q1 : étapes")
pareil(resultat(1, 1), f"L’américium {P1[0]} se désintègre en neptunium {FI1[0]} en émettant une particule $\\alpha$, un noyau d’hélium {AL1[0]} : le nombre "
       "de nucléons et le nombre de charge sont conservés.", "Ex1 Q1 : résultat")
pareil(erreur(1, 1), f"Retrancher ${AL1[0]}$ au nombre de charge comme au nombre de nucléons : ${P1[1]} - {AL1[0]} = {P1[1] - AL1[0]}$ donnerait le protactinium. "
       f"Une particule $\\alpha$ contient ${AL1[1]}$ protons et ${AL1[0] - AL1[1]}$ neutrons : le nombre de charge diminue de ${AL1[1]}$, le nombre de "
       f"nucléons de ${AL1[0]}$.", "Ex1 Q1 : erreur fréquente")
ok(Z_REEL["Pa"] == P1[1] - AL1[0], "Ex1 Q1 : Z = 91 est le protactinium")
pareil(etapes(1, 2), [bloc(f"\\lambda = {dfr(LN, fr(T1))} \\approx {sci(L1A, 2)}{UAN}"),
                      al(f"\\lambda &= {dfr(LN, f'{fr(T1)} \\times {SAN}')}", f"&\\approx {sci(L1S, 2)}{US}")], "Ex1 Q2 : étapes")
pareil(resultat(1, 2), f"$\\lambda \\approx {sci(L1A, 2)}$ an⁻¹, soit $\\lambda \\approx {sci(L1S, 2)}$ s⁻¹. L’activité est divisée par deux tous les "
       f"${fr(T1)}$ ans.", "Ex1 Q2 : résultat")
pareil(erreur(1, 2), f"Oublier $\\ln 2$ : ${dfr(1, fr(T1))} \\approx {sci(1 / T1, 2)}$ an⁻¹. L’inverse de $\\lambda$ n’est pas la demi-vie : "
       f"${dfr(1, '\\lambda')} = {dfr(fr(T1), LN)} \\approx {fr(arr(T1 / LN2, 0))}$ ans.", "Ex1 Q2 : erreur fréquente")
pareil(etapes(1, 3), [bloc(f"\\mathrm{{e}}^{{-\\lambda t}} = \\mathrm{{e}}^{{-\\frac{{\\ln 2}}{{{fr(T1)}}} \\times {fr(D1)}}} \\approx {fr(FAC1, 3)}"),
                      bloc(f"A = {fr(A01)} \\times {fr(FAC1, 3)} \\approx {fr(A101, 0)}\\ \\text{{kBq}}")
                      + f"\nL’activité n’a baissé que de $1 - {fr(FAC1, 3)} = {fr(BAISSE1)}$, soit ${fr(100 * BAISSE1)}$ %."], "Ex1 Q3 : étapes")
pareil(resultat(1, 3), f"Au bout de ${fr(D1)}$ ans, $A \\approx {fr(A101, 0)}$ kBq : l’activité n’a baissé que de ${fr(100 * BAISSE1)}$ %. La source fonctionne "
       "presque comme au premier jour : on remplace le détecteur à cause du vieillissement de ses autres éléments, pas de la source.", "Ex1 Q3 : résultat")
LIN1 = D1 / T1 * 50
pareil(erreur(1, 3), "Faire baisser l’activité proportionnellement au temps, à raison de la moitié par demi-vie : "
       f"${dfr(fr(D1), fr(T1))} \\times 50 \\approx {fr(LIN1, 1)}$ %. La décroissance est exponentielle : on calcule $\\mathrm{{e}}^{{-\\lambda t}}$.",
       "Ex1 Q3 : erreur fréquente")
ok(arr(LIN1, 1) != arr(100 * (1 - FAC1), 1) and abs(100 * (1 - FAC1) - 100 * BAISSE1) < F(1, 10), "Ex1 Q3 : l’erreur donne bien une autre baisse")
pareil(etapes(1, 4), [al(f"N &= {dfr('A_0', '\\lambda')} \\approx {dfr(f'{fr(A01)} \\times 10^{{3}}', sci(L1S, 2))}", f"&\\approx {sci(N1, 1)}"),
                      al(f"n &= {dfr('N', 'N_A')} \\approx {dfr(sci(N1R, 1), SNA)}", f"&\\approx {sci(NM1, 1)}\\ \\text{{mol}}",
                         f"m &= n \\times M \\approx {sci(NM1, 1)} \\times {fr(M1)}", f"&\\approx {sci(M1G, 1)}\\ \\text{{g}}")], "Ex1 Q4 : étapes")
pareil(resultat(1, 4), f"La source neuve contient environ ${sci(N1, 1)}$ noyaux d’américium {P1[0]}, d’une masse $m \\approx {sci(M1G, 1)}$ g, soit "
       f"${fr(arr_sci(M1G, 1) * 10 ** 6)}$ µg : une masse infime suffit pour une activité de ${fr(A01)}$ kBq.", "Ex1 Q4 : résultat")
ERR14 = A01 * 1000 / arr_sci(L1A, 2)
pareil(erreur(1, 4), f"Garder $\\lambda$ en an⁻¹ : ${dfr(sci(A01 * 1000, 1), sci(L1A, 2))} \\approx {sci(ERR14, 1)}$ noyaux. Le becquerel compte des "
       "désintégrations par seconde : $\\lambda$ doit être en s⁻¹.", "Ex1 Q4 : erreur fréquente")
ok(arr_sci(N1 / NA * M1, 1) == arr_sci(M1G, 1) and arr_sci(ERR14, 1) != N1R, "Ex1 Q4 : masse identique sans arrondi intermédiaire ; l’erreur donne un autre nombre")

# ---------------------------------------------------------------- Exercice 2 : la radioactivité d'une banane
P2, F2, E2 = FIG.EX2_PERE, FIG.EX2_FILS, FIG.EX2_ELECTRON
B2, K2, ISO2, BETA2, T2, M2 = F(FIG.EX2_BANANE), F(FIG.EX2_K), {a_: F(p_) for a_, p_ in FIG.EX2_ISOTOPES.items()}, F(FIG.EX2_BETA), F(FIG.EX2_T12), F(FIG.EX2_M)
J2, C2, KC2 = F(FIG.EX2_JOURS), F(FIG.EX2_CORPS), F(FIG.EX2_K_CORPS)
desint(P2, F2, E2)
ok(F2[2] == FIG.EX2_ELEMENTS[F2[1]] and E2 == (0, -1, "e") and FIG.EX2_ELEMENTS[P2[1] - 1] == "Ar", "Ex2 : β⁻ vers le calcium, l’autre voie vers l’argon")
# réalité : potassium naturel (93,26 % / 6,73 % / 0,0117 %), ⁴⁰K de demi-vie 1,25 × 10⁹ ans, β⁻ dans 89 % des cas ; banane de 120 g : environ 0,4 g de
# potassium ; corps de 70 kg : environ 140 g de potassium et 4 000 à 5 000 Bq de potassium 40
ok(sorted(ISO2) == [39, 40, 41] and abs(sum(ISO2.values()) - 100) <= F(1, 10) and ISO2[40] == F(117, 10000) and 88 <= BETA2 <= 90
   and F(124, 100) * 10 ** 9 <= T2 <= F(126, 100) * 10 ** 9 and F(3, 1000) <= K2 / B2 <= F(4, 1000) and F(15, 10000) <= KC2 / (C2 * 1000) <= F(25, 10000),
   "Ex2 : données réelles (isotopes, demi-vie, potassium de la banane et du corps)")
pareil(contexte(2), f"La banane est un fruit riche en potassium : une banane de ${fr(B2)}$ g en contient ${fr(K2)}$ g. Le potassium naturel est un mélange "
       f"de trois isotopes : ${fr(ISO2[39])}$ % de potassium 39 et ${fr(ISO2[41])}$ % de potassium 41, stables, et ${fr(ISO2[40])}$ % de potassium "
       f"{P2[0]}, ${FIG.nuc(P2)}$, radioactif. Ces pourcentages comptent des noyaux. Le potassium {P2[0]} se désintègre dans ${fr(BETA2)}$ % des cas par "
       f"radioactivité $\\beta^-$ ; sa demi-vie vaut ${sci(T2, 2)}$ ans.\n\n[IMAGE_6]\n\n"
       f"Données : numéros atomiques {donnees_z(FIG.EX2_ELEMENTS)} ; masse molaire du potassium : $M = {fr(M2)}$ g/mol ; {DONNEES_COMMUNES}.",
       "Ex2 : énoncé")
ok(lire(2, r"pendant les \$(\d+)\$ jours où la banane mûrit", "10 jours") == J2 and lire(2, r"adulte de \$(\d+)\$ kg", "70 kg") == C2
   and lire(2, r"environ \$(\d+)\$ g de potassium\. Calculer", "140 g") == KC2, "Ex2 : données des questions ≠ figures.py")
pareil(etapes(2, 1), [f"Nombre de nucléons du noyau formé : ${P2[0]} - {E2[0]} = {F2[0]}$. Nombre de charge : ${P2[1]} - ({E2[1]}) = {F2[1]}$, celui du "
                      "calcium :\n" + bloc(f"{FIG.nuc(P2)} \\longrightarrow {FIG.nuc(F2)} + {FIG.nuc(E2)}"),
                      f"Le potassium {P2[0]} a ${P2[0]} - {P2[1]} = {P2[0] - P2[1]}$ neutrons, le calcium {F2[0]} en a ${F2[0]} - {F2[1]} = {F2[0] - F2[1]}$. On "
                      "passe à la case voisine en diagonale : un neutron de moins, un proton de plus."], "Ex2 Q1 : étapes")
pareil(resultat(2, 1), f"Le potassium {P2[0]} se désintègre en calcium {F2[0]} en émettant un électron. Dans le diagramme $(N, Z)$, on passe de "
       f"$N = {P2[0] - P2[1]}$ et $Z = {P2[1]}$ à $N = {F2[0] - F2[1]}$ et $Z = {F2[1]}$ : un neutron s’est transformé en proton.", "Ex2 Q1 : résultat")
pareil(erreur(2, 1), f"Retrancher $1$ au nombre de charge : ${P2[1]} - 1 = {P2[1] - 1}$ donne l’argon {P2[0]}, formé par l’autre voie de désintégration du "
       f"potassium {P2[0]}, minoritaire. En $\\beta^-$, l’électron emporte la charge $-1$ : le nombre de charge du noyau augmente de $1$.",
       "Ex2 Q1 : erreur fréquente")
ok(100 - BETA2 < BETA2, "Ex2 Q1 : la voie vers l’argon est minoritaire")
NMOL2 = K2 / M2
NK2 = NMOL2 * NA
FR40 = ISO2[40] / 100
N2 = NK2 * FR40
pareil(etapes(2, 2), [bloc(f"n = {dfr(fr(K2), fr(M2))} \\approx {sci(NMOL2, 2)}\\ \\text{{mol}}")
                      + f"\nNombre de noyaux de potassium : ${dfr(fr(K2), fr(M2))} \\times {SNA} \\approx {sci(NK2, 2)}$.",
                      al(f"N &= {sci(NK2, 2)} \\times {sci(FR40, 2)}", f"&\\approx {sci(N2, 2)}")], "Ex2 Q2 : étapes")
ok(arr_sci(arr_sci(NK2, 2) * FR40, 2) == arr_sci(N2, 2), "Ex2 Q2 : même résultat avec ou sans arrondi intermédiaire")
pareil(resultat(2, 2), f"Une banane contient environ ${sci(N2, 1)}$ noyaux de potassium {P2[0]} : une infime partie de ses noyaux de potassium, mais un "
       "nombre immense.", "Ex2 Q2 : résultat")
ERR22 = arr_sci(NK2, 2) * ISO2[40]
pareil(erreur(2, 2), f"Multiplier par ${fr(ISO2[40])}$ au lieu de ${sci(FR40, 2)}$ : ${sci(NK2, 2)} \\times {fr(ISO2[40])} \\approx {sci(ERR22, 1)}$, cent fois "
       f"trop. Un pourcentage se divise par $100$ : ${fr(ISO2[40])}$ % vaut ${sci(FR40, 2)}$.", "Ex2 Q2 : erreur fréquente")
ok(ERR22 / (arr_sci(NK2, 2) * FR40) == 100, "Ex2 Q2 : cent fois trop")
T2S = T2 * AN
L2 = LN2 / T2S
A2 = L2 * N2
J2S = J2 * 24 * 3600
pareil(etapes(2, 3), ["La demi-vie, convertie en secondes, puis la constante radioactive :\n"
                      + al(f"t_{{1/2}} &= {sci(T2, 2)} \\times {SAN}", f"&= {sci(T2S, 3)}\\ \\text{{s}}", f"\\lambda &= {dfr(LN, sci(T2S, 3))}",
                           f"&\\approx {sci(L2, 2)}{US}"),
                      al("A &= \\lambda N", f"&\\approx {sci(L2, 2)} \\times {sci(N2, 2)}", f"&\\approx {fr(A2, 1)}\\ \\text{{Bq}}"),
                      f"Une durée de ${fr(J2)}$ jours vaut $t = {sci(J2S, 2)}$ s, car ${fr(J2)} \\times 24 \\times 3\\,600 = {fr(J2S)}$. Alors "
                      f"$\\lambda t \\approx {sci(L2 * J2S, 1)}$ : l’activité baisse d’une fraction de l’ordre de $10^{{{expo(L2 * J2S)[1]}}}$, imperceptible."],
        "Ex2 Q3 : étapes")
ok(arr_sci(T2S, 3) == T2S and arr(arr_sci(L2, 2) * arr_sci(N2, 2), 1) == arr(A2, 1) and arr(1 - puiss(E_, -L2 * J2S), 30) <= F(2, 10 ** 11),
   "Ex2 Q3 : t½ en s exacte, activité, baisse de l’ordre de 10⁻¹¹")
pareil(resultat(2, 3), f"$\\lambda \\approx {sci(L2, 2)}$ s⁻¹ et $A \\approx {fr(A2, 0)}$ Bq : environ ${fr(A2, 0)}$ noyaux de potassium {P2[0]} se désintègrent "
       "chaque seconde dans la banane. Cette activité ne diminue pas de façon mesurable pendant qu’elle mûrit, car la demi-vie est immense devant "
       f"${fr(J2)}$ jours.", "Ex2 Q3 : résultat")
L2A = LN2 / T2
ERR23 = arr_sci(L2A, 2) * arr_sci(N2, 1)
pareil(erreur(2, 3), f"Garder la demi-vie en années : ${dfr(LN, sci(T2, 2))} \\approx {sci(L2A, 2)}$ an⁻¹, puis ${sci(L2A, 2)} \\times {sci(N2, 1)} \\approx "
       f"{sci(ERR23, 1)}$. C’est un nombre de désintégrations par an, pas par seconde.", "Ex2 Q3 : erreur fréquente")
ok(abs(ERR23 / (A2 * AN) - 1) < F(2, 100), "Ex2 Q3 : l’erreur donne bien le nombre de désintégrations par an")
R2 = KC2 / K2
AC2 = arr(A2, 1) * R2
ok(FIG.EX2_CASES[0] * FIG.EX2_CASES[1] == arr(R2, 0) and arr_sci(A2 * R2, 1) == arr_sci(AC2, 1), "Ex2 Q4 : 333 bananes, une case par banane")
pareil(etapes(2, 4), [bloc(f"{dfr(fr(KC2), fr(K2))} \\approx {fr(R2, 0)}"),
                      bloc(f"A_{{\\text{{corps}}}} \\approx {fr(A2, 1)} \\times {dfr(fr(KC2), fr(K2))} \\approx {sci(AC2, 1)}\\ \\text{{Bq}}")], "Ex2 Q4 : étapes")
pareil(resultat(2, 4), f"$A_{{\\text{{corps}}}} \\approx {sci(AC2, 1)}$ Bq : le potassium {P2[0]} du corps d’un adulte a la même activité que celui "
       f"d’environ ${fr(R2, 0)}$ bananes. Manger une banane n’augmente pas cette activité de façon durable : le corps garde une quantité de potassium à "
       "peu près constante.", "Ex2 Q4 : résultat")
ERR24 = arr(A2, 0) * C2 / (B2 / 1000)
pareil(erreur(2, 4), f"Comparer les masses du corps et de la banane au lieu des masses de potassium : ${fr(A2, 0)} \\times {dfr(fr(C2), fr(B2 / 1000))} "
       f"\\approx {sci(ERR24, 1)}$ Bq. Seul le potassium contient du potassium {P2[0]} : on compare ${fr(KC2)}$ g à ${fr(K2)}$ g.", "Ex2 Q4 : erreur fréquente")
ok(arr_sci(ERR24, 1) != arr_sci(AC2, 1), "Ex2 Q4 : l’erreur donne bien une autre activité")

# ---------------------------------------------------------------- Exercice 3 : l'âge d'Ötzi
P3 = FIG.EX3_PERE
T3, R03, R3, M3, MA3, EC3, DEC3, ALT3 = (F(FIG.EX3_T12), F(FIG.EX3_R0), F(FIG.EX3_R), F(FIG.EX3_M), F(FIG.EX3_MASSE), F(FIG.EX3_ECHANTILLON),
                                         FIG.EX3_DECOUVERTE, FIG.EX3_ALTITUDE)
ok(P3 == (14, 6, "C") and Z_REEL["C"] == P3[1], "Ex3 : carbone 14")
# réalité : Ötzi découvert le 19 septembre 1991 à 3 210 m (col du Tisenjoch), mort vers 3 300 av. J.-C. ; t½(¹⁴C) = 5 700 ans ; ¹⁴C/C ≈ 1,2 × 10⁻¹²
ok(DEC3 == 1991 and ALT3 == 3210 and 5690 <= T3 <= 5740 and R03 == F(12, 10) / 10 ** 12, "Ex3 : données réelles")
pareil(contexte(3), f"Le 19 septembre {DEC3}, deux randonneurs découvrent dans les Alpes, à ${fr(ALT3)}$ m d’altitude, entre l’Italie et l’Autriche, le corps "
       f"d’un homme conservé dans la glace : Ötzi. Pour connaître son âge, on utilise le carbone {P3[0]}, ${FIG.nuc(P3)}$, radioactif, de demi-vie "
       f"$t_{{1/2}} = {fr(T3)}$ ans.\n\nTant qu’un être vivant échange du carbone avec son milieu, en respirant et en se nourrissant, le rapport entre le "
       f"nombre de noyaux de carbone {P3[0]} et le nombre total de noyaux de carbone reste égal à ${sci(R03, 2)}$. Après sa mort, le carbone {P3[0]} n’est "
       "plus renouvelé et se désintègre ; le nombre total de noyaux de carbone, lui, ne change presque pas.\n\nDes laboratoires ont daté des échantillons "
       f"de quelques milligrammes en comptant directement leurs noyaux de carbone {P3[0]} par spectrométrie de masse. Après correction des variations "
       f"passées de la proportion de carbone {P3[0]} dans l’atmosphère, on retient pour Ötzi un rapport de ${sci(R3, 2)}$. On néglige la durée entre la "
       f"découverte et les mesures.\n\n[IMAGE_11]\n\nDonnées : masse molaire du carbone : $M = {fr(M3, 1)}$ g/mol ; {DONNEES_COMMUNES}.", "Ex3 : énoncé")
ok(lire(3, r"contenus dans \$(\d+\{,\}\d+)\$ g de carbone", "1,00 g") == MA3 and lire(3, r"échantillon de \$(\d+)\$ mg", "10 mg") == EC3,
   "Ex3 : données des questions ≠ figures.py")
NC3 = MA3 / M3 * NA
N3 = R03 * NC3
pareil(etapes(3, 1), [bloc(f"{dfr(fr(MA3, 2), fr(M3, 1))} \\times {SNA} \\approx {sci(NC3, 2)}"),
                      al(f"N &= {sci(R03, 2)} \\times {sci(NC3, 2)}", f"&\\approx {sci(N3, 2)}")], "Ex3 Q1 : étapes")
pareil(resultat(3, 1), f"Un gramme de carbone d’un être vivant contient environ ${sci(N3, 2)}$ noyaux de carbone {P3[0]}, pour ${sci(NC3, 2)}$ noyaux de "
       "carbone.", "Ex3 Q1 : résultat")
ERR31 = NA * R03
pareil(erreur(3, 1), "Oublier la quantité de matière, comme si un gramme de carbone contenait une mole d’atomes : on trouverait "
       f"$N_A \\times {sci(R03, 2)} \\approx {sci(ERR31, 2)}$ noyaux de carbone {P3[0]}, douze fois trop. Un gramme de carbone contient "
       f"${dfr(fr(MA3, 2), fr(M3, 1))}$ mol d’atomes.", "Ex3 Q1 : erreur fréquente")
ok(ERR31 / N3 == M3 == 12, "Ex3 Q1 : douze fois trop")
L3 = LN2 / (T3 * AN)
A3 = L3 * N3
H3 = arr(A3, 3) * 3600
FAC3 = 1000 / EC3                                       # 1 g = 1 000 mg : 100 fois moins de carbone dans 10 mg
ok(arr(H3, 0) == FIG.EX3_HEURE and FIG.EX3_HEURE_ECH == F(FIG.EX3_HEURE) / FAC3 and FAC3 == 100, "Ex3 Q2 : 835 désintégrations par heure, 100 fois moins")
pareil(etapes(3, 2), [al(f"\\lambda &= {dfr(LN, f'{fr(T3)} \\times {SAN}')}", f"&\\approx {sci(L3, 2)}{US}"),
                      al("A &= \\lambda N", f"&\\approx {sci(L3, 2)} \\times {sci(N3, 2)}", f"&\\approx {fr(A3, 3)}\\ \\text{{Bq}}")
                      + f"\nEn une heure : ${fr(A3, 3)} \\times 3\\,600 \\approx {fr(H3, 0)}$ désintégrations.",
                      f"Il contient ${fr(FAC3)}$ fois moins de carbone : environ ${dfr(fr(H3, 0), fr(FAC3))} \\approx {fr(arr(H3, 0) / FAC3, 0)}$ désintégrations "
                      f"par heure, mais ${dfr(sci(N3, 2), fr(FAC3))} = {sci(N3 / FAC3, 2)}$ noyaux de carbone {P3[0]} à compter."], "Ex3 Q2 : étapes")
pareil(resultat(3, 2), f"$A \\approx {fr(A3, 3)}$ Bq par gramme de carbone, soit environ ${fr(H3, 0)}$ désintégrations par heure. Un échantillon de "
       f"${fr(EC3)}$ mg n’en donnerait qu’environ ${fr(arr(H3, 0) / FAC3, 0)}$ par heure : il faudrait compter pendant des semaines. Compter directement "
       f"ses noyaux de carbone {P3[0]}, des centaines de millions, est bien plus rapide et plus précis.", "Ex3 Q2 : résultat")
# des semaines : 10 000 désintégrations (1 % de précision) à 8 par heure ; des centaines de millions de noyaux
ok(7 * 24 < 10 ** 4 / arr(arr(H3, 0) / FAC3, 0) < 52 * 7 * 24 and 10 ** 8 <= N3 / FAC3 < 10 ** 9, "Ex3 Q2 : des semaines, des centaines de millions")
pareil(erreur(3, 2), f"Multiplier par $60$ pour passer à une heure : ${fr(A3, 3)} \\times 60 \\approx {fr(arr(A3, 3) * 60, 1)}$ désintégrations, c’est le "
       "nombre par minute. Une heure dure $3\\,600$ s.", "Ex3 Q2 : erreur fréquente")
RAP3 = R3 / R03
AGE3 = T3 / LN2 * ln_(1 / arr(RAP3, 3))
AGE3X = T3 / LN2 * ln_(1 / RAP3)
LECT3 = arr(AGE3X, -2)
ok(arr(RAP3, 3) == F(527, 1000) and arr_sci(AGE3, 2) == arr_sci(AGE3X, 2) == FIG.EX3_AGE_ARRONDI and LECT3 == 5300 and abs(FIG.EX3_AGE - float(AGE3X)) < 1e-6,
   "Ex3 : rapport 0,527, âge 5,27 × 10³ ans, lecture vers 5 300 ans")
pareil(etapes(3, 3), [bloc(f"{dfr('N', 'N_0')} = {dfr(sci(R3, 2), sci(R03, 2))} \\approx {fr(RAP3, 3)}"),
                      f"La droite horizontale ${dfr('N', 'N_0')} = {fr(RAP3, 3)}$ coupe la courbe vers $t = {fr(LECT3)}$ ans : un peu moins d’une demi-vie, "
                      f"puisque ${fr(RAP3, 3)} > 0{{,}}5$."], "Ex3 Q3 : étapes")
pareil(resultat(3, 3), f"${dfr('N', 'N_0')} \\approx {fr(RAP3, 3)}$ : d’après le graphique, Ötzi est mort il y a environ ${fr(LECT3)}$ ans.", "Ex3 Q3 : résultat")
pareil(erreur(3, 3), f"Arrondir le rapport à $0{{,}}5$ et répondre une demi-vie : ${dfr(sci(R3, 2), sci(R03, 2))} \\approx {fr(RAP3, 1)}$, donc ${fr(T3)}$ ans, "
       f"ce qui vieillit Ötzi d’environ ${fr(T3 - LECT3)}$ ans. Il reste un peu plus de la moitié du carbone {P3[0]} : moins d’une demi-vie s’est écoulée.",
       "Ex3 Q3 : erreur fréquente")
ok(arr(T3 - AGE3X, -2) == T3 - LECT3 and RAP3 > F(1, 2), "Ex3 Q3 : environ 400 ans de trop")
AGE3R = FIG.EX3_AGE_ARRONDI
MORT3 = DEC3 - AGE3R
ok(MORT3 == FIG.EX3_MORT and arr(-MORT3, -2) == 3300, "Ex3 Q4 : mort vers 3 300 av. J.-C.")
pareil(etapes(3, 4), [al("\\ln \\dfrac{N}{N_0} &= -\\lambda t", "t &= \\dfrac{t_{1/2}}{\\ln 2} \\times \\ln \\dfrac{N_0}{N}"),
                      al(f"t &= {dfr(fr(T3), LN)} \\times \\ln {dfr(1, fr(RAP3, 3))}", f"&\\approx {sci(AGE3, 2)}\\ \\text{{ans}}"),
                      f"${DEC3} - {fr(AGE3R)} = {fr(MORT3)}$ : Ötzi est mort vers ${fr(arr(-MORT3, -2))}$ avant J.-C."], "Ex3 Q4 : étapes")
pareil(resultat(3, 4), "La relation $t = \\dfrac{t_{1/2}}{\\ln 2} \\times \\ln \\dfrac{N_0}{N}$ donne un âge d’environ "
       f"${sci(AGE3, 2)}$ ans, en accord avec la lecture graphique : Ötzi est mort vers ${fr(arr(-MORT3, -2))}$ avant J.-C.", "Ex3 Q4 : résultat")
pareil(erreur(3, 4), "Écrire $\\ln \\dfrac{N}{N_0}$ au lieu de $\\ln \\dfrac{N_0}{N}$ : comme "
       f"$\\ln {fr(RAP3, 3)} \\approx {fr(ln_(arr(RAP3, 3)), 3)}$, on trouverait un âge négatif, $t \\approx -{sci(AGE3, 2)}$ ans. Or "
       "$\\dfrac{N_0}{N} > 1$, donc son logarithme est positif.", "Ex3 Q4 : erreur fréquente")
ok(abs(T3 / LN2 * ln_(arr(RAP3, 3)) + AGE3) < F(1, 10 ** 30), "Ex3 Q4 : l’erreur donne l’opposé de l’âge")

# ---------------------------------------------------------------- Exercice 4 : les sangliers de Bavière (type bac)
P4, F4 = FIG.EX4_PERE, FIG.EX4_FILS
T4, ACC4, AN4, LIM4, MES4, M4 = F(FIG.EX4_T12), FIG.EX4_ACCIDENT, FIG.EX4_ANNEE, F(FIG.EX4_LIMITE), F(FIG.EX4_MESURE), F(FIG.EX4_M)
desint(P4, F4, E2)
ok(F4[2] == FIG.EX4_ELEMENTS[F4[1]] and FIG.EX4_ELEMENTS[P4[1] - 1] == "Xe" and M4 == P4[0], "Ex4 : β⁻ vers le baryum ; le xénon serait Z − 1")
# réalité : césium 137 (t½ = 30,08 ans, β⁻ vers le baryum 137 métastable dans 94 % des cas), Tchernobyl le 26 avril 1986, limite allemande de 600 Bq/kg
ok(30 <= T4 <= F(302, 10) and ACC4 == 1986 and LIM4 == 600 and AN4 == 2026 and MES4 / LIM4 == 4, "Ex4 : données réelles")
pareil(contexte(4), f"**Document 1 : le césium {P4[0]}**\n\nLe césium {P4[0]}, ${FIG.nuc(P4)}$, est radioactif $\\beta^-$, de demi-vie "
       f"$t_{{1/2}} = {fr(T4)}$ ans. Le noyau formé est le plus souvent dans un état excité : il revient à son état fondamental en émettant un rayonnement "
       f"$\\gamma$.\n\n**Document 2 : les retombées de Tchernobyl**\n\nLe 26 avril {ACC4}, l’explosion d’un réacteur de la centrale nucléaire de "
       f"Tchernobyl, en Ukraine, disperse dans l’atmosphère de grandes quantités de césium {P4[0]}. Une partie retombe avec les pluies sur le sud de "
       "l’Allemagne, en particulier sur les forêts de Bavière. Elle s’ajoute aux retombées, plus anciennes, des essais de bombes atomiques des années "
       "1950 et 1960.\n\n**Document 3 : la viande de sanglier**\n\nEn Allemagne, la viande de gibier ne peut être vendue que si son activité due au césium "
       f"radioactif reste inférieure à ${fr(LIM4)}$ Bq par kilogramme. En {AN4}, un chasseur bavarois fait analyser un sanglier : ${fr(MES4)}$ Bq par "
       "kilogramme de viande.\n\n**Document 4 : le paradoxe du sanglier**\n\nLa contamination des cerfs et des chevreuils de Bavière a nettement baissé "
       f"depuis {ACC4}, celle des sangliers presque pas. Les sangliers déterrent et mangent la truffe du cerf, un champignon qui pousse sous la surface du "
       "sol et concentre le césium. Le césium tombé en surface descend très lentement dans le sol : il a atteint la zone où poussent ces truffes des années "
       f"après les retombées, et il continue d’y arriver.\n\n[IMAGE_16]\n\nDonnées : numéros atomiques {donnees_z(FIG.EX4_ELEMENTS)} ; masse molaire du "
       f"césium {P4[0]} : $M = {fr(M4)}$ g/mol ; {DONNEES_COMMUNES}.", "Ex4 : énoncé")
ok(lire(4, r"tombé en (\d{4}) qui reste en \d{4}", "1986") == ACC4 and lire(4, r"tombé en \d{4} qui reste en (\d{4})", "2026") == AN4,
   "Ex4 : années des questions ≠ figures.py")
pareil(etapes(4, 1), [f"Nombre de nucléons du noyau formé : ${P4[0]} - {E2[0]} = {F4[0]}$. Nombre de charge : ${P4[1]} - ({E2[1]}) = {F4[1]}$, celui du "
                      "baryum :\n" + bloc(f"{FIG.nuc(P4)} \\longrightarrow {FIG.nuc(F4, True)} + {FIG.nuc(E2)}"),
                      bloc(f"{FIG.nuc(F4, True)} \\longrightarrow {FIG.nuc(F4)} + \\gamma")], "Ex4 Q1 : étapes")
pareil(resultat(4, 1), f"Le césium {P4[0]} se désintègre en baryum {F4[0]} excité en émettant un électron ; le baryum {F4[0]} excité revient ensuite à son état "
       "fondamental en émettant un rayonnement $\\gamma$, sans changer de nombre de nucléons ni de nombre de charge.", "Ex4 Q1 : résultat")
pareil(erreur(4, 1), f"Croire que l’émission $\\gamma$ change le noyau, par exemple écrire du baryum {F4[0] - 1}, avec ${F4[0]} - 1 = {F4[0] - 1}$. Un photon "
       "n’emporte ni nucléon ni charge : seule l’énergie du noyau change.", "Ex4 Q1 : erreur fréquente")
L4A = LN2 / T4
DT4 = AN4 - ACC4
LT4 = L4A * DT4
RESTE4 = puiss(E_, -LT4)
ok(abs(float(RESTE4) - FIG.EX4_RESTE) < 1e-9 and DT4 > T4 and arr(RESTE4 * 100, 1) == F(398, 10), "Ex4 Q2 : 39,8 % restants, plus d’une demi-vie")
pareil(etapes(4, 2), [bloc(f"\\lambda = {dfr(LN, fr(T4))} \\approx {sci(L4A, 2)}{UAN}"),
                      f"Entre {ACC4} et {AN4}, $t = {AN4} - {ACC4} = {DT4}$ ans.\n"
                      + al(f"\\lambda t &= {dfr(LN, fr(T4))} \\times {DT4} \\approx {fr(LT4, 3)}", f"{dfr('N', 'N_0')} &= \\mathrm{{e}}^{{-\\lambda t}} \\approx {fr(RESTE4, 3)}")],
        "Ex4 Q2 : étapes")
pareil(resultat(4, 2), f"$\\lambda \\approx {sci(L4A, 2)}$ an⁻¹. En {AN4}, il reste ${fr(RESTE4 * 100, 1)}$ %, environ ${fr(RESTE4 * 100, -1)}$ %, du césium "
       f"{P4[0]} tombé en {ACC4} : un peu plus d’une demi-vie s’est écoulée.", "Ex4 Q2 : résultat")
LIN4 = F(DT4) / T4 * 50
pareil(erreur(4, 2), f"Faire décroître le césium proportionnellement au temps : ${dfr(DT4, fr(T4))} \\times 50 \\approx {fr(LIN4, 0)}$ % disparus, donc "
       f"${fr(100 - arr(LIN4, 0))}$ % restants. La décroissance est exponentielle : la part restante vaut $\\mathrm{{e}}^{{-\\lambda t}}$.",
       "Ex4 Q2 : erreur fréquente")
NDV4 = FIG.EX4_DEMI_VIES
DUR4 = NDV4 * T4
ANNEE4 = int(arr(AN4 + DUR4, 0))                        # une année s'écrit sans espace
ok(MES4 / LIM4 == 2 ** NDV4 and F(FIG.EX4_DUREE) == DUR4 and ANNEE4 == 2086, "Ex4 Q3 : deux demi-vies, 60,2 ans, vers 2086")
pareil(etapes(4, 3), [f"${dfr(fr(MES4), fr(LIM4))} = {fr(MES4 / LIM4)} = 2^{{{NDV4}}}$ : l’activité doit être divisée deux fois par deux, ce qui dure "
                      f"${NDV4} \\times {fr(T4)} = {fr(DUR4)}$ ans.",
                      f"${AN4} + {fr(DUR4)} \\approx {ANNEE4}$ : par la seule décroissance radioactive, la viande deviendrait vendable vers {ANNEE4}.",
                      "Le sanglier ne mange pas le césium tombé en surface, mais celui des truffes du cerf. Comme du césium continue d’arriver dans la zone où "
                      "elles poussent, le césium des truffes ne décroît pas comme le césium du sol tout entier."], "Ex4 Q3 : étapes")
pareil(resultat(4, 3), f"Par la seule décroissance radioactive, il faudrait ${NDV4}\\,t_{{1/2}} = {fr(DUR4)}$ ans : la viande ne serait vendable que vers "
       f"{ANNEE4}. En réalité, la contamination des sangliers baisse encore moins vite, car le césium continue d’atteindre les truffes qu’ils "
       "mangent.", "Ex4 Q3 : résultat")
pareil(erreur(4, 3), f"Compter une demi-vie par unité du rapport ${dfr(fr(MES4), fr(LIM4))} = {fr(MES4 / LIM4)}$ : ${fr(MES4 / LIM4)} \\times {fr(T4)} = "
       f"{fr(MES4 / LIM4 * T4)}$ ans. Diviser par ${fr(MES4 / LIM4)}$, c’est diviser deux fois par $2$ : deux demi-vies suffisent.", "Ex4 Q3 : erreur fréquente")
L4S = LN2 / (T4 * AN)
N4 = MES4 / L4S
M4G = arr_sci(N4, 2) / NA * M4
ok(abs(FIG.EX4_N / float(N4) - 1) < 1e-9 and arr_sci(N4 / NA * M4, 1) == arr_sci(M4G, 1) and M4G < F(1, 10 ** 9), "Ex4 Q4 : masse sous le milliardième de gramme")
pareil(etapes(4, 4), [al(f"\\lambda &= {dfr(LN, f'{fr(T4)} \\times {SAN}')}", f"&\\approx {sci(L4S, 2)}{US}"),
                      al(f"N &= {dfr('A', '\\lambda')} \\approx {dfr(fr(MES4), sci(L4S, 2))}", f"&\\approx {sci(N4, 2)}",
                         f"m &= {dfr('N', 'N_A')} \\times M", f"&\\approx {dfr(sci(N4, 2), SNA)} \\times {fr(M4)}", f"&\\approx {sci(M4G, 1)}\\ \\text{{g}}")],
        "Ex4 Q4 : étapes")
pareil(resultat(4, 4), f"Un kilogramme de cette viande contient environ ${sci(N4, 2)}$ noyaux de césium {P4[0]}, d’une masse $m \\approx {sci(M4G, 1)}$ g : moins d’un "
       "milliardième de gramme suffit à dépasser quatre fois la limite de vente. Une mesure d’activité détecte des quantités infimes de matière "
       "radioactive.", "Ex4 Q4 : résultat")
ERR44 = arr_sci(N4, 2) * M4
pareil(erreur(4, 4), f"Oublier de diviser par $N_A$ : on trouverait ${sci(N4, 2)} \\times {fr(M4)} \\approx {sci(ERR44, 1)}$ g de césium dans un kilogramme de "
       "viande, une masse absurde. $N$ compte des noyaux ; $\\dfrac{N}{N_A}$ est une quantité de matière, en mol.", "Ex4 Q4 : erreur fréquente")
ok(ERR44 > 1000, "Ex4 Q4 : l’erreur donne une masse absurde (plus d’un kilogramme)")
# grandeurs nommées : leur valeur dans chaque question, relue dans chaque relation qui les cite (hors erreur fréquente)
METHODES = [
    'Un noyau radioactif $\\alpha$ émet un noyau d’hélium ${}^{4}_{2}\\mathrm{He}$. On écrit l’équation en conservant le nombre de nucléons $A$ et le nombre de charge $Z$, puis on identifie le noyau formé par son numéro atomique.',
    'La demi-vie et la constante radioactive sont liées par $t_{1/2} = \\dfrac{\\ln 2}{\\lambda}$, donc $\\lambda = \\dfrac{\\ln 2}{t_{1/2}}$. L’unité de $\\lambda$ est l’inverse de celle de $t_{1/2}$ : pour l’obtenir en s⁻¹, on convertit d’abord la demi-vie en secondes.',
    'L’activité suit la même loi de décroissance que le nombre de noyaux : $A(t) = A_0 \\times \\mathrm{e}^{-\\lambda t}$. Avec $\\lambda$ en an⁻¹, on exprime la durée $t$ en années.',
    'L’activité est le nombre de désintégrations par seconde : $A = \\lambda N$, avec $A$ en becquerels et $\\lambda$ en s⁻¹. On en tire $N = \\dfrac{A}{\\lambda}$, puis la quantité de matière $n = \\dfrac{N}{N_A}$ et la masse $m = n \\times M$.',
    'Un noyau radioactif $\\beta^-$ émet un électron ${}^{0}_{-1}\\mathrm{e}$ : dans le noyau, un neutron se transforme en proton. On conserve le nombre de nucléons $A$ et le nombre de charge $Z$. Dans le diagramme $(N, Z)$, $N = A - Z$ est le nombre de neutrons.',
    'On calcule la quantité de matière de potassium, $n = \\dfrac{m}{M}$, puis le nombre de noyaux de potassium, $n \\times N_A$. Le potassium 40 en représente $0{,}0117$ %, c’est-à-dire la fraction $1{,}17 \\times 10^{-4}$.',
    'On calcule $\\lambda = \\dfrac{\\ln 2}{t_{1/2}}$ avec la demi-vie en secondes, pour obtenir l’activité $A = \\lambda N$ en becquerels. Pour juger de la baisse pendant une durée $t$, on compare $\\lambda t$ à $1$ : l’activité est multipliée par $\\mathrm{e}^{-\\lambda t}$.',
    'L’activité est proportionnelle au nombre de noyaux de potassium 40, donc à la masse de potassium. On multiplie l’activité d’une banane par le rapport des masses de potassium.',
    'On calcule la quantité de matière de carbone, $n = \\dfrac{m}{M}$, puis le nombre de noyaux de carbone, $n \\times N_A$. On le multiplie par le rapport $1{,}20 \\times 10^{-12}$ pour obtenir le nombre de noyaux de carbone 14.',
    'On calcule $\\lambda = \\dfrac{\\ln 2}{t_{1/2}}$ avec la demi-vie en secondes, puis l’activité $A = \\lambda N$ : c’est le nombre de désintégrations par seconde. Une heure dure $3\\,600$ s.',
    'Le nombre total de noyaux de carbone ne change presque pas : le rapport mesuré est proportionnel au nombre de noyaux de carbone 14. On calcule $\\dfrac{N}{N_0}$, puis on lit sur la courbe la durée pour laquelle elle atteint cette valeur.',
    'On part de la loi de décroissance $N = N_0 \\times \\mathrm{e}^{-\\lambda t}$ et on prend le logarithme népérien des deux membres, avec $\\lambda = \\dfrac{\\ln 2}{t_{1/2}}$. L’âge se compte depuis la mort, jusqu’à la découverte.',
    'Un noyau radioactif $\\beta^-$ émet un électron ${}^{0}_{-1}\\mathrm{e}$ ; on conserve le nombre de nucléons et le nombre de charge. Un noyau excité, noté avec un astérisque, revient à son état fondamental en émettant un photon $\\gamma$, sans changer de nombre de nucléons ni de nombre de charge.',
    'On calcule $\\lambda = \\dfrac{\\ln 2}{t_{1/2}}$, puis la part restante $\\dfrac{N}{N_0} = \\mathrm{e}^{-\\lambda t}$, avec la durée $t$ écoulée depuis 1986, en années.',
    'L’activité décroît comme le nombre de noyaux : elle est divisée par deux à chaque demi-vie. On cherche combien de fois il faut diviser $2\\,400$ Bq par deux pour atteindre $600$ Bq.',
    'On calcule $\\lambda$ en s⁻¹, puis le nombre de noyaux $N = \\dfrac{A}{\\lambda}$, la quantité de matière $\\dfrac{N}{N_A}$ et la masse $m = \\dfrac{N}{N_A} \\times M$.',
]
TITRES_ETAPES = [
    'Conserver le nombre de nucléons et le nombre de charge',
    'Identifier le noyau formé',
    'En an⁻¹',
    'En s⁻¹',
    'Le facteur de décroissance',
    'L’activité au bout de 10 ans',
    'Le nombre de noyaux',
    'La masse d’américium',
    'Conserver le nombre de nucléons et le nombre de charge',
    'Placer les deux noyaux',
    'Tous les noyaux de potassium',
    'Les noyaux de potassium 40',
    'La constante radioactive',
    'L’activité',
    'Pendant que la banane mûrit',
    'Le rapport des masses de potassium',
    'L’activité du corps',
    'Les noyaux de carbone',
    'Les noyaux de carbone 14',
    'La constante radioactive',
    'L’activité d’un gramme de carbone',
    'Un échantillon de 10 mg',
    'Le rapport des nombres de noyaux',
    'La lecture sur la courbe',
    'Isoler la durée',
    'Calculer l’âge',
    'La date de la mort',
    'La désintégration bêta',
    'L’émission gamma',
    'La constante radioactive',
    'La part restante',
    'Le nombre de demi-vies',
    'L’année',
    'Le paradoxe du sanglier',
    'La constante radioactive en s⁻¹',
    'Le nombre de noyaux et leur masse',
]
QUESTIONS_POSEES = [
    '1. Écrire l’équation de la désintégration de l’américium 241 et identifier le noyau formé.',
    '2. Calculer la constante radioactive $\\lambda$ de l’américium 241, en an⁻¹ puis en s⁻¹.',
    '3. Calculer l’activité de la source au bout de $10$ ans. Est-ce l’usure de la source qui impose de changer le détecteur ?',
    '4. Calculer le nombre de noyaux d’américium 241 contenus dans la source neuve, puis leur masse.',
    '1. Écrire l’équation de la désintégration $\\beta^-$ du potassium 40, puis situer le noyau père et le noyau fils dans le diagramme $(N, Z)$.',
    '2. Calculer le nombre de noyaux de potassium 40 contenus dans une banane.',
    '3. Calculer la constante radioactive du potassium 40 en s⁻¹, puis l’activité de la banane due au potassium 40. Diminue-t-elle pendant les $10$ jours où la banane mûrit ?',
    '4. Le corps d’un adulte de $70$ kg contient environ $140$ g de potassium. Calculer l’activité due au potassium 40 de son corps. À combien de bananes correspond-elle ?',
    '1. Calculer le nombre de noyaux de carbone 14 contenus dans $1{,}00$ g de carbone d’un être vivant.',
    '2. Calculer l’activité de ce gramme de carbone, puis le nombre de ses désintégrations en une heure. Pourquoi les laboratoires ont-ils préféré compter les noyaux de carbone 14 d’un échantillon de $10$ mg plutôt que ses désintégrations ?',
    '3. On note $N_0$ le nombre de noyaux de carbone 14 de l’échantillon à la mort d’Ötzi et $N$ le nombre mesuré. Calculer $\\dfrac{N}{N_0}$, puis estimer l’âge d’Ötzi à l’aide du graphique.',
    '4. Établir l’expression de l’âge $t$ en fonction de $t_{1/2}$ et de $\\dfrac{N_0}{N}$, puis le calculer. Vers quelle date Ötzi est-il mort ?',
    '1. Écrire l’équation de la désintégration du césium 137, en notant avec un astérisque le noyau formé dans un état excité, puis celle de son retour à l’état fondamental.',
    '2. Calculer la constante radioactive du césium 137 en an⁻¹, puis le pourcentage du césium 137 tombé en 1986 qui reste en 2026.',
    '3. Si seule la décroissance radioactive comptait, à partir de quelle année la viande du sanglier du document 3 pourrait-elle être vendue ? Expliquer, à l’aide du document 4, pourquoi la contamination des sangliers ne suit pas cette décroissance.',
    '4. Calculer le nombre de noyaux de césium 137 contenus dans un kilogramme de cette viande, puis leur masse. Commenter.',
]
TITRES_QUESTIONS = [
    'L’équation de désintégration',
    'La constante radioactive',
    'L’activité au bout de 10 ans',
    'Le nombre de noyaux et leur masse',
    'La désintégration bêta du potassium 40',
    'Les noyaux de potassium 40 d’une banane',
    'L’activité de la banane',
    'Le corps humain et les bananes',
    'Les noyaux de carbone 14 d’un gramme de carbone',
    'Compter les désintégrations ou les noyaux',
    'L’âge d’Ötzi sur le graphique',
    'Le calcul de l’âge',
    'Les désintégrations bêta et gamma',
    'Le césium qui reste en 2026',
    'Une viande vendable en 2086 ?',
    'La masse de césium dans un kilogramme de viande',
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


def G0(v):
    """Nombre de noyaux : sans unité, mais de dimension connue (un nombre pur)."""
    return Grandeur(F(v), F(v), ZERO)


VALEURS = {
    (1, 1): {}, (1, 2): {}, (1, 3): {"A": G_(A101, "kBq")},
    (1, 4): {"A0": G_(A01 * 1000, "Bq"), "lambda": G_(L1S, "pars"), "N": G0(N1), "NA": G_(NA, "parmol"), "n": G_(N1 / NA, "mol"),
             "M": G_(M1, "gparmol"), "m": G_(N1 / NA * M1, "g")},
    (2, 1): {}, (2, 2): {"n": G_(NMOL2, "mol"), "N": G0(arr_sci(NK2, 2) * FR40), "M": G_(M2, "gparmol")},
    (2, 3): {"tdemi": G_(T2S, "s"), "lambda": G_(L2, "pars")}, (2, 4): {"Acorps": G_(A2 * R2, "Bq")},
    (3, 1): {"N": G0(R03 * arr_sci(NC3, 2))}, (3, 2): {"lambda": G_(L3, "pars")}, (3, 3): {}, (3, 4): {"tdemi": G_(T3, "ans"), "t": G_(AGE3, "ans")},
    (4, 1): {}, (4, 2): {"lambda": G_(L4A, "parAn")}, (4, 3): {},
    (4, 4): {"lambda": G_(L4S, "pars"), "A": G_(MES4, "Bq"), "N": G0(N4), "NA": G_(NA, "parmol"), "M": G_(M4, "gparmol"), "m": G_(N4 / NA * M4, "g")},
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


CONVERSIONS = [(0, None), (1, None), (2, None), (100, None), (1, "an"), (AN, "s"), (NA, "parmol"), (AN, None), (NA, None)]
NOMBRES = {
    1: deux((A01, "kBq"), (T1, "ans"), (D1, "ans"), (M1, "gparmol"), (arr_sci(L1A, 2), "parAn"), (arr_sci(L1S, 2), "pars"), (arr_sci(1 / T1, 2), "parAn"),
            (arr(T1 / LN2, 0), "ans"), (arr(A101, 0), "kBq"), (N1R, None), (arr_sci(NM1, 1), "mol"), (arr_sci(M1G, 1), "g"))
       + nus(*P1[:2], *AL1[:2], *FI1[:2], *FIG.EX1_ELEMENTS, P1[1] - AL1[0], arr(FAC1, 3), BAISSE1, 100 * BAISSE1, 50, arr(LIN1, 1), A01 * 1000,
             arr_sci(ERR14, 1)),
    2: deux((B2, "g"), (K2, "g"), (T2, "ans"), (M2, "gparmol"), (J2, "jours"), (C2, "kg"), (KC2, "g"), (arr_sci(NMOL2, 2), "mol"), (T2S, "s"),
            (arr_sci(L2, 2), "pars"), (arr(A2, 1), "Bq"), (arr(A2, 0), "Bq"), (J2S, "s"), (arr_sci(L2A, 2), "parAn"), (arr_sci(AC2, 1), "Bq"),
            (arr_sci(ERR24, 1), "Bq"))
       + nus(*ISO2, *ISO2.values(), BETA2, *P2[:2], *F2[:2], *FIG.EX2_ELEMENTS, P2[0] - P2[1], arr_sci(NK2, 2), FR40, arr_sci(N2, 2), arr_sci(N2, 1),
             arr_sci(ERR22, 1), 24, 3600, arr_sci(L2 * J2S, 1), F(1, 10 ** 11), arr_sci(ERR23, 1), arr(R2, 0), B2 / 1000),
    3: deux((T3, "ans"), (M3, "gparmol"), (MA3, "g"), (EC3, "mg"), (arr_sci(L3, 2), "pars"), (arr(A3, 3), "Bq"), (3600, "s"), (LECT3, "ans"), (T3 - LECT3, "ans"),
            (arr_sci(AGE3, 2), "ans"))
       + nus(19, DEC3, ALT3, *P3[:2], R03, R3, arr_sci(NC3, 2), arr_sci(N3, 2), arr_sci(ERR31, 2), arr(H3, 0), FAC3, arr(arr(H3, 0) / FAC3, 0), N3 / FAC3, 60,
             arr(arr(A3, 3) * 60, 1), arr(RAP3, 3), F(1, 2), AGE3R, -MORT3, arr(-MORT3, -2), -arr(ln_(arr(RAP3, 3)), 3)),
    4: deux((T4, "ans"), (LIM4, "Bq"), (MES4, "Bq"), (M4, "gparmol"), (arr_sci(L4A, 2), "parAn"), (DT4, "ans"), (DUR4, "ans"), (MES4 / LIM4 * T4, "ans"),
            (arr_sci(L4S, 2), "pars"), (arr_sci(M4G, 1), "g"), (arr_sci(ERR44, 1), "g"))
       + nus(*P4[:2], *F4[:2], *FIG.EX4_ELEMENTS, F4[0] - 1, 26, ACC4, 1950, 1960, AN4, arr(LT4, 3), arr(RESTE4, 3), arr(RESTE4 * 100, 1), arr(RESTE4 * 100, -1),
             50, arr(LIN4, 0), 100 - arr(LIN4, 0), MES4 / LIM4, ANNEE4, arr_sci(N4, 2)),
}


def sans_mathrm(t):
    """Formules chimiques et symboles des noyaux effacés (A et Z d'un noyau sont relus par le contrôle des équations nucléaires)."""
    t = re.sub(r"\{\}\^\{-?\d+\}_\{-?\d+\}\\mathrm\{\w+\}(?:\^\{\\ast\})?", " ", t)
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


LUS_MIN = {1: 95, 2: 133, 3: 105, 4: 111}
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
LIENS = ("Les [exercices corrigés de cinétique chimique](/ressources-gratuites/exercices-corriges-physique-chimie/cinetique-chimique-terminale/) utilisent "
         "la même loi exponentielle, avec un temps de demi-réaction, les [exercices corrigés sur les équations différentielles]"
         "(/ressources-gratuites/exercices-corriges/equations-differentielles-terminale/) résolvent l’équation $y' = ay$, dont la loi de décroissance est "
         "un exemple, et les [exercices corrigés sur la quantité de matière](/ressources-gratuites/exercices-corriges-physique-chimie/"
         "quantite-de-matiere-seconde/) entraînent au passage d’une masse à un nombre d’entités, utilisé dans les exercices 1 à 4.")
ok(LIENS in CORPS, "paragraphe des liens : texte des liens")
ok(not re.findall(r"\b(Seconde|2de|Première|1re|Terminale|\de)\b", CORPS.replace(LIENS, "")), "classes citées dans la page")
ok(all("N_A" in CO[k] and "mol" in CO[k] for k in (1, 2, 3, 4)), "liens : passage masse ↔ nombre d’entités dans les exercices 1 à 4")
# ordres de grandeur écrits en lettres
ok("cent fois trop" in CO[2] and ERR22 / (arr_sci(NK2, 2) * FR40) == 100 and "douze fois trop" in CO[3] and ERR31 / N3 == 12
   and "dépasser quatre fois la limite" in CO[4] and MES4 / LIM4 == 4 and "divisée deux fois par deux" in CO[4] and NDV4 == 2
   and "moins d’un milliardième de gramme" in CO[4] and M4G < F(1, 10 ** 9) and "un peu plus d’une demi-vie" in CO[4] and T4 < DT4 < 2 * T4
   and "un peu moins d’une demi-vie" in CO[3] and F(9, 10) * T3 < AGE3X < T3 and "un peu plus de la moitié" in CO[3] and F(1, 2) < RAP3 < F(6, 10)
   and "environ $400$ ans" in CO[3] and "une masse infime" in CO[1] and M1G < F(1, 10 ** 6), "ordres de grandeur écrits en lettres")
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
    'detecteur-de-fumee-a-ionisation': ['$+$', '$-$', 'particules $\\alpha$', 'source d’américium 241', '$+$', '$-$', '$+$', '$-$',
                                        'air ionisé entre les plaques', '$\\mathrm{A}$', 'pile', 'ampèremètre', 'schéma sans échelle'],
    'equation-de-l-americium-241': ['${}^{241}_{95}\\mathrm{Am}$', 'américium 241', '${}^{237}_{93}\\mathrm{Np}$', 'neptunium 237', '$+$',
                                    '${}^{4}_{2}\\mathrm{He}$', 'particule $\\alpha$', 'nombre de nucléons : $241 = 237 + 4$',
                                    'nombre de charge : $95 = 93 + 2$'],
    'activite-de-l-americium-sur-2000-ans': ['$0$', '$500$', '$1\\,000$', '$1\\,500$', '$2\\,000$', '$0$', '$10$', '$20$', '$30$', '$40$',
                                             '$t$ (ans)', '$A$ (kBq)', '$18{,}5$ kBq', '$t_{1/2}$', '$9{,}25$ kBq', '$2\\,t_{1/2}$',
                                             '$t_{1/2} = 432$ ans : $\\lambda = \\ln 2 / 432 \\approx 1{,}60 \\times 10^{-3}$ an$^{-1}$',
                                             'en secondes : $\\lambda \\approx 5{,}08 \\times 10^{-11}$ s$^{-1}$'],
    'activite-du-detecteur-apres-10-ans': ['source neuve : $37$ kBq', 'au bout de $10$ ans : $\\approx 36$ kBq', '$0$', '$10$', '$20$', '$30$',
                                           '$40$', 'activité (kBq)',
                                           '$\\mathrm{e}^{-\\lambda t} \\approx 0{,}984$ : baisse de $1{,}6$ \\% seulement'],
    'de-l-activite-a-la-masse-d-americium': ['$A_0 = 37$ kBq $= 3{,}7 \\times 10^{4}$ Bq', '$N \\approx 7{,}3 \\times 10^{14}$ noyaux',
                                             '$n \\approx 1{,}2 \\times 10^{-9}$ mol', '$m \\approx 2{,}9 \\times 10^{-7}$ g $= 0{,}29$ µg',
                                             '$\\div\\, \\lambda$, avec $\\lambda \\approx 5{,}08 \\times 10^{-11}$ s$^{-1}$', '$\\div\\, N_A$',
                                             '$\\times\\, M$, avec $M = 241$ g/mol'],
    'potassium-d-une-banane': ['banane : $120$ g', 'potassium : $0{,}42$ g', 'noyaux de potassium de la banane',
                               'potassium 39 : $93{,}3$ \\%, stable', 'potassium 41 : $6{,}7$ \\%, stable',
                               'potassium 40 : $0{,}0117$ \\%, radioactif,', 'trop peu pour être visible à cette échelle'],
    'potassium-40-dans-le-diagramme-n-z': ['$A = 40$', '${}^{40}_{18}\\mathrm{Ar}$', '${}^{39}_{19}\\mathrm{K}$', '${}^{40}_{19}\\mathrm{K}$',
                                           '${}^{41}_{19}\\mathrm{K}$', '${}^{40}_{20}\\mathrm{Ca}$', '$\\beta^-$', '$19$', '$20$', '$21$', '$22$',
                                           '$18$', '$19$', '$20$', '$N$ (neutrons)', '$Z$ (protons)', '$N$ : $21 \\to 20$', '$Z$ : $19 \\to 20$',
                                           'radioactif', 'stable'],
    'noyaux-de-potassium-40-d-une-banane': ['$m = 0{,}42$ g de potassium', '$n \\approx 1{,}07 \\times 10^{-2}$ mol',
                                            '$6{,}47 \\times 10^{21}$ noyaux de potassium',
                                            '$N \\approx 7{,}57 \\times 10^{17}$ noyaux de potassium 40', '$\\div\\, M$, avec $M = 39{,}1$ g/mol',
                                            '$\\times\\, N_A$', '$\\times\\, 1{,}17 \\times 10^{-4}$, car $0{,}0117$ \\% $= 1{,}17 \\times 10^{-4}$'],
    'activite-du-potassium-40-sur-5-milliards-d-annees': ['$0$', '$1$', '$2$', '$3$', '$4$', '$5$', '$0$', '$2$', '$4$', '$6$', '$8$', '$10$',
                                                          '$12$', '$14$', '$16$', '$t$ (milliards d’années)', '$A$ (Bq)',
                                                          'aujourd’hui : $A \\approx 13$ Bq', '$A$ divisée par $2$', '$t_{1/2} = 1{,}25$',
                                                          'milliard d’années',
                                                          'en $10$ jours : $\\lambda t \\approx 1{,}5 \\times 10^{-11}$, baisse invisible'],
    'corps-humain-et-bananes': ['une case : une banane, $A \\approx 13$ Bq', '$37$ cases', '$9$',
                                '$37 \\times 9 = 333$ bananes $\\approx \\dfrac{140}{0{,}42}$',
                                'corps d’un adulte : $A \\approx 4{,}4 \\times 10^{3}$ Bq'],
    'courbe-de-decroissance-du-carbone-14': ['$0$', '$5\\,000$', '$10\\,000$', '$15\\,000$', '$20\\,000$', '$0$', '$0{,}2$', '$0{,}4$', '$0{,}6$',
                                             '$0{,}8$', '$1{,}0$', '$t$ (ans)', '$N / N_0$', 'carbone 14'],
    'noyaux-de-carbone-14-d-un-gramme': ['$1{,}00$ g de carbone', '$5{,}02 \\times 10^{22}$ noyaux de carbone',
                                         '$N \\approx 6{,}02 \\times 10^{10}$ noyaux de carbone 14',
                                         '$\\div\\, 12{,}0$ g/mol, puis $\\times\\, N_A$', '$\\times\\, 1{,}20 \\times 10^{-12}$'],
    'desintegrations-en-une-heure': ['$1{,}00$ g de carbone : $835$ par heure', 'échantillon de $10$ mg : environ $8$ par heure', '$0$', '$200$',
                                     '$400$', '$600$', '$800$', 'désintégrations en une heure',
                                     'noyaux de carbone 14 à compter dans $10$ mg : $6{,}02 \\times 10^{8}$'],
    'age-d-otzi-sur-la-courbe': ['$0$', '$5\\,000$', '$10\\,000$', '$15\\,000$', '$20\\,000$', '$0$', '$0{,}2$', '$0{,}4$', '$0{,}6$', '$0{,}8$',
                                 '$1{,}0$', '$t$ (ans)', '$N / N_0$', '$0{,}527$', '$t \\approx 5\\,300$ ans',
                                 'demi-vie : $N / N_0 = 0{,}5$ à $t_{1/2} = 5\\,700$ ans'],
    'frise-chronologique-d-otzi': ['$-3\\,000$', '$-2\\,000$', '$-1\\,000$', '$0$', '$1\\,000$', '$2\\,000$', 'années (négatives : avant J.-C.)',
                                   'mort d’Ötzi : vers $3\\,300$ av. J.-C.', 'découverte : $1991$', '$\\approx 5\\,270$ ans',
                                   '$t = \\dfrac{5\\,700}{\\ln 2} \\times \\ln \\dfrac{1}{0{,}527} \\approx 5{,}27 \\times 10^{3}$ ans'],
    'cesium-dans-le-sol-et-truffes': ['retombées de césium : essais atomiques,', 'puis Tchernobyl en 1986', 'cerf, chevreuil :',
                                      'plantes de surface', 'truffes du cerf : concentrent le césium', 'sanglier : déterre', 'les truffes',
                                      'descente', 'lente', 'schéma sans échelle'],
    'desintegration-du-cesium-137': ['${}^{137}_{55}\\mathrm{Cs}$', '${}^{137}_{56}\\mathrm{Ba}^{\\ast}$', 'état excité',
                                     '${}^{137}_{56}\\mathrm{Ba}$', 'état fondamental', '$\\beta^-$ : émission',
                                     'd’un électron ${}^{0}_{-1}\\mathrm{e}$', '$\\gamma$', 'énergie du noyau (sans échelle)', '$Z = 55$',
                                     '$Z = 56$'],
    'cesium-137-restant-depuis-1986': ['$0$', '$20$', '$40$', '$60$', '$80$', '$100$', 'années', 'césium 137 restant (\\%)', '$1986$', '$2006$',
                                       '$2026$', '$2046$', '$2066$', '$2086$', '$2106$', '$50$ \\% après $t_{1/2} = 30{,}1$ ans',
                                       '$39{,}8$ \\% en $2026$'],
    'activite-du-sanglier-jusqu-en-2086': ['$0$', '$600$', '$1\\,200$', '$1\\,800$', '$2\\,400$', 'années', '$A$ (Bq/kg)', '$2026$', '$2046$',
                                           '$2066$', '$2086$', '$2106$', 'limite de vente : $600$ Bq/kg', '$\\div\\, 2$', '$\\div\\, 2$',
                                           '$1\\,200$ Bq/kg', 'vers $2086$', '$2\\,t_{1/2} = 60{,}2$ ans',
                                           'si seule la décroissance radioactive comptait'],
    'masse-de-cesium-dans-un-kilogramme': ['$A = 2\\,400$ Bq dans $1$ kg de viande', '$N \\approx 3{,}29 \\times 10^{12}$ noyaux de césium 137',
                                           '$m \\approx 7{,}5 \\times 10^{-10}$ g',
                                           '$\\div\\, \\lambda$, avec $\\lambda \\approx 7{,}30 \\times 10^{-10}$ s$^{-1}$',
                                           '$\\div\\, N_A$, puis $\\times\\, M$, avec $M = 137$ g/mol'],
    'carte-exercices-decroissance-radioactive': ['Décroissance radioactive', 'Exercices corrigés · Terminale', 'Le détecteur de fumée à l’américium',
                                                 'La radioactivité d’une banane', 'L’âge d’Ötzi, l’homme des glaces',
                                                 'Type bac : des sangliers encore radioactifs'],
}

TEXTES = {
    'detecteur-de-fumee-a-ionisation': ['$+$', '$-$', 'particules $\\alpha$', 'source d’américium 241', '$+$', '$-$', '$+$', '$-$',
                                        'air ionisé entre les plaques', '$\\mathrm{A}$', 'pile', 'ampèremètre', 'schéma sans échelle'],
    'equation-de-l-americium-241': ['${}^{241}_{95}\\mathrm{Am}$', 'américium 241', '${}^{237}_{93}\\mathrm{Np}$', 'neptunium 237', '$+$',
                                    '${}^{4}_{2}\\mathrm{He}$', 'particule $\\alpha$', 'nombre de nucléons : $241 = 237 + 4$',
                                    'nombre de charge : $95 = 93 + 2$'],
    'activite-de-l-americium-sur-2000-ans': ['$0$', '$500$', '$1\\,000$', '$1\\,500$', '$2\\,000$', '$0$', '$10$', '$20$', '$30$', '$40$',
                                             '$t$ (ans)', '$A$ (kBq)', '$18{,}5$ kBq', '$t_{1/2}$', '$9{,}25$ kBq', '$2\\,t_{1/2}$',
                                             '$t_{1/2} = 432$ ans : $\\lambda = \\ln 2 / 432 \\approx 1{,}60 \\times 10^{-3}$ an$^{-1}$',
                                             'en secondes : $\\lambda \\approx 5{,}08 \\times 10^{-11}$ s$^{-1}$'],
    'activite-du-detecteur-apres-10-ans': ['source neuve : $37$ kBq', 'au bout de $10$ ans : $\\approx 36$ kBq', '$0$', '$10$', '$20$', '$30$',
                                           '$40$', 'activité (kBq)',
                                           '$\\mathrm{e}^{-\\lambda t} \\approx 0{,}984$ : baisse de $1{,}6$ \\% seulement'],
    'de-l-activite-a-la-masse-d-americium': ['$A_0 = 37$ kBq $= 3{,}7 \\times 10^{4}$ Bq', '$N \\approx 7{,}3 \\times 10^{14}$ noyaux',
                                             '$n \\approx 1{,}2 \\times 10^{-9}$ mol', '$m \\approx 2{,}9 \\times 10^{-7}$ g $= 0{,}29$ µg',
                                             '$\\div\\, \\lambda$, avec $\\lambda \\approx 5{,}08 \\times 10^{-11}$ s$^{-1}$', '$\\div\\, N_A$',
                                             '$\\times\\, M$, avec $M = 241$ g/mol'],
    'potassium-d-une-banane': ['banane : $120$ g', 'potassium : $0{,}42$ g', 'noyaux de potassium de la banane',
                               'potassium 39 : $93{,}3$ \\%, stable', 'potassium 41 : $6{,}7$ \\%, stable',
                               'potassium 40 : $0{,}0117$ \\%, radioactif,', 'trop peu pour être visible à cette échelle'],
    'potassium-40-dans-le-diagramme-n-z': ['$A = 40$', '${}^{40}_{18}\\mathrm{Ar}$', '${}^{39}_{19}\\mathrm{K}$', '${}^{40}_{19}\\mathrm{K}$',
                                           '${}^{41}_{19}\\mathrm{K}$', '${}^{40}_{20}\\mathrm{Ca}$', '$\\beta^-$', '$19$', '$20$', '$21$', '$22$',
                                           '$18$', '$19$', '$20$', '$N$ (neutrons)', '$Z$ (protons)', '$N$ : $21 \\to 20$', '$Z$ : $19 \\to 20$',
                                           'radioactif', 'stable'],
    'noyaux-de-potassium-40-d-une-banane': ['$m = 0{,}42$ g de potassium', '$n \\approx 1{,}07 \\times 10^{-2}$ mol',
                                            '$6{,}47 \\times 10^{21}$ noyaux de potassium',
                                            '$N \\approx 7{,}57 \\times 10^{17}$ noyaux de potassium 40', '$\\div\\, M$, avec $M = 39{,}1$ g/mol',
                                            '$\\times\\, N_A$', '$\\times\\, 1{,}17 \\times 10^{-4}$, car $0{,}0117$ \\% $= 1{,}17 \\times 10^{-4}$'],
    'activite-du-potassium-40-sur-5-milliards-d-annees': ['$0$', '$1$', '$2$', '$3$', '$4$', '$5$', '$0$', '$2$', '$4$', '$6$', '$8$', '$10$',
                                                          '$12$', '$14$', '$16$', '$t$ (milliards d’années)', '$A$ (Bq)',
                                                          'aujourd’hui : $A \\approx 13$ Bq', '$A$ divisée par $2$', '$t_{1/2} = 1{,}25$',
                                                          'milliard d’années',
                                                          'en $10$ jours : $\\lambda t \\approx 1{,}5 \\times 10^{-11}$, baisse invisible'],
    'corps-humain-et-bananes': ['une case : une banane, $A \\approx 13$ Bq', '$37$ cases', '$9$',
                                '$37 \\times 9 = 333$ bananes $\\approx \\dfrac{140}{0{,}42}$',
                                'corps d’un adulte : $A \\approx 4{,}4 \\times 10^{3}$ Bq'],
    'courbe-de-decroissance-du-carbone-14': ['$0$', '$5\\,000$', '$10\\,000$', '$15\\,000$', '$20\\,000$', '$0$', '$0{,}2$', '$0{,}4$', '$0{,}6$',
                                             '$0{,}8$', '$1{,}0$', '$t$ (ans)', '$N / N_0$', 'carbone 14'],
    'noyaux-de-carbone-14-d-un-gramme': ['$1{,}00$ g de carbone', '$5{,}02 \\times 10^{22}$ noyaux de carbone',
                                         '$N \\approx 6{,}02 \\times 10^{10}$ noyaux de carbone 14',
                                         '$\\div\\, 12{,}0$ g/mol, puis $\\times\\, N_A$', '$\\times\\, 1{,}20 \\times 10^{-12}$'],
    'desintegrations-en-une-heure': ['$1{,}00$ g de carbone : $835$ par heure', 'échantillon de $10$ mg : environ $8$ par heure', '$0$', '$200$',
                                     '$400$', '$600$', '$800$', 'désintégrations en une heure',
                                     'noyaux de carbone 14 à compter dans $10$ mg : $6{,}02 \\times 10^{8}$'],
    'age-d-otzi-sur-la-courbe': ['$0$', '$5\\,000$', '$10\\,000$', '$15\\,000$', '$20\\,000$', '$0$', '$0{,}2$', '$0{,}4$', '$0{,}6$', '$0{,}8$',
                                 '$1{,}0$', '$t$ (ans)', '$N / N_0$', '$0{,}527$', '$t \\approx 5\\,300$ ans',
                                 'demi-vie : $N / N_0 = 0{,}5$ à $t_{1/2} = 5\\,700$ ans'],
    'frise-chronologique-d-otzi': ['$-3\\,000$', '$-2\\,000$', '$-1\\,000$', '$0$', '$1\\,000$', '$2\\,000$', 'années (négatives : avant J.-C.)',
                                   'mort d’Ötzi : vers $3\\,300$ av. J.-C.', 'découverte : $1991$', '$\\approx 5\\,270$ ans',
                                   '$t = \\dfrac{5\\,700}{\\ln 2} \\times \\ln \\dfrac{1}{0{,}527} \\approx 5{,}27 \\times 10^{3}$ ans'],
    'cesium-dans-le-sol-et-truffes': ['retombées de césium : essais atomiques,', 'puis Tchernobyl en 1986', 'cerf, chevreuil :',
                                      'plantes de surface', 'truffes du cerf : concentrent le césium', 'sanglier : déterre', 'les truffes',
                                      'descente', 'lente', 'schéma sans échelle'],
    'desintegration-du-cesium-137': ['${}^{137}_{55}\\mathrm{Cs}$', '${}^{137}_{56}\\mathrm{Ba}^{\\ast}$', 'état excité',
                                     '${}^{137}_{56}\\mathrm{Ba}$', 'état fondamental', '$\\beta^-$ : émission',
                                     'd’un électron ${}^{0}_{-1}\\mathrm{e}$', '$\\gamma$', 'énergie du noyau (sans échelle)', '$Z = 55$',
                                     '$Z = 56$'],
    'cesium-137-restant-depuis-1986': ['$0$', '$20$', '$40$', '$60$', '$80$', '$100$', 'années', 'césium 137 restant (\\%)', '$1986$', '$2006$',
                                       '$2026$', '$2046$', '$2066$', '$2086$', '$2106$', '$50$ \\% après $t_{1/2} = 30{,}1$ ans',
                                       '$39{,}8$ \\% en $2026$'],
    'activite-du-sanglier-jusqu-en-2086': ['$0$', '$600$', '$1\\,200$', '$1\\,800$', '$2\\,400$', 'années', '$A$ (Bq/kg)', '$2026$', '$2046$',
                                           '$2066$', '$2086$', '$2106$', 'limite de vente : $600$ Bq/kg', '$\\div\\, 2$', '$\\div\\, 2$',
                                           '$1\\,200$ Bq/kg', 'vers $2086$', '$2\\,t_{1/2} = 60{,}2$ ans',
                                           'si seule la décroissance radioactive comptait'],
    'masse-de-cesium-dans-un-kilogramme': ['$A = 2\\,400$ Bq dans $1$ kg de viande', '$N \\approx 3{,}29 \\times 10^{12}$ noyaux de césium 137',
                                           '$m \\approx 7{,}5 \\times 10^{-10}$ g',
                                           '$\\div\\, \\lambda$, avec $\\lambda \\approx 7{,}30 \\times 10^{-10}$ s$^{-1}$',
                                           '$\\div\\, N_A$, puis $\\times\\, M$, avec $M = 137$ g/mol'],
    'carte-exercices-decroissance-radioactive': ['Décroissance radioactive', 'Exercices corrigés · Terminale', 'Le détecteur de fumée à l’américium',
                                                 'La radioactivité d’une banane', 'L’âge d’Ötzi, l’homme des glaces',
                                                 'Type bac : des sangliers encore radioactifs'],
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
for i, m_ in ((1, f"nombre de nucléons : ${P1[0]} = {FI1[0]} + {AL1[0]}$"), (1, f"nombre de charge : ${P1[1]} = {FI1[1]} + {AL1[1]}$"),
              (1, f"américium {P1[0]}"), (1, f"neptunium {FI1[0]}"), (1, f"${FIG.nuc(P1)}$"), (1, f"${FIG.nuc(FI1)}$"), (1, f"${FIG.nuc(AL1)}$"),
              (2, f"${fr(A01 / 2)}$ kBq"), (2, f"${fr(A01 / 4)}$ kBq"),
              (2, f"$t_{{1/2}} = {fr(T1)}$ ans : $\\lambda = \\ln 2 / {fr(T1)} \\approx {sci(L1A, 2)}$ an$^{{-1}}$"),
              (2, f"en secondes : $\\lambda \\approx {sci(L1S, 2)}$ s$^{{-1}}$"),
              (3, f"source neuve : ${fr(A01)}$ kBq"), (3, f"au bout de ${fr(D1)}$ ans : $\\approx {fr(A101, 0)}$ kBq"),
              (3, f"$\\mathrm{{e}}^{{-\\lambda t}} \\approx {fr(FAC1, 3)}$ : baisse de ${fr(100 * BAISSE1)}$ \\% seulement"),
              (4, f"$A_0 = {fr(A01)}$ kBq $= {sci(A01 * 1000, 1)}$ Bq"), (4, f"$N \\approx {sci(N1, 1)}$ noyaux"), (4, f"$n \\approx {sci(NM1, 1)}$ mol"),
              (4, f"$m \\approx {sci(M1G, 1)}$ g $= {fr(arr_sci(M1G, 1) * 10 ** 6)}$ µg"),
              (4, f"$\\div\\, \\lambda$, avec $\\lambda \\approx {sci(L1S, 2)}$ s$^{{-1}}$"), (4, f"$\\times\\, M$, avec $M = {fr(M1)}$ g/mol"),
              (5, f"banane : ${fr(B2)}$ g"), (5, f"potassium : ${fr(K2)}$ g"), (5, f"potassium 39 : ${fr(ISO2[39])}$ \\%, stable"),
              (5, f"potassium 41 : ${fr(ISO2[41])}$ \\%, stable"), (5, f"potassium {P2[0]} : ${fr(ISO2[40])}$ \\%, radioactif,"),
              (6, f"$N$ : ${P2[0] - P2[1]} \\to {F2[0] - F2[1]}$"), (6, f"$Z$ : ${P2[1]} \\to {F2[1]}$"), (6, f"$A = {P2[0]}$"),
              (7, f"$m = {fr(K2)}$ g de potassium"), (7, f"$n \\approx {sci(NMOL2, 2)}$ mol"), (7, f"${sci(NK2, 2)}$ noyaux de potassium"),
              (7, f"$N \\approx {sci(N2, 2)}$ noyaux de potassium {P2[0]}"), (7, f"$\\div\\, M$, avec $M = {fr(M2)}$ g/mol"),
              (7, f"$\\times\\, {sci(FR40, 2)}$, car ${fr(ISO2[40])}$ \\% $= {sci(FR40, 2)}$"),
              (8, f"aujourd’hui : $A \\approx {fr(A2, 0)}$ Bq"), (8, f"$t_{{1/2}} = {fr(T2 / 10 ** 9)}$"),
              (8, f"en ${fr(J2)}$ jours : $\\lambda t \\approx {sci(L2 * J2S, 1)}$, baisse invisible"),
              (9, f"une case : une banane, $A \\approx {fr(A2, 0)}$ Bq"), (9, f"${FIG.EX2_CASES[0]}$ cases"), (9, f"${FIG.EX2_CASES[1]}$"),
              (9, f"${FIG.EX2_CASES[0]} \\times {FIG.EX2_CASES[1]} = {fr(arr(R2, 0))}$ bananes $\\approx \\dfrac{{{fr(KC2)}}}{{{fr(K2)}}}$"),
              (9, f"corps d’un adulte : $A \\approx {sci(AC2, 1)}$ Bq"), (10, f"carbone {P3[0]}"),
              (11, f"${fr(MA3, 2)}$ g de carbone"), (11, f"${sci(NC3, 2)}$ noyaux de carbone"), (11, f"$N \\approx {sci(N3, 2)}$ noyaux de carbone {P3[0]}"),
              (11, f"$\\div\\, {fr(M3, 1)}$ g/mol, puis $\\times\\, N_A$"), (11, f"$\\times\\, {sci(R03, 2)}$"),
              (12, f"${fr(MA3, 2)}$ g de carbone : ${fr(H3, 0)}$ par heure"), (12, f"échantillon de ${fr(EC3)}$ mg : environ ${fr(arr(H3, 0) / FAC3, 0)}$ par heure"),
              (12, f"noyaux de carbone {P3[0]} à compter dans ${fr(EC3)}$ mg : ${sci(N3 / FAC3, 2)}$"),
              (13, f"${fr(RAP3, 3)}$"), (13, f"$t \\approx {fr(LECT3)}$ ans"), (13, f"demi-vie : $N / N_0 = 0{{,}}5$ à $t_{{1/2}} = {fr(T3)}$ ans"),
              (14, f"mort d’Ötzi : vers ${fr(arr(-MORT3, -2))}$ av. J.-C."), (14, f"découverte : ${DEC3}$"), (14, f"$\\approx {fr(AGE3R)}$ ans"),
              (14, f"$t = \\dfrac{{{fr(T3)}}}{{\\ln 2}} \\times \\ln \\dfrac{{1}}{{{fr(RAP3, 3)}}} \\approx {sci(AGE3, 2)}$ ans"),
              (15, f"puis Tchernobyl en {ACC4}"),
              (16, f"${FIG.nuc(P4)}$"), (16, f"${FIG.nuc(F4, True)}$"), (16, f"${FIG.nuc(F4)}$"), (16, f"d’un électron ${FIG.nuc(E2)}$"),
              (16, f"$Z = {P4[1]}$"), (16, f"$Z = {F4[1]}$"),
              (17, f"$50$ \\% après $t_{{1/2}} = {fr(T4)}$ ans"), (17, f"${fr(RESTE4 * 100, 1)}$ \\% en ${AN4}$"), (17, f"césium {P4[0]} restant (\\%)"),
              (18, f"limite de vente : ${fr(LIM4)}$ Bq/kg"), (18, f"${fr(MES4 / 2)}$ Bq/kg"), (18, f"vers ${ANNEE4}$"), (18, f"${NDV4}\\,t_{{1/2}} = {fr(DUR4)}$ ans"),
              (19, f"$A = {fr(MES4)}$ Bq dans $1$ kg de viande"), (19, f"$N \\approx {sci(N4, 2)}$ noyaux de césium {P4[0]}"), (19, f"$m \\approx {sci(M4G, 1)}$ g"),
              (19, f"$\\div\\, \\lambda$, avec $\\lambda \\approx {sci(L4S, 2)}$ s$^{{-1}}$"), (19, f"$\\div\\, N_A$, puis $\\times\\, M$, avec $M = {fr(M4)}$ g/mol")):
    dans_texte(i, m_)
ok(T_.get(NOM[18], []).count("$\\div\\, 2$") == NDV4 and NDV4 == 2, "sanglier : deux divisions par deux")
# les images des énoncés ne donnent pas les réponses
REPONSES = {
    NOM[0]: ["Np", "237", "neptunium", "36", "1,60", "1{,}60", "5,08", "5{,}08", "7,3", "7{,}3", "0,29", "0{,}29", "2,9", "2{,}9", "623", "0,984", "0{,}984",
             "1,6", "1{,}6", "18,5", "18{,}5", "t_{1/2}", "demi"],
    NOM[5]: ["Ca", "calcium", "Ar", "argon", "7,57", "7{,}57", "7,6", "7{,}6", "13", "13,3", "13{,}3", "4,4", "4{,}4", "333", "1,76", "1{,}76", "1,07",
             "1{,}07", "6,47", "6{,}47", "1,17", "1{,}17"],
    NOM[10]: ["0,527", "0{,}527", "5 300", "5\\,300", "5,27", "5{,}27", "6,02", "6{,}02", "0,232", "0{,}232", "835", "3,85", "3{,}85", "demi", "5 700",
              "5\\,700", "0,5", "0{,}5", "Ötzi"],
    NOM[15]: ["2086", "60,2", "60{,}2", "39,8", "39{,}8", "0,398", "0{,}398", "2,30", "2{,}30", "Ba", "baryum", "3,29", "3{,}29", "7,5", "7{,}5", "2026", "600",
              "2 400", "2\\,400", "demi"],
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


def annees(c_, quoi, debut_, fin_, pas, x_de):
    """Années écrites sous l'axe des temps (repère sans graduation numérique)."""
    for a_ in range(debut_, fin_ + 1, pas):
        ok(any(n_[3] == f"${a_}$" and "anchor=north," in n_[0] and proche(n_[1], x_de(a_ - debut_)) and proche(n_[2], -0.2) for n_ in noeuds(c_)),
           f"{quoi} : année {a_} sous l’axe")


def pointilles(c_, coul):
    return [s_ for s_ in segments(c_) if s_[0] == f"{coul}, line width=0.6pt, dash pattern=on 2.5pt off 2pt"]


R3 = lambda *v: tuple(round(float(x_), 3) for x_ in v)                     # noqa: E731


def memes(a, b, tol=0.0011):
    """Mêmes listes de points ou de segments, au millième près (coordonnées arrondies par figures.py)."""
    a, b = sorted(a), sorted(b)
    return len(a) == len(b) and all(len(p_) == len(q_) and all(proche(x, y, tol) for x, y in zip(p_, q_)) for p_, q_ in zip(a, b))


def lecture(c_, coul, pts, quoi, vertical=True):
    """Pointillés de lecture : de l'axe des ordonnées jusqu'au point lu, puis (si vertical) du point jusqu'à l'axe des abscisses."""
    attendu = [R3(0, y, x, y) for x, y in pts] + ([R3(x, y, x, 0) for x, y in pts] if vertical else [])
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


# --- Ex1, énoncé : chambre d'ionisation
c_ = CODE[0]
pl = sorted([r_ for r_ in rectangles(c_) if r_[0] == "cPlaque, line width=0.7pt, fill=cPlaque!45"], key=lambda r_: r_[2])
ok(len(pl) == 2 and proche(pl[0][1], pl[1][1]) and proche(pl[0][3], pl[1][3]) and pl[0][4] < pl[1][2], "énoncé Ex1 : deux plaques face à face")
if len(pl) == 2:
    BAS, HAUT = pl[0], pl[1]
    signes = {n_[3]: n_[2] for n_ in noeuds(c_) if n_[3] in ("$+$", "$-$") and "anchor=east" in n_[0]}
    ok(set(signes) == {"$+$", "$-$"} and HAUT[2] <= signes["$+$"] <= HAUT[4] and BAS[2] <= signes["$-$"] <= BAS[4], "énoncé Ex1 : plaque du haut +, du bas −")
    src = [r_ for r_ in rectangles(c_) if r_[0] == "cAmericium, line width=0.7pt, fill=cAmericium!70"]
    ok(len(src) == 1 and proche(src[0][2], BAS[4]) and BAS[1] < src[0][1] < src[0][3] < BAS[3], "énoncé Ex1 : source posée sur la plaque du bas")
    alpha = fleches(c_, "cAlpha")
    ok(len(alpha) == 3 and all(src and proche(s_[1], (src[0][1] + src[0][3]) / 2) and proche(s_[2], src[0][4] + 0.04) and BAS[4] < s_[4] < HAUT[2]
                               for s_ in alpha), "énoncé Ex1 : particules α émises par la source, entre les plaques")
    for coul, sens in (("cIonPlus", -1), ("cIonMoins", 1)):
        ions = [(x, y) for o, x, y, r in cercles(c_) if o == f"{coul}, line width=0.7pt, fill={coul}!15"]
        fl_ = fleches(c_, coul)
        ok(len(ions) == 2 and len(fl_) == 2 and all(BAS[4] < y < HAUT[2] for _, y in ions), f"énoncé Ex1 : deux ions {coul} entre les plaques")
        ok(all(any(proche(s_[1], x) and proche(s_[3], x) and (s_[4] - s_[2]) * sens > 0 and BAS[4] < s_[4] < HAUT[2] for s_ in fl_) for x, _ in ions),
           f"énoncé Ex1 : chaque ion {coul} va vers la plaque de signe opposé")
    fils = [s_ for s_ in segments(c_) if s_[0] == "otInk, line width=0.9pt"]
    longue = [s_ for s_ in fils if proche(s_[2], s_[4]) and proche(s_[3] - s_[1], 0.56)]
    courte = [s_ for s_ in segments(c_) if s_[0] == "otInk, line width=2.2pt"]
    ok(len(longue) == 1 and len(courte) == 1 and proche(courte[0][3] - courte[0][1], 0.28) and longue[0][2] > courte[0][2], "énoncé Ex1 : pile (trait long au-dessus)")
    if len(longue) == 1 and len(courte) == 1:
        xf = (longue[0][1] + longue[0][3]) / 2
        ok(any(proche(s_[1], xf) and proche(s_[3], xf) and proche(s_[2], (HAUT[2] + HAUT[4]) / 2) and proche(s_[4], longue[0][2]) for s_ in fils)
           and any(proche(s_[1], HAUT[3]) and proche(s_[3], xf) and proche(s_[2], (HAUT[2] + HAUT[4]) / 2) for s_ in fils),
           "énoncé Ex1 : borne + (trait long) reliée à la plaque du haut, marquée +")
        amp = [(x, y, r) for o, x, y, r in cercles(c_) if o == "otInk, line width=0.9pt, fill=white"]
        ok(len(amp) == 1 and proche(amp[0][0], xf) and any(proche(s_[2], courte[0][2]) and proche(s_[4], amp[0][1] + amp[0][2]) for s_ in fils)
           and any(proche(s_[2], amp[0][1] - amp[0][2]) and proche(s_[4], (BAS[2] + BAS[4]) / 2) for s_ in fils)
           and any(proche(s_[2], (BAS[2] + BAS[4]) / 2) and proche(s_[4], (BAS[2] + BAS[4]) / 2) and proche(s_[3], BAS[3]) for s_ in fils),
           "énoncé Ex1 : ampèremètre en série entre la pile et la plaque du bas")
# --- Ex1 Q1 : trois noyaux, du plus lourd au plus léger, flèche du noyau père vers le noyau fils
c_ = CODE[1]
ronds = {o.split(",")[0]: (x, y, r) for o, x, y, r in cercles(c_)}
ok(set(ronds) == {"cAmericium", "cNeptunium", "cAlpha"}, "Ex1 Q1 : trois noyaux")
if set(ronds) == {"cAmericium", "cNeptunium", "cAlpha"}:
    am, np_, he = ronds["cAmericium"], ronds["cNeptunium"], ronds["cAlpha"]
    ok(am[2] > np_[2] > he[2] and am[0] < np_[0] < he[0] and proche(am[1], np_[1]) and proche(np_[1], he[1]), "Ex1 Q1 : tailles dans l’ordre des masses")
    for (x, y, r), noyau in ((am, P1), (np_, FI1), (he, AL1)):
        n_ = noeud(c_, f"${FIG.nuc(noyau)}$")
        ok(proche(n_[1], x) and proche(n_[2], y), f"Ex1 Q1 : symbole {noyau[2]} au centre de son cercle")
    fl_ = [s_ for s_ in segments(c_) if s_[0].startswith("otInk, line width=1.1pt, -{Stealth")]
    ok(len(fl_) == 1 and fl_[0][1] > am[0] + am[2] and fl_[0][3] < np_[0] - np_[2] and fl_[0][3] > fl_[0][1] and proche(fl_[0][2], am[1]),
       "Ex1 Q1 : flèche de l’américium vers le neptunium")
    plus = noeud(c_, "$+$")
    ok(np_[0] + np_[2] < plus[1] < he[0] - he[2], "Ex1 Q1 : « + » entre le neptunium et l’hélium")
# --- Ex1 Q2 : activité (7 cm pour 2 000 ans, 3,6 cm pour 40 kBq)
X2_, Y2_ = (lambda d_: float(d_) * 7.0 / 2000), (lambda a_: float(a_) * 3.6 / 40)
fA1 = lambda d_: A01 * puiss(2, -F(d_) / T1)                               # noqa: E731
c_ = CODE[2]
cs = courbes(c_, "cAmericium")
suit(cs[0] if len(cs) == 1 else [], X2_, lambda d_: Y2_(fA1(d_)), [20 * i for i in range(101)], "Ex1 Q2, courbe de l’américium")
PTS2 = [(X2_(n * T1), Y2_(A01 / 2 ** n)) for n in (1, 2)]
ok(memes(points_(c_, "otGreenDark"), PTS2), "Ex1 Q2 : points (t½ ; A₀/2) et (2 t½ ; A₀/4)")
lecture(c_, "otGreenDark", PTS2, "Ex1 Q2 : pointillés de lecture")
for n, tx in ((1, "$t_{1/2}$"), (2, "$2\\,t_{1/2}$")):
    n_ = noeud(c_, tx)
    ok(proche(n_[1], X2_(n * T1) + 0.08) and "anchor=south west" in n_[0], f"Ex1 Q2 : {tx} au pied de son pointillé")
axe(c_, "Ex1 Q2", range(0, 2001, 500), X2_, range(0, 41, 10), Y2_)
grille(c_, 21, 9, "Ex1 Q2")
# --- Ex1 Q3 : barres à la même échelle (0,15 cm par kBq)
c_ = CODE[3]
for coul, v in (("cAmericium", A01), ("cNeptunium", A01 * FAC1)):
    b_ = pleins(c_, f"{coul}!30")
    ok(len(b_) == 1 and proche(b_[0][1], 0) and proche(b_[0][3], float(v) * 0.15) and proche(b_[0][4] - b_[0][2], 0.42), f"Ex1 Q3 : barre {coul}")
graduations(c_, "Ex1 Q3", [(v, f"${v}$") for v in range(0, 41, 10)], lambda v: v * 0.15)
# --- Ex1 Q4 : calcul en chaîne
chaine_ok(CODE[4], "cAmericium", 4, "Ex1 Q4")
# --- Ex2, énoncé : barre des isotopes (6,0 cm pour 100 %)
c_ = CODE[5]
b39, b41 = pleins(c_, "cPotassiumStable!70"), pleins(c_, "cPotassiumStable!25")
ok(len(b39) == 1 and len(b41) == 1 and proche(b39[0][1], 0) and proche(b39[0][3] - b39[0][1], 6.0 * float(ISO2[39]) / 100)
   and proche(b41[0][1], b39[0][3]) and proche(b41[0][3] - b41[0][1], 6.0 * float(ISO2[41]) / 100, 0.004), "énoncé Ex2 : barre des isotopes à l’échelle")
ok(6.0 * float(ISO2[40]) / 100 < 0.01, "énoncé Ex2 : le potassium 40 est invisible à cette échelle")
fl_ = fleches(c_, "cPotassium")
ok(len(fl_) == 1 and b41 and abs(fl_[0][3] - b41[0][3]) <= 0.1 and 0 < b41[0][2] - fl_[0][4] <= 0.1 and fl_[0][4] > fl_[0][2],
   "énoncé Ex2 : flèche vers le bout droit de la barre (potassium 40)")
# --- Ex2 Q1 : diagramme (N, Z)
c_ = CODE[6]
CASE_ = 1.05
col_n = {int(n_[3].strip("$")): n_[1] for n_ in noeuds(c_) if re.fullmatch(r"\$\d+\$", n_[3]) and "anchor=north," in n_[0] and proche(n_[2], -0.08)}
lig_z = {int(n_[3].strip("$")): n_[2] for n_ in noeuds(c_) if re.fullmatch(r"\$\d+\$", n_[3]) and "anchor=east," in n_[0] and proche(n_[1], -0.08)}
ok(sorted(col_n) == [19, 20, 21, 22] and sorted(lig_z) == [18, 19, 20], "Ex2 Q1 : axes N de 19 à 22, Z de 18 à 20")
ok(all(proche(x, (n - 19) * CASE_ + CASE_ / 2) for n, x in col_n.items()) and all(proche(y, (z - 18) * CASE_ + CASE_ / 2) for z, y in lig_z.items()),
   "Ex2 Q1 : graduations au milieu des cases")
quad = [s_ for s_ in segments(c_) if s_[0] == "otRule, line width=0.5pt"]
ok(sorted(round(s_[1], 3) for s_ in quad if proche(s_[1], s_[3])) == [round(i * CASE_, 3) for i in range(5)]
   and sorted(round(s_[2], 3) for s_ in quad if proche(s_[2], s_[4])) == [round(j * CASE_, 3) for j in range(4)], "Ex2 Q1 : quadrillage des cases")
cases_ = [r_ for r_ in rectangles(c_) if r_[0].endswith("fill=none") or r_[0].endswith("fill opacity=0.22")]
lus_ = {}
for o, x1, y1, x2, y2 in cases_:
    cx, cy = (x1 + x2) / 2, (y1 + y2) / 2
    n, z = 19 + int(cx // CASE_), 18 + int(cy // CASE_)
    ok(proche(x2 - x1, CASE_ - 0.1) and proche(y2 - y1, CASE_ - 0.1) and proche(cx, (n - 19) * CASE_ + CASE_ / 2) and proche(cy, (z - 18) * CASE_ + CASE_ / 2),
       f"Ex2 Q1 : case ({n}, {z}) bien placée")
    lab = [n_[3] for n_ in noeuds(c_) if proche(n_[1], cx) and proche(n_[2], cy)]
    m_ = re.fullmatch(r"\$\{\}\^\{(\d+)\}_\{(\d+)\}\\mathrm\{(\w+)\}\$", lab[0]) if len(lab) == 1 else None
    ok(m_ is not None and int(m_.group(1)) == n + z and int(m_.group(2)) == z and Z_REEL.get(m_.group(3)) == z, f"Ex2 Q1 : case ({n}, {z}) : A = N + Z et symbole")
    if m_:
        lus_[(int(m_.group(1)), z)] = o.endswith("fill opacity=0.22")
# réalité : argon 40, potassium 39 et 41, calcium 40 stables ; potassium 40 radioactif
ok(lus_ == {(40, 18): False, (39, 19): False, (40, 19): True, (41, 19): False, (40, 20): False}, "Ex2 Q1 : noyaux du diagramme, seul le potassium 40 radioactif")
bande = re.findall(r"\\fill\[otRule!70\] (.*) -- cycle;", c_)
coins_ = [(float(a_), float(b_)) for a_, b_ in re.findall(PT, bande[0])] if len(bande) == 1 else []


def dedans(p_, poly):
    """Point dans un polygone convexe (sommets dans l'ordre)."""
    s_ = [(poly[(i_ + 1) % len(poly)][0] - poly[i_][0]) * (p_[1] - poly[i_][1]) - (poly[(i_ + 1) % len(poly)][1] - poly[i_][1]) * (p_[0] - poly[i_][0])
          for i_ in range(len(poly))]
    return all(v > 0 for v in s_) or all(v < 0 for v in s_)


centre = lambda n, z: ((n - 19) * CASE_ + CASE_ / 2, (z - 18) * CASE_ + CASE_ / 2)       # noqa: E731
ok(len(coins_) == 4 and all(dedans(centre(a_ - z, z), coins_) for a_, z in lus_ if a_ == 40)
   and not any(dedans(centre(a_ - z, z), coins_) for a_, z in lus_ if a_ != 40), "Ex2 Q1 : bande A = 40 sous les seuls noyaux de 40 nucléons")
fl_ = [s_ for s_ in fleches(c_, "cPotassium") if "line width=1.4pt" in s_[0]]
p_, f_ = centre(P2[0] - P2[1], P2[1]), centre(F2[0] - F2[1], F2[1])
ok(len(fl_) == 1 and abs(fl_[0][1] - p_[0]) < CASE_ / 2 and abs(fl_[0][2] - p_[1]) < CASE_ / 2 and abs(fl_[0][3] - f_[0]) < CASE_ / 2
   and abs(fl_[0][4] - f_[1]) < CASE_ / 2 and fl_[0][3] < fl_[0][1] and fl_[0][4] > fl_[0][2] and proche(fl_[0][1] - fl_[0][3], fl_[0][4] - fl_[0][2]),
   "Ex2 Q1 : flèche β⁻ en diagonale, du potassium 40 au calcium 40 (un neutron de moins, un proton de plus)")
beta_ = noeud(c_, "$\\beta^-$")
ok((19 + int(beta_[1] // CASE_), 18 + int(beta_[2] // CASE_)) not in {(a_ - z, z) for a_, z in lus_}, "Ex2 Q1 : « β⁻ » dans une case vide")
# --- Ex2 Q2 : calcul en chaîne
chaine_ok(CODE[7], "cPotassium", 4, "Ex2 Q2")
# --- Ex2 Q3 : activité sur 5 milliards d'années (1,3 cm par milliard d'années, 3,5 cm pour 16 Bq)
X8_, Y8_ = (lambda d_: float(d_) * 6.5 / 5), (lambda a_: float(a_) * 3.5 / 16)
T2G = T2 / 10 ** 9
c_ = CODE[8]
cs = courbes(c_, "cPotassium")
suit(cs[0] if len(cs) == 1 else [], X8_, lambda d_: Y8_(A2 * puiss(2, -F(d_) / T2G)), [F(i, 20) for i in range(101)], "Ex2 Q3, courbe du potassium 40")
ok(memes(points_(c_, "cPotassium"), [(0, Y8_(A2))]) and memes(points_(c_, "otGreenDark"), [(X8_(T2G), Y8_(A2 / 2))]), "Ex2 Q3 : activité actuelle et demi-vie")
lecture(c_, "otGreenDark", [(X8_(T2G), Y8_(A2 / 2))], "Ex2 Q3 : pointillés de la demi-vie")
axe(c_, "Ex2 Q3", range(0, 6), X8_, range(0, 17, 2), Y8_)
grille(c_, 21, 17, "Ex2 Q3")
# --- Ex2 Q4 : 37 × 9 = 333 cases, une par banane
c_ = CODE[9]
NX9, NY9 = FIG.EX2_CASES
PAS9 = 0.16 + 0.03
une, autres = pleins(c_, "cPotassium"), pleins(c_, "cBananeBord!75")
ok(len(une) == 1 and len(autres) == NX9 * NY9 - 1 == arr(R2, 0) - 1, "Ex2 Q4 : 333 cases dont une en couleur")
coins9 = sorted(R3(r_[1], r_[2]) for r_ in une + autres)
ok(memes(coins9, [(i * PAS9, j * PAS9) for i in range(NX9) for j in range(NY9)]) and all(proche(r_[3] - r_[1], 0.16) and proche(r_[4] - r_[2], 0.16) for r_ in une + autres),
   "Ex2 Q4 : grille régulière de 37 colonnes et 9 lignes")
ok(une and proche(une[0][1], 0) and proche(une[0][2], (NY9 - 1) * PAS9), "Ex2 Q4 : la banane en couleur en haut à gauche")
cot9 = sorted(cotes(c_), key=lambda s_: s_[2])
ok(len(cot9) == 2 and proche(cot9[0][1], 0) and proche(cot9[0][3], NX9 * PAS9 - 0.03) and proche(cot9[1][2], 0) and proche(cot9[1][4], NY9 * PAS9 - 0.03),
   "Ex2 Q4 : cotes de 37 cases et de 9 cases")
# --- Ex3 : courbe du carbone 14 (7 cm pour 20 000 ans, 3,5 cm pour N/N₀ = 1)
X10_, Y10_ = (lambda d_: float(d_) * 7.0 / 20000), (lambda r_: float(r_) * 3.5)
f14 = lambda d_: puiss(2, -F(d_) / T3)                                     # noqa: E731
for i in (10, 13):
    c_ = CODE[i]
    cs = courbes(c_, "cCarbone")
    suit(cs[0] if len(cs) == 1 else [], X10_, lambda d_: Y10_(f14(d_)), [125 * j for j in range(161)], f"{NOM[i]} : courbe du carbone 14")
    axe(c_, NOM[i], range(0, 20001, 5000), X10_, [F(j, 5) for j in range(6)], Y10_, yd=1)
    grille(c_, 41, 21, NOM[i])
# --- Ex3 Q1 : calcul en chaîne
chaine_ok(CODE[11], "cCarbone", 3, "Ex3 Q1")
# --- Ex3 Q2 : barres à la même échelle (0,007 cm par désintégration)
c_ = CODE[12]
for coul, v in (("cCarbone", FIG.EX3_HEURE), ("cOtzi", FIG.EX3_HEURE_ECH)):
    b_ = pleins(c_, f"{coul}!30")
    ok(len(b_) == 1 and proche(b_[0][1], 0) and proche(b_[0][3], float(v) * 0.007) and proche(b_[0][4] - b_[0][2], 0.42), f"Ex3 Q2 : barre {coul}")
graduations(c_, "Ex3 Q2", [(v, f"${v}$") for v in range(0, 801, 200)], lambda v: v * 0.007)
# --- Ex3 Q3 : lecture de l'âge (le point lu est sur la courbe), demi-vie marquée
c_ = CODE[13]
P13 = (X10_(AGE3X), Y10_(RAP3))
ok(abs(f14(AGE3X) - RAP3) < F(1, 10 ** 30), "Ex3 Q3 : le point lu est sur la courbe")
ok(memes(points_(c_, "otGreenDark"), [P13]) and memes(points_(c_, "otMuted"), [(X10_(T3), Y10_(F(1, 2)))]), "Ex3 Q3 : point lu et point de la demi-vie")
lecture(c_, "otGreenDark", [P13], "Ex3 Q3 : pointillés de lecture")
n_ = noeud(c_, f"$t \\approx {fr(LECT3)}$ ans")
ok(n_[1] < P13[0] and "anchor=south east" in n_[0], "Ex3 Q3 : âge écrit au pied du pointillé")
# --- Ex3 Q4 : frise (1 cm pour 1 000 ans, origine en −3 500)
c_ = CODE[14]
FX = lambda a_: (a_ + 3500) / 1000                                         # noqa: E731
graduations(c_, "Ex3 Q4", [(a_, f"${fr(a_)}$") for a_ in range(-3000, 2001, 1000)], FX)
mort_ = [s_ for s_ in segments(c_) if s_[0] == "cOtzi, line width=0.9pt"]
dec_ = [s_ for s_ in segments(c_) if s_[0] == "cCarbone, line width=0.9pt"]
ok(len(mort_) == 1 and proche(mort_[0][1], FX(MORT3)) and proche(mort_[0][2], 0) and len(dec_) == 1 and proche(dec_[0][1], FX(DEC3)) and proche(dec_[0][2], 0),
   "Ex3 Q4 : mort et découverte à leur date")
cot14 = cotes(c_)
ok(len(cot14) == 1 and proche(cot14[0][1], FX(MORT3)) and proche(cot14[0][3], FX(DEC3)) and DEC3 - MORT3 == AGE3R, "Ex3 Q4 : cote de 5 270 ans")
# --- Ex4, énoncé : coupe du sol
c_ = CODE[15]
sol_, lit_ = pleins(c_, "cSol!55"), pleins(c_, "cLitiere!70")
ok(len(sol_) == 1 and len(lit_) == 1 and proche(sol_[0][2], 0) and proche(lit_[0][2], sol_[0][4]), "énoncé Ex4 : litière posée sur le sol")
if len(sol_) == 1 and len(lit_) == 1:
    LIT, SURF, LARG = sol_[0][4], lit_[0][4], sol_[0][3]
    ret = [s_ for s_ in segments(c_) if s_[0].startswith("cCesium, line width=0.7pt, dash pattern")]
    ok(len(ret) == 3 and all(proche(s_[1], s_[3]) and s_[4] < s_[2] and SURF < s_[4] < SURF + 0.2 for s_ in ret), "énoncé Ex4 : retombées vers le sol")
    cs_ = [(x, y) for o, x, y, r in cercles(c_) if o == "cCesium" and proche(r, 0.05)]
    ok(all(0 < x < LARG and 0 < y < SURF for x, y in cs_), "énoncé Ex4 : césium dans le sol")
    hauts, milieu, bas_ = (sum(y >= LIT for _, y in cs_), sum(LIT - 0.4 <= y < LIT for _, y in cs_), sum(y < LIT - 0.4 for _, y in cs_))
    ok(hauts > milieu > bas_ > 0, f"énoncé Ex4 : le césium, surtout en surface, descend lentement ({hauts}, {milieu}, {bas_})")
    tr_ = [(x, y, r) for o, x, y, r in cercles(c_) if o == "cTruffe, line width=0.7pt, fill=cTruffe!70"]
    ok(len(tr_) >= 3 and all(r < y and y + r < LIT - 0.6 for x, y, r in tr_), "énoncé Ex4 : truffes sous la surface du sol")
    ok(all(any(math.hypot(x2 - x, y2 - y) < r for x2, y2, r2 in [(x_, y_, r_) for o, x_, y_, r_ in cercles(c_) if o == "cCesium" and proche(r_, 0.045)])
           for x, y, r in tr_), "énoncé Ex4 : chaque truffe concentre du césium")
    ok(any(min(math.hypot(x - x2, y - y2) for x2, y2, _ in tr_) < 0.6 for x, y in cs_), "énoncé Ex4 : le césium atteint la zone des truffes")
    bu_ = re.findall(r"\\fill\[cHerbe!80\] \((-?\d+\.\d+),(-?\d+\.\d+)\) arc", c_)
    ok(len(bu_) == 2 and all(proche(float(y), SURF) for _, y in bu_), "énoncé Ex4 : plantes sur la surface")
    sg_ = fleches(c_, "cTruffe")
    ok(len(sg_) == 1 and sg_[0][2] > SURF and sg_[0][4] < sg_[0][2] and min(math.hypot(sg_[0][3] - x, sg_[0][4] - y) for x, y, _ in tr_) < 0.25,
       "énoncé Ex4 : le sanglier va chercher une truffe")
    de_ = [s_ for s_ in fleches(c_, "cCesium") if "line width=1.0pt" in s_[0]]
    ok(len(de_) == 1 and proche(de_[0][1], de_[0][3]) and LIT - 0.4 < de_[0][2] < LIT and de_[0][4] < de_[0][2]
       and min(y for _, y, _ in tr_) - 0.15 <= de_[0][4] <= max(y for _, y, _ in tr_) + 0.15, "énoncé Ex4 : descente du césium jusqu’aux truffes")
# --- Ex4 Q1 : schéma de désintégration (niveaux d'énergie)
c_ = CODE[16]
nc_ = [s_ for s_ in segments(c_) if s_[0] == "cCesium, line width=2.0pt"]
nb_ = sorted([s_ for s_ in segments(c_) if s_[0] == "cBaryum, line width=2.0pt"], key=lambda s_: -s_[2])
ok(len(nc_) == 1 and len(nb_) == 2 and all(proche(s_[2], s_[4]) for s_ in nc_ + nb_) and nc_[0][2] > nb_[0][2] > nb_[1][2] and nc_[0][3] < nb_[0][1]
   and proche(nb_[0][1], nb_[1][1]) and proche(nb_[0][3], nb_[1][3]), "Ex4 Q1 : niveaux Cs > Ba* > Ba, le baryum (Z + 1) à droite")
if len(nc_) == 1 and len(nb_) == 2:
    CS_, BAE, BA_ = nc_[0], nb_[0], nb_[1]
    be_ = [s_ for s_ in fleches(c_, "cCesium") if "line width=1.3pt" in s_[0]]
    ok(len(be_) == 1 and CS_[1] < be_[0][1] < CS_[3] and proche(be_[0][2], CS_[2] - 0.08) and BAE[1] < be_[0][3] < BAE[3] and proche(be_[0][4], BAE[2] + 0.08),
       "Ex4 Q1 : flèche β⁻ du césium au baryum excité")
    ga_ = [s_ for s_ in segments(c_) if s_[0].startswith("cGamma,") and "snake" in s_[0]]
    ok(len(ga_) == 1 and proche(ga_[0][1], ga_[0][3]) and BAE[1] < ga_[0][1] < BAE[3] and proche(ga_[0][2], BAE[2] - 0.08) and proche(ga_[0][4], BA_[2] + 0.08),
       "Ex4 Q1 : rayonnement γ (flèche ondulée) du baryum excité au baryum")
    for tx, (x, y), anc in ((f"${FIG.nuc(P4)}$", ((CS_[1] + CS_[3]) / 2, CS_[2] + 0.12), "south"), (f"${FIG.nuc(F4, True)}$", (BAE[3] + 0.1, BAE[2]), "west"),
                            (f"${FIG.nuc(F4)}$", (BA_[3] + 0.1, BA_[2]), "west"), (f"$Z = {P4[1]}$", ((CS_[1] + CS_[3]) / 2, -0.1), "north"),
                            (f"$Z = {F4[1]}$", ((BA_[1] + BA_[3]) / 2, -0.1), "north")):
        n_ = noeud(c_, tx)
        ok(proche(n_[1], x) and proche(n_[2], y) and f"anchor={anc}," in n_[0], f"Ex4 Q1 : « {tx} » à sa place")
# --- Ex4 Q2 : césium restant (0,055 cm par an, 0,03 cm par %)
X17_, Y17_ = (lambda d_: float(d_) * 6.6 / 120), (lambda p_: float(p_) * 3.0 / 100)
c_ = CODE[17]
cs = courbes(c_, "cCesium")
suit(cs[0] if len(cs) == 1 else [], X17_, lambda d_: Y17_(100 * puiss(2, -F(d_) / T4)), list(range(121)), "Ex4 Q2 : courbe du césium 137")
ok(memes(points_(c_, "otGreenDark"), [(X17_(T4), Y17_(50))]) and memes(points_(c_, "cCesium"), [(X17_(DT4), Y17_(100 * RESTE4))]), "Ex4 Q2 : demi-vie et 2026")
lecture(c_, "otGreenDark", [(X17_(T4), Y17_(50))], "Ex4 Q2 : pointillé de la demi-vie", vertical=False)
lecture(c_, "cCesium", [(X17_(DT4), Y17_(100 * RESTE4))], "Ex4 Q2 : pointillés de 2026")
axe(c_, "Ex4 Q2", [], X17_, range(0, 101, 20), Y17_)
annees(c_, "Ex4 Q2", ACC4, ACC4 + 120, 20, X17_)
grille(c_, 25, 11, "Ex4 Q2")
# --- Ex4 Q3 : activité du sanglier (0,08 cm par an, 3 cm pour 2 400 Bq/kg), limite de vente
X18_, Y18_ = (lambda d_: float(d_) * 6.4 / 80), (lambda a_: float(a_) * 3.0 / 2400)
c_ = CODE[18]
cs = courbes(c_, "cCesium")
suit(cs[0] if len(cs) == 1 else [], X18_, lambda d_: Y18_(MES4 * puiss(2, -F(d_) / T4)), list(range(81)), "Ex4 Q3 : courbe de l’activité")
li_ = [s_ for s_ in segments(c_) if s_[0] == "cLimite, line width=1.1pt"]
ok(len(li_) == 1 and proche(li_[0][2], Y18_(LIM4)) and proche(li_[0][4], Y18_(LIM4)) and proche(li_[0][1], 0) and proche(li_[0][3], 6.4), "Ex4 Q3 : ligne de la limite")
ok(memes(points_(c_, "cCesium"), [(0, Y18_(MES4))]) and memes(points_(c_, "otGreenDark"), [(X18_(n * T4), Y18_(MES4 / 2 ** n)) for n in (1, 2)])
   and MES4 / 2 ** NDV4 == LIM4, "Ex4 Q3 : 2 400, 1 200 puis 600 Bq/kg sur la limite")
ok(memes([(s_[1], s_[2], s_[3], s_[4]) for s_ in pointilles(c_, "otGreenDark")], [(X18_(DUR4), Y18_(LIM4), X18_(DUR4), 0)]), "Ex4 Q3 : pointillé vers 2086")
cot18 = cotes(c_)
ok(len(cot18) == 1 and proche(cot18[0][1], 0) and proche(cot18[0][3], X18_(DUR4)), "Ex4 Q3 : cote de deux demi-vies")
axe(c_, "Ex4 Q3", [], X18_, range(0, 2401, 600), Y18_)
annees(c_, "Ex4 Q3", AN4, AN4 + 80, 20, X18_)
grille(c_, 17, 13, "Ex4 Q3")
# --- Ex4 Q4 : calcul en chaîne
chaine_ok(CODE[19], "cCesium", 3, "Ex4 Q4")
# --- carte : titres des exercices, courbe de décroissance
ok([th.strip() if k != "4" else f"Type bac : {th.strip()[0].lower()}{th.strip()[1:]}" for k, th in re.findall(r"^\| (\d) \| ([^|]+) \| [^|]+ \|$", CORPS, re.M)]
   == [t_ for t_ in re.findall(r"\{([^{}]*)\};", CODE[20])][2:6], "carte : titres des exercices")
cs = re.findall(r"\\draw\[cCesium, line width=1.2pt, line join=round\] plot coordinates \{([^{}]*)\};", CODE[20])
suit([(float(x), float(y)) for x, y in re.findall(PT, cs[0])] if len(cs) == 1 else [], lambda d_: 6.9 + float(d_) / 4 * 1.6,
     lambda d_: 3.45 + 2 ** (-float(d_)) * 0.85, [F(j, 10) for j in range(41)], "carte : courbe de décroissance")
# une couleur par espèce ou par objet, propre à son exercice (la carte reprend la couleur du césium)
PROPRES_COUL = {1: {"cAmericium", "cNeptunium", "cAlpha", "cIonPlus", "cIonMoins", "cPlaque"},
                2: {"cBanane", "cBananeBord", "cBananeBout", "cPotassium", "cPotassiumStable", "cCalcium"}, 3: {"cCarbone", "cOtzi"},
                4: {"cCesium", "cBaryum", "cGamma", "cLimite", "cSol", "cLitiere", "cTruffe", "cHerbe"}}
DEFINIES = set(re.findall(r"\\definecolor\{(c[A-Z]\w*)\}", FIG.PREAMBULE_EXTRA))
ok(DEFINIES == set().union(*PROPRES_COUL.values()), "couleurs définies = couleurs des exercices")
ok(len(set(re.findall(r"\\definecolor\{c[A-Z]\w*\}\{HTML\}\{(\w{6})\}", FIG.PREAMBULE_EXTRA))) == len(DEFINIES), "couleurs toutes différentes")
for nom, c_ in code.items():
    utilisees = set(re.findall(r"\b(c[A-Z][A-Za-z]*)\b", c_))
    ok(utilisees <= DEFINIES, f"{nom} : couleur inconnue {utilisees - DEFINIES}")
    ex_ = noms_fig.index(nom) // 5 + 1 if nom != INFO["vignette"] else 4
    autres_c = set().union(*(v_ for e_, v_ in PROPRES_COUL.items() if e_ != ex_))
    ok(not utilisees & autres_c, f"{nom} : couleur d’un autre exercice {utilisees & autres_c}")

# --- descriptions des images (exactes)
ALTS_ATTENDUS = [
    'Chambre d’un détecteur de fumée : une source d’américium 241 émet des particules α entre deux plaques reliées à une pile ; l’air ionisé laisse passer un faible courant, que la fumée fait baisser',
    'Désintégration α de l’américium 241 : le noyau ²⁴¹₉₅Am donne un noyau de neptunium ²³⁷₉₃Np et un noyau d’hélium ⁴₂He ; nombre de nucléons 241 = 237 + 4, nombre de charge 95 = 93 + 2',
    'Activité de la source d’américium 241 en fonction du temps, de 0 à 2 000 ans : 37 kBq au départ, 18,5 kBq après une demi-vie de 432 ans, 9,25 kBq après 864 ans',
    'Deux barres à la même échelle : 37 kBq pour la source neuve et 36 kBq au bout de 10 ans ; l’activité n’a baissé que de 1,6 %',
    'Calcul en trois étapes : l’activité 37 kBq divisée par λ ≈ 5,08 × 10⁻¹¹ s⁻¹ donne N ≈ 7,3 × 10¹⁴ noyaux, divisés par N_A, n ≈ 1,2 × 10⁻⁹ mol, multipliés par 241 g/mol, m ≈ 2,9 × 10⁻⁷ g, soit 0,29 µg',
    'Une banane de 120 g contient 0,42 g de potassium ; le potassium naturel est formé à 93,3 % de potassium 39, à 6,7 % de potassium 41 et à 0,0117 % de potassium 40, radioactif',
    'Extrait du diagramme (N, Z) : l’argon 40, le potassium 40 et le calcium 40 sont sur une même diagonale A = 40 ; la désintégration β⁻ fait passer du potassium 40, N = 21 et Z = 19, au calcium 40, N = 20 et Z = 20',
    'Calcul en trois étapes : 0,42 g de potassium divisés par 39,1 g/mol, n ≈ 1,07 × 10⁻² mol, multipliés par N_A, 6,47 × 10²¹ noyaux de potassium, multipliés par 1,17 × 10⁻⁴, 7,57 × 10¹⁷ noyaux de potassium 40',
    'Activité de la banane due au potassium 40 en fonction du temps, de 0 à 5 milliards d’années : environ 13 Bq aujourd’hui, divisée par deux en 1,25 milliard d’années ; à l’échelle d’une vie humaine, la courbe est horizontale',
    'Une grille de 333 petits carrés, un par banane : l’activité du potassium 40 du corps d’un adulte, environ 4,4 × 10³ Bq, vaut celle de 333 bananes',
    'Rapport N / N₀ du nombre de noyaux de carbone 14 restants au nombre initial, en fonction du temps, de 0 à 20 000 ans, sur un quadrillage : la courbe part de 1 et décroît vers 0',
    'Calcul en deux étapes : 1,00 g de carbone divisé par 12,0 g/mol et multiplié par N_A donne 5,02 × 10²² noyaux de carbone, multipliés par 1,20 × 10⁻¹², 6,02 × 10¹⁰ noyaux de carbone 14',
    'Deux barres à la même échelle : en une heure, 835 désintégrations pour 1,00 g de carbone d’un être vivant, environ 8 pour un échantillon de 10 mg',
    'Courbe de décroissance du carbone 14 : la droite horizontale N / N₀ = 0,527 coupe la courbe vers t = 5 300 ans, un peu avant une demi-vie de 5 700 ans, où N / N₀ = 0,5',
    'Frise chronologique : Ötzi meurt vers 3 300 avant J.-C. ; son corps est découvert en 1991, environ 5 270 ans plus tard',
    'Coupe du sol d’une forêt de Bavière, sans échelle : le césium retombé en surface descend lentement vers la zone où poussent les truffes du cerf, que les sangliers déterrent et mangent',
    'Désintégration du césium 137 : le noyau ¹³⁷₅₅Cs émet un électron et donne un noyau de baryum ¹³⁷₅₆Ba dans un état excité, qui revient à son état fondamental en émettant un rayonnement γ',
    'Part du césium 137 tombé en 1986 qui reste au cours du temps, de 1986 à 2106 : 50 % après une demi-vie de 30,1 ans, 39,8 % en 2026',
    'Activité de la viande du sanglier si seule la décroissance radioactive comptait : 2 400 Bq/kg en 2026, 1 200 Bq/kg après une demi-vie, 600 Bq/kg, la limite de vente, après deux demi-vies, vers 2086',
    'Calcul en deux étapes : l’activité 2 400 Bq divisée par λ ≈ 7,30 × 10⁻¹⁰ s⁻¹ donne N ≈ 3,29 × 10¹² noyaux de césium 137, dont la masse vaut m ≈ 7,5 × 10⁻¹⁰ g',
    'Aperçu : exercices corrigés de décroissance radioactive en Terminale, avec la courbe de décroissance d’un échantillon radioactif',
]
ok([f["alt"] for f in INFO["figures"]] == ALTS_ATTENDUS, "descriptions des images ≠ attendues")


def txt(x, d=None):
    return fr(x, d).replace("\\,", " ").replace("{,}", ",")


EXP_U = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")
IND_U = str.maketrans("-0123456789", "₋₀₁₂₃₄₅₆₇₈₉")


def txt_sci(x, d):
    m_, e = expo(arr_sci(x, d))
    return f"{txt(m_, d)} × 10{str(e).translate(EXP_U)}"


def nuc_u(noyau):
    return f"{str(noyau[0]).translate(EXP_U)}{str(noyau[1]).translate(IND_U)}{noyau[2]}"


A_ = {f["nom"]: f["alt"] for f in INFO["figures"]}
for i, m_ in ((0, f"une source d’américium {P1[0]} émet des particules α entre deux plaques reliées à une pile"),
              (1, f"le noyau {nuc_u(P1)} donne un noyau de neptunium {nuc_u(FI1)} et un noyau d’hélium {nuc_u(AL1)} ; nombre de nucléons {P1[0]} = {FI1[0]} + "
                  f"{AL1[0]}, nombre de charge {P1[1]} = {FI1[1]} + {AL1[1]}"),
              (2, f"de 0 à {txt(2000)} ans : {txt(A01)} kBq au départ, {txt(A01 / 2)} kBq après une demi-vie de {txt(T1)} ans, {txt(A01 / 4)} kBq après "
                  f"{txt(2 * T1)} ans"),
              (3, f"{txt(A01)} kBq pour la source neuve et {txt(A101, 0)} kBq au bout de {txt(D1)} ans ; l’activité n’a baissé que de {txt(100 * BAISSE1)} %"),
              (4, f"l’activité {txt(A01)} kBq divisée par λ ≈ {txt_sci(L1S, 2)} s⁻¹ donne N ≈ {txt_sci(N1, 1)} noyaux, divisés par N_A, n ≈ {txt_sci(NM1, 1)} mol, "
                  f"multipliés par {txt(M1)} g/mol, m ≈ {txt_sci(M1G, 1)} g, soit {txt(arr_sci(M1G, 1) * 10 ** 6)} µg"),
              (5, f"Une banane de {txt(B2)} g contient {txt(K2)} g de potassium ; le potassium naturel est formé à {txt(ISO2[39])} % de potassium 39, à "
                  f"{txt(ISO2[41])} % de potassium 41 et à {txt(ISO2[40])} % de potassium {P2[0]}, radioactif"),
              (6, f"l’argon 40, le potassium 40 et le calcium 40 sont sur une même diagonale A = 40 ; la désintégration β⁻ fait passer du potassium {P2[0]}, "
                  f"N = {P2[0] - P2[1]} et Z = {P2[1]}, au calcium {F2[0]}, N = {F2[0] - F2[1]} et Z = {F2[1]}"),
              (7, f"{txt(K2)} g de potassium divisés par {txt(M2)} g/mol, n ≈ {txt_sci(NMOL2, 2)} mol, multipliés par N_A, {txt_sci(NK2, 2)} noyaux de potassium, "
                  f"multipliés par {txt_sci(FR40, 2)}, {txt_sci(N2, 2)} noyaux de potassium {P2[0]}"),
              (8, f"de 0 à 5 milliards d’années : environ {txt(A2, 0)} Bq aujourd’hui, divisée par deux en {txt(T2 / 10 ** 9)} milliard d’années"),
              (9, f"Une grille de {txt(arr(R2, 0))} petits carrés, un par banane : l’activité du potassium {P2[0]} du corps d’un adulte, environ {txt_sci(AC2, 1)} Bq, "
                  f"vaut celle de {txt(arr(R2, 0))} bananes"),
              (10, f"de 0 à {txt(20000)} ans"),
              (11, f"{txt(MA3, 2)} g de carbone divisé par {txt(M3, 1)} g/mol et multiplié par N_A donne {txt_sci(NC3, 2)} noyaux de carbone, multipliés par "
                   f"{txt_sci(R03, 2)}, {txt_sci(N3, 2)} noyaux de carbone {P3[0]}"),
              (12, f"en une heure, {txt(H3, 0)} désintégrations pour {txt(MA3, 2)} g de carbone d’un être vivant, environ {txt(arr(H3, 0) / FAC3, 0)} pour un "
                   f"échantillon de {txt(EC3)} mg"),
              (13, f"la droite horizontale N / N₀ = {txt(RAP3, 3)} coupe la courbe vers t = {txt(LECT3)} ans, un peu avant une demi-vie de {txt(T3)} ans, où "
                   "N / N₀ = 0,5"),
              (14, f"Ötzi meurt vers {txt(arr(-MORT3, -2))} avant J.-C. ; son corps est découvert en {DEC3}, environ {txt(AGE3R)} ans plus tard"),
              (15, "le césium retombé en surface descend lentement vers la zone où poussent les truffes du cerf, que les sangliers déterrent et mangent"),
              (16, f"le noyau {nuc_u(P4)} émet un électron et donne un noyau de baryum {nuc_u(F4)} dans un état excité, qui revient à son état fondamental en "
                   "émettant un rayonnement γ"),
              (17, f"de {ACC4} à {ACC4 + 120} : 50 % après une demi-vie de {txt(T4)} ans, {txt(RESTE4 * 100, 1)} % en {AN4}"),
              (18, f"{txt(MES4)} Bq/kg en {AN4}, {txt(MES4 / 2)} Bq/kg après une demi-vie, {txt(LIM4)} Bq/kg, la limite de vente, après deux demi-vies, vers {ANNEE4}"),
              (19, f"l’activité {txt(MES4)} Bq divisée par λ ≈ {txt_sci(L4S, 2)} s⁻¹ donne N ≈ {txt_sci(N4, 2)} noyaux de césium {P4[0]}, dont la masse vaut "
                   f"m ≈ {txt_sci(M4G, 1)} g")):
    ok(m_ in A_.get(NOM[i], ""), f"{NOM[i]} : description « {m_[:60]} » absente ou fausse")
FAQ_ATTENDUE = [
    ['Comment calculer la constante radioactive à partir de la demi-vie ?',
     'La constante radioactive λ et la demi-vie t₁/₂ sont liées par t₁/₂ = ln 2 / λ, donc λ = ln 2 / t₁/₂. λ s’exprime dans l’inverse de l’unité de t₁/₂ ; pour calculer une activité en becquerels, il faut λ en s⁻¹. Pour un noyau de demi-vie 2,0 h, λ = ln 2 / 2,0 ≈ 0,35 h⁻¹.'],
    ['Comment calculer l’activité d’un échantillon radioactif ?',
     'L’activité A est le nombre de désintégrations par seconde, en becquerels (Bq) : A = λ × N, avec λ en s⁻¹ et N le nombre de noyaux radioactifs. Elle décroît comme N : A(t) = A₀ × e^(−λt). Un échantillon de 5,0 × 10¹⁵ noyaux, de constante radioactive 2,0 × 10⁻¹⁰ s⁻¹, a une activité A = 1,0 × 10⁶ Bq.'],
    ['Quelle part d’un échantillon radioactif reste-t-il après plusieurs demi-vies ?',
     'À chaque demi-vie, le nombre de noyaux radioactifs est divisé par deux : après n demi-vies, il en reste N₀ / 2ⁿ. Après 5 demi-vies, il reste 1/32 des noyaux, environ 3,1 % ; après 10 demi-vies, il en reste moins de 0,1 %. La décroissance est exponentielle : elle ne s’arrête jamais tout à fait.'],
    ['Comment dater un objet avec le carbone 14 ?',
     'Un être vivant garde une proportion constante de carbone 14, qu’il renouvelle en respirant et en se nourrissant. Après sa mort, ce carbone 14 n’est plus renouvelé et décroît avec une demi-vie de 5 700 ans. On compare l’activité, ou le nombre de noyaux de carbone 14, à celle d’un être vivant : t = (t₁/₂ / ln 2) × ln(A₀ / A). Si l’activité a été divisée par 8, trois demi-vies se sont écoulées : environ 17 100 ans.'],
    ['Quelle est la différence entre les radioactivités α, β⁻ et β⁺ ?',
     'Un noyau radioactif α émet un noyau d’hélium ⁴₂He : son nombre de nucléons A diminue de 4 et son nombre de charge Z de 2. Un noyau radioactif β⁻ émet un électron : un neutron devient un proton, Z augmente de 1 et A ne change pas. Un noyau radioactif β⁺ émet un positon : un proton devient un neutron, Z diminue de 1. Le polonium 210, émetteur α, donne ainsi du plomb 206.'],
    ['Peut-on accélérer ou ralentir la décroissance radioactive ?',
     'Non : la demi-vie d’un noyau ne dépend ni de la température, ni de la pression, ni de la molécule dont l’atome fait partie. La désintégration d’un noyau donné est aléatoire, mais la décroissance d’un très grand nombre de noyaux est parfaitement prévisible. C’est une grande différence avec une réaction chimique, que l’on accélère en chauffant.'],
]
ok(INFO["faq"] == FAQ_ATTENDUE, "FAQ ≠ attendue")
# exemples de la FAQ recalculés : λ = ln 2 / 2,0 h ; A = 5,0 × 10¹⁵ × 2,0 × 10⁻¹⁰ ; 1/32 après 5 demi-vies, moins de 0,1 % après 10 ;
# activité divisée par 8 = 2³ : trois demi-vies du carbone 14 ; polonium 210 (α) → plomb 206
ok(arr(LN2 / 2, 2) == F("0.35") and F("5.0e15") * F("2.0e-10") == F("1.0e6") and arr(F(100, 2 ** 5), 1) == F("3.1") and F(100, 2 ** 10) < F(1, 10)
   and 2 ** 3 == 8 and 3 * T3 == 17100 and 210 - 4 == 206, "FAQ : exemples recalculés")
ok("5 700 ans" in INFO["faq"][3][1] and "17 100 ans" in INFO["faq"][3][1], "FAQ : demi-vie du carbone 14 identique à l’exercice 3")
PLAT = re.sub(r"\\[,;]", " ", CORPS.replace("{,}", ",")).replace("$", "")
# exemples de la FAQ absents des exercices
for deja in ("2,0", "0,35", "5,0", "1,0", "3,1", "0,1", "17 100", "1/32", "polonium", "plomb"):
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
ok(INFO["niveaux"] == ["Lycée"] and INFO["theme"] == "Terminale · Décroissance radioactive" and INFO.get("section") == "terminale" and "chapitresLies" not in INFO
   and "anciennesAdresses" not in INFO, "niveau, thème et classe")
ok(ICI.parent.name == "exercices-corriges-physique-chimie" and INFO["slug"] == SLUG == "decroissance-radioactive-terminale"
   and INFO["titreCourt"] == "Décroissance radioactive", "rubrique, adresse et titre court")
ok(INFO["titre"] == "Décroissance radioactive : exercices corrigés (Terminale)" and "brevet" not in TEXTE.lower(), "titre ; pas de brevet au lycée")
ok(INFO["titreSeo"] == "Décroissance radioactive, demi-vie, activité : exercices corrigés", "titre pour les moteurs de recherche")
ok(INFO["chapo"] == "Écrire une équation de désintégration, calculer une constante radioactive, une activité et un nombre de noyaux, dater au carbone 14, "
   "puis un exercice type bac sur les sangliers contaminés par le césium 137 : 4 exercices de physique-chimie de Terminale corrigés pas à pas, avec un "
   "schéma à chaque question."
   and INFO["resume"] == "4 exercices : désintégration, activité, datation, type bac", "chapeau et résumé")
ok(INFO["description"] == "4 exercices corrigés de décroissance radioactive en Terminale : équation de désintégration, constante radioactive, demi-vie, "
   "activité, datation, type bac.", "description")
ok(INFO["ordre"] == 20 and INFO["vignette"] == "carte-exercices-decroissance-radioactive", "ordre et vignette")
ordres = {json.loads(p_.read_text(encoding="utf-8").split("\n---\n")[0].removeprefix("---\n")).get("ordre")
          for p_ in (FRONT / "contenu" / "exercices-corriges-physique-chimie").glob("*/formulaire.md") if p_.parent.name != SLUG}
ok(INFO["ordre"] not in ordres, f"ordre déjà pris par une autre page ({sorted(o for o in ordres if o is not None)})")
ok(len(INFO["motsCles"]) == len(set(INFO["motsCles"])) >= 10 and INFO["motsCles"][0] == "exercices corrigés décroissance radioactive"
   and {"loi de décroissance radioactive", "demi-vie", "constante radioactive", "activité radioactive", "becquerel", "équation de désintégration",
        "datation au carbone 14", "décroissance radioactive type bac"} <= set(INFO["motsCles"]), "mots-clés")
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
    '*Équation de désintégration, constante radioactive, activité, nombre de noyaux · Facile · 15 minutes*',
    '*Désintégration bêta, diagramme (N, Z), nombre de noyaux, activité · Moyen · 25 minutes*',
    '*Datation au carbone 14, nombre de noyaux, activité, loi de décroissance · Moyen · 25 minutes*',
    '*Désintégrations bêta et gamma, loi de décroissance, activité, nombre de noyaux · Type bac · 40 minutes*',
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
ok(INFO["liees"] == ["exercices-corriges-physique-chimie/cinetique-chimique-terminale", "exercices-corriges-physique-chimie/quantite-de-matiere-seconde",
                     "exercices-corriges/equations-differentielles-terminale", "exercices-corriges/logarithme-terminale",
                     "exercices-corriges-physique-chimie/circuit-rc-condensateur-terminale"], "pages liées")
for chemin in INFO["liees"]:
    ok((FRONT / "contenu" / chemin / "formulaire.md").exists(), f"page liée introuvable : {chemin}")
ck_ = (FRONT / "contenu" / "exercices-corriges-physique-chimie" / "cinetique-chimique-terminale" / "formulaire.md").read_text(encoding="utf-8")
retour = json.loads(ck_.split("\n---\n")[0].removeprefix("---\n"))
ok(f"exercices-corriges-physique-chimie/{SLUG}" in retour.get("liees", []), "lien retour absent : exercices corrigés de cinétique chimique")
ok(f"Les [exercices corrigés de décroissance radioactive](/ressources-gratuites/exercices-corriges-physique-chimie/{SLUG}/) appliquent la même loi "
   "exponentielle à des noyaux radioactifs, avec une demi-vie au lieu d’un temps de demi-réaction." in ck_.split("<!-- optitab:1 -->", 1)[1]
   and ck_.count(f"/exercices-corriges-physique-chimie/{SLUG}/") == 1, "lien dans le texte absent : page de cinétique chimique")
for lien in re.findall(r"\]\((/ressources-gratuites/[^)]*)\)", CORPS):
    ok(lien.endswith("/"), f"lien sans « / » final : {lien}")
    ok((FRONT / "contenu" / lien.removeprefix("/ressources-gratuites/").strip("/") / "formulaire.md").exists(), f"lien mort : {lien}")
ok(len(re.findall(r"\]\((/ressources-gratuites/[^)]*)\)", CORPS)) == 4, "quatre liens dans le texte")
ok("Les [exercices corrigés sur le circuit RC et le condensateur](/ressources-gratuites/exercices-corriges-physique-chimie/circuit-rc-condensateur-terminale/) "
   "appliquent la même loi exponentielle à la décharge d’un condensateur, avec un temps caractéristique $\\tau = RC$ au lieu d’une demi-vie." in CORPS,
   "lien vers les exercices corrigés sur le circuit RC")
# redirection de l'ancien chapitre « décroissance radioactive » (Terminale)
retraits = (FRONT / "scripts" / "ressources" / "retraits.mjs").read_text(encoding="utf-8")
bloc_r = re.search(rf"'{SLUG}': \[(.*?)\]", retraits, re.S)
CHAP = {"terminale/decroissance-radioactive"}
ok(bloc_r is not None and set(re.findall(r"'([^']+)'", bloc_r.group(1))) == CHAP, "retraits.mjs : le chapitre de décroissance radioactive n’est pas redirigé vers la page")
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
ok(len(formules) >= 304, f"formules lues : {len(formules)}")
for f_ in formules:
    ok(not re.search(r"(?<![\\A-Za-z])(imes|frac|dfrac|times|div|approx|text|mathrm|qquad|quad|left|right|sqrt|longrightarrow|ln|cdot|iff|chi|delta|geqslant)\b",
                     f_), f"commande LaTeX sans antislash : {f_[:40]}")
    ok(f_.count("{") == f_.count("}") and len(re.findall(r"\\left(?![a-z])", f_)) == len(re.findall(r"\\right(?![a-z])", f_)),
       f"accolades ou parenthèses déséquilibrées : {f_[:40]}")
# unités : une constante radioactive, une activité, une durée ou une masse n'est jamais écrite sans son unité dans un encadré « résultat »
UNITES_TXT = r"(?:an⁻¹|s⁻¹|kBq|Bq|ans|an|µg|g|mol|%|noyaux|bananes|désintégrations|par heure|avant J\.-C\.)"
AVEC_UNITE = {arr_sci(L1A, 2), arr_sci(L1S, 2), arr(A101, 0), arr_sci(M1G, 1), arr_sci(L2, 2), arr(A2, 0), arr_sci(AC2, 1), arr(A3, 3), arr_sci(AGE3, 2), LECT3,
              arr_sci(L4A, 2), DUR4, arr_sci(M4G, 1), A01, arr(RESTE4 * 100, 1)}
for k in sorted(CO):
    for r_ in boites(CO[k], "resultat"):
        for m in re.finditer(r"\$([^$]*\d[^$]*)\$(?!\s*" + UNITES_TXT + r"(?![\w]))", r_):
            nums_ = [t_[1][0] for t_ in jetons(m.group(1)) if t_[0] == "num"]
            ok(not nums_ or nums_[-1] not in AVEC_UNITE, f"Ex{k} : résultat sans unité ({m.group(1)})")
# contextes : pas déjà dans les pages liées, les autres exercices de physique-chimie ni les chapitres du site
CHANTIER = FRONT / "cours" / "format_v1" / "chantier"
chapitres = []
for dossier, num in (("terminale-pc", "437"), ("seconde-pc", "507"), ("terminale-pc", "435"), ("terminale-pc", "436"), ("terminale-pc", "438"),
                     ("terminale-pc", "456")):
    d_ = next(CHANTIER.joinpath(dossier).glob(f"{num}_*"), None)
    ok(d_ is not None, f"chapitre {num} introuvable")
    if d_:
        chapitres += [p_.read_text(encoding="utf-8") for p_ in d_.glob("*.txt")]
ok(len(chapitres) >= 18, f"chapitres du site : cours, fiches et exercices lus ({len(chapitres)})")
autres = [(FRONT / "contenu" / chemin / "formulaire.md").read_text(encoding="utf-8") for chemin in INFO["liees"]]
autres += [p_.read_text(encoding="utf-8") for p_ in (FRONT / "contenu" / "exercices-corriges-physique-chimie").glob("*/formulaire.md") if p_.parent.name != SLUG]
autres += [p_.read_text(encoding="utf-8") for p_ in (FRONT / "contenu" / "physique-chimie").glob("*/formulaire.md") if p_.parent.name != "tableau-periodique"]
for autre in autres + chapitres:
    for propre in ("américium", "détecteur de fumée", "détecteurs de fumée", "banane", "Ötzi", "homme des glaces", "sanglier", "sangliers", "Tchernobyl",
                   "Bavière", "truffe du cerf", "truffes", "spectrométrie de masse", "césium 137", "baryum 137"):
        ok(not re.search(rf"(?<![\w]){re.escape(propre)}(?![\w])", autre, re.I), f"contexte déjà présent dans une page voisine ou un chapitre : {propre}")
for mot in ("cobalt", "fluor 18", "radium", "phosphore 32", "iode 131", "radon", "uranium 238", "thyroïde", "TEP", "dinosaure", "Mars", "tritium", "ITER",
            "technétium", "thorium", "strontium", "charbons de bois", "foyer", "fusion", "fission"):
    ok(not re.search(rf"(?<![\w-]){re.escape(mot)}(?![\w])", PLAT, re.I), f"contexte repris d’un chapitre du site : {mot}")


# --- noyaux : chaque symbole écrit en \mathrm (figé) ; chaque équation nucléaire conserve A et Z, chaque symbole a son numéro atomique
def mathrm_tous(t):
    res, i = [], 0
    while True:
        i = t.find("\\mathrm{", i)
        if i < 0:
            return res
        j = accolade(t, i + 7)
        res.append(t[i + 8:j])
        i = j + 1


CHIMIE_ATTENDUE = ['Am', 'Am', 'Ar', 'Ba', 'Ba', 'Ba', 'Ba', 'C', 'Ca', 'Ca', 'Cs', 'Cs', 'He', 'He', 'He', 'K', 'K', 'Np', 'Np', 'Pu', 'U', 'Xe',
                   'd', 'd', 'e', 'e', 'e', 'e', 'e', 'e', 'e', 'e', 'e', 'e', 'e', 'e', 'e', 'e', 'e', 'e', 'e']
ok(sorted(mathrm_tous(CORPS)) == CHIMIE_ATTENDUE, "symboles écrits en \\mathrm dans la page ≠ attendus")
NOYAU_RE = r"\{\}\^\{(-?\d+)\}_\{(-?\d+)\}\\mathrm\{(\w+)\}(\^\{\\ast\})?|\\gamma"


def particules(membre_):
    res = []
    for m in re.finditer(NOYAU_RE, membre_):
        res.append((0, 0, "γ", False) if m.group(0) == "\\gamma" else (int(m.group(1)), int(m.group(2)), m.group(3), bool(m.group(4))))
    ok(len(res) == len(re.findall(r"\S+", re.sub(r"\s*\+\s*", " ", membre_.strip()))), f"terme illisible : {membre_}")
    return res


HORS_ERREURS = re.sub(r"^::: attention Erreur fréquente\n.*?\n:::", "", CORPS, flags=re.S | re.M)
ERREURS_TXT = "\n".join(re.findall(r"^::: attention Erreur fréquente\n(.*?)\n:::", CORPS, re.S | re.M))
EQUATIONS = re.findall(r"^\$\$\n(.*\\longrightarrow.*)\n\$\$$", HORS_ERREURS, re.M)
ok(len(EQUATIONS) == len(re.findall(r"\\longrightarrow", HORS_ERREURS)) == 4, f"équations nucléaires : {len(EQUATIONS)}")
for e_ in EQUATIONS:
    g_, d_ = (particules(x_) for x_ in e_.split("\\longrightarrow"))
    ok(len(g_) == 1 and sum(p_[0] for p_ in g_) == sum(p_[0] for p_ in d_) and sum(p_[1] for p_ in g_) == sum(p_[1] for p_ in d_),
       f"équation nucléaire : A et Z non conservés : {e_}")
    for a_, z_, s_, _ in g_ + d_:
        ok(s_ == "γ" or (s_ == "e" and a_ == 0 and z_ in (-1, 1)) or (Z_REEL.get(s_) == z_ and a_ > z_), f"noyau mal écrit : {a_}, {z_}, {s_}")
ok(sorted(EQUATIONS) == sorted([f"{FIG.nuc(P1)} \\longrightarrow {FIG.nuc(FI1)} + {FIG.nuc(AL1)}", f"{FIG.nuc(P2)} \\longrightarrow {FIG.nuc(F2)} + {FIG.nuc(E2)}",
                                f"{FIG.nuc(P4)} \\longrightarrow {FIG.nuc(F4, True)} + {FIG.nuc(E2)}", f"{FIG.nuc(F4, True)} \\longrightarrow {FIG.nuc(F4)} + \\gamma"]),
   "équations de la page")
ok("\\longrightarrow" not in ERREURS_TXT, "pas d’équation dans les erreurs fréquentes")
# notations du rappel et des énoncés : particules α, électron, positon ; noyaux des énoncés
for m in re.finditer(NOYAU_RE, CORPS):
    if m.group(0) != "\\gamma":
        a_, z_, s_ = int(m.group(1)), int(m.group(2)), m.group(3)
        ok((s_ == "e" and a_ == 0 and z_ in (-1, 1)) or (Z_REEL.get(s_) == z_ and a_ > z_), f"noyau mal écrit : {m.group(0)}")
ok({m.group(3) for m in re.finditer(NOYAU_RE, CORPS) if m.group(3)} == {"Am", "Np", "He", "K", "Ca", "e", "Cs", "Ba", "C"}, "noyaux écrits dans la page")
STATS_MIN = {'egalites': 73, 'arrondis': 81, 'comparaisons': 2, 'unites': 25, 'symboles': 160, 'nommees': 32, 'logarithmes': 29, 'puissances': 2}
ok(all(stats[k_] >= v_ for k_, v_ in STATS_MIN.items()), f"relations lues : {stats}")
print(f"{controles} contrôles ({stats['egalites']} égalités, {stats['arrondis']} arrondis, {stats['comparaisons']} comparaisons, "
      f"{stats['unites']} avec unités des deux côtés, {stats['symboles']} unités de grandeurs nommées, {stats['nommees']} relations entre grandeurs nommées, "
      f"{stats['logarithmes']} avec un logarithme, {stats['puissances']} avec une puissance de 10 calculée), {len(erreurs)} erreur(s)")
for e_ in erreurs[:40]:
    print("  ✗", e_)
sys.exit(1 if erreurs else 0)
