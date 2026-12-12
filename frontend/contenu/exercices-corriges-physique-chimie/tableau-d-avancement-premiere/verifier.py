# -*- coding: utf-8 -*-
"""Vérification de la page « Tableau d’avancement : exercices corrigés (Première) ».

    python -X utf8 contenu/exercices-corriges-physique-chimie/tableau-d-avancement-premiere/verifier.py

1. Chaque relation entre grandeurs écrite dans la page, la FAQ, les textes des
   images et les schémas (« = », « ≈ », « < », « > », « , soit ») est
   recalculée en fractions exactes, AVEC SES UNITÉS : mol, g, L, mL, g/mol,
   mol/L, g/L, g/mL, L/mol et % sont ramenés aux unités de base (mol, g, L) et
   leurs dimensions comparées ; l’écriture scientifique (« × 10^{-3} ») est
   lue. Une grandeur nommée en tête de chaîne (n, m, V, C, M, ρ, x…) impose sa
   dimension. Une égalité doit être exacte, un « ≈ » l’arrondi au dernier
   chiffre écrit, une comparaison vraie.
2. Les équations des réactions sont équilibrées (atomes et charges) et les
   masses molaires données sont celles des formules.
3. Chaque réponse est recalculée à partir des seules données lues dans les
   énoncés (n = m/M, n = C × V, m = ρ × V, avancement maximal, équivalence,
   volume molaire, rendement) et cherchée dans le résultat de la question ;
   les cases des tableaux d’avancement dessinés sont recalculées.
4. Les schémas sont fidèles : droites n(x) mesurées avec les graduations,
   barres proportionnelles à leurs valeurs, niveaux des béchers, ménisques de
   la burette et de l’éprouvette, piston de la seringue ; les schémas et les
   textes des images des énoncés ne donnent pas les réponses.
5. Référencement et forme de la page (4 exercices), redirection de l’ancien
   chapitre, liens retour, contextes absents des pages liées.
"""
import json
import re
import sys
from fractions import Fraction as F
from pathlib import Path

ICI = Path(__file__).resolve().parent
FRONT = ICI.parents[2]
SLUG = ICI.name
TEXTE = (ICI / "formulaire.md").read_text(encoding="utf-8")
INFO = json.loads(TEXTE.split("\n---\n")[0].removeprefix("---\n"))
CORPS = TEXTE.split("<!-- optitab:1 -->", 1)[1]
erreurs = []
controles = 0
stats = {"egalites": 0, "arrondis": 0, "comparaisons": 0, "unites": 0, "symboles": 0}


def ok(cond, quoi):
    global controles
    controles += 1
    if not cond:
        erreurs.append(quoi)


sys.path.insert(0, str(ICI / "figures"))
import figures as FIG  # noqa: E402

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


def sans_especes(s):
    """« n_0(\\mathrm{Fe}) » → « n_0 » : l’espèce entre parenthèses ne compte pas dans le calcul."""
    while True:
        m = re.search(r"\(\s*\\mathrm\{", s)
        if not m:
            break
        j = accolade(s, m.end() - 1)
        k = j + 1
        while k < len(s) and s[k] == " ":
            k += 1
        if k < len(s) and s[k] == ")":
            s = s[:m.start()] + s[k + 1:]
        else:
            s = s[:m.start()] + " " + s[m.end():j] + " " + s[j + 1:]
    return re.sub(r"\b([A-Za-zη]\w*)\(([A-Z][A-Za-z0-9+\-−²³⁺⁻]*)\)", r"\1", s)


MOL_, G_, L_ = (1, 0, 0), (0, 1, 0), (0, 0, 1)
ZERO = (0, 0, 0)


def dim(*parts):
    return tuple(sum(p[i] * e for p, e in parts) for i in range(3))


G_MOL, MOL_L, G_L, L_MOL = dim((G_, 1), (MOL_, -1)), dim((MOL_, 1), (L_, -1)), dim((G_, 1), (L_, -1)), dim((L_, 1), (MOL_, -1))
UNITES = {
    "mol": (F(1), MOL_), "mmol": (F(1, 1000), MOL_), "g": (F(1), G_), "mg": (F(1, 1000), G_), "kg": (F(1000), G_),
    "L": (F(1), L_), "mL": (F(1, 1000), L_), "gpmol": (F(1), G_MOL), "molpL": (F(1), MOL_L), "gpL": (F(1), G_L),
    "gpmL": (F(1000), G_L), "Lpmol": (F(1), L_MOL), "pourcent": (F(1, 100), ZERO),
}
EXPOSANTS = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹⁻", "0123456789-")


def scientifique(m):
    mant, exp = m.group(1), int(m.group(2).replace(" ", ""))
    d = len(mant.split(".")[1]) if "." in mant else 0
    val = F(mant) * F(10) ** exp
    dec = max(d - exp, 0)
    return " " + (f"{val.numerator / val.denominator:.{dec}f}" if dec < 12 else str(float(val))) + " "


def norm(s):
    """Texte (LaTeX ou Unicode) → suite de nombres, unités, opérations et relations."""
    s = s.replace("$", " ")
    s = re.sub(r"\\(?:begin|end)\{aligned\}", " ", s).replace("&", " ").replace("\\\\", " ")
    s = s.replace("\\%", " pourcent ").replace("%", " pourcent ").replace("°C", " degC ")
    s = sans_especes(s)
    s = re.sub(r"_\{\\(max|min)\}", r"\1", s)
    s = re.sub(r"_\{\\text\{(\w+)\}\}", r"\1", s)
    s = re.sub(r"_\{([A-Za-z0-9]+)\}", r"\1", s)
    s = re.sub(r"_([A-Za-z0-9])", r"\1", s)
    s = dfrac(s)
    s = re.sub(r"\\text\{\s*([^{}]*?)\s*\}", r" \1 ", s)
    s = s.replace("\\rho", " ρ ").replace("\\eta", " η ")
    s = re.sub(r"\b(g|mol|L|mL)\s*/\s*(mol|L|mL)\b", lambda m: f"{m.group(1)}p{m.group(2)}", s)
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
    s = re.sub(r"\\[,;:! ]", " ", s)
    s = s.replace("{", " ").replace("}", " ")
    s = re.sub(r"(\d+(?:\.\d+)?)\s*\*\s*10\s*\^\s*(-?\s*\d+)", scientifique, s)
    s = re.sub(r",\s*soit\s+environ\b", " ≈ ", s)
    s = re.sub(r",\s*soit\b", " = ", s)
    return s


TOK = re.compile(r"(\d+(?:\.\d+)?)|([A-Za-zÀ-ÖØ-öø-ÿρη][A-Za-z0-9À-ÖØ-öø-ÿ_’']*)|(≈|≤|≥|≠|=|<|>)|([-+*/()])|(\S)")


def jetons(s):
    res = []
    for m in TOK.finditer(norm(s)):
        n, mot, rel, op, autre = m.groups()
        if n:
            res.append(("num", n))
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


class Grandeur:
    def __init__(self, si, brut, d):
        self.si, self.brut, self.d = si, brut, d


def evaluer(toks):
    """expr := terme (± terme)* ; terme := facteur (× ou ÷ facteur)* ; facteur := −facteur | (expr) | nombre [unité]."""
    pos = [0]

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
            g = Grandeur(F(t[1]), F(t[1]), None)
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


def cote(toks, i, sens):
    """Plus longue suite de jetons numériques collée à la relation, réduite jusqu’à être lisible."""
    j = i + sens
    run = []
    while 0 <= j < len(toks) and toks[j][0] in NUMERIQUE:
        run.append(toks[j])
        j += sens
    if sens < 0:
        run.reverse()
    while run:
        if any(t[0] == "num" for t in run):
            try:
                return run, evaluer(run)
            except (ValueError, ZeroDivisionError):
                pass
        run = run[1:] if sens < 0 else run[:-1]
    return [], None


