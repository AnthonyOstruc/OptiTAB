# -*- coding: utf-8 -*-
"""Vérification de la page « Lentille convergente : exercices corrigés (Seconde) ».

    python -X utf8 contenu/exercices-corriges-physique-chimie/lentille-convergente-seconde/verifier.py

1. Chaque relation entre grandeurs écrite dans la page, la FAQ, les textes des
   images et les schémas (« = », « ≈ », « < », « > ») est recalculée, AVEC SES
   UNITÉS (mm, cm, m, km). Une égalité doit être exacte, un « ≈ » l'arrondi au
   dernier chiffre écrit, une comparaison vraie. Une grandeur nommée (f′, FF′,
   OA, OA′, AB, A′B′, OI, F′A′, F′O, γ, et les mesures algébriques surlignées)
   impose sa dimension ; dans chaque question, les grandeurs nommées reçoivent
   leur valeur et chaque relation qui les cite est recalculée (hors erreur
   fréquente, qui écrit exprès des valeurs fausses).
2. Les données sont les mêmes dans les énoncés, dans figures.py et dans la
   réalité (lentilles de Fresnel des phares, grande lunette de Meudon, Lune,
   œil réduit) ; chaque réponse est recalculée à partir des seules données lues
   dans l'énoncé (image par la relation de conjugaison pour la construction,
   théorème de Thalès pour les tailles) ; chaque nombre écrit dans un exercice
   est une donnée, un résultat ou une conversion de cet exercice.
3. Les schémas sont fidèles : lentille, foyers symétriques à la distance focale
   à l'échelle, rayons particuliers (par O sans déviation, parallèle à l'axe
   puis par F′, par F puis parallèle à l'axe), image au point où les rayons se
   coupent, rayons parallèles convergeant au foyer, cotes, échelles et
   quadrillage ; textes et descriptions des images exacts ; les images des
   énoncés ne donnent pas les réponses.
4. Référencement et forme de la page (4 exercices, « Type bac » en dernier),
   redirection de l'ancien chapitre, liens retour, contextes absents des pages
   voisines et des chapitres du site.

Variables d'environnement (tests de mutation) : RF_TEXTE (autre texte), RF_FIGURES (autre dossier
de figures), RF_ARRET=1 (s'arrêter à la première faute).
"""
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
TEXTE = Path(os.environ.get("RF_TEXTE", ICI / "formulaire.md")).read_text(encoding="utf-8")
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
        if os.environ.get("RF_ARRET"):          # tests de mutation : s'arrêter à la première faute
            print("ERREUR :", quoi)
            sys.exit(1)


sys.path.insert(0, str(Path(os.environ.get("RF_FIGURES", ICI / "figures"))))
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


def dfrac(s):
    for nom in ("\\dfrac", "\\tfrac", "\\frac"):
        while nom in s:
            i = s.index(nom)
            j = i + len(nom)
            f1 = accolade(s, j)
            f2 = accolade(s, f1 + 1)
            s = s[:i] + f"(({s[j + 1:f1]})/({s[f1 + 2:f2]}))" + s[f2 + 1:]
    return s


MASSE, LONG, DUREE, ANGLE, ZERO = (1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1), (0, 0, 0, 0)
VITESSE = (0, 1, -1, 0)


def dim(*parts):
    return tuple(sum(p[i] * e for p, e in parts) for i in range(4))


UNITES = {"m": (F(1), LONG), "cm": (F(1, 100), LONG), "mm": (F(1, 1000), LONG), "km": (F(1000), LONG), "deg": (F(1), ANGLE)}
INDICES_U = str.maketrans("₀₁₂₃₄₅₆₇₈₉", "0123456789")
EXPOSANTS = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹⁻", "0123456789-")


def indices(s):
    """i_1 → i1 ; n_{\\text{glace}} → nglace ; i_{\\text{R}} → iR."""
    s = re.sub(r"(?<=[A-Za-z])_\{(\d)\}", r"\1", s)
    s = re.sub(r"(?<=[A-Za-z])_(\d)", r"\1", s)
    s = re.sub(r"_\{\\(?:mathrm|text)\{([^{}]*)\}\}", lambda m: m.group(1).replace(" ", ""), s)
    s = re.sub(r"_\{([A-Za-z]+)\}", r"\1", s)
    return re.sub(r"(?<=[A-Za-z])_([A-Za-z])", r"\1", s)


def norm(s):
    """Texte (LaTeX ou Unicode) → suite de nombres, unités, fonctions, opérations et relations."""
    s = s.replace("$", " ").translate(INDICES_U).replace("′", "'")
    s = re.sub(r"\\overline\{([^{}]*)\}", lambda m: " bar" + m.group(1).replace(" ", "") + " ", s)      # mesure algébrique : barOA'
    s = s.replace("\\gamma", " gamma ").replace("γ", " gamma ")
    s = s.replace("\\sin^{-1}", " asin ").replace("sin⁻¹", " asin ").replace("\\sin", " sin ").replace("°", " deg ")
    s = re.sub(r"\\(?:begin|end)\{aligned\}", " ", s).replace("&", " ").replace("\\\\", " ")
    s = re.sub(r"\\q?quad\b", " ", s)
    s = indices(s)
    s = dfrac(s)
    s = re.sub(r"\\text\{\s*([^{}]*?)\s*\}", r" \1 ", s)
    s = s.replace("\\%", " /100 ").replace("%", " /100 ")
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
FONCTIONS = ("sin", "asin")


def nombre_lu(mant, exp=0):
    """(valeur exacte, pas du dernier chiffre écrit) ; un entier terminé par des zéros (1 000) peut être arrondi à leur rang."""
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
            if mot in FONCTIONS:
                res.append(("fn", mot))
            elif mot in UNITES and prec and (prec[0] in ("num", "unit") or prec == ("op", ")")):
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
    """Valeur en unités SI (degrés pour les angles), valeur écrite, dimension ; pas du nombre écrit (s'il est seul),
    incertitude héritée d'un sinus arrondi (tol), et trig : un sinus a été calculé."""
    def __init__(self, si, brut, d, pas=None, tol=F(0), trig=False):
        self.si, self.brut, self.d, self.pas, self.tol, self.trig = si, brut, d, pas, F(tol), trig


def evaluer(toks, valeurs=None):
    """expr := terme (± terme)* ; terme := facteur ((× ou ÷) facteur | facteur commençant par sin)* ;
    facteur := −facteur | sin facteur | sin⁻¹ facteur | primaire [^ entier] ;
    primaire := (expr) | nombre [unités] | grandeur nommée de valeur connue."""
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
            return Grandeur(-g.si, -g.brut, g.d, None, g.tol, g.trig)
        if t[0] == "fn":
            prendre()
            g = facteur()
            if t[1] == "sin":
                if g.d not in (None, ANGLE):
                    raise ValueError("sinus d'une grandeur qui n'est pas un angle")
                x = math.radians(float(g.si)) if g.d == ANGLE else float(g.si)       # sans « ° » : mode radians
                v = F(math.sin(x))
                tol = abs(math.cos(x)) * float(g.tol) * (math.pi / 180 if g.d == ANGLE else 1)
                return Grandeur(v, v, None, None, F(tol), True)
            if g.d not in (None, ZERO):
                raise ValueError("arcsinus d'une grandeur qui a une unité")
            x = float(g.si)
            if abs(x) >= 1:
                raise ValueError("arcsinus d'un nombre hors de ]-1 ; 1[")
            demi = float((g.pas or 0) / 2 + g.tol)
            v = F(math.degrees(math.asin(x)))
            return Grandeur(v, v, ANGLE, None, F(math.degrees(demi / math.sqrt(1 - x * x))), True)
        nommee = False
        if t == ("op", "("):
            prendre()
            g = expr()
            if voir() != ("op", ")"):
                raise ValueError("parenthèse")
            prendre()
        elif t[0] == "num":
            prendre()
            g = Grandeur(t[1][0], t[1][0], None, t[1][1])
        elif t[0] == "autre" and t[1] in valeurs:
            prendre()
            g, nommee = valeurs[t[1]], True
        else:
            raise ValueError(f"jeton {t}")
        while not nommee and voir()[0] == "unit":
            fac, d = UNITES[prendre()[1]]
            g = Grandeur(g.si * fac, g.brut, d if g.d is None else dim((g.d, 1), (d, 1)), g.pas, g.tol, g.trig)
        while voir() == ("op", "^"):
            prendre()
            e = prendre() if pos[0] < len(toks) else (None, None)
            if e[0] != "num" or e[1][0].denominator != 1:
                raise ValueError("exposant")
            n = int(e[1][0])
            g = Grandeur(g.si ** n, g.brut ** n, None if g.d is None else tuple(x * n for x in g.d), None, g.tol * abs(n), g.trig)
        return g

    def terme():
        g = facteur()
        while voir() in (("op", "*"), ("op", "/")) or voir()[0] == "fn":
            op = prendre()[1] if voir()[0] == "op" else "*"            # n₁ sin i₁ : produit sous-entendu
            h = facteur()
            d = None if g.d is None and h.d is None else dim((g.d or ZERO, 1), (h.d or ZERO, 1 if op == "*" else -1))
            si = g.si * h.si if op == "*" else g.si / h.si
            rel_ = (g.tol / abs(g.si) if g.si else 0) + (h.tol / abs(h.si) if h.si else 0)
            g = Grandeur(si, g.brut * h.brut if op == "*" else g.brut / h.brut, d, None, abs(si) * rel_, g.trig or h.trig)
        return g

    def expr():
        g = terme()
        while voir() in (("op", "+"), ("op", "-")):
            op = prendre()[1]
            h = terme()
            if g.d is not None and h.d is not None and g.d != h.d:
                raise ValueError("somme de grandeurs différentes")
            s = 1 if op == "+" else -1
            g = Grandeur(g.si + s * h.si, g.brut + s * h.brut, g.d if g.d is not None else h.d, None, g.tol + h.tol, g.trig or h.trig)
        return g

    g = expr()
    if pos[0] != len(toks):
        raise ValueError("reste")
    return g


NUMERIQUE = ("num", "unit", "op", "fn")
BINAIRES = (("op", "*"), ("op", "/"), ("op", "^"), ("op", "+"))


def cote(toks, i, sens, valeurs=None):
    """Plus longue suite de jetons numériques (ou de grandeurs de valeur connue) collée à la relation,
    réduite jusqu'à être lisible ; rien si elle prolonge un calcul sur une grandeur inconnue (« n₁ sin i₁ », « c ÷ n »)."""
    valeurs = valeurs or {}
    j = i + sens
    run = []
    while 0 <= j < len(toks) and (toks[j][0] in NUMERIQUE or (toks[j][0] == "autre" and toks[j][1] in valeurs)):
        run.append(toks[j])
        j += sens
    if sens < 0:
        run.reverse()
    if run and 0 <= j < len(toks) and toks[j][0] == "autre":
        bord = run[0] if sens < 0 else run[-1]
        if bord in BINAIRES or (bord[0] == "fn" and toks[j][1] in SYMB_DIM):
            return [], None
        if bord[0] == "op" and re.match(r"[A-Za-z]", toks[j][1]):        # « 17 − f′ », « (f′) » : calcul sur une grandeur inconnue
            return [], None
    while run:
        if any(t[0] == "num" or (t[0] == "autre" and t[1] in valeurs) for t in run):
            try:
                return run, evaluer(run, valeurs)
            except (ValueError, ZeroDivisionError):
                pass
        run = run[1:] if sens < 0 else run[:-1]
    return [], None


SYMB_DIM = {"f'": LONG, "FF'": LONG, "FO": LONG, "OF'": LONG, "OA": LONG, "OA'": LONG, "AB": LONG, "A'B'": LONG, "OI": LONG, "F'A'": LONG,
            "F'O": LONG, "barOA": LONG, "barOA'": LONG, "barAB": LONG, "barA'B'": LONG, "gamma": ZERO}


def relations(brut, ou, valeurs=None):
    toks = jetons(brut)
    chaine = None
    for i, (genre, val) in enumerate(toks):
        if genre == "autre":
            suiv = toks[i + 1] if i + 1 < len(toks) else ("", "")
            prec = toks[i - 1] if i else ("", "")
            if prec[0] == "fn":                       # sin i₂ = … : le sinus n'a pas la dimension de l'angle
                chaine = None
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
                    ok(c_.d == chaine[1] or (chaine[1] == ZERO and c_.d == ZERO), f"{ou} : unité qui ne convient pas à {chaine[0]} ({lisible(r_)})")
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
            if g.trig or d.trig:      # un sinus : précision du calcul, et incertitude d'un sinus arrondi passé à sin⁻¹
                ok(abs(a - b) <= g.tol + d.tol + F(1, 10 ** 9) * max(1, abs(b)), f"égalité fausse, {lien}")
            else:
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


def nb(s):
    return F(s.replace("\\,", "").replace("{,}", "."))


def lire(k, motif, quoi, ou=None):
    m = re.search(motif, EN[k] if ou is None else ou)
    ok(m is not None, f"Ex{k} : donnée introuvable ({quoi})")
    if not m:
        return F(-1)
    return nb(m.group(1))


def fr(x, d=None):
    """Nombre écrit comme dans la page : 0{,}92 ; 384\\,400 ; avec d décimales si d est donné."""
    x = F(x)
    q = Decimal(x.numerator) / Decimal(x.denominator)
    if d is None:
        ok(q * 10 ** 6 == int(q * 10 ** 6), f"nombre non décimal écrit sans arrondi : {float(x)}")
        s = format(q.normalize(), "f")
    else:
        s = format(q.quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP), "f")
    ent, _, frac = s.partition(".")
    g_ = []
    while len(ent) > 3 and ent.isdigit():
        g_.insert(0, ent[-3:])
        ent = ent[:-3]
    ent = "\\,".join([ent] + g_)
    return ent + ("{,}" + frac if frac else "")


def arr(x, d):
    """Valeur arrondie à d décimales (demi vers le haut)."""
    return F(fr(x, d).replace("\\,", "").replace("{,}", "."))


def marge(x, d, quoi):
    """La valeur calculée n'est pas à la limite de deux arrondis."""
    y = abs(float(x)) * 10 ** d
    ok(abs(y - math.floor(y) - 0.5) > 1e-6, f"{quoi} : trop près d’une limite d’arrondi")


def sans_erreur(txt):
    """Texte d'une question sans son encadré « Erreur fréquente » (qui écrit exprès des valeurs fausses)."""
    return re.sub(r"::: attention Erreur fréquente\n.*?\n:::", " ", txt, flags=re.S)


# rappel du cours
RAPPEL = boites(CORPS, "rappel")
ok(len(RAPPEL) == 1, "un seul rappel du cours")
RAPPEL = RAPPEL[0] if RAPPEL else ""
ok("- **Lentille mince convergente** : elle a un centre optique $O$ et un axe optique. Le **foyer image** $F'$ est le point de l’axe où convergent les "
   "rayons arrivés parallèles à l’axe ; le **foyer objet** $F$ est son symétrique par rapport à $O$. La **distance focale** est $f' = OF'$ : plus elle est "
   "petite, plus la lentille est convergente." in RAPPEL
   and "- **Rayons particuliers** : un rayon qui passe par $O$ n’est pas dévié ; un rayon parallèle à l’axe ressort en passant par $F'$ ; un rayon qui passe "
       "par $F$ ressort parallèle à l’axe." in RAPPEL
   and "- **Image** : l’image $B'$ d’un point $B$ est le point où se croisent, après la lentille, les rayons issus de $B$. Une image est **réelle** quand on "
       "peut la recevoir sur un écran. L’image d’un objet très éloigné se forme dans le plan perpendiculaire à l’axe qui passe par $F'$." in RAPPEL
   and "- **Grandissement** : $\\gamma = \\dfrac{\\overline{A'B'}}{\\overline{AB}} = \\dfrac{\\overline{OA'}}{\\overline{OA}}$, d’après le théorème de Thalès. Les "
       "mesures algébriques sont positives dans le sens de la lumière et vers le haut. Si $\\gamma < 0$, l’image est renversée ; si $|\\gamma| > 1$, elle est "
       "agrandie." in RAPPEL
   and "- **Modèle de l’œil réduit** : un diaphragme, une lentille convergente et un écran, à une distance fixe de la lentille. Pour voir net un objet "
       "proche, la lentille devient plus convergente : c’est l’**accommodation**." in RAPPEL
   and RAPPEL.count("\n- ") == 4, "rappel du cours : lentille, rayons particuliers, image, grandissement, œil réduit")
ok("diaphragme" not in RAPPEL.replace("un diaphragme, une lentille convergente et un écran", "") and "iris" not in RAPPEL and "rétine" not in RAPPEL,
   "rappel du cours : il ne donne pas la réponse de l’exercice 3 (quel élément de l’œil joue quel rôle)")

# Exercice 1 : la lentille du phare
f1 = lire(1, r"se comporte comme une lentille mince convergente de distance focale \$f' = " + NB + r"\$ mm : c’est une lentille du premier ordre\.",
          "distance focale")
f6 = lire(1, r"4\. Les petits phares utilisent des lentilles du sixième ordre, de distance focale \$" + NB + r"\$ mm\.", "lentille du sixième ordre")
ok((f1, f6) == (FIG.EX1_F_MM, FIG.EX1_F6_MM) and FIG.EX1_CM_PAR_CM == F(1, 30), "Ex1 : données ≠ figures.py")
# lentilles de Fresnel des phares : premier ordre, distance focale 920 mm ; sixième ordre, 150 mm
ok(f1 == 920 and f6 == 150, "Ex1 : distances focales réelles des lentilles de Fresnel")
ok("Au sommet d’un phare, une grande lentille de Fresnel, faite d’anneaux de verre, se comporte comme une lentille mince convergente" in EN[1]
   and "La lampe est placée sur l’axe optique, au foyer objet $F$ de la lentille, du côté opposé à la mer." in EN[1], "Ex1 : situation")
