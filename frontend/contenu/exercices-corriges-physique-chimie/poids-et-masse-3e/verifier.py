# -*- coding: utf-8 -*-
"""Vérification de la page « Poids et masse : exercices corrigés (3e) ».

    python -X utf8 contenu/exercices-corriges-physique-chimie/poids-et-masse-3e/verifier.py

1. Chaque relation entre grandeurs écrite dans la page, la FAQ, les textes des
   images et les schémas (« = », « ≈ », « < », « > », « , soit ») est
   recalculée en fractions exactes, AVEC SES UNITÉS (kg, N, N/kg, m, cm, km,
   N·m²/kg², m², kg²) ; l'écriture scientifique (« 3,3 × 10⁻⁹ ») et les
   puissances (« (0,10)² ») sont lues exactement. Une égalité doit être exacte,
   un « ≈ » l'arrondi au dernier chiffre écrit (une centaine pour « 6 000 »),
   une comparaison vraie. Une grandeur nommée en tête de chaîne (P, m, g, F,
   G, d, R…) impose sa dimension ; dans chaque question, les grandeurs
   nommées reçoivent leur valeur et chaque relation qui les cite est recalculée.
2. Les données sont les mêmes dans les énoncés, dans figures.py et dans la
   réalité (Terre, Titan, Saturne, sonde Huygens, boules de pétanque) ; chaque
   réponse est recalculée à partir des seules données lues dans l'énoncé ;
   chaque nombre écrit dans un exercice est une donnée, un résultat ou une
   conversion de cet exercice.
3. Les schémas sont fidèles : poids depuis le centre de gravité, verticaux,
   vers le bas, à l'échelle ; graphique P = f(m) (points, droite par
   l'origine, pente g) ; barres à l'échelle ; boules à l'échelle et posées ;
   échelle des puissances de dix ; forces d'interaction opposées, de même
   longueur, chacune sur l'objet qui la subit ; anneaux de Saturne devant et
   derrière la planète, orbite de Titan aplatie comme les anneaux ; textes et
   descriptions des images exacts ; les images des énoncés ne donnent pas les
   réponses.
4. Référencement et forme de la page (4 exercices, « Type brevet » en
   dernier), redirection des anciens chapitres, liens retour, contextes absents
   des pages voisines et des chapitres du site.

Variables d'environnement (tests de mutation) : PM_TEXTE (autre texte), PM_FIGURES (autre dossier
de figures), PM_ARRET=1 (s'arrêter à la première faute).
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
TEXTE = Path(os.environ.get("PM_TEXTE", ICI / "formulaire.md")).read_text(encoding="utf-8")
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
        if os.environ.get("PM_ARRET"):          # tests de mutation : s'arrêter à la première faute
            print("ERREUR :", quoi)
            sys.exit(1)


sys.path.insert(0, str(Path(os.environ.get("PM_FIGURES", ICI / "figures"))))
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
    for nom in ("\\dfrac", "\\frac"):
        while nom in s:
            i = s.index(nom)
            j = i + len(nom)
            f1 = accolade(s, j)
            f2 = accolade(s, f1 + 1)
            s = s[:i] + f"(({s[j + 1:f1]})/({s[f1 + 2:f2]}))" + s[f2 + 1:]
    return s


MASSE, LONG, ZERO = (1, 0, 0), (0, 1, 0), (0, 0, 0)
FORCE, PESANT, UNIT_G = (1, 1, -2), (0, 1, -2), (-1, 3, -2)


def dim(*parts):
    return tuple(sum(p[i] * e for p, e in parts) for i in range(3))


UNITES = {"kg": (F(1), MASSE), "N": (F(1), FORCE), "m": (F(1), LONG), "cm": (F(1, 100), LONG), "km": (F(1000), LONG),
          "Nparkg": (F(1), PESANT), "unitG": (F(1), UNIT_G), "kgcarre": (F(1), (2, 0, 0)), "mcarre": (F(1), (0, 2, 0))}
EXPOSANTS = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹⁻", "0123456789-")


def indices(s):
    """\\vec{F}_{A/B} → FAsurB ; g_{\\text{Titan}} → gTitan ; m_A → mA ; R_T^2 → RT^2."""
    s = re.sub(r"\\vec\{([^{}]*)\}", r"\1", s)
    s = re.sub(r"_\{\\(?:mathrm|text)\{([^{}]*)\}\}", lambda m: m.group(1).replace(" ", "").replace("/", "sur"), s)
    s = re.sub(r"_\{([A-Za-z/]+)\}", lambda m: m.group(1).replace("/", "sur"), s)
    return re.sub(r"(?<=[A-Za-z])_([A-Za-z])", r"\1", s)


def norm(s):
    """Texte (LaTeX ou Unicode) → suite de nombres, unités, opérations et relations."""
    s = s.replace("$", " ")
    s = re.sub(r"\\(?:begin|end)\{aligned\}", " ", s).replace("&", " ").replace("\\\\", " ")
    s = re.sub(r"\\q?quad\b", " ", s)
    s = re.sub(r"\\text\{\s*kg\s*\}\^2", " kgcarre ", s)
    s = re.sub(r"\\text\{\s*m\s*\}\^2", " mcarre ", s)
    s = s.replace("N·m²/kg²", " unitG ")
    s = indices(s)
    s = s.replace("\\ell", " ell ")
    s = dfrac(s)
    s = re.sub(r"\\text\{\s*([^{}]*?)\s*\}", r" \1 ", s)
    s = s.replace("N/kg", " Nparkg ")
    s = s.replace("{,}", ",")
    for _ in range(3):
        s = re.sub(r"(\d)\\,(\d{3})(?!\d)", r"\1\2", s)
        s = re.sub(r"(\d)[\u00a0\u202f\u2009 ](\d{3})(?!\d)", r"\1\2", s)
    s = re.sub(r"(\d),(\d)", r"\1.\2", s)
    for a, b in (("\\times", "*"), ("\\div", "/"), ("\\approx", "≈"), ("\\leqslant", "≤"), ("\\geqslant", "≥"),
                 ("\\leq", "≤"), ("\\geq", "≥"), ("\\neq", "≠"), ("\\left", " "), ("\\right", " "),
                 ("×", "*"), ("÷", "/"), ("−", "-"), ("⩽", "≤"), ("⩾", "≥")):
        s = s.replace(a, b)
    s = re.sub(r"(?<![A-Za-z])kg²", " kgcarre ", s)
    s = re.sub(r"(?<![A-Za-z])m²", " mcarre ", s)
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


TOK = re.compile(r"⟦(\d+(?:\.\d+)?)\|(-?\d+)(\|p)?⟧|(\d+(?:\.\d+)?)|([A-Za-zÀ-ÖØ-öø-ÿ][A-Za-z0-9À-ÖØ-öø-ÿ_’']*)|(≈|≤|≥|≠|=|<|>)|([-+*/()^])|(\S)")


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
    if run and 0 <= j < len(toks) and toks[j][0] == "autre" and (run[0] if sens < 0 else run[-1]) in BINAIRES:
        return [], None
    while run:
        if any(t[0] == "num" or (t[0] == "autre" and t[1] in valeurs) for t in run):
            try:
                return run, evaluer(run, valeurs)
            except (ValueError, ZeroDivisionError):
                pass
        run = run[1:] if sens < 0 else run[:-1]
    return [], None


SYMB_DIM = {"P": FORCE, "PTerre": FORCE, "PTitan": FORCE, "F": FORCE, "F'": FORCE, "m": MASSE, "mA": MASSE, "mB": MASSE, "M": MASSE,
            "MT": MASSE, "MS": MASSE, "g": PESANT, "gTerre": PESANT, "gTitan": PESANT, "G": UNIT_G, "d": LONG, "R": LONG, "RT": LONG, "ell": LONG}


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
                rel_ = sum(n_[1] / 2 / abs(n_[0]) for n_ in nums_d if not n_[2] and n_[0] != 0 and ("." in n_[3] or "e" in n_[3]))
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
ok(stats["egalites"] >= 42 and stats["arrondis"] >= 32 and stats["comparaisons"] >= 4 and stats["unites"] >= 13 and stats["symboles"] >= 100,
   f"relations lues : {stats}")


# ---------------------------------------------------------------- 2. Données et réponses recalculées
exos = re.split(r"^## Exercice (\d+) :", CORPS, flags=re.M)
EN, CO = {}, {}
for i in range(1, len(exos), 2):
    k = int(exos[i])
    en, co = exos[i + 1].split("[CORRECTION]")
    EN[k], CO[k] = en, co.split("[FIN_CORRECTION]")[0]
QUESTIONS = {1: 4, 2: 4, 3: 4, 4: 4}
ok(sorted(EN) == [1, 2, 3, 4], "exercices 1 à 4")


def question(k, q):
    parts = re.split(r"^#### Question (\d+) :", CO[k], flags=re.M)
    return dict(zip(map(int, parts[1::2]), parts[2::2])).get(q, "")


def resultat(k, q):
    return " ".join(boites(question(k, q), "resultat"))


def erreur(k, q):
    return " ".join(boites(question(k, q), "attention Erreur fréquente"))


NB = r"(\d+(?:\\,\d{3})*(?:\{,\}\d+)?)"
SCI = r"(\d+(?:\{,\}\d+)?) \\times 10\^\{(-?\d+)\}"


def lire(k, motif, quoi, ou=None):
    m = re.search(motif, EN[k] if ou is None else ou)
    ok(m is not None, f"Ex{k} : donnée introuvable ({quoi})")
    if not m:
        return F(-1)
    v = F(m.group(1).replace("\\,", "").replace("{,}", "."))
    if m.lastindex and m.lastindex >= 2:
        v *= F(10) ** int(m.group(2))
    return v


def fr(x, d=None):
    """Nombre écrit comme dans la page : 5\\,997{,}6 ; avec d décimales si d est donné (d < 0 : arrondi aux dizaines…)."""
    x = F(x)
    q = Decimal(x.numerator) / Decimal(x.denominator)
    if d is None:
        ok(q * 10 ** 6 == int(q * 10 ** 6), f"nombre non décimal écrit sans arrondi : {float(x)}")
        s = format(q.normalize(), "f")
    else:
        s = format(q.quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP), "f") if d >= 0 else \
            format((q / 10 ** -d).quantize(Decimal(1), rounding=ROUND_HALF_UP) * 10 ** -d, "f")
    ent, _, frac = s.partition(".")
    g = []
    while len(ent) > 3 and ent.isdigit():
        g.insert(0, ent[-3:])
        ent = ent[:-3]
    ent = "\\,".join([ent] + g)
    return ent + ("{,}" + frac if frac else "")


def arr(x, d):
    """Valeur arrondie à d décimales (demi vers le haut) ; d < 0 : aux dizaines, centaines…"""
    return F(fr(x, d).replace("\\,", "").replace("{,}", "."))


def sci(x, c=2):
    """Écriture scientifique à c chiffres : 3{,}3 \\times 10^{-9}."""
    x = F(x)
    e = math.floor(math.log10(float(x)))
    m = x / F(10) ** e
    q = (Decimal(m.numerator) / Decimal(m.denominator)).quantize(Decimal(1).scaleb(-(c - 1)), rounding=ROUND_HALF_UP)
    if q >= 10:
        q, e = q / 10, e + 1
    return f"{str(q).replace('.', '{,}')} \\times 10^{{{e}}}"


def sci_val(x, c=2):
    m = re.fullmatch(r"(\d+(?:\{,\}\d+)?) \\times 10\^\{(-?\d+)\}", sci(x, c))
    return F(m.group(1).replace("{,}", ".")) * F(10) ** int(m.group(2))


# Exercice 1 : la citrouille géante
m1 = lire(1, r"la balance du concours affiche \$" + NB + r"\$ kg pour la citrouille gagnante", "masse de la citrouille")
g = lire(1, r"On prendra \$g = " + NB + r"\$ N/kg\.", "intensité de la pesanteur")
ech1 = lire(1, r"à l’échelle de \$1\$ cm pour \$" + NB + r"\$ N\.", "échelle")
P2 = lire(1, r"Le poids d’une deuxième citrouille vaut \$" + NB + r"\$ N\.", "poids de la deuxième citrouille")
ok((m1, g, ech1, P2) == (FIG.EX1_M, FIG.G_TERRE, FIG.EX1_ECHELLE, FIG.EX1_P2), "Ex1 : données ≠ figures.py")
P1 = m1 * g
P1a = arr(P1, -2)
L1 = P1a / ech1
m2 = P2 / g
ok((P1, P1a, L1, m2) == (FIG.EX1_P, FIG.EX1_P_ARR, FIG.EX1_L_CM, FIG.EX1_M2), "Ex1 : calculs de figures.py ≠ calculs refaits")
ok(resultat(1, 1) == f"La valeur affichée par la balance est une masse : la citrouille a une masse de ${fr(m1)}$ kg.", "Ex1 Q1 : résultat")
ok(f"La balance affiche ${fr(m1)}$ kg : la valeur est en kilogrammes" in question(1, 1), "Ex1 Q1 : unité")
ok(f"on dit que la citrouille pèse ${fr(m1)}$ kg" in erreur(1, 1) and f"un objet de $1$ kg a un poids de $1 \\times {fr(g)} = {fr(g)}$ N, et non de $1$ N" in erreur(1, 1),
   "Ex1 Q1 : erreur fréquente")
ok(resultat(1, 2) == f"Le poids de la citrouille vaut ${fr(P1)}$ N, soit environ ${fr(P1a)}$ N à la centaine de newtons près.", "Ex1 Q2 : résultat")
ok(f"$m = {fr(m1)}$ kg et $g = {fr(g)}$ N/kg." in question(1, 2) and f"P = m \\times g = {fr(m1)} \\times {fr(g)} = {fr(P1)}\\ \\text{{N}}" in question(1, 2),
   "Ex1 Q2 : calcul")
ok(f"${fr(P1)}$ N est entre ${fr(P1a - 100)}$ N et ${fr(P1a)}$ N, plus près de ${fr(P1a)}$ N" in question(1, 2) and P1a - 100 < P1 < P1a and P1a - P1 < 50,
   "Ex1 Q2 : arrondi à la centaine")
ok(f"Diviser au lieu de multiplier : ${fr(m1)} \\div {fr(g)} \\approx {fr(m1 / g, 0)}$ N" in erreur(1, 2)
   and f"d’où ${fr(m1)} \\times {fr(g)} \\approx {fr(P1a)}$ N" in erreur(1, 2), "Ex1 Q2 : erreur fréquente")
ok(resultat(1, 3) == f"Le poids de la citrouille a pour point d’application $G$, pour direction la verticale, pour sens le bas et pour valeur environ ${fr(P1a)}$ N : "
   f"il se représente par une flèche de ${fr(L1)}$ cm partant de $G$.", "Ex1 Q3 : résultat")
ok("- Point d’application : le centre de gravité $G$ de la citrouille.\n- Direction : la verticale.\n- Sens : vers le bas, vers le centre de la Terre.\n"
   f"- Valeur : $P \\approx {fr(P1a)}$ N." in question(1, 3), "Ex1 Q3 : les quatre caractéristiques")
ok(f"\\ell = \\dfrac{{{fr(P1a)}}}{{{fr(ech1)}}} = {fr(L1)}\\ \\text{{cm}}" in question(1, 3) and f"une flèche verticale, vers le bas, de ${fr(L1)}$ cm" in question(1, 3),
   "Ex1 Q3 : longueur de la flèche")
ok(f"Diviser la masse par l’échelle : ${fr(m1)} \\div {fr(ech1)} \\approx {fr(m1 / ech1, 1)}$ cm" in erreur(1, 3)
   and f"c’est le poids, environ ${fr(P1a)}$ N, qu’il faut diviser par ${fr(ech1)}$, d’où une flèche de ${fr(L1)}$ cm" in erreur(1, 3), "Ex1 Q3 : erreur fréquente")
ok(resultat(1, 4) == f"La deuxième citrouille a une masse de ${fr(m2)}$ kg. C’est la première, avec ${fr(m1)}$ kg, qui a la plus grande masse." and m2 < m1,
   "Ex1 Q4 : résultat")
ok(f"m = \\dfrac{{P}}{{g}} = \\dfrac{{{fr(P2)}}}{{{fr(g)}}} = {fr(m2)}\\ \\text{{kg}}" in question(1, 4) and f"${fr(m2)}$ kg $< {fr(m1)}$ kg" in question(1, 4),
   "Ex1 Q4 : calcul et comparaison")
ok(f"Multiplier le poids par $g$ : ${fr(P2)} \\times {fr(g)} = {fr(P2 * g)}$ kg, une citrouille de plus de ${int(P2 * g / 1000)}$ tonnes" in erreur(1, 4)
   and f"${fr(P2)} \\div {fr(g)} = {fr(m2)}$ kg" in erreur(1, 4), "Ex1 Q4 : erreur fréquente")
ok(L1.denominator == 1 and 2 <= L1 <= 6 and m2.denominator == 1, "Ex1 : flèche d’un nombre entier de centimètres, masse entière")
ok(300 <= m1 <= 1300 and 300 <= m2 < m1, "Ex1 : citrouilles de concours invraisemblables (record du monde : environ 1 250 kg)")
# Exercice 2 : les pots de confiture
lig_m = re.search(r"^\| Masse \$m\$ \(kg\) \|(.*)\|$", EN[2], re.M)
lig_p = re.search(r"^\| Poids \$P\$ \(N\) \|(.*)\|$", EN[2], re.M)
noms_pots = re.search(r"^\| Pot \|(.*)\|$", EN[2], re.M)
ok(lig_m is not None and lig_p is not None and noms_pots is not None, "Ex2 : tableau des pots")
mp = [F(x.replace("{,}", ".")) for x in re.findall(r"\$(\d+\{,\}\d+)\$", lig_m.group(1))] if lig_m else []
pp = [F(x.replace("{,}", ".")) for x in re.findall(r"\$(\d+\{,\}\d+)\$", lig_p.group(1))] if lig_p else []
ok(noms_pots is not None and [x.strip() for x in noms_pots.group(1).split("|")] == list("ABCDE"), "Ex2 : pots A à E")
ok(mp == FIG.EX2_M and pp == FIG.EX2_P, "Ex2 : données ≠ figures.py")
ok(all(len(x.split("{,}")[1]) == 2 for x in re.findall(r"\$(\d+\{,\}\d+)\$", lig_m.group(1) if lig_m else "")), "Ex2 : masses au centième")
ok(all(len(x.split("{,}")[1]) == 1 for x in re.findall(r"\$(\d+\{,\}\d+)\$", lig_p.group(1) if lig_p else "")), "Ex2 : poids au dixième")
maxD = lire(2, r"un dynamomètre gradué de \$0\$ à \$" + NB + r"\$ N\.", "graduation du dynamomètre")
mG = lire(2, r"Le plus gros pot de la réserve a une masse de \$" + NB + r"\$ kg\.", "masse du plus gros pot")
ok((maxD, mG) == (FIG.EX2_MAX, FIG.EX2_M_GROS), "Ex2 : données ≠ figures.py (graduation, gros pot)")
ok(len(mp) == len(pp) == 5 and all(p_ == arr(m_ * FIG.G_TERRE, 1) for m_, p_ in zip(mp, pp)), "Ex2 : chaque poids mesuré = m × 9,8 arrondi au dixième")
ok("Le dynamomètre donne le poids au dixième de newton près." in EN[2], "Ex2 : précision de la mesure annoncée")
quot = [p_ / m_ for m_, p_ in zip(mp, pp)] if len(mp) == 5 else [F(1)] * 5
ok(quot == FIG.EX2_QUOTIENTS, "Ex2 : quotients de figures.py ≠ quotients recalculés")
gC = pp[2] / mp[2] if len(mp) == 5 else F(0)
PG = mG * gC
ok(gC == FIG.EX2_G == FIG.G_TERRE and pp[2] == mp[2] * FIG.G_TERRE and PG == FIG.EX2_P_GROS, "Ex2 : coefficient lu sur le pot C, exactement sur la droite")
ok(resultat(2, 1) == "Les cinq points sont alignés sur une droite qui passe par l’origine du repère.", "Ex2 Q1 : résultat")
ok("On prendra $1$ cm pour $0{,}1$ kg en abscisse et $1$ cm pour $1$ N en ordonnée." in EN[2]
   and f"En abscisse, la masse de $0$ à $1{{,}}2$ kg ; en ordonnée, le poids de $0$ à $12$ N" in question(2, 1) and mG < F("1.2") and PG < 12, "Ex2 Q1 : axes")
ok(f"Le pot A donne le point d’abscisse ${fr(mp[0], 2)}$ kg et d’ordonnée ${fr(pp[0], 1)}$ N" in question(2, 1), "Ex2 Q1 : premier point")
ok(f"pour le pot B, ${fr(mp[1], 2)} \\times {fr(g)} = {fr(mp[1] * g)}$ N, lu ${fr(pp[1], 1)}$ N, donc son point est un peu sous la droite" in erreur(2, 1)
   and pp[1] < mp[1] * g, "Ex2 Q1 : erreur fréquente")
lig_q = re.search(r"^\| \$P \\div m\$ \(N/kg\) \|(.*)\|$", question(2, 2), re.M)
attendu_q = " | ".join(f"${fr(q_)}$" if (q_ * 10).denominator == 1 else f"$\\approx {fr(q_, 1)}$" for q_ in quot)
ok(lig_q is not None and lig_q.group(1).strip() == attendu_q, f"Ex2 Q2 : tableau des quotients ({lig_q.group(1).strip() if lig_q else ''})")
ok(f"pour le pot A, ${fr(pp[0], 1)} \\div {fr(mp[0], 2)} = {fr(quot[0])}$ N/kg, et pour le pot E, ${fr(pp[4], 1)} \\div {fr(mp[4], 2)} = {fr(quot[4])}$ N/kg" in question(2, 2),
   "Ex2 Q2 : exemples de quotients")
ok(resultat(2, 2) == "Oui, le poids est proportionnel à la masse : les points sont alignés sur une droite passant par l’origine, "
   f"et le quotient $P \\div m$ vaut presque toujours ${fr(gC)}$ N/kg." and max(abs(q_ - gC) for q_ in quot) <= F("0.3")
   and sum(1 for q_ in quot if arr(q_, 1) == gC) >= 3, "Ex2 Q2 : résultat")
ok(f"${fr(pp[0], 1)} \\div {fr(mp[0], 2)} = {fr(quot[0])}$ mais ${fr(pp[1], 1)} \\div {fr(mp[1], 2)} \\approx {fr(quot[1], 1)}$" in erreur(2, 2), "Ex2 Q2 : erreur fréquente")
ok(f"$m = {fr(mp[2], 2)}$ kg et $P = {fr(pp[2], 1)}$ N." in question(2, 3)
   and f"\\dfrac{{P}}{{m}} = \\dfrac{{{fr(pp[2], 1)}}}{{{fr(mp[2], 2)}}} = {fr(gC)}\\ \\text{{N/kg}}" in question(2, 3), "Ex2 Q3 : calcul du coefficient")
ok(f"et il vaut ${fr(gC)}$ N/kg : c’est l’intensité de la pesanteur $g$ sur Terre, et $P = m \\times g$." in question(2, 3), "Ex2 Q3 : grandeur reconnue")
ok(resultat(2, 3) == f"Le coefficient de proportionnalité vaut ${fr(gC)}$ N/kg : c’est l’intensité de la pesanteur sur Terre, $g = {fr(gC)}$ N/kg.", "Ex2 Q3 : résultat")
ok(f"Diviser la masse par le poids : ${fr(mp[2], 2)} \\div {fr(pp[2], 1)} \\approx {fr(mp[2] / pp[2], 2)}$" in erreur(2, 3)
   and f"est ${fr(pp[2], 1)} \\div {fr(mp[2], 2)} = {fr(gC)}$ N/kg" in erreur(2, 3), "Ex2 Q3 : erreur fréquente")
ok(f"P = m \\times g = {fr(mG, 2)} \\times {fr(g)} = {fr(PG)}\\ \\text{{N}}" in question(2, 4) and f"${fr(PG)}$ N $> {fr(maxD)}$ N" in question(2, 4), "Ex2 Q4 : calcul")
ok(resultat(2, 4) == f"Non : le poids du pot vaut environ ${fr(PG, 1)}$ N, plus que les ${fr(maxD)}$ N de la graduation. Soline ne peut pas mesurer ce poids avec ce dynamomètre."
   and PG > maxD > mG, "Ex2 Q4 : résultat")
ok(f"Comparer la masse à la graduation : ${fr(mG, 2)} < {fr(maxD)}$" in erreur(2, 4) and f"${fr(mG, 2)} \\times {fr(g)} \\approx {fr(PG, 1)}$ N, qui dépasse ${fr(maxD)}$ N" in erreur(2, 4),
   "Ex2 Q4 : erreur fréquente")
ok(max(pp) < maxD < PG and F("0.1") <= mp[0] and mp[-1] <= 1, "Ex2 : pots de confiture et dynamomètre invraisemblables")
# Exercice 3 : les boules de pétanque
m3 = lire(3, r"Deux boules A et B, de masse \$" + NB + r"\$ kg chacune", "masse d’une boule")
d3cm = lire(3, r"leurs centres sont à \$" + NB + r"\$ cm l’un de l’autre\.", "distance entre les centres")
Gc = lire(3, r"Constante de gravitation : \$G = " + SCI + r"\$ N·m²/kg²\.", "constante de gravitation")
g3 = lire(3, r"Sur Terre : \$g = " + NB + r"\$ N/kg\.", "intensité de la pesanteur")
MT = lire(3, r"Masse de la Terre : \$M_T = " + SCI + r"\$ kg", "masse de la Terre")
RT = lire(3, r"rayon de la Terre : \$R_T = " + SCI + r"\$ m\.", "rayon de la Terre")
d3cm2 = lire(3, r"les centres sont maintenant à \$" + NB + r"\$ cm l’un de l’autre", "nouvelle distance")
ok((m3, d3cm, Gc, g3, MT, RT) == (FIG.EX3_M, FIG.EX3_D_CM, FIG.G_GRAV, FIG.G_TERRE, FIG.M_TERRE, FIG.R_TERRE) and d3cm2 == 2 * d3cm, "Ex3 : données ≠ figures.py")
d3 = d3cm / 100
F3 = Gc * m3 * m3 / d3 ** 2
P3 = m3 * g3
F3r = sci_val(F3, 3)
rap3 = P3 / F3
Ft = Gc * MT * m3 / RT ** 2
F3b = Gc * m3 * m3 / (d3cm2 / 100) ** 2
ok((d3, F3, P3, rap3, Ft, F3b) == (FIG.EX3_D, FIG.EX3_F, FIG.EX3_P, FIG.EX3_RAPPORT, FIG.EX3_F_TERRE, FIG.EX3_F2), "Ex3 : calculs de figures.py ≠ calculs refaits")
sG = sci(Gc, 3)
ok(f"d = {fr(d3cm)}\\ \\text{{cm}} = {fr(d3, 2)}\\ \\text{{m}}" in question(3, 1), "Ex3 Q1 : distance en mètres")
ok(f"F &= {sG} \\\\\n&\\quad \\times \\dfrac{{{fr(m3, 3)} \\times {fr(m3, 3)}}}{{({fr(d3, 2)})^2}} \\\\\n&= {sG} \\times \\dfrac{{{fr(m3 * m3)}}}{{{fr(d3 * d3)}}}" in question(3, 1),
   "Ex3 Q1 : valeurs remplacées")
ok(f"F &= {sG} \\times {fr(m3 * m3 / d3 ** 2)} \\\\\n&\\approx {sci(F3, 3)}\\ \\text{{N}}" in question(3, 1), "Ex3 Q1 : calcul")
ok(resultat(3, 1) == f"Les deux boules s’attirent avec une force d’environ ${sci(F3)}$ N.", "Ex3 Q1 : résultat")
ok(f"${sG} \\times {fr(m3 * m3)} \\div 10^2 \\approx {sci(F3 / (d3cm / d3) ** 2)}$ N, une force ${fr((d3cm / d3) ** 2)}$ fois trop petite" in erreur(3, 1)
   and f"$d = {fr(d3, 2)}$ m" in erreur(3, 1) and d3cm ** 2 == 100, "Ex3 Q1 : erreur fréquente")
ok(f"P = m \\times g = {fr(m3, 3)} \\times {fr(g3)} = {fr(P3)}\\ \\text{{N}}" in question(3, 2)
   and f"\\dfrac{{P}}{{F}} \\approx \\dfrac{{{fr(P3)}}}{{{sci(F3, 3)}}} \\approx {sci(rap3)}" in question(3, 2) and sci(P3 / F3r) == sci(rap3), "Ex3 Q2 : calculs")
ok(resultat(3, 2) == f"Le poids d’une boule vaut ${fr(P3)}$ N : il est environ ${sci(rap3)}$ fois, soit environ deux milliards de fois, plus grand que l’attraction "
   "entre les deux boules. Cette attraction est bien trop faible pour être sentie ou pour faire bouger une boule." and F("1.5e9") <= rap3 < F("2.5e9"), "Ex3 Q2 : résultat")
ok(f"Diviser la force par le poids : ${sci(F3, 3)} \\div {fr(P3)} \\approx {sci(F3r / P3)}$, puis annoncer que le poids est ${sci(F3r / P3)}$ fois plus grand" in erreur(3, 2)
   and f"${fr(P3)} \\div ({sci(F3, 3)}) \\approx {sci(rap3)}$" in erreur(3, 2), "Ex3 Q2 : erreur fréquente")
ok(f"M_T \\times m &= {sci(MT, 3)} \\times {fr(m3, 3)} \\\\\n&= {sci(MT * m3, 4)}\\ \\text{{kg}}^2" in question(3, 3) and sci_val(MT * m3, 4) == MT * m3,
   "Ex3 Q3 : produit des masses")
ok(f"R_T^2 &= \\left({sci(RT, 3)}\\right)^2 \\\\\n&\\approx {sci(RT ** 2, 4)}\\ \\text{{m}}^2" in question(3, 3), "Ex3 Q3 : carré du rayon")
ok(f"F &\\approx {sG} \\\\\n&\\quad \\times \\dfrac{{{sci(MT * m3, 4)}}}{{{sci(RT ** 2, 4)}}} \\\\\n&\\approx {fr(Ft, 2)}\\ \\text{{N}}" in question(3, 3)
   and arr(Gc * MT * m3 / sci_val(RT ** 2, 4), 2) == arr(Ft, 2), "Ex3 Q3 : calcul de la force")
ok(f"La force vaut environ ${fr(Ft, 2)}$ N, et le poids ${fr(P3)}$ N : les deux valeurs sont presque égales." in question(3, 3) and abs(Ft - P3) / P3 < F(1, 100),
   "Ex3 Q3 : comparaison")
ok(resultat(3, 3) == f"La Terre attire une boule avec une force d’environ ${fr(Ft, 2)}$ N, presque égale à son poids, ${fr(P3)}$ N. Le poids d’un objet posé sur la Terre "
   "est donc pratiquement la force d’attraction gravitationnelle que la Terre exerce sur lui.", "Ex3 Q3 : résultat")
ok(f"avec $R_T = {sci(RT, 3)}$ au dénominateur, on trouve $F \\approx {sci(Gc * MT * m3 / RT)}$ N" in erreur(3, 3)
   and f"ici $R_T^2 \\approx {sci(RT ** 2, 4)}$ m²" in erreur(3, 3) and Gc * MT * m3 / RT > 10 ** 6 * P3, "Ex3 Q3 : erreur fréquente (des millions de fois)")
ok(f"${fr(d3cm2)}$ cm $= 2 \\times {fr(d3cm)}$ cm" in question(3, 4) and "multiplié par $2^2 = 4$" in question(3, 4), "Ex3 Q4 : distances comparées")
ok(f"F' &= \\dfrac{{F}}{{4}} \\approx \\dfrac{{{sci(F3, 3)}}}{{4}} \\\\\n&\\approx {sci(F3b)}\\ \\text{{N}}" in question(3, 4) and sci(F3r / 4) == sci(F3b), "Ex3 Q4 : calcul")
ok(resultat(3, 4) == f"À ${fr(d3cm2)}$ cm, la force vaut environ ${sci(F3b)}$ N, quatre fois moins qu’à ${fr(d3cm)}$ cm. La force exercée par A sur B et celle exercée "
   "par B sur A ont la même valeur, la même direction et des sens opposés." and F3 / F3b == 4, "Ex3 Q4 : résultat")
ok(f"${sci(F3, 3)} \\div 2 \\approx {sci(F3r / 2)}$ N" in erreur(3, 4) and f"divisée par $2^2 = 4$, d’où environ ${sci(F3b)}$ N" in erreur(3, 4), "Ex3 Q4 : erreur fréquente")
ok("les forces $\\vec{F}_{A/B}$ et $\\vec{F}_{B/A}$ ont la même direction, la droite qui joint les centres, des sens opposés et la même valeur" in question(3, 4),
   "Ex3 Q4 : forces réciproques")
# boules de pétanque réglementaires : 650 à 800 g, 70,5 à 80 mm de diamètre ; elles ne se touchent pas
ok(F("0.650") <= m3 <= F("0.800") and F("7.05") <= FIG.EX3_DIAMETRE_CM <= 8 and FIG.EX3_DIAMETRE_CM < d3cm, "Ex3 : boules de pétanque invraisemblables")
# Exercice 4 : la sonde Huygens
m4 = lire(4, r"Masse de la sonde Huygens : \$m = " + NB + r"\$ kg\.", "masse de la sonde")
M4 = lire(4, r"Titan : masse \$M = " + SCI + r"\$ kg", "masse de Titan")
R4km = lire(4, r"rayon \$R = " + NB + r"\$ km", "rayon de Titan")
gTi = lire(4, r"intensité de la pesanteur à sa surface \$g_\{\\text\{Titan\}\} = " + NB + r"\$ N/kg\.", "pesanteur sur Titan")
MS = lire(4, r"Saturne : masse \$M_S = " + SCI + r"\$ kg\.", "masse de Saturne")
d4km = lire(4, r"Distance entre les centres de Saturne et de Titan : \$d = " + SCI + r"\$ km\.", "distance Saturne – Titan")
gT = lire(4, r"Sur Terre : \$g_\{\\text\{Terre\}\} = " + NB + r"\$ N/kg\.", "pesanteur sur Terre")
G4 = lire(4, r"avec \$G = " + SCI + r"\$ N·m²/kg²", "constante de gravitation")
ech4 = lire(4, r"à l’échelle de \$1\$ cm pour \$" + NB + r"\$ N\.", "échelle")
ok((m4, M4, R4km, gTi, MS, d4km, gT, G4, ech4) == (FIG.EX4_M, FIG.M_TITAN, FIG.R_TITAN_KM, FIG.G_TITAN, FIG.M_SATURNE, FIG.D_ST_KM, FIG.G_TERRE, FIG.G_GRAV,
                                                    FIG.EX4_ECHELLE), "Ex4 : données ≠ figures.py")
PT = m4 * gT
PTi = m4 * gTi
rap4 = PT / PTi
R4 = R4km * 1000
gcalc = G4 * M4 / R4 ** 2
d4 = d4km * 1000
Fst = G4 * MS * M4 / d4 ** 2
ok((PT, PTi, rap4, gcalc, Fst) == (FIG.EX4_P_TERRE, FIG.EX4_P_TITAN, FIG.EX4_RAPPORT, FIG.EX4_G_CALC, FIG.EX4_F_ST), "Ex4 : calculs de figures.py ≠ calculs refaits")
ok("Le 14 janvier 2005, après plus de sept ans de voyage accrochée à la sonde Cassini, la sonde européenne Huygens s’est posée sur Titan, le plus gros satellite de Saturne"
   in EN[4], "Ex4 : faits historiques (Huygens, 14 janvier 2005, lancement en octobre 1997 avec Cassini)")
ok("**Document 1 : la sonde, Titan et Saturne**" in EN[4] and "**Document 2 : données**" in EN[4], "Ex4 : documents type brevet")
ok(resultat(4, 1) == f"Oui : la masse de la sonde est la même sur Terre et sur Titan, ${fr(m4)}$ kg, car sa quantité de matière ne change pas.", "Ex4 Q1 : résultat")
ok(f"${fr(gT)}$ N/kg sur Terre, ${fr(gTi)}$ N/kg sur Titan" in question(4, 1), "Ex4 Q1 : les deux intensités de la pesanteur")
ok(f"${fr(m4)} \\times \\dfrac{{{fr(gTi)}}}{{{fr(gT)}}} \\approx {fr(m4 * gTi / gT, 0)}$ kg sur Titan" in erreur(4, 1) and f"la masse reste de ${fr(m4)}$ kg" in erreur(4, 1),
   "Ex4 Q1 : erreur fréquente")
ok(f"P_{{\\text{{Terre}}}} &= m \\times g_{{\\text{{Terre}}}} \\\\\n&= {fr(m4)} \\times {fr(gT)} = {fr(PT)}\\ \\text{{N}} \\\\\n"
   f"P_{{\\text{{Titan}}}} &= m \\times g_{{\\text{{Titan}}}} \\\\\n&= {fr(m4)} \\times {fr(gTi)} = {fr(PTi)}\\ \\text{{N}}" in question(4, 2), "Ex4 Q2 : les deux poids")
ok(f"\\dfrac{{{fr(PT)}}}{{{fr(PTi)}}} \\approx {fr(rap4, 1)}" in question(4, 2) and f"On retrouve ${fr(gT)} \\div {fr(gTi)} \\approx {fr(gT / gTi, 1)}$" in question(4, 2),
   "Ex4 Q2 : rapport")
ok(f"À l’échelle de $1$ cm pour ${fr(ech4)}$ N : ${fr(PT)} \\div {fr(ech4)} \\approx {fr(PT / ech4, 1)}$ cm sur Terre, et ${fr(PTi)} \\div {fr(ech4)} \\approx {fr(PTi / ech4, 1)}$ cm sur Titan"
   in question(4, 2), "Ex4 Q2 : longueurs des flèches")
ok(resultat(4, 2) == f"Le poids de la sonde vaut environ ${fr(PT, -1)}$ N sur Terre et environ ${fr(PTi, 0)}$ N sur Titan : il est environ ${fr(rap4, 1)}$ fois plus petit sur Titan. "
   f"Il se représente par une flèche d’environ ${fr(PT / ech4, 1)}$ cm sur Terre et d’environ ${fr(PTi / ech4, 1)}$ cm sur Titan, partant de $G$.", "Ex4 Q2 : résultat")
ok(f"Diviser le petit poids par le grand : ${fr(PTi)} \\div {fr(PT)} \\approx {fr(PTi / PT, 2)}$, puis écrire que le poids est ${fr(PTi / PT, 2)}$ fois plus petit" in erreur(4, 2)
   and f"${fr(PT)} \\div {fr(PTi)} \\approx {fr(rap4, 1)}$" in erreur(4, 2), "Ex4 Q2 : erreur fréquente")
ok(f"R &= {fr(R4km)}\\ \\text{{km}} = {fr(R4)}\\ \\text{{m}} \\\\\n&= {sci(R4, 4)}\\ \\text{{m}} \\\\\nR^2 &= \\left({sci(R4, 4)}\\right)^2 \\\\\n&\\approx {sci(R4 ** 2, 4)}\\ \\text{{m}}^2"
   in question(4, 3) and sci_val(R4, 4) == R4, "Ex4 Q3 : rayon en mètres")
ok(f"F &\\approx {sci(G4, 3)} \\\\\n&\\quad \\times \\dfrac{{{sci(M4, 4)} \\times 1}}{{{sci(R4 ** 2, 4)}}} \\\\\n&\\approx {fr(gcalc, 2)}\\ \\text{{N}}" in question(4, 3)
   and arr(G4 * M4 / sci_val(R4 ** 2, 4), 2) == arr(gcalc, 2), "Ex4 Q3 : calcul de la force")
ok(f"\\dfrac{{F}}{{m}} \\approx \\dfrac{{{fr(gcalc, 2)}\\ \\text{{N}}}}{{1\\ \\text{{kg}}}} = {fr(gcalc, 2)}\\ \\text{{N/kg}}" in question(4, 3), "Ex4 Q3 : g = F / m")
ok(resultat(4, 3) == f"Titan attire un objet de $1$ kg posé à sa surface avec une force d’environ ${fr(gcalc, 2)}$ N : on retrouve $g_{{\\text{{Titan}}}} \\approx {fr(gTi)}$ N/kg, "
   "la valeur du document 1." and arr(gcalc, 2) == gTi, "Ex4 Q3 : résultat")
ok(f"avec ${fr(R4km)}^2 \\approx {sci(R4km ** 2, 4)}$ au dénominateur, on trouve $F \\approx {sci(G4 * M4 / R4km ** 2)}$ N, un million de fois trop" in erreur(4, 3)
   and (R4 / R4km) ** 2 == 10 ** 6 and f"$R = {sci(R4, 4)}$ m" in erreur(4, 3), "Ex4 Q3 : erreur fréquente")
ok(f"d &= {sci(d4km, 3)} \\times 10^{{3}}\\ \\text{{m}} \\\\\n&= {sci(d4, 3)}\\ \\text{{m}} \\\\\nd^2 &= \\left({sci(d4, 3)}\\right)^2 \\\\\n&\\approx {sci(d4 ** 2, 4)}\\ \\text{{m}}^2"
   in question(4, 4), "Ex4 Q4 : distance en mètres")
ok(f"M_S \\times M &= {sci(MS, 3)} \\\\\n&\\quad \\times {sci(M4, 4)} \\\\\n&\\approx {sci(MS * M4, 3)}\\ \\text{{kg}}^2" in question(4, 4), "Ex4 Q4 : produit des masses")
ok(f"F &\\approx {sci(G4, 3)} \\\\\n&\\quad \\times \\dfrac{{{sci(MS * M4, 3)}}}{{{sci(d4 ** 2, 4)}}} \\\\\n&\\approx {sci(Fst)}\\ \\text{{N}}" in question(4, 4)
   and sci(G4 * sci_val(MS * M4, 3) / sci_val(d4 ** 2, 4)) == sci(Fst), "Ex4 Q4 : calcul de la force")
ok(resultat(4, 4) == f"Saturne attire Titan avec une force d’environ ${sci(Fst)}$ N. Titan attire Saturne avec une force de même valeur, de même direction, "
   "la droite qui joint leurs centres, et de sens opposé.", "Ex4 Q4 : résultat")
ok(f"${sci(MS, 3)} \\div ({sci(M4, 4)}) \\approx {fr(MS / M4, -2)}$" in erreur(4, 4) and f"les deux forces valent environ ${sci(Fst)}$ N" in erreur(4, 4), "Ex4 Q4 : erreur fréquente")
# réalité : Terre, Titan, Saturne (NASA, fiches de données), sonde Huygens (ESA : 318 kg, posée le 14 janvier 2005), constante de gravitation
REEL = [(G4, F("6.674e-11")), (MT, F("5.972e24")), (RT, F("6.371e6")), (gT, F("9.81")), (M4, F("1.3452e23")), (R4km, F("2574.7")), (gTi, F("1.352")),
        (MS, F("5.6834e26")), (d4km, F("1.22187e6")), (m4, F("318"))]
for v_, reel in REEL:
    ok(abs(v_ - reel) / reel < F(5, 1000), f"donnée éloignée de la réalité : {float(v_)} au lieu de {float(reel)}")
ok(abs(gcalc - gTi) / gTi < F(5, 1000) and abs(Ft - P3) / P3 < F(5, 1000), "Ex3 et Ex4 : la loi de la gravitation redonne g sur Terre et sur Titan")


# grandeurs nommées : leur valeur dans chaque question, relue dans chaque relation qui les cite
def G_(v, u=None):
    if u is None:
        return Grandeur(F(v), F(v), None)
    fac, d = UNITES[u]
    return Grandeur(F(v) * fac, F(v), d)


VALEURS = {
    (1, 1): {},
    (1, 2): {"m": G_(m1, "kg"), "g": G_(g, "Nparkg"), "P": G_(P1, "N")},
    (1, 3): {"P": G_(P1, "N"), "ell": G_(L1, "cm")},
    (1, 4): {"P": G_(P2, "N"), "g": G_(g, "Nparkg"), "m": G_(m2, "kg")},
    (2, 1): {},
    (2, 2): {},
    (2, 3): {"m": G_(mp[2] if mp else 0, "kg"), "P": G_(pp[2] if pp else 0, "N")},
    (2, 4): {"m": G_(mG, "kg"), "g": G_(g, "Nparkg"), "P": G_(PG, "N")},
    (3, 1): {"d": G_(d3cm, "cm"), "F": G_(F3, "N")},
    (3, 2): {"m": G_(m3, "kg"), "g": G_(g3, "Nparkg"), "P": G_(P3, "N"), "F": G_(F3, "N")},
    (3, 3): {"MT": G_(MT, "kg"), "m": G_(m3, "kg"), "RT": G_(RT, "m")},
    (3, 4): {"F": G_(F3, "N"), "F'": G_(F3b, "N")},
    (4, 1): {},
    (4, 2): {"m": G_(m4, "kg"), "gTerre": G_(gT, "Nparkg"), "gTitan": G_(gTi, "Nparkg"), "PTerre": G_(PT, "N"), "PTitan": G_(PTi, "N")},
    (4, 3): {"R": G_(R4, "m"), "m": G_(1, "kg")},
    (4, 4): {"d": G_(d4, "m"), "MS": G_(MS, "kg"), "M": G_(M4, "kg"), "F": G_(Fst, "N")},
}
ok(sorted(VALEURS) == [(k, q) for k in sorted(CO) for q in range(1, QUESTIONS[k] + 1)], "grandeurs nommées : une entrée par question")
for (k, q), val_ in VALEURS.items():
    for ligne in une_ligne(question(k, q)).splitlines():
        relations(ligne, f"Ex{k} Q{q} (grandeurs nommées)", val_)
    mots = {t[1] for t in jetons(une_ligne(question(k, q))) if t[0] == "autre"}
    for nom_ in val_:
        ok(nom_ in mots, f"Ex{k} Q{q} : la grandeur {nom_} n’est pas écrite")
ok(stats["nommees"] >= 38, f"grandeurs nommées : {stats['nommees']} relations relues")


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


CONVERSIONS = [(1, "kg"), (1, None), (1, "N"), (1, "cm")]
NOMBRES = {
    1: deux((m1, "kg"), (g, "Nparkg"), (g, "N"), (ech1, "N"), (P2, "N"), (P1, "N"), (P1a, "N"), (L1, "cm"), (m2, "kg"), (P1a - 100, "N"), (arr(m1 / g, 0), "N"),
            (arr(m1 / ech1, 1), "cm"), (P2 * g, "kg"))
       + [(int(P2 * g / 1000), None)],
    2: deux(*[(m_, "kg") for m_ in mp], *[(p_, "N") for p_ in pp], (maxD, "N"), (mG, "kg"), (gC, "Nparkg"), (PG, "N"), (arr(PG, 1), "N"),
            (mp[1] * g if mp else 0, "N"), (arr(mp[2] / pp[2], 2) if pp else 0, None), (F("1.2"), "kg"), (12, "N"), (F("0.1"), "kg"), (0, "kg"), (0, "N"))
       + [(q_, "Nparkg") for q_ in quot] + [(arr(q_, 1), None) for q_ in quot] + [(arr(q_, 1), "Nparkg") for q_ in quot] + [(q_, None) for q_ in quot],
    3: deux((m3, "kg"), (d3cm, "cm"), (d3, "m"), (Gc, "unitG"), (g3, "Nparkg"), (MT, "kg"), (RT, "m"), (d3cm2, "cm"), (F3, "N"), (F3r, "N"), (sci_val(F3), "N"),
            (P3, "N"), (sci_val(rap3), None), (sci_val(F3r / P3), None), (MT * m3, "kgcarre"), (sci_val(RT ** 2, 4), "mcarre"), (arr(Ft, 2), "N"),
            (sci_val(Gc * MT * m3 / RT), "N"), (sci_val(F3b), "N"), (sci_val(F3r / 2), "N"), (sci_val(F3 / 10000), "N"), (m3 * m3, None), (d3 * d3, None),
            (m3 * m3 / d3 ** 2, None), (Gc, None), (10000, None), (2, None), (4, None), (10, "cm"))
       + [(100, None)],
    4: deux((m4, "kg"), (M4, "kg"), (R4km, "km"), (gTi, "Nparkg"), (MS, "kg"), (d4km, "km"), (gT, "Nparkg"), (G4, "unitG"), (ech4, "N"), (PT, "N"), (PTi, "N"),
            (arr(rap4, 1), None), (arr(gT / gTi, 1), None), (arr(PT / ech4, 1), "cm"), (arr(PTi / ech4, 1), "cm"), (arr(PT, -1), "N"), (arr(PTi, 0), "N"),
            (arr(m4 * gTi / gT, 0), "kg"), (arr(PTi / PT, 2), None), (R4, "m"), (sci_val(R4 ** 2, 4), "mcarre"), (arr(gcalc, 2), "N"), (arr(gcalc, 2), "Nparkg"),
            (sci_val(R4km ** 2, 4), None), (sci_val(G4 * M4 / R4km ** 2), "N"), (d4, "m"), (sci_val(d4 ** 2, 4), "mcarre"), (sci_val(MS * M4, 3), "kgcarre"),
            (sci_val(Fst), "N"), (arr(MS / M4, -2), None), (1000, "m"), (1, "km"), (1, "kg"), (2005, None), (14, None))
       + [(R4km, None), (1000, None)],
}


def inventaire(zone, liste, ou):
    si_ok, nus_ok = permis(liste + CONVERSIONS)
    zone = re.sub(r"^\*[^*\n]+\*$", " ", zone, flags=re.M)                        # ligne de thème (relue plus loin)
    zone = re.sub(r"^(?:\d+\. |#### Question \d+ :)", " ", zone, flags=re.M)     # numéros des questions (relus plus loin)
    zone = re.sub(r"\[IMAGE_\d+\]|\{Collège\}|\*\*Document \d", " ", zone)
    zone = re.sub(r"question \d|document \d", " ", zone)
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


for k in sorted(EN):
    lus_ = inventaire(EN[k] + CO[k], NOMBRES[k], f"Ex{k}")
    ok(lus_ >= 40, f"Ex{k} : {lus_} nombres relus")
rappel_ = boites(CORPS, "rappel")
ok(len(rappel_) == 1 and inventaire(rappel_[0], [(g, "Nparkg"), (Gc, "unitG")], "rappel du cours") >= 2, "rappel du cours : nombres relus")
ok("questions 2" not in CORPS and "question 1" in EN[3] and "document 1" in EN[4] and "document 1" in resultat(4, 3), "renvois aux questions et aux documents")
# grandeurs écrites dans les corrigés : seulement celles dont la dimension est connue
for k in sorted(CO):
    for g_ in re.findall(r"(?<![\\\w{])([A-Za-z](?:_\{?\\?\w+(?:\{\w+\})?\}?)?'?)(?:\^2)?\s*&?=", CO[k]):
        ok(norm(g_).strip() in SYMB_DIM, f"Ex{k} : grandeur inconnue {g_}")
# classes citées : la 3e seulement
for champ in ("titre", "titreSeo", "titreCourt", "description", "chapo", "resume", "theme"):
    classes = re.findall(r"\b(\d)e\b", INFO[champ])
    ok(not classes or set(classes) == {"3"}, f"{champ} : classes citées {classes}")
ok(all(c_ == "3" for c_ in re.findall(r"(?<![\w/-])(\d)e\b", re.sub(r"\]\([^)]*\)", "", CORPS))), "classes citées dans la page")
ok("rassemblent celles de toute l’année de 3e" in CORPS, "formules du brevet : l’année de 3e")
ok("Les [formules de physique-chimie du brevet](/ressources-gratuites/physique-chimie/formules-physique-chimie-brevet/) rassemblent celles de toute l’année de 3e, "
   "la table des [puissances de 10 et préfixes](/ressources-gratuites/tables/puissances-de-10-prefixes/) aide à calculer en écriture scientifique, et la fiche "
   "[produit en croix et proportionnalité](/ressources-gratuites/formulaires/produit-en-croix-proportionnalite/) rappelle comment reconnaître une situation de "
   "proportionnalité." in CORPS, "paragraphe des liens : texte des liens")
# loi de la gravitation : la distance (d, R, R_T) toujours au carré, partout dans la page
puissances_d = re.findall(r"(?:\bd'?|\bR|R_T)\^\{?(\d+)", CORPS)
ok(len(puissances_d) >= 10 and set(puissances_d) == {"2"}, f"distance au carré dans la loi de la gravitation : {puissances_d}")
# renvois aux documents de l'exercice 4 : chaque grandeur citée est bien dans le document annoncé
doc1_, doc2_ = EN[4].split("**Document 1", 1)[-1].split("**Document 2", 1)
renvois = re.findall(r"(g_\{\\text\{Titan\}\})[^\n]{0,60}?document (\d)", CORPS)
ok(len(renvois) == 3 == len(re.findall(r"\bdocument \d", CORPS)) and all(("g_{\\text{Titan}} = " in (doc1_ if n_ == "1" else doc2_)) for _, n_ in renvois),
   f"renvois aux documents de l’exercice 4 : {renvois}")
ok("deux milliards" in resultat(3, 2) and F("1.5e9") <= rap3 < F("2.5e9") and "un million de fois trop" in erreur(4, 3) and "10\\,000$ fois trop petite" in erreur(3, 1),
   "ordres de grandeur écrits en lettres")


# ---------------------------------------------------------------- 3. Schémas
NBX = r"(-?\d+(?:\.\d+)?)"
OPT = r"(?:[^\[\]]|\[[^\]]*\])*"       # options, avec les crochets des flèches (Stealth[...])


def cercles(c_):
    return [(o, float(x), float(y), float(r)) for o, x, y, r in re.findall(rf"\\(?:draw|fill)\[({OPT})\] \({NBX},{NBX}\) circle \({NBX}\);", c_)]


def ellipses(c_):
    return [(o, float(x), float(y), float(a), float(b)) for o, x, y, a, b in re.findall(rf"\\draw\[({OPT})\] \({NBX},{NBX}\) ellipse \({NBX} and {NBX}\);", c_)]


def rectangles(c_):
    return [(o, float(a), float(b), float(c), float(d)) for o, a, b, c, d in re.findall(rf"\\(?:draw|fill)\[({OPT})\] \({NBX},{NBX}\) rectangle \({NBX},{NBX}\);", c_)]


def segments(c_):
    return [(o, float(a), float(b), float(c), float(d)) for o, a, b, c, d in re.findall(rf"\\draw\[({OPT})\] \({NBX},{NBX}\) -- \({NBX},{NBX}\);", c_)]


def forces(c_):
    """Flèches des forces : (couleur, x1, y1, x2, y2), du point d'application à l'extrémité."""
    return [(s[0].split(",")[0], s[1], s[2], s[3], s[4]) for s in segments(c_) if "line width=1.8pt" in s[0] and "Stealth[length=3mm" in s[0]]


def noeuds(c_):
    return [(o, float(x), float(y), t) for o, x, y, t in re.findall(rf"\\node\[([^\]]*)\] at \({NBX},{NBX}\) \{{(.*)\}};$", c_, re.M)]


def noeud(c_, texte, rang=0):
    res = [n_ for n_ in noeuds(c_) if n_[3] == texte]
    ok(len(res) > rang, f"texte « {texte} » : {len(res)} fois")
    return res[rang] if len(res) > rang else ("", 0.0, 0.0, "")


def points(c_):
    return [(o, float(x), float(y)) for o, x, y in re.findall(rf"\\fill\[({OPT})\] \({NBX},{NBX}\) circle \(0\.055\);", c_)]


def proche(a, b, tol=0.003):
    return abs(float(a) - float(b)) <= tol


TEXTES = {
    'citrouille-geante-sur-la-balance': ['$612$ kg', 'balance du concours', 'plateau de la balance'],
    'masse-et-poids-deux-grandeurs': ['la masse $m$', 'quantité de matière', 'unité : le kilogramme', 'se mesure à la balance', 'même valeur partout', 'le poids $P$',
                                      'force due à la Terre', 'unité : le newton', 'dynamomètre', 'dépend du lieu', 'la balance affiche $612$ kg : c’est une masse'],
    'poids-de-la-citrouille-6-000-n': ['$m = 612$ kg', '$\\times\\, g = 9{,}8$ N/kg', '$P \\approx 6\\,000$ N', '$P = 612 \\times 9{,}8 = 5\\,997{,}6$ N'],
    'poids-represente-depuis-le-centre-de-gravite': ['G', '$\\vec{P}$', 'point d’application : $G$', 'direction : verticale', 'sens : vers le bas', 'valeur : $6\\,000$ N',
                                                     'longueur : $6\\,000 \\div 2\\,000 = 3$ cm', '$1$ cm pour $2\\,000$ N'],
    'masse-de-la-deuxieme-citrouille-400-kg': ['$P = 3\\,920$ N', '$\\div\\, g = 9{,}8$ N/kg', '$m = 400$ kg', '1\\textsuperscript{re}', '$612$ kg', '2\\textsuperscript{e}',
                                               '$400$ kg', 'masses des deux citrouilles', '$m = \\dfrac{P}{g} = \\dfrac{3\\,920}{9{,}8} = 400$ kg', '$400$ kg $< 612$ kg'],
    'pot-de-confiture-au-dynamometre-et-sur-la-balance': ['$0$', '$2$', '$4$', '$6$', '$8$', '$10$', 'N', '$4{,}9$ N', 'pot C au dynamomètre', '$0{,}50$ kg',
                                                          'pot C sur la balance'],
    'graphique-du-poids-en-fonction-de-la-masse': None,
    'quotients-p-sur-m-des-cinq-pots': ['$0$', '$2$', '$4$', '$6$', '$8$', '$10$', 'N/kg', 'A', '$10{,}0$', 'B', '$9{,}7$', 'C', '$9{,}8$', 'D', '$9{,}8$', 'E', '$9{,}8$', '$9{,}8$',
                                        'quotient $P \\div m$ de chaque pot', 'presque le même : environ $9{,}8$ N/kg'],
    'coefficient-de-proportionnalite-9-8-n-kg': None,
    'pot-de-1-10-kg-hors-de-la-graduation': None,
    'deux-boules-de-petanque-a-10-cm': ['A', 'B', '$10$ cm entre les centres', '$0{,}700$ kg', '$0{,}700$ kg'],
    'attraction-entre-les-deux-boules': ['$6{,}67 \\times 10^{-11} \\times 0{,}700 \\times 0{,}700$', '$\\div\\, d^2 = 0{,}10^2$', '$F \\approx 3{,}3 \\times 10^{-9}$ N',
                                         '$F = \\dfrac{G \\times m_A \\times m_B}{d^2}$', '$d = 10$ cm $= 0{,}10$ m', '$m_A = m_B = 0{,}700$ kg'],
    'poids-deux-milliards-de-fois-plus-grand': ['$10^{-10}$', '$10^{-8}$', '$10^{-6}$', '$10^{-4}$', '$10^{-2}$', '$10^{0}$', '$10^{2}$', 'N', '$F \\approx 3{,}3 \\times 10^{-9}$ N',
                                                '$P = 6{,}86$ N', '$\\times\\ 2{,}1 \\times 10^{9}$', 'une graduation : une puissance de $10$', 'le poids est environ deux milliards',
                                                'de fois plus grand que l’attraction'],
    'la-terre-attire-la-boule': ['O', '$\\vec{F}$', '$R_T$', 'Terre', '$d = R_T = 6{,}37 \\times 10^{6}$ m', '$F \\approx 6{,}87$ N', '$P = 6{,}86$ N', '$F$ et $P$ : presque égales',
                                 'tailles non respectées'],
    'distance-doublee-force-divisee-par-4': ['A', 'B', '$d = 10$ cm : $F \\approx 3{,}3 \\times 10^{-9}$ N', 'A', 'B', '$d = 20$ cm : $F \\div 4 \\approx 8{,}2 \\times 10^{-10}$ N',
                                            '$\\vec{F}_{B/A}$', '$\\vec{F}_{A/B}$', 'flèches à la même échelle', 'distance $\\times\\ 2$ : force $\\div\\ 4$'],
    'saturne-titan-et-la-sonde-huygens': ['Saturne', 'Titan', 'orbite de Titan', 'sonde Huygens', 'tailles et distances non respectées'],
    'meme-masse-sur-terre-et-sur-titan': ['sur Terre', 'sur Titan', '$m = 318$ kg', '$m = 318$ kg', 'même quantité de matière : même masse'],
    'poids-de-la-sonde-sur-terre-et-sur-titan': ['sur Terre', 'sur Titan', 'G', '$P \\approx 3\\,120$ N', 'G', '$P \\approx 429$ N', '$1$ cm pour $1\\,000$ N',
                                                 '$\\dfrac{9{,}8}{1{,}35} \\approx 7{,}3$', 'sur Titan, le poids est environ $7{,}3$ fois plus petit'],
    'intensite-de-la-pesanteur-sur-titan': ['O', '$R$', '$1$ kg', 'Titan', '$m = 1$ kg et $R = 2\\,575$ km', '$R = 2{,}575 \\times 10^{6}$ m', '$F = \\dfrac{G \\times M \\times m}{R^2}$',
                                            '$F \\approx 1{,}35$ N sur $1$ kg', '$g_{\\text{Titan}} \\approx 1{,}35$ N/kg'],
    'interaction-entre-saturne-et-titan': ['$\\vec{F}_{\\text{Saturne/Titan}}$', '$\\vec{F}_{\\text{Titan/Saturne}}$', 'Saturne', 'Titan', 'même valeur : $F \\approx 3{,}4 \\times 10^{21}$ N',
                                           'même direction, sens opposés', 'sans échelle'],
    'carte-exercices-poids-et-masse': ['Poids et masse', 'Exercices corrigés · 3e', 'La citrouille géante', 'Les pots de confiture', 'Les boules de pétanque',
                                       'Type brevet : la sonde Huygens sur Titan'],
}
AXES = ['$0{,}0$', '$0{,}2$', '$0{,}4$', '$0{,}6$', '$0{,}8$', '$1{,}0$', '$1{,}2$', '$0$', '$2$', '$4$', '$6$', '$8$', '$10$', '$12$', '$m$ (kg)', '$P$ (N)']
TEXTES['graphique-du-poids-en-fonction-de-la-masse'] = AXES + ['$\\times$ : les cinq pots A à E', 'les points sont alignés sur une droite']
TEXTES['coefficient-de-proportionnalite-9-8-n-kg'] = AXES + ['$0{,}50$ kg', '$4{,}9$ N', '$g = \\dfrac{4{,}9}{0{,}50} = 9{,}8$ N/kg']
TEXTES['pot-de-1-10-kg-hors-de-la-graduation'] = AXES + ['en rouge : la limite du dynamomètre, $10$ N', '$P = 1{,}10 \\times 9{,}8 \\approx 10{,}8$ N',
                                                          '$10{,}8$ N $> 10$ N : hors de la graduation']
ok(list(TEXTES) == noms_fig, "figures : liste ou ordre ≠ TEXTES")
for nom, attendus in TEXTES.items():
    ok(textes(code.get(nom, "")) == attendus, f"{nom} : textes du schéma ≠ attendus ({textes(code.get(nom, ''))[:4]}…)")
# les textes reprennent les valeurs recalculées de la page
ok(f"$P = {fr(m1)} \\times {fr(g)} = {fr(P1)}$ N" in TEXTES["poids-de-la-citrouille-6-000-n"] and f"$P \\approx {fr(P1a)}$ N" in TEXTES["poids-de-la-citrouille-6-000-n"]
   and f"longueur : ${fr(P1a)} \\div {fr(ech1)} = {fr(L1)}$ cm" in TEXTES["poids-represente-depuis-le-centre-de-gravite"]
   and f"$m = {fr(m2)}$ kg" in TEXTES["masse-de-la-deuxieme-citrouille-400-kg"]
   and [f"${fr(q_, 1)}$" for q_ in quot] == TEXTES["quotients-p-sur-m-des-cinq-pots"][8:17:2]
   and f"$F \\approx {sci(F3)}$ N" in TEXTES["attraction-entre-les-deux-boules"] and f"$\\times\\ {sci(rap3)}$" in TEXTES["poids-deux-milliards-de-fois-plus-grand"]
   and f"$F \\approx {fr(Ft, 2)}$ N" in TEXTES["la-terre-attire-la-boule"] and f"$F \\div 4 \\approx {sci(F3b)}$ N" in TEXTES["distance-doublee-force-divisee-par-4"][5]
   and f"$P \\approx {fr(PT, -1)}$ N" in TEXTES["poids-de-la-sonde-sur-terre-et-sur-titan"] and f"$P \\approx {fr(PTi, 0)}$ N" in TEXTES["poids-de-la-sonde-sur-terre-et-sur-titan"]
   and f"$g_{{\\text{{Titan}}}} \\approx {fr(gcalc, 2)}$ N/kg" in TEXTES["intensite-de-la-pesanteur-sur-titan"]
   and f"même valeur : $F \\approx {sci(Fst)}$ N" in TEXTES["interaction-entre-saturne-et-titan"], "textes attendus ≠ valeurs recalculées")
# les images des énoncés ne donnent pas les réponses
REPONSES = {
    "citrouille-geante-sur-la-balance": ["N", "newton", "6 000", "6\\,000", "5 997", "poids", "masse"],
    "pot-de-confiture-au-dynamometre-et-sur-la-balance": ["9,8", "9{,}8", "N/kg", "proportionnel", "10,78", "10,8", "droite"],
    "deux-boules-de-petanque-a-10-cm": ["10⁻⁹", "10^{-9}", "3,3", "3{,}3", "6,86", "6{,}86", "N"],
    "saturne-titan-et-la-sonde-huygens": ["N", "429", "3 116", "3\\,116", "1,35", "7,3", "10²¹", "kg"],
}
for nom, reps in REPONSES.items():
    tout = " ".join(textes(code.get(nom, ""))) + " " + next((f["alt"] for f in INFO["figures"] if f["nom"] == nom), "")
    for rep in reps:
        ok(not re.search(rf"(?<![\w]){re.escape(rep)}(?![\w])", tout), f"{nom} : l’énoncé donne une réponse ({rep})")


# --- poids : flèche depuis le centre de gravité, verticale, vers le bas, à l'échelle
def poids(c_, gx_, gy_, longueur, quoi):
    f_ = [f for f in forces(c_) if f[0] == "cPoids" and proche(f[1], gx_) and proche(f[2], gy_)]
    ok(len(f_) == 1, f"{quoi} : le poids part du centre de gravité")
    if f_:
        ok(proche(f_[0][3], gx_) and f_[0][4] < f_[0][2], f"{quoi} : le poids est vertical, vers le bas")
        ok(proche(f_[0][2] - f_[0][4], longueur, 0.002), f"{quoi} : longueur {f_[0][2] - f_[0][4]:.3f} cm au lieu de {float(longueur):.3f} cm")
    ok(any(proche(p_[1], gx_) and proche(p_[2], gy_) for p_ in points(c_)), f"{quoi} : point G marqué")


def echelle_1cm(c_, texte, quoi):
    seg = re.findall(rf"\\draw\[otInk, line width=1pt\] \({NBX},{NBX}\) -- \({NBX},{NBX}\) \({NBX},{NBX}\) -- \({NBX},{NBX}\) \({NBX},{NBX}\) -- \({NBX},{NBX}\);", c_)
    ok(len(seg) == 1 and proche(float(seg[0][2]) - float(seg[0][0]), 1) and proche(seg[0][1], seg[0][3]), f"{quoi} : segment d’échelle de 1 cm")
    if seg:
        n_ = noeud(c_, texte)
        ok(proche(n_[1], float(seg[0][2]) + 0.15) and proche(n_[2], seg[0][1]), f"{quoi} : texte de l’échelle à droite du segment")


# --- énoncé 1 : la citrouille posée sur le plateau
c1 = code.get("citrouille-geante-sur-la-balance", "")
cx1, cy1, rx1, ry1 = FIG.EX1_CITROUILLE
el1 = [e for e in ellipses(c1) if "fill=fCitrouille" in e[0]]
plat = [r for r in rectangles(c1) if "fill=otInk!12" in r[0]]
ok(len(el1) == 1 and proche(el1[0][1], cx1) and proche(el1[0][2], cy1) and proche(el1[0][3], rx1) and proche(el1[0][4], ry1), "énoncé 1 : la citrouille")
ok(len(plat) == 1 and proche(plat[0][4], cy1 - ry1) and plat[0][1] < cx1 - rx1 / 2 and cx1 + rx1 / 2 < plat[0][3], "énoncé 1 : la citrouille est posée sur le plateau")
cotes1 = [e for e in ellipses(c1) if e[0].startswith("cCitrouille!60!black")]
ok(len(cotes1) == 2 and all(proche(e[1], cx1) and proche(e[2], cy1) and proche(e[4], ry1) and e[3] < rx1 for e in cotes1), "énoncé 1 : côtes de la citrouille")
ecran = [r for r in rectangles(c1) if "fill=white" in r[0]]
n612 = noeud(c1, f"${fr(m1)}$ kg")
ok(len(ecran) == 1 and ecran[0][1] < n612[1] < ecran[0][3] and ecran[0][2] < n612[2] < ecran[0][4], "énoncé 1 : la masse est écrite sur l’écran de la balance")
# --- Ex1 Q2 et Q4 : calculs en chaîne


def verifie_chaine(c_, quoi, n_boites, textes_boites):
    """Encadrés centrés sur une même verticale, reliés par des flèches qui descendent du bas de l'un au haut du suivant, textes dans les encadrés."""
    bx_ = sorted([r for r in rectangles(c_) if "rounded corners=4pt" in r[0] and "line width=1pt" in r[0]], key=lambda r: -r[2])
    fl_ = [s for s in segments(c_) if "Stealth[length=2.2mm]" in s[0] and "line width=1.2pt" in s[0]]
    ok(len(bx_) == n_boites and len({round((r[1] + r[3]) / 2, 3) for r in bx_}) == 1, f"{quoi} : {n_boites} encadrés sur une colonne")
    ok(len(fl_) == n_boites - 1, f"{quoi} : une flèche entre deux encadrés qui se suivent")
    for haut_, bas_ in zip(bx_, bx_[1:]):
        x = (haut_[1] + haut_[3]) / 2
        ok(sum(1 for s in fl_ if proche(s[1], x) and proche(s[3], x) and proche(s[2], haut_[2] - 0.06) and proche(s[4], bas_[4] + 0.06)) == 1, f"{quoi} : flèche entre deux encadrés")
    for r, t_ in zip(bx_, textes_boites):
        n_ = noeud(c_, t_)
        ok(proche(n_[1], (r[1] + r[3]) / 2) and proche(n_[2], (r[2] + r[4]) / 2), f"{quoi} : « {t_} » dans son encadré")


