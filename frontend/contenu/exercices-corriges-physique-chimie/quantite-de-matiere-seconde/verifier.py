# -*- coding: utf-8 -*-
"""Vérification de la page « Quantité de matière : exercices corrigés (Seconde) ».

    python -X utf8 contenu/exercices-corriges-physique-chimie/quantite-de-matiere-seconde/verifier.py

1. Chaque relation entre grandeurs écrite dans la page, la FAQ, les textes des
   images et les schémas (« = », « ≈ », « < », « > », « , soit ») est
   recalculée en fractions exactes, AVEC SES UNITÉS (kg, g, mg, mol, mol⁻¹,
   mL, %) ; l'écriture scientifique (« 2,41 × 10²³ ») est lue exactement. Une
   égalité doit être exacte, un « ≈ » l'arrondi au dernier chiffre écrit
   (celui de la mantisse, multiplié par la puissance de 10), une comparaison
   vraie. Une grandeur nommée en tête de chaîne (m, n, N, N_A…) impose sa
   dimension ; dans chaque question, les grandeurs nommées reçoivent leur
   valeur et chaque relation qui les cite est recalculée.
2. Les données sont les mêmes dans les énoncés, dans figures.py, dans le
   chapitre du site et dans la réalité (masse d'un atome = masse molaire × u
   à 0,5 % près, constante d'Avogadro) ; chaque réponse est recalculée à partir
   des seules données lues dans l'énoncé ; chaque nombre écrit dans un
   exercice est une donnée, un résultat ou une conversion de cet exercice.
3. Les schémas sont fidèles : modèle de l'acétone (nombre d'atomes, liaisons
   d'un centre à l'autre, valences, longueurs et angles à 120°), ion plus
   petit que l'atome, solution électriquement neutre, loupes tangentes,
   barres et axes à l'échelle, calculs en chaîne ; textes et descriptions des
   images exacts ; les images des énoncés ne donnent pas les réponses.
4. Référencement et forme de la page (4 exercices, « Type bac » en dernier),
   redirection de l'ancien chapitre, liens retour, contextes absents des pages
   voisines et du chapitre du site.

Variables d'environnement (tests de mutation) : QM_TEXTE (autre texte), QM_FIGURES (autre dossier
de figures), QM_ARRET=1 (s'arrêter à la première faute).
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
TEXTE = Path(os.environ.get("QM_TEXTE", ICI / "formulaire.md")).read_text(encoding="utf-8")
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
        if os.environ.get("QM_ARRET"):          # tests de mutation : s'arrêter à la première faute
            print("ERREUR :", quoi)
            sys.exit(1)


sys.path.insert(0, str(Path(os.environ.get("QM_FIGURES", ICI / "figures"))))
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


MASSE, MOLE, VOLUME, ZERO = (1, 0, 0), (0, 1, 0), (0, 0, 1), (0, 0, 0)


def dim(*parts):
    return tuple(sum(p[i] * e for p, e in parts) for i in range(3))


PAR_MOLE = dim((MOLE, -1))
UNITES = {"kg": (F(1), MASSE), "g": (F(1, 1000), MASSE), "mg": (F(1, 10 ** 6), MASSE), "mol": (F(1), MOLE),
          "molinv": (F(1), PAR_MOLE), "mL": (F(1, 10 ** 6), VOLUME), "L": (F(1, 1000), VOLUME), "pourcent": (F(1, 100), ZERO)}
EXPOSANTS = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹⁻", "0123456789-")


def espece(s):
    """m_{\\mathrm{He}} → mHe ; m(\\mathrm{Cu^{2+}}) → m ; formule \\mathrm{C_3H_6O} → « espèce » ; m(N) → mN (texte simple)."""
    s = re.sub(r"\\mathrm\{mol\^\{-1\}\}|\\text\{\s*mol\s*\}\^\{-1\}|mol⁻¹", " molinv ", s)
    s = re.sub(r"_\{\\(?:mathrm|text)\{([^{}]*)\}\}", lambda m: m.group(1).replace(" ", ""), s)
    while True:
        m = re.search(r"(?<=[A-Za-z])\(\s*\\mathrm\{", s)
        if not m:
            break
        j = accolade(s, m.end() - 1)
        s = s[:m.start()] + s[s.index(")", j) + 1:]
    while "\\mathrm{" in s:
        i = s.index("\\mathrm{")
        j = accolade(s, i + len("\\mathrm"))
        s = s[:i] + " espèce " + s[j + 1:]
    return re.sub(r"\b([mN])\(([^()\s]+)\)", r"\1\2", s)


def norm(s):
    """Texte (LaTeX ou Unicode) → suite de nombres, unités, opérations et relations."""
    s = s.replace("$", " ")
    s = re.sub(r"\\(?:begin|end)\{aligned\}", " ", s).replace("&", " ").replace("\\\\", " ")
    s = s.replace("\\%", " pourcent ").replace("%", " pourcent ")
    s = espece(s)
    s = dfrac(s)
    s = re.sub(r"\\text\{\s*([^{}]*?)\s*\}", r" \1 ", s)
    s = re.sub(r"(\d)\\,\s*(?=[A-Za-z])", r"\1 * ", s)            # 3\,m_C : un produit
    s = s.replace("{,}", ",")
    for _ in range(3):
        s = re.sub(r"(\d)\\,(\d{3})(?!\d)", r"\1\2", s)
        s = re.sub(r"(\d)[\u00a0\u202f\u2009 ](\d{3})(?![\d,])", r"\1\2", s)
    s = re.sub(r"(\d),(\d)", r"\1.\2", s)
    for a, b in (("\\times", "*"), ("\\div", "/"), ("\\approx", "≈"), ("\\leqslant", "≤"), ("\\geqslant", "≥"),
                 ("\\leq", "≤"), ("\\geq", "≥"), ("\\neq", "≠"), ("\\left", " "), ("\\right", " "),
                 ("×", "*"), ("÷", "/"), ("−", "-"), ("⩽", "≤"), ("⩾", "≥")):
        s = s.replace(a, b)
    s = re.sub(r"10([⁻⁰¹²³⁴⁵⁶⁷⁸⁹]+)", lambda m: "10^" + m.group(1).translate(EXPOSANTS), s)
    s = re.sub(r"10\^\{\s*(-?\d+)\s*\}", r"10^\1", s)
    s = re.sub(r"\\[,;:! ]", " ", s)
    s = s.replace("{", " ").replace("}", " ")
    s = re.sub(r"(\d+(?:\.\d+)?)\s*\*\s*10\^(-?\d+)", lambda m: f" ⟦{m.group(1)}|{m.group(2)}⟧ ", s)
    s = re.sub(r"(?<![\d.])10\^(-?\d+)", lambda m: f" ⟦1|{m.group(1)}|p⟧ ", s)
    s = re.sub(r",\s*soit\s+environ\b", " ≈ ", s)
    s = re.sub(r",\s*soit\b", " = ", s)
    return s


TOK = re.compile(r"⟦(\d+(?:\.\d+)?)\|(-?\d+)(\|p)?⟧|(\d+(?:\.\d+)?)|([A-Za-zÀ-ÖØ-öø-ÿ][A-Za-z0-9À-ÖØ-öø-ÿ_’']*)|(≈|≤|≥|≠|=|<|>)|([-+*/()])|(\S)")


def nombre_lu(mant, exp=0):
    """(valeur exacte, pas du dernier chiffre écrit)."""
    d = len(mant.split(".")[1]) if "." in mant else 0
    return F(mant) * F(10) ** exp, F(1, 10 ** d) * F(10) ** exp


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
    facteur := −facteur | (expr) | nombre [unité] | grandeur nommée dont la valeur est connue."""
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
            return valeurs[t[1]]
        else:
            raise ValueError(f"jeton {t}")
        while voir()[0] == "unit":
            fac, d = UNITES[prendre()[1]]
            g = Grandeur(g.si * fac, g.brut, d if g.d is None else dim((g.d, 1), (d, 1)))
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


def cote(toks, i, sens, valeurs=None):
    """Plus longue suite de jetons numériques (ou de grandeurs de valeur connue) collée à la relation,
    réduite jusqu'à être lisible."""
    valeurs = valeurs or {}
    j = i + sens
    run = []
    while 0 <= j < len(toks) and (toks[j][0] in NUMERIQUE or (toks[j][0] == "autre" and toks[j][1] in valeurs)):
        run.append(toks[j])
        j += sens
    if sens < 0:
        run.reverse()
    while run:
        if any(t[0] == "num" or (t[0] == "autre" and t[1] in valeurs) for t in run):
            try:
                return run, evaluer(run, valeurs)
            except (ValueError, ZeroDivisionError):
                pass
        run = run[1:] if sens < 0 else run[:-1]
    return [], None


SYMB_DIM = {"n": MOLE, "nargent": MOLE, "ncuivre": MOLE, "N": ZERO, "Nargent": ZERO, "Ncuivre": ZERO, "Ntotal": ZERO, "NA": PAR_MOLE}
SYMB_DIM.update({s: MASSE for s in ("m", "margent", "mcuivre", "mC", "mH", "mO", "mCu", "mAg", "mHe", "me", "mentité", "mmolécule", "matome",
                                    "mN", "mO", "mentité")})


def relations(brut, ou, valeurs=None):
    toks = jetons(brut)
    chaine = None
    for i, (genre, val) in enumerate(toks):
        if genre == "autre":
            suiv = toks[i + 1] if i + 1 < len(toks) else ("", "")
            prec = toks[i - 1] if i else ("", "")
            if val in SYMB_DIM and suiv[0] == "rel" and prec[0] != "op":
                chaine = (val, SYMB_DIM[val])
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
        elif ZERO in (g.d, d.d):
            a, b = g.si, d.si            # un nombre sans unité et un pourcentage : « 0,120 = 12,0 % »
            fac = F(1, 100) if d.d == ZERO else F(1)
        else:
            a, b, fac = g.brut, d.brut, F(1)
        if rel == "=":
            stats["egalites"] += 1
            ok(a == b, f"égalité fausse, {lien}")
        elif rel == "≈":
            if not nums_d:
                continue
            stats["arrondis"] += 1
            ok(abs(a - b) <= nums_d[-1][1] / 2 * fac and a != b, f"arrondi faux (ou égalité exacte), {lien}")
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
ok(stats["egalites"] >= 90 and stats["arrondis"] >= 50 and stats["comparaisons"] >= 4 and stats["unites"] >= 25 and stats["symboles"] >= 25,
   f"relations lues : {stats}")


# ---------------------------------------------------------------- 2. Données et réponses recalculées
exos = re.split(r"^## Exercice (\d+) :", CORPS, flags=re.M)
EN, CO = {}, {}
for i in range(1, len(exos), 2):
    k = int(exos[i])
    en, co = exos[i + 1].split("[CORRECTION]")
    EN[k], CO[k] = en, co.split("[FIN_CORRECTION]")[0]
QUESTIONS = {1: 3, 2: 4, 3: 4, 4: 4}
ok(sorted(EN) == [1, 2, 3, 4], "exercices 1 à 4")


def question(k, q):
    parts = re.split(r"^#### Question (\d+) :", CO[k], flags=re.M)
    return dict(zip(map(int, parts[1::2]), parts[2::2])).get(q, "")


def resultat(k, q):
    return " ".join(boites(question(k, q), "resultat"))


NB = r"(\d+(?:\{,\}\d+)?)(?: \\times 10\^\{(-?\d+)\})?"


def lire(k, motif, quoi, ou=None):
    m = re.search(motif, EN[k] if ou is None else ou)
    ok(m is not None, f"Ex{k} : donnée introuvable ({quoi})")
    if not m:
        return F(-1)
    return F(m.group(1).replace("{,}", ".")) * F(10) ** int(m.group(2) or 0)


def masse_lue(k, symb):
    return lire(k, re.escape(f"m_{{\\mathrm{{{symb}}}}} = ") + NB + r"\$ kg", f"masse m_{symb}")


def avogadro_lu(k):
    return lire(k, re.escape("N_{\\mathrm{A}} = ") + NB + re.escape("\\ \\text{mol}^{-1}$"), "constante d’Avogadro")


def atomes(formule):
    compte = {}
    for el, nb_ in re.findall(r"([A-Z][a-z]?)(?:_\{?(\d+)\}?)?", formule):
        compte[el] = compte.get(el, 0) + int(nb_ or 1)
    return compte


def arr(x, c=3):
    x = F(x)
    d = Decimal(x.numerator) / Decimal(x.denominator)
    return F(d.quantize(Decimal(1).scaleb(d.adjusted() - c + 1), rounding=ROUND_HALF_UP))


def dec(x, d):
    x = F(x)
    q = (Decimal(x.numerator) / Decimal(x.denominator)).quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP)
    return f"{q}".replace(".", "{,}")


def sci(x, c=3):
    v = arr(x, c)
    d_ = Decimal(v.numerator) / Decimal(v.denominator)
    e = d_.adjusted()
    return f"{d_.scaleb(-e).quantize(Decimal(1).scaleb(-(c - 1)))}".replace(".", "{,}") + f" \\times 10^{{{e}}}"


def mille(n):
    s = str(int(n))
    g = []
    while len(s) > 3:
        g.insert(0, s[-3:])
        s = s[:-3]
    return "\\,".join([s] + g)