F1M = f1 / 1000
FF1 = 2 * F1M
DESS1x = F1M * 100 / 30
DESS1 = arr(DESS1x, 1)
R1x = F(f1) / f6
R1 = arr(R1x, 1)
for x_, d_, q_ in ((DESS1x, 1, "Ex1 : distance focale dessinée"), (R1x, 1, "Ex1 : quotient des distances focales")):
    marge(x_, d_, q_)
ok((F1M, FF1, R1) == (FIG.EX1_F_M, FIG.EX1_FF_M, FIG.EX1_RAPPORT), "Ex1 : calculs de figures.py ≠ calculs refaits")
ok(f"$1$ m $= 1\\,000$ mm, donc $f' = {fr(f1)}$ mm $= {fr(F1M)}$ m. Sur le schéma, où $1$ cm représente $30$ cm : "
   f"$\\dfrac{{{fr(F1M * 100)}}}{{30}} \\approx {fr(DESS1, 1)}$ cm." in question(1, 1)
   and f"$F'$ est à ${fr(F1M)}$ m de $O$ du côté de la mer, $F$ à ${fr(F1M)}$ m de l’autre côté : il est sur la lampe." in question(1, 1)
   and f"FF' &= FO + OF' \\\\\n&= {fr(F1M)} + {fr(F1M)} = {fr(FF1)} \\text{{ m}}" in question(1, 1), "Ex1 Q1 : conversion, foyers, distance FF′")
ok(resultat(1, 1) == f"Les foyers sont à ${fr(F1M)}$ m de part et d’autre du centre optique, et la lampe se trouve en $F$ : $FF' = 2 \\times f' = {fr(FF1)}$ m.",
   "Ex1 Q1 : résultat")
ok(erreur(1, 1) == f"Prendre $FF' = f' = {fr(F1M)}$ m : $f'$ est la distance du centre optique à un foyer, pas la distance entre les deux foyers, qui vaut "
   f"$2 \\times {fr(F1M)} = {fr(FF1)}$ m.", "Ex1 Q1 : erreur fréquente")
ok("La lampe est en $F$ : tous les rayons qu’elle envoie vers la lentille passent par $F$." in question(1, 2)
   and "Chaque rayon ressort parallèle à l’axe, à la hauteur où il a traversé la lentille." in question(1, 2), "Ex1 Q2 : étapes")
ok(resultat(1, 2) == "Il sort du phare un faisceau parallèle : la lumière ne s’étale pas et porte très loin en mer. C’est pour cela que la lampe est placée "
   "exactement au foyer objet.", "Ex1 Q2 : résultat")
ok(erreur(1, 2) == f"Faire converger les rayons en $F'$ après la lentille : c’est le trajet des rayons qui arrivent parallèles. Des rayons croisés en $F'$, à "
   f"${fr(F1M)}$ m de la lentille, s’écarteraient ensuite : à $2 \\times {fr(F1M)} = {fr(FF1)}$ m, le faisceau serait déjà aussi large que la lentille, et il "
   "continuerait de s’élargir.", "Ex1 Q2 : erreur fréquente")
ok("Ils arrivent de la mer, parallèles à l’axe de la lentille." in question(1, 3)
   and f"Ils convergent tous en un même point de l’axe, à ${fr(F1M)}$ m de la lentille du côté de la lampe : c’est exactement la position de la lampe."
   in question(1, 3), "Ex1 Q3 : étapes")
ok(resultat(1, 3) == "Toute la lumière du Soleil reçue par la grande lentille se concentre sur la lampe, qui chauffe fortement : elle peut être endommagée, et "
   "un incendie peut se déclarer. Les rideaux empêchaient la lumière du Soleil d’atteindre la lentille.", "Ex1 Q3 : résultat")
ok(erreur(1, 3) == f"Placer le point de convergence en $F'$, à ${fr(F1M)}$ m du côté de la mer : il serait à ${fr(F1M)} + {fr(F1M)} = {fr(FF1)}$ m de la "
   "lampe, qui ne risquerait rien. La lumière du Soleil traverse la lentille dans l’autre sens : elle converge du côté de la lampe.", "Ex1 Q3 : erreur fréquente")
ok(f"${fr(f6)}$ mm $< {fr(f1)}$ mm : la lentille du sixième ordre a la plus petite distance focale." in question(1, 4)
   and f"$$\n\\dfrac{{{fr(f1)}}}{{{fr(f6)}}} \\approx {fr(R1, 1)}\n$$" in question(1, 4), "Ex1 Q4 : comparaison et quotient")
ok(resultat(1, 4) == f"La lentille du sixième ordre est la plus convergente : sa distance focale est environ ${fr(R1, 1)}$ fois plus petite, et les rayons "
   f"parallèles s’y rejoignent ${fr(R1, 1)}$ fois plus près de la lentille.", "Ex1 Q4 : résultat")
ok(erreur(1, 4) == f"Croire que la lentille de ${fr(f1)}$ mm est la plus convergente parce que son nombre est le plus grand. C’est l’inverse : ses rayons "
   f"parallèles convergent à ${fr(f1)}$ mm de la lentille, ${fr(f1)} - {fr(f6)} = {fr(f1 - f6)}$ mm plus loin que ceux de la lentille de ${fr(f6)}$ mm.",
   "Ex1 Q4 : erreur fréquente")
ok(f6 < f1, "Ex1 : la lentille du sixième ordre est la plus convergente")

# Exercice 2 : la flamme de l'escape game
f2_ = lire(2, r"les joueurs trouvent une bougie et une lentille convergente de distance focale \$f' = " + NB + r"\$ cm\.", "distance focale")
ab2 = lire(2, r"La flamme \$AB\$, haute de \$" + NB + r"\$ cm,", "hauteur de la flamme")
oa2 = lire(2, r"est placée à \$" + NB + r"\$ cm devant la lentille, perpendiculairement à l’axe optique, le point \$A\$ sur l’axe\.", "distance de la flamme")
car2 = lire(2, r"Sur le quadrillage, un carreau représente \$" + NB + r"\$ cm, horizontalement comme verticalement\.", "carreau")
ok((f2_, -oa2, ab2, car2) == (FIG.EX2_F, FIG.EX2_OA, FIG.EX2_AB, FIG.EX2_CARREAU), "Ex2 : données ≠ figures.py")
ok("Dans un escape game, les joueurs trouvent une bougie et une lentille convergente" in EN[2]
   and "Pour révéler un indice, ils doivent projeter sur un mur une image nette de la flamme." in EN[2], "Ex2 : situation")
OA2 = 1 / (1 / f2_ - 1 / oa2)              # position exacte de l'image (relation de conjugaison), que la construction doit retrouver
G2 = OA2 / -oa2
A2B2 = G2 * ab2
CF, COA, CAB, COA2, CA2B2 = f2_ / car2, oa2 / car2, ab2 / car2, OA2 / car2, -A2B2 / car2
YBF = CAB - CAB * COA / (COA - CF)          # hauteur où le rayon issu de B, passant par F, frappe la lentille
ok(all(x_.denominator == 1 for x_ in (CF, COA, CAB, COA2, CA2B2)) and YBF == -CA2B2, "Ex2 : points sur les nœuds du quadrillage ; le rayon par F frappe la lentille à la hauteur de B′")
ok(f2_ < oa2 < 2 * f2_ and G2 < -1, "Ex2 : objet entre F et 2F, donc image réelle, renversée et agrandie")
ok((OA2, G2, A2B2) == (FIG.EX2_OA2, FIG.EX2_GAMMA, FIG.EX2_A2B2)
   and FIG.EX2_CAR == {"f": CF, "OA": -COA, "AB": CAB, "OA2": COA2, "A2B2": -CA2B2}, "Ex2 : calculs de figures.py ≠ calculs refaits")
EQ2 = arr(ab2 / -A2B2, 2)
marge(ab2 / -A2B2, 2, "Ex2 : erreur Q4")
ok(f"$\\dfrac{{{fr(f2_)}}}{{{fr(car2, 1)}}} = {fr(CF)}$ : $F$ et $F'$ sont à ${fr(CF)}$ carreaux de $O$. $\\dfrac{{{fr(oa2)}}}{{{fr(car2, 1)}}} = {fr(COA)}$ : "
   f"$A$ est à ${fr(COA)}$ carreaux devant la lentille. $\\dfrac{{{fr(ab2, 1)}}}{{{fr(car2, 1)}}} = {fr(CAB)}$ : $B$ est ${fr(CAB)}$ carreaux au-dessus de l’axe."
   in question(2, 1), "Ex2 Q1 : conversion en carreaux")
ok(f"Le rayon $BO$ traverse la lentille sans être dévié. Le rayon parallèle à l’axe frappe la lentille ${fr(CAB)}$ carreaux au-dessus de l’axe, puis passe par "
   f"$F'$. Le rayon $BF$ frappe la lentille ${fr(-YBF)}$ carreaux sous l’axe, puis repart parallèle à l’axe." in question(2, 1)
   and f"Les trois rayons se coupent en $B'$, ${fr(COA2)}$ carreaux après la lentille et ${fr(CA2B2)}$ carreaux sous l’axe. On place $A'$ sur l’axe, à la "
       "verticale de $B'$." in question(2, 1), "Ex2 Q1 : tracé des rayons et image")
ok(resultat(2, 1) == f"L’image $A'B'$ est une flèche dirigée vers le bas, de $A'$, sur l’axe, à $B'$, ${fr(COA2)}$ carreaux après la lentille. Deux rayons "
   "suffisent à placer $B'$ : le troisième sert de vérification.", "Ex2 Q1 : résultat")
ok(erreur(2, 1) == f"Placer les foyers à ${fr(f2_)}$ carreaux de $O$ en oubliant l’échelle : la distance focale vaut $\\dfrac{{{fr(f2_)}}}{{{fr(car2, 1)}}} = "
   f"{fr(CF)}$ carreaux, pas ${fr(f2_)}$. Toute la construction serait faussée.", "Ex2 Q1 : erreur fréquente")
ok(f"$A'$ est à ${fr(COA2)}$ carreaux de $O$ : $OA' = {fr(COA2)} \\times {fr(car2, 1)} = {fr(OA2, 1)}$ cm." in question(2, 2)
   and f"$B'$ est ${fr(CA2B2)}$ carreaux sous l’axe : $A'B' = {fr(CA2B2)} \\times {fr(car2, 1)} = {fr(-A2B2, 1)}$ cm." in question(2, 2), "Ex2 Q2 : lectures")
ok(resultat(2, 2) == f"L’image se forme à ${fr(OA2, 1)}$ cm de la lentille et mesure ${fr(-A2B2, 1)}$ cm de haut. En mesures algébriques : "
   f"$\\overline{{OA'}} = {fr(OA2, 1)}$ cm et $\\overline{{A'B'}} = -{fr(-A2B2, 1)}$ cm, négative car l’image est sous l’axe.", "Ex2 Q2 : résultat")
ok(erreur(2, 2) == f"Compter les carreaux à partir du foyer $F'$ au lieu du centre optique : on trouverait ${fr(COA2)} - {fr(CF)} = {fr(COA2 - CF)}$ carreaux, "
   f"soit ${fr((COA2 - CF) * car2, 1)}$ cm, qui n’est pas la distance entre la lentille et l’image.", "Ex2 Q2 : erreur fréquente")
ok("Les rayons se croisent réellement en $B'$, après la lentille : l’image est réelle. $B$ est au-dessus de l’axe et $B'$ au-dessous : l’image est renversée."
   in question(2, 3) and f"${fr(-A2B2, 1)}$ cm $> {fr(ab2, 1)}$ cm : l’image est agrandie." in question(2, 3), "Ex2 Q3 : étapes")
ok(resultat(2, 3) == f"L’image de la flamme est réelle, renversée et agrandie. Pour la voir nette, il faut placer le mur à ${fr(OA2, 1)}$ cm de la lentille : la "
   f"flamme y apparaît la tête en bas, haute de ${fr(-A2B2, 1)}$ cm.", "Ex2 Q3 : résultat")
ok(erreur(2, 3) == f"Placer le mur au foyer image, à ${fr(f2_)}$ cm de la lentille : la flamme n’y donne qu’une tache floue. L’image nette se forme "
   f"${fr(OA2, 1)} - {fr(f2_)} = {fr(OA2 - f2_, 1)}$ cm plus loin.", "Ex2 Q3 : erreur fréquente")
ok(f"$\\overline{{AB}} = {fr(ab2, 1)}$ cm et $\\overline{{A'B'}} = -{fr(-A2B2, 1)}$ cm :\n$$\n\\gamma = \\dfrac{{-{fr(-A2B2, 1)}}}{{{fr(ab2, 1)}}} = "
   f"-{fr(-G2, 1)}\n$$" in question(2, 4)
   and f"$\\overline{{OA}} = -{fr(oa2)}$ cm, négative car $A$ est avant la lentille, et $\\overline{{OA'}} = {fr(OA2, 1)}$ cm :\n$$\n\\gamma = "
       f"\\dfrac{{{fr(OA2, 1)}}}{{-{fr(oa2)}}} = -{fr(-G2, 1)}\n$$" in question(2, 4), "Ex2 Q4 : deux calculs du grandissement")
ok(resultat(2, 4) == f"Les deux calculs donnent $\\gamma = -{fr(-G2, 1)}$ : le signe moins traduit une image renversée, et ${fr(-G2, 1)} > 1$ une image agrandie, "
   "une fois et demie plus haute que la flamme." and G2 == F(-3, 2), "Ex2 Q4 : résultat")
ok(erreur(2, 4) == f"Inverser le quotient : $\\dfrac{{{fr(ab2, 1)}}}{{{fr(-A2B2, 1)}}} \\approx {fr(EQ2, 2)}$ décrirait une image réduite, alors qu’elle est "
   f"agrandie. Le grandissement est toujours l’image divisée par l’objet : $\\dfrac{{-{fr(-A2B2, 1)}}}{{{fr(ab2, 1)}}} = -{fr(-G2, 1)}$.",
   "Ex2 Q4 : erreur fréquente")

# Exercice 3 : l'œil qui accommode
glo3 = lire(3, r"Son globe oculaire mesure environ \$" + NB + r"\$ mm de long\.", "longueur de l’œil")
ret3 = lire(3, r"la lentille qui remplace la cornée et le cristallin est à \$" + NB + r"\$ mm de la rétine, et cette distance ne change pas\.", "œil réduit")
eol3 = lire(3, r"hauteur de l’éolienne, une pale dressée à la verticale : \$" + NB + r"\$ m ;", "hauteur de l’éolienne")
deol3 = lire(3, r"distance de l’éolienne : \$" + NB + r"\$ km ;", "distance de l’éolienne")
coc3 = lire(3, r"longueur de la coccinelle, vue de dessus : \$" + NB + r"\$ mm ;", "longueur de la coccinelle")
dcoc3 = lire(3, r"distance entre la coccinelle et l’œil : \$" + NB + r"\$ cm\.", "distance de la coccinelle")
ok((ret3, eol3, deol3, coc3, dcoc3) == (FIG.EX3_RETINE_MM, FIG.EX3_EOL_M, FIG.EX3_EOL_KM, FIG.EX3_COCCI_MM, FIG.EX3_COCCI_CM), "Ex3 : données ≠ figures.py")
# œil réduit : 17 mm ; globe oculaire d'environ 24 mm ; coccinelle à sept points : 5 à 8 mm ; grandes éoliennes : 150 à 260 m en bout de pale
ok(ret3 == 17 and glo3 == 24 and 5 <= coc3 <= 8 and 150 <= eol3 <= 260 and 15 <= dcoc3 <= 30, "Ex3 : données vraisemblables")
ok("Une randonneuse admire une éolienne au loin, puis observe une coccinelle posée sur sa main." in EN[3], "Ex3 : situation")
D3 = dcoc3 * 10                                       # distance de la coccinelle en mm
IMG_E = F(eol3 * 1000) * ret3 / (deol3 * 10 ** 6)     # 0,34 mm
IMG_C = coc3 * ret3 / D3                              # 0,68 mm
FAC = ret3 * coc3 / (coc3 + IMG_C)                    # distance focale pendant l'accommodation (Thalès en F′)
FA = arr(FAC, 1)
E34 = F(ret3 * ret3) / (ret3 + D3)                    # rapport de Thalès inversé
for x_, d_, q_ in ((FAC, 1, "Ex3 : distance focale"), (E34, 1, "Ex3 : erreur Q4")):
    marge(x_, d_, q_)
ok(IMG_E == arr(IMG_E, 2) and IMG_C == arr(IMG_C, 2) and IMG_C == 2 * IMG_E and abs(IMG_E - F(1, 3)) < F(1, 100) and FAC == F(ret3 * D3, D3 + ret3)
   and FA < ret3 and E34 < 2, "Ex3 : images exactes au centième, rapport 2, environ un tiers de millimètre, f′ par Thalès = f′ de la relation de conjugaison")
ok((IMG_E, IMG_C, FAC, FA) == (FIG.EX3_IMG_EOL_MM, FIG.EX3_IMG_COC_MM, FIG.EX3_F_ACCOM, FIG.EX3_F_ACCOM_MM), "Ex3 : calculs de figures.py ≠ calculs refaits")
ok("L’iris, qui règle l’ouverture de la pupille, est le diaphragme ; la cornée et le cristallin forment la lentille convergente ; la rétine, où se forme "
   "l’image, est l’écran." in question(3, 1)
   and f"L’image d’un objet très éloigné est dans le plan de $F'$, et elle doit être sur la rétine : $F'$ est sur la rétine, à ${fr(ret3)}$ mm de la lentille."
   in question(3, 1), "Ex3 Q1 : étapes")
