# -*- coding: utf-8 -*-
"""Vérification de la page « Réfraction et loi de Snell-Descartes : exercices corrigés (Seconde) ».

    python -X utf8 contenu/exercices-corriges-physique-chimie/refraction-snell-descartes-seconde/verifier.py

1. Chaque relation entre grandeurs écrite dans la page, la FAQ, les textes des
   images et les schémas (« = », « ≈ », « < », « > ») est recalculée, AVEC SES
   UNITÉS (degrés, m/s, m, cm, nm, ns) ; sin et sin⁻¹ sont calculés en degrés
   quand l'angle porte « ° » et en radians sinon (l'erreur du mode radians est
   recalculée comme telle). Une égalité doit être exacte (à la précision du
   calcul près quand un sinus intervient ; un angle tiré d'un sinus arrondi garde
   l'incertitude de cet arrondi), un « ≈ » l'arrondi au dernier chiffre écrit, une
   comparaison vraie. Une grandeur nommée (i1, i2, i3, r, iR, iV, n, n1, n2,
   nair, nglace, neau, v, vR, vV, c) impose sa dimension ; dans chaque question,
   les grandeurs nommées reçoivent leur valeur et chaque relation qui les cite
   est recalculée (hors erreur fréquente, qui écrit exprès des valeurs fausses).
2. Les données sont les mêmes dans les énoncés, dans figures.py et dans la
   réalité (indice de la glace, verres de lunettes du commerce, cristal au plomb,
   table de Ptolémée, écrite plus de huit siècles avant la loi) ; chaque
   réponse est recalculée à partir des seules données lues dans l'énoncé ; un
   angle tiré d'un sinus arrondi a le même arrondi que l'angle exact ; chaque
   nombre écrit dans un exercice est une donnée, un résultat ou une conversion de
   cet exercice.
3. Les schémas sont fidèles : chaque rayon fait avec la normale l'angle calculé,
   du bon côté de la surface ; les arcs vont de la normale au rayon ; normale
   perpendiculaire à la face du prisme équilatéral ; rayons ressortant de la lame
   parallèles au rayon incident ; sinus lus sur le cercle de rayon 1 ; points des
   graphiques à leur place, droite de pente n, courbe de la loi ; barres à
   l'échelle ; textes et descriptions des images exacts ; les images des énoncés
   ne donnent pas les réponses.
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
stats = {"egalites": 0, "arrondis": 0, "comparaisons": 0, "unites": 0, "symboles": 0, "nommees": 0, "sinus": 0}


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


UNITES = {"m": (F(1), LONG), "cm": (F(1, 100), LONG), "nm": (F(1, 10 ** 9), LONG), "s": (F(1), DUREE), "ns": (F(1, 10 ** 9), DUREE),
          "mpars": (F(1), VITESSE), "deg": (F(1), ANGLE)}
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
    s = s.replace("$", " ").translate(INDICES_U)
    s = s.replace("\\sin^{-1}", " asin ").replace("sin⁻¹", " asin ").replace("\\sin", " sin ").replace("°", " deg ")
    s = re.sub(r"\\(?:begin|end)\{aligned\}", " ", s).replace("&", " ").replace("\\\\", " ")
    s = re.sub(r"\\q?quad\b", " ", s)
    s = indices(s)
    s = dfrac(s)
    s = re.sub(r"\\text\{\s*([^{}]*?)\s*\}", r" \1 ", s)
    s = s.replace("m/s", " mpars ").replace("\\%", " /100 ").replace("%", " /100 ")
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
    while run:
        if any(t[0] == "num" or (t[0] == "autre" and t[1] in valeurs) for t in run):
            try:
                return run, evaluer(run, valeurs)
            except (ValueError, ZeroDivisionError):
                pass
        run = run[1:] if sens < 0 else run[:-1]
    return [], None


SYMB_DIM = {"i1": ANGLE, "i2": ANGLE, "i3": ANGLE, "r": ANGLE, "iR": ANGLE, "iV": ANGLE,
            "n": ZERO, "n1": ZERO, "n2": ZERO, "nair": ZERO, "nglace": ZERO, "neau": ZERO,
            "v": VITESSE, "vR": VITESSE, "vV": VITESSE, "c": VITESSE}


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
        stats["sinus"] += g.trig or d.trig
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
    """Nombre écrit comme dans la page : 0{,}625 ; 1\\,500 ; avec d décimales si d est donné."""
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


def sind(a):
    return F(math.sin(math.radians(float(a))))


def asind(x):
    return F(math.degrees(math.asin(float(x))))


def marge(x, d, quoi):
    """La valeur calculée n'est pas à la limite de deux arrondis (le calcul en virgule flottante suffit)."""
    y = abs(float(x)) * 10 ** d
    ok(abs(y - math.floor(y) - 0.5) > 1e-6, f"{quoi} : trop près d’une limite d’arrondi")


def sci(x):
    """Vitesse écrite avec la mantisse arrondie au centième : 2{,}29 \\times 10^{8}."""
    return f"{fr(x, 2)} \\times 10^{{8}}"


def sans_erreur(txt):
    """Texte d'une question sans son encadré « Erreur fréquente » (qui écrit exprès des valeurs fausses)."""
    return re.sub(r"::: attention Erreur fréquente\n.*?\n:::", " ", txt, flags=re.S)


# rappel du cours : lois, indice, calculatrice
RAPPEL = boites(CORPS, "rappel")
ok(len(RAPPEL) == 1, "un seul rappel du cours")
RAPPEL = RAPPEL[0] if RAPPEL else ""
ok("- **Vocabulaire** : la **normale** est la droite perpendiculaire à la surface au point d’incidence $I$. Les angles d’incidence $i_1$, de réflexion $r$ et de "
   "réfraction $i_2$ se mesurent **à partir de la normale**, jamais à partir de la surface." in RAPPEL
   and "- **Loi de la réflexion** : le rayon réfléchi repart dans le même milieu, de l’autre côté de la normale, avec $r = i_1$." in RAPPEL
   and "- **Loi de la réfraction (Snell-Descartes)** : $n_1 \\sin i_1 = n_2 \\sin i_2$, où $n_1$ est l’indice du milieu d’où vient la lumière et $n_2$ celui du "
       "milieu où elle entre. Si $n_2 > n_1$, le rayon se **rapproche** de la normale ; si $n_2 < n_1$, il s’en **écarte**." in RAPPEL
   and "- **Indice de réfraction** : $n = \\dfrac{c}{v}$, avec $c = 3{,}00 \\times 10^{8}$ m/s la vitesse de la lumière dans le vide et $v$ sa vitesse dans le "
       "milieu. L’indice n’a pas d’unité et $n \\geq 1$ ; pour l’air, $n = 1{,}00$." in RAPPEL
   and "- **Dispersion** : l’indice d’un milieu transparent dépend de la couleur de la lumière ; il est plus grand pour le violet que pour le rouge, donc le "
       "violet est plus dévié." in RAPPEL
   and "- **Calculatrice** : en mode **degrés** ; l’angle dont le sinus vaut $s$ s’obtient avec la touche $\\sin^{-1}$, aussi appelée arcsin." in RAPPEL,
   "rappel du cours : lois, indice, dispersion, calculatrice")
C_REEL = F(299792458)
ok(FIG.C_VIDE == arr(C_REEL / 10 ** 8, 2) * 10 ** 8 == 3 * 10 ** 8 and FIG.N_AIR == 1, "vitesse de la lumière arrondie à 3,00 × 10⁸ m/s, air d’indice 1,00")

# Exercice 1 : la sculpture de glace
surf1 = lire(1, r"fait un angle de \$" + NB + r"°\$ avec la surface du bloc\.", "angle avec la surface")
nair1 = lire(1, r"indice de l’air \$n_\{\\text\{air\}\} = " + NB + r"\$ ;", "indice de l’air")
ng1 = lire(1, r"indice de la glace \$n_\{\\text\{glace\}\} = " + NB + r"\$ ;", "indice de la glace")
c1 = lire(1, r"vitesse de la lumière dans le vide \$c = " + NB + r" \\times 10\^\{8\}\$ m/s\.", "vitesse de la lumière") * 10 ** 8
ok((surf1, nair1, ng1, c1) == (FIG.EX1_SURFACE, FIG.N_AIR, FIG.EX1_N, FIG.C_VIDE), "Ex1 : données ≠ figures.py")
# glace d'eau : n = 1,309 pour la lumière rouge, arrondi à 1,31
ok(F(130, 100) <= ng1 <= F(132, 100) and nair1 == 1 and 0 < surf1 < 90, "Ex1 : indice de la glace vraisemblable")
ok("Lors d’un festival de sculptures de glace, un faisceau laser rouge éclaire la face supérieure, plane et horizontale, d’un bloc de glace transparent." in EN[1],
   "Ex1 : situation")
I1_1 = 90 - surf1
s55 = sind(I1_1)
SIN2_1 = arr(s55 / ng1, 3)
I2x_1 = asind(s55 / ng1)
I2_1 = arr(I2x_1, 1)
V1 = arr(c1 / ng1 / 10 ** 8, 2)
DAIR = arr(c1 * F(1, 10 ** 9) * 100, 1)
DGL = arr(V1 * 10 ** 8 * F(1, 10 ** 9) * 100, 1)
E1_1 = arr(sind(surf1) / ng1, 3)
E1_3 = arr(ng1 * s55, 2)
E1_4 = c1 * ng1
for x_, d_, q_ in ((s55 / ng1, 3, "Ex1 : sin i2"), (I2x_1, 1, "Ex1 : i2"), (c1 / ng1 / 10 ** 8, 2, "Ex1 : v"), (sind(surf1) / ng1, 3, "Ex1 : erreur Q1"),
                   (ng1 * s55, 2, "Ex1 : erreur Q3"), (c1 / ng1 * F(1, 10 ** 7), 1, "Ex1 : distance dans la glace")):
    marge(x_, d_, q_)
ok((I1_1, SIN2_1, I2_1, V1, DAIR, DGL) == (FIG.EX1_I1, FIG.EX1_SIN_I2, FIG.EX1_I2, FIG.EX1_V, FIG.EX1_D_AIR_CM, FIG.EX1_D_GLACE_CM), "Ex1 : calculs de figures.py ≠ calculs refaits")
ok(arr(asind(SIN2_1), 1) == I2_1 and DGL == arr(c1 / ng1 * F(1, 10 ** 7), 1) and I2_1 < I1_1 and E1_3 > 1 and E1_4 > c1 and DGL < DAIR,
   "Ex1 : arrondis en chaîne, rayon rapproché de la normale, sinus impossible et vitesse impossible dans les erreurs")
ok(resultat(1, 1) == f"L’angle d’incidence vaut $i_1 = {I1_1}°$ : c’est l’angle entre le faisceau et la normale, pas entre le faisceau et la surface.", "Ex1 Q1 : résultat")
ok(f"i_1 = 90° - {surf1}° = {I1_1}°" in question(1, 1) and "La face du bloc est horizontale : la normale en $I$ est verticale, elle fait $90°$ avec la surface."
   in question(1, 1), "Ex1 Q1 : calcul")
ok(erreur(1, 1) == f"Prendre $i_1 = {surf1}°$, l’angle donné par l’énoncé : c’est l’angle avec la surface. Toute la suite serait fausse : on trouverait "
   f"$\\sin i_2 = \\dfrac{{\\sin {surf1}°}}{{{fr(ng1, 2)}}} \\approx {fr(E1_1, 3)}$ au lieu de ${fr(SIN2_1, 3)}$.", "Ex1 Q1 : erreur fréquente")
ok(resultat(1, 2) == f"L’angle de réflexion vaut $r = {I1_1}°$, le même que l’angle d’incidence : la réflexion ne dépend pas de l’indice de la glace.", "Ex1 Q2 : résultat")
ok(f"$r = i_1 = {I1_1}°$." in question(1, 2) and f"Il repart dans l’air, symétrique du faisceau incident par rapport à la normale : il fait lui aussi "
   f"$90° - {I1_1}° = {90 - I1_1}°$ avec la surface." in question(1, 2), "Ex1 Q2 : étapes")
ok(erreur(1, 2) == f"Calculer l’angle de réflexion avec l’indice de la glace, comme pour une réfraction : $\\dfrac{{\\sin {I1_1}°}}{{{fr(ng1, 2)}}} \\approx "
   f"{fr(SIN2_1, 3)}$ donnerait ${fr(I2_1, 1)}°$. Le rayon réfléchi reste dans l’air : seule la loi de la réflexion s’applique, $r = i_1 = {I1_1}°$.",
   "Ex1 Q2 : erreur fréquente")
ok(resultat(1, 3) == f"L’angle de réfraction vaut $i_2 \\approx {fr(I2_1, 1)}°$ : dans la glace, le faisceau se rapproche de la normale.", "Ex1 Q3 : résultat")
ok("\\sin i_2 &= \\dfrac{n_{\\text{air}} \\times \\sin i_1}{n_{\\text{glace}}} \\\\\n"
   f"&= \\dfrac{{{fr(nair1, 2)} \\times \\sin {I1_1}°}}{{{fr(ng1, 2)}}} \\approx {fr(SIN2_1, 3)}" in question(1, 3)
   and f"$i_2 = \\sin^{{-1}}({fr(SIN2_1, 3)}) \\approx {fr(I2_1, 1)}°$. Contrôle : $i_2 < i_1$, le faisceau se rapproche de la normale, car la glace est plus "
       f"réfringente que l’air (${fr(ng1, 2)} > {fr(nair1, 2)}$)." in question(1, 3), "Ex1 Q3 : calculs")
ok(erreur(1, 3) == f"Inverser les indices : $\\sin i_2 = {fr(ng1, 2)} \\times \\sin {I1_1}° \\approx {fr(E1_3, 2)}$, un sinus plus grand que $1$, ce qui est "
   f"impossible. C’est l’indice du milieu d’où vient la lumière qui multiplie $\\sin i_1$ : ici l’air, $n_1 = {fr(nair1, 2)}$.", "Ex1 Q3 : erreur fréquente")
ok(resultat(1, 4) == f"Dans la glace, la lumière se propage à $v \\approx {sci(V1)}$ m/s : en $1$ ns, elle y parcourt ${fr(DGL, 1)}$ cm, contre ${fr(DAIR, 1)}$ cm "
   "dans l’air.", "Ex1 Q4 : résultat")
ok("$n_{\\text{glace}} = \\dfrac{c}{v}$ donne $v = \\dfrac{c}{n_{\\text{glace}}}$." in question(1, 4)
   and f"v = \\dfrac{{{sci(c1 / 10 ** 8)}}}{{{fr(ng1, 2)}}} \\approx {sci(V1)}\\ \\text{{m/s}}" in question(1, 4), "Ex1 Q4 : calcul")
ok(erreur(1, 4) == f"Multiplier au lieu de diviser :\n$$\n{sci(c1 / 10 ** 8)} \\times {fr(ng1, 2)} = {sci(E1_4 / 10 ** 8)}\\ \\text{{m/s}}\n$$\nC’est plus que la vitesse de la lumière "
   "dans le vide, ce qui est impossible. Dans un milieu transparent, la lumière va moins vite que dans le vide : $v = \\dfrac{c}{n}$.", "Ex1 Q4 : erreur fréquente")

# Exercice 2 : les verres de lunettes amincis
MES = [(int(a), nb(b)) for a, b in re.findall(r"^\| \$(\d+)\$ \| \$" + NB + r"\$ \|$", EN[2], re.M)]
DOC = [(nb(a), b) for a, b in re.findall(r"^\| \$" + NB + r"\$ \| ([a-zéè -]+?) \|$", EN[2], re.M)]
I1s, I2s = [a for a, _ in MES], [b for _, b in MES]
INDS, NOMS = [a for a, _ in DOC], [b for _, b in DOC]
lect2 = lire(2, r"elle relève l’angle de réfraction \$i_2\$, lu à \$" + NB + r"°\$ près\.", "précision de lecture")
n1_2 = lire(2, r"Donnée : indice de l’air \$n_1 = " + NB + r"\$\.", "indice de l’air")
cmp2 = lire(2, r"4\. Sous une incidence de \$" + NB + r"°\$, quel angle de réfraction donnerait un verre standard \?", "incidence de la question 4")
ok("| $i_1$ (°) | $i_2$ (°) |" in EN[2] and "**Document : les verres de lunettes du commerce**" in EN[2] and "| Indice | Verre |" in EN[2], "Ex2 : tableaux")
dess2 = FIG.EX2_DESSIN
ok((I1s, I2s, INDS, NOMS, lect2, n1_2, cmp2) == (FIG.EX2_I1, FIG.EX2_I2, FIG.EX2_INDICES, FIG.EX2_NOMS, FIG.EX2_LECTURE, FIG.N_AIR, FIG.EX2_COMPARE)
   and dess2 in I1s and dess2 != cmp2, "Ex2 : données ≠ figures.py")
# verres organiques du commerce : indices 1,50 (standard), 1,60, 1,67 et 1,74 ; mesures compatibles avec un seul indice, à la lecture près
ok(INDS == [F(150, 100), F(160, 100), F(167, 100), F(174, 100)] and NOMS == ["standard", "aminci", "très aminci", "ultra-aminci"] and lect2 == F(1, 2)
   and len(MES) == 5 and cmp2 in I1s, "Ex2 : verres du commerce et mesures")
ok(all(abs(b - asind(sind(a) / F(167, 100))) <= lect2 / 2 for a, b in MES), "Ex2 : mesures vraisemblables pour un indice de 1,67, à la lecture près")
ok("Au laboratoire de contrôle d’un fabricant de verres de lunettes, une technicienne doit retrouver l’indice d’un lot dont l’étiquette s’est décollée." in EN[2],
   "Ex2 : situation")
S1 = [arr(sind(a), 3) for a in I1s]
S2 = [arr(sind(b), 3) for b in I2s]
Q2_ = [arr(sind(a) / sind(b), 2) for a, b in MES]
for a, b in MES:
    marge(sind(a), 3, f"Ex2 : sin {a}")
    marge(sind(b), 3, f"Ex2 : sin {b}")
    marge(sind(a) / sind(b), 2, f"Ex2 : quotient {a}")
