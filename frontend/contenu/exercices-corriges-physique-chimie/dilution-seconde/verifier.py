# -*- coding: utf-8 -*-
"""Vérification de la page « Dilution : exercices corrigés (Seconde) ».

    python -X utf8 contenu/exercices-corriges-physique-chimie/dilution-seconde/verifier.py

1. Chaque relation entre grandeurs écrite dans la page, la FAQ, les textes des
   images et les schémas (« = », « ≈ », « < », « ≥ », « , soit ») est
   recalculée en fractions exactes, AVEC SES UNITÉS (kg, g, mg, L, mL, g/L,
   mg/L, volumes de la fontaine) ; « % » vaut « /100 ». Une égalité doit être
   exacte, un « ≈ » l'arrondi au dernier chiffre écrit, une comparaison vraie.
   Une grandeur nommée en tête de chaîne (C0 à C5, Cm, V0, V1, V, m, m0, m1, F)
   impose sa dimension ; dans chaque question, les grandeurs nommées reçoivent
   leur valeur et chaque relation qui les cite est recalculée (hors erreur
   fréquente, qui écrit exprès des valeurs fausses).
2. Les données sont les mêmes dans les énoncés, dans figures.py et dans la
   réalité (engrais liquide, verrerie du commerce, fluorescéine, soda, repère de
   l'OMS) ; chaque réponse est recalculée à partir des seules données lues dans
   l'énoncé ; chaque nombre écrit dans un exercice est une donnée, un résultat
   ou une conversion de cet exercice.
3. Les schémas sont fidèles : 300 cases pour l'arrosoir, bouchons doseurs
   gradués à l'échelle, mêmes points d'azote dans le bouchon et l'arrosoir,
   verrerie proportionnée et choix en vert, teinte de la solution fille 25 fois
   plus claire, 25 cases de 10,0 mL, protocole dans l'ordre, fioles et flèches
   des dilutions successives, échelles des puissances de 10, seuil de
   visibilité, barres à l'échelle, volumes de sirop et d'eau gazeuse ; textes et
   descriptions des images exacts ; les images des énoncés ne donnent pas les
   réponses.
4. Référencement et forme de la page (4 exercices, « Type bac » en dernier),
   redirection de l'ancien chapitre, liens retour, contextes absents des pages
   voisines et des chapitres du site.

Variables d'environnement (tests de mutation) : DL_TEXTE (autre texte), DL_FIGURES (autre dossier
de figures), DL_ARRET=1 (s'arrêter à la première faute).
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
TEXTE = Path(os.environ.get("DL_TEXTE", ICI / "formulaire.md")).read_text(encoding="utf-8")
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
        if os.environ.get("DL_ARRET"):          # tests de mutation : s'arrêter à la première faute
            print("ERREUR :", quoi)
            sys.exit(1)


sys.path.insert(0, str(Path(os.environ.get("DL_FIGURES", ICI / "figures"))))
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


MASSE, LONG, DUREE, ZERO = (1, 0, 0), (0, 1, 0), (0, 0, 1), (0, 0, 0)
VOLUME, CONC = (0, 3, 0), (1, -3, 0)


def dim(*parts):
    return tuple(sum(p[i] * e for p, e in parts) for i in range(3))


UNITES = {"kg": (F(1), MASSE), "g": (F(1, 1000), MASSE), "mg": (F(1, 10 ** 6), MASSE), "L": (F(1, 1000), VOLUME), "mL": (F(1, 10 ** 6), VOLUME),
          "gparL": (F(1), CONC), "mgparL": (F(1, 1000), CONC), "volume": (F(1), VOLUME), "volumes": (F(1), VOLUME)}   # volume : celui de la fontaine à soda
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
    s = s.replace("\\ell", " ell ")
    s = dfrac(s)
    s = re.sub(r"\\text\{\s*([^{}]*?)\s*\}", r" \1 ", s)
    s = s.replace("mg/L", " mgparL ").replace("g/L", " gparL ").replace("\\%", " /100 ").replace("%", " /100 ")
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


SYMB_DIM = {"Cm": CONC, "C0": CONC, "C1": CONC, "C2": CONC, "C3": CONC, "C4": CONC, "C5": CONC, "V": VOLUME, "V0": VOLUME, "V1": VOLUME,
            "m": MASSE, "m0": MASSE, "m1": MASSE, "F": ZERO}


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


def lire(k, motif, quoi, ou=None):
    m = re.search(motif, EN[k] if ou is None else ou)
    ok(m is not None, f"Ex{k} : donnée introuvable ({quoi})")
    if not m:
        return F(-1)
    return F(m.group(1).replace("\\,", "").replace("{,}", "."))


def fr(x, d=None):
    """Nombre écrit comme dans la page : 67\\,500\\,000 ; 0{,}98 ; avec d décimales si d est donné (d < 0 : arrondi aux dizaines…)."""
    x = F(x)
    q = Decimal(x.numerator) / Decimal(x.denominator)
    if d is None:
        ok(q * 10 ** 6 == int(q * 10 ** 6), f"nombre non décimal écrit sans arrondi : {float(x)}")
        s = format(q.normalize(), "f")
    else:
        s = format(q.quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP), "f") if d >= 0 else \
            format((q / 10 ** -d).quantize(Decimal(1), rounding=ROUND_HALF_UP) * 10 ** -d, "f")
    ent, _, frac = s.partition(".")
    g_ = []
    while len(ent) > 3 and ent.isdigit():
        g_.insert(0, ent[-3:])
        ent = ent[:-3]
    ent = "\\,".join([ent] + g_)
    return ent + ("{,}" + frac if frac else "")


def arr(x, d):
    """Valeur arrondie à d décimales (demi vers le haut) ; d < 0 : aux dizaines, centaines…"""
    return F(fr(x, d).replace("\\,", "").replace("{,}", "."))



def sans_erreur(txt):
    """Texte d'une question sans son encadré « Erreur fréquente » (qui écrit exprès des valeurs fausses)."""
    return re.sub(r"::: attention Erreur fréquente\n.*?\n:::", " ", txt, flags=re.S)


# rappel du cours : relations et conversions
RAPPEL = boites(CORPS, "rappel")
ok(len(RAPPEL) == 1, "un seul rappel du cours")
RAPPEL = RAPPEL[0] if RAPPEL else ""
ok("- **Concentration en masse** : $C_m = \\dfrac{m}{V}$, avec la masse $m$ de soluté en grammes et le volume $V$ de la solution en litres ; $C_m$ s’exprime "
   "en g/L. Dans l’autre sens, $m = C_m \\times V$." in RAPPEL
   and "La masse de soluté se conserve : $C_0 \\times V_0 = C_1 \\times V_1$, où $V_0$ est le volume prélevé de solution mère et $V_1$ le volume **final** de "
       "solution fille." in RAPPEL
   and "- **Facteur de dilution** : $F = \\dfrac{C_0}{C_1} = \\dfrac{V_1}{V_0}$. Il n’a pas d’unité et il est plus grand que $1$ : une solution diluée $F$ fois "
       "est $F$ fois moins concentrée." in RAPPEL
   and "- **Verrerie** : on prélève $V_0$ avec une pipette jaugée et on prépare la solution fille dans une fiole jaugée de volume $V_1$, complétée avec de l’eau "
       "distillée jusqu’au trait de jauge." in RAPPEL
   and "- **Conversions** : $1$ L $= 1\\,000$ mL et $1$ g $= 1\\,000$ mg, donc $1$ g/L $= 1\\,000$ mg/L." in RAPPEL, "rappel du cours : relations et conversions")

# Exercice 1 : l'engrais de l'arrosoir
C0_1 = lire(1, r"L’étiquette du flacon indique une concentration en masse d’azote \$C_0 = " + NB + r"\$ g/L\.", "concentration de l’engrais")
V0_1 = lire(1, r"La notice conseille de verser un bouchon doseur de \$" + NB + r"\$ mL d’engrais dans l’arrosoir", "bouchon doseur")
V1_1 = lire(1, r"puis de compléter avec de l’eau jusqu’à \$" + NB + r"\$ L\.", "volume de l’arrosoir")
Cs = lire(1, r"la notice conseille une eau d’arrosage à \$" + NB + r"\$ g/L d’azote\.", "eau d’arrosage des semis")
V1s = lire(1, r"Quel volume d’engrais faut-il verser dans l’arrosoir, toujours complété jusqu’à \$" + NB + r"\$ L \?", "arrosoir des semis")
ok((C0_1, V0_1, V1_1, Cs) == (FIG.EX1_C0, FIG.EX1_V0_ML, FIG.EX1_V1_L, FIG.EX1_C_SEMIS) and V1s == V1_1, "Ex1 : données ≠ figures.py")
V1m = V1_1 * 1000
F1 = V1m / V0_1
C1_1 = C0_1 / F1
C1m = C1_1 * 1000
V0L = V0_1 / 1000
m0 = C0_1 * V0L
m1 = C1_1 * V1_1
V0sL = Cs * V1_1 / C0_1
V0s = V0sL * 1000
Fs = C0_1 / Cs
ok((V1m, F1, C1_1, C1m, V0L, m0, m1, V0sL, V0s, Fs) == (FIG.EX1_V1_ML, FIG.EX1_F, FIG.EX1_C1, FIG.EX1_C1_MG, FIG.EX1_V0_L, FIG.EX1_M0, FIG.EX1_M1,
                                                       FIG.EX1_V0_SEMIS_L, FIG.EX1_V0_SEMIS, FIG.EX1_F_SEMIS)
   and (C0_1 * F1, C0_1 * V0_1, C0_1 * V1_1 / Cs) == (FIG.EX1_ERR_C, FIG.EX1_ERR_M, FIG.EX1_ERR_V), "Ex1 : calculs de figures.py ≠ calculs refaits")
ok(m0 == m1 and V1m / Fs == V0s and F1.denominator == Fs.denominator == 1 and V0s < V0_1 and Fs > F1, "Ex1 : masse conservée, facteurs entiers, moins d’engrais pour les semis")
# engrais liquide du commerce : quelques % d'azote (20 à 100 g/L) ; eau d'arrosage : 50 à 300 mg/L d'azote, moins pour les semis
ok(20 <= C0_1 <= 100 and 50 <= C1m <= 300 and 50 <= Cs * 1000 < C1m and 1 <= V1_1 <= 10 and 2 <= V0_1 <= 20, "Ex1 : engrais, arrosoir et eau d’arrosage vraisemblables")
ok("Bastien nourrit ses plantes vertes avec un engrais liquide." in EN[1] and "Pour les semis, plus fragiles," in EN[1], "Ex1 : situation")
ok(resultat(1, 1) == f"Le facteur de dilution vaut $F = {fr(F1)}$ : l’arrosoir contient l’équivalent de ${fr(F1)}$ bouchons doseurs.", "Ex1 Q1 : résultat")
ok(f"$V_0 = {fr(V0_1)}$ mL et $V_1 = {fr(V1_1, 1)}$ L $= {fr(V1m)}$ mL." in question(1, 1)
   and f"F = \\dfrac{{V_1}}{{V_0}} = \\dfrac{{{fr(V1m)}}}{{{fr(V0_1)}}} = {fr(F1)}" in question(1, 1), "Ex1 Q1 : volumes et calcul")
ok(f"Diviser sans convertir : $\\dfrac{{{fr(V1_1, 1)}}}{{{fr(V0_1)}}} = {fr(V1_1 / V0_1)}$, un facteur plus petit que $1$, impossible pour une dilution. Les deux "
   f"volumes doivent être dans la même unité : ${fr(V1_1, 1)}$ L $= {fr(V1m)}$ mL, et $\\dfrac{{{fr(V1m)}}}{{{fr(V0_1)}}} = {fr(F1)}$." in erreur(1, 1)
   and V1_1 / V0_1 < 1, "Ex1 Q1 : erreur fréquente")
ok(resultat(1, 2) == f"L’eau d’arrosage contient $C_1 = {fr(C1_1, 2)}$ g/L d’azote, soit ${fr(C1m)}$ mg/L : elle est ${fr(F1)}$ fois moins concentrée que l’engrais.",
   "Ex1 Q2 : résultat")
ok(f"C_1 = \\dfrac{{C_0}}{{F}} = \\dfrac{{{fr(C0_1)}}}{{{fr(F1)}}} = {fr(C1_1, 2)}\\ \\text{{g/L}}" in question(1, 2)
   and f"$C_1 = {fr(C1_1, 2)}$ g/L $= {fr(C1_1, 2)} \\times 1\\,000$ mg/L $= {fr(C1m)}$ mg/L." in question(1, 2), "Ex1 Q2 : calcul et conversion")
ok(f"Multiplier au lieu de diviser : ${fr(C0_1)} \\times {fr(F1)} = {fr(C0_1 * F1)}$ g/L, une eau d’arrosage plus concentrée que l’engrais lui-même, ce qui est "
   f"absurde. En ajoutant de l’eau, la concentration diminue : $\\dfrac{{{fr(C0_1)}}}{{{fr(F1)}}} = {fr(C1_1, 2)}$ g/L." in erreur(1, 2), "Ex1 Q2 : erreur fréquente")
ok(resultat(1, 3) == f"Le bouchon et l’arrosoir contiennent la même masse d’azote, ${fr(m0, 2)}$ g : la dilution ne change pas la masse de soluté, elle la répartit "
   f"dans un volume ${fr(F1)}$ fois plus grand.", "Ex1 Q3 : résultat")
ok(f"$V_0 = {fr(V0_1)}$ mL $= {fr(V0L, 3)}$ L, donc :" in question(1, 3)
   and f"m_0 = C_0 \\times V_0 = {fr(C0_1)} \\times {fr(V0L, 3)} = {fr(m0, 2)}\\ \\text{{g}}" in question(1, 3)
   and f"m_1 = C_1 \\times V_1 = {fr(C1_1, 2)} \\times {fr(V1_1, 1)} = {fr(m1, 2)}\\ \\text{{g}}" in question(1, 3), "Ex1 Q3 : calculs")
ok(f"Garder le volume en millilitres : ${fr(C0_1)} \\times {fr(V0_1)} = {fr(C0_1 * V0_1)}$ g d’azote dans un bouchon de ${fr(V0_1)}$ mL, alors que ${fr(V0_1)}$ mL "
   f"de liquide pèsent à peine quelques grammes. Avec des g/L, le volume s’écrit en litres : ${fr(V0_1)}$ mL $= {fr(V0L, 3)}$ L, et "
   f"${fr(C0_1)} \\times {fr(V0L, 3)} = {fr(m0, 2)}$ g." in erreur(1, 3) and C0_1 * V0_1 > 50 * V0_1, "Ex1 Q3 : erreur fréquente")
ok(resultat(1, 4) == f"Pour les semis, Bastien verse ${fr(V0s, 1)}$ mL d’engrais dans l’arrosoir et complète jusqu’à ${fr(V1_1, 1)}$ L : l’eau d’arrosage est alors "
   f"${fr(Fs)}$ fois moins concentrée que l’engrais.", "Ex1 Q4 : résultat")
ok(f"V_0 &= \\dfrac{{C_1 \\times V_1}}{{C_0}} \\\\\n&= \\dfrac{{{fr(Cs, 3)} \\times {fr(V1_1, 1)}}}{{{fr(C0_1)}}} = {fr(V0sL, 3)}\\ \\text{{L}}" in question(1, 4)
   and f"$V_0 = {fr(V0sL, 3)}$ L $= {fr(V0s, 1)}$ mL. Contrôle avec le facteur de dilution : $F = \\dfrac{{{fr(C0_1)}}}{{{fr(Cs, 3)}}} = {fr(Fs)}$ et "
       f"$\\dfrac{{{fr(V1m)}}}{{{fr(Fs)}}} = {fr(V0s, 1)}$, le même volume en mL." in question(1, 4), "Ex1 Q4 : calcul et contrôle")
ok(f"Inverser les deux concentrations : $V_0 = \\dfrac{{{fr(C0_1)} \\times {fr(V1_1, 1)}}}{{{fr(Cs, 3)}}} = {fr(C0_1 * V1_1 / Cs)}$ L, bien plus que l’arrosoir ne peut "
   f"contenir. La solution la plus concentrée, l’engrais, correspond au plus petit volume : $V_0 = \\dfrac{{{fr(Cs, 3)} \\times {fr(V1_1, 1)}}}{{{fr(C0_1)}}} = "
   f"{fr(V0sL, 3)}$ L." in erreur(1, 4) and C0_1 * V1_1 / Cs > V1_1, "Ex1 Q4 : erreur fréquente")