verifie_chaine(code.get("poids-de-la-citrouille-6-000-n", ""), "Ex1 Q2", 2, (f"$m = {fr(m1)}$ kg", f"$P \\approx {fr(P1a)}$ N"))
verifie_chaine(code.get("masse-de-la-deuxieme-citrouille-400-kg", ""), "Ex1 Q4", 2, (f"$P = {fr(P2)}$ N", f"$m = {fr(m2)}$ kg"))
verifie_chaine(code.get("attraction-entre-les-deux-boules", ""), "Ex3 Q1", 2,
               (f"${sG} \\times {fr(m3, 3)} \\times {fr(m3, 3)}$", f"$F \\approx {sci(F3)}$ N"))
# --- Ex1 Q3 : le poids de la citrouille depuis G, à l'échelle de 1 cm pour 2 000 N
c4 = code.get("poids-represente-depuis-le-centre-de-gravite", "")
el4 = [e for e in ellipses(c4) if "fill=cCitrouille!40" in e[0]]
ok(len(el4) == 1, "Ex1 Q3 : la citrouille")
if el4:
    poids(c4, el4[0][1], el4[0][2], L1, "Ex1 Q3")
    nG = noeud(c4, "G")
    ok(nG[1] < el4[0][1] and nG[2] > el4[0][2] and "south east" in nG[0], "Ex1 Q3 : G écrit à côté du centre, hors de la flèche")
    nP = noeud(c4, "$\\vec{P}$")
    ok(nP[1] > el4[0][1] and el4[0][2] - float(L1) < nP[2] < el4[0][2] - el4[0][4], "Ex1 Q3 : le nom du poids à côté de la flèche, sous la citrouille")