N2 = sum(Q2_) / len(Q2_)
QMIN, QMAX = min(Q2_), max(Q2_)
SPREAD = QMAX - QMIN
REL2 = arr(SPREAD / N2, 3)
k2 = INDS.index(N2) if N2 in INDS else 0
GAP1, GAP2 = N2 - INDS[k2 - 1], INDS[k2 + 1] - N2 if k2 + 1 < len(INDS) else F(0)
L2 = I2s[0] + lect2
EQ3 = arr(sind(I1s[0]) / sind(L2), 2)
SCMP = sind(cmp2)
SSTD = arr(SCMP / INDS[0], 3)
I2STD = arr(asind(SCMP / INDS[0]), 1)
I2MES = I2s[I1s.index(cmp2)]
EQ4b = arr(SCMP / N2, 3)
EQ1a, EQ1b = arr(F(I1s[0]) / I2s[0], 2), arr(F(I1s[-1]) / I2s[-1], 2)
for x_, d_, q_ in ((SPREAD / N2, 3, "Ex2 : écart relatif"), (sind(I1s[0]) / sind(L2), 2, "Ex2 : erreur Q3"), (SCMP / INDS[0], 3, "Ex2 : sin i2 standard"),
                   (asind(SCMP / INDS[0]), 1, "Ex2 : i2 standard"), (SCMP / N2, 3, "Ex2 : erreur Q4"), (F(I1s[-1]) / I2s[-1], 2, "Ex2 : erreur Q1")):
    marge(x_, d_, q_)
ok((S1, S2, Q2_, N2, I2STD, I2MES) == (FIG.EX2_SIN1, FIG.EX2_SIN2, FIG.EX2_Q, FIG.EX2_N, FIG.EX2_I2_STD, FIG.EX2_I2_MES), "Ex2 : calculs de figures.py ≠ calculs refaits")
ok(Q2_ == [arr(x / y, 2) for x, y in zip(S1, S2)] and N2 == arr(N2, 2) and [n for n in INDS if QMIN <= n <= QMAX] == [N2] and NOMS[k2] == "très aminci"
   and GAP1 > SPREAD and GAP2 > SPREAD and arr(REL2 * 100, 0) == 1 and arr(asind(SSTD), 1) == I2STD,
   "Ex2 : quotients en chaîne, moyenne exacte, un seul verre compatible, écart d’environ 1 %, arrondis en chaîne")
ok(min(INDS, key=lambda n: abs(n - EQ3)) == INDS[0] and max(range(len(MES)), key=lambda j: lect2 / I2s[j]) == 0 and I2MES < I2STD and EQ1b - EQ1a > SPREAD,
   "Ex2 : une seule mesure fausse ferait croire au verre standard ; la première est la moins précise ; indice plus grand, angle plus petit")
ok(f"$$\n\\dfrac{{\\sin {I1s[0]}°}}{{\\sin {fr(I2s[0], 1)}°}} \\approx \\dfrac{{{fr(S1[0], 3)}}}{{{fr(S2[0], 3)}}} \\approx {fr(Q2_[0], 2)}\n$$" in question(2, 1),
   "Ex2 Q1 : premier quotient")
ok("| Mesure | $\\sin i_1$ | $\\sin i_2$ | Quotient |\n|---|---|---|---|\n" + "\n".join(
    f"| ${a}°$ et ${fr(b, 1)}°$ | ${fr(s, 3)}$ | ${fr(t, 3)}$ | ${fr(q, 2)}$ |" for (a, b), s, t, q in zip(MES, S1, S2, Q2_)) in question(2, 1), "Ex2 Q1 : tableau des quotients")
ok(resultat(2, 1) == "Les cinq quotients valent " + " ; ".join(f"${fr(q, 2)}$" for q in Q2_[:-1]) + f" et ${fr(Q2_[-1], 2)}$ : ils sont presque égaux.",
   "Ex2 Q1 : résultat")
ok(erreur(2, 1) == f"Diviser les angles au lieu de leurs sinus : $\\dfrac{{{I1s[0]}}}{{{fr(I2s[0], 1)}}} \\approx {fr(EQ1a, 2)}$ mais "
   f"$\\dfrac{{{I1s[-1]}}}{{{fr(I2s[-1], 1)}}} \\approx {fr(EQ1b, 2)}$. Les angles ne sont pas proportionnels : ce sont leurs sinus qui le sont.", "Ex2 Q1 : erreur fréquente")
ok(f"Les quotients vont de ${fr(QMIN, 2)}$ à ${fr(QMAX, 2)}$ : ils ne diffèrent que de ${fr(QMAX, 2)} - {fr(QMIN, 2)} = {fr(SPREAD, 2)}$, un écart dû à la "
   f"lecture des angles à ${fr(lect2, 1)}°$ près." in question(2, 2)
   and "n &= \\dfrac{" + " + ".join(fr(q, 2) for q in Q2_) + f"}}{{{len(Q2_)}}} \\\\\n&= \\dfrac{{{fr(sum(Q2_), 2)}}}{{{len(Q2_)}}} = {fr(N2, 2)}" in question(2, 2),
   "Ex2 Q2 : comparaison et moyenne")
ok(resultat(2, 2) == "La loi de Snell-Descartes est vérifiée : $\\sin i_1$ est proportionnel à $\\sin i_2$, et le coefficient de proportionnalité, l’indice du "
   f"matériau, vaut $n = {fr(N2, 2)}$.", "Ex2 Q2 : résultat")
ok(erreur(2, 2) == f"Conclure que la loi est fausse parce que les quotients ne sont pas tous égaux. Leur écart, ${fr(QMAX, 2)} - {fr(QMIN, 2)} = {fr(SPREAD, 2)}$, "
   f"ne représente que $\\dfrac{{{fr(SPREAD, 2)}}}{{{fr(N2, 2)}}} \\approx {fr(REL2, 3)}$, à peine $1$ % de l’indice : c’est l’effet de la lecture des angles à "
   f"${fr(lect2, 1)}°$ près.", "Ex2 Q2 : erreur fréquente")
ok(f"Les quotients vont de ${fr(QMIN, 2)}$ à ${fr(QMAX, 2)}$ : seul l’indice ${fr(N2, 2)}$ du document est dans cet intervalle." in question(2, 3)
   and f"Les indices voisins sont à ${fr(N2, 2)} - {fr(INDS[k2 - 1], 2)} = {fr(GAP1, 2)}$ et à ${fr(INDS[k2 + 1], 2)} - {fr(N2, 2)} = {fr(GAP2, 2)}$ de l’indice "
       f"mesuré, bien plus que l’écart de ${fr(SPREAD, 2)}$ entre les mesures." in question(2, 3), "Ex2 Q3 : comparaison aux indices du document")
ok(resultat(2, 3) == f"Le laboratoire contrôle un lot de verres très amincis, d’indice ${fr(N2, 2)}$.", "Ex2 Q3 : résultat")
ok(erreur(2, 3) == f"S’appuyer sur une seule mesure, surtout la première, la moins précise : lu ${fr(L2, 1)}°$ au lieu de ${fr(I2s[0], 1)}°$, l’angle de réfraction "
   f"donnerait $\\dfrac{{\\sin {I1s[0]}°}}{{\\sin {fr(L2, 1)}°}} \\approx {fr(EQ3, 2)}$ et ferait croire à un verre standard. La série de mesures corrige ce défaut.",
   "Ex2 Q3 : erreur fréquente")
ok(f"Pour le verre standard, on applique la loi de la réfraction avec $n_2 = {fr(INDS[0], 2)}$ et $i_1 = {cmp2}°$, puis on compare avec l’angle mesuré pour le "
   f"matériau étudié sous la même incidence : ${fr(I2MES, 1)}°$." in question(2, 4)
   and f"\\sin i_2 = \\dfrac{{{fr(n1_2, 2)} \\times \\sin {cmp2}°}}{{{fr(INDS[0], 2)}}} \\approx {fr(SSTD, 3)}\n$$\ndonc $i_2 = \\sin^{{-1}}({fr(SSTD, 3)}) \\approx "
       f"{fr(I2STD, 1)}°$." in question(2, 4)
   and f"Le verre d’indice ${fr(N2, 2)}$ dévie la lumière de ${cmp2}° - {fr(I2MES, 1)}° = {fr(cmp2 - I2MES, 1)}°$, le verre standard de ${cmp2}° - {fr(I2STD, 1)}° = "
       f"{fr(cmp2 - I2STD, 1)}°$ seulement." in question(2, 4), "Ex2 Q4 : calculs")
ok(resultat(2, 4) == f"Un verre standard donnerait $i_2 \\approx {fr(I2STD, 1)}°$, contre ${fr(I2MES, 1)}°$ pour le matériau étudié : un indice plus grand dévie "
   "davantage la lumière. C’est pourquoi un verre d’indice élevé peut être moins bombé, donc plus mince, pour la même correction.", "Ex2 Q4 : résultat")
ok(erreur(2, 4) == f"Croire qu’un indice plus grand donne un angle de réfraction plus grand. C’est l’inverse : $\\sin i_2 = \\dfrac{{\\sin {cmp2}°}}{{n}}$ diminue "
   f"quand $n$ augmente, avec $\\dfrac{{\\sin {cmp2}°}}{{{fr(INDS[0], 2)}}} \\approx {fr(SSTD, 3)}$ mais "
   f"$\\dfrac{{\\sin {cmp2}°}}{{{fr(N2, 2)}}} \\approx {fr(EQ4b, 3)}$.", "Ex2 Q4 : erreur fréquente")

# Exercice 3 : les couleurs du lustre en cristal
m3 = re.search(r"^\| Lumière \| rouge \(\$(\d+)\$ nm\) \| violet \(\$(\d+)\$ nm\) \|\n\|---\|---\|---\|\n\| Indice du cristal \| \$" + NB + r"\$ \| \$" + NB
               + r"\$ \|$", EN[3], re.M)
ok(m3 is not None, "Ex3 : tableau des indices")
lR, lV, nR, nV = (int(m3.group(1)), int(m3.group(2)), nb(m3.group(3)), nb(m3.group(4))) if m3 else (0, 0, F(1), F(1))
I3 = lire(3, r"avec un angle d’incidence de \$" + NB + r"°\$\. L’indice du cristal dépend de la couleur de la lumière :", "incidence")
air3 = lire(3, r"Données : indice de l’air \$" + NB + r"\$ ; vitesse", "indice de l’air")
c3 = lire(3, r"vitesse de la lumière dans le vide \$c = " + NB + r" \\times 10\^\{8\}\$ m/s\.", "vitesse de la lumière") * 10 ** 8
ok((nR, nV, lR, lV, I3, air3, c3) == (FIG.EX3_N_ROUGE, FIG.EX3_N_VIOLET, FIG.EX3_L_ROUGE, FIG.EX3_L_VIOLET, FIG.EX3_I1, FIG.N_AIR, FIG.C_VIDE),
   "Ex3 : données ≠ figures.py")
# cristal au plomb : indice d'environ 1,55 à 1,58 dans le visible, écart d'environ 0,025 entre le rouge (700 nm) et le violet (400 nm)
ok(F(154, 100) <= nR < nV <= F(160, 100) and F(15, 1000) <= nV - nR <= F(35, 1000) and 620 <= lR <= 750 and 380 <= lV <= 430, "Ex3 : cristal et longueurs d’onde vraisemblables")
ok("Le soleil du matin éclaire un lustre en cristal : sur les murs du salon apparaissent de petites taches colorées, du rouge au violet. Chaque pampille du lustre "
   "est un petit prisme de cristal." in EN[3], "Ex3 : situation")
vR, vV = arr(c3 / nR / 10 ** 8, 2), arr(c3 / nV / 10 ** 8, 2)
dR, dV = arr(vR * 10, 1), arr(vV * 10, 1)
n16 = arr(nR, 1)
S60 = sind(I3)
SR, SV = arr(S60 / nR, 3), arr(S60 / nV, 3)
RRx, RVx = asind(S60 / nR), asind(S60 / nV)
RR, RV = arr(RRx, 1), arr(RVx, 1)
DR, DV, EC3_ = I3 - RR, I3 - RV, RR - RV
SRAD = arr(F(math.sin(float(I3))), 3)
E34a = arr(sind(RR) / nR, 3)
E34b = arr(asind(sind(RR) / nR), 1)
E34c = arr(nR * sind(RR), 3)
for x_, d_, q_ in ((c3 / nR / 10 ** 8, 2, "Ex3 : vR"), (c3 / nV / 10 ** 8, 2, "Ex3 : vV"), (S60 / nR, 3, "Ex3 : sin iR"), (S60 / nV, 3, "Ex3 : sin iV"),
                   (RRx, 1, "Ex3 : iR"), (RVx, 1, "Ex3 : iV"), (math.sin(float(I3)), 3, "Ex3 : sinus en radians"), (sind(RR) / nR, 3, "Ex3 : erreur Q4"),
                   (asind(sind(RR) / nR), 1, "Ex3 : angle de l’erreur Q4"), (nR * sind(RR), 3, "Ex3 : sinus de sortie"), (S60, 3, "Ex3 : sin 60°")):
    marge(x_, d_, q_)
ok((vR, vV, dR, dV, SR, SV, RR, RV, DR, DV, EC3_) == (FIG.EX3_V_ROUGE, FIG.EX3_V_VIOLET, FIG.EX3_D_ROUGE_CM, FIG.EX3_D_VIOLET_CM, FIG.EX3_SIN_ROUGE, FIG.EX3_SIN_VIOLET,
                                                    FIG.EX3_R_ROUGE, FIG.EX3_R_VIOLET, FIG.EX3_DEV_ROUGE, FIG.EX3_DEV_VIOLET, FIG.EX3_ECART),
   "Ex3 : calculs de figures.py ≠ calculs refaits")
ok(dR == arr(c3 / nR * F(1, 10 ** 7), 1) and dV == arr(c3 / nV * F(1, 10 ** 7), 1) and arr(asind(SR), 1) == RR and arr(asind(SV), 1) == RV and vV < vR and RV < RR
   and DV > DR and n16 == arr(nV, 1) and SRAD < 0 and arr(asind(E34a), 1) == E34b and arr(asind(E34c), 0) == I3 and E34b < RR,
   "Ex3 : arrondis en chaîne, violet plus lent et plus dévié, indices égaux arrondis à 1,6, sinus négatif en radians, sortie à 60° aux arrondis près")
ok(f"v_{{\\text{{R}}}} = \\dfrac{{{sci(c3 / 10 ** 8)}}}{{{fr(nR, 3)}}} \\approx {sci(vR)}\\ \\text{{m/s}}" in question(3, 1)
   and f"v_{{\\text{{V}}}} = \\dfrac{{{sci(c3 / 10 ** 8)}}}{{{fr(nV, 3)}}} \\approx {sci(vV)}\\ \\text{{m/s}}" in question(3, 1), "Ex3 Q1 : calculs")
ok(resultat(3, 1) == f"Dans le cristal, le rouge va à ${sci(vR)}$ m/s et le violet à ${sci(vV)}$ m/s : le violet, d’indice plus grand, est le plus lent. En $1$ ns, "
   f"le rouge y parcourt ${fr(dR, 1)}$ cm et le violet ${fr(dV, 1)}$ cm.", "Ex3 Q1 : résultat")
ok(erreur(3, 1) == f"Arrondir l’indice trop tôt, par exemple à ${fr(n16, 1)}$ pour les deux couleurs : on trouve la même vitesse, "
   f"$\\dfrac{{{sci(c3 / 10 ** 8)}}}{{{fr(n16, 1)}}} = {fr(c3 / n16 / 10 ** 8)} \\times 10^{{8}}$ m/s, et la différence entre les couleurs disparaît. Toute la "
   f"dispersion tient dans le troisième chiffre de l’indice : il faut garder ${fr(nR, 3)}$ et ${fr(nV, 3)}$.", "Ex3 Q1 : erreur fréquente")
ok(f"$1{{,}}00 \\times \\sin {I3}° = {fr(nR, 3)} \\times \\sin i_{{\\text{{R}}}}$" in question(3, 2)
   and f"\\sin i_{{\\text{{R}}}} = \\dfrac{{{fr(air3, 2)} \\times \\sin {I3}°}}{{{fr(nR, 3)}}} \\approx {fr(SR, 3)}" in question(3, 2)
   and f"$i_{{\\text{{R}}}} = \\sin^{{-1}}({fr(SR, 3)}) \\approx {fr(RR, 1)}°$. Contrôle : ${fr(RR, 1)}° < {I3}°$, le rouge se rapproche de la normale." in question(3, 2),
   "Ex3 Q2 : calculs")
ok(resultat(3, 2) == f"Le rouge est réfracté avec un angle $i_{{\\text{{R}}}} \\approx {fr(RR, 1)}°$ : il se rapproche de la normale en entrant dans le cristal.",
   "Ex3 Q2 : résultat")
ok(erreur(3, 2) == f"Laisser la calculatrice en mode radians : elle donne alors $\\sin {I3} \\approx {fr(SRAD, 3)}$, un sinus négatif pour un angle compris entre "
   f"$0°$ et $90°$, ce qui doit alerter. En mode degrés, $\\sin {I3}° \\approx {fr(arr(S60, 3), 3)}$.", "Ex3 Q2 : erreur fréquente")
ok(f"\\sin i_{{\\text{{V}}}} = \\dfrac{{{fr(air3, 2)} \\times \\sin {I3}°}}{{{fr(nV, 3)}}} \\approx {fr(SV, 3)}\n$$\ndonc $i_{{\\text{{V}}}} = \\sin^{{-1}}({fr(SV, 3)}) "
   f"\\approx {fr(RV, 1)}°$." in question(3, 3)
   and f"Rouge : ${I3}° - {fr(RR, 1)}° = {fr(DR, 1)}°$. Violet : ${I3}° - {fr(RV, 1)}° = {fr(DV, 1)}°$. Les deux rayons s’écartent de "
       f"${fr(RR, 1)}° - {fr(RV, 1)}° = {fr(EC3_, 1)}°$." in question(3, 3), "Ex3 Q3 : calculs")
