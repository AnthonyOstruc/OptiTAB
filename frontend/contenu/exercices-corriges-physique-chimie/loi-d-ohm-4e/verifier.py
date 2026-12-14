# -*- coding: utf-8 -*-
"""Vérification de la page « Loi d’Ohm : exercices corrigés (4e et 3e) ».

    python -X utf8 contenu/exercices-corriges-physique-chimie/loi-d-ohm-4e/verifier.py

1. Chaque relation entre grandeurs écrite dans la page, la FAQ, les textes des
   images et les schémas (« = », « ≈ », « < », « > », « ⩽ », « ⩾ », « , soit »,
   « , soit environ ») est recalculée en fractions exactes, AVEC SES UNITÉS :
   mA, A, V, Ω, kΩ, W, J, kJ, Wh, s, min et h sont ramenés aux unités SI et
   leurs dimensions comparées (une tension n'est jamais égale à une intensité,
   des minutes ne sont pas des secondes). Un côté sans unité est comparé au
   nombre écrit de l'autre côté. Une égalité doit être exacte, un « ≈ »
   l'arrondi au nombre de décimales écrit, une comparaison vraie.
2. Chaque réponse est recalculée à partir des seules données lues dans les
   énoncés (lois d'Ohm, d'additivité des tensions, des nœuds, puissance,
   énergie) et cherchée dans le résultat de la question.
3. Les données des énoncés sont celles des schémas : les points des
   graphiques sont mesurés avec les graduations dessinées, les barres, les
   positions sur les axes et le nombre de filaments sont relus dans le TikZ ;
   la DEL est dans le sens passant, l'ampèremètre en série, le voltmètre en
   dérivation ; les schémas et les textes des images des énoncés ne donnent
   pas les réponses.
4. Référencement et forme de la page (4 exercices), redirections des anciens
   chapitres, liens retour, contextes absents des pages liées.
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


V_, A_, S_ = (1, 0, 0), (0, 1, 0), (0, 0, 1)


def dim(*parts):
    return tuple(sum(p[i] * e for p, e in parts) for i in range(3))


OHM, WATT, JOULE = dim((V_, 1), (A_, -1)), dim((V_, 1), (A_, 1)), dim((V_, 1), (A_, 1), (S_, 1))
UNITES = {
    "mA": (F(1, 1000), A_), "A": (F(1), A_), "V": (F(1), V_), "mV": (F(1, 1000), V_),
    "Ω": (F(1), OHM), "kΩ": (F(1000), OHM), "W": (F(1), WATT), "kW": (F(1000), WATT),
    "J": (F(1), JOULE), "kJ": (F(1000), JOULE), "Wh": (F(3600), JOULE), "kWh": (F(3600000), JOULE),
    "s": (F(1), S_), "min": (F(60), S_), "minute": (F(60), S_), "minutes": (F(60), S_), "h": (F(3600), S_),
}


def norm(s):
    """Texte (LaTeX ou Unicode) → suite de nombres, unités, opérations et relations."""
    s = s.replace("$", " ")
    s = re.sub(r"\\(?:begin|end)\{aligned\}", " ", s).replace("&", " ").replace("\\\\", " ")
    s = dfrac(s)
    s = re.sub(r"\\text\{\s*([^{}]*?)\s*\}", r" \1 ", s)
    s = s.replace("\\Omega", "Ω")
    s = s.replace("{,}", ",")
    for _ in range(3):
        s = re.sub(r"(\d)\\,(\d{3})(?!\d)", r"\1\2", s)
        s = re.sub(r"(\d)[\u00a0\u202f\u2009 ](\d{3})(?![\d,])", r"\1\2", s)
    s = re.sub(r"(\d),(\d)", r"\1.\2", s)
    for a, b in (("\\times", "*"), ("\\div", "/"), ("\\approx", "≈"), ("\\leqslant", "≤"), ("\\geqslant", "≥"),
                 ("\\leq", "≤"), ("\\geq", "≥"), ("\\neq", "≠"), ("\\left", " "), ("\\right", " "),
                 ("×", "*"), ("÷", "/"), ("−", "-"), ("⩽", "≤"), ("⩾", "≥")):
        s = s.replace(a, b)
    s = re.sub(r"\\[,;:! ]", " ", s)
    s = re.sub(r"\bk\s+Ω", "kΩ", s)
    s = s.replace("{", " ").replace("}", " ")
    s = re.sub(r",\s*soit\s+environ\b", " ≈ ", s)
    s = re.sub(r",\s*soit\b", " = ", s)
    return s


TOK = re.compile(r"(\d+(?:\.\d+)?)|([A-Za-zÀ-ÖØ-öø-ÿΩ][A-Za-z0-9À-ÖØ-öø-ÿΩ_’']*)|(≈|≤|≥|≠|=|<|>)|([-+*/()])|(\S)")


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
    """Analyse descendante : expr := terme (± terme)* ; terme := facteur (× ou ÷ facteur)* ; facteur := −facteur | (expr) | nombre [unité]."""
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
            d = None if g.d is None and h.d is None else dim((g.d or (0, 0, 0), 1), (h.d or (0, 0, 0), 1 if op == "*" else -1))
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
    """Plus longue suite de jetons numériques collée à la relation, réduite jusqu'à être lisible."""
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