def decimales(run):
    nums = [t[1] for t in run if t[0] == "num"]
    der = nums[-1]
    return len(der.split(".")[1]) if "." in der else 0


# Grandeur nommée en tête d’une chaîne « n = … = 0,100 mol » : chaque côté qui porte une unité doit avoir sa dimension.
SYMB_DIM = {
    "n": MOL_, "n0": MOL_, "nE": MOL_, "nmax": MOL_, "x": MOL_, "xmax": MOL_, "xf": MOL_, "xE": MOL_,
    "m": G_, "mmax": G_, "mobtenue": G_, "V": L_, "V0": L_, "VE": L_, "Vm": L_MOL,
    "C": MOL_L, "C0": MOL_L, "C1": MOL_L, "Cm": G_L, "M": G_MOL, "ρ": G_L, "η": ZERO,
}
SYMBOLIQUE = set(SYMB_DIM) | {"max", "obtenue"}


def relations(brut, ou):
    toks = jetons(brut)
    chaine = None
    for i, (genre, rel) in enumerate(toks):
        if genre == "autre":
            suiv = toks[i + 1] if i + 1 < len(toks) else ("", "")
            prec = toks[i - 1] if i else ("", "")
            if rel in SYMB_DIM and suiv[0] == "rel" and prec[0] != "op":
                chaine = (rel, SYMB_DIM[rel])
            elif rel not in SYMBOLIQUE and not re.fullmatch(r"[A-Za-z]", rel):
                chaine = None
            continue
        if genre != "rel":
            continue
        rg, g = cote(toks, i, -1)
        rd, d = cote(toks, i, +1)
        if g is None and d is None:
            continue
        if chaine:
            for c_ in (g, d):
                if c_ is not None and c_.d is not None:
                    stats["symboles"] += 1
                    ok(c_.d == chaine[1], f"{ou} : unité qui ne convient pas à {chaine[0]} ({' '.join(t[1] for t in (rg if c_ is g else rd))})")
        if g is None or d is None:
            continue
        lien = f"{ou} : « {' '.join(t[1] for t in rg)} {rel} {' '.join(t[1] for t in rd)} »"
        if g.d is not None and d.d is not None:
            stats["unites"] += 1
            ok(g.d == d.d, f"unités incompatibles, {lien}")
            a, b = g.si, d.si
            unite_d = [t[1] for t in rd if t[0] == "unit"]
            pas = UNITES[unite_d[-1]][0] if unite_d else F(1)
        elif ZERO in (g.d, d.d):
            # un nombre sans unité et un pourcentage : « 0,700, soit 70,0 % »
            a, b = g.si, d.si
            pas = F(1, 100) if d.d == ZERO else F(1)
        else:
            a, b, pas = g.brut, d.brut, F(1)
        if rel == "=":
            stats["egalites"] += 1
            ok(a == b, f"égalité fausse, {lien}")
        elif rel == "≈":
            stats["arrondis"] += 1
            tol = F(1, 2) * F(1, 10 ** decimales(rd)) * pas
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


corps_lignes = re.sub(r"\$\$(.+?)\$\$", lambda m: "$" + m.group(1).replace("\n", " ") + "$", CORPS, flags=re.S)
for n_ligne, ligne in enumerate(corps_lignes.splitlines(), 1):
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
ok(stats["egalites"] >= 85 and stats["arrondis"] >= 7 and stats["unites"] >= 8 and stats["symboles"] >= 120,
   f"relations lues : {stats}")


# ---------------------------------------------------------------- 2. Équations équilibrées, masses molaires
MASSES = {"H": F(1), "C": F(12), "O": F(16), "S": F("32.1"), "Fe": F("55.8"), "Ca": F("40.1"), "I": F("126.9")}


def atomes(formule):
    """« S_2O_3^{2-} » → ({S: 2, O: 3}, −2)."""
    charge = 0
    m = re.search(r"\^\{?(\d*)([+-])\}?$", formule)
    if m:
        charge = (int(m.group(1)) if m.group(1) else 1) * (1 if m.group(2) == "+" else -1)
        formule = formule[:m.start()]
    compte = {}
    for el, nb_ in re.findall(r"([A-Z][a-z]?)(?:_\{?(\d+)\}?)?", formule):
        compte[el] = compte.get(el, 0) + int(nb_ or 1)
    return compte, charge


def bilan(cote_):
    total, charge = {}, 0
    for terme in cote_.split(" + "):
        terme = re.sub(r"\((?:s|aq|g|\\ell)\)", "", terme).strip()
        m = re.match(r"(\d*)\s*(?:\\,)?\s*(.+)$", terme)
        k = int(m.group(1) or 1)
        a, c = atomes(m.group(2).strip())
        for el, nb_ in a.items():
            total[el] = total.get(el, 0) + k * nb_
        charge += k * c
    return total, charge


equations = []
for bloc in re.findall(r"\\mathrm\{([^$]*?)\}\s*(?:\\\\)?\s*(?:&\\quad)?\s*\\longrightarrow\s*\\mathrm\{([^$]*?)\}\s*(?:\$|\n)", CORPS):
    equations.append(bloc)
for bloc in re.findall(r"\\mathrm\{([^$\\]*?) \\longrightarrow ([^$\\]*?)\}", CORPS):
    equations.append(bloc)
ok(len(equations) == 4, f"équations lues : {len(equations)}")
# équations de la FAQ, écrites en texte simple
faq_txt = " ".join(r_ for _, r_ in INFO["faq"])
for texte_, gauche, droite in (("N2 + 3 H2 → 2 NH3", "N_2 + 3 H_2", "2 NH_3"), ("Zn + 2 H+ → Zn2+ + H2", "Zn + 2 H^+", "Zn^{2+} + H_2"),
                               ("2 Mg + O2 → 2 MgO", "2 Mg + O_2", "2 MgO")):
    ok(texte_ in faq_txt, f"FAQ : équation « {texte_} » absente")
    equations.append((gauche, droite))
for gauche, droite in equations:
    bg, bd = bilan(gauche.strip()), bilan(droite.strip())
    ok(bg == bd, f"équation non équilibrée : {gauche} → {droite} ({bg} ≠ {bd})")


def masse_molaire(formule):
    a, _ = atomes(formule)
    return sum(MASSES[el] * nb_ for el, nb_ in a.items())


for formule, donnee in (("Fe", FIG.EX1_M["Fe"]), ("S", FIG.EX1_M["S"]), ("FeS", FIG.EX1_M["FeS"]), ("CaCO_3", FIG.EX2_M_CACO3),
                        ("I_2", FIG.EX3_M_I2), ("C_7H_6O_3", FIG.EX4_M["AS"]), ("C_4H_6O_3", FIG.EX4_M["ANH"]), ("C_9H_8O_4", FIG.EX4_M["ASP"])):
    ok(abs(masse_molaire(formule) - donnee) / donnee < F(1, 100), f"masse molaire de {formule} : {donnee} au lieu de {float(masse_molaire(formule))}")


# ---------------------------------------------------------------- 3. Réponses recalculées depuis les énoncés
def nombre(s):
    s = s.replace("{,}", ".").replace("\\,", "")
    m = re.fullmatch(r"([\d.]+) \\times 10\^\{(-?\d+)\}", s)
    return F(m.group(1)) * F(10) ** int(m.group(2)) if m else F(s)


def fr(x, d):
    """Nombre à la française en LaTeX avec d décimales : 0{,}100."""
    return f"{float(x):.{d}f}".replace(".", "{,}")


def sig3(x):
    """Trois chiffres significatifs, à la française : 0{,}0250 ; 0 reste 0."""
    if x == 0:
        return "0"
    d = 0
    while abs(x) * 10 ** d < 100:
        d += 1
    return fr(x, d)