ok(resultat(3, 3) == f"Le violet est réfracté avec $i_{{\\text{{V}}}} \\approx {fr(RV, 1)}°$ : il est plus dévié que le rouge, de ${fr(DV, 1)}°$ contre ${fr(DR, 1)}°$. "
   "Les couleurs de la lumière blanche se séparent : c’est la dispersion.", "Ex3 Q3 : résultat")
ok(erreur(3, 3) == f"Croire que le rouge est le plus dévié parce que son angle de réfraction est le plus grand, ${fr(RR, 1)}° > {fr(RV, 1)}°$. La déviation se mesure "
   f"par rapport à la direction d’arrivée : ${I3}° - {fr(RV, 1)}° = {fr(DV, 1)}°$ pour le violet, plus que ${I3}° - {fr(RR, 1)}° = {fr(DR, 1)}°$ pour le rouge.",
   "Ex3 Q3 : erreur fréquente")
ok(f"À la sortie, ${fr(nR, 3)} \\times \\sin i_{{\\text{{R}}}} = {fr(air3, 2)} \\times \\sin i_3$. Or, d’après la question 2, ${fr(nR, 3)} \\times \\sin i_{{\\text{{R}}}} "
   f"= \\sin {I3}°$. Donc $\\sin i_3 = \\sin {I3}°$ et $i_3 = {I3}°$." in question(3, 4)
   and f"De même, ${fr(nV, 3)} \\times \\sin i_{{\\text{{V}}}} = \\sin {I3}°$ : le violet ressort lui aussi avec un angle de ${I3}°$, parallèle au rouge et au rayon "
       "incident." in question(3, 4), "Ex3 Q4 : sorties du rouge et du violet")
ok(resultat(3, 4) == f"Le rouge et le violet ressortent de la plaque avec le même angle, ${I3}°$, parallèles entre eux : les couleurs se superposent et la lumière "
   "reste blanche. Les faces d’une pampille ne sont pas parallèles : la seconde réfraction écarte encore les couleurs au lieu de les réunir, et des taches colorées "
   "apparaissent sur le mur.", "Ex3 Q4 : résultat")
ok(erreur(3, 4) == f"Écrire la loi à l’envers à la sortie, comme si la lumière entrait encore dans le cristal : $\\sin i_3 = \\dfrac{{\\sin {fr(RR, 1)}°}}{{{fr(nR, 3)}}} "
   f"\\approx {fr(E34a, 3)}$ et $i_3 \\approx {fr(E34b, 1)}°$. À la sortie, le milieu d’incidence est le cristal : $\\sin i_3 = {fr(nR, 3)} \\times \\sin {fr(RR, 1)}° "
   f"\\approx {fr(E34c, 3)}$, ce qui redonne ${I3}°$ aux arrondis près.", "Ex3 Q4 : erreur fréquente")

# Exercice 4 : la table de Ptolémée (type bac)
doc1_, _, reste_ = EN[4].partition("**Document 2 : la loi de la réfraction**")
doc2_, _, doc3_ = reste_.partition("**Document 3 : données**")
ok("**Document 1 : la table de Ptolémée**" in doc1_ and doc2_ != "" and doc3_ != "", "Ex4 : trois documents")
TAB = [(int(a), nb(b)) for a, b in re.findall(r"^\| \$(\d+)\$ \| \$" + NB + r"\$ \|$", doc1_, re.M)]
m4 = re.search(r"Vers l’an (\d+), à Alexandrie, l’astronome Claude Ptolémée étudie la réfraction de la lumière de l’air dans l’eau avec un disque gradué à moitié "
               r"plongé dans l’eau\.", doc1_)
an4 = int(m4.group(1)) if m4 else 0
ok("La loi $n_1 \\sin i_1 = n_2 \\sin i_2$, où les angles $i_1$ et $i_2$ sont mesurés à partir de la normale, n’a été découverte que plus de huit siècles après "
   "Ptolémée." in doc2_, "Ex4 : document 2")
m4c = re.search(r"Indice de l’air : \$" + NB + r"\$ ; indice de l’eau : \$" + NB + r"\$\.", doc3_)
nA4, nE4 = (nb(m4c.group(1)), nb(m4c.group(2))) if m4c else (F(0), F(1))
q2 = lire(4, r"2\. Calculer, avec la loi de Snell-Descartes, l’angle de réfraction pour \$i_1 = " + NB + r"°\$\.", "angle de la question 2")
q3 = lire(4, r"3\. Même question pour \$i_1 = " + NB + r"°\$\.", "angle de la question 3")
ok((TAB, an4, nA4, nE4, q2, q3) == (FIG.EX4_TABLE, FIG.EX4_AN, FIG.N_AIR, FIG.EX4_N_EAU, FIG.EX4_Q2, FIG.EX4_Q3),
   "Ex4 : données ≠ figures.py")
# la vraie table de Ptolémée (Optique, livre V, de l'air dans l'eau, vers 150) ; première description de la loi : Ibn Sahl, en 984 ; eau : 1,33
PTOLEMEE = [(10, F(8)), (20, F(31, 2)), (30, F(45, 2)), (40, F(29)), (50, F(35)), (60, F(81, 2)), (70, F(91, 2)), (80, F(50))]
IBN_SAHL = 984
ok(TAB == PTOLEMEE and an4 == 150 and IBN_SAHL - an4 > 800 and nE4 == F(133, 100) and nA4 == 1, "Ex4 : table, date et indices réels ; loi découverte plus de huit siècles après")
T = dict(TAB)
(a0, b0), (a1, b1), (a7, b7) = TAB[0], TAB[1], TAB[-1]
qf, q1_, ql = F(a0) / b0, arr(F(a1) / b1, 2), F(a7) / b7
P64 = a7 * b0 / a0
SQ2 = arr(sind(q2) / nE4, 3)
IQ2x = asind(sind(q2) / nE4)
IQ2 = arr(IQ2x, 1)
EC2 = T[q2] - IQ2
E42 = arr(F(q2) / nE4, 1)
SQ3 = arr(sind(q3) / nE4, 4)
IQ3 = arr(asind(sind(q3) / nE4), 1)
EC3 = T[q3] - IQ3
NT = arr(sind(q3) / sind(T[q3]), 2)
SQ3c = arr(sind(q3) / nE4, 2)
E43 = arr(asind(SQ3c), 1)
DIFF = [TAB[0][1]] + [TAB[j][1] - TAB[j - 1][1] for j in range(1, len(TAB))]
PAS = DIFF[0] - DIFF[1]
a6 = TAB[-2][0]
ae4 = lire(4, r"Pour \$i_1 = " + NB + r"°\$, la loi donne \$\\sin i_2", "angle de l’erreur fréquente", erreur(4, 4))
SQ4 = arr(sind(ae4) / nE4, 3)
IQ4 = arr(asind(sind(ae4) / nE4), 1)
LOI = {a: asind(sind(a) / nE4) for a, _ in TAB}
for x_, d_, q_ in ((F(a1) / b1, 2, "Ex4 : erreur Q1"), (sind(q2) / nE4, 3, "Ex4 : sin à 60°"), (IQ2x, 1, "Ex4 : angle à 60°"), (F(q2) / nE4, 1, "Ex4 : erreur Q2"),
                   (sind(q3) / nE4, 4, "Ex4 : sin à 80°"), (asind(sind(q3) / nE4), 1, "Ex4 : angle à 80°"), (sind(q3) / sind(T[q3]), 2, "Ex4 : indice de la table"),
                   (asind(SQ3c), 1, "Ex4 : erreur Q3"), (sind(ae4) / nE4, 3, "Ex4 : sin de l’erreur Q4"), (asind(sind(ae4) / nE4), 1, "Ex4 : angle de l’erreur Q4")):
    marge(x_, d_, q_)
ok((SQ2, IQ2, SQ3, IQ3, EC2, EC3, NT, DIFF) == (FIG.EX4_SIN_Q2, FIG.EX4_I2_Q2, FIG.EX4_SIN_Q3, FIG.EX4_I2_Q3, FIG.EX4_ECART_Q2, FIG.EX4_ECART_Q3, FIG.EX4_N_TABLE_80,
                                                FIG.EX4_DIFF), "Ex4 : calculs de figures.py ≠ calculs refaits")
ok(arr(asind(SQ2), 1) == IQ2 and arr(asind(SQ3), 1) == IQ3 and arr(asind(arr(sind(q3) / nE4, 3)), 1) != IQ3 and E43 != IQ3 and arr(asind(SQ4), 1) == IQ4,
   "Ex4 : arrondis en chaîne ; à 80°, un sinus à trois chiffres ne suffit plus")
ok(all(DIFF[j] - DIFF[j + 1] == PAS for j in range(len(DIFF) - 1)) and PAS == F(1, 2) and all(abs(b - LOI[a]) < 1 for a, b in TAB if a <= a6)
   and T[q3] - LOI[q3] > 2 and 0 < EC2 < 1 and EC3 > 4 * EC2 and qf < ql and P64 > b7 and q3 == a7 and q2 in T and a6 in T and ae4 in T and ae4 not in (q2, q3),
   "Ex4 : écarts réguliers de 0,5°, table à moins de 1° de la loi jusqu’à 70°, écart de plus de 2° à 80°, angles non proportionnels")
ok(f"$\\dfrac{{{a0}}}{{{fr(b0)}}} = {fr(qf, 2)}$." in question(4, 1)
   and f"$\\dfrac{{{a7}}}{{{fr(b7)}}} = {fr(ql)}$ : le quotient passe de ${fr(qf, 2)}$ à ${fr(ql)}$, il n’est pas constant." in question(4, 1), "Ex4 Q1 : calculs")
ok(resultat(4, 1) == f"Les angles ne sont pas proportionnels : si $i_2$ l’était, on lirait ${a7} \\times \\dfrac{{{fr(b0)}}}{{{a0}}} = {fr(P64)}°$ pour $i_1 = {a7}°$, et "
   f"non ${fr(b7)}°$. Dans la table, $i_2$ augmente de moins en moins vite.", "Ex4 Q1 : résultat")
ok(erreur(4, 1) == f"Ne regarder que les premières lignes : $\\dfrac{{{a0}}}{{{fr(b0)}}} = {fr(qf, 2)}$ et $\\dfrac{{{a1}}}{{{fr(b1, 1)}}} \\approx {fr(q1_, 2)}$ "
   f"semblent proches. Il faut tester toute la table : aux grands angles, $\\dfrac{{{a7}}}{{{fr(b7)}}} = {fr(ql)}$.", "Ex4 Q1 : erreur fréquente")
ok(f"On applique la loi de la réfraction de l’air ($n_1 = {fr(nA4, 2)}$) vers l’eau ($n_2 = {fr(nE4, 2)}$), calculatrice en mode degrés" in question(4, 2)
   and f"\\sin i_2 = \\dfrac{{{fr(nA4, 2)} \\times \\sin {q2}°}}{{{fr(nE4, 2)}}} \\approx {fr(SQ2, 3)}" in question(4, 2)
   and f"$i_2 = \\sin^{{-1}}({fr(SQ2, 3)}) \\approx {fr(IQ2, 1)}°$. La table donne ${fr(T[q2], 1)}°$ : l’écart n’est que de ${fr(T[q2], 1)}° - {fr(IQ2, 1)}° = "
       f"{fr(EC2, 1)}°$." in question(4, 2), "Ex4 Q2 : calculs")
ok(resultat(4, 2) == f"La loi de Snell-Descartes donne $i_2 \\approx {fr(IQ2, 1)}°$ pour $i_1 = {q2}°$, à ${fr(EC2, 1)}°$ seulement de la valeur de Ptolémée, "
   f"${fr(T[q2], 1)}°$ : à cet angle, sa table reste précise.", "Ex4 Q2 : résultat")
ok(erreur(4, 2) == f"Diviser l’angle par l’indice : $\\dfrac{{{q2}}}{{{fr(nE4, 2)}}} \\approx {fr(E42, 1)}$, loin des ${fr(T[q2], 1)}°$ de la table. La loi relie les "
   "**sinus** des angles, pas les angles eux-mêmes.", "Ex4 Q2 : erreur fréquente")
ok(f"\\sin i_2 = \\dfrac{{{fr(nA4, 2)} \\times \\sin {q3}°}}{{{fr(nE4, 2)}}} \\approx {fr(SQ3, 4)}\n$$\ndonc $i_2 = \\sin^{{-1}}({fr(SQ3, 4)}) \\approx {fr(IQ3, 1)}°$. La "
   f"table donne ${fr(T[q3])}°$ : l’écart vaut ${fr(T[q3])}° - {fr(IQ3, 1)}° = {fr(EC3, 1)}°$." in question(4, 3)
   and f"n_{{\\text{{eau}}}} = \\dfrac{{\\sin {q3}°}}{{\\sin {fr(T[q3])}°}} \\approx {fr(NT, 2)}\n$$\nau lieu de ${fr(nE4, 2)}$." in question(4, 3), "Ex4 Q3 : calculs")
ok(resultat(4, 3) == f"Pour $i_1 = {q3}°$, la loi prévoit $i_2 \\approx {fr(IQ3, 1)}°$ ; la table donne ${fr(T[q3])}°$, trop grand de ${fr(EC3, 1)}°$, ce qui "
   f"correspondrait à un indice de l’eau de ${fr(NT, 2)}$ seulement. Aux grands angles, la table s’écarte nettement de la réalité.", "Ex4 Q3 : résultat")
ok(erreur(4, 3) == f"Arrondir le sinus trop tôt : avec ${fr(SQ3c, 2)}$, on trouve $\\sin^{{-1}}({fr(SQ3c, 2)}) \\approx {fr(E43, 1)}°$ au lieu de ${fr(IQ3, 1)}°$. Il "
   f"faut garder quatre chiffres, ${fr(SQ3, 4)}$, avant de chercher l’angle.", "Ex4 Q3 : erreur fréquente")
prec_ = [F(0)] + [b for _, b in TAB[:-1]]
ok(" ; ".join(f"${fr(b)} - {fr(p)} = {fr(d)}$" for (_, b), p, d in zip(TAB, prec_, DIFF)) + "." in question(4, 4)
   and f"Chaque écart vaut ${fr(PAS)}°$ de moins que le précédent, de ${fr(DIFF[0])}°$ à ${fr(DIFF[-1])}°$, sans aucune irrégularité." in question(4, 4),
   "Ex4 Q4 : écarts")
ok(resultat(4, 4) == f"Les écarts diminuent exactement de ${fr(PAS)}°$ à chaque ligne. Une régularité aussi parfaite est très improbable pour des mesures : Ptolémée a "
   f"sans doute mesuré quelques valeurs, puis complété sa table par le calcul, ce qui peut expliquer l’écart de ${fr(EC3, 1)}°$ trouvé à ${q3}°$.", "Ex4 Q4 : résultat")
ok(erreur(4, 4) == f"Conclure que toute la table est fausse : jusqu’à ${a6}°$, elle reste à moins de $1°$ de la loi. Pour $i_1 = {ae4}°$, la loi donne "
   f"$\\sin i_2 = \\dfrac{{\\sin {ae4}°}}{{{fr(nE4, 2)}}} \\approx {fr(SQ4, 3)}$, donc $i_2 \\approx {fr(IQ4, 1)}°$, contre ${fr(T[ae4], 1)}°$ dans la table.",
   "Ex4 Q4 : erreur fréquente")