# Grandeur nommée en tête d'une chaîne « U = … = 9,0 V » : chaque côté qui porte une unité doit avoir sa dimension.
SYMB_DIM = {"U": V_, "U_R": V_, "R": OHM, "I": A_, "I_1": A_, "I1": A_, "P": WATT, "E": JOULE}
SYMBOLIQUE = re.compile(r"^(?:[A-Z](?:_\w*)?|[A-Z]\d|pile|DEL)$")


def relations(brut, ou):
    toks = jetons(brut)
    chaine = None
    for i, (genre, rel) in enumerate(toks):
        if genre == "autre":
            suiv = toks[i + 1] if i + 1 < len(toks) else ("", "")
            prec = toks[i - 1] if i else ("", "")
            if rel in SYMB_DIM and suiv[0] == "rel" and prec[0] != "op":
                chaine = (rel, SYMB_DIM[rel])
            elif not SYMBOLIQUE.match(rel):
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


# la page : ligne par ligne (un bloc $$ … $$ est une seule ligne)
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
ok(stats["egalites"] >= 110 and stats["arrondis"] >= 12 and stats["unites"] >= 40 and stats["symboles"] >= 60,
   f"relations lues : {stats}")


# ---------------------------------------------------------------- 2. Réponses recalculées depuis les énoncés
def nombre(s):
    return F(s.replace("{,}", ".").replace("\\,", ""))


def fr(x, d):
    """Nombre à la française en LaTeX avec d décimales : 9{,}0."""
    return f"{float(x):.{d}f}".replace(".", "{,}")


def mille(n):
    s = str(int(n))
    return s if len(s) <= 3 else f"{s[:-3]}\\,{s[-3:]}"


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
    return [nombre(x) for x in m.groups()] if m else None


NB = r"([\d{},\\]+)"
# Exercice 1
R1, I1 = lire(1, rf"résistance de \${NB}\$ Ω et l’ampèremètre indique \${NB}\$ mA", "R1, I1")
U2, I2 = lire(1, rf"Le voltmètre indique \${NB}\$ V et l’ampèremètre \${NB}\$ mA", "U2, I2")
R3k, U3 = lire(1, rf"résistance de \${NB}\$ kΩ et le voltmètre indique \${NB}\$ V", "R3, U3")
I1, I2, R3 = I1 / 1000, I2 / 1000, R3k * 1000
ok((R1, I1, U2, I2, R3, U3) == (FIG.EX1_R1, FIG.EX1_I1, FIG.EX1_U2, FIG.EX1_I2, FIG.EX1_R3, FIG.EX1_U3), "Ex1 : données de la page ≠ figures")
ok(f"vaut ${fr(R1 * I1, 1)}$ V" in resultat(1, 1), f"Ex1 Q1 : U = {R1 * I1}")
ok(f"vaut ${U2 / I2}$ Ω" in resultat(1, 2), f"Ex1 Q2 : R = {U2 / I2}")
ok(f"vaut ${fr(U3 / R3, 3)}$ A, soit ${fr(U3 / R3 * 1000, 1)}$ mA" in resultat(1, 3), f"Ex1 Q3 : I = {U3 / R3}")

# Exercice 2
def tableau(apres):
    bloc = EN[2].split(apres, 1)[1]
    lignes = [l for l in bloc.splitlines() if l.startswith("|")][:3]
    return [[nombre(c.strip().strip("$")) for c in l.strip("|").split("|")[1:]] for l in (lignes[0], lignes[2])]


