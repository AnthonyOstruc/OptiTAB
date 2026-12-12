# -*- coding: utf-8 -*-
"""Vérification de la page « Titrage : exercices corrigés (Terminale) ».

    python -X utf8 contenu/exercices-corriges-physique-chimie/titrage-terminale/verifier.py

1. Chaque relation entre grandeurs écrite dans la page, la FAQ, les textes des
   images et les schémas (« = », « ≈ », « < », « > », « , soit ») est
   recalculée en fractions exactes, AVEC SES UNITÉS (g, L, mL, mol, mol/L,
   g/L, g/mL, g/mol, mS/m, mS·m²/mol, °D) ; « % » vaut « /100 ». Une égalité
   doit être exacte, un « ≈ » l'arrondi au dernier chiffre écrit, une
   comparaison vraie. Une grandeur nommée en tête de chaîne (cA, cB, c0, cm,
   nA, n, VE, VA, M, mA, m, ρ, p, F) impose sa dimension ; dans chaque
   question, les grandeurs nommées reçoivent leur valeur et chaque relation qui
   les cite est recalculée (hors erreur fréquente, qui écrit exprès des valeurs
   fausses).
2. Les données sont les mêmes dans les énoncés, dans figures.py et dans la
   réalité (acidité d’une huile d’olive, kombucha, poudre détartrante, acide
   formique des apiculteurs, pKa, conductivités molaires ioniques) ; chaque
   réponse est recalculée à partir des seules données lues dans l'énoncé ;
   chaque nombre écrit dans un exercice est une donnée, un résultat ou une
   conversion de cet exercice.
3. Les schémas sont fidèles : courbes de pH recalculées point par point
   (électroneutralité, Ka, Ke), tangentes parallèles touchant la courbe,
   droite équidistante, demi-équivalence, diagramme de prédominance,
   conductivités par la loi de Kohlrausch avec la dilution, droites passant
   par les mesures, dérivée et son pic, barres et axes à l'échelle, virage de
   l'indicateur cohérent avec le pH ; textes et descriptions des images
   exacts ; les images des énoncés ne donnent pas les réponses.
4. Référencement et forme de la page (4 exercices, « Type bac » en dernier),
   redirection des anciens chapitres, liens retour, contextes absents des
   pages voisines et des chapitres du site.

Variables d'environnement (tests de mutation) : TT_TEXTE (autre texte), TT_FIGURES (autre dossier
de figures), TT_ARRET=1 (s'arrêter à la première faute).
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
TEXTE = Path(os.environ.get("TT_TEXTE", ICI / "formulaire.md")).read_text(encoding="utf-8")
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
        if os.environ.get("TT_ARRET"):          # tests de mutation : s'arrêter à la première faute
            print("ERREUR :", quoi)
            sys.exit(1)


sys.path.insert(0, str(Path(os.environ.get("TT_FIGURES", ICI / "figures"))))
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


UNITES = {"kg": (F(1), MASSE), "g": (F(1, 1000), MASSE), "mg": (F(1, 10 ** 6), MASSE), "L": (F(1, 1000), VOLUME), "mL": (F(1, 10 ** 6), VOLUME),
          "mol": (F(1), MOLE), "molparL": (F(1000), CONC), "gparL": (F(1), CONCM), "gparmL": (F(1000), CONCM), "gparmol": (F(1, 1000), MOLAIRE),
          "mSparm": (F(1, 1000), COND), "mSm2parmol": (F(1, 1000), LAMBDA), "dornic": (F(1, 10), CONCM), "degC": (F(1), TEMP)}
INDICES_U = str.maketrans("₀₁₂₃₄₅₆₇₈₉", "0123456789")
EXPOSANTS = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹⁻", "0123456789-")


def indices(s):
    """C_0 → C0 ; S_{1} → S1 ; C_m → Cm ; g_{\\text{Titan}} → gTitan."""
    s = re.sub(r"\\vec\{([^{}]*)\}", r"\1", s)
    s = re.sub(r"(?<=[A-Za-z])_\{(\d)\}", r"\1", s)
    s = re.sub(r"(?<=[A-Za-z])_(\d)", r"\1", s)
    s = re.sub(r"_\{\\(?:mathrm|text)\{([^{}]*)\}\}", lambda m: m.group(1).replace(" ", "").replace("/", "sur"), s)
    s = re.sub(r"_\{([A-Za-z/]+)\}", lambda m: m.group(1).replace("/", "sur"), s)
    return re.sub(r"(?<=[A-Za-z])_([A-Za-z])", r"\1", s)


def norm(s):
    """Texte (LaTeX ou Unicode) → suite de nombres, unités, opérations et relations."""
    s = s.replace("$", " ").translate(INDICES_U)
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
    s = s.replace("\\%", " /100 ").replace("%", " /100 ")
    s = re.sub(r"\|([^|$]*)\|", r"(\1)", s)       # |x − y| : ici toujours positif, relu à part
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
    s = re.sub(r",\s*soit\s+environ\b", " ≈ ", s)
    s = re.sub(r",\s*soit\b", " = ", s)
    return s


TOK = re.compile(r"⟦(\d+(?:\.\d+)?)\|(-?\d+)(\|p)?⟧|(\d+(?:\.\d+)?)|([A-Za-zÀ-ÖØ-öø-ÿ][A-Za-z0-9À-ÖØ-öø-ÿ_’']*)|(≈|≤|≥|≠|=|<|>)|([-+*/()^√])|(\S)")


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
            res.append(("num", (v, pas, bool(pur), f"{mant}e{exp}")))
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
        while not nommee and voir()[0] == "unit":
            fac, d = UNITES[prendre()[1]]
            g = Grandeur(g.si * fac, g.brut, d if g.d is None else dim((g.d, 1), (d, 1)))
        while voir() == ("op", "^"):
            prendre()
            e = prendre() if pos[0] < len(toks) else (None, None)
            if e[0] != "num" or e[1][0].denominator != 1:
                raise ValueError("exposant")
            n = int(e[1][0])
            g = Grandeur(g.si ** n, g.brut ** n, None if g.d is None else tuple(x * n for x in g.d))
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
BINAIRES = (("op", "*"), ("op", "/"), ("op", "^"), ("op", "+"))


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
    if run and 0 <= j < len(toks) and toks[j][0] == "autre" and (bord in BINAIRES or bord == ("op", ")" if sens < 0 else "(")):
        return [], None                                                     # « (m_A / m) × 100 » : la suite prolonge un calcul littéral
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


SYMB_DIM = {"cA": CONC, "cB": CONC, "c0": CONC, "cétiq": CONC, "créf": CONC, "cm": CONCM, "nA": MOLE, "n": MOLE, "VE": VOLUME, "VA": VOLUME,
            "VB": VOLUME, "Vfiole": VOLUME, "Vpipette": VOLUME, "M": MOLAIRE, "mA": MASSE, "m": MASSE, "rho": CONCM, "p": ZERO, "F": ZERO, "KA": ZERO}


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
        if rel == "=":
            stats["egalites"] += 1
            ok(a == b, f"égalité fausse, {lien}")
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


# rappel du cours : relations et définitions
RAPPEL = boites(CORPS, "rappel")
ok(len(RAPPEL) == 1, "un seul rappel du cours")
RAPPEL = RAPPEL[0] if RAPPEL else ""
for morceau in ("La réaction support doit être rapide, totale et unique.",
                "Pour une réaction mole à mole, comme $\\mathrm{AH + HO^- \\longrightarrow A^- + H_2O}$ : $n_A = c_B \\times V_E$, puis "
                "$c_A = \\dfrac{c_B \\times V_E}{V_A}$.",
                "le changement de couleur d’un indicateur coloré dont la zone de virage est contenue dans le saut de pH, le point $E$ de la méthode des "
                "tangentes, le maximum de la dérivée $\\dfrac{\\mathrm{dpH}}{\\mathrm{d}V_B}$ ou l’intersection des deux droites d’un titrage conductimétrique.",
                "- **Demi-équivalence** : pour $V_B = \\dfrac{V_E}{2}$, $[\\mathrm{AH}] = [\\mathrm{A^-}]$, donc $\\mathrm{pH} = \\mathrm{p}K_A$.",
                "- **Prédominance** : l’acide $\\mathrm{AH}$ prédomine si $\\mathrm{pH} < \\mathrm{p}K_A$, sa base conjuguée $\\mathrm{A^-}$ si "
                "$\\mathrm{pH} > \\mathrm{p}K_A$.",
                "- **Loi de Kohlrausch** : $\\sigma = \\sum \\lambda_i [X_i]$ ;",
                "- **Concentration en masse** : $c_m = c \\times M$, avec la masse molaire $M$ en g/mol."):
    ok(morceau in RAPPEL, f"rappel du cours : « {morceau[:50]} »")


def ph_exact(ca, va, cb, vb, pka, ke=F(1, 10 ** 14)):
    """pH du mélange acide faible + base forte : électroneutralité [Na⁺] + [H₃O⁺] = [A⁻] + [HO⁻], résolue par dichotomie (calcul indépendant de figures.py)."""
    ka = 10 ** -float(pka)
    v = float(va) + float(vb)
    na, ct = float(cb) * float(vb) / v, float(ca) * float(va) / v
    lo, hi = 1e-15, 1.0
    for _ in range(200):
        h = math.sqrt(lo * hi)
        if na + h - ct * ka / (ka + h) - float(ke) / h > 0:
            hi = h
        else:
            lo = h
    return -math.log10(math.sqrt(lo * hi))


# Exercice 1 : l'acidité d'une huile d'olive
MH1 = lire(1, r"on dissout \$m = " + NB + r"\$ g d’huile dans de l’éthanol", "masse d’huile")
CB1 = lire(1, r"de concentration \$c_B = " + NBS + r"\$ mol/L\. Le mélange, jaune pâle, devient rose", "solution titrante")
VE1 = lire(1, r"pour un volume versé \$V_E = " + NB + r"\$ mL\.", "volume équivalent")
M1 = lire(1, r"noté \$\\mathrm\{AH\}\$, de masse molaire \$M = " + NB + r"\$ g/mol\.", "masse molaire de l’acide oléique")
EXTRA = lire(1, r"au plus \$" + NB + r"\$ % pour une huile d’olive vierge extra,", "seuil de l’huile vierge extra")
VIERGE = lire(1, r"au plus \$" + NB + r"\$ % pour une huile d’olive vierge ;", "seuil de l’huile vierge")
AVANT1 = lire(1, r"le mélange garde la couleur jaune pâle de l’huile, encore à \$" + NB + r"\$ mL\.", "volume deux gouttes avant l’équivalence",
              ou=question(1, 2))
ok((MH1, CB1, VE1, EXTRA, VIERGE, AVANT1) == (FIG.EX1_M_G, FIG.EX1_CB, FIG.EX1_VE_ML, FIG.EX1_EXTRA, FIG.EX1_VIERGE, FIG.EX1_AVANT_ML), "Ex1 : données ≠ figures.py")
ok(M1 == 18 * FIG.M_C + 34 * FIG.M_H + 2 * FIG.M_O == FIG.M_OLEIQUE == 282 and (FIG.M_C, FIG.M_H, FIG.M_O) == (12, 1, 16), "Ex1 : masse molaire de C₁₈H₃₄O₂")
ok("$\\mathrm{C_{17}H_{33}{-}COOH}$" in EN[1] and "La phénolphtaléine est incolore en milieu acide ou neutre, et rose en milieu basique." in EN[1]
   and "$(\\mathrm{K^+} + \\mathrm{HO^-})$" in EN[1], "Ex1 : acide oléique, potasse et phénolphtaléine")
nA1 = CB1 * VE1 / 1000
mA1 = nA1 * M1
mA1r = arr_sci(mA1, 2)
acid1 = mA1r / MH1 * 100
ok((nA1, mA1, acid1) == (FIG.EX1_N, FIG.EX1_MA, FIG.EX1_ACIDITE) and mA1r == F("0.0620"), "Ex1 : calculs de figures.py ≠ calculs refaits")
ok(abs(mA1 / MH1 * 100 - acid1) < F(1, 1000) and acid1 < EXTRA < VIERGE and (EXTRA, VIERGE) == (F("0.8"), 2), "Ex1 : acidité, seuils européens de 0,8 % et 2,0 %")
ok(F(1, 100) <= CB1 <= F(1, 10) and 5 < VE1 < 25 and F("0.2") < acid1 < EXTRA and VE1 - AVANT1 == F(1, 10), "Ex1 : potasse diluée, burette de 25 mL, huile vierge extra, deux gouttes")
ok(resultat(1, 1) == "La réaction support du titrage est $\\mathrm{AH + HO^- \\longrightarrow A^- + H_2O}$ : l’acide oléique cède l’ion $\\mathrm{H^+}$ de son "
   "groupe carboxyle à l’ion hydroxyde. Les ions $\\mathrm{K^+}$ sont spectateurs.", "Ex1 Q1 : résultat")
ok("Le couple de l’acide oléique est $\\mathrm{AH/A^-}$, avec $\\mathrm{A^-} = \\mathrm{C_{17}H_{33}{-}COO^-}$, l’ion oléate. Le couple de l’ion hydroxyde "
   "est $\\mathrm{H_2O/HO^-}$." in question(1, 1) and "La charge est conservée : $0 + (-1) = -1$ à gauche et $-1 + 0 = -1$ à droite." in question(1, 1),
   "Ex1 Q1 : couples et charges")
ok("Écrire $\\mathrm{AH + HO^- \\longrightarrow A^- + H_3O^+}$ : la charge passerait de $0 + (-1) = -1$ à $-1 + 1 = 0$, elle ne serait pas conservée." in erreur(1, 1),
   "Ex1 Q1 : erreur fréquente")
ok(resultat(1, 2) == "Avant l’équivalence, les ions $\\mathrm{HO^-}$ versés sont consommés et la phénolphtaléine reste incolore. L’équivalence est repérée, à une "
   f"goutte près, par la première couleur rose qui persiste, ici pour $V_E = {fr(VE1, 2)}$ mL.", "Ex1 Q2 : résultat")
ok("Chaque ion $\\mathrm{HO^-}$ versé réagit avec l’acide oléique encore présent : aucun ion $\\mathrm{HO^-}$ ne s’accumule et le milieu ne devient pas basique."
   in question(1, 2) and "la goutte suivante apporte des ions $\\mathrm{HO^-}$ en excès, le milieu devient basique et la phénolphtaléine rosit." in question(1, 2),
   "Ex1 Q2 : avant et après l’équivalence")
ERR12_V = F("10.50")
ERR12 = CB1 * ERR12_V / 1000
ok(f"par exemple à ${fr(ERR12_V, 2)}$ mL :\n$$\n\\begin{{aligned}}\nn &= {sci(CB1, 2)} \\times {fr(ERR12_V, 2)} \\times 10^{{-3}} \\\\\n"
   f"&= {sci(ERR12, 2)}\\ \\text{{mol}}\n\\end{{aligned}}\n$$\nCette quantité de matière serait trop faible, car il restait de l’acide à titrer." in erreur(1, 2)
   and ERR12 < nA1 and ERR12_V < AVANT1, "Ex1 Q2 : erreur fréquente")
ok(resultat(1, 3) == f"Les ${fr(MH1, 1)}$ g d’huile titrés contiennent $n_A = {sci(nA1, 2)}$ mol d’acide oléique, de masse $m_A \\approx {sci(mA1r, 2)}$ g.",
   "Ex1 Q3 : résultat")
ok(f"$V_E = {fr(VE1, 2)}$ mL $= {sci(VE1 / 1000, 3)}$ L, donc :" in question(1, 3)
   and f"&= {sci(CB1, 2)} \\times {sci(VE1 / 1000, 3)} \\\\\n&= {sci(nA1, 2)}\\ \\text{{mol}}" in question(1, 3)
   and f"m_A &= n_A \\times M = {sci(nA1, 2)} \\times {fr(M1)} \\\\\n&\\approx {sci(mA1r, 2)}\\ \\text{{g}}" in question(1, 3), "Ex1 Q3 : calculs")
ERR13 = CB1 * VE1
ok(f"Laisser $V_E$ en millilitres : ${sci(CB1, 2)} \\times {fr(VE1, 2)} = {fr(ERR13, 3)}$ mol, mille fois trop." in erreur(1, 3) and ERR13 == 1000 * nA1
   and f"La masse d’acide, ${fr(ERR13, 3)} \\times {fr(M1)} \\approx {fr(arr(ERR13 * M1, 1), 1)}$ g, dépasserait même celle de l’huile, ${fr(MH1, 1)}$ g"
   in erreur(1, 3) and ERR13 * M1 > MH1, "Ex1 Q3 : erreur fréquente")
ok(resultat(1, 4) == f"L’huile a une acidité de ${fr(acid1, 3)}$ %, inférieure à ${fr(EXTRA, 1)}$ % : elle peut être vendue comme huile d’olive vierge extra."
   and acid1 <= EXTRA, "Ex1 Q4 : résultat")
ok(f"\\dfrac{{m_A}}{{m}} \\times 100 &= \\dfrac{{{sci(mA1r, 2)}}}{{{fr(MH1, 1)}}} \\times 100 \\\\\n&= {fr(acid1, 3)}" in question(1, 4)
   and f"L’acidité de l’huile vaut ${fr(acid1, 3)}$ %." in question(1, 4)
   and f"${fr(acid1, 3)} < {fr(EXTRA, 1)}$ : l’acidité ne dépasse pas le seuil de l’huile d’olive vierge extra." in question(1, 4), "Ex1 Q4 : calculs")
ERR14 = nA1 / MH1 * 100
ok(f"$\\dfrac{{{sci(nA1, 2)}}}{{{fr(MH1, 1)}}} \\times 100 = {sci(ERR14, 2)}$, une acidité presque nulle." in erreur(1, 4)
   and f"On passe d’abord à la masse d’acide :\n$$\n\\begin{{aligned}}\nm_A &= {sci(nA1, 2)} \\times {fr(M1)} \\\\\n&\\approx {sci(mA1r, 2)}\\ \\text{{g}}\n\\end{{aligned}}\n$$" in erreur(1, 4), "Ex1 Q4 : erreur fréquente")

# Exercice 2 : le kombucha
VA2 = lire(2, r"On titre \$V_A = " + NB + r"\$ mL de kombucha", "volume de kombucha")
CB2 = lire(2, r"de concentration \$c_B = " + NB + r"\$ mol/L, en mesurant le pH", "solution titrante")
TABLE2 = re.findall(r"^\| acide (\w+) \| \$\\mathrm\{(.*?)\}\$ \| \$(\d)\{,\}(\d)\$ \|$", EN[2], re.M)
ok([(n_, F(int(a_) * 10 + int(b_), 10)) for n_, _, a_, b_ in TABLE2] == [(n_.removeprefix("acide "), v_) for n_, v_ in FIG.EX2_PKAS]
   and [f_ for _, f_, _, _ in TABLE2] == ["C_6H_8O_7", "C_6H_{12}O_7", "C_2H_4O_2"], "Ex2 : tableau des pKa ≠ figures.py")
MH = lire(2, r"\$M\(\\mathrm\{H\}\) = " + NB + r"\$ g/mol", "M(H)")
MC = lire(2, r"\$M\(\\mathrm\{C\}\) = " + NB + r"\$ g/mol", "M(C)")
MO = lire(2, r"\$M\(\\mathrm\{O\}\) = " + NB + r"\$ g/mol\.", "M(O)")
ok((VA2, CB2, MH, MC, MO) == (FIG.EX2_VA_ML, FIG.EX2_CB, FIG.M_H, FIG.M_C, FIG.M_O), "Ex2 : données ≠ figures.py")
PKA2 = F(FIG.EX2_PKA).limit_denominator(1000)
ok(abs(float(PKA2) - 4.76) < 0.01, "Ex2 : pKa de l’acide éthanoïque (4,76)")
VE2 = arr(F(FIG.EX2_VE_TANG).limit_denominator(10 ** 6), 1)
ok(VE2 == FIG.EX2_VE_ML, "Ex2 : volume équivalent lu (tangentes) ≠ figures.py")
n2 = CB2 * VE2 / 1000
cA2 = n2 / (VA2 / 1000)
M2 = 2 * MC + 4 * MH + 2 * MO
cm2 = cA2 * M2
ok(cA2 == FIG.EX2_CA and M2 == FIG.M_ETHANOIQUE and cm2 == FIG.EX2_CM and n2 == FIG.EX2_N, "Ex2 : la courbe est tracée avec la concentration trouvée")
ph2 = lambda v: ph_exact(cA2, VA2, CB2, v, PKA2)                           # noqa: E731
PH0_2, PHE2, PK2 = arr(F(ph2(0)), 1), arr(F(ph2(float(VE2))), 1), arr(F(ph2(float(VE2) / 2)), 1)
ok((PH0_2, PHE2, PK2) == (F("2.9"), F("8.7"), F("4.8")), "Ex2 : pH lus au début, à l’équivalence et à la demi-équivalence")
ok([n_ for n_, v_ in FIG.EX2_PKAS if v_ == PK2] == ["acide éthanoïque"] and all(abs(v_ - PK2) >= F(8, 10) for n_, v_ in FIG.EX2_PKAS if v_ != PK2),
   "Ex2 : un seul acide du tableau a le pKa lu, les autres en sont loin")
ok(F(25, 10) <= PH0_2 <= F(35, 10) and 1 <= cm2 <= 10, "Ex2 : kombucha vraisemblable (pH 2,5 à 3,5 ; 1 à 10 g/L d’acide éthanoïque)")
ok(resultat(2, 1) == f"Le volume équivalent vaut $V_E = {fr(VE2, 1)}$ mL et le pH à l’équivalence vaut environ ${fr(PHE2, 1)}$, une valeur supérieure à $7$, comme "
   "pour tout acide faible titré par une base forte." and PHE2 > 7, "Ex2 Q1 : résultat")
ok(f"Une tangente touche la courbe avant le saut, vers ${fr(FIG.EX2_V1)}$ mL ; une tangente parallèle la touche après le saut, vers "
   f"${fr(arr(F(FIG.EX2_V2).limit_denominator(10 ** 6), 0))}$ mL." in question(2, 1)
   and f"on lit $V_E = {fr(VE2, 1)}$ mL sur l’axe des volumes et $\\mathrm{{pH}}_E \\approx {fr(PHE2, 1)}$ sur l’axe des pH." in question(2, 1), "Ex2 Q1 : lecture")
ok(f"vers $16$ mL : l’erreur vaudrait $\\dfrac{{16 - {fr(VE2, 1)}}}{{{fr(VE2, 1)}}} \\approx {fr((16 - VE2) / VE2, 2)}$, soit ${fr(arr((16 - VE2) / VE2, 2) * 100)}$ %."
   in erreur(2, 1), "Ex2 Q1 : erreur fréquente")
ok(ph2(16) > PHE2 + 2 and ph2(18) - ph2(16) < 1, "Ex2 Q1 : la courbe est déjà plate vers 16 mL")
ok(resultat(2, 2) == f"Le $\\mathrm{{p}}K_A$ du couple vaut environ ${fr(PK2, 1)}$ : l’acide du kombucha est l’acide éthanoïque, $\\mathrm{{CH_3COOH}}$.",
   "Ex2 Q2 : résultat")
ok(f"$\\dfrac{{V_E}}{{2}} = \\dfrac{{{fr(VE2, 1)}}}{{2}} = {fr(VE2 / 2, 1)}$ mL ; pour ce volume, la courbe donne $\\mathrm{{pH}} \\approx {fr(PK2, 1)}$, donc "
   f"$\\mathrm{{p}}K_A \\approx {fr(PK2, 1)}$." in question(2, 2)
   and f"${fr(PK2, 1)}$ est le $\\mathrm{{p}}K_A$ de l’acide éthanoïque. Les acides citrique, ${fr(FIG.EX2_PKAS[0][1], 1)}$, et gluconique, "
       f"${fr(FIG.EX2_PKAS[1][1], 1)}$, ont un $\\mathrm{{p}}K_A$ trop faible." in question(2, 2), "Ex2 Q2 : lecture et comparaison")
ok(f"$\\mathrm{{pH}}_E \\approx {fr(PHE2, 1)}$ ne correspond à aucun acide du tableau." in erreur(2, 2)
   and all(abs(v_ - PHE2) > 3 for _, v_ in FIG.EX2_PKAS), "Ex2 Q2 : erreur fréquente")
ok(resultat(2, 3) == f"Le kombucha contient $c_A = {sci(cA2, 2)}$ mol/L d’acide éthanoïque, soit une concentration en masse $c_m = {fr(cm2, 2)}$ g/L.",
   "Ex2 Q3 : résultat")
ok(f"n_A &= c_B \\times V_E = {fr(CB2, 3)} \\times {fr(VE2, 1)} \\times 10^{{-3}} \\\\\n&= {sci(n2, 2)}\\ \\text{{mol}}" in question(2, 3)
   and f"c_A &= \\dfrac{{n_A}}{{V_A}} = \\dfrac{{{sci(n2, 2)}}}{{{fr(VA2, 1)} \\times 10^{{-3}}}} \\\\\n&= {sci(cA2, 2)}\\ \\text{{mol/L}}" in question(2, 3)
   and f"M &= 2 \\times {fr(MC, 1)} + 4 \\times {fr(MH, 1)} + 2 \\times {fr(MO, 1)} \\\\\n&= {fr(M2, 1)}\\ \\text{{g/mol}}" in question(2, 3)
   and f"c_m &= c_A \\times M = {sci(cA2, 2)} \\times {fr(M2, 1)} \\\\\n&= {fr(cm2, 2)}\\ \\text{{g/L}}" in question(2, 3), "Ex2 Q3 : calculs")
ERR23 = CB2 * VA2 / VE2
ok(f"on trouverait $c_A = \\dfrac{{{fr(CB2, 3)} \\times {fr(VA2, 1)}}}{{{fr(VE2, 1)}}} \\approx {fr(ERR23, 3)}$ mol/L, presque deux fois trop." in erreur(2, 3)
   and "Chaque concentration va avec son propre volume : $c_A \\times V_A = c_B \\times V_E$." in erreur(2, 3) and F(3, 2) < ERR23 / cA2 < 2,
   "Ex2 Q3 : erreur fréquente")
ok(resultat(2, 4) == "Au début du titrage, l’acide éthanoïque $\\mathrm{CH_3COOH}$ prédomine. À l’équivalence, il a presque entièrement réagi : c’est l’ion "
   "éthanoate $\\mathrm{CH_3COO^-}$ qui prédomine.", "Ex2 Q4 : résultat")
ok(f"La courbe part de $\\mathrm{{pH}} \\approx {fr(PH0_2, 1)}$ : ${fr(PH0_2, 1)} < {fr(PK2, 1)}$, l’acide $\\mathrm{{CH_3COOH}}$ prédomine." in question(2, 4)
   and f"$\\mathrm{{pH}}_E \\approx {fr(PHE2, 1)}$ : ${fr(PHE2, 1)} > {fr(PK2, 1)}$, l’ion éthanoate $\\mathrm{{CH_3COO^-}}$ prédomine." in question(2, 4)
   and PH0_2 < PK2 < PHE2, "Ex2 Q4 : comparaisons")
ok(f"pour $\\mathrm{{pH}} = {fr(PH0_2, 1)} < {fr(PK2, 1)}$, c’est la forme acide $\\mathrm{{CH_3COOH}}$ qui l’emporte." in erreur(2, 4), "Ex2 Q4 : erreur fréquente")

# Exercice 3 : le détartrant à l'acide sulfamique
M3 = lire(3, r"noté \$\\mathrm\{AH\}\$, de masse molaire \$M = " + NB + r"\$ g/mol\.", "masse molaire de l’acide sulfamique")
ETIQ3 = lire(3, r"Son étiquette indique : acide sulfamique, \$" + NB + r"\$ %\.", "étiquette")
m3 = lire(3, r"On dissout \$m = " + NB + r"\$ g de poudre", "masse pesée")
FIOLE3 = lire(3, r"dans une fiole jaugée de \$" + NB + r"\$ mL complétée à l’eau distillée : c’est la solution \$S\$\.", "fiole")
PRISE3 = lire(3, r"On prélève \$" + NB + r"\$ mL de \$S\$", "prise")
EAU3 = lire(3, r"on ajoute environ \$" + NB + r"\$ mL d’eau distillée", "eau ajoutée")
CB3 = lire(3, r"de concentration \$c_B = " + NBS + r"\$ mol/L, en mesurant la conductivité", "solution titrante")
LAM = re.search(r"^\| \$\\lambda\$ \(mS·m²/mol\) \| \$" + NB + r"\$ \| \$" + NB + r"\$ \| \$" + NB + r"\$ \|$", EN[3], re.M)
ok(LAM is not None and "| Ion | $\\mathrm{H_3O^+}$ | $\\mathrm{HO^-}$ | $\\mathrm{Na^+}$ |" in EN[3], "Ex3 : tableau des conductivités molaires ioniques")
LAMS = {k_: F(v_.replace("{,}", ".")) for k_, v_ in zip(("H3O", "HO", "Na"), LAM.groups())} if LAM else {}
ok((M3, ETIQ3, m3, FIOLE3, PRISE3, EAU3, CB3, LAMS) == (FIG.M_SULFAMIQUE, FIG.EX3_ETIQUETTE, FIG.EX3_M_G, FIG.EX3_FIOLE_ML, FIG.EX3_PRISE_ML, FIG.EX3_EAU_ML,
                                                      FIG.EX3_CB, FIG.EX3_LAMBDA), "Ex3 : données ≠ figures.py")
ok(M3 == 3 * FIG.M_H + FIG.M_N + FIG.M_S + 3 * FIG.M_O and (FIG.M_N, FIG.M_S) == (14, F("32.1")), "Ex3 : masse molaire de H₃NSO₃")
ok(abs(LAMS.get("H3O", 0) - F("34.98")) < F("0.1") and abs(LAMS.get("HO", 0) - F("19.86")) < F("0.1") and abs(LAMS.get("Na", 0) - F("5.01")) < F("0.05")
   and abs(FIG.EX3_LAMBDA_A - 4.83) < 0.2, "Ex3 : conductivités molaires ioniques réelles (25 °C)")
VE3 = arr(F(FIG.EX3_VE_GRAPHE).limit_denominator(10 ** 6), 1)
ok(VE3 == FIG.EX3_VE_ML, "Ex3 : volume équivalent lu (droites) ≠ figures.py")
nA3 = CB3 * VE3 / 1000
fac3 = FIOLE3 / PRISE3
n3 = nA3 * fac3
mA3 = n3 * M3
p3 = mA3 / m3
ok((nA3, n3, mA3, arr(p3 * 100, 0)) == (FIG.EX3_N, FIG.EX3_NTOT, FIG.EX3_MPUR, ETIQ3) and FIG.EX3_PURETE == ETIQ3, "Ex3 : calculs ≠ figures.py ou étiquette")
VTOT3 = PRISE3 + EAU3
ok(resultat(3, 1) == "La réaction support est $\\mathrm{H_3O^+ + HO^- \\longrightarrow 2\\,H_2O}$. Les ions sulfamate $\\mathrm{A^-}$ et sodium $\\mathrm{Na^+}$ "
   "sont spectateurs.", "Ex3 Q1 : résultat")
ok("On compte $3 + 1 = 4$ atomes d’hydrogène et $1 + 1 = 2$ atomes d’oxygène de chaque côté." in question(3, 1), "Ex3 Q1 : conservation des éléments")
ok(resultat(3, 2) == "Avant l’équivalence, des ions $\\mathrm{H_3O^+}$, très conducteurs, sont remplacés par des ions $\\mathrm{Na^+}$, peu conducteurs : $\\sigma$ "
   "diminue. Après l’équivalence, les ions $\\mathrm{Na^+}$ et $\\mathrm{HO^-}$ s’accumulent : $\\sigma$ augmente. Le changement de pente marque l’équivalence.",
   "Ex3 Q2 : résultat")
ok(f"$\\lambda(\\mathrm{{Na^+}}) = {fr(LAMS['Na'], 1)} < \\lambda(\\mathrm{{H_3O^+}}) = {fr(LAMS['H3O'], 1)}$, donc $\\sigma$ diminue." in question(3, 2)
   and f"la descente compte ${fr(LAMS['H3O'], 1)} - {fr(LAMS['Na'], 1)} = {fr(LAMS['H3O'] - LAMS['Na'], 1)}$ et la montée ${fr(LAMS['Na'], 1)} + {fr(LAMS['HO'], 1)} = "
       f"{fr(LAMS['Na'] + LAMS['HO'], 1)}$ : la courbe descend plus vite qu’elle ne remonte." in question(3, 2)
   and LAMS["H3O"] - LAMS["Na"] > LAMS["Na"] + LAMS["HO"] and f"Les ${fr(EAU3)}$ mL d’eau ajoutés rendent la dilution négligeable." in question(3, 2),
   "Ex3 Q2 : conductivités et pentes")
V16 = FIG.EX3_POINTS[-1][0]
ok(f"Le volume passe seulement de ${fr(VTOT3)}$ mL à ${fr(VTOT3)} + {V16} = {fr(VTOT3 + V16)}$ mL : $\\dfrac{{{fr(VTOT3 + V16)}}}{{{fr(VTOT3)}}} \\approx "
   f"{fr((VTOT3 + V16) / VTOT3, 2)}$, une hausse de ${fr(arr((VTOT3 + V16) / VTOT3, 2) * 100 - 100)}$ % au plus, alors que $\\sigma$ chute de "
   f"${fr(arr(F(FIG.EX3_POINTS[0][1]).limit_denominator(10 ** 6), 0))}$ à ${fr(arr(F(min(s_ for _, s_ in FIG.EX3_POINTS)).limit_denominator(10 ** 6), 0))}$ mS/m."
   in erreur(3, 2), "Ex3 Q2 : erreur fréquente")
ok(resultat(3, 3) == f"Le volume équivalent vaut $V_E = {fr(VE3, 1)}$ mL : les ${fr(PRISE3, 1)}$ mL de solution $S$ titrés contiennent $n_A = {sci(nA3, 1)}$ mol "
   "d’acide sulfamique.", "Ex3 Q3 : résultat")
ok(f"La première droite passe par les points de $0$ à $7$ mL, la seconde par ceux de $9$ à ${V16}$ mL. Elles se coupent pour $V_E = {fr(VE3, 1)}$ mL." in question(3, 3)
   and f"&= {sci(CB3, 2)} \\times {sci(VE3 / 1000, 1)} \\\\\n&= {sci(nA3, 1)}\\ \\text{{mol}}" in question(3, 3), "Ex3 Q3 : droites et calcul")
ok(f"$\\dfrac{{{sci(nA3, 1)}}}{{{fr(VTOT3 / 1000, 3)}}} \\approx {sci(nA3 / (VTOT3 / 1000), 1)}$ mol/L, onze fois trop peu." in erreur(3, 3)
   and f"$\\dfrac{{{sci(nA3, 1)}}}{{{fr(PRISE3 / 1000, 4)}}} = {sci(nA3 / (PRISE3 / 1000), 1)}$ mol/L." in erreur(3, 3)
   and arr(VTOT3 / PRISE3, 0) == 11, "Ex3 Q3 : erreur fréquente")
ok(resultat(3, 4) == f"Les ${fr(m3, 3)}$ g de poudre contiennent environ ${fr(mA3, 2)}$ g d’acide sulfamique : la pureté vaut ${fr(ETIQ3)}$ %, comme l’indique "
   "l’étiquette.", "Ex3 Q4 : résultat")
ok(f"les ${fr(FIOLE3, 1)}$ mL de la fiole contiennent $\\dfrac{{{fr(FIOLE3, 1)}}}{{{fr(PRISE3, 1)}}} = {fr(fac3, 1)}$ fois plus d’acide que la prise titrée."
   in question(3, 4)
   and f"n &= n_A \\times \\dfrac{{{fr(FIOLE3, 1)}}}{{{fr(PRISE3, 1)}}} = {sci(nA3, 1)} \\times {fr(fac3, 1)} \\\\\n&= {sci(n3, 1)}\\ \\text{{mol}}" in question(3, 4)
   and f"m_A &= n \\times M = {sci(n3, 1)} \\times {fr(M3, 1)} \\\\\n&= {fr(mA3)}\\ \\text{{g}}" in question(3, 4)
   and f"puis $p = \\dfrac{{{fr(mA3)}}}{{{fr(m3, 3)}}} = {fr(p3)}$, soit environ ${fr(arr(p3 * 100, 0))}$ %." in question(3, 4), "Ex3 Q4 : calculs")
ok(f"${sci(nA3, 1)} \\times {fr(M3, 1)} \\approx {fr(nA3 * M3, 3)}$ g, soit une pureté de $\\dfrac{{{fr(nA3 * M3, 3)}}}{{{fr(m3, 3)}}} \\approx "
   f"{fr(arr(nA3 * M3, 3) / m3, 2)}$, à peine ${fr(arr(arr(nA3 * M3, 3) / m3, 2) * 100)}$ %." in erreur(3, 4), "Ex3 Q4 : erreur fréquente")

# Exercice 4 : l'acide formique des apiculteurs (type bac)
W4 = lire(4, r"acide formique \$" + NB + r"\$ % en masse", "pourcentage en masse")
RHO4 = lire(4, r"masse volumique \$\\rho = " + NB + r"\$ g/mL\.", "masse volumique")
PIP4 = lire(4, r"On prélève \$" + NB + r"\$ mL de la solution commerciale", "pipette")
FIO4 = lire(4, r"dans une fiole jaugée de \$" + NB + r"\$ mL, complétée à l’eau distillée", "fiole")
VA4 = lire(4, r"On titre \$V_A = " + NB + r"\$ mL de \$S_1\$", "prise titrée")
CB4 = lire(4, r"de concentration \$c_B = " + NBS + r"\$ mol/L, versée avec une burette", "solution titrante")
BUR4 = lire(4, r"versée avec une burette de \$" + NB + r"\$ mL\.", "burette")
UVE = lire(4, r"\$u\(V_E\) = " + NB + r"\$ mL", "u(VE)")
UVA = lire(4, r"\$u\(V_A\) = " + NB + r"\$ mL", "u(VA)")
UCB = lire(4, r"\$u\(c_B\) = (\d+) \\times 10\^\{(-\d+)\}\$ mol/L", "u(cB)")
M4 = lire(4, r"Donnée : \$M\(\\mathrm\{HCOOH\}\) = " + NB + r"\$ g/mol\.", "masse molaire")
ok((W4, RHO4, PIP4, FIO4, VA4, CB4, UVE, UVA, UCB) == (FIG.EX4_POURCENT, FIG.EX4_RHO, FIG.EX4_PIPETTE_ML, FIG.EX4_FIOLE_ML, FIG.EX4_VA_ML, FIG.EX4_CB, FIG.EX4_U_VE,
                                                        FIG.EX4_U_VA, FIG.EX4_U_CB), "Ex4 : données ≠ figures.py")
ok(M4 == FIG.M_C + 2 * FIG.M_H + 2 * FIG.M_O == FIG.M_FORMIQUE and BUR4 == 25, "Ex4 : masse molaire de HCOOH, burette de 25 mL")
ok(abs(FIG.EX4_PKA - 3.75) < 0.01 and abs(RHO4 - F("1.142")) < F("0.005"), "Ex4 : pKa de l’acide formique (3,75), masse volumique d’une solution à 60 % (1,142)")
MASSE1L = RHO4 * 1000
MACIDE1L = W4 / 100 * MASSE1L
CETIQ = MACIDE1L / M4
VE0 = CETIQ * VA4 / CB4
F4 = FIO4 / PIP4
VE_ATT = arr(VE0, -2) / F4
ok(CETIQ == FIG.EX4_C0_ETIQ and F4 == FIG.EX4_F, "Ex4 : concentration de l’étiquette et facteur de dilution ≠ figures.py")
VE_VRAI = FIG.EX4_CA_VRAI * VA4 / CB4
VE4 = arr(VE_VRAI, 1)
cA4 = CB4 * VE4 / VA4
c04 = F4 * cA4
mf4 = c04 * M4
w4 = mf4 / MASSE1L
ok(VE4 == FIG.EX4_VE_ML and cA4 == FIG.EX4_CA and c04 == FIG.EX4_C0 and w4 * 100 == FIG.EX4_W, "Ex4 : calculs ≠ figures.py")
T1, T2, T3 = arr(UVE / VE4, 4), arr(UVA / VA4, 4), arr(UCB / CB4, 4)
S4 = T1 ** 2 + T2 ** 2 + T3 ** 2
UREL = arr(rac(arr_sci(S4, 2)), 4)
U4 = arr(UREL * c04, 2)
CREF = arr(CETIQ, 2)
Z4 = abs(c04 - CREF) / U4
ok(arr(U4, 1) == F("0.2") and arr(Z4, 1) == F("0.2") and Z4 < 2, "Ex4 : incertitude et compatibilité")
ok(resultat(4, 1) == f"L’étiquette annonce $c_{{\\text{{étiq}}}} \\approx {fr(CETIQ, 2)}$ mol/L. Titrée directement, la solution demanderait environ "
   f"${fr(arr(VE0, -2) / 1000, 1)}$ L de solution d’hydroxyde de sodium : on la dilue $F = {fr(F4)}$ fois, pour un volume équivalent attendu d’environ "
   f"${fr(arr(VE_ATT, 0))}$ mL.", "Ex4 Q1 : résultat")
ok(f"$1$ L de $S_0$ pèse ${fr(RHO4, 2)} \\times 1\\,000 = {fr(MASSE1L)}$ g, dont ${fr(W4 / 100, 2)} \\times {fr(MASSE1L)} = {fr(MACIDE1L)}$ g d’acide :" in question(4, 1)
   and f"c_{{\\text{{étiq}}}} = \\dfrac{{{fr(MACIDE1L)}}}{{{fr(M4, 1)}}} \\approx {fr(CETIQ, 2)}\\ \\text{{mol/L}}" in question(4, 1)
   and f"V_E &= \\dfrac{{c_{{\\text{{étiq}}}} \\times V_A}}{{c_B}} = \\dfrac{{{fr(CETIQ, 2)} \\times {fr(VA4, 1)}}}{{{sci(CB4, 2)}}} \\\\\n&\\approx "
       f"{fr(arr(VE0, -2))}\\ \\text{{mL}}" in question(4, 1)
   and f"soit ${fr(arr(VE0, -2) / 1000, 1)}$ L, près de ${fr(arr(VE0 / BUR4, -2))}$ burettes de ${fr(BUR4)}$ mL." in question(4, 1)
   and f"F = \\dfrac{{V_{{\\text{{fiole}}}}}}{{V_{{\\text{{pipette}}}}}} = \\dfrac{{{fr(FIO4, 1)}}}{{{fr(PIP4, 2)}}} = {fr(F4)}" in question(4, 1)
   and f"Le volume équivalent attendu devient $\\dfrac{{{fr(arr(VE0, -2))}}}{{{fr(F4)}}} \\approx {fr(arr(VE_ATT, 0))}$ mL, qui tient dans la burette." in question(4, 1)
   and VE0 > 100 * BUR4 and VE_ATT < BUR4, "Ex4 Q1 : calculs")
ok(f"$\\dfrac{{{fr(W4 / 100, 2)} \\times {fr(RHO4, 2)}}}{{{fr(M4, 1)}}} \\approx {fr(W4 / 100 * RHO4 / M4, 4)}$ mol/L, mille fois trop peu." in erreur(4, 1)
   and f"$\\rho = {fr(RHO4, 2)}$ g/mL correspond à ${fr(MASSE1L)}$ g/L" in erreur(4, 1), "Ex4 Q1 : erreur fréquente")
ok(resultat(4, 2) == f"Le volume équivalent vaut $V_E \\approx {fr(VE4, 1)}$ mL, l’abscisse du maximum de la dérivée, en accord avec les ${fr(arr(VE_ATT, 0))}$ mL "
   "attendus.", "Ex4 Q2 : résultat")
ok(f"En agrandissant la zone de $13$ à $17$ mL, on lit le maximum de la dérivée pour $V_B \\approx {fr(VE4, 1)}$ mL." in question(4, 2), "Ex4 Q2 : lecture")
ERR42 = CB4 * FIG.EX4_DMAX / VA4
ok(f"Lire la hauteur du pic, environ ${FIG.EX4_DMAX}$, comme un volume de ${FIG.EX4_DMAX}$ mL : on trouverait $c_A = \\dfrac{{{sci(CB4, 2)} \\times {FIG.EX4_DMAX}}}"
   f"{{{fr(VA4, 1)}}} = {sci(ERR42, 1)}$ mol/L, environ un tiers de trop. Le volume équivalent est l’abscisse du pic, ${fr(VE4, 1)}$ mL" in erreur(4, 2)
   and F(5, 4) < ERR42 / cA4 < F(3, 2), "Ex4 Q2 : erreur fréquente")
ok(resultat(4, 3) == f"La solution commerciale a une concentration $c_0 = {fr(c04, 1)}$ mol/L et contient ${fr(w4 * 100, 1)}$ % d’acide formique en masse, très "
   f"proche des ${fr(W4)}$ % de l’étiquette.", "Ex4 Q3 : résultat")
ok(f"c_A &= \\dfrac{{c_B \\times V_E}}{{V_A}} = \\dfrac{{{sci(CB4, 2)} \\times {fr(VE4, 1)}}}{{{fr(VA4, 1)}}} \\\\\n&= {sci(cA4, 2)}\\ \\text{{mol/L}}" in question(4, 3)
   and f"c_0 &= F \\times c_A = {fr(F4)} \\times {sci(cA4, 2)} \\\\\n&= {fr(c04, 1)}\\ \\text{{mol/L}}" in question(4, 3)
   and f"Un litre contient ${fr(c04, 1)} \\times {fr(M4, 1)} = {fr(mf4, 1)}$ g d’acide pour ${fr(MASSE1L)}$ g de solution : $\\dfrac{{{fr(mf4, 1)}}}{{{fr(MASSE1L)}}} "
       f"\\approx {fr(w4, 3)}$, soit ${fr(arr(w4, 3) * 100, 1)}$ %." in question(4, 3), "Ex4 Q3 : calculs")
ok(f"prendre $c_0 = c_A = {sci(cA4, 2)}$ mol/L : le pourcentage vaudrait $\\dfrac{{{sci(cA4, 2)} \\times {fr(M4, 1)}}}{{{fr(MASSE1L)}}} \\approx "
   f"{fr(cA4 * M4 / MASSE1L, 4)}$, soit ${fr(arr(cA4 * M4 / MASSE1L, 4) * 100, 2)}$ %" in erreur(4, 3) and f"diluée ${fr(F4)}$ fois" in erreur(4, 3),
   "Ex4 Q3 : erreur fréquente")
ok(resultat(4, 4) == f"Le contrôle donne $c_0 = ({fr(c04, 1)} \\pm {fr(arr(U4, 1), 1)})$ mol/L. Le quotient vaut environ ${fr(arr(Z4, 1), 1)}$, bien moins que $2$ : "
   "la mesure est compatible avec l’étiquette.", "Ex4 Q4 : résultat")
ok(f"$\\dfrac{{{fr(UVE, 2)}}}{{{fr(VE4, 1)}}} \\approx {fr(T1, 4)}$, $\\dfrac{{{fr(UVA, 2)}}}{{{fr(VA4, 1)}}} = {fr(T2, 4)}$ et "
   f"$\\dfrac{{2 \\times 10^{{-4}}}}{{{sci(CB4, 2)}}} = {fr(T3, 4)}$, donc :" in question(4, 4)
   and f"&= {fr(T1, 4)}^2 + {fr(T2, 4)}^2 \\\\\n&\\quad + {fr(T3, 4)}^2 \\\\\n&\\approx {sci(S4, 2)}" in question(4, 4)
   and f"puis $\\dfrac{{u(c_0)}}{{c_0}} = \\sqrt{{{sci(S4, 2)}}} \\approx {fr(UREL, 4)}$." in question(4, 4)
   and f"$u(c_0) = {fr(UREL, 4)} \\times {fr(c04, 1)} \\approx {fr(U4, 2)}$ mol/L, arrondie à ${fr(arr(U4, 1), 1)}$ mol/L : $c_0 = ({fr(c04, 1)} \\pm "
       f"{fr(arr(U4, 1), 1)})$ mol/L." in question(4, 4)
   and f"= \\dfrac{{|{fr(c04, 1)} - {fr(CREF, 2)}|}}{{{fr(U4, 2)}}} \\approx {fr(arr(Z4, 1), 1)}" in question(4, 4), "Ex4 Q4 : calculs")
ok(f"${fr(T1, 4)} + {fr(T2, 4)} + {fr(T3, 4)} = {fr(T1 + T2 + T3, 4)}$, une incertitude surestimée de moitié." in erreur(4, 4)
   and F(14, 10) < (T1 + T2 + T3) / UREL < F(16, 10), "Ex4 Q4 : erreur fréquente")


# grandeurs nommées : leur valeur dans chaque question, relue dans chaque relation qui les cite (hors erreur fréquente)
METHODES = [
    'Un titrage acide-base repose sur une réaction rapide et totale entre l’espèce titrée et le réactif titrant. L’acide $\\mathrm{AH}$ cède un ion $\\mathrm{H^+}$ à la base $\\mathrm{HO^-}$ : on associe les couples $\\mathrm{AH/A^-}$ et $\\mathrm{H_2O/HO^-}$.',
    'Avant l’équivalence, le réactif titrant est limitant : chaque ion $\\mathrm{HO^-}$ versé est aussitôt consommé. Après l’équivalence, c’est l’acide qui manque : les ions $\\mathrm{HO^-}$ versés s’accumulent et le milieu devient basique.',
    'À l’équivalence, les réactifs ont été introduits dans les proportions de l’équation : une mole de $\\mathrm{HO^-}$ pour une mole de $\\mathrm{AH}$. Donc $n_A = c_B \\times V_E$, avec le volume en litres, puis $m_A = n_A \\times M$.',
    'L’acidité est le pourcentage en masse d’acide oléique dans l’huile : $\\dfrac{m_A}{m} \\times 100$. On la compare ensuite aux seuils de la réglementation.',
    'On trace deux tangentes à la courbe, parallèles entre elles, de part et d’autre du saut de pH, puis la droite parallèle située à égale distance des deux. Elle coupe la courbe au point d’équivalence $E$, dont les coordonnées sont $V_E$ et $\\mathrm{pH}_E$.',
    'À la demi-équivalence, pour $V_B = \\dfrac{V_E}{2}$, la moitié de l’acide a réagi : $[\\mathrm{AH}] = [\\mathrm{A^-}]$. La relation $\\mathrm{pH} = \\mathrm{p}K_A + \\log\\dfrac{[\\mathrm{A^-}]}{[\\mathrm{AH}]}$ donne alors $\\mathrm{pH} = \\mathrm{p}K_A$.',
    'Une mole de $\\mathrm{HO^-}$ réagit avec une mole d’acide : à l’équivalence, $n_A = c_B \\times V_E$. Puis $c_A = \\dfrac{n_A}{V_A}$, avec les volumes en litres, et $c_m = c_A \\times M$.',
    'Sur un diagramme de prédominance, l’acide $\\mathrm{AH}$ prédomine quand $\\mathrm{pH} < \\mathrm{p}K_A$ et sa base conjuguée $\\mathrm{A^-}$ quand $\\mathrm{pH} > \\mathrm{p}K_A$.',
    'L’acide fort a été entièrement transformé en ions $\\mathrm{H_3O^+}$ et $\\mathrm{A^-}$ : l’espèce titrée est l’ion oxonium $\\mathrm{H_3O^+}$, qui réagit avec les ions $\\mathrm{HO^-}$ versés. Les ions qui ne réagissent pas sont spectateurs.',
    'D’après la loi de Kohlrausch, $\\sigma = \\sum \\lambda_i [X_i]$. On compare les ions qui disparaissent et ceux qui apparaissent quand on verse la solution d’hydroxyde de sodium. Les $200$ mL d’eau ajoutés rendent la dilution négligeable.',
    'Le volume équivalent est l’abscisse du point d’intersection des deux droites qui modélisent les points, avant et après l’équivalence. Chaque mole d’acide sulfamique a libéré une mole de $\\mathrm{H_3O^+}$, qui réagit avec une mole de $\\mathrm{HO^-}$ : $n_A = c_B \\times V_E$.',
    'La solution $S$ est homogène : les $250{,}0$ mL de la fiole contiennent $\\dfrac{250{,}0}{20{,}0} = 12{,}5$ fois plus d’acide que la prise titrée. On calcule ensuite la masse $m_A = n \\times M$, puis la pureté $p = \\dfrac{m_A}{m}$.',
    'Un litre de solution commerciale a une masse $\\rho \\times V$, dont $60$ % d’acide : on en déduit la quantité d’acide par litre. On compare ensuite le volume équivalent attendu à la capacité de la burette.',
    'Au moment du saut de pH, la pente de la courbe est maximale : le volume équivalent est l’abscisse du maximum de la dérivée $\\dfrac{\\mathrm{dpH}}{\\mathrm{d}V_B}$.',
    'À l’équivalence, $n_A = c_B \\times V_E$, d’où $c_A = \\dfrac{c_B \\times V_E}{V_A}$, les deux volumes dans la même unité. La solution commerciale est $F$ fois plus concentrée : $c_0 = F \\times c_A$. Le pourcentage en masse compare la masse d’acide d’un litre à la masse de ce litre.',
    'On calcule l’incertitude relative avec la formule du document 3, puis $u(c_0)$, que l’on arrondit à un chiffre significatif pour écrire le résultat. On compare enfin le quotient $\\dfrac{|c_0 - c_{\\text{étiq}}|}{u(c_0)}$ à $2$.',
]
TITRES_ETAPES = [
    'Écrire les deux couples',
    'Écrire l’équation et la contrôler',
    'Avant l’équivalence',
    'À l’équivalence',
    'La quantité d’acide oléique',
    'La masse d’acide oléique',
    'L’acidité',
    'La comparaison aux seuils',
    'Tracer les tangentes',
    'Lire les coordonnées de E',
    'Lire le pH à la demi-équivalence',
    'Comparer au tableau',
    'La quantité d’acide titrée',
    'La concentration en quantité de matière',
    'La concentration en masse',
    'Au début du titrage',
    'À l’équivalence',
    'Faire la liste des ions',
    'Écrire l’équation et la contrôler',
    'Avant l’équivalence',
    'Après l’équivalence',
    'Tracer les deux droites',
    'La quantité d’acide titrée',
    'La quantité d’acide dans la fiole',
    'La masse et la pureté',
    'La concentration annoncée',
    'Le volume équivalent sans dilution',
    'Le facteur de dilution',
    'Repérer le pic',
    'Lire son abscisse',
    'La concentration de S₁',
    'La concentration de S₀',
    'Le pourcentage en masse',
    'L’incertitude relative',
    'L’incertitude-type',
    'La comparaison à l’étiquette',
]
QUESTIONS_POSEES = [
    '1. Écrire l’équation de la réaction support du titrage, en précisant les deux couples acide-base.',
    '2. Expliquer pourquoi le mélange garde sa couleur avant l’équivalence, puis comment la phénolphtaléine signale l’équivalence.',
    '3. Calculer la quantité de matière d’acide oléique dans l’huile titrée, puis sa masse $m_A$.',
    '4. En déduire l’acidité de l’huile. Peut-elle être vendue comme huile d’olive vierge extra ?',
    '1. Déterminer le volume équivalent $V_E$ par la méthode des tangentes, ainsi que le pH à l’équivalence.',
    '2. Lire le pH à la demi-équivalence. En déduire l’acide présent dans le kombucha.',
    '3. Calculer la concentration $c_A$ de cet acide dans le kombucha, puis sa concentration en masse $c_m$.',
    '4. Quelle espèce du couple prédomine au début du titrage ? Et à l’équivalence ?',
    '1. Écrire l’équation de la réaction support du titrage. Quels ions sont spectateurs ?',
    '2. Expliquer, à l’aide des conductivités molaires ioniques, pourquoi $\\sigma$ diminue avant l’équivalence puis augmente après.',
    '3. Déterminer le volume équivalent $V_E$, puis la quantité de matière d’acide sulfamique dans les $20{,}0$ mL titrés.',
    '4. En déduire la masse d’acide sulfamique dans les $0{,}500$ g de poudre, puis sa pureté. L’indication de l’étiquette est-elle vérifiée ?',
    '1. Calculer la concentration $c_{\\text{étiq}}$ d’acide formique annoncée par l’étiquette, en mol/L. Montrer qu’on ne pourrait pas titrer directement $10{,}0$ mL de $S_0$, puis calculer le facteur de dilution $F$.',
    '2. Déterminer le volume équivalent $V_E$ par la méthode de la dérivée.',
    '3. Calculer la concentration $c_A$ de $S_1$, puis la concentration $c_0$ de la solution commerciale. En déduire son pourcentage en masse d’acide formique.',
    '4. Calculer l’incertitude-type $u(c_0)$. Le résultat du contrôle est-il compatible avec l’étiquette ?',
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
    (1, 1): {},
    (1, 2): {"VE": G_(VE1, "mL")},
    (1, 3): {"nA": G_(nA1, "mol"), "cB": G_(CB1, "molparL"), "VE": G_(VE1 / 1000, "L"), "mA": G_(mA1, "g"), "M": G_(M1, "gparmol")},
    (1, 4): {"mA": G_(mA1r, "g"), "m": G_(MH1, "g")},
    (2, 1): {"VE": G_(VE2, "mL")},
    (2, 2): {"VE": G_(VE2, "mL"), "VB": G_(VE2 / 2, "mL")},
    (2, 3): {"nA": G_(n2, "mol"), "cB": G_(CB2, "molparL"), "VE": G_(VE2 / 1000, "L"), "cA": G_(cA2, "molparL"), "VA": G_(VA2 / 1000, "L"),
             "M": G_(M2, "gparmol"), "cm": G_(cm2, "gparL")},
    (2, 4): {},
    (3, 1): {},
    (3, 2): {},
    (3, 3): {"nA": G_(nA3, "mol"), "cB": G_(CB3, "molparL"), "VE": G_(VE3 / 1000, "L")},
    (3, 4): {"n": G_(n3, "mol"), "nA": G_(nA3, "mol"), "mA": G_(mA3, "g"), "M": G_(M3, "gparmol"), "p": G_(p3), "m": G_(m3, "g")},
    (4, 1): {"VA": G_(VA4, "mL"), "cB": G_(CB4, "molparL"), "F": G_(F4), "Vfiole": G_(FIO4, "mL"), "Vpipette": G_(PIP4, "mL")},
    (4, 2): {"VE": G_(VE_VRAI, "mL"), "VB": G_(VE_VRAI, "mL")},
    (4, 3): {"cA": G_(cA4, "molparL"), "cB": G_(CB4, "molparL"), "VE": G_(VE4, "mL"), "VA": G_(VA4, "mL"), "c0": G_(c04, "molparL"), "F": G_(F4)},
    (4, 4): {"c0": G_(c04, "molparL")},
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


CONVERSIONS = [(0, None), (1, None), (2, None), (100, None), (1000, None), (1, "L"), (1000, "mL"), (F(1, 1000), None)]
NOMBRES = {
    1: deux((MH1, "g"), (CB1, "molparL"), (VE1, "mL"), (VE1 / 1000, "L"), (M1, "gparmol"), (EXTRA, None), (VIERGE, None), (AVANT1, "mL"), (ERR12_V, "mL"),
            (ERR12_V / 1000, "L"), (ERR12, "mol"), (nA1, "mol"), (mA1r, "g"), (acid1, None), (ERR13, "mol"), (arr(ERR13 * M1, 1), "g"), (ERR14, None),
            (-1, None), (17, None), (33, None)),
    2: deux((VA2, "mL"), (VA2 / 1000, "L"), (CB2, "molparL"), (MH, "gparmol"), (MC, "gparmol"), (MO, "gparmol"), (VE2, "mL"), (VE2 / 1000, "L"), (PHE2, None),
            (PK2, None), (PH0_2, None), (VE2 / 2, "mL"), (n2, "mol"), (cA2, "molparL"), (M2, "gparmol"), (cm2, "gparL"), (arr(ERR23, 3), "molparL"),
            (FIG.EX2_V1, "mL"), (arr(F(FIG.EX2_V2).limit_denominator(10 ** 6), 0), "mL"), (16, "mL"), (arr((16 - VE2) / VE2, 2), None),
            (arr((16 - VE2) / VE2, 2) * 100, None), (7, None), (4, None), (6, None), (3, None), (8, None), (12, None))
       + deux(*[(v_, None) for _, v_ in FIG.EX2_PKAS]),
    3: deux((M3, "gparmol"), (ETIQ3, None), (m3, "g"), (FIOLE3, "mL"), (PRISE3, "mL"), (EAU3, "mL"), (CB3, "molparL"), (VE3, "mL"), (VE3 / 1000, "L"),
            (nA3, "mol"), (fac3, None), (n3, "mol"), (mA3, "g"), (arr(mA3, 2), "g"), (p3, None), (arr(p3 * 100, 0), None), (VTOT3, "mL"), (VTOT3 + V16, "mL"),
            (V16, "mL"), (V16, None), (arr((VTOT3 + V16) / VTOT3, 2), None), (arr((VTOT3 + V16) / VTOT3, 2) * 100 - 100, None), (7, "mL"), (9, "mL"),
            (VTOT3 / 1000, None), (arr(nA3 / (VTOT3 / 1000), 4), "molparL"), (PRISE3 / 1000, None), (nA3 / (PRISE3 / 1000), "molparL"), (arr(nA3 * M3, 3), "g"),
            (arr(arr(nA3 * M3, 3) / m3, 2), None), (arr(arr(nA3 * M3, 3) / m3, 2) * 100, None), (4, None), (3, None),
            (LAMS["H3O"] - LAMS["Na"], None), (LAMS["Na"] + LAMS["HO"], None),
            (arr(F(FIG.EX3_POINTS[0][1]).limit_denominator(10 ** 6), 0), "mSparm"),
            (arr(F(min(s_ for _, s_ in FIG.EX3_POINTS)).limit_denominator(10 ** 6), 0), "mSparm"))
       + deux(*[(v_, None) for v_ in LAMS.values()]),
    4: deux((W4, None), (RHO4, "gparmL"), (PIP4, "mL"), (FIO4, "mL"), (VA4, "mL"), (CB4, "molparL"), (BUR4, "mL"), (UVE, "mL"), (UVA, "mL"), (UCB, "molparL"),
            (M4, "gparmol"), (MASSE1L, "g"), (MASSE1L, "gparL"), (W4 / 100, None), (MACIDE1L, "g"), (arr(CETIQ, 2), "molparL"), (arr(VE0, -2), "mL"),
            (arr(VE0, -2) / 1000, "L"), (arr(VE0 / BUR4, -2), None), (F4, None), (arr(VE_ATT, 0), "mL"), (arr(W4 / 100 * RHO4 / M4, 4), "molparL"), (VE4, "mL"),
            (13, "mL"), (17, "mL"), (FIG.EX4_DMAX, None), (FIG.EX4_DMAX, "mL"), (cA4, "molparL"), (c04, "molparL"), (mf4, "g"), (arr(w4, 3), None),
            (arr(w4, 3) * 100, None), (arr(cA4 * M4 / MASSE1L, 4), None), (arr(cA4 * M4 / MASSE1L, 4) * 100, None), (T1, None), (T2, None), (T3, None),
            (arr_sci(S4, 2), None), (UREL, None), (U4, "molparL"), (U4, None), (arr(U4, 1), "molparL"), (arr(Z4, 1), None), (T1 + T2 + T3, None),
            (UCB, None), (-4, None), (4, None), (3, None), (25, "mL"), (1, "L"), (ERR42, "molparL")),
}


def inventaire(zone, liste, ou):
    si_ok, nus_ok = permis(liste + CONVERSIONS)
    zone = re.sub(r"^\*[^*\n]+\*$", " ", zone, flags=re.M)                        # ligne de thème (relue plus loin)
    zone = re.sub(r"^(?:\d+\. |#### Question \d+ :)", " ", zone, flags=re.M)     # numéros des questions (relus plus loin)
    zone = re.sub(r"\[IMAGE_\d+\]|\{Lycée\}|\*\*Document \d", " ", zone)
    zone = re.sub(r"questions? \d(?: et \d)?|document \d|exercice \d|S_[01S]|S₁|S₀|_\{\d+\}|_\d|\^\{?[-+]\}?(?!\d)|\\mathrm\{[^{}$]*\}", " ", zone)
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


LUS_MIN = {1: 65, 2: 67, 3: 88, 4: 129}
for k in sorted(EN):
    lus_ = inventaire(EN[k] + CO[k], NOMBRES[k], f"Ex{k}")
    ok(lus_ >= LUS_MIN[k], f"Ex{k} : {lus_} nombres relus")
# grandeurs écrites dans les corrigés : seulement celles dont la dimension est connue
for k in sorted(CO):
    for g_ in re.findall(r"(?<![\\\w{])([A-Za-z](?:_\{?\\?\w+(?:\{\w+\})?\}?)?'?)(?:\^2)?\s*&?=", CO[k]):
        ok(norm(g_).strip() in SYMB_DIM, f"Ex{k} : grandeur inconnue {g_}")
# classes citées : la Terminale seulement (la Première une fois, dans le lien retour de la page du tableau d'avancement)
for champ in ("titre", "titreSeo", "titreCourt", "description", "chapo", "resume", "theme"):
    classes = re.findall(r"\b(Seconde|2de|Première|1re|Terminale|Tle|\de)\b", INFO[champ])
    ok(set(classes) <= {"Terminale", "Tle"}, f"{champ} : classes citées {classes}")
LIENS = ("Le [formulaire de la quantité de matière, de la concentration et de la dilution](/ressources-gratuites/physique-chimie/quantite-de-matiere-concentration/) "
         "rassemble les relations utiles aux titrages, les [exercices corrigés sur le tableau d’avancement]"
         "(/ressources-gratuites/exercices-corriges-physique-chimie/tableau-d-avancement-premiere/) établissent la relation à l’équivalence, et les [exercices "
         "corrigés sur la dilution](/ressources-gratuites/exercices-corriges-physique-chimie/dilution-seconde/) détaillent la préparation d’une solution fille, "
         "utilisée dans l’exercice 4.")
ok(LIENS in CORPS, "paragraphe des liens : texte des liens")
ok(not re.findall(r"\b(Seconde|2de|Première|1re|\de)\b", CORPS.replace(LIENS, "")), "classes citées dans la page")
ok(CORPS.count("c_A \\times V_A = c_B \\times V_E") == 1 and "$n_A = c_B \\times V_E$" in CORPS, "relation à l’équivalence : n_A = c_B × V_E, c_A × V_A = c_B × V_E")
ok("mille fois trop peu" in CORPS and "mille fois trop." in CORPS and "presque deux fois trop" in CORPS and "onze fois trop peu" in CORPS
   and "environ un tiers de trop" in CORPS and "surestimée de moitié" in CORPS,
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


def axes(c_, quoi, sx, sy, xs, ys, x0=0, y0=0):
    """Graduations du repère : l'étiquette de chaque valeur sous l'axe des abscisses, à gauche de l'axe des ordonnées, à sa place."""
    for v in xs:
        ok(any(n_[3] == f"${v}$" and "anchor=north" in n_[0] and proche(n_[1], (v - x0) * sx) and proche(n_[2], -0.08) for n_ in noeuds(c_)),
           f"{quoi} : graduation {v} de l’axe des abscisses")
    for v in ys:
        ok(any(n_[3] == f"${v}$" and "anchor=east" in n_[0] and proche(n_[1], -0.08) and proche(n_[2], (v - y0) * sy) for n_ in noeuds(c_)),
           f"{quoi} : graduation {v} de l’axe des ordonnées")