# textes figés : méthodes, titres des étapes et questions posées
METHODES = [
    'L’angle d’incidence se mesure entre le rayon et la **normale**, la droite perpendiculaire à la surface au point d’incidence $I$. La normale fait $90°$ avec la surface : l’angle avec la normale et l’angle avec la surface se complètent jusqu’à $90°$.',
    'D’après la loi de Snell-Descartes pour la réflexion, le rayon réfléchi repart dans le même milieu, de l’autre côté de la normale, avec un angle de réflexion égal à l’angle d’incidence : $r = i_1$.',
    'La loi de Snell-Descartes pour la réfraction s’écrit $n_1 \\sin i_1 = n_2 \\sin i_2$, avec $n_1$ l’indice du milieu d’où vient la lumière (l’air) et $n_2$ celui du milieu où elle entre (la glace). On isole $\\sin i_2$, puis on trouve $i_2$ avec la touche $\\sin^{-1}$, calculatrice en mode degrés.',
    'L’indice d’un milieu compare la vitesse de la lumière dans le vide à sa vitesse dans le milieu : $n = \\dfrac{c}{v}$, donc $v = \\dfrac{c}{n}$. Plus l’indice est grand, plus la lumière est lente.',
    'De l’air ($n_1 = 1{,}00$) vers le matériau d’indice $n$, la loi s’écrit $1{,}00 \\times \\sin i_1 = n \\times \\sin i_2$, donc $\\dfrac{\\sin i_1}{\\sin i_2} = n$. Si la loi est vraie, ce quotient est le même pour toutes les mesures. On calcule les sinus, calculatrice en mode degrés.',
    'La loi est vérifiée si $\\sin i_1$ est proportionnel à $\\sin i_2$ : les quotients sont égaux aux erreurs de mesure près, et les points de coordonnées $(\\sin i_2 \\,;\\, \\sin i_1)$ sont alignés sur une droite qui passe par l’origine. L’indice est la valeur commune des quotients : on prend leur moyenne.',
    'On compare l’indice mesuré aux indices du document, en tenant compte de l’écart entre les mesures : le bon verre est celui dont l’indice est compatible avec tous les quotients.',
    'Pour le verre standard, on applique la loi de la réfraction avec $n_2 = 1{,}50$ et $i_1 = 70°$, puis on compare avec l’angle mesuré pour le matériau étudié sous la même incidence : $34{,}0°$.',
    'Dans un milieu d’indice $n$, la lumière se propage à $v = \\dfrac{c}{n}$. Ici, l’indice dépend de la couleur : chaque couleur a sa propre vitesse dans le cristal.',
    'On applique la loi de la réfraction de l’air vers le cristal, avec l’indice du **rouge** : $1{,}00 \\times \\sin 60° = 1{,}555 \\times \\sin i_{\\text{R}}$, calculatrice en mode degrés.',
    'Même calcul avec l’indice du violet. La **déviation** d’un rayon est l’angle entre sa direction d’arrivée et sa nouvelle direction : à l’entrée du cristal, elle vaut $60° - i_2$. La couleur la plus déviée est celle dont l’angle de réfraction est le plus petit.',
    'Dans une plaque à faces parallèles, les deux normales sont parallèles : un rayon atteint la seconde face avec un angle d’incidence égal à son angle de réfraction à l’entrée. On applique la loi de la réfraction à la sortie, du cristal vers l’air, en appelant $i_3$ l’angle de sortie.',
    'Deux grandeurs sont proportionnelles si leur quotient est toujours le même. On calcule $\\dfrac{i_1}{i_2}$ pour la première et pour la dernière ligne de la table.',
    'On applique la loi de la réfraction de l’air ($n_1 = 1{,}00$) vers l’eau ($n_2 = 1{,}33$), calculatrice en mode degrés, puis on compare le résultat à la valeur de la table.',
    'Même calcul pour $i_1 = 80°$. Pour l’indice, on applique la loi aux valeurs de la table : $n_{\\text{eau}} = \\dfrac{\\sin i_1}{\\sin i_2}$ avec $i_1 = 80°$ et $i_2 = 50°$.',
    'On calcule l’écart entre deux valeurs successives de $i_2$, en partant de $i_2 = 0°$ pour $i_1 = 0°$. Des mesures réelles comportent toujours de petites erreurs, qui rendent ces écarts un peu irréguliers.',
]
TITRES_ETAPES = [
    'Tracer la normale en I',
    'Calculer l’angle avec la normale',
    'Appliquer la loi de la réflexion',
    'Placer le rayon réfléchi',
    'Isoler le sinus de l’angle de réfraction',
    'En déduire l’angle',
    'Isoler la vitesse',
    'Calculer',
    'Calculer le premier quotient',
    'Faire de même pour les autres mesures',
    'Comparer les quotients',
    'Calculer la moyenne',
    'Situer les mesures',
    'Écarter les autres verres',
    'Calculer l’angle pour le verre standard',
    'Comparer les déviations',
    'La lumière rouge',
    'La lumière violette',
    'Isoler le sinus',
    'En déduire l’angle',
    'L’angle du violet',
    'Comparer les déviations',
    'La sortie du rouge',
    'La sortie du violet',
    'Première ligne',
    'Dernière ligne',
    'Calculer le sinus',
    'En déduire l’angle et comparer',
    'L’angle prévu par la loi',
    'L’indice que donnerait la table',
    'Calculer les écarts',
    'Observer la suite des écarts',
]
QUESTIONS_POSEES = [
    '1. Calculer l’angle d’incidence $i_1$ du faisceau.',
    '2. Quel est l’angle de réflexion $r$ ? Justifier.',
    '3. Calculer l’angle de réfraction $i_2$ dans la glace, au dixième de degré.',
    '4. Calculer la vitesse $v$ de la lumière dans la glace.',
    '1. Calculer, pour chaque mesure, le quotient $\\dfrac{\\sin i_1}{\\sin i_2}$, arrondi au centième.',
    '2. La loi de Snell-Descartes est-elle vérifiée ? En déduire l’indice $n$ du matériau.',
    '3. Quel verre le laboratoire contrôle-t-il ?',
    '4. Sous une incidence de $70°$, quel angle de réfraction donnerait un verre standard ? Comparer avec le matériau étudié.',
    '1. Calculer la vitesse de la lumière rouge et celle de la lumière violette dans le cristal. Laquelle est la plus lente ?',
    '2. Calculer l’angle de réfraction $i_{\\text{R}}$ du rouge, au dixième de degré.',
    '3. Calculer l’angle de réfraction $i_{\\text{V}}$ du violet. Quelle couleur est la plus déviée ?',
    '4. Une plaque de cristal à faces parallèles reçoit la même lumière blanche, sous la même incidence. Montrer que le rouge et le violet en ressortent avec le même angle, puis expliquer pourquoi les pampilles sont taillées en prismes.',
    '1. Les angles de réfraction de la table sont-ils proportionnels aux angles d’incidence ?',
    '2. Calculer, avec la loi de Snell-Descartes, l’angle de réfraction pour $i_1 = 70°$. Comparer avec la table.',
    '3. Même question pour $i_1 = 80°$. Quel indice de l’eau la valeur de la table donnerait-elle ?',
    '4. Calculer l’écart entre deux valeurs successives de $i_2$ dans la table. Que peut-on en déduire sur la façon dont Ptolémée a construit sa table ?',
]
ok(re.findall(r"^::: methode\n(.*?)\n:::", CORPS, re.S | re.M) == METHODES, "méthodes ≠ attendues")
ok(re.findall(r"^::: etape (.*)$", CORPS, re.M) == TITRES_ETAPES, "titres des étapes ≠ attendus")
ok(re.findall(r"^(\d+\. .*)$", CORPS, re.M) == QUESTIONS_POSEES, "questions posées ≠ attendues")
ok(len(METHODES) == len(QUESTIONS_POSEES) == 16 and len(TITRES_ETAPES) == 32, "16 méthodes, 32 étapes, 16 questions")


# grandeurs nommées : leur valeur dans chaque question, relue dans chaque relation qui les cite (hors erreur fréquente)
def G_(v, u=None):
    if u is None:
        return Grandeur(F(v), F(v), None)
    fac, d = UNITES[u]
    return Grandeur(F(v) * fac, F(v), d)