ok(resultat(3, 1) == "L’iris joue le rôle du diaphragme, la cornée et le cristallin celui de la lentille convergente, la rétine celui de l’écran. Au repos, l’œil "
   f"voit net les objets très éloignés : sa distance focale vaut $f' = {fr(ret3)}$ mm.", "Ex3 Q1 : résultat")
ok(erreur(3, 1) == f"Prendre la longueur du globe oculaire, ${fr(glo3)}$ mm, comme distance focale : dans le modèle, la lentille est à ${fr(ret3)}$ mm de la "
   f"rétine, soit ${fr(glo3)} - {fr(ret3)} = {fr(glo3 - ret3)}$ mm de moins que la longueur de l’œil.", "Ex3 Q1 : erreur fréquente")
ok(f"$AB = {fr(eol3)}$ m $= {fr(eol3 * 1000)}$ mm ; $OA = {fr(deol3)}$ km $= {fr(deol3 * 10 ** 6)}$ mm ; $OA' = {fr(ret3)}$ mm." in question(3, 2)
   and f"A'B' &= AB \\times \\dfrac{{OA'}}{{OA}} \\\\\n&= {fr(eol3 * 1000)} \\times \\dfrac{{{fr(ret3)}}}{{{fr(deol3 * 10 ** 6)}}} \\\\\n&= {fr(IMG_E)} \\text{{ mm}}"
   in question(3, 2), "Ex3 Q2 : conversions et Thalès")
ok(resultat(3, 2) == f"L’image de l’éolienne sur la rétine mesure ${fr(IMG_E)}$ mm : une éolienne de ${fr(eol3)}$ m donne une image d’environ un tiers de "
   "millimètre.", "Ex3 Q2 : résultat")
E32 = F(eol3) * ret3 / deol3
ok(erreur(3, 2) == f"Ne pas convertir : ${fr(eol3)} \\times \\dfrac{{{fr(ret3)}}}{{{fr(deol3)}}} = {fr(E32)}$ donnerait une image de ${fr(E32)}$ mm, plus grande "
   "que l’œil lui-même. Les trois longueurs doivent être dans la même unité." and E32 > glo3, "Ex3 Q2 : erreur fréquente")
ok(f"$OA = {fr(dcoc3)}$ cm $= {fr(D3)}$ mm ; $AB = {fr(coc3, 1)}$ mm." in question(3, 3)
   and f"A'B' &= AB \\times \\dfrac{{OA'}}{{OA}} \\\\\n&= {fr(coc3, 1)} \\times \\dfrac{{{fr(ret3)}}}{{{fr(D3)}}} = {fr(IMG_C)} \\text{{ mm}}" in question(3, 3),
   "Ex3 Q3 : conversion et Thalès")
ok(resultat(3, 3) == f"L’image de la coccinelle sur la rétine mesure ${fr(IMG_C)}$ mm, deux fois plus que celle de l’éolienne : la coccinelle est "
   f"${fr(F(eol3 * 1000) / coc3)}$ fois plus petite, mais ${fr(F(deol3 * 10 ** 6) / D3)}$ fois plus proche.", "Ex3 Q3 : résultat")
ok(erreur(3, 3) == f"Garder la distance en centimètres : ${fr(coc3, 1)} \\times \\dfrac{{{fr(ret3)}}}{{{fr(dcoc3)}}} = {fr(coc3 * ret3 / dcoc3)}$ mm, dix fois "
   f"trop. La distance doit être convertie : ${fr(dcoc3)}$ cm $= {fr(D3)}$ mm.", "Ex3 Q3 : erreur fréquente")
ok(f"frappe la lentille en un point $I$ tel que $OI = AB = {fr(coc3, 1)}$ mm," in question(3, 4) and f"$F'A' = {fr(ret3)} - f'$" in question(3, 4)
   and f"D’après la question 3, $\\dfrac{{A'B'}}{{AB}} = \\dfrac{{{fr(ret3)}}}{{{fr(D3)}}}$, et $OI = AB$ : $\\dfrac{{A'B'}}{{OI}} = "
       f"\\dfrac{{{fr(ret3)}}}{{{fr(D3)}}}$." in question(3, 4)
   and f"$\\dfrac{{{fr(ret3)} - f'}}{{f'}} = \\dfrac{{{fr(ret3)}}}{{{fr(D3)}}}$, soit $\\dfrac{{{fr(ret3)}}}{{f'}} - 1 = \\dfrac{{{fr(ret3)}}}{{{fr(D3)}}}$, donc "
       f"$\\dfrac{{{fr(ret3)}}}{{f'}} = \\dfrac{{{fr(D3 + ret3)}}}{{{fr(D3)}}}$ et\n$$\nf' = \\dfrac{{{fr(ret3)} \\times {fr(D3)}}}{{{fr(D3 + ret3)}}} \\approx "
       f"{fr(FA, 1)} \\text{{ mm}}\n$$" in question(3, 4), "Ex3 Q4 : Thalès en F′ et équation")
ok(resultat(3, 4) == f"Pour voir la coccinelle nette, la distance focale de l’œil passe de ${fr(ret3)}$ mm à environ ${fr(FA, 1)}$ mm : le cristallin bombé "
   "est plus convergent, et l’image se forme sur la rétine au lieu de se former derrière.", "Ex3 Q4 : résultat")
ok(erreur(3, 4) == f"Inverser le rapport de Thalès : $\\dfrac{{{fr(ret3)} - f'}}{{f'}} = \\dfrac{{{fr(D3)}}}{{{fr(ret3)}}}$ donnerait $f' = "
   f"\\dfrac{{{fr(ret3)} \\times {fr(ret3)}}}{{{fr(D3 + ret3)}}} \\approx {fr(arr(E34, 1), 1)}$ mm, une distance focale absurde pour un œil de ${fr(glo3)}$ mm. "
   "Le petit côté $A'B'$ va avec le petit côté $F'A'$.", "Ex3 Q4 : erreur fréquente")

# Exercice 4 : la Lune à la grande lunette (type bac)
doc1_, _, reste_ = EN[4].partition("**Document 2 : la Lune**")
doc2_, _, doc3_ = reste_.partition("**Document 3 : le modèle de l’œil réduit**")
ok("**Document 1 : la grande lunette de Meudon**" in doc1_ and doc2_ != "" and doc3_ != "", "Ex4 : trois documents")
diam4 = lire(4, r"Son objectif, de \$" + NB + r"\$ cm de diamètre,", "diamètre de l’objectif", doc1_)
f4 = lire(4, r"est modélisé par une lentille mince convergente de distance focale \$f' = " + NB + r"\$ m\.", "distance focale", doc1_)
m4p = re.search(r"on place une plaque photographique de format \$(\d+) \\times (\d+)\$ cm perpendiculairement à l’axe de la lunette\.", doc1_)
ok(m4p is not None, "Ex4 : format de la plaque")
pl4 = (int(m4p.group(1)), int(m4p.group(2))) if m4p else (0, 0)
lune4 = lire(4, r"Diamètre de la Lune : \$" + NB + r"\$ km\.", "diamètre de la Lune", doc2_)
dist4 = lire(4, r"Distance moyenne de la Terre à la Lune : \$" + NB + r"\$ km\.", "distance de la Lune", doc2_)
oeil4 = lire(4, r"La lentille équivalente à l’œil est à \$" + NB + r"\$ mm de la rétine\.", "œil réduit", doc3_)
ok((diam4, f4, pl4, lune4, dist4, oeil4) == (FIG.EX4_DIAM_CM, FIG.EX4_F_M, FIG.EX4_PLAQUE_CM, FIG.EX4_LUNE_KM, FIG.EX4_DIST_KM, FIG.EX3_RETINE_MM),
   "Ex4 : données ≠ figures.py")
# grande lunette de Meudon : objectif de 83 cm, distance focale 16,23 m (Observatoire de Paris) ; plaques de 18 cm × 24 cm
ok(diam4 == 83 and f4 == F(1623, 100) and pl4 == (18, 24) and oeil4 == ret3, "Ex4 : lunette de Meudon et œil réduit")
US = (FRONT / "contenu" / "physique-chimie" / "unites-si-constantes-physiques" / "formulaire.md").read_text(encoding="utf-8")
ok(f"| rayon de la Lune | {fr(lune4 / 2).replace(chr(92) + ',', chr(0x202f))}\u00a0km |" in US
   and f"| distance moyenne Terre-Lune | {fr(dist4).replace(chr(92) + ',', chr(0x202f))}\u00a0km |" in US,
   "Ex4 : diamètre et distance de la Lune ≠ page des unités SI et des constantes")
ok("La grande lunette de l’observatoire de Meudon, près de Paris, était à son inauguration, en 1893, la deuxième plus grande lunette astronomique du monde."
   in doc1_, "Ex4 : présentation de la lunette (Observatoire de Paris : deuxième plus grande lunette du monde en 1893)")
ok("Vue de France, la Lune a son pôle Nord en haut quand elle passe au plus haut dans le ciel." in doc2_, "Ex4 : orientation de la Lune")
D4M = dist4 * 1000                                    # m
RAT4 = D4M / f4
FF4 = 2 * f4
AO4 = F(lune4) / dist4
IMG4 = f4 * AO4                                       # m
I4cm = arr(IMG4 * 100, 1)
E42 = F(lune4 * 1000) / dist4 * f4
OE4 = oeil4 * AO4                                     # mm
RAP4 = f4 * 1000 / oeil4
E43 = I4cm / arr(OE4, 2)
E43b = arr(IMG4 * 1000, 0) / arr(OE4, 3)
G4 = f4 / -D4M
E44 = f4 / -dist4
for x_, d_, q_ in ((RAT4 / 10 ** 7, 1, "Ex4 : rapport distance / focale"), (RAT4 / 10 ** 6, 0, "Ex4 : millions"), (AO4 * 1000, 2, "Ex4 : AB / OA"),
                   (IMG4, 3, "Ex4 : image en m"), (IMG4 * 100, 1, "Ex4 : image en cm"), (E42, 0, "Ex4 : erreur Q2"), (OE4, 3, "Ex4 : image sur la rétine"),
                   (OE4, 2, "Ex4 : image sur la rétine"), (RAP4, 0, "Ex4 : rapport des images"), (E43b, 0, "Ex4 : erreur Q3"), (-G4 * 10 ** 8, 1, "Ex4 : grandissement"),
                   (-E44 * 10 ** 5, 1, "Ex4 : erreur Q4"), (IMG4 * 1000, 0, "Ex4 : image en mm")):
    marge(x_, d_, q_)
ok((I4cm, arr(OE4, 2), arr(RAP4, 0)) == (FIG.EX4_IMG_CM, FIG.EX4_IMG_OEIL_MM, FIG.EX4_RAPPORT), "Ex4 : calculs de figures.py ≠ calculs refaits")
ok(arr(arr(IMG4, 3) * 100, 1) == I4cm and I4cm < min(pl4) and E43 == 98 and arr(E43b, 0) == arr(RAP4, 0) and arr(-G4 * 10 ** 8, 1) == arr(-E44 * 10 ** 5, 1)
   and D4M / 10 ** 8 == arr(D4M / 10 ** 8, 3), "Ex4 : arrondis en chaîne, image plus petite que la plaque, erreur mille fois trop grande")
ok(f"${fr(dist4)}$ km $= {fr(D4M / 10 ** 8)} \\times 10^{{8}}$ m, et $\\dfrac{{{fr(D4M / 10 ** 8)} \\times 10^{{8}}}}{{{fr(f4, 2)}}} \\approx "
   f"{fr(arr(RAT4 / 10 ** 7, 1), 1)} \\times 10^{{7}}$ : la Lune est à environ ${fr(arr(RAT4 / 10 ** 6, 0))}$ millions de fois la distance focale. Les rayons "
   "issus d’un même point de la Lune arrivent parallèles sur l’objectif." in question(4, 1)
   and f"L’image de la Lune se forme donc dans le plan du foyer image, à ${fr(f4, 2)}$ m de l’objectif." in question(4, 1), "Ex4 Q1 : étapes")
ok(resultat(4, 1) == f"La plaque doit être placée perpendiculairement à l’axe, au foyer image $F'$ de l’objectif, à ${fr(f4, 2)}$ m de celui-ci : c’est "
   "pourquoi le tube d’une telle lunette est si long.", "Ex4 Q1 : résultat")
ok(erreur(4, 1) == f"Placer la plaque à deux fois la distance focale, $2 \\times {fr(f4, 2)} = {fr(FF4, 2)}$ m : ce serait la bonne place pour un objet situé à "
   f"${fr(FF4, 2)}$ m devant l’objectif, pas pour la Lune.", "Ex4 Q1 : erreur fréquente")
ok(f"$$\n\\dfrac{{AB}}{{OA}} = \\dfrac{{{fr(lune4)}}}{{{fr(dist4)}}} \\approx {fr(arr(AO4 * 1000, 2), 2)} \\times 10^{{-3}}\n$$" in question(4, 2)
   and f"A'B' &= {fr(f4, 2)} \\times \\dfrac{{{fr(lune4)}}}{{{fr(dist4)}}} \\\\\n&\\approx {fr(arr(IMG4, 3), 3)} \\text{{ m}} = {fr(I4cm, 1)} \\text{{ cm}}"
   in question(4, 2), "Ex4 Q2 : calculs")
ok(resultat(4, 2) == f"L’image de la Lune mesure environ ${fr(I4cm, 1)}$ cm de diamètre. Elle tient sur la plaque, puisque ${fr(I4cm, 1)}$ cm $< {pl4[0]}$ cm, le "
   "plus petit côté de la plaque.", "Ex4 Q2 : résultat")
ok(erreur(4, 2) == f"Convertir une seule des deux distances : $\\dfrac{{{fr(lune4 * 1000)}}}{{{fr(dist4)}}} \\times {fr(f4, 2)} \\approx {fr(arr(E42, 0))}$ m, une "
   "image plus haute qu’un immeuble. $AB$ et $OA$ doivent être dans la même unité.", "Ex4 Q2 : erreur fréquente")
ok(f"$$\nA'B' = {fr(oeil4)} \\times \\dfrac{{{fr(lune4)}}}{{{fr(dist4)}}} \\approx {fr(arr(OE4, 3), 3)} \\text{{ mm}}\n$$" in question(4, 3)
   and f"Les deux images ont le même rapport $\\dfrac{{AB}}{{OA}}$ : leur quotient est celui des deux distances, dans la même unité. ${fr(f4, 2)}$ m $= "
       f"{fr(f4 * 1000)}$ mm, donc\n$$\n\\dfrac{{{fr(f4 * 1000)}}}{{{fr(oeil4)}}} \\approx {fr(arr(RAP4, 0))}\n$$" in question(4, 3), "Ex4 Q3 : calculs")
ok(resultat(4, 3) == f"À l’œil nu, l’image de la Lune sur la rétine mesure environ ${fr(arr(OE4, 2), 2)}$ mm ; celle de la lunette est environ "
   f"${fr(arr(RAP4, 0))}$ fois plus grande, autant de fois que ${fr(f4, 2)}$ m contient ${fr(oeil4)}$ mm.", "Ex4 Q3 : résultat")
ok(erreur(4, 3) == f"Diviser les nombres sans convertir : $\\dfrac{{{fr(I4cm, 1)}}}{{{fr(arr(OE4, 2), 2)}}} = {fr(E43)}$ compare des centimètres à des "
   f"millimètres. En millimètres : $\\dfrac{{{fr(arr(IMG4 * 1000, 0))}}}{{{fr(arr(OE4, 3), 3)}}} \\approx {fr(arr(E43b, 0))}$.", "Ex4 Q3 : erreur fréquente")
ok(f"$\\overline{{OA}} = -{fr(dist4)}$ km $= -{fr(D4M / 10 ** 8)} \\times 10^{{8}}$ m et $\\overline{{OA'}} = {fr(f4, 2)}$ m." in question(4, 4)
   and f"\\gamma &= \\dfrac{{\\overline{{OA'}}}}{{\\overline{{OA}}}} = \\dfrac{{{fr(f4, 2)}}}{{-{fr(D4M / 10 ** 8)} \\times 10^{{8}}}} \\\\\n&\\approx "
       f"-{fr(arr(-G4 * 10 ** 8, 1), 1)} \\times 10^{{-8}}" in question(4, 4), "Ex4 Q4 : calculs")
ok(resultat(4, 4) == f"$\\gamma \\approx -{fr(arr(-G4 * 10 ** 8, 1), 1)} \\times 10^{{-8}}$ : l’image est renversée et extrêmement réduite. Le rayon issu du "
   "pôle Nord, en haut, croise l’axe en $O$ et arrive en bas de la plaque : le pôle Nord apparaît en bas, le pôle Sud en haut.", "Ex4 Q4 : résultat")
ok(erreur(4, 4) == f"Oublier de convertir $\\overline{{OA}}$ en mètres : $\\dfrac{{{fr(f4, 2)}}}{{-{fr(dist4)}}} \\approx -{fr(arr(-E44 * 10 ** 5, 1), 1)} \\times "
   "10^{-5}$, une valeur mille fois trop grande. Les deux distances doivent être dans la même unité.", "Ex4 Q4 : erreur fréquente")