def sci(x):
    """6{,}00 \\times 10^{-4}"""
    e = 0
    y = F(x)
    while y < 1:
        y *= 10
        e -= 1
    return f"{fr(y, 2)} \\times 10^{{{e}}}"


exos = re.split(r"^## Exercice (\d+) :", CORPS, flags=re.M)
EN, CO = {}, {}
for i in range(1, len(exos), 2):
    k = int(exos[i])
    en, co = exos[i + 1].split("[CORRECTION]")
    EN[k], CO[k] = en, co.split("[FIN_CORRECTION]")[0]


def question(k, q):
    parts = re.split(r"^#### Question (\d+) :", CO[k], flags=re.M)
    return dict(zip(map(int, parts[1::2]), parts[2::2]))[q]


def resultat(k, q):
    return " ".join(boites(question(k, q), "resultat"))


def lire(k, motif, quoi):
    m = re.search(motif, EN[k])
    ok(m is not None, f"Ex{k} : donnée introuvable ({quoi})")
    return [nombre(x) for x in m.groups()] if m else [F(1)] * max(1, motif.count(NB))


NB = r"([\d{},\\]+)"
# « n − k x = 0 donne x = n ÷ k » : chaque recherche de l’avancement est refaite (page et FAQ)
annulations = re.findall(r"\$([\d{},]+) - (\d*)x = 0\$ donne \$x = (?:\\dfrac\{[\d{},]+\}\{\d+\} = )?([\d{},]+)\$", CORPS)
annulations += re.findall(r"([\d,]+) − (\d*)x = 0 donne ([\d,]+) mol", " ".join(r_ for _, r_ in INFO["faq"]))
ok(len(annulations) == 8, f"recherches de l’avancement « … = 0 donne x = … » : {len(annulations)} au lieu de 8")
for n_, k_, x_ in annulations:
    ok(F(n_.replace("{,}", ".").replace(",", ".")) / int(k_ or 1) == F(x_.replace("{,}", ".").replace(",", ".")), f"« {n_} - {k_}x = 0 donne x = {x_} » faux")
# Exercice 1 : fer et soufre
mFe, mS = lire(1, rf"mélange \${NB}\$ g de fer en poudre et \${NB}\$ g de soufre", "masses")
MFe, MS, MFeS = lire(1, rf"\$M\(\\mathrm\{{Fe\}}\) = {NB}\$ g/mol ; \$M\(\\mathrm\{{S\}}\) = {NB}\$ g/mol ; \$M\(\\mathrm\{{FeS\}}\) = {NB}\$ g/mol", "masses molaires")
ok((mFe, mS, MFe, MS, MFeS) == (FIG.EX1_MASSE["Fe"], FIG.EX1_MASSE["S"], FIG.EX1_M["Fe"], FIG.EX1_M["S"], FIG.EX1_M["FeS"]), "Ex1 : données ≠ figures")
nFe, nS = mFe / MFe, mS / MS
xm1 = min(nFe, nS)
ok(xm1 == nFe < nS, "Ex1 : le fer doit être limitant")
ok(f"${sig3(nFe)}$ mol de fer et ${sig3(nS)}$ mol de soufre" in resultat(1, 1), f"Ex1 Q1 : {nFe}, {nS}")
ok(f"${sig3(nFe)} - x$ mol de fer, ${sig3(nS)} - x$ mol de soufre et $x$ mol de sulfure de fer" in resultat(1, 2), "Ex1 Q2 : état en cours")
ok(f"$x_{{\\max}} = {sig3(xm1)}$ mol et le fer est le réactif limitant" in resultat(1, 3), f"Ex1 Q3 : xmax = {xm1}")
ok(f"il reste ${sig3(nS - xm1)}$ mol de soufre en excès" in resultat(1, 3) and f"formé ${sig3(xm1)}$ mol de sulfure de fer" in resultat(1, 3), "Ex1 Q3 : état final")
mS_f, mFeS = (nS - xm1) * MS, xm1 * MFeS
ok(f"${sig3(mFeS)}$ g de sulfure de fer et ${sig3(mS_f)}$ g de soufre" in resultat(1, 4), f"Ex1 Q4 : {mFeS}, {mS_f}")
ok(mFeS + mS_f == mFe + mS and f"égale à ${sig3(mFe + mS)}$ g" in resultat(1, 4), "Ex1 Q4 : conservation de la masse")
ok(f"${sig3(mFe)}$ g de fer contre ${sig3(mS)}$ g de soufre" in question(1, 3) and mFe > mS, "Ex1 Q3 : erreur fréquente (comparer les masses)")

# Exercice 2 : calcaire et acide chlorhydrique
(m2,) = lire(2, rf"Il verse \${NB}\$ g de calcaire", "masse de calcaire")
(V2,) = lire(2, rf"contient \$V = {NB}\$ mL d’acide chlorhydrique", "volume d’acide")
(C2,) = lire(2, rf"vaut \$C = {NB}\$ mol/L", "concentration")
M2, Vm = lire(2, rf"\$M\(\\mathrm\{{CaCO_3\}}\) = {NB}\$ g/mol ; volume molaire des gaz à \$20\$ °C : \$V_m = {NB}\$ L/mol", "M et Vm")
V2 /= 1000
ok((m2, V2, C2, M2, Vm) == (FIG.EX2_MASSE, FIG.EX2_V, FIG.EX2_C, FIG.EX2_M_CACO3, FIG.EX2_VM), "Ex2 : données ≠ figures")
n1, n2 = m2 / M2, C2 * V2
xm2 = min(n1, n2 / 2)
ok(xm2 == n2 / 2 < n1, "Ex2 : les ions H+ doivent être limitants")
ok(f"${sig3(n1)}$ mol de carbonate de calcium et ${sig3(n2)}$ mol d’ions" in resultat(2, 1), f"Ex2 Q1 : {n1}, {n2}")
ok(f"$x_{{\\max}} = {sig3(xm2)}$ mol" in resultat(2, 2) and "Les ions $\\mathrm{H^+}$ sont le réactif limitant" in resultat(2, 2), f"Ex2 Q2 : xmax = {xm2}")
mr = (n1 - xm2) * M2
ok(f"Il reste ${sig3(mr)}$ g de calcaire" in resultat(2, 3) and f"${fr(m2 - mr, 2)}$ g seulement ont réagi" in resultat(2, 3), f"Ex2 Q3 : {mr}")
Vco2 = xm2 * Vm
ok(f"Il se dégage ${sig3(Vco2)}$ L de dioxyde de carbone" in resultat(2, 4) and f"soit ${Vco2 * 1000}$ mL" in resultat(2, 4), f"Ex2 Q4 : {Vco2}")
Vac = 2 * n1 / C2
ok(f"au moins ${fr(Vac * 1000, 1)}$ mL d’acide" in resultat(2, 5) and f"soit ${fr((Vac - V2) * 1000, 1)}$ mL de plus que les ${fr(V2 * 1000, 1)}$ mL" in resultat(2, 5),
   f"Ex2 Q5 : {Vac}")
ok("0{,}0200 \\times 24{,}0 = 0{,}480" in question(2, 4) and n1 * Vm == F("0.48"), "Ex2 Q4 : erreur fréquente")