I_R, U_R_ = tableau("Mesures pour le résistor")
U_L, I_L = tableau("Mesures pour la lampe")
ok(I_R == FIG.EX2_I_MA and U_R_ == FIG.EX2_U, "Ex2 : mesures du résistor ≠ figures")
ok(U_L == FIG.EX2_LAMPE_U and I_L == FIG.EX2_LAMPE_I_MA, "Ex2 : mesures de la lampe ≠ figures")
quot = {u / (i / 1000) for i, u in zip(I_R, U_R_) if i}
ok(len(quot) == 1 and U_R_[0] == 0 and I_R[0] == 0, "Ex2 : les mesures du résistor ne sont pas proportionnelles")
R2_ = quot.pop()
ok("proportionnelle" in resultat(2, 1) and "droite qui passe par l’origine" in resultat(2, 1), "Ex2 Q1 : conclusion")
ok(f"vaut ${R2_}$ Ω" in resultat(2, 2), f"Ex2 Q2 : R = {R2_}")
(U_lu,) = lire(2, rf"vaut \${NB}\$ V \?", "tension lue")
ok(U_lu == FIG.EX2_U_LU, "Ex2 : 5,4 V ≠ figures")
I_lu = U_lu / R2_
ok(f"vaut ${fr(I_lu, 3)}$ A, soit ${int(I_lu * 1000)}$ mA" in resultat(2, 3) and I_lu * 1000 == int(I_lu * 1000), f"Ex2 Q3 : I = {I_lu}")
ok(f"environ ${int(I_lu * 1000)}$ mA" in question(2, 3), "Ex2 Q3 : lecture graphique")
ql = [u / (i / 1000) for u, i in zip(U_L, I_L) if i]
ok(all(a < b for a, b in zip(ql, ql[1:])), "Ex2 Q4 : la résistance de la lampe doit augmenter avec l’intensité")
ok(f"= {fr(ql[0], 0)}$ Ω" in question(2, 4) and f"\\approx {round(ql[-1])}$ Ω" in question(2, 4), f"Ex2 Q4 : quotients {float(ql[0])}, {float(ql[-1])}")
ok("n’est pas un dipôle ohmique" in resultat(2, 4), "Ex2 Q4 : conclusion")
ok(f"= {fr(F(6) / 10, 2)}$ A, soit $600$ mA" in question(2, 4) and U_L[-1] / ql[0] == F(6, 10), "Ex2 Q4 : erreur fréquente (600 mA)")

# Exercice 3
(Up,) = lire(3, rf"pile de \${NB}\$ V", "pile")
Ud, Im = lire(3, rf"tension de fonctionnement de \${NB}\$ V et une intensité maximale de \${NB}\$ mA", "DEL")
Im /= 1000
serie = lire(3, rf"résistors de \$(\d+)\$ Ω, \$(\d+)\$ Ω et \$(\d+)\$ Ω", "valeurs")
(Pm,) = lire(3, rf"puissance de \${NB}\$ W au maximum", "puissance maximale")
ok((Up, Ud, Im, serie, Pm) == (FIG.EX3_U_PILE, FIG.EX3_U_DEL, FIG.EX3_I_MAX, FIG.EX3_SERIE, FIG.EX3_P_MAX), "Ex3 : données ≠ figures")
Ur = Up - Ud
ok(f"vaut ${fr(Ur, 1)}$ V" in resultat(3, 1), f"Ex3 Q1 : U_R = {Ur}")
Rp = Ur / Im
ok(f"de ${Rp}$ Ω" in resultat(3, 2), f"Ex3 Q2 : R = {Rp}")
choix = min(r for r in serie if Ur / r <= Im)
Ic = Ur / choix
ok(choix == FIG.EX3_CHOIX and f"résistor de ${choix}$ Ω" in resultat(3, 3), f"Ex3 Q3 : choix {choix}")
ok(f"environ ${fr(Ic * 1000, 1)}$ mA, soit environ ${fr(Ic, 3)}$ A" in resultat(3, 3), f"Ex3 Q3 : I = {float(Ic)}")
for r in serie:
    ok(f"\\dfrac{{7{{,}}0}}{{{r}}} \\approx {fr(Ur / r, 4)}\\ \\text{{A}}$, soit ${fr(Ur / r * 1000, 1)}$ mA" in question(3, 3), f"Ex3 Q3 : intensité pour {r} Ω")
P = Ur * F(str(round(float(Ic), 3)))
ok(f"puissance d’environ ${fr(P, 2)}$ W, inférieure à ${fr(Pm, 2)}$ W" in resultat(3, 4) and P < Pm, f"Ex3 Q4 : P = {float(P)}")
ok(F(str(round(float(Ic), 3))) == FIG.EX3_I_ARRONDI, "Ex3 : intensité arrondie ≠ figures")