# Exercice 1
mC, mH, mO, mCu, me = (masse_lue(1, s) for s in ("C", "H", "O", "Cu", "e"))
form1 = re.search(r"formule brute \$\\mathrm\{([^}]*)\}\$", EN[1])
ok(form1 is not None and atomes(form1.group(1)) == dict(FIG.EX1_ACETONE), "Ex1 : formule de l’acétone ≠ figures.py")
ac = atomes(form1.group(1)) if form1 else {}
ok(re.search(r"L’ion \$\\mathrm\{Cu\^\{(\d)\+\}\}\$ est un atome de cuivre qui a perdu deux électrons", EN[1]) is not None
   and FIG.EX1_ION == ("Cu", 2) and "a perdu $2$ électrons" in question(1, 2), "Ex1 : l’ion Cu²⁺ a perdu 2 électrons")
for s_, v_ in (("C", mC), ("H", mH), ("O", mO), ("Cu", mCu)):
    ok(v_ == FIG.M_ATOME[s_], f"m_{s_} : énoncé ≠ figures.py")
ok(me == FIG.M_ELECTRON, "masse de l’électron : énoncé ≠ figures.py")
m_ac = sum(n_ * {"C": mC, "H": mH, "O": mO}[el] for el, n_ in ac.items())
m_el = 2 * me
fois = mCu / m_el
m_ion = mCu - m_el
rapport = arr(m_ion) / arr(m_ac)
ok(f"compte ${sum(ac.values())}$ atomes, et sa masse vaut $m \\approx {sci(m_ac)}$ kg" in resultat(1, 1), "Ex1 Q1 : résultat")
ok(f"${ac.get('C')}$ atomes de carbone, ${ac.get('H')}$ atomes d’hydrogène et ${ac.get('O')}$ atome d’oxygène, soit ${sum(ac.values())}$ atomes" in question(1, 1),
   "Ex1 Q1 : composition")
ok(f"= {sci(m_el, 4)}\\ \\text{{kg}}" in question(1, 2) and f"\\approx {sci(fois, 2)}" in question(1, 2) and f"environ ${mille(arr(fois, 2))}$ fois plus lourd" in question(1, 2),
   "Ex1 Q2 : masse des électrons et rapport")
ok(f"l’ion a la masse de l’atome, $m(\\mathrm{{Cu^{{2+}}}}) \\approx {sci(mCu)}$ kg." in resultat(1, 2) and arr(m_ion) == mCu, "Ex1 Q2 : la masse de l’ion")
ok(f"environ ${dec(rapport, 2)}$ fois plus qu’une molécule d’acétone" in resultat(1, 3) and m_ion > m_ac and f"$10{{,}}6 > {dec(arr(m_ac) * 10 ** 26, 2)}$" in question(1, 3),
   "Ex1 Q3 : rapport")
# Exercice 2
mHe, NA2 = masse_lue(2, "He"), avogadro_lu(2)
m2 = lire(2, r"chaque ballon contient \$" + NB + r"\$ g d’hélium", "masse d’hélium d’un ballon")
n_petit = lire(2, r"Un petit ballon contient \$" + NB + r"\$ mol d’hélium", "petit ballon")
ok((mHe, NA2, m2, n_petit) == (FIG.M_ATOME["He"], FIG.N_A, FIG.EX2_M_G, FIG.EX2_N_PETIT), "Ex2 : données ≠ figures.py")
N2 = m2 / 1000 / mHe
n2 = arr(N2) / NA2
m_mole = NA2 * mHe
N_p = n_petit * NA2
m_p = N_p * mHe
ok(dec(N2 / NA2, 3) == dec(n2, 3), "Ex2 : l’arrondi intermédiaire change n")
ok(f"environ ${sci(N2)}$ atomes d’hélium" in resultat(2, 1), "Ex2 Q1 : résultat")
ok(f"$n \\approx {dec(n2, 3)}$ mol d’hélium, un peu moins d’une demi-mole" in resultat(2, 2) and n2 < F(1, 2), "Ex2 Q2 : résultat")
ok(f"\\approx {sci(m_mole)}\\ \\text{{kg}} = {dec(m_mole * 1000, 2)}\\ \\text{{g}}" in question(2, 3) and f"une masse de ${dec(m_mole * 1000, 2)}$ g" in resultat(2, 3)
   and dec(m2 / arr(n2), 2) == dec(m_mole * 1000, 2), "Ex2 Q3 : masse d’une mole")
ok(f"${sci(N_p)}$ atomes d’hélium, et une masse d’hélium de ${dec(m_p * 1000, 3)}$ g" in resultat(2, 4)
   and dec(n_petit * arr(m_mole) * 1000, 3) == dec(m_p * 1000, 3), "Ex2 Q4 : résultat")
V_ballon = n2 * 24          # volume du gaz à 20 °C sous 1 bar (24 L/mol) : un ballon de baudruche
ok(5 < V_ballon < 20, f"Ex2 : volume d’un ballon invraisemblable ({float(V_ballon):.1f} L)")
# Exercice 3
mAg, mCu3, NA3 = masse_lue(3, "Ag"), masse_lue(3, "Cu"), avogadro_lu(3)
pc = re.search(r"en masse, \$" + NB + r"\$ % d’argent et \$" + NB + r"\$ % de cuivre", EN[3])
ok(pc is not None, "Ex3 : composition introuvable")
p_ag = F(pc.group(1).replace("{,}", ".")) if pc else F(0)
p_cu = F(pc.group(3).replace("{,}", ".")) if pc else F(0)
m3 = lire(3, r"le bracelet affiche \$" + NB + r"\$ g", "masse du bracelet")
ok((mAg, mCu3, NA3, m3, p_ag) == (FIG.M_ATOME["Ag"], FIG.M_ATOME["Cu"], FIG.N_A, FIG.EX3_M_G, FIG.EX3_POURCENT_AG) and p_ag + p_cu == 100 and p_ag * 10 == 925,
   "Ex3 : données ≠ figures.py ou argent 925 ≠ 92,5 %")
m_ag, m_cu = m3 * p_ag / 100, m3 - m3 * p_ag / 100
N_ag, N_cu = m_ag / 1000 / mAg, m_cu / 1000 / mCu3
n_ag, n_cu = arr(N_ag) / NA3, arr(N_cu) / NA3
total = arr(N_ag) + arr(N_cu)
part = arr(N_cu) / total
ok(f"contient ${dec(m_ag, 1)}$ g d’argent et ${dec(m_cu, 3)}$ g de cuivre" in resultat(3, 1) and m3 * p_cu / 100 == m_cu, "Ex3 Q1 : résultat")
ok(f"environ ${sci(N_ag)}$ atomes d’argent et ${sci(N_cu)}$ atomes de cuivre" in resultat(3, 2), "Ex3 Q2 : résultat")
ok(f"\\approx {dec(n_ag, 3)}$ mol d’argent et $n_{{\\text{{cuivre}}}} \\approx {sci(n_cu)}$ mol de cuivre" in resultat(3, 3)
   and dec(N_ag / NA3, 3) == dec(n_ag, 3) and sci(N_cu / NA3) == sci(n_cu), "Ex3 Q3 : résultat")
ok(f"environ ${dec(part * 100, 1)}$ % des atomes" in resultat(3, 4) and resultat(3, 4).startswith("Non, Yasmine a tort") and part * 100 > p_cu
   and dec(N_cu / (N_ag + N_cu) * 100, 1) == dec(part * 100, 1), "Ex3 Q4 : résultat")
# Exercice 4
mC4, mH4, mO4, NA4 = masse_lue(4, "C"), masse_lue(4, "H"), masse_lue(4, "O"), avogadro_lu(4)
form4 = re.search(r"formule brute \$\\mathrm\{([^}]*)\}\$", EN[4])
vc = atomes(form4.group(1)) if form4 else {}
ok(vc == dict(FIG.EX4_VITC) and f"\\mathrm{{C_{vc.get('C')}H_{vc.get('H')}O_{vc.get('O')}}}" in question(4, 1), "Ex4 : formule de la vitamine C")
mg4 = lire(4, r"un comprimé contient \$(\d+)()\$ mg de vitamine C", "masse d’un comprimé")
v_verre = lire(4, r"un verre de \$(\d+)()\$ mL de jus d’orange", "volume d’un verre")
n_verre = lire(4, r"mL de jus d’orange pressé contient en moyenne \$" + NB + r"\$ mol de vitamine C", "vitamine C d’un verre")
ok((mC4, mH4, mO4, NA4, mg4, v_verre, n_verre) == (mC, mH, mO, FIG.N_A, FIG.EX4_M_MG, FIG.EX4_V_VERRE, FIG.EX4_N_VERRE), "Ex4 : données ≠ figures.py ou ≠ exercice 1")
m_vc = sum(n_ * {"C": mC4, "H": mH4, "O": mO4}[el] for el, n_ in vc.items())
N4 = mg4 / 10 ** 6 / arr(m_vc)
n4 = arr(N4) / NA4
verres = arr(n4) / n_verre
ok(f"une masse $m \\approx {sci(m_vc)}$ kg" in resultat(4, 1), "Ex4 Q1 : résultat")
ok(f"environ ${sci(N4)}$ molécules" in resultat(4, 2) and sci(mg4 / 10 ** 6 / m_vc) == sci(N4), "Ex4 Q2 : résultat")
ok(f"$n \\approx {sci(n4)}$ mol" in resultat(4, 3) and sci(N4 / NA4) == sci(n4), "Ex4 Q3 : résultat")
ok(f"\\approx {dec(verres, 2)}" in question(4, 4) and f"environ ${round(verres)}$ verres de jus d’orange, un litre en tout" in resultat(4, 4)
   and round(verres) * v_verre == 1000, "Ex4 Q4 : résultat")
mg_verre = n_verre * NA4 * m_vc * 10 ** 6
ok(30 <= mg_verre / v_verre * 100 <= 70 and abs(mg_verre - 100) < 1, f"Ex4 : vitamine C du jus invraisemblable ({float(mg_verre):.0f} mg par verre)")
ok(abs(NA4 * m_vc * 1000 - F("176.12")) / F("176.12") < F(5, 1000), "Ex4 : masse d’une mole de vitamine C ≠ 176 g")
# réalité physique : masse d'un atome = masse molaire × u (0,5 % près), électron, constante d'Avogadro
U = F("1.66053906660e-27")
M_MOLAIRE = {"H": "1.008", "C": "12.011", "O": "15.999", "He": "4.0026", "Cu": "63.546", "Ag": "107.868"}
for s_, M_ in M_MOLAIRE.items():
    ok(abs(FIG.M_ATOME[s_] - F(M_) * U) / (F(M_) * U) < F(5, 1000), f"masse d’un atome {s_} éloignée de la réalité")
ok(abs(FIG.M_ELECTRON - F("9.1093837e-31")) / F("9.1093837e-31") < F(1, 1000), "masse de l’électron")
ok(abs(FIG.N_A - F("6.02214076e23")) / F("6.02214076e23") < F(1, 1000), "constante d’Avogadro")
faq_txt = " ".join(r_ for _, r_ in INFO["faq"])
for s_, M_, motif in (("N", "14.007", r"2 × m\(O\) = (\d),(\d+) × 10⁻²⁶"), ("Na", "22.990", r"1,0 × 10⁻³ / (\d),(\d+) × 10⁻²⁶"),
                      ("Ca", "40.078", r"de masse (\d),(\d+) × 10⁻²⁶ kg chacun, a ainsi"), ("K", "39.098", r"de masse (\d),(\d+) × 10⁻²⁶ kg chacun : N")):
    m_ = re.search(motif, faq_txt)
    v_ = F(f"{m_.group(1)}.{m_.group(2)}") * F(10) ** -26 if m_ else F(1)
    ok(m_ is not None and abs(v_ - F(M_) * U) / (F(M_) * U) < F(5, 1000), f"FAQ : masse d’un atome {s_}")
ok("m = m(N) + 2 × m(O) = 2,33 × 10⁻²⁶" in faq_txt, "FAQ : masse d’un atome N")
# mêmes valeurs que le chapitre du site et que le formulaire de la quantité de matière
chapitre = next((FRONT / "cours" / "format_v1" / "chantier" / "seconde-pc").glob("503_*/exercices.txt")).read_text(encoding="utf-8")
for s_, v_ in (("C", "1{,}99 \\times 10^{-26}"), ("H", "1{,}67 \\times 10^{-27}"), ("O", "2{,}66 \\times 10^{-26}"), ("Cu", "1{,}06 \\times 10^{-25}"),
               ("Fe", None)):
    if v_:
        ok(f"m_{{\\text{{{s_}}}}} = {v_}$ kg" in chapitre and f"m_{{\\mathrm{{{s_}}}}} = {v_}$ kg" in CORPS, f"m_{s_} ≠ chapitre du site")
ok("N_A = 6{,}02 \\times 10^{23}" in chapitre and "6{,}02 \\times 10^{23}" in CORPS, "N_A ≠ chapitre du site")
formulaire_qm = (FRONT / "contenu" / "physique-chimie" / "quantite-de-matiere-concentration" / "formulaire.md").read_text(encoding="utf-8")
ok("2 \\times 1{,}67 \\times 10^{-27} + 2{,}66 \\times 10^{-26}" in formulaire_qm, "m_H, m_O ≠ formulaire de la quantité de matière")

# grandeurs nommées : leur valeur dans chaque question, relue dans chaque relation qui les cite


def G(v, u=None):
    if u is None:
        return Grandeur(F(v), F(v), ZERO)
    fac, d = UNITES[u]
    return Grandeur(F(v) * fac, F(v), d)