echelle_1cm(c4, f"$1$ cm pour ${fr(ech1)}$ N", "Ex1 Q3")
# --- Ex1 Q4 : barres des masses, à la même échelle
c5 = code.get("masse-de-la-deuxieme-citrouille-400-kg", "")
barres5 = sorted([r for r in rectangles(c5) if "fill=cCitrouille" in r[0]], key=lambda r: -r[2])
ok(len(barres5) == 2 and proche(barres5[0][1], barres5[1][1]) and proche((barres5[1][3] - barres5[1][1]) / (barres5[0][3] - barres5[0][1]), float(m2 / m1), 0.001),
   "Ex1 Q4 : barres des masses proportionnelles (même origine)")
for r, v_ in zip(barres5, (m1, m2)):
    n_ = noeud(c5, f"${fr(v_)}$ kg")
    ok(proche(n_[1], r[3] + 0.08) and proche(n_[2], (r[2] + r[4]) / 2), f"Ex1 Q4 : masse {fr(v_)} kg écrite au bout de sa barre")
# --- énoncé 2 : le dynamomètre et la balance
c6 = code.get("pot-de-confiture-au-dynamometre-et-sur-la-balance", "")
k6 = float(FIG.EX2_DYNA_CM)
grad6 = sorted([s for s in segments(c6) if s[0] == "otInk, line width=0.5pt" and proche(s[2], s[4])], key=lambda s: -s[2])
ok(len(grad6) == int(maxD) + 1 and all(proche(a_[2] - b_[2], k6) for a_, b_ in zip(grad6, grad6[1:])), "énoncé 2 : graduations du dynamomètre tous les newtons")
for n in range(0, int(maxD) + 1, 2):
    ok(len(grad6) > n and proche(noeud(c6, f"${n}$")[2], grad6[n][2]), f"énoncé 2 : graduation {n} N")