# textes figés : méthodes, titres des étapes et questions posées
METHODES = [
    "Le foyer image $F'$ est le point de l’axe où convergent les rayons arrivés parallèles à l’axe ; le foyer objet $F$ est son symétrique par rapport au centre optique $O$. Les deux foyers sont à la distance focale $f'$ de $O$, de part et d’autre de la lentille.",
    'On utilise un rayon particulier : tout rayon qui passe par le foyer objet $F$ ressort de la lentille parallèle à l’axe optique.',
    "Un rayon qui arrive parallèle à l’axe ressort en passant par le foyer image. Le trajet de la lumière ne dépend pas de son sens de parcours : pour une lumière qui vient de la mer, ce foyer est à $f'$ de $O$ du côté de la lampe.",
    'Plus la distance focale est petite, plus la lentille fait converger les rayons près d’elle : la lentille la plus convergente est celle qui a la plus petite distance focale. On compare les deux distances focales par un quotient.',
    "Trois rayons issus de $B$ ont un trajet connu : celui qui passe par le centre optique $O$ n’est pas dévié ; celui qui arrive parallèle à l’axe ressort par le foyer image $F'$ ; celui qui passe par le foyer objet $F$ ressort parallèle à l’axe. Leur point de rencontre est l’image $B'$ ; $A'$ est sur l’axe, à la verticale de $B'$.",
    'On compte les carreaux à partir du centre optique $O$ et de l’axe, puis on convertit avec l’échelle : $1$ carreau représente $2{,}5$ cm.',
    'Une image est réelle quand les rayons s’y croisent vraiment : on peut alors la recevoir sur un écran. Elle est renversée si elle est de l’autre côté de l’axe que l’objet, agrandie si elle est plus grande que l’objet.',
    "Le grandissement est $\\gamma = \\dfrac{\\overline{A'B'}}{\\overline{AB}}$. Les droites $(AB)$ et $(A'B')$ sont parallèles, toutes deux perpendiculaires à l’axe : les triangles $OAB$ et $OA'B'$ sont en configuration de Thalès, donc aussi $\\gamma = \\dfrac{\\overline{OA'}}{\\overline{OA}}$. Les mesures algébriques sont positives dans le sens de la lumière et vers le haut.",
    "Le modèle de l’œil réduit comporte trois éléments : un diaphragme, une lentille convergente et un écran. Un objet très éloigné envoie des rayons parallèles : son image se forme dans le plan du foyer image $F'$, et pour être vue nette, elle doit se former sur la rétine.",
    "Le rayon issu du sommet $B$ de l’éolienne qui passe par le centre optique $O$ n’est pas dévié : il arrive en $B'$, sur la rétine. Les triangles $OAB$ et $OA'B'$ sont en configuration de Thalès : $\\dfrac{A'B'}{AB} = \\dfrac{OA'}{OA}$, avec les trois longueurs dans la même unité.",
    "Même raisonnement : l’œil voit la coccinelle nette, donc son image est sur la rétine, à $OA' = 17$ mm de la lentille, et le rayon qui passe par $O$ n’est pas dévié.",
    "Le rayon issu de $B$ parallèle à l’axe frappe la lentille en un point $I$ tel que $OI = AB = 8{,}0$ mm, ressort en passant par le foyer image $F'$ et arrive en $B'$, sur la rétine. Les triangles $F'OI$ et $F'A'B'$ sont en configuration de Thalès, de sommet $F'$ : $\\dfrac{F'A'}{F'O} = \\dfrac{A'B'}{OI}$, avec $F'O = f'$ et $F'A' = 17 - f'$, en millimètres.",
    "Un objet très éloigné envoie sur la lentille, depuis chacun de ses points, des rayons parallèles entre eux. Des rayons parallèles à l’axe convergent au foyer image $F'$ : l’image d’un objet très éloigné se forme dans le plan perpendiculaire à l’axe qui passe par $F'$.",
    "Le rayon issu du bord supérieur $B$ de la Lune qui passe par le centre optique $O$ n’est pas dévié. Les triangles $OAB$ et $OA'B'$ sont en configuration de Thalès : $A'B' = AB \\times \\dfrac{OA'}{OA}$, avec $OA' = f'$, et $AB$ et $OA$ dans la même unité.",
    'Même raisonnement avec l’œil : la Lune est vue nette à l’œil nu, donc son image se forme sur la rétine, à $17$ mm de la lentille de l’œil. Le rapport $\\dfrac{AB}{OA}$ est le même que pour la lunette.',
    "Le grandissement vaut $\\gamma = \\dfrac{\\overline{OA'}}{\\overline{OA}}$, avec des mesures algébriques positives dans le sens de la lumière : la Lune est avant l’objectif, donc $\\overline{OA} < 0$. Un grandissement négatif signifie une image renversée.",
]
TITRES_ETAPES = [
    'Convertir la distance focale',
    'Placer les foyers',
    'Calculer la distance entre les foyers',
    'Les rayons issus de la lampe',
    'Les rayons après la lentille',
    'Les rayons du Soleil',
    'Le point de convergence',
    'Comparer les distances focales',
    'Calculer le quotient',
    'Convertir en carreaux',
    'Tracer les trois rayons',
    'Placer l’image',
    'La distance entre la lentille et l’image',
    'La hauteur de l’image',
    'Réelle et renversée',
    'Agrandie',
    'Avec les hauteurs',
    'Avec les distances',
    'Associer les éléments',
    'Situer le foyer image',
    'Convertir en millimètres',
    'Appliquer le théorème de Thalès',
    'Convertir en millimètres',
    'Appliquer le théorème de Thalès',
    'Le rapport des hauteurs',
    'Résoudre l’équation',
    'La Lune, un objet très éloigné',
    'La position de l’image',
    'Le rapport du diamètre à la distance',
    'Le diamètre de l’image',
    'L’image sur la rétine',
    'Comparer les deux images',
    'Convertir dans la même unité',
    'Calculer le grandissement',
]
QUESTIONS_POSEES = [
    "1. Convertir la distance focale en mètres, placer les foyers $F$ et $F'$, puis calculer la distance $FF'$.",
    '2. La nuit, la lampe est allumée. Tracer la marche des rayons issus de la lampe après la lentille. Quel faisceau sort du phare ?',
    '3. Le jour, les gardiens fermaient des rideaux autour de la lentille. Au coucher du soleil, le Soleil, bas sur l’horizon, envoie vers la lentille des rayons parallèles à son axe. Expliquer le danger.',
    '4. Les petits phares utilisent des lentilles du sixième ordre, de distance focale $150$ mm. Laquelle des deux lentilles est la plus convergente ? Combien de fois sa distance focale est-elle plus petite ?',
    "1. Construire l’image $A'B'$ de la flamme à l’aide des trois rayons particuliers issus de $B$.",
    "2. Lire sur la construction la distance $OA'$ entre la lentille et l’image, puis la hauteur de l’image.",
    '3. L’image est-elle réelle, droite ou renversée, agrandie ou réduite ? À quelle distance de la lentille faut-il placer le mur ?',
    '4. Calculer le grandissement $\\gamma$ de deux façons et vérifier que les résultats concordent.',
    '1. Associer à l’iris, à l’ensemble formé par la cornée et le cristallin, et à la rétine un élément du modèle de l’œil réduit. Quelle est la distance focale de l’œil quand il regarde, sans effort, un objet très éloigné ?',
    '2. Calculer la hauteur de l’image de l’éolienne sur la rétine.',
    '3. Calculer la longueur de l’image de la coccinelle sur la rétine.',
    '4. Pour voir la coccinelle nette, le cristallin se bombe : c’est l’accommodation. En utilisant le rayon issu de la tête de la coccinelle et parallèle à l’axe, calculer la nouvelle distance focale de l’œil.',
    '1. Où faut-il placer la plaque pour obtenir une image nette de la Lune ? Justifier.',
    '2. Calculer le diamètre de l’image de la Lune sur la plaque. L’image tient-elle sur la plaque ?',
    '3. Calculer le diamètre de l’image de la Lune sur la rétine d’un observateur qui la regarde à l’œil nu. Combien de fois l’image donnée par la lunette est-elle plus grande ?',
    '4. L’image de la Lune sur la plaque est-elle droite ou renversée ? Calculer le grandissement $\\gamma$, puis indiquer où apparaît le pôle Nord de la Lune sur la plaque.',
]
ok(re.findall(r"^::: methode\n(.*?)\n:::", CORPS, re.S | re.M) == METHODES, "méthodes ≠ attendues")
ok(re.findall(r"^::: etape (.*)$", CORPS, re.M) == TITRES_ETAPES, "titres des étapes ≠ attendus")
ok(re.findall(r"^(\d+\. .*)$", CORPS, re.M) == QUESTIONS_POSEES, "questions posées ≠ attendues")
ok(len(METHODES) == len(QUESTIONS_POSEES) == 16 and len(TITRES_ETAPES) >= 32, "16 méthodes, au moins 32 étapes, 16 questions")


# grandeurs nommées : leur valeur dans chaque question, relue dans chaque relation qui les cite (hors erreur fréquente)
def G_(v, u=None):
    if u is None:
        return Grandeur(F(v), F(v), None)
    fac, d = UNITES[u]
    return Grandeur(F(v) * fac, F(v), d)


VALEURS = {
    (1, 1): {"f'": G_(f1, "mm"), "FF'": G_(FF1, "m"), "FO": G_(F1M, "m"), "OF'": G_(F1M, "m")},
    (1, 2): {},
    (1, 3): {},
    (1, 4): {},
    (2, 1): {},
    (2, 2): {"OA'": G_(OA2, "cm"), "A'B'": G_(-A2B2, "cm"), "barOA'": G_(OA2, "cm"), "barA'B'": G_(A2B2, "cm")},
    (2, 3): {},
    (2, 4): {"gamma": G_(G2), "barAB": G_(ab2, "cm"), "barA'B'": G_(A2B2, "cm"), "barOA": G_(-oa2, "cm"), "barOA'": G_(OA2, "cm")},
    (3, 1): {"f'": G_(ret3, "mm")},
    (3, 2): {"AB": G_(eol3 * 1000, "mm"), "OA": G_(deol3 * 10 ** 6, "mm"), "OA'": G_(ret3, "mm"), "A'B'": G_(IMG_E, "mm")},
    (3, 3): {"AB": G_(coc3, "mm"), "OA": G_(D3, "mm"), "OA'": G_(ret3, "mm"), "A'B'": G_(IMG_C, "mm")},
    (3, 4): {"OI": G_(coc3), "AB": G_(coc3), "f'": G_(FAC), "F'O": G_(FAC), "A'B'": G_(IMG_C)},       # en millimètres, sans unité
    (4, 1): {},
    (4, 2): {"AB": G_(lune4, "km"), "OA": G_(dist4, "km"), "OA'": G_(f4, "m"), "f'": G_(f4, "m"), "A'B'": G_(IMG4, "m")},
    (4, 3): {"A'B'": G_(OE4, "mm")},
    (4, 4): {"gamma": G_(G4), "barOA": G_(-D4M, "m"), "barOA'": G_(f4, "m")},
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


CONVERSIONS = [(1, None)]
NOMBRES = {
    1: deux((f1, "mm"), (F1M, "m"), (1, "m"), (1000, "mm"), (1, "cm"), (30, "cm"), (F1M * 100, None), (DESS1, "cm"), (FF1, "m"), (2, None), (f6, "mm"),
            (R1, None), (f1 - f6, "mm")),
    2: deux((f2_, "cm"), (ab2, "cm"), (oa2, "cm"), (car2, "cm"), (CF, None), (COA, None), (CAB, None), (-YBF, None), (COA2, None), (CA2B2, None), (OA2, "cm"),
            (-A2B2, "cm"), (-G2, None), (COA2 - CF, None), ((COA2 - CF) * car2, "cm"), (OA2 - f2_, "cm"), (EQ2, None)),
    3: deux((glo3, "mm"), (ret3, "mm"), (eol3, "m"), (deol3, "km"), (coc3, "mm"), (dcoc3, "cm"), (eol3 * 1000, "mm"), (deol3 * 10 ** 6, "mm"), (IMG_E, "mm"),
            (E32, "mm"), (D3, "mm"), (IMG_C, "mm"), (F(eol3 * 1000) / coc3, None), (F(deol3 * 10 ** 6) / D3, None), (coc3 * ret3 / dcoc3, "mm"),
            (glo3 - ret3, "mm"), (D3 + ret3, None), (FA, "mm"), (arr(E34, 1), "mm"), (3, None)),
    4: deux((diam4, "cm"), (f4, "m"), (pl4[0], "cm"), (pl4[1], "cm"), (lune4, "km"), (dist4, "km"), (oeil4, "mm"), (D4M, "m"), (arr(RAT4 / 10 ** 7, 1) * 10 ** 7, None),
            (arr(RAT4 / 10 ** 6, 0), None), (FF4, "m"), (arr(AO4 * 1000, 2) / 1000, None), (arr(IMG4, 3), "m"), (I4cm, "cm"), (lune4 * 1000, None),
            (arr(E42, 0), "m"), (arr(OE4, 3), "mm"), (f4 * 1000, "mm"), (arr(RAP4, 0), None), (arr(OE4, 2), "mm"), (E43, None), (arr(IMG4 * 1000, 0), None),
            (arr(-G4 * 10 ** 8, 1) / 10 ** 8, None), (arr(-E44 * 10 ** 5, 1) / 10 ** 5, None), (2, None), (0, None), (1893, None)),
}


def inventaire(zone, liste, ou):
    si_ok, nus_ok = permis(liste + CONVERSIONS)
    zone = re.sub(r"^\*[^*\n]+\*$", " ", zone, flags=re.M)                        # ligne de thème (relue plus loin)
    zone = re.sub(r"^(?:\d+\. |#### Question \d+ :)", " ", zone, flags=re.M)     # numéros des questions (relus plus loin)
    zone = re.sub(r"\[IMAGE_\d+\]|\{Lycée\}|\*\*Document \d", " ", zone)
    zone = re.sub(r"questions? \d(?: et \d)?|document \d", " ", zone)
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


LUS_MIN = {1: 45, 2: 71, 3: 76, 4: 66}
for k in sorted(EN):
    lus_ = inventaire(EN[k] + CO[k], NOMBRES[k], f"Ex{k}")
    ok(lus_ >= LUS_MIN[k], f"Ex{k} : {lus_} nombres relus")
ok(inventaire(RAPPEL, deux((0, None), (1, None)), "rappel du cours") >= 2, "rappel du cours : nombres relus")
# grandeurs écrites devant « = » dans les corrigés : seulement celles dont la dimension est connue
for k in sorted(CO):
    for g_ in re.findall(r"(?<![\\\w{'’])((?:[A-Z]'?){1,4}|f'|\\gamma|\\overline\{[^}]*\})\s*&?=", CO[k]):
        ok(norm(g_).strip() in SYMB_DIM, f"Ex{k} : grandeur inconnue {g_}")
# classes citées : la Seconde seulement
for champ in ("titre", "titreSeo", "titreCourt", "description", "chapo", "resume", "theme"):
    classes = re.findall(r"\b(Seconde|2de|Première|1re|Terminale|Tle|\de)\b", INFO[champ])
    ok(set(classes) <= {"Seconde", "2de"}, f"{champ} : classes citées {classes}")
LIENS = ("Les [exercices corrigés sur la réfraction](/ressources-gratuites/exercices-corriges-physique-chimie/refraction-snell-descartes-seconde/) expliquent "
         "pourquoi le verre d’une lentille dévie la lumière, et les [exercices corrigés sur le théorème de Thalès](/ressources-gratuites/exercices-corriges/thales-3e/) "
         "reprennent les calculs de longueurs qui donnent la taille des images.")
ok(LIENS in CORPS, "paragraphe des liens : texte des liens")
ok(set(re.findall(r"\b(Seconde|2de|Première|1re|Terminale|Tle|\de)\b", re.sub(r"\]\([^)]*\)", "]", CORPS))) <= {"Seconde"}, "classes citées dans la page")
# mesures algébriques : surlignées, avec le signe ; distances et hauteurs non algébriques sans barre
ok(CORPS.count("\\overline{") >= 20 and "\\overline{OA} = -" in CORPS and "\\overline{A'B'} = -" in CORPS and "\\overline{OA'} = -" not in CORPS
   and "\\overline{AB} = -" not in CORPS, "mesures algébriques : signes")
ok("relation de conjugaison" not in CORPS.lower() and not re.search(r"\bvergence\b", CORPS, re.I) and "\\dfrac{1}{" not in CORPS,
   "programme de Seconde : ni relation de conjugaison ni vergence")


# ---------------------------------------------------------------- 3. Schémas
VERT_ = FIG.VERT
NBX = r"(-?\d+(?:\.\d+)?)"
OPT = r"(?:[^\[\]]|\[[^\]]*\])*"       # options, avec les crochets des flèches (Stealth[...])
PT = rf"\({NBX},{NBX}\)"


def proche(a, b, tol=0.003):
    return abs(float(a) - float(b)) <= tol


def segments(c_):
    return [(o, float(a), float(b), float(c), float(d)) for o, a, b, c, d in re.findall(rf"\\draw\[({OPT})\] {PT} -- {PT};", c_)]


def rectangles(c_):
    return [(o, float(a), float(b), float(c), float(d)) for o, a, b, c, d in re.findall(rf"\\(?:draw|fill)\[({OPT})\] {PT} rectangle {PT};", c_)]


def cercles(c_):
    return [(o, float(x), float(y), float(r)) for o, x, y, r in re.findall(rf"\\(?:draw|fill)\[({OPT})\] {PT} circle \({NBX}\);", c_)]


def ellipses(c_):
    return [(o, float(x), float(y), float(a), float(b)) for o, x, y, a, b in re.findall(rf"\\(?:draw|fill)\[({OPT})\] {PT} ellipse \({NBX} and {NBX}\);", c_)]


def noeuds(c_):
    return [(o, float(x), float(y), t) for o, x, y, t in re.findall(rf"\\node\[([^\]]*)\] at {PT} \{{(.*)\}};$", c_, re.M)]


def noeud(c_, texte, rang=0):
    res = [n_ for n_ in noeuds(c_) if n_[3] == texte]
    ok(len(res) > rang, f"texte « {texte} » : {len(res)} fois")
    return res[rang] if len(res) > rang else ("", 0.0, 0.0, "")


def ancre(o):
    m1, m2 = re.search(r"anchor=([^,\]]+)", o), re.search(r"text=([^,\]]+)", o)
    return (m1.group(1) if m1 else "", m2.group(1) if m2 else "")


def pres(n_, p_, d_):
    return math.hypot(n_[1] - p_[0], n_[2] - p_[1]) < d_


def aligne(p, q, r, tol=0.006):
    """r est sur la droite (pq)."""
    return abs((q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])) <= tol * max(1.0, math.hypot(q[0] - p[0], q[1] - p[1]))