# Exercice 3 : titrage du diiode
(etiquette,) = lire(3, rf"concentration en masse de \${NB}\$ g/L", "étiquette")
(V0,) = lire(3, rf"prélève \$V_0 = {NB}\$ mL", "V0")
(C1,) = lire(3, rf"concentration \$C_1 = {NB}\$ mol/L", "C1")
(VE,) = lire(3, rf"atteint \$V_E = {NB}\$ mL", "VE")
(MI2,) = lire(3, rf"\$M\(\\mathrm\{{I_2\}}\) = {NB}\$ g/mol", "M(I2)")
V0, VE = V0 / 1000, VE / 1000
ok((etiquette, V0, C1, VE, MI2) == (FIG.EX3_ETIQUETTE, FIG.EX3_V0, FIG.EX3_C1, FIG.EX3_VE, FIG.EX3_M_I2), "Ex3 : données ≠ figures")
ok("I_2(aq) + 2\\,S_2O_3^{2-}(aq)" in EN[3], "Ex3 : équation du titrage (coefficient 2)")
nE = C1 * VE
n0 = nE / 2
C0 = n0 / V0
Cm = C0 * MI2
ok(f"pour $V_E = {fr(VE * 1000, 1)}$ mL" in resultat(3, 1) and "tout le diiode a été consommé" in resultat(3, 1), "Ex3 Q1")
ok("n_0(\\mathrm{I_2}) = \\dfrac{C_1 \\times V_E}{2}" in resultat(3, 2), "Ex3 Q2 : relation à l’équivalence")
ok(f"${sci(n0)}$ mol de diiode" in resultat(3, 3) and f"$C_0 = {sci(C0)}$ mol/L" in resultat(3, 3), f"Ex3 Q3 : {n0}, {C0}")
ok(f"environ ${fr(Cm, 1)}$ g de diiode par litre" in resultat(3, 4) and round(Cm) == etiquette and "est exacte" in resultat(3, 4), f"Ex3 Q4 : {float(Cm)}")
ok(f"${sci(nE)}$ mol de thiosulfate ne consomment que ${sci(n0)}$ mol" in question(3, 2), "Ex3 Q2 : erreur fréquente")

# Exercice 4 : synthèse de l’aspirine
(mAS,) = lire(4, rf"introduire \${NB}\$ g d’acide salicylique", "masse d’acide salicylique")
(Vanh,) = lire(4, rf"sous la hotte, \${NB}\$ mL d’anhydride acétique", "volume d’anhydride")
(mexp,) = lire(4, rf"On obtient \${NB}\$ g d’aspirine", "masse obtenue")
(rho,) = lire(4, rf"\\rho = {NB}\$ g/mL", "masse volumique")
donnees = dict(re.findall(r"^\| [^|]+ \| \$\\mathrm\{(\w+)\}\$ \| \$(\d+)\$ g/mol \|$", EN[4], re.M))
ok(donnees == {"C_7H_6O_3": "138", "C_4H_6O_3": "102", "C_9H_8O_4": "180"}, f"Ex4 : tableau des données {donnees}")
MAS, MANH, MASP = (F(donnees.get(c_, "1")) for c_ in ("C_7H_6O_3", "C_4H_6O_3", "C_9H_8O_4"))
ok((mAS, Vanh, mexp, rho, MAS, MANH, MASP) == (FIG.EX4_MASSE_AS, FIG.EX4_V_ANH, FIG.EX4_M_EXP, FIG.EX4_RHO, FIG.EX4_M["AS"], FIG.EX4_M["ANH"], FIG.EX4_M["ASP"]),
   "Ex4 : données ≠ figures")
nAS = mAS / MAS
manh = rho * Vanh
nANH = manh / MANH
xm4 = min(nAS, nANH)
mmax = xm4 * MASP
xf = mexp / MASP
eta = xf / xm4
ok(xm4 == nAS < nANH, "Ex4 : l’acide salicylique doit être limitant")
ok(f"${sig3(nAS)}$ mol d’acide salicylique" in resultat(4, 1), f"Ex4 Q1 : {nAS}")
ok(f"${sig3(manh)}$ g d’anhydride acétique, soit ${sig3(nANH)}$ mol" in resultat(4, 2), f"Ex4 Q2 : {manh}, {nANH}")
ok(f"$x_{{\\max}} = {sig3(xm4)}$ mol" in resultat(4, 3) and "L’acide salicylique est le réactif limitant" in resultat(4, 3)
   and f"${sig3(nANH - xm4)}$ mol restantes" in resultat(4, 3), f"Ex4 Q3 : {xm4}")
ok(f"au plus ${sig3(mmax)}$ g d’aspirine" in resultat(4, 4), f"Ex4 Q4 : {mmax}")
ok(f"$x_f = {sig3(xf)}$ mol" in resultat(4, 5) and f"$\\eta = {sig3(eta)}$, soit ${fr(eta * 100, 1)}$ %" in resultat(4, 5) and mexp / mmax == eta, f"Ex4 Q5 : {xf}, {eta}")
ok(eta < 1 and "pas totale" in resultat(4, 5) and "se perd" in resultat(4, 5), "Ex4 Q5 : deux raisons")
# Ex2 Q5 : le coefficient des ions H+ de l’équation se retrouve dans le calcul de la quantité nécessaire
coef_h = re.search(r"CaCO_3\(s\) \+ (\d*)\\,H\^\+\(aq\)", EN[2])
ok(coef_h is not None and f"n(\\mathrm{{H^+}}) &= {coef_h.group(1)} \\times n_0(\\mathrm{{CaCO_3}})" in question(2, 5), "Ex2 Q5 : coefficient 2 absent du calcul")

# Images de chaque exercice (énoncé et corrigé)
IMAGES_EX = {k: [INFO["figures"][int(i) - 1]["nom"] for i in re.findall(r"\[IMAGE_(\d+)\]", EN[k] + CO[k])] for k in EN}
# Schéma d’un énoncé : chaque nombre suivi d’une unité est celui de l’énoncé
for k in sorted(EN):
    nom_en = INFO["figures"][int(re.search(r"\[IMAGE_(\d+)\]", EN[k]).group(1)) - 1]["nom"]
    vals = re.findall(r"(\d+(?:\{,\}\d+)?)\$ ?(mL|mol/L|g/mol|g|L)(?![a-zA-Z/])", code[nom_en])
    ok(len(vals) >= 2, f"schéma de l’énoncé {k} : données introuvables")
    for v, u in vals:
        ok(f"{v}$ {u}" in EN[k], f"schéma de l’énoncé {k} : « {v} {u} » absent de l’énoncé")

# Valeurs nommées écrites seules (« x_{\max} = 0{,}0500 », « m_{\max} = 9{,}00 »…), dans la page (hors « Erreur fréquente »),
# les textes des images et les schémas de chaque exercice : égales aux valeurs recalculées.
ATTENDUS = {
    1: {r"x_{\max}": (xm1, "xmax")},
    2: {r"x_{\max}": (xm2, "xmax")},
    3: {"V_E": (VE * 1000, "VE"), "n_E": (nE, "nE"), r"n_0(\mathrm{I_2})": (n0, "n0(I2)"), "C_0": (C0, "C0"), "C_m": (Cm, "Cm")},
    4: {r"x_{\max}": (xm4, "xmax"), r"m_{\max}": (mmax, "mmax"), "x_f": (xf, "xf"), r"\eta": (eta, "η")},
}
NOMBRE_TEX = r"(\d+(?:\{,\}\d+)?(?: \\times 10\^\{-?\d+\})?)"
nommees = 0


def valeur_nommee(k, symb, attendu, rel, txt, ou):
    global nommees
    nommees += 1
    v = nombre(txt) if "{" in txt or "\\" in txt else F(txt.replace(",", "."))
    if rel in ("=", "&="):
        ok(v == attendu, f"{ou} : {symb} = {txt} au lieu de {float(attendu)}")
    else:
        d = len(re.sub(r" .*", "", txt).replace("{,}", ",").partition(",")[2])
        ok(abs(v - attendu) <= F(1, 2) / 10 ** d, f"{ou} : {symb} ≈ {txt} au lieu de {float(attendu)}")