ind6 = [s for s in segments(c6) if s[0] == "cPoids, line width=1.4pt"]
ok(len(ind6) == 1 and len(grad6) > 0 and proche(grad6[0][2] - ind6[0][2], float(pp[2]) * k6) and proche(ind6[0][2], ind6[0][4]), "énoncé 2 : l’index indique le poids du pot C")
ok(ind6 and proche(noeud(c6, f"${fr(pp[2], 1)}$ N")[2], ind6[0][2]) and proche(noeud(c6, f"${fr(mp[2], 2)}$ kg")[1], 6.0), "énoncé 2 : valeurs lues sur les appareils")
# --- graphique P = f(m)
for nom in ("graphique-du-poids-en-fonction-de-la-masse", "coefficient-de-proportionnalite-9-8-n-kg", "pot-de-1-10-kg-hors-de-la-graduation"):
    c_ = code.get(nom, "")
    croix = [tuple(float(v_) for v_ in s) for s in re.findall(rf"\\draw\[otNavy, line width=1\.1pt\] \({NBX},{NBX}\) -- \({NBX},{NBX}\) \({NBX},{NBX}\) -- \({NBX},{NBX}\);", c_)]
    ok(len(croix) == 5, f"{nom} : cinq croix")
    ok(all(proche((s[0] + s[2]) / 2, (s[4] + s[6]) / 2) and proche((s[1] + s[3]) / 2, (s[5] + s[7]) / 2)
           and proche(abs(s[2] - s[0]), abs(s[3] - s[1])) and proche(abs(s[6] - s[4]), abs(s[7] - s[5])) and abs(s[2] - s[0]) > 0.1
           and (s[3] - s[1]) * (s[7] - s[5]) < 0 for s in croix), f"{nom} : croix en X, deux diagonales de même centre")
    ok(sorted((round((s[0] + s[2]) / 2, 3), round((s[1] + s[3]) / 2, 3)) for s in croix) ==
       sorted((round(FIG.gx(m_), 3), round(FIG.gy(p_), 3)) for m_, p_ in zip(mp, pp)), f"{nom} : points des pots à leur place")
    dr = [s for s in segments(c_) if s[0] == "otGreenDark, line width=1.3pt"]
    ok(len(dr) == 1 and proche(dr[0][1], FIG.gx(0)) and proche(dr[0][2], FIG.gy(0)), f"{nom} : droite qui part de l’origine")
    if dr:
        pente = (dr[0][4] - dr[0][2]) / float(FIG.EX2_KY) / ((dr[0][3] - dr[0][1]) / float(FIG.EX2_KX))
        ok(abs(pente - float(gC)) < 0.01, f"{nom} : pente de la droite {pente:.3f} N/kg au lieu de {float(gC)}")
        ok(all(abs(float(p_) - pente * float(m_)) <= 0.051 for m_, p_ in zip(mp, pp)), f"{nom} : chaque point à moins de 0,05 N de la droite")
    ok(proche(noeud(c_, "$12$")[2], FIG.gy(12)) and proche(noeud(c_, "$1{,}2$")[1], FIG.gx(F("1.2"))), f"{nom} : graduations des axes")