NA_ = G(NA2, "molinv")
VALEURS = {
    (1, 1): {"mC": G(mC, "kg"), "mH": G(mH, "kg"), "mO": G(mO, "kg"), "m": G(m_ac, "kg")},
    (1, 2): {"me": G(me, "kg"), "mCu": G(mCu, "kg"), "m": G(m_ion, "kg")},
    (1, 3): {"m": G(arr(m_ion), "kg")},
    (2, 1): {"m": G(m2 / 1000, "kg"), "mHe": G(mHe, "kg"), "N": G(N2)},
    (2, 2): {"N": G(arr(N2)), "NA": NA_, "n": G(n2, "mol")},
    (2, 3): {"NA": NA_, "mHe": G(mHe, "kg")},
    (2, 4): {"n": G(n_petit, "mol"), "NA": NA_, "N": G(N_p), "mHe": G(mHe, "kg"), "m": G(m_p, "kg")},
    (3, 1): {"margent": G(m_ag, "g"), "mcuivre": G(m_cu, "g")},
    (3, 2): {"Nargent": G(N_ag), "Ncuivre": G(N_cu)},
    (3, 3): {"nargent": G(n_ag, "mol"), "ncuivre": G(n_cu, "mol"), "NA": NA_},
    (3, 4): {"Ncuivre": G(arr(N_cu)), "Ntotal": G(total)},
    (4, 1): {"mC": G(mC, "kg"), "mH": G(mH, "kg"), "mO": G(mO, "kg"), "m": G(m_vc, "kg")},
    (4, 2): {"m": G(mg4 / 10 ** 6, "kg"), "N": G(N4)},
    (4, 3): {"N": G(arr(N4)), "NA": NA_, "n": G(n4, "mol")},
    (4, 4): {},
}
ok(sorted(VALEURS) == [(k, q) for k in sorted(CO) for q in range(1, QUESTIONS[k] + 1)], "grandeurs nommées : une entrée par question")
for (k, q), val_ in VALEURS.items():
    for ligne in une_ligne(question(k, q)).splitlines():
        relations(ligne, f"Ex{k} Q{q} (grandeurs nommées)", val_)
    mots = {t[1] for t in jetons(une_ligne(question(k, q))) if t[0] == "autre"}
    for nom_ in val_:
        ok(nom_ in mots, f"Ex{k} Q{q} : la grandeur {nom_} n’est pas écrite")
ok(stats["nommees"] >= 20, f"grandeurs nommées : {stats['nommees']} relations relues")

# chaque nombre écrit dans un exercice : une donnée, un résultat ou une conversion de l'exercice (avec son unité)


def permis(liste):
    si_, nus = set(), set()
    for v_, u_ in liste:
        nus.add(F(v_))
        if u_:
            fac, d = UNITES[u_]
            si_.add((F(v_) * fac, d))
    return si_, nus


CONVERSIONS = [(1, "g"), (1, "mg"), (1, "kg"), (1, "mol"), (1, None), (100, None), (10, None)]
NOMBRES = {
    1: [(mC, "kg"), (mH, "kg"), (mO, "kg"), (mCu, "kg"), (me, "kg"), (2, None), (3 * mC, "kg"), (6 * mH, "kg"), (F("1.67"), None), (F("10.02"), None),
        (F("5.97"), None), (F("1.002"), None), (F("2.66"), None), (m_ac, "kg"), (arr(m_ac), "kg"), (F("18.65"), None), (F("18.65e-26"), "kg"), (m_el, "kg"),
        (arr(fois, 2), None), (F("10.6"), None), (F("9.63"), None), (F("1.06"), None), (rapport.__round__(2), None), (arr(rapport), None)]
       + [(n_, None) for n_ in ac.values()] + [(sum(ac.values()), None)],
    2: [(2, None), (mHe, "kg"), (NA2, "molinv"), (m2, "g"), (m2 / 1000, "kg"), (m2, None), (F("6.65"), None), (F("0.241"), None), (3, None), (27, None), (24, None),
        (arr(N2), None), (arr(m2 / mHe), None), (F("2.41"), None), (F("6.02"), None), (arr(n2), "mol"), (arr(arr(N2) * NA2), None),
        (arr(m_mole), "kg"), (arr(m_mole) * 1000, "g"), (arr(n2), None), (arr(m_mole) * 1000, None), (arr(m_mole), "g"), (n_petit, "mol"), (n_petit, None),
        (n_petit * F("6.02"), None), (N_p, None), (arr(m_p), "kg"), (arr(m_p) * 1000, "g"), (arr(n_petit / NA2), None), (arr(m_p) * 1000, None), (NA2, None)],
    3: [(925, None), (p_ag, "pourcent"), (p_cu, "pourcent"), (m3, "g"), (mAg, "kg"), (mCu3, "kg"), (NA3, "molinv"), (m3, None), (p_ag, None), (m_ag, "g"),
        (m_cu, "g"), (p_cu, None), (m3 * p_ag, "g"), (m_ag / 1000, "kg"), (m_cu / 1000, "kg"), (arr(N_ag), None), (arr(N_cu), None), (m3 / 1000, None),
        (arr(m3 / 1000 / mAg), None), (NA3, None), (arr(n_ag), "mol"), (F("6.20"), None), (F("6.02"), None), (arr(arr(N_ag) / NA3 * 10), None),
        (arr(n_cu), "mol"), (F("8.49"), None), (arr(F("8.49") / F("6.02")), None), (arr(F("8.49") / F("6.02")), "mol"), (F("62.0"), None),
        (total, None), (arr(part), None), (arr(part) * 100, "pourcent"), (F("1.79"), None), (F("1.06"), None), (arr(F("1.79") / F("1.06")), None),
        (F("0.075"), None), (arr(total, 4), None), (arr(F("0.075") * arr(total, 4), 2), None), (F("70.49"), None)],
    4: [(mg4, "mg"), (v_verre, "mL"), (n_verre, "mol"), (mC, "kg"), (mH, "kg"), (mO, "kg"), (NA4, "molinv"), (F(1, 1000), "g"), (F(1, 10 ** 6), "kg")]
       + [(n_, None) for n_ in vc.values()]
       + [(n_ * {"C": mC, "H": mH, "O": mO}[el], "kg") for el, n_ in vc.items()] + [(F("1.67"), None), (F("11.94"), None), (F("1.336"), None), (F("15.96"), None),
                                                                                     (m_vc, "kg"), (arr(m_vc), "kg"), (F("1.99"), None), (F("0.167"), None), (F("2.66"), None), (F("4.817"), None),
                                                                                     (mC + mH + mO, "kg"), (mg4 / 10 ** 6, "kg"), (arr(m_vc), None), (arr(N4), None),
                                                                                     (F("5.00"), None), (F("2.92"), None), (F("1.71"), None), (F("0.500"), None),
                                                                                     (arr(F("0.500") / arr(m_vc)), None), (mg4 / 1000, "g"), (NA4, None), (F("6.02"), None),
                                                                                     (arr(F("1.71") / F("6.02")), None), (arr(n4), "mol"), (arr(n4), None), (n_verre, None),
                                                                                     (F("28.4"), None), (F("5.7"), None), (arr(verres), None), (arr(n_verre * NA4, 2), None),
                                                                                     (arr(arr(n_verre * NA4, 2) * arr(m_vc), 2), "kg"), (100, "mg"), (mg4, None),
                                                                                     (arr(n_verre / arr(n4), 2), None), (round(verres), None), (arr(N4), None)],
}
POUR_ELEMENTS = {"C": "carbone", "H": "hydrogène", "O": "oxygène"}


def inventaire(zone, liste, ou):
    si_ok, nus_ok = permis(liste + CONVERSIONS)
    zone = re.sub(r"^\*[^*\n]+\*$", " ", zone, flags=re.M)                        # ligne de thème (relue plus loin)
    zone = re.sub(r"^(?:\d+\. |#### Question \d+ :)", " ", zone, flags=re.M)     # numéros des questions (relus plus loin)
    zone = re.sub(r"\[IMAGE_\d+\]|\{Lycée\}", " ", zone)
    lus = 0
    for ligne in une_ligne(zone).splitlines():
        toks = jetons(ligne)
        for i_, t_ in enumerate(toks):
            if t_[0] != "num" or t_[1][2]:          # les puissances de 10 seules (10⁻²⁶) sont relues par les relations
                continue
            v_, j_, d_, si = t_[1][0], i_ + 1, None, t_[1][0]
            while j_ < len(toks) and toks[j_][0] == "unit":
                fac, dd = UNITES[toks[j_][1]]
                si, d_ = si * fac, dd if d_ is None else dim((d_, 1), (dd, 1))
                j_ += 1
            lus += 1
            ok(((si, d_) in si_ok) if d_ is not None else (v_ in nus_ok),
               f"{ou} : nombre inattendu « {lisible(toks[max(0, i_ - 3):j_ + 2])} » ({ligne.strip()[:70]}…)")
    return lus


for k in sorted(EN):
    lus_ = inventaire(EN[k] + CO[k], NOMBRES[k], f"Ex{k}")
    ok(lus_ >= 60, f"Ex{k} : {lus_} nombres relus")
rappel_ = boites(CORPS, "rappel")
ok(len(rappel_) == 1 and inventaire(rappel_[0], [(FIG.N_A, "molinv"), (FIG.N_A, None)], "rappel du cours") >= 5, "rappel du cours : nombres relus")
# indices des grandeurs : seulement ceux dont la valeur est connue
for k in sorted(CO):
    for q in range(1, QUESTIONS[k] + 1):
        for ind in re.findall(r"(?<![\\\w])[mnN]_\{\\(?:mathrm|text)\{([^{}]*)\}\}", question(k, q)):
            ok(ind in {"C", "H", "O", "Cu", "e", "He", "A", "Ag", "argent", "cuivre", "total", "entité", "molécule", "atome"}, f"Ex{k} Q{q} : indice inconnu {ind}")
# toutes les formules chimiques de la page
for f_ in re.findall(r"\\mathrm\{((?:[^{}]|\{[^{}]*\})*)\}", CORPS):
    ok(f_ in {"C", "H", "O", "Cu", "e", "He", "A", "Ag", "C_3H_6O", "Cu^{2+}", "C_6H_8O_6", "mol^{-1}"}, f"formule ou indice inattendu : \\mathrm{{{f_}}}")
ok(CORPS.count("\\mathrm{Cu^{2+}}") == 8 and CORPS.count("\\mathrm{C_3H_6O}") == 2 and CORPS.count("\\mathrm{C_6H_8O_6}") == 2, "formules : nombre d’occurrences")
# phrases dont les nombres ne sont pas dans une relation
ok(f"Les ${dec(F('10.02'), 2)}$ des atomes d’hydrogène sont des $10^{{-27}}$ kg" in question(1, 1) and 6 * F("1.67") == F("10.02"), "Ex1 Q1 : erreur fréquente")
ok("l’atome a **perdu** $2$ électrons" in question(1, 2) and f"ne pèsent que ${sci(m_el, 4)}$ kg, environ ${mille(arr(fois, 2))}$ fois moins" in question(1, 2),
   "Ex1 Q2 : erreur fréquente")
ok("Or $10^{-25}$ est $10$ fois plus grand que $10^{-26}$" in question(1, 3), "Ex1 Q3 : erreur fréquente")
ok("mille fois trop d’atomes" in question(2, 1) and arr(m2 / mHe) / arr(N2) == 1000, "Ex2 Q1 : mille fois trop")
ok("leur quotient vaut $1$" in question(2, 2), "Ex2 Q2 : quotient des puissances")
ok("cent fois trop, plus que l’argent lui-même" in question(3, 3) and arr(F("8.49") / F("6.02")) > n_ag, "Ex3 Q3 : erreur fréquente")
ok(f"mille fois trop de molécules. Les ${int(mg4)}$ mg font ${dec(mg4 / 1000, 3)}$ g, mais ${sci(mg4 / 10 ** 6)}$ kg" in question(4, 2), "Ex4 Q2 : erreur fréquente")
ok(f"environ ${int(round(mg_verre, -2))}$ mg : cinq verres apportent bien les ${int(mg4)}$ mg du comprimé" in question(4, 4) and round(verres) == 5, "Ex4 Q4 : contrôle par les masses")
ok("six fois trop peu" in question(4, 1) and round(m_vc / (mC + mH + mO)) == 6, "Ex4 Q1 : six fois trop peu")
ok("presque le double de la bonne valeur" in question(1, 1) and 1.8 < F("18.65") / (m_ac * 10 ** 26) < 2, "Ex1 Q1 : presque le double")


# ---------------------------------------------------------------- 3. Schémas
NBX = r"(-?\d+(?:\.\d+)?)"
OPT = r"(?:[^\[\]]|\[[^\]]*\])*"       # options, avec les crochets des flèches (Stealth[...])


def cercles(c_):
    return [(o, float(x), float(y), float(r)) for o, x, y, r in re.findall(rf"\\(?:draw|fill)\[({OPT})\] \({NBX},{NBX}\) circle \({NBX}\);", c_)]


def rectangles(c_):
    return [(o, float(a), float(b), float(c), float(d)) for o, a, b, c, d in re.findall(rf"\\(?:draw|fill)\[({OPT})\] \({NBX},{NBX}\) rectangle \({NBX},{NBX}\);", c_)]


def segments(c_):
    return [(o, float(a), float(b), float(c), float(d)) for o, a, b, c, d in re.findall(rf"\\draw\[({OPT})\] \({NBX},{NBX}\) -- \({NBX},{NBX}\);", c_)]


def noeuds(c_):
    return [(o, float(x), float(y), t) for o, x, y, t in re.findall(rf"\\node\[([^\]]*)\] at \({NBX},{NBX}\) \{{(.*)\}};$", c_, re.M)]


def noeud(c_, texte):
    res = [n_ for n_ in noeuds(c_) if n_[3] == texte]
    ok(len(res) == 1, f"texte « {texte} » : {len(res)} fois")
    return res[0] if res else ("", 0.0, 0.0, "")