def releve(pts, sx, pas, x0=0):
    """Abscisses des points tracés → volumes de la grille de calcul (multiples de pas)."""
    res = []
    for x, y in pts:
        v = round((x / sx + x0) / pas) * pas
        ok(proche(x, (v - x0) * sx, 0.0011), f"point hors de la grille des volumes ({x})")
        res.append((v, y))
    return res


TEXTES = {
    'montage-du-titrage-de-l-huile': ['burette graduée :', 'solution d’hydroxyde', 'de potassium', 'bécher : huile, éthanol', 'et phénolphtaléine',
                                      'agitateur', 'magnétique'],
    'reaction-de-l-acide-oleique-avec-hydroxyde': ['acide oléique AH', '$\\mathrm{C_{17}H_{33}{-}COO\\textcolor{cProton}{H}}$', 'ion hydroxyde',
                                                   '$\\mathrm{HO^-}$', '$\\mathrm{H^+}$ cédé', '$\\mathrm{AH + HO^- \\longrightarrow A^- + H_2O}$',
                                                   'réaction support du titrage'],
    'virage-de-la-phenolphtaleine': ['$V_B = 0$', 'jaune pâle', '$V_B = 10{,}90$ mL', 'jaune pâle', '$\\mathrm{HO^-}$ versés', 'consommés',
                                     '$V_B = 11{,}00$ mL', 'rose persistant', 'premier excès', 'de $\\mathrm{HO^-}$'],
    'quantites-egales-a-l-equivalence': ['acide oléique dans $10{,}0$ g d’huile', 'ions $\\mathrm{HO^-}$ versés jusqu’à l’équivalence', '$n_A$',
                                         '$c_B \\times V_E = 2{,}20 \\times 10^{-4}$ mol'],
    'echelle-d-acidite-de-l-huile-d-olive': ['vierge extra', 'vierge', 'lampante', '$0$', '$0{,}4$', '$0{,}8$', '$1{,}2$', '$1{,}6$', '$2{,}0$',
                                             '$2{,}4$', '$2{,}8$', '\\%', 'huile titrée : $0{,}620$ \\%'],
    'courbe-de-titrage-du-kombucha': ['$0$', '$5$', '$10$', '$15$', '$20$', '$25$', '$30$', '$0$', '$2$', '$4$', '$6$', '$8$', '$10$', '$12$',
                                      '$14$', '$V_B$ (mL)', 'pH'],
    'methode-des-tangentes': ['$0$', '$5$', '$10$', '$15$', '$20$', '$25$', '$30$', '$0$', '$2$', '$4$', '$6$', '$8$', '$10$', '$12$', '$14$',
                              '$V_B$ (mL)', 'pH', '$E$', '$V_E = 15{,}0$ mL', '$\\mathrm{pH}_E \\approx 8{,}7$'],
    'ph-a-la-demi-equivalence': ['$0$', '$5$', '$10$', '$15$', '$20$', '$25$', '$30$', '$0$', '$2$', '$4$', '$6$', '$8$', '$10$', '$12$', '$14$',
                                 '$V_B$ (mL)', 'pH', '$\\dfrac{V_E}{2} = 7{,}5$ mL', '$\\mathrm{pH} = \\mathrm{p}K_A \\approx 4{,}8$'],
    'du-volume-equivalent-a-la-concentration': ['$V_E = 15{,}0$ mL', '$\\times\\, c_B$', '$n = 1{,}50 \\times 10^{-3}$ mol', '$\\div\\, V_A$',
                                                '$c_A = 7{,}50 \\times 10^{-2}$ mol/L', '$\\times\\, M$', '$c_m = 4{,}50$ g/L'],
    'diagramme-de-predominance-acide-ethanoique': ['$0$', '$2$', '$4$', '$6$', '$8$', '$10$', '$12$', 'pH', '$\\mathrm{p}K_A = 4{,}8$',
                                                   '$\\mathrm{CH_3COOH}$', '$\\mathrm{CH_3COO^-}$', 'début : $\\mathrm{pH} \\approx 2{,}9$',
                                                   'équivalence : $\\mathrm{pH} \\approx 8{,}7$'],
    'conductivite-pendant-le-titrage': ['$0$', '$2$', '$4$', '$6$', '$8$', '$10$', '$12$', '$14$', '$16$', '$0$', '$20$', '$40$', '$60$', '$80$',
                                        '$V_B$ (mL)', '$\\sigma$ (mS/m)'],
    'reaction-support-du-titrage-conductimetrique': ['dans le bécher', '$\\mathrm{H_3O^+}$ et $\\mathrm{A^-}$', 'versés par la burette',
                                                     '$\\mathrm{Na^+}$ et $\\mathrm{HO^-}$', '$\\mathrm{H_3O^+ + HO^- \\longrightarrow 2\\,H_2O}$',
                                                     'ions spectateurs : $\\mathrm{A^-}$ et $\\mathrm{Na^+}$'],
    'conductivites-molaires-ioniques': ['$\\mathrm{H_3O^+}$', '$35{,}0$', '$\\mathrm{HO^-}$', '$19{,}9$', '$\\mathrm{Na^+}$', '$5{,}0$',
                                        '$\\lambda$ (mS·m²/mol)', 'avant $E$ : $\\mathrm{H_3O^+}$ remplacé par $\\mathrm{Na^+}$, $\\sigma$ diminue',
                                        'après $E$ : $\\mathrm{Na^+}$ et $\\mathrm{HO^-}$ ajoutés, $\\sigma$ augmente'],
    'intersection-des-deux-droites': ['$0$', '$2$', '$4$', '$6$', '$8$', '$10$', '$12$', '$14$', '$16$', '$0$', '$20$', '$40$', '$60$', '$80$',
                                      '$V_B$ (mL)', '$\\sigma$ (mS/m)', '$V_E = 8{,}0$ mL'],
    'purete-de-la-poudre-detartrante': ['acide sulfamique : $0{,}4855$ g', 'poudre pesée : $0{,}500$ g', '$97$ \\% de la masse', 'autres'],
    'courbe-et-derivee-acide-formique': ['$0$', '$5$', '$10$', '$15$', '$20$', '$25$', '$0$', '$2$', '$4$', '$6$', '$8$', '$10$', '$12$', '$14$',
                                         '$V_B$ (mL)', 'pH', '$5$', '$10$', '$15$', '$20$', '$\\dfrac{\\mathrm{dpH}}{\\mathrm{d}V_B}$ (mL$^{-1}$)',
                                         'pH', 'dérivée'],
    'dilution-de-l-acide-formique': ['pipette jaugée', '$1{,}00$ mL', 'versée dans', 'fiole jaugée', '$500{,}0$ mL', 'complétée à l’eau',
                                     'jusqu’au trait de jauge', '$F = \\dfrac{500{,}0}{1{,}00} = 500$'],
    'pic-de-la-derivee': ['$13$', '$14$', '$15$', '$16$', '$17$', '$0$', '$5$', '$10$', '$15$', '$20$', '$V_B$ (mL)',
                          '$\\dfrac{\\mathrm{dpH}}{\\mathrm{d}V_B}$ (mL$^{-1}$)', 'maximum de la dérivée', '$V_E \\approx 14{,}9$ mL'],
    'masse-d-acide-dans-un-litre': ['acide : $685$ g', 'eau', '$1$ L de solution : $1\\,140$ g', '$60{,}1$ \\%'],
    'mesure-et-valeur-de-l-etiquette': ['$14{,}4$', '$14{,}6$', '$14{,}8$', '$15{,}0$', '$15{,}2$', '$15{,}4$', 'mol/L',
                                        'mesure : $c_0 = 14{,}9$ mol/L', 'étiquette : $14{,}87$ mol/L', '$\\pm\\, 2u$'],
    'carte-exercices-titrages': ['Titrages', 'Exercices corrigés · Terminale', 'L’acidité d’une huile d’olive', 'Le kombucha',
                                 'Le détartrant à l’acide sulfamique', 'Type bac : l’acide formique des apiculteurs'],
}
ok(list(TEXTES) == noms_fig, "figures : liste ou ordre ≠ TEXTES")
for nom, attendus in TEXTES.items():
    ok(textes(code.get(nom, "")) == attendus, f"{nom} : textes du schéma ≠ attendus ({textes(code.get(nom, ''))[:4]}…)")