# Exercice 4
n, R4 = lire(4, rf"comporte \$(\d+)\$ filaments identiques, de résistance \${NB}\$ Ω", "filaments")
(U4,) = lire(4, rf"batterie de \$(\d+)\$ V", "batterie")
(tmin,) = lire(4, rf"pendant \$(\d+)\$ minutes", "durée")
ok((n, R4, U4, tmin) == (FIG.EX4_N, FIG.EX4_R, FIG.EX4_U, FIG.EX4_T_MIN), "Ex4 : données ≠ figures")
ok("les autres continuent de chauffer" in EN[4] and "en dérivation" in resultat(4, 1) and f"${U4}$ V" in resultat(4, 1), "Ex4 Q1 : dérivation")
I1_4 = U4 / R4
ok(f"intensité ${fr(I1_4, 1)}$ A" in resultat(4, 2), f"Ex4 Q2 : I1 = {I1_4}")
ok(f"courant de ${n * I1_4}$ A" in resultat(4, 3) and f"de ${(n - 1) * I1_4}$ A si un filament est coupé" in resultat(4, 3), "Ex4 Q3 : 16 A et 14 A")
P4 = U4 * n * I1_4
ok(f"puissance électrique de ${P4}$ W" in resultat(4, 4) and n * (U4 * I1_4) == P4, f"Ex4 Q4 : P = {P4}")
E4 = P4 * tmin * 60
ok(f"énergie de ${mille(E4)}$ J, soit ${E4 / 3600}$ Wh" in resultat(4, 5), f"Ex4 Q5 : E = {E4}")


# ---------------------------------------------------------------- 3. Schémas
def nb(x):
    return F(str(x))


def graduations(c_):
    """Graduations dessinées : valeur → abscisse (axe horizontal) et valeur → ordonnée (axe vertical)."""
    gx = {int(v): F(x) for x, v in re.findall(r"at \(([\d.]+),-0\.120\) \{\$(\d+)\$\}", c_)}
    gy = {int(v): F(y) for y, v in re.findall(r"at \(-0\.120,([\d.]+)\) \{\$(\d+)\$\}", c_)}
    kx = {x / v for v, x in gx.items()}
    ky = {y / v for v, y in gy.items()}
    ok(len(kx) == 1 and len(ky) == 1 and len(gx) >= 4 and len(gy) >= 4, "graduations irrégulières")
    return kx.pop(), ky.pop()


def points(c_, coul="otNavy", r="0.065"):
    return [(F(x), F(y)) for x, y in re.findall(rf"\\fill\[{coul}\] \(([\d.]+),([\d.]+)\) circle \({r}\)", c_)]


def proche(a, b, tol=F(1, 1000)):
    return abs(F(a) - F(b)) <= tol


R_NOMS = ["caracteristique-d-un-resistor-droite-passant-par-l-origine", "resistance-150-ohms-lue-sur-la-caracteristique", "lecture-graphique-36-ma-pour-5-4-v"]
for nom in R_NOMS:
    c_ = code[nom]
    kx, ky = graduations(c_)
    pts = points(c_)
    ok(len(pts) == len(I_R) and all(proche(x, i * kx) and proche(y, u * ky) for (x, y), i, u in zip(pts, I_R, U_R_)), f"{nom} : points ≠ mesures")
    m = re.search(r"\\draw\[otNavy, line width=1\.4pt\] \(0\.000,0\.000\) -- \(([\d.]+),([\d.]+)\);", c_)
    ok(m is not None and proche((F(m.group(2)) / ky) / (F(m.group(1)) / kx) * 1000, R2_, F(1, 100)), f"{nom} : pente de la droite ≠ {R2_} Ω")
for nom, (i, u) in ((R_NOMS[1], (I_R[FIG.EX2_POINT], U_R_[FIG.EX2_POINT])), (R_NOMS[2], (I_lu * 1000, U_lu))):
    kx, ky = graduations(code[nom])
    ok(f"(0.000,{float(u * ky):.3f}) -- ({float(i * kx):.3f},{float(u * ky):.3f}) -- ({float(i * kx):.3f},0.000)" in code[nom], f"{nom} : pointillés de lecture")