def proche(a, b, tol=0.003):
    return abs(float(a) - float(b)) <= tol


TEXTES = {
    "flacon-d-acetone-et-becher-de-sulfate-de-cuivre": ['acétone', '$\\mathrm{C_3H_6O}$', 'flacon d’acétone', 'solution de', 'sulfate de cuivre', 'ion $\\mathrm{Cu^{2+}}$', 'ion $\\mathrm{SO_4^{2-}}$'],
    "masse-d-une-molecule-d-acetone": ['$3$ atomes de carbone', '$6$ atomes d’hydrogène', '$1$ atome d’oxygène', '$3$ C', '$5{,}97$', '$6$ H', '$1{,}002$', '$1$ O', '$2{,}66$', 'masses en $10^{-26}$ kg', '$5{,}97 + 1{,}002 + 2{,}66 = 9{,}632$', '$m \\approx 9{,}63 \\times 10^{-26}$ kg'],
    "masse-de-l-ion-cuivre-ii": ['$\\mathrm{Cu}$', '$\\mathrm{Cu^{2+}}$', 'perd $2$ électrons', '$1{,}822 \\times 10^{-30}$ kg', '$1{,}06 \\times 10^{-25}$ kg', '$\\approx 1{,}06 \\times 10^{-25}$ kg', '$2 \\times 9{,}11 \\times 10^{-31} = 1{,}822 \\times 10^{-30}$ kg', '$\\dfrac{1{,}06 \\times 10^{-25}}{1{,}822 \\times 10^{-30}} \\approx 5{,}8 \\times 10^{4}$ : négligeable'],
    "ion-cuivre-ii-plus-lourd-que-la-molecule-d-acetone": ['acétone', '$9{,}63$', 'ion $\\mathrm{Cu^{2+}}$', '$10{,}6$', '$0$', '$2$', '$4$', '$6$', '$8$', '$10$', 'masse en $10^{-26}$ kg', '$\\dfrac{10{,}6}{9{,}63} \\approx 1{,}10$ : l’ion est le plus lourd'],
    "ballon-gonfle-avec-1-60-g-d-helium": ['$\\mathrm{He}$', 'bouteille d’hélium', '$1{,}60$ g', 'd’hélium', 'ballon', 'atomes d’hélium $\\mathrm{He}$'],
    "nombre-d-atomes-d-helium-du-ballon": ['$m = 1{,}60$ g $= 1{,}60 \\times 10^{-3}$ kg', '$\\div\\, m_{\\mathrm{He}} = 6{,}65 \\times 10^{-27}$ kg', '$N \\approx 2{,}41 \\times 10^{23}$ atomes', '$1{,}60 \\div 6{,}65 \\approx 0{,}241$ et $10^{-3} \\div 10^{-27} = 10^{24}$', '$N \\approx 0{,}241 \\times 10^{24} = 2{,}41 \\times 10^{23}$'],
    "quantite-de-matiere-d-helium-0-400-mol": ['ballon', '$1$ mol : $6{,}02 \\times 10^{23}$ atomes', '$0$', '$0{,}400$ mol', '$1$ mol', '$n = \\dfrac{2{,}41 \\times 10^{23}}{6{,}02 \\times 10^{23}} \\approx 0{,}400$ mol'],
    "masse-d-une-mole-d-helium-4-00-g": ['$n$', '$0$', '$0{,}400$ mol', '$1$ mol', '$m$', '$0$', '$1{,}60$ g', '$4{,}00$ g', 'ballon', 'une mole', '$6{,}02 \\times 10^{23} \\times 6{,}65 \\times 10^{-27} \\approx 4{,}00 \\times 10^{-3}$ kg', 'une mole : $4{,}00$ g ; contrôle : $1{,}60 \\div 0{,}400 = 4{,}00$ g'],
    "petit-ballon-de-0-150-mol-d-helium": ['$n = 0{,}150$ mol', '$\\times\\, N_{\\mathrm{A}} = 6{,}02 \\times 10^{23}\\ \\mathrm{mol^{-1}}$', '$N = 9{,}03 \\times 10^{22}$ atomes', '$\\times\\, m_{\\mathrm{He}} = 6{,}65 \\times 10^{-27}$ kg', '$m \\approx 6{,}00 \\times 10^{-4}$ kg', '$m \\approx 0{,}600$ g ; contrôle : $0{,}150 \\times 4{,}00 = 0{,}600$ g'],
    "bracelet-en-argent-925-sur-une-balance": ['$12{,}0$ g', 'bracelet de Yasmine', 'argent 925', '$92{,}5$ \\% d’argent', '$7{,}5$ \\% de cuivre', 'pourcentages en masse'],
    "masses-d-argent-et-de-cuivre-du-bracelet": ['argent : $11{,}1$ g', 'cuivre : $0{,}900$ g', '$92{,}5$ \\%', '$7{,}5$ \\%', 'bracelet : $12{,}0$ g', '$12{,}0 \\times 92{,}5 \\div 100 = 11{,}1$ g', '$12{,}0 - 11{,}1 = 0{,}900$ g de cuivre'],
    "nombres-d-atomes-d-argent-et-de-cuivre": ['argent', 'cuivre', '$6{,}20 \\times 10^{22}$ atomes', '$8{,}49 \\times 10^{21}$ atomes', '$11{,}1$ g $= 1{,}11 \\times 10^{-2}$ kg', '$0{,}900$ g $= 9{,}00 \\times 10^{-4}$ kg'],
    "quantites-de-matiere-d-argent-et-de-cuivre": ['argent', '$N = 6{,}20 \\times 10^{22}$', '$\\div\\, N_{\\mathrm{A}}$', '$n \\approx 0{,}103$ mol', 'cuivre', '$N = 8{,}49 \\times 10^{21}$', '$\\div\\, N_{\\mathrm{A}}$', '$n \\approx 1{,}41 \\times 10^{-2}$ mol', '$N_{\\mathrm{A}} = 6{,}02 \\times 10^{23}\\ \\mathrm{mol^{-1}}$'],
    "part-des-atomes-de-cuivre-12-pourcent": ['en masse', 'argent : $92{,}5$ \\%', '$7{,}5$ \\%', 'en nombre d’atomes', 'argent : $88{,}0$ \\%', '$12{,}0$ \\%', '$8{,}49 \\times 10^{21} \\div 7{,}049 \\times 10^{22} \\approx 0{,}120$, soit $12{,}0$ \\%'],
    "comprime-de-vitamine-c-et-verre-de-jus-d-orange": ['$500$ mg', 'comprimé de vitamine C', '$\\mathrm{C_6H_8O_6}$', '$200$ mL', 'jus d’orange', 'demi-orange'],
    "masse-d-une-molecule-de-vitamine-c": ['$6$ C', '$8$ H', '$6$ O', '$11{,}94$', '$1{,}336$', '$15{,}96$', 'masses en $10^{-26}$ kg', '$11{,}94 + 1{,}336 + 15{,}96 = 29{,}236$', '$m \\approx 2{,}92 \\times 10^{-25}$ kg'],
    "nombre-de-molecules-d-un-comprime": ['$m = 500$ mg $= 5{,}00 \\times 10^{-4}$ kg', '$\\div\\, m_{\\text{molécule}} = 2{,}92 \\times 10^{-25}$ kg', '$N \\approx 1{,}71 \\times 10^{21}$ molécules', '$5{,}00 \\div 2{,}92 \\approx 1{,}71$ et $10^{-4} \\div 10^{-25} = 10^{21}$'],
    "quantite-de-matiere-d-un-comprime": ['$N \\approx 1{,}71 \\times 10^{21}$ molécules', '$\\div\\, N_{\\mathrm{A}} = 6{,}02 \\times 10^{23}\\ \\mathrm{mol^{-1}}$', '$n \\approx 2{,}84 \\times 10^{-3}$ mol', '$1{,}71 \\div 6{,}02 \\approx 0{,}284$ et $10^{21} \\div 10^{23} = 10^{-2}$', '$n \\approx 0{,}284 \\times 10^{-2} = 2{,}84 \\times 10^{-3}$ mol'],
    "cinq-verres-de-jus-d-orange-pour-un-comprime": ['comprimé : $2{,}84 \\times 10^{-3}$ mol', 'un verre : $5{,}7 \\times 10^{-4}$ mol', '$2{,}84 \\times 10^{-3} \\div 5{,}7 \\times 10^{-4} \\approx 4{,}98$ : environ $5$ verres'],
    "carte-exercices-quantite-de-matiere": ['Quantité de matière', 'Exercices corrigés · Seconde', 'Masse d’une molécule, d’un ion', 'Le ballon d’hélium', 'Le bracelet en argent 925', 'Type bac : la vitamine C'],
}
ok(list(TEXTES) == noms_fig, "figures : liste ou ordre ≠ TEXTES")
for nom, attendus in TEXTES.items():
    ok(textes(code.get(nom, "")) == attendus, f"{nom} : textes du schéma ≠ attendus ({textes(code.get(nom, ''))[:4]}…)")
# les textes reprennent les valeurs recalculées de la page
ok(f"$m \\approx {sci(m_ac)}$ kg" in TEXTES["masse-d-une-molecule-d-acetone"] and f"$N \\approx {sci(N2)}$ atomes" in TEXTES["nombre-d-atomes-d-helium-du-ballon"]
   and f"$n \\approx {sci(n4)}$ mol" in TEXTES["quantite-de-matiere-d-un-comprime"] and f"cuivre : ${dec(m_cu, 3)}$ g" in TEXTES["masses-d-argent-et-de-cuivre-du-bracelet"],
   "textes attendus ≠ valeurs recalculées")
# les images des énoncés ne donnent pas les réponses
for nom in ("flacon-d-acetone-et-becher-de-sulfate-de-cuivre", "ballon-gonfle-avec-1-60-g-d-helium", "bracelet-en-argent-925-sur-une-balance",
            "comprime-de-vitamine-c-et-verre-de-jus-d-orange"):
    tout = " ".join(textes(code.get(nom, ""))) + " " + next((f["alt"] for f in INFO["figures"] if f["nom"] == nom), "")
    for rep in (dec(arr(m_ac) * 10 ** 26, 2), "2{,}41", "0{,}400", "4{,}00", "11{,}1", "0{,}900", "6{,}20", "8{,}49", "2{,}92", "1{,}71", "2{,}84", "4{,}98",
                "9,63", "2,41", "0,400", "11,1", "0,900", "6,20", "2,92", "1,71", "2,84"):
        ok(rep not in tout, f"{nom} : l’énoncé donne une réponse ({rep})")

# --- énoncé 1 : la solution, la loupe
c1 = code.get("flacon-d-acetone-et-becher-de-sulfate-de-cuivre", "")
loupe = [c for c in cercles(c1) if "fill=fSulfate!60" in c[0]]
ok(len(loupe) == 1, "énoncé 1 : une loupe")
_, bx, by, br = loupe[0] if loupe else ("", 0, 0, 1)
ions = [(("Cu" if "cCuivre" in o else "S"), x, y, r) for o, x, y, r in cercles(c1) if "cCuivre!80" in o or "cSoufre!80" in o]
dedans = [i_ for i_ in ions if math.hypot(i_[1] - bx, i_[2] - by) + i_[3] <= br - 0.05]
ok(sum(1 for i_ in dedans if i_[0] == "Cu") == sum(1 for i_ in dedans if i_[0] == "S") == 3, "énoncé 1 : la solution doit être neutre (autant d’ions Cu²⁺ que SO₄²⁻)")
ok(len(ions) - len(dedans) == 2, "énoncé 1 : un ion de chaque sorte dans la légende")
ok(all(r_ < r2 for g_, _, _, r_ in ions if g_ == "Cu" for g2, _, _, r2 in ions if g2 == "S"), "énoncé 1 : l’ion sulfate est plus gros que l’ion cuivre")
for i1 in range(len(dedans)):
    for i2 in range(i1 + 1, len(dedans)):
        a_, b_ = dedans[i1], dedans[i2]
        ok(math.hypot(a_[1] - b_[1], a_[2] - b_[2]) >= a_[3] + b_[3] + 0.05, "énoncé 1 : deux ions se chevauchent")
for g_, nom_ in (("Cu", "ion $\\mathrm{Cu^{2+}}$"), ("S", "ion $\\mathrm{SO_4^{2-}}$")):
    leg = [i_ for i_ in ions if i_ not in dedans and i_[0] == g_]
    n_ = noeud(c1, nom_)
    ok(len(leg) == 1 and proche(n_[2], leg[0][2]) and 0.1 <= n_[1] - leg[0][1] <= 0.35, f"énoncé 1 : légende {g_} à côté de son ion")
liquide = [r for r in rectangles(c1) if r[0] == "fSulfate"]
petit = [c for c in cercles(c1) if c[0] == "otMuted, line width=0.7pt"]
ok(len(liquide) == 1 and len(petit) == 1, "énoncé 1 : liquide et petit cercle de la loupe")
if liquide and petit:
    _, xa, ya, xb2, yb2 = liquide[0]
    _, px, py, pr = petit[0]
    ok(xa + pr < px < xb2 - pr and ya + pr < py < yb2 - pr, "énoncé 1 : le petit cercle de la loupe doit être dans la solution")