# Exercice 2 : le bleu de méthylène au laboratoire
C0_2 = lire(2, r"on dispose d’une solution mère \$S_0\$ de bleu de méthylène, de concentration en masse \$C_0 = " + NB + r"\$ mg/L\.", "solution mère")
V1_2 = lire(2, r"On veut préparer \$V_1 = " + NB + r"\$ mL d’une solution fille \$S_1\$", "volume de la solution fille")
C1_2 = lire(2, r"d’une solution fille \$S_1\$, de concentration \$C_1 = " + NB + r"\$ mg/L\.", "solution fille")
ok((C0_2, V1_2, C1_2) == (FIG.EX2_C0, FIG.EX2_V1, FIG.EX2_C1), "Ex2 : données ≠ figures.py")
PIP, FIO, EPR_ = sorted(FIG.EX2_PIPETTES), sorted(FIG.EX2_FIOLES), sorted(FIG.EX2_EPROUVETTES)
ok(f"Verrerie disponible : béchers, éprouvettes graduées de ${EPR_[0]}$ mL et de ${EPR_[-1]}$ mL, pipettes jaugées de ${fr(PIP[0], 1)}$ mL, ${fr(PIP[1], 1)}$ mL "
   f"et ${fr(PIP[-1], 1)}$ mL, fioles jaugées de ${fr(FIO[0], 1)}$ mL et de ${fr(FIO[-1], 1)}$ mL, propipette, eau distillée." in EN[2]
   and len(PIP) == 3 and len(FIO) == len(EPR_) == 2, "Ex2 : verrerie de l’énoncé ≠ figures.py")
ok(set(PIP) <= {1, 2, 5, 10, 20, 25, 50, 100} and set(FIO) <= {50, 100, 200, 250, 500, 1000} and set(EPR_) <= {10, 25, 50, 100, 250, 500, 1000},
   "Ex2 : volumes de la verrerie du commerce")
F2 = C0_2 / C1_2
V0_2 = V1_2 / F2
mp2 = C0_2 * V0_2 / 1000
mf2 = C1_2 * V1_2 / 1000
err2 = FIG.EX2_ERREUR_EPR
errC2 = C0_2 * V0_2 / (V1_2 + V0_2)
eau2 = V1_2 - V0_2
ok((F2, V0_2, mp2, mf2, errC2, eau2, err2 / V0_2 * 100, V1_2 * F2) == (FIG.EX2_F, FIG.EX2_V0, FIG.EX2_M, FIG.EX2_M1, FIG.EX2_ERR_C, FIG.EX2_EAU, FIG.EX2_ERR_PCT,
                                                                       FIG.EX2_ERR_V), "Ex2 : calculs de figures.py ≠ calculs refaits")
ok(mp2 == mf2 and F2.denominator == 1 and V0_2 in PIP and V1_2 in FIO and V0_2 / PIP[0] == 2 and EPR_[0] == V0_2 and V1_2 in EPR_,
   "Ex2 : une pipette et une fiole jaugées conviennent ; deux prélèvements à la petite pipette ; éprouvettes de mêmes volumes")
ok(10 <= C0_2 <= 100 and F(1) <= C1_2 <= 10, "Ex2 : solutions de bleu de méthylène vraisemblables (quelques mg/L)")
ETAPES = {"A": "compléter avec de l’eau distillée jusqu’au trait de jauge.",
          "B": "prélever le volume $V_0$ de solution mère avec la pipette jaugée et la propipette.",
          "C": "boucher la fiole et la retourner plusieurs fois.",
          "D": "verser un peu de solution mère dans un bécher propre.",
          "E": "remplir la fiole aux trois quarts avec de l’eau distillée, boucher et agiter.",
          "F": "verser le prélèvement dans la fiole jaugée."}
ok(re.findall(r"^- \*\*([A-F])\*\* : (.+)$", EN[2], re.M) == list(ETAPES.items()) and "**Étapes du protocole, dans le désordre**" in EN[2],
   "Ex2 : étapes du protocole, rangées par lettre")
ORDRE = ["D", "B", "F", "E", "A", "C"]
ok(ORDRE != sorted(ORDRE) and sorted(ORDRE) == sorted(ETAPES), "Ex2 : ordre du protocole, différent de l’ordre des lettres")
ok(resultat(2, 1) == f"Le facteur de dilution vaut $F = {fr(F2, 1)}$ : la solution fille est ${fr(F2)}$ fois moins concentrée que la solution mère.", "Ex2 Q1 : résultat")
ok(f"$C_0 = {fr(C0_2, 1)}$ mg/L et $C_1 = {fr(C1_2, 2)}$ mg/L" in question(2, 1)
   and f"F = \\dfrac{{C_0}}{{C_1}} = \\dfrac{{{fr(C0_2, 1)}}}{{{fr(C1_2, 2)}}} = {fr(F2, 1)}" in question(2, 1), "Ex2 Q1 : calcul")
ok(f"Diviser dans l’autre sens : $\\dfrac{{{fr(C1_2, 2)}}}{{{fr(C0_2, 1)}}} = {fr(C1_2 / C0_2)}$, un facteur plus petit que $1$. Un facteur de dilution est toujours "
   f"plus grand que $1$ : $\\dfrac{{{fr(C0_2, 1)}}}{{{fr(C1_2, 2)}}} = {fr(F2, 1)}$." in erreur(2, 1), "Ex2 Q1 : erreur fréquente")
ok(resultat(2, 2) == f"On prélève $V_0 = {fr(V0_2, 1)}$ mL de solution mère : la fiole de ${fr(V1_2, 1)}$ mL contient ${fr(F2)}$ fois ce volume.", "Ex2 Q2 : résultat")
ok(f"V_0 = \\dfrac{{V_1}}{{F}} = \\dfrac{{{fr(V1_2, 1)}}}{{{fr(F2, 1)}}} = {fr(V0_2, 1)}\\ \\text{{mL}}" in question(2, 2)
   and f"Dans le prélèvement : ${fr(C0_2, 1)} \\times {fr(V0_2 / 1000, 4)} = {fr(mp2, 3)}$ mg. Dans la fiole : ${fr(C1_2, 2)} \\times {fr(V1_2 / 1000, 4)} = "
       f"{fr(mf2, 3)}$ mg. La masse de colorant se conserve." in question(2, 2), "Ex2 Q2 : calcul et contrôle")
ok(f"Multiplier par le facteur de dilution : ${fr(V1_2, 1)} \\times {fr(F2, 1)} = {fr(V1_2 * F2)}$ mL, plus de six litres à prélever pour remplir une fiole de "
   f"${fr(V1_2, 1)}$ mL, ce qui est impossible. Le volume prélevé est plus petit que le volume final : $\\dfrac{{{fr(V1_2, 1)}}}{{{fr(F2, 1)}}} = {fr(V0_2, 1)}$ mL."
   in erreur(2, 2) and 6000 < V1_2 * F2 < 7000, "Ex2 Q2 : erreur fréquente")
ok(resultat(2, 3) == f"On prélève ${fr(V0_2, 1)}$ mL de solution mère avec la pipette jaugée de ${fr(V0_2, 1)}$ mL, et on prépare la solution fille dans la fiole "
   f"jaugée de ${fr(V1_2, 1)}$ mL.", "Ex2 Q3 : résultat")
ok(f"On prend la pipette jaugée de ${fr(V0_2, 1)}$ mL, munie de la propipette : un seul prélèvement donne exactement ${fr(V0_2, 1)}$ mL. Avec la pipette de "
   f"${fr(PIP[0], 1)}$ mL, il faudrait deux prélèvements, $2 \\times {fr(PIP[0], 1)} = {fr(V0_2, 1)}$ mL, et deux fois plus de risques d’erreur." in question(2, 3)
   and f"On prend la fiole jaugée de ${fr(V1_2, 1)}$ mL, le volume $V_1$ voulu." in question(2, 3), "Ex2 Q3 : choix de la verrerie")
ok(f"Mesurer $V_0$ avec l’éprouvette graduée de ${EPR_[0]}$ mL, moins précise : une erreur de lecture de ${fr(err2, 1)}$ mL sur ${fr(V0_2, 1)}$ mL fausse déjà "
   f"la concentration de $\\dfrac{{{fr(err2, 1)}}}{{{fr(V0_2, 1)}}} = {fr(err2 / V0_2)}$, soit ${fr(err2 / V0_2 * 100)}$ %. La pipette jaugée de ${fr(V0_2, 1)}$ mL "
   "donne le volume exact." in erreur(2, 3), "Ex2 Q3 : erreur fréquente")
ok(resultat(2, 4) == f"L’ordre est {', '.join(ORDRE)}. On verse la solution mère dans un bécher pour ne jamais plonger la pipette dans le flacon : la solution mère reste "
   "propre, et le liquide en trop n’y retourne jamais.", "Ex2 Q4 : résultat")
ok(f"D : un peu de solution mère dans un bécher ; B : prélèvement de ${fr(V0_2, 1)}$ mL à la pipette jaugée ; F : le prélèvement dans la fiole." in question(2, 4)
   and "E : eau distillée aux trois quarts et agitation ; A : eau jusqu’au trait de jauge ; C : la fiole bouchée, retournée plusieurs fois." in question(2, 4),
   "Ex2 Q4 : étapes")
ok(f"Ajouter ${fr(V1_2, 1)}$ mL d’eau au prélèvement au lieu de compléter la fiole : le volume final vaudrait ${fr(V0_2, 1)} + {fr(V1_2, 1)} = {fr(V0_2 + V1_2, 1)}$ mL, "
   f"et la concentration $\\dfrac{{{fr(C0_2, 1)} \\times {fr(V0_2, 1)}}}{{{fr(V1_2 + V0_2, 1)}}} \\approx {fr(errC2, 2)}$ mg/L au lieu de ${fr(C1_2, 2)}$ mg/L. On "
   f"complète jusqu’au trait de jauge : on n’ajoute qu’environ ${fr(V1_2, 1)} - {fr(V0_2, 1)} = {fr(eau2, 1)}$ mL d’eau." in erreur(2, 4), "Ex2 Q4 : erreur fréquente")

# Exercice 3 : la fluorescéine, de dilution en dilution
C0g3 = lire(3, r"on dispose d’une solution \$S_0\$ de fluorescéine de concentration en masse \$C_0 = " + NB + r"\$ g/L\.", "solution S0")
VP3 = lire(3, r"à chaque étape, on prélève \$" + NB + r"\$ mL de la solution précédente avec une pipette jaugée", "prélèvement")
VF3 = lire(3, r"on les verse dans une fiole jaugée de \$" + NB + r"\$ mL et on complète avec de l’eau distillée\.", "fiole")
seuil3 = lire(3, r"tant que sa concentration est supérieure ou égale à \$" + NB + r"\$ mg/L\.", "seuil de visibilité")
pmin3 = lire(3, r"La plus petite pipette jaugée du laboratoire mesure \$" + NB + r"\$ mL\.", "plus petite pipette")
V3d = lire(3, r"Quel volume de \$S_0\$ faudrait-il prélever pour préparer directement \$" + NB + r"\$ mL de \$S_3\$", "volume de S3 préparé directement")
goutte3 = lire(3, r"une seule goutte, environ \$" + NB + r"\$ mL, représente", "volume d’une goutte", erreur(3, 3))
N3 = FIG.EX3_N
ok((C0g3, VP3, VF3, seuil3, pmin3, goutte3) == (FIG.EX3_C0_GL, FIG.EX3_VP, FIG.EX3_VF, FIG.EX3_SEUIL, FIG.EX3_PIPETTE_MIN, FIG.EX3_GOUTTE) and V3d == VF3,
   "Ex3 : données ≠ figures.py")
ok("On obtient ainsi les solutions " + ", ".join(f"$S_{k}$" for k in range(1, N3)) + f" et $S_{N3}$." in EN[3], "Ex3 : solutions S1 à S5")
ok("La fluorescéine est un colorant qui donne à l’eau une couleur vert fluo, visible même à très faible concentration : les spécialistes des eaux souterraines en "
   "versent dans un gouffre pour savoir où l’eau ressort." in EN[3] and "- On admet que la couleur de la fluorescéine reste visible à l’œil nu" in EN[3],
   "Ex3 : situation et données")
# fluorescéine : traceur des eaux souterraines, visible à l'œil nu jusque vers quelques centièmes de mg/L ; une goutte : environ 0,05 mL
ok(F(1, 100) <= seuil3 <= F(1, 10) and F(3, 100) <= goutte3 <= F(1, 10) and pmin3 in (1, 2), "Ex3 : seuil de visibilité, goutte et pipette vraisemblables")
C0_3 = C0g3 * 1000
F3 = VF3 / VP3
C3 = [C0_3 / F3 ** k for k in range(N3 + 1)]
F3t = F3 ** 3
Vd3 = VF3 / F3t
rap3 = pmin3 / Vd3
M5 = C3[5] * VF3 / 1000
VIS = [k for k in range(1, N3 + 1) if C3[k] >= seuil3]
ok((C0_3, F3, C3, F3t, Vd3, rap3, M5, VIS, goutte3 / Vd3 * 100, C0_3 / (3 * F3)) == (FIG.EX3_C0, FIG.EX3_F, FIG.EX3_C, FIG.EX3_F3, FIG.EX3_V_DIRECT, FIG.EX3_RAPPORT,
                                                                                     FIG.EX3_M5, FIG.EX3_VISIBLES, FIG.EX3_ERR_PCT, FIG.EX3_ERR_C3),
   "Ex3 : calculs de figures.py ≠ calculs refaits")
ok(F3 == 10 and C3 == [F(10) ** (3 - k) for k in range(N3 + 1)] and rap3 == 10 and goutte3 / Vd3 == F(1, 2) and VIS == list(range(1, N3)) and C3[N3] < seuil3 <= C3[N3 - 1],
   "Ex3 : dilutions au dixième, prélèvement dix fois trop petit, goutte de moitié, seule S5 incolore")
ok(resultat(3, 1) == f"Chaque étape dilue la solution ${fr(F3)}$ fois : $S_1$ a une concentration de ${fr(C3[1])}$ mg/L.", "Ex3 Q1 : résultat")
ok(f"F = \\dfrac{{{fr(VF3, 1)}}}{{{fr(VP3, 1)}}} = {fr(F3, 1)}" in question(3, 1) and f"$C_0 = {fr(C0g3, 2)}$ g/L $= {fr(C0_3)}$ mg/L, donc :" in question(3, 1)
   and f"C_1 = \\dfrac{{C_0}}{{F}} = \\dfrac{{{fr(C0_3)}}}{{{fr(F3, 1)}}} = {fr(C3[1])}\\ \\text{{mg/L}}" in question(3, 1), "Ex3 Q1 : calculs")
ok(f"Garder les g/L et écrire mg/L : $\\dfrac{{{fr(C0g3, 2)}}}{{{fr(F3, 1)}}} = {fr(C0g3 / F3, 3)}$, et annoncer ${fr(C0g3 / F3, 3)}$ mg/L, mille fois trop peu. "
   f"Il faut d’abord convertir : ${fr(C0g3, 2)}$ g/L $= {fr(C0_3)}$ mg/L, et $\\dfrac{{{fr(C0_3)}}}{{{fr(F3, 1)}}} = {fr(C3[1])}$ mg/L." in erreur(3, 1),
   "Ex3 Q1 : erreur fréquente")
ok(resultat(3, 2) == f"Entre $S_0$ et $S_3$, la concentration est divisée par ${fr(F3t)}$ : $C_3 = {fr(C3[3], 2)}$ mg/L.", "Ex3 Q2 : résultat")
ok(f"Le facteur de dilution entre $S_0$ et $S_3$ vaut ${fr(F3)} \\times {fr(F3)} \\times {fr(F3)} = {fr(F3t)}$." in question(3, 2)
   and f"C_3 = \\dfrac{{C_0}}{{{fr(F3t)}}} = \\dfrac{{{fr(C0_3)}}}{{{fr(F3t)}}} = {fr(C3[3], 2)}\\ \\text{{mg/L}}" in question(3, 2)
   and f"Étape par étape : $C_1 = {fr(C3[1])}$ mg/L, $C_2 = {fr(C3[2], 1)}$ mg/L, puis $C_3 = {fr(C3[3], 2)}$ mg/L." in question(3, 2), "Ex3 Q2 : calculs")