lam = code["caracteristique-d-une-lampe-dipole-non-ohmique"]
kx, ky = graduations(lam)
pts = points(lam)
ok(len(pts) == len(I_L) and all(proche(x, i * kx) and proche(y, u * ky) for (x, y), i, u in zip(pts, I_L, U_L)), "lampe : points ≠ mesures")
courbe = re.search(r"coordinates \{([^}]*)\}", lam).group(1)
ok([(F(x), F(y)) for x, y in re.findall(r"\(([\d.]+),([\d.]+)\)", courbe)] == pts, "lampe : la courbe ne passe pas par les points")
m = re.search(r"\(0\.000,0\.000\) -- \(([\d.]+),([\d.]+)\);", lam.split("dash pattern=on 4pt off 2.5pt]", 1)[1])
ok(m is not None and proche((F(m.group(2)) / ky) / (F(m.group(1)) / kx) * 1000, ql[0], F(1, 100)), "lampe : droite de 10 Ω")
ok(len(points(lam, "otOrange", "0.085")) == 2, "lampe : points A et B")

e4 = code["energie-115-200-j-en-10-minutes"]
kx, ky = graduations(e4)
m = re.search(r"\\draw\[otGreenDark, line width=1\.4pt\] \(0\.000,0\.000\) -- \(([\d.]+),([\d.]+)\);", e4)
ok(m is not None and proche(F(m.group(1)) / kx, tmin * 60) and proche(F(m.group(2)) / ky, E4 / 1000, F(1, 10)), "énergie : fin de la droite ≠ (600 s ; 115,2 kJ)")

bar = code["additivite-des-tensions-7-v-et-2-v"]
rects = [(F(a), F(b)) for a, b in re.findall(r"rectangle \(([\d.]+),([\d.]+)\);", bar)]
ok(len(rects) == 2 and rects[0][0] / Ur == rects[1][0] / Up, "barre des tensions : longueurs non proportionnelles à 7,0 V et 9,0 V")
axe = code["choix-de-la-resistance-390-ohms-intensite-18-ma"]
dots = {c: F(x) for c, x in re.findall(r"\\fill\[(otRed|otGreenDark|otMuted)\] \(([\d.]+),0\) circle", axe)}
ech = {(dots[c] / (r - 300)) for c, r in zip(("otRed", "otGreenDark", "otMuted"), serie)}
ok(len(ech) == 1, "axe des résistances : positions irrégulières")
ok(f"({float((Rp - 300) * ech.pop()):.3f},0) --" in axe, "axe des résistances : 350 Ω mal placé")
for r in serie:
    ok(f"{{${fr(Ur / r * 1000, 1)}$ mA}}" in axe, f"axe des résistances : intensité pour {r} Ω")
jauge = code["puissance-du-resistor-0-13-w"]
gw = F(re.search(r"fill=otGreen!30[^;]*rectangle \(([\d.]+),0\.62\)", jauge).group(1))
rouge = F(re.search(r"\\draw\[otRed, line width=1\.5pt\] \(([\d.]+),0\)", jauge).group(1))
ok(proche(gw / rouge, P / Pm), "jauge : puissance et maximum non proportionnels")
blocs = [F(x) for x in re.findall(r"rectangle \(([\d.]+),0\.6\);", code["puissance-192-w-de-la-lunette-arriere"])]
ok(len(blocs) == n and all(proche(b, (j + 1) * blocs[0]) for j, b in enumerate(blocs)), "puissance : 8 cases égales")
ok(code["puissance-192-w-de-la-lunette-arriere"].count("{$24$}") == n, "puissance : 24 W par case")
lun = code["degivrage-de-la-lunette-arriere-filaments-chauffants"]
ok(len(re.findall(r"\\draw\[otOrange, line width=1\.1pt\] \(1\.05,", lun)) == n, "lunette : nombre de filaments")
for nom, attendus, fleches in (("huit-filaments-en-derivation-un-filament-coupe", n - 1, n - 1), ("loi-des-noeuds-intensite-16-a-dans-la-batterie", n, n)):
    c_ = code[nom]
    ok(len(re.findall(r"\\draw\[otInk, line width=0\.9pt, fill=white\] \([\d.]+,0\.800\) rectangle", c_)) == attendus, f"{nom} : filaments")
    ok(len(re.findall(r"-\{Stealth\[length=2\.4mm\]\}\] \([\d.]+,2\.180\)", c_)) == fleches, f"{nom} : flèches de courant")