LENT = "otNavy, line width=1.4pt, {Stealth[length=2.2mm, width=2.6mm]}-{Stealth[length=2.2mm, width=2.6mm]}"


def lentilles(c_):
    """Symboles de lentille convergente : (x, y bas, y haut)."""
    return [(x1, y1, y2) for o, x1, y1, x2, y2 in segments(c_) if o == LENT and proche(x1, x2)]


def rayons(c_, coul):
    """Rayons lumineux de couleur coul : segments sans la demi-flèche."""
    return [(x1, y1, x2, y2) for o, x1, y1, x2, y2 in segments(c_) if o.startswith(coul + ", line width=") and "Stealth" not in o]


def fleches(c_, coul):
    return [(x1, y1, x2, y2) for o, x1, y1, x2, y2 in segments(c_) if o.startswith(coul + ", line width=") and "Stealth" in o]


def fleches_au_milieu(c_, coul, quoi, sans=0):
    """Chaque rayon porte sa flèche en son milieu, dans le sens de propagation (sauf « sans » prolongements sans flèche)."""
    ok(len(fleches(c_, coul)) == len(rayons(c_, coul)) - sans, f"{quoi} : une flèche par rayon {coul}")
    for x1, y1, x2, y2 in fleches(c_, coul):
        ok(any(proche(x1, r[0]) and proche(y1, r[1]) and proche(x2, (r[0] + r[2]) / 2) and proche(y2, (r[1] + r[3]) / 2) for r in rayons(c_, coul)),
           f"{quoi} : flèche du rayon {coul} au milieu du rayon, dans le sens de propagation")


def marques(c_, coul="otNavy"):
    """Points de l'axe marqués d'un petit trait vertical : leurs abscisses."""
    return sorted(x1 for o, x1, y1, x2, y2 in segments(c_) if o == f"{coul}, line width=0.9pt" and proche(x1, x2) and proche(y2 - y1, 0.18))


def cotes(c_):
    return [(o.split(",")[0], x1, y1, x2, y2) for o, x1, y1, x2, y2 in segments(c_)
            if o.endswith("line width=0.6pt, {Stealth[length=1.6mm, width=1.4mm]}-{Stealth[length=1.6mm, width=1.4mm]}")]


def cote_de(c_, a, b, texte, quoi):
    """Une cote de a à b (dans un sens ou dans l'autre) et son texte posé contre son milieu."""
    tr = [k_ for k_ in cotes(c_) if (proche(k_[1], a[0]) and proche(k_[2], a[1]) and proche(k_[3], b[0]) and proche(k_[4], b[1]))
          or (proche(k_[1], b[0]) and proche(k_[2], b[1]) and proche(k_[3], a[0]) and proche(k_[4], a[1]))]
    m_ = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    n_ = [n for n in noeuds(c_) if n[3] == texte and pres(n, m_, 0.25)]
    ok(len(tr) == 1 and len(n_) == 1 and ancre(n_[0][0])[1] == tr[0][0], f"{quoi} : cote « {texte} » de {a} à {b}")


def echelle_de(c_, longueur, texte, quoi):
    seg = [s for s in segments(c_) if s[0] == "otInk, line width=0.9pt" and proche(s[2], s[4]) and proche(s[3] - s[1], longueur)]
    n_ = [n for n in noeuds(c_) if n[3] == texte]
    ok(len(seg) == 1 and len(n_) == 1 and proche(n_[0][1], (seg[0][1] + seg[0][3]) / 2) and ancre(n_[0][0])[0] == "north" and proche(n_[0][2], seg[0][2] - 0.1),
       f"{quoi} : échelle de {longueur} cm notée « {texte} »")


def lentille_en(c_, x, quoi, y=0.0, h_min=0.0):
    le = [l_ for l_ in lentilles(c_) if proche(l_[0], x) and proche((l_[1] + l_[2]) / 2, y)]
    ok(len(le) == 1 and (le[0][2] - le[0][1]) / 2 >= h_min - 0.003, f"{quoi} : lentille en x = {x}, symétrique par rapport à l’axe, assez haute")


def axe_en(c_, quoi, y=0.0, x_min=None, x_max=None):
    ax = [s for s in segments(c_) if s[0] == "otInk!70, line width=0.7pt" and proche(s[2], y) and proche(s[4], y)]
    ok(len(ax) == 1 and (x_min is None or ax[0][1] <= x_min + 0.003) and (x_max is None or ax[0][3] >= x_max - 0.003), f"{quoi} : axe optique")


TEXTES = {
    'lampe-au-centre-du-phare': ['$O$', '$30$ cm', 'lampe', 'lentille de Fresnel', 'vers la mer'],
    'foyers-de-la-lentille-du-phare': ['$O$', '$30$ cm', 'lampe', '$F$', "$F'$", '$0{,}92$ m', '$0{,}92$ m', "$FF' = 1{,}84$ m"],
    'faisceau-parallele-la-nuit': ['$O$', '$30$ cm', 'lampe', '$F$', 'faisceau parallèle'],
    'soleil-concentre-sur-la-lampe': ['$O$', '$30$ cm', 'lampe', 'rayons du Soleil', '$0{,}92$ m'],
    'lentilles-du-premier-et-du-sixieme-ordre': ["$F'$", "premier ordre : $f' = 920$ mm", "$F'$", "sixième ordre : $f' = 150$ mm", '$30$ cm'],
    'flamme-devant-la-lentille': ['$O$', '$F$', "$F'$", '$A$', '$B$', 'un carreau représente $2{,}5$ cm', 'flamme'],
    'construction-de-l-image-de-la-flamme': ['$O$', '$F$', "$F'$", '$A$', '$B$', "$A'$", "$B'$", 'par $O$ : non dévié',
                                             "parallèle à l’axe, puis par $F'$", 'par $F$, puis parallèle à l’axe'],
    'lecture-de-l-image-sur-le-quadrillage': ['$O$', '$F$', "$F'$", '$A$', '$B$', "$B'$", "$15$ carreaux, soit $\\overline{OA'} = 37{,}5$ cm",
                                              'hauteur de l’image : $3$ carreaux, soit $7{,}5$ cm'],
    'flamme-renversee-sur-le-mur': ['$O$', '$F$', "$F'$", '$A$', '$B$', 'mur', 'image réelle, renversée, agrandie',
                                    'mur à $37{,}5$ cm de la lentille'],
    'triangles-semblables-et-grandissement': ['$O$', '$A$', '$B$', "$A'$", "$B'$", '$\\overline{OA} = -25$ cm', "$\\overline{OA'} = 37{,}5$ cm",
                                              '$\\overline{AB} = 5{,}0$ cm', "$\\overline{A'B'} = -7{,}5$ cm"],
    'coupe-de-l-oeil': ['cornée', 'iris', 'cristallin', 'rétine', 'nerf optique', 'lumière'],
    'modele-de-l-oeil-reduit': ['diaphragme : l’iris', 'lentille : cornée et cristallin', 'écran : la rétine', "$F' = A'$", '$17$ mm'],
    'image-de-l-eolienne-sur-la-retine': ['$AB = 200$ m', '$OA = 10$ km', '$17$ mm', "$A'B' = 0{,}34$ mm", '$O$', 'schéma sans échelle'],
    'image-de-la-coccinelle-sur-la-retine': ['$AB = 8{,}0$ mm', '$OA = 20$ cm', '$17$ mm', "$A'B' = 0{,}68$ mm", '$O$', 'schéma sans échelle'],
    'foyer-de-l-oeil-qui-accommode': ["$F'$", 'rétine', 'cristallin bombé', 'parallèle à l’axe', '$8{,}0$ mm', "$f' \\approx 15{,}7$ mm", '$17$ mm'],
    'grande-lunette-et-la-lune': ['la Lune, très loin', 'objectif', 'tube de la lunette', 'schéma sans échelle'],
    'plaque-au-foyer-de-l-objectif': ['plaque', "$F'$", "$f' = 16{,}23$ m", 'lumière de la Lune', 'schéma sans échelle'],
    'image-de-la-lune-sur-la-plaque': ['$AB = 3\\,474$ km', '$384\\,400$ km', '$16{,}23$ m', "$A'B' \\approx 14{,}7$ cm", '$O$',
                                       'schéma sans échelle'],
    'meme-angle-pour-l-oeil-et-la-lunette': ['œil : $17$ mm', '$0{,}15$ mm', 'lunette : $16{,}23$ m', '$14{,}7$ cm', 'du haut de la Lune', '$O$',
                                             '$\\dfrac{16\\,230}{17} \\approx 955$ fois plus grande', 'schéma sans échelle'],
    'lune-renversee-sur-la-plaque': ['N', 'S', 'S', 'N', 'plaque', '$O$', 'schéma sans échelle'],
    'carte-exercices-lentilles': ['Lentille convergente', 'Exercices corrigés · Seconde', 'La lentille du phare', 'La flamme de l’escape game',
                                  'L’œil qui accommode', 'Type bac : la Lune à la grande lunette'],
}
ok(list(TEXTES) == noms_fig, "figures : liste ou ordre ≠ TEXTES")
for nom, attendus in TEXTES.items():
    ok(textes(code.get(nom, "")) == attendus, f"{nom} : textes du schéma ≠ attendus ({textes(code.get(nom, ''))[:4]}…)")
T_ = TEXTES
ok([f"${fr(F1M)}$ m", f"${fr(F1M)}$ m", f"$FF' = {fr(FF1)}$ m"] == [t for t in T_["foyers-de-la-lentille-du-phare"] if t.endswith(" m")]
   and f"${fr(F1M)}$ m" in T_["soleil-concentre-sur-la-lampe"]
   and f"premier ordre : $f' = {fr(f1)}$ mm" in T_["lentilles-du-premier-et-du-sixieme-ordre"]
   and f"sixième ordre : $f' = {fr(f6)}$ mm" in T_["lentilles-du-premier-et-du-sixieme-ordre"]
   and all(T_[n].count("$30$ cm") == 1 for n in noms_fig[:5])
   and f"un carreau représente ${fr(car2, 1)}$ cm" in T_["flamme-devant-la-lentille"]
   and f"${fr(COA2)}$ carreaux, soit $\\overline{{OA'}} = {fr(OA2, 1)}$ cm" in T_["lecture-de-l-image-sur-le-quadrillage"]
   and f"hauteur de l’image : ${fr(CA2B2)}$ carreaux, soit ${fr(-A2B2, 1)}$ cm" in T_["lecture-de-l-image-sur-le-quadrillage"]
   and f"mur à ${fr(OA2, 1)}$ cm de la lentille" in T_["flamme-renversee-sur-le-mur"]
   and [f"$\\overline{{OA}} = -{fr(oa2)}$ cm", f"$\\overline{{OA'}} = {fr(OA2, 1)}$ cm", f"$\\overline{{AB}} = {fr(ab2, 1)}$ cm",
        f"$\\overline{{A'B'}} = -{fr(-A2B2, 1)}$ cm"] == [t for t in T_["triangles-semblables-et-grandissement"] if t.startswith("$\\overline")]
   and f"${fr(ret3)}$ mm" in T_["modele-de-l-oeil-reduit"]
   and [f"$AB = {fr(eol3)}$ m", f"$OA = {fr(deol3)}$ km", f"${fr(ret3)}$ mm", f"$A'B' = {fr(IMG_E)}$ mm"] == T_["image-de-l-eolienne-sur-la-retine"][:4]
   and [f"$AB = {fr(coc3, 1)}$ mm", f"$OA = {fr(dcoc3)}$ cm", f"${fr(ret3)}$ mm", f"$A'B' = {fr(IMG_C)}$ mm"] == T_["image-de-la-coccinelle-sur-la-retine"][:4]
   and f"${fr(coc3, 1)}$ mm" in T_["foyer-de-l-oeil-qui-accommode"] and f"$f' \\approx {fr(FA, 1)}$ mm" in T_["foyer-de-l-oeil-qui-accommode"]
   and f"${fr(ret3)}$ mm" in T_["foyer-de-l-oeil-qui-accommode"]
   and f"$f' = {fr(f4, 2)}$ m" in T_["plaque-au-foyer-de-l-objectif"]
   and [f"$AB = {fr(lune4)}$ km", f"${fr(dist4)}$ km", f"${fr(f4, 2)}$ m", f"$A'B' \\approx {fr(I4cm, 1)}$ cm"] == T_["image-de-la-lune-sur-la-plaque"][:4]
   and [f"œil : ${fr(oeil4)}$ mm", f"${fr(arr(OE4, 2), 2)}$ mm", f"lunette : ${fr(f4, 2)}$ m", f"${fr(I4cm, 1)}$ cm"] == T_["meme-angle-pour-l-oeil-et-la-lunette"][:4]
   and f"$\\dfrac{{{fr(f4 * 1000)}}}{{{fr(oeil4)}}} \\approx {fr(arr(RAP4, 0))}$ fois plus grande" in T_["meme-angle-pour-l-oeil-et-la-lunette"],
   "textes attendus ≠ valeurs recalculées")
# les images des énoncés ne donnent pas les réponses (ni la couleur verte des réponses)
REPONSES = {
    "lampe-au-centre-du-phare": ["$F$", "$F'$", fr(F1M), fr(FF1), fr(R1, 1), "faisceau", "parallèle"],
    "flamme-devant-la-lentille": ["$A'$", "$B'$", fr(OA2, 1), fr(-A2B2, 1), fr(COA2), fr(-G2, 1), "image", "réelle"],
    "coupe-de-l-oeil": ["diaphragme", "lentille", "écran", fr(ret3), fr(IMG_E), fr(IMG_C), "F'"],
    "grande-lunette-et-la-lune": [fr(f4, 2), fr(I4cm, 1), "plaque", "F'", "foyer"],
}
for nom, interdits in REPONSES.items():
    t_ = " ".join(textes(code.get(nom, "")))
    for x_ in interdits:
        ok(x_ not in t_, f"{nom} : l’image de l’énoncé donne « {x_} »")
    ok("otGreen" not in code.get(nom, ""), f"{nom} : pas de vert dans l’énoncé")

# --- Exercice 1 : à l'échelle, 1 cm de dessin pour 30 cm ; distance focale dessinée
K1 = F(1, 30)
FX = float(F(f1, 10) * K1)                  # 920 mm = 92 cm → 3,067 cm de dessin
ok(proche(FIG.FX1, FX, 1e-9) and FIG.EX1_CM_PAR_CM == K1, "Ex1 : distance focale dessinée = 92 cm × 1/30")
for nom in noms_fig[:4]:
    c_ = code.get(nom, "")
    lentille_en(c_, 0, nom, h_min=1.3)
    axe_en(c_, nom, x_min=-FX, x_max=FX)
    echelle_de(c_, 1.0, "$30$ cm", nom)
    lp = [c for c in cercles(c_) if c[0] == "cLampe" and proche(c[1], -FX) and proche(c[2], 0) and proche(c[3], 0.13)]
    ok(len(lp) == 1 and len([c for c in cercles(c_) if c[0] == "cLampe"]) == 1, f"{nom} : lampe sur l’axe, à {fr(F1M)} m de la lentille (en F)")
    ok(noeud(c_, "lampe")[1] < -FX and noeud(c_, "lampe")[2] > 0, f"{nom} : « lampe » écrit au-dessus, à gauche de la lampe")
c1_ = code.get("lampe-au-centre-du-phare", "")
ok(marques(c1_) == [] and rayons(c1_, "cLampe") == [] and noeud(c1_, "vers la mer")[1] > 0, "énoncé 1 : ni foyers ni rayons ; la mer à droite")
c2_ = code.get("foyers-de-la-lentille-du-phare", "")
ok(len(marques(c2_)) == 2 and proche(marques(c2_)[0], -FX) and proche(marques(c2_)[1], FX), "Ex1 Q1 : foyers F et F′ à la distance focale, de part et d’autre de O")
ok(pres(noeud(c2_, "$F$"), (-FX, 0), 0.35) and pres(noeud(c2_, "$F'$"), (FX, 0), 0.35) and pres(noeud(c2_, "$O$"), (0, 0), 0.3), "Ex1 Q1 : noms des foyers et du centre contre leur point")
cote_de(c2_, (-FX, 0.75), (0, 0.75), f"${fr(F1M)}$ m", "Ex1 Q1")
cote_de(c2_, (0, 0.75), (FX, 0.75), f"${fr(F1M)}$ m", "Ex1 Q1")
kff = [k_ for k_ in cotes(c2_) if proche(k_[1], -FX) and proche(k_[3], FX) and proche(k_[2], k_[4])]
ok(len(kff) == 1 and kff[0][0] == VERT_ and pres(noeud(c2_, f"$FF' = {fr(FF1)}$ m"), (0, kff[0][2]), 1.9), "Ex1 Q1 : cote FF′ de F à F′, en vert")
c3_ = code.get("faisceau-parallele-la-nuit", "")
r3_ = rayons(c3_, "cLampe")
dep = [r for r in r3_ if proche(r[0], -FX) and proche(r[1], 0)]
ok(len(dep) == 5 and all(proche(r[2], 0) for r in dep), "Ex1 Q2 : cinq rayons partent de la lampe et vont jusqu’à la lentille")
for r in dep:
    sui = [s for s in r3_ if proche(s[0], 0) and proche(s[1], r[3])]
    ok(len(sui) == 1 and proche(sui[0][3], r[3]) and sui[0][2] > 1, f"Ex1 Q2 : le rayon qui frappe la lentille à {r[3]:.2f} ressort parallèle à l’axe")