c9 = code.get("coefficient-de-proportionnalite-9-8-n-kg", "")
or9 = [s for s in re.findall(rf"\\draw\[otOrange, line width=1.2pt\] \({NBX},{NBX}\) -- \({NBX},{NBX}\) -- \({NBX},{NBX}\);", c9)]
ok(len(or9) == 1 and proche(or9[0][2], FIG.gx(mp[2])) and proche(or9[0][5], FIG.gy(pp[2])) and proche(or9[0][0], FIG.gx(0)) and proche(or9[0][1], FIG.gy(0)),
   "Ex2 Q3 : triangle qui va de l’origine au point du pot C")
c10 = code.get("pot-de-1-10-kg-hors-de-la-graduation", "")
lim = [s for s in segments(c10) if s[0].startswith("cPoids, line width=1.2pt, dash")]
pt10 = [p_ for p_ in points(c10) if p_[0] == "otOrange"]
ok(len(lim) == 1 and proche(lim[0][2], FIG.gy(maxD)) and proche(lim[0][4], FIG.gy(maxD)), "Ex2 Q4 : la limite du dynamomètre à 10 N")
ok(len(pt10) == 1 and proche(pt10[0][1], FIG.gx(mG)) and proche(pt10[0][2], FIG.gy(PG)) and lim and pt10[0][2] > lim[0][2], "Ex2 Q4 : le gros pot au-dessus de la limite")
# --- Ex2 Q2 : barres des quotients
c8 = code.get("quotients-p-sur-m-des-cinq-pots", "")
b8 = sorted([r for r in rectangles(c8) if "fill=fPot" in r[0]], key=lambda r: r[1])
ok(len(b8) == 5 and all(proche(r[2], 0) and proche(r[4], 0.3 * float(q_), 0.002) for r, q_ in zip(b8, quot)), "Ex2 Q2 : hauteur des barres proportionnelle au quotient")
ref8 = [s for s in segments(c8) if s[0].startswith("otGreenDark, line width=1pt, dash")]
ok(len(ref8) == 1 and proche(ref8[0][2], 0.3 * float(gC)), "Ex2 Q2 : ligne de référence à 9,8 N/kg")
# --- énoncé 3 : les deux boules, à l'échelle, posées
c11 = code.get("deux-boules-de-petanque-a-10-cm", "")
k11 = float(FIG.EX3_DESSIN)
b11 = sorted([c for c in cercles(c11) if "fill=fBoule" in c[0]], key=lambda c: c[1])
ok(len(b11) == 2 and all(proche(c[3], k11 * float(FIG.EX3_DIAMETRE_CM) / 2) and proche(c[2] - c[3], 0.5) for c in b11), "énoncé 3 : boules à l’échelle, posées sur le terrain")
ok(len(b11) == 2 and proche(b11[1][1] - b11[0][1], k11 * float(d3cm)), "énoncé 3 : distance des centres à l’échelle")
cote11 = [tuple(float(v_) for v_ in s) for s in re.findall(rf"\\draw\[otMuted, line width=0\.7pt\] " + r" ".join([rf"\({NBX},{NBX}\) -- \({NBX},{NBX}\)"] * 3) + ";", c11)]
ok(len(cote11) == 1 and len(b11) == 2 and proche(cote11[0][4], b11[0][1]) and proche(cote11[0][6], b11[1][1]) and proche(cote11[0][0], b11[0][1])
   and proche(cote11[0][8], b11[1][1]) and proche(cote11[0][5], cote11[0][7]), "énoncé 3 : la cote va d’un centre à l’autre")