# symboles : pile (+ en haut), DEL dans le sens passant, ampèremètre en série, voltmètre en dérivation
for nom, c_ in code.items():
    piles = re.findall(r"\\draw\[otInk, line width=0\.9pt\] \(([-\d.]+),([-\d.]+)\) -- \(([-\d.]+),\2\);\n\\draw\[otInk, line width=2\.4pt\] \(([-\d.]+),([-\d.]+)\) -- \(([-\d.]+),\5\);", c_)
    for xa, ya, xb, xc, yc, xd in piles:
        ok(F(ya) > F(yc) and F(xb) - F(xa) > F(xd) - F(xc), f"{nom} : pile mal dessinée (le grand trait fin, borne +, doit être en haut)")
for nom in ("circuit-del-et-resistance-de-protection-pile-9-v", "resistance-de-protection-350-ohms"):
    tri = re.search(r"fill=white\] \(([\d.]+),([\d.]+)\) -- \(([\d.]+),\2\) -- \(([\d.]+),([\d.]+)\) -- cycle", code[nom])
    ok(tri is not None and F(tri.group(5)) < F(tri.group(2)), f"{nom} : la DEL doit pointer vers le bas (sens du courant)")
for nom in ("circuit-de-mesure-loi-d-ohm-amperemetre-et-voltmetre", "loi-d-ohm-tension-9-v-pour-120-ohms-et-75-ma"):
    c_ = code[nom]
    ok("(3.600,1.280);" in c_ and "\\draw[otInk, line width=0.9pt] (3.600,0.720) --" in c_, f"{nom} : l’ampèremètre doit couper le fil (en série)")
    dots_ = re.findall(r"\\fill\[otInk\] \(([\d.]+),2\.000\) circle \(2pt\)", c_)
    ok(sorted(F(x) for x in dots_) == [F("1.05"), F("2.55")], f"{nom} : le voltmètre doit être branché aux deux bornes du résistor")
# énoncés : aucune réponse dans les schémas ni dans les textes des images
alts = {f["nom"]: f["alt"] for f in INFO["figures"]}
for nom, interdits in (("circuit-de-mesure-loi-d-ohm-amperemetre-et-voltmetre", ("9{,}0", "9,0", "220", "4{,}0", "4,0", "mA", " V}")),
                       ("montage-pour-tracer-la-caracteristique-d-un-dipole", ("150", "Omega", "ohmique", "droite")),
                       ("circuit-del-et-resistance-de-protection-pile-9-v", ("350", "7{,}0", "390", "U_R")),
                       ("degivrage-de-la-lunette-arriere-filaments-chauffants", ("dérivation", "série", "16", "2{,}0", "192"))):
    ecrits = " | ".join(textes(code[nom]))
    ok(len(ecrits) > 10, f"énoncé : textes de {nom} non lus")
    ok(not any(z in ecrits for z in interdits), f"énoncé : le schéma {nom} écrit une réponse")
    ok("otGreenDark" not in code[nom], f"énoncé : le schéma {nom} marque une réponse en vert")
for nom, interdits in (("circuit-de-mesure-loi-d-ohm-amperemetre-et-voltmetre", ("9,0", "220", "4,0")),
                       ("montage-pour-tracer-la-caracteristique-d-un-dipole", ("150", "Ω", "ohmique", "droite")),
                       ("circuit-del-et-resistance-de-protection-pile-9-v", ("350", "7,0", "390")),
                       ("degivrage-de-la-lunette-arriere-filaments-chauffants", ("dérivation", "série", "16 A", "2,0 A", "192"))):
    ok(not any(z in alts[nom] for z in interdits), f"énoncé : le texte de l’image {nom} donne une réponse")
tous = " ".join(alts.values())
for frag in ("U = 120 × 0,075 = 9,0 V", "R = 3,3 ÷ 0,015 = 220 Ω", "I = 6,0 ÷ 1 500 = 0,004 A = 4,0 mA", "R = 4,5 ÷ 0,030 = 150 Ω",
             "I = 5,4 ÷ 150 = 0,036 A = 36 mA", "vaut 10 Ω", "environ 23 Ω", "U_R = 9,0 − 2,0 = 7,0 V", "R = 7,0 ÷ 0,020 = 350 Ω",
             "330 Ω donne 21,2 mA", "390 Ω donne 17,9 mA", "470 Ω donne 14,9 mA", "P = 7,0 × 0,018 = 0,126 W", "I1 = 12 ÷ 6,0 = 2,0 A",
             "I = 16 A", "7 × 2,0 = 14 A", "P = 12 × 16 = 192 W", "E = 192 × 600 = 115 200 J, soit 32 Wh"):
    ok(frag in tous, f"textes des images : « {frag} » absent")