T_ = TEXTES
ok(f"$c_B \\times V_E = {sci(nA1, 2)}$ mol" in T_["quantites-egales-a-l-equivalence"]
   and f"huile titrée : ${fr(acid1, 3)}$ \\%" in T_["echelle-d-acidite-de-l-huile-d-olive"] and f"$V_B = {fr(VE1, 2)}$ mL" in T_["virage-de-la-phenolphtaleine"]
   and f"$V_B = {fr(AVANT1, 2)}$ mL" in T_["virage-de-la-phenolphtaleine"]
   and f"$V_E = {fr(VE2, 1)}$ mL" in T_["methode-des-tangentes"] and f"$\\mathrm{{pH}}_E \\approx {fr(PHE2, 1)}$" in T_["methode-des-tangentes"]
   and f"$\\dfrac{{V_E}}{{2}} = {fr(VE2 / 2, 1)}$ mL" in T_["ph-a-la-demi-equivalence"]
   and f"$\\mathrm{{pH}} = \\mathrm{{p}}K_A \\approx {fr(PK2, 1)}$" in T_["ph-a-la-demi-equivalence"]
   and T_["du-volume-equivalent-a-la-concentration"][0::2] == [f"$V_E = {fr(VE2, 1)}$ mL", f"$n = {sci(n2, 2)}$ mol", f"$c_A = {sci(cA2, 2)}$ mol/L",
                                                               f"$c_m = {fr(cm2, 2)}$ g/L"]
   and f"$\\mathrm{{p}}K_A = {fr(PK2, 1)}$" in T_["diagramme-de-predominance-acide-ethanoique"]
   and f"début : $\\mathrm{{pH}} \\approx {fr(PH0_2, 1)}$" in T_["diagramme-de-predominance-acide-ethanoique"]
   and f"équivalence : $\\mathrm{{pH}} \\approx {fr(PHE2, 1)}$" in T_["diagramme-de-predominance-acide-ethanoique"]
   and [f"${fr(v_, 1)}$" for v_ in LAMS.values()] == [t_ for t_ in T_["conductivites-molaires-ioniques"] if re.fullmatch(r"\$\d+\{,\}\d\$", t_)]
   and f"$V_E = {fr(VE3, 1)}$ mL" in T_["intersection-des-deux-droites"]
   and f"acide sulfamique : ${fr(mA3)}$ g" in T_["purete-de-la-poudre-detartrante"] and f"poudre pesée : ${fr(m3, 3)}$ g" in T_["purete-de-la-poudre-detartrante"]
   and f"${fr(ETIQ3)}$ \\% de la masse" in T_["purete-de-la-poudre-detartrante"]
   and f"$F = \\dfrac{{{fr(FIO4, 1)}}}{{{fr(PIP4, 2)}}} = {fr(F4)}$" in T_["dilution-de-l-acide-formique"]
   and f"$V_E \\approx {fr(VE4, 1)}$ mL" in T_["pic-de-la-derivee"] and f"acide : ${fr(arr(mf4, 0))}$ g" in T_["masse-d-acide-dans-un-litre"]
   and f"$1$ L de solution : ${fr(MASSE1L)}$ g" in T_["masse-d-acide-dans-un-litre"] and f"${fr(arr(w4 * 100, 1), 1)}$ \\%" in T_["masse-d-acide-dans-un-litre"]
   and f"mesure : $c_0 = {fr(c04, 1)}$ mol/L" in T_["mesure-et-valeur-de-l-etiquette"]
   and f"étiquette : ${fr(CREF, 2)}$ mol/L" in T_["mesure-et-valeur-de-l-etiquette"], "textes des schémas ≠ valeurs recalculées")