for k, attendus in ATTENDUS.items():
    page_k = re.sub(r"^::: attention.*?^:::$", "", EN[k] + CO[k], flags=re.S | re.M)
    for symb, (attendu, simple) in attendus.items():
        motif = re.escape(symb) + r"\s*(&=|=|\\approx)\s*\$?\s*" + NOMBRE_TEX + r"(?!\d|\{|\s*\\times\s*(?!10\^)|\s*[-+])"
        for rel, txt in re.findall(motif, page_k):
            valeur_nommee(k, symb, attendu, rel, txt, f"Ex{k}, page")
        for nom in IMAGES_EX[k]:
            for rel, txt in re.findall(motif, code[nom]):
                valeur_nommee(k, symb, attendu, rel, txt, f"Ex{k}, schéma {nom}")
            alt = next(f["alt"] for f in INFO["figures"] if f["nom"] == nom)
            for rel, txt in re.findall(re.escape(simple) + r" (=|≈) (\d+(?:,\d+)?)(?![\d,]| ×| ÷| /| [-+−])", alt):
                valeur_nommee(k, symb, attendu, rel, txt, f"Ex{k}, texte de l’image {nom}")
ok(nommees >= 30, f"valeurs nommées lues : {nommees}")

# Tableaux d’avancement dessinés : chaque case recalculée
def lignes_attendues(n0s, coefs, nb_reac, xm, final=True, extra=None):
    """n0s : quantités initiales des espèces (0 pour un produit) ; coefs : coefficients ; extra : cases « excès »."""
    def expr(n0_, c, signe):
        cx = "x" if c == 1 else f"{c}x"
        if n0_ == 0:
            return f"${cx}$"
        return f"${sig3(n0_)} {signe} {cx}$"
    ini = [f"${sig3(v)}$" for v in n0s]
    cours = [expr(v, c, "-") if i < nb_reac else expr(v, c, "+") for i, (v, c) in enumerate(zip(n0s, coefs))]
    fin_ = [f"${sig3(v - c * xm) if i < nb_reac else sig3(v + c * xm)}$" for i, (v, c) in enumerate(zip(n0s, coefs))]
    lig = [("initial", "$0$", ini), ("en cours", "$x$", cours)] + ([("final", r"$x_{\max}$", fin_)] if final else [])
    if extra:
        lig = [(a, b, c + [extra]) for a, b, c in lig]
    return lig


ok(FIG.EX1_LIGNES == lignes_attendues([nFe, nS, 0], [1, 1, 1], 2, xm1, final=False), "tableau Ex1 : état initial ou en cours faux")
ok(FIG.EX1_LIGNES + [FIG.EX1_FINALE] == lignes_attendues([nFe, nS, 0], [1, 1, 1], 2, xm1), "tableau Ex1 : état final faux")
ok(FIG.EX2_LIGNES == lignes_attendues([n1, n2, 0, 0], [1, 2, 1, 1], 2, xm2, extra="excès"), "tableau Ex2 : cases fausses")
ok(FIG.EX4_LIGNES == lignes_attendues([nAS, nANH, 0, 0], [1, 1, 1, 1], 2, xm4), "tableau Ex4 : cases fausses")
for nom, especes in (("tableau-d-avancement-fer-et-soufre-etat-initial-et-en-cours", ("Fe", "S", "FeS")),
                     ("tableau-d-avancement-complet-xmax-0-100-mol", ("Fe", "S", "FeS")),
                     ("tableau-d-avancement-calcaire-et-acide-chlorhydrique", ("CaCO_3", "2\\,\\mathrm{H^+}", "Ca^{2+}", "CO_2", "H_2O")),
                     ("tableau-d-avancement-de-la-synthese-de-l-aspirine", ("C_7H_6O_3", "C_4H_6O_3", "C_9H_8O_4", "C_2H_4O_2"))):
    ecrits = textes(code[nom])
    ok(all(any(e in t_ for t_ in ecrits) for e in especes), f"{nom} : espèces de l’équation")
    ok(sum(t_ == "$\\rightarrow$" for t_ in ecrits) == 1, f"{nom} : une seule flèche")
# le réactif limitant (case nulle de l’état final) est en orange, et lui seul
for nom, lig in (("tableau-d-avancement-complet-xmax-0-100-mol", FIG.EX1_LIGNES + [FIG.EX1_FINALE]),
                 ("tableau-d-avancement-calcaire-et-acide-chlorhydrique", FIG.EX2_LIGNES),
                 ("tableau-d-avancement-de-la-synthese-de-l-aspirine", FIG.EX4_LIGNES)):
    oranges = re.findall(r"text=otOrange!75!black[^\n]*?\{\\textbf\{([^}]*)\}\};", code[nom])
    ok(oranges == ["$0$"] and lig[-1][2].count("$0$") == 1, f"{nom} : réactif limitant en orange")


# ---------------------------------------------------------------- 4. Schémas
def graduations(c_, decx, decy):
    gx = {nombre(v): F(x) for x, v in re.findall(r"at \(([\d.]+),-0\.120\) \{\$([\d{},]+)\$\}", c_)}
    gy = {nombre(v): F(y) for y, v in re.findall(r"at \(-0\.120,([\d.]+)\) \{\$([\d{},]+)\$\}", c_)}
    kx = {x / v for v, x in gx.items()}
    ky = {y / v for v, y in gy.items()}
    ok(len(kx) == 1 and len(gx) >= decx and len(ky) <= 1 and len(gy) >= decy, "graduations irrégulières")
    return (kx.pop() if kx else None), (ky.pop() if ky else None)


def droites(c_, coul, pointille=False):
    motif = rf"\\draw\[{re.escape(coul)}, line width=1\.5pt{', dash pattern=on 4pt off 2.5pt' if pointille else ''}\] \(([\d.]+),([\d.]+)\) -- \(([\d.]+),([\d.]+)\);"
    return [tuple(F(v) for v in m) for m in re.findall(motif, c_)]


def proche(a, b, tol=F(2, 1000)):
    return abs(F(a) - F(b)) <= tol


def verifie_droite(nom, c_, coul, kx, ky, f_, xa, xb, pointille=False):
    """La droite dessinée va de (xa ; f(xa)) à (xb ; f(xb)), à 0,002 cm près sur le dessin."""
    d = droites(c_, coul, pointille)
    ok(len(d) == 1, f"{nom} : droite {coul} introuvable")
    if d:
        x1, y1, x2, y2 = d[0]
        ok(proche(x1, F(xa) * kx) and proche(x2, F(xb) * kx), f"{nom} : droite {coul}, abscisses")
        ok(proche(y1, F(f_(xa)) * ky) and proche(y2, F(f_(xb)) * ky), f"{nom} : droite {coul}, ordonnées ≠ tableau d’avancement")


c_ = code["quantites-en-fonction-de-l-avancement-le-fer-est-limitant"]
kx, ky = graduations(c_, 5, 3)
verifie_droite("graphique Ex1", c_, "cFer", kx, ky, lambda x: nFe - x, 0, xm1)
verifie_droite("graphique Ex1", c_, "cSoufre", kx, ky, lambda x: nS - x, 0, xm1)
verifie_droite("graphique Ex1", c_, "otGreenDark", kx, ky, lambda x: x, 0, xm1)
ok(f"({float(xm1 * kx):.3f},0.000) circle" in c_, "graphique Ex1 : point xmax")
c_ = code["avancement-maximal-0-0125-mol-ions-h-plus-limitants"]
kx, ky = graduations(c_, 4, 2)
verifie_droite("graphique Ex2", c_, "otNavy", kx, ky, lambda x: n1 - x, 0, xm2)
verifie_droite("graphique Ex2", c_, "otOrange", kx, ky, lambda x: n2 - 2 * x, 0, xm2)
verifie_droite("graphique Ex2", c_, "otNavy", kx, ky, lambda x: n1 - x, xm2, n1, pointille=True)
ok(f"({float(xm2 * kx):.3f},0.000) circle" in c_, "graphique Ex2 : point xmax")
c_ = code["diiode-restant-en-fonction-du-volume-verse"]
kx, _ = graduations(c_, 6, 0)
ky = F(1600)
verifie_droite("graphique Ex3", c_, "cDiiode", kx, ky, lambda v: n0 - C1 * v / 1000 / 2, 0, VE * 1000)
verifie_droite("graphique Ex3", c_, "otNavy", kx, ky, lambda v: C1 * (v - VE * 1000) / 1000, VE * 1000, 16)
ok(f"(-0.08,{float(n0 * ky):.3f})" in c_ and sci(n0) in c_, "graphique Ex3 : n0 sur l’axe")