# --- Ex3 Q2 : l'échelle des puissances de dix
c13 = code.get("poids-deux-milliards-de-fois-plus-grand", "")
k13 = float(FIG.EX3_DECADE_CM)
p13 = {re.search(r"fill=?(\w+)|^(\w+)", c[0]).group(0): c for c in cercles(c13)}
fF, fP = [c for c in cercles(c13) if c[0] == "cForceA"], [c for c in cercles(c13) if c[0] == "cPoids"]
ok(len(fF) == 1 and len(fP) == 1, "Ex3 Q2 : deux repères sur l’échelle")
x10 = noeud(c13, "$10^{-10}$")[1]
if fF and fP:
    ok(proche(fF[0][1], x10 + k13 * (math.log10(float(F3)) + 10)) and proche(fP[0][1], x10 + k13 * (math.log10(float(P3)) + 10)), "Ex3 Q2 : F et P à leur place sur l’échelle")
    ok(proche((fP[0][1] - fF[0][1]) / k13, math.log10(float(rap3)), 0.002), "Ex3 Q2 : écart entre les repères = rapport P / F")
    axe13 = [s for s in segments(c13) if s[0] == "otInk, line width=0.9pt"]
    ok(len(axe13) == 1 and proche(axe13[0][2], axe13[0][4]) and proche(fF[0][2], axe13[0][2]) and proche(fP[0][2], axe13[0][2]), "Ex3 Q2 : F et P posés sur l’axe")
ok(proche(noeud(c13, "$10^{2}$")[1] - x10, 12 * k13), "Ex3 Q2 : graduations de 10⁻¹⁰ à 10² N")
# --- Ex3 Q3 : la Terre attire la boule
c14 = code.get("la-terre-attire-la-boule", "")
terre = [c for c in cercles(c14) if "fill=fTerre" in c[0]]
boule14 = [c for c in cercles(c14) if "fill=fBoule" in c[0]]
ok(len(terre) == 1 and len(boule14) == 1 and proche(boule14[0][2] - terre[0][2], terre[0][3] + boule14[0][3]) and proche(boule14[0][1], terre[0][1]),
   "Ex3 Q3 : boule posée à la surface de la Terre")
f14 = forces(c14)
ok(len(f14) == 1 and terre and boule14 and proche(f14[0][1], boule14[0][1]) and proche(f14[0][2], boule14[0][2]) and proche(f14[0][3], terre[0][1])
   and f14[0][4] < f14[0][2], "Ex3 Q3 : la force part du centre de la boule, vers le centre de la Terre")
# --- Ex3 Q4 : distance doublée, force divisée par 4
c15 = code.get("distance-doublee-force-divisee-par-4", "")
f15 = forces(c15)
lignes15 = sorted({round(f[2], 3) for f in f15}, reverse=True)
ok(len(f15) == 4 and len(lignes15) == 2, "Ex3 Q4 : deux forces à chaque distance")
longs = []
for y_ in lignes15:
    fa = [f for f in f15 if proche(f[2], y_) and f[0] == "cForceA"]
    fb = [f for f in f15 if proche(f[2], y_) and f[0] == "cForceB"]
    bl = sorted([c for c in cercles(c15) if proche(c[2], y_)], key=lambda c: c[1])
    ok(len(fa) == len(fb) == 1 and len(bl) == 2, f"Ex3 Q4 : F B/A et F A/B, deux boules (y = {y_})")
    if len(fa) == len(fb) == 1 and len(bl) == 2:
        ok(proche(fa[0][1], bl[0][1]) and fa[0][3] > fa[0][1] and proche(fb[0][1], bl[1][1]) and fb[0][3] < fb[0][1], "Ex3 Q4 : chaque force sur la boule qui la subit, vers l’autre boule")
        ok(proche(fa[0][3] - fa[0][1], fb[0][1] - fb[0][3]) and proche(fa[0][2], fa[0][4]) and proche(fb[0][2], fb[0][4]), "Ex3 Q4 : forces opposées de même longueur")
        ok(fa[0][3] < fb[0][3], "Ex3 Q4 : les flèches ne se croisent pas")
        longs.append((bl[1][1] - bl[0][1], fa[0][3] - fa[0][1]))
ok(len(longs) == 2 and proche(longs[1][0] / longs[0][0], float(d3cm2 / d3cm), 0.002) and proche(longs[0][1] / longs[1][1], float(F3 / F3b), 0.002),
   "Ex3 Q4 : distance × 2 et flèches 4 fois plus courtes")
ok(noeud(c15, "$\\vec{F}_{B/A}$")[1] < noeud(c15, "$\\vec{F}_{A/B}$")[1], "Ex3 Q4 : noms des forces au-dessus de leurs flèches")


# --- Saturne : anneau arrière, planète, anneau avant
def saturne_ok(c_, cx_, cy_, r_, quoi):
    i_pl = c_.find(f"\\draw[otInk!70, line width=0.8pt, fill=cSaturne] ({cx_:.3f},{cy_:.3f}) circle ({r_:.3f});")
    clips = [(m.start(), float(m.group(2)), float(m.group(4))) for m in re.finditer(rf"\\clip \({NBX},{NBX}\) rectangle \({NBX},{NBX}\);", c_)]
    ok(i_pl > 0 and len(clips) == 2, f"{quoi} : la planète et deux moitiés d’anneaux")
    if i_pl > 0 and len(clips) == 2:
        arr_, av_ = clips
        ok(arr_[0] < i_pl < av_[0], f"{quoi} : anneau arrière avant la planète, anneau avant après")
        ok(arr_[1] < cy_ < arr_[2] and arr_[1] > cy_ - 0.05 and av_[2] == cy_ and av_[1] < cy_, f"{quoi} : moitié haute derrière, moitié basse devant")
    ann = re.findall(rf"\\fill\[cAnneau, even odd rule\] \({NBX},{NBX}\) ellipse \({NBX} and {NBX}\) \({NBX},{NBX}\) ellipse \({NBX} and {NBX}\);", c_)
    ok(len(ann) == 2 and all(proche(a[2], 1.9 * r_) and proche(a[3], 0.48 * r_) and float(a[2]) > r_ and proche(a[0], cx_) and proche(a[1], cy_) for a in ann),
       f"{quoi} : anneaux plus larges que la planète, vus presque par la tranche")
    return ann