# les images des énoncés ne donnent pas les réponses
REPONSES = {
    "montage-du-titrage-de-l-huile": ["11,00", "11{,}00", "2,20", "2{,}20", "6,20", "6{,}20", "0,620", "0{,}620", "rose", "vierge", "%"],
    "courbe-de-titrage-du-kombucha": ["15,0", "15{,}0", "15 mL", "15$ mL", "8,7", "8{,}7", "4,8", "4{,}8", "7,5", "7{,}5", "éthanoïque", "E", "tangente"],
    "conductivite-pendant-le-titrage": ["8,0", "8{,}0", "8 mL", "V_E", "E", "17", "4,0", "droite", "droites"],
    "courbe-et-derivee-acide-formique": ["14,9", "14{,}9", "V_E", "E", "maximum", "60,1", "14,87", "15 mL"],
}
for nom, reps in REPONSES.items():
    tout = " ".join(textes(code.get(nom, ""))) + " " + next((f["alt"] for f in INFO["figures"] if f["nom"] == nom), "")
    for rep in reps:
        ok(not re.search(rf"(?<![\w,{{]){re.escape(rep)}(?![\w,}}])", tout), f"{nom} : l’énoncé donne une réponse ({rep})")
    ok("otGreenDark" not in code.get(nom, "otGreenDark") and "cTangente" not in code.get(nom, "") and "cDroite" not in code.get(nom, ""),
       f"{nom} : ni réponse en vert, ni tangente, ni droite dans l’énoncé")