def barres_de(c_):
    """Barres posées sur l’axe : (centre, hauteur) et étiquettes « valeur unité » au-dessus."""
    rects = [(F(a), F(b), F(h)) for a, b, h in re.findall(r"\\filldraw\[fill=[^\]]*\] \(([\d.]+),0\.000\) rectangle \(([\d.]+),([\d.]+)\);", c_)]
    res = []
    for a, b, h in rects:
        cx = (a + b) / 2
        m = re.search(rf"anchor=south[^\]]*\] at \({float(cx):.3f},{float(h + F(7, 100)):.3f}\) \{{\$([^$]+)\$ (mol|g|mL)\}}", c_)
        ok(m is not None, "barre sans étiquette")
        if m:
            res.append((h, nombre(m.group(1))))
    return res


for nom in ("quantites-initiales-0-100-mol-de-fer-et-0-125-mol-de-soufre", "quantites-initiales-calcaire-et-ions-h-plus",
            "masse-de-calcaire-restante-0-750-g", "volume-d-acide-necessaire-80-0-ml", "rendement-de-la-synthese-70-pourcent"):
    b_ = barres_de(code[nom])
    ok(len(b_) == 2 and len({h / v for h, v in b_}) == 1, f"{nom} : barres non proportionnelles à leurs valeurs")
ok([v for _, v in barres_de(code["quantites-initiales-0-100-mol-de-fer-et-0-125-mol-de-soufre"])] == [nFe, nS], "barres Ex1 Q1")
ok([v for _, v in barres_de(code["quantites-initiales-calcaire-et-ions-h-plus"])] == [n1, n2], "barres Ex2 Q1")
ok([v for _, v in barres_de(code["masse-de-calcaire-restante-0-750-g"])] == [m2, mr], "barres Ex2 Q3")
ok([v for _, v in barres_de(code["volume-d-acide-necessaire-80-0-ml"])] == [V2 * 1000, Vac * 1000], "barres Ex2 Q5")
ok([v for _, v in barres_de(code["rendement-de-la-synthese-70-pourcent"])] == [xm4, xf], "barres Ex4 Q5")
# conservation de la masse : deux piles de même hauteur, morceaux proportionnels à leurs masses
c_ = code["conservation-de-la-masse-9-60-g"]
morceaux = [(F(a), F(y0), F(y1)) for a, y0, y1 in re.findall(r"\\filldraw\[fill=[^\]]*\] \(([\d.]+),([\d.]+)\) rectangle \([\d.]+,([\d.]+)\);", c_)]
etiq_m = [nombre(v) for v in re.findall(r"anchor=west[^\]]*\] at \([\d.]+,[\d.]+\) \{(?:fer|soufre|FeS) \$([\d{},]+)\$ g\}", c_)]
ok(len(morceaux) == 4 and etiq_m == [mFe, mS, mFeS, mS_f], f"conservation : étiquettes {etiq_m}")
if len(morceaux) == 4 and len(etiq_m) == 4:
    ok(len({(y1 - y0) / m for (_, y0, y1), m in zip(morceaux, etiq_m)}) == 1, "conservation : morceaux non proportionnels")
    ok(morceaux[1][2] == morceaux[3][2], "conservation : les deux piles n’ont pas la même hauteur")
# seringue : piston à 300 mL, graduations régulières
c_ = code["seringue-a-gaz-300-ml-de-dioxyde-de-carbone"]
gr = {int(v): F(x) for x, v in re.findall(r"anchor=south[^\]]*\] at \(([\d.]+),0\.520\) \{\$(\d+)\$\}", c_)}
ech = {x / v for v, x in gr.items() if v}
ok(len(gr) == 5 and len(ech) == 1, "seringue : graduations")
piston = re.search(r"\\fill\[otInk!55\] \(([\d.]+),-0\.3\)", c_)
ok(piston is not None and ech and piston and proche(F(piston.group(1)), Vco2 * 1000 * next(iter(ech))), "seringue : le piston n’est pas sur le volume de gaz")
# béchers du titrage : niveaux proportionnels aux volumes (10,0 mL puis 22,0 mL)
c_ = code["equivalence-la-solution-devient-incolore"]
niv = {coul: F(h) for coul, h in re.findall(r"\\fill\[(solDiiode|solIncolore)\] \([-\d.]+,0\.000\) rectangle \([-\d.]+,([\d.]+)\);", c_)}
ok(len(niv) == 2 and niv["solIncolore"] / niv["solDiiode"] == (V0 + VE) / V0, "béchers : le volume doit passer de V0 à V0 + VE")
niv0 = re.search(r"\\fill\[solDiiode\] \([-\d.]+,0\.000\) rectangle \([-\d.]+,([\d.]+)\);", code["titrage-du-diiode-par-le-thiosulfate"])
ok(niv0 is not None and niv and F(niv0.group(1)) == niv.get("solDiiode"), "montage de titrage : niveau du bécher ≠ 10,0 mL")


def menisque(c_, couleur):
    """Bas du ménisque : point le plus bas de la courbe de Bézier du liquide."""
    m = re.search(rf"\\fill\[{couleur}\] \([\d.]+,[\d.]+\) -- \(0(?:\.000)?,([\d.]+)\) \.\. controls \([\d.]+,([\d.]+)\) and \([\d.]+,\2\) \.\. \([\d.]+,\1\)", c_)
    ok(m is not None, f"ménisque {couleur} introuvable")
    return (F(m.group(1)) + 3 * F(m.group(2))) / 4 if m else F(0)


c_ = code["lecture-de-la-burette-12-0-ml"]
lab = {int(v): F(y) for y, v in re.findall(r"anchor=east[^\]]*\] at \(-0\.100,([\d.]+)\) \{\$(\d+)\$\}", c_)}
ok(sorted(lab) == [11, 12, 13] and lab[11] > lab[12] > lab[13], "burette : graduations (elles augmentent vers le bas)")
ok(proche(menisque(c_, "solThio"), lab.get(int(VE * 1000), 0), F(1, 200)), "burette : le bas du ménisque n’est pas sur 12,0 mL")
traits = re.findall(r"\\draw\[otInk, line width=0\.(?:45|7)pt\] \(0,([\d.]+)\) -- \(([\d.]+),\1\);", c_)
ok(len(traits) == 29, f"burette : {len(traits)} graduations (attendu : une tous les 0,1 mL)")
c_ = code["eprouvette-8-50-ml-d-anhydride-acetique"]
lab = {int(v): F(y) for y, v in re.findall(r"anchor=west[^\]]*\] at \(0\.680,([\d.]+)\) \{\$(\d+)\$\}", c_)}
ech = {(lab[b] - lab[a]) / (b - a) for a, b in zip(sorted(lab), sorted(lab)[1:])}
ok(len(lab) == 5 and len(ech) == 1, "éprouvette : graduations")
if lab and len(ech) == 1:
    e_ = ech.pop()
    ok(proche(menisque(c_, "otOrange!22"), lab[2] + (Vanh - 2) * e_, F(1, 200)), "éprouvette : le liquide n’est pas à 8,50 mL")