def tangentes(c_, petit_, grand_, quoi):
    """Les deux traits de la loupe touchent chaque cercle et y sont perpendiculaires au rayon."""
    traits = [s for s in segments(c_) if s[0] == "otMuted, line width=0.6pt"]
    ok(len(traits) == 2, f"{quoi} : deux traits de loupe")
    for _, x1, y1, x2, y2 in traits:
        for (cx, cy, r), (px_, py_) in ((petit_, (x1, y1)), (grand_, (x2, y2))):
            ok(proche(math.hypot(px_ - cx, py_ - cy), r, 0.004), f"{quoi} : un trait de loupe ne part pas du cercle")
            ok(abs((x2 - x1) * (px_ - cx) + (y2 - y1) * (py_ - cy)) / (math.hypot(x2 - x1, y2 - y1) * r) < 0.01, f"{quoi} : trait de loupe non tangent")


if petit:
    tangentes(c1, petit[0][1:], (bx, by, br), "énoncé 1")
fl = noeud(c1, "acétone")
ok(proche(fl[1], 1.2) and noeud(c1, "$\\mathrm{C_3H_6O}$")[1] == fl[1], "énoncé 1 : étiquette du flacon")

# --- Q1 : le modèle de l'acétone et la barre des masses
c2 = code.get("masse-d-une-molecule-d-acetone", "")
FILL_EL = {"cCarbone": "C", "cOxygene": "O", "white": "H"}
boules = [(FILL_EL.get(re.search(r"fill=([^,\]]*)", o).group(1), "?"), x, y, r) for o, x, y, r in cercles(c2) if "fill=" in o]
mol = [b for b in boules if b[1] < 3.8]
leg = [b for b in boules if b[1] >= 3.8]
ok({el: sum(1 for b in mol if b[0] == el) for el in ac} == ac and len(mol) == sum(ac.values()), "Q1 : nombre d’atomes du modèle ≠ formule")
ok(sorted(b[0] for b in leg) == ["C", "H", "O"], "Q1 : légende des couleurs")
R_ = {el: {b[3] for b in boules if b[0] == el} for el in "CHO"}
ok(all(len(v) == 1 for v in R_.values()), "Q1 : un seul rayon par élément")
rC, rO, rH = (next(iter(R_[el]), 1) for el in "COH")
ok(rC > rO > rH and abs(rO / rC - 152 / 170) < 0.06 and abs(rH / rC - 120 / 170) < 0.07, "Q1 : rayons des atomes (C > O > H)")
liens = []
for o, x1, y1, x2, y2 in segments(c2):
    if o.startswith("otInk!70"):
        a_ = [b for b in mol if proche(b[1], x1, 0.003) and proche(b[2], y1, 0.003)]
        b_ = [b for b in mol if proche(b[1], x2, 0.003) and proche(b[2], y2, 0.003)]
        if o == "otInk!70, line width=2pt":
            ok(len(a_) == 1 and len(b_) == 1, "Q1 : une liaison simple ne va pas d’un centre d’atome à l’autre")
            if a_ and b_:
                liens.append((a_[0], b_[0], 1))
        else:
            liens.append((("double",), (x1, y1, x2, y2), 2))
doubles = [l_[1] for l_ in liens if l_[2] == 2]
liens = [l_ for l_ in liens if l_[2] == 1]
ok(len(doubles) == 2, "Q1 : la double liaison C=O a deux traits")
if len(doubles) == 2:
    (a1, b1, a2, b2), (c1_, d1, c2_, d2) = doubles
    mx, my = (a1 + c1_) / 2, (b1 + d1) / 2
    nx, ny = (a2 + c2_) / 2, (b2 + d2) / 2
    ca = [b for b in mol if proche(b[1], mx, 0.004) and proche(b[2], my, 0.004)]
    cb = [b for b in mol if proche(b[1], nx, 0.004) and proche(b[2], ny, 0.004)]
    ok(len(ca) == 1 and len(cb) == 1 and {ca[0][0], cb[0][0]} == {"C", "O"}, "Q1 : la double liaison relie un C et le O")
    ok(proche(math.hypot(a1 - c1_, b1 - d1), 0.13, 0.004) and proche((a2 - a1) * (c1_ - a1) + (b2 - b1) * (d1 - b1), 0, 0.001)
       and proche(c2_ - c1_, a2 - a1, 0.001) and proche(d2 - d1, b2 - b1, 0.001), "Q1 : les deux traits de C=O sont parallèles et écartés")
    if ca and cb:
        liens.append((ca[0], cb[0], 2))
valence = {}
for a_, b_, o_ in liens:
    for at in (a_, b_):
        valence[at] = valence.get(at, 0) + o_
ok(all(valence.get(b) == {"C": 4, "O": 2, "H": 1}[b[0]] for b in mol), "Q1 : valences (C : 4, O : 2, H : 1)")
L_ = {k_: float(v_) for k_, v_ in FIG.EX1_LIAISON_CM.items()}
ok(proche(L_["C=O"] / L_["C-C"], 121 / 154, 0.001) and proche(L_["C-H"] / L_["C-C"], 109 / 154, 0.001), "Q1 : longueurs des liaisons ≠ proportions réelles")
for a_, b_, o_ in liens:
    paire = "".join(sorted(a_[0] + b_[0]))
    attendu = {"CC": L_["C-C"], "CO": L_["C=O"], "CH": L_["C-H"]}[paire]
    ok(proche(math.hypot(a_[1] - b_[1], a_[2] - b_[2]), attendu, 0.004), f"Q1 : longueur de la liaison {paire}")
centre = [b for b in mol if b[0] == "C" and sum(1 for l_ in liens if b in l_[:2] and "H" in (l_[0][0], l_[1][0])) == 0]
ok(len(centre) == 1, "Q1 : un carbone central sans hydrogène")
if centre:
    vois = [l_[1] if l_[0] == centre[0] else l_[0] for l_ in liens if centre[0] in l_[:2]]
    angs = sorted(math.degrees(math.atan2(v[2] - centre[0][2], v[1] - centre[0][1])) % 360 for v in vois)
    ok(len(angs) == 3 and all(proche((angs[(i + 1) % 3] - angs[i]) % 360, 120, 0.5) for i in range(3)), "Q1 : angles de 120° autour du carbone central")
    xs_ = centre[0][1]
    ok(all(any(c_[0] == b[0] and proche(c_[1], 2 * xs_ - b[1], 0.004) and proche(c_[2], b[2], 0.004) for c_ in mol) for b in mol),
       "Q1 : la molécule d’acétone est symétrique par rapport à l’axe C=O")
for i1 in range(len(mol)):
    for i2 in range(i1 + 1, len(mol)):
        a_, b_ = mol[i1], mol[i2]
        lie = any({id(a_), id(b_)} == {id(l_[0]), id(l_[1])} for l_ in liens)
        ok(math.hypot(a_[1] - b_[1], a_[2] - b_[2]) >= a_[3] + b_[3] + (0.1 if lie else 0.05), "Q1 : deux atomes se chevauchent")
for b in leg:
    t_ = {"C": "$3$ atomes de carbone", "H": "$6$ atomes d’hydrogène", "O": "$1$ atome d’oxygène"}[b[0]]
    n_ = noeud(c2, t_)
    ok(proche(n_[2], b[2]) and 0.3 <= n_[1] - b[1] <= 0.5, f"Q1 : légende {b[0]} à côté de sa boule")


def barre(c_, fills, x0, k, valeurs_, quoi, y0=None):
    """Rectangles accolés de la barre des masses : bords et largeurs = k × valeur."""
    rects = [r for r in rectangles(c_) if re.search(r"fill=([^,]*)$", r[0]) and re.search(r"fill=([^,]*)$", r[0]).group(1) in fills
             and (y0 is None or proche(r[2], y0))]
    rects.sort(key=lambda r: r[1])
    ok(len(rects) == len(valeurs_), f"{quoi} : {len(rects)} morceaux de barre")
    x = x0
    for r, v in zip(rects, valeurs_):
        ok(proche(r[1], x) and proche(r[3] - r[1], k * v), f"{quoi} : morceau de barre faux ({r[3] - r[1]:.3f} au lieu de {k * v:.3f})")
        x = r[3]
    return rects


k1 = float(FIG.EX1_BARRE_CM)
rects = barre(c2, ("cCarbone!20", "white", "cOxygene!25"), 0.3, k1, [float(n_ * {"C": mC, "H": mH, "O": mO}[el] * 10 ** 26) for el, n_ in FIG.EX1_ACETONE], "Q1")
for r, (el, n_), val in zip(rects, FIG.EX1_ACETONE, ("$5{,}97$", "$1{,}002$", "$2{,}66$")):
    mid = (r[1] + r[3]) / 2
    ok(proche(noeud(c2, f"${n_}$ {el}")[1], mid) and proche(noeud(c2, val)[1], mid), f"Q1 : étiquettes du morceau {el} pas centrées")
    ok(noeud(c2, f"${n_}$ {el}")[2] >= r[4] and noeud(c2, val)[2] <= r[2], f"Q1 : étiquettes du morceau {el} : au-dessus et en dessous")

# --- Q2 : l'atome et l'ion
c3 = code.get("masse-de-l-ion-cuivre-ii", "")
cu = sorted([c for c in cercles(c3) if "fill=fCuivre" in c[0]], key=lambda c: c[1])
ok(len(cu) == 2, "Q2 : un atome et un ion")
if len(cu) == 2:
    (_, xa, ya, ra), (_, xi, yi, ri) = cu
    ok(ri < ra and abs(ri / ra - 73 / 128) < 0.08 and proche(ya, yi), "Q2 : l’ion Cu²⁺ (73 pm) plus petit que l’atome (128 pm), même hauteur")
    fl_ = [s for s in segments(c3) if "Stealth" in s[0]]
    ok(len(fl_) == 1 and fl_[0][1] >= xa + ra and fl_[0][3] <= xi - ri and proche(fl_[0][2], ya) and proche(fl_[0][4], ya), "Q2 : la flèche va de l’atome à l’ion")
    el_ = [c for c in cercles(c3) if c[0] == "otNavy"]
    ok(len(el_) == FIG.EX1_ION[1] == 2 and all(xa + ra < c[1] < xi - ri for c in el_), "Q2 : les deux électrons, entre l’atome et l’ion")
    ok(proche(noeud(c3, "$\\mathrm{Cu}$")[1], xa) and proche(noeud(c3, "$\\mathrm{Cu^{2+}}$")[1], xi), "Q2 : noms au centre des boules")
    ok(proche(noeud(c3, "$1{,}06 \\times 10^{-25}$ kg")[1], xa) and proche(noeud(c3, "$\\approx 1{,}06 \\times 10^{-25}$ kg")[1], xi), "Q2 : masses sous leurs boules")
    ok(proche(noeud(c3, "$1{,}822 \\times 10^{-30}$ kg")[1], sum(c[1] for c in el_) / max(len(el_), 1)), "Q2 : masse des électrons sous les électrons")

# --- Q3 : les deux barres
c4 = code.get("ion-cuivre-ii-plus-lourd-que-la-molecule-d-acetone", "")
k3 = float(FIG.EX1_COMP_CM)
b4 = {o: (x1, x2, y1) for o, x1, y1, x2, y2 in rectangles(c4)}
axe = [s for s in segments(c4) if s[0] == "otInk, line width=0.8pt"]
ok(len(axe) == 1, "Q3 : un axe")
x0_ = axe[0][1] if axe else 0
ok(proche(b4.get("otInk, line width=0.8pt, fill=otNavy!18", (0, 0, 0))[1] - x0_, k3 * float(m_ac * 10 ** 26))
   and proche(b4.get("otInk, line width=0.8pt, fill=fCuivre", (0, 0, 0))[1] - x0_, k3 * float(m_ion * 10 ** 26))
   and all(proche(v[0], x0_) for v in b4.values()), "Q3 : longueurs des barres")
graduations = [s for s in segments(c4) if s[0] == "otInk, line width=0.6pt"]
ok([round((s[1] - x0_) / k3, 3) for s in graduations] == [0, 2, 4, 6, 8, 10], "Q3 : graduations")
for s, v in zip(graduations, range(0, 11, 2)):
    ok(proche(noeud(c4, f"${v}$")[1], s[1]), "Q3 : nombre sous sa graduation")
for txt, o in (("$9{,}63$", "otInk, line width=0.8pt, fill=otNavy!18"), ("$10{,}6$", "otInk, line width=0.8pt, fill=fCuivre")):
    n_ = noeud(c4, txt)
    ok(o in b4 and proche(n_[1], b4[o][1] - 0.08) and proche(n_[2], b4[o][2] + 0.25), f"Q3 : valeur {txt} au bout de sa barre")
for txt, o in (("acétone", "otInk, line width=0.8pt, fill=otNavy!18"), ("ion $\\mathrm{Cu^{2+}}$", "otInk, line width=0.8pt, fill=fCuivre")):
    n_ = noeud(c4, txt)
    ok(o in b4 and proche(n_[2], b4[o][2] + 0.25) and n_[1] < x0_, f"Q3 : nom {txt} devant sa barre")