ok(f"Additionner les facteurs : ${fr(F3)} + {fr(F3)} + {fr(F3)} = {fr(3 * F3)}$, puis $C_3 = \\dfrac{{{fr(C0_3)}}}{{{fr(3 * F3)}}} \\approx {fr(C0_3 / (3 * F3), 0)}$ mg/L. "
   f"Chaque dilution divise le résultat de la précédente : $\\dfrac{{{fr(C0_3)}}}{{{fr(F3)} \\times {fr(F3)} \\times {fr(F3)}}} = {fr(C3[3], 2)}$ mg/L." in erreur(3, 2),
   "Ex3 Q2 : erreur fréquente")
ok(resultat(3, 3) == f"Il faudrait prélever ${fr(Vd3, 3)}$ mL de $S_0$, un volume dix fois plus petit que celui de la plus petite pipette jaugée, impossible à mesurer "
   f"avec précision. En trois dilutions au dixième, chaque prélèvement vaut ${fr(VP3, 1)}$ mL, un volume que la pipette jaugée mesure exactement.", "Ex3 Q3 : résultat")
ok(f"V_0 = \\dfrac{{{fr(VF3, 1)}}}{{{fr(F3t)}}} = {fr(Vd3, 3)}\\ \\text{{mL}}" in question(3, 3)
   and f"$\\dfrac{{{fr(pmin3, 1)}}}{{{fr(Vd3, 3)}}} = {fr(rap3)}$ : ce volume est dix fois plus petit que celui de la plus petite pipette jaugée." in question(3, 3),
   "Ex3 Q3 : calculs")
ok(f"Croire qu’une goutte de plus ou de moins ne compte pas : une seule goutte, environ ${fr(goutte3, 2)}$ mL, représente $\\dfrac{{{fr(goutte3, 2)}}}{{{fr(Vd3, 3)}}} = "
   f"{fr(goutte3 / Vd3)}$, soit ${fr(goutte3 / Vd3 * 100)}$ % du volume à prélever. La concentration de $S_3$ serait fausse de moitié." in erreur(3, 3),
   "Ex3 Q3 : erreur fréquente")
ok(resultat(3, 4) == "Les solutions " + ", ".join(f"$S_{k}$" for k in VIS[:-1]) + f" et $S_{VIS[-1]}$ ont une couleur visible à l’œil nu. La solution $S_{N3}$, à "
   f"${fr(C3[N3], 4)}$ mg/L, paraît incolore, alors qu’elle contient encore de la fluorescéine.", "Ex3 Q4 : résultat")
ok(f"$C_4 = \\dfrac{{{fr(C3[3], 2)}}}{{{fr(F3)}}} = {fr(C3[4], 3)}$ mg/L et $C_5 = \\dfrac{{{fr(C3[4], 3)}}}{{{fr(F3)}}} = {fr(C3[5], 4)}$ mg/L." in question(3, 4)
   and f"$C_4 = {fr(C3[4], 3)}$ mg/L $\\geq {fr(seuil3, 3)}$ mg/L : la couleur de $S_4$ est encore visible. $C_5 = {fr(C3[5], 4)}$ mg/L $< {fr(seuil3, 3)}$ mg/L : celle "
       "de $S_5$ ne l’est plus." in question(3, 4), "Ex3 Q4 : calculs et comparaisons")
ok(f"Conclure que $S_5$ ne contient plus de fluorescéine. La fiole de ${fr(VF3, 1)}$ mL en contient encore ${fr(C3[5], 4)} \\times {fr(VF3 / 1000, 4)} = {fr(M5, 5)}$ mg : "
   "la couleur disparaît à l’œil, pas le colorant." in erreur(3, 4), "Ex3 Q4 : erreur fréquente")

# Exercice 4 : la fontaine à soda (type bac)
doc1_, _, reste_ = EN[4].partition("**Document 2 : le sirop concentré**")
doc2_, _, doc3_ = reste_.partition("**Document 3 : un repère pour la santé**")
ok("**Document 1 : la fontaine à soda**" in doc1_ and doc2_ != "" and doc3_ != "", "Ex4 : trois documents")
vs4 = lire(4, r"la fontaine mélange \$" + NB + r"\$ volume de sirop concentré avec \$\d+\$ volumes d’eau gazeuse", "volume de sirop", doc1_)
ve4 = lire(4, r"volume de sirop concentré avec \$" + NB + r"\$ volumes d’eau gazeuse, puis verse le mélange dans le gobelet\.", "volumes d’eau gazeuse", doc1_)
cs4 = lire(4, r"Le sirop concentré contient \$" + NB + r"\$ g de sucres par litre\.", "sucres du sirop", doc2_)
oms4 = lire(4, r"recommande à un adulte de limiter les sucres libres, dont les sucres ajoutés aux boissons, à environ \$" + NB + r"\$ g par jour\.", "repère de l’OMS", doc3_)
gob4 = lire(4, r"Calculer la masse de sucres d’un gobelet de \$" + NB + r"\$ mL de soda", "gobelet")
cv4 = lire(4, r"Le restaurant veut proposer un soda moins sucré, à \$" + NB + r"\$ g/L\.", "soda moins sucré")
ok((vs4, ve4, cs4, oms4, gob4, cv4) == (FIG.EX4_V_SIROP, FIG.EX4_V_EAU, FIG.EX4_C_SIROP, FIG.EX4_OMS, FIG.EX4_GOBELET_ML, FIG.EX4_C_VISEE), "Ex4 : données ≠ figures.py")
ok("Dans certains restaurants, le soda est préparé à la demande" in doc1_ and "L’Organisation mondiale de la santé (OMS)" in doc3_, "Ex4 : documents")
vsoda4 = vs4 + ve4
F4 = vsoda4 / vs4
C4 = cs4 / F4
gobL4 = gob4 / 1000
m4 = C4 * gobL4
part4 = m4 / oms4
F42 = cs4 / cv4
eau42 = F42 * vs4 - vs4
ok((vsoda4, F4, C4, gobL4, m4, part4, F42, eau42) == (FIG.EX4_V_SODA, FIG.EX4_F, FIG.EX4_C, FIG.EX4_GOBELET_L, FIG.EX4_M, FIG.EX4_PART, FIG.EX4_F2, FIG.EX4_EAU2)
   and (cs4 / ve4, cs4 * F4, C4 * gob4, vs4 + F42, cs4 / (vs4 + F42)) == (FIG.EX4_ERR_C, FIG.EX4_ERR_C2, FIG.EX4_ERR_M, FIG.EX4_ERR_F, FIG.EX4_ERR_C3),
   "Ex4 : calculs de figures.py ≠ calculs refaits")
# réalité : fontaines à soda réglées sur 1 volume de sirop pour 5 d'eau gazeuse ; un cola contient environ 106 g de sucres par litre ;
# OMS : sucres libres sous 10 % de l'apport énergétique, environ 50 g par jour pour un adulte
ok(vs4 == 1 and ve4 == 5 and 90 <= C4 <= 115 and oms4 == 50 and 250 <= gob4 <= 500 and 50 <= cv4 < C4, "Ex4 : fontaine, soda et repère de l’OMS vraisemblables")
ok(F4.denominator == F42.denominator == C4.denominator == m4.denominator == 1 and part4 < 1 and eau42 > ve4 and cv4 < C4, "Ex4 : résultats entiers, soda moins sucré plus dilué")
ok(resultat(4, 1) == f"Le facteur de dilution vaut $F = {fr(F4)}$ : le sirop est dilué ${fr(F4)}$ fois.", "Ex4 Q1 : résultat")
ok(f"Pour ${fr(vs4)}$ volume de sirop, le soda occupe ${fr(vs4)} + {fr(ve4)} = {fr(vsoda4)}$ volumes : $V_0 = {fr(vs4)}$ volume et $V_1 = {fr(vsoda4)}$ volumes."
   in question(4, 1) and f"F = \\dfrac{{V_1}}{{V_0}} = \\dfrac{{{fr(vsoda4)}}}{{{fr(vs4)}}} = {fr(F4)}" in question(4, 1), "Ex4 Q1 : calcul")
ok(f"Prendre seulement les ${fr(ve4)}$ volumes d’eau : $F = {fr(ve4)}$, puis une concentration de $\\dfrac{{{fr(cs4)}}}{{{fr(ve4)}}} = {fr(cs4 / ve4)}$ g/L, trop grande. "
   f"Le soda contient l’eau **et** le sirop : ${fr(vs4)} + {fr(ve4)} = {fr(vsoda4)}$ volumes, et $F = {fr(F4)}$." in erreur(4, 1), "Ex4 Q1 : erreur fréquente")
ok(resultat(4, 2) == f"Le soda servi contient ${fr(C4)}$ g de sucres par litre.", "Ex4 Q2 : résultat")
ok(f"$C_0 = {fr(cs4)}$ g/L et $F = {fr(F4)}$." in question(4, 2) and f"C_1 = \\dfrac{{C_0}}{{F}} = \\dfrac{{{fr(cs4)}}}{{{fr(F4)}}} = {fr(C4)}\\ \\text{{g/L}}" in question(4, 2),
   "Ex4 Q2 : calcul")
ok(f"Multiplier par le facteur de dilution : ${fr(cs4)} \\times {fr(F4)} = {fr(cs4 * F4)}$ g/L, plus de trois kilogrammes de sucres par litre, plus que dans le "
   f"sirop lui-même. En ajoutant de l’eau, la concentration diminue : $\\dfrac{{{fr(cs4)}}}{{{fr(F4)}}} = {fr(C4)}$ g/L." in erreur(4, 2) and 3000 < cs4 * F4 < 4000,
   "Ex4 Q2 : erreur fréquente")
ok(resultat(4, 3) == f"Un gobelet de ${fr(gob4)}$ mL apporte ${fr(m4)}$ g de sucres, soit ${fr(part4 * 100)}$ % de la limite d’environ ${fr(oms4)}$ g que l’OMS "
   "recommande pour une journée entière.", "Ex4 Q3 : résultat")
ok(f"${fr(gob4)}$ mL $= {fr(gobL4, 3)}$ L, donc :" in question(4, 3) and f"m = C_m \\times V = {fr(C4)} \\times {fr(gobL4, 3)} = {fr(m4)}\\ \\text{{g}}" in question(4, 3)
   and f"$\\dfrac{{{fr(m4)}}}{{{fr(oms4)}}} = {fr(part4)}$, soit ${fr(part4 * 100)}$ % du repère de l’OMS." in question(4, 3), "Ex4 Q3 : calculs")
ok(f"Garder le volume en millilitres : ${fr(C4)} \\times {fr(gob4)} = {fr(C4 * gob4)}$ g, soit ${fr(C4 * gob4 / 1000)}$ kg de sucres dans un gobelet. Avec des g/L, "
   f"le volume s’écrit en litres : ${fr(gob4)}$ mL $= {fr(gobL4, 3)}$ L, et ${fr(C4)} \\times {fr(gobL4, 3)} = {fr(m4)}$ g." in erreur(4, 3), "Ex4 Q3 : erreur fréquente")
ok(resultat(4, 4) == f"Pour un soda à ${fr(cv4)}$ g/L, la fontaine doit ajouter ${fr(eau42)}$ volumes d’eau gazeuse à ${fr(vs4)}$ volume de sirop : le sirop est alors "
   f"dilué ${fr(F42)}$ fois.", "Ex4 Q4 : résultat")
ok(f"F = \\dfrac{{C_0}}{{C_1}} = \\dfrac{{{fr(cs4)}}}{{{fr(cv4)}}} = {fr(F42)}" in question(4, 4)
   and f"Le soda occupe ${fr(F42)}$ volumes, dont ${fr(vs4)}$ volume de sirop : ${fr(F42)} - {fr(vs4)} = {fr(eau42)}$ volumes d’eau gazeuse." in question(4, 4),
   "Ex4 Q4 : calculs")
ok(f"Ajouter ${fr(F42)}$ volumes d’eau : le soda occuperait ${fr(vs4)} + {fr(F42)} = {fr(vs4 + F42)}$ volumes, et sa concentration vaudrait "
   f"$\\dfrac{{{fr(cs4)}}}{{{fr(vs4 + F42)}}} = {fr(cs4 / (vs4 + F42))}$ g/L, pas ${fr(cv4)}$ g/L. Les ${fr(F42)}$ volumes du facteur de dilution comptent aussi le sirop."
   in erreur(4, 4), "Ex4 Q4 : erreur fréquente")
ok("1. Calculer le facteur de dilution du sirop dans la fontaine." in EN[4] and "3. Calculer la masse de sucres d’un gobelet de" in EN[4], "Ex4 : questions")