sx, sy = FIG.EX4_SATURNE
saturne_ok(code.get("saturne-titan-et-la-sonde-huygens", ""), sx, sy, 0.95, "énoncé 4")
saturne_ok(code.get("interaction-entre-saturne-et-titan", ""), 1.7, 1.7, 0.9, "Ex4 Q4")
c16 = code.get("saturne-titan-et-la-sonde-huygens", "")
a16, b16 = FIG.EX4_ORBITE
ok(proche(b16 / a16, 0.48 / 1.9, 0.0005), "énoncé 4 : orbite de Titan aplatie comme les anneaux (même plan)")
orb = re.findall(rf"\\draw\[otInk!50, line width=0.8pt, dash pattern=on 4pt off 2pt\] \({NBX},{NBX}\) arc \(-32:32:{NBX} and {NBX}\);", c16)
ok(len(orb) == 1 and proche(orb[0][2], a16) and proche(orb[0][3], b16) and proche(float(orb[0][0]), sx + a16 * math.cos(math.radians(-32)))
   and proche(float(orb[0][1]), sy + b16 * math.sin(math.radians(-32))), "énoncé 4 : arc d’orbite centré sur Saturne")
ti16 = [c for c in cercles(c16) if "fill=fTitan" in c[0]]
ok(len(ti16) == 1 and proche(ti16[0][1], sx + a16) and proche(ti16[0][2], sy), "énoncé 4 : Titan sur son orbite")
fl16 = [s for s in segments(c16) if "Stealth[length=2.2mm]" in s[0]]
ok(len(fl16) == 1 and ti16 and math.hypot(fl16[0][3] - ti16[0][1], fl16[0][4] - ti16[0][2]) < math.hypot(fl16[0][1] - ti16[0][1], fl16[0][2] - ti16[0][2])
   and fl16[0][4] < fl16[0][2], "énoncé 4 : la sonde descend vers Titan")
# --- Ex4 Q1 et Q2 : la sonde sur Terre et sur Titan
c17 = code.get("meme-masse-sur-terre-et-sur-titan", "")
sondes17 = re.findall(rf"\\draw\[otInk, line width=0.8pt, fill=fSonde\] \({NBX},{NBX}\) -- \({NBX},{NBX}\) -- ", c17)
ok(len(sondes17) == 2 and proche(sondes17[0][1], sondes17[1][1]) and proche(float(sondes17[0][2]) - float(sondes17[0][0]), float(sondes17[1][2]) - float(sondes17[1][0])),
   "Ex4 Q1 : la même sonde, de même taille, des deux côtés")
c18 = code.get("poids-de-la-sonde-sur-terre-et-sur-titan", "")
bases18 = re.findall(rf"\\draw\[otInk, line width=0.8pt, fill=fSonde\] \({NBX},{NBX}\) -- \({NBX},{NBX}\) -- ", c18)
sols18 = [s for s in segments(c18) if "line width=1.4pt" in s[0] and proche(s[2], s[4])]
ok(len(bases18) == 2 and len(sols18) == 2 and all(proche(float(b_[1]), s_[2] + 0.02) for b_, s_ in zip(bases18, sols18)), "Ex4 Q2 : sondes posées sur le sol")
for b_, p_, nom_ in zip(bases18, (PT, PTi), ("Terre", "Titan")):
    xs_ = (float(b_[0]) + float(b_[2])) / 2
    s_ = float(b_[2]) - float(b_[0])
    poids(c18, xs_, float(b_[1]) + 0.22 * s_, p_ / ech4, f"Ex4 Q2 ({nom_})")
echelle_1cm(c18, f"$1$ cm pour ${fr(ech4)}$ N", "Ex4 Q2")
# --- Ex4 Q3 : l'objet de 1 kg à la surface de Titan
c19 = code.get("intensite-de-la-pesanteur-sur-titan", "")
ti19 = [c for c in cercles(c19) if "fill=fTitan" in c[0]]
cube = [r for r in rectangles(c19) if "fill=fSonde" in r[0]]
f19 = forces(c19)
ok(len(ti19) == 1 and len(cube) == 1 and proche(cube[0][2], ti19[0][2] + ti19[0][3]) and proche((cube[0][1] + cube[0][3]) / 2, ti19[0][1]), "Ex4 Q3 : objet posé à la surface de Titan")
ok(len(f19) == 1 and cube and ti19 and proche(f19[0][1], ti19[0][1]) and proche(f19[0][2], (cube[0][2] + cube[0][4]) / 2) and proche(f19[0][3], ti19[0][1])
   and f19[0][4] < f19[0][2], "Ex4 Q3 : la force part du centre de l’objet, vers le centre de Titan")
# --- Ex4 Q4 : interaction Saturne – Titan
c20 = code.get("interaction-entre-saturne-et-titan", "")
ti20 = [c for c in cercles(c20) if "fill=fTitan" in c[0]]
f20 = {f[0]: f for f in forces(c20)}
ok(len(ti20) == 1 and set(f20) == {"cForceA", "cForceB"}, "Ex4 Q4 : deux forces, deux couleurs")
if len(ti20) == 1 and set(f20) == {"cForceA", "cForceB"}:
    fA, fB = f20["cForceA"], f20["cForceB"]
    ok(proche(fA[1], ti20[0][1]) and proche(fA[2], ti20[0][2]) and fA[3] < fA[1], "Ex4 Q4 : la force de Saturne sur Titan part de Titan, vers Saturne")
    ok(proche(fB[1], 1.7) and proche(fB[2], 1.7) and fB[3] > fB[1], "Ex4 Q4 : la force de Titan sur Saturne part du centre de Saturne, vers Titan")
    ok(proche(fA[1] - fA[3], fB[3] - fB[1]) and proche(fA[2], fA[4]) and proche(fB[2], fB[4]) and proche(fA[2], fB[2]), "Ex4 Q4 : même direction, même longueur, sens opposés")
    ok(fB[3] < fA[3], "Ex4 Q4 : les flèches ne se croisent pas")
    nA, nB = noeud(c20, "$\\vec{F}_{\\text{Saturne/Titan}}$"), noeud(c20, "$\\vec{F}_{\\text{Titan/Saturne}}$")
    ok(fA[3] <= nA[1] <= fA[1] and nA[2] > fA[2] and nB[2] < fB[2] and "cForceA" in nA[0] and "cForceB" in nB[0], "Ex4 Q4 : chaque nom près de sa flèche, de sa couleur")
# --- carte
cc_ = code.get("carte-exercices-poids-et-masse", "")
elc = [e for e in ellipses(cc_) if "fill=fCitrouille" in e[0]]
ok(len(elc) == 1, "carte : la citrouille")
if elc:
    fc = forces(cc_)
    ok(len(fc) == 1 and fc[0][0] == "cPoids" and proche(fc[0][1], elc[0][1]) and proche(fc[0][2], elc[0][2]) and proche(fc[0][3], elc[0][1]) and fc[0][4] < elc[0][2] - elc[0][4],
       "carte : le poids part du centre de la citrouille, vertical, vers le bas")
    ok(re.search(rf"\\fill\[otInk\] \({elc[0][1]:.1f},{elc[0][2]:.2f}\) circle \(0\.05\);", cc_) is not None, "carte : centre de gravité marqué")
# une couleur par force : les poids en cPoids, les forces d'interaction en cForceA et cForceB
for nom, c_ in code.items():
    for f in forces(c_):
        ok(f[0] in ("cPoids", "cForceA", "cForceB"), f"{nom} : couleur de force inconnue {f[0]}")

# --- descriptions des images (exactes)
ALTS_ATTENDUS = [
    "Une citrouille géante posée sur le plateau de la balance d’un concours, dont l’écran affiche 612 kg",
    "Deux encadrés côte à côte : la masse m, quantité de matière, en kilogrammes, mesurée à la balance, de même valeur partout ; le poids P, force due à la Terre, en newtons, "
    "mesuré au dynamomètre, qui dépend du lieu ; la balance affiche 612 kg : c’est une masse",
    "Calcul en chaîne : m = 612 kg, multiplié par g = 9,8 N/kg, donne P ≈ 6 000 N ; P = 612 × 9,8 = 5 997,6 N",
    "La citrouille, son centre de gravité G et la flèche du poids P, qui part de G, verticale, vers le bas ; valeur 6 000 N, longueur 6 000 ÷ 2 000 = 3 cm à l’échelle de 1 cm pour 2 000 N",
    "Calcul en chaîne : P = 3 920 N, divisé par g = 9,8 N/kg, donne m = 400 kg ; deux barres comparent les masses des citrouilles, 612 kg pour la première et 400 kg pour la deuxième, "
    "plus courte",
    "Le pot C suspendu à un dynamomètre gradué de 0 à 10 N, qui indique 4,9 N, et le même pot posé sur une balance de cuisine qui affiche 0,50 kg",
    "Graphique du poids P en newtons en fonction de la masse m en kilogrammes : les cinq points des pots A à E sont alignés sur une droite qui passe par l’origine",
    "Diagramme en barres des quotients P ÷ m des pots A à E : 10,0 ; 9,7 ; 9,8 ; 9,8 et 9,8 N/kg, presque égaux, autour de la ligne en pointillés à 9,8 N/kg",
    "Lecture sur la droite au point du pot C : 0,50 kg en abscisse et 4,9 N en ordonnée ; g = 4,9 ÷ 0,50 = 9,8 N/kg",
    "La droite prolongée jusqu’à 1,2 kg et, en pointillés rouges, la limite du dynamomètre à 10 N : le point du pot de 1,10 kg est au-dessus de cette limite ; P = 1,10 × 9,8 ≈ 10,8 N, "
    "plus que 10 N",
    "Deux boules de pétanque A et B de 0,700 kg chacune, posées sur le terrain, avec une cote de 10 cm entre leurs centres",
    "Calcul en chaîne : 6,67 × 10⁻¹¹ × 0,700 × 0,700, divisé par d² = 0,10², donne F ≈ 3,3 × 10⁻⁹ N ; avec F = G × mA × mB ÷ d², d = 10 cm = 0,10 m et mA = mB = 0,700 kg",
    "Échelle des puissances de 10 de 10⁻¹⁰ N à 10² N, une graduation par puissance de 10 : l’attraction F ≈ 3,3 × 10⁻⁹ N est tout à gauche, le poids P = 6,86 N tout à droite, "
    "et une flèche indique un facteur d’environ 2,1 × 10⁹ : le poids est environ deux milliards de fois plus grand",
    "La Terre, de centre O et de rayon RT, et une boule posée à sa surface : la force F exercée par la Terre part de la boule, dirigée vers le centre O ; d = RT = 6,37 × 10⁶ m, "
    "F ≈ 6,87 N et P = 6,86 N, presque égales ; tailles non respectées",
    "Les boules A et B à 10 cm puis à 20 cm l’une de l’autre, avec les forces F B/A et F A/B, opposées et de même longueur, dessinées à la même échelle : à 10 cm, F ≈ 3,3 × 10⁻⁹ N ; "
    "à 20 cm, les flèches sont 4 fois plus courtes, F ÷ 4 ≈ 8,2 × 10⁻¹⁰ N",
    "Saturne et ses anneaux, Titan sur son orbite, et la sonde Huygens qui descend vers Titan sous son parachute ; tailles et distances non respectées",
    "La sonde posée sur le sol de la Terre et sur celui de Titan, avec la même masse m = 318 kg des deux côtés : même quantité de matière, même masse",
    "La sonde posée sur Terre et sur Titan, avec la flèche de son poids depuis G, verticale vers le bas, à l’échelle de 1 cm pour 1 000 N : environ 3,1 cm pour P ≈ 3 120 N sur Terre, "
    "environ 0,4 cm pour P ≈ 429 N sur Titan ; 9,8 ÷ 1,35 ≈ 7,3",
    "Titan, de centre O et de rayon R, avec un objet de 1 kg posé à sa surface et la force qu’il subit, dirigée vers le centre O ; m = 1 kg, R = 2 575 km = 2,575 × 10⁶ m, "
    "F = G × M × m ÷ R², F ≈ 1,35 N sur 1 kg, donc g Titan ≈ 1,35 N/kg",
    "Saturne et Titan reliés par une ligne en pointillés, avec deux flèches de même longueur et de sens opposés : la force exercée par Saturne sur Titan, dirigée vers Saturne, "
    "et la force exercée par Titan sur Saturne, dirigée vers Titan ; même valeur F ≈ 3,4 × 10²¹ N, même direction ; sans échelle",
    "Aperçu : exercices corrigés sur le poids et la masse en 3e, avec une citrouille et la flèche de son poids, qui part de son centre de gravité",
]
ok([f["alt"] for f in INFO["figures"]] == ALTS_ATTENDUS, "descriptions des images ≠ attendues")
ok(f"{fr(PT / ech4, 1).replace('{,}', ',')} cm pour P ≈ {fr(PT, -1).replace(chr(92) + ',', ' ')} N" in ALTS_ATTENDUS[17]
   and f"F ≈ {fr(Ft, 2).replace('{,}', ',')} N et P = {fr(P3).replace('{,}', ',')} N" in ALTS_ATTENDUS[13], "descriptions : valeurs recalculées")