ok(len(r3_) == 10 and pres(noeud(c3_, "$F$"), (-FX, 0), 0.35) and len(marques(c3_)) == 1 and proche(marques(c3_)[0], -FX), "Ex1 Q2 : lampe au foyer objet F")
fleches_au_milieu(c3_, "cLampe", "Ex1 Q2")
c4_ = code.get("soleil-concentre-sur-la-lampe", "")
r4_ = rayons(c4_, "cSoleil")
arr4 = [r for r in r4_ if proche(r[2], 0) and proche(r[1], r[3]) and r[0] > 1]
ok(len(arr4) == 5, "Ex1 Q3 : cinq rayons du Soleil arrivent de la mer, parallèles à l’axe")
for r in arr4:
    sui = [s for s in r4_ if proche(s[0], 0) and proche(s[1], r[1])]
    ok(len(sui) == 1 and proche(sui[0][2], -FX) and proche(sui[0][3], 0), f"Ex1 Q3 : le rayon à {r[1]:.2f} converge sur la lampe")
ok(len(r4_) == 10, "Ex1 Q3 : dix segments de rayons")
fleches_au_milieu(c4_, "cSoleil", "Ex1 Q3")
cote_de(c4_, (-FX, -FIG.H1 - 0.3), (0, -FIG.H1 - 0.3), f"${fr(F1M)}$ m", "Ex1 Q3")
c5_ = code.get("lentilles-du-premier-et-du-sixieme-ordre", "")
echelle_de(c5_, 1.0, "$30$ cm", "Ex1 Q4")
for y0, fmm, nom_ in ((1.25, f1, "premier ordre"), (-1.25, f6, "sixième ordre")):
    fx_ = float(F(fmm, 10) * K1)
    lentille_en(c5_, 0, f"Ex1 Q4 ({nom_})", y=y0, h_min=0.6)
    axe_en(c5_, f"Ex1 Q4 ({nom_})", y=y0, x_max=fx_)
    par = [r for r in rayons(c5_, "cLampe") if proche(r[2], 0) and proche(r[1], r[3]) and abs(r[1] - y0) > 0.3 and abs(r[1] - y0) < 0.6]
    ok(len(par) == 2 and all(any(proche(s[0], 0) and proche(s[1], r[1]) and proche(s[2], fx_) and proche(s[3], y0) for s in rayons(c5_, "cLampe")) for r in par),
       f"Ex1 Q4 : rayons parallèles convergeant au foyer, à {fmm} mm à l’échelle ({nom_})")
    mk = [x1 for o, x1, y1, x2, y2 in segments(c5_) if o == "otNavy, line width=0.9pt" and proche(x1, x2) and proche((y1 + y2) / 2, y0)]
    ok(len(mk) == 1 and proche(mk[0], fx_), f"Ex1 Q4 : F′ marqué à {fmm} mm ({nom_})")
    nf = [n_ for n_ in noeuds(c5_) if n_[3] == "$F'$" and pres(n_, (fx_, y0), 0.35)]
    ok(len(nf) == 1, f"Ex1 Q4 : « F′ » contre son point ({nom_})")
    ok(pres(noeud(c5_, f"{nom_} : $f' = {fr(fmm)}$ mm"), (-1.35, y0 + 0.95), 0.01), f"Ex1 Q4 : nom de la lentille au-dessus de sa ligne ({nom_})")
fleches_au_milieu(c5_, "cLampe", "Ex1 Q4")

# --- Exercice 2 : quadrillage (un carreau pour 2,5 cm), construction
mq = re.findall(rf"\\draw\[otMuted!40, line width=0.3pt, step={NBX}\] {PT} grid {PT};", code.get("flamme-devant-la-lentille", ""))
C2 = float(mq[0][0]) if mq else 1.0
ok(proche(C2, FIG.C2), "Ex2 : côté du carreau dessiné")
A_, B_ = (-float(COA) * C2, 0.0), (-float(COA) * C2, float(CAB) * C2)
A2_, B2_ = (float(COA2) * C2, 0.0), (float(COA2) * C2, -float(CA2B2) * C2)
Fo, Fi = (-float(CF) * C2, 0.0), (float(CF) * C2, 0.0)
for nom in noms_fig[5:10]:
    c_ = code.get(nom, "")
    g_ = re.findall(rf"\\draw\[otMuted!40, line width=0.3pt, step={NBX}\] {PT} grid {PT};", c_)
    ok(len(g_) == 1 and all(abs(float(v) / C2 - round(float(v) / C2)) < 0.01 for v in g_[0]) and proche(g_[0][0], C2), f"{nom} : quadrillage aux nœuds")
    ok(len(g_) == 1 and float(g_[0][1]) <= A_[0] + 0.003 and float(g_[0][3]) >= A2_[0] + C2 - 0.003 and float(g_[0][2]) <= B2_[1] - C2 + 0.003
       and float(g_[0][4]) >= B_[1] + C2 - 0.003,
       f"{nom} : le quadrillage contient l’objet et l’image")
    lentille_en(c_, 0, nom, h_min=float(CA2B2) * C2 + 0.05)
    ob = [s for s in segments(c_) if s[0].startswith("cFlamme, line width=1.7pt") and proche(s[1], A_[0]) and proche(s[2], 0) and proche(s[3], B_[0]) and proche(s[4], B_[1])]
    ok(len(ob) >= 1, f"{nom} : flamme AB à {fr(oa2)} cm devant la lentille, haute de {fr(ab2, 1)} cm")
    ok(pres(noeud(c_, "$A$"), A_, 0.3) and pres(noeud(c_, "$B$"), B_, 0.3) and pres(noeud(c_, "$O$"), (0, 0), 0.3), f"{nom} : A, B et O nommés contre leur point")
    if nom != "triangles-semblables-et-grandissement":
        ok(len(marques(c_)) == 2 and proche(marques(c_)[0], Fo[0]) and proche(marques(c_)[1], Fi[0]), f"{nom} : foyers à {fr(CF)} carreaux de O")
        ok(pres(noeud(c_, "$F$"), Fo, 0.3) and pres(noeud(c_, "$F'$"), Fi, 0.3), f"{nom} : F et F′ nommés contre leur point")
    if nom != "flamme-devant-la-lentille":
        im = [s for s in segments(c_) if s[0].startswith("cFlamme, line width=1.7pt") and proche(s[1], A2_[0]) and proche(s[2], 0) and proche(s[3], B2_[0])
              and proche(s[4], B2_[1])]
        ok(len(im) == 1, f"{nom} : image A′B′ à {fr(OA2, 1)} cm de la lentille, {fr(-A2B2, 1)} cm sous l’axe, flèche vers le bas")
        if nom != "flamme-renversee-sur-le-mur":
            ok(pres(noeud(c_, "$B'$"), B2_, 0.3), f"{nom} : « B′ » contre l’image")
        po = rayons(c_, "cParO")
        ok(len(po) == 1 and proche(po[0][0], B_[0]) and proche(po[0][1], B_[1]) and proche(po[0][2], B2_[0]) and proche(po[0][3], B2_[1]) and aligne(B_, B2_, (0, 0)),
           f"{nom} : le rayon issu de B passe par O sans être dévié et arrive en B′")
        fleches_au_milieu(c_, "cParO", nom)
c6_ = code.get("flamme-devant-la-lentille", "")
ok(all(rayons(c6_, c) == [] for c in ("cParO", "cPara", "cParF")) and len([s for s in segments(c6_) if s[0].startswith("cFlamme")]) == 1,
   "énoncé 2 : ni rayons ni image")
for nom in ("construction-de-l-image-de-la-flamme", "lecture-de-l-image-sur-le-quadrillage", "flamme-renversee-sur-le-mur"):
    c_ = code.get(nom, "")
    pa = rayons(c_, "cPara")
    ok(len(pa) == 2 and any(proche(r[0], B_[0]) and proche(r[1], B_[1]) and proche(r[2], 0) and proche(r[3], B_[1]) for r in pa)
       and any(proche(r[0], 0) and proche(r[1], B_[1]) and proche(r[2], B2_[0]) and proche(r[3], B2_[1]) for r in pa) and aligne((0, B_[1]), B2_, Fi),
       f"{nom} : le rayon parallèle à l’axe ressort en passant par F′ et arrive en B′")
    pf = rayons(c_, "cParF")
    yP = B2_[1]
    ok(len(pf) == 2 and any(proche(r[0], B_[0]) and proche(r[1], B_[1]) and proche(r[2], 0) and proche(r[3], yP) for r in pf)
       and any(proche(r[0], 0) and proche(r[1], yP) and proche(r[2], B2_[0]) and proche(r[3], B2_[1]) for r in pf) and aligne(B_, (0, yP), Fo),
       f"{nom} : le rayon qui passe par F ressort parallèle à l’axe et arrive en B′")
    for coul in ("cPara", "cParF"):
        fleches_au_milieu(c_, coul, nom)
c7_ = code.get("construction-de-l-image-de-la-flamme", "")
ok(pres(noeud(c7_, "$A'$"), A2_, 0.35), "Ex2 Q1 : « A′ » contre son point")
c8_ = code.get("lecture-de-l-image-sur-le-quadrillage", "")
kt = [k_ for k_ in cotes(c8_) if proche(k_[1], 0) and proche(k_[3], A2_[0]) and proche(k_[2], k_[4])]
ok(len(kt) == 1 and kt[0][0] == VERT_ and kt[0][2] > float(FIG.Y2) * C2, "Ex2 Q2 : cote de O à A′, au-dessus du quadrillage")
ok(len(kt) == 1 and pres(noeud(c8_, f"${fr(COA2)}$ carreaux, soit $\\overline{{OA'}} = {fr(OA2, 1)}$ cm"), (A2_[0] / 2, kt[0][2]), 0.25), "Ex2 Q2 : texte de la cote OA′")
kv = [s for s in segments(c8_) if s[0].startswith(VERT_ + ", line width=0.6pt, {Stealth") and proche(s[1], s[3]) and proche(s[2], 0) and proche(s[4], B2_[1])]
ok(len(kv) == 1 and A2_[0] < kv[0][1] <= float(FIG.X2MAX) * C2, "Ex2 Q2 : flèche de la hauteur de l’image, de l’axe à B′")
pt = [s for s in segments(c8_) if "dash pattern" in s[0] and proche(s[1], A2_[0]) and proche(s[3], A2_[0])]
ok(len(pt) == 1, "Ex2 Q2 : pointillé de A′ à la cote")
c9_ = code.get("flamme-renversee-sur-le-mur", "")
mu = [s for s in segments(c9_) if s[0] == "otInk!70, line width=0.8pt" and proche(s[1], A2_[0]) and proche(s[3], A2_[0])]
ok(len(mu) == 1 and len([r for r in rectangles(c9_) if r[0] == "cMur" and proche(r[1], A2_[0])]) == 1, f"Ex2 Q3 : mur à {fr(OA2, 1)} cm de la lentille")
c10_ = code.get("triangles-semblables-et-grandissement", "")
ok(marques(c10_) == [] and rayons(c10_, "cPara") == [] and rayons(c10_, "cParF") == [], "Ex2 Q4 : seulement le rayon par O")
cote_de(c10_, (A_[0], float(FIG.Y2) * C2 + 0.25), (0, float(FIG.Y2) * C2 + 0.25), f"$\\overline{{OA}} = -{fr(oa2)}$ cm", "Ex2 Q4")
cote_de(c10_, (0, float(FIG.Y2) * C2 + 0.25), (A2_[0], float(FIG.Y2) * C2 + 0.25), f"$\\overline{{OA'}} = {fr(OA2, 1)}$ cm", "Ex2 Q4")
tri = re.findall(rf"\\fill\[({OPT})\] {PT} -- {PT} -- {PT} -- cycle;", c10_)
tris_ = sorted(sorted((round(float(t[i]), 2) + 0.0, round(float(t[i + 1]), 2) + 0.0) for i in (1, 3, 5)) for t in tri)
att_ = sorted(sorted((round(x, 2) + 0.0, round(y, 2) + 0.0) for x, y in pts) for pts in ((A_, B_, (0, 0)), ((0, 0), A2_, B2_)))
ok(tris_ == att_, "Ex2 Q4 : triangles OAB et OA′B′ coloriés")

# --- Exercice 3 : l'œil réduit
c11_ = code.get("coupe-de-l-oeil", "")
S3 = FIG.S3
ok(len([c for c in cercles(c11_) if proche(c[3], 12 * S3) and proche(c[1], 12 * S3)]) == 1, f"Ex3 : globe oculaire de {fr(glo3)} mm à l’échelle de la coupe")
ok(2 * 12 == glo3, "Ex3 : la coupe a la longueur de l’œil donnée")
ir = [s for s in segments(c11_) if s[0].startswith("cIris")]
cr = [e for e in ellipses(c11_) if e[0].endswith("fill=cCristallin")]
ok(len(ir) == 2 and len(cr) == 1 and all(s[1] < cr[0][1] for s in ir) and min(abs(s[2]) for s in ir) > 0, "Ex3 : iris devant le cristallin, pupille ouverte au centre")
c12_ = code.get("modele-de-l-oeil-reduit", "")
M3 = FIG.M3
re12 = [s for s in segments(c12_) if s[0].startswith("cRetine") and proche(s[1], s[3])]
ok(len(re12) == 1 and proche(re12[0][1], float(ret3) * M3), f"Ex3 Q1 : rétine à {fr(ret3)} mm de la lentille, à l’échelle")
lentille_en(c12_, 0, "Ex3 Q1")
r12 = rayons(c12_, "cVue")
ar12 = [r for r in r12 if proche(r[2], 0) and proche(r[1], r[3])]
ok(len(ar12) == 3 and all(any(proche(s[0], 0) and proche(s[1], r[1]) and proche(s[2], float(ret3) * M3) and proche(s[3], 0) for s in r12) for r in ar12),
   "Ex3 Q1 : les rayons parallèles convergent en F′, sur la rétine")
ir12 = [s for s in segments(c12_) if s[0].startswith("cIris")]
ok(len(ir12) == 2 and all(s[1] < 0 for s in ir12) and all(abs(r[1]) < min(min(abs(s[2]), abs(s[4])) for s in ir12) for r in ar12),
   "Ex3 Q1 : diaphragme devant la lentille ; les rayons passent par son ouverture")
cote_de(c12_, (0, -4.4 * M3), (float(ret3) * M3, -4.4 * M3), f"${fr(ret3)}$ mm", "Ex3 Q1")
for nom, haut_ in (("image-de-l-eolienne-sur-la-retine", 2.0), ("image-de-la-coccinelle-sur-la-retine", 1.4)):
    c_ = code.get(nom, "")
    lentille_en(c_, 0, nom)
    rv = rayons(c_, "cVue")
    ok(len(rv) == 1, f"{nom} : un rayon")
    if rv:
        x0_, y0_, xr_, yr_ = rv[0]
        ok(proche(y0_, haut_) and aligne((x0_, y0_), (xr_, yr_), (0, 0)) and x0_ < 0 < xr_ and yr_ < 0, f"{nom} : le rayon issu de B passe par O sans être dévié")
        rt = [s for s in segments(c_) if s[0].startswith("cRetine") and proche(s[1], xr_) and proche(s[3], xr_) and min(s[2], s[4]) < yr_ < max(s[2], s[4])]
        im = [s for s in segments(c_) if s[0].startswith(VERT_) and proche(s[1], xr_) and proche(s[2], 0) and proche(s[4], yr_)]
        ok(len(rt) == 1 and len(im) == 1, f"{nom} : l’image A′B′, en vert, va de l’axe au point d’arrivée du rayon, sur la rétine")
        cote_de(c_, (0, 0.45), (xr_, 0.45), f"${fr(ret3)}$ mm", nom)
        ok(pres(noeud(c_, "$O$"), (0, 0), 0.3), f"{nom} : « O » contre le centre optique")
        ok("schéma sans échelle" in textes(c_), f"{nom} : schéma sans échelle")
        ob_ = [s for s in segments(c_) if proche(s[1], x0_) and proche(s[3], x0_) and proche(min(s[2], s[4]), 0)]
        ok(len(ob_) >= 1, f"{nom} : l’objet est posé sur l’axe, sous B")
ce_ = code.get("image-de-l-eolienne-sur-la-retine", "")
pal = [s for s in segments(ce_) if s[0] == "otInk!80, line width=1.3pt"]
ok(len(pal) == 3 and any(proche(s[4], 2.0) and proche(s[3], s[1]) for s in pal), "Ex3 Q2 : une pale dressée à la verticale, son bout en B")
cc_ = code.get("image-de-la-coccinelle-sur-la-retine", "")
tete = [e for e in ellipses(cc_) if e[0].endswith("fill=otInk")]
ok(len(tete) == 1 and proche(tete[0][2] + tete[0][4], 1.4), "Ex3 Q3 : la tête de la coccinelle, en haut, donne B")
c15_ = code.get("foyer-de-l-oeil-qui-accommode", "")
re15 = [s for s in segments(c15_) if s[0].startswith("cRetine") and proche(s[1], s[3])]
m15 = re15[0][1] / float(ret3) if re15 else 1.0
ok(len(re15) == 1 and proche(m15, 0.28, 1e-4), "Ex3 Q4 : rétine à 17 mm, à l’échelle (0,28 cm par mm)")
r15 = rayons(c15_, "cVue")
I15, B15, F15 = (0, float(coc3) * m15), (float(ret3) * m15, -float(IMG_C) * m15), (float(FAC) * m15, 0)
ok(len(r15) == 2 and any(proche(r[2], 0) and proche(r[1], I15[1]) and proche(r[3], I15[1]) for r in r15)
   and any(proche(r[0], 0) and proche(r[1], I15[1]) and proche(r[2], B15[0]) and proche(r[3], B15[1]) for r in r15) and aligne(I15, B15, F15),
   "Ex3 Q4 : le rayon parallèle à l’axe, à la hauteur de la coccinelle, passe par F′ et arrive en B′, 0,68 mm sous l’axe")