# ---------------------------------------------------------------- 4. Forme de la page
from PIL import Image  # noqa: E402

EXAMEN = "Type brevet"
ok(len(INFO["titreSeo"]) <= 65, f"titreSeo trop long ({len(INFO['titreSeo'])})")
ok(140 <= len(INFO["description"]) <= 160, f"description : {len(INFO['description'])} caractères")
ok(all(re.search(r"\b4 exercices\b", INFO[c_]) for c_ in ("description", "chapo", "resume")), "nombre d'exercices annoncé")
# rubrique « Exercices corrigés de physique-chimie » (depuis le 11/12/2026), classe 4e ; l'ancienne adresse renvoie ici
ok(INFO["niveaux"] == ["Collège"] and INFO["theme"] == "4e · Loi d’Ohm" and INFO.get("section") == "4e" and "chapitresLies" not in INFO, "niveau, thème et classe")
ok(ICI.parent.name == "exercices-corriges-physique-chimie" and INFO["slug"] == SLUG == "loi-d-ohm-4e" and INFO["titreCourt"] == "Loi d’Ohm", "rubrique, adresse et titre court")
ok(INFO.get("anciennesAdresses") == ["/ressources-gratuites/physique-chimie/loi-d-ohm-exercices-corriges/"], "ancienne adresse à rediriger")
ok(len(re.findall(r"^## Exercice \d+ : .* \{Collège\}$", CORPS, re.M)) == 4, "4 exercices de niveau Collège")
niveaux = re.findall(r"^\| (\d) \| [^|]+ \| ([^|]+) \|$", CORPS, re.M)
ok([k for k, _ in niveaux] == list("1234"), "tableau des exercices")
for k, niv in niveaux:
    ok(re.search(rf"^## Exercice {k} :.*\n\n\*[^*\n]*· {re.escape(niv.strip())} ·", CORPS, re.M) is not None, f"Ex{k} : niveau du tableau ≠ niveau de l'exercice")
ok([niv.strip() for _, niv in niveaux].count(EXAMEN) == 1 and niveaux[-1][1].strip() == EXAMEN, f"le dernier exercice, et lui seul, est « {EXAMEN} »")
ok("## Exercice 4 : Type brevet – " in CORPS, "titre de l’exercice type brevet")
figs = INFO["figures"]
appels = [int(k) for k in re.findall(r"\[IMAGE_(\d+)\]", CORPS)]
ok(appels == list(range(1, len(figs))), f"appels d'images {appels} pour {len(figs)} figures")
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
QUESTIONS = {1: 3, 2: 4, 3: 4, 4: 5}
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
ok(INFO["liees"] == ["physique-chimie/lois-de-l-electricite", "physique-chimie/formules-physique-chimie-brevet", "physique-chimie/unites-si-constantes-physiques",
                     "formulaires/produit-en-croix-proportionnalite", "exercices-corriges-physique-chimie/puissance-et-energie-electrique-3e",
                     "exercices-corriges-physique-chimie/circuit-electrique-5e"], "pages liées")
ok("En 3e, les [exercices corrigés sur la puissance et l’énergie électrique](/ressources-gratuites/exercices-corriges-physique-chimie/"
   "puissance-et-energie-electrique-3e/) prolongent ces lois avec $P = U \\times I$ et $E = P \\times t$." in CORPS, "lien vers la page de la puissance et de l’énergie")
ok("Pour revoir les bases de 5e, les [exercices corrigés sur le circuit électrique](/ressources-gratuites/exercices-corriges-physique-chimie/"
   "circuit-electrique-5e/) reprennent le schéma normalisé, le sens du courant et les montages en série et en dérivation." in CORPS,
   "lien vers la page du circuit électrique (5e)")
for chemin in ("physique-chimie/lois-de-l-electricite", "physique-chimie/formules-physique-chimie-brevet"):
    autre = (FRONT / "contenu" / chemin / "formulaire.md").read_text(encoding="utf-8")
    retour = json.loads(autre.split("\n---\n")[0].removeprefix("---\n"))
    ok(f"exercices-corriges-physique-chimie/{SLUG}" in retour.get("liees", []), f"lien retour absent : {chemin}")
    ok(f"/ressources-gratuites/exercices-corriges-physique-chimie/{SLUG}/" in autre.split("<!-- optitab:1 -->", 1)[1], f"lien dans le texte absent : {chemin}")