# --- Ex1 : le montage (burette au-dessus du bécher, sans réponse)
c1 = code.get("montage-du-titrage-de-l-huile", "")
bur = [r for r in rectangles(c1) if "fill=cPotasse" in r[0]]
bec = [r for r in rectangles(c1) if r[0] == "cHuile"]
ok(len(bur) == 1 and len(bec) == 1 and bec[0][1] < bur[0][1] < bur[0][3] < bec[0][3] and bur[0][2] > bec[0][4] + 0.5, "montage : burette au-dessus du bécher d’huile")
# --- Ex1 Q1 : l'ion H⁺ de COOH passe de l'acide à l'ion hydroxyde
c2 = code.get("reaction-de-l-acide-oleique-avec-hydroxyde", "")
m_ = re.search(r"\\draw\[cProton, .*?\] \(([\d.]+),([\d.]+)\) \.\. controls .* \.\. \(([\d.]+),([\d.]+)\);", c2)
boites2 = {r[0].split("fill=")[1].split(",")[0]: r for r in rectangles(c2) if "fill=" in r[0]}
formule2 = [n_ for n_ in noeuds(c2) if "COO\\textcolor{cProton}{H}" in n_[3]]
ok(m_ is not None and "cHuile" in boites2 and "cPotasse" in boites2 and boites2["cHuile"][1] < float(m_.group(1)) < boites2["cHuile"][3]
   and boites2["cPotasse"][1] < float(m_.group(3)) < boites2["cPotasse"][3] and proche(float(m_.group(4)), boites2["cPotasse"][4] + 0.05, 0.06)
   and len(formule2) == 1 and "anchor=east" in formule2[0][0] and 0.1 < formule2[0][1] - float(m_.group(1)) < 0.3
   and "\\textcolor{cProton}{H}}$" in c2, "réaction : flèche du H de COOH, dernière lettre de la formule, vers l’ion hydroxyde")
# --- Ex1 Q2 : deux béchers jaune pâle (avant l'équivalence), puis un rose (premier excès d'ions HO⁻)
c3 = code.get("virage-de-la-phenolphtaleine", "")
liq = [r for r in rectangles(c3) if r[0] in ("cHuile", "cRose")]
vols3 = [F(mv_.replace("{,}", ".")) if mv_ != "0" else F(0) for mv_ in re.findall(r"\$V_B = ([\d{,}]+)\$", " ".join(T_["virage-de-la-phenolphtaleine"]))]
ok([r[0] for r in liq] == ["cHuile", "cHuile", "cRose"] and vols3 == [0, AVANT1, VE1] and liq[0][1] < liq[1][1] < liq[2][1],
   "virage : deux béchers jaune pâle puis un rose, aux bons volumes, de gauche à droite")
ok(T_["virage-de-la-phenolphtaleine"].count("jaune pâle") == 2 and "rose persistant" in T_["virage-de-la-phenolphtaleine"], "virage : couleurs écrites")
# --- Ex1 Q3 : deux barres de même longueur
c4 = code.get("quantites-egales-a-l-equivalence", "")
b4 = [r for r in rectangles(c4) if r[0].endswith(("fill=cHuile", "fill=cPotasse"))]
ok(len(b4) == 2 and proche(b4[0][3] - b4[0][1], b4[1][3] - b4[1][1]) and proche(b4[0][1], b4[1][1]), "bilan : acide titré et ions versés, barres égales")
# --- Ex1 Q4 : échelle d'acidité (2,7 cm par point de pourcentage, de 0 à 2,8 %)
c5 = code.get("echelle-d-acidite-de-l-huile-d-olive", "")
k5 = 2.7
z5 = {r[0]: r for r in rectangles(c5) if r[0] in ("otGreen!35", "otOrange!40", "otRed!30")}
fl5 = [s_ for s_ in segments(c5) if s_[0].startswith("otInk, line width=1.2pt")]
ok(len(z5) == 3 and proche(z5["otGreen!35"][1], 0) and proche(z5["otGreen!35"][3], float(EXTRA) * k5) and proche(z5["otOrange!40"][1], float(EXTRA) * k5)
   and proche(z5["otOrange!40"][3], float(VIERGE) * k5) and proche(z5["otRed!30"][1], float(VIERGE) * k5) and proche(z5["otRed!30"][3], 2.8 * k5)
   and len(fl5) == 1 and proche(fl5[0][1], float(acid1) * k5) and proche(fl5[0][3], float(acid1) * k5) and fl5[0][2] > fl5[0][4] > 0.5 and fl5[0][4] - 0.5 < 0.05,
   "échelle : zones vierge extra, vierge et lampante, flèche à l’échelle")