# énoncés : aucune réponse dans les schémas ni dans les textes des images
alts = {f["nom"]: f["alt"] for f in INFO["figures"]}
for nom, interdits in (("fer-et-soufre-5-60-g-et-4-00-g-avant-chauffage", ("0{,}100", "0{,}125", "limitant", "8{,}80", "9{,}60")),
                       ("calcaire-dans-l-acide-chlorhydrique", ("0{,}0125", "0{,}0200", "0{,}0250", "300", "limitant", "0{,}750")),
                       ("titrage-du-diiode-par-le-thiosulfate", ("6{,}00", "15{,}2", "10^", "incolore")),
                       ("synthese-de-l-aspirine-chauffage-a-reflux", ("0{,}0500", "0{,}0900", "9{,}18", "9{,}00", "70", "limitant"))):
    ecrits = " | ".join(textes(code[nom]))
    ok(len(ecrits) > 20, f"énoncé : textes de {nom} non lus")
    ok(not any(z in ecrits for z in interdits), f"énoncé : le schéma {nom} écrit une réponse")
    ok("otGreenDark" not in code[nom], f"énoncé : le schéma {nom} marque une réponse en vert")
for nom, interdits in (("fer-et-soufre-5-60-g-et-4-00-g-avant-chauffage", ("0,100", "0,125", "limitant", "8,80")),
                       ("calcaire-dans-l-acide-chlorhydrique", ("0,0125", "0,0200", "0,0250", "300", "limitant")),
                       ("titrage-du-diiode-par-le-thiosulfate", ("6,00", "15,2", "10⁻", "incolore")),
                       ("synthese-de-l-aspirine-chauffage-a-reflux", ("0,0500", "0,0900", "9,18", "9,00", "70", "limitant"))):
    ok(not any(z in alts[nom] for z in interdits), f"énoncé : le texte de l’image {nom} donne une réponse")
tous = " ".join(alts.values())
for frag in ("0,100 mol de fer (5,60 ÷ 56,0)", "0,125 mol de soufre (4,00 ÷ 32,0)", "xmax = 0,100 mol", "0,0250 mol de soufre",
             "8,80 g de sulfure de fer et 0,800 g de soufre", "0,0200 mol de carbonate de calcium (2,00 ÷ 100)", "0,0250 mol d’ions H+ (0,500 × 0,0500)",
             "xmax = 0,0125 mol", "0,00750 mol de CaCO3", "0,00750 × 100 = 0,750 g", "V = 0,0125 × 24,0 = 0,300 L", "n(H+) = 2 × 0,0200 = 0,0400 mol",
             "V = 0,0400 ÷ 0,500 = 0,0800 L", "22,0 mL de solution incolore", "6,00 × 10⁻⁴ mol à zéro pour VE = 12,0 mL",
             "n = 0,100 × 0,0120 = 1,20 × 10⁻³ mol", "C0 = 6,00 × 10⁻² mol/L", "6,00 × 10⁻² × 253,8 ≈ 15,2 g", "n = 6,90 ÷ 138 = 0,0500 mol",
             "m = 1,08 × 8,50 = 9,18 g et n = 9,18 ÷ 102 = 0,0900 mol", "il reste 0,0400 mol d’anhydride acétique", "mmax = 9,00 g",
             "xf = 6,30 ÷ 180 = 0,0350 mol", "η = 0,0350 ÷ 0,0500 = 0,700, soit 70,0 %"):
    ok(frag in tous, f"textes des images : « {frag} » absent")

# ---------------------------------------------------------------- 5. Forme de la page
from PIL import Image  # noqa: E402

EXAMEN = "Type bac"
ok(len(INFO["titreSeo"]) <= 65, f"titreSeo trop long ({len(INFO['titreSeo'])})")
ok(140 <= len(INFO["description"]) <= 160, f"description : {len(INFO['description'])} caractères")
ok(all(re.search(r"\b4 exercices\b", INFO[c_]) for c_ in ("description", "chapo", "resume")), "nombre d’exercices annoncé")
# partie de la page « Physique-chimie » (depuis le 10/12/2026 : exercices de physique, exercices de chimie, formules)
# rubrique « Exercices corrigés de physique-chimie » (depuis le 11/12/2026), classe de Première ; l'ancienne adresse renvoie ici
ok(INFO["niveaux"] == ["Lycée"] and INFO["theme"] == "1re · Tableau d’avancement" and INFO.get("section") == "premiere" and "chapitresLies" not in INFO, "niveau, thème et classe")
ok(ICI.parent.name == "exercices-corriges-physique-chimie" and INFO["slug"] == SLUG == "tableau-d-avancement-premiere" and INFO["titreCourt"] == "Tableau d’avancement", "rubrique, adresse et titre court")
ok(INFO.get("anciennesAdresses") == ["/ressources-gratuites/physique-chimie/tableau-d-avancement-exercices-corriges/"], "ancienne adresse à rediriger")
ok(len(re.findall(r"^## Exercice \d+ : .* \{Lycée\}$", CORPS, re.M)) == 4, "4 exercices de niveau Lycée")
niveaux = re.findall(r"^\| (\d) \| [^|]+ \| ([^|]+) \|$", CORPS, re.M)
ok([k for k, _ in niveaux] == list("1234"), "tableau des exercices")
for k, niv in niveaux:
    ok(re.search(rf"^## Exercice {k} :.*\n\n\*[^*\n]*· {re.escape(niv.strip())} ·", CORPS, re.M) is not None, f"Ex{k} : niveau du tableau ≠ niveau de l’exercice")
ok([niv.strip() for _, niv in niveaux].count(EXAMEN) == 1 and niveaux[-1][1].strip() == EXAMEN, f"le dernier exercice, et lui seul, est « {EXAMEN} »")
ok("## Exercice 4 : Type bac – " in CORPS, "titre de l’exercice type bac")
figs = INFO["figures"]
appels = [int(k) for k in re.findall(r"\[IMAGE_(\d+)\]", CORPS)]
ok(appels == list(range(1, len(figs))), f"appels d’images {appels} pour {len(figs)} figures")
ok(figs[-1].get("carte") and figs[-1]["nom"] == INFO["vignette"], "la carte doit être la dernière figure")
ok(noms_fig == [f["nom"] for f in figs], "ordre des figures : formulaire.md ≠ figures.py")
for f in figs:
    ok(len(f["alt"]) >= 15, f"alt trop court : {f['nom']}")
    png = ICI / "figures" / "images" / (f["nom"] + ".png")
    ok(png.exists(), f"image manquante : {png.name}")
    if png.exists():
        with Image.open(png) as im:
            ok(im.width <= 900, f"{png.name} : {im.width} px de large")
pngs = {p.stem for p in (ICI / "figures" / "images").glob("*.png")}
ok(pngs == {f["nom"] for f in figs}, f"images en trop : {pngs - {f['nom'] for f in figs}}")
QUESTIONS = {1: 4, 2: 5, 3: 4, 4: 5}
for k in sorted(EN):
    ok("[IMAGE_" in EN[k], f"Ex{k} : il faut un schéma dans l’énoncé")
    posees = len(re.findall(r"^\d+\. ", EN[k], re.M))
    corrigees = len(re.findall(r"^#### Question ", CO[k], re.M))
    ok(posees == corrigees == QUESTIONS[k], f"Ex{k} : {posees} questions posées, {corrigees} corrigées")
    for qq in re.split(r"^#### ", CO[k], flags=re.M)[1:]:
        for boite in ("::: methode", "::: etape", "::: resultat", "::: attention Erreur fréquente", "[IMAGE_"):
            ok(boite in qq, f"Ex{k} « {qq.splitlines()[0]} » : il manque {boite}")
        attention = qq.split("::: attention Erreur fréquente", 1)[-1]
        ok(re.search(r"\$[^$]*\d[^$]*\$", attention) is not None, f"Ex{k} « {qq.splitlines()[0]} » : l’erreur fréquente sans calcul")
        ok(qq.index("[IMAGE_") < qq.index("::: resultat"), f"Ex{k} « {qq.splitlines()[0]} » : le schéma doit précéder le résultat")