FAQ_ATTENDUE = [
    ["Quelle est la différence entre la masse et le poids ?", "La masse mesure la quantité de matière d’un objet : elle s’exprime en kilogrammes, se mesure avec une balance et "
     "ne dépend pas du lieu. Le poids est la force d’attraction exercée par l’astre sur lequel se trouve l’objet : il s’exprime en newtons, se mesure avec un dynamomètre et dépend "
     "du lieu. Un objet de 20 kg a un poids de 20 × 9,8 = 196 N sur Terre, et d’environ 20 × 1,6 = 32 N sur la Lune."],
    ["Comment calculer le poids à partir de la masse ?", "On utilise P = m × g, avec la masse m en kilogrammes, l’intensité de la pesanteur g en newtons par kilogramme et le poids P "
     "en newtons. Sur Terre, g = 9,8 N/kg : un objet de 2,5 kg a un poids de 2,5 × 9,8 = 24,5 N."],
    ["Comment calculer la masse à partir du poids ?", "On divise le poids par l’intensité de la pesanteur : m = P ÷ g. Un objet dont le poids vaut 147 N sur Terre a une masse de "
     "147 ÷ 9,8 = 15 kg. On divise, on ne multiplie pas : sur Terre, la masse en kilogrammes est toujours plus petite que le poids en newtons."],
    ["Comment représenter le poids d’un objet ?", "Par une flèche qui part du centre de gravité G de l’objet, verticale, dirigée vers le bas, et dont la longueur est proportionnelle "
     "à la valeur du poids. À l’échelle de 1 cm pour 10 N, un poids de 35 N se représente par une flèche de 35 ÷ 10 = 3,5 cm."],
    ["Que dit la loi de la gravitation universelle ?", "Deux objets de masses mA et mB, dont les centres sont séparés d’une distance d, s’attirent avec des forces de même valeur "
     "F = G × mA × mB ÷ d², où G = 6,67 × 10⁻¹¹ N·m²/kg² et d est en mètres. Les deux forces ont la même direction et des sens opposés. Si la distance double, la force est divisée "
     "par 2² = 4 ; si elle triple, par 3² = 9."],
    ["Pourquoi le poids est-il plus petit sur la Lune que sur Terre ?", "Parce que l’intensité de la pesanteur y est plus faible : environ 1,6 N/kg sur la Lune, contre 9,8 N/kg sur "
     "Terre. La masse d’un objet ne change pas, mais son poids est environ 9,8 ÷ 1,6 ≈ 6 fois plus petit sur la Lune."],
]
ok(INFO["faq"] == FAQ_ATTENDUE, "FAQ ≠ attendue")
for deja in ("20 kg", "196 N", "2,5 kg", "24,5", "147 N", "15 kg", "35 N", "3,5 cm", "1,6 N/kg", "Lune"):
    ok(deja not in CORPS, f"exemple de la FAQ repris dans les exercices : {deja}")


# ---------------------------------------------------------------- 4. Forme de la page
from PIL import Image  # noqa: E402

EXAMEN = "Type brevet"
ok(len(INFO["titreSeo"]) <= 65, f"titreSeo trop long ({len(INFO['titreSeo'])})")
ok(140 <= len(INFO["description"]) <= 160, f"description : {len(INFO['description'])} caractères")
ok(all(re.search(r"\b4 exercices\b", INFO[c_]) for c_ in ("description", "chapo", "resume")), "nombre d'exercices annoncé")
ok(INFO["niveaux"] == ["Collège"] and INFO["theme"] == "3e · Poids et masse" and INFO.get("section") == "3e" and "chapitresLies" not in INFO
   and "anciennesAdresses" not in INFO, "niveau, thème et classe")
ok(ICI.parent.name == "exercices-corriges-physique-chimie" and INFO["slug"] == SLUG == "poids-et-masse-3e" and INFO["titreCourt"] == "Poids et masse",
   "rubrique, adresse et titre court")
ok(INFO["titre"] == "Poids et masse : exercices corrigés (3e)" and "type bac" not in TEXTE.lower(), "titre ; pas de « bac » au collège")
ok(INFO["titreSeo"] == "Poids, masse et gravitation : exercices corrigés 3e", "titre pour les moteurs de recherche")
ok(INFO["ordre"] == 7 and INFO["vignette"] == "carte-exercices-poids-et-masse", "ordre et vignette")
ordres = {json.loads(p_.read_text(encoding="utf-8").split("\n---\n")[0].removeprefix("---\n")).get("ordre")
          for p_ in (FRONT / "contenu" / "exercices-corriges-physique-chimie").glob("*/formulaire.md") if p_.parent.name != SLUG}
ok(INFO["ordre"] not in ordres, f"ordre déjà pris par une autre page ({sorted(o for o in ordres if o is not None)})")
ok("Les exercices vont de la **différence entre masse et poids** à un **exercice type brevet**" in CORPS
   and "(kilogrammes, newtons, mètres)" in CORPS and "**écriture scientifique**" in CORPS, "conseils de l’introduction")
ok(INFO["typeRessource"] == ["Exercices corrigés", "Exercice"] and INFO["publie"] == INFO["modifie"] == "2026-12-11", "type de ressource, dates")
ok(len(re.findall(r"^## Exercice \d+ : .* \{Collège\}$", CORPS, re.M)) == 4, "4 exercices de niveau Collège")
niveaux = re.findall(r"^\| (\d) \| [^|]+ \| ([^|]+) \|$", CORPS, re.M)
ok([k for k, _ in niveaux] == list("1234"), "tableau des exercices")
for k, niv in niveaux:
    ok(re.search(rf"^## Exercice {k} :.*\n\n\*[^*\n]*· {re.escape(niv.strip())} ·", CORPS, re.M) is not None, f"Ex{k} : niveau du tableau ≠ niveau de l'exercice")
for k, th in re.findall(r"^\| (\d) \| ([^|]+) \| [^|]+ \|$", CORPS, re.M):
    titre_ = th.strip() if k != "4" else f"{EXAMEN} – {th.strip()}"
    ok(f"## Exercice {k} : {titre_} {{Collège}}" in CORPS, f"Ex{k} : thème du tableau ≠ titre")
ok([niv.strip() for _, niv in niveaux] == ["Facile", "Moyen", "Moyen", EXAMEN], f"niveaux : Facile, Moyen, Moyen, {EXAMEN}")
THEMES = ["*Masse et poids, $P = m \\times g$, représentation du poids · Facile · 15 minutes*",
          "*Poids proportionnel à la masse, graphique, intensité de la pesanteur · Moyen · 25 minutes*",
          "*Gravitation universelle, écriture scientifique, poids · Moyen · 25 minutes*",
          "*Masse et poids, intensité de la pesanteur, gravitation universelle · Type brevet · 30 minutes*"]
ok(re.findall(r"^\*[^*\n]+\*$", CORPS, re.M) == THEMES, "lignes de thème des exercices")
ok([t_.split("·")[0].strip("* ") != "" for t_ in THEMES] == [True] * 4 and TEXTES["carte-exercices-poids-et-masse"][2:] ==
   [th.strip() if k != "4" else f"Type brevet : {th.strip()[0].lower()}{th.strip()[1:]}" for k, th in re.findall(r"^\| (\d) \| ([^|]+) \| [^|]+ \|$", CORPS, re.M)], "carte : titres des exercices")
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
        ok(qq.index("[IMAGE_") < qq.index("::: resultat"), f"Ex{k} « {qq.splitlines()[0]} » : le schéma doit précéder le résultat")
ok(CORPS.count("[ABONNEMENT]") == 1 and CORPS.count("[OUTIL]") == 0 and "outil" not in INFO, "marqueurs : abonnement, pas d’outil")
ok(CORPS.index("## Exercice 2") < CORPS.index("[ABONNEMENT]") < CORPS.index("## Exercice 3"), "abonnement après l’exercice 2")
ok(CORPS.count("[CORRECTION]") == CORPS.count("[FIN_CORRECTION]") == 4
   and all(l_ in ("[CORRECTION]", "[FIN_CORRECTION]") for l_ in re.findall(r"^.*\[(?:FIN_)?CORRECTION\].*$", CORPS, re.M)), "4 corrections repliées, marqueurs seuls sur leur ligne")
ok("«" not in CORPS and "»" not in CORPS, "pas de guillemets dans les exercices")
ok(INFO["liees"] == ["physique-chimie/formules-physique-chimie-brevet", "tables/puissances-de-10-prefixes", "formulaires/produit-en-croix-proportionnalite",
                     "physique-chimie/unites-si-constantes-physiques", "exercices-corriges-physique-chimie/satellites-lois-de-kepler-terminale"], "pages liées")
for chemin in INFO["liees"]:
    ok((FRONT / "contenu" / chemin / "formulaire.md").exists(), f"page liée introuvable : {chemin}")
brevet = (FRONT / "contenu" / "physique-chimie" / "formules-physique-chimie-brevet" / "formulaire.md").read_text(encoding="utf-8")
retour = json.loads(brevet.split("\n---\n")[0].removeprefix("---\n"))
ok(f"exercices-corriges-physique-chimie/{SLUG}" in retour.get("liees", []), "lien retour absent : formules du brevet")
partie_vi = brevet.split("## VI. La gravitation universelle {Collège}", 1)[-1].split("## VII.", 1)[0]
ok(f"/ressources-gratuites/exercices-corriges-physique-chimie/{SLUG}/" in partie_vi, "lien dans le texte absent : partie VI des formules du brevet")
for lien in re.findall(r"\]\((/ressources-gratuites/[^)]*)\)", CORPS):
    ok(lien.endswith("/"), f"lien sans « / » final : {lien}")
    ok((FRONT / "contenu" / lien.removeprefix("/ressources-gratuites/").strip("/") / "formulaire.md").exists(), f"lien mort : {lien}")
ok(len(re.findall(r"\]\((/ressources-gratuites/[^)]*)\)", CORPS)) == 4, "quatre liens dans le texte")
ok("Au lycée, les [exercices corrigés sur les satellites et les lois de Kepler](/ressources-gratuites/exercices-corriges-physique-chimie/"
   "satellites-lois-de-kepler-terminale/) appliquent la gravitation universelle au mouvement des satellites." in CORPS, "lien vers la page des lois de Kepler")
# redirection des anciens chapitres « gravitation et poids » (3e) et « actions mécaniques, forces et poids » (4e) (retraits.mjs)
retraits = (FRONT / "scripts" / "ressources" / "retraits.mjs").read_text(encoding="utf-8")
bloc_r = re.search(rf"'{SLUG}': \[(.*?)\]", retraits, re.S)
CHAP = {"3e/gravitation-et-poids", "4e/actions-mecaniques-forces-et-poids"}
ok(bloc_r is not None and set(re.findall(r"'([^']+)'", bloc_r.group(1))) == CHAP, "retraits.mjs : les chapitres du poids ne sont pas redirigés vers la page")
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
ok(len(formules) > 250, f"formules lues : {len(formules)}")
for f_ in formules:
    ok(not re.search(r"(?<![\\A-Za-z])(imes|frac|dfrac|times|div|approx|text|mathrm|qquad|quad|vec|left|right)\b", f_), f"commande LaTeX sans antislash : {f_[:40]}")
    ok(f_.count("{") == f_.count("}") and f_.count("\\left") == f_.count("\\right"), f"accolades ou parenthèses déséquilibrées : {f_[:40]}")
    ok(f_.count("\\begin{aligned}") == f_.count("\\end{aligned}"), f"bloc aligné mal fermé : {f_[:40]}")
# unités : jamais un résultat sans unité dans un encadré « résultat » ; écriture scientifique avec une mantisse entre 1 et 10
UNITES_TXT = r"(?:kg|N|N/kg|m|cm|km|fois)"
for k in sorted(CO):
    for r_ in boites(CO[k], "resultat"):
        for m in re.finditer(r"\$([^$]*\d[^$]*)\$(?!\s*" + UNITES_TXT + r"(?![\w]))", r_):
            ok(False, f"Ex{k} : nombre sans unité dans un résultat ({m.group(1)})")
for m in re.finditer(r"(\d+(?:\{,\}\d+)?) \\times 10\^\{-?\d+\}", CORPS):
    ok(1 <= F(m.group(1).replace("{,}", ".")) < 10, f"écriture scientifique : mantisse {m.group(1)}")
# contextes : pas déjà dans les pages liées, les autres exercices de physique-chimie ni les chapitres du site
CHANTIER = FRONT / "cours" / "format_v1" / "chantier"
chapitres = []
for dossier, num in (("3e-pc", "525"), ("3e-pc", "524"), ("4e-pc", "541"), ("5e-pc", "557"), ("3e-pc", "522")):
    d_ = next(CHANTIER.joinpath(dossier).glob(f"{num}_*"), None)
    ok(d_ is not None, f"chapitre {num} introuvable")
    if d_:
        chapitres += [p_.read_text(encoding="utf-8") for p_ in d_.glob("*.txt")]
ok(len(chapitres) >= 15, "chapitres du site : cours, fiches et exercices lus")
autres = [(FRONT / "contenu" / chemin / "formulaire.md").read_text(encoding="utf-8") for chemin in INFO["liees"]]
autres += [p_.read_text(encoding="utf-8") for p_ in (FRONT / "contenu" / "exercices-corriges-physique-chimie").glob("*/formulaire.md") if p_.parent.name != SLUG]
autres += [(FRONT / "contenu" / "physique-chimie" / n_ / "formulaire.md").read_text(encoding="utf-8") for n_ in ("formules-de-mecanique", "formulaire-mecanique-prepa")]
for autre in autres + chapitres:
    autre = re.sub(r"[Tt]héorème de Huygens", " ", autre)      # théorème de Huygens (moment d’inertie) : autre sens
    for propre in ("citrouille", "confiture", "pétanque", "Huygens", "Titan", "Cassini", "Soline", "Ewen", "Lison", "foire", "612 kg", "3 920 N", "3\\,920",
                   "0,700 kg", "$0{,}700$ kg", "318 kg", "1,10 kg", "$1{,}10$ kg"):
        ok(not re.search(rf"(?<![\w]){re.escape(propre)}(?![\w])", autre), f"contexte déjà présent dans une page voisine : {propre}")
for mot in ("sac", "cartable", "Inès", "astronaute", "grue", "bombardier", "élastique", "lampe", "seau", "puits", "robot", "chaise", "pèse-personne", "luge", "caisse",
            "montgolfière", "fusée", "sous-marin", "parachutiste", "billard", "voilier", "drone", "satellite géostationnaire", "station spatiale", "ISS", "valise",
            "Mars", "Lune", "Jupiter", "masses marquées", "50 kg", "490 N", "Australie", "fil à plomb"):
    ok(not re.search(rf"(?<![\w-]){re.escape(mot)}(?![\w])", CORPS), f"contexte repris d’un chapitre du site ou d’une page liée : {mot}")

print(f"{controles} contrôles ({stats['egalites']} égalités, {stats['arrondis']} arrondis, {stats['comparaisons']} comparaisons, "
      f"{stats['unites']} avec unités des deux côtés, {stats['symboles']} unités de grandeurs nommées, {stats['nommees']} relations entre grandeurs nommées), "
      f"{len(erreurs)} erreur(s)")
for e_ in erreurs[:40]:
    print("  ✗", e_)
sys.exit(1 if erreurs else 0)