ok([n_[3] for n_ in noeuds(c5) if n_[3] in ("vierge extra", "vierge", "lampante")] == ["vierge extra", "vierge", "lampante"], "échelle : noms des zones")
for i_ in range(8):
    v = F(4 * i_, 10)
    ok(any(n_[3] == f"${fr(v, 1) if v else '0'}$" and proche(n_[1], float(v) * k5) for n_ in noeuds(c5)), f"échelle : graduation {fr(v, 1)}")

# --- Ex2 : courbes de pH recalculées (6,6 cm pour 30 mL, 4,2 cm pour 14 unités de pH)
SX2, SY2 = 6.6 / 30, 4.2 / 14
for nom in ("courbe-de-titrage-du-kombucha", "methode-des-tangentes", "ph-a-la-demi-equivalence"):
    c_ = code.get(nom, "")
    axes(c_, nom, SX2, SY2 * 1, [0, 5, 10, 15, 20, 25, 30], [0, 2, 4, 6, 8, 10, 12, 14])
    cs_ = courbes(c_, "cKombucha")
    ok(len(cs_) == 1 and len(cs_[0]) >= 120, f"{nom} : une courbe d’au moins 120 points")
    for v, y in releve(cs_[0] if cs_ else [], SX2, 0.05):
        ok(proche(y, ph2(v) * SY2, 0.0011), f"{nom} : point de la courbe faux (V = {v:.2f} mL)")
    ok(cs_ and proche(cs_[0][0][0], 0) and proche(cs_[0][-1][0], 30 * SX2), f"{nom} : courbe de 0 à 30 mL")
c7 = code.get("methode-des-tangentes", "")
tg = [s for s in segments(c7) if s[0].startswith("cTangente")]
ok(len(tg) == 3, "tangentes : deux tangentes et la droite équidistante")
if len(tg) == 3:
    pente = [(s[4] - s[2]) / SY2 / ((s[3] - s[1]) / SX2) for s in tg]
    orig = [s[2] / SY2 - pente[i] * s[1] / SX2 for i, s in enumerate(tg)]
    d2 = lambda v: (ph2(v + 1e-3) - ph2(v - 1e-3)) / 2e-3                     # noqa: E731
    ok(abs(pente[0] - pente[1]) < 0.002 and abs(pente[0] - pente[2]) < 0.002, "tangentes : les trois droites sont parallèles")
    ok(abs(pente[0] - d2(float(FIG.EX2_V1))) < 0.003 and abs(ph2(float(FIG.EX2_V1)) - (pente[0] * float(FIG.EX2_V1) + orig[0])) < 0.01,
       "tangentes : la première touche la courbe à 10 mL")
    v2 = float(FIG.EX2_V2)
    ok(abs(pente[1] - d2(v2)) < 0.003 and abs(ph2(v2) - (pente[1] * v2 + orig[1])) < 0.01 and arr(F(v2).limit_denominator(1000), 0) == 18,
       "tangentes : la seconde touche la courbe vers 18 mL, après le saut")
    ok(abs(orig[2] - (orig[0] + orig[1]) / 2) < 0.01 and "dash pattern" in tg[2][0], "tangentes : droite en pointillés à égale distance des deux")
    lo_, hi_ = 14.0, 16.0
    for _ in range(80):
        mi_ = (lo_ + hi_) / 2
        lo_, hi_ = (mi_, hi_) if ph2(mi_) < pente[2] * mi_ + orig[2] else (lo_, mi_)
    ok(arr(F(lo_).limit_denominator(10 ** 6), 1) == VE2, "tangentes : la droite équidistante coupe la courbe à V_E")
    e7 = [c for c in cercles(c7) if c[0] == "otGreenDark"]
    ok(len(e7) == 1 and proche(e7[0][1], float(VE2) * SX2) and proche(e7[0][2], ph2(float(VE2)) * SY2), "tangentes : point E sur la courbe, en V_E")
e8 = [c for c in cercles(code.get("ph-a-la-demi-equivalence", "")) if c[0] == "otGreenDark"]
ok(len(e8) == 1 and proche(e8[0][1], float(VE2 / 2) * SX2) and proche(e8[0][2], ph2(float(VE2 / 2)) * SY2), "demi-équivalence : point de la courbe en V_E / 2")
# --- Ex2 Q4 : diagramme de prédominance (0,5 cm par unité de pH)
c10 = code.get("diagramme-de-predominance-acide-ethanoique", "")
k10 = 0.5
z10 = {r[0]: r for r in rectangles(c10) if r[0] in ("cAcide!22", "cBase!18")}
ok(len(z10) == 2 and proche(z10["cAcide!22"][1], 0) and proche(z10["cAcide!22"][3], float(PK2) * k10) and proche(z10["cBase!18"][1], float(PK2) * k10),
   "prédominance : frontière au pKa")
fl10 = sorted(s[1] for s in segments(c10) if s[0].startswith("otGreenDark, line width=1.1pt"))
ok([round(x / k10, 3) for x in fl10] == [float(PH0_2), float(PHE2)], "prédominance : flèches au pH du début et de l’équivalence")
na10 = noeud(c10, "$\\mathrm{CH_3COOH}$")
nb10 = noeud(c10, "$\\mathrm{CH_3COO^-}$")
ok(na10[1] < float(PK2) * k10 < nb10[1] and "cAcide" in na10[0] and "cBase" in nb10[0], "prédominance : acide à gauche, base à droite")
for v in range(0, 13, 2):
    ok(any(n_[3] == f"${v}$" and proche(n_[1], v * k10) for n_ in noeuds(c10)), f"prédominance : graduation {v}")

# --- Ex3 : conductivité par la loi de Kohlrausch, dilution comprise (6,4 cm pour 16 mL, 4,0 cm pour 80 mS/m)
SX3, SY3 = 6.4 / 16, 4.0 / 80


def sigma3(v):
    nb = CB3 * F(v) / 1000
    vt = (PRISE3 + EAU3 + F(v)) / 10 ** 6
    la = F(FIG.EX3_LAMBDA_A).limit_denominator(1000)
    if nb < nA3:
        s = LAMS["H3O"] * (nA3 - nb) + LAMS["Na"] * nb + la * nA3
    else:
        s = LAMS["HO"] * (nb - nA3) + LAMS["Na"] * nb + la * nA3
    return s / vt


for nom in ("conductivite-pendant-le-titrage", "intersection-des-deux-droites"):
    c_ = code.get(nom, "")
    axes(c_, nom, SX3, SY3, [0, 2, 4, 6, 8, 10, 12, 14, 16], [0, 20, 40, 60, 80])
    pts3 = [c for c in cercles(c_) if c[0] == "cSigma"]
    ok(len(pts3) == 17, f"{nom} : 17 mesures, une par millilitre")
    for i_, c in enumerate(pts3):
        ok(proche(c[1], i_ * SX3) and proche(c[2], float(sigma3(i_)) * SY3), f"{nom} : mesure à {i_} mL ≠ loi de Kohlrausch")
c14 = code.get("intersection-des-deux-droites", "")
dr = [s for s in segments(c14) if s[0].startswith("cDroite")]
ok(len(dr) == 2, "droites : deux droites")
if len(dr) == 2:
    def sur(s, v):
        x, y = v * SX3, float(sigma3(v)) * SY3
        return abs((s[4] - s[2]) * (x - s[1]) - (y - s[2]) * (s[3] - s[1])) / math.hypot(s[3] - s[1], s[4] - s[2]) < 0.003
    ok(sur(dr[0], 0) and sur(dr[0], 7) and sur(dr[1], 9) and sur(dr[1], 16), "droites : par les mesures de 0 et 7 mL, puis de 9 et 16 mL")
    a1, a2 = (dr[0][4] - dr[0][2]) / (dr[0][3] - dr[0][1]), (dr[1][4] - dr[1][2]) / (dr[1][3] - dr[1][1])
    b1, b2 = dr[0][2] - a1 * dr[0][1], dr[1][2] - a2 * dr[1][1]
    xi = (b2 - b1) / (a1 - a2)
    ok(a1 < 0 < a2 and -a1 > a2 and arr(F(xi / SX3).limit_denominator(10 ** 6), 1) == VE3, "droites : descente plus raide, intersection à V_E")
    e14 = [c for c in cercles(c14) if c[0] == "otGreenDark"]
    ok(len(e14) == 1 and proche(e14[0][1], xi, 0.004) and proche(e14[0][2], a1 * xi + b1, 0.004), "droites : point d’intersection marqué")
    ok(proche(dr[0][1], 0) and proche(dr[1][3], 16 * SX3) and 1 <= dr[0][3] / SX3 - xi / SX3 <= 2 and 0.5 <= xi / SX3 - dr[1][1] / SX3 <= 1.5,
       "droites : de 0 mL à un peu après l’intersection, puis d’un peu avant jusqu’à 16 mL")
# --- Ex3 Q2 : barres des conductivités molaires ioniques (0,15 cm par mS·m²/mol)
b13 = [r for r in rectangles(code.get("conductivites-molaires-ioniques", "")) if re.match(r"c(Hydronium|Hydroxyde|Sodium)", r[0])]
ok([round(r[3] / 0.15, 2) for r in b13] == [float(v_) for v_ in LAMS.values()] and all(proche(r[1], 0) for r in b13), "barres des conductivités à l’échelle")
# --- Ex3 Q4 : pureté (12 cm par gramme)
b15 = [r for r in rectangles(code.get("purete-de-la-poudre-detartrante", "")) if r[0].endswith(("fill=cPoudre", "fill=otOrange!45"))]
ok(len(b15) == 2 and proche(b15[0][3], float(mA3) * 12) and proche(b15[1][1], float(mA3) * 12) and proche(b15[1][3], float(m3) * 12),
   "pureté : barres à l’échelle")

# --- Ex4 : pH et dérivée recalculés (6,0 cm pour 25 mL, 4,2 cm pour 14 unités de pH, 4,2 cm pour 20 mL⁻¹)
CA4_VRAI = CETIQ / F4
PKA4 = F(FIG.EX4_PKA).limit_denominator(1000)
ph4 = lambda v: ph_exact(CA4_VRAI, VA4, CB4, v, PKA4)                       # noqa: E731
der4 = lambda v: (ph4(v + 0.1) - ph4(v - 0.1)) / 0.2                          # noqa: E731
SX4, SY4, SD4 = 6.0 / 25, 4.2 / 14, 4.2 / FIG.EX4_DMAX
c16 = code.get("courbe-et-derivee-acide-formique", "")
axes(c16, "énoncé 4", SX4, SY4, [0, 5, 10, 15, 20, 25], [0, 2, 4, 6, 8, 10, 12, 14])
cp16, cd16 = courbes(c16, "cFormique"), [[(float(x), float(y)) for x, y in re.findall(PT, m.group(1))]
                                          for m in re.finditer(r"\\draw\[cDerivee, line width=1.1pt, line join=round\] plot coordinates \{([^{}]*)\};", c16)]
ok(len(cp16) == 1 and len(cd16) == 1 and len(cp16[0]) >= 150, "énoncé 4 : une courbe de pH et une courbe dérivée")
for v, y in releve(cp16[0] if cp16 else [], SX4, 0.01):          # grille : quarts de mL, puis 0,02 mL autour du saut
    ok(proche(y, ph4(max(v, 0)) * SY4, 0.0011), f"énoncé 4 : pH faux (V = {v:.2f} mL)")
for v, y in releve(cd16[0] if cd16 else [], SX4, 0.01):
    ok(proche(y, der4(v) * SD4, 0.0011), f"énoncé 4 : dérivée fausse (V = {v:.2f} mL)")
for v in range(5, FIG.EX4_DMAX + 1, 5):
    ok(any(n_[3] == f"${v}$" and "anchor=west" in n_[0] and proche(n_[1], 6.08) and proche(n_[2], v * SD4) for n_ in noeuds(c16)), f"énoncé 4 : graduation {v} de la dérivée")
c18 = code.get("pic-de-la-derivee", "")
SX18, SY18 = 6.0 / 4, 3.6 / FIG.EX4_DMAX
axes(c18, "pic", SX18, SY18, [13, 14, 15, 16, 17], [0, 5, 10, 15, 20], x0=13)
cd18 = [[(float(x), float(y)) for x, y in re.findall(PT, m.group(1))]
        for m in re.finditer(r"\\draw\[cDerivee, line width=1.2pt, line join=round\] plot coordinates \{([^{}]*)\};", c18)]
ok(len(cd18) == 1, "pic : une courbe dérivée")
pts18 = releve(cd18[0] if cd18 else [], SX18, 0.01, x0=13)
for v, y in pts18:
    ok(proche(y, der4(v) * SY18, 0.0011), f"pic : dérivée fausse (V = {v:.2f} mL)")
vpic = max(pts18, key=lambda p_: p_[1])[0] if pts18 else 0
e18 = [c for c in cercles(c18) if c[0] == "otGreenDark"]
ok(len(e18) == 1 and proche(e18[0][1], (vpic - 13) * SX18) and proche(e18[0][2], der4(vpic) * SY18) and arr(F(vpic).limit_denominator(1000), 1) == VE4
   and abs(vpic - float(VE_VRAI)) < 0.03 and max(der4(v) for v, _ in pts18) < FIG.EX4_DMAX, "pic : maximum de la dérivée en V_E, sous le haut de l’axe")
# --- Ex4 Q3 : masse d'un litre (6,0 cm pour 1 140 g)
k19 = 6.0 / float(MASSE1L)
b19 = [r for r in rectangles(code.get("masse-d-acide-dans-un-litre", "")) if r[0].endswith(("fill=cFormique!45", "fill=cEau"))]
ok(len(b19) == 2 and proche(b19[0][3], float(mf4) * k19) and proche(b19[1][3], 6.0), "masse d’un litre : barres à l’échelle")
# --- Ex4 Q4 : intervalle de ± 2u autour de la mesure, valeur de l'étiquette (6 cm par mol/L, origine 14,3 mol/L)
c20 = code.get("mesure-et-valeur-de-l-etiquette", "")
k20, x20 = 6.0, F("14.3")
band = [r for r in rectangles(c20) if r[0] == "otGreenDark!25"]
ok(len(band) == 1 and proche(band[0][1], float((c04 - 2 * U4 - x20)) * k20) and proche(band[0][3], float((c04 + 2 * U4 - x20)) * k20),
   "incertitude : intervalle c0 ± 2u à l’échelle")
dot = [c for c in cercles(c20) if c[0] == "otGreenDark"]
fl20 = [s for s in segments(c20) if s[0].startswith("otInk, line width=1.2pt")]
ok(len(dot) == 1 and proche(dot[0][1], float(c04 - x20) * k20) and len(fl20) == 1 and proche(fl20[0][1], float(CETIQ - x20) * k20)
   and band and band[0][1] < fl20[0][1] < band[0][3], "incertitude : mesure au centre, étiquette dans l’intervalle")
for i_ in range(1, 12, 2):
    v = x20 + F(i_, 10)
    ok(any(n_[3] == f"${fr(v, 1)}$" and proche(n_[1], float(v - x20) * k20) for n_ in noeuds(c20)), f"incertitude : graduation {fr(v, 1)}")
# --- carte : titres des exercices
ok([th.strip() if k != "4" else f"Type bac : {th.strip()[0].lower()}{th.strip()[1:]}" for k, th in re.findall(r"^\| (\d) \| ([^|]+) \| [^|]+ \|$", CORPS, re.M)]
   == TEXTES["carte-exercices-titrages"][2:6], "carte : titres des exercices")
# une couleur par espèce ou par objet, propre à son exercice (la solution d'hydroxyde de sodium, cSoude, dans l'exercice 3)
PROPRES_COUL = {1: {"cHuile", "cPotasse", "cRose", "cProton"}, 2: {"cKombucha", "cTangente", "cAcide", "cBase"},
                3: {"cSigma", "cDroite", "cHydronium", "cHydroxyde", "cSodium", "cPoudre"}, 4: {"cFormique", "cDerivee", "cFiole", "cEau"}}
DEFINIES = set(re.findall(r"\\definecolor\{(c[A-Z]\w*)\}", FIG.PREAMBULE_EXTRA))
ok(DEFINIES == set().union(*PROPRES_COUL.values()) | {"cSoude"}, "couleurs définies = couleurs des exercices")
for nom, c_ in code.items():
    utilisees = set(re.findall(r"\b(c[A-Z][A-Za-z]*)\b", c_))
    ok(utilisees <= DEFINIES, f"{nom} : couleur inconnue {utilisees - DEFINIES}")
    ex_ = noms_fig.index(nom) // 5 + 1 if nom != "carte-exercices-titrages" else 0
    if ex_:
        autres_c = set().union(*(v_ for e_, v_ in PROPRES_COUL.items() if e_ != ex_))
        ok(not utilisees & autres_c, f"{nom} : couleur d’un autre exercice {utilisees & autres_c}")
        ok("cSoude" not in utilisees or ex_ == 3, f"{nom} : solution d’hydroxyde de sodium hors de l’exercice 3")