# --- énoncé 2 : le ballon et la loupe
c5 = code.get("ballon-gonfle-avec-1-60-g-d-helium", "")
el5 = re.findall(rf"\\draw\[cBallon!70!black, line width=0.9pt, fill=fBallon\] \({NBX},{NBX}\) ellipse \({NBX} and {NBX}\);", c5)
ok(len(el5) == 1, "énoncé 2 : le ballon")
ex_, ey_, erx, ery = (float(v) for v in el5[0]) if el5 else (0, 0, 1, 1)
p5 = [c for c in cercles(c5) if c[0] == "otMuted, line width=0.7pt"]
g5 = [c for c in cercles(c5) if c[0] == "otMuted, line width=0.9pt, fill=white"]
ok(len(p5) == 1 and len(g5) == 1, "énoncé 2 : la loupe")
if p5 and g5:
    _, px, py, pr = p5[0]
    ok(all(((px + pr * math.cos(a) - ex_) / erx) ** 2 + ((py + pr * math.sin(a) - ey_) / ery) ** 2 < 1 for a in [i * math.pi / 18 for i in range(36)]),
       "énoncé 2 : le petit cercle de la loupe doit être dans le ballon")
    tangentes(c5, p5[0][1:], g5[0][1:], "énoncé 2")
    he = [c for c in cercles(c5) if "fill=cHelium!45" in c[0]]
    ok(len(he) == len(FIG.ATOMES_BULLE) >= 6 and all(math.hypot(c[1] - g5[0][1], c[2] - g5[0][2]) + c[3] <= g5[0][3] - 0.08 for c in he), "énoncé 2 : atomes d’hélium dans la loupe")
    ok(all(math.hypot(a_[1] - b_[1], a_[2] - b_[2]) >= 2 * (a_[3] + b_[3]) for i_, a_ in enumerate(he) for b_ in he[i_ + 1:]), "énoncé 2 : un gaz, des atomes séparés (au moins un diamètre entre deux atomes)")
ok(proche(noeud(c5, "$1{,}60$ g")[1], ex_) and proche(noeud(c5, "d’hélium")[1], ex_), "énoncé 2 : masse écrite dans le ballon")

# --- calculs en chaîne


def verifie_chaine(c_, quoi, n_boites, n_colonnes=1):
    """Encadrés centrés sur une même verticale, reliés par des flèches qui descendent du bas de l'un au haut du suivant."""
    bx_ = sorted([r for r in rectangles(c_) if "rounded corners=4pt" in r[0] and "line width=1pt" in r[0]], key=lambda r: -r[2])
    colonnes = {}
    for r in bx_:
        colonnes.setdefault(round((r[1] + r[3]) / 2, 3), []).append(r)
    fl_ = [s for s in segments(c_) if "Stealth" in s[0]]
    ok(sum(len(v) for v in colonnes.values()) == n_boites and len(colonnes) == n_colonnes, f"{quoi} : {n_boites} encadrés sur {n_colonnes} colonne(s)")
    ok(len(fl_) == n_boites - n_colonnes, f"{quoi} : une flèche entre deux encadrés qui se suivent")
    for x, col in colonnes.items():
        col.sort(key=lambda r: -r[2])
        for haut_, bas_ in zip(col, col[1:]):
            f_ = [s for s in fl_ if proche(s[1], x) and proche(s[3], x) and proche(s[2], haut_[2] - 0.06) and proche(s[4], bas_[4] + 0.06)]
            ok(len(f_) == 1, f"{quoi} : flèche entre deux encadrés")
    return colonnes


verifie_chaine(code.get("nombre-d-atomes-d-helium-du-ballon", ""), "Ex2 Q1", 2)
verifie_chaine(code.get("petit-ballon-de-0-150-mol-d-helium", ""), "Ex2 Q4", 3)
cols13 = verifie_chaine(code.get("quantites-de-matiere-d-argent-et-de-cuivre", ""), "Ex3 Q3", 4, 2)
verifie_chaine(code.get("nombre-de-molecules-d-un-comprime", ""), "Ex4 Q2", 2)
verifie_chaine(code.get("quantite-de-matiere-d-un-comprime", ""), "Ex4 Q3", 2)
c13 = code.get("quantites-de-matiere-d-argent-et-de-cuivre", "")
for nom_, txt in (("argent", "$N = 6{,}20 \\times 10^{22}$"), ("cuivre", "$N = 8{,}49 \\times 10^{21}$")):
    ok(proche(noeud(c13, nom_)[1], noeud(c13, txt)[1]), f"Ex3 Q3 : colonne {nom_}")

# --- Ex2 Q2 : la barre d'une mole
c7 = code.get("quantite-de-matiere-d-helium-0-400-mol", "")
r7 = {o: (a, b, c, d) for o, a, b, c, d in rectangles(c7)}
tout7 = r7.get("otNavy, line width=1pt, fill=white", (0, 0, 1, 1))
plein7 = r7.get("otNavy, line width=1pt, fill=fBallon", (0, 0, 1, 1))
L7 = tout7[2] - tout7[0]
ok(proche(L7, float(FIG.EX2_MOLE_CM)) and proche(plein7[0], tout7[0]) and proche((plein7[2] - plein7[0]) / L7, float(N2 / NA2), 0.0005), "Ex2 Q2 : part de la mole remplie par le ballon")
for txt, x in (("$0$", tout7[0]), ("$0{,}400$ mol", plein7[2]), ("$1$ mol", tout7[2])):
    ok(proche(noeud(c7, txt)[1], x), f"Ex2 Q2 : « {txt} » sous sa graduation")
ok(proche(noeud(c7, "ballon")[1], (plein7[0] + plein7[2]) / 2), "Ex2 Q2 : « ballon » dans la partie remplie")

# --- Ex2 Q3 : les deux axes
c8 = code.get("masse-d-une-mole-d-helium-4-00-g", "")
gr8 = [s for s in segments(c8) if s[0] == "otInk, line width=0.7pt"]
haut8 = sorted(s[1] for s in gr8 if s[2] > 0.8)
bas8 = sorted(s[1] for s in gr8 if s[2] < 0.8)
ok(len(haut8) == len(bas8) == 3 and all(proche(a, b) for a, b in zip(haut8, bas8)), "Ex2 Q3 : graduations des deux axes alignées")
if len(haut8) == 3:
    x0, xb, xm = haut8
    ok(proche((xb - x0) / (xm - x0), float(m2 / 1000 / m_mole), 0.0005) and proche((xb - x0) / (xm - x0), float(N2 / NA2), 0.0005)
       and proche(xm - x0, float(FIG.EX2_AXES_CM)), "Ex2 Q3 : le ballon et la mole à l’échelle")
    tirets = [s for s in segments(c8) if "dash pattern" in s[0]]
    ok(sorted(s[1] for s in tirets) == [xb, xm] and all(proche(s[1], s[3]) for s in tirets), "Ex2 Q3 : pointillés verticaux")
    y_haut = [(s[2] + s[4]) / 2 for s in gr8 if s[2] > 0.8]
    y_bas = [(s[2] + s[4]) / 2 for s in gr8 if s[2] < 0.8]
    ok(len(set(y_haut)) == 1 and len(set(y_bas)) == 1 and all(proche(min(s[2], s[4]), y_bas[0] + 0.14) and proche(max(s[2], s[4]), y_haut[0] - 0.14) for s in tirets),
       "Ex2 Q3 : les pointillés vont d’un axe à l’autre")
    noms8 = noeuds(c8)
    for txt, x, haut_ in (("$0{,}400$ mol", xb, True), ("$1$ mol", xm, True), ("$1{,}60$ g", xb, False), ("$4{,}00$ g", xm, False)):
        n_ = noeud(c8, txt)
        ok(proche(n_[1], x) and (n_[2] > 1.6 if haut_ else n_[2] < 0), f"Ex2 Q3 : « {txt} » sur son axe")
    zeros = sorted(n_[2] for n_ in noms8 if n_[3] == "$0$" and proche(n_[1], x0))
    ok(len(zeros) == 2, "Ex2 Q3 : les deux zéros")
    ok(noeud(c8, "ballon")[1] > xb and noeud(c8, "une mole")[1] < xm, "Ex2 Q3 : « ballon » et « une mole » à côté de leurs pointillés")

# --- énoncé 3 : le bracelet sur la balance
c10 = code.get("bracelet-en-argent-925-sur-une-balance", "")
ell = re.findall(rf"ellipse \(1\.0 and 0\.3\);", c10)
yb_ = float(FIG.EX3_BRACELET_Y)
ok(len(ell) == 2 and proche(yb_ - 0.1 - 0.3, 0, 0.001), "énoncé 3 : le bracelet repose sur le plateau")
ok(f"({FIG.f2(2.0)},{FIG.f2(yb_ - 0.1)}) ellipse (1.0 and 0.3)" in c10 and f"({FIG.f2(2.0)},{FIG.f2(yb_)}) ellipse (1.0 and 0.3)" in c10, "énoncé 3 : jonc centré sur la balance")
ok(noeud(c10, "bracelet de Yasmine")[2] >= yb_ + 0.3, "énoncé 3 : nom au-dessus du bracelet")
socle = [r for r in rectangles(c10) if "fill=otNavy!6" in r[0] or "fill=otInk!10" in r[0]]
ok(len(socle) == 2 and all(proche((r[1] + r[3]) / 2, 2.0) for r in socle) and proche(noeud(c10, "$12{,}0$ g")[1], 2.0)
   and any(proche(r[4], 0) and r[1] < 2.0 - 1.0 and r[3] > 2.0 + 1.0 for r in socle), "énoncé 3 : le bracelet est posé au milieu du plateau de la balance")

# --- Ex3 Q1 : la barre du bracelet
c11 = code.get("masses-d-argent-et-de-cuivre-du-bracelet", "")
k11 = float(FIG.EX3_MASSE_CM)
r11 = barre(c11, ("fArgent", "fCuivre"), 0.6, k11, [float(m_ag), float(m_cu)], "Ex3 Q1")
if len(r11) == 2:
    xc = (r11[1][1] + r11[1][3]) / 2
    ok(proche(noeud(c11, "$7{,}5$ \\%")[1], xc) and proche(noeud(c11, "$92{,}5$ \\%")[1], (r11[0][1] + r11[0][3]) / 2), "Ex3 Q1 : pourcentages sous leurs morceaux")
    ok(proche(noeud(c11, "argent : $11{,}1$ g")[1], (r11[0][1] + r11[0][3]) / 2), "Ex3 Q1 : « argent » dans son morceau")
    rap = [s for s in segments(c11) if s[0] == "otMuted, line width=0.6pt"]
    ok(len(rap) == 1 and proche(rap[0][1], xc) and proche(rap[0][3], xc) and proche(rap[0][2], r11[1][4] + 0.02), "Ex3 Q1 : trait de rappel du cuivre")
    n_ = noeud(c11, "cuivre : $0{,}900$ g")
    ok(rap and proche(n_[1], xc + 0.08) and proche(n_[2], rap[0][4] + 0.02), "Ex3 Q1 : étiquette du cuivre au bout du trait")
    fl_ = [(s[1], s[3]) for s in segments(c11) if "Stealth" in s[0] and s[2] == s[4] == -0.72]
    ok(len(fl_) == 1 and proche(float(fl_[0][0]), r11[0][1]) and proche(float(fl_[0][1]), r11[1][3]), "Ex3 Q1 : cote de tout le bracelet")

# --- Ex3 Q2 : les nombres d'atomes
c12 = code.get("nombres-d-atomes-d-argent-et-de-cuivre", "")
k12 = float(FIG.EX3_N_CM)
r12 = {("Ag" if "fArgent" in o else "Cu"): (a, b, c, d) for o, a, b, c, d in rectangles(c12)}
ok(proche(r12.get("Ag", (0, 0, 0, 0))[2] - r12.get("Ag", (0, 0, 0, 0))[0], k12 * float(N_ag / 10 ** 21))
   and proche(r12.get("Cu", (0, 0, 0, 0))[2] - r12.get("Cu", (0, 0, 0, 0))[0], k12 * float(N_cu / 10 ** 21))
   and proche(r12.get("Ag", (0,))[0], r12.get("Cu", (1,))[0]), "Ex3 Q2 : barres à l’échelle des nombres d’atomes")
base = [s for s in segments(c12) if s[0] == "otInk, line width=0.9pt"]
ok(len(base) == 1 and proche(base[0][1], r12.get("Ag", (0,))[0]), "Ex3 Q2 : les barres partent de la même ligne")
ok(proche(noeud(c12, "argent")[2], (r12.get("Ag", (0, 0, 0, 0))[1] + r12.get("Ag", (0, 0, 0, 0))[3]) / 2)
   and proche(noeud(c12, "cuivre")[2], (r12.get("Cu", (0, 0, 0, 0))[1] + r12.get("Cu", (0, 0, 0, 0))[3]) / 2), "Ex3 Q2 : noms devant leurs barres")
ok(proche(noeud(c12, "$8{,}49 \\times 10^{21}$ atomes")[1], r12.get("Cu", (0, 0, 0, 0))[2] + 0.12), "Ex3 Q2 : valeur au bout de la barre du cuivre")

# --- Ex3 Q4 : les barres de 100 %
c14 = code.get("part-des-atomes-de-cuivre-12-pourcent", "")
k14 = float(FIG.EX3_POURCENT_CM)
for y, (pag, pcu) in ((1.75, (p_ag, p_cu)), (0.0, (100 - N_cu / (N_ag + N_cu) * 100, N_cu / (N_ag + N_cu) * 100))):
    r_ = barre(c14, ("fArgent", "fCuivre"), 0.5, k14, [float(pag), float(pcu)], f"Ex3 Q4 (y = {y})", y0=y)
    if len(r_) == 2:
        ok(proche(r_[1][3] - r_[0][1], k14 * 100), "Ex3 Q4 : une barre de 100 %")
ok(noeud(c14, "en masse")[2] > noeud(c14, "en nombre d’atomes")[2] + 1, "Ex3 Q4 : titres des barres")