ok(CORPS.count("[ABONNEMENT]") == 1 and CORPS.count("[OUTIL]") == 0 and "outil" not in INFO, "marqueurs : abonnement, pas d’outil")
ok(CORPS.index("## Exercice 2") < CORPS.index("[ABONNEMENT]") < CORPS.index("## Exercice 3"), "abonnement après l’exercice 2")
ok(CORPS.count("[CORRECTION]") == CORPS.count("[FIN_CORRECTION]") == 4, "4 corrections repliées")
for chemin in INFO["liees"]:
    ok((FRONT / "contenu" / chemin / "formulaire.md").exists(), f"page liée introuvable : {chemin}")
for chemin in ("physique-chimie/quantite-de-matiere-concentration",):
    autre = (FRONT / "contenu" / chemin / "formulaire.md").read_text(encoding="utf-8")
    retour = json.loads(autre.split("\n---\n")[0].removeprefix("---\n"))
    ok(f"exercices-corriges-physique-chimie/{SLUG}" in retour.get("liees", []), f"lien retour absent : {chemin}")
    ok(f"/ressources-gratuites/exercices-corriges-physique-chimie/{SLUG}/" in autre.split("<!-- optitab:1 -->", 1)[1], f"lien dans le texte absent : {chemin}")
for lien in re.findall(r"\]\((/ressources-gratuites/[^)]*)\)", CORPS):
    ok(lien.endswith("/"), f"lien sans « / » final : {lien}")
    ok((FRONT / "contenu" / lien.removeprefix("/ressources-gratuites/").strip("/") / "formulaire.md").exists(), f"lien mort : {lien}")
# redirection de l’ancien chapitre « avancement et bilan de matière » (retraits.mjs)
retraits = (FRONT / "scripts" / "ressources" / "retraits.mjs").read_text(encoding="utf-8")
bloc = re.search(rf"'{SLUG}': \[(.*?)\]", retraits, re.S)
CHAPITRES = {"premiere/avancement-et-bilan-de-matiere"}
ok(bloc is not None and set(re.findall(r"'([^']+)'", bloc.group(1))) == CHAPITRES, "retraits.mjs : chapitre non redirigé vers la page")
for ch in CHAPITRES:
    ok(retraits.count(f"'{ch}'") == 1, f"retraits.mjs : {ch} cité plusieurs fois")
sans_maths = re.sub(r"\$[^$]+\$", "", re.sub(r"\$\$.+?\$\$", "", CORPS, flags=re.S))
ok("'" not in sans_maths, "apostrophes typographiques")
ok("'" not in json.dumps(INFO, ensure_ascii=False), "apostrophes typographiques (en-tête)")
ok("sweelco" not in TEXTE.lower() and "OPTITAB" not in TEXTE, "noms interdits")
ok(not re.search(r"\b(\d+) (?:chapitres|exercices corrigés en ligne)", TEXTE), "aucun chiffre du site écrit en dur")
for fichier in (ICI / "formulaire.md", ICI / "figures" / "figures.py", ICI / "verifier.py"):
    octets = fichier.read_bytes()
    ok(not any(c_ in octets for c_ in (b"\t", b"\x0c", b"\x08", b"\x07", b"\x0b", b"\r")), f"{fichier.name} : caractère de contrôle ou fin de ligne CRLF")
formules = re.findall(r"\$\$(.+?)\$\$", CORPS, re.S) + re.findall(r"\$([^$]+)\$", re.sub(r"\$\$.+?\$\$", " ", CORPS, flags=re.S))
ok(len(formules) > 300, f"formules lues : {len(formules)}")
for f_ in formules:
    ok(not re.search(r"(?<![\\A-Za-z])(imes|frac|dfrac|times|div|approx|text|mathrm|rho|eta|max|longrightarrow|rightarrow|quad)\b", f_), f"commande LaTeX sans antislash : {f_[:40]}")
# unités : jamais un résultat sans unité dans un encadré « résultat »
for k in sorted(CO):
    for r_ in boites(CO[k], "resultat"):
        for m in re.finditer(r"\$(\d[\d{},\\]*)\$(?!\s*(?:mol/L|mol|g/L|g/mol|g|mL|L|%|°C)(?![A-Za-z]))", r_):
            ok(False, f"Ex{k} : nombre sans unité dans un résultat ({m.group(1)})")
# exemples de la FAQ : calculs justes, et absents des exercices
faq = " ".join(r_ for _, r_ in INFO["faq"])
ok(F("0.40") / 2 == F("0.20") < F("0.30") and F("0.60") / 2 == F("0.30") < F("0.50") and F("8.0e-4") / 2 == F("4.0e-4")
   and F("0.050") * 24 == F("1.2") and F("4.5") / 6 == F("0.75"), "FAQ : calculs")
for ex_faq in ("1,0 − x, 2,4 − 3x et 2x", "0,30 − x = 0 donne 0,30 mol et 0,40 − 2x = 0 donne 0,20 mol, donc les ions H+ sont limitants",
               "0,60 ÷ 2 = 0,30 et 0,50 ÷ 1 = 0,50, donc xmax = 0,30 mol et le magnésium est limitant", "8,0 × 10⁻⁴ mol de B",
               "4,0 × 10⁻⁴ mol de A", "0,050 × 24,0 = 1,2 L", "4,5 ÷ 6,0 = 0,75, soit 75 %"):
    ok(ex_faq in faq, f"FAQ : « {ex_faq} » absent")
for deja in ("N_2", "NH_3", "Zn", "Mg", "2{,}4", "1{,}2$ L", "4{,}5", "$75$ %"):
    ok(deja not in CORPS, f"exemple de la FAQ repris dans les exercices : {deja}")
# contextes et données : pas déjà dans les pages liées
for chemin in INFO["liees"]:
    autre = (FRONT / "contenu" / chemin / "formulaire.md").read_text(encoding="utf-8")
    for propre in ("Camille", "Yanis", "aspirine", "salicylique", "anhydride", "thiosulfate", "sulfure de fer", "FeS", "CaCO", "effervescence",
                   "5{,}60", "6{,}90", "8{,}50", "253{,}8", "N_2 + 3", "Zn + 2", "2\\,Mg", "2 Mg"):
        ok(propre not in autre, f"contexte déjà présent dans {chemin} : {propre}")
qm = (FRONT / "contenu" / "physique-chimie" / "quantite-de-matiere-concentration" / "formulaire.md").read_text(encoding="utf-8")
for exemple in ("CH_4", "méthane", "0{,}80$ mol", "0{,}50$ mol de méthane"):
    ok(exemple not in CORPS, f"exemple de la page « quantité de matière » repris : {exemple}")
ok("CH_4" in qm, "la page « quantité de matière » a changé d’exemple : revoir ce contrôle")

print(f"{controles} contrôles ({stats['egalites']} égalités, {stats['arrondis']} arrondis, {stats['comparaisons']} comparaisons, "
      f"{stats['unites']} avec unités des deux côtés, {stats['symboles']} unités de grandeurs nommées, {len(equations)} équations), {len(erreurs)} erreur(s)")
for e_ in erreurs[:40]:
    print("  ✗", e_)
sys.exit(1 if erreurs else 0)