# --- descriptions des images (exactes)
ALTS_ATTENDUS = [
    'Le montage du titrage : une burette graduée contenant la solution d’hydroxyde de potassium, fixée à une potence, au-dessus d’un bécher qui contient l’huile dissoute dans l’éthanol et la phénolphtaléine, posé sur un agitateur magnétique',
    'L’acide oléique AH, C₁₇H₃₃–COOH, cède l’ion H⁺ de son groupe COOH à l’ion hydroxyde HO⁻, comme le montre une flèche ; réaction support du titrage : AH + HO⁻ → A⁻ + H₂O',
    'Trois béchers le long de l’axe des volumes versés : pour V_B = 0, le mélange est jaune pâle ; pour V_B = 10,90 mL, encore jaune pâle, car les ions HO⁻ versés sont consommés ; pour V_B = 11,00 mL, rose persistant, premier excès d’ions HO⁻',
    'Deux barres de même longueur : l’acide oléique contenu dans 10,0 g d’huile, n_A, et les ions HO⁻ versés jusqu’à l’équivalence, c_B × V_E = 2,20 × 10⁻⁴ mol',
    'Une échelle d’acidité graduée de 0 à 2,8 % : en vert, l’huile d’olive vierge extra, jusqu’à 0,8 % ; en orange, l’huile d’olive vierge, jusqu’à 2,0 % ; en rouge, l’huile lampante, au-delà ; une flèche marque l’huile titrée, à 0,620 %, dans la zone vierge extra',
    'Courbe de titrage du kombucha : le pH en fonction du volume V_B de solution d’hydroxyde de sodium versé, de 0 à 30 mL ; le pH part d’environ 3, monte lentement, fait un saut brutal, puis se stabilise au-dessus de 12',
    'Méthode des tangentes sur la courbe du kombucha : deux tangentes parallèles, de part et d’autre du saut de pH, et la droite parallèle à égale distance des deux, en pointillés, qui coupe la courbe au point E : V_E = 15,0 mL et pH_E ≈ 8,7',
    'Sur la courbe du kombucha, le point d’abscisse V_E / 2 = 7,5 mL : son ordonnée donne pH = pK_A ≈ 4,8',
    'Calcul en chaîne : V_E = 15,0 mL, multiplié par c_B, donne n = 1,50 × 10⁻³ mol ; divisé par V_A, c_A = 7,50 × 10⁻² mol/L ; multiplié par M, c_m = 4,50 g/L',
    'Diagramme de prédominance sur un axe de pH gradué de 0 à 12 : CH₃COOH prédomine à gauche de pK_A = 4,8, CH₃COO⁻ à droite ; une flèche marque le début du titrage, pH ≈ 2,9, une autre l’équivalence, pH ≈ 8,7',
    'La conductivité σ du mélange, en mS/m, en fonction du volume V_B versé, de 0 à 16 mL, un point de mesure par millilitre : σ part de 72 mS/m, diminue, puis augmente jusqu’à 59 mS/m',
    'Dans le bécher, les ions H₃O⁺ et A⁻ ; versés par la burette, les ions Na⁺ et HO⁻ ; réaction support : H₃O⁺ + HO⁻ → 2 H₂O ; ions spectateurs : A⁻ et Na⁺',
    'Barres des conductivités molaires ioniques, en mS·m²/mol : H₃O⁺ 35,0, HO⁻ 19,9 et Na⁺ 5,0 ; avant E, H₃O⁺ est remplacé par Na⁺ et σ diminue ; après E, Na⁺ et HO⁻ s’ajoutent et σ augmente',
    'Les points de mesure et les deux droites qui les modélisent, l’une avant et l’autre après l’équivalence ; elles se coupent pour V_E = 8,0 mL',
    'Une barre représente les 0,500 g de poudre pesée : l’acide sulfamique en occupe 0,4855 g, c’est-à-dire 97 % de la masse, le reste étant fait d’autres constituants',
    'Titrage de la solution diluée d’acide formique : le pH en fonction de V_B, de 0 à 25 mL, et sa dérivée dpH/dV_B, lue sur un axe de droite gradué de 5 à 20 ; la dérivée présente un pic étroit au moment du saut de pH',
    'Une pipette jaugée de 1,00 mL versée dans une fiole jaugée de 500,0 mL, complétée à l’eau jusqu’au trait de jauge : F = 500,0 / 1,00 = 500',
    'Agrandissement de la dérivée dpH/dV_B entre 13 et 17 mL : son maximum est atteint pour V_E ≈ 14,9 mL',
    'Une barre représente 1 L de solution commerciale, de masse 1 140 g : l’acide formique en occupe 685 g, c’est-à-dire 60,1 % de la masse, le reste étant de l’eau',
    'Un axe des concentrations gradué de 14,4 à 15,4 mol/L : la mesure, c_0 = 14,9 mol/L, avec son intervalle de plus ou moins 2u, et la valeur de l’étiquette, 14,87 mol/L, qui tombe dans cet intervalle',
    'Aperçu : exercices corrigés sur les titrages en Terminale, avec une courbe de titrage pH-métrique',
]
ok([f["alt"] for f in INFO["figures"]] == ALTS_ATTENDUS, "descriptions des images ≠ attendues")


def txt(x, d=None):
    return fr(x, d).replace("\\,", " ").replace("{,}", ",")


A_ = {f["nom"]: f["alt"] for f in INFO["figures"]}
ok(f"pour V_B = {txt(VE1, 2)} mL, rose persistant" in A_["virage-de-la-phenolphtaleine"]
   and f"pour V_B = {txt(AVANT1, 2)} mL, encore jaune pâle" in A_["virage-de-la-phenolphtaleine"]
   and f"c_B × V_E = {txt(arr_sci(nA1, 2) / F(10) ** -4, 2)} × 10⁻⁴ mol" in A_["quantites-egales-a-l-equivalence"]
   and f"à {txt(acid1, 3)} %, dans la zone vierge extra" in A_["echelle-d-acidite-de-l-huile-d-olive"]
   and f"jusqu’à {txt(EXTRA, 1)} %" in A_["echelle-d-acidite-de-l-huile-d-olive"] and f"jusqu’à {txt(VIERGE, 1)} %" in A_["echelle-d-acidite-de-l-huile-d-olive"]
   and f"V_E = {txt(VE2, 1)} mL et pH_E ≈ {txt(PHE2, 1)}" in A_["methode-des-tangentes"]
   and f"V_E / 2 = {txt(VE2 / 2, 1)} mL : son ordonnée donne pH = pK_A ≈ {txt(PK2, 1)}" in A_["ph-a-la-demi-equivalence"]
   and f"c_m = {txt(cm2, 2)} g/L" in A_["du-volume-equivalent-a-la-concentration"]
   and f"pK_A = {txt(PK2, 1)}" in A_["diagramme-de-predominance-acide-ethanoique"]
   and f"pH ≈ {txt(PH0_2, 1)}, une autre l’équivalence, pH ≈ {txt(PHE2, 1)}" in A_["diagramme-de-predominance-acide-ethanoique"]
   and f"H₃O⁺ {txt(LAMS['H3O'], 1)}, HO⁻ {txt(LAMS['HO'], 1)} et Na⁺ {txt(LAMS['Na'], 1)}" in A_["conductivites-molaires-ioniques"]
   and f"V_E = {txt(VE3, 1)} mL" in A_["intersection-des-deux-droites"]
   and f"les {txt(m3, 3)} g de poudre pesée : l’acide sulfamique en occupe {txt(mA3)} g, c’est-à-dire {txt(ETIQ3)} %" in A_["purete-de-la-poudre-detartrante"]
   and f"F = {txt(FIO4, 1)} / {txt(PIP4, 2)} = {txt(F4)}" in A_["dilution-de-l-acide-formique"]
   and f"V_E ≈ {txt(VE4, 1)} mL" in A_["pic-de-la-derivee"]
   and f"de masse {txt(MASSE1L)} g : l’acide formique en occupe {txt(arr(mf4, 0))} g, c’est-à-dire {txt(arr(w4 * 100, 1), 1)} %" in A_["masse-d-acide-dans-un-litre"]
   and f"c_0 = {txt(c04, 1)} mol/L" in A_["mesure-et-valeur-de-l-etiquette"] and f"l’étiquette, {txt(CREF, 2)} mol/L" in A_["mesure-et-valeur-de-l-etiquette"]
   and "σ part de 72 mS/m, diminue, puis augmente jusqu’à 59 mS/m" in A_["conductivite-pendant-le-titrage"]
   and arr(sigma3(0), 0) == 72 and arr(sigma3(16), 0) == 59, "descriptions : valeurs recalculées")
FAQ_ATTENDUE = [
    ['Comment trouver le volume équivalent avec la méthode des tangentes ?',
     'On trace deux tangentes à la courbe pH = f(V), parallèles entre elles, de part et d’autre du saut de pH, puis la droite parallèle située à égale distance des deux. Elle coupe la courbe au point d’équivalence E : son abscisse est le volume équivalent et son ordonnée le pH à l’équivalence. Si cette droite coupe la courbe au point de coordonnées 11,6 mL et 8,3, alors VE = 11,6 mL et pHE = 8,3.'],
    ['Comment choisir l’indicateur coloré d’un titrage ?',
     'On choisit un indicateur dont la zone de virage est contenue dans le saut de pH : sa couleur change alors à une goutte près de l’équivalence. Pour un acide fort titré par une base forte, le pH vaut 7,0 à l’équivalence : le bleu de bromothymol, qui vire entre 6,0 et 7,6, convient, car 6,0 < 7,0 < 7,6.'],
    ['Pourquoi le pH est-il égal au pKa à la demi-équivalence ?',
     'À la demi-équivalence, la moitié de l’acide AH a réagi : il reste autant d’acide AH que de base A⁻ formée. La relation pH = pKa + log([A⁻] / [AH]) donne alors pH = pKa + log 1 = pKa. Pour un volume équivalent de 18,0 mL, on lit le pH à 18,0 / 2 = 9,0 mL : s’il vaut 4,2, le pKa du couple vaut 4,2.'],
    ['Comment repérer l’équivalence d’un titrage conductimétrique ?',
     'La conductivité varie suivant deux droites, l’une avant et l’autre après l’équivalence, car les ions présents changent. On trace ces deux droites à partir des points de mesure : l’abscisse de leur point d’intersection est le volume équivalent. Si les droites se coupent à 12,4 mL, VE = 12,4 mL. On ajoute beaucoup d’eau avant le titrage pour que la dilution ne courbe pas ces droites.'],
    ['Comment calculer une concentration à partir du volume équivalent ?',
     'On écrit la réaction support, puis la relation à l’équivalence, qui tient compte des coefficients. Pour un diacide titré par la soude, H₂A + 2 HO⁻ → A²⁻ + 2 H₂O, il faut deux ions HO⁻ par molécule d’acide : n = cB × VE / 2. Avec cB = 0,200 mol/L et VE = 17,5 mL, n = 0,200 × 0,0175 / 2 = 1,75 × 10⁻³ mol ; dans une prise de 25,0 mL, c = 1,75 × 10⁻³ / 0,0250 = 7,00 × 10⁻² mol/L.'],
    ['Pourquoi le pH à l’équivalence n’est-il pas toujours égal à 7 ?',
     'À l’équivalence, le mélange contient les produits de la réaction support. Après le titrage d’un acide fort par une base forte, il ne reste que de l’eau et des ions spectateurs : pH = 7,0 à 25 °C. Après celui d’un acide faible par la soude, la base conjuguée A⁻ rend le mélange basique : pH > 7. Après celui d’une base faible, comme l’ammoniac, par un acide fort, l’ion ammonium rend le mélange acide : pH < 7.'],
]
ok(INFO["faq"] == FAQ_ATTENDUE, "FAQ ≠ attendue")
PLAT = re.sub(r"\\[,;]", " ", CORPS.replace("{,}", ",")).replace("$", "")
# exemples de la FAQ absents des exercices
# l'exemple de la concentration (diacide), recalculé : n = cB × VE / 2, puis c = n / V
ok(F("0.200") * F("0.0175") / 2 == F("1.75e-3") and F("1.75e-3") / F("0.0250") == F("7.00e-2"), "FAQ : exemple du diacide recalculé")
for deja in ("11,6", "8,3", "6,0", "7,6", "7,0", "18,0", "9,0", "4,2", "12,4", "0,200", "17,5", "0,0175", "1,75", "25,0", "0,0250", "7,00", "bromothymol",
             "diacide", "ammoniac", "ammonium", "hélianthine"):
    ok(not re.search(rf"(?<![\w,]){re.escape(deja)}(?![\w])", PLAT), f"exemple de la FAQ repris dans les exercices : {deja}")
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
ok(INFO["niveaux"] == ["Lycée"] and INFO["theme"] == "Terminale · Titrages" and INFO.get("section") == "terminale" and "chapitresLies" not in INFO
   and "anciennesAdresses" not in INFO, "niveau, thème et classe")
ok(ICI.parent.name == "exercices-corriges-physique-chimie" and INFO["slug"] == SLUG == "titrage-terminale" and INFO["titreCourt"] == "Titrages", "rubrique, adresse et titre court")
ok(INFO["titre"] == "Titrage : exercices corrigés (Terminale)" and "brevet" not in TEXTE.lower(), "titre ; pas de brevet au lycée")
ok(INFO["titreSeo"] == "Titrage pH-métrique et conductimétrique : exercices corrigés Tle", "titre pour les moteurs de recherche")
ok(INFO["chapo"] == "Exploiter l’équivalence d’un titrage colorimétrique, tracer les tangentes d’une courbe pH-métrique, lire le pKa à la demi-équivalence, expliquer "
   "les deux droites d’un titrage conductimétrique avec la loi de Kohlrausch, puis un exercice type bac avec une dilution, la méthode de la dérivée et une incertitude : "
   "4 exercices de chimie de Terminale corrigés pas à pas, avec un schéma à chaque question."
   and INFO["resume"] == "4 exercices : colorimétrie, pH-métrie, conductimétrie, type bac", "chapeau et résumé")
ok(INFO["description"] == "4 exercices corrigés sur les titrages en Terminale : équivalence, indicateur coloré, méthode des tangentes, pKa, conductimétrie, dérivée, "
   "type bac.", "description")
ok(INFO["ordre"] == 16 and INFO["vignette"] == "carte-exercices-titrages", "ordre et vignette")
ordres = {json.loads(p_.read_text(encoding="utf-8").split("\n---\n")[0].removeprefix("---\n")).get("ordre")
          for p_ in (FRONT / "contenu" / "exercices-corriges-physique-chimie").glob("*/formulaire.md") if p_.parent.name != SLUG}
ok(INFO["ordre"] not in ordres, f"ordre déjà pris par une autre page ({sorted(o for o in ordres if o is not None)})")
ok(len(INFO["motsCles"]) == len(set(INFO["motsCles"])) >= 10 and INFO["motsCles"][0] == "exercices corrigés titrage"
   and {"titrage pH-métrique", "titrage conductimétrique", "méthode des tangentes", "volume équivalent"} <= set(INFO["motsCles"]), "mots-clés")
ok("Les exercices vont du **titrage colorimétrique** aux titrages **suivis par pH-métrie et par conductimétrie** : l’acidité d’une huile d’olive, un kombucha, une poudre "
   "détartrante puis, pour finir, un exercice type bac sur l’acide formique des apiculteurs, avec une dilution, la méthode de la dérivée et une incertitude." in CORPS
   and "les volumes **en litres** quand les concentrations sont en mol/L" in CORPS, "conseils de l’introduction")
ok(INFO["typeRessource"] == ["Exercices corrigés", "Exercice"] and INFO["publie"] == INFO["modifie"] == "2026-12-11", "type de ressource, dates")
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
    '*Réaction support, indicateur coloré, relation à l’équivalence, pourcentage en masse · Facile · 15 minutes*',
    '*Méthode des tangentes, demi-équivalence, identification d’un acide, prédominance · Moyen · 25 minutes*',
    '*Titrage conductimétrique, loi de Kohlrausch, intersection de droites, pureté · Moyen · 25 minutes*',
    '*Dilution, titrage pH-métrique, méthode de la dérivée, incertitude-type · Type bac · 40 minutes*',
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
        ok(re.search(r"\$[^$]*\d[^$]*(?:\\times|\\div|=|\\approx|<|>|\^|\\longrightarrow)[^$]*\$", attention) is not None,
           f"Ex{k} « {qq.splitlines()[0]} » : l’erreur fréquente sans calcul")
        ok("[IMAGE_" in qq and "::: resultat" in qq and qq.index("[IMAGE_") < qq.index("::: resultat"), f"Ex{k} « {qq.splitlines()[0]} » : le schéma doit précéder le résultat")
ok(CORPS.count("[ABONNEMENT]") == 1 and CORPS.count("[OUTIL]") == 0 and "outil" not in INFO, "marqueurs : abonnement, pas d’outil")
ok(CORPS.index("## Exercice 2") < CORPS.index("[ABONNEMENT]") < CORPS.index("## Exercice 3"), "abonnement après l’exercice 2")
ok(CORPS.count("[CORRECTION]") == CORPS.count("[FIN_CORRECTION]") == 4
   and all(l_ in ("[CORRECTION]", "[FIN_CORRECTION]") for l_ in re.findall(r"^.*\[(?:FIN_)?CORRECTION\].*$", CORPS, re.M)), "4 corrections repliées, marqueurs seuls sur leur ligne")