for lien in re.findall(r"\]\((/ressources-gratuites/[^)]*)\)", CORPS):
    ok(lien.endswith("/"), f"lien sans « / » final : {lien}")
    ok((FRONT / "contenu" / lien.removeprefix("/ressources-gratuites/").strip("/") / "formulaire.md").exists(), f"lien mort : {lien}")
# redirections des anciens chapitres « loi d'Ohm » (retraits.mjs)
retraits = (FRONT / "scripts" / "ressources" / "retraits.mjs").read_text(encoding="utf-8")
bloc = re.search(rf"'{SLUG}': \[(.*?)\]", retraits, re.S)
ok(bloc is not None and set(re.findall(r"'([^']+)'", bloc.group(1))) == {"4e/la-resistance-electrique-et-la-loi-d-ohm", "3e/resistance-et-loi-d-ohm"},
   "retraits.mjs : chapitres « loi d’Ohm » non redirigés vers la page")
for ch in ("4e/la-resistance-electrique-et-la-loi-d-ohm", "3e/resistance-et-loi-d-ohm"):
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
ok(len(formules) > 250, f"formules lues : {len(formules)}")
for f_ in formules:
    ok(not re.search(r"(?<![\\A-Za-z])(imes|frac|dfrac|times|div|approx|text|leqslant|geqslant|Omega)\b", f_), f"commande LaTeX sans antislash : {f_[:40]}")
# unités : jamais un résultat sans unité dans un encadré « résultat »
for k in sorted(CO):
    for r_ in boites(CO[k], "resultat"):
        for m in re.finditer(r"\$(\d[\d{},\\]*)\$(?!\s*(?:mA|A|V|Ω|W|J|Wh|s|min|h|minutes|filaments)\b)", r_):
            ok(False, f"Ex{k} : nombre sans unité dans un résultat ({m.group(1)})")
# exemples de la FAQ : chaque calcul écrit avec la bonne unité (relu aussi par la partie 1)
faq = " ".join(r_ for _, r_ in INFO["faq"])
ok(F(100) * F("0.15") == 15 and F("4.8") / F("0.060") == 80 and F(24) / 60 == F("0.4") and F("1.2") / F("0.030") == F("3.6") / F("0.090") == 40
   and 230 * 2 == 460 and 460 * F("0.5") == 230, "FAQ : calculs")
for ex_faq in ("100 × 0,15 = 15 V", "60 mA = 0,060 A, puis R = 4,8 ÷ 0,060 = 80 Ω", "I = 24 ÷ 60 = 0,4 A, soit 400 mA", "35 mA = 0,035 A",
               "2,2 kΩ = 2 200 Ω", "le quotient vaut 40 Ω les deux fois", "230 × 2,0 = 460 W", "30 minutes, soit 0,5 h, il reçoit 460 × 0,5 = 230 Wh"):
    ok(ex_faq in faq, f"FAQ : « {ex_faq} » absent")
# exemples de la FAQ : absents des exercices
for deja in ("0{,}15$ A", "4{,}8", "80$ Ω", "$24$ V", "60$ Ω", "35$ mA", "2{,}2", "1{,}2$ V", "230"):
    ok(deja not in CORPS, f"exemple de la FAQ repris dans les exercices : {deja}")
# contextes et données : pas déjà dans les pages liées
for chemin in INFO["liees"]:
    autre = (FRONT / "contenu" / chemin / "formulaire.md").read_text(encoding="utf-8")
    for propre in ("lunette", "dégivr", "Lina", "Inès", "Hugo", "1{,}5$ kΩ", "$75$ mA", "3{,}3$ V", "5{,}4$ V", "$390$ Ω", "filaments identiques"):
        ok(propre not in autre, f"contexte déjà présent dans {chemin} : {propre}")
for exemple in (r"(?<![\d}])47(?![\d{])", r"4\{,\}7", r"0\{,\}050", r"\$50\$ mA", r"\$220\$ Ω est traversé"):
    ok(re.search(exemple, CORPS) is None, f"exemple d’une page liée repris : {exemple}")

print(f"{controles} contrôles ({stats['egalites']} égalités, {stats['arrondis']} arrondis, {stats['comparaisons']} comparaisons, "
      f"{stats['unites']} avec unités des deux côtés, {stats['symboles']} unités de grandeurs nommées), {len(erreurs)} erreur(s)")
for e_ in erreurs[:40]:
    print("  ✗", e_)
sys.exit(1 if erreurs else 0)
