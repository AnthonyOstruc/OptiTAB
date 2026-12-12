# -*- coding: utf-8 -*-
"""Vérification de la page « pH et acides-bases : exercices corrigés (Terminale) ».

    python -X utf8 contenu/exercices-corriges-physique-chimie/ph-acides-bases-terminale/verifier.py

1. Chaque relation entre grandeurs écrite dans la page, la FAQ, les textes des
   images et les schémas (« = », « ≈ », « < », « > ») est recalculée en
   fractions exactes, AVEC SES UNITÉS (g, kg, t, L, mL, m³, mol, mol/L, g/L,
   g/mL, g/mol, °C) ; les puissances de 10 à exposant décimal (10^(−4,70)) et
   les logarithmes décimaux (pH = −log …) sont calculés à 60 chiffres ; « n % »
   vaut n × 10⁻² au pas du dernier chiffre écrit. Une égalité doit être exacte,
   un « ≈ » l'arrondi au dernier chiffre écrit, une comparaison vraie. Une
   grandeur nommée en tête de chaîne (c, c', c₁, n, V, m, M, KA, pKA, r, xf…)
   impose sa dimension ; dans chaque question, les grandeurs nommées reçoivent
   leur valeur et chaque relation qui les cite est recalculée (hors erreur
   fréquente, qui écrit exprès des valeurs fausses).
2. Les données sont les mêmes dans les énoncés, dans figures.py et dans la
   réalité (lacs acidifiés et chaulage, pKa de l'acide propanoïque, pH d'une
   solution d'acide propanoïque recalculé à partir de ce pKa, acide urique,
   soude à 4 % de masse volumique 1,04 g/mL, pKa des couples carbonatés, pH du
   carbonate de sodium recalculé) ; chaque réponse est recalculée à partir des
   seules données lues dans l'énoncé ; chaque nombre écrit dans un exercice est
   une donnée, un résultat ou une conversion de cet exercice.
3. Les schémas sont fidèles : axes de pH à l'échelle, flèches au pH écrit,
   barres de concentration à la même échelle, diagrammes de prédominance
   (frontières aux pKa), diagramme de distribution recalculé point par point,
   axe logarithmique ; textes et descriptions des images exacts ; les images
   des énoncés ne donnent pas les réponses.
4. Référencement et forme de la page (4 exercices, « Type bac » en dernier),
   redirection des anciens chapitres, liens retour, contextes absents des
   pages voisines et des chapitres du site, équations équilibrées.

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
CONCM = dim((MASSE, 1), (LONG, -3))                   # g/L
CONC = dim((MOLE, 1), (LONG, -3))                     # mol/L
MOLAIRE = dim((MASSE, 1), (MOLE, -1))                 # g/mol
COND = dim((SIEMENS, 1), (LONG, -1))                  # mS/m
LAMBDA = dim((SIEMENS, 1), (LONG, 2), (MOLE, -1))     # mS·m²/mol


UNITES = {"kg": (F(1), MASSE), "g": (F(1, 1000), MASSE), "mg": (F(1, 10 ** 6), MASSE), "t": (F(1000), MASSE), "L": (F(1, 1000), VOLUME),
          "mL": (F(1, 10 ** 6), VOLUME), "mcube": (F(1), VOLUME), "mol": (F(1), MOLE), "molparL": (F(1000), CONC), "gparL": (F(1), CONCM),
          "gparmL": (F(1000), CONCM), "gparmol": (F(1, 1000), MOLAIRE), "degC": (F(1), TEMP)}
INDICES_U = str.maketrans("₀₁₂₃₄₅₆₇₈₉", "0123456789")
EXPOSANTS = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹⁻", "0123456789-")


def indices(s):
    """C_0 → C0 ; S_{1} → S1 ; C_m → Cm ; g_{\\text{Titan}} → gTitan."""
    s = re.sub(r"\\vec\{([^{}]*)\}", r"\1", s)
    s = re.sub(r"(?<=[A-Za-z])_\{(\d)\}", r"\1", s)
    s = re.sub(r"(?<=[A-Za-z])_(\d)", r"\1", s)
    s = re.sub(r"_\{\\(?:mathrm|text)\{([^{}]*)\}\}", lambda m: m.group(1).replace(" ", "").replace("/", "sur"), s)
    s = re.sub(r"_\{([A-Za-z/]+\d*)\}", lambda m: m.group(1).replace("/", "sur"), s)
    return re.sub(r"(?<=[A-Za-z])_([A-Za-z])", r"\1", s)


def norm(s):
    """Texte (LaTeX ou Unicode) → suite de nombres, unités, opérations et relations."""
    s = s.replace("$", " ").translate(INDICES_U)
    s = s.replace("\\mathrm{pH}", " pH ").replace("\\mathrm{p}K_", "pK_").replace("\\tau", " τ ").replace("_{\\max}", "max")
    s = re.sub(r"(?<![A-Za-z\\])m\s*(?:\^\s*\{?3\}?|³)(?![\d])", " mcube ", s)              # m³, m$^3$
    s = re.sub(r"\\log\b|(?<![A-Za-z])log\b", " ㏒ ", s)                                     # logarithme décimal
    s = re.sub(r"\\(?:begin|end)\{aligned\}", " ", s).replace("&", " ").replace("\\\\", " ")
    s = re.sub(r"\\q?quad\b", " ", s)
    s = racines(s).replace("½", "((1)/(2))")
    s = indices(s)
    s = re.sub(r"\bu\(([A-Za-zé]+\d?)\)", r"u_\1", s)         # u(c0) : incertitude-type, un seul mot
    s = s.replace("\\ell", " ell ")
    s = dfrac(s)
    s = re.sub(r"\\text\{\s*([^{}]*?)\s*\}", r" \1 ", s)
    for u_, n_ in (("mS·m²/mol", "mSm2parmol"), ("mS/m", "mSparm"), ("g/mol", "gparmol"), ("mol/L", "molparL"), ("g/mL", "gparmL"), ("g/L", "gparL"),
                   ("°D", "dornic"), ("°C", "degC")):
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


TOK = re.compile(r"⟦(\d+(?:\.\d+)?)\|(-?\d+)(\|[p%])?⟧|(\d+(?:\.\d+)?)|([A-Za-zÀ-ÖØ-öø-ÿτ][A-Za-z0-9À-ÖØ-öø-ÿ_’']*)|(≈|≤|≥|≠|=|<|>)|([-+*/()^√㏒])|(\S)")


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
BINAIRES = (("op", "*"), ("op", "/"), ("op", "^"), ("op", "+"), ("op", "-"), ("op", "㏒"))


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


SYMB_DIM = {"c": CONC, "c'": CONC, "c1": CONC, "n": MOLE, "V": VOLUME, "m": MASSE, "M": MOLAIRE, "rho": CONCM, "KA": ZERO, "pKA": ZERO,
            "pKA1": ZERO, "pKA2": ZERO, "Ka": ZERO, "pKa": ZERO, "Ke": ZERO, "pH": ZERO, "r": ZERO, "xf": MOLE, "xmax": MOLE}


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
        elif g.d is not None and d.d is not None:
            stats["unites"] += 1
            ok(g.d == d.d, f"unités incompatibles, {lien}")
            a, b = g.si, d.si
            unite_d = [t[1] for t in rd if t[0] == "unit"]
            fac = UNITES[unite_d[-1]][0] if unite_d else F(1)
        else:
            a, b, fac = g.brut, d.brut, F(1)
        stats["logarithmes"] += any(t == ("op", "㏒") for t in rg + rd)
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




def dix(x):
    """10 puissance x : exacte pour x entier, 60 chiffres sinon."""
    x = F(x)
    return F(10) ** int(x) if x.denominator == 1 else puiss(10, x)


# rappel du cours : relations et définitions
RAPPEL = boites(CORPS, "rappel")
ok(len(RAPPEL) == 1, "un seul rappel du cours")
RAPPEL = RAPPEL[0] if RAPPEL else ""
for morceau in ("- **pH** : $\\mathrm{pH} = -\\log\\left(\\dfrac{[\\mathrm{H_3O^+}]}{c^\\circ}\\right)$, avec $c^\\circ = 1$ mol/L ; inversement, "
                "$[\\mathrm{H_3O^+}] = c^\\circ \\times 10^{-\\mathrm{pH}}$. Quand le pH augmente d’une unité, $[\\mathrm{H_3O^+}]$ est divisée par $10$.",
                "- **Produit ionique de l’eau** : $[\\mathrm{H_3O^+}] \\times [\\mathrm{HO^-}] = K_e \\times (c^\\circ)^2$, avec $K_e = 1{,}0 \\times 10^{-14}$ "
                "à $25$ °C. Une solution est acide si $[\\mathrm{H_3O^+}] > [\\mathrm{HO^-}]$, c’est-à-dire si son pH est inférieur à $7$ à $25$ °C.",
                "son taux d’avancement final $\\tau = \\dfrac{x_f}{x_{\\max}}$ est inférieur à $1$. Pour un acide de concentration apportée $c$, "
                "$\\tau = \\dfrac{[\\mathrm{H_3O^+}]}{c}$ ; pour une base, $\\tau = \\dfrac{[\\mathrm{HO^-}]}{c}$.",
                "$K_A = \\dfrac{[\\mathrm{A^-}] \\times [\\mathrm{H_3O^+}]}{[\\mathrm{AH}] \\times c^\\circ}$ et $\\mathrm{p}K_A = -\\log K_A$.",
                "- **Prédominance** : $\\mathrm{pH} = \\mathrm{p}K_A + \\log\\left(\\dfrac{[\\mathrm{A^-}]}{[\\mathrm{AH}]}\\right)$ ; l’acide $\\mathrm{AH}$ "
                "prédomine si $\\mathrm{pH} < \\mathrm{p}K_A$, la base $\\mathrm{A^-}$ si $\\mathrm{pH} > \\mathrm{p}K_A$.",
                "- **Base forte** : une solution d’hydroxyde de sodium $(\\mathrm{Na^+} + \\mathrm{HO^-})$ de concentration $c$ contient $[\\mathrm{HO^-}] = c$."):
    ok(morceau in RAPPEL, f"rappel du cours : « {morceau[:50]} »")
KE_ = lire(1, r"\$K_e = " + NBS + r"\$ à \$25\$ °C", "Ke du rappel", ou=RAPPEL)
ok(KE_ == F(1, 10 ** 14) == FIG.KE, "produit ionique de l’eau à 25 °C")
ok(dix(-7) ** 2 == FIG.KE and lg(dix(-7)) == -7, "neutralité : pH 7 à 25 °C")

# Exercice 1 : le chaulage d'un lac
V1 = lire(1, r"Un petit lac contient \$V = " + NBS + r"\$ m³ d’eau\.", "volume du lac")
T1 = lire(1, r"Au laboratoire, à \$" + NB + r"\$ °C, le pH d’un échantillon vaut", "température")
PHI1 = lire(1, r"le pH d’un échantillon vaut \$" + NB + r"\$\. On veut", "pH avant le chaulage")
PHF1 = lire(1, r"On veut l’amener à \$" + NB + r"\$, une valeur que supportent la plupart des poissons\.", "pH visé")
KE1 = lire(1, r"Données : \$K_e = " + NBS + r"\$ à \$25\$ °C ;", "Ke")
M1 = lire(1, r"\$M\(\\mathrm\{CaCO_3\}\) = " + NB + r"\$ g/mol\.", "M(CaCO3)")
ok((V1, PHI1, PHF1, KE1, M1, T1) == (FIG.EX1_V_M3, FIG.EX1_PH_I, FIG.EX1_PH_F, FIG.KE, FIG.EX1_M, 25), "Ex1 : données ≠ figures.py")
ok(F(45, 10) <= PHI1 <= F(55, 10) and 6 <= PHF1 <= F(65, 10) and 10 ** 6 <= V1 <= 10 ** 7,
   "Ex1 : lac acidifié réel (pH 4,5 à 5,5), chaulage visant 6 à 6,5, petit lac de quelques millions de m³")
ok("Dans le sud de la Suède, les pluies acides des années 1970 ont fait baisser le pH de milliers de lacs" in EN[1]
   and "un bateau épand du calcaire en poudre, $\\mathrm{CaCO_3}$, qui consomme les ions oxonium de l’eau." in EN[1], "Ex1 : contexte du chaulage")
HI1 = arr_sci(dix(-PHI1), 1)
HF1 = arr_sci(dix(-PHF1), 1)
HO1 = arr_sci(KE1 / dix(-PHF1), 1)
RAP1 = dix(PHF1 - PHI1)
VL1 = V1 * 1000
N1 = arr_sci((HI1 - HF1) * VL1, 1)
NC1 = N1 / 2
MC1 = NC1 * M1
ok((HI1, HF1, HO1, VL1, N1, NC1, MC1) == (FIG.EX1_HI, FIG.EX1_HF, FIG.EX1_HO, FIG.EX1_V_L, FIG.EX1_N, FIG.EX1_N_CACO3, FIG.EX1_MASSE),
   "Ex1 : calculs de figures.py ≠ calculs refaits")
ok(arr(RAP1, 0) == 32 and HO1 < HF1 and PHF1 < 7 and arr_sci(dix(PHF1 - 14), 1) == HO1, "Ex1 : facteur 32, eau encore acide, [HO⁻] = 10^(pH − 14)")
ok(resultat(1, 1) == f"Avant le chaulage, l’eau du lac contient $[\\mathrm{{H_3O^+}}]_i \\approx {sci(HI1, 1)}$ mol/L d’ions oxonium.", "Ex1 Q1 : résultat")
ok(f"{{[\\mathrm{{H_3O^+}}]_i}} &= 10^{{-{fr(PHI1, 2)}}}\\ \\text{{mol/L}} \\\\\n&\\approx {sci(HI1, 1)}\\ \\text{{mol/L}}" in question(1, 1)
   and "Le pH est donné avec deux décimales : la concentration s’écrit avec deux chiffres significatifs." in question(1, 1)
   and "$-\\log\\left(\\dfrac{[\\mathrm{H_3O^+}]}{c^\\circ}\\right) = \\mathrm{pH}$ donne $\\dfrac{[\\mathrm{H_3O^+}]}{c^\\circ} = 10^{-\\mathrm{pH}}$" in question(1, 1),
   "Ex1 Q1 : calcul")
ok(f"Oublier le signe moins : $10^{{{fr(PHI1, 2)}}} \\approx {sci(arr_sci(dix(PHI1), 1), 1)}$ mol/L, une concentration absurde." in erreur(1, 1)
   and "Une solution de pH positif contient toujours moins de $1$ mol/L d’ions oxonium, car $10^{-\\mathrm{pH}}$ est alors inférieur à $1$." in erreur(1, 1)
   and dix(PHI1) > 1 and dix(-PHI1) < 1, "Ex1 Q1 : erreur fréquente")
ok(resultat(1, 2) == f"À pH ${fr(PHF1, 2)}$, $[\\mathrm{{H_3O^+}}]_f \\approx {sci(HF1, 1)}$ mol/L : le chaulage doit diviser la concentration en ions oxonium "
   f"par environ ${fr(arr(RAP1, 0))}$.", "Ex1 Q2 : résultat")
ok(f"{{[\\mathrm{{H_3O^+}}]_f}} &= 10^{{-{fr(PHF1, 2)}}}\\ \\text{{mol/L}} \\\\\n&\\approx {sci(HF1, 1)}\\ \\text{{mol/L}}" in question(1, 2)
   and f"&= \\dfrac{{10^{{-{fr(PHI1, 2)}}}}}{{10^{{-{fr(PHF1, 2)}}}}} \\\\\n&= 10^{{{fr(PHF1 - PHI1, 2)}}} \\approx {fr(arr(RAP1, 0))}" in question(1, 2),
   "Ex1 Q2 : calculs")
ok(f"divisée par ${fr(PHF1, 2)} - {fr(PHI1, 2)} = {fr(PHF1 - PHI1, 2)}$, ou par $\\dfrac{{{fr(PHF1, 2)}}}{{{fr(PHI1, 2)}}} \\approx "
   f"{fr(arr(PHF1 / PHI1, 1), 1)}$." in erreur(1, 2)
   and f"et ${fr(PHF1 - PHI1, 2)}$ unité la divise par $10^{{{fr(PHF1 - PHI1, 2)}}} \\approx {fr(arr(RAP1, 0))}$." in erreur(1, 2), "Ex1 Q2 : erreur fréquente")
ok(resultat(1, 3) == f"À pH ${fr(PHF1, 2)}$, $[\\mathrm{{HO^-}}] \\approx {sci(HO1, 1)}$ mol/L, moins que $[\\mathrm{{H_3O^+}}]_f$ : l’eau du lac ne sera pas neutre, "
   "mais légèrement acide.", "Ex1 Q3 : résultat")
ok(f"{{[\\mathrm{{HO^-}}]}} &= \\dfrac{{K_e \\times (c^\\circ)^2}}{{[\\mathrm{{H_3O^+}}]_f}} \\\\\n&= \\dfrac{{{sci(KE1, 1)}}}{{10^{{-{fr(PHF1, 2)}}}}}\\ \\text{{mol/L}} \\\\\n"
   f"&\\approx {sci(HO1, 1)}\\ \\text{{mol/L}}" in question(1, 3)
   and f"${sci(HF1, 1)} > {sci(HO1, 1)}$. Les ions oxonium restent majoritaires, comme l’indique $\\mathrm{{pH}} = {fr(PHF1, 2)} < 7$." in question(1, 3),
   "Ex1 Q3 : calcul et comparaison")
ok(f"$[\\mathrm{{HO^-}}] = 14 - {fr(PHF1, 2)} = {fr(14 - PHF1, 2)}$ mol/L, une concentration énorme. ${fr(14 - PHF1, 2)}$ n’est qu’un exposant : "
   f"$[\\mathrm{{HO^-}}] = 10^{{-{fr(14 - PHF1, 2)}}}$ mol/L $\\approx {sci(HO1, 1)}$ mol/L." in erreur(1, 3), "Ex1 Q3 : erreur fréquente")
ok(resultat(1, 4) == f"Il faut épandre au moins ${sci(MC1, 1)}$ g de calcaire, c’est-à-dire ${fr(MC1 / 10 ** 6, 1)}$ t. C’est un minimum : en pratique, on en "
   "épand davantage, car le calcaire se dissout lentement et d’autres acides, dissous dans l’eau, en consomment aussi.", "Ex1 Q4 : résultat")
ok(f"$V = {sci(V1, 1)}$ m³ $= {sci(VL1, 1)}$ L, car $1$ m³ $= 1\\,000$ L." in question(1, 4)
   and f"n &= ([\\mathrm{{H_3O^+}}]_i - [\\mathrm{{H_3O^+}}]_f) \\times V \\\\\n&= ({sci(HI1, 1)} - {sci(HF1, 1)}) \\\\\n&\\quad \\times {sci(VL1, 1)} \\\\\n"
       f"&\\approx {sci(N1, 1)}\\ \\text{{mol}}" in question(1, 4)
   and f"m &= \\dfrac{{n}}{{2}} \\times M = \\dfrac{{{sci(N1, 1)}}}{{2}} \\times {fr(M1)} \\\\\n&= {sci(MC1, 1)}\\ \\text{{g}}" in question(1, 4)
   and f"c’est-à-dire ${fr(MC1 / 10 ** 6, 1)}$ t." in question(1, 4)
   and "D’après l’équation, une mole de $\\mathrm{CaCO_3}$ consomme deux moles d’ions $\\mathrm{H_3O^+}$." in question(1, 4), "Ex1 Q4 : calculs")
ok(f"$n(\\mathrm{{CaCO_3}}) = n$ : ${sci(N1, 1)} \\times {fr(M1)} = {sci(N1 * M1, 1)}$ g, deux fois trop." in erreur(1, 4) and N1 * M1 == 2 * MC1,
   "Ex1 Q4 : erreur fréquente")

# Exercice 2 : l'acide propanoïque du pain de mie
C2 = lire(2, r"concentration apportée \$c = " + NBS + r"\$ mol/L : son pH vaut", "concentration apportée")
PH2 = lire(2, r"son pH vaut \$" + NB + r"\$\. Une solution d’acide chlorhydrique", "pH de S")
PHC2 = lire(2, r"de même concentration a un pH de \$" + NB + r"\$\.", "pH de l’acide chlorhydrique")
PKT2 = lire(2, r"les tables donnent \$\\mathrm\{p\}K_A = " + NB + r"\$ à \$25\$ °C", "pKa des tables")
PHD2 = lire(2, r"On dilue dix fois la solution \$S\$ : le pH vaut alors \$" + NB + r"\$\.", "pH après dilution")
ok((C2, PH2, PHC2, PKT2, PHD2) == (FIG.EX2_C, FIG.EX2_PH, FIG.EX2_PH_FORT, FIG.EX2_PKA_TABLE, FIG.EX2_PH_DIL) and FIG.EX2_DIL == 10, "Ex2 : données ≠ figures.py")
ok(PKT2 == F("4.87") and "code E280, ou son sel de calcium, le propanoate de calcium, code E282." in EN[2],
   "Ex2 : pKa réel de l’acide propanoïque (4,87), codes E280 et E282")


def h_faible(c, pka):
    """[H₃O⁺] d'un acide faible : h² / (c − h) = Ka (autoprotolyse de l'eau négligeable)."""
    ka = dix(-pka)
    return (-ka + rac(ka * ka + 4 * ka * c)) / 2


ok(arr(-lg(h_faible(C2, PKT2)), 2) == PH2 and arr(-lg(h_faible(C2 / 10, PKT2)), 2) == PHD2 and -lg(C2) == PHC2,
   "Ex2 : pH mesurés = pH recalculés avec le pKa des tables (acide faible) et pour l’acide chlorhydrique (acide fort)")
H2 = arr_sci(dix(-PH2), 2)
TAU2 = H2 / C2
AH2 = arr_sci(C2 - H2, 2)
KA2 = arr_sci(H2 ** 2 / AH2, 2)
PKA2 = arr(-lg(KA2), 2)
C2D = C2 / 10
H2D = arr_sci(dix(-PHD2), 2)
TAU2D = H2D / C2D
ok((H2, TAU2, AH2, KA2, PKA2, C2D, H2D, TAU2D) == (FIG.EX2_H, FIG.EX2_TAU, FIG.EX2_AH, FIG.EX2_KA, FIG.EX2_PKA, FIG.EX2_C_DIL, FIG.EX2_H_DIL, FIG.EX2_TAU_DIL),
   "Ex2 : calculs de figures.py ≠ calculs refaits")
ok(TAU2 < TAU2D < 1 and abs(PKA2 - PKT2) <= F(2, 100) and -lg(C2D) == PHC2 + 1, "Ex2 : acide faible, dilution, pKa proche des tables")
ok(resultat(2, 1) == "L’acide propanoïque cède un ion $\\mathrm{H^+}$ à l’eau :\n$$\n\\begin{aligned}\n&\\mathrm{C_2H_5COOH + H_2O} \\\\\n&\\quad \\rightleftarrows "
   "\\mathrm{C_2H_5COO^- + H_3O^+}\n\\end{aligned}\n$$\nLes couples sont $\\mathrm{C_2H_5COOH/C_2H_5COO^-}$ et $\\mathrm{H_3O^+/H_2O}$.", "Ex2 Q1 : résultat")
ok("Le couple de l’acide propanoïque est $\\mathrm{C_2H_5COOH/C_2H_5COO^-}$ : sa base conjuguée est l’ion propanoate. L’eau intervient comme base du couple "
   "$\\mathrm{H_3O^+/H_2O}$." in question(2, 1)
   and "La charge est conservée : $0 + 0 = 0$ à gauche et $-1 + 1 = 0$ à droite. La double flèche indique une réaction limitée, ce que confirme la question 2."
   in question(2, 1), "Ex2 Q1 : couples et charges")
ok("Écrire $\\mathrm{C_2H_5COOH \\rightleftarrows C_2H_5COO^- + H_3O^+}$ en oubliant l’eau : on compterait $6$ atomes d’hydrogène à gauche et $5 + 3 = 8$ à droite."
   in erreur(2, 1), "Ex2 Q1 : erreur fréquente")
ok(resultat(2, 2) == f"La solution $S$ contient $[\\mathrm{{H_3O^+}}] \\approx {sci(H2, 2)}$ mol/L. Le taux d’avancement final vaut $\\tau \\approx "
   f"{fr(arr(TAU2 * 100, 1), 1)}$ %, bien moins que $1$ : l’acide propanoïque est un acide faible. Un acide fort de même concentration réagit totalement, "
   f"d’où le pH de ${fr(PHC2, 2)}$ de l’acide chlorhydrique.", "Ex2 Q2 : résultat")
ok(f"{{[\\mathrm{{H_3O^+}}]}} &= 10^{{-{fr(PH2, 2)}}}\\ \\text{{mol/L}} \\\\\n&\\approx {sci(H2, 2)}\\ \\text{{mol/L}}" in question(2, 2)
   and f"\\tau &= \\dfrac{{[\\mathrm{{H_3O^+}}]}}{{c}} = \\dfrac{{{sci(H2, 2)}}}{{{sci(C2, 2)}}} \\\\\n&= {sci(TAU2, 2)}" in question(2, 2)
   and f"$\\tau < 1$ : la réaction avec l’eau est limitée. Environ ${fr(arr(TAU2 * 100, 1), 1)}$ % seulement des molécules d’acide ont cédé leur ion "
       "$\\mathrm{H^+}$." in question(2, 2) and TAU2 < 1
   and "$x_f = [\\mathrm{H_3O^+}] \\times V$ moles d’ions oxonium ; si elle était totale, elle en formerait $x_{\\max} = c \\times V$." in question(2, 2),
   "Ex2 Q2 : calculs")
ok(f"$\\dfrac{{{fr(PH2, 2)}}}{{{sci(C2, 2)}}} = {fr(PH2 / C2)}$, un taux d’avancement très supérieur à $1$, donc impossible." in erreur(2, 2), "Ex2 Q2 : erreur fréquente")
ok(resultat(2, 3) == f"$K_A \\approx {sci(KA2, 2)}$ et $\\mathrm{{p}}K_A \\approx {fr(PKA2, 2)}$, en accord avec la valeur des tables, ${fr(PKT2, 2)}$ : l’écart "
   "vient de l’arrondi du pH mesuré.", "Ex2 Q3 : résultat")
ok(f"$[\\mathrm{{A^-}}] = [\\mathrm{{H_3O^+}}] \\approx {sci(H2, 2)}$ mol/L et :" in question(2, 3)
   and f"{{[\\mathrm{{AH}}]}} &= {sci(C2, 2)} - {sci(H2, 2)} \\\\\n&\\approx {sci(AH2, 2)}\\ \\text{{mol/L}}" in question(2, 3)
   and f"&= \\dfrac{{({sci(H2, 2)})^2}}{{{sci(AH2, 2)}}} \\\\\n&\\approx {sci(KA2, 2)}" in question(2, 3)
   and f"puis $\\mathrm{{p}}K_A = -\\log({sci(KA2, 2)}) \\approx {fr(PKA2, 2)}$." in question(2, 3), "Ex2 Q3 : calculs")
ok(f"$\\log({sci(KA2, 2)}) \\approx -{fr(PKA2, 2)}$. Un $K_A$ inférieur à $1$ donne toujours un $\\mathrm{{p}}K_A$ positif, puisque "
   "$\\mathrm{p}K_A = -\\log K_A$." in erreur(2, 3) and KA2 < 1, "Ex2 Q3 : erreur fréquente")
ok(resultat(2, 4) == f"Après dilution, $\\tau' = {fr(TAU2D, 3)}$, c’est-à-dire ${fr(arr(TAU2D * 100, 0))}$ % : la réaction de l’acide faible avec l’eau progresse "
   f"quand on le dilue. Son pH n’augmente que de ${fr(PHD2 - PH2, 2)}$, contre ${fr(1, 2)}$ pour l’acide fort.", "Ex2 Q4 : résultat")
ok(f"$c' = \\dfrac{{c}}{{10}} = {sci(C2D, 2)}$ mol/L et contient $[\\mathrm{{H_3O^+}}]' = 10^{{-{fr(PHD2, 2)}}}$ mol/L $\\approx {sci(H2D, 2)}$ mol/L" in question(2, 4)
   and f"\\tau' = \\dfrac{{{sci(H2D, 2)}}}{{{sci(C2D, 2)}}} = {fr(TAU2D, 3)}" in question(2, 4)
   and f"passe de ${fr(arr(TAU2 * 100, 1), 1)}$ % à ${fr(arr(TAU2D * 100, 0))}$ %" in question(2, 4)
   and f"$[\\mathrm{{H_3O^+}}]$ passe de ${sci(C2, 2)}$ à ${sci(C2D, 2)}$ mol/L : le pH passe de ${fr(PHC2, 2)}$ à ${fr(PHC2 + 1, 2)}$, une hausse de "
       f"${fr(1, 2)}$." in question(2, 4)
   and f"${fr(PHD2, 2)} - {fr(PH2, 2)} = {fr(PHD2 - PH2, 2)}$ : la hausse est environ deux fois plus faible." in question(2, 4)
   and F(18, 10) < 1 / (PHD2 - PH2) < F(22, 10), "Ex2 Q4 : calculs")
ok(f"un pH de ${fr(PH2, 2)} + 1 = {fr(PH2 + 1, 2)}$ après dilution, alors qu’on mesure ${fr(PHD2, 2)}$." in erreur(2, 4), "Ex2 Q4 : erreur fréquente")

# Exercice 3 : l'acide urique et le pH de l'urine
PKA3 = lire(3, r"le couple \$\\mathrm\{AH/A\^-\}\$ a un \$\\mathrm\{p\}K_A\$ de \$" + NB + r"\$ à \$37\$ °C", "pKa")
PHA3 = lire(3, r"il lit \$\\mathrm\{pH\} = " + NB + r"\$\.", "pH avant le traitement")
PHB3 = lire(3, r"la bandelette indique \$\\mathrm\{pH\} = " + NB + r"\$\.", "pH après le traitement")
PHM3 = lire(3, r"Le médecin évite de dépasser \$\\mathrm\{pH\} = " + NB + r"\$, car", "pH maximal")
SEUIL3 = lire(3, r"Le médecin veut qu’au moins \$" + NB + r"\$ % de l’acide urique soit sous la forme d’ion urate", "seuil d’ion urate")
PHM3b = lire(3, r"sous la forme d’ion urate, sans dépasser \$\\mathrm\{pH\} = " + NB + r"\$\.", "pH maximal (question 4)")
ok((PKA3, PHA3, PHB3, PHM3, SEUIL3) == (FIG.EX3_PKA, FIG.EX3_PH_AVANT, FIG.EX3_PH_APRES, FIG.EX3_PH_MAX, FIG.EX3_SEUIL) and PHM3b == PHM3,
   "Ex3 : données ≠ figures.py")
ok(F(54, 10) <= PKA3 <= F(58, 10) and PHA3 < PKA3 < PHB3 < PHM3 and "L’acide urique, $\\mathrm{C_5H_4N_4O_3}$, noté $\\mathrm{AH}$" in EN[3],
   "Ex3 : pKa réel de l’acide urique (5,4 à 5,8), urine acide puis alcalinisée")
R3A = dix(PHA3 - PKA3)
R3Ar = arr(R3A, 2)
P3A = 1 / (1 + R3Ar)
R3B = dix(PHB3 - PKA3)
P3B = 1 / (1 + R3B)
RMIN = SEUIL3 / (100 - SEUIL3)
PHMIN3 = PKA3 + lg(RMIN)
ok(arr(P3A * 100, 0) == arr(100 / (1 + R3A), 0) == 76 and R3B == 10 and arr(P3B * 100, 1) == F("9.1") and RMIN == 9 and arr(PHMIN3, 2) == F("6.45"),
   "Ex3 : 76 %, rapport 10, 9,1 %, rapport 9, pH 6,45")
ok(abs(F(FIG.EX3_AH_AVANT) - 1 / (1 + R3A)) < F(1, 10 ** 9) and abs(F(FIG.EX3_AH_APRES) - P3B) < F(1, 10 ** 9) and abs(F(FIG.EX3_PH_MIN) - PHMIN3) < F(1, 10 ** 9),
   "Ex3 : calculs de figures.py ≠ calculs refaits")
ok(PHMIN3 < PHB3 < PHM3, "Ex3 : l’urine traitée est dans la zone visée")
ok(resultat(3, 1) == f"Avant le traitement, $\\mathrm{{pH}} = {fr(PHA3, 1)} < \\mathrm{{p}}K_A$ : l’acide urique $\\mathrm{{AH}}$, peu soluble, prédomine dans l’urine. "
   "C’est ce qui favorise les calculs.", "Ex3 Q1 : résultat")
ok(f"On gradue un axe en pH et on place $\\mathrm{{p}}K_A = {fr(PKA3, 1)}$ : à gauche, le domaine de l’acide urique $\\mathrm{{AH}}$ ; à droite, celui de l’ion "
   "urate $\\mathrm{A^-}$." in question(3, 1)
   and f"${fr(PHA3, 1)} < {fr(PKA3, 1)}$ : avant le traitement, le pH de l’urine est inférieur au $\\mathrm{{p}}K_A$, dans le domaine de $\\mathrm{{AH}}$."
   in question(3, 1), "Ex3 Q1 : diagramme")
ok(f"on conclurait que l’ion urate prédomine à $\\mathrm{{pH}} = {fr(PHA3, 1)}$." in erreur(3, 1)
   and f"${fr(PHA3, 1)} < {fr(PKA3, 1)}$ place l’urine du côté de $\\mathrm{{AH}}$." in erreur(3, 1), "Ex3 Q1 : erreur fréquente")
ok(resultat(3, 2) == f"À $\\mathrm{{pH}} = {fr(PHA3, 1)}$, $\\dfrac{{[\\mathrm{{A^-}}]}}{{[\\mathrm{{AH}}]}} \\approx {fr(R3Ar, 2)}$ : environ "
   f"${fr(arr(P3A * 100, 0))}$ % de l’acide urique est sous la forme $\\mathrm{{AH}}$, peu soluble.", "Ex3 Q2 : résultat")
ok(f"r = 10^{{{fr(PHA3, 1)} - {fr(PKA3, 1)}}} = 10^{{{fr(PHA3 - PKA3, 1)}}} \\approx {fr(R3Ar, 2)}" in question(3, 2)
   and f"\\dfrac{{1}}{{1 + {fr(R3Ar, 2)}}} \\approx {fr(arr(P3A, 2), 2)}" in question(3, 2)
   and f"L’acide urique est à ${fr(arr(P3A * 100, 0))}$ % sous la forme $\\mathrm{{AH}}$, et à ${fr(100 - arr(P3A * 100, 0))}$ % sous la forme d’ion urate, "
       f"car $100 - {fr(arr(P3A * 100, 0))} = {fr(100 - arr(P3A * 100, 0))}$." in question(3, 2)
   and "la proportion de $\\mathrm{AH}$ vaut $\\dfrac{1}{1 + r}$." in question(3, 2), "Ex3 Q2 : calculs")
ok(f"$\\dfrac{{[\\mathrm{{AH}}]}}{{[\\mathrm{{A^-}}]}} = 10^{{{fr(PHA3, 1)} - {fr(PKA3, 1)}}}$ : on trouverait $\\dfrac{{{fr(R3Ar, 2)}}}{{{fr(1 + R3Ar, 2)}}} "
   f"\\approx {fr(arr(R3Ar / (1 + R3Ar) * 100, 0))}$ % d’acide urique" in erreur(3, 2)
   and f"puisque ${fr(PHA3, 1)} < {fr(PKA3, 1)}$." in erreur(3, 2), "Ex3 Q2 : erreur fréquente")
ok(resultat(3, 3) == f"À $\\mathrm{{pH}} = {fr(PHB3, 1)}$, $\\dfrac{{[\\mathrm{{A^-}}]}}{{[\\mathrm{{AH}}]}} = {fr(R3B)}$ : il ne reste que "
   f"${fr(arr(P3B * 100, 1), 1)}$ % d’acide urique sous la forme $\\mathrm{{AH}}$, et l’ion urate, soluble, en représente ${fr(100 - arr(P3B * 100, 1), 1)}$ %. "
   "Le traitement protège des calculs.", "Ex3 Q3 : résultat")
ok(f"r = 10^{{{fr(PHB3, 1)} - {fr(PKA3, 1)}}} = 10^{{{fr(PHB3 - PKA3, 1)}}} = {fr(R3B)}" in question(3, 3)
   and f"$\\dfrac{{1}}{{1 + {fr(R3B)}}} = \\dfrac{{1}}{{{fr(1 + R3B)}}} \\approx {fr(arr(P3B, 3), 3)}$" in question(3, 3)
   and f"car $100 - {fr(arr(P3B * 100, 1), 1)} = {fr(100 - arr(P3B * 100, 1), 1)}$." in question(3, 3)
   and f"À $\\mathrm{{pH}} = {fr(PHA3, 1)}$, la courbe de $\\mathrm{{AH}}$ est à ${fr(arr(P3A * 100, 0))}$ % ; à $\\mathrm{{pH}} = {fr(PHB3, 1)}$, elle est descendue à "
       f"${fr(arr(P3B * 100, 1), 1)}$ %, et celle de l’ion urate est montée à ${fr(100 - arr(P3B * 100, 1), 1)}$ %." in question(3, 3)
   and f"les deux courbes se croisent à $50$ %, pour $\\mathrm{{pH}} = \\mathrm{{p}}K_A$." in question(3, 3), "Ex3 Q3 : calculs")
ok(f"avec $\\dfrac{{[\\mathrm{{A^-}}]}}{{[\\mathrm{{AH}}]}} = {fr(R3B)}$, croire que l’urine contient ${fr(R3B)}$ % d’ion urate." in erreur(3, 3)
   and f"$\\dfrac{{{fr(R3B)}}}{{{fr(1 + R3B)}}} \\approx {fr(arr(R3B / (1 + R3B), 3), 3)}$." in erreur(3, 3), "Ex3 Q3 : erreur fréquente")
ok(resultat(3, 4) == f"Le pH de l’urine doit être compris entre environ ${fr(arr(PHMIN3, 1), 1)}$ et ${fr(PHM3, 1)}$ : au-dessous de ${fr(arr(PHMIN3, 2), 2)}$, "
   f"l’ion urate ne représente pas ${fr(SEUIL3)}$ % de l’acide urique ; au-dessus de ${fr(PHM3, 1)}$, d’autres calculs risquent de se former.", "Ex3 Q4 : résultat")
ok(f"Au moins ${fr(SEUIL3)}$ % d’ion urate et au plus ${fr(100 - SEUIL3)}$ % d’acide urique, c’est un rapport $r$ d’au moins "
   f"$\\dfrac{{{fr(SEUIL3)}}}{{{fr(100 - SEUIL3)}}} = {fr(RMIN)}$." in question(3, 4)
   and f"\\mathrm{{pH}} = {fr(PKA3, 1)} + \\log {fr(RMIN)} \\approx {fr(arr(PHMIN3, 2), 2)}" in question(3, 4)
   and f"à partir de $\\mathrm{{pH}} = {fr(arr(PHMIN3, 2), 2)}$, l’ion urate représente au moins ${fr(SEUIL3)}$ % de l’acide urique." in question(3, 4)
   and f"le pH de l’urine doit être compris entre ${fr(arr(PHMIN3, 2), 2)}$ et ${fr(PHM3, 1)}$. En pratique, on vise un pH de ${fr(arr(PHMIN3, 1), 1)}$ à "
       f"${fr(PHM3, 1)}$." in question(3, 4), "Ex3 Q4 : calculs")
ok(f"Prendre ${fr(F(SEUIL3, 100), 2)}$ pour le rapport : ${fr(PKA3, 1)} + \\log {fr(F(SEUIL3, 100), 2)} \\approx {fr(arr(PKA3 + lg(F(SEUIL3, 100)), 2), 2)}$"
   in erreur(3, 4) and PKA3 + lg(F(SEUIL3, 100)) < PKA3
   and f"${fr(SEUIL3)}$ % d’ion urate pour ${fr(100 - SEUIL3)}$ % d’acide urique, c’est un rapport de ${fr(RMIN)}$, pas de ${fr(F(SEUIL3, 100), 2)}$."
   in erreur(3, 4), "Ex3 Q4 : erreur fréquente")

# Exercice 4 : le bain des bretzels (type bac)
W4 = lire(4, r"\$\(\\mathrm\{Na\^\+\} \+ \\mathrm\{HO\^-\}\)\$ à \$" + NB + r"\$ % en masse, de masse volumique", "pourcentage en masse")
RHO4 = lire(4, r"de masse volumique \$\\rho = " + NB + r"\$ g/mL\.", "masse volumique")
CC4 = lire(4, r"de concentration apportée \$c = " + NB + r"\$ mol/L a un pH de", "carbonate de sodium")
PHC4 = lire(4, r"mol/L a un pH de \$" + NB + r"\$ ; une solution de bicarbonate", "pH du carbonate")
PHB4 = lire(4, r"de bicarbonate de sodium non chauffé a un pH de \$" + NB + r"\$\.", "pH du bicarbonate")
KE4 = lire(4, r"\$K_e = " + NBS + r"\$ à \$25\$ °C ; \$M", "Ke")
M4 = lire(4, r"\$M\(\\mathrm\{NaOH\}\) = " + NB + r"\$ g/mol\.", "M(NaOH)")
PK41 = lire(4, r"de \$\\mathrm\{p\}K_\{A1\} = " + NB + r"\$, et", "pKa1")
PK42 = lire(4, r"de \$\\mathrm\{p\}K_\{A2\} = " + NB + r"\$\.", "pKa2")
ok((W4, RHO4, CC4, PHC4, PHB4, KE4, M4, PK41, PK42) == (FIG.EX4_W, FIG.EX4_RHO, FIG.EX4_C_CARB, FIG.EX4_PH_CARB, FIG.EX4_PH_BICARB, FIG.KE, FIG.EX4_M,
                                                         FIG.EX4_PKA1, FIG.EX4_PKA2), "Ex4 : données ≠ figures.py")
# réalité : soude à 4 % (ρ = 1,043 g/mL à 20 °C), pKa 6,35 et 10,33, pH du carbonate et du bicarbonate recalculés
ok(abs(RHO4 - F("1.043")) < F("0.005") and abs(PK41 - F("6.35")) <= F("0.05") and abs(PK42 - F("10.33")) <= F("0.05"), "Ex4 : masse volumique et pKa réels")
for pk2_ in (PK42, F("10.33")):
    kb_ = KE4 / dix(-pk2_)
    x_ = (-kb_ + rac(kb_ * kb_ + 4 * kb_ * CC4)) / 2
    ok(arr(14 + lg(x_), 1) == PHC4, f"Ex4 : pH du carbonate de sodium recalculé avec pKa2 = {float(pk2_)}")
ok(arr((F("6.35") + F("10.33")) / 2, 1) == PHB4, "Ex4 : pH du bicarbonate de sodium, (pKa1 + pKa2) / 2 avec les pKa réels")
MASSE4 = RHO4 * 1000
MN4 = W4 / 100 * MASSE4
C14 = MN4 / M4
H4 = arr_sci(KE4 / C14, 1)
PHS4 = arr(-lg(H4), 1)
HOC4 = KE4 / dix(-PHC4)
TAU4 = HOC4 / CC4
RAP4 = arr(dix(PHC4 - PK42), 0)
RAP4b = (CC4 - HOC4) / HOC4
HOB4 = arr_sci(KE4 / dix(-PHB4), 1)
Q41 = HOC4 / HOB4
Q42 = C14 / HOC4
ok((MASSE4, MN4, C14, HOC4, TAU4, HOB4) == (FIG.EX4_MASSE_1L, FIG.EX4_M_NAOH, FIG.EX4_C1, FIG.EX4_HO_CARB, FIG.EX4_TAU, FIG.EX4_HO_BICARB),
   "Ex4 : calculs de figures.py ≠ calculs refaits")
ok(PHS4 == arr(14 + lg(C14), 1) == 14 and RAP4 == 50 and RAP4b == 49 and Q41 == 5000 and Q42 == 104, "Ex4 : pH 14,0, rapports 50 et 49, facteurs 5 000 et 104")
ok(resultat(4, 1) == f"Le bain de soude contient $c_1 = {fr(C14, 2)}$ mol/L d’hydroxyde de sodium : son pH vaut environ ${fr(PHS4, 1)}$.", "Ex4 Q1 : résultat")
ok(f"$1$ L de bain pèse ${fr(RHO4, 2)} \\times 1\\,000 = {fr(MASSE4)}$ g, dont ${fr(W4 / 100, 3)} \\times {fr(MASSE4)} = {fr(MN4, 1)}$ g d’hydroxyde de sodium :"
   in question(4, 1)
   and f"c_1 = \\dfrac{{{fr(MN4, 1)}}}{{{fr(M4, 1)}}} = {fr(C14, 2)}\\ \\text{{mol/L}}" in question(4, 1)
   and f"$[\\mathrm{{HO^-}}] = c_1 = {fr(C14, 2)}$ mol/L, donc :" in question(4, 1)
   and f"&= \\dfrac{{{sci(KE4, 1)}}}{{{fr(C14, 2)}}}\\ \\text{{mol/L}} \\\\\n&\\approx {sci(H4, 1)}\\ \\text{{mol/L}}" in question(4, 1)
   and f"puis $\\mathrm{{pH}} = -\\log({sci(H4, 1)}) \\approx {fr(PHS4, 1)}$." in question(4, 1), "Ex4 Q1 : calculs")
ok(f"Lire ${fr(W4, 1)}$ % comme ${fr(W4, 1)}$ g par litre : on trouverait $\\dfrac{{{fr(W4, 1)}}}{{{fr(M4, 1)}}} = {fr(W4 / M4, 2)}$ mol/L, dix fois trop peu, et un "
   f"pH de ${fr(arr(14 + lg(W4 / M4), 1), 1)}$. ${fr(W4, 1)}$ % en masse, c’est ${fr(W4, 1)}$ g pour $100$ g de solution, et un litre de bain pèse "
   f"${fr(MASSE4)}$ g." in erreur(4, 1) and 9 < C14 / (W4 / M4) < 11, "Ex4 Q1 : erreur fréquente")
ok(resultat(4, 2) == f"$\\mathrm{{CO_3^{{2-}} + H_2O \\rightleftarrows HCO_3^- + HO^-}}$. Le taux d’avancement final vaut $\\tau = {sci(TAU4, 1)}$, c’est-à-dire "
   f"${fr(TAU4 * 100, 1)}$ % : la réaction est très limitée, l’ion carbonate est une base faible.", "Ex4 Q2 : résultat")
ok(f"À $\\mathrm{{pH}} = {fr(PHC4, 1)}$, $[\\mathrm{{H_3O^+}}] = 10^{{-{fr(PHC4, 1)}}}$ mol/L $= {sci(dix(-PHC4), 1)}$ mol/L, donc :" in question(4, 2)
   and f"&= \\dfrac{{{sci(KE4, 1)}}}{{{sci(dix(-PHC4), 1)}}} \\\\\n&= {sci(HOC4, 1)}\\ \\text{{mol/L}}" in question(4, 2)
   and f"puis $\\tau = \\dfrac{{{sci(HOC4, 1)}}}{{{fr(CC4, 2)}}} = {sci(TAU4, 1)}$." in question(4, 2)
   and "La charge est conservée : $-2 + 0 = -2$ à gauche et $-1 - 1 = -2$ à droite." in question(4, 2)
   and "Chaque ion $\\mathrm{HO^-}$ formé correspond à un ion carbonate qui a réagi : $\\tau = \\dfrac{[\\mathrm{HO^-}]}{c}$." in question(4, 2), "Ex4 Q2 : calculs")
ok(f"Calculer $\\tau$ avec $[\\mathrm{{H_3O^+}}]$ : $\\dfrac{{{sci(dix(-PHC4), 1)}}}{{{fr(CC4, 2)}}} = {sci(dix(-PHC4) / CC4, 1)}$, un taux presque nul." in erreur(4, 2),
   "Ex4 Q2 : erreur fréquente")
ok(resultat(4, 3) == f"L’ion $\\mathrm{{CO_3^{{2-}}}}$ prédomine dans la solution de carbonate de sodium, où il est environ ${fr(RAP4)}$ fois plus concentré que "
   "$\\mathrm{HCO_3^-}$ ; l’ion $\\mathrm{HCO_3^-}$ prédomine dans la solution de bicarbonate.", "Ex4 Q3 : résultat")
ok(f"Solution de carbonate de sodium : ${fr(PHC4, 1)} > {fr(PK42, 1)}$, l’ion $\\mathrm{{CO_3^{{2-}}}}$ prédomine. Solution de bicarbonate : "
   f"${fr(PK41, 1)} < {fr(PHB4, 1)} < {fr(PK42, 1)}$, l’ion $\\mathrm{{HCO_3^-}}$ prédomine." in question(4, 3)
   and f"&= 10^{{{fr(PHC4, 1)} - {fr(PK42, 1)}}} \\\\\n&= 10^{{{fr(PHC4 - PK42, 1)}}} \\approx {fr(RAP4)}" in question(4, 3)
   and f"$[\\mathrm{{HCO_3^-}}] = {sci(HOC4, 1)}$ mol/L, et il reste ${fr(CC4, 2)} - {fr(HOC4, 3)} = {fr(CC4 - HOC4, 2)}$ mol/L d’ions carbonate. Le quotient "
       f"vaut $\\dfrac{{{fr(CC4 - HOC4, 2)}}}{{{sci(HOC4, 1)}}} = {fr(RAP4b)}$ : les deux calculs concordent." in question(4, 3)
   and abs(RAP4 - RAP4b) <= 2, "Ex4 Q3 : comparaisons et rapport")
ok(f"$\\mathrm{{p}}K_{{A1}}$ : ${fr(PHC4, 1)} > {fr(PK41, 1)}$ ferait conclure que $\\mathrm{{HCO_3^-}}$ prédomine." in erreur(4, 3)
   and f"Au-dessus de $\\mathrm{{p}}K_{{A2}}$, l’ion $\\mathrm{{HCO_3^-}}$ cède à son tour un ion $\\mathrm{{H^+}}$ : il faut aussi comparer le pH à "
       f"${fr(PK42, 1)}$." in erreur(4, 3), "Ex4 Q3 : erreur fréquente")
ok(sorted(set(re.findall(r"K_\{A(\d)\}", CORPS))) == ["1", "2"] and set(re.findall(r"K_\{A(\d)\}", EN[4] + CO[4])) == {"1", "2"},
   "Ex4 : deux couples, pKA1 et pKA2")
ok(resultat(4, 4) == f"$[\\mathrm{{HO^-}}]$ vaut environ ${sci(HOB4, 1)}$ mol/L dans le bain de bicarbonate, ${sci(HOC4, 1)}$ mol/L dans le bain de carbonate et "
   f"${fr(C14, 2)}$ mol/L dans le bain de soude. Le chauffage rend le bain ${fr(Q41)}$ fois plus riche en ions $\\mathrm{{HO^-}}$, ce qui accélère le "
   f"brunissement ; la soude, encore ${fr(arr(Q42, -2))}$ fois plus concentrée, donne la croûte la plus brune, mais elle est corrosive.", "Ex4 Q4 : résultat")
ok(f"&= \\dfrac{{{sci(KE4, 1)}}}{{10^{{-{fr(PHB4, 1)}}}}}\\ \\text{{mol/L}} \\\\\n&\\approx {sci(HOB4, 1)}\\ \\text{{mol/L}}" in question(4, 4)
   and f"Le bain de carbonate contient $[\\mathrm{{HO^-}}] = {sci(HOC4, 1)}$ mol/L et le bain de soude ${fr(C14, 2)}$ mol/L :" in question(4, 4)
   and f"\\dfrac{{{sci(HOC4, 1)}}}{{{sci(HOB4, 1)}}} = {sci(Q41, 1)}" in question(4, 4) and f"\\dfrac{{{fr(C14, 2)}}}{{{sci(HOC4, 1)}}} = {fr(Q42)}" in question(4, 4)
   and f"Chauffer le bicarbonate multiplie la concentration en ions $\\mathrm{{HO^-}}$ par ${fr(Q41)}$ ; la soude en contient encore environ "
       f"${fr(arr(Q42, -2))}$ fois plus." in question(4, 4)
   and "deux unités de pH d’écart correspondent à un facteur $10^{2} = 100$." in question(4, 4), "Ex4 Q4 : calculs")
ok(f"$\\dfrac{{{fr(PHS4, 1)}}}{{{fr(PHC4, 1)}}} \\approx {fr(arr(PHS4 / PHC4, 1), 1)}$ ferait croire que la soude n’est que ${fr(arr(PHS4 / PHC4, 1), 1)}$ fois plus "
   f"basique que le carbonate. Deux unités de pH d’écart, ${fr(PHS4, 1)} - {fr(PHC4, 1)} = {fr(PHS4 - PHC4, 1)}$, correspondent à un facteur "
   f"$10^{{{fr(PHS4 - PHC4, 1)}}} = 100$ sur $[\\mathrm{{HO^-}}]$." in erreur(4, 4) and dix(PHS4 - PHC4) == 100 and abs(Q42 - 100) < 5, "Ex4 Q4 : erreur fréquente")
ok("**Document 1 : le bain de soude**" in EN[4] and "**Document 2 : le bicarbonate chauffé**" in EN[4] and "**Document 3 : données**" in EN[4]
   and "document 2" in EN[4] and "La soude est corrosive : on la manipule avec des gants et des lunettes de protection." in EN[4]
   and "Le carbonate de sodium n’est pas corrosif, seulement irritant pour les yeux." in EN[4], "Ex4 : documents et sécurité")

# grandeurs nommées : leur valeur dans chaque question, relue dans chaque relation qui les cite (hors erreur fréquente)
METHODES = [
    'Le pH et la concentration en ions oxonium sont liés par $\\mathrm{pH} = -\\log\\left(\\dfrac{[\\mathrm{H_3O^+}]}{c^\\circ}\\right)$. Pour remonter du pH à la concentration, on inverse cette relation : $[\\mathrm{H_3O^+}] = c^\\circ \\times 10^{-\\mathrm{pH}}$, avec $c^\\circ = 1$ mol/L.',
    'On calcule la nouvelle concentration de la même façon, puis le quotient des deux concentrations. Comme $[\\mathrm{H_3O^+}] = c^\\circ \\times 10^{-\\mathrm{pH}}$, chaque unité de pH gagnée divise la concentration par $10$.',
    'Le produit ionique de l’eau relie les deux concentrations : $[\\mathrm{H_3O^+}] \\times [\\mathrm{HO^-}] = K_e \\times (c^\\circ)^2$. Une solution est neutre si $[\\mathrm{H_3O^+}] = [\\mathrm{HO^-}]$, acide si $[\\mathrm{H_3O^+}] > [\\mathrm{HO^-}]$.',
    'Le calcaire doit consommer les ions oxonium en trop, $[\\mathrm{H_3O^+}]_i - [\\mathrm{H_3O^+}]_f$ par litre, dans tout le volume du lac exprimé en litres. D’après l’équation, une mole de $\\mathrm{CaCO_3}$ consomme deux moles d’ions $\\mathrm{H_3O^+}$.',
    'Un acide cède un ion $\\mathrm{H^+}$ à une base. Dans l’eau, l’acide propanoïque le cède à une molécule d’eau, base du couple $\\mathrm{H_3O^+/H_2O}$. On vérifie ensuite que l’équation conserve les éléments et les charges.',
    'Dans un volume $V$ de solution, la réaction forme $x_f = [\\mathrm{H_3O^+}] \\times V$ moles d’ions oxonium ; si elle était totale, elle en formerait $x_{\\max} = c \\times V$. Le taux d’avancement final vaut donc $\\tau = \\dfrac{[\\mathrm{H_3O^+}]}{c}$, en négligeant les ions oxonium apportés par l’eau.',
    'On note $\\mathrm{AH}$ l’acide propanoïque et $\\mathrm{A^-}$ l’ion propanoate. La réaction forme autant d’ions $\\mathrm{A^-}$ que d’ions $\\mathrm{H_3O^+}$, et l’acide restant a pour concentration $[\\mathrm{AH}] = c - [\\mathrm{H_3O^+}]$. On reporte ces valeurs dans $K_A$, puis $\\mathrm{p}K_A = -\\log K_A$.',
    'Diluer dix fois divise la concentration apportée par $10$. Pour un acide fort, $[\\mathrm{H_3O^+}]$ est aussi divisée par $10$ : le pH augmente d’une unité. Pour un acide faible, on calcule le nouveau taux d’avancement final pour savoir si la réaction a progressé.',
    'On compare le pH au $\\mathrm{p}K_A$ du couple : l’acide $\\mathrm{AH}$ prédomine si $\\mathrm{pH} < \\mathrm{p}K_A$, la base $\\mathrm{A^-}$ si $\\mathrm{pH} > \\mathrm{p}K_A$. Les deux formes ont la même concentration si $\\mathrm{pH} = \\mathrm{p}K_A$.',
    'La relation $\\mathrm{pH} = \\mathrm{p}K_A + \\log\\left(\\dfrac{[\\mathrm{A^-}]}{[\\mathrm{AH}]}\\right)$ donne le rapport $r = \\dfrac{[\\mathrm{A^-}]}{[\\mathrm{AH}]} = 10^{\\mathrm{pH} - \\mathrm{p}K_A}$. Pour une part d’acide urique $\\mathrm{AH}$, il y a $r$ parts d’ion urate : la proportion de $\\mathrm{AH}$ vaut $\\dfrac{1}{1 + r}$.',
    'On applique la même relation à $\\mathrm{pH} = 6{,}5$. Le diagramme de distribution donne les pourcentages de $\\mathrm{AH}$ et de $\\mathrm{A^-}$ en fonction du pH : les deux courbes se croisent à $50$ %, pour $\\mathrm{pH} = \\mathrm{p}K_A$.',
    'Au moins $90$ % d’ion urate et au plus $10$ % d’acide urique, c’est un rapport $r$ d’au moins $\\dfrac{90}{10} = 9$. La relation $\\mathrm{pH} = \\mathrm{p}K_A + \\log r$ donne alors le pH minimal.',
    'Un litre de bain a une masse $\\rho \\times V$, dont $4{,}0$ % d’hydroxyde de sodium : on en déduit la quantité de matière par litre. Base forte, l’hydroxyde de sodium libère tous ses ions $\\mathrm{HO^-}$ : $[\\mathrm{HO^-}] = c_1$. Le produit ionique de l’eau donne ensuite $[\\mathrm{H_3O^+}]$, puis le pH.',
    'La base $\\mathrm{CO_3^{2-}}$ capte un ion $\\mathrm{H^+}$ cédé par l’eau, acide du couple $\\mathrm{H_2O/HO^-}$. Le pH donne $[\\mathrm{H_3O^+}]$, puis $[\\mathrm{HO^-}]$ par le produit ionique de l’eau. Chaque ion $\\mathrm{HO^-}$ formé correspond à un ion carbonate qui a réagi : $\\tau = \\dfrac{[\\mathrm{HO^-}]}{c}$.',
    'Les trois espèces forment deux couples : $\\mathrm{HCO_3^-}$ est la base du premier et l’acide du second. Sur l’axe des pH, $\\mathrm{CO_2,H_2O}$ prédomine sous $\\mathrm{p}K_{A1}$, $\\mathrm{HCO_3^-}$ entre $\\mathrm{p}K_{A1}$ et $\\mathrm{p}K_{A2}$, $\\mathrm{CO_3^{2-}}$ au-dessus de $\\mathrm{p}K_{A2}$.',
    'On calcule $[\\mathrm{HO^-}]$ dans chaque bain, puis on compare les bains par les quotients de leurs concentrations, et non par leurs pH : deux unités de pH d’écart correspondent à un facteur $10^{2} = 100$.',
]
TITRES_ETAPES = [
    'Inverser la relation du pH',
    'Calculer la concentration',
    'La concentration visée',
    'Le quotient des concentrations',
    'Calculer la concentration en ions hydroxyde',
    'Comparer les deux concentrations',
    'La quantité d’ions oxonium à consommer',
    'La masse de calcaire',
    'Écrire les deux couples',
    'Écrire l’équation et la contrôler',
    'La concentration en ions oxonium',
    'Le taux d’avancement final',
    'Les concentrations à l’état final',
    'La constante d’acidité et le pKa',
    'Le nouveau taux d’avancement final',
    'Comparer les hausses du pH',
    'Tracer le diagramme',
    'Placer l’urine du patient',
    'Le rapport des concentrations',
    'Le pourcentage d’acide urique',
    'Le rapport et les pourcentages',
    'Placer les deux états sur le diagramme',
    'Le pH minimal',
    'Ajouter la limite du médecin',
    'La concentration du bain',
    'Le pH du bain',
    'L’équation de la réaction avec l’eau',
    'Le taux d’avancement final',
    'Placer les deux solutions',
    'Le rapport des concentrations',
    'Vérifier avec la question 2',
    'Le bain de bicarbonate non chauffé',
    'Comparer les trois bains',
]
QUESTIONS_POSEES = [
    '1. Calculer la concentration en ions oxonium de l’eau du lac avant le chaulage.',
    '2. Calculer cette concentration pour un pH de $6{,}20$. Par combien le chaulage doit-il diviser la concentration en ions oxonium ?',
    '3. Calculer la concentration en ions hydroxyde de l’eau à pH $6{,}20$. L’eau du lac sera-t-elle neutre ?',
    '4. Calculer la masse minimale de calcaire à épandre.',
    '1. Écrire l’équation de la réaction de l’acide propanoïque avec l’eau, en précisant les deux couples acide-base.',
    '2. Calculer $[\\mathrm{H_3O^+}]$ dans la solution $S$, puis le taux d’avancement final $\\tau$. L’acide propanoïque est-il un acide fort ou un acide faible ?',
    '3. Calculer la constante d’acidité $K_A$ du couple, puis son $\\mathrm{p}K_A$. Comparer à la valeur des tables.',
    '4. On dilue dix fois la solution $S$ : le pH vaut alors $3{,}96$. Calculer le nouveau taux d’avancement final. Comparer la hausse du pH à celle de la solution d’acide chlorhydrique diluée dix fois.',
    '1. Tracer le diagramme de prédominance du couple $\\mathrm{AH/A^-}$. Quelle forme prédomine dans l’urine du patient avant le traitement ?',
    '2. Calculer le rapport $\\dfrac{[\\mathrm{A^-}]}{[\\mathrm{AH}]}$ à $\\mathrm{pH} = 5{,}0$, puis le pourcentage de l’acide urique présent sous la forme $\\mathrm{AH}$.',
    '3. Calculer ce rapport et ce pourcentage à $\\mathrm{pH} = 6{,}5$. Placer les deux états de l’urine sur le diagramme de distribution du couple.',
    '4. Le médecin veut qu’au moins $90$ % de l’acide urique soit sous la forme d’ion urate, sans dépasser $\\mathrm{pH} = 7{,}0$. Dans quel intervalle doit se trouver le pH de l’urine ?',
    '1. Calculer la concentration $c_1$ en hydroxyde de sodium du bain de soude, puis son pH. L’hydroxyde de sodium est une base forte.',
    '2. L’ion carbonate $\\mathrm{CO_3^{2-}}$ est une base. Écrire l’équation de sa réaction avec l’eau, puis calculer le taux d’avancement final de cette réaction dans la solution de carbonate de sodium du document 2. Conclure.',
    '3. Tracer le diagramme de prédominance des espèces $\\mathrm{CO_2,H_2O}$, $\\mathrm{HCO_3^-}$ et $\\mathrm{CO_3^{2-}}$. Quelle espèce prédomine dans chacune des deux solutions du document 2 ? Calculer le rapport $\\dfrac{[\\mathrm{CO_3^{2-}}]}{[\\mathrm{HCO_3^-}]}$ dans la solution de carbonate de sodium.',
    '4. Calculer la concentration en ions hydroxyde de chacun des trois bains. Expliquer pourquoi on chauffe le bicarbonate, et pourquoi les boulangers préfèrent la soude.',
]
ok(re.findall(r"^::: methode\n(.*?)\n:::", CORPS, re.S | re.M) == METHODES, "méthodes ≠ attendues")
ok(re.findall(r"^::: etape (.*)$", CORPS, re.M) == TITRES_ETAPES, "titres des étapes ≠ attendus")
ok(re.findall(r"^(\d+\. .*)$", CORPS, re.M) == QUESTIONS_POSEES, "questions posées ≠ attendues")
ok(len(METHODES) == len(QUESTIONS_POSEES) == 16 and len(TITRES_ETAPES) >= 32, "16 méthodes, au moins 32 étapes, 16 questions")


def G_(v, u=None):
    if u is None:
        return Grandeur(F(v), F(v), None)
    fac, d = UNITES[u]
    return Grandeur(F(v) * fac, F(v), d)


VALEURS = {
    (1, 1): {}, (1, 2): {}, (1, 3): {},
    (1, 4): {"n": G_(N1, "mol"), "M": G_(M1, "gparmol"), "V": G_(VL1, "L")},
    (2, 1): {}, (2, 2): {"c": G_(C2, "molparL")}, (2, 3): {},
    (2, 4): {"c": G_(C2, "molparL"), "c'": G_(C2D, "molparL")},
    (3, 1): {}, (3, 2): {}, (3, 3): {}, (3, 4): {},
    (4, 1): {"c1": G_(C14, "molparL")}, (4, 2): {"c": G_(CC4, "molparL")}, (4, 3): {}, (4, 4): {},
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


CONVERSIONS = [(0, None), (1, None), (2, None), (10, None), (100, None), (1000, None), (1, "L"), (1000, "mL")]
NOMBRES = {
    1: deux((V1, "mcube"), (VL1, "L"), (1, "mcube"), (1000, "L"), (25, "degC"), (PHI1, None), (PHF1, None), (KE1, None), (M1, "gparmol"), (HI1, "molparL"),
            (HF1, "molparL"), (HO1, "molparL"), (arr_sci(dix(PHI1), 1), "molparL"), (1, "molparL"), (PHF1 - PHI1, None), (arr(PHF1 / PHI1, 1), None),
            (arr(RAP1, 0), None), (14, None), (14 - PHF1, "molparL"), (7, None), (N1, "mol"), (MC1, "g"), (N1 * M1, "g"), (1970, None)),
    2: deux((25, "degC"), (C2, "molparL"), (PH2, None), (PHC2, None), (PKT2, None), (PHD2, None), (6, None), (5, None), (3, None), (8, None), (H2, "molparL"),
            (TAU2, None), (arr(TAU2 * 100, 1), None), (PH2 / C2, None), (AH2, "molparL"), (KA2, None), (PKA2, None), (C2D, "molparL"), (H2D, "molparL"),
            (TAU2D, None), (arr(TAU2D * 100, 0), None), (PHC2 + 1, None), (PHD2 - PH2, None), (PH2 + 1, None)),
    3: deux((PKA3, None), (37, "degC"), (PHA3, None), (PHB3, None), (PHM3, None), (SEUIL3, None), (100 - SEUIL3, None), (abs(PHA3 - PKA3), None),
            (R3Ar, None), (arr(P3A, 2), None), (arr(P3A * 100, 0), None), (100 - arr(P3A * 100, 0), None), (1 + R3Ar, None), (50, None),
            (PHB3 - PKA3, None), (R3B, None), (1 + R3B, None), (arr(P3B, 3), None), (arr(P3B * 100, 1), None), (100 - arr(P3B * 100, 1), None),
            (arr(R3B / (1 + R3B), 3), None), (RMIN, None), (arr(PHMIN3, 2), None), (arr(PHMIN3, 1), None), (F(SEUIL3, 100), None),
            (arr(PKA3 + lg(F(SEUIL3, 100)), 2), None)),
    4: deux((W4, None), (W4, "g"), (RHO4, "gparmL"), (25, "degC"), (CC4, "molparL"), (PHC4, None), (PHB4, None), (KE4, None), (M4, "gparmol"), (PK41, None),
            (PK42, None), (MASSE4, "g"), (W4 / 100, None), (MN4, "g"), (C14, "molparL"), (H4, "molparL"), (PHS4, None), (W4 / M4, "molparL"),
            (arr(14 + lg(W4 / M4), 1), None), (100, "g"), (dix(-PHC4), "molparL"), (HOC4, "molparL"), (TAU4, None), (TAU4 * 100, None),
            (dix(-PHC4) / CC4, None), (PHC4 - PK42, None), (RAP4, None), (CC4 - HOC4, "molparL"), (RAP4b, None), (HOB4, "molparL"), (Q41, None),
            (Q42, None), (arr(PHS4 / PHC4, 1), None), (PHS4 - PHC4, None)),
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
    zone = re.sub(r"questions? \d(?: et \d)?|document \d|exercice \d|_\{A\d\}|E28\d", " ", zone)
    lus = 0
    for ligne in une_ligne(zone).splitlines():
        toks = jetons(ligne)
        for i_, t_ in enumerate(toks):
            if t_[0] != "num" or (i_ and toks[i_ - 1] == ("op", "^")):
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


LUS_MIN = {1: 91, 2: 81, 3: 127, 4: 119}
for k in sorted(EN):
    lus_ = inventaire(EN[k] + CO[k], NOMBRES[k], f"Ex{k}")
    ok(lus_ >= LUS_MIN[k], f"Ex{k} : {lus_} nombres relus")
# grandeurs écrites dans les corrigés : seulement celles dont la dimension est connue
for k in sorted(CO):
    for g_ in re.findall(r"(?<![\\\w{])([A-Za-z](?:_\{?\\?\w+(?:\{\w+\})?\}?)?'?)(?:\^2)?\s*&?=", CO[k]):
        ok(norm(g_).strip() in SYMB_DIM, f"Ex{k} : grandeur inconnue {g_}")
# classes citées : la Terminale seulement (la Seconde une fois, dans l'adresse des exercices sur la dilution)
for champ in ("titre", "titreSeo", "titreCourt", "description", "chapo", "resume", "theme"):
    classes = re.findall(r"\b(Seconde|2de|Première|1re|Terminale|Tle|\de)\b", INFO[champ])
    ok(set(classes) <= {"Terminale", "Tle"}, f"{champ} : classes citées {classes}")
LIENS = ("Les [exercices corrigés sur les titrages](/ressources-gratuites/exercices-corriges-physique-chimie/titrage-terminale/) appliquent ces relations à "
         "des courbes de pH, les [exercices corrigés sur la dilution](/ressources-gratuites/exercices-corriges-physique-chimie/dilution-seconde/) détaillent le "
         "facteur de dilution, utile à l’exercice 2, et le [formulaire des ions courants](/ressources-gratuites/physique-chimie/ions-courants/) donne les formules "
         "des ions carbonate et hydrogénocarbonate de l’exercice 4.")
ok(LIENS in CORPS, "paragraphe des liens : texte des liens")
ok(not re.findall(r"\b(Seconde|2de|Première|1re|\de)\b", CORPS.replace(LIENS, "")), "classes citées dans la page")
ok("deux fois trop." in CORPS and "dix fois trop peu" in CORPS and "la hausse est environ deux fois plus faible" in CORPS
   and "Il y a dix fois plus d’ion urate que d’acide urique" in CORPS and "dix parts d’ion urate pour une part d’acide urique" in CORPS,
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
    'chaulage-d-un-lac': ['calcaire $\\mathrm{CaCO_3}$ en poudre', '$V = 3{,}0 \\times 10^{6}$ m$^3$', 'pH de l’eau : $4{,}70$',
                          'objectif : pH $= 6{,}20$'],
    'ph-et-concentration-en-ions-oxonium': ['$3$', '$10^{-3}$', '$4$', '$10^{-4}$', '$5$', '$10^{-5}$', '$6$', '$10^{-6}$', '$7$', '$10^{-7}$',
                                            '$8$', '$10^{-8}$', 'pH', '$[\\mathrm{H_3O^+}]$ (mol/L)', 'eau du lac : pH $= 4{,}70$',
                                            '$[\\mathrm{H_3O^+}]_i = 10^{-4{,}70} \\approx 2{,}0 \\times 10^{-5}$ mol/L',
                                            '$\\div\\, 10$ quand le pH gagne $1$'],
    'concentration-divisee-par-32': ['avant : $[\\mathrm{H_3O^+}]_i \\approx 2{,}0 \\times 10^{-5}$ mol/L',
                                     'après : $[\\mathrm{H_3O^+}]_f \\approx 6{,}3 \\times 10^{-7}$ mol/L', 'barre environ $32$ fois plus courte'],
    'eau-du-lac-encore-acide': ['$0$', '$1$', '$2$', '$3$', '$4$', '$5$', '$6$', '$7$', '$8$', '$9$', '$10$', '$11$', '$12$', '$13$', '$14$', 'pH',
                                'acide', 'basique', 'eau chaulée : pH $= 6{,}20$', '$[\\mathrm{H_3O^+}]_f \\approx 6{,}3 \\times 10^{-7}$ mol/L',
                                '$[\\mathrm{HO^-}] \\approx 1{,}6 \\times 10^{-8}$ mol/L', 'barres à la même échelle'],
    'quantite-de-calcaire-necessaire': ['$1$ mol de $\\mathrm{CaCO_3}$ pour $2$ mol de $\\mathrm{H_3O^+}$',
                                        '$n = 5{,}8 \\times 10^{4}$ mol d’ions $\\mathrm{H_3O^+}$', '$\\div\\, 2$',
                                        '$n(\\mathrm{CaCO_3}) = 2{,}9 \\times 10^{4}$ mol', '$\\times\\, M$, avec $M = 100$ g/mol',
                                        '$m = 2{,}9 \\times 10^{6}$ g', 'c’est-à-dire $2{,}9$ t'],
    'ph-acide-propanoique-et-acide-chlorhydrique': ['$3{,}44$', 'pH-mètre', 'acide propanoïque', '$c = 1{,}00 \\times 10^{-2}$ mol/L', '$2{,}00$',
                                                    'pH-mètre', 'acide chlorhydrique', '$c = 1{,}00 \\times 10^{-2}$ mol/L'],
    'transfert-de-proton-acide-propanoique': ['acide propanoïque', '$\\mathrm{C_2H_5COO\\textcolor{cProton}{H}}$', 'eau', '$\\mathrm{H_2O}$',
                                              '$\\mathrm{H^+}$ cédé', '$\\mathrm{C_2H_5COOH + H_2O \\rightleftarrows C_2H_5COO^- + H_3O^+}$',
                                              'double flèche : réaction limitée'],
    'taux-d-avancement-acide-propanoique': ['acide chlorhydrique : $\\tau = 1$', 'acide propanoïque : $\\tau \\approx 3{,}6$ \\%',
                                            'longueur d’une barre : $x_{\\max}$, réaction totale'],
    'concentrations-a-l-equilibre': ['$[\\mathrm{AH}] \\approx 9{,}64 \\times 10^{-3}$ mol/L',
                                     '$[\\mathrm{A^-}] \\approx 3{,}63 \\times 10^{-4}$ mol/L',
                                     '$[\\mathrm{H_3O^+}] \\approx 3{,}63 \\times 10^{-4}$ mol/L',
                                     '$K_A \\approx 1{,}37 \\times 10^{-5}$ et $\\mathrm{p}K_A \\approx 4{,}86$'],
    'effet-de-la-dilution-sur-le-ph': ['$1{,}5$', '$2$', '$2{,}5$', '$3$', '$3{,}5$', '$4$', '$4{,}5$', 'pH', 'acide chlorhydrique : $+1{,}00$',
                                       'acide propanoïque : $+0{,}52$', '$\\tau$ : $3{,}6$ \\% $\\rightarrow$ $11$ \\%'],
    'bandelette-urinaire': ['$5{,}0$', '$5{,}5$', '$6{,}0$', '$6{,}5$', '$7{,}0$', '$7{,}5$', '$8{,}0$', 'échelle de couleurs du flacon (pH)',
                            'bandelette du patient : zone réactive à gauche'],
    'diagramme-de-predominance-acide-urique': ['$4$', '$5$', '$6$', '$7$', '$8$', 'pH', '$\\mathrm{p}K_A = 5{,}5$', '$\\mathrm{AH}$',
                                               '$\\mathrm{A^-}$', 'urine avant le traitement : pH $= 5{,}0$'],
    'acide-urique-et-urate-a-ph-5': ['$\\mathrm{AH}$ : $76$ \\%', '$\\mathrm{A^-}$ : $24$ \\%', 'tout l’acide urique, à pH $= 5{,}0$',
                                     '$\\dfrac{[\\mathrm{A^-}]}{[\\mathrm{AH}]} \\approx 0{,}32$'],
    'diagramme-de-distribution-acide-urique': ['$3$', '$4$', '$5$', '$6$', '$7$', '$8$', '$0$', '$20$', '$40$', '$60$', '$80$', '$100$', 'pH', '\\%',
                                               '$\\mathrm{AH}$', '$\\mathrm{A^-}$', '$\\mathrm{p}K_A = 5{,}5$', '$76$ \\%', '$9{,}1$ \\%',
                                               '$90{,}9$ \\%'],
    'ph-urinaire-vise': ['$5$', '$6$', '$7$', '$8$', '$6{,}45$', 'pH', 'moins de $90$ \\% d’urate', 'risque de calculs', 'de phosphate',
                         'pH visé : de $6{,}45$ à $7{,}0$'],
    'trois-bains-pour-bretzels': ['bain de soude', '$\\mathrm{NaOH}$ à $4{,}0$ \\%', 'carbonate', '$0{,}50$ mol/L', 'pH $= 12{,}0$', 'bicarbonate',
                                  'non chauffé', 'pH $= 8{,}3$'],
    'concentration-du-bain-de-soude': ['eau', '$1$ L de bain : $1\\,040$ g', 'hydroxyde de sodium : $41{,}6$ g, c’est-à-dire $4{,}0$ \\%',
                                       '$c_1 = \\dfrac{41{,}6}{40{,}0} = 1{,}04$ mol/L', '$\\mathrm{pH} \\approx 14{,}0$'],
    'taux-d-avancement-ion-carbonate': ['ions $\\mathrm{CO_3^{2-}}$ introduits : $0{,}50$ mol/L',
                                        'ayant réagi : $1{,}0 \\times 10^{-2}$ mol/L, $\\tau = 2{,}0$ \\%',
                                        '$\\mathrm{CO_3^{2-} + H_2O \\rightleftarrows HCO_3^- + HO^-}$'],
    'diagramme-de-predominance-ions-carbonate': ['$5$', '$7$', '$9$', '$11$', '$13$', 'pH', '$\\mathrm{p}K_{A1} = 6{,}4$',
                                                 '$\\mathrm{p}K_{A2} = 10{,}3$', '$\\mathrm{CO_2,H_2O}$', '$\\mathrm{HCO_3^-}$',
                                                 '$\\mathrm{CO_3^{2-}}$', 'bicarbonate : pH $= 8{,}3$', 'carbonate : pH $= 12{,}0$'],
    'ions-hydroxyde-dans-les-trois-bains': ['$10^{-6}$', '$10^{-4}$', '$10^{-2}$', '$1$', '$[\\mathrm{HO^-}]$ en mol/L', '$2{,}0 \\times 10^{-6}$',
                                            'bicarbonate', '$1{,}0 \\times 10^{-2}$', 'carbonate', '$1{,}04$', 'soude', '$\\times\\, 5\\,000$',
                                            '$\\times\\, 104$'],
    'carte-exercices-ph-acides-bases': ['pH et acides-bases', 'Exercices corrigés · Terminale', 'Le chaulage d’un lac acidifié',
                                        'L’acide propanoïque du pain de mie', 'L’acide urique et le pH de l’urine',
                                        'Type bac : le bain des bretzels'],
}
ok(list(TEXTES) == noms_fig, "figures : liste ou ordre ≠ TEXTES")
for nom, attendus in TEXTES.items():
    ok(textes(code.get(nom, "")) == attendus, f"{nom} : textes du schéma ≠ attendus ({textes(code.get(nom, ''))[:4]}…)")
T_ = TEXTES
ok(f"$V = {sci(V1, 1)}$ m$^3$" in T_["chaulage-d-un-lac"] and f"pH de l’eau : ${fr(PHI1, 2)}$" in T_["chaulage-d-un-lac"]
   and f"objectif : pH $= {fr(PHF1, 2)}$" in T_["chaulage-d-un-lac"]
   and f"$[\\mathrm{{H_3O^+}}]_i = 10^{{-{fr(PHI1, 2)}}} \\approx {sci(HI1, 1)}$ mol/L" in T_["ph-et-concentration-en-ions-oxonium"]
   and f"eau du lac : pH $= {fr(PHI1, 2)}$" in T_["ph-et-concentration-en-ions-oxonium"]
   and f"avant : $[\\mathrm{{H_3O^+}}]_i \\approx {sci(HI1, 1)}$ mol/L" in T_["concentration-divisee-par-32"]
   and f"après : $[\\mathrm{{H_3O^+}}]_f \\approx {sci(HF1, 1)}$ mol/L" in T_["concentration-divisee-par-32"]
   and f"barre environ ${fr(arr(RAP1, 0))}$ fois plus courte" in T_["concentration-divisee-par-32"]
   and f"eau chaulée : pH $= {fr(PHF1, 2)}$" in T_["eau-du-lac-encore-acide"] and f"$[\\mathrm{{H_3O^+}}]_f \\approx {sci(HF1, 1)}$ mol/L" in T_["eau-du-lac-encore-acide"]
   and f"$[\\mathrm{{HO^-}}] \\approx {sci(HO1, 1)}$ mol/L" in T_["eau-du-lac-encore-acide"]
   and T_["quantite-de-calcaire-necessaire"][1::2] == [f"$n = {sci(N1, 1)}$ mol d’ions $\\mathrm{{H_3O^+}}$", f"$n(\\mathrm{{CaCO_3}}) = {sci(NC1, 1)}$ mol",
                                                       f"$m = {sci(MC1, 1)}$ g"]
   and T_["quantite-de-calcaire-necessaire"][2::2][:2] == ["$\\div\\, 2$", f"$\\times\\, M$, avec $M = {fr(M1)}$ g/mol"]
   and T_["quantite-de-calcaire-necessaire"][-1] == f"c’est-à-dire ${fr(MC1 / 10 ** 6, 1)}$ t"
   and [t_ for t_ in T_["ph-acide-propanoique-et-acide-chlorhydrique"] if re.fullmatch(r"\$\d\{,\}\d\d\$", t_)] == [f"${fr(PH2, 2)}$", f"${fr(PHC2, 2)}$"]
   and T_["ph-acide-propanoique-et-acide-chlorhydrique"].count(f"$c = {sci(C2, 2)}$ mol/L") == 2
   and f"acide propanoïque : $\\tau \\approx {fr(arr(TAU2 * 100, 1), 1)}$ \\%" in T_["taux-d-avancement-acide-propanoique"]
   and f"$[\\mathrm{{AH}}] \\approx {sci(AH2, 2)}$ mol/L" in T_["concentrations-a-l-equilibre"]
   and f"$[\\mathrm{{A^-}}] \\approx {sci(H2, 2)}$ mol/L" in T_["concentrations-a-l-equilibre"]
   and f"$[\\mathrm{{H_3O^+}}] \\approx {sci(H2, 2)}$ mol/L" in T_["concentrations-a-l-equilibre"]
   and f"$K_A \\approx {sci(KA2, 2)}$ et $\\mathrm{{p}}K_A \\approx {fr(PKA2, 2)}$" in T_["concentrations-a-l-equilibre"]
   and f"acide chlorhydrique : $+{fr(1, 2)}$" in T_["effet-de-la-dilution-sur-le-ph"]
   and f"acide propanoïque : $+{fr(PHD2 - PH2, 2)}$" in T_["effet-de-la-dilution-sur-le-ph"]
   and f"$\\tau$ : ${fr(arr(TAU2 * 100, 1), 1)}$ \\% $\\rightarrow$ ${fr(arr(TAU2D * 100, 0))}$ \\%" in T_["effet-de-la-dilution-sur-le-ph"]
   and f"$\\mathrm{{p}}K_A = {fr(PKA3, 1)}$" in T_["diagramme-de-predominance-acide-urique"]
   and f"urine avant le traitement : pH $= {fr(PHA3, 1)}$" in T_["diagramme-de-predominance-acide-urique"]
   and f"$\\mathrm{{AH}}$ : ${fr(arr(P3A * 100, 0))}$ \\%" in T_["acide-urique-et-urate-a-ph-5"]
   and f"$\\mathrm{{A^-}}$ : ${fr(100 - arr(P3A * 100, 0))}$ \\%" in T_["acide-urique-et-urate-a-ph-5"]
   and f"$\\dfrac{{[\\mathrm{{A^-}}]}}{{[\\mathrm{{AH}}]}} \\approx {fr(R3Ar, 2)}$" in T_["acide-urique-et-urate-a-ph-5"]
   and f"tout l’acide urique, à pH $= {fr(PHA3, 1)}$" in T_["acide-urique-et-urate-a-ph-5"]
   and [f"${fr(arr(P3A * 100, 0))}$ \\%", f"${fr(arr(P3B * 100, 1), 1)}$ \\%", f"${fr(100 - arr(P3B * 100, 1), 1)}$ \\%"]
       == [t_ for t_ in T_["diagramme-de-distribution-acide-urique"] if t_.endswith("$ \\%")]
   and f"$\\mathrm{{p}}K_A = {fr(PKA3, 1)}$" in T_["diagramme-de-distribution-acide-urique"]
   and f"pH visé : de ${fr(arr(PHMIN3, 2), 2)}$ à ${fr(PHM3, 1)}$" in T_["ph-urinaire-vise"] and f"${fr(arr(PHMIN3, 2), 2)}$" in T_["ph-urinaire-vise"]
   and f"moins de ${fr(SEUIL3)}$ \\% d’urate" in T_["ph-urinaire-vise"]
   and f"$\\mathrm{{NaOH}}$ à ${fr(W4, 1)}$ \\%" in T_["trois-bains-pour-bretzels"] and f"${fr(CC4, 2)}$ mol/L" in T_["trois-bains-pour-bretzels"]
   and f"pH $= {fr(PHC4, 1)}$" in T_["trois-bains-pour-bretzels"] and f"pH $= {fr(PHB4, 1)}$" in T_["trois-bains-pour-bretzels"]
   and f"$1$ L de bain : ${fr(MASSE4)}$ g" in T_["concentration-du-bain-de-soude"]
   and f"hydroxyde de sodium : ${fr(MN4, 1)}$ g, c’est-à-dire ${fr(W4, 1)}$ \\%" in T_["concentration-du-bain-de-soude"]
   and f"$c_1 = \\dfrac{{{fr(MN4, 1)}}}{{{fr(M4, 1)}}} = {fr(C14, 2)}$ mol/L" in T_["concentration-du-bain-de-soude"]
   and f"$\\mathrm{{pH}} \\approx {fr(PHS4, 1)}$" in T_["concentration-du-bain-de-soude"]
   and f"ions $\\mathrm{{CO_3^{{2-}}}}$ introduits : ${fr(CC4, 2)}$ mol/L" in T_["taux-d-avancement-ion-carbonate"]
   and f"ayant réagi : ${sci(HOC4, 1)}$ mol/L, $\\tau = {fr(TAU4 * 100, 1)}$ \\%" in T_["taux-d-avancement-ion-carbonate"]
   and [f"$\\mathrm{{p}}K_{{A1}} = {fr(PK41, 1)}$", f"$\\mathrm{{p}}K_{{A2}} = {fr(PK42, 1)}$"]
       == [t_ for t_ in T_["diagramme-de-predominance-ions-carbonate"] if "K_{A" in t_]
   and f"bicarbonate : pH $= {fr(PHB4, 1)}$" in T_["diagramme-de-predominance-ions-carbonate"]
   and f"carbonate : pH $= {fr(PHC4, 1)}$" in T_["diagramme-de-predominance-ions-carbonate"]
   and [f"${sci(HOB4, 1)}$", f"${sci(HOC4, 1)}$", f"${fr(C14, 2)}$"] == T_["ions-hydroxyde-dans-les-trois-bains"][5:11:2]
   and [f"$\\times\\, {fr(Q41)}$", f"$\\times\\, {fr(Q42)}$"] == T_["ions-hydroxyde-dans-les-trois-bains"][-2:], "textes des schémas ≠ valeurs recalculées")
# les images des énoncés ne donnent pas les réponses
REPONSES = {
    "chaulage-d-un-lac": ["2,0", "2{,}0", "6,3", "6{,}3", "1,6", "1{,}6", "32", "5,8", "5{,}8", "2,9", "2{,}9", "neutre", "acide", "10^{-5}", "10⁻⁵"],
    "ph-acide-propanoique-et-acide-chlorhydrique": ["3,63", "3{,}63", "3,6", "3{,}6", "faible", "fort", "\\tau", "τ", "K_A", "4,86", "4{,}86", "1,37",
                                                    "1{,}37", "0,110", "0{,}110", "11", "propanoate"],
    "bandelette-urinaire": ["AH", "A^-", "A⁻", "urate", "76", "24", "0,32", "0{,}32", "prédomine", "9,1", "9{,}1", "90,9", "90{,}9", "6,45", "6{,}45"],
    "trois-bains-pour-bretzels": ["1,04 mol", "1{,}04$ mol", "14,0", "14{,}0", "2,0", "2{,}0", "50", "5 000", "5\\,000", "104", "faible", "HCO", "forte"],
}
for nom, reps in REPONSES.items():
    tout = " ".join(textes(code.get(nom, ""))) + " " + next((f["alt"] for f in INFO["figures"] if f["nom"] == nom), "")
    for rep in reps:
        ok(not re.search(rf"(?<![\w,{{}}]){re.escape(rep)}(?![\w,{{}}])", tout), f"{nom} : l’énoncé donne une réponse ({rep})")
    ok("otGreenDark" not in code.get(nom, "otGreenDark") and "otGreen!" not in code.get(nom, ""), f"{nom} : pas de réponse en vert dans l’énoncé")

# --- Ex1 : le lac (bateau à la surface, poudre qui tombe vers l'eau)
c1 = code.get("chaulage-d-un-lac", "")
poudre = [c_ for c_ in cercles(c1) if c_[0] == "cCalcaire"]
ok(len(poudre) >= 8 and all(2.4 < y < 3.05 for _, _, y, _ in poudre) and "(0.8,2.4) .. controls (2.0,0.2) and (6.0,0.2) .. (7.2,2.4)" in c1,
   "lac : cuvette remplie jusqu’à la surface, poudre entre le bateau et l’eau")
# --- Ex1 Q1 : axe des pH (1,1 cm par unité) et concentrations 10^(−pH)
c2 = code.get("ph-et-concentration-en-ions-oxonium", "")
X2 = lambda p: (float(p) - 3) * 1.1                                   # noqa: E731
graduations(c2, "axe des pH", [(p, f"${p}$") for p in range(3, 9)], X2, y=0.14, ancre="south")
graduations(c2, "axe des concentrations", [(p, f"$10^{{-{p}}}$") for p in range(3, 9)], X2)
f2_ = fleches(c2, "otGreenDark")
ok(len(f2_) == 1 and proche(f2_[0][1], X2(PHI1)) and proche(f2_[0][3], X2(PHI1)) and f2_[0][2] > f2_[0][4], "axe des pH : flèche au pH du lac")
ok([(round(s_[1] / 1.1 + 3, 3), round(s_[3] / 1.1 + 3, 3)) for s_ in cotes(c2)] == [(6.0, 7.0)], "axe des pH : une unité de pH entre les bouts de la cote ÷ 10")
# --- Ex1 Q2 : barres à la même échelle (6 cm pour la concentration avant)
c3 = code.get("concentration-divisee-par-32", "")
b3 = pleins(c3, "cOxonium!30")
ok(len(b3) == 2 and all(proche(r_[1], 0) for r_ in b3) and proche(b3[0][3], 6.0) and proche(b3[1][3], 6.0 / RAP1, 0.0011), "barres : rapport 10^1,50 des concentrations")
# --- Ex1 Q3 : domaines acide et basique (0,5 cm par unité de pH), barres de [H₃O⁺] et [HO⁻] à la même échelle
c4 = code.get("eau-du-lac-encore-acide", "")
za, zb = pleins(c4, "cOxonium!22"), pleins(c4, "cHydroxyde!20")
ok(len(za) == len(zb) == 1 and proche(za[0][1], 0) and proche(za[0][3], 3.5) and proche(zb[0][1], 3.5) and proche(zb[0][3], 7.0), "neutralité : frontière à pH 7")
graduations(c4, "axe des pH (0 à 14)", [(p, f"${p}$") for p in range(15)], lambda p: p * 0.5)
f4_ = fleches(c4, "otGreenDark")
ok(len(f4_) == 1 and proche(f4_[0][1], float(PHF1) * 0.5) and f4_[0][1] < 3.5, "neutralité : flèche à pH 6,20, côté acide")
bh, bo = pleins(c4, "cOxonium!30"), pleins(c4, "cHydroxyde!30")
ok(len(bh) == len(bo) == 1 and proche(bh[0][3], 6.0) and proche(bo[0][3], 6.0 * KE1 / dix(-PHF1) ** 2, 0.0011), "neutralité : barres de [H₃O⁺] et [HO⁻] à l’échelle")
# --- Ex2 : deux béchers de même volume, chacun avec son pH-mètre
c6 = code.get("ph-acide-propanoique-et-acide-chlorhydrique", "")
liq6 = [r_ for r_ in rectangles(c6) if r_[0] in ("cPropanoique!22", "cChlorhydrique!22")]
ok([r_[0] for r_ in liq6] == ["cPropanoique!22", "cChlorhydrique!22"] and proche(liq6[0][4], liq6[1][4]) and proche(liq6[0][3] - liq6[0][1], liq6[1][3] - liq6[1][1]),
   "béchers : même volume de solution")
n_p, n_c = noeud(c6, f"${fr(PH2, 2)}$"), noeud(c6, f"${fr(PHC2, 2)}$")
ok(proche(n_p[1], noeud(c6, "acide propanoïque")[1]) and proche(n_c[1], noeud(c6, "acide chlorhydrique")[1]), "béchers : chaque pH au-dessus de sa solution")
# --- Ex2 Q1 : l'ion H⁺ du groupe COOH passe à la molécule d'eau
c7 = code.get("transfert-de-proton-acide-propanoique", "")
m7 = re.search(r"\\draw\[cProton, [^\]]*Stealth\[[^\]]*\]\}\] \(([\d.]+),([\d.]+)\) \.\. controls [^;]* \(([\d.]+),([\d.]+)\);", c7)
ok(m7 is not None and 0 < float(m7.group(1)) < 4.3 and 1.45 < float(m7.group(2)) < 2.75 and 4.9 < float(m7.group(3)) < 7.3 and float(m7.group(4)) >= 2.75,
   "transfert : flèche de l’acide propanoïque vers la molécule d’eau")
# --- Ex2 Q2 : taux d'avancement (6 cm pour l'avancement maximal)
c8 = code.get("taux-d-avancement-acide-propanoique", "")
ok(len(pleins(c8, "cPropanoique")) == 1 and proche(pleins(c8, "cPropanoique")[0][3], 6 * dix(-PH2) / C2, 0.0011)
   and proche(pleins(c8, "cChlorhydrique!35")[0][3], 6.0), "taux d’avancement : barres à l’échelle")
# --- Ex2 Q3 : concentrations à l'état final (6 cm pour c)
c9 = code.get("concentrations-a-l-equilibre", "")
b9 = pleins(c9, "cPropanoique!35") + pleins(c9, "cPropanoate!40") + pleins(c9, "cProton!30")
ok(len(b9) == 3 and all(proche(r_[1], 0) and proche(r_[3], 6 * v_ / C2, 0.0011) for r_, v_ in zip(b9, (AH2, H2, H2))), "concentrations : barres à l’échelle")
# --- Ex2 Q4 : dilution (2 cm par unité de pH, origine pH 1,5)
c10 = code.get("effet-de-la-dilution-sur-le-ph", "")
X10 = lambda p: (float(p) - 1.5) * 2                                  # noqa: E731
graduations(c10, "dilution", [(F(15 + 5 * i, 10), f"${fr(F(15 + 5 * i, 10), 1 if (15 + 5 * i) % 10 else 0)}$") for i in range(7)], X10)
fl10 = [(s_[0].split(",")[0], round(s_[1] / 2 + 1.5, 3), round(s_[3] / 2 + 1.5, 3)) for s_ in fleches(c10, "cChlorhydrique") + fleches(c10, "cPropanoique")]
ok(fl10 == [("cChlorhydrique", float(PHC2), float(PHC2 + 1)), ("cPropanoique", float(PH2), float(PHD2))], "dilution : flèches du pH avant au pH après")
# --- Ex3 : bandelette (cases de 0,5 en 0,5) ; la zone réactive a la couleur de la case du pH lu
c11 = code.get("bandelette-urinaire", "")
cases = [r_ for r_ in rectangles(c11) if proche(r_[2], 0) and proche(r_[4], 0.75)]
lab = {n_[3]: n_[1] for n_ in noeuds(c11) if re.fullmatch(r"\$\d\{,\}\d\$", n_[3])}
ok(list(lab) == [f"${fr(5 + F(i, 2), 1)}$" for i in range(7)] and len(cases) == 7 and all(proche((r_[1] + r_[3]) / 2, x_) for r_, x_ in zip(cases, lab.values())),
   "bandelette : 7 cases de pH 5,0 à 8,0")
zone = [r_ for r_ in rectangles(c11) if proche(r_[2], 1.34)]
case_lue = [r_ for r_ in cases if proche((r_[1] + r_[3]) / 2, lab.get(f"${fr(PHA3, 1)}$", -9))]
ok(len(zone) == 1 and len(case_lue) == 1 and zone[0][0].split("fill=")[1] == case_lue[0][0].split("fill=")[1]
   and len({r_[0].split("fill=")[1] for r_ in cases}) == 7, "bandelette : zone réactive de la couleur de la case lue, 7 couleurs différentes")
pt11 = [s_ for s_ in segments(c11) if "dash pattern" in s_[0]]
ok(len(pt11) == 1 and proche(pt11[0][1], lab.get(f"${fr(PHA3, 1)}$", -9)), "bandelette : pointillé vers la case lue")
# --- Ex3 Q1 : diagramme de prédominance (1,5 cm par unité de pH, origine pH 4)
c12 = code.get("diagramme-de-predominance-acide-urique", "")
X12 = lambda p: (float(p) - 4) * 1.5                                  # noqa: E731
z12a, z12b = pleins(c12, "cUrique!25"), pleins(c12, "cUrate!22")
ok(len(z12a) == len(z12b) == 1 and proche(z12a[0][1], 0) and proche(z12a[0][3], X12(PKA3)) and proche(z12b[0][1], X12(PKA3)) and proche(z12b[0][3], X12(8)),
   "prédominance : frontière au pKa")
graduations(c12, "prédominance", [(p, f"${p}$") for p in range(4, 9)], X12)
f12 = fleches(c12, "otGreenDark")
ok(len(f12) == 1 and proche(f12[0][1], X12(PHA3)) and f12[0][1] < X12(PKA3), "prédominance : flèche au pH de l’urine, domaine de AH")
ok(noeud(c12, "$\\mathrm{AH}$")[1] < X12(PKA3) < noeud(c12, "$\\mathrm{A^-}$")[1], "prédominance : AH à gauche, A⁻ à droite")
# --- Ex3 Q2 : barre de 6 cm, part de AH = 1 / (1 + r)
c13 = code.get("acide-urique-et-urate-a-ph-5", "")
b13a, b13b = pleins(c13, "cUrique!22"), pleins(c13, "cUrate!22")
ok(len(b13a) == len(b13b) == 1 and proche(b13a[0][3], 6 / (1 + R3A), 0.0011) and proche(b13b[0][1], b13a[0][3]) and proche(b13b[0][3], 6.0),
   "proportions à pH 5,0 : barre à l’échelle")
# --- Ex3 Q3 : diagramme de distribution recalculé point par point (1,2 cm par unité de pH dès pH 3, 3,6 cm pour 100 %)
c14 = code.get("diagramme-de-distribution-acide-urique", "")
pct = lambda p: 100 / (1 + 10 ** (p - float(PKA3)))                    # noqa: E731
for coul, f_ in (("cUrique", pct), ("cUrate", lambda p: 100 - pct(p))):
    cs = courbes(c14, coul)
    ok(len(cs) == 1 and len(cs[0]) == 101, f"distribution : une courbe {coul} de 101 points")
    for x, y in (cs[0] if cs else []):
        p = round((x / 1.2 + 3) / 0.05) * 0.05
        ok(proche(x, (p - 3) * 1.2, 0.0011) and proche(y, f_(p) * 0.036, 0.0011), f"distribution : point ({x}, {y}) de {coul}")
for v in range(3, 9):
    ok(any(n_[3] == f"${v}$" and proche(n_[1], (v - 3) * 1.2) and proche(n_[2], -0.08) for n_ in noeuds(c14)), f"distribution : graduation pH {v}")
for v in range(0, 101, 20):
    ok(any(n_[3] == f"${v}$" and proche(n_[1], -0.08) and proche(n_[2], v * 0.036) for n_ in noeuds(c14)), f"distribution : graduation {v} %")
pts14 = [(c_[1], c_[2]) for c_ in cercles(c14) if c_[0] == "otGreenDark"]
ok(sorted(pts14) == sorted([(round((float(PHA3) - 3) * 1.2, 3), round(pct(float(PHA3)) * 0.036, 3)), (round((float(PHB3) - 3) * 1.2, 3), round(pct(float(PHB3)) * 0.036, 3)),
                            (round((float(PHB3) - 3) * 1.2, 3), round((100 - pct(float(PHB3))) * 0.036, 3))])
   and [(c_[1], c_[2]) for c_ in cercles(c14) if c_[0] == "otInk"] == [((float(PKA3) - 3) * 1.2, 1.8)], "distribution : points à pH 5,0, 6,5 et croisement à 50 % au pKa")
# --- Ex3 Q4 : zone visée (2 cm par unité de pH, origine pH 5)
c15 = code.get("ph-urinaire-vise", "")
X15 = lambda p: (float(p) - 5) * 2                                    # noqa: E731
zv = pleins(c15, "cZoneVisee!55")
ok(len(zv) == 1 and proche(zv[0][1], X15(PHMIN3)) and proche(zv[0][3], X15(PHM3)) and proche(pleins(c15, "otOrange!30")[0][1], X15(PHM3)),
   "pH visé : zone de 6,45 à 7,0")
graduations(c15, "pH visé", [(p, f"${p}$") for p in range(5, 9)] + [(PHMIN3, f"${fr(arr(PHMIN3, 2), 2)}$")], X15)
# --- Ex4 : trois béchers de même volume
c16 = code.get("trois-bains-pour-bretzels", "")
liq16 = [r_ for r_ in rectangles(c16) if r_[0].endswith("!22")]
ok([r_[0] for r_ in liq16] == ["cSoude!22", "cCarbonate!22", "cBicarbonate!22"] and len({(round(r_[3] - r_[1], 3), r_[4]) for r_ in liq16}) == 1, "bains : même volume")
# --- Ex4 Q1 : 1 L de bain (6 cm pour 1 040 g)
c17 = code.get("concentration-du-bain-de-soude", "")
ok(len(pleins(c17, "cSoude")) == 1 and proche(pleins(c17, "cSoude")[0][3], 6 * MN4 / MASSE4, 0.0011) and proche(pleins(c17, "cSoude!12")[0][3], 6.0),
   "bain de soude : 4,0 % de la masse")
# --- Ex4 Q2 : ions carbonate ayant réagi (6 cm pour 0,50 mol/L)
c18 = code.get("taux-d-avancement-ion-carbonate", "")
ok(len(pleins(c18, "cCarbonate")) == 1 and proche(pleins(c18, "cCarbonate")[0][3], 6 * TAU4, 0.0011) and proche(pleins(c18, "cCarbonate!15")[0][3], 6.0),
   "ions carbonate : barre à l’échelle")
# --- Ex4 Q3 : diagramme de prédominance (0,65 cm par unité de pH, origine pH 4)
c19 = code.get("diagramme-de-predominance-ions-carbonate", "")
X19 = lambda p: (float(p) - 4) * 0.65                                 # noqa: E731
zs = [pleins(c19, c_) for c_ in ("cDioxyde!25", "cBicarbonate!22", "cCarbonate!20")]
ok(all(len(z_) == 1 for z_ in zs) and [(round(z_[0][1], 3), round(z_[0][3], 3)) for z_ in zs]
   == [(0, round(X19(PK41), 3)), (round(X19(PK41), 3), round(X19(PK42), 3)), (round(X19(PK42), 3), round(X19(14), 3))], "carbonates : frontières aux deux pKa")
graduations(c19, "carbonates", [(p, f"${p}$") for p in range(5, 14, 2)], X19)
fl19 = fleches(c19, "otGreenDark")
ok([round(s_[1] / 0.65 + 4, 2) for s_ in fl19] == [float(PHB4), float(PHC4)] and X19(PK41) < fl19[0][1] < X19(PK42) < fl19[1][1], "carbonates : flèches aux deux pH")
# --- Ex4 Q4 : axe logarithmique (0,8 cm par puissance de 10, origine 10⁻⁷)
c20 = code.get("ions-hydroxyde-dans-les-trois-bains", "")
X20 = lambda c: (float(lg(c)) + 7) * 0.8                              # noqa: E731
pts20 = [(c_[0], c_[1]) for c_ in cercles(c20)]
ok([p_[0] for p_ in pts20] == ["cBicarbonate", "cCarbonate", "cSoude"] and all(proche(x, X20(v)) for (_, x), v in zip(pts20, (HOB4, HOC4, C14))),
   "axe logarithmique : les trois bains à leur place")
graduations(c20, "axe logarithmique", [(e, f"$10^{{{e}}}$" if e else "$1$") for e in range(-6, 2, 2)], lambda e: (e + 7) * 0.8)
ok([(round(s_[1], 3), round(s_[3], 3)) for s_ in cotes(c20)] == [(round(X20(HOB4), 3), round(X20(HOC4), 3)), (round(X20(HOC4), 3), round(X20(C14), 3))],
   "axe logarithmique : cotes entre les bains")
# --- carte : titres des exercices, courbes de distribution
ok([th.strip() if k != "4" else f"Type bac : {th.strip()[0].lower()}{th.strip()[1:]}" for k, th in re.findall(r"^\| (\d) \| ([^|]+) \| [^|]+ \|$", CORPS, re.M)]
   == TEXTES["carte-exercices-ph-acides-bases"][2:6], "carte : titres des exercices")
c21 = code.get("carte-exercices-ph-acides-bases", "")
for coul, f_ in (("cUrique", pct), ("cUrate", lambda p: 100 - pct(p))):
    cs = re.findall(rf"\\draw\[{coul}, line width=1.2pt, line join=round\] plot coordinates \{{([^{{}}]*)\}};", c21)
    ok(len(cs) == 1, f"carte : courbe {coul}")
    for x, y in re.findall(PT, cs[0] if cs else ""):
        p = 3 + (float(x) - 6.5) / 2 * 5
        ok(abs(float(y) - (3.75 + f_(p) / 100 * 1.5)) < 0.02, f"carte : point ({x}, {y}) de {coul}")
# une couleur par espèce ou par objet, propre à son exercice
PROPRES_COUL = {1: {"cLac", "cCalcaire", "cOxonium", "cHydroxyde"}, 2: {"cPropanoique", "cPropanoate", "cChlorhydrique", "cProton"},
                3: {"cUrique", "cUrate", "cBandeAcide", "cBandeNeutre", "cBandeBasique", "cZoneVisee"}, 4: {"cSoude", "cCarbonate", "cBicarbonate", "cDioxyde"}}
DEFINIES = set(re.findall(r"\\definecolor\{(c[A-Z]\w*)\}", FIG.PREAMBULE_EXTRA))
ok(DEFINIES == set().union(*PROPRES_COUL.values()), "couleurs définies = couleurs des exercices")
ok(len(set(re.findall(r"\\definecolor\{c[A-Z]\w*\}\{HTML\}\{(\w{6})\}", FIG.PREAMBULE_EXTRA))) == len(DEFINIES), "couleurs toutes différentes")
for nom, c_ in code.items():
    utilisees = set(re.findall(r"\b(c[A-Z][A-Za-z]*)\b", c_))
    ok(utilisees <= DEFINIES, f"{nom} : couleur inconnue {utilisees - DEFINIES}")
    ex_ = noms_fig.index(nom) // 5 + 1 if nom != "carte-exercices-ph-acides-bases" else 0
    if ex_:
        autres_c = set().union(*(v_ for e_, v_ in PROPRES_COUL.items() if e_ != ex_))
        ok(not utilisees & autres_c, f"{nom} : couleur d’un autre exercice {utilisees & autres_c}")

# --- descriptions des images (exactes)
ALTS_ATTENDUS = [
    'Coupe d’un lac de volume V = 3,0 × 10⁶ m³ : un bateau épand du calcaire CaCO₃ en poudre à sa surface ; le pH de l’eau vaut 4,70 et l’objectif est un pH de 6,20',
    'Un axe des pH gradué de 3 à 8, avec sous chaque graduation la concentration en ions oxonium correspondante, de 10⁻³ à 10⁻⁸ mol/L ; une flèche marque l’eau du lac, à pH = 4,70 : [H₃O⁺] = 10^(−4,70) ≈ 2,0 × 10⁻⁵ mol/L',
    'Deux barres à la même échelle : la concentration en ions oxonium avant le chaulage, 2,0 × 10⁻⁵ mol/L, et après, 6,3 × 10⁻⁷ mol/L, une barre environ 32 fois plus courte',
    'Un axe des pH gradué de 0 à 14 : le domaine acide sous 7, le domaine basique au-dessus ; l’eau du lac chaulée, à pH = 6,20, reste dans le domaine acide, car [H₃O⁺] ≈ 6,3 × 10⁻⁷ mol/L est plus grande que [HO⁻] ≈ 1,6 × 10⁻⁸ mol/L',
    'Calcul en chaîne : n = 5,8 × 10⁴ mol d’ions H₃O⁺ à consommer ; divisé par 2, n(CaCO₃) = 2,9 × 10⁴ mol ; multiplié par M = 100 g/mol, m = 2,9 × 10⁶ g, c’est-à-dire 2,9 t de calcaire',
    'Deux béchers de solutions de même concentration, c = 1,00 × 10⁻² mol/L, chacun avec la sonde d’un pH-mètre : la solution d’acide propanoïque a un pH de 3,44, celle d’acide chlorhydrique un pH de 2,00',
    'L’acide propanoïque C₂H₅COOH cède l’ion H⁺ de son groupe COOH à une molécule d’eau, comme le montre une flèche ; équation de la réaction : C₂H₅COOH + H₂O ⇄ C₂H₅COO⁻ + H₃O⁺',
    'Deux barres de même longueur représentent l’avancement maximal : pour l’acide chlorhydrique, la barre est entièrement remplie, τ = 1 ; pour l’acide propanoïque, seule une petite part est remplie, τ ≈ 3,6 %',
    'Barres des concentrations à l’état final, à la même échelle : l’acide propanoïque AH, 9,64 × 10⁻³ mol/L ; l’ion propanoate A⁻ et l’ion oxonium H₃O⁺, 3,63 × 10⁻⁴ mol/L chacun ; K_A ≈ 1,37 × 10⁻⁵ et pK_A ≈ 4,86',
    'Un axe des pH gradué de 1,5 à 4,5 : par dilution au dixième, le pH de l’acide chlorhydrique passe de 2,00 à 3,00, une hausse de 1,00 ; celui de l’acide propanoïque passe de 3,44 à 3,96, une hausse de 0,52 seulement, et τ passe de 3,6 % à 11 %',
    'Une bandelette urinaire comparée à l’échelle de couleurs du flacon, graduée de pH 5,0 à pH 8,0 par pas de 0,5 : la zone réactive de la bandelette a la couleur de la case pH 5,0',
    'Diagramme de prédominance sur un axe des pH gradué de 4 à 8 : l’acide urique AH prédomine à gauche de pK_A = 5,5, l’ion urate A⁻ à droite ; une flèche marque l’urine du patient avant le traitement, à pH = 5,0, dans le domaine de AH',
    'Une barre représente tout l’acide urique de l’urine à pH = 5,0 : la forme AH en occupe 76 %, l’ion urate A⁻ 24 % ; rapport [A⁻] / [AH] ≈ 0,32',
    'Diagramme de distribution : pourcentages de AH et de A⁻ en fonction du pH, de 3 à 8 ; les deux courbes se croisent à 50 % pour pH = pK_A = 5,5 ; à pH = 5,0, AH représente 76 % ; à pH = 6,5, AH ne représente plus que 9,1 % et A⁻ 90,9 %',
    'Un axe des pH gradué de 5 à 8 : à partir de 6,45, l’ion urate représente au moins 90 % de l’acide urique ; au-dessus de 7,0, des calculs de phosphate de calcium risquent de se former ; la zone visée, de 6,45 à 7,0, est colorée',
    'Trois bains : la soude, solution d’hydroxyde de sodium à 4,0 % en masse ; une solution de carbonate de sodium à 0,50 mol/L, de pH 12,0 ; une solution de bicarbonate de sodium non chauffé, de pH 8,3',
    'Une barre représente 1 L de bain de soude, de masse 1 040 g : l’hydroxyde de sodium en occupe 41,6 g, c’est-à-dire 4,0 % de la masse ; c₁ = 41,6 / 40,0 = 1,04 mol/L et pH ≈ 14,0',
    'Une barre représente les 0,50 mol/L d’ions carbonate introduits : seuls 1,0 × 10⁻² mol/L ont réagi avec l’eau en formant des ions HO⁻, c’est-à-dire τ = 2,0 %',
    'Diagramme de prédominance sur un axe des pH gradué de 4 à 14 : CO₂,H₂O prédomine sous pK_A1 = 6,4, HCO₃⁻ entre 6,4 et 10,3, CO₃²⁻ au-dessus de 10,3 ; une flèche marque la solution de bicarbonate, à pH = 8,3, une autre la solution de carbonate, à pH = 12,0',
    'Un axe gradué en puissances de 10, de 10⁻⁷ à 10¹ mol/L : la concentration en ions HO⁻ du bain de bicarbonate, 2,0 × 10⁻⁶ mol/L, celle du bain de carbonate, 1,0 × 10⁻² mol/L, cinq mille fois plus, et celle du bain de soude, 1,04 mol/L, encore cent fois plus',
    'Aperçu : exercices corrigés sur le pH et les couples acide-base en Terminale, avec un diagramme de distribution',
]
ok([f["alt"] for f in INFO["figures"]] == ALTS_ATTENDUS, "descriptions des images ≠ attendues")


def txt(x, d=None):
    return fr(x, d).replace("\\,", " ").replace("{,}", ",")


def txt_sci(x, d):
    m_, e = expo(arr_sci(x, d))
    return f"{txt(m_, d)} × 10{str(e).translate(str.maketrans('-0123456789', '⁻⁰¹²³⁴⁵⁶⁷⁸⁹'))}"


A_ = {f["nom"]: f["alt"] for f in INFO["figures"]}
ok(f"V = {txt_sci(V1, 1)} m³" in A_["chaulage-d-un-lac"] and f"le pH de l’eau vaut {txt(PHI1, 2)} et l’objectif est un pH de {txt(PHF1, 2)}" in A_["chaulage-d-un-lac"]
   and f"à pH = {txt(PHI1, 2)} : [H₃O⁺] = 10^(−{txt(PHI1, 2)}) ≈ {txt_sci(HI1, 1)} mol/L" in A_["ph-et-concentration-en-ions-oxonium"]
   and f"avant le chaulage, {txt_sci(HI1, 1)} mol/L, et après, {txt_sci(HF1, 1)} mol/L, une barre environ {txt(arr(RAP1, 0))} fois plus courte"
       in A_["concentration-divisee-par-32"]
   and f"à pH = {txt(PHF1, 2)}, reste dans le domaine acide, car [H₃O⁺] ≈ {txt_sci(HF1, 1)} mol/L est plus grande que [HO⁻] ≈ {txt_sci(HO1, 1)} mol/L"
       in A_["eau-du-lac-encore-acide"]
   and f"n = {txt_sci(N1, 1)} mol d’ions H₃O⁺ à consommer ; divisé par 2, n(CaCO₃) = {txt_sci(NC1, 1)} mol ; multiplié par M = {txt(M1)} g/mol, "
       f"m = {txt_sci(MC1, 1)} g, c’est-à-dire {txt(MC1 / 10 ** 6, 1)} t de calcaire" in A_["quantite-de-calcaire-necessaire"]
   and f"c = {txt_sci(C2, 2)} mol/L" in A_["ph-acide-propanoique-et-acide-chlorhydrique"]
   and f"la solution d’acide propanoïque a un pH de {txt(PH2, 2)}, celle d’acide chlorhydrique un pH de {txt(PHC2, 2)}" in A_["ph-acide-propanoique-et-acide-chlorhydrique"]
   and "C₂H₅COOH + H₂O ⇄ C₂H₅COO⁻ + H₃O⁺" in A_["transfert-de-proton-acide-propanoique"]
   and f"τ ≈ {txt(arr(TAU2 * 100, 1), 1)} %" in A_["taux-d-avancement-acide-propanoique"]
   and f"l’acide propanoïque AH, {txt_sci(AH2, 2)} mol/L ; l’ion propanoate A⁻ et l’ion oxonium H₃O⁺, {txt_sci(H2, 2)} mol/L chacun ; K_A ≈ {txt_sci(KA2, 2)} et "
       f"pK_A ≈ {txt(PKA2, 2)}" in A_["concentrations-a-l-equilibre"]
   and f"passe de {txt(PHC2, 2)} à {txt(PHC2 + 1, 2)}, une hausse de {txt(1, 2)} ; celui de l’acide propanoïque passe de {txt(PH2, 2)} à {txt(PHD2, 2)}, une hausse de "
       f"{txt(PHD2 - PH2, 2)} seulement, et τ passe de {txt(arr(TAU2 * 100, 1), 1)} % à {txt(arr(TAU2D * 100, 0))} %" in A_["effet-de-la-dilution-sur-le-ph"]
   and f"la zone réactive de la bandelette a la couleur de la case pH {txt(PHA3, 1)}" in A_["bandelette-urinaire"]
   and f"à gauche de pK_A = {txt(PKA3, 1)}, l’ion urate A⁻ à droite ; une flèche marque l’urine du patient avant le traitement, à pH = {txt(PHA3, 1)}"
       in A_["diagramme-de-predominance-acide-urique"]
   and f"à pH = {txt(PHA3, 1)} : la forme AH en occupe {txt(arr(P3A * 100, 0))} %, l’ion urate A⁻ {txt(100 - arr(P3A * 100, 0))} % ; rapport [A⁻] / [AH] ≈ "
       f"{txt(R3Ar, 2)}" in A_["acide-urique-et-urate-a-ph-5"]
   and f"à 50 % pour pH = pK_A = {txt(PKA3, 1)} ; à pH = {txt(PHA3, 1)}, AH représente {txt(arr(P3A * 100, 0))} % ; à pH = {txt(PHB3, 1)}, AH ne représente plus "
       f"que {txt(arr(P3B * 100, 1), 1)} % et A⁻ {txt(100 - arr(P3B * 100, 1), 1)} %" in A_["diagramme-de-distribution-acide-urique"]
   and f"à partir de {txt(arr(PHMIN3, 2), 2)}, l’ion urate représente au moins {txt(SEUIL3)} % de l’acide urique ; au-dessus de {txt(PHM3, 1)}" in A_["ph-urinaire-vise"]
   and f"la zone visée, de {txt(arr(PHMIN3, 2), 2)} à {txt(PHM3, 1)}, est colorée" in A_["ph-urinaire-vise"]
   and f"à {txt(W4, 1)} % en masse ; une solution de carbonate de sodium à {txt(CC4, 2)} mol/L, de pH {txt(PHC4, 1)} ; une solution de bicarbonate de sodium non "
       f"chauffé, de pH {txt(PHB4, 1)}" in A_["trois-bains-pour-bretzels"]
   and f"de masse {txt(MASSE4)} g : l’hydroxyde de sodium en occupe {txt(MN4, 1)} g, c’est-à-dire {txt(W4, 1)} % de la masse ; c₁ = {txt(MN4, 1)} / {txt(M4, 1)} = "
       f"{txt(C14, 2)} mol/L et pH ≈ {txt(PHS4, 1)}" in A_["concentration-du-bain-de-soude"]
   and f"les {txt(CC4, 2)} mol/L d’ions carbonate introduits : seuls {txt_sci(HOC4, 1)} mol/L ont réagi avec l’eau en formant des ions HO⁻, c’est-à-dire "
       f"τ = {txt(TAU4 * 100, 1)} %" in A_["taux-d-avancement-ion-carbonate"]
   and f"sous pK_A1 = {txt(PK41, 1)}, HCO₃⁻ entre {txt(PK41, 1)} et {txt(PK42, 1)}, CO₃²⁻ au-dessus de {txt(PK42, 1)} ; une flèche marque la solution de bicarbonate, "
       f"à pH = {txt(PHB4, 1)}, une autre la solution de carbonate, à pH = {txt(PHC4, 1)}" in A_["diagramme-de-predominance-ions-carbonate"]
   and f"du bain de bicarbonate, {txt_sci(HOB4, 1)} mol/L, celle du bain de carbonate, {txt_sci(HOC4, 1)} mol/L, cinq mille fois plus, et celle du bain de soude, "
       f"{txt(C14, 2)} mol/L, encore cent fois plus" in A_["ions-hydroxyde-dans-les-trois-bains"] and Q41 == 5000 and abs(Q42 - 100) < 5,
   "descriptions : valeurs recalculées")
FAQ_ATTENDUE = [
    ['Comment calculer le pH à partir de la concentration en ions oxonium ?',
     'On applique pH = −log([H₃O⁺] / c°), avec c° = 1 mol/L : le pH est l’opposé du logarithme décimal de la concentration exprimée en mol/L. Pour [H₃O⁺] = 3,2 × 10⁻³ mol/L, pH = −log(3,2 × 10⁻³) ≈ 2,49. Dans l’autre sens, [H₃O⁺] = c° × 10^(−pH) : un pH de 9,15 donne [H₃O⁺] = 10^(−9,15) ≈ 7,1 × 10⁻¹⁰ mol/L.'],
    ['Comment savoir si un acide est fort ou faible ?',
     'On calcule le taux d’avancement final de sa réaction avec l’eau, τ = [H₃O⁺] / c, où c est la concentration apportée. Si τ = 1, la réaction est totale : l’acide est fort, et pH = −log(c / c°). Si τ < 1, elle est limitée : l’acide est faible. Une solution à 5,0 × 10⁻² mol/L de pH 3,05 contient [H₃O⁺] = 10^(−3,05) ≈ 8,9 × 10⁻⁴ mol/L, donc τ = 8,9 × 10⁻⁴ / 5,0 × 10⁻² ≈ 0,018 : l’acide est faible.'],
    ['Que vaut le produit ionique de l’eau Ke ?',
     'Dans toute solution aqueuse, [H₃O⁺] × [HO⁻] = Ke × c°², avec Ke = 1,0 × 10⁻¹⁴ à 25 °C. Il permet de passer d’une concentration à l’autre : à pH 8,85, [H₃O⁺] = 10^(−8,85) ≈ 1,4 × 10⁻⁹ mol/L, et [HO⁻] = 1,0 × 10⁻¹⁴ / 1,4 × 10⁻⁹ ≈ 7,1 × 10⁻⁶ mol/L. Une solution est neutre quand [H₃O⁺] = [HO⁻], ce qui correspond à un pH de 7 à 25 °C.'],
    ['Comment savoir quelle espèce prédomine selon le pH ?',
     'On compare le pH de la solution au pKa du couple AH/A⁻ : si pH < pKa, la forme acide AH prédomine ; si pH > pKa, c’est la base A⁻ ; si pH = pKa, elles ont la même concentration. La relation pH = pKa + log([A⁻] / [AH]) donne le rapport : pour un couple de pKa 9,2 dans une solution de pH 8,2, [A⁻] / [AH] = 10^(8,2 − 9,2) = 0,1, il y a dix fois plus d’acide que de base.'],
    ['Comment varie le pH quand on dilue une solution acide ?',
     'Pour un acide fort, diluer dix fois divise [H₃O⁺] par dix : le pH augmente d’une unité, de 1,30 à 2,30 par exemple. Pour un acide faible, la dilution fait progresser sa réaction avec l’eau, dont le taux d’avancement final augmente : le pH augmente de moins d’une unité. Une solution acide diluée reste acide : son pH se rapproche de 7 à 25 °C, sans le dépasser.'],
    ['Quelle est la différence entre Ka et pKa ?',
     'Ka est la constante d’acidité du couple AH/A⁻ : Ka = [A⁻] × [H₃O⁺] / ([AH] × c°), un nombre sans unité qui ne dépend que de la température. Le pKa en est l’opposé du logarithme décimal : pKa = −log Ka, donc Ka = 10^(−pKa). Plus Ka est grand, plus le pKa est petit et plus l’acide est fort : Ka = 1,8 × 10⁻⁴ donne pKa = −log(1,8 × 10⁻⁴) ≈ 3,74.'],
]
ok(INFO["faq"] == FAQ_ATTENDUE, "FAQ ≠ attendue")
# exemples de la FAQ recalculés
ok(arr(-lg(F("3.2e-3")), 2) == F("2.49") and arr_sci(dix(F("-9.15")), 1) == F("7.1e-10") and arr_sci(dix(F("-3.05")), 1) == F("8.9e-4")
   and arr(F("8.9e-4") / F("5.0e-2"), 3) == F("0.018") and arr_sci(dix(F("-8.85")), 1) == F("1.4e-9") and arr_sci(KE_ / F("1.4e-9"), 1) == F("7.1e-6")
   and dix(F("8.2") - F("9.2")) == F("0.1") and arr(-lg(F("1.8e-4")), 2) == F("3.74"), "FAQ : exemples recalculés")
PLAT = re.sub(r"\\[,;]", " ", CORPS.replace("{,}", ",")).replace("$", "")
# exemples de la FAQ absents des exercices
for deja in ("3,2", "2,49", "9,15", "7,1", "3,05", "8,9", "0,018", "8,85", "1,4", "9,2", "8,2", "1,30", "2,30", "1,8", "3,74"):
    ok(not re.search(rf"(?<![\w,]){re.escape(deja)}(?![\w,])", PLAT), f"exemple de la FAQ repris dans les exercices : {deja}")
ok("5,0 \\times 10^{-2}" not in PLAT, "exemple de la FAQ repris dans les exercices : 5,0 × 10⁻²")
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
ok(INFO["niveaux"] == ["Lycée"] and INFO["theme"] == "Terminale · pH et acides-bases" and INFO.get("section") == "terminale" and "chapitresLies" not in INFO
   and "anciennesAdresses" not in INFO, "niveau, thème et classe")
ok(ICI.parent.name == "exercices-corriges-physique-chimie" and INFO["slug"] == SLUG == "ph-acides-bases-terminale" and INFO["titreCourt"] == "pH et acides-bases",
   "rubrique, adresse et titre court")
ok(INFO["titre"] == "pH et acides-bases : exercices corrigés (Terminale)" and "brevet" not in TEXTE.lower(), "titre ; pas de brevet au lycée")
ok(INFO["titreSeo"] == "pH, acide fort et acide faible, pKa : exercices corrigés Tle", "titre pour les moteurs de recherche")
ok(INFO["chapo"] == "Calculer un pH ou une concentration en ions oxonium, utiliser le produit ionique de l’eau, reconnaître un acide faible par son taux "
   "d’avancement final, calculer un Ka et un pKa, exploiter les diagrammes de prédominance et de distribution, puis un exercice type bac sur une base forte et une "
   "base faible : 4 exercices de chimie de Terminale corrigés pas à pas, avec un schéma à chaque question."
   and INFO["resume"] == "4 exercices : pH, acide faible, prédominance, type bac", "chapeau et résumé")
ok(INFO["description"] == "4 exercices corrigés sur le pH en Terminale : concentration en ions oxonium, acide fort ou faible, taux d’avancement, Ka et pKa, "
   "prédominance, type bac.", "description")
ok(INFO["ordre"] == 18 and INFO["vignette"] == "carte-exercices-ph-acides-bases", "ordre et vignette")
ordres = {json.loads(p_.read_text(encoding="utf-8").split("\n---\n")[0].removeprefix("---\n")).get("ordre")
          for p_ in (FRONT / "contenu" / "exercices-corriges-physique-chimie").glob("*/formulaire.md") if p_.parent.name != SLUG}
ok(INFO["ordre"] not in ordres, f"ordre déjà pris par une autre page ({sorted(o for o in ordres if o is not None)})")
ok(len(INFO["motsCles"]) == len(set(INFO["motsCles"])) >= 10 and INFO["motsCles"][0] == "exercices corrigés pH"
   and {"calcul du pH", "acide fort et acide faible", "taux d’avancement final", "calcul du pKa", "diagramme de prédominance"} <= set(INFO["motsCles"]), "mots-clés")
ok("- Les exercices vont du **calcul du pH** aux **couples acide-base** : le chaulage d’un lac acidifié, l’acide propanoïque du pain de mie, l’acide urique de "
   "l’urine puis, pour finir, un exercice type bac sur le bain des bretzels, avec une base forte et une base faible." in CORPS
   and "Une concentration tirée d’un pH a **autant de chiffres significatifs que le pH a de décimales** ; on en garde un de plus dans les calculs intermédiaires." in CORPS,
   "conseils de l’introduction")
# la règle des chiffres significatifs est appliquée : 2 décimales de pH → 2 chiffres (Ex1), 3 chiffres gardés pour la suite (Ex2)
ok(len(fr(PHI1, 2).split("{,}")[1]) == 2 and sci(HI1, 1).startswith("2{,}0 ") and sci(H2, 2).count("{,}") == 1 and len(sci(H2, 2).split(" ")[0]) == 6,
   "chiffres significatifs des concentrations tirées d’un pH")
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
    '*pH, concentration en ions oxonium, produit ionique de l’eau, quantité de matière · Facile · 15 minutes*',
    '*Réaction avec l’eau, taux d’avancement final, constante d’acidité, dilution · Moyen · 25 minutes*',
    '*Diagramme de prédominance, relation entre pH et pKa, diagramme de distribution · Moyen · 25 minutes*',
    '*Base forte, base faible, taux d’avancement final, prédominance des espèces carbonatées · Type bac · 40 minutes*',
]
ok(re.findall(r"^\*[^*\n]+\*$", CORPS, re.M) == THEMES, "lignes de thème des exercices")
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
        ok(re.search(r"\$[^$]*\d[^$]*(?:\\times|\\div|=|\\approx|<|>|\^|\\longrightarrow|\\rightleftarrows)[^$]*\$", attention) is not None,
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
ok(INFO["liees"] == ["exercices-corriges-physique-chimie/titrage-terminale", "exercices-corriges-physique-chimie/dilution-seconde",
                     "physique-chimie/quantite-de-matiere-concentration", "physique-chimie/ions-courants",
                     "exercices-corriges-physique-chimie/cinetique-chimique-terminale"], "pages liées")
for chemin in INFO["liees"]:
    ok((FRONT / "contenu" / chemin / "formulaire.md").exists(), f"page liée introuvable : {chemin}")
tit = (FRONT / "contenu" / "exercices-corriges-physique-chimie" / "titrage-terminale" / "formulaire.md").read_text(encoding="utf-8")
retour = json.loads(tit.split("\n---\n")[0].removeprefix("---\n"))
ok(f"exercices-corriges-physique-chimie/{SLUG}" in retour.get("liees", []), "lien retour absent : exercices corrigés sur les titrages")
ok(f"Les [exercices corrigés sur le pH et les acides-bases](/ressources-gratuites/exercices-corriges-physique-chimie/{SLUG}/) reprennent le "
   "$\\mathrm{p}K_A$, le taux d’avancement final et les diagrammes de prédominance, hors titrage." in tit.split("<!-- optitab:1 -->", 1)[1]
   and tit.count(f"/exercices-corriges-physique-chimie/{SLUG}/") == 1, "lien dans le texte absent : page des titrages")
for lien in re.findall(r"\]\((/ressources-gratuites/[^)]*)\)", CORPS):
    ok(lien.endswith("/"), f"lien sans « / » final : {lien}")
    ok((FRONT / "contenu" / lien.removeprefix("/ressources-gratuites/").strip("/") / "formulaire.md").exists(), f"lien mort : {lien}")
ok(len(re.findall(r"\]\((/ressources-gratuites/[^)]*)\)", CORPS)) == 4, "quatre liens dans le texte")
ok("Les [exercices corrigés de cinétique chimique](/ressources-gratuites/exercices-corriges-physique-chimie/cinetique-chimique-terminale/) étudient la vitesse "
   "des réactions, dont celle qui forme l’ion hydrogénocarbonate dans le sang." in CORPS, "lien vers les exercices de cinétique chimique")
# redirection des anciens chapitres « transformations acide-base » et « force des acides et des bases » (Terminale)
retraits = (FRONT / "scripts" / "ressources" / "retraits.mjs").read_text(encoding="utf-8")
bloc_r = re.search(rf"'{SLUG}': \[(.*?)\]", retraits, re.S)
CHAP = {"terminale/transformations-acide-base", "terminale/force-des-acides-et-des-bases"}
ok(bloc_r is not None and set(re.findall(r"'([^']+)'", bloc_r.group(1))) == CHAP, "retraits.mjs : les chapitres acide-base ne sont pas redirigés vers la page")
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
ok(len(formules) >= 418, f"formules lues : {len(formules)}")
for f_ in formules:
    ok(not re.search(r"(?<![\\A-Za-z])(imes|frac|dfrac|times|div|approx|text|mathrm|qquad|quad|left|right|sqrt|longrightarrow|rightleftarrows|tau|log|circ|max|rho)\b",
                     f_.replace("\\mathrm{pH}", "").replace("\\mathrm{p}", "")), f"commande LaTeX sans antislash : {f_[:40]}")
    ok(f_.count("{") == f_.count("}") and len(re.findall(r"\\left(?![a-z])", f_)) == len(re.findall(r"\\right(?![a-z])", f_)),
       f"accolades ou parenthèses déséquilibrées : {f_[:40]}")
# unités : une concentration, une masse ou une quantité de matière n'est jamais écrite sans son unité dans un encadré « résultat »
UNITES_TXT = r"(?:mol/L|mol|g/L|g/mol|g|mL|L|%|t|fois)"
AVEC_UNITE = {HI1, HF1, HO1, N1, MC1, H2, AH2, C2D, H2D, C14, H4, HOC4, HOB4, MN4, MASSE4}
for k in sorted(CO):
    for r_ in boites(CO[k], "resultat"):
        for m in re.finditer(r"\$([^$]*\d[^$]*)\$(?!\s*" + UNITES_TXT + r"(?![\w]))", r_):
            nums_ = [t_[1][0] for t_ in jetons(m.group(1)) if t_[0] == "num"]
            ok(not nums_ or nums_[-1] not in AVEC_UNITE, f"Ex{k} : résultat sans unité ({m.group(1)})")
# contextes : pas déjà dans les pages liées, les autres exercices de physique-chimie ni les chapitres du site
CHANTIER = FRONT / "cours" / "format_v1" / "chantier"
chapitres = []
for dossier, num in (("terminale-pc", "432"), ("terminale-pc", "434"), ("terminale-pc", "438"), ("terminale-pc", "440"), ("terminale-pc", "458"),
                     ("seconde-pc", "500"), ("seconde-pc", "505")):
    d_ = next(CHANTIER.joinpath(dossier).glob(f"{num}_*"), None)
    ok(d_ is not None, f"chapitre {num} introuvable")
    if d_:
        chapitres += [p_.read_text(encoding="utf-8") for p_ in d_.glob("*.txt")]
ok(len(chapitres) >= 18, f"chapitres du site : cours, fiches et exercices lus ({len(chapitres)})")
autres = [(FRONT / "contenu" / chemin / "formulaire.md").read_text(encoding="utf-8") for chemin in INFO["liees"]]
autres += [p_.read_text(encoding="utf-8") for p_ in (FRONT / "contenu" / "exercices-corriges-physique-chimie").glob("*/formulaire.md") if p_.parent.name != SLUG]
for autre in autres + chapitres:
    for propre in ("chaulage", "Suède", "lac acidifié", "pain de mie", "E280", "E282", "propanoate de calcium", "acide urique", "urate", "calculs rénaux",
                   "citrate de potassium", "bretzel", "bretzels", "Maillard"):
        ok(not re.search(rf"(?<![\w]){re.escape(propre)}(?![\w])", autre, re.I), f"contexte déjà présent dans une page voisine ou un chapitre : {propre}")
for mot in ("vinaigre", "déboucheur", "Destop", "aspirine", "jus de citron", "javel", "Dakin", "cola", "soda", "lait", "piscine", "eau de mer", "estomac",
            "acide éthanoïque", "acide méthanoïque", "acide benzoïque", "ammoniac", "ammonium", "lessive", "détartrant", "eau gazeuse", "vitamine C"):
    ok(not re.search(rf"(?<![\w-]){re.escape(mot)}(?![\w])", PLAT, re.I), f"contexte repris d’un chapitre du site ou d’une page liée : {mot}")


# --- chimie : chaque formule écrite en \mathrm (figée), chaque équation équilibrée (atomes et charges), masses molaires = formules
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
    """C_2H_5COOH → (Counter des atomes, charge)."""
    f = f.replace("{-}", "").strip()
    charge = 0
    m = re.search(r"\^\{?(\d*)([+-])\}?$", f)
    if m:
        charge = (int(m.group(1)) if m.group(1) else 1) * (1 if m.group(2) == "+" else -1)
        f = f[:m.start()]

    def nombre(t, i):
        m_ = re.match(r"_\{(\d+)\}|_(\d)", t[i:])
        return (int(m_.group(1) or m_.group(2)), i + m_.end()) if m_ else (1, i)

    def bloc_(t):
        c, i = Counter(), 0
        while i < len(t):
            if t[i] == "(":
                k_ = t.index(")", i)
                sous = bloc_(t[i + 1:k_])
                n_, i = nombre(t, k_ + 1)
                for e_, v_ in sous.items():
                    c[e_] += v_ * n_
            else:
                m_ = re.match(r"[A-Z][a-z]?", t[i:])
                if not m_:
                    raise ValueError(f)
                i += m_.end()
                n_, i = nombre(t, i)
                c[m_.group(0)] += n_
        return c
    return bloc_(f), charge


def membre(t):
    tot, q = Counter(), 0
    for terme in t.strip().split(" + "):
        m = re.match(r"(\d+)\\,", terme.strip())
        k_ = int(m.group(1)) if m else 1
        a_, c_ = atomes(terme.strip()[m.end():] if m else terme.strip())
        for e_, v_ in a_.items():
            tot[e_] += k_ * v_
        q += k_ * c_
    return tot, q


def coupe(e_):
    return re.split(r"\\longrightarrow|\\rightleftarrows", e_)


CHIMIE_ATTENDUE = ['2\\,NaHCO_3 \\longrightarrow Na_2CO_3 + CO_2 + H_2O', 'AH', 'AH', 'AH', 'AH', 'AH', 'AH', 'AH', 'AH', 'AH', 'AH', 'AH', 'AH',
                   'AH', 'AH', 'AH', 'AH', 'AH', 'AH', 'AH', 'AH', 'AH', 'AH', 'AH', 'AH', 'AH', 'AH', 'AH', 'AH', 'AH', 'AH/A^-', 'AH/A^-',
                   'AH/A^-', 'A^-', 'A^-', 'A^-', 'A^-', 'A^-', 'A^-', 'A^-', 'A^-', 'A^-', 'A^-', 'A^-', 'A^-', 'A^-', 'A^-', 'A^-', 'A^-', 'A^-',
                   'A^-', 'CO_2,H_2O', 'CO_2,H_2O', 'CO_2,H_2O/HCO_3^-', 'CO_3^{2-}', 'CO_3^{2-}', 'CO_3^{2-}', 'CO_3^{2-}', 'CO_3^{2-}',
                   'CO_3^{2-}', 'CO_3^{2-}', 'CO_3^{2-}', 'CO_3^{2-}', 'CO_3^{2-} + H_2O \\rightleftarrows HCO_3^- + HO^-',
                   'CO_3^{2-} + H_2O \\rightleftarrows HCO_3^- + HO^-', 'C_2H_5COOH', 'C_2H_5COOH + H_2O', 'C_2H_5COOH + H_2O',
                   'C_2H_5COOH \\rightleftarrows C_2H_5COO^- + H_3O^+', 'C_2H_5COOH/C_2H_5COO^-', 'C_2H_5COOH/C_2H_5COO^-', 'C_2H_5COO^- + H_3O^+',
                   'C_2H_5COO^- + H_3O^+', 'C_5H_4N_4O_3', 'CaCO_3', 'CaCO_3', 'CaCO_3', 'CaCO_3', 'CaCO_3', 'CaCO_3',
                   'CaCO_3 + 2\\,H_3O^+ \\longrightarrow Ca^{2+} + CO_2 + 3\\,H_2O', 'HCO_3^-', 'HCO_3^-', 'HCO_3^-', 'HCO_3^-', 'HCO_3^-',
                   'HCO_3^-', 'HCO_3^-', 'HCO_3^-', 'HCO_3^-', 'HCO_3^-', 'HCO_3^-', 'HCO_3^-', 'HCO_3^-/CO_3^{2-}', 'HCO_3^-/CO_3^{2-}', 'HO^-',
                   'HO^-', 'HO^-', 'HO^-', 'HO^-', 'HO^-', 'HO^-', 'HO^-', 'HO^-', 'HO^-', 'HO^-', 'HO^-', 'HO^-', 'HO^-', 'HO^-', 'HO^-', 'HO^-',
                   'HO^-', 'HO^-', 'HO^-', 'HO^-', 'HO^-', 'HO^-', 'HO^-', 'HO^-', 'HO^-', 'HO^-', 'HO^-', 'HO^-', 'HO^-', 'H^+', 'H^+', 'H^+',
                   'H^+', 'H^+', 'H^+', 'H^+', 'H_2O/HO^-', 'H_3O^+', 'H_3O^+', 'H_3O^+', 'H_3O^+', 'H_3O^+', 'H_3O^+', 'H_3O^+', 'H_3O^+', 'H_3O^+',
                   'H_3O^+', 'H_3O^+', 'H_3O^+', 'H_3O^+', 'H_3O^+', 'H_3O^+', 'H_3O^+', 'H_3O^+', 'H_3O^+', 'H_3O^+', 'H_3O^+', 'H_3O^+', 'H_3O^+',
                   'H_3O^+', 'H_3O^+', 'H_3O^+', 'H_3O^+', 'H_3O^+', 'H_3O^+', 'H_3O^+', 'H_3O^+', 'H_3O^+', 'H_3O^+', 'H_3O^+', 'H_3O^+', 'H_3O^+',
                   'H_3O^+', 'H_3O^+', 'H_3O^+', 'H_3O^+', 'H_3O^+', 'H_3O^+', 'H_3O^+', 'H_3O^+', 'H_3O^+', 'H_3O^+', 'H_3O^+', 'H_3O^+', 'H_3O^+',
                   'H_3O^+', 'H_3O^+', 'H_3O^+', 'H_3O^+', 'H_3O^+', 'H_3O^+', 'H_3O^+/H_2O', 'H_3O^+/H_2O', 'H_3O^+/H_2O', 'NaHCO_3', 'NaOH',
                   'Na^+', 'Na^+', 'Na^+', 'Na_2CO_3', 'p', 'p', 'p', 'p', 'p', 'p', 'p', 'p', 'p', 'p', 'p', 'p', 'p', 'p', 'p', 'p', 'p', 'p', 'p',
                   'p', 'p', 'p', 'p', 'p', 'p', 'p', 'p', 'p', 'p', 'p', 'p', 'p', 'p', 'p', 'pH', 'pH', 'pH', 'pH', 'pH', 'pH', 'pH', 'pH', 'pH',
                   'pH', 'pH', 'pH', 'pH', 'pH', 'pH', 'pH', 'pH', 'pH', 'pH', 'pH', 'pH', 'pH', 'pH', 'pH', 'pH', 'pH', 'pH', 'pH', 'pH', 'pH',
                   'pH', 'pH', 'pH', 'pH', 'pH', 'pH', 'pH']
ok(sorted(mathrm_tous(CORPS)) == CHIMIE_ATTENDUE, "formules chimiques écrites dans la page ≠ attendues")
ERREURS_TXT = "\n".join(re.findall(r"^::: attention Erreur fréquente\n(.*?)\n:::", CORPS, re.S | re.M))
HORS_ERREURS = re.sub(r"^::: attention Erreur fréquente\n.*?\n:::", "", CORPS, flags=re.S | re.M)
equations = [e_ for e_ in mathrm_tous(HORS_ERREURS) if "\\longrightarrow" in e_ or "\\rightleftarrows" in e_]
# équation coupée sur deux lignes (téléphone) : « &\mathrm{réactifs} \\ &\quad \rightleftarrows \mathrm{produits} »
coupees = re.findall(r"&\\mathrm\{([^$]+?)\} \\\\\n&\\quad \\rightleftarrows \\mathrm\{([^$]+?)\}\n", HORS_ERREURS)
equations += [f"{g_} \\rightleftarrows {d_}" for g_, d_ in coupees]
equations += [e_ for nom in ("transfert-de-proton-acide-propanoique", "taux-d-avancement-ion-carbonate") for t_ in TEXTES[nom] for e_ in mathrm_tous(t_)
              if "\\rightleftarrows" in e_]
ok(len(equations) == 8 and len(coupees) == 2, f"équations lues hors erreurs fréquentes : {len(equations)}, dont {len(coupees)} coupées")
for e_ in equations:
    g_, d_ = coupe(e_)
    ok(membre(g_) == membre(d_), f"équation non équilibrée : {e_}")
ok(sorted({e_.replace("  ", " ") for e_ in equations}) == sorted({"CaCO_3 + 2\\,H_3O^+ \\longrightarrow Ca^{2+} + CO_2 + 3\\,H_2O",
                                                                 "2\\,NaHCO_3 \\longrightarrow Na_2CO_3 + CO_2 + H_2O",
                                                                 "CO_3^{2-} + H_2O \\rightleftarrows HCO_3^- + HO^-",
                                                                 "C_2H_5COOH + H_2O \\rightleftarrows C_2H_5COO^- + H_3O^+"}), "équations de la page")
fausses = [e_ for e_ in mathrm_tous(ERREURS_TXT) if "\\longrightarrow" in e_ or "\\rightleftarrows" in e_]
ok(fausses == ["C_2H_5COOH \\rightleftarrows C_2H_5COO^- + H_3O^+"] and membre(coupe(fausses[0])[0])[0]["H"] == 6 and membre(coupe(fausses[0])[1])[0]["H"] == 8
   and membre(coupe(fausses[0])[1])[0]["H"] == 5 + 3, "erreur fréquente : l’eau oubliée, 6 atomes d’hydrogène contre 5 + 3")
MASSES = {"H": F("1.0"), "C": F("12.0"), "O": F("16.0"), "N": F("14.0"), "Na": F("23.0"), "Ca": F("40.1")}
mm = lambda f_: sum(MASSES[e_] * n_ for e_, n_ in atomes(f_)[0].items())          # noqa: E731
ok(arr(mm("CaCO_3"), 0) == M1 and mm("NaOH") == M4, "masses molaires de CaCO₃ et de NaOH")
ok(atomes("C_5H_4N_4O_3")[0] == Counter({"C": 5, "H": 4, "N": 4, "O": 3}) and atomes("C_2H_5COOH")[0] == Counter({"C": 3, "H": 6, "O": 2}),
   "formules brutes de l’acide urique (C₅H₄N₄O₃) et de l’acide propanoïque (C₃H₆O₂)")
ok(membre("C_2H_5COOH")[1] == 0 and membre("C_2H_5COO^-")[1] == -1 and membre("CO_3^{2-}")[1] == -2 and membre("HCO_3^-")[1] == -1, "charges des ions")
COUPLES = re.findall(r"\$\\mathrm\{([^$]*?/[^$]*?)\}\$", CORPS)
for c_ in COUPLES:
    a_, b_ = c_.split("/")
    ac, ba = a_.replace("CO_2,H_2O", "H_2CO_3"), b_                  # CO₂,H₂O : acide carbonique dissous
    if ac == "AH":
        ok(ba == "A^-", f"couple {c_}")
        continue
    da, db = atomes(ac), atomes(ba)
    ok(da[0] - db[0] == Counter({"H": 1}) and da[1] - db[1] == 1, f"couple acide/base : {c_} (l’acide a un ion H⁺ de plus)")
ok(len(COUPLES) >= 8, f"couples lus : {len(COUPLES)}")

STATS_MIN = {'egalites': 80, 'arrondis': 52, 'comparaisons': 15, 'unites': 26, 'symboles': 37, 'nommees': 7, 'logarithmes': 9, 'puissances': 40}
ok(all(stats[k_] >= v_ for k_, v_ in STATS_MIN.items()), f"relations lues : {stats}")
print(f"{controles} contrôles ({stats['egalites']} égalités, {stats['arrondis']} arrondis, {stats['comparaisons']} comparaisons, "
      f"{stats['unites']} avec unités des deux côtés, {stats['symboles']} unités de grandeurs nommées, {stats['nommees']} relations entre grandeurs nommées, "
      f"{stats['logarithmes']} avec un logarithme, {stats['puissances']} avec une puissance de 10 calculée), {len(erreurs)} erreur(s)")
for e_ in erreurs[:40]:
    print("  ✗", e_)
sys.exit(1 if erreurs else 0)