# --- Ex4 Q1 : les atomes et la barre de la vitamine C
c16 = code.get("masse-d-une-molecule-de-vitamine-c", "")
b16 = [(FILL_EL.get(re.search(r"fill=([^,\]]*)", o).group(1), "?"), x, y, r) for o, x, y, r in cercles(c16)]
ok({el: sum(1 for b in b16 if b[0] == el) for el in vc} == vc and len(b16) == sum(vc.values()), "Ex4 Q1 : atomes dessinés ≠ formule")
ok(all(proche(b[3], FIG.RAYON[b[0]] * FIG.EX4_BOULES) for b in b16) and len({b[2] for b in b16}) == 1, "Ex4 Q1 : tailles des atomes, sur une ligne")
b16.sort(key=lambda b: b[1])
ok(all(b16[i + 1][1] - b16[i + 1][3] - (b16[i][1] + b16[i][3]) >= 0.03 for i in range(len(b16) - 1)), "Ex4 Q1 : atomes qui se touchent")
for el, n_ in vc.items():
    grp = [b for b in b16 if b[0] == el]
    if grp:
        ok(proche(noeud(c16, f"${n_}$ {el}")[1], (grp[0][1] - grp[0][3] + grp[-1][1] + grp[-1][3]) / 2), f"Ex4 Q1 : « {n_} {el} » sous son groupe")
k16 = float(FIG.EX4_BARRE_CM)
r16 = barre(c16, ("cCarbone!20", "white", "cOxygene!25"), 0.45, k16, [float(n_ * {"C": mC, "H": mH, "O": mO}[el] * 10 ** 26) for el, n_ in FIG.EX4_VITC], "Ex4 Q1")
for r, val in zip(r16, ("$11{,}94$", "$1{,}336$", "$15{,}96$")):
    ok(proche(noeud(c16, val)[1], (r[1] + r[3]) / 2), f"Ex4 Q1 : valeur {val} centrée")
if len(r16) == 3:
    rap = [s for s in segments(c16) if s[0] == "otMuted, line width=0.6pt"]
    ok(len(rap) == 1 and proche(rap[0][1], (r16[1][1] + r16[1][3]) / 2) and proche(rap[0][2], r16[1][2] - 0.02), "Ex4 Q1 : trait de rappel de l’hydrogène")

# --- Ex4 Q4 : le comprimé et les verres
c19 = code.get("cinq-verres-de-jus-d-orange-pour-un-comprime", "")
k19 = float(FIG.EX4_MOL_CM) * 1000
comp = [r for r in rectangles(c19) if "fill=fComprime" in r[0]]
seg = sorted([r for r in rectangles(c19) if "fill=fJus!45" in r[0]], key=lambda r: r[1])
ok(len(comp) == 1 and proche(comp[0][3] - comp[0][1], k19 * float(arr(N4) / NA4)), "Ex4 Q4 : barre du comprimé à l’échelle")
ok(len(seg) == round(verres) and all(proche(r[3] - r[1], k19 * float(n_verre)) for r in seg) and comp and proche(seg[0][1], comp[0][1])
   and all(proche(seg[i][3], seg[i + 1][1]) for i in range(len(seg) - 1)), "Ex4 Q4 : verres mis bout à bout")
ti = [s for s in segments(c19) if "dash pattern" in s[0]]
ok(len(ti) == 1 and comp and proche(ti[0][1], comp[0][3]) and proche(ti[0][3], comp[0][3]), "Ex4 Q4 : pointillé au bout du comprimé")
jus19 = re.findall(rf"\\fill\[fJus\] \({NBX},{NBX}\) -- \({NBX},{NBX}\) -- \({NBX},{NBX}\) -- \({NBX},{NBX}\) -- cycle;", c19)
ok(len(jus19) == len(seg) and all(sum(1 for r in seg if r[1] < min(float(v) for v in j_[0::2]) and max(float(v) for v in j_[0::2]) < r[3]
                                      and r[2] < min(float(v) for v in j_[1::2]) and max(float(v) for v in j_[1::2]) < r[4]) == 1 for j_ in jus19),
   "Ex4 Q4 : un verre dessiné dans chaque morceau")

# --- énoncé 4 : le comprimé et le verre
c15 = code.get("comprime-de-vitamine-c-et-verre-de-jus-d-orange", "")
ok(noeud(c15, "$500$ mg")[1] == noeud(c15, "comprimé de vitamine C")[1] == noeud(c15, "$\\mathrm{C_6H_8O_6}$")[1], "énoncé 4 : textes du comprimé alignés")
ok(proche(noeud(c15, "$200$ mL")[1], noeud(c15, "jus d’orange")[1]), "énoncé 4 : volume écrit dans le verre")

# --- descriptions des images (exactes)
ALTS = [f["alt"] for f in json.loads((ICI / "formulaire.md").read_text(encoding="utf-8").split("\n---\n")[0].removeprefix("---\n"))["figures"]] \
    if "QM_TEXTE" not in os.environ else None
ALTS_ATTENDUS = [
    "Sur la paillasse : à gauche, un flacon d’acétone, de formule C₃H₆O ; à droite, un bécher de solution bleue de sulfate de cuivre et, dans une loupe, les ions de la solution : trois ions cuivre Cu²⁺ et trois ions sulfate SO₄²⁻",
    "Le modèle de la molécule d’acétone C₃H₆O : 3 atomes de carbone, 6 atomes d’hydrogène et 1 atome d’oxygène ; en dessous, la barre des masses, en 10⁻²⁶ kg : 5,97 pour les 3 C, 1,002 pour les 6 H et 2,66 pour l’atome O ; 5,97 + 1,002 + 2,66 = 9,632, donc m ≈ 9,63 × 10⁻²⁶ kg",
    "Un atome de cuivre Cu, de masse 1,06 × 10⁻²⁵ kg, perd 2 électrons et devient l’ion Cu²⁺, dessiné plus petit ; les deux électrons ont une masse de 2 × 9,11 × 10⁻³¹ = 1,822 × 10⁻³⁰ kg, et 1,06 × 10⁻²⁵ ÷ 1,822 × 10⁻³⁰ ≈ 5,8 × 10⁴ : leur masse est négligeable, l’ion garde 1,06 × 10⁻²⁵ kg",
    "Deux barres de masses, en 10⁻²⁶ kg : la molécule d’acétone, 9,63, et l’ion Cu²⁺, 10,6, la plus longue ; 10,6 ÷ 9,63 ≈ 1,10, l’ion est environ 1,10 fois plus lourd",
    "Un ballon gonflé avec 1,60 g d’hélium, à côté de la bouteille d’hélium ; une loupe montre le gaz du ballon, formé d’atomes d’hélium isolés, éloignés les uns des autres",
    "Calcul en chaîne : la masse m = 1,60 g = 1,60 × 10⁻³ kg, divisée par la masse d’un atome d’hélium, 6,65 × 10⁻²⁷ kg, donne N ≈ 2,41 × 10²³ atomes ; 1,60 ÷ 6,65 ≈ 0,241 et 10⁻³ ÷ 10⁻²⁷ = 10²⁴",
    "Une barre représente une mole, soit 6,02 × 10²³ atomes ; le ballon, 2,41 × 10²³ atomes, en remplit un peu moins de la moitié : n = 2,41 × 10²³ ÷ 6,02 × 10²³ ≈ 0,400 mol",
    "Deux axes gradués à la même échelle, la quantité de matière n et la masse m : le ballon, 0,400 mol, correspond à 1,60 g, et une mole à 4,00 g ; 6,02 × 10²³ × 6,65 × 10⁻²⁷ ≈ 4,00 × 10⁻³ kg, et contrôle : 1,60 ÷ 0,400 = 4,00 g",
    "Calcul en chaîne pour le petit ballon : n = 0,150 mol, multiplié par NA = 6,02 × 10²³ mol⁻¹, donne N = 9,03 × 10²² atomes ; multiplié par la masse d’un atome, 6,65 × 10⁻²⁷ kg, il donne m ≈ 6,00 × 10⁻⁴ kg, soit 0,600 g ; contrôle : 0,150 × 4,00 = 0,600 g",
    "Le bracelet de Yasmine posé sur une balance qui affiche 12,0 g ; à côté, sa composition en masse : argent 925, avec 92,5 % d’argent et 7,5 % de cuivre",
    "Une barre de 12,0 g partagée en deux : 11,1 g d’argent, 92,5 % de la masse, et 0,900 g de cuivre, 7,5 % ; 12,0 × 92,5 ÷ 100 = 11,1 g et 12,0 − 11,1 = 0,900 g",
    "Deux barres à la même échelle : 6,20 × 10²² atomes d’argent et 8,49 × 10²¹ atomes de cuivre, une barre plus de sept fois plus courte ; les masses en kilogrammes : 11,1 g = 1,11 × 10⁻² kg et 0,900 g = 9,00 × 10⁻⁴ kg",
    "Deux calculs côte à côte : pour l’argent, N = 6,20 × 10²² divisé par NA donne n ≈ 0,103 mol ; pour le cuivre, N = 8,49 × 10²¹ divisé par NA donne n ≈ 1,41 × 10⁻² mol ; NA = 6,02 × 10²³ mol⁻¹",
    "Deux barres de 100 % : en masse, 92,5 % d’argent et 7,5 % de cuivre ; en nombre d’atomes, 88,0 % d’argent et 12,0 % de cuivre ; 8,49 × 10²¹ ÷ 7,049 × 10²² ≈ 0,120, soit 12,0 %",
    "Un comprimé de vitamine C, C₆H₈O₆, qui en contient 500 mg, à côté d’un verre de 200 mL de jus d’orange et d’une demi-orange",
    "Les 20 atomes de la molécule de vitamine C : 6 de carbone, 8 d’hydrogène et 6 d’oxygène ; la barre des masses, en 10⁻²⁶ kg : 11,94 pour les 6 C, 1,336 pour les 8 H et 15,96 pour les 6 O ; 11,94 + 1,336 + 15,96 = 29,236, donc m ≈ 2,92 × 10⁻²⁵ kg",
    "Calcul en chaîne : la masse m = 500 mg = 5,00 × 10⁻⁴ kg, divisée par la masse d’une molécule, 2,92 × 10⁻²⁵ kg, donne N ≈ 1,71 × 10²¹ molécules ; 5,00 ÷ 2,92 ≈ 1,71 et 10⁻⁴ ÷ 10⁻²⁵ = 10²¹",
    "Suite du calcul en chaîne : N ≈ 1,71 × 10²¹ molécules, divisé par NA = 6,02 × 10²³ mol⁻¹, donne n ≈ 2,84 × 10⁻³ mol ; 1,71 ÷ 6,02 ≈ 0,284 et 10²¹ ÷ 10²³ = 10⁻²",
    "En haut, la barre du comprimé, 2,84 × 10⁻³ mol ; en dessous, cinq verres de jus d’orange de 5,7 × 10⁻⁴ mol chacun, mis bout à bout, qui atteignent presque la même longueur ; 2,84 × 10⁻³ ÷ 5,7 × 10⁻⁴ ≈ 4,98, environ 5 verres",
    "Aperçu : exercices corrigés sur la quantité de matière en Seconde, avec un ballon d’hélium",
]
ok([f["alt"] for f in INFO["figures"]] == ALTS_ATTENDUS, "descriptions des images ≠ attendues")
ok(f"{sum(vc.values())} atomes de la molécule de vitamine C" in ALTS_ATTENDUS[15] and arr(N_ag) / arr(N_cu) > 7 and dec(100 - part * 100, 1) == "88{,}0",
   "descriptions : nombres recalculés")
FAQ_ATTENDUE = [
    ["Comment calculer la masse d’une molécule ?", "On additionne les masses des atomes qui la composent, en multipliant chacune par l’indice de la formule brute. Pour le dioxyde d’azote NO₂ : m = m(N) + 2 × m(O) = 2,33 × 10⁻²⁶ + 2 × 2,66 × 10⁻²⁶ = 7,65 × 10⁻²⁶ kg. Un ion a pratiquement la masse de l’atome dont il provient, car les électrons sont très légers."],
    ["Comment calculer le nombre d’entités d’un échantillon ?", "On divise la masse de l’échantillon par la masse d’une entité, les deux en kilogrammes : N = m / m(entité). N est un nombre, sans unité. Un échantillon de 1,0 g de sodium contient N = 1,0 × 10⁻³ / 3,82 × 10⁻²⁶ ≈ 2,6 × 10²² atomes."],
    ["Comment calculer une quantité de matière en Seconde ?", "On divise le nombre d’entités par la constante d’Avogadro : n = N / NA, avec NA = 6,02 × 10²³ mol⁻¹. Un échantillon de 3,01 × 10²² molécules contient n = 3,01 × 10²² / 6,02 × 10²³ = 0,0500 mol, un vingtième de mole."],
    ["Qu’est-ce que la constante d’Avogadro ?", "C’est le nombre d’entités contenues dans une mole : NA ≈ 6,02 × 10²³ mol⁻¹, une valeur fixée exactement depuis 2019. Une mole d’atomes de calcium, de masse 6,66 × 10⁻²⁶ kg chacun, a ainsi une masse de 6,02 × 10²³ × 6,66 × 10⁻²⁶ ≈ 4,01 × 10⁻² kg, soit 40,1 g."],
    ["Comment passer d’une quantité de matière à une masse ?", "On remonte la chaîne : N = n × NA donne le nombre d’entités, puis m = N × m(entité) donne la masse, en kilogrammes. Pour 0,500 mol d’atomes de potassium, de masse 6,49 × 10⁻²⁶ kg chacun : N = 0,500 × 6,02 × 10²³ = 3,01 × 10²³ atomes, et m = 3,01 × 10²³ × 6,49 × 10⁻²⁶ ≈ 1,95 × 10⁻² kg, soit 19,5 g."],
    ["Pourquoi compte-t-on les entités en moles ?", "Parce qu’elles sont minuscules et innombrables : quelques grammes de matière en contiennent plus de mille milliards de milliards. La mole les regroupe par paquets de 6,02 × 10²³, ce qui donne des nombres simples : 2 mol au lieu de 1,204 × 10²⁴ entités, puisque 2 × 6,02 × 10²³ = 1,204 × 10²⁴."],
]
ok(INFO["faq"] == FAQ_ATTENDUE, "FAQ ≠ attendue")
ok(F("1.0e-3") / F("3.82e-26") > 10 ** 21 and 2 * F("6.02e23") == F("1.204e24"), "FAQ : plus de mille milliards de milliards")
for deja in ("7{,}65", "3{,}82", "0{,}0500", "6{,}66", "6{,}49", "19{,}5", "40{,}1", "1{,}204", "3{,}01", "2{,}33", "sodium", "potassium", "calcium", "azote"):
    ok(deja not in CORPS, f"exemple de la FAQ repris dans les exercices : {deja}")