ok("«" not in CORPS and "»" not in CORPS, "pas de guillemets dans les exercices")
ok(INFO["liees"] == ["exercices-corriges-physique-chimie/tableau-d-avancement-premiere", "exercices-corriges-physique-chimie/dilution-seconde",
                     "physique-chimie/quantite-de-matiere-concentration", "exercices-corriges-physique-chimie/quantite-de-matiere-seconde",
                     "exercices-corriges-physique-chimie/ph-acides-bases-terminale"], "pages liées")
for chemin in INFO["liees"]:
    ok((FRONT / "contenu" / chemin / "formulaire.md").exists(), f"page liée introuvable : {chemin}")
tav = (FRONT / "contenu" / "exercices-corriges-physique-chimie" / "tableau-d-avancement-premiere" / "formulaire.md").read_text(encoding="utf-8")
retour = json.loads(tav.split("\n---\n")[0].removeprefix("---\n"))
ok(f"exercices-corriges-physique-chimie/{SLUG}" in retour.get("liees", []), "lien retour absent : exercices corrigés sur le tableau d’avancement")
ok(f"Les [exercices corrigés sur les titrages](/ressources-gratuites/exercices-corriges-physique-chimie/{SLUG}/) prolongent l’exercice 3 en Terminale, avec des "
   "titrages suivis par pH-métrie et par conductimétrie." in tav.split("<!-- optitab:1 -->", 1)[1] and tav.count(f"/exercices-corriges-physique-chimie/{SLUG}/") == 1
   and "## Exercice 3 : Le titrage d’une solution de diiode {Lycée}" in tav, "lien dans le texte absent : page du tableau d’avancement")
for lien in re.findall(r"\]\((/ressources-gratuites/[^)]*)\)", CORPS):
    ok(lien.endswith("/"), f"lien sans « / » final : {lien}")
    ok((FRONT / "contenu" / lien.removeprefix("/ressources-gratuites/").strip("/") / "formulaire.md").exists(), f"lien mort : {lien}")
ok(len(re.findall(r"\]\((/ressources-gratuites/[^)]*)\)", CORPS)) == 4, "quatre liens dans le texte")
ok("utilisée dans l’exercice 4. Les [exercices corrigés sur le pH et les acides-bases](/ressources-gratuites/exercices-corriges-physique-chimie/"
   "ph-acides-bases-terminale/) reprennent le $\\mathrm{p}K_A$, le taux d’avancement final et les diagrammes de prédominance, hors titrage." in CORPS,
   "lien vers les exercices corrigés sur le pH")
# redirection des anciens chapitres « titrages colorimétriques » (Première) et « titrages pH-métriques et conductimétriques » (Terminale)
retraits = (FRONT / "scripts" / "ressources" / "retraits.mjs").read_text(encoding="utf-8")
bloc_r = re.search(rf"'{SLUG}': \[(.*?)\]", retraits, re.S)
CHAP = {"premiere/titrages-colorimetriques", "terminale/titrages-ph-metriques-et-conductimetriques"}
ok(bloc_r is not None and set(re.findall(r"'([^']+)'", bloc_r.group(1))) == CHAP, "retraits.mjs : les chapitres de titrage ne sont pas redirigés vers la page")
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
ok(len(formules) >= 362, f"formules lues : {len(formules)}")
for f_ in formules:
    ok(not re.search(r"(?<![\\A-Za-z])(imes|frac|dfrac|times|div|approx|text|mathrm|qquad|quad|left|right|sqrt|longrightarrow|sigma|lambda|rho|pm)\b", f_),
       f"commande LaTeX sans antislash : {f_[:40]}")
    ok(f_.count("{") == f_.count("}") and f_.count("\\left") == f_.count("\\right"), f"accolades ou parenthèses déséquilibrées : {f_[:40]}")
# unités : jamais un résultat sans unité dans un encadré « résultat » (sauf pH, pKa, facteur de dilution et quotient sans unité)
UNITES_TXT = r"(?:mol/L|mol|g/L|g/mol|g|mL|L|°D|%|mS/m|fois)"
for k in sorted(CO):
    for r_ in boites(CO[k], "resultat"):
        for m in re.finditer(r"\$([^$]*\d[^$]*)\$(?!\s*" + UNITES_TXT + r"(?![\w]))", r_):
            avant = r_[:m.start()]
            if (m.group(1).startswith(("F = ", "V_E = ")) and "mL" in r_[m.end():m.end() + 4]) or re.search(r"(pH|p\}K_A|quotient vaut|pH à l’équivalence vaut|p\}K_A\$ du couple vaut) ?(environ |\$)?$", avant) \
               or m.group(1) in ("7", "2") or m.group(1).startswith("F = ") or not re.search(r"\d", re.sub(r"\\mathrm\{(?:[^{}]|\{[^{}]*\})*\}", "", m.group(1))):
                continue
            ok(False, f"Ex{k} : nombre sans unité dans un résultat ({m.group(1)})")
# contextes : pas déjà dans les pages liées, les autres exercices de physique-chimie ni les chapitres du site
CHANTIER = FRONT / "cours" / "format_v1" / "chantier"
chapitres = []
for dossier, num in (("premiere-pc", "481"), ("premiere-pc", "482"), ("terminale-pc", "432"), ("terminale-pc", "434"), ("terminale-pc", "438"),
                     ("terminale-pc", "440"), ("terminale-pc", "458")):
    d_ = next(CHANTIER.joinpath(dossier).glob(f"{num}_*"), None)
    ok(d_ is not None, f"chapitre {num} introuvable")
    if d_:
        chapitres += [p_.read_text(encoding="utf-8") for p_ in d_.glob("*.txt")]
ok(len(chapitres) >= 18, f"chapitres du site : cours, fiches et exercices lus ({len(chapitres)})")
autres = [(FRONT / "contenu" / chemin / "formulaire.md").read_text(encoding="utf-8") for chemin in INFO["liees"]]
autres += [p_.read_text(encoding="utf-8") for p_ in (FRONT / "contenu" / "exercices-corriges-physique-chimie").glob("*/formulaire.md") if p_.parent.name != SLUG]
for autre in autres + chapitres:
    for propre in ("huile d’olive vierge", "acide oléique", "oléate", "lampante", "acide gluconique", "kombucha", "sulfamique", "varroa", "apiculteur",
                   "apiculteurs", "acarien", "bouilloire", "bouilloires", "acide formique"):
        ok(not re.search(rf"(?<![\w]){re.escape(propre)}(?![\w])", autre, re.I), f"contexte déjà présent dans une page voisine ou un chapitre : {propre}")
for mot in ("vinaigre", "déboucheur", "Destop", "aspirine", "sérum", "diiode", "eau oxygénée", "vitamine C", "jus d’orange", "Dakin", "javel", "lait de magnésie",
            "fourmi", "piqûre", "acide chlorhydrique", "ammoniac", "soda", "lessive", "eau de mer", "piscine", "détartrant WC", "cola"):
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
    """C_{17}H_{33}{-}COOH → (Counter des atomes, charge) ; A, l'acide générique, compte comme un élément."""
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


CHIMIE_ATTENDUE = ['AH', 'AH', 'AH', 'AH', 'AH', 'AH', 'AH', 'AH', 'AH', 'AH', 'AH', 'AH + HO^- \\longrightarrow A^- + H_2O',
                   'AH + HO^- \\longrightarrow A^- + H_2O', 'AH + HO^- \\longrightarrow A^- + H_2O', 'AH + HO^- \\longrightarrow A^- + H_2O',
                   'AH + HO^- \\longrightarrow A^- + H_2O', 'AH + HO^- \\longrightarrow A^- + H_3O^+', 'AH + H_2O \\longrightarrow A^- + H_3O^+',
                   'AH + H_2O \\longrightarrow A^- + H_3O^+', 'AH/A^-', 'AH/A^-', 'A^-', 'A^-', 'A^-', 'A^-', 'A^-', 'A^-', 'A^-', 'A^-', 'A^-', 'C',
                   'CH_3COOH', 'CH_3COOH', 'CH_3COOH', 'CH_3COOH', 'CH_3COO^-', 'CH_3COO^-', 'C_2H_4O_2', 'C_2H_4O_2', 'C_6H_8O_7', 'C_6H_{12}O_7',
                   'C_{17}H_{33}{-}COOH', 'C_{17}H_{33}{-}COO^-', 'H', 'HCOOH', 'HCOOH', 'HCOOH + HO^- \\longrightarrow HCOO^- + H_2O', 'HO^-',
                   'HO^-', 'HO^-', 'HO^-', 'HO^-', 'HO^-', 'HO^-', 'HO^-', 'HO^-', 'HO^-', 'HO^-', 'HO^-', 'HO^-', 'HO^-', 'HO^-', 'HO^-', 'HO^-',
                   'HO^-', 'HO^-', 'H^+', 'H^+', 'H^+', 'H_2N{-}SO_3H', 'H_2O', 'H_2O/HO^-', 'H_2O/HO^-', 'H_3O^+', 'H_3O^+', 'H_3O^+', 'H_3O^+',
                   'H_3O^+', 'H_3O^+', 'H_3O^+', 'H_3O^+', 'H_3O^+', 'H_3O^+', 'H_3O^+', 'H_3O^+ + HO^- \\longrightarrow 2\\,H_2O',
                   'H_3O^+ + HO^- \\longrightarrow 2\\,H_2O', 'K^+', 'K^+', 'Na^+', 'Na^+', 'Na^+', 'Na^+', 'Na^+', 'Na^+', 'Na^+', 'Na^+', 'O', 'd',
                   'd', 'd', 'dpH', 'dpH', 'dpH', 'p', 'p', 'p', 'p', 'p', 'p', 'p', 'p', 'p', 'p', 'p', 'p', 'p', 'p', 'p', 'pH', 'pH', 'pH', 'pH',
                   'pH', 'pH', 'pH', 'pH', 'pH', 'pH', 'pH', 'pH', 'pH', 'pH']
ok(sorted(mathrm_tous(CORPS)) == CHIMIE_ATTENDUE, "formules chimiques écrites dans la page ≠ attendues")
ERREURS_TXT = "\n".join(re.findall(r"^::: attention Erreur fréquente\n(.*?)\n:::", CORPS, re.S | re.M))
equations = [e_ for e_ in mathrm_tous(re.sub(r"^::: attention Erreur fréquente\n.*?\n:::", "", CORPS, flags=re.S | re.M)) if "\\longrightarrow" in e_]
ok(len(equations) >= 8, f"équations lues hors erreurs fréquentes : {len(equations)}")
for e_ in equations:
    g_, d_ = e_.split("\\longrightarrow")
    ok(membre(g_) == membre(d_), f"équation non équilibrée : {e_}")
fausses = [e_ for e_ in mathrm_tous(ERREURS_TXT) if "\\longrightarrow" in e_]
ok(fausses == ["AH + HO^- \\longrightarrow A^- + H_3O^+", "AH + HO^- \\longrightarrow A^- + H_2O", "AH + H_2O \\longrightarrow A^- + H_3O^+"]
   and membre(fausses[0].split("\\longrightarrow")[0])[1] != membre(fausses[0].split("\\longrightarrow")[1])[1]
   and all(membre(e_.split("\\longrightarrow")[0]) == membre(e_.split("\\longrightarrow")[1]) for e_ in fausses[1:]),
   "erreurs fréquentes : charge non conservée (Ex1) ; équation équilibrée mais fausse, puis la bonne (Ex3)")
MASSES = {"H": FIG.M_H, "C": FIG.M_C, "O": FIG.M_O, "N": FIG.M_N, "S": FIG.M_S}
mm = lambda f_: sum(MASSES[e_] * n_ for e_, n_ in atomes(f_)[0].items())          # noqa: E731
ok(atomes("C_{17}H_{33}{-}COOH")[0] == Counter({"C": 18, "H": 34, "O": 2}) and mm("C_{17}H_{33}{-}COOH") == M1, "Ex1 : M = masse de C₁₈H₃₄O₂")
TABLE2_F = [(n_, f_) for n_, f_, _, _ in TABLE2]
f2_ = re.search(r"La masse molaire de l’acide éthanoïque \$\\mathrm\{([^}]*)\}\$ vaut", CORPS)
coef2 = re.search(r"M &= (\d) \\times 12\{,\}0 \+ (\d) \\times 1\{,\}0 \+ (\d) \\times 16\{,\}0", CORPS)
ok(f2_ is not None and coef2 is not None and atomes(f2_.group(1))[0] == Counter({"C": int(coef2.group(1)), "H": int(coef2.group(2)), "O": int(coef2.group(3))})
   and mm(f2_.group(1)) == M2 and dict(TABLE2_F)["éthanoïque"] == f2_.group(1), "Ex2 : formule de l’acide éthanoïque, détail de M")
ok(mm("H_2N{-}SO_3H") == M3 and "$\\mathrm{H_2N{-}SO_3H}$" in EN[3], "Ex3 : M = masse de H₂N–SO₃H")
ok(mm("HCOOH") == M4 and "$M(\\mathrm{HCOOH})" in EN[4], "Ex4 : M = masse de HCOOH")
# --- Ex4 : documents, solutions S₀ et S₁, formule des incertitudes et critère de compatibilité
SOLUTIONS4 = ['0', '1', '1', '0', '1', '0', '1']
docs = re.findall(r"^\*\*Document (\d) : ([^*]+)\*\*$", EN[4], re.M)
ok(docs == [("1", "un traitement contre le varroa"), ("2", "le protocole de contrôle"), ("3", "les incertitudes")], "Ex4 : documents 1, 2 et 3")
ok(re.findall(r"document (\d)", CO[4]) == ["3", "3"] and "avec la formule du document 3" in CO[4] and "La formule du document 3 additionne les carrés" in CO[4],
   "Ex4 : la formule des incertitudes est celle du document 3")
ok(re.findall(r"S_(\d)", EN[4] + CO[4]) == SOLUTIONS4 and "de la solution commerciale $S_0$" in EN[4] and "on obtient la solution $S_1$" in EN[4]
   and "On titre $V_A = 10{,}0$ mL de $S_1$" in EN[4] and "Le titrage porte sur $S_1$, diluée $500$ fois." in CO[4], "Ex4 : S₀ commerciale, S₁ diluée")
DOC3 = ("\\left(\\dfrac{u(c_0)}{c_0}\\right)^2 &= \\left(\\dfrac{u(V_E)}{V_E}\\right)^2 + \\left(\\dfrac{u(V_A)}{V_A}\\right)^2 \\\\\n"
        "&\\quad + \\left(\\dfrac{u(c_B)}{c_B}\\right)^2")
ok(DOC3 in EN[4], "Ex4 : formule des incertitudes du document 3")
ok(set(re.findall(r"c_(\d)", CORPS)) == {"0"} and "celles de la dilution sont négligées. L’incertitude-type sur $c_0$ vérifie :" in EN[4],
   "Ex4 : c₀, seule concentration numérotée (solution commerciale)")
CRIT = lire(4, r"si \$\\dfrac\{\|c_0 - c_\{\\text\{réf\}\}\|\}\{u\(c_0\)\} < (\d)\$\.", "critère de compatibilité")
ok(CRIT == 2, "Ex4 : critère de compatibilité (quotient < 2)")
ok(f"\\left(\\dfrac{{u(c_0)}}{{c_0}}\\right)^2 &= {fr(T1, 4)}^2 + {fr(T2, 4)}^2 \\\\" in CO[4]
   and f"puis $\\dfrac{{u(c_0)}}{{c_0}} = \\sqrt{{{sci(arr_sci(S4, 2), 2)}}} \\approx {fr(UREL, 4)}$." in CO[4]
   and f"\\dfrac{{|c_0 - c_{{\\text{{étiq}}}}|}}{{u(c_0)}} = \\dfrac{{|{fr(c04, 1)} - {fr(CREF, 2)}|}}{{{fr(U4, 2)}}} \\approx {fr(arr(Z4, 1), 1)}" in CO[4]
   and f"et ${fr(arr(Z4, 1), 1)} < {fr(CRIT)}$." in CO[4] and Z4 < CRIT
   and f"On compare enfin le quotient $\\dfrac{{|c_0 - c_{{\\text{{étiq}}}}|}}{{u(c_0)}}$ à ${fr(CRIT)}$." in CO[4], "Ex4 Q4 : formules de l’incertitude et comparaison")

STATS_MIN = {'egalites': 122, 'arrondis': 36, 'comparaisons': 11, 'unites': 36, 'symboles': 164, 'nommees': 52}
ok(all(stats[k_] >= v_ for k_, v_ in STATS_MIN.items()), f"relations lues : {stats}")
print(f"{controles} contrôles ({stats['egalites']} égalités, {stats['arrondis']} arrondis, {stats['comparaisons']} comparaisons, "
      f"{stats['unites']} avec unités des deux côtés, {stats['symboles']} unités de grandeurs nommées, {stats['nommees']} relations entre grandeurs nommées), "
      f"{len(erreurs)} erreur(s)")
for e_ in erreurs[:40]:
    print("  ✗", e_)
sys.exit(1 if erreurs else 0)