VALEURS = {
    (1, 1): {"i1": G_(I1_1, "deg")},
    (1, 2): {"r": G_(I1_1, "deg"), "i1": G_(I1_1, "deg")},
    (1, 3): {"i1": G_(I1_1, "deg"), "i2": G_(I2x_1, "deg"), "nair": G_(nair1), "nglace": G_(ng1)},
    (1, 4): {"nglace": G_(ng1), "c": G_(c1, "mpars"), "v": G_(c1 / ng1, "mpars")},
    (2, 1): {},
    (2, 2): {"n": G_(N2)},
    (2, 3): {},
    (2, 4): {"n2": G_(INDS[0]), "i1": G_(cmp2, "deg")},
    (3, 1): {"vR": G_(c3 / nR, "mpars"), "vV": G_(c3 / nV, "mpars")},
    (3, 2): {"iR": G_(RRx, "deg")},
    (3, 3): {"iV": G_(RVx, "deg")},
    (3, 4): {"iR": G_(RRx, "deg"), "iV": G_(RVx, "deg"), "i3": G_(I3, "deg")},
    (4, 1): {},
    (4, 2): {"i1": G_(q2, "deg"), "i2": G_(IQ2x, "deg"), "n1": G_(nA4), "n2": G_(nE4)},
    (4, 3): {"i1": G_(q3, "deg"), "neau": G_(sind(q3) / sind(T[q3]))},
    (4, 4): {},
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


CONVERSIONS = [(1, None), (100, None), (90, "deg")]
NOMBRES = {
    1: deux((surf1, "deg"), (nair1, None), (ng1, None), (c1, "mpars"), (I1_1, "deg"), (E1_1, None), (SIN2_1, None), (I2_1, "deg"), (E1_3, None),
            (V1 * 10 ** 8, "mpars"), (DGL, "cm"), (DAIR, "cm"), (1, "ns"), (E1_4, "mpars")),
    2: deux(*[(a, "deg") for a in I1s], *[(b, "deg") for b in I2s], *[(n, None) for n in INDS], *[(s, None) for s in S1 + S2 + Q2_], (lect2, "deg"), (n1_2, None),
            (N2, None), (len(Q2_), None), (sum(Q2_), None), (SPREAD, None), (REL2, None), (GAP1, None), (GAP2, None), (L2, "deg"), (EQ3, None), (cmp2, "deg"),
            (SSTD, None), (I2STD, "deg"), (cmp2 - I2MES, "deg"), (cmp2 - I2STD, "deg"), (EQ4b, None), (EQ1a, None), (EQ1b, None)),
    3: deux((lR, "nm"), (lV, "nm"), (nR, None), (nV, None), (I3, "deg"), (air3, None), (c3, "mpars"), (vR * 10 ** 8, "mpars"), (vV * 10 ** 8, "mpars"), (1, "ns"),
            (dR, "cm"), (dV, "cm"), (n16, None), (c3 / n16, "mpars"), (SR, None), (SV, None), (RR, "deg"), (RV, "deg"), (-SRAD, None), (0, "deg"),
            (arr(S60, 3), None), (DR, "deg"), (DV, "deg"), (EC3_, "deg"), (E34a, None), (E34b, "deg"), (E34c, None)),
    4: deux((an4, None), *[(a, "deg") for a, _ in TAB], *[(b, "deg") for _, b in TAB], (nA4, None), (nE4, None), (qf, None),
            (ql, None), (P64, "deg"), (q1_, None), (SQ2, None), (IQ2, "deg"), (EC2, "deg"), (E42, None), (SQ3, None), (IQ3, "deg"), (EC3, "deg"), (NT, None),
            (SQ3c, None), (E43, "deg"), *[(d, "deg") for d in DIFF], (0, "deg"), (PAS, "deg"), (1, "deg"), (SQ4, None), (IQ4, "deg")),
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


LUS_MIN = {1: 50, 2: 126, 3: 87, 4: 133}
for k in sorted(EN):
    lus_ = inventaire(EN[k] + CO[k], NOMBRES[k], f"Ex{k}")
    ok(lus_ >= LUS_MIN[k], f"Ex{k} : {lus_} nombres relus")
ok(inventaire(RAPPEL, deux((c1, "mpars"), (1, None)), "rappel du cours") >= 3, "rappel du cours : nombres relus")
# grandeurs écrites dans les corrigés : seulement celles dont la dimension est connue
for k in sorted(CO):
    for g_ in re.findall(r"(?<![\\\w{])([A-Za-z](?:_\{?\\?\w+(?:\{\w+\})?\}?)?'?)(?:\^2)?\s*&?=", CO[k]):
        ok(norm(g_).strip() in SYMB_DIM, f"Ex{k} : grandeur inconnue {g_}")
# classes citées : la Seconde seulement
for champ in ("titre", "titreSeo", "titreCourt", "description", "chapo", "resume", "theme"):
    classes = re.findall(r"\b(Seconde|2de|Première|1re|Terminale|Tle|\de)\b", INFO[champ])
    ok(set(classes) <= {"Seconde", "2de"}, f"{champ} : classes citées {classes}")
LIENS = ("Les [unités du Système international et constantes physiques](/ressources-gratuites/physique-chimie/unites-si-constantes-physiques/) donnent la valeur "
         "exacte de la vitesse de la lumière dans le vide, et les [exercices corrigés sur la vitesse](/ressources-gratuites/exercices-corriges-physique-chimie/vitesse-4e/) "
         "reprennent la relation entre distance, durée et vitesse.")
ok(LIENS in CORPS, "paragraphe des liens : texte des liens")
# (hors adresses des liens, et « Première ligne » de la table de Ptolémée)
ok(set(re.findall(r"\b(Seconde|2de|Première(?! ligne)|1re|Terminale|Tle|\de)\b", re.sub(r"\]\([^)]*\)", "]", CORPS))) <= {"Seconde"},
   "classes citées dans la page")
# noms des angles : i1 pour l'incidence, r pour la réflexion, i2 pour la réfraction ; en-têtes des deux tableaux de mesures
# (exercice 3 : i_R pour le rouge, i_V pour le violet)
for nom_, sym_, permis_ in (("d’incidence", "i_1", set()), ("de réflexion", "r", set()), ("de réfraction", "i_2", {"i_{\\text{R}}", "i_{\\text{V}}"})):
    trouves_ = re.findall(rf"angles? {nom_} \$([^$]+)\$", CORPS)
    ok(sym_ in trouves_ and set(trouves_) <= {sym_} | permis_, f"angle {nom_} noté autrement que ${sym_}$ ({trouves_})")
ok(re.findall(r"^\| \$[^$]+\$ \(°\) \| \$[^$]+\$ \(°\) \|$", CORPS, re.M) == ["| $i_1$ (°) | $i_2$ (°) |"] * 2, "en-têtes des tableaux de mesures")
# la loi toujours écrite « n₁ sin i₁ = n₂ sin i₂ », les angles mesurés à partir de la normale, la calculatrice en degrés
ok(CORPS.count("n_1 \\sin i_1 = n_2 \\sin i_2") == 3 and "n_2 \\sin i_2 = n_1 \\sin i_1" not in CORPS and CORPS.count("mode degrés") >= 4,
   "loi de Snell-Descartes toujours écrite dans le même sens ; calculatrice en mode degrés")
ok("un sinus plus grand que $1$, ce qui est impossible" in CORPS and "un sinus négatif pour un angle compris entre $0°$ et $90°$" in CORPS
   and "plus que la vitesse de la lumière dans le vide, ce qui est impossible" in CORPS, "erreurs repérées par un résultat impossible")


# ---------------------------------------------------------------- 3. Schémas
NBX = r"(-?\d+(?:\.\d+)?)"
NBC = r"(?:-?\d+(?:\.\d+)?)"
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


def noeuds(c_):
    return [(o, float(x), float(y), t) for o, x, y, t in re.findall(rf"\\node\[([^\]]*)\] at {PT} \{{(.*)\}};$", c_, re.M)]


def noeud(c_, texte, rang=0):
    res = [n_ for n_ in noeuds(c_) if n_[3] == texte]
    ok(len(res) > rang, f"texte « {texte} » : {len(res)} fois")
    return res[rang] if len(res) > rang else ("", 0.0, 0.0, "")


def direction(p, q):
    return math.degrees(math.atan2(q[1] - p[1], q[0] - p[0])) % 360


def ecart_dir(a, b):
    e = (a - b) % 360
    return min(e, 360 - e)


def a_la_normale(d_rayon, d_normale):
    """Angle (entre 0 et 90°) d'une direction avec la droite normale."""
    e = ecart_dir(d_rayon, d_normale)
    return min(e, 180 - e)


def rayons(c_, coul):
    """Rayons lumineux de couleur coul : segments sans la demi-flèche."""
    return [(x1, y1, x2, y2) for o, x1, y1, x2, y2 in segments(c_) if o.startswith(coul + ", line width=") and "Stealth" not in o]


def fleches(c_, coul):
    return [(x1, y1, x2, y2) for o, x1, y1, x2, y2 in segments(c_) if o.startswith(coul + ", line width=") and "Stealth" in o]


def au_point(c_, coul, I):
    """Rayons qui arrivent en I (direction de I vers leur source) ou qui en partent (direction de propagation)."""
    res = []
    for x1, y1, x2, y2 in rayons(c_, coul):
        if proche(x2, I[0]) and proche(y2, I[1]):
            res.append(("arrive", direction(I, (x1, y1)), (x1, y1)))
        elif proche(x1, I[0]) and proche(y1, I[1]):
            res.append(("part", direction(I, (x2, y2)), (x2, y2)))
    return res


def normales(c_):
    return [(x1, y1, x2, y2) for o, x1, y1, x2, y2 in segments(c_) if o == "otMuted, line width=0.8pt, dash pattern=on 3pt off 2pt"]


def normale_en(c_, I):
    """Direction (vers le haut ou la droite) des normales en pointillés qui passent par I."""
    res = []
    for x1, y1, x2, y2 in normales(c_):
        if abs((x2 - x1) * (I[1] - y1) - (y2 - y1) * (I[0] - x1)) < 0.004 * math.hypot(x2 - x1, y2 - y1) \
                and min(x1, x2) - 0.003 <= I[0] <= max(x1, x2) + 0.003 and min(y1, y2) - 0.003 <= I[1] <= max(y1, y2) + 0.003:
            res.append(direction((x1, y1), (x2, y2)))
    return res


def arcs(c_):
    """Arcs d'angle : (couleur, centre x, centre y, angle de départ, angle d'arrivée, rayon)."""
    res = []
    for o, x, y, a1, a2, r in re.findall(rf"\\draw\[({OPT})\] {PT} arc\[start angle={NBX}, end angle={NBX}, radius={NBX}\];", c_):
        x, y, a1, a2, r = map(float, (x, y, a1, a2, r))
        res.append((o.split(",")[0], x - r * math.cos(math.radians(a1)), y - r * math.sin(math.radians(a1)), a1, a2, r))
    return res


def arcs_en(c_, I):
    return sorted([(o, round(a1 % 360, 2), round(a2 % 360, 2)) for o, x, y, a1, a2, r in arcs(c_) if proche(x, I[0], 0.004) and proche(y, I[1], 0.004)])


def meme_arcs(c_, I, attendus, quoi):
    vus = arcs_en(c_, I)
    att = sorted([(o, round(a1 % 360, 2), round(a2 % 360, 2)) for o, a1, a2 in attendus])
    ok(len(vus) == len(att) and all(v[0] == a[0] and ecart_dir(v[1], a[1]) < 0.02 and ecart_dir(v[2], a[2]) < 0.02 for v, a in zip(vus, att)),
       f"{quoi} : arcs d’angle {vus} ≠ {att}")


def verifie_dioptre(c_, I, quoi, coul_in, i1, sorties, normale_attendue=90, haut=True):
    """En I : un rayon incident venant du côté de l'air (au-dessus si haut), à i1 de la normale ; puis les rayons qui partent
    (couleur, angle à la normale, « air » ou « milieu ») ; la normale passe par I, perpendiculaire à la surface."""
    n_ = normale_en(c_, I)
    ok(len(n_) == 1 and a_la_normale(n_[0], normale_attendue) < 0.05, f"{quoi} : normale en I ({n_})")
    nd = normale_attendue
    inc = [r for r in au_point(c_, coul_in, I) if r[0] == "arrive"]
    ok(len(inc) == 1, f"{quoi} : un rayon incident en I")
    if inc:
        ok(abs(a_la_normale(inc[0][1], nd) - float(i1)) < 0.05 and ecart_dir(inc[0][1], nd) < 90, f"{quoi} : rayon incident à {fr(i1, 1)}° de la normale, côté air")
    for coul, ang, cote_ in sorties:
        par = [r for r in au_point(c_, coul, I) if r[0] == "part"]
        ok(any(abs(a_la_normale(r[1], nd) - float(ang)) < 0.05 and ((ecart_dir(r[1], nd) < 90) == (cote_ == "air")) for r in par),
           f"{quoi} : rayon {coul} à {fr(ang, 1)}° de la normale, côté {cote_}")
        if inc and cote_ == "milieu":        # le rayon réfracté passe de l'autre côté de la normale
            ok(any(((inc[0][2][0] - I[0]) * (r[2][0] - I[0]) + (inc[0][2][1] - I[1]) * (r[2][1] - I[1])) < 0 for r in par if abs(a_la_normale(r[1], nd) - float(ang)) < 0.05),
               f"{quoi} : rayon {coul} de l’autre côté de la normale")
    for coul in {coul_in} | {s[0] for s in sorties}:          # flèches dans le sens de propagation
        for x1, y1, x2, y2 in fleches(c_, coul):
            ok(any(proche(x1, r[0]) and proche(y1, r[1]) and proche(x2, (r[0] + r[2]) / 2) and proche(y2, (r[1] + r[3]) / 2) for r in rayons(c_, coul)),
               f"{quoi} : flèche du rayon {coul} au milieu du rayon, dans le sens de propagation")


TEXTES = {
    'faisceau-laser-sur-la-glace': ['glace : $n_{\\text{glace}} = 1{,}31$', '$I$', '$35°$', 'air : $n_{\\text{air}} = 1{,}00$'],
    'angle-d-incidence-55': ['glace : $n_{\\text{glace}} = 1{,}31$', '$I$', 'normale', 'air : $n_{\\text{air}} = 1{,}00$', '$35°$', '$i_1$',
                             '$i_1 = 90° - 35° = 55°$'],
    'rayon-reflechi-55': ['glace : $n_{\\text{glace}} = 1{,}31$', '$I$', 'normale', 'air : $n_{\\text{air}} = 1{,}00$', '$i_1 = 55°$', '$r = 55°$',
                          '$r = i_1 = 55°$'],
    'rayon-refracte-dans-la-glace': ['glace : $n_{\\text{glace}} = 1{,}31$', '$I$', 'normale', 'air : $n_{\\text{air}} = 1{,}00$', '$i_1 = 55°$',
                                     '$i_2 \\approx 38{,}7°$', '$\\sin i_2 = \\dfrac{\\sin 55°}{1{,}31} \\approx 0{,}625$'],
    'lumiere-en-1-ns-air-et-glace': ['air', '$30{,}0$ cm', 'glace', '$22{,}9$ cm', 'distance parcourue par la lumière en $1$ ns',
                                     '$v = \\dfrac{c}{n} = \\dfrac{3{,}00 \\times 10^{8}}{1{,}31} \\approx 2{,}29 \\times 10^{8}$ m/s'],
    'mesure-sur-le-materiau-du-verre': ['$i_1$', '$i_2$', 'disque gradué', 'demi-disque taillé', 'dans le matériau', 'air'],
    'sinus-lus-sur-un-cercle': ['$\\sin 45° \\approx 0{,}707$', '$\\sin 25{,}0° \\approx 0{,}423$', 'air', 'verre', 'cercle de rayon 1'],
    'droite-sin-i1-en-fonction-de-sin-i2': ['$0{,}1$', '$0{,}2$', '$0{,}3$', '$0{,}4$', '$0{,}5$', '$0{,}6$', '$0{,}2$', '$0{,}4$', '$0{,}6$',
                                            '$0{,}8$', '$1$', '$0$', '$\\sin i_2$', '$\\sin i_1$', 'pente : $n \\approx 1{,}67$'],
    'indices-des-verres-de-lunettes': ['$1{,}50$', '$1{,}60$', '$1{,}67$', '$1{,}74$', 'mesures : de $1{,}66$ à $1{,}68$', 'indice'],
    'deux-verres-a-70': ['$70°$', '$38{,}8°$', '$n = 1{,}50$', '$70°$', '$34{,}0°$', '$n = 1{,}67$'],
    'lumiere-blanche-sur-une-pampille': ['$60°$', 'lumière blanche', 'pampille en cristal', '$I$'],
    'rouge-et-violet-en-1-ns': ['dans le vide', '$30{,}0$ cm', 'rouge, dans le cristal', '$19{,}3$ cm', 'violet, dans le cristal', '$19{,}0$ cm',
                                'distance parcourue par la lumière en $1$ ns'],
    'refraction-du-rouge': ['cristal', 'air', '$60°$', '$33{,}8°$', '$\\sin i_2 = \\dfrac{\\sin 60°}{1{,}555} \\approx 0{,}557$'],
    'ecart-entre-rouge-et-violet': ['$32°$', '$33°$', '$34°$', '$35°$', 'violet : $33{,}2°$', 'rouge : $33{,}8°$', 'écart : $0{,}6°$',
                                    'angle de réfraction', 'déviation du violet : $60° - 33{,}2° = 26{,}8°$',
                                    'déviation du rouge : $60° - 33{,}8° = 26{,}2°$'],
    'lame-a-faces-paralleles': ['$60°$', '$60°$', 'lame à faces parallèles', 'rouge et violet'],
    'disque-gradue-de-ptolemee': ['$i_1$', '$i_2$', 'air', 'eau', 'disque gradué'],
    'angles-non-proportionnels': ['$10$', '$20$', '$30$', '$40$', '$50$', '$60$', '$70$', '$80$', '$90$', '$10$', '$20$', '$30$', '$40$', '$50$',
                                  '$60$', '$70$', '$i_1$ (°)', '$i_2$ (°)', 'si proportionnel : $64°$', 'table : $50°$'],
    'table-et-loi-a-70': ['$10$', '$20$', '$30$', '$40$', '$50$', '$60$', '$70$', '$80$', '$90$', '$10$', '$20$', '$30$', '$40$', '$50$', '$60$',
                          '$i_1$ (°)', '$i_2$ (°)', 'table : $45{,}5°$', 'loi : $45{,}0°$', 'loi de Snell-Descartes, $n = 1{,}33$',
                          'table de Ptolémée'],
    'table-et-loi-a-80': ['$10$', '$20$', '$30$', '$40$', '$50$', '$60$', '$70$', '$80$', '$90$', '$10$', '$20$', '$30$', '$40$', '$50$', '$60$',
                          '$i_1$ (°)', '$i_2$ (°)', 'table : $50°$', 'loi : $47{,}8°$', 'loi de Snell-Descartes, $n = 1{,}33$', 'table de Ptolémée'],
    'ecarts-successifs-de-la-table': ['$8$', '$10°$', '$7{,}5$', '$20°$', '$7$', '$30°$', '$6{,}5$', '$40°$', '$6$', '$50°$', '$5{,}5$', '$60°$',
                                      '$5$', '$70°$', '$4{,}5$', '$80°$', 'ligne de la table : $i_1$',
                                      'écart entre deux valeurs successives de $i_2$ (en °)', 'il diminue de $0{,}5°$ à chaque ligne'],
    'carte-exercices-refraction': ['Réfraction', 'Exercices corrigés · Seconde', 'La sculpture de glace', 'Les verres de lunettes amincis',
                                   'Les couleurs du lustre en cristal', 'Type bac : la table de Ptolémée'],
}
ok(list(TEXTES) == noms_fig, "figures : liste ou ordre ≠ TEXTES")
for nom, attendus in TEXTES.items():
    ok(textes(code.get(nom, "")) == attendus, f"{nom} : textes du schéma ≠ attendus ({textes(code.get(nom, ''))[:4]}…)")
T_ = TEXTES
ok(f"$i_1 = 90° - {surf1}° = {I1_1}°$" in T_["angle-d-incidence-55"] and f"$r = i_1 = {I1_1}°$" in T_["rayon-reflechi-55"]
   and f"$\\sin i_2 = \\dfrac{{\\sin {I1_1}°}}{{{fr(ng1, 2)}}} \\approx {fr(SIN2_1, 3)}$" in T_["rayon-refracte-dans-la-glace"]
   and f"$i_2 \\approx {fr(I2_1, 1)}°$" in T_["rayon-refracte-dans-la-glace"]
   and [f"${fr(DAIR, 1)}$ cm", f"${fr(DGL, 1)}$ cm"] == [t for t in T_["lumiere-en-1-ns-air-et-glace"] if t.endswith(" cm")]
   and f"$v = \\dfrac{{c}}{{n}} = \\dfrac{{{sci(c1 / 10 ** 8)}}}{{{fr(ng1, 2)}}} \\approx {sci(V1)}$ m/s" in T_["lumiere-en-1-ns-air-et-glace"]
   and f"$\\sin {dess2}° \\approx {fr(S1[I1s.index(dess2)], 3)}$" in T_["sinus-lus-sur-un-cercle"]
   and f"$\\sin {fr(I2s[I1s.index(dess2)], 1)}° \\approx {fr(S2[I1s.index(dess2)], 3)}$" in T_["sinus-lus-sur-un-cercle"]
   and f"pente : $n \\approx {fr(N2, 2)}$" in T_["droite-sin-i1-en-fonction-de-sin-i2"]
   and f"mesures : de ${fr(QMIN, 2)}$ à ${fr(QMAX, 2)}$" in T_["indices-des-verres-de-lunettes"]
   and [f"${fr(n, 2)}$" for n in INDS] == T_["indices-des-verres-de-lunettes"][:4]
   and [f"${cmp2}°$", f"${fr(I2STD, 1)}°$", f"$n = {fr(INDS[0], 2)}$", f"${cmp2}°$", f"${fr(I2MES, 1)}°$", f"$n = {fr(N2, 2)}$"] == T_["deux-verres-a-70"]
   and [f"${fr(d, 1)}$ cm" for d in (DAIR, dR, dV)] == [t for t in T_["rouge-et-violet-en-1-ns"] if t.endswith(" cm")]
   and f"$\\sin i_2 = \\dfrac{{\\sin {I3}°}}{{{fr(nR, 3)}}} \\approx {fr(SR, 3)}$" in T_["refraction-du-rouge"] and f"${fr(RR, 1)}°$" in T_["refraction-du-rouge"]
   and f"violet : ${fr(RV, 1)}°$" in T_["ecart-entre-rouge-et-violet"] and f"rouge : ${fr(RR, 1)}°$" in T_["ecart-entre-rouge-et-violet"]
   and f"écart : ${fr(EC3_, 1)}°$" in T_["ecart-entre-rouge-et-violet"]
   and f"déviation du violet : ${I3}° - {fr(RV, 1)}° = {fr(DV, 1)}°$" in T_["ecart-entre-rouge-et-violet"]
   and f"déviation du rouge : ${I3}° - {fr(RR, 1)}° = {fr(DR, 1)}°$" in T_["ecart-entre-rouge-et-violet"]
   and T_["lame-a-faces-paralleles"].count(f"${I3}°$") == 2
   and f"si proportionnel : ${fr(P64)}°$" in T_["angles-non-proportionnels"] and f"table : ${fr(b7)}°$" in T_["angles-non-proportionnels"]
   and f"table : ${fr(T[q2], 1)}°$" in T_["table-et-loi-a-70"] and f"loi : ${fr(IQ2, 1)}°$" in T_["table-et-loi-a-70"]
   and f"table : ${fr(T[q3])}°$" in T_["table-et-loi-a-80"] and f"loi : ${fr(IQ3, 1)}°$" in T_["table-et-loi-a-80"]
   and f"loi de Snell-Descartes, $n = {fr(nE4, 2)}$" in T_["table-et-loi-a-70"]
   and [f"${fr(d, 1) if d.denominator > 1 else fr(d)}$" for d in DIFF] == T_["ecarts-successifs-de-la-table"][0:16:2]
   and f"il diminue de ${fr(PAS)}°$ à chaque ligne" in T_["ecarts-successifs-de-la-table"], "textes attendus ≠ valeurs recalculées")
# les images des énoncés ne donnent pas les réponses (et pas de vert, la couleur des réponses)
REPONSES = {
    "faisceau-laser-sur-la-glace": [str(I1_1), fr(I2_1, 1), fr(SIN2_1, 3), fr(V1, 2), "normale", "i_1", "i_2", "r ="],
    "mesure-sur-le-materiau-du-verre": [fr(N2, 2), fr(QMIN, 2), fr(QMAX, 2), "quotient", "aminci", "sin", "n ="],
    "lumiere-blanche-sur-une-pampille": [fr(RR, 1), fr(RV, 1), fr(vR, 2), fr(vV, 2), fr(SR, 3), "rouge", "violet", "i_2", "sin"],
    "disque-gradue-de-ptolemee": [fr(IQ2, 1), fr(IQ3, 1), fr(NT, 2), fr(P64), fr(PAS), "loi", "sin", "40", "29"],
}
for nom, interdits in REPONSES.items():
    t_ = " ".join(textes(code.get(nom, "")))
    for x_ in interdits:
        ok(x_ not in t_, f"{nom} : l’image de l’énoncé donne « {x_} »")
    ok("otGreen" not in code.get(nom, ""), f"{nom} : pas de vert dans l’énoncé")

# --- Ex1 : bloc de glace, face supérieure horizontale ; le faisceau fait 35° avec la surface
I_1 = FIG.EX1_I
for nom in ("faisceau-laser-sur-la-glace", "angle-d-incidence-55", "rayon-reflechi-55", "rayon-refracte-dans-la-glace"):
    c_ = code.get(nom, "")
    surf_ = [s for s in segments(c_) if s[0] == "otInk, line width=1.1pt" and proche(s[2], I_1[1]) and proche(s[4], I_1[1])]
    ok(len(surf_) == 1 and surf_[0][1] < I_1[0] < surf_[0][3], f"{nom} : surface horizontale du bloc passant par I")
    inc = [r for r in au_point(c_, "cLaser", I_1) if r[0] == "arrive"]
    ok(len(inc) == 1 and abs(ecart_dir(inc[0][1], 180) - float(surf1)) < 0.05 and inc[0][2][1] > I_1[1], f"{nom} : faisceau à {surf1}° de la surface, venant de l’air")
    lz = re.findall(rf"\\begin\{{scope\}}\[shift=\{{{PT}\}}, rotate={NBX}\]", c_)
    ok(len(lz) == 1 and inc != [] and proche(lz[0][0], inc[0][2][0]) and proche(lz[0][1], inc[0][2][1]) and proche(lz[0][2], -surf1),
       f"{nom} : pointeur laser au départ du faisceau, dans son axe")
    ok(noeud(c_, f"glace : $n_{{\\text{{glace}}}} = {fr(ng1, 2)}$")[2] < I_1[1] and re.search(r"\\fill\[cLaser\]", c_) is not None, f"{nom} : glace sous la surface")
c0_ = code.get("faisceau-laser-sur-la-glace", "")
ok(normales(c0_) == [] and au_point(c0_, "cLaser", I_1)[1:] == [], "énoncé 1 : ni normale ni rayon réfracté")
meme_arcs(c0_, I_1, [("otNavy", 180 - surf1, 180)], "énoncé 1")
ok(noeud(c0_, f"air : $n_{{\\text{{air}}}} = {fr(nair1, 2)}$")[2] > I_1[1], "énoncé 1 : air au-dessus")
verifie_dioptre(code.get("angle-d-incidence-55", ""), I_1, "Ex1 Q1", "cLaser", I1_1, [])
meme_arcs(code.get("angle-d-incidence-55", ""), I_1, [("otMuted", 180 - surf1, 180), ("otGreenDark", 90, 90 + I1_1)], "Ex1 Q1")
verifie_dioptre(code.get("rayon-reflechi-55", ""), I_1, "Ex1 Q2", "cLaser", I1_1, [("cLaser", I1_1, "air")])
meme_arcs(code.get("rayon-reflechi-55", ""), I_1, [("otNavy", 90, 90 + I1_1), ("otGreenDark", 90 - I1_1, 90)], "Ex1 Q2")
refl = [r for r in au_point(code.get("rayon-reflechi-55", ""), "cLaser", I_1) if r[0] == "part"]
ok(len(refl) == 1 and refl[0][2][0] > I_1[0], "Ex1 Q2 : rayon réfléchi de l’autre côté de la normale")
verifie_dioptre(code.get("rayon-refracte-dans-la-glace", ""), I_1, "Ex1 Q3", "cLaser", I1_1, [("cLaser", I2_1, "milieu")])
meme_arcs(code.get("rayon-refracte-dans-la-glace", ""), I_1, [("otNavy", 90, 90 + I1_1), ("otGreenDark", -90, -90 + I2_1)], "Ex1 Q3")


def barres(c_):
    """Barres des distances : (couleur de fond, x de départ, longueur, y)."""
    return [(o.split("fill=")[1], x1, x2 - x1, y1) for o, x1, y1, x2, y2 in rectangles(c_) if o.startswith("otInk!70, line width=0.6pt, fill=")]


b5 = barres(code.get("lumiere-en-1-ns-air-et-glace", ""))
ok([b[0] for b in b5] == ["white", "cGlace"] and all(proche(b[2], float(d * FIG.EX1_CM_PAR_CM)) for b, d in zip(b5, (DAIR, DGL))) and len({round(b[1], 3) for b in b5}) == 1,
   "Ex1 Q4 : barres à l’échelle (0,2 cm par cm parcouru), alignées à gauche")

# --- Ex2 : demi-disque sur le disque gradué ; mesure à 45°
c6 = code.get("mesure-sur-le-materiau-du-verre", "")
dg = [c for c in cercles(c6) if c[0] == "otInk!70, line width=0.7pt"]
ok(len(dg) == 1, "énoncé 2 : un disque gradué")
if dg:
    I_2 = (dg[0][1], dg[0][2])
    dd = re.findall(rf"\\draw\[otInk!70, line width=0\.7pt, fill=cVerre\] {PT} arc\[start angle=180, end angle=360, radius={NBX}\] -- cycle;", c6)
    ok(len(dd) == 1 and proche(float(dd[0][0]) + float(dd[0][2]), I_2[0]) and proche(dd[0][1], I_2[1]), "énoncé 2 : demi-disque sous le centre, face plane au centre")
    verifie_dioptre(c6, I_2, "énoncé 2", "cLaser", dess2, [("cLaser", I2s[I1s.index(dess2)], "milieu")])
    meme_arcs(c6, I_2, [("otNavy", 90, 90 + dess2), ("otNavy", -90, -90 + I2s[I1s.index(dess2)])], "énoncé 2")
    grad = [s for s in segments(c6) if s[0] == "otInk!70, line width=0.5pt"]
    ok(len(grad) == 36 and all(proche(math.hypot(s[1] - I_2[0], s[2] - I_2[1]), dg[0][3]) for s in grad), "énoncé 2 : 36 graduations de 10° sur le disque")
c7 = code.get("sinus-lus-sur-un-cercle", "")
ce7 = [c for c in cercles(c7) if c[0] == "otInk!55, line width=0.6pt"]
ok(len(ce7) == 1 and proche(ce7[0][3], float(FIG.EX2_R)), "Ex2 Q1 : cercle de rayon 1")
if ce7:
    I_7 = (ce7[0][1], ce7[0][2])
    verifie_dioptre(c7, I_7, "Ex2 Q1", "cLaser", dess2, [("cLaser", I2s[I1s.index(dess2)], "milieu")])
    for coul, s_ in (("otNavy", S1[I1s.index(dess2)]), ("otGreenDark", S2[I1s.index(dess2)])):
        h_ = [s for s in segments(c7) if s[0] == f"{coul}, line width=1.4pt" and proche(s[2], s[4])]
        ok(len(h_) == 1 and proche(h_[0][3], I_7[0]) and proche(math.hypot(h_[0][1] - I_7[0], h_[0][2] - I_7[1]), ce7[0][3])
           and arr(F(abs(h_[0][1] - h_[0][3])) / F(ce7[0][3]).limit_denominator(1000), 3) == s_, f"Ex2 Q1 : distance à la normale = sinus lu ({fr(s_, 3)})")
def graduations(c_, ox, oy, gx, gy, xs, ys, quoi):
    """Graduations des deux axes à l'échelle, chacune avec son nombre juste en dessous (abscisses) ou à gauche (ordonnées)."""
    tx = sorted(s[1] for s in segments(c_) if s[0] == "otInk, line width=0.6pt" and proche(s[1], s[3]) and proche(s[2], oy) and proche(s[4], oy - 0.1))
    ty = sorted(s[2] for s in segments(c_) if s[0] == "otInk, line width=0.6pt" and proche(s[2], s[4]) and proche(s[1], ox) and proche(s[3], ox - 0.1))
    xs, ys = sorted(F(v) for v in xs), sorted(F(v) for v in ys)
    ok(len(tx) == len(xs) and all(proche(x, ox + gx * float(v)) for x, v in zip(tx, xs)), f"{quoi} : graduations de l’axe des abscisses à l’échelle")
    ok(len(ty) == len(ys) and all(proche(y, oy + gy * float(v)) for y, v in zip(ty, ys)), f"{quoi} : graduations de l’axe des ordonnées à l’échelle")
    lx = sorted((x, F(t.strip("$").replace("{,}", "."))) for o, x, y, t in noeuds(c_)
                if o.startswith("anchor=north,") and proche(y, oy - 0.14) and re.fullmatch(r"\$[\d{},]+\$", t))
    ly = sorted((y, F(t.strip("$").replace("{,}", "."))) for o, x, y, t in noeuds(c_)
                if o.startswith("anchor=east,") and proche(x, ox - 0.14) and re.fullmatch(r"\$[\d{},]+\$", t))
    ok([v for _, v in lx] == xs and all(proche(x, ox + gx * float(v)) for x, v in lx), f"{quoi} : nombres des abscisses sous leur graduation")
    ok([v for _, v in ly] == ys and all(proche(y, oy + gy * float(v)) for y, v in ly), f"{quoi} : nombres des ordonnées à côté de leur graduation")


c8 = code.get("droite-sin-i1-en-fonction-de-sin-i2", "")
ax8 = [s for s in segments(c8) if s[0].startswith("otInk, line width=0.8pt, -{Stealth")]
pts8 = [(x, y) for o, x, y, r in cercles(c8) if o == "cLaser" and proche(r, 0.075)]
dr8 = [s for s in segments(c8) if s[0] == "otGreenDark, line width=1.1pt"]
ok(len(ax8) == 2 and len(pts8) == 5 and len(dr8) == 1, "Ex2 Q2 : deux axes, cinq points, une droite")
if len(ax8) == 2 and len(pts8) == 5 and dr8:
    ox8, oy8 = ax8[0][1], ax8[0][2]
    gx8, gy8 = float(FIG.EX2_GX), float(FIG.EX2_GY)
    ok(all(proche((x - ox8) / gx8, s2, 0.0002) and proche((y - oy8) / gy8, s1, 0.0002) for (x, y), s1, s2 in zip(pts8, S1, S2)), "Ex2 Q2 : points à (sin i2 ; sin i1)")
    o_, x1, y1, x2, y2 = dr8[0]
    ok(proche(x1, ox8) and proche(y1, oy8) and abs((y2 - oy8) / gy8 / ((x2 - ox8) / gx8) - float(N2)) < 0.002 and x2 > max(x for x, _ in pts8),
       "Ex2 Q2 : droite par l’origine, de pente n, au-delà du dernier point")
    ok(all(abs(float(s1) - float(N2) * float(s2)) <= 0.012 for s1, s2 in zip(S1, S2)), "Ex2 Q2 : points alignés sur la droite, aux erreurs de lecture près")
    graduations(c8, ox8, oy8, gx8, gy8, [F(k, 10) for k in range(1, 7)], [F(k, 5) for k in range(1, 6)], "Ex2 Q2")
c9 = code.get("indices-des-verres-de-lunettes", "")


def gx9(n):
    return 0.6 + float(FIG.EX2_AXE) * (float(n) - 1.45)


ticks9 = [(s[0].split(",")[0], s[1]) for s in segments(c9) if s[0] in ("otInk, line width=1.0pt", "otGreenDark, line width=1.0pt")]
ok(sorted(ticks9, key=lambda t: t[1]) == ticks9 and len(ticks9) == 4 and all(proche(x, gx9(n)) and (o == "otGreenDark") == (n == N2) for (o, x), n in zip(ticks9, INDS)),
   "Ex2 Q3 : graduations des quatre verres, celle de l’indice mesuré en vert")
bd9 = [r for r in rectangles(c9) if r[0] == "otGreenDark!25"]
ok(len(bd9) == 1 and proche(bd9[0][1], gx9(QMIN)) and proche(bd9[0][3], gx9(QMAX)), "Ex2 Q3 : bande des mesures de 1,66 à 1,68")
c10 = code.get("deux-verres-a-70", "")
for k_, (n_, i2_, coul_) in enumerate(((INDS[0], I2STD, "otMuted"), (N2, I2MES, "otGreenDark"))):
    I_10 = (2.1 + 4.6 * k_, 2.6)
    verifie_dioptre(c10, I_10, f"Ex2 Q4 (verre {fr(n_, 2)})", "cLaser", cmp2, [("cLaser", i2_, "milieu")])
    meme_arcs(c10, I_10, [("otNavy", 90, 90 + cmp2), (coul_, -90, -90 + i2_)], f"Ex2 Q4 (verre {fr(n_, 2)})")
    nn_ = noeud(c10, f"$n = {fr(n_, 2)}$")
    ok(proche(nn_[1], I_10[0]) and f"text={coul_}" in nn_[0], f"Ex2 Q4 : indice {fr(n_, 2)} au-dessus de son verre")

# --- Ex3 : pampille en prisme équilatéral ; normale perpendiculaire à la face ; rouge et violet
c11 = code.get("lumiere-blanche-sur-une-pampille", "")
pr = re.findall(rf"\\draw\[otInk!75, line width=0\.9pt, fill=cCristal\] {PT} -- {PT} -- {PT} -- cycle;", c11)
ok(len(pr) == 1, "énoncé 3 : un prisme")
if pr:
    A_, B_, C_ = [(float(pr[0][2 * j]), float(pr[0][2 * j + 1])) for j in range(3)]
    cotes_ = [math.dist(A_, B_), math.dist(B_, C_), math.dist(C_, A_)]
    ok(max(cotes_) - min(cotes_) < 0.004, f"énoncé 3 : prisme équilatéral ({[round(c, 3) for c in cotes_]})")
    inc11 = [(x2, y2) for x1, y1, x2, y2 in rayons(c11, "cBlanc")]
    ok(len(inc11) == 1, "énoncé 3 : un rayon de lumière blanche")
    if inc11:
        I_11 = inc11[0]
        ok(abs((C_[0] - A_[0]) * (I_11[1] - A_[1]) - (C_[1] - A_[1]) * (I_11[0] - A_[0])) < 0.01 and A_[1] < I_11[1] < C_[1], "énoncé 3 : I sur la face gauche")
        face = direction(A_, C_)
        n11 = normale_en(c11, I_11)
        ok(len(n11) == 1 and abs(a_la_normale(n11[0], face) - 90) < 0.05, "énoncé 3 : normale perpendiculaire à la face")
        src = [r for r in au_point(c11, "cBlanc", I_11) if r[0] == "arrive"]
        G_c = ((A_[0] + B_[0] + C_[0]) / 3, (A_[1] + B_[1] + C_[1]) / 3)

        def cote_face(P):
            return (C_[0] - A_[0]) * (P[1] - A_[1]) - (C_[1] - A_[1]) * (P[0] - A_[0])
        ok(len(src) == 1 and n11 != [] and abs(a_la_normale(src[0][1], n11[0]) - float(I3)) < 0.05 and cote_face(src[0][2]) * cote_face(G_c) < 0,
           f"énoncé 3 : lumière blanche venant de l’air, à {I3}° de la normale")
        nd11 = (face + 90) % 360
        ok(cote_face((I_11[0] + math.cos(math.radians(nd11)), I_11[1] + math.sin(math.radians(nd11)))) * cote_face(G_c) < 0, "énoncé 3 : normale extérieure tracée côté air")
        meme_arcs(c11, I_11, [("otNavy", nd11, nd11 + I3)], "énoncé 3")
b12 = barres(code.get("rouge-et-violet-en-1-ns", ""))
ok([b[0] for b in b12] == ["white", "cRouge!35", "cViolet!30"] and all(proche(b[2], float(d * FIG.EX3_CM_PAR_CM)) for b, d in zip(b12, (DAIR, dR, dV)))
   and len({round(b[1], 3) for b in b12}) == 1, "Ex3 Q1 : barres à l’échelle (0,2 cm par cm parcouru), alignées à gauche")
I_13 = (4.2, 2.5)
verifie_dioptre(code.get("refraction-du-rouge", ""), I_13, "Ex3 Q2", "cBlanc", I3, [("cRouge", RR, "milieu")])
meme_arcs(code.get("refraction-du-rouge", ""), I_13, [("otNavy", 90, 90 + I3), ("cRouge", -90, -90 + RR)], "Ex3 Q2")
c14 = code.get("ecart-entre-rouge-et-violet", "")


def gx14(a):
    return 0.6 + float(FIG.EX3_DEG) * (float(a) - 32)


p14 = {o: (x, y) for o, x, y, r in cercles(c14) if o in ("cRouge", "cViolet")}
ok(set(p14) == {"cRouge", "cViolet"} and proche(p14["cRouge"][0], gx14(RR)) and proche(p14["cViolet"][0], gx14(RV)), "Ex3 Q3 : rouge et violet à leur angle sur l’axe")
acc14 = [s for s in segments(c14) if s[0] == "otGreenDark, line width=0.7pt" and proche(s[2], s[4])]
ok(len(acc14) == 1 and proche(acc14[0][1], gx14(RV)) and proche(acc14[0][3], gx14(RR)), "Ex3 Q3 : l’accolade de l’écart va du violet au rouge")
c15 = code.get("lame-a-faces-paralleles", "")
lame = [r for r in rectangles(c15) if r[0] == "otInk!60, line width=0.6pt, fill=cCristal"]
ok(len(lame) == 1, "Ex3 Q4 : une lame")
if lame:
    yb, yh = lame[0][2], lame[0][4]
    inc15 = [(x2, y2, direction((x2, y2), (x1, y1))) for x1, y1, x2, y2 in rayons(c15, "cBlanc")]
    ok(len(inc15) == 1 and proche(inc15[0][1], yh) and abs(a_la_normale(inc15[0][2], 90) - float(I3)) < 0.05 and 0 < inc15[0][2] < 180,
       f"Ex3 Q4 : lumière blanche arrivant sur la face supérieure à {I3}° de la normale")
    sorties15 = {}
    for coul, r_ in (("cViolet", RV), ("cRouge", RR)):
        dedans = [s for s in rayons(c15, coul) if inc15 and proche(s[0], inc15[0][0]) and proche(s[1], yh)]
        ok(len(dedans) == 1 and proche(dedans[0][3], yb) and abs(a_la_normale(direction(dedans[0][:2], dedans[0][2:]), 90) - float(r_)) < 0.05,
           f"Ex3 Q4 : {coul} dans la lame à {fr(r_, 1)}° de la normale, jusqu’à la face inférieure")
        if dedans:
            dehors = [s for s in rayons(c15, coul) if proche(s[0], dedans[0][2]) and proche(s[1], yb)]
            ok(len(dehors) == 1 and inc15 != [] and ecart_dir(direction(dehors[0][:2], dehors[0][2:]), (inc15[0][2] + 180) % 360) < 0.05,
               f"Ex3 Q4 : {coul} ressort parallèle au rayon incident")
            sorties15[coul] = dedans[0][2]
    ok(sorties15.get("cRouge", 0) > sorties15.get("cViolet", 1), "Ex3 Q4 : le violet, plus dévié, sort plus près de la normale d’entrée")
    if inc15:
        meme_arcs(c15, inc15[0][:2], [("otNavy", 90, 90 + I3)], "Ex3 Q4 (entrée)")
    if "cRouge" in sorties15:
        meme_arcs(c15, (sorties15["cRouge"], yb), [("otGreenDark", -90, -90 + I3)], "Ex3 Q4 (sortie)")

# --- Ex4 : le disque de Ptolémée ; graphiques de la table et de la loi
c16 = code.get("disque-gradue-de-ptolemee", "")
dg16 = [c for c in cercles(c16) if c[0] == "cBronze, line width=0.7pt"]
ok(len(dg16) == 1, "énoncé 4 : un disque gradué")
if dg16:
    I_16 = (dg16[0][1], dg16[0][2])
    eau16 = [r for r in rectangles(c16) if r[0] == "cEau"]
    ok(len(eau16) == 1 and proche(eau16[0][4], I_16[1]) and eau16[0][1] < I_16[0] < eau16[0][3], "énoncé 4 : disque à moitié plongé, centre à la surface de l’eau")
    p16 = au_point(c16, "cRayon", I_16)
    i1_16 = [a_la_normale(r[1], 90) for r in p16 if r[0] == "arrive"]
    paire = (round(i1_16[0]), F(round([a_la_normale(r[1], 90) for r in p16 if r[0] == "part"][0] * 10), 10)) if len(p16) == 2 and i1_16 else None
    ok(paire in TAB, f"énoncé 4 : le rayon dessiné suit une ligne de la table ({paire})")
    if paire in TAB:
        verifie_dioptre(c16, I_16, "énoncé 4", "cRayon", paire[0], [("cRayon", paire[1], "milieu")])
        meme_arcs(c16, I_16, [("otNavy", 90, 90 + paire[0]), ("otNavy", -90, -90 + paire[1])], "énoncé 4")
OX4, OY4, G4 = 0.9, 0.7, float(FIG.EX4_G)
for nom in ("angles-non-proportionnels", "table-et-loi-a-70", "table-et-loi-a-80"):
    c_ = code.get(nom, "")
    ax_ = [s for s in segments(c_) if s[0].startswith("otInk, line width=0.8pt, -{Stealth")]
    ok(len(ax_) == 2 and all(proche(s[1], OX4) and proche(s[2], OY4) for s in ax_), f"{nom} : axes depuis l’origine")
    graduations(c_, OX4, OY4, G4, G4, range(10, 91, 10), range(10, 71 if nom == "angles-non-proportionnels" else 61, 10), nom)
    pts_ = [(x, y) for o, x, y, r in cercles(c_) if o == "cRayon" and proche(r, 0.07)]
    ok(sorted(pts_)[-8:] == sorted(pts_)[-8:] and all(any(proche(x, OX4 + G4 * a) and proche(y, OY4 + G4 * float(b)) for x, y in pts_) for a, b in TAB),
       f"{nom} : les huit points de la table à leur place")
c17 = code.get("angles-non-proportionnels", "")
pr17 = [s for s in segments(c17) if s[0].startswith("otOrange, line width=1.0pt, dash")]
ok(len(pr17) == 1 and proche(pr17[0][1], OX4) and proche(pr17[0][2], OY4) and proche(pr17[0][3], OX4 + G4 * a7) and proche(pr17[0][4], OY4 + G4 * float(P64)),
   "Ex4 Q1 : droite des angles proportionnels, de l’origine à (80 ; 64)")
for nom, a_, loi_ in (("table-et-loi-a-70", q2, IQ2), ("table-et-loi-a-80", q3, IQ3)):
    c_ = code.get(nom, "")
    cb = [m_.group(1) for m_ in re.finditer(rf"\\draw\[otGreenDark, line width=1\.1pt\] ((?:{PT}(?: -- )?)+);", c_) if m_.group(1).startswith(f"({OX4:.3f},{OY4:.3f})")]
    pts_c = [(float(x), float(y)) for x, y in re.findall(PT, cb[0])] if len(cb) == 1 else []
    ok(len(pts_c) > 100 and all(proche(y, OY4 + G4 * float(asind(sind((x - OX4) / G4) / nE4)), 0.004) for x, y in pts_c)
       and proche(pts_c[0][0], OX4) and proche(pts_c[-1][0], OX4 + G4 * 90), f"{nom} : courbe de la loi avec n = 1,33, de 0° à 90°")
    vt = [s for s in segments(c_) if s[0].startswith("otMuted, line width=0.6pt, dash")]
    ok(len(vt) == 1 and proche(vt[0][1], OX4 + G4 * a_) and proche(vt[0][3], vt[0][1]) and proche(vt[0][2], OY4)
       and proche(vt[0][4], OY4 + G4 * float(max(loi_, T[a_]))), f"{nom} : repère vertical à i1 = {a_}°")
c20 = code.get("ecarts-successifs-de-la-table", "")
b20 = sorted([r for r in rectangles(c20) if r[0] == "otInk!70, line width=0.6pt, fill=cRayon!45"], key=lambda r: r[1])
ok(len(b20) == 8 and all(proche(r[4] - r[2], float(d * FIG.EX4_BARRE)) and proche(r[3] - r[1], 0.55) for r, d in zip(b20, DIFF))
   and len({round(r[2], 3) for r in b20}) == 1, "Ex4 Q4 : huit barres à l’échelle (0,45 cm par degré), posées sur le même axe")
# --- place des textes : chaque texte est contre ce qu'il nomme, de sa couleur
def ancre(o):
    m1, m2 = re.search(r"anchor=([^,\]]+)", o), re.search(r"text=([^,\]]+)", o)
    return (m1.group(1) if m1 else "", m2.group(1) if m2 else "")


def pres(n_, p_, d_):
    return math.hypot(n_[1] - p_[0], n_[2] - p_[1]) < d_


for nom, c_ in code.items():
    nds = noeuds(c_)
    for coul, cx, cy, a1, a2, r in arcs(c_):          # texte d'un angle : sur la bissectrice de l'arc, ou juste au bout de l'arc
        fin_ = (cx + r * math.cos(math.radians(a2)), cy + r * math.sin(math.radians(a2)))
        sur_bis = [n_ for n_ in nds if ancre(n_[0]) == ("center", coul) and r + 0.1 <= math.hypot(n_[1] - cx, n_[2] - cy) <= r + 0.9
                   and ecart_dir(direction((cx, cy), (n_[1], n_[2])), (a1 + a2) / 2) < 6]
        au_bout = [n_ for n_ in nds if ancre(n_[0]) == ("west", coul) and proche(n_[1], fin_[0] + 0.18, 0.01) and proche(n_[2], fin_[1], 0.01)]
        ok(len(sur_bis) + len(au_bout) == 1, f"{nom} : texte de l’arc {coul} ({a1:.0f}° → {a2:.0f}°) sur sa bissectrice ou au bout de l’arc")
    for n_ in nds:
        if n_[3] == "$I$":
            ok(any(pres(n_, (cx, cy), 0.3) for _, cx, cy, *_ in arcs(c_)), f"{nom} : « I » contre le point d’incidence")
lab9 = sorted((n_[1], n_[3], ancre(n_[0])) for n_ in noeuds(c9) if re.fullmatch(r"\$1\{,\}\d\d\$", n_[3]))
ok([t_ for _, t_, _ in lab9] == [f"${fr(n_, 2)}$" for n_ in INDS]
   and all(proche(x, gx9(n_)) and an_ == ("north", "otGreenDark" if n_ == N2 else "otInk") for (x, _, an_), n_ in zip(lab9, INDS)),
   "Ex2 Q3 : chaque indice écrit sous sa graduation, de sa couleur")
t14 = sorted(s[1] for s in segments(c14) if s[0] == "otInk, line width=0.6pt" and proche(s[1], s[3]))
l14 = sorted((n_[1], n_[3]) for n_ in noeuds(c14) if re.fullmatch(r"\$\d\d°\$", n_[3]))
ok(len(t14) == 4 and all(proche(x, gx14(a)) for x, a in zip(t14, range(32, 36))) and [t_ for _, t_ in l14] == [f"${a}°$" for a in range(32, 36)]
   and all(proche(x, gx14(a)) for (x, _), a in zip(l14, range(32, 36))), "Ex3 Q3 : graduations de 32° à 35° et leurs nombres à l’échelle")
for j_, (r_, d_) in enumerate(zip(b20, DIFF)):
    cx_ = (r_[1] + r_[3]) / 2
    v_ = [n_ for n_ in noeuds(c20) if n_[3] == f"${fr(d_, 1) if d_.denominator > 1 else fr(d_)}$"]
    l_ = [n_ for n_ in noeuds(c20) if n_[3] == f"${10 * (j_ + 1)}°$"]
    ok(len(v_) == 1 and ancre(v_[0][0])[0] == "south" and proche(v_[0][1], cx_) and proche(v_[0][2], r_[4] + 0.06)
       and len(l_) == 1 and ancre(l_[0][0])[0] == "north" and proche(l_[0][1], cx_) and proche(l_[0][2], r_[2] - 0.08),
       f"Ex4 Q4 : valeur au-dessus et ligne de la table sous la barre {j_ + 1}")
for nom, a_, loi_ in (("table-et-loi-a-70", q2, IQ2), ("table-et-loi-a-80", q3, IQ3)):
    nds_ = noeuds(code.get(nom, ""))
    tt_ = [n_ for n_ in nds_ if n_[3].startswith("table : ")]
    tl_ = [n_ for n_ in nds_ if n_[3].startswith("loi : ")]
    ok(len(tt_) == 1 and pres(tt_[0], (OX4 + G4 * a_, OY4 + G4 * float(T[a_])), 0.3) and ancre(tt_[0][0])[1] == "cRayon"
       and len(tl_) == 1 and pres(tl_[0], (OX4 + G4 * a_, OY4 + G4 * float(loi_)), 0.3) and ancre(tl_[0][0])[1] == "otGreenDark",
       f"{nom} : « table » contre le point de la table, « loi » contre la courbe")
nds17 = noeuds(c17)
sp17 = [n_ for n_ in nds17 if n_[3].startswith("si proportionnel : ")]
tb17 = [n_ for n_ in nds17 if n_[3].startswith("table : ")]
ok(len(sp17) == 1 and pres(sp17[0], (OX4 + G4 * a7, OY4 + G4 * float(P64)), 0.3) and len(tb17) == 1 and pres(tb17[0], (OX4 + G4 * a7, OY4 + G4 * float(T[a7])), 0.3),
   "Ex4 Q1 : « si proportionnel » au bout de la droite, « table » contre le dernier point")
for nom, noms_, dist_, dessus_ in (("lumiere-en-1-ns-air-et-glace", ["air", "glace"], (DAIR, DGL), False),
                                   ("rouge-et-violet-en-1-ns", ["dans le vide", "rouge, dans le cristal", "violet, dans le cristal"], (DAIR, dR, dV), True)):
    c_ = code.get(nom, "")
    bs_ = barres(c_)
    ok(len(bs_) == len(noms_), f"{nom} : une barre par milieu")
    for (fond_, x_, l_, y_), nm_, d_ in zip(bs_, noms_, dist_):
        n1 = [n_ for n_ in noeuds(c_) if n_[3] == nm_]
        n2 = [n_ for n_ in noeuds(c_) if n_[3] == f"${fr(d_, 1)}$ cm"]
        if dessus_:
            bien = len(n1) == 1 and ancre(n1[0][0])[0] == "south west" and proche(n1[0][1], x_) and proche(n1[0][2], y_ + 0.55)
        else:
            bien = len(n1) == 1 and ancre(n1[0][0])[0] == "east" and proche(n1[0][1], x_ - 0.15) and proche(n1[0][2], y_ + 0.25)
        ok(bien and len(n2) == 1 and ancre(n2[0][0])[0] == "west" and proche(n2[0][1], x_ + l_ + 0.15) and proche(n2[0][2], y_ + 0.25),
           f"{nom} : « {nm_} » et « {fr(d_, 1)} cm » contre leur barre")
c21 = code.get("carte-exercices-refraction", "")
verifie_dioptre(c21, (7.3, 4.25), "carte", "cLaser", I1_1, [("cLaser", I2_1, "milieu")])
ok([th.strip() if k != "4" else f"Type bac : {th.strip()[0].lower()}{th.strip()[1:]}" for k, th in re.findall(r"^\| (\d) \| ([^|]+) \| [^|]+ \|$", CORPS, re.M)]
   == TEXTES["carte-exercices-refraction"][2:6], "carte : titres des exercices")
# une couleur par exercice : laser rouge et glace (1), laser et verre (2), lumière blanche, rouge, violet et cristal (3), rayon orangé, eau et bronze (4)
PROPRES = {1: {"cGlace", "cLaser"}, 2: {"cVerre", "cLaser"}, 3: {"cCristal", "cBlanc", "cRouge", "cViolet"}, 4: {"cEau", "cBronze", "cRayon"}}
for nom, c_ in code.items():
    ex_ = noms_fig.index(nom) // 5 + 1 if nom != "carte-exercices-refraction" else 1          # cinq figures par exercice, puis la carte
    for coul_ in set(re.findall(r"\b(c[A-Z][a-z]+)\b", c_)):
        ok(coul_ in PROPRES[ex_], f"{nom} : couleur {coul_} d’un autre exercice")


# --- descriptions des images (exactes)
ALTS_ATTENDUS = [
    'Un pointeur laser envoie un faisceau rouge sur la face supérieure, horizontale, d’un bloc de glace, au point I ; le faisceau fait un angle de 35° avec la surface ; air : n = 1,00 au-dessus, glace : n = 1,31 au-dessous',
    'La normale en I, en pointillés, perpendiculaire à la surface du bloc de glace ; le faisceau fait 35° avec la surface et l’angle i₁ avec la normale : i₁ = 90° − 35° = 55°',
    'Le faisceau incident et le rayon réfléchi, symétriques par rapport à la normale en I : i₁ = 55° et r = 55°, donc r = i₁ = 55° ; le rayon réfléchi repart dans l’air',
    'Le faisceau incident, avec i₁ = 55°, et le rayon réfracté dans la glace, plus proche de la normale : sin i₂ = sin 55° / 1,31 ≈ 0,625 et i₂ ≈ 38,7°',
    'Deux barres à la même échelle : en 1 ns, la lumière parcourt 30,0 cm dans l’air et 22,9 cm dans la glace ; v = c / n = 3,00 × 10⁸ / 1,31 ≈ 2,29 × 10⁸ m/s',
    'Un demi-disque taillé dans le matériau des verres, posé sur un disque gradué ; un faisceau laser arrive de l’air au centre de sa face plane avec l’angle d’incidence i₁ et se réfracte dans le matériau avec l’angle i₂, tous deux mesurés à partir de la normale',
    'Sur un cercle de rayon 1 centré au point d’incidence, la distance du rayon incident à la normale vaut sin 45° ≈ 0,707 et celle du rayon réfracté sin 25,0° ≈ 0,423 ; 0,707 / 0,423 ≈ 1,67',
    'Graphique de sin i₁ en fonction de sin i₂ : les cinq points de mesure sont alignés sur une droite qui passe par l’origine, de pente n ≈ 1,67',
    'Un axe des indices gradué de 1,45 à 1,80 : les verres du commerce à 1,50, 1,60, 1,67 et 1,74 ; les mesures, de 1,66 à 1,68, n’encadrent que 1,67, en vert',
    'Deux rayons arrivent de l’air avec un angle d’incidence de 70° : dans le verre standard, n = 1,50, l’angle de réfraction vaut 38,8° ; dans le matériau étudié, n = 1,67, il vaut 34,0°, plus près de la normale',
    'Une pampille en cristal, en forme de prisme triangulaire ; un rayon de lumière blanche arrive de l’air sur sa face gauche au point I, avec un angle d’incidence de 60° par rapport à la normale, tracée en pointillés',
    'Trois barres à la même échelle : en 1 ns, la lumière parcourt 30,0 cm dans le vide, 19,3 cm dans le cristal pour le rouge et 19,0 cm pour le violet, le plus lent',
    'Le rayon de lumière blanche arrive sur le cristal avec un angle d’incidence de 60° ; la lumière rouge est réfractée avec un angle de 33,8° : sin i₂ = sin 60° / 1,555 ≈ 0,557',
    'Un axe des angles de réfraction de 32° à 35° : violet à 33,2°, rouge à 33,8°, écart de 0,6° ; déviation du violet : 60° − 33,2° = 26,8° ; déviation du rouge : 60° − 33,8° = 26,2°',
    'Une lame de cristal à faces parallèles : la lumière blanche entre avec un angle d’incidence de 60°, le rouge et le violet s’y séparent à peine, puis ressortent tous deux avec un angle de 60°, parallèles au rayon incident',
    'Le dispositif de Ptolémée : un disque gradué à moitié plongé dans l’eau ; un rayon arrive de l’air au centre du disque avec l’angle d’incidence i₁ et se réfracte dans l’eau avec l’angle i₂, mesurés à partir de la normale',
    'Graphique de i₂ en fonction de i₁ : les huit points de la table de Ptolémée s’écartent de plus en plus de la droite des angles proportionnels, qui donnerait 64° pour i₁ = 80°, alors que la table indique 50°',
    'Graphique de i₂ en fonction de i₁ : la courbe de la loi de Snell-Descartes avec n = 1,33 et les points de la table de Ptolémée ; pour i₁ = 70°, la table donne 45,5° et la loi 45,0°',
    'Le même graphique : pour i₁ = 80°, la table donne 50° et la loi 47,8°, un écart de 50° − 47,8° = 2,2°',
    'Huit barres à la même échelle : les écarts entre deux valeurs successives de i₂ dans la table de Ptolémée valent 8 ; 7,5 ; 7 ; 6,5 ; 6 ; 5,5 ; 5 et 4,5 degrés : ils diminuent de 0,5° à chaque ligne',
    'Aperçu : exercices corrigés sur la réfraction et la loi de Snell-Descartes en Seconde, avec un rayon réfracté à la surface d’un bloc de glace',
]
ok([f["alt"] for f in INFO["figures"]] == ALTS_ATTENDUS, "descriptions des images ≠ attendues")


def txt(x, d=None):
    return fr(x, d).replace("\\,", " ").replace("{,}", ",")


ok(f"i₁ = 90° − {surf1}° = {I1_1}°" in ALTS_ATTENDUS[1] and f"sin i₂ = sin {I1_1}° / {txt(ng1, 2)} ≈ {txt(SIN2_1, 3)} et i₂ ≈ {txt(I2_1, 1)}°" in ALTS_ATTENDUS[3]
   and f"{txt(DAIR, 1)} cm dans l’air et {txt(DGL, 1)} cm dans la glace" in ALTS_ATTENDUS[4]
   and f"sin {dess2}° ≈ {txt(S1[I1s.index(dess2)], 3)}" in ALTS_ATTENDUS[6] and f"de pente n ≈ {txt(N2, 2)}" in ALTS_ATTENDUS[7]
   and f"l’angle de réfraction vaut {txt(I2STD, 1)}°" in ALTS_ATTENDUS[9] and f"{txt(dR, 1)} cm dans le cristal pour le rouge et {txt(dV, 1)} cm" in ALTS_ATTENDUS[11]
   and f"sin i₂ = sin {I3}° / {txt(nR, 3)} ≈ {txt(SR, 3)}" in ALTS_ATTENDUS[12] and f"écart de {txt(EC3_, 1)}°" in ALTS_ATTENDUS[13]
   and f"la table donne {txt(T[q2], 1)}° et la loi {txt(IQ2, 1)}°" in ALTS_ATTENDUS[17] and f"{txt(T[q3])}° − {txt(IQ3, 1)}° = {txt(EC3, 1)}°" in ALTS_ATTENDUS[18]
   and "valent " + " ; ".join(txt(d, 1) if d.denominator > 1 else txt(d) for d in DIFF[:-1]) + f" et {txt(DIFF[-1], 1)} degrés" in ALTS_ATTENDUS[19],
   "descriptions : valeurs recalculées")
FAQ_ATTENDUE = [
    ['Comment calculer un angle de réfraction ?',
     'On écrit la loi de Snell-Descartes n1 × sin i1 = n2 × sin i2, on isole sin i2 = n1 × sin i1 / n2, puis on cherche l’angle avec la touche sin⁻¹, calculatrice en degrés. De l’air (n1 = 1,00) vers un verre d’indice 1,52, avec i1 = 50° : sin i2 = 1,00 × sin 50° / 1,52 ≈ 0,504, donc i2 ≈ 30,3°.'],
    ['Comment calculer l’indice de réfraction d’un milieu ?',
     'Avec la vitesse v de la lumière dans le milieu : n = c / v. Dans une huile où la lumière va à 2,04 × 10⁸ m/s, n = 3,00 × 10⁸ / (2,04 × 10⁸) ≈ 1,47. Avec deux angles mesurés de l’air vers le milieu, n = sin i1 / sin i2 : i1 = 40° et i2 = 26,0° donnent n = sin 40° / sin 26,0° ≈ 1,47.'],
    ['Que dit la loi de Snell-Descartes pour la réflexion ?',
     'Le rayon réfléchi reste dans le plan d’incidence, repart de l’autre côté de la normale, et l’angle de réflexion est égal à l’angle d’incidence : r = i1. Un rayon qui arrive sur un miroir avec i1 = 25° repart avec r = 25°, c’est-à-dire avec un angle de 90° − 25° = 65° par rapport à la surface.'],
    ['Pourquoi la lumière se rapproche-t-elle de la normale en entrant dans l’eau ?',
     'Parce que l’eau est plus réfringente que l’air (1,33 contre 1,00) : la loi n1 × sin i1 = n2 × sin i2 impose alors sin i2 < sin i1, donc i2 < i1. Pour i1 = 25° : sin i2 = sin 25° / 1,33 ≈ 0,318, donc i2 ≈ 18,5°. En sortant de l’eau, la lumière s’écarte au contraire de la normale.'],
    ['Un rayon perpendiculaire à la surface est-il dévié ?',
     'Non. Il arrive le long de la normale, donc i1 = 0° et sin i1 = 0 : la loi donne n2 × sin i2 = 0, donc sin i2 = 0 et i2 = 0°. Le rayon traverse la surface sans changer de direction, quel que soit l’indice du milieu, mais il ralentit : dans un milieu d’indice 1,20, sa vitesse devient 3,00 × 10⁸ / 1,20 = 2,50 × 10⁸ m/s.'],
    ['Pourquoi un prisme décompose-t-il la lumière blanche ?',
     'Parce que l’indice du verre dépend de la couleur : il est plus grand pour le violet que pour le rouge. Chaque radiation de la lumière blanche est réfractée avec un angle différent et les couleurs se séparent ; les faces non parallèles du prisme accentuent cet écart. Dans un verre d’indice 1,61 pour le rouge et 1,64 pour le violet, sous une incidence de 40° : sin i2 ≈ 0,399 pour le rouge (i2 ≈ 23,5°) et sin i2 ≈ 0,392 pour le violet (i2 ≈ 23,1°).'],
]
ok(INFO["faq"] == FAQ_ATTENDUE, "FAQ ≠ attendue")
# exemples de la FAQ recalculés
fa1 = sind(50) / F(152, 100)
fb1, fb2 = sind(40) / F(161, 100), sind(40) / F(164, 100)
ok(f"sin i2 = 1,00 × sin 50° / 1,52 ≈ {txt(arr(fa1, 3), 3)}, donc i2 ≈ {txt(arr(asind(fa1), 1), 1)}°" in FAQ_ATTENDUE[0][1] and arr(asind(arr(fa1, 3)), 1) == arr(asind(fa1), 1)
   and f"n = 3,00 × 10⁸ / (2,04 × 10⁸) ≈ {txt(arr(F(300, 204), 2), 2)}" in FAQ_ATTENDUE[1][1] and f"n = sin 40° / sin 26,0° ≈ {txt(arr(sind(40) / sind(26), 2), 2)}"
   in FAQ_ATTENDUE[1][1] and arr(F(300, 204), 2) == arr(sind(40) / sind(26), 2)
   and "repart avec r = 25°, c’est-à-dire avec un angle de 90° − 25° = 65°" in FAQ_ATTENDUE[2][1]
   and f"sin i2 = sin 25° / 1,33 ≈ {txt(arr(sind(25) / F(133, 100), 3), 3)}, donc i2 ≈ {txt(arr(asind(sind(25) / F(133, 100)), 1), 1)}°" in FAQ_ATTENDUE[3][1]
   and arr(asind(arr(sind(25) / F(133, 100), 3)), 1) == arr(asind(sind(25) / F(133, 100)), 1)
   and f"3,00 × 10⁸ / 1,20 = {txt(F(300, 120), 2)} × 10⁸ m/s" in FAQ_ATTENDUE[4][1]
   and f"sin i2 ≈ {txt(arr(fb1, 3), 3)} pour le rouge (i2 ≈ {txt(arr(asind(fb1), 1), 1)}°) et sin i2 ≈ {txt(arr(fb2, 3), 3)} pour le violet (i2 ≈ "
       f"{txt(arr(asind(fb2), 1), 1)}°)" in FAQ_ATTENDUE[5][1]
   and arr(asind(arr(fb1, 3)), 1) == arr(asind(fb1), 1) and arr(asind(arr(fb2, 3)), 1) == arr(asind(fb2), 1), "FAQ : exemples recalculés")
for x_, d_, q_ in ((fa1, 3, "FAQ 1"), (asind(fa1), 1, "FAQ 1"), (sind(40) / sind(26), 2, "FAQ 2"), (sind(25) / F(133, 100), 3, "FAQ 4"), (asind(sind(25) / F(133, 100)), 1, "FAQ 4"), (fb1, 3, "FAQ 6"), (fb2, 3, "FAQ 6"),
                   (asind(fb1), 1, "FAQ 6"), (asind(fb2), 1, "FAQ 6")):
    marge(x_, d_, q_)
PHRASE_LC_ = ("La réfraction explique aussi le fonctionnement des lentilles : les [exercices corrigés sur la lentille convergente]"
              "(/ressources-gratuites/exercices-corriges-physique-chimie/lentille-convergente-seconde/) construisent l’image d’un objet et modélisent l’œil.")
PLAT = re.sub(r"\\[,;]", " ", CORPS.replace(PHRASE_LC_, "").replace("{,}", ",")).replace("$", "")
# exemples de la FAQ absents des exercices
for deja in ("1,52", "0,504", "30,3", "2,04", "1,47", "26,0", "0,318", "18,5", "65°", "1,20", "2,50", "1,61", "1,64", "0,399", "0,392", "23,5", "23,1"):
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
ok(INFO["niveaux"] == ["Lycée"] and INFO["theme"] == "Seconde · Réfraction" and INFO.get("section") == "seconde" and "chapitresLies" not in INFO
   and "anciennesAdresses" not in INFO, "niveau, thème et classe")
ok(ICI.parent.name == "exercices-corriges-physique-chimie" and INFO["slug"] == SLUG == "refraction-snell-descartes-seconde" and INFO["titreCourt"] == "Réfraction",
   "rubrique, adresse et titre court")
ok(INFO["titre"] == "Réfraction et loi de Snell-Descartes : exercices corrigés (Seconde)" and "brevet" not in TEXTE.lower(), "titre ; pas de brevet au lycée")
ok(INFO["titreSeo"] == "Loi de Snell-Descartes : exercices corrigés 2de, réfraction", "titre pour les moteurs de recherche")
ok(INFO["chapo"] == "Calculer un angle d’incidence, de réflexion ou de réfraction, mesurer l’indice d’un milieu à partir d’une série de mesures, relier l’indice à "
   "la vitesse de la lumière, expliquer la dispersion de la lumière blanche, puis un exercice type bac sur la table de réfraction de Ptolémée : 4 exercices de "
   "physique de Seconde corrigés pas à pas, avec un schéma à chaque question." and INFO["resume"] == "4 exercices : angle de réfraction, indice, dispersion, type bac",
   "chapeau et résumé")
ok(INFO["description"] == "4 exercices corrigés sur la réfraction en Seconde : loi de Snell-Descartes, angle de réfraction, indice d’un milieu, dispersion de la "
   "lumière blanche, type bac.", "description")
ok(INFO["ordre"] == 14 and INFO["vignette"] == "carte-exercices-refraction", "ordre et vignette")
ordres = {json.loads(p_.read_text(encoding="utf-8").split("\n---\n")[0].removeprefix("---\n")).get("ordre")
          for p_ in (FRONT / "contenu" / "exercices-corriges-physique-chimie").glob("*/formulaire.md") if p_.parent.name != SLUG}
ok(INFO["ordre"] not in ordres, f"ordre déjà pris par une autre page ({sorted(o for o in ordres if o is not None)})")
ok(len(INFO["motsCles"]) == len(set(INFO["motsCles"])) >= 10 and INFO["motsCles"][0] == "exercices corrigés réfraction"
   and {"loi de Snell-Descartes exercice corrigé", "indice de réfraction", "dispersion de la lumière blanche", "calculer un angle de réfraction"} <= set(INFO["motsCles"]),
   "mots-clés")
ok("- Les exercices vont de l’**angle d’incidence** à la **dispersion** : un faisceau laser sur une sculpture de glace, la mesure de l’indice d’un verre de "
   "lunettes, les couleurs d’un lustre en cristal puis, pour finir, un exercice type bac sur la table de réfraction de Ptolémée, qui rassemble tout." in CORPS
   and "la calculatrice en mode degrés, le résultat arrondi avec son unité" in CORPS, "conseils de l’introduction")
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
    '*Angle d’incidence, réflexion, réfraction, vitesse de la lumière · Facile · 15 minutes*',
    '*Tester la loi de Snell-Descartes, mesurer un indice, comparer deux matériaux · Moyen · 25 minutes*',
    '*Indice et couleur, angle de réfraction, dispersion · Moyen · 25 minutes*',
    '*Tester une relation, loi de Snell-Descartes, esprit critique · Type bac · 35 minutes*',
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
        ok(re.search(r"\$[^$]*\d[^$]*(?:\\times|\\div|=|\\approx|<|>|\^)[^$]*\$", attention) is not None, f"Ex{k} « {qq.splitlines()[0]} » : l’erreur fréquente sans calcul")
        ok("[IMAGE_" in qq and "::: resultat" in qq and qq.index("[IMAGE_") < qq.index("::: resultat"), f"Ex{k} « {qq.splitlines()[0]} » : le schéma doit précéder le résultat")
ok(CORPS.count("[ABONNEMENT]") == 1 and CORPS.count("[OUTIL]") == 0 and "outil" not in INFO, "marqueurs : abonnement, pas d’outil")
ok(CORPS.index("## Exercice 2") < CORPS.index("[ABONNEMENT]") < CORPS.index("## Exercice 3"), "abonnement après l’exercice 2")
ok(CORPS.count("[CORRECTION]") == CORPS.count("[FIN_CORRECTION]") == 4
   and all(l_ in ("[CORRECTION]", "[FIN_CORRECTION]") for l_ in re.findall(r"^.*\[(?:FIN_)?CORRECTION\].*$", CORPS, re.M)), "4 corrections repliées, marqueurs seuls sur leur ligne")
ok("«" not in CORPS and "»" not in CORPS, "pas de guillemets dans les exercices")
ok(INFO["liees"] == ["exercices-corriges-physique-chimie/lentille-convergente-seconde", "physique-chimie/unites-si-constantes-physiques", "exercices-corriges-physique-chimie/vitesse-4e", "exercices-corriges-physique-chimie/dilution-seconde",
                     "exercices-corriges-physique-chimie/quantite-de-matiere-seconde"], "pages liées")
for chemin in INFO["liees"]:
    ok((FRONT / "contenu" / chemin / "formulaire.md").exists(), f"page liée introuvable : {chemin}")
# lien retour : page des unités SI et des constantes (écrite par son generer.py, qui doit garder le lien)
DOSSIER_US = FRONT / "contenu" / "physique-chimie" / "unites-si-constantes-physiques"
us = (DOSSIER_US / "formulaire.md").read_text(encoding="utf-8")
retour = json.loads(us.split("\n---\n")[0].removeprefix("---\n"))
ok(f"exercices-corriges-physique-chimie/{SLUG}" in retour.get("liees", []), "lien retour absent : page des unités SI et des constantes")
PHRASE_RETOUR = ("Dans un milieu transparent, la lumière va moins vite que dans le vide : l’indice de réfraction du milieu vaut $n = \\dfrac{c}{v}$. Les "
                 f"[exercices corrigés sur la réfraction en Seconde](/ressources-gratuites/exercices-corriges-physique-chimie/{SLUG}/) s’en servent pour calculer la "
                 "vitesse de la lumière dans la glace et dans le cristal, puis appliquent la loi de Snell-Descartes.")
partie_v = us.split("## V. Les 7 constantes qui définissent le SI {Lycée}", 1)[-1].split("## VI.", 1)[0]
ok(PHRASE_RETOUR in partie_v and us.count(f"/exercices-corriges-physique-chimie/{SLUG}/") == 1 and "## V. Les 7 constantes" in us
   and PHRASE_RETOUR in (DOSSIER_US / "generer.py").read_text(encoding="utf-8") and f'"exercices-corriges-physique-chimie/{SLUG}"' in (DOSSIER_US / "generer.py").read_text(encoding="utf-8"),
   "lien dans le texte absent : partie V de la page des unités SI (et dans son generer.py)")
for lien in re.findall(r"\]\((/ressources-gratuites/[^)]*)\)", CORPS):
    ok(lien.endswith("/"), f"lien sans « / » final : {lien}")
    ok((FRONT / "contenu" / lien.removeprefix("/ressources-gratuites/").strip("/") / "formulaire.md").exists(), f"lien mort : {lien}")
# lien vers la page des lentilles (ajouté le 11/12, avec elle) : la seule phrase de la page qui parle de lentilles
PHRASE_LC = ("La réfraction explique aussi le fonctionnement des lentilles : les [exercices corrigés sur la lentille convergente]"
             "(/ressources-gratuites/exercices-corriges-physique-chimie/lentille-convergente-seconde/) construisent l’image d’un objet et modélisent l’œil.")
ok((LIENS + " " + PHRASE_LC + "\n\n## Exercice 1 :") in CORPS and CORPS.count(PHRASE_LC) == 1, "paragraphe des liens : phrase vers la page des lentilles")
ok(len(re.findall(r"\]\((/ressources-gratuites/[^)]*)\)", CORPS)) == 3, "trois liens dans le texte")
# redirection de l'ancien chapitre « réfraction et dispersion » (Seconde) (retraits.mjs)
retraits = (FRONT / "scripts" / "ressources" / "retraits.mjs").read_text(encoding="utf-8")
bloc_r = re.search(rf"'{SLUG}': \[(.*?)\]", retraits, re.S)
CHAP = {"seconde/refraction-et-dispersion"}
ok(bloc_r is not None and set(re.findall(r"'([^']+)'", bloc_r.group(1))) == CHAP, "retraits.mjs : le chapitre de la réfraction n’est pas redirigé vers la page")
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
ok(len(formules) >= 317, f"formules lues : {len(formules)}")
for f_ in formules:
    ok(not re.search(r"(?<![\\A-Za-z])(imes|frac|dfrac|times|div|approx|text|mathrm|qquad|quad|vec|left|right|sqrt|geq|sin)\b", f_), f"commande LaTeX sans antislash : {f_[:40]}")
    ok(f_.count("{") == f_.count("}") and f_.count("\\left") == f_.count("\\right"), f"accolades ou parenthèses déséquilibrées : {f_[:40]}")
    ok("deg" not in f_ and "^\\circ" not in f_, f"degré écrit autrement que « ° » : {f_[:40]}")
# unités : un résultat chiffré porte son unité (°, m/s, cm), sauf les grandeurs sans unité (indices, sinus, quotients)
SANS_UNITE = {F(x) for x in Q2_ + [N2] + INDS + [SR, SV, SQ2, SQ3, NT]}
for k in sorted(CO):
    for r_ in boites(CO[k], "resultat"):
        for m in re.finditer(r"\$([^$]*)\$(?!\s*(?:m/s|cm|nm|ns)(?![\w]))", r_):
            if m.group(1).endswith("°") or not re.search(r"\d", re.sub(r"_\{[^}]*\}|_\d", "", m.group(1))):
                continue
            v_ = re.findall(r"\d+(?:\{,\}\d+)?", m.group(1))
            ok(v_ != [] and nb(v_[-1]) in SANS_UNITE and not m.group(1).endswith("\\times 10^{8}"), f"Ex{k} : nombre sans unité dans un résultat ({m.group(1)})")
# contextes : pas déjà dans les pages liées, les autres exercices de physique-chimie ni les chapitres d'optique du site
CHANTIER = FRONT / "cours" / "format_v1" / "chantier"
chapitres, ch513 = [], ""
for dossier, num in (("seconde-pc", "512"), ("seconde-pc", "513"), ("seconde-pc", "514"), ("premiere-pc", "494"), ("premiere-pc", "495"), ("premiere-pc", "496"),
                     ("premiere-pc", "497"), ("3e-pc", "532"), ("4e-pc", "547")):
    d_ = next(CHANTIER.joinpath(dossier).glob(f"{num}_*"), None)
    ok(d_ is not None, f"chapitre {num} introuvable")
    if d_:
        lus_ch = [p_.read_text(encoding="utf-8") for p_ in d_.glob("*.txt")]
        chapitres += lus_ch
        if num == "513":
            ch513 = "\n".join(lus_ch)
ok(len(chapitres) >= 25 and len(ch513) > 20000, f"chapitres du site : cours, fiches et exercices lus ({len(chapitres)})")
autres = [(FRONT / "contenu" / chemin / "formulaire.md").read_text(encoding="utf-8") for chemin in INFO["liees"]]
autres += [p_.read_text(encoding="utf-8") for p_ in (FRONT / "contenu" / "exercices-corriges-physique-chimie").glob("*/formulaire.md") if p_.parent.name != SLUG]
for autre in autres + chapitres:
    # (47,8° à 80° dans l'eau est aussi calculé par le programme Python du chapitre : une valeur de la loi, dans un autre contexte)
    for propre in ("sculpture", "festival", "bloc de glace", "amincis", "très aminci", "technicienne", "pampille", "lustre", "Ptolémée", "Alexandrie",
                   "1{,}31", "1,31", "1{,}555", "1,555", "1{,}580", "1,580", "38{,}7", "38,7", "33{,}8", "33{,}2", "0{,}7405", "52{,}6", "0{,}626", "0{,}563"):
        ok(not re.search(rf"(?<![\w]){re.escape(propre)}(?![\w])", autre), f"contexte déjà présent dans une page voisine ou un chapitre : {propre}")
for mot in ("périscope", "plexiglas", "aquarium", "poisson", "pêcheur", "arc-en-ciel", "diamant", "Python", "piscine", "paille", "flint", "mirage", "goutte",
            "fibre optique", "éthanol", "demi-cylindre", "lac", "loupe", "antireflet", "coucher du Soleil", "miroir", "lentille", "prisme de verre", "Ibn Sahl",
            "Willebrord"):
    ok(not re.search(rf"(?<![\w-]){re.escape(mot)}(?![\w])", PLAT, re.I), f"contexte repris d’un chapitre du site : {mot}")

STATS_MIN = {"egalites": 103, "arrondis": 73, "comparaisons": 6, "unites": 67, "symboles": 161, "nommees": 43, "sinus": 66}
ok(all(stats[k_] >= v_ for k_, v_ in STATS_MIN.items()), f"relations lues : {stats}")
print(f"{controles} contrôles ({stats['egalites']} égalités, {stats['arrondis']} arrondis, {stats['comparaisons']} comparaisons, "
      f"{stats['unites']} avec unités des deux côtés, {stats['symboles']} unités de grandeurs nommées, {stats['nommees']} relations entre grandeurs nommées, "
      f"{stats['sinus']} avec un sinus), {len(erreurs)} erreur(s)")
for e_ in erreurs[:40]:
    print("  ✗", e_)
sys.exit(1 if erreurs else 0)