# --- carte
cc_ = code.get("carte-exercices-quantite-de-matiere", "")
ok(cc_.count(r"ellipse (0.720 and 0.920)") == 1, "carte : un ballon")


# ---------------------------------------------------------------- 4. Forme de la page
from PIL import Image  # noqa: E402

EXAMEN = "Type bac"
ok(len(INFO["titreSeo"]) <= 65, f"titreSeo trop long ({len(INFO['titreSeo'])})")
ok(140 <= len(INFO["description"]) <= 160, f"description : {len(INFO['description'])} caractères")
ok(all(re.search(r"\b4 exercices\b", INFO[c_]) for c_ in ("description", "chapo", "resume")), "nombre d'exercices annoncé")
ok(INFO["niveaux"] == ["Lycée"] and INFO["theme"] == "Seconde · Quantité de matière" and INFO.get("section") == "seconde" and "chapitresLies" not in INFO
   and "anciennesAdresses" not in INFO, "niveau, thème et classe")
ok(ICI.parent.name == "exercices-corriges-physique-chimie" and INFO["slug"] == SLUG == "quantite-de-matiere-seconde" and INFO["titreCourt"] == "Quantité de matière",
   "rubrique, adresse et titre court")
ok(INFO["titre"] == "Quantité de matière : exercices corrigés (Seconde)" and "brevet" not in TEXTE.lower(), "titre ; pas de « brevet » au lycée")
ok(INFO["titreSeo"] == "Quantité de matière : exercices corrigés 2de, mole et Avogadro", "titre pour les moteurs de recherche")
ok(set(re.findall(r"argent (\d+)", TEXTE)) == {"925"} and len(re.findall(r"argent \d+", TEXTE)) == 5, "argent 925 partout")
ok("les puissances de $10$ calculés à part, puis un résultat arrondi à trois chiffres significatifs" in CORPS
   and "et le [tableau des puissances de 10](/ressources-gratuites/tables/puissances-de-10-prefixes/)" in CORPS, "conseils et liens de l’introduction")
ok("Retrouver ce résultat à partir des questions 1 et 2.\n" in EN[2] and "Contrôle avec la question 3 : " in question(2, 4), "renvois aux questions précédentes")
ok(INFO["typeRessource"] == ["Exercices corrigés", "Exercice"] and INFO["publie"] == INFO["modifie"] == "2026-12-11" and INFO["vignette"] == "carte-exercices-quantite-de-matiere",
   "type de ressource, dates, vignette")
ok(len(re.findall(r"^## Exercice \d+ : .* \{Lycée\}$", CORPS, re.M)) == 4, "4 exercices de niveau Lycée")
niveaux = re.findall(r"^\| (\d) \| [^|]+ \| ([^|]+) \|$", CORPS, re.M)
ok([k for k, _ in niveaux] == list("1234"), "tableau des exercices")
for k, niv in niveaux:
    ok(re.search(rf"^## Exercice {k} :.*\n\n\*[^*\n]*· {re.escape(niv.strip())} ·", CORPS, re.M) is not None, f"Ex{k} : niveau du tableau ≠ niveau de l'exercice")
for k, th in re.findall(r"^\| (\d) \| ([^|]+) \| [^|]+ \|$", CORPS, re.M):
    ok(f"## Exercice {k} : {th.strip()} {{Lycée}}" in CORPS, f"Ex{k} : thème du tableau ≠ titre")
ok([niv.strip() for _, niv in niveaux] == ["Facile", "Moyen", "Moyen", EXAMEN], f"niveaux : Facile, Moyen, Moyen, {EXAMEN}")
THEMES = ["*Formule brute, masse d’une entité, écriture scientifique · Facile · 15 minutes*",
          "*Nombre d’entités, quantité de matière, masse d’une mole · Moyen · 25 minutes*",
          "*Pourcentage en masse, nombre d’atomes, quantité de matière · Moyen · 25 minutes*",
          "*Masse d’une molécule, nombre d’entités, quantité de matière · Type bac · 35 minutes*"]
ok(re.findall(r"^\*[^*\n]+\*$", CORPS, re.M) == THEMES, "lignes de thème des exercices")
for k in sorted(EN):
    ok([int(n_) for n_ in re.findall(r"^(\d+)\. ", EN[k], re.M)] == list(range(1, QUESTIONS[k] + 1)), f"Ex{k} : numéros des questions posées")
    ok([int(n_) for n_ in re.findall(r"^#### Question (\d+) :", CO[k], re.M)] == list(range(1, QUESTIONS[k] + 1)), f"Ex{k} : numéros des questions corrigées")
figs = INFO["figures"]
appels = [int(k) for k in re.findall(r"\[IMAGE_(\d+)\]", CORPS)]
ok(appels == list(range(1, len(figs))) and len(figs) == 20, f"appels d'images {appels} pour {len(figs)} figures")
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
        ok(re.search(r"\$[^$]*\d[^$]*\$", attention) is not None, f"Ex{k} « {qq.splitlines()[0]} » : l’erreur fréquente sans calcul")
        ok(qq.index("[IMAGE_") < qq.index("::: resultat"), f"Ex{k} « {qq.splitlines()[0]} » : le schéma doit précéder le résultat")
ok(CORPS.count("[ABONNEMENT]") == 1 and CORPS.count("[OUTIL]") == 0 and "outil" not in INFO, "marqueurs : abonnement, pas d’outil")
ok(CORPS.index("## Exercice 2") < CORPS.index("[ABONNEMENT]") < CORPS.index("## Exercice 3"), "abonnement après l’exercice 2")
ok(CORPS.count("[CORRECTION]") == CORPS.count("[FIN_CORRECTION]") == 4
   and all(l_ in ("[CORRECTION]", "[FIN_CORRECTION]") for l_ in re.findall(r"^.*\[(?:FIN_)?CORRECTION\].*$", CORPS, re.M)), "4 corrections repliées, marqueurs seuls sur leur ligne")
ok("«" not in CORPS and "»" not in CORPS, "pas de guillemets dans les exercices")
ok(INFO["liees"] == ["physique-chimie/quantite-de-matiere-concentration", "physique-chimie/tableau-periodique", "physique-chimie/unites-si-constantes-physiques",
                     "tables/puissances-de-10-prefixes", "exercices-corriges-physique-chimie/atomes-et-ions-3e"], "pages liées")
for chemin in INFO["liees"]:
    ok((FRONT / "contenu" / chemin / "formulaire.md").exists(), f"page liée introuvable : {chemin}")
autre = formulaire_qm
retour = json.loads(autre.split("\n---\n")[0].removeprefix("---\n"))
ok(f"exercices-corriges-physique-chimie/{SLUG}" in retour.get("liees", []), "lien retour absent : formulaire de la quantité de matière")
partie_v = autre.split("## V. Les entités et la mole", 1)[-1].split("## VI.", 1)[0]
ok(f"/ressources-gratuites/exercices-corriges-physique-chimie/{SLUG}/" in partie_v, "lien dans le texte absent : partie V du formulaire de la quantité de matière")
for lien in re.findall(r"\]\((/ressources-gratuites/[^)]*)\)", CORPS):
    ok(lien.endswith("/"), f"lien sans « / » final : {lien}")
    ok((FRONT / "contenu" / lien.removeprefix("/ressources-gratuites/").strip("/") / "formulaire.md").exists(), f"lien mort : {lien}")
ok(len(re.findall(r"\]\((/ressources-gratuites/[^)]*)\)", CORPS)) == 3, "trois liens dans le texte")
# lien vers la page des atomes et des ions (3e), ajouté le 14/12/2026 à la fin de l'introduction
ok(CORPS.count("Au collège, les [exercices corrigés sur les atomes et les ions](/ressources-gratuites/exercices-corriges-physique-chimie/atomes-et-ions-3e/) "
               "revoient la composition d’un atome, la formation d’un ion et la masse du noyau.") == 1
   and CORPS.index("/atomes-et-ions-3e/") < CORPS.index("## Exercice 1"), "lien vers les atomes et les ions (3e) dans l’introduction")
# redirection de l'ancien chapitre « compter les entités, la mole » de Seconde (retraits.mjs)
retraits = (FRONT / "scripts" / "ressources" / "retraits.mjs").read_text(encoding="utf-8")
bloc_r = re.search(rf"'{SLUG}': \[(.*?)\]", retraits, re.S)
ok(bloc_r is not None and set(re.findall(r"'([^']+)'", bloc_r.group(1))) == {"seconde/compter-les-entites-la-mole"},
   "retraits.mjs : le chapitre « compter les entités, la mole » n’est pas redirigé vers la page")
ok(retraits.count("'seconde/compter-les-entites-la-mole'") == 1, "retraits.mjs : seconde/compter-les-entites-la-mole cité plusieurs fois")
sans_maths = re.sub(r"\$[^$]+\$", "", re.sub(r"\$\$.+?\$\$", "", CORPS, flags=re.S))
ok("'" not in sans_maths, "apostrophes typographiques")
ok("'" not in json.dumps(INFO, ensure_ascii=False), "apostrophes typographiques (en-tête)")
ok("sweelco" not in TEXTE.lower() and "OPTITAB" not in TEXTE, "noms interdits")
ok(not re.search(r"\b(\d+) (?:chapitres|exercices corrigés en ligne)", TEXTE), "aucun chiffre du site écrit en dur")
for fichier in (ICI / "formulaire.md", ICI / "figures" / "figures.py", ICI / "verifier.py"):
    octets = fichier.read_bytes()
    ok(not any(c_ in octets for c_ in (b"\t", b"\x0c", b"\x08", b"\x07", b"\x0b", b"\r")), f"{fichier.name} : caractère de contrôle ou fin de ligne CRLF")
formules = re.findall(r"\$\$(.+?)\$\$", CORPS, re.S) + re.findall(r"\$([^$]+)\$", re.sub(r"\$\$.+?\$\$", " ", CORPS, flags=re.S))
ok(len(formules) > 200, f"formules lues : {len(formules)}")
for f_ in formules:
    ok(not re.search(r"(?<![\\A-Za-z])(imes|frac|dfrac|times|div|approx|text|mathrm)\b", f_), f"commande LaTeX sans antislash : {f_[:40]}")
    ok(f_.count("{") == f_.count("}"), f"accolades déséquilibrées : {f_[:40]}")
# unités : jamais un résultat sans unité dans un encadré « résultat »
for k in sorted(CO):
    for r_ in boites(CO[k], "resultat"):
        for m in re.finditer(r"\$(\d[\d{},\\ ]*(?:\\times 10\^\{-?\d+\})?)\$(?!\s*(?:kg|g|mol|%|atomes|molécules|verres|fois)(?![\w/]))", r_):
            ok(False, f"Ex{k} : nombre sans unité dans un résultat ({m.group(1)})")
# écriture scientifique : une mantisse entre 1 et 10 quand le résultat est donné (sauf les étapes de calcul)
for k in sorted(CO):
    for r_ in boites(CO[k], "resultat"):
        for mant in re.findall(r"(\d+(?:\{,\}\d+)?) \\times 10\^", r_):
            ok(1 <= float(mant.replace("{,}", ".")) < 10, f"Ex{k} : résultat en écriture scientifique mal normalisée ({mant})")
# contextes et données : pas déjà dans les pages liées, les autres exercices de physique-chimie ni le chapitre du site
autres = [(FRONT / "contenu" / chemin / "formulaire.md").read_text(encoding="utf-8") for chemin in INFO["liees"]]
autres += [p_.read_text(encoding="utf-8") for p_ in (FRONT / "contenu" / "exercices-corriges-physique-chimie").glob("*/formulaire.md") if p_.parent.name != SLUG]
autres.append(chapitre)
for autre in autres:
    for propre in ("acétone", "ballon d’hélium", "argent 925", "vitamine C", "jus d’orange", "Sofia", "Malik", "Yasmine", "Léo", "bracelet", "$1{,}60$ g",
                   "affiche $12{,}0$ g", "$500$ mg", "solution bleue de sulfate de cuivre"):
        ok(propre not in autre, f"contexte déjà présent dans une page voisine : {propre}")
ok("morceau de sucre" not in CORPS and "éthanol" not in CORPS and "clou" not in CORPS and "bague" not in CORPS and "craie" not in CORPS,
   "contexte repris du chapitre du site")

print(f"{controles} contrôles ({stats['egalites']} égalités, {stats['arrondis']} arrondis, {stats['comparaisons']} comparaisons, "
      f"{stats['unites']} avec unités des deux côtés, {stats['symboles']} unités de grandeurs nommées, {stats['nommees']} relations entre grandeurs nommées), "
      f"{len(erreurs)} erreur(s)")
for e_ in erreurs[:40]:
    print("  ✗", e_)
sys.exit(1 if erreurs else 0)