# textes figés : méthodes, titres des étapes et questions posées (indices des grandeurs, numéros des documents, unités demandées)
METHODES = [
    'Le facteur de dilution compare les volumes : $F = \\dfrac{V_1}{V_0}$, avec le volume final $V_1$ de la solution fille et le volume $V_0$ de solution mère, écrits **dans la même unité**. Il n’a pas d’unité et il est plus grand que $1$.',
    'Diluer $F$ fois divise la concentration par $F$ : $C_1 = \\dfrac{C_0}{F}$. Pour passer des g/L aux mg/L, on multiplie par $1\\,000$, car $1$ g $= 1\\,000$ mg.',
    'La masse de soluté se calcule avec $m = C_m \\times V$, le volume en litres quand la concentration est en g/L. Pendant une dilution, on n’ajoute que de l’eau : la masse de soluté ne change pas.',
    'La masse d’azote se conserve : $C_0 \\times V_0 = C_1 \\times V_1$. On isole le volume à prélever : $V_0 = \\dfrac{C_1 \\times V_1}{C_0}$, avec $V_1$ en litres.',
    'Le facteur de dilution compare les concentrations : $F = \\dfrac{C_0}{C_1}$, avec les deux concentrations **dans la même unité**. On divise la plus grande, celle de la solution mère, par la plus petite.',
    'Le facteur de dilution compare aussi les volumes : $F = \\dfrac{V_1}{V_0}$. On isole le volume prélevé : $V_0 = \\dfrac{V_1}{F}$, dans l’unité de $V_1$.',
    'Une dilution précise demande de la verrerie **jaugée** : la pipette jaugée délivre un volume précis, la fiole jaugée contient un volume précis quand le liquide atteint le trait de jauge. L’éprouvette graduée et le bécher sont trop peu précis.',
    'On prépare d’abord le prélèvement, puis on le dilue dans la fiole. On ne complète jusqu’au trait de jauge qu’après avoir mélangé, et on homogénéise à la fin.',
    'Le facteur de dilution d’une étape est le quotient des volumes : $F = \\dfrac{V_1}{V_0}$. La concentration est ensuite divisée par $F$. Pour l’avoir en mg/L, on écrit d’abord $C_0$ en mg/L.',
    'À chaque étape, la concentration est divisée par $10$ : les facteurs de dilution successifs se **multiplient**.',
    'En une seule dilution, le facteur vaudrait $1\\,000$ : on calcule le volume à prélever avec $V_0 = \\dfrac{V_1}{F}$, puis on le compare au plus petit volume que l’on sait prélever avec précision.',
    'On poursuit les divisions par $10$ jusqu’à $S_5$, puis on compare chaque concentration au seuil de visibilité, $0{,}020$ mg/L.',
    'Le facteur de dilution est le quotient du volume final par le volume de solution mère : $F = \\dfrac{V_1}{V_0}$. Le volume final est celui du **mélange**, sirop compris.',
    'Diluer $F$ fois divise la concentration par $F$ : $C_1 = \\dfrac{C_0}{F}$, avec la concentration $C_0$ du sirop donnée par le document 2.',
    'La masse de soluté vaut $m = C_m \\times V$, avec le volume en litres. On compare ensuite cette masse au repère du document 3 en calculant leur quotient.',
    'On calcule d’abord le facteur de dilution nécessaire, $F = \\dfrac{C_0}{C_1}$. Pour $1$ volume de sirop, le soda doit occuper $F$ volumes ; l’eau gazeuse en occupe $F - 1$.',
]
TITRES_ETAPES = [
    'Écrire les deux volumes en millilitres',
    'Calculer le quotient',
    'Diviser par le facteur de dilution',
    'Convertir en mg/L',
    'Dans le bouchon doseur',
    'Dans l’arrosoir',
    'Calculer le volume d’engrais',
    'Convertir et contrôler',
    'Vérifier les unités',
    'Calculer',
    'Calculer le volume prélevé',
    'Contrôler avec la masse de colorant',
    'Pour prélever $V_0$',
    'Pour préparer $S_1$',
    'Le prélèvement',
    'La dilution',
    'Le facteur d’une étape',
    'La concentration de $S_1$',
    'Multiplier les facteurs',
    'Calculer $C_3$',
    'Le volume à prélever',
    'Comparer à la verrerie',
    'Les concentrations de $S_4$ et de $S_5$',
    'Comparer au seuil',
    'Le volume final',
    'Calculer le facteur',
    'Écrire les valeurs',
    'Calculer',
    'La masse de sucres',
    'Comparer au repère',
    'Le facteur de dilution',
    'Le nombre de volumes d’eau gazeuse',
]
QUESTIONS_POSEES = [
    '1. Calculer le facteur de dilution $F$.',
    '2. En déduire la concentration en masse d’azote $C_1$ de l’eau d’arrosage, en g/L puis en mg/L.',
    '3. Calculer la masse d’azote contenue dans le bouchon doseur, puis dans l’arrosoir. Que remarque-t-on ?',
    '4. Pour les semis, plus fragiles, la notice conseille une eau d’arrosage à $0{,}080$ g/L d’azote. Quel volume d’engrais faut-il verser dans l’arrosoir, toujours complété jusqu’à $1{,}5$ L ?',
    '1. Calculer le facteur de dilution $F$.',
    '2. En déduire le volume $V_0$ de solution mère à prélever.',
    '3. Choisir, dans la liste, l’instrument qui sert à prélever $V_0$ et celui qui sert à préparer $S_1$. Justifier.',
    '4. Remettre les étapes A à F dans l’ordre. Pourquoi verse-t-on d’abord la solution mère dans un bécher ?',
    '1. Calculer le facteur de dilution d’une étape, puis la concentration $C_1$ de $S_1$, en mg/L.',
    '2. Montrer que le facteur de dilution entre $S_0$ et $S_3$ vaut $1\\,000$. En déduire la concentration $C_3$ de $S_3$.',
    '3. Quel volume de $S_0$ faudrait-il prélever pour préparer directement $100{,}0$ mL de $S_3$, en une seule dilution ? Pourquoi procède-t-on en plusieurs étapes ?',
    '4. Parmi les solutions $S_1$ à $S_5$, lesquelles ont une couleur visible à l’œil nu ?',
    '1. Calculer le facteur de dilution du sirop dans la fontaine.',
    '2. En déduire la concentration en masse de sucres du soda servi.',
    '3. Calculer la masse de sucres d’un gobelet de $400$ mL de soda, puis la comparer au repère du document 3.',
    '4. Le restaurant veut proposer un soda moins sucré, à $70$ g/L. Combien de volumes d’eau gazeuse la fontaine doit-elle ajouter à $1$ volume de sirop ?',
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
    (1, 1): {"V0": G_(V0_1, "mL"), "V1": G_(V1m, "mL"), "F": G_(F1)},
    (1, 2): {"C0": G_(C0_1, "gparL"), "C1": G_(C1_1, "gparL"), "F": G_(F1)},
    (1, 3): {"C0": G_(C0_1, "gparL"), "V0": G_(V0L, "L"), "m0": G_(m0, "g"), "C1": G_(C1_1, "gparL"), "V1": G_(V1_1, "L"), "m1": G_(m1, "g")},
    (1, 4): {"C0": G_(C0_1, "gparL"), "C1": G_(Cs, "gparL"), "V1": G_(V1_1, "L"), "V0": G_(V0sL, "L"), "F": G_(Fs)},
    (2, 1): {"C0": G_(C0_2, "mgparL"), "C1": G_(C1_2, "mgparL"), "F": G_(F2)},
    (2, 2): {"V1": G_(V1_2, "mL"), "V0": G_(V0_2, "mL"), "F": G_(F2)},
    (2, 3): {"V0": G_(V0_2, "mL"), "V1": G_(V1_2, "mL")},
    (2, 4): {},
    (3, 1): {"V1": G_(VF3, "mL"), "V0": G_(VP3, "mL"), "F": G_(F3), "C0": G_(C0_3, "mgparL"), "C1": G_(C3[1], "mgparL")},
    (3, 2): {"C0": G_(C0_3, "mgparL"), "C1": G_(C3[1], "mgparL"), "C2": G_(C3[2], "mgparL"), "C3": G_(C3[3], "mgparL")},
    (3, 3): {"V0": G_(Vd3, "mL"), "V1": G_(VF3, "mL"), "F": G_(F3t)},
    (3, 4): {"C4": G_(C3[4], "mgparL"), "C5": G_(C3[5], "mgparL")},
    (4, 1): {"V0": G_(vs4, "volume"), "V1": G_(vsoda4, "volumes"), "F": G_(F4)},
    (4, 2): {"C0": G_(cs4, "gparL"), "C1": G_(C4, "gparL"), "F": G_(F4)},
    (4, 3): {"m": G_(m4, "g"), "Cm": G_(C4, "gparL"), "V": G_(gobL4, "L")},
    (4, 4): {"F": G_(F42), "C0": G_(cs4, "gparL"), "C1": G_(cv4, "gparL")},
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


CONVERSIONS = [(1, None), (100, None), (1000, None), (1, "L"), (1000, "mL"), (1, "g"), (1000, "mg"), (1, "gparL"), (1000, "mgparL")]
NOMBRES = {
    1: deux((C0_1, "gparL"), (V0_1, "mL"), (V1_1, "L"), (Cs, "gparL"), (V1m, "mL"), (F1, None), (V1_1 / V0_1, None), (C1_1, "gparL"), (C1m, "mgparL"),
            (C0_1 * F1, "gparL"), (V0L, "L"), (m0, "g"), (C0_1 * V0_1, "g"), (V0sL, "L"), (V0s, "mL"), (Fs, None), (C0_1 * V1_1 / Cs, "L")),
    2: deux((C0_2, "mgparL"), (V1_2, "mL"), (C1_2, "mgparL"), (F2, None), (C1_2 / C0_2, None), (V0_2, "mL"), (V0_2 / 1000, None), (V1_2 / 1000, None), (mp2, "mg"),
            (V1_2 * F2, "mL"), (2, None), (err2, "mL"), (err2 / V0_2, None), (err2 / V0_2 * 100, None), (V0_2 + V1_2, "mL"), (arr(errC2, 2), "mgparL"), (eau2, "mL"))
       + deux(*[(v_, "mL") for v_ in PIP + FIO + EPR_]),
    3: deux((C0g3, "gparL"), (VP3, "mL"), (VF3, "mL"), (seuil3, "mgparL"), (pmin3, "mL"), (F3, None), (3 * F3, None), (F3t, None), (arr(C0_3 / (3 * F3), 0), "mgparL"),
            (Vd3, "mL"), (rap3, None), (goutte3, "mL"), (goutte3 / Vd3, None), (goutte3 / Vd3 * 100, None), (VF3 / 1000, None), (M5, "mg"))
       + deux(*[(c_, "mgparL") for c_ in C3]),
    4: deux((vs4, "volume"), (ve4, "volumes"), (cs4, "g"), (cs4, "gparL"), (oms4, "g"), (gob4, "mL"), (cv4, "gparL"), (vsoda4, "volumes"), (F4, None),
            (cs4 / ve4, "gparL"), (C4, "gparL"), (C4, "g"), (cs4 * F4, "gparL"), (gobL4, "L"), (m4, "g"), (part4, None), (part4 * 100, None), (C4 * gob4, "g"),
            (F42, "volumes"), (eau42, "volumes"), (vs4 + F42, "volumes"), (cs4 / (vs4 + F42), "gparL")),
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


LUS_MIN = {1: 85, 2: 76, 3: 84, 4: 86}
for k in sorted(EN):
    lus_ = inventaire(EN[k] + CO[k], NOMBRES[k], f"Ex{k}")
    ok(lus_ >= LUS_MIN[k], f"Ex{k} : {lus_} nombres relus")
ok(inventaire(RAPPEL, [], "rappel du cours") >= 7, "rappel du cours : nombres relus")
# grandeurs écrites dans les corrigés : seulement celles dont la dimension est connue
for k in sorted(CO):
    for g_ in re.findall(r"(?<![\\\w{])([A-Za-z](?:_\{?\\?\w+(?:\{\w+\})?\}?)?'?)(?:\^2)?\s*&?=", CO[k]):
        ok(norm(g_).strip() in SYMB_DIM, f"Ex{k} : grandeur inconnue {g_}")
# classes citées : la Seconde seulement (la Première, une fois, dans le paragraphe des liens)
for champ in ("titre", "titreSeo", "titreCourt", "description", "chapo", "resume", "theme"):
    classes = re.findall(r"\b(Seconde|2de|Première|1re|Terminale|Tle|\de)\b", INFO[champ])
    ok(set(classes) <= {"Seconde", "2de"}, f"{champ} : classes citées {classes}")
LIENS = ("Le [formulaire de la quantité de matière, de la concentration et de la dilution](/ressources-gratuites/physique-chimie/quantite-de-matiere-concentration/) "
         "reprend ces relations avec celles de Première, et les [exercices corrigés sur la quantité de matière en Seconde]"
         "(/ressources-gratuites/exercices-corriges-physique-chimie/quantite-de-matiere-seconde/) comptent en moles les entités d’un échantillon.")
ok(LIENS in CORPS, "paragraphe des liens : texte des liens")
ok(set(re.findall(r"\b(Seconde|2de|Première|1re|Terminale|Tle|\de)\b", CORPS.replace(LIENS, ""))) <= {"Seconde"}, "classes citées dans la page")
# la relation de dilution toujours écrite dans le même sens, le facteur toujours « mère sur fille »
ok(CORPS.count("C_0 \\times V_0 = C_1 \\times V_1") == 2 and "C_1 \\times V_1 = C_0 \\times V_0" not in CORPS, "relation de dilution C0 × V0 = C1 × V1")
ok(not re.search(r"F = \\dfrac\{C_1\}\{C_0\}|F = \\dfrac\{V_0\}\{V_1\}", CORPS), "facteur de dilution : C0 / C1 et V1 / V0, jamais l’inverse")
ok("mille fois trop peu" in CORPS and "plus de six litres" in CORPS and "plus de trois kilogrammes" in CORPS and "dix fois plus petit" in CORPS,
   "ordres de grandeur écrits en lettres")


# ---------------------------------------------------------------- 3. Schémas
NBX = r"(-?\d+(?:\.\d+)?)"
NBC = r"(?:-?\d+(?:\.\d+)?)"
OPT = r"(?:[^\[\]]|\[[^\]]*\])*"       # options, avec les crochets des flèches (Stealth[...])
PT = rf"\({NBX},{NBX}\)"


def cercles(c_):
    return [(o, float(x), float(y), float(r)) for o, x, y, r in re.findall(rf"\\(?:draw|fill)\[({OPT})\] {PT} circle \({NBX}\);", c_)]


def ellipses(c_):
    return [(o, float(x), float(y), float(a), float(b)) for o, x, y, a, b in re.findall(rf"\\(?:draw|fill)\[({OPT})\] {PT} ellipse \({NBX} and {NBX}\);", c_)]


def rectangles(c_):
    return [(o, float(a), float(b), float(c), float(d)) for o, a, b, c, d in re.findall(rf"\\(?:draw|fill)\[({OPT})\] {PT} rectangle {PT};", c_)]


def segments(c_):
    return [(o, float(a), float(b), float(c), float(d)) for o, a, b, c, d in re.findall(rf"\\draw\[({OPT})\] {PT} -- {PT};", c_)]


def chemins(c_, debut):
    """Lignes brisées « \\draw[options] (x,y) -- (x,y) -- … ; » dont les options valent debut : listes de points."""
    res = []
    for m in re.finditer(rf"\\draw\[{re.escape(debut)}\] ({PT}(?: -- {PT})+);", c_):
        res.append([(float(x), float(y)) for x, y in re.findall(PT, m.group(1))])
    return res


def cotes(c_):
    """Lignes de cote (fonctions cote et cote_v de figures.py) : (couleur, x1, y1, x2, y2) du trait principal, petits traits aux deux bouts."""
    res = []
    for m in re.finditer(rf"\\draw\[({OPT})\] {PT} -- {PT} {PT} -- {PT} {PT} -- {PT};", c_):
        o, *v = m.groups()
        v = [float(x) for x in v]
        hori = proche(v[5], v[7]) and proche(v[0], v[2]) and proche(v[0], v[4]) and proche(v[8], v[10]) and proche(v[8], v[6]) and proche(v[3] - v[1], 0.2)
        vert = proche(v[4], v[6]) and proche(v[1], v[3]) and proche(v[1], v[5]) and proche(v[9], v[11]) and proche(v[9], v[7]) and proche(v[2] - v[0], 0.2)
        if hori or vert:
            res.append((o.split(",")[0], v[4], v[5], v[6], v[7]))
    return res


def noeuds(c_):
    return [(o, float(x), float(y), t) for o, x, y, t in re.findall(rf"\\node\[([^\]]*)\] at {PT} \{{(.*)\}};$", c_, re.M)]


def noeud(c_, texte, rang=0):
    res = [n_ for n_ in noeuds(c_) if n_[3] == texte]
    ok(len(res) > rang, f"texte « {texte} » : {len(res)} fois")
    return res[rang] if len(res) > rang else ("", 0.0, 0.0, "")


def proche(a, b, tol=0.003):
    return abs(float(a) - float(b)) <= tol


def cases(c_):
    """Cases des quadrillages et des bandes : (fond, x1, y1, x2, y2)."""
    return [(o.split("fill=")[1], x1, y1, x2, y2) for o, x1, y1, x2, y2 in rectangles(c_)
            if o.startswith(("otInk!45, line width=0.4pt, fill=", "otInk!60, line width=0.5pt, fill="))]


FIOLE_RE = rf"\\draw\[({OPT})\] \(({NBC}),{NBC}\) -- \({NBC},{NBC}\) arc\[start angle={NBC}, end angle={NBC}, radius=({NBC})\]"


def fioles(c_, w):
    """Fioles jaugées (contour ouvert) : (options, x du centre, rayon de la panse) ; w, demi-largeur du col."""
    return [(o, float(x) + w, float(r)) for o, x, r in re.findall(FIOLE_RE, c_)]


TEXTES = {
    'engrais-et-arrosoir': ['engrais', 'azote', '$60$ g/L', 'flacon', 'bouchon doseur', '$5$ mL', '$1{,}5$ L', 'verser', 'compléter avec de l’eau', 'jusqu’à $1{,}5$ L',
                            'sans échelle'],
    'l-arrosoir-contient-300-bouchons': ['$1$ case :', '$5$ mL', 'arrosoir : $V_1 = 1\\,500$ mL', '$F = \\dfrac{V_1}{V_0} = \\dfrac{1\\,500}{5} = 300$',
                                         'l’arrosoir contient $300$ bouchons'],
    'concentration-de-l-eau-d-arrosage': ['$C_0 = 60$ g/L', '$\\div\\ 300$', '$C_1 = 0{,}20$ g/L', '$60 \\div 300 = 0{,}20$', '$0{,}20$ g/L $= 200$ mg/L'],
    'meme-masse-d-azote-0-30-g': ['bouchon : $5$ mL', '$0{,}30$ g', 'arrosoir : $1{,}5$ L', '$0{,}30$ g', 'sans échelle', '$60 \\times 0{,}005 = 0{,}30$ g',
                                  '$0{,}20 \\times 1{,}5 = 0{,}30$ g', 'même masse d’azote, plus d’eau'],
    'dose-d-engrais-pour-les-semis': ['$1$', '$2$', '$3$', '$4$', '$5$', 'plantes vertes : $5$ mL', '$1$', '$2$', '$3$', '$4$', '$5$', 'semis : $2{,}0$ mL',
                                      'graduations en mL', '$V_0 = \\dfrac{0{,}080 \\times 1{,}5}{60} = 0{,}002$ L',
                                      '$V_0 = 2{,}0$ mL et $F = 60 \\div 0{,}080 = 750$'],
    'verrerie-disponible': ['$5{,}0$ mL', '$10{,}0$ mL', '$20{,}0$ mL', 'pipettes jaugées', '$100{,}0$ mL', '$250{,}0$ mL', 'fioles jaugées', '$10$ mL', '$250$ mL',
                            'éprouvettes graduées', 'bécher', 'solution mère $S_0$', '$60{,}0$ mg/L'],
    'solution-mere-et-solution-fille-de-bleu': ['$S_0$', '$C_0 = 60{,}0$ mg/L', '$S_1$', '$C_1 = 2{,}40$ mg/L', '$\\div\\ 25{,}0$',
                                                '$F = \\dfrac{C_0}{C_1} = \\dfrac{60{,}0}{2{,}40} = 25{,}0$', '$25$ fois moins de colorant par litre'],
    'prelever-10-0-ml-pour-la-fiole-de-250-ml': ['fiole jaugée : $V_1 = 250{,}0$ mL', '$V_0 = 10{,}0$ mL de $S_0$', '$25$ cases de $10{,}0$ mL',
                                                 '$V_0 = \\dfrac{V_1}{F} = \\dfrac{250{,}0}{25{,}0} = 10{,}0$ mL', 'masse : $60{,}0 \\times 0{,}0100 = 0{,}600$ mg'],
    'pipette-et-fiole-jaugees-choisies': ['$5{,}0$ mL', '$10{,}0$ mL', '$20{,}0$ mL', 'pipettes jaugées', '$100{,}0$ mL', '$250{,}0$ mL', 'fioles jaugées', '$10$ mL',
                                          '$250$ mL', 'éprouvettes graduées', 'bécher', 'prélever : pipette jaugée de $10{,}0$ mL', 'préparer : fiole jaugée de $250{,}0$ mL'],
    'protocole-de-dilution-dans-l-ordre': ['\\otMedium D', 'verser un peu de $S_0$ dans un bécher', '\\otMedium B', 'prélever $10{,}0$ mL à la pipette jaugée',
                                           '\\otMedium F', 'verser dans la fiole de $250{,}0$ mL', '\\otMedium E', 'eau distillée aux trois quarts, agiter',
                                           '\\otMedium A', 'compléter jusqu’au trait de jauge', '\\otMedium C', 'boucher, retourner plusieurs fois', 'prélèvement',
                                           'dilution : étapes en vert'],
    'dilutions-successives-de-fluoresceine': ['$S_0$', '$S_1$', '$S_2$', '$S_3$', '$S_4$', '$S_5$', '$1{,}00$ g/L', '$10{,}0$ mL', '$10{,}0$ mL', '$10{,}0$ mL', '$10{,}0$ mL',
                                              '$10{,}0$ mL', 'chaque fiole jaugée : $100{,}0$ mL'],
    'premiere-dilution-au-dixieme': ['fiole : $100{,}0$ mL', '$10{,}0$ mL de $S_0$', 'eau distillée', '$F = 100{,}0 \\div 10{,}0 = 10{,}0$',
                                     '$C_1 = 1\\,000 \\div 10{,}0 = 100$ mg/L'],
    'facteur-de-dilution-1-000': ['$1$', '$10$', '$100$', '$1\\,000$', 'mg/L', '$S_0$', '$\\div\\ 10$', '$S_1$', '$\\div\\ 10$', '$S_2$', '$\\div\\ 10$', '$S_3$',
                                  '$10 \\times 10 \\times 10 = 1\\,000$', '$C_3 = 1\\,000 \\div 1\\,000 = 1{,}00$ mg/L'],
    'prelevement-direct-trop-petit': ['plus petite pipette jaugée : $1{,}0$ mL', 'prélèvement direct : $0{,}100$ mL', 'une goutte : environ $0{,}05$ mL',
                                      '$100{,}0 \\div 1\\,000 = 0{,}100$ mL', '$1{,}0 \\div 0{,}100 = 10$ : dix fois trop petit'],
    'seuil-de-visibilite-de-la-fluoresceine': ['seuil : $0{,}020$ mg/L', '$S_1$', '$100$', '$S_2$', '$10{,}0$', '$S_3$', '$1{,}00$', '$S_4$', '$0{,}100$', '$S_5$',
                                               '$0{,}0100$', 'concentration en mg/L', 'couleur visible', '$0{,}100 \\geq 0{,}020$ : $S_4$ encore colorée',
                                               '$0{,}0100 < 0{,}020$ : $S_5$ paraît incolore'],
    'fontaine-a-soda': ['sirop concentré', 'eau gazeuse', 'gobelet', '$1$ volume', '$5$ volumes', 'fontaine'],
    'un-volume-de-sirop-pour-six-de-soda': ['soda : $V_1 = 6$ volumes', '$1$ volume', 'de sirop', '$5$ volumes d’eau gazeuse',
                                            '$F = \\dfrac{V_1}{V_0} = \\dfrac{6}{1} = 6$', '$1 + 5 = 6$ volumes de soda'],
    'concentration-du-soda-105-g-l': ['sirop : $630$ g/L', '$\\div\\ 6$', 'soda : $105$ g/L', '$630 \\div 6 = 105$'],
    'sucres-d-un-gobelet-42-g': ['gobelet de $400$ mL : $42$ g de sucres', 'repère de l’OMS : $50$ g par jour', '$105 \\times 0{,}400 = 42$ g',
                                 '$42 \\div 50 = 0{,}84$, soit $84$ \\%'],
    'neuf-volumes-pour-un-soda-a-70-g-l': ['soda à $70$ g/L : $9$ volumes', '$1$', '$8$ volumes d’eau gazeuse', '$F = 630 \\div 70 = 9$',
                                           '$9 - 1 = 8$ volumes d’eau gazeuse'],
    'carte-exercices-dilution': ['Dilution', 'Exercices corrigés · Seconde', 'L’engrais de l’arrosoir', 'Le bleu de méthylène au laboratoire',
                                 'La fluorescéine, de dilution en dilution', 'Type bac : la fontaine à soda'],
}
ok(list(TEXTES) == noms_fig, "figures : liste ou ordre ≠ TEXTES")
for nom, attendus in TEXTES.items():
    ok(textes(code.get(nom, "")) == attendus, f"{nom} : textes du schéma ≠ attendus ({textes(code.get(nom, ''))[:4]}…)")
# les textes reprennent les valeurs recalculées de la page
T_ = TEXTES
ok(f"$F = \\dfrac{{V_1}}{{V_0}} = \\dfrac{{{fr(V1m)}}}{{{fr(V0_1)}}} = {fr(F1)}$" in T_["l-arrosoir-contient-300-bouchons"]
   and f"${fr(C0_1)} \\div {fr(F1)} = {fr(C1_1, 2)}$" in T_["concentration-de-l-eau-d-arrosage"]
   and f"${fr(C0_1)} \\times {fr(V0L, 3)} = {fr(m0, 2)}$ g" in T_["meme-masse-d-azote-0-30-g"]
   and f"$V_0 = {fr(V0s, 1)}$ mL et $F = {fr(C0_1)} \\div {fr(Cs, 3)} = {fr(Fs)}$" in T_["dose-d-engrais-pour-les-semis"]
   and f"$F = \\dfrac{{C_0}}{{C_1}} = \\dfrac{{{fr(C0_2, 1)}}}{{{fr(C1_2, 2)}}} = {fr(F2, 1)}$" in T_["solution-mere-et-solution-fille-de-bleu"]
   and f"masse : ${fr(C0_2, 1)} \\times {fr(V0_2 / 1000, 4)} = {fr(mp2, 3)}$ mg" in T_["prelever-10-0-ml-pour-la-fiole-de-250-ml"]
   and f"$C_1 = {fr(C0_3)} \\div {fr(F3, 1)} = {fr(C3[1])}$ mg/L" in T_["premiere-dilution-au-dixieme"]
   and f"$C_3 = {fr(C0_3)} \\div {fr(F3t)} = {fr(C3[3], 2)}$ mg/L" in T_["facteur-de-dilution-1-000"]
   and f"${fr(pmin3, 1)} \\div {fr(Vd3, 3)} = {fr(rap3)}$ : dix fois trop petit" in T_["prelevement-direct-trop-petit"]
   and f"${fr(C3[5], 4)} < {fr(seuil3, 3)}$ : $S_5$ paraît incolore" in T_["seuil-de-visibilite-de-la-fluoresceine"]
   and f"${fr(cs4)} \\div {fr(F4)} = {fr(C4)}$" in T_["concentration-du-soda-105-g-l"]
   and f"${fr(C4)} \\times {fr(gobL4, 3)} = {fr(m4)}$ g" in T_["sucres-d-un-gobelet-42-g"]
   and f"${fr(F42)} - {fr(vs4)} = {fr(eau42)}$ volumes d’eau gazeuse" in T_["neuf-volumes-pour-un-soda-a-70-g-l"], "textes attendus ≠ valeurs recalculées")
# les images des énoncés ne donnent pas les réponses
REPONSES = {
    "engrais-et-arrosoir": ["300", "0,20", "0{,}20", "200", "0,30", "0{,}30", "2,0", "2{,}0", "750", "mg/L", "1\\,500", "1 500", "F"],
    "verrerie-disponible": ["25", "25,0", "25{,}0", "0,600", "0{,}600", "vert", "verte", "F"],
    "dilutions-successives-de-fluoresceine": ["mg/L", "1\\,000", "1 000", "0,100", "0{,}100", "0,0100", "0{,}0100", "visible", "incolore", "F"],
    "fontaine-a-soda": ["6", "105", "42", "84", "9", "8", "g/L", "126", "sucres", "F"],
}
for nom, reps in REPONSES.items():
    tout = " ".join(textes(code.get(nom, ""))) + " " + next((f["alt"] for f in INFO["figures"] if f["nom"] == nom), "")
    for rep in reps:
        ok(not re.search(rf"(?<![\w]){re.escape(rep)}(?![\w])", tout), f"{nom} : l’énoncé donne une réponse ({rep})")
ok("otGreenDark" not in code.get("verrerie-disponible", "x otGreenDark"), "énoncé 2 : aucun instrument mis en avant")


def verifie_chaine(c_, quoi, textes_boites, textes_fleches):
    """Encadrés centrés sur une même verticale, reliés par des flèches qui descendent du bas de l'un au haut du suivant ; texte de chaque flèche à sa droite."""
    bx_ = sorted([r for r in rectangles(c_) if "rounded corners=4pt" in r[0] and "line width=1pt" in r[0]], key=lambda r: -r[2])
    fl_ = [s for s in segments(c_) if "Stealth[length=2.2mm]" in s[0] and "line width=1.2pt" in s[0]]
    n_b = len(textes_boites)
    ok(len(bx_) == n_b and len({round((r[1] + r[3]) / 2, 3) for r in bx_}) == 1, f"{quoi} : {n_b} encadrés sur une colonne")
    ok(len(fl_) == n_b - 1 == len(textes_fleches), f"{quoi} : une flèche entre deux encadrés qui se suivent")
    for haut_, bas_, tf in zip(bx_, bx_[1:], textes_fleches):
        x = (haut_[1] + haut_[3]) / 2
        ok(sum(1 for s in fl_ if proche(s[1], x) and proche(s[3], x) and proche(s[2], haut_[2] - 0.06) and proche(s[4], bas_[4] + 0.06)) == 1, f"{quoi} : flèche entre deux encadrés")
        nf = noeud(c_, tf)
        ok(proche(nf[1], x + 0.18) and proche(nf[2], (haut_[2] + bas_[4]) / 2) and "anchor=west" in nf[0], f"{quoi} : « {tf} » à droite de sa flèche")
    for r, t_ in zip(bx_, textes_boites):
        n_ = noeud(c_, t_)
        ok(proche(n_[1], (r[1] + r[3]) / 2) and proche(n_[2], (r[2] + r[4]) / 2), f"{quoi} : « {t_} » dans son encadré")


def dans(p, r, marge=0.06):
    return r[1] + marge <= p[0] <= r[3] - marge and r[2] + marge <= p[1] <= r[4] - marge


# --- énoncé 1 : le flacon d'engrais, le bouchon doseur plein, l'arrosoir encore vide avec le repère de 1,5 L
c1 = code.get("engrais-et-arrosoir", "")
ok("fill=cEngrais, line join=round" in c1 and "\\fill[cEau]" not in c1, "énoncé 1 : flacon d’engrais, arrosoir pas encore rempli")
bouchon1 = chemins(c1, "otInk, line width=0.8pt, line join=round")
plein1 = [r for r in rectangles(c1) if r[0] == "cEngrais"]
ok(len(bouchon1) == 1 == len(plein1) and proche(plein1[0][4] - plein1[0][2], (bouchon1[0][0][1] - bouchon1[0][1][1] - 0.12) * 1)
   and proche(plein1[0][1], bouchon1[0][1][0]) and proche(plein1[0][3], bouchon1[0][2][0]), "énoncé 1 : bouchon doseur rempli jusqu’à sa graduation du haut")
arro1 = [r for r in rectangles(c1) if r[0] == "otInk, line width=0.9pt, rounded corners=2pt"]
rep1 = [s for s in segments(c1) if s[0].startswith("otNavy, line width=0.8pt, dash pattern")]
ok(len(arro1) == 1 == len(rep1) and proche(rep1[0][1], arro1[0][1]) and proche(rep1[0][3], arro1[0][3]) and proche(rep1[0][2], rep1[0][4])
   and arro1[0][2] < rep1[0][2] < arro1[0][4], "énoncé 1 : repère de 1,5 L en travers de l’arrosoir")
n1 = noeud(c1, f"${fr(V1_1, 1)}$ L")
ok(rep1 != [] and proche(n1[2], rep1[0][2] + 0.06) and "anchor=south west" in n1[0], "énoncé 1 : 1,5 L écrit sur son repère")

# --- Ex1 Q1 : 300 cases, une par bouchon
c2 = code.get("l-arrosoir-contient-300-bouchons", "")
k2 = cases(c2)
ok(len(k2) == F1 and len({(r[1], r[2]) for r in k2}) == len(k2), "Ex1 Q1 : une case par bouchon, sans doublon")
ok(all(proche(r[3] - r[1], FIG.EX1_CASE) and proche(r[4] - r[2], FIG.EX1_CASE) for r in k2), "Ex1 Q1 : cases carrées, toutes égales")
xs2 = sorted({round(r[1], 3) for r in k2})
ys2 = sorted({round(r[2], 3) for r in k2})
ok(len(xs2) == FIG.EX1_COLS and len(xs2) * len(ys2) == len(k2) and all(proche(b - a, FIG.EX1_CASE) for a, b in zip(xs2, xs2[1:]))
   and all(proche(b - a, FIG.EX1_CASE) for a, b in zip(ys2, ys2[1:])), "Ex1 Q1 : quadrillage complet de 20 colonnes, cases jointives")
vert2 = [r for r in k2 if r[0] == "cEngrais"]
ok(len(vert2) == 1 and all(r[0] in ("cEngrais", "cEau") for r in k2) and xs2 and proche(vert2[0][1], xs2[0]) and proche(vert2[0][2], ys2[-1]),
   "Ex1 Q1 : une seule case verte, le bouchon, en haut à gauche")
cote2 = cotes(c2)
ok(len(cote2) == 1 and xs2 and proche(cote2[0][1], xs2[0]) and proche(cote2[0][3], xs2[-1] + float(FIG.EX1_CASE)) and cote2[0][2] > ys2[-1] + float(FIG.EX1_CASE),
   "Ex1 Q1 : cote de l’arrosoir sur toute la largeur, au-dessus")
ok(proche(noeud(c2, f"arrosoir : $V_1 = {fr(V1m)}$ mL")[2], cote2[0][2] + 0.08 if cote2 else -9), "Ex1 Q1 : volume de l’arrosoir sur sa cote")

# --- Ex1 Q2 : calcul en chaîne
verifie_chaine(code.get("concentration-de-l-eau-d-arrosage", ""), "Ex1 Q2", [f"$C_0 = {fr(C0_1)}$ g/L", f"$C_1 = {fr(C1_1, 2)}$ g/L"], [f"$\\div\\ {fr(F1)}$"])

# --- Ex1 Q3 : les mêmes points d'azote, serrés dans le bouchon, écartés dans l'arrosoir
c4 = code.get("meme-masse-d-azote-0-30-g", "")
fb4 = [r for r in rectangles(c4) if r[0] == "cEngrais!30"]
fa4 = [r for r in rectangles(c4) if r[0] == "cEau"]
corps4 = [r for r in rectangles(c4) if r[0] == "otInk, line width=0.9pt, rounded corners=2pt"]
pts4 = [(x, y) for o, x, y, r in cercles(c4) if o == "cEngrais!80!black"]
ok(len(fb4) == len(fa4) == len(corps4) == 1, "Ex1 Q3 : bouchon rempli et arrosoir rempli d’eau")
if fb4 and fa4 and corps4:
    pb4 = [p for p in pts4 if dans(p, fb4[0])]
    pa4 = [p for p in pts4 if dans(p, fa4[0])]
    ok(len(pb4) == len(pa4) == 6 and len(pts4) == 12, "Ex1 Q3 : les mêmes 6 points d’azote dans le bouchon et dans l’arrosoir")
    ok(proche(fb4[0][4] - fb4[0][2], 0.18 * V0_1), "Ex1 Q3 : bouchon rempli jusqu’à 5 mL")
    ok(proche(fa4[0][1], corps4[0][1]) and proche(fa4[0][3], corps4[0][3]) and proche(fa4[0][2], corps4[0][2]) and fa4[0][4] < corps4[0][4],
       "Ex1 Q3 : l’eau remplit le fond de l’arrosoir, sans déborder")
    if len(pb4) > 1 and len(pa4) > 1:
        def dmin(P):
            return min(math.dist(a, b) for i, a in enumerate(P) for b in P[i + 1:])
        ok(dmin(pa4) > 2 * dmin(pb4), "Ex1 Q3 : points serrés dans le bouchon, écartés dans l’arrosoir")
ok(len([n_ for n_ in noeuds(c4) if n_[3] == f"${fr(m0, 2)}$ g" and "text=otGreenDark" in n_[0]]) == 2, "Ex1 Q3 : 0,30 g écrit deux fois, en vert")

# --- Ex1 Q4 : deux bouchons gradués à l'échelle (0,3 cm par mL), 5 mL et 2,0 mL
c5 = code.get("dose-d-engrais-pour-les-semis", "")
fills5 = sorted([r for r in rectangles(c5) if r[0] == "cEngrais"], key=lambda r: r[1])
ok(len(fills5) == 2 and all(proche((r[4] - r[2]) / float(FIG.EX1_ML), v_) for r, v_ in zip(fills5, (V0_1, V0s))), "Ex1 Q4 : bouchons remplis à l’échelle, 5 mL et 2,0 mL")
outl5 = chemins(c5, "otInk, line width=0.8pt, line join=round")
ok(len(outl5) == 2 and all(proche(p[0][1] - p[1][1], float(FIG.EX1_ML) * V0_1 + 0.12) for p in outl5), "Ex1 Q4 : deux bouchons identiques, gradués jusqu’à 5 mL")
grad5 = [s for s in segments(c5) if s[0] == "otInk, line width=0.5pt" and proche(s[2], s[4])]
for r in fills5:
    ys5 = sorted(s[2] for s in grad5 if proche(s[1], r[3]))
    ok(len(ys5) == V0_1 and all(proche(y_, r[2] + float(FIG.EX1_ML) * (k_ + 1)) for k_, y_ in enumerate(ys5)), "Ex1 Q4 : graduations de 1 à 5 mL, tous les 0,3 cm")
    for k_, y_ in enumerate(ys5):
        ok(any(n_[3] == f"${k_ + 1}$" and proche(n_[2], y_) and n_[1] > r[3] for n_ in noeuds(c5)), f"Ex1 Q4 : graduation {k_ + 1} mL écrite")


# --- énoncé 2 et Ex2 Q3 : la verrerie ; les instruments choisis en vert
def verifie_verrerie(c_, quoi, choix):
    ell = sorted(ellipses(c_), key=lambda e: e[1])
    ok(len(ell) == len(PIP), f"{quoi} : {len(PIP)} pipettes jaugées")
    for e, v_ in zip(ell, PIP):
        lab = [n_ for n_ in noeuds(c_) if n_[3] == f"${fr(v_, 1)}$ mL" and proche(n_[1], e[1])]
        vert = e[0].startswith("otGreenDark")
        ok(len(lab) == 1, f"{quoi} : la pipette de {v_} mL et son volume")
        ok(vert == (("pipette", v_) in choix) and (lab == [] or ("text=otGreenDark" in lab[0][0]) == vert), f"{quoi} : couleur de la pipette de {v_} mL")
    if len(ell) == len(PIP):
        vol = [e[3] ** 2 * e[4] for e in ell]
        ok(all(abs(vol[i] / vol[0] / (PIP[i] / PIP[0]) - 1) < 0.08 for i in range(len(PIP))), f"{quoi} : panses des pipettes proportionnelles à leur volume")
    fio = sorted(fioles(c_, 0.1), key=lambda f_: f_[1])
    ok(len(fio) == len(FIO), f"{quoi} : {len(FIO)} fioles jaugées")
    for f_, v_ in zip(fio, FIO):
        lab = [n_ for n_ in noeuds(c_) if n_[3] == f"${fr(v_, 1)}$ mL" and proche(n_[1], f_[1])]
        vert = f_[0].startswith("otGreenDark")
        ok(len(lab) == 1 and vert == (("fiole", v_) in choix) and ("text=otGreenDark" in lab[0][0]) == vert, f"{quoi} : la fiole de {v_} mL, son volume et sa couleur")
    if len(fio) == 2:
        ok(abs((fio[1][2] / fio[0][2]) ** 3 / (FIO[1] / FIO[0]) - 1) < 0.08, f"{quoi} : panses des fioles proportionnelles à leur volume")
    pieds = sorted([r for r in rectangles(c_) if r[0].endswith("line width=0.7pt, fill=otInk!8")], key=lambda r: r[1])
    ok(len(pieds) == len(EPR_) and all(b[3] - b[1] > a[3] - a[1] for a, b in zip(pieds, pieds[1:])), f"{quoi} : éprouvettes graduées, de la plus petite à la plus grande")
    for r, v_ in zip(pieds, EPR_):
        lab = [n_ for n_ in noeuds(c_) if n_[3] == f"${v_}$ mL" and proche(n_[1], (r[1] + r[3]) / 2)]
        ok(len(lab) == 1 and not r[0].startswith("otGreenDark") and r[0].startswith("otInk!35" if choix else "otInk,"), f"{quoi} : l’éprouvette de {v_} mL")
    autres_ = [o for o, *_ in ell + fio if not o.startswith("otGreenDark")]
    ok(all(o.startswith("otInk!35" if choix else "otInk,") for o in autres_), f"{quoi} : instruments non choisis en gris")
    ok(("text=otMuted," if choix else "text=otInk,") in noeud(c_, "bécher")[0], f"{quoi} : bécher")


verifie_verrerie(code.get("verrerie-disponible", ""), "énoncé 2", set())
verifie_verrerie(code.get("pipette-et-fiole-jaugees-choisies", ""), "Ex2 Q3", {("pipette", V0_2), ("fiole", V1_2)})
c6 = code.get("verrerie-disponible", "")
ok("fill=cBleu, line join=round" in c6 and proche(noeud(c6, f"${fr(C0_2, 1)}$ mg/L")[1], noeud(c6, "solution mère $S_0$")[1]), "énoncé 2 : flacon de solution mère")

# --- Ex2 Q1 : la solution fille, 25 fois plus claire
c7 = code.get("solution-mere-et-solution-fille-de-bleu", "")
teinte7 = re.findall(r"\\fill\[cBleu!(\d+(?:\.\d+)?)\]", c7)
ok(len(teinte7) == 1 and F(teinte7[0]) * F2 == 100, "Ex2 Q1 : teinte de la solution fille 25 fois plus claire que la solution mère")
ok("fill=cBleu, line join=round" in c7 and len(fioles(c7, 0.12)) == 1, "Ex2 Q1 : solution mère en bleu plein, solution fille dans une fiole jaugée")
fl7 = [s for s in segments(c7) if s[0].startswith("otOrange, line width=1.2pt")]
ok(len(fl7) == 1 and fl7[0][1] < fl7[0][3] and proche(fl7[0][2], fl7[0][4]) and fioles(c7, 0.12) != [] and fl7[0][3] < fioles(c7, 0.12)[0][1],
   "Ex2 Q1 : flèche de la solution mère vers la solution fille")

# --- Ex2 Q2 : 25 cases de 10,0 mL, la première est le prélèvement
c8 = code.get("prelever-10-0-ml-pour-la-fiole-de-250-ml", "")
k8 = sorted(cases(c8), key=lambda r: r[1])
ok(len(k8) == V1_2 / V0_2 and all(proche(r[3] - r[1], FIG.EX2_CASE) and proche(r[4] - r[2], FIG.EX2_CASE) for r in k8) and len({round(r[2], 3) for r in k8}) == 1
   and all(proche(b[1], a[3]) for a, b in zip(k8, k8[1:])), "Ex2 Q2 : 25 cases de 10,0 mL, jointives sur une ligne")
ok(k8 != [] and k8[0][0] == "cBleu!70" and all(r[0] == "cEau" for r in k8[1:]), "Ex2 Q2 : seule la première case est le prélèvement de S0")
cote8 = cotes(c8)
ok(len(cote8) == 1 and k8 != [] and proche(cote8[0][1], k8[0][1]) and proche(cote8[0][3], k8[-1][3]) and cote8[0][2] > k8[0][4], "Ex2 Q2 : la cote de la fiole couvre les 25 cases")
fl8 = [s for s in segments(c8) if s[0].startswith("otNavy, line width=1.0pt") and "Stealth" in s[0]]
ok(len(fl8) == 1 and k8 != [] and proche(fl8[0][1], (k8[0][1] + k8[0][3]) / 2) and proche(fl8[0][3], fl8[0][1]) and fl8[0][2] < fl8[0][4] < k8[0][2],
   "Ex2 Q2 : la flèche du prélèvement monte vers la première case")

# --- Ex2 Q4 : le protocole dans l'ordre
c10 = code.get("protocole-de-dilution-dans-l-ordre", "")
bx10 = sorted([r for r in rectangles(c10) if "rounded corners=4pt" in r[0]], key=lambda r: -r[2])
let10 = sorted([n_ for n_ in noeuds(c10) if n_[3].startswith("\\otMedium ")], key=lambda n_: -n_[2])
ok(len(bx10) == 6 and [n_[3].split()[-1] for n_ in let10] == ORDRE, "Ex2 Q4 : six encadrés, lettres D, B, F, E, A, C de haut en bas")
RESUME = {"D": "verser un peu de $S_0$ dans un bécher", "B": f"prélever ${fr(V0_2, 1)}$ mL à la pipette jaugée", "F": f"verser dans la fiole de ${fr(V1_2, 1)}$ mL",
          "E": "eau distillée aux trois quarts, agiter", "A": "compléter jusqu’au trait de jauge", "C": "boucher, retourner plusieurs fois"}
for k_, (r, n_) in enumerate(zip(bx10, let10)):
    lettre = n_[3].split()[-1]
    coul = "otNavy" if k_ < 3 else "otGreenDark"
    ok(proche(n_[2], (r[2] + r[4]) / 2) and r[1] < n_[1] < r[3] and r[0].startswith(coul) and f"text={coul}" in n_[0], f"Ex2 Q4 : lettre {lettre} dans son encadré, de sa couleur")
    ok(any(t_[3] == RESUME.get(lettre) and proche(t_[2], n_[2]) and r[1] < t_[1] < r[3] for t_ in noeuds(c10)), f"Ex2 Q4 : texte de l’étape {lettre}")
fl10 = [s for s in segments(c10) if "Stealth" in s[0]]
ok(len(fl10) == 5 and all(sum(1 for s in fl10 if proche(s[1], s[3]) and r1[2] > s[2] > s[4] > r2[4] and s[2] - s[4] > 0.2) == 1 for r1, r2 in zip(bx10, bx10[1:])),
   "Ex2 Q4 : une flèche entre deux étapes qui se suivent")

# --- énoncé 3 : six fioles, seule S0 remplie, une flèche de 10,0 mL de chaque fiole vers la suivante
c11 = code.get("dilutions-successives-de-fluoresceine", "")
fio11 = sorted(fioles(c11, 0.08), key=lambda f_: f_[1])
ok(len(fio11) == N3 + 1 and len({round(f_[2], 3) for f_ in fio11}) == 1 and len({round(b[1] - a[1], 3) for a, b in zip(fio11, fio11[1:])}) == 1,
   "énoncé 3 : six fioles jaugées identiques, régulièrement espacées")
remp11 = re.findall(rf"\\clip [^;]*;\\fill\[(\w+)\] \(({NBC}),{NBC}\) rectangle \(({NBC}),{NBC}\);", c11)
ok(len(remp11) == 1 and remp11[0][0] == "cFluo" and fio11 != [] and proche((float(remp11[0][1]) + float(remp11[0][2])) / 2, fio11[0][1]), "énoncé 3 : seule S0 est remplie, en vert")
arcs11 = [(float(a), float(b)) for a, b in re.findall(rf"\\draw\[otInk!70, line width=0\.9pt, -\{{Stealth\[length=2mm\]\}}\] \(({NBC}),{NBC}\) \.\. controls \({NBC},{NBC}\) "
                                                    rf"and \({NBC},{NBC}\) \.\. \(({NBC}),{NBC}\);", c11)]
ok(len(arcs11) == N3 and len(fio11) == N3 + 1 and all(proche(a, fio11[k_][1] + 0.12) and proche(b, fio11[k_ + 1][1] - 0.12) for k_, (a, b) in enumerate(arcs11)),
   "énoncé 3 : une flèche de chaque fiole vers la suivante")
for k_ in range(N3 + 1):
    ok(len(fio11) == N3 + 1 and proche(noeud(c11, f"$S_{k_}$")[1], fio11[k_][1]), f"énoncé 3 : nom de S{k_} sous sa fiole")
ok(sum(1 for n_ in noeuds(c11) if n_[3] == f"${fr(VP3, 1)}$ mL") == N3, "énoncé 3 : 10,0 mL sur chaque flèche")

# --- Ex3 Q1 : une colonne de 10 cases de 10,0 mL, celle du bas contient S0
c12 = code.get("premiere-dilution-au-dixieme", "")
k12 = sorted(cases(c12), key=lambda r: r[2])
ok(len(k12) == F3 and all(proche(r[4] - r[2], FIG.EX3_CASE) and proche(r[3] - r[1], 2 * FIG.EX3_CASE) for r in k12) and len({round(r[1], 3) for r in k12}) == 1
   and all(proche(b[2], a[4]) for a, b in zip(k12, k12[1:])), "Ex3 Q1 : 10 cases égales et jointives, une par 10,0 mL")
ok(k12 != [] and k12[0][0] == "cFluo" and all(r[0] == "cEau" for r in k12[1:]), "Ex3 Q1 : seule la case du bas contient S0")
cote12 = cotes(c12)
ok(len(cote12) == 1 and k12 != [] and proche(cote12[0][2], k12[0][2]) and proche(cote12[0][4], k12[-1][4]) and cote12[0][1] > k12[0][3],
   "Ex3 Q1 : la cote de la fiole couvre les 10 cases")

# --- Ex3 Q2 : l'échelle des puissances de 10 (1,2 cm par facteur 10) ; S0 à S3 à leur concentration
c13 = code.get("facteur-de-dilution-1-000", "")
ticks13 = sorted([s for s in segments(c13) if s[0] == "otInk, line width=0.7pt" and proche(s[2], s[4])], key=lambda s: s[2])
ok(len(ticks13) == 4 and all(proche(b[2] - a[2], FIG.EX3_LOG) for a, b in zip(ticks13, ticks13[1:])), "Ex3 Q2 : graduations régulières, 1,2 cm par facteur 10")
for p_, s in enumerate(ticks13):
    ok([n_[3] for n_ in noeuds(c13) if proche(n_[2], s[2]) and "anchor=east" in n_[0]] == [f"${fr(10 ** p_)}$"], f"Ex3 Q2 : graduation {10 ** p_} mg/L")
marches = sorted([s for s in segments(c13) if s[0] == "cFluo!70!black, line width=1.6pt"], key=lambda s: s[1])
ok(len(marches) == 4 and len(ticks13) == 4, "Ex3 Q2 : quatre marches, S0 à S3")
for j_, s in enumerate(marches[:4]):
    y_att = ticks13[0][2] + float(FIG.EX3_LOG) * (3 - j_) if ticks13 else -9
    ok(C3[j_] == F(10) ** (3 - j_) and proche(s[2], y_att) and proche(s[4], y_att), f"Ex3 Q2 : S{j_} à {C3[j_]} mg/L sur l’échelle")
    n_ = noeud(c13, f"$S_{j_}$")
    ok(proche(n_[1], (s[1] + s[3]) / 2) and n_[2] > s[2], f"Ex3 Q2 : nom de S{j_} au-dessus de sa marche")
fl13 = [s for s in segments(c13) if s[0].startswith("otOrange")]
ok(len(fl13) == 3 and len(marches) == 4 and all(any(m1[3] < s[1] < s[3] < m2[1] and s[2] > s[4] for s in fl13) for m1, m2 in zip(marches, marches[1:])),
   "Ex3 Q2 : une flèche « ÷ 10 » descend d’une marche à la suivante")

# --- Ex3 Q3 : barres à l'échelle (5 cm par mL)
c14 = code.get("prelevement-direct-trop-petit", "")
b14 = sorted([r for r in rectangles(c14) if r[0].startswith("otInk, line width=0.7pt, fill=")], key=lambda r: -r[2])
ok(len(b14) == 3 and all(proche((r[3] - r[1]) / float(FIG.EX3_ML), v_, 0.001) for r, v_ in zip(b14, (pmin3, Vd3, goutte3))) and len({round(r[1], 3) for r in b14}) == 1,
   "Ex3 Q3 : barres à l’échelle (5 cm par mL), alignées à gauche")
ok([r[0].split("fill=")[1] for r in b14] == ["otInk!35", "cFluo", "cEau"], "Ex3 Q3 : couleurs des barres")

# --- Ex3 Q4 : axe des concentrations (1,6 cm par facteur 10), seuil de visibilité, couleur des points
c15 = code.get("seuil-de-visibilite-de-la-fluoresceine", "")
axe15 = [s for s in segments(c15) if s[0] == "otInk, line width=0.9pt" and proche(s[2], s[4])]
pts15 = sorted([(o, x, y) for o, x, y, r in cercles(c15) if proche(r, 0.09)], key=lambda p: p[1])
ok(len(axe15) == 1 and len(pts15) == N3, "Ex3 Q4 : un axe et cinq solutions")
if axe15 and len(pts15) == N3:
    def gx15(c_):
        return pts15[0][1] + float(FIG.EX3_LOG4) * (math.log10(C3[1]) - math.log10(c_))
    for j_, (o, x, y) in enumerate(pts15, 1):
        vis = C3[j_] >= seuil3
        ok(proche(x, gx15(C3[j_])) and proche(y, axe15[0][2]) and axe15[0][1] < x < axe15[0][3], f"Ex3 Q4 : S{j_} à sa concentration sur l’axe")
        ok(o == ("cFluo!70!black" if vis else "otInk!35"), f"Ex3 Q4 : S{j_} {'colorée' if vis else 'grise'}")
        d_ = {1: 0, 2: 1, 3: 2, 4: 3, 5: 4}[j_]
        ok(any(n_[3] == f"${fr(C3[j_], d_)}$" and proche(n_[1], x) and n_[2] < y for n_ in noeuds(c15)), f"Ex3 Q4 : concentration de S{j_} sous son point")
        ok(proche(noeud(c15, f"$S_{j_}$")[1], x), f"Ex3 Q4 : nom de S{j_} au-dessus de son point")
    seuil15 = [s for s in segments(c15) if s[0].startswith("otOrange, line width=1.2pt, dash pattern")]
    ok(len(seuil15) == 1 and proche(seuil15[0][1], gx15(seuil3)) and proche(seuil15[0][3], seuil15[0][1]) and seuil15[0][2] < axe15[0][2] < seuil15[0][4],
       "Ex3 Q4 : seuil de 0,020 mg/L à sa place sur l’axe")
    zone15 = [r for r in rectangles(c15) if r[0] == "cFluo!15"]
    ok(len(zone15) == 1 and proche(zone15[0][3], gx15(seuil3)) and zone15[0][1] < pts15[0][1], "Ex3 Q4 : zone « couleur visible » jusqu’au seuil")

# --- énoncé 4 : la fontaine ; le sirop arrive du carton, l'eau gazeuse de la bouteille, la tête verse dans le gobelet
c16 = code.get("fontaine-a-soda", "")
carton = [r for r in rectangles(c16) if r[0] == "otInk, line width=0.9pt, fill=cCarton"]
tete = [r for r in rectangles(c16) if r[0] == "otInk, line width=0.9pt, fill=otInk!15, rounded corners=3pt"]
bouteille = [r for r in rectangles(c16) if r[0] == "otInk, line width=0.9pt, fill=cEau, rounded corners=6pt"]
capsule = [r for r in rectangles(c16) if r[0] == "otInk, line width=0.9pt, fill=otInk!25"]
sirop = chemins(c16, "cSirop, line width=1.6pt, rounded corners=8pt")
eau = chemins(c16, "otNavy!70, line width=1.6pt, rounded corners=8pt")
ok(len(carton) == len(tete) == len(bouteille) == len(capsule) == len(sirop) == len(eau) == 1, "énoncé 4 : carton, tête, bouteille et deux tuyaux")
if carton and tete and bouteille and capsule and sirop and eau:
    ok(proche(sirop[0][0][1], carton[0][4]) and carton[0][1] < sirop[0][0][0] < carton[0][3] and proche(sirop[0][-1][0], tete[0][1])
       and tete[0][2] < sirop[0][-1][1] < tete[0][4], "énoncé 4 : le tuyau du sirop va du carton à la tête")
    ok(proche(eau[0][0][1], capsule[0][4]) and capsule[0][1] < eau[0][0][0] < capsule[0][3] and proche(eau[0][-1][0], tete[0][3])
       and tete[0][2] < eau[0][-1][1] < tete[0][4], "énoncé 4 : le tuyau de l’eau gazeuse va de la bouteille à la tête")
    n_s, n_e = noeud(c16, f"${fr(vs4)}$ volume"), noeud(c16, f"${fr(ve4)}$ volumes")
    ok(carton[0][3] < n_s[1] < tete[0][1] and tete[0][3] < n_e[1] < bouteille[0][1] and "text=otOrange!75!black" in n_s[0] and "text=otNavy" in n_e[0],
       "énoncé 4 : 1 volume sur le tuyau du sirop, 5 volumes sur celui de l’eau gazeuse")
    gob16 = re.findall(rf"\\draw\[otInk, line width=0\.9pt, fill=cSirop!25\] \(({NBC}),({NBC})\) -- \(({NBC}),{NBC}\) -- \({NBC},({NBC})\)", c16)
    ok(len(gob16) == 1 and float(gob16[0][0]) < (tete[0][1] + tete[0][3]) / 2 < float(gob16[0][2]) and float(gob16[0][3]) < tete[0][2], "énoncé 4 : le gobelet sous la tête")

# --- Ex4 Q1 et Q4 : bandes de volumes, une case de sirop puis l'eau gazeuse


def bande(c_, quoi, n_sirop, n_eau, larg):
    k_ = sorted(cases(c_), key=lambda r: r[1])
    ok(len(k_) == n_sirop + n_eau and [r[0] for r in k_] == ["cSirop"] * int(n_sirop) + ["cEau"] * int(n_eau), f"{quoi} : {n_sirop} case de sirop puis {n_eau} cases d’eau gazeuse")
    ok(all(proche(r[3] - r[1], larg) for r in k_) and all(proche(b[1], a[3]) for a, b in zip(k_, k_[1:])) and len({(round(r[2], 3), round(r[4], 3)) for r in k_}) == 1,
       f"{quoi} : cases égales et jointives")
    co = cotes(c_)
    ok(len(co) == 1 and k_ != [] and proche(co[0][1], k_[0][1]) and proche(co[0][3], k_[-1][3]) and co[0][2] > k_[0][4], f"{quoi} : la cote du soda couvre toutes les cases")


bande(code.get("un-volume-de-sirop-pour-six-de-soda", ""), "Ex4 Q1", vs4, ve4, FIG.EX4_VOL)
bande(code.get("neuf-volumes-pour-un-soda-a-70-g-l", ""), "Ex4 Q4", vs4, eau42, FIG.EX4_VOL4)
verifie_chaine(code.get("concentration-du-soda-105-g-l", ""), "Ex4 Q2", [f"sirop : ${fr(cs4)}$ g/L", f"soda : ${fr(C4)}$ g/L"], [f"$\\div\\ {fr(F4)}$"])

# --- Ex4 Q3 : barres à l'échelle (0,12 cm par gramme), repère du gobelet prolongé jusqu'à la barre de l'OMS
c19 = code.get("sucres-d-un-gobelet-42-g", "")
b19 = sorted([r for r in rectangles(c19) if r[0].startswith("otInk, line width=0.7pt, fill=")], key=lambda r: -r[2])
ok(len(b19) == 2 and all(proche((r[3] - r[1]) / float(FIG.EX4_G), v_, 0.03) for r, v_ in zip(b19, (m4, oms4))) and len({round(r[1], 3) for r in b19}) == 1,
   "Ex4 Q3 : barres à l’échelle (0,12 cm par gramme), alignées à gauche")
dash19 = [s for s in segments(c19) if s[0].startswith("otOrange, line width=1.1pt, dash")]
ok(len(dash19) == 1 and len(b19) == 2 and proche(dash19[0][1], b19[0][3]) and proche(dash19[0][3], b19[0][3]) and dash19[0][2] < b19[1][2] and dash19[0][4] > b19[0][4],
   "Ex4 Q3 : le bout de la barre du gobelet prolongé jusqu’à celle de l’OMS")

# --- carte : une fiole jaugée et une pipette jaugée ; les titres des exercices
c21 = code.get("carte-exercices-dilution", "")
ok(len(fioles(c21, 0.1)) == 1 and len(ellipses(c21)) == 1 and "\\fill[cBleu!30]" in c21, "carte : une fiole jaugée remplie et une pipette jaugée")
ok([th.strip() if k != "4" else f"Type bac : {th.strip()[0].lower()}{th.strip()[1:]}" for k, th in re.findall(r"^\| (\d) \| ([^|]+) \| [^|]+ \|$", CORPS, re.M)]
   == TEXTES["carte-exercices-dilution"][2:6], "carte : titres des exercices")
# une couleur par espèce : azote en vert, bleu de méthylène en bleu, fluorescéine en vert fluo, sirop en brun, eau en bleu clair
for nom, c_ in code.items():
    for coul_ in re.findall(r"fill=(c[A-Z][a-z]+)", c_) + re.findall(r"\\fill\[(c[A-Z][a-z]+)", c_):
        ok(coul_ in {"cEngrais", "cEau", "cBleu", "cFluo", "cSirop", "cCarton"}, f"{nom} : couleur inconnue {coul_}")
    ex_ = noms_fig.index(nom) // 5 + 1 if nom != "carte-exercices-dilution" else 0          # cinq figures par exercice, puis la carte
    propres_ = {1: {"cEngrais"}, 2: {"cBleu"}, 3: {"cFluo"}, 4: {"cSirop", "cCarton"}}
    for e_, cs_ in propres_.items():
        if ex_ and e_ != ex_:
            ok(not any(re.search(rf"\b{c__}\b", c_) for c__ in cs_), f"{nom} : couleur d’un autre exercice")


# --- descriptions des images (exactes)
ALTS_ATTENDUS = [
    "Un flacon d’engrais liquide dont l’étiquette indique azote : 60 g/L, un bouchon doseur de 5 mL rempli d’engrais et une flèche verser vers l’arrosoir ; sur l’arrosoir, "
    "un trait en pointillés marque 1,5 L : compléter avec de l’eau jusqu’à 1,5 L",
    "Un quadrillage de 300 cases, 20 colonnes et 15 lignes, représente l’arrosoir : V₁ = 1 500 mL ; une case de 5 mL, en vert, est le bouchon d’engrais ; "
    "F = V₁ / V₀ = 1 500 / 5 = 300 : l’arrosoir contient 300 bouchons",
    "Calcul en chaîne : C₀ = 60 g/L, divisée par 300, donne C₁ = 0,20 g/L ; 60 ÷ 300 = 0,20 et 0,20 g/L = 200 mg/L",
    "À gauche, le bouchon de 5 mL avec 6 points serrés : 0,30 g d’azote ; à droite, l’arrosoir de 1,5 L avec les 6 mêmes points écartés : 0,30 g ; "
    "60 × 0,005 = 0,30 g et 0,20 × 1,5 = 0,30 g : même masse d’azote, plus d’eau",
    "Deux bouchons doseurs gradués de 1 à 5 mL, à la même échelle : pour les plantes vertes, rempli jusqu’à 5 mL ; pour les semis, rempli jusqu’à 2,0 mL ; "
    "V₀ = 0,080 × 1,5 / 60 = 0,002 L, donc V₀ = 2,0 mL, et F = 60 ÷ 0,080 = 750",
    "La verrerie disponible : le flacon de solution mère S₀ à 60,0 mg/L, des éprouvettes graduées de 10 mL et de 250 mL, un bécher, des pipettes jaugées de 5,0 mL, "
    "10,0 mL et 20,0 mL et des fioles jaugées de 100,0 mL et de 250,0 mL",
    "À gauche, le flacon de solution mère S₀, bleu foncé, C₀ = 60,0 mg/L ; une flèche, divisée par 25,0, mène à la fiole de solution fille S₁, bleu très pâle, "
    "C₁ = 2,40 mg/L ; F = C₀ / C₁ = 60,0 / 2,40 = 25,0 : 25 fois moins de colorant par litre",
    "La fiole jaugée, V₁ = 250,0 mL, représentée par une bande de 25 cases de 10,0 mL ; la première case, en bleu, est le prélèvement V₀ = 10,0 mL de S₀ ; "
    "V₀ = V₁ / F = 250,0 / 25,0 = 10,0 mL ; masse : 60,0 × 0,0100 = 0,600 mg",
    "Parmi la verrerie disponible, en vert, la pipette jaugée de 10,0 mL pour prélever et la fiole jaugée de 250,0 mL pour préparer la solution fille ; les éprouvettes "
    "graduées, le bécher, les pipettes de 5,0 mL et de 20,0 mL et la fiole de 100,0 mL sont en gris",
    "Le protocole dans l’ordre, six encadrés reliés par des flèches : D, verser un peu de S₀ dans un bécher ; B, prélever 10,0 mL à la pipette jaugée ; F, verser dans "
    "la fiole de 250,0 mL ; puis, en vert pour la dilution, E, eau distillée aux trois quarts, agiter ; A, compléter jusqu’au trait de jauge ; C, boucher, retourner "
    "plusieurs fois",
    "Six fioles jaugées alignées, de S₀ à S₅ ; S₀, verte, contient la fluorescéine à 1,00 g/L ; une flèche de 10,0 mL va de chaque fiole à la suivante ; chaque fiole "
    "jaugée : 100,0 mL",
    "Une colonne de 10 cases représente la fiole de 100,0 mL : la case du bas, verte, contient 10,0 mL de S₀, les 9 autres de l’eau distillée ; F = 100,0 ÷ 10,0 = 10,0 "
    "et C₁ = 1 000 ÷ 10,0 = 100 mg/L",
    "Un axe gradué en puissances de 10, de 1 à 1 000 mg/L : S₀ à 1 000, S₁ à 100, S₂ à 10 et S₃ à 1, chaque marche marquée divisée par 10 ; 10 × 10 × 10 = 1 000 et "
    "C₃ = 1 000 ÷ 1 000 = 1,00 mg/L",
    "Trois barres à la même échelle : la plus petite pipette jaugée, 1,0 mL ; le prélèvement direct, 0,100 mL, dix fois plus court ; une goutte, environ 0,05 mL ; "
    "100,0 ÷ 1 000 = 0,100 mL et 1,0 ÷ 0,100 = 10 : dix fois trop petit",
    "Un axe des concentrations en mg/L, gradué en puissances de 10 : S₁ à 100, S₂ à 10,0, S₃ à 1,00 et S₄ à 0,100 dans la zone couleur visible, S₅ à 0,0100 au-delà "
    "du seuil de 0,020 mg/L ; 0,100 ≥ 0,020 : S₄ encore colorée ; 0,0100 < 0,020 : S₅ paraît incolore",
    "Une fontaine à soda : un tuyau amène 1 volume de sirop concentré depuis un carton, un autre 5 volumes d’eau gazeuse depuis une bouteille ; la tête de la fontaine "
    "les mélange et remplit un gobelet",
    "Une bande de 6 cases égales, le soda : V₁ = 6 volumes ; la première case est 1 volume de sirop, les 5 autres sont 5 volumes d’eau gazeuse ; F = V₁ / V₀ = 6 / 1 = 6 "
    "et 1 + 5 = 6 volumes de soda",
    "Calcul en chaîne : sirop à 630 g/L, divisé par 6, donne le soda à 105 g/L ; 630 ÷ 6 = 105",
    "Deux barres à la même échelle : un gobelet de 400 mL contient 42 g de sucres ; le repère de l’OMS vaut 50 g par jour, une barre un peu plus longue ; "
    "105 × 0,400 = 42 g et 42 ÷ 50 = 0,84, soit 84 %",
    "Une bande de 9 cases égales, le soda à 70 g/L : 1 volume de sirop puis 8 volumes d’eau gazeuse ; F = 630 ÷ 70 = 9 et 9 − 1 = 8 volumes d’eau gazeuse",
    "Aperçu : exercices corrigés sur la dilution en Seconde, avec une fiole jaugée et une pipette jaugée",
]
ok([f["alt"] for f in INFO["figures"]] == ALTS_ATTENDUS, "descriptions des images ≠ attendues")


def txt(x, d=None):
    return fr(x, d).replace("\\,", " ").replace("{,}", ",")


ok(f"F = V₁ / V₀ = {txt(V1m)} / {txt(V0_1)} = {txt(F1)}" in ALTS_ATTENDUS[1] and f"Un quadrillage de {txt(F1)} cases, {FIG.EX1_COLS} colonnes et "
   f"{txt(F1 / FIG.EX1_COLS)} lignes" in ALTS_ATTENDUS[1] and f"{txt(C0_1)} × {txt(V0L, 3)} = {txt(m0, 2)} g" in ALTS_ATTENDUS[3]
   and f"F = C₀ / C₁ = {txt(C0_2, 1)} / {txt(C1_2, 2)} = {txt(F2, 1)}" in ALTS_ATTENDUS[6] and f"bande de {txt(F2)} cases de {txt(V0_2, 1)} mL" in ALTS_ATTENDUS[7]
   and f"Une colonne de {txt(F3)} cases" in ALTS_ATTENDUS[11] and f"{txt(cs4)} ÷ {txt(F4)} = {txt(C4)}" in ALTS_ATTENDUS[17]
   and f"{txt(C4)} × {txt(gobL4, 3)} = {txt(m4)} g" in ALTS_ATTENDUS[18] and f"Une bande de {txt(F42)} cases égales" in ALTS_ATTENDUS[19],
   "descriptions : valeurs recalculées")
FAQ_ATTENDUE = [
    ["Comment calculer un facteur de dilution ?",
     "On divise la concentration de la solution mère par celle de la solution fille, ou le volume final de la solution fille par le volume prélevé de solution mère : "
     "F = C0 / C1 = V1 / V0. F n’a pas d’unité et il est plus grand que 1. Avec 25,0 mL de solution mère complétés à 500,0 mL, F = 500,0 / 25,0 = 20 : la solution "
     "fille est 20 fois moins concentrée."],
    ["Quelle est la différence entre une dissolution et une dilution ?",
     "Une dissolution part d’un soluté pur, que l’on disperse dans un solvant ; une dilution part d’une solution déjà prête, à laquelle on ajoute du solvant. Pour "
     "préparer 200,0 mL d’une solution à 3,0 g/L, une dissolution demande de peser 3,0 × 0,2000 = 0,60 g de soluté ; une dilution d’une solution à 30 g/L demande "
     "d’en prélever 200,0 / 10 = 20,0 mL."],
    ["La masse de soluté change-t-elle pendant une dilution ?",
     "Non : on n’ajoute que du solvant, et tout le soluté prélevé se retrouve dans la solution fille. C’est pourquoi C0 × V0 = C1 × V1. Avec 40,0 mL d’une solution "
     "à 4,0 g/L, on prélève 4,0 × 0,0400 = 0,16 g de soluté ; complétés à 200,0 mL, ces 0,16 g donnent une concentration de 0,16 / 0,2000 = 0,80 g/L."],
    ["Comment diluer une solution 10 fois ?",
     "On prélève un volume de solution mère avec une pipette jaugée, puis on le complète avec de l’eau distillée, dans une fiole jaugée, jusqu’à un volume 10 fois "
     "plus grand. Avec 20,0 mL complétés à 200,0 mL, F = 200,0 / 20,0 = 10 : une solution à 7,5 g/L devient une solution à 7,5 / 10 = 0,75 g/L."],
    ["Pourquoi utilise-t-on une pipette jaugée et une fiole jaugée ?",
     "Parce que ce sont les instruments les plus précis pour un volume donné : la pipette jaugée délivre exactement son volume, la fiole jaugée contient exactement "
     "le sien quand le liquide atteint le trait de jauge. Avec une éprouvette, une erreur de lecture de 1 mL sur 20 mL prélevés fausse déjà la concentration de "
     "1 / 20 = 0,05, soit 5 %."],
    ["Une dilution peut-elle augmenter la concentration ?",
     "Non : ajouter du solvant augmente le volume sans ajouter de soluté, donc la concentration diminue toujours et le facteur de dilution est plus grand que 1. Pour "
     "concentrer une solution, il faut au contraire évaporer une partie du solvant : 2,0 L d’une solution à 5,0 g/L réduits à 0,50 L passent à 5,0 × 2,0 / 0,50 "
     "= 20 g/L."],
]
ok(INFO["faq"] == FAQ_ATTENDUE, "FAQ ≠ attendue")
PLAT = re.sub(r"\\[,;]", " ", CORPS.replace("{,}", ",")).replace("$", "")
# exemples de la FAQ absents des exercices (le 20,0 mL de la FAQ est aussi une pipette du commerce, listée dans l'exercice 2)
for deja in ("25,0 mL", "500,0 mL", "200,0 mL", "3,0 g/L", "0,60 g", "30 g/L", "40,0 mL", "4,0 g/L", "0,16 g", "0,80 g/L", "7,5 g/L", "0,75 g/L", "20 mL",
             "2,0 L", "5,0 g/L", "0,50 L", "20 g/L", "0,2000", "0,0400"):
    ok(not re.search(rf"(?<![\w,]){re.escape(deja)}(?![\w/])", PLAT), f"exemple de la FAQ repris dans les exercices : {deja}")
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
ok(INFO["niveaux"] == ["Lycée"] and INFO["theme"] == "Seconde · Dilution" and INFO.get("section") == "seconde" and "chapitresLies" not in INFO
   and "anciennesAdresses" not in INFO, "niveau, thème et classe")
ok(ICI.parent.name == "exercices-corriges-physique-chimie" and INFO["slug"] == SLUG == "dilution-seconde" and INFO["titreCourt"] == "Dilution", "rubrique, adresse et titre court")
ok(INFO["titre"] == "Dilution : exercices corrigés (Seconde)" and "brevet" not in TEXTE.lower(), "titre ; pas de brevet au lycée")
ok(INFO["titreSeo"] == "Dilution : exercices corrigés 2de, facteur de dilution", "titre pour les moteurs de recherche")
ok(INFO["chapo"] == "Calculer un facteur de dilution et la concentration d’une solution fille, trouver le volume de solution mère à prélever, choisir la pipette et "
   "la fiole jaugées, remettre un protocole dans l’ordre, enchaîner des dilutions successives, puis un exercice type bac sur une fontaine à soda : 4 exercices de "
   "chimie de Seconde corrigés pas à pas, avec un schéma à chaque question." and INFO["resume"] == "4 exercices : facteur de dilution, volume à prélever, protocole, "
   "type bac", "chapeau et résumé")
ok(INFO["description"] == "4 exercices corrigés sur la dilution en Seconde : facteur de dilution, volume de solution mère à prélever, protocole avec pipette et fiole "
   "jaugées, type bac.", "description")
ok(INFO["ordre"] == 12 and INFO["vignette"] == "carte-exercices-dilution", "ordre et vignette")
ordres = {json.loads(p_.read_text(encoding="utf-8").split("\n---\n")[0].removeprefix("---\n")).get("ordre")
          for p_ in (FRONT / "contenu" / "exercices-corriges-physique-chimie").glob("*/formulaire.md") if p_.parent.name != SLUG}
ok(INFO["ordre"] not in ordres, f"ordre déjà pris par une autre page ({sorted(o for o in ordres if o is not None)})")
ok(len(INFO["motsCles"]) == len(set(INFO["motsCles"])) >= 10 and INFO["motsCles"][0] == "exercices corrigés dilution"
   and {"facteur de dilution", "protocole de dilution", "solution mère et solution fille"} <= set(INFO["motsCles"]), "mots-clés")
ok("Les exercices vont du **facteur de dilution** au **protocole complet** : l’engrais d’un arrosoir, une solution de bleu de méthylène préparée au laboratoire, "
   "des dilutions successives de fluorescéine puis, pour finir, un exercice type bac sur une fontaine à soda, qui rassemble tout." in CORPS
   and "les volumes et les concentrations **dans les mêmes unités**" in CORPS, "conseils de l’introduction")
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
THEMES = ["*Facteur de dilution, concentration de la solution fille, conservation de la masse · Facile · 15 minutes*",
          "*Facteur de dilution, volume à prélever, verrerie, protocole · Moyen · 25 minutes*",
          "*Facteur de dilution, dilutions successives, puissances de 10 · Moyen · 25 minutes*",
          "*Facteur de dilution, concentration en masse, masse de soluté · Type bac · 35 minutes*"]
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
ok(INFO["liees"] == ["physique-chimie/quantite-de-matiere-concentration", "exercices-corriges-physique-chimie/quantite-de-matiere-seconde",
                     "exercices-corriges-physique-chimie/masse-volumique-4e", "physique-chimie/unites-si-constantes-physiques",
                     "exercices-corriges-physique-chimie/loi-de-beer-lambert-premiere"], "pages liées")
for chemin in INFO["liees"]:
    ok((FRONT / "contenu" / chemin / "formulaire.md").exists(), f"page liée introuvable : {chemin}")
qmc = (FRONT / "contenu" / "physique-chimie" / "quantite-de-matiere-concentration" / "formulaire.md").read_text(encoding="utf-8")
retour = json.loads(qmc.split("\n---\n")[0].removeprefix("---\n"))
ok(f"exercices-corriges-physique-chimie/{SLUG}" in retour.get("liees", []), "lien retour absent : formulaire de la quantité de matière et de la concentration")
partie_iii = qmc.split("## III. Préparer une solution : dissolution et dilution {Lycée}", 1)[-1].split("## IV.", 1)[0]
ok(f"Pour s’entraîner, les [exercices corrigés sur la dilution en Seconde](/ressources-gratuites/exercices-corriges-physique-chimie/{SLUG}/) calculent un facteur de "
   "dilution et un volume à prélever, choisissent la verrerie et remettent un protocole dans l’ordre, jusqu’à un exercice type bac." in partie_iii
   and "## III. Préparer une solution" in qmc and qmc.count(f"/exercices-corriges-physique-chimie/{SLUG}/") == 1,
   "lien dans le texte absent : partie III du formulaire de la quantité de matière")
for lien in re.findall(r"\]\((/ressources-gratuites/[^)]*)\)", CORPS):
    ok(lien.endswith("/"), f"lien sans « / » final : {lien}")
    ok((FRONT / "contenu" / lien.removeprefix("/ressources-gratuites/").strip("/") / "formulaire.md").exists(), f"lien mort : {lien}")
ok(len(re.findall(r"\]\((/ressources-gratuites/[^)]*)\)", CORPS)) == 3, "trois liens dans le texte")
ok("Les [exercices corrigés sur la loi de Beer-Lambert](/ressources-gratuites/exercices-corriges-physique-chimie/loi-de-beer-lambert-premiere/) se servent de la dilution "
   "pour ramener une solution trop absorbante dans le domaine de mesure du spectrophotomètre, puis pour préparer une gamme étalon." in CORPS,
   "lien vers les exercices corrigés sur la loi de Beer-Lambert")
# redirection de l'ancien chapitre « solutions aqueuses » (Seconde) (retraits.mjs)
retraits = (FRONT / "scripts" / "ressources" / "retraits.mjs").read_text(encoding="utf-8")
bloc_r = re.search(rf"'{SLUG}': \[(.*?)\]", retraits, re.S)
CHAP = {"seconde/solutions-aqueuses"}
ok(bloc_r is not None and set(re.findall(r"'([^']+)'", bloc_r.group(1))) == CHAP, "retraits.mjs : le chapitre des solutions aqueuses n’est pas redirigé vers la page")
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
    ok(not re.search(r"(?<![\\A-Za-z])(imes|frac|dfrac|times|div|approx|text|mathrm|qquad|quad|vec|left|right|sqrt|geq)\b", f_), f"commande LaTeX sans antislash : {f_[:40]}")
    ok(f_.count("{") == f_.count("}") and f_.count("\\left") == f_.count("\\right"), f"accolades ou parenthèses déséquilibrées : {f_[:40]}")
# unités : jamais un résultat sans unité dans un encadré « résultat » (sauf le facteur de dilution, sans unité, et les noms des solutions)
UNITES_TXT = r"(?:mg/L|g/L|mg|g|kg|mL|L|fois|bouchons|volumes?|%)"
for k in sorted(CO):
    for r_ in boites(CO[k], "resultat"):
        for m in re.finditer(r"\$([^$]*\d[^$]*)\$(?!\s*" + UNITES_TXT + r"(?![\w]))", r_):
            if re.fullmatch(r"[A-Z]_\d", m.group(1)) or m.group(1).startswith("F = ") or r_[:m.start()].endswith("divisée par "):
                continue
            ok(False, f"Ex{k} : nombre sans unité dans un résultat ({m.group(1)})")
# contextes : pas déjà dans les pages liées, les autres exercices de physique-chimie ni les chapitres du site
CHANTIER = FRONT / "cours" / "format_v1" / "chantier"
chapitres = []
for dossier, num in (("seconde-pc", "500"), ("seconde-pc", "503"), ("premiere-pc", "478"), ("premiere-pc", "479"), ("premiere-pc", "482"), ("premiere-pc", "484"),
                     ("3e-pc", "517"), ("5e-pc", "552"), ("seconde-pc", "573")):
    d_ = next(CHANTIER.joinpath(dossier).glob(f"{num}_*"), None)
    ok(d_ is not None, f"chapitre {num} introuvable")
    if d_:
        chapitres += [p_.read_text(encoding="utf-8") for p_ in d_.glob("*.txt")]
ok(len(chapitres) >= 25, f"chapitres du site : cours, fiches et exercices lus ({len(chapitres)})")
autres = [(FRONT / "contenu" / chemin / "formulaire.md").read_text(encoding="utf-8") for chemin in INFO["liees"]]
autres += [p_.read_text(encoding="utf-8") for p_ in (FRONT / "contenu" / "exercices-corriges-physique-chimie").glob("*/formulaire.md") if p_.parent.name != SLUG]
for autre in autres + chapitres:
    for propre in ("arrosoir", "Bastien", "bouchon doseur", "semis", "méthylène", "fluorescéine", "gouffre", "fontaine à soda", "sirop concentré", "OMS",
                   "630 g", "$630$ g", "105 g/L", "$105$ g/L", "60,0 mg/L", "$60{,}0$ mg/L", "2,40 mg/L", "$2{,}40$ mg/L", "0,020 mg/L", "$0{,}020$ mg/L"):
        ok(not re.search(rf"(?<![\w]){re.escape(propre)}(?![\w])", autre), f"contexte déjà présent dans une page voisine : {propre}")
for mot in ("saumure", "sérum", "permanganate", "échelle de teintes", "menthe", "acétone", "tartrazine", "diiode", "caféine", "butane", "eau de mer", "vinaigrette",
            "aquarium", "marée noire", "boisson de l’effort", "chlorure de sodium", "sulfate de cuivre", "glucose", "érable", "Dakin", "javel", "piscine", "sirop de grenadine"):
    ok(not re.search(rf"(?<![\w-]){re.escape(mot)}(?![\w])", PLAT, re.I), f"contexte repris d’un chapitre du site ou d’une page liée : {mot}")

STATS_MIN = {"egalites": 230, "arrondis": 2, "comparaisons": 8, "unites": 60, "symboles": 175, "nommees": 65}
ok(all(stats[k_] >= v_ for k_, v_ in STATS_MIN.items()), f"relations lues : {stats}")
print(f"{controles} contrôles ({stats['egalites']} égalités, {stats['arrondis']} arrondis, {stats['comparaisons']} comparaisons, "
      f"{stats['unites']} avec unités des deux côtés, {stats['symboles']} unités de grandeurs nommées, {stats['nommees']} relations entre grandeurs nommées), "
      f"{len(erreurs)} erreur(s)")
for e_ in erreurs[:40]:
    print("  ✗", e_)
sys.exit(1 if erreurs else 0)