ok(len(marques(c15_)) == 1 and proche(marques(c15_)[0], F15[0]) and pres(noeud(c15_, "$F'$"), F15, 0.35), "Ex3 Q4 : F′ marqué à la distance focale calculée")
lentille_en(c15_, 0, "Ex3 Q4", h_min=I15[1])
cote_de(c15_, (-0.35, 0), (-0.35, I15[1]), f"${fr(coc3, 1)}$ mm", "Ex3 Q4")
cote_de(c15_, (0, -5.6 * m15), (F15[0], -5.6 * m15), f"$f' \\approx {fr(FA, 1)}$ mm", "Ex3 Q4")
cote_de(c15_, (0, -7.4 * m15), (B15[0], -7.4 * m15), f"${fr(ret3)}$ mm", "Ex3 Q4")
fleches_au_milieu(c15_, "cVue", "Ex3 Q4")

# --- Exercice 4 : la Lune et la grande lunette (schémas sans échelle)
c16_ = code.get("grande-lunette-et-la-lune", "")
lu16 = [c for c in cercles(c16_) if c[0].startswith("otInk!60, line width=0.7pt, fill=cLune")]
tb16 = [r for r in rectangles(c16_) if r[0].endswith("fill=cTube")]
ok(len(lu16) == 1 and proche(lu16[0][2], 0) and len(tb16) == 1 and proche(tb16[0][2], -tb16[0][4]), "énoncé 4 : Lune et tube sur l’axe")
ok(len(tb16) == 1 and len(lentilles(c16_)) == 1 and proche(lentilles(c16_)[0][0], tb16[0][1]), "énoncé 4 : l’objectif à l’entrée du tube")
ok(rayons(c16_, "cNuit") == [] and "schéma sans échelle" in textes(c16_), "énoncé 4 : pas de rayon ; sans échelle")
c17_ = code.get("plaque-au-foyer-de-l-objectif", "")
r17 = rayons(c17_, "cNuit")
pq = [s for s in segments(c17_) if s[0] == "otInk, line width=2.2pt" and proche(s[1], s[3]) and s[2] < 0 < s[4]]
xf17 = pq[0][1] if pq else 0.0
ar17 = [r for r in r17 if proche(r[2], 0) and proche(r[1], r[3])]
ok(len(pq) == 1 and len(ar17) == 3 and all(any(proche(s[0], 0) and proche(s[1], r[1]) and proche(s[2], xf17) and proche(s[3], 0) for s in r17) for r in ar17),
   "Ex4 Q1 : la lumière de la Lune arrive parallèle à l’axe et converge au foyer image, où est la plaque")
ok(pres(noeud(c17_, "$F'$"), (xf17, 0), 0.35), "Ex4 Q1 : « F′ » sur la plaque")
cote_de(c17_, (0, -1.25), (xf17, -1.25), f"$f' = {fr(f4, 2)}$ m", "Ex4 Q1")
fleches_au_milieu(c17_, "cNuit", "Ex4 Q1")
c18_ = code.get("image-de-la-lune-sur-la-plaque", "")
lu18 = [c for c in cercles(c18_) if "fill=cLune" in c[0]]
r18 = rayons(c18_, "cNuit")
ok(len(lu18) == 1 and proche(lu18[0][2], lu18[0][3]) and len(r18) == 1, "Ex4 Q2 : la Lune posée sur l’axe (A en bas, B en haut) ; un rayon")
if lu18 and r18:
    xa_, ra_ = lu18[0][1], lu18[0][3]
    x0_, y0_, xb_, yb_ = r18[0]
    ok(proche(x0_, xa_) and proche(y0_, 2 * ra_) and aligne((x0_, y0_), (xb_, yb_), (0, 0)) and yb_ < 0, "Ex4 Q2 : le rayon issu du bord supérieur passe par O et arrive sur la plaque")
    im18 = [s for s in segments(c18_) if s[0].startswith(VERT_) and proche(s[1], xb_) and proche(s[2], 0) and proche(s[4], yb_)]
    ok(len(im18) == 1, "Ex4 Q2 : l’image, en vert, de l’axe au point d’arrivée du rayon")
    cote_de(c18_, (xa_, -0.5), (0, -0.5), f"${fr(dist4)}$ km", "Ex4 Q2")
    cote_de(c18_, (0, 0.5), (xb_, 0.5), f"${fr(f4, 2)}$ m", "Ex4 Q2")
    ok(pres(noeud(c18_, f"$AB = {fr(lune4)}$ km"), (xa_, 2 * ra_), 0.3), "Ex4 Q2 : diamètre de la Lune écrit au-dessus d’elle")
c19_ = code.get("meme-angle-pour-l-oeil-et-la-lunette", "")
r19 = rayons(c19_, "cNuit")
ok(len(r19) == 3 and all(aligne((r19[0][0], r19[0][1]), (r19[-1][2], r19[-1][3]), p_) for r in r19 for p_ in ((r[0], r[1]), (r[2], r[3])))
   and any(proche(r[2], 0) and proche(r[3], 0) for r in r19), "Ex4 Q3 : un seul rayon, venu du haut de la Lune, passant par O")
ecr = sorted([s for s in segments(c19_) if s[0].startswith(VERT_) and proche(s[1], s[3]) and proche(s[2], 0)], key=lambda s: s[1])
ok(len(ecr) == 2 and len(r19) == 3 and all(aligne((r19[0][0], r19[0][1]), (r19[-1][2], r19[-1][3]), (s[1], s[4])) for s in ecr) and proche(ecr[1][4] / ecr[0][4], ecr[1][1] / ecr[0][1], 1e-3),
   "Ex4 Q3 : même angle : chaque image s’arrête sur le rayon, proportionnelle à la distance de l’écran")
ok(len(ecr) == 2 and pres(noeud(c19_, f"${fr(arr(OE4, 2), 2)}$ mm"), (ecr[0][1], 0), 0.6) and pres(noeud(c19_, f"${fr(I4cm, 1)}$ cm"), (ecr[1][1], ecr[1][4] / 2), 1.0)
   and pres(noeud(c19_, f"œil : ${fr(oeil4)}$ mm"), (ecr[0][1], 0.32), 0.01) and pres(noeud(c19_, f"lunette : ${fr(f4, 2)}$ m"), (ecr[1][1], 0.32), 0.01),
   "Ex4 Q3 : textes contre leur écran")
fleches_au_milieu(c19_, "cNuit", "Ex4 Q3", sans=1)
c20_ = code.get("lune-renversee-sur-la-plaque", "")
lu20 = [c for c in cercles(c20_) if "fill=cLune" in c[0]]
rn, rs = rayons(c20_, "cNuit"), rayons(c20_, "cSud")
ok(len(lu20) == 1 and proche(lu20[0][2], 0) and len(rn) == 1 and len(rs) == 1, "Ex4 Q4 : Lune centrée sur l’axe ; un rayon par pôle")
if lu20 and rn and rs:
    xa_, r_ = lu20[0][1], lu20[0][3]
    ok(proche(rn[0][0], xa_) and proche(rn[0][1], r_) and aligne(rn[0][:2], rn[0][2:], (0, 0)) and rn[0][3] < 0, "Ex4 Q4 : le rayon du pôle Nord passe par O et arrive en bas")
    ok(proche(rs[0][0], xa_) and proche(rs[0][1], -r_) and aligne(rs[0][:2], rs[0][2:], (0, 0)) and rs[0][3] > 0, "Ex4 Q4 : le rayon du pôle Sud passe par O et arrive en haut")
    nN = [n_ for n_ in noeuds(c20_) if n_[3] == "N"]
    nS = [n_ for n_ in noeuds(c20_) if n_[3] == "S"]
    ok(len(nN) == 2 and len(nS) == 2 and any(pres(n_, (xa_, r_), 0.3) for n_ in nN) and any(pres(n_, (xa_, -r_), 0.3) for n_ in nS)
       and any(pres(n_, rn[0][2:], 0.3) for n_ in nN) and any(pres(n_, rs[0][2:], 0.3) for n_ in nS),
       "Ex4 Q4 : N en haut de la Lune et en bas de la plaque, S en bas de la Lune et en haut de la plaque")
for nom in noms_fig[15:20]:
    ok("schéma sans échelle" in textes(code.get(nom, "")), f"{nom} : schéma sans échelle")
c21 = code.get("carte-exercices-lentilles", "")
r21 = rayons(c21, "cLampe")
ok(len(r21) == 4 and len({(round(r[2], 3), round(r[3], 3)) for r in r21 if proche(r[0], 7.3)}) == 1 and all(proche(r[1], r[3]) for r in r21 if r[0] < 7.3),
   "carte : rayons parallèles convergeant au foyer")
ok([th.strip() if k != "4" else f"Type bac : {th.strip()[0].lower()}{th.strip()[1:]}" for k, th in re.findall(r"^\| (\d) \| ([^|]+) \| [^|]+ \|$", CORPS, re.M)]
   == TEXTES["carte-exercices-lentilles"][2:6], "carte : titres des exercices")
# une couleur par exercice
PROPRES = {1: {"cLampe", "cSoleil"}, 2: {"cFlamme", "cParO", "cPara", "cParF", "cMur"}, 3: {"cOeil", "cRetine", "cVue", "cIris", "cCristallin", "cCocci"},
           4: {"cLune", "cTube", "cNuit", "cSud"}}
for nom, c_ in code.items():
    ex_ = noms_fig.index(nom) // 5 + 1 if nom != "carte-exercices-lentilles" else 1          # cinq figures par exercice, puis la carte
    for coul_ in set(re.findall(r"\b(c[A-Z][A-Za-z]*)\b", c_)):
        ok(coul_ in PROPRES[ex_], f"{nom} : couleur {coul_} d’un autre exercice")
ok(all(re.search(rf"\\definecolor\{{{c}\}}", FIG.PREAMBULE_EXTRA) for p in PROPRES.values() for c in p)
   and len(re.findall(r"\\definecolor", FIG.PREAMBULE_EXTRA)) == sum(len(p) for p in PROPRES.values()), "couleurs définies : toutes utilisées")


# --- descriptions des images (exactes)
ALTS_ATTENDUS = [
    'La lentille de Fresnel du phare, représentée par une lentille mince convergente de centre O, et la lampe placée sur l’axe optique, du côté opposé à la mer, à 920 mm de la lentille ; échelle : 1 cm pour 30 cm',
    'Les foyers de la lentille du phare : F, sur la lampe, et F′, du côté de la mer, chacun à 0,92 m du centre optique O ; la distance FF′ vaut 1,84 m ; échelle : 1 cm pour 30 cm',
    'Cinq rayons partent de la lampe, placée au foyer objet F, traversent la lentille et ressortent tous parallèles à l’axe optique : le phare envoie vers la mer un faisceau parallèle',
    'Les rayons du Soleil arrivent de la mer parallèles à l’axe, traversent la lentille et convergent tous sur la lampe, à 0,92 m de la lentille',
    'À la même échelle, des rayons parallèles à l’axe convergent en F′ à 920 mm de la lentille du premier ordre et à 150 mm de la lentille du sixième ordre, environ 6,1 fois plus près',
    'Sur un quadrillage où un carreau représente 2,5 cm : la lentille de centre O, ses foyers F et F′ de part et d’autre, et la flamme AB, une flèche verticale posée sur l’axe, devant la lentille',
    'Construction de l’image : le rayon issu de B qui passe par O n’est pas dévié, le rayon parallèle à l’axe ressort par F′, le rayon qui passe par F ressort parallèle à l’axe ; les trois se coupent en B′, 15 carreaux après la lentille et 3 carreaux sous l’axe',
    'Lecture sur le quadrillage : A′ est à 15 carreaux de O, soit OA′ = 37,5 cm, et l’image A′B′ mesure 3 carreaux, soit 7,5 cm, sous l’axe',
    'Le mur placé à 37,5 cm de la lentille reçoit l’image de la flamme, là où se croisent les rayons : une image réelle, renversée et agrandie',
    'Les triangles OAB et OA′B′, de part et d’autre de O, en configuration de Thalès ; en mesures algébriques, OA = −25 cm, OA′ = 37,5 cm, AB = 5,0 cm et A′B′ = −7,5 cm',
    'Coupe d’un œil : la lumière traverse la cornée, la pupille, ouverture au centre de l’iris, puis le cristallin, et atteint la rétine, au fond de l’œil, d’où part le nerf optique',
    'Le modèle de l’œil réduit : un diaphragme, l’iris, une lentille convergente, la cornée et le cristallin, et un écran, la rétine, à 17 mm de la lentille ; les rayons parallèles venus d’un objet lointain convergent en F′ = A′, sur la rétine',
    'Schéma sans échelle : le rayon issu du sommet de l’éolienne, haute de 200 m et située à 10 km, passe par le centre optique O sans être dévié et atteint la rétine, à 17 mm ; l’image A′B′ mesure 0,34 mm',
    'Schéma sans échelle : le rayon issu de la tête d’une coccinelle de 8,0 mm, à 20 cm de l’œil, passe par O sans être dévié et atteint la rétine, à 17 mm ; l’image mesure 0,68 mm',
    'À l’échelle : le rayon issu de la tête de la coccinelle, parallèle à l’axe à 8,0 mm, traverse le cristallin bombé, passe par le foyer image F′, à environ 15,7 mm de la lentille, et atteint la rétine, à 17 mm, juste sous l’axe',
    'Schéma sans échelle : la Lune, très loin sur l’axe de la grande lunette, et l’objectif, une lentille convergente placée à l’entrée du tube',
    'Schéma sans échelle : la lumière de la Lune arrive parallèle à l’axe sur l’objectif et converge au foyer image F′, où l’on place la plaque, à f′ = 16,23 m de l’objectif',
    'Schéma sans échelle : le rayon issu du bord supérieur de la Lune, de diamètre 3 474 km, à 384 400 km, passe par O sans être dévié et atteint la plaque, à 16,23 m ; l’image mesure environ 14,7 cm',
    'Schéma sans échelle : un même rayon venu du haut de la Lune passe par O ; il est à 0,15 mm de l’axe sur une rétine à 17 mm et à 14,7 cm sur une plaque à 16,23 m : 16 230 / 17 ≈ 955 fois plus grand',
    'Schéma sans échelle : les rayons issus du pôle Nord et du pôle Sud de la Lune se croisent en O ; sur la plaque, le Sud est en haut et le Nord en bas : l’image est renversée',
    'Aperçu : exercices corrigés sur la lentille convergente en Seconde, avec deux rayons parallèles à l’axe qui convergent au foyer image d’une lentille',
]
ok([f["alt"] for f in INFO["figures"]] == ALTS_ATTENDUS, "descriptions des images ≠ attendues")


def txt(x, d=None):
    return fr(x, d).replace("\\,", " ").replace("{,}", ",")


A_ = ALTS_ATTENDUS
ok(f"à {txt(f1)} mm de la lentille" in A_[0] and f"chacun à {txt(F1M)} m du centre optique O ; la distance FF′ vaut {txt(FF1)} m" in A_[1]
   and f"convergent tous sur la lampe, à {txt(F1M)} m de la lentille" in A_[3]
   and f"à {txt(f1)} mm de la lentille du premier ordre et à {txt(f6)} mm de la lentille du sixième ordre, environ {txt(R1, 1)} fois plus près" in A_[4]
   and f"un carreau représente {txt(car2, 1)} cm" in A_[5]
   and f"les trois se coupent en B′, {txt(COA2)} carreaux après la lentille et {txt(CA2B2)} carreaux sous l’axe" in A_[6]
   and f"A′ est à {txt(COA2)} carreaux de O, soit OA′ = {txt(OA2, 1)} cm, et l’image A′B′ mesure {txt(CA2B2)} carreaux, soit {txt(-A2B2, 1)} cm" in A_[7]
   and f"Le mur placé à {txt(OA2, 1)} cm de la lentille" in A_[8]
   and f"OA = −{txt(oa2)} cm, OA′ = {txt(OA2, 1)} cm, AB = {txt(ab2, 1)} cm et A′B′ = −{txt(-A2B2, 1)} cm" in A_[9]
   and f"un écran, la rétine, à {txt(ret3)} mm de la lentille" in A_[11]
   and f"haute de {txt(eol3)} m et située à {txt(deol3)} km" in A_[12] and f"atteint la rétine, à {txt(ret3)} mm ; l’image A′B′ mesure {txt(IMG_E)} mm" in A_[12]
   and f"d’une coccinelle de {txt(coc3, 1)} mm, à {txt(dcoc3)} cm de l’œil" in A_[13] and f"à {txt(ret3)} mm ; l’image mesure {txt(IMG_C)} mm" in A_[13]
   and f"parallèle à l’axe à {txt(coc3, 1)} mm" in A_[14] and f"à environ {txt(FA, 1)} mm de la lentille, et atteint la rétine, à {txt(ret3)} mm" in A_[14]
   and f"à f′ = {txt(f4, 2)} m de l’objectif" in A_[16]
   and f"de diamètre {txt(lune4)} km, à {txt(dist4)} km" in A_[17] and f"atteint la plaque, à {txt(f4, 2)} m ; l’image mesure environ {txt(I4cm, 1)} cm" in A_[17]
   and f"il est à {txt(arr(OE4, 2), 2)} mm de l’axe sur une rétine à {txt(oeil4)} mm et à {txt(I4cm, 1)} cm sur une plaque à {txt(f4, 2)} m : "
       f"{txt(f4 * 1000)} / {txt(oeil4)} ≈ {txt(arr(RAP4, 0))} fois plus grand" in A_[18], "descriptions : valeurs recalculées")
FAQ_ATTENDUE = [
    ['Comment construire l’image d’un objet avec une lentille convergente ?',
     'On trace deux des trois rayons particuliers issus du sommet B de l’objet : le rayon qui passe par le centre optique O n’est pas dévié, le rayon parallèle à l’axe ressort par le foyer image F′, le rayon qui passe par le foyer objet F ressort parallèle à l’axe. Leur point de rencontre est B′, et A′ est sur l’axe, à sa verticale. Avec f′ = 4 carreaux et un objet à 5 carreaux de la lentille, l’image se forme à 20 carreaux de l’autre côté, renversée et 4 fois plus grande : γ = −4.'],
    ['Comment mesurer la distance focale d’une lentille convergente ?',
     'On forme sur un écran l’image nette d’un objet très éloigné : elle se forme au foyer image F′, donc la distance entre la lentille et l’écran est la distance focale. Si l’image nette d’un clocher situé à 2 km se forme à 35 cm de la lentille, f′ = 35 cm. Plus la distance focale est petite, plus la lentille est convergente.'],
    ['Comment calculer le grandissement d’une lentille ?',
     'On divise la mesure algébrique de l’image par celle de l’objet : γ = A′B′ / AB, qui est aussi égal à OA′ / OA d’après le théorème de Thalès. Un objet de 2,0 cm qui donne une image renversée de 5,0 cm : γ = −5,0 / 2,0 = −2,5. Le signe moins indique une image renversée ; une valeur absolue supérieure à 1, une image agrandie.'],
    ['Pourquoi l’image donnée par une lentille convergente est-elle renversée ?',
     'Le rayon issu du haut de l’objet passe par le centre optique sans être dévié : il croise l’axe en O et arrive sous l’axe. L’image réelle d’un objet réel est donc toujours renversée, et son grandissement est négatif. Avec γ = −0,5, un objet de 4,0 cm au-dessus de l’axe donne une image de 2,0 cm au-dessous.'],
    ['Qu’est-ce que l’accommodation de l’œil ?',
     'C’est la déformation du cristallin qui permet de voir net à toutes les distances. La rétine reste à environ 17 mm de la lentille de l’œil : pour que l’image s’y forme, c’est la distance focale qui change. Au repos, pour un objet très éloigné, f′ = 17 mm ; pour regarder un objet à 50 cm, le cristallin se bombe et la distance focale descend à 17 × 500 / 517 ≈ 16,4 mm.'],
    ['Quelle est la différence entre le foyer objet et le foyer image ?',
     'Le foyer image F′ est le point de l’axe, après la lentille, où convergent les rayons arrivés parallèles à l’axe. Le foyer objet F est son symétrique par rapport au centre optique : un rayon qui passe par F ressort parallèle à l’axe. Pour une lentille de distance focale f′ = 20 cm, F est à 20 cm avant la lentille, F′ à 20 cm après, et FF′ = 40 cm.'],
]
ok(INFO["faq"] == FAQ_ATTENDUE, "FAQ ≠ attendue")
# exemples de la FAQ recalculés (positions en carreaux : 1/OA′ = 1/f′ + 1/OA)
fq1 = 1 / (F(1, 4) - F(1, 5))
ok("Avec f′ = 4 carreaux et un objet à 5 carreaux de la lentille, l’image se forme à " + f"{txt(fq1)} carreaux de l’autre côté, renversée et "
   f"{txt(fq1 / 5)} fois plus grande : γ = −{txt(fq1 / 5)}." in FAQ_ATTENDUE[0][1]
   and "Si l’image nette d’un clocher situé à 2 km se forme à 35 cm de la lentille, f′ = 35 cm." in FAQ_ATTENDUE[1][1]
   and "Un objet de 2,0 cm qui donne une image renversée de 5,0 cm : γ = −5,0 / 2,0 = −2,5." in FAQ_ATTENDUE[2][1]
   and f"Avec γ = −0,5, un objet de 4,0 cm au-dessus de l’axe donne une image de {txt(F(4) * F(1, 2), 1)} cm au-dessous." in FAQ_ATTENDUE[3][1]
   and f"17 × 500 / {17 + 500} ≈ {txt(arr(F(17 * 500, 517), 1), 1)} mm" in FAQ_ATTENDUE[4][1]
   and f"F est à 20 cm avant la lentille, F′ à 20 cm après, et FF′ = {2 * 20} cm." in FAQ_ATTENDUE[5][1], "FAQ : exemples recalculés")
marge(F(17 * 500, 517), 1, "FAQ 5")
PLAT = re.sub(r"\\[,;]", " ", CORPS.replace("{,}", ",")).replace("$", "")
# exemples de la FAQ absents des exercices
for deja in ("16,4", "517", "35 cm", "4,0", "0,5", "40", "clocher"):
    ok(not re.search(rf"(?<![\w,]){re.escape(deja)}(?![\w/]|,\d)", PLAT), f"exemple de la FAQ repris dans les exercices : {deja}")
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
ok(INFO["niveaux"] == ["Lycée"] and INFO["theme"] == "Seconde · Lentilles" and INFO.get("section") == "seconde" and "chapitresLies" not in INFO
   and "anciennesAdresses" not in INFO, "niveau, thème et classe")
ok(ICI.parent.name == "exercices-corriges-physique-chimie" and INFO["slug"] == SLUG == "lentille-convergente-seconde" and INFO["titreCourt"] == "Lentilles",
   "rubrique, adresse et titre court")
ok(INFO["titre"] == "Lentille convergente : exercices corrigés (Seconde)" and "brevet" not in TEXTE.lower(), "titre ; pas de brevet au lycée")
ok(INFO["titreSeo"] == "Lentille convergente : exercices corrigés 2de, image, œil", "titre pour les moteurs de recherche")
ok(INFO["chapo"] == "Placer les foyers d’une lentille, construire l’image d’un objet avec les rayons particuliers, la lire sur un quadrillage, calculer un "
   "grandissement, modéliser l’œil et son accommodation, puis un exercice type bac sur l’image de la Lune dans la grande lunette de Meudon : 4 exercices de "
   "physique de Seconde corrigés pas à pas, avec un schéma à chaque question." and INFO["resume"] == "4 exercices : foyers, construction de l’image, œil, type bac",
   "chapeau et résumé")
ok(INFO["description"] == "4 exercices corrigés sur la lentille convergente en Seconde : foyers, construction de l’image, grandissement, modèle de l’œil réduit, "
   "accommodation, type bac.", "description")
ok(INFO["ordre"] == 15 and INFO["vignette"] == "carte-exercices-lentilles", "ordre et vignette")
ordres = {json.loads(p_.read_text(encoding="utf-8").split("\n---\n")[0].removeprefix("---\n")).get("ordre")
          for p_ in (FRONT / "contenu" / "exercices-corriges-physique-chimie").glob("*/formulaire.md") if p_.parent.name != SLUG}
ok(INFO["ordre"] not in ordres, f"ordre déjà pris par une autre page ({sorted(o for o in ordres if o is not None)})")
ok(len(INFO["motsCles"]) == len(set(INFO["motsCles"])) >= 10 and INFO["motsCles"][0] == "exercices corrigés lentille convergente"
   and {"construire l’image d’un objet", "foyer objet et foyer image", "grandissement d’une lentille", "modèle de l’œil réduit", "accommodation de l’œil"}
   <= set(INFO["motsCles"]), "mots-clés")
ok("- Les exercices vont des **foyers** d’une lentille à l’**œil** : la lentille d’un phare, l’image d’une flamme dans un escape game, l’accommodation de "
   "l’œil puis, pour finir, un exercice type bac sur la Lune photographiée à la grande lunette de Meudon, qui rassemble tout." in CORPS
   and "les rayons particuliers tracés à la règle, les longueurs lues avec l’échelle, les mesures algébriques avec leur signe, le théorème de Thalès écrit "
       "avant le calcul, puis une phrase de conclusion." in CORPS, "conseils de l’introduction")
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
    '*Foyers, distance focale, rayons particuliers · Facile · 15 minutes*',
    '*Construction d’une image, image réelle, grandissement · Moyen · 25 minutes*',
    '*Modèle de l’œil réduit, taille d’une image, accommodation · Moyen · 25 minutes*',
    '*Image d’un objet très éloigné, théorème de Thalès, grandissement · Type bac · 35 minutes*',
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
        ok(re.search(r"\$[^$]*\d[^$]*(?:\\times|\\div|=|\\approx|<|>|\^|-|\+)[^$]*\$", attention) is not None, f"Ex{k} « {qq.splitlines()[0]} » : l’erreur fréquente sans calcul")
        ok("[IMAGE_" in qq and "::: resultat" in qq and qq.index("[IMAGE_") < qq.index("::: resultat"), f"Ex{k} « {qq.splitlines()[0]} » : le schéma doit précéder le résultat")
ok(CORPS.count("[ABONNEMENT]") == 1 and CORPS.count("[OUTIL]") == 0 and "outil" not in INFO, "marqueurs : abonnement, pas d’outil")
ok(CORPS.index("## Exercice 2") < CORPS.index("[ABONNEMENT]") < CORPS.index("## Exercice 3"), "abonnement après l’exercice 2")
ok(CORPS.count("[CORRECTION]") == CORPS.count("[FIN_CORRECTION]") == 4
   and all(l_ in ("[CORRECTION]", "[FIN_CORRECTION]") for l_ in re.findall(r"^.*\[(?:FIN_)?CORRECTION\].*$", CORPS, re.M)), "4 corrections repliées, marqueurs seuls sur leur ligne")
ok("«" not in CORPS and "»" not in CORPS, "pas de guillemets dans les exercices")
ok(INFO["liees"] == ["exercices-corriges-physique-chimie/refraction-snell-descartes-seconde", "exercices-corriges/thales-3e",
                     "physique-chimie/unites-si-constantes-physiques", "exercices-corriges-physique-chimie/dilution-seconde"], "pages liées")
for chemin in INFO["liees"]:
    ok((FRONT / "contenu" / chemin / "formulaire.md").exists(), f"page liée introuvable : {chemin}")
# lien retour : page des exercices corrigés sur la réfraction (liste des pages liées et phrase après le rappel)
DOSSIER_RF = FRONT / "contenu" / "exercices-corriges-physique-chimie" / "refraction-snell-descartes-seconde"
rf_ = (DOSSIER_RF / "formulaire.md").read_text(encoding="utf-8")
retour = json.loads(rf_.split("\n---\n")[0].removeprefix("---\n"))
ok(f"exercices-corriges-physique-chimie/{SLUG}" in retour.get("liees", []), "lien retour absent : page de la réfraction (pages liées)")
PHRASE_RETOUR = ("La réfraction explique aussi le fonctionnement des lentilles : les [exercices corrigés sur la lentille convergente]"
                 f"(/ressources-gratuites/exercices-corriges-physique-chimie/{SLUG}/) construisent l’image d’un objet et modélisent l’œil.")
ok(PHRASE_RETOUR in rf_ and rf_.count(f"/exercices-corriges-physique-chimie/{SLUG}/") == 1, "lien dans le texte absent : page de la réfraction")
for lien in re.findall(r"\]\((/ressources-gratuites/[^)]*)\)", CORPS):
    ok(lien.endswith("/"), f"lien sans « / » final : {lien}")
    ok((FRONT / "contenu" / lien.removeprefix("/ressources-gratuites/").strip("/") / "formulaire.md").exists(), f"lien mort : {lien}")
ok(len(re.findall(r"\]\((/ressources-gratuites/[^)]*)\)", CORPS)) == 2, "deux liens dans le texte")
# redirection de l'ancien chapitre « lentilles minces et vision » (Seconde) (retraits.mjs)
retraits = (FRONT / "scripts" / "ressources" / "retraits.mjs").read_text(encoding="utf-8")
bloc_r = re.search(rf"'{SLUG}': \[(.*?)\]", retraits, re.S)
CHAP = {"seconde/lentilles-minces-et-vision"}
ok(bloc_r is not None and set(re.findall(r"'([^']+)'", bloc_r.group(1))) == CHAP, "retraits.mjs : le chapitre des lentilles n’est pas redirigé vers la page")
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
ok(len(formules) >= 283, f"formules lues : {len(formules)}")
for f_ in formules:
    ok(not re.search(r"(?<![\\A-Za-z])(imes|frac|dfrac|times|div|approx|text|mathrm|qquad|quad|vec|left|right|sqrt|geq|gamma|overline)\b", f_), f"commande LaTeX sans antislash : {f_[:40]}")
    ok(f_.count("{") == f_.count("}") and f_.count("\\left") == f_.count("\\right"), f"accolades ou parenthèses déséquilibrées : {f_[:40]}")
# unités : un résultat chiffré porte son unité (mm, cm, m, km), sauf les grandeurs sans unité (quotients, grandissements)
SANS_UNITE = {F(1), R1, -G2, F(eol3 * 1000) / coc3, F(deol3 * 10 ** 6) / D3, arr(RAP4, 0), arr(-G4 * 10 ** 8, 1)}
for k in sorted(CO):
    for r_ in boites(CO[k], "resultat"):
        for m in re.finditer(r"\$([^$]*)\$(?!\s*(?:mm|cm|km|m|carreaux)(?![\w]))", r_):
            corps_ = re.sub(r"\\times 10\^\{-?\d+\}", "", m.group(1))
            if not re.search(r"\d", re.sub(r"_\{[^}]*\}|_\d", "", corps_)):
                continue
            v_ = re.findall(r"\d+(?:\\,\d{3})*(?:\{,\}\d+)?", corps_)
            ok(v_ != [] and nb(v_[-1]) in SANS_UNITE, f"Ex{k} : nombre sans unité dans un résultat ({m.group(1)})")
# contextes : pas déjà dans les pages liées, les autres exercices de physique-chimie ni les chapitres d'optique du site
CHANTIER = FRONT / "cours" / "format_v1" / "chantier"
chapitres, ch514 = [], ""
for dossier, num in (("seconde-pc", "512"), ("seconde-pc", "513"), ("seconde-pc", "514"), ("premiere-pc", "494"), ("premiere-pc", "495"), ("premiere-pc", "496"),
                     ("premiere-pc", "497"), ("3e-pc", "532"), ("4e-pc", "547")):
    d_ = next(CHANTIER.joinpath(dossier).glob(f"{num}_*"), None)
    ok(d_ is not None, f"chapitre {num} introuvable")
    if d_:
        lus_ch = [p_.read_text(encoding="utf-8") for p_ in d_.glob("*.txt")]
        chapitres += lus_ch
        if num == "514":
            ch514 = "\n".join(lus_ch)
ok(len(chapitres) >= 25 and len(ch514) > 20000, f"chapitres du site : cours, fiches et exercices lus ({len(chapitres)})")
autres = [(FRONT / "contenu" / chemin / "formulaire.md").read_text(encoding="utf-8") for chemin in INFO["liees"]]
autres += [p_.read_text(encoding="utf-8") for p_ in (FRONT / "contenu" / "exercices-corriges-physique-chimie").glob("*/formulaire.md") if p_.parent.name != SLUG]
# contextes propres à la page (le phare du chapitre 532 sert d’exemple de signal lumineux, pas de lentille ; la bougie des chapitres 532, 547 et 512
# y est une source primaire de lumière)
PROPRES_CTX = ("Fresnel", "escape game", "randonneuse", "coccinelle", "éolienne", "Meudon", "grande lunette", "16{,}23", "premier ordre", "sixième ordre")
ok(all(re.search(rf"(?<![\w]){re.escape(p_)}(?![\w])", CORPS) for p_ in PROPRES_CTX), "contextes propres : tous présents dans la page")
for autre in autres + chapitres:
    for propre in PROPRES_CTX:
        ok(not re.search(rf"(?<![\w]){re.escape(propre)}(?![\w])", autre), f"contexte déjà présent dans une page voisine ou un chapitre : {propre}")
# contextes des chapitres de lentilles du site (loupe et timbre, Soleil et feuille, projecteur, appareil photo, lecture d'un livre…), absents de la page
for mot in ("loupe", "timbre", "feuille", "diapositive", "projecteur", "smartphone", "téléphone", "appareil photo", "presbytie", "myopie", "myope",
            "hypermétrope", "banc d’optique", "livre", "lettre", "arbre", "maison", "lunettes", "enflammer", "papier", "photographe", "vidéoprojecteur"):
    ok(not re.search(rf"(?<![\w-]){re.escape(mot)}(?![\w])", PLAT, re.I), f"contexte repris d’un chapitre du site : {mot}")
ok("lettres mesurent" in ch514 and "loupe" in ch514.lower(), "chapitre des lentilles : contextes relus")

STATS_MIN = {"egalites": 102, "arrondis": 25, "comparaisons": 9, "unites": 49, "symboles": 144, "nommees": 52}
ok(all(stats[k_] >= v_ for k_, v_ in STATS_MIN.items()), f"relations lues : {stats}")
print(f"{controles} contrôles ({stats['egalites']} égalités, {stats['arrondis']} arrondis, {stats['comparaisons']} comparaisons, "
      f"{stats['unites']} avec unités des deux côtés, {stats['symboles']} unités de grandeurs nommées, {stats['nommees']} relations entre grandeurs nommées), "
      f"{len(erreurs)} erreur(s)")
for e_ in erreurs[:40]:
    print("  ✗", e_)
sys.exit(1 if erreurs else 0)
