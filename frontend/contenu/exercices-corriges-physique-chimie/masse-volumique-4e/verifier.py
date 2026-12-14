# -*- coding: utf-8 -*-
"""Vérification de la page « Masse volumique : exercices corrigés (4e) ».

    python -X utf8 contenu/exercices-corriges-physique-chimie/masse-volumique-4e/verifier.py

1. Chaque relation entre grandeurs écrite dans la page, la FAQ, les textes des
   images et les schémas (« = », « ≈ », « < », « > », « , soit ») est
   recalculée en fractions exactes, AVEC SES UNITÉS : g, kg, t, mL, L, cm³,
   dm³, m³, mm, cm, m, km, m², km², g/mL, g/cm³, g/L, kg/L et kg/m³ sont
   ramenés au kilogramme et au mètre, et leurs dimensions comparées (une masse
   n'est jamais égale à un volume, des g/cm³ ne sont pas des kg/m³). Un côté
   sans unité est comparé au nombre écrit de l'autre côté. Une grandeur nommée
   (ρ, m, V, S, e) n'est suivie que d'unités de sa dimension.
2. Chaque réponse est recalculée à partir des seules données des énoncés
   (et des niveaux lus sur les éprouvettes dessinées) et cherchée dans le
   résultat de la question.
3. Les schémas sont mesurés dans leur code TikZ : niveaux lus au bas du
   ménisque sur les graduations dessinées, éprouvette et cylindre à la même
   échelle (section de 5 cm², volume du cylindre), cubes de 1 cm³ comptés,
   métaux placés sur l'axe, couches de 100 mL dans un verre de 6 cm, objets à
   l'échelle du verre et enfoncés selon le rapport des masses volumiques,
   barres des masses volumiques, bloc et nappe de pétrole, cuves remplies ;
   les schémas et les textes des images des énoncés ne donnent pas les
   réponses.
4. Référencement et forme de la page (4 exercices, « Synthèse » en dernier),
   valeurs identiques au tableau des masses volumiques du site, redirection
   de l'ancien chapitre, liens retour, contextes absents des pages liées.

Variables d'environnement (tests de mutation) : MV_TEXTE (autre texte), MV_FIGURES (autre dossier
de figures), MV_ARRET=1 (s'arrêter à la première faute).
"""
import json
import os
import math
import re
import sys
from fractions import Fraction as F
from pathlib import Path

ICI = Path(__file__).resolve().parent
FRONT = ICI.parents[2]
SLUG = ICI.name
TEXTE = Path(os.environ.get("MV_TEXTE", ICI / "formulaire.md")).read_text(encoding="utf-8")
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
        if os.environ.get("MV_ARRET"):          # tests de mutation : s'arrêter à la première faute
            print("ERREUR :", quoi)
            sys.exit(1)


sys.path.insert(0, str(Path(os.environ.get("MV_FIGURES", ICI / "figures"))))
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


MASSE, LONG, AIRE, VOL, DENS = (1, 0), (0, 1), (0, 2), (0, 3), (1, -3)


def dim(*parts):
    return tuple(sum(p[i] * e for p, e in parts) for i in range(2))


UNITES = {
    "g": (F(1, 1000), MASSE), "kg": (F(1), MASSE), "t": (F(1000), MASSE), "tonnes": (F(1000), MASSE),
    "mm": (F(1, 1000), LONG), "cm": (F(1, 100), LONG), "m": (F(1), LONG), "km": (F(1000), LONG),
    "cm2": (F(1, 10 ** 4), AIRE), "m2": (F(1), AIRE), "km2": (F(10 ** 6), AIRE),
    "mL": (F(1, 10 ** 6), VOL), "L": (F(1, 1000), VOL), "cm3": (F(1, 10 ** 6), VOL), "dm3": (F(1, 1000), VOL), "m3": (F(1), VOL),
    "gpmL": (F(1000), DENS), "gpcm3": (F(1000), DENS), "kgpm3": (F(1), DENS), "kgpL": (F(1000), DENS), "gpL": (F(1), DENS),
}
# unités composées ou à exposant → un seul mot (les plus longues d'abord)
MOTS_UNITES = (("g/cm³", "gpcm3"), ("kg/m³", "kgpm3"), ("g/mL", "gpmL"), ("kg/L", "kgpL"), ("g/L", "gpL"),
               ("cm³", "cm3"), ("dm³", "dm3"), ("m³", "m3"), ("km²", "km2"), ("cm²", "cm2"), ("m²", "m2"))


def norm(s):
    """Texte (LaTeX ou Unicode) → suite de nombres, unités, opérations et relations."""
    s = s.replace("$", " ")
    s = re.sub(r"\\(?:begin|end)\{aligned\}", " ", s).replace("&", " ").replace("\\\\", " ")
    s = dfrac(s)
    s = re.sub(r"\\rho_\{\\text\{([^{}]*)\}\}", r"ρ_\1", s)
    s = s.replace("\\rho", "ρ")
    s = re.sub(r"\\text\{\s*([^{}]*?)\s*\}\s*\^\{?([23])\}?", lambda m: " " + m.group(1) + {"2": "²", "3": "³"}[m.group(2)] + " ", s)
    s = re.sub(r"\\text\{\s*([^{}]*?)\s*\}", r" \1 ", s)
    s = re.sub(r"([VSme])_\{?(\d)\}?", r"\1_\2", s)
    s = s.replace("{,}", ",")
    for _ in range(3):
        s = re.sub(r"(\d)\\,(\d{3})(?!\d)", r"\1\2", s)
        s = re.sub(r"(\d)[\u00a0\u202f\u2009 ](\d{3})(?!\d|,\d)", r"\1\2", s)
    s = re.sub(r"(\d),(\d)", r"\1.\2", s)
    for a, b in (("\\times", "*"), ("\\div", "/"), ("\\approx", "≈"), ("\\leqslant", "≤"), ("\\geqslant", "≥"),
                 ("\\leq", "≤"), ("\\geq", "≥"), ("\\neq", "≠"), ("\\left", " "), ("\\right", " "),
                 ("×", "*"), ("÷", "/"), ("−", "-"), ("⩽", "≤"), ("⩾", "≥")):
        s = s.replace(a, b)
    for a, b in MOTS_UNITES:
        s = s.replace(a, f" {b} ")
    s = re.sub(r"\\[,;:! ]", " ", s)
    s = s.replace("{", " ").replace("}", " ")
    s = re.sub(r",\s*soit\s+environ\b", " ≈ ", s)
    s = re.sub(r",\s*soit\b", " = ", s)
    return s


TOK = re.compile(r"(\d+(?:\.\d+)?)|([A-Za-zÀ-ÖØ-öø-ÿρ][A-Za-z0-9À-ÖØ-öø-ÿρ_’']*)|(≈|≤|≥|≠|=|<|>)|([-+*/()])|(\S)")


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


def evaluer(toks, valeurs=None):
    """Analyse descendante : expr := terme (± terme)* ; terme := facteur (× ou ÷ facteur)* ;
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
            g = Grandeur(F(t[1]), F(t[1]), None)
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
            d = None if g.d is None and h.d is None else dim((g.d or (0, 0), 1), (h.d or (0, 0), 1 if op == "*" else -1))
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
        if any(t[0] == "num" or t[1] in valeurs for t in run):
            try:
                return run, evaluer(run, valeurs)
            except (ValueError, ZeroDivisionError):
                pass
        run = run[1:] if sens < 0 else run[:-1]
    return [], None


def decimales(run):
    nums = [t[1] for t in run if t[0] == "num"]
    der = nums[-1]
    return len(der.split(".")[1]) if "." in der else 0


def dim_symbole(nom):
    """Dimension d'une grandeur nommée en tête d'une chaîne « ρ = … = 1,32 g/mL »."""
    if nom == "ρ" or nom.startswith("ρ_"):
        return DENS
    return {"m": MASSE, "V": VOL, "V_1": VOL, "V_2": VOL, "S": AIRE, "e": LONG}.get(nom)


SYMBOLIQUE = re.compile(r"^(?:[A-Z](?:_\w*)?|ρ(?:_\w*)?|[me])$")


def relations(brut, ou, valeurs=None):
    toks = jetons(brut)
    chaine = None
    for i, (genre, rel) in enumerate(toks):
        if genre == "autre":
            suiv = toks[i + 1] if i + 1 < len(toks) else ("", "")
            prec = toks[i - 1] if i else ("", "")
            if dim_symbole(rel) and suiv[0] == "rel" and prec[0] != "op":
                chaine = (rel, dim_symbole(rel))
            elif not SYMBOLIQUE.match(rel):
                chaine = None
            continue
        if genre != "rel":
            continue
        rg, g = cote(toks, i, -1, valeurs)
        rd, d = cote(toks, i, +1, valeurs)
        if g is None and d is None:
            continue
        if chaine:
            for c_ in (g, d):
                if c_ is not None and c_.d is not None:
                    stats["symboles"] += 1
                    ok(c_.d == chaine[1], f"{ou} : unité qui ne convient pas à {chaine[0]} ({' '.join(t[1] for t in (rg if c_ is g else rd))})")
        if g is None or d is None:
            continue
        nomme_g, nomme_d = (any(t[0] == "autre" for t in r_) for r_ in (rg, rd))
        if (nomme_g and d.d is None) or (nomme_d and g.d is None):
            continue                     # grandeur nommée face à un nombre sans unité : l'unité du calcul n'est pas écrite
        stats["nommees"] += nomme_g or nomme_d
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
ok(stats["egalites"] >= 100 and stats["arrondis"] >= 3 and stats["comparaisons"] >= 15 and stats["unites"] >= 25 and stats["symboles"] >= 40,
   f"relations lues : {stats}")


# ---------------------------------------------------------------- 2. Réponses recalculées depuis les énoncés
def nombre(s):
    return F(s.replace("{,}", ".").replace("\\,", ""))


def fr(x, d):
    """Nombre à la française en LaTeX avec d décimales : 1{,}32."""
    return f"{float(x):.{d}f}".replace(".", "{,}")


def court(x):
    """Décimal à la française sans zéro inutile : 1{,}2 ; 0{,}25 ; 7{,}85."""
    s = f"{float(x):.2f}".rstrip("0").rstrip(".")
    return s.replace(".", "{,}")


def mille(n):
    """Entier à la française en LaTeX : 1\\,545 ; 20\\,000\\,000."""
    s = str(int(n))
    g = []
    while len(s) > 3:
        g.insert(0, s[-3:])
        s = s[:-3]
    return "\\,".join([s] + g)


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
    return [nombre(x) for x in m.groups()] if m else [F(-1)] * re.compile(motif).groups


NB = r"([\d{},\\]+)"
# Exercice 1 : sirop d'érable, lait, miel
V1, M1 = lire(1, rf"y verse \${NB}\$ mL de sirop d’érable : la balance indique \${NB}\$ g", "sirop")
V2_L, R2 = lire(1, rf"Une brique contient \${NB}\$ L de lait, de masse volumique \${NB}\$ g/mL", "lait")
M3, R3, POT = lire(1, rf"Un pot contient \${NB}\$ g de miel, de masse volumique \${NB}\$ g/mL\..*pot vide de \${NB}\$ mL", "miel")
ok((V1, M1, R2, V2_L, R3, M3, POT) == (FIG.EX1_V1, FIG.EX1_M1, FIG.EX1_RHO2, FIG.EX1_V2_L, FIG.EX1_RHO3, FIG.EX1_M3, FIG.EX1_POT), "Ex1 : données de la page ≠ figures")
rho1 = M1 / V1
ok(f"vaut ${fr(rho1, 2)}$ g/mL : chaque millilitre de sirop a une masse de ${fr(rho1, 2)}$ g" in resultat(1, 1) and rho1 * 100 == int(rho1 * 100), f"Ex1 Q1 : ρ = {rho1}")
ok(rho1 > 1 and "un peu plus que l’eau" in question(1, 1), "Ex1 Q1 : comparaison avec l’eau")
v2 = V2_L * 1000
m2 = R2 * v2
ok(f"contient ${mille(m2)}$ g de lait, soit ${fr(m2 / 1000, 3)}$ kg" in resultat(1, 2) and m2 == int(m2), f"Ex1 Q2 : m = {m2}")
ok(f"$m = {fr(R2, 2)} \\times {mille(v2)} = {mille(m2)}$ g" in question(1, 2), "Ex1 Q2 : erreur fréquente")
v3 = M3 / R3
ok(v3 == int(v3) and f"Les ${mille(M3)}$ g de miel occupent ${mille(v3)}$ mL" in resultat(1, 3), f"Ex1 Q3 : V = {v3}")
ok((v3 > POT) == ("ne peut pas tout verser" in resultat(1, 3)) and f"il resterait ${mille(v3 - POT)}$ mL" in resultat(1, 3), "Ex1 Q3 : conclusion")
ok(R3 > 1 and "**moins** de $700$ mL" in question(1, 3), "Ex1 Q3 : le miel plus dense que l’eau")

# Exercice 2 : identifier le métal (niveaux lus sur les éprouvettes dessinées, partie 3)
(M_cyl,) = lire(2, rf"La balance indique \${NB}\$ g\.", "masse du cylindre")
metaux = [(n_, nombre(v_)) for n_, v_ in re.findall(r"^\| ([a-zé]+) \| \$([\d\\,]+)\$ \|$", EN[2], re.M)]
ok(M_cyl == FIG.EX2_M and metaux == [(n_, F(v_)) for n_, v_ in FIG.EX2_METAUX], "Ex2 : données ≠ figures")


def bas_menisque(c_):
    """Bas de chaque ménisque dessiné (point le plus bas de la courbe de Bézier) et ses bords en x."""
    res = []
    for m in re.finditer(r"\\draw\[otNavy!60, line width=0\.7pt\] \(([-\d.]+),([-\d.]+)\) \.\. controls \(([-\d.]+),([-\d.]+)\) and \(([-\d.]+),([-\d.]+)\) \.\. \(([-\d.]+),([-\d.]+)\);", c_):
        xg, y0, _, y1, _, y2, xd, y3 = (F(v) for v in m.groups())
        ok(y0 == y3 and y1 == y2 and y1 < y0, "ménisque : surface creuse et symétrique")
        res.append(((y0 + 3 * y1 + 3 * y2 + y3) / 8, xg, xd))
    return res


def graduations(c_, police="8.5"):
    """Étiquettes des graduations (nombres gris à droite d'un point) regroupées par colonne : x → {valeur: y}."""
    col = {}
    for x, y, v in re.findall(rf"\\node\[anchor=east, text=otMuted, font=\\otRegular\\fontsize\{{{police}\}}\{{10\}}\\selectfont, inner sep=1\.3pt\] at \(([-\d.]+),([-\d.]+)\) \{{\$(\d+)\$\}};", c_):
        col.setdefault(F(x), {})[int(v)] = F(y)
    return col


def lectures(c_):
    """Niveau de chaque liquide gradué, lu au bas du ménisque avec la droite des graduations de sa colonne."""
    col = graduations(c_)
    res = []
    for y, xg, xd in bas_menisque(c_):
        xs = [x for x in col if x < xg]
        if not xs:
            continue
        gr = col[max(xs)]
        v_ = sorted(gr)
        a = (gr[v_[-1]] - gr[v_[0]]) / (v_[-1] - v_[0])
        b = gr[v_[0]] - a * v_[0]
        ok(len(v_) >= 3 and all(abs(gr[w] - (a * w + b)) <= F(1, 500) for w in v_), "graduations irrégulières")
        res.append((y - b) / a)
    return res


def vaut(x, attendu, tol=F(1, 20)):
    return abs(F(x) - F(attendu)) <= tol


niv5 = lectures(code["cylindre-de-metal-pese-puis-plonge-dans-une-eprouvette"])
niv6 = lectures(code["volume-du-cylindre-20-ml-par-deplacement-d-eau"])
ok(len(niv5) == 2 and len(niv6) == 2, f"Ex2 : niveaux lus {niv5} {niv6}")
lu_avant, lu_apres = (round(float(v)) for v in niv5) if len(niv5) == 2 else (0, 0)
ok(all(vaut(a, b) for a, b in zip(niv5 + niv6, (lu_avant, lu_apres) * 2)), f"Ex2 : niveaux dessinés {[float(v) for v in niv5 + niv6]}")
ok((lu_avant, lu_apres) == (FIG.EX2_V_AVANT, FIG.EX2_V_APRES), "Ex2 : niveaux dessinés ≠ données")
V_cyl = F(lu_apres - lu_avant)
ok(f"Avant : $V_1 = {fr(lu_avant, 1)}$ mL. Après avoir plongé le cylindre : $V_2 = {fr(lu_apres, 1)}$ mL." in question(2, 1), "Ex2 Q1 : lectures")
ok(f"Le volume du cylindre vaut ${fr(V_cyl, 1)}$ cm³." in resultat(2, 1), f"Ex2 Q1 : V = {V_cyl}")
rho_m = M_cyl / V_cyl
ok(rho_m * 10 == int(rho_m * 10) and f"vaut ${fr(rho_m, 1)}$ g/cm³ : chaque centimètre cube de ce métal a une masse de ${fr(rho_m, 1)}$ g" in resultat(2, 2), f"Ex2 Q2 : ρ = {rho_m}")
rho_si = rho_m * 1000
ok(f"$\\rho = {fr(rho_m, 1)}$ g/cm³ $= {mille(rho_si)}$ kg/m³" in resultat(2, 3), f"Ex2 Q3 : {rho_si} kg/m³")
proche_ = min(metaux, key=lambda m_: abs(m_[1] - rho_si))
ecarts = sorted(abs(v_ - rho_si) for _, v_ in metaux)
ok(ecarts[0] * 10 < ecarts[1], "Ex2 Q4 : le métal le plus proche doit l’être nettement")
ok(f"le cylindre est en {proche_[0]}" in resultat(2, 4) and f"celle du {proche_[0]}, ${mille(proche_[1])}$ kg/m³" in resultat(2, 4), f"Ex2 Q4 : {proche_[0]}")
ok(abs(proche_[1] - rho_si) / proche_[1] < F(1, 100) and "inférieur à $1$ %" in question(2, 4), "Ex2 Q4 : écart de moins de 1 %")
for n_, v_ in metaux:
    if n_ in ("cuivre", "fer", "argent"):
        d_ = abs(v_ - rho_si)
        ok(f"Avec {'le' if n_ != 'argent' else 'l’'}{' ' if n_ != 'argent' else ''}{n_} : ${mille(max(v_, rho_si))} - {mille(min(v_, rho_si))} = {mille(d_)}$ kg/m³" in question(2, 4), f"Ex2 Q4 : écart avec {n_}")
ok(all(abs(v_ - rho_si) > 1600 for n_, v_ in metaux if n_ not in ("cuivre", "fer", "argent")), "Ex2 Q4 : les trois autres métaux plus loin")

# Exercice 3 : flotter ou couler
(V_liq,) = lire(3, rf"verse dans un grand verre droit \${NB}\$ mL de chacun des trois liquides", "volume des liquides")
objets = [(n_, nombre(m_), nombre(v_)) for n_, m_, v_ in re.findall(r"^\| ([a-zéè ]+) \| \$([\d{},]+)\$ g \| \$(\d+)\$ cm³ \|$", EN[3], re.M)]
ok(V_liq == FIG.EX3_V_LIQUIDE and objets == [(n_, F(m_), F(v_)) for n_, m_, v_ in FIG.EX3_OBJETS], "Ex3 : données ≠ figures")
# masses volumiques des liquides : écrites sur le schéma de l'énoncé (et dans son texte d'image)
en3 = code["trois-liquides-et-quatre-objets"]
liq = {}
for nom_ in ("sirop de grenadine", "eau", "huile"):
    m = re.search(rf"\{{{nom_}\}};\n\\node\[[^\]]*\] at \([^)]*\) \{{\$([\d{{}},]+)\$ g/mL\}};", en3)
    ok(m is not None, f"Ex3 : masse volumique de {nom_} absente du schéma")
    liq[nom_] = nombre(m.group(1)) if m else F(-1)
ok([(n_, r_) for n_, r_, _ in FIG.EX3_LIQUIDES] == [(n_, liq[n_]) for n_ in ("sirop de grenadine", "eau", "huile")], "Ex3 : liquides ≠ figures")
alt10 = next(f["alt"] for f in INFO["figures"] if f["nom"] == "trois-liquides-et-quatre-objets")
ok(all(f"{n_} à {fr(r_, 2).replace('{,}', ',')} g/mL" in alt10 for n_, r_ in liq.items()), "Ex3 : masses volumiques des liquides dans le texte de l’image")
ordre = sorted(liq, key=lambda n_: -liq[n_])
ok(ordre == ["sirop de grenadine", "eau", "huile"] and "Du bas vers le haut : le sirop de grenadine, l’eau, puis l’huile." in resultat(3, 1), "Ex3 Q1 : ordre des liquides")
ok(f"${' > '.join(fr(liq[n_], 2) for n_ in ordre)}$ (en g/mL)" in question(3, 1), "Ex3 Q1 : comparaison")
ok(f"$0{{,}}92 \\times 100 = 92$ g, moins que les $100$ g de $100$ mL d’eau" in question(3, 1) and liq["huile"] * V_liq == 92 and liq["eau"] * V_liq == 100, "Ex3 Q1 : erreur fréquente")
rho3 = {n_: m_ / v_ for n_, m_, v_ in objets}
noms3 = {"bouchon de liège": "le bouchon", "perle bleue": "la perle bleue", "perle rouge": "la perle rouge", "écrou en acier": "l’écrou"}
attendu_q2 = "Le bouchon a une masse volumique de $" + court(rho3["bouchon de liège"]) + "$ g/cm³, la perle bleue $" + court(rho3["perle bleue"]) + \
    "$ g/cm³, la perle rouge $" + court(rho3["perle rouge"]) + "$ g/cm³ et l’écrou $" + court(rho3["écrou en acier"]) + "$ g/cm³."
ok(attendu_q2 in resultat(3, 2), f"Ex3 Q2 : {attendu_q2}")
for n_, m_, v_ in objets:
    cle = {"bouchon de liège": "bouchon", "perle bleue": "bleue", "perle rouge": "rouge", "écrou en acier": "écrou"}[n_]
    ok(f"\\rho_{{\\text{{{cle}}}}} = \\dfrac{{{court(m_) if m_ != int(m_) else int(m_)}}}{{{int(v_)}}} = {court(m_ / v_)}\\ \\text{{g/cm}}^3" in question(3, 2), f"Ex3 Q2 : calcul pour {n_}")


def place(n_):
    r_ = rho3[n_]
    h_, e_, s_ = liq["huile"], liq["eau"], liq["sirop de grenadine"]
    if r_ < h_:
        return "flotte sur l’huile"
    if r_ < e_:
        return "reste entre l’huile et l’eau"
    if r_ < s_:
        return "entre l’eau et le sirop"
    return "tombe au fond du verre"


ok(f"Le bouchon {place('bouchon de liège')}, la perle bleue {place('perle bleue')}, la perle rouge {place('perle rouge')}, et l’écrou {place('écrou en acier')}." in resultat(3, 3),
   "Ex3 Q3 : places des objets")
ok(all(FIG.position(n_)[0] == {"flotte sur l’huile": "surface", "reste entre l’huile et l’eau": "entre", "entre l’eau et le sirop": "entre", "tombe au fond du verre": "fond"}[place(n_)] for n_ in rho3),
   "Ex3 : position() des figures ≠ page")
ok(f"$0{{,}}92 < {court(rho3['perle bleue'])} < 1{{,}}00$" in question(3, 3) and f"$1{{,}}00 < {court(rho3['perle rouge'])} < 1{{,}}30$" in question(3, 3)
   and f"${court(rho3['bouchon de liège'])} < 0{{,}}92$" in question(3, 3) and f"${court(rho3['écrou en acier'])} > 1{{,}}30$" in question(3, 3), "Ex3 Q3 : comparaisons")
ok(liq["eau"] < rho3["perle rouge"] < liq["sirop de grenadine"] and f"${court(rho3['perle rouge'])} < 1{{,}}30$ : elle s’arrête sur la couche de sirop" in question(3, 3), "Ex3 Q3 : erreur fréquente")
ok(F(38, 10) / 4 == rho3["perle bleue"] and "$3{,}8 \\div 4$ et trouver $9{,}5$ g/cm³" in question(3, 2), "Ex3 Q2 : erreur fréquente")

# Exercice 4 : la marée noire
(m_t,) = lire(4, rf"\${NB}\$ tonnes de pétrole brut", "masse répandue")
(rho_p,) = lire(4, rf"masse volumique du pétrole brut : \${NB}\$ kg/m³", "pétrole")
(rho_mer_kgL,) = lire(4, rf"masse volumique de l’eau de mer : \${NB}\$ kg/L", "eau de mer")
(e_mm,) = lire(4, rf"épaisseur moyenne de la nappe : \${NB}\$ mm", "épaisseur")
(cuve,) = lire(4, rf"navire récupérateur : \${NB}\$ m³", "cuve")
ok((m_t, rho_p, rho_mer_kgL, e_mm, cuve) == (FIG.EX4_M_T, FIG.EX4_RHO_P, FIG.EX4_RHO_MER, FIG.EX4_E_MM, FIG.EX4_CUVE), "Ex4 : données ≠ figures")
rho_mer = rho_mer_kgL * 1000
ok(rho_p < rho_mer and f"${mille(rho_p)}$ kg/m³ contre ${mille(rho_mer)}$ kg/m³ : il flotte" in resultat(4, 1), "Ex4 Q1 : le pétrole flotte")
V4 = m_t * 1000 / rho_p
ok(V4 == int(V4) and f"vaut ${mille(V4)}$ m³" in resultat(4, 2), f"Ex4 Q2 : V = {V4}")
L_, l_, p_ = FIG.EX4_BLOC
ok(L_ * l_ * p_ == V4 and f"bloc de ${L_}$ m de long, ${l_}$ m de haut et ${p_}$ m de profondeur" in resultat(4, 2), "Ex4 Q2 : bloc de même volume")
S4 = V4 / (e_mm / 1000)
ok(f"couvre ${mille(S4)}$ m², soit ${mille(S4 / 10 ** 6)}$ km²" in resultat(4, 3), f"Ex4 Q3 : S = {S4}")
a_, b_ = FIG.EX4_NAPPE
ok(a_ * b_ == S4 / 10 ** 6 and f"rectangle de ${a_}$ km sur ${b_}$ km" in resultat(4, 3), "Ex4 Q3 : rectangle de même aire")
n4 = -(-V4 // cuve)
reste = V4 - (n4 - 1) * cuve
ok(f"au minimum ${int(n4)}$ cuves" in resultat(4, 4) and f"la septième avec ${int(reste)}$ m³" in resultat(4, 4) and n4 == 7 and 0 < reste < cuve, f"Ex4 Q4 : {n4} cuves")
ok(f"$\\dfrac{{1\\,700}}{{850}} = 2$, soit $2$ m³" in question(4, 2) and m_t / rho_p == 2, "Ex4 Q2 : erreur fréquente")
ok(f"$\\dfrac{{2\\,000}}{{0{{,}}1}} = 20\\,000$, soit $20\\,000$ m²" in question(4, 3) and V4 / e_mm == 20000, "Ex4 Q3 : erreur fréquente")
ok(f"$850 > 1{{,}}025$" in question(4, 1) and rho_p > rho_mer_kgL, "Ex4 Q1 : erreur fréquente")


# ---------------------------------------------------------------- 3. Schémas
def nb(x):
    return F(str(x))


def proche(a, b, tol=F(1, 500)):
    return abs(F(a) - F(b)) <= tol


# Exercice 1 : niveaux des verres doseurs (bas du ménisque) et trait du pot
for nom, attendu in (("sirop-lait-et-miel-masse-et-volume", [V1]), ("masse-volumique-du-sirop-d-erable-1-32-g-par-ml", [V1]), ("volume-de-700-g-de-miel-500-ml", [v3])):
    lu = lectures(code[nom])
    ok(len(lu) == len(attendu) and all(vaut(a, b, F(1)) for a, b in zip(lu, attendu)), f"{nom} : niveau lu {[float(v) for v in lu]} ≠ {[int(v) for v in attendu]} mL")
for nom, aff in (("sirop-lait-et-miel-masse-et-volume", M1), ("masse-volumique-du-sirop-d-erable-1-32-g-par-ml", M1), ("volume-de-700-g-de-miel-500-ml", M3),
                 ("cylindre-de-metal-pese-puis-plonge-dans-une-eprouvette", M_cyl)):
    ok(re.search(rf"at \([-\d.]+,-0\.565\) \{{\${int(aff)}\$ g\}};", code[nom]) is not None, f"{nom} : la balance doit afficher {aff} g")
miel = code["volume-de-700-g-de-miel-500-ml"]
col = graduations(miel)
gr = next(iter(col.values()))
k_m = gr[100] / 100
m_pot = re.search(r"\\draw\[otOrange, line width=1pt, dash pattern=on 3pt off 2pt\] \([-\d.]+,([-\d.]+)\) -- ", miel)
ok(m_pot is not None and proche(F(m_pot.group(1)) / k_m, POT, F(1, 2)), "verre doseur du miel : trait du pot ≠ 450 mL")
ok(sorted(gr) == [100, 200, 300, 400, 500, 600] and v3 <= 600, "verre doseur du miel : graduations jusqu’à 600 mL")
ok(sorted(next(iter(graduations(code["masse-volumique-du-sirop-d-erable-1-32-g-par-ml"]).values()))) == [100, 200, 300] and V1 <= 300, "verre doseur du sirop")
lait = code["masse-de-1-5-l-de-lait-1-545-g"]
ok(all(f"{{${x}$}}" in lait for x in ("1", fr(R2, 2), mille(v2), mille(m2))) and lait.count(f"{{$\\times {mille(v2)}$}}") == 2, "tableau du lait : 1 → 1,03 et 1 500 → 1 545, × 1 500 sur les deux lignes")
ok(f"{{$1{{,}}5$ L}}" in code["sirop-lait-et-miel-masse-et-volume"] and f"{{${fr(R2, 2)}$ g/mL}}" in code["sirop-lait-et-miel-masse-et-volume"]
   and f"{{${fr(R3, 1)}$ g/mL}}" in code["sirop-lait-et-miel-masse-et-volume"] and f"{{${int(M3)}$ g}}" in code["sirop-lait-et-miel-masse-et-volume"], "énoncé 1 : données écrites sur le schéma")

# Exercice 2 : éprouvette et cylindre à la même échelle
en2 = code["cylindre-de-metal-pese-puis-plonge-dans-une-eprouvette"]
E2 = F(FIG.EX2_ECHELLE)
col2 = graduations(en2)
ok(len(col2) == 2 and all(sorted(g_) == list(range(10, 101, 10)) for g_ in col2.values()), "éprouvettes : graduations de 10 à 100 mL")
k2 = {g_[100] / 100 for g_ in col2.values()}
ok(len(k2) == 1, "éprouvettes : même échelle")
k2 = k2.pop() if len(k2) == 1 else F(1)
parois = sorted({F(x) for x in re.findall(r"\\draw\[otInk, line width=0\.9pt, line join=round\] \(([-\d.]+),0\) -- \(\1,[\d.]+\);", en2)})
ok(len(parois) == 2, f"éprouvettes : parois droites {parois}")
gauches = [F(x) for x in re.findall(r"-- \(([-\d.]+),[\d.]+\) -- \(\1,0\);", en2)]
ok(len(gauches) == 2, "éprouvettes : parois gauches")
if len(parois) == 2 and len(gauches) == 2:
    demi_d = [(d_ - g_) / 2 for g_, d_ in zip(sorted(gauches), parois)]
    for dd in demi_d:
        section = F(math.pi) * (dd / E2) ** 2
        ok(proche(section * (k2 / E2), 1, F(1, 100)), f"éprouvette : section {float(section):.2f} cm² × {float(k2 / E2)} cm par mL ≠ 1 cm³ par mL")
cyls = [tuple(F(v) for v in m.groups()) for m in re.finditer(r"\\draw\[cCuivre!70!black, line width=0\.8pt, fill=cCuivre!55\] \(([-\d.]+),0\) rectangle \(([-\d.]+),([\d.]+)\);", en2)]
ok(len(cyls) == 2 and cyls[0][1] - cyls[0][0] == cyls[1][1] - cyls[1][0] and cyls[0][2] == cyls[1][2], "cylindre : même taille sur la balance et dans l’éprouvette")
if cyls:
    r_c, h_c = (cyls[0][1] - cyls[0][0]) / 2 / E2, cyls[0][2] / E2
    ok(proche(F(math.pi) * r_c ** 2 * h_c, V_cyl, F(1, 50)), f"cylindre dessiné : π r² h = {float(F(math.pi) * r_c ** 2 * h_c):.3f} cm³ ≠ {V_cyl}")
    ok(cyls[-1][2] < lu_avant * k2, "cylindre : entièrement immergé, même avant la montée de l’eau")
    if len(parois) == 2 and len(gauches) == 2:
        ok(all(r_c * E2 < dd for dd in demi_d), "cylindre : plus étroit que l’éprouvette")
zoom = code["volume-du-cylindre-20-ml-par-deplacement-d-eau"]
ok(all(f"{{${fr(v_, 1)}$ mL}}" in zoom for v_ in (lu_avant, lu_apres)), "zoom : lectures écrites")
ok(len(re.findall(r"\\draw\[otInk, line width=0\.45pt\] ", zoom)) + len(re.findall(r"\\draw\[otInk, line width=0\.7pt\] \([-\d.]+,[\d.]+\) -- ", zoom)) == 2 * 31, "zoom : une graduation par millilitre")
cubes = re.findall(r"\\draw\[cCuivre!70!black, line width=0\.7pt, fill=(cCuivre!55|fCuivre)\] \(([\d.]+),([\d.]+)\) rectangle \(([\d.]+),([\d.]+)\);", code["masse-volumique-du-metal-8-9-g-par-cm3"])
ok(len(cubes) == V_cyl and sum(1 for c_ in cubes if c_[0] == "cCuivre!55") == 1 and len({(F(c_[3]) - F(c_[1]), F(c_[4]) - F(c_[2])) for c_ in cubes}) == 1, f"{len(cubes)} cubes de 1 cm³ (un seul mis en valeur)")
ok(f"{{${int(V_cyl)}$ cubes de $1$ cm³}}" in code["masse-volumique-du-metal-8-9-g-par-cm3"] and f"{{en tout : ${int(M_cyl)}$ g}}" in code["masse-volumique-du-metal-8-9-g-par-cm3"], "cubes : textes")
conv = code["conversion-8-9-g-par-cm3-en-8-900-kg-par-m3"]
ok("{$1$ m $= 100$ cm}" in conv and "100 ** 3" not in conv and 100 ** 3 == 10 ** 6, "conversion : 1 m = 100 cm")
axe = code["identification-du-metal-le-cuivre"]
gx = {int(v.replace("\\,", "")): F(x) for x, v in re.findall(r"at \(([\d.]+),-0\.160\) \{\$([\d\\,]+)\$\};", axe)}
kx = {x / v for v, x in gx.items() if v}
ok(len(kx) == 1 and sorted(gx) == list(range(0, 12001, 2000)), "axe des métaux : graduations")
kx = kx.pop() if len(kx) == 1 else F(1)
dots = [F(x) for x in re.findall(r"\\fill\[(?:otNavy|otGreenDark)\] \(([\d.]+),0\) circle \(0\.075\);", axe)]
ok(len(dots) == len(metaux) and all(proche(x, v_ * kx) for x, (_, v_) in zip(dots, metaux)), "axe des métaux : positions")
fl = re.search(r"\\draw\[otOrange, line width=1\.1pt, -\{Stealth\[length=2\.2mm\]\}\] \(([\d.]+),-1\.000\) -- \(\1,-0\.120\);", axe)
ok(fl is not None and proche(F(fl.group(1)), rho_si * kx), "axe des métaux : flèche de la mesure")
ok(re.search(rf"\\fill\[otGreenDark\] \({float(dict(metaux)[proche_[0]] * kx):.3f},0\)", axe) is not None, "axe des métaux : le cuivre en vert")

# Exercice 3 : verre, couches et objets à la même échelle
E3 = F(FIG.EX3_ECHELLE)
for nom in ("colonne-de-liquides-sirop-eau-huile", "position-des-objets-dans-la-colonne-de-liquides"):
    c_ = code[nom]
    couches = re.findall(r"\\fill\[(fSirop|fEau|fHuile)\] \(([\d.]+),([\d.]+)\) rectangle \(([\d.]+),([\d.]+)\);", c_)
    ok([c[0] for c in couches] == ["fSirop", "fEau", "fHuile"], f"{nom} : couches du bas vers le haut")
    hs = {F(c[4]) - F(c[2]) for c in couches}
    larg = {F(c[3]) - F(c[1]) for c in couches}
    ok(len(couches) == 3 and max(hs) - min(hs) <= F(1, 500) and len(larg) == 1, f"{nom} : couches de même hauteur et de même largeur")
    if couches and len(larg) == 1:
        h3, w3 = sum(hs) / len(hs), larg.pop()
        ok(proche(F(math.pi) * (w3 / 2 / E3) ** 2 * (h3 / E3), V_liq, F(1, 4)), f"{nom} : une couche dessinée ne contient pas {V_liq} mL")
        ok(proche(w3 / E3, FIG.EX3_VERRE_D), f"{nom} : verre de {FIG.EX3_VERRE_D} cm")
pos = code["position-des-objets-dans-la-colonne-de-liquides"]
h3 = nb(f"{FIG.EX3_COUCHE:.3f}")
cercles = {coul: (F(x), F(y), F(r)) for coul, x, y, r in re.findall(r"\\draw\[otInk, line width=0\.7pt, fill=(otNavy!55|otRed!65)\] \(([\d.]+),([\d.]+)\) circle \(([\d.]+)\);", pos)}
for nom_, coul, (bas_, haut_) in (("perle bleue", "otNavy!55", ("eau", "huile")), ("perle rouge", "otRed!65", ("sirop de grenadine", "eau"))):
    ok(coul in cercles, f"{nom_} : non dessinée")
    if coul not in cercles:
        continue
    x, y, r = cercles[coul]
    ok(proche(F(4, 3) * F(math.pi) * (r / E3) ** 3, dict((n_, v_) for n_, _, v_ in objets)[nom_], F(1, 20)), f"{nom_} : taille dessinée ≠ {nom_} de son volume")
    interface = {"perle bleue": 2 * h3, "perle rouge": h3}[nom_]
    u = (interface - (y - r)) / r
    frac = u * u * (3 - u) / 4
    attendu_f = (rho3[nom_] - liq[haut_]) / (liq[bas_] - liq[haut_])
    ok(abs(frac - attendu_f) <= F(1, 100), f"{nom_} : {float(frac):.3f} du volume sous l’interface ≠ {float(attendu_f):.3f}")
bou = re.search(r"\\draw\[otInk, line width=0\.7pt, fill=cLiege!70\] \(([\d.]+),([\d.]+)\) rectangle \(([\d.]+),([\d.]+)\);", pos)
ok(bou is not None, "bouchon non dessiné")
if bou:
    x1, y1, x2, y2 = (F(v) for v in bou.groups())
    ok(proche(F(math.pi) * ((x2 - x1) / 2 / E3) ** 2 * ((y2 - y1) / E3), dict((n_, v_) for n_, _, v_ in objets)["bouchon de liège"], F(1, 20)), "bouchon : taille ≠ 6 cm³")
    ok(proche((3 * h3 - y1) / (y2 - y1), rho3["bouchon de liège"] / liq["huile"], F(1, 100)), "bouchon : enfoncement ≠ ρ(bouchon) ÷ ρ(huile)")
ecr = re.search(r"\\draw\[otInk, line width=0\.7pt, fill=cAcier!80\] \(([\d.]+),([\d.]+)\) rectangle \(([\d.]+),([\d.]+)\);", pos)
ok(ecr is not None and F(ecr.group(2)) == 0, "écrou : posé au fond")
if ecr:
    lg, ht = (F(ecr.group(3)) - F(ecr.group(1))) / E3, (F(ecr.group(4)) - F(ecr.group(2))) / E3
    s_ = lg * F(math.sqrt(3)) / 2
    ok(proche((F(math.sqrt(3)) / 2 * s_ ** 2 - F(math.pi) * F(FIG.EX3_ECROU_TROU) ** 2 / 4) * ht, 2, F(1, 20)), "écrou : volume dessiné ≠ 2 cm³")
murs = re.search(r"\\draw\[otInk, line width=0\.9pt, line join=round\] \(([\d.]+),([\d.]+)\) -- \(\1,0\) -- \(([\d.]+),0\) -- \(\3,\2\);", pos)
ok(murs is not None, "verre : parois")
if murs:
    xg_, xd_ = F(murs.group(1)), F(murs.group(3))
    for x1_, x2_ in re.findall(r"fill=(?:cLiege!70|cAcier!80)\] \(([\d.]+),[\d.]+\) rectangle \(([\d.]+),[\d.]+\);", pos):
        ok(xg_ < F(x1_) < F(x2_) < xd_, "objet hors du verre")
    for x_, r_ in re.findall(r"fill=(?:otNavy!55|otRed!65)\] \(([\d.]+),[\d.]+\) circle \(([\d.]+)\);", pos):
        ok(xg_ < F(x_) - F(r_) and F(x_) + F(r_) < xd_, "perle hors du verre")
# barres des masses volumiques
bar = code["masses-volumiques-des-objets-et-des-liquides"]
k3 = F(FIG.EX3_AXE_CM)
fins = [F(x) for x in re.findall(r"\\fill\[otNavy!12\] \(0,[-\d.]+\) rectangle \(([\d.]+),[-\d.]+\);", bar)]
ok(len(fins) == 4 and all(proche(f_, rho3[n_] * k3) for f_, (n_, _, _) in zip(fins[:3], objets[:3])), "barres : longueurs ≠ masses volumiques")
ok(len(re.findall(r"\\fill\[otNavy!12\] \(", bar)) == 5 and len(re.findall(r"\\draw\[otInk, line width=0\.6pt\] \([\d.]+,", bar)) == 2, "barre de l’écrou coupée (deux traits obliques)")
lignes = [F(x) for x in re.findall(r"\\draw\[otInk!70, line width=0\.8pt, dash pattern=on 3pt off 2pt\] \(([\d.]+),[-\d.]+\) -- \(\1,0\.35\);", bar)]
ok(len(lignes) == 3 and all(proche(x, liq[n_] * k3) for x, (n_, _, _) in zip(lignes, FIG.EX3_LIQUIDES)), "barres : traits des liquides mal placés")
# énoncé 3 : objets à la même échelle que le verre
for coul, n_ in (("otNavy!55", "perle bleue"), ("otRed!65", "perle rouge")):
    m = re.search(rf"fill={re.escape(coul)}\] \([\d.]+,[-\d.]+\) circle \(([\d.]+)\);", en3)
    ok(m is not None and proche(F(m.group(1)), cercles.get(coul, (0, 0, -1))[2]), f"énoncé 3 : {n_} à l’échelle du verre")

# Exercice 4 : bloc, nappe, cuves
bloc = code["volume-de-petrole-2-000-m3"]
m = re.search(r"\\draw\[otInk, line width=0\.9pt, fill=fPetrole\] \(([\d.]+),([\d.]+)\) rectangle \(([\d.]+),([\d.]+)\);", bloc)
kb = F(FIG.EX4_BLOC_CM_PAR_M)
ok(m is not None and proche((F(m.group(3)) - F(m.group(1))) / kb, L_) and proche((F(m.group(4)) - F(m.group(2))) / kb, l_), "bloc : face avant 20 m × 10 m")
fuy = re.search(r"\\draw\[otInk, line width=0\.9pt, line join=round, fill=fPetrole\] \(([\d.]+),([\d.]+)\) -- \(([\d.]+),([\d.]+)\) --", bloc)
ok(fuy is not None and proche((F(fuy.group(3)) - F(fuy.group(1))) * 2 * F(math.sqrt(2)) / kb, p_, F(1, 20)), "bloc : profondeur 10 m (fuyantes à 45°, coefficient 0,5)")
ok(bloc.count("dash pattern=on 2pt off 2pt") == 2, "bloc : arêtes cachées en pointillés")
nap = re.search(r"\\draw\[otInk, line width=0\.9pt, fill=fPetrole\] \(0,0\) rectangle \(([\d.]+),([\d.]+)\);", code["aire-de-la-nappe-20-km2"])
kn = F(FIG.EX4_NAPPE_CM_PAR_KM)
ok(nap is not None and proche(F(nap.group(1)) / kn * F(nap.group(2)) / kn, S4 / 10 ** 6), "nappe : rectangle de 20 km²")
cuv = code["sept-cuves-de-300-m3"]
contours = re.findall(r"\\draw\[otInk, line width=0\.9pt, rounded corners=2pt\] \(([\d.]+),0\) rectangle \(([\d.]+),([\d.]+)\);", cuv)
remplis = [F(h) for h in re.findall(r"\\fill\[fPetrole\] \([\d.]+,0\) rectangle \([\d.]+,([\d.]+)\);", cuv)]
ok(len(contours) == n4 and len(remplis) == n4, f"cuves : {len(contours)} dessinées")
if contours and len(remplis) == n4:
    Hc = F(contours[0][2])
    ok(all(r_ == Hc for r_ in remplis[:-1]) and proche(remplis[-1] / Hc, reste / cuve), "cuves : six pleines, la dernière aux deux tiers")
for i_ in range(1, int(n4) + 1):
    ok(f"{{${i_}$}}" in cuv, f"cuve {i_} numérotée")
# énoncés : aucune réponse dans les schémas ni dans les textes des images
alts = {f["nom"]: f["alt"] for f in INFO["figures"]}
for nom, interdits in (("sirop-lait-et-miel-masse-et-volume", ("1{,}32", "1\\,545", "500", "V =", "\\rho")),
                       ("cylindre-de-metal-pese-puis-plonge-dans-une-eprouvette", ("8{,}9", "8\\,900", "cuivre", "mL", "cm³", "20{,}0")),
                       ("trois-liquides-et-quatre-objets", ("0{,}25", "0{,}95", "1{,}2$", "7{,}85", "flotte", "fond", "surface", "cm³")),
                       ("nappe-de-petrole-autour-d-un-petrolier", ("2\\,000", "m³", "km", "cuve", "flotte", "850", "1\\,025"))):
    ecrits = " | ".join(textes(code[nom]))
    ok(len(ecrits) > 10, f"énoncé : textes de {nom} non lus")
    ok(not any(z in ecrits for z in interdits), f"énoncé : le schéma {nom} écrit une réponse")
    ok("otGreenDark" not in code[nom] and "otOrange," not in code[nom], f"énoncé : le schéma {nom} marque une réponse")
for nom, interdits in (("sirop-lait-et-miel-masse-et-volume", ("1,32", "1 545", "500 mL")),
                       ("cylindre-de-metal-pese-puis-plonge-dans-une-eprouvette", ("20 mL", "20,0", "8,9", "cuivre")),
                       ("trois-liquides-et-quatre-objets", ("0,25", "0,95", "1,2 ", "7,85", "flotte", "fond")),
                       ("nappe-de-petrole-autour-d-un-petrolier", ("2 000", "km²", "flotte", "cuves", "850"))):
    ok(not any(z in alts[nom] for z in interdits), f"énoncé : le texte de l’image {nom} donne une réponse")
tous = " ".join(alts.values())
for frag in ("ρ = 330 ÷ 250 = 1,32 g/mL", "1,5 L = 1 500 mL et m = 1,03 × 1 500 = 1 545 g", "V = 700 ÷ 1,4 = 500 mL, le pot est trop petit",
             "avant, l’eau seule arrive à 50 mL ; après, avec le cylindre plongé au fond, elle arrive à 70 mL", "V = 70,0 − 50,0 = 20,0 mL = 20,0 cm³",
             "ρ = 178 ÷ 20 = 8,9 g/cm³", "8,9 × 1 000 000 = 8 900 000 g = 8 900 kg", "tout près du cuivre",
             "bouchon 0,25, perle bleue 0,95, perle rouge 1,2 et écrou 7,85", "le bouchon flotte sur l’huile", "850 < 1 025, le pétrole flotte",
             "V = 1 700 000 ÷ 850 = 2 000 m³", "S = 2 000 ÷ 0,0001 = 20 000 000 m² = 20 km²", "il en faut 7 au minimum", "un rectangle de 5 km sur 4 km"):
    ok(frag in tous, f"textes des images : « {frag} » absent")
ok(all(f"{n_} {mille(v_).replace(chr(92) + ',', ' ')}" in alts["identification-du-metal-le-cuivre"] for n_, v_ in metaux), "texte de l’image : les six métaux")

# ---------------------------------------------------------------- 3 bis. Chaque nombre écrit
def tx(x, d=None):
    """Nombre en texte simple, à la française : 1 545 ; 1,32 ; 0,0001 (d décimales si imposé, arrondi au plus proche)."""
    x = F(x)
    if d is None:
        d = 0
        while (x * 10 ** d).denominator != 1:
            d += 1
            ok(d < 9, f"{x} : pas un nombre décimal")
    n = int(x * 10 ** d + F(1, 2))
    ent, fr_ = str(n // 10 ** d), str(n % 10 ** d).rjust(d, "0") if d else ""
    g = []
    while len(ent) > 3:
        g.insert(0, ent[-3:])
        ent = ent[:-3]
    return " ".join([ent] + g) + ("," + fr_ if fr_ else "")


MOTS = {3: "trois", 4: "quatre", 6: "six", 7: "sept"}
ORDINAUX = {7: "septième"}


def gradue(nom):
    """Graduations écrites sur le verre doseur ou les éprouvettes d'une figure : (pas, maximum)."""
    vals = sorted(set(v_ for g_ in graduations(code[nom]).values() for v_ in g_))
    ok(len(vals) >= 3 and len({b - a for a, b in zip(vals, vals[1:])}) == 1, f"{nom} : graduations irrégulières {vals}")
    return (vals[1] - vals[0], vals[-1]) if len(vals) >= 2 else (0, 0)


# textes des images : refaits depuis les données de la page et les mesures des schémas
nap_a, nap_b = FIG.EX4_NAPPE
liq2 = {n_: tx(r_, 2) for n_, r_ in liq.items()}
ALTS = {
    "sirop-lait-et-miel-masse-et-volume":
        f"Trois produits de la cuisine : un verre doseur gradué jusqu’à {tx(gradue('sirop-lait-et-miel-masse-et-volume')[1])} mL, rempli de sirop d’érable "
        f"jusqu’à {tx(V1)} mL et posé sur une balance qui affiche {tx(M1)} g ; une brique de lait de {tx(V2_L)} L, à {tx(R2)} g/mL ; un pot de miel de {tx(M3)} g, "
        f"à {tx(R3)} g/mL",
    "masse-volumique-du-sirop-d-erable-1-32-g-par-ml":
        f"Le verre doseur sur la balance : le sirop arrive à V = {tx(V1)} mL et la balance affiche m = {tx(M1)} g ; ρ = {tx(M1)} ÷ {tx(V1)} = {tx(rho1)} g/mL, "
        f"chaque millilitre de sirop a une masse de {tx(rho1)} g",
    "masse-de-1-5-l-de-lait-1-545-g":
        f"Tableau de proportionnalité : 1 mL de lait a une masse de {tx(R2)} g, et {tx(v2)} mL ont une masse de {tx(m2)} g, en multipliant par {tx(v2)} ; "
        f"{tx(V2_L)} L = {tx(v2)} mL et m = {tx(R2)} × {tx(v2)} = {tx(m2)} g",
    "volume-de-700-g-de-miel-500-ml":
        f"Les {tx(M3)} g de miel dans un verre doseur gradué jusqu’à {tx(gradue('volume-de-700-g-de-miel-500-ml')[1])} mL, posé sur la balance : le miel arrive à "
        f"{tx(v3)} mL, au-dessus du trait en pointillés des {tx(POT)} mL du pot ; V = {tx(M3)} ÷ {tx(R3)} = {tx(v3)} mL, le pot est trop petit",
    "cylindre-de-metal-pese-puis-plonge-dans-une-eprouvette":
        f"Le cylindre de métal sur une balance qui affiche {tx(M_cyl)} g, et deux éprouvettes graduées de {tx(gradue('cylindre-de-metal-pese-puis-plonge-dans-une-eprouvette')[0])} "
        f"en {tx(gradue('cylindre-de-metal-pese-puis-plonge-dans-une-eprouvette')[0])} mL jusqu’à {tx(gradue('cylindre-de-metal-pese-puis-plonge-dans-une-eprouvette')[1])} mL : "
        f"avant, l’eau seule arrive à {tx(lu_avant)} mL ; après, avec le cylindre plongé au fond, elle arrive à {tx(lu_apres)} mL",
    "volume-du-cylindre-20-ml-par-deplacement-d-eau":
        f"Zoom sur les graduations des deux éprouvettes, de 1 mL en 1 mL, lues au bas du ménisque : {tx(lu_avant, 1)} mL avant et {tx(lu_apres, 1)} mL après ; "
        f"V = {tx(lu_apres, 1)} − {tx(lu_avant, 1)} = {tx(V_cyl, 1)} mL = {tx(V_cyl, 1)} cm³",
    "masse-volumique-du-metal-8-9-g-par-cm3":
        f"Le métal découpé en pensée en {tx(V_cyl)} cubes de 1 cm³ : chaque cube a une masse de {tx(rho_m)} g et les {tx(V_cyl)} cubes ensemble {tx(M_cyl)} g ; "
        f"ρ = {tx(M_cyl)} ÷ {tx(V_cyl)} = {tx(rho_m)} g/cm³",
    "conversion-8-9-g-par-cm3-en-8-900-kg-par-m3":
        f"Un cube de 1 m de côté, soit 100 cm : 1 m³ = 1 000 000 cm³ ; 1 cm³ de ce métal a une masse de {tx(rho_m)} g, donc 1 m³ a une masse de "
        f"{tx(rho_m)} × 1 000 000 = {tx(rho_m * 10 ** 6)} g = {tx(rho_si)} kg ; {tx(rho_m)} g/cm³ = {tx(rho_si)} kg/m³, on multiplie par 1 000",
    "identification-du-metal-le-cuivre":
        f"Axe des masses volumiques de 0 à {tx(max(gx))} kg/m³ avec les {MOTS[len(metaux)]} métaux du tableau : "
        + ", ".join(f"{n_} {tx(v_)}" for n_, v_ in metaux[:-1]) + f" et {metaux[-1][0]} {tx(metaux[-1][1])} ; la mesure, {tx(rho_si)} kg/m³, tombe tout près du "
        f"{proche_[0]}, la valeur la plus proche",
    "trois-liquides-et-quatre-objets":
        f"Trois bouteilles : sirop de grenadine à {liq2['sirop de grenadine']} g/mL, eau à {liq2['eau']} g/mL et huile à {liq2['huile']} g/mL ; en dessous, les "
        f"{MOTS[len(objets)]} objets : un bouchon de liège, une perle bleue, une perle rouge et un écrou en acier",
    "colonne-de-liquides-sirop-eau-huile":
        f"Le grand verre et ses trois couches de même hauteur : le sirop de grenadine au fond ({liq2['sirop de grenadine']} g/mL), l’eau au milieu ({liq2['eau']} g/mL) "
        f"et l’huile en haut ({liq2['huile']} g/mL) ; une flèche descend du moins dense, en haut, au plus dense, au fond",
    "masses-volumiques-des-objets-et-des-liquides":
        f"Barres des masses volumiques des objets, en g/cm³ : bouchon {tx(rho3['bouchon de liège'])}, perle bleue {tx(rho3['perle bleue'])}, perle rouge "
        f"{tx(rho3['perle rouge'])} et écrou {tx(rho3['écrou en acier'])} ; trois traits verticaux marquent l’huile à {liq2['huile']}, l’eau à {liq2['eau']} et le sirop à "
        f"{liq2['sirop de grenadine']}",
    "position-des-objets-dans-la-colonne-de-liquides":
        "Le verre et ses trois couches avec les objets : le bouchon flotte sur l’huile, en partie immergé ; la perle bleue reste à la limite entre l’huile et l’eau ; "
        "la perle rouge à la limite entre l’eau et le sirop ; l’écrou repose au fond",
    "nappe-de-petrole-autour-d-un-petrolier":
        "Un pétrolier sur la mer et, à côté de lui, une nappe de pétrole étalée à la surface de l’eau de mer ; dessin sans échelle, la nappe est en réalité bien plus mince",
    "le-petrole-moins-dense-que-l-eau-de-mer":
        f"Deux cubes de 1 m³ : celui de pétrole a une masse de {tx(rho_p)} kg, celui d’eau de mer {tx(rho_mer)} kg ; 1 m³ = 1 000 L, donc {tx(rho_mer_kgL)} × 1 000 = "
        f"{tx(rho_mer)} kg ; {tx(rho_p)} < {tx(rho_mer)}, le pétrole flotte",
    "volume-de-petrole-2-000-m3":
        f"Un bloc de pétrole de {tx(L_)} m de long, {tx(l_)} m de haut et {tx(p_)} m de profondeur, dessiné en perspective : V = {tx(L_)} × {tx(l_)} × {tx(p_)} = "
        f"{tx(V4)} m³ ; m = {tx(m_t)} t = {tx(m_t * 1000)} kg et V = {tx(m_t * 1000)} ÷ {tx(rho_p)} = {tx(V4)} m³",
    "aire-de-la-nappe-20-km2":
        f"La nappe vue de dessus, un rectangle de {tx(nap_a)} km sur {tx(nap_b)} km d’aire S = {tx(S4 / 10 ** 6)} km², d’épaisseur e = {tx(e_mm)} mm = "
        f"{tx(e_mm / 1000)} m ; S = {tx(V4)} ÷ {tx(e_mm / 1000)} = {tx(S4)} m² = {tx(S4 / 10 ** 6)} km²",
    "sept-cuves-de-300-m3":
        f"{MOTS[int(n4)].capitalize()} cuves numérotées : les {MOTS[int(n4) - 1]} premières pleines, {tx(n4 - 1)} × {tx(cuve)} = {tx((n4 - 1) * cuve)} m³, et la "
        f"{ORDINAUX[int(n4)]} avec {tx(reste)} m³ ; {tx(V4)} ÷ {tx(cuve)} ≈ {tx(V4 / cuve, 2)}, {MOTS[int(n4) - 1]} cuves ne suffisent pas, il en faut {tx(n4)} au minimum",
    "carte-exercices-masse-volumique":
        "Aperçu : exercices corrigés sur la masse volumique en 4e, avec une colonne de trois liquides où un bouchon flotte et une perle reste entre deux couches",
}
ok(list(ALTS) == noms_fig, "textes des images : une entrée par figure, dans l’ordre")
for nom_, attendu_ in ALTS.items():
    ok(alts.get(nom_) == attendu_, f"texte de l’image {nom_} :\n      écrit   : {alts.get(nom_)}\n      attendu : {attendu_}")

# FAQ : questions et réponses fixées (leurs calculs sont relus plus bas et par la partie 1)
FAQ_ATTENDUE = [
    ["Quelle est la formule de la masse volumique ?",
     "ρ = m ÷ V : la masse volumique ρ, la lettre grecque rhô, est la masse m d’un corps divisée par son volume V. Elle s’exprime en g/cm³, en g/mL, en g/L ou en kg/m³. "
     "Un objet de 100 g qui occupe 40 cm³ a une masse volumique de 100 ÷ 40 = 2,5 g/cm³."],
    ["Comment calculer une masse avec la masse volumique ?",
     "On multiplie la masse volumique par le volume : m = ρ × V, avec des unités qui vont ensemble, par exemple des g/mL avec des mL, ou des kg/m³ avec des m³. "
     "50 mL d’un liquide de masse volumique 0,80 g/mL ont une masse de 0,80 × 50 = 40 g."],
    ["Comment calculer un volume avec la masse volumique ?",
     "On divise la masse par la masse volumique : V = m ÷ ρ. 90 g d’un liquide de masse volumique 1,5 g/mL occupent 90 ÷ 1,5 = 60 mL. Un corps plus dense que l’eau "
     "occupe moins de millilitres qu’il n’a de grammes."],
    ["Comment convertir des g/cm³ en kg/m³ ?",
     "On multiplie par 1 000 : 1 g/cm³ = 1 000 kg/m³, car 1 m³ contient 1 000 000 cm³ et 1 000 000 g font 1 000 kg. Ainsi, 7,0 g/cm³ = 7 000 kg/m³. Dans l’autre sens, "
     "on divise par 1 000. On retient aussi que 1 g/cm³ = 1 g/mL = 1 kg/L."],
    ["Comment mesurer le volume d’un objet avec une éprouvette ?",
     "Par déplacement d’eau : on lit le niveau de l’eau seule, on plonge l’objet entièrement, puis on lit le nouveau niveau, toujours au bas du ménisque. Le volume de "
     "l’objet est la différence des deux lectures : si l’eau passe de 30 mL à 42 mL, l’objet occupe 42 − 30 = 12 mL, soit 12 cm³."],
    ["Comment savoir si un objet flotte ou coule ?",
     "On compare sa masse volumique à celle du liquide : plus petite, l’objet flotte ; plus grande, il coule. Un morceau de bois de 0,60 g/cm³ flotte sur l’eau, dont "
     "la masse volumique vaut 1,00 g/cm³, alors qu’un caillou de 2,6 g/cm³ coule."],
]
ok(INFO["faq"] == FAQ_ATTENDUE, f"FAQ : {[r_ for r_, a_ in zip(INFO['faq'], FAQ_ATTENDUE) if r_ != a_][:1]}")
ok(F(100, 40) == F("2.5") and F("0.80") * 50 == 40 and 90 / F("1.5") == 60 and 42 - 30 == 12 and F("7.0") * 1000 == 7000 and F("0.60") < 1 < F("2.6"),
   "FAQ : calculs des exemples")

# en-tête et lignes de thème : la classe, la durée et le niveau de chaque exercice
for champ in ("titre", "titreSeo", "description", "chapo", "resume", "theme", "section"):
    ok(all(c_ == "4" for c_ in re.findall(r"(\d+)e\b", INFO[champ])), f"{champ} : la classe est la 4e")
ok(all("4e" in INFO[c_] for c_ in ("titre", "titreSeo", "description", "chapo", "theme", "section")), "en-tête : la 4e")
QUESTIONS = {1: 3, 2: 4, 3: 3, 4: 4}
THEMES = {1: "Masse volumique, conversions d’unités · Facile · 15 minutes", 2: "Volume par déplacement d’eau, masse volumique, conversion · Moyen · 25 minutes",
          3: "Comparer des masses volumiques, flotter ou couler · Moyen · 25 minutes", 4: "Masse volumique, conversions, volume et aire · Synthèse · 30 minutes"}
for k, th_ in THEMES.items():
    ok(re.search(r"^\*([^*\n]+)\*$", EN[k], re.M) is not None and re.search(r"^\*([^*\n]+)\*$", EN[k], re.M).group(1) == th_, f"Ex{k} : ligne de thème ≠ « {th_} »")
for k in sorted(EN):
    ok(re.findall(r"^(\d+)\. ", EN[k], re.M) == [str(i_) for i_ in range(1, QUESTIONS[k] + 1)], f"Ex{k} : questions de l’énoncé mal numérotées")
    ok(re.findall(r"^#### Question (\d+) :", CO[k], re.M) == [str(i_) for i_ in range(1, QUESTIONS[k] + 1)], f"Ex{k} : questions du corrigé mal numérotées")

# écriture des nombres : groupes de trois chiffres, virgule décimale
for m in re.finditer(r"\d+(?:\\,\d+)+", TEXTE):
    gr_ = m.group(0).split("\\,")
    ok(1 <= len(gr_[0]) <= 3 and all(len(x_) == 3 for x_ in gr_[1:]) and gr_[0] != "0", f"nombre mal écrit : {m.group(0)}")
for m in re.finditer(r"\d+(?:[ \u00a0\u202f]\d+)+", json.dumps(INFO, ensure_ascii=False)):
    gr_ = re.split(r"[ \u00a0\u202f]", m.group(0))
    ok(all(len(x_) == 3 for x_ in gr_[1:]) and len(gr_[0]) <= 3, f"nombre mal écrit (en-tête) : {m.group(0)}")
ok(not re.search(r"\d\.\d", CORPS.replace("](", "")) and not re.search(r"\d,\d", re.sub(r"\$[^$]*\$", "", CORPS)), "virgule décimale dans les formules : {,}")


# textes écrits sur chaque schéma, refaits depuis les données de la page
def lx(x, d=None):
    """Nombre en LaTeX à la française : 1\\,545 ; 1{,}32 ; 0{,}0001."""
    return tx(x, d).replace(",", "{,}").replace(" ", "\\,")


GR10 = [f"${v_}$" for v_ in range(10, 101, 10)]
COURT_LIQ = {"sirop de grenadine": "sirop", "eau": "eau", "huile": "huile"}
COURT_OBJ = {"bouchon de liège": "bouchon", "perle bleue": "perle bleue", "perle rouge": "perle rouge", "écrou en acier": "écrou"}
PLACE_COURTE = {"flotte sur l’huile": "flotte sur l’huile", "reste entre l’huile et l’eau": "entre l’huile et l’eau",
                "entre l’eau et le sirop": "entre l’eau et le sirop", "tombe au fond du verre": "au fond"}
n4_ = int(n4)
TEXTES = {
    "sirop-lait-et-miel-masse-et-volume": [f"${lx(M1)}$ g", "$100$", "$200$", "$300$", "sirop d’érable", f"${lx(V2_L)}$ L", "lait", f"${lx(R2)}$ g/mL", f"${lx(M3)}$ g",
                                           "miel", f"${lx(R3)}$ g/mL"],
    "masse-volumique-du-sirop-d-erable-1-32-g-par-ml": [f"${lx(M1)}$ g", "$100$", "$200$", "$300$", f"$V = {lx(V1)}$ mL", f"$m = {lx(M1)}$ g",
                                                        f"$\\rho = \\dfrac{{m}}{{V}} = \\dfrac{{{lx(M1)}}}{{{lx(V1)}}} = {lx(rho1, 2)}$ g/mL",
                                                        f"chaque millilitre de sirop a une masse de ${lx(rho1, 2)}$ g"],
    "masse-de-1-5-l-de-lait-1-545-g": ["volume (mL)", "$1$", f"${lx(v2)}$", "masse (g)", f"${lx(R2, 2)}$", f"${lx(m2)}$", f"$\\times {lx(v2)}$", f"$\\times {lx(v2)}$",
                                       f"${lx(v2)}$ mL", f"${lx(V2_L)}$ L $= {lx(v2)}$ mL", f"$m = \\rho \\times V = {lx(R2, 2)} \\times {lx(v2)} = {lx(m2)}$ g"],
    "volume-de-700-g-de-miel-500-ml": [f"${lx(M3)}$ g"] + [f"${v_}$" for v_ in range(100, 601, 100)]
                                      + [f"$V = {lx(v3)}$ mL", f"le pot : ${lx(POT)}$ mL", f"$V = \\dfrac{{m}}{{\\rho}} = \\dfrac{{{lx(M3)}}}{{{lx(R3, 1)}}} = {lx(v3)}$ mL",
                                         f"${lx(v3)}$ mL $>$ ${lx(POT)}$ mL : le pot est trop petit"],
    "cylindre-de-metal-pese-puis-plonge-dans-une-eprouvette": [f"${lx(M_cyl)}$ g", "le cylindre de métal"] + GR10 + ["avant", "eau seule"] + GR10 + ["après", "cylindre plongé"],
    "volume-du-cylindre-20-ml-par-deplacement-d-eau": ["$50$", "$60$", "$70$", f"${lx(lu_avant, 1)}$ mL", "$50$", "$60$", "$70$", f"${lx(lu_apres, 1)}$ mL", "avant", "après",
                                                       "lecture au bas", "du ménisque",
                                                       f"$V = {lx(lu_apres, 1)} - {lx(lu_avant, 1)} = {lx(V_cyl, 1)}$ mL $= {lx(V_cyl, 1)}$ cm³"],
    "masse-volumique-du-metal-8-9-g-par-cm3": ["$1$ cm³", f"${lx(rho_m, 1)}$ g", f"${lx(V_cyl)}$ cubes de $1$ cm³", f"en tout : ${lx(M_cyl)}$ g",
                                               f"$\\rho = \\dfrac{{m}}{{V}} = \\dfrac{{{lx(M_cyl)}}}{{{lx(V_cyl, 1)}}} = {lx(rho_m, 1)}$ g/cm³"],
    "conversion-8-9-g-par-cm3-en-8-900-kg-par-m3": ["$1$ m³\\\\$= 1\\,000\\,000$ cm³", "$1$ m $= 100$ cm", f"$1$ cm³ de ce métal : ${lx(rho_m, 1)}$ g",
                                                    "$1$ m³ $= 1\\,000\\,000$ cm³", "$1$ m³ de ce métal :", f"${lx(rho_m, 1)} \\times 1\\,000\\,000 = {lx(rho_m * 10 ** 6)}$ g",
                                                    f"$= {lx(rho_si)}$ kg", f"${lx(rho_m, 1)}$ g/cm³ $= {lx(rho_si)}$ kg/m³ : on multiplie par $1\\,000$"],
    "identification-du-metal-le-cuivre": [f"${lx(v_)}$" for v_ in range(0, 12001, 2000)] + [n_ for n_, _ in metaux]
                                         + [f"mesure : ${lx(rho_si)}$ kg/m³", "kg/m³", f"la plus proche : le {proche_[0]}, ${lx(proche_[1])}$ kg/m³"],
    "trois-liquides-et-quatre-objets": [z_ for n_ in ordre for z_ in (n_, f"${lx(liq[n_], 2)}$ g/mL")] + [n_.replace(" ", "\\\\", 1) for n_, _, _ in objets],
    "colonne-de-liquides-sirop-eau-huile": [f"{COURT_LIQ[n_]} : ${lx(liq[n_], 2)}$ g/mL" for n_ in ordre]
                                           + ["moins dense", "plus dense", "du bas vers le haut : " + ", ".join(COURT_LIQ[n_] for n_ in ordre),
                                              "$" + " > ".join(lx(liq[n_], 2) for n_ in ordre) + "$ : le plus dense va au fond"],
    "masses-volumiques-des-objets-et-des-liquides": [z_ for n_, _, _ in objets for z_ in (COURT_OBJ[n_], f"${court(rho3[n_])}$")]
                                                    + [f"{COURT_LIQ[n_]} ${lx(liq[n_], 2)}$" for n_ in ordre] + ["en g/cm³"],
    "position-des-objets-dans-la-colonne-de-liquides": [f"{COURT_OBJ[n_]} : {PLACE_COURTE[place(n_)]}" for n_, _, _ in objets],
    "nappe-de-petrole-autour-d-un-petrolier": ["pétrolier", "nappe de pétrole", "eau de mer", "dessin sans échelle : la nappe est en réalité bien plus mince"],
    "le-petrole-moins-dense-que-l-eau-de-mer": ["$1$ m³", "pétrole", f"${lx(rho_p)}$ kg", "$1$ m³", "eau de mer", f"${lx(rho_mer)}$ kg",
                                                f"$1$ m³ $= 1\\,000$ L, donc ${lx(rho_mer_kgL)} \\times 1\\,000 = {lx(rho_mer)}$ kg",
                                                f"${lx(rho_p)} < {lx(rho_mer)}$ : le pétrole flotte"],
    "volume-de-petrole-2-000-m3": [f"${lx(L_)}$ m", f"${lx(l_)}$ m", f"${lx(p_)}$ m", f"$V = {lx(V4)}$ m³", f"$= {lx(L_)} \\times {lx(l_)} \\times {lx(p_)}$",
                                   f"$m = {lx(m_t)}$ t $= {lx(m_t * 1000)}$ kg", f"$V = \\dfrac{{m}}{{\\rho}} = \\dfrac{{{lx(m_t * 1000)}}}{{{lx(rho_p)}}} = {lx(V4)}$ m³"],
    "aire-de-la-nappe-20-km2": [f"${lx(nap_a)}$ km", f"${lx(nap_b)}$ km", f"$S = {lx(S4 / 10 ** 6)}$ km²", "(vue de dessus)", "épaisseur :", f"$e = {lx(e_mm)}$ mm",
                                f"$= {lx(e_mm / 1000)}$ m", f"$S = \\dfrac{{V}}{{e}} = \\dfrac{{{lx(V4)}}}{{{lx(e_mm / 1000)}}} = {lx(S4)}$ m²",
                                f"$= {lx(S4 / 10 ** 6)}$ km², l’aire d’un rectangle de ${lx(nap_a)}$ km sur ${lx(nap_b)}$ km"],
    "sept-cuves-de-300-m3": [f"${i_}$" for i_ in range(1, n4_ + 1)] + [f"${n4_ - 1} \\times {lx(cuve)} = {lx((n4 - 1) * cuve)}$ m³", f"${lx(reste)}$ m³",
                                                                        f"$\\dfrac{{{lx(V4)}}}{{{lx(cuve)}}} \\approx {lx(V4 / cuve, 2)}$ : ${n4_ - 1}$ cuves ne suffisent pas",
                                                                        f"il faut ${n4_}$ cuves au minimum"],
    "carte-exercices-masse-volumique": ["Masse volumique", "Exercices corrigés · 4e", "Calculer $\\rho$, $m$ ou $V$", "Identifier un métal", "Flotter ou couler",
                                        "Synthèse : la marée noire"],
}
ok(list(TEXTES) == noms_fig, "textes des schémas : une liste par figure, dans l’ordre")
for nom_, attendu_ in TEXTES.items():
    ok(textes(code[nom_]) == attendu_, f"schéma {nom_} : textes\n      écrits  : {textes(code[nom_])}\n      attendus : {attendu_}")

# dessins : ménisques symétriques, graduations sous leurs nombres, traits de lecture au bas du ménisque
for nom_, c_ in code.items():
    for m in re.finditer(r"\\draw\[otNavy!60, line width=0\.7pt\] \(([-\d.]+),([-\d.]+)\) \.\. controls \(([-\d.]+),([-\d.]+)\) and \(([-\d.]+),([-\d.]+)\) \.\. \(([-\d.]+),([-\d.]+)\);", c_):
        xg_, _, c1_, _, c2_, _, xd_, _ = (F(v) for v in m.groups())
        ok(abs((c1_ - xg_) - (xd_ - c2_)) <= F(1, 500), f"{nom_} : ménisque dissymétrique")
    traits = {F(y_) for y_ in re.findall(r"\\draw\[otInk, line width=[\d.]+pt\] \([-\d.]+,([-\d.]+)\) -- \([-\d.]+,\1\);", c_)}
    for col_ in graduations(c_).values():
        for v_, y_ in col_.items():
            ok(y_ in traits, f"{nom_} : pas de graduation sous le nombre {v_}")
    niveaux_ = [y_ for y_, _, _ in bas_menisque(c_)]
    for y_ in re.findall(r"\\draw\[(?:otOrange|otGreenDark), line width=1\.1pt\] \([-\d.]+,([-\d.]+)\) -- \([-\d.]+,\1\);", c_):
        ok(any(abs(F(y_) - n_) <= F(1, 250) for n_ in niveaux_), f"{nom_} : trait de lecture à {y_} hors du bas d’un ménisque {[float(n_) for n_ in niveaux_]}")
ok(sum(len(re.findall(r"\\draw\[(?:otOrange|otGreenDark), line width=1\.1pt\] \([-\d.]+,([-\d.]+)\) -- \([-\d.]+,\1\);", code[n_]))
       for n_ in ("masse-volumique-du-sirop-d-erable-1-32-g-par-ml", "volume-de-700-g-de-miel-500-ml", "volume-du-cylindre-20-ml-par-deplacement-d-eau")) == 4,
   "traits de lecture des niveaux")

# cubes en perspective cavalière : fuyantes à 45°, coefficient 0,5 ; deux cubes de 1 m³ de même taille
for nom_ in ("conversion-8-9-g-par-cm3-en-8-900-kg-par-m3", "le-petrole-moins-dense-que-l-eau-de-mer"):
    faces = [tuple(F(v) for v in m.groups()) for m in re.finditer(
        r"line join=round, fill=[^\]]+\] \(([\d.]+),([\d.]+)\) -- \(([\d.]+),([\d.]+)\) -- \(([\d.]+),([\d.]+)\) -- \(([\d.]+),([\d.]+)\) -- cycle;", code[nom_])]
    dessus = faces[0::2]
    ok(len(faces) == 2 * {"conversion-8-9-g-par-cm3-en-8-900-kg-par-m3": 1}.get(nom_, 2), f"{nom_} : cubes dessinés")
    for x1, y1, x2, y2, x3, y3, x4, y4 in dessus:
        a_c, d_c = x4 - x1, x2 - x1
        ok(proche(d_c, a_c * F(1, 2) / F(math.sqrt(2)), F(1, 200)) and y2 - y1 == d_c and x3 - x2 == a_c and y3 == y2 and y4 == y1, f"{nom_} : cube (fuyantes, coefficient 0,5)")
    ok(len({x4 - x1 for x1, _, _, _, _, _, x4, _ in dessus}) == 1, f"{nom_} : cubes de même taille")

# colonne de liquides : chaque nom au milieu de sa couche, la flèche descend du moins dense au plus dense
col_l = code["colonne-de-liquides-sirop-eau-huile"]
fills = {c_: (F(y1), F(y2)) for c_, y1, y2 in re.findall(r"\\fill\[(fSirop|fEau|fHuile)\] \([\d.]+,([\d.]+)\) rectangle \([\d.]+,([\d.]+)\);", col_l)}
for c_, n_ in (("fSirop", "sirop"), ("fEau", "eau"), ("fHuile", "huile")):
    m = re.search(rf"\\node\[anchor=west[^\]]*\] at \([\d.]+,([\d.]+)\) \{{{n_} : ", col_l)
    ok(m is not None and c_ in fills and proche(F(m.group(1)), sum(fills[c_]) / 2), f"colonne : « {n_} » hors du milieu de sa couche")
    ok(m is not None and re.search(rf"\\draw\[otMuted, line width=0\.6pt\] \([\d.]+,{re.escape(m.group(1))}\) -- \([\d.]+,{re.escape(m.group(1))}\);", col_l) is not None,
       f"colonne : trait de rappel de « {n_} »")
fl_ = re.search(r"\\draw\[otOrange, line width=1\.1pt, -\{Stealth\[length=2\.2mm\]\}\] \(([-\d.]+),([-\d.]+)\) -- \(\1,([-\d.]+)\);", col_l)
haut_c = max(y2 for _, y2 in fills.values()) if fills else F(0)
ok(fl_ is not None and F(fl_.group(2)) > haut_c * F(4, 5) and F(fl_.group(3)) < haut_c / 5, "colonne : la flèche descend du haut (moins dense) vers le fond (plus dense)")
for mot_, cle_ in (("moins dense", 2), ("plus dense", 3)):
    m = re.search(rf"at \([-\d.]+,([-\d.]+)\) \{{{mot_}\}};", col_l)
    ok(m is not None and fl_ is not None and F(m.group(1)) == F(fl_.group(cle_)), f"colonne : « {mot_} » au bout de la flèche")

# places des objets : chaque trait de rappel part du bord de son objet et arrive à son nom
for x1, y1, x2, y2 in re.findall(r"\\draw\[otMuted, line width=0\.6pt\] \(([\d.]+),([\d.]+)\) -- \(([\d.]+),([\d.]+)\);", pos):
    x1, y1, x2, y2 = (F(v) for v in (x1, y1, x2, y2))
    m = re.search(rf"at \([\d.]+,{float(y2):.3f}\) \{{(bouchon|perle bleue|perle rouge|écrou) : ", pos)
    ok(m is not None, f"position des objets : trait de rappel sans nom au bout ({float(y2)})")
    if not m:
        continue
    if m.group(1).startswith("perle"):
        cx, cy, r_ = cercles.get({"perle bleue": "otNavy!55", "perle rouge": "otRed!65"}[m.group(1)], (0, 0, 0))
        ok(abs(F(math.hypot(x1 - cx, y1 - cy)) - r_) <= F(1, 200), f"position des objets : le trait de la {m.group(1)} ne part pas de son bord")
    else:
        rect = bou if m.group(1) == "bouchon" else ecr
        if rect:
            rx1, ry1, rx2, ry2 = (F(v) for v in rect.groups())
            ok(abs(x1 - rx2) <= F(1, 500) and ry1 <= y1 <= ry2, f"position des objets : le trait du {m.group(1)} ne part pas de son bord")

# bloc de pétrole : arêtes cachées du coin arrière, en bas à gauche
m = re.search(r"\\draw\[otInk, line width=0\.9pt, fill=fPetrole\] \(([\d.]+),([\d.]+)\) rectangle \(([\d.]+),([\d.]+)\);", bloc)
if m and fuy:
    x0_, y0_, x1_, y1_ = (F(v) for v in m.groups())
    d_ = F(fuy.group(3)) - F(fuy.group(1))
    seg = re.findall(r"dash pattern=on 2pt off 2pt\] (.*);", bloc)
    pts = [[tuple(F(v) for v in p_.split(",")) for p_ in re.findall(r"\(([\d.]+,[\d.]+)\)", s_)] for s_ in seg]
    att = [[(x0_, y0_), (x0_ + d_, y0_ + d_), (x1_ + d_, y0_ + d_)], [(x0_ + d_, y0_ + d_), (x0_ + d_, y1_ + d_)]]
    ok(len(pts) == 2 and all(len(p_) == len(a_) and all(proche(u[0], v[0], F(1, 200)) and proche(u[1], v[1], F(1, 200)) for u, v in zip(p_, a_)) for p_, a_ in zip(pts, att)),
       "bloc : arêtes cachées mal placées")

# carte : la colonne a ses couches dans l'ordre (la plus dense au fond)
couches_c = re.findall(r"\\fill\[(fSirop|fEau|fHuile)\] \([\d.]+,([\d.]+)\) rectangle", code["carte-exercices-masse-volumique"])
ok([c_ for c_, _ in sorted(couches_c, key=lambda z: F(z[1]))] == ["fSirop", "fEau", "fHuile"], "carte : couches de la colonne dans le désordre")


# étiquettes : chacune au bout de son trait de rappel, chaque trait parti de ce qu'il désigne
RAPPEL = r"\\draw\[otMuted, line width=0\.6pt\] \(([-\d.]+),([-\d.]+)\) -- \(([-\d.]+),([-\d.]+)\);"
for n_, x_d in zip([n_ for n_, _ in metaux], dots):
    m = re.search(rf"\\node\[anchor=(?:south|south west)[^\]]*\] at \(([-\d.]+),([-\d.]+)\) \{{{n_}\}};", axe)
    r_ = re.search(rf"\\draw\[otMuted, line width=0\.6pt\] \({float(x_d):.3f},0\.100\) -- \({float(x_d):.3f},([\d.]+)\);", axe)
    ok(m is not None and abs(F(m.group(1)) - x_d) <= F(1, 10), f"axe des métaux : « {n_} » loin de son point")
    ok(m is not None and r_ is not None and proche(F(r_.group(1)) + F(1, 20), F(m.group(2))), f"axe des métaux : trait de rappel de « {n_} »")
for nom_ in ("masse-volumique-du-sirop-d-erable-1-32-g-par-ml", "volume-de-700-g-de-miel-500-ml", "volume-du-cylindre-20-ml-par-deplacement-d-eau"):
    for y_, x2_ in re.findall(r"\\draw\[(?:otOrange|otGreenDark), line width=1\.1pt\] \([-\d.]+,([-\d.]+)\) -- \(([-\d.]+),\1\);", code[nom_]):
        m = re.search(rf"\\node\[anchor=west[^\]]*\] at \(([-\d.]+),{re.escape(y_)}\) \{{\$(?:V = )?[\d{{}},]+\$ mL\}};", code[nom_])
        ok(m is not None and F(x2_) < F(m.group(1)) < F(x2_) + F(1, 4), f"{nom_} : la valeur lue n’est pas au bout de son trait de lecture ({y_})")
siro = code["masse-volumique-du-sirop-d-erable-1-32-g-par-ml"]
ecran = re.search(r"\\draw\[otInk, line width=0\.7pt, fill=white\] \(([-\d.]+),(-0\.83)\) rectangle \(([-\d.]+),(-0\.3)\);", siro)
rap = re.findall(RAPPEL, siro)
ok(ecran is not None and len(rap) == 1 and rap[0][1] == rap[0][3] == "-0.565" and 0 <= F(rap[0][0]) - F(ecran.group(3)) <= F(1, 20)
   and re.search(rf"at \({float(F(rap[0][2]) + F(1, 10)):.3f},-0\.565\) \{{\$m = {lx(M1)}\$ g\}};", siro) is not None,
   "sirop : le trait de « m » doit partir de l’écran de la balance et arriver à son étiquette")
cub = code["masse-volumique-du-metal-8-9-g-par-cm3"]
vif = re.search(r"fill=cCuivre!55\] \(([\d.]+),([\d.]+)\) rectangle \(([\d.]+),([\d.]+)\);", cub)
rap = re.findall(RAPPEL, cub)
if vif and len(rap) == 1:
    cx1, cy1, cx2, cy2 = (F(v) for v in vif.groups())
    a1, b1, a2, b2 = (F(v) for v in rap[0])
    ok(proche(a1, cx2) and proche(b1, (cy1 + cy2) / 2) and b1 == b2, "cubes : le trait de rappel doit partir du cube mis en valeur")
    for t_, dy in (("$1$ cm³", F(3, 100)), (f"${lx(rho_m, 1)}$ g", -F(3, 100))):
        ok(re.search(rf"at \({float(a2 + F(1, 20)):.3f},{float(b2 + dy):.3f}\) \{{{re.escape(t_)}\}};", cub) is not None, f"cubes : « {t_} » loin du trait de rappel")
else:
    ok(False, "cubes : cube mis en valeur et trait de rappel")
for i_, (x1_, x2_, _) in enumerate(contours, 1):
    ok(re.search(rf"at \({float((F(x1_) + F(x2_)) / 2):.3f},-0\.080\) \{{\${i_}\$\}};", cuv) is not None, f"cuves : numéro {i_} pas sous sa cuve")
en4 = code["nappe-de-petrole-autour-d-un-petrolier"]
nap4 = re.search(r"\\fill\[cPetrole!85\] \(([\d.]+),([\d.]+)\) \.\. controls \(([\d.]+),([\d.]+)\) and \(([\d.]+),([\d.]+)\) \.\. \(([\d.]+),([\d.]+)\)", en4)
rap = re.findall(RAPPEL, en4)
lab = re.search(r"at \(([\d.]+),([\d.]+)\) \{nappe de pétrole\};", en4)
ok(nap4 is not None and len(rap) == 1 and lab is not None and rap[0][0] == rap[0][2] == lab.group(1)
   and F(nap4.group(1)) < F(rap[0][0]) < F(nap4.group(7)) and F(nap4.group(2)) <= F(rap[0][1]) <= F(nap4.group(4)),
   "énoncé 4 : le trait de « nappe de pétrole » doit partir de la nappe")


# grandeurs nommées : leur valeur dans chaque question, relue dans chaque relation qui les cite
def G(v, u):
    fac, d = UNITES[u]
    return Grandeur(F(v) * fac, F(v), d)


VALEURS = {
    (1, 1): {"m": G(M1, "g"), "V": G(V1, "mL"), "ρ": G(rho1, "gpmL")},
    (1, 2): {"m": G(m2, "g"), "V": G(v2, "mL"), "ρ": G(R2, "gpmL")},
    (1, 3): {"m": G(M3, "g"), "V": G(v3, "mL"), "ρ": G(R3, "gpmL")},
    (2, 1): {"V_1": G(lu_avant, "mL"), "V_2": G(lu_apres, "mL"), "V": G(V_cyl, "mL")},
    (2, 2): {"m": G(M_cyl, "g"), "V": G(V_cyl, "cm3"), "ρ": G(rho_m, "gpcm3")},
    (2, 3): {"ρ": G(rho_m, "gpcm3")},
    (2, 4): {},
    (3, 1): {},
    (3, 2): {f"ρ_{c_}": G(rho3[n_], "gpcm3") for n_, c_ in (("bouchon de liège", "bouchon"), ("perle bleue", "bleue"), ("perle rouge", "rouge"), ("écrou en acier", "écrou"))},
    (3, 3): {},
    (4, 1): {"ρ_mer": G(rho_mer, "kgpm3")},
    (4, 2): {"m": G(m_t * 1000, "kg"), "V": G(V4, "m3"), "ρ": G(rho_p, "kgpm3")},
    (4, 3): {"V": G(V4, "m3"), "S": G(S4, "m2"), "e": G(e_mm / 1000, "m")},
    (4, 4): {"V": G(V4, "m3")},
}
ok(sorted(VALEURS) == [(k, q) for k in sorted(CO) for q in range(1, QUESTIONS[k] + 1)], "grandeurs nommées : une entrée par question")
for (k, q), val_ in VALEURS.items():
    texte_q = re.sub(r"\$\$(.+?)\$\$", lambda m: "$" + m.group(1).replace("\n", " ") + "$", question(k, q), flags=re.S)
    for ligne in texte_q.splitlines():
        relations(ligne, f"Ex{k} Q{q} (grandeurs nommées)", val_)
ok(stats["nommees"] >= 25, f"grandeurs nommées : {stats['nommees']} relations relues")
for (k, q), val_ in VALEURS.items():
    for nom_ in val_:
        motif = {"ρ": r"\\rho(?!_)", "V": r"(?<![\\\w])V(?!_)", "m": r"(?<![\\\w])m(?![\w_])", "S": r"(?<![\\\w])S\b", "e": r"(?<![\\\w{])e(?![\w_])",
                 "V_1": r"V_1", "V_2": r"V_2"}.get(nom_, re.escape(nom_.replace("ρ_", "\\rho_{\\text{")) + r"\}\}")
        ok(re.search(r"\$[^$]*" + motif + r"[^$]*\$", question(k, q)) is not None, f"Ex{k} Q{q} : la grandeur {nom_} n’est pas écrite")


# chaque nombre écrit dans un exercice : une donnée, un résultat ou une conversion de l'exercice (avec son unité)
def permis(liste):
    si_, nus = set(), set()
    for v_, u_ in liste:
        nus.add(F(v_))
        if u_:
            fac, d = UNITES[u_]
            si_.add((F(v_) * fac, d))
    return si_, nus


CONVERSIONS = [(1, "mL"), (1, "cm3"), (1, "L"), (1000, "mL"), (1, "m3"), (1000, "L"), (10 ** 6, "cm3"), (1, "t"), (1000, "kg"), (1, "kg"), (1000, "g"),
               (1, "g"), (1, "gpcm3"), (1, "gpmL"), (1, "kgpL"), (1000, "kgpm3"), (1, "mm"), (F(1, 1000), "m"), (1, "km2"), (10 ** 6, "m2"), (1, "m"), (100, "cm"),
               (100, None), (1, None), (1000, None), (10 ** 6, None)]
NOMBRES = {
    1: [(V1, "mL"), (M1, "g"), (rho1, "gpmL"), (rho1, "g"), (M3, "mL"), (V2_L, "L"), (R2, "gpmL"), (v2, "mL"), (m2, "g"), (m2 / 1000, "kg"), (M3, "g"), (R3, "gpmL"), (v3, "mL"),
        (POT, "mL"), (v3 - POT, "mL"), (R2 * V2_L, "g"), (M3 * R3, None), (F(round(V1 / M1 * 100)) / 100, None)],
    2: [(M_cyl, "g"), (rho_m, "g"), (lu_avant, "mL"), (lu_apres, "mL"), (V_cyl, "mL"), (V_cyl, "cm3"), (rho_m, "gpcm3"), (rho_m * 10 ** 6, "g"), (rho_si, "kg"), (rho_si, "kgpm3"),
        (rho_m / 1000, "kgpm3"), (F(round(V_cyl / M_cyl * 100)) / 100, "gpcm3")]
       + [(v_, "kgpm3") for _, v_ in metaux] + [(abs(v_ - rho_si), "kgpm3") for n_, v_ in metaux if n_ in ("cuivre", "fer", "argent")],
    3: [(V_liq, "mL"), (liq["huile"] * V_liq, "g"), (liq["eau"] * V_liq, "g"), (rho3["perle bleue"] * 10, "gpcm3")]
       + [(r_, "gpmL") for r_ in liq.values()] + [(m_, "g") for _, m_, _ in objets] + [(v_, "cm3") for _, _, v_ in objets] + [(r_, "gpcm3") for r_ in rho3.values()],
    4: [(m_t, "t"), (m_t * 1000, "kg"), (rho_p, "kgpm3"), (rho_p, "kg"), (rho_mer_kgL, "kgpL"), (rho_mer, "kgpm3"), (rho_mer, "kg"), (e_mm, "mm"), (e_mm / 1000, "m"),
        (cuve, "m3"), (V4, "m3"), (S4, "m2"), (S4 / 10 ** 6, "km2"), (L_, "m"), (l_, "m"), (p_, "m"), (nap_a, "km"), (nap_b, "km"), ((n4 - 1) * cuve, "m3"),
        (n4 * cuve, "m3"), (reste, "m3"), (n4, None), (n4 - 1, None), (F(round(V4 / cuve * 100)) / 100, None), (m_t / rho_p, "m3"), (V4 / e_mm, "m2")],
}
def inventaire(zone, liste, ou):
    si_ok, nus_ok = permis(liste + CONVERSIONS)
    zone = re.sub(r"^\*[^*\n]+\*$", " ", zone, flags=re.M)                        # ligne de thème (relue plus haut)
    zone = re.sub(r"^(?:\d+\. |#### Question \d+ :)", " ", zone, flags=re.M)     # numéros des questions (relus plus haut)
    zone = re.sub(r"\[IMAGE_\d+\]|\{Collège\}", " ", zone)
    zone = re.sub(r"\$\$(.+?)\$\$", lambda m: "$" + m.group(1).replace("\n", " ") + "$", zone, flags=re.S)
    lus = 0
    for ligne in zone.splitlines():
        toks = jetons(ligne)
        for i_, t_ in enumerate(toks):
            if t_[0] != "num":
                continue
            v_, j_, d_, si = F(t_[1]), i_ + 1, None, F(t_[1])
            while j_ < len(toks) and toks[j_][0] == "unit":
                fac, dd = UNITES[toks[j_][1]]
                si, d_ = si * fac, dd if d_ is None else dim((d_, 1), (dd, 1))
                j_ += 1
            lus += 1
            ok(((si, d_) in si_ok) if d_ is not None else (v_ in nus_ok),
               f"{ou} : nombre inattendu « {' '.join(t[1] for t in toks[max(0, i_ - 3):j_ + 2])} » ({ligne.strip()[:70]}…)")
    return lus


for k in sorted(EN):
    lus_ = inventaire(EN[k] + CO[k], NOMBRES[k], f"Ex{k}")
    ok(lus_ >= 50, f"Ex{k} : {lus_} nombres relus")
rappel_ = boites(CORPS, "rappel")
ok(len(rappel_) == 1 and inventaire(rappel_[0], [], "rappel du cours") >= 15, "rappel du cours : nombres relus")
# indices des grandeurs : seulement ceux dont la valeur est connue
for (k, q), val_ in VALEURS.items():
    for lettre, ind in re.findall(r"(?<![\\\w])([VSme])_\{?(\w+)\}?", question(k, q)):
        ok(f"{lettre}_{ind}" in val_, f"Ex{k} Q{q} : grandeur {lettre}_{ind} inconnue")
# phrases dont les nombres ne sont pas dans une relation
m_b, v_b = next((m_, v_) for n_, m_, v_ in objets if n_ == "perle bleue")
ok(f"Contrôle rapide : ${court(m_b)}$ est plus petit que ${int(v_b)}$, donc le quotient est plus petit que $1$" in question(3, 2) and m_b < v_b, "Ex3 Q2 : contrôle rapide")
ok(f"$1$ m³ $= 1\\,000$ L, donc $1$ m³ d’eau de mer a une masse de ${fr(rho_mer_kgL, 3)} \\times 1\\,000 = {mille(rho_mer)}$ kg" in question(4, 1), "Ex4 Q1 : masse d’un mètre cube d’eau de mer")
ok(f"::: etape Vérifier avec {int(n4) - 1} puis {int(n4)} cuves\n${int(n4) - 1}$ cuves contiennent ${int(n4) - 1} \\times {int(cuve)} = {mille((n4 - 1) * cuve)}$ m³" in question(4, 4),
   "Ex4 Q4 : vérification avec n − 1 puis n cuves")
ok(f"Garder la partie entière du quotient, ${int(V4 // cuve)}$ cuves : elles ne contiennent que ${int(V4 // cuve)} \\times {int(cuve)}" in question(4, 4), "Ex4 Q4 : erreur fréquente")

# ---------------------------------------------------------------- 4. Forme de la page
from PIL import Image  # noqa: E402

EXAMEN = "Synthèse"
ok(len(INFO["titreSeo"]) <= 65, f"titreSeo trop long ({len(INFO['titreSeo'])})")
ok(140 <= len(INFO["description"]) <= 160, f"description : {len(INFO['description'])} caractères")
ok(all(re.search(r"\b4 exercices\b", INFO[c_]) for c_ in ("description", "chapo", "resume")), "nombre d'exercices annoncé")
ok(INFO["niveaux"] == ["Collège"] and INFO["theme"] == "4e · Masse volumique" and INFO.get("section") == "4e" and "chapitresLies" not in INFO and "anciennesAdresses" not in INFO, "niveau, thème et classe")
ok(ICI.parent.name == "exercices-corriges-physique-chimie" and INFO["slug"] == SLUG == "masse-volumique-4e" and INFO["titreCourt"] == "Masse volumique", "rubrique, adresse et titre court")
ok(INFO["titre"] == "Masse volumique : exercices corrigés (4e)" and "brevet" not in TEXTE.lower().replace("formules-physique-chimie-brevet", "").replace("du brevet](", ""), "titre ; pas de « brevet » avant la 3e")
ok(len(re.findall(r"^## Exercice \d+ : .* \{Collège\}$", CORPS, re.M)) == 4, "4 exercices de niveau Collège")
niveaux = re.findall(r"^\| (\d) \| [^|]+ \| ([^|]+) \|$", CORPS, re.M)
ok([k for k, _ in niveaux] == list("1234"), "tableau des exercices")
for k, niv in niveaux:
    ok(re.search(rf"^## Exercice {k} :.*\n\n\*[^*\n]*· {re.escape(niv.strip())} ·", CORPS, re.M) is not None, f"Ex{k} : niveau du tableau ≠ niveau de l'exercice")
titres_tab = re.findall(r"^\| (\d) \| ([^|]+) \| [^|]+ \|$", CORPS, re.M)
for k, th in titres_tab:
    ok(f"## Exercice {k} : {th.strip()} {{Collège}}" in CORPS, f"Ex{k} : thème du tableau ≠ titre")
ok([niv.strip() for _, niv in niveaux] == ["Facile", "Moyen", "Moyen", EXAMEN], f"niveaux : Facile, Moyen, Moyen, {EXAMEN}")
figs = INFO["figures"]
appels = [int(k) for k in re.findall(r"\[IMAGE_(\d+)\]", CORPS)]
ok(appels == list(range(1, len(figs))), f"appels d'images {appels} pour {len(figs)} figures")
ok(figs[-1].get("carte") and figs[-1]["nom"] == INFO["vignette"] and figs[-1]["alt"].startswith("Aperçu : "), "la carte doit être la dernière figure")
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
ok(CORPS.count("[CORRECTION]") == CORPS.count("[FIN_CORRECTION]") == 4 and all(l_ in ("[CORRECTION]", "[FIN_CORRECTION]") for l_ in re.findall(r"^.*\[(?:FIN_)?CORRECTION\].*$", CORPS, re.M)), "4 corrections repliées, marqueurs seuls sur leur ligne")
ok("«" not in CORPS and "»" not in CORPS, "pas de guillemets dans les exercices")
for chemin in INFO["liees"]:
    ok((FRONT / "contenu" / chemin / "formulaire.md").exists(), f"page liée introuvable : {chemin}")
for chemin in ("physique-chimie/masse-volumique-des-materiaux", "physique-chimie/formules-physique-chimie-brevet"):
    autre = (FRONT / "contenu" / chemin / "formulaire.md").read_text(encoding="utf-8")
    retour = json.loads(autre.split("\n---\n")[0].removeprefix("---\n"))
    ok(f"exercices-corriges-physique-chimie/{SLUG}" in retour.get("liees", []), f"lien retour absent : {chemin}")
    ok(f"/ressources-gratuites/exercices-corriges-physique-chimie/{SLUG}/" in autre.split("<!-- optitab:1 -->", 1)[1], f"lien dans le texte absent : {chemin}")
gen = (FRONT / "contenu" / "physique-chimie" / "masse-volumique-des-materiaux" / "generer.py").read_text(encoding="utf-8")
ok(f"exercices-corriges-physique-chimie/{SLUG}" in gen and f"/ressources-gratuites/exercices-corriges-physique-chimie/{SLUG}/" in gen and '"section": "chimie"' in gen,
   "le générateur du tableau des masses volumiques garde le lien retour et la partie")
ok("Pour revoir les bases de 5e, les [exercices corrigés sur les changements d’état](/ressources-gratuites/exercices-corriges-physique-chimie/"
   "changements-d-etat-5e/) montrent que la masse se conserve quand le volume change, par exemple quand l’eau gèle." in CORPS
   and "exercices-corriges-physique-chimie/changements-d-etat-5e" in INFO["liees"], "lien vers les exercices de 5e sur les changements d’état")
ok("quand l’eau gèle. Les [exercices corrigés sur la masse et le volume](/ressources-gratuites/exercices-corriges-physique-chimie/masse-et-volume-5e/) "
   "reprennent la lecture d’une éprouvette et la mesure d’un volume par déplacement d’eau." in CORPS
   and "exercices-corriges-physique-chimie/masse-et-volume-5e" in INFO["liees"], "lien vers les exercices de 5e sur la masse et le volume")
for lien in re.findall(r"\]\((/ressources-gratuites/[^)]*)\)", CORPS):
    ok(lien.endswith("/"), f"lien sans « / » final : {lien}")
    ok((FRONT / "contenu" / lien.removeprefix("/ressources-gratuites/").strip("/") / "formulaire.md").exists(), f"lien mort : {lien}")
# redirection de l'ancien chapitre « la masse volumique » de 4e (retraits.mjs)
retraits = (FRONT / "scripts" / "ressources" / "retraits.mjs").read_text(encoding="utf-8")
bloc_r = re.search(rf"'{SLUG}': \[(.*?)\]", retraits, re.S)
ok(bloc_r is not None and set(re.findall(r"'([^']+)'", bloc_r.group(1))) == {"4e/la-masse-volumique"}, "retraits.mjs : le chapitre 4e « la masse volumique » n’est pas redirigé vers la page")
ok(retraits.count("'4e/la-masse-volumique'") == 1, "retraits.mjs : 4e/la-masse-volumique cité plusieurs fois")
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
    ok(not re.search(r"(?<![\\A-Za-z])(imes|frac|dfrac|times|div|approx|text|rho|leqslant|geqslant)\b", f_), f"commande LaTeX sans antislash : {f_[:40]}")
# unités : jamais un résultat sans unité dans un encadré « résultat »
for k in sorted(CO):
    for r_ in boites(CO[k], "resultat"):
        for m in re.finditer(r"\$(\d[\d{},\\]*)\$(?!\s*(?:g/mL|g/cm³|kg/m³|mL|cm³|m³|m²|km²|kg|km|g|L|m|cuves)(?![\w/]))", r_):
            ok(False, f"Ex{k} : nombre sans unité dans un résultat ({m.group(1)})")
# valeurs identiques au tableau des masses volumiques du site
table = (FRONT / "contenu" / "physique-chimie" / "masse-volumique-des-materiaux" / "formulaire.md").read_text(encoding="utf-8")


def ligne_table(nom_):
    m_ = re.search(rf"^\| {nom_} \| ([\d\u202f\u00a0 ]+?)(?: à ([\d\u202f\u00a0 ]+?))? \|", table, re.M)
    ok(m_ is not None, f"tableau du site : {nom_} absent")
    if not m_:
        return (F(-1), F(-1))
    a__ = F(re.sub(r"\s", "", m_.group(1)))
    return a__, F(re.sub(r"\s", "", m_.group(2))) if m_.group(2) else a__


for n_, v_ in metaux:
    ok(ligne_table(n_) == (v_, v_), f"{n_} : {v_} kg/m³ ≠ tableau du site")
for nom_, r_ in (("lait", R2), ("miel", R3), ("eau de mer", rho_mer_kgL), ("huile d’olive", liq["huile"]), ("liège", rho3["bouchon de liège"])):
    lo, hi = ligne_table(nom_)
    ok(lo <= r_ * 1000 <= hi, f"{nom_} : {float(r_)} hors de la fourchette du site")
ok(ligne_table("acier") == (rho3["écrou en acier"] * 1000,) * 2, "écrou : masse volumique ≠ celle de l’acier du site")
# exemples de la FAQ : chaque calcul écrit (relu aussi par la partie 1)
faq = " ".join(r_ for _, r_ in INFO["faq"])
for ex_faq in ("Un objet de 100 g qui occupe 40 cm³ a une masse volumique de 100 ÷ 40 = 2,5 g/cm³", "50 mL d’un liquide de masse volumique 0,80 g/mL ont une masse de 0,80 × 50 = 40 g",
               "90 g d’un liquide de masse volumique 1,5 g/mL occupent 90 ÷ 1,5 = 60 mL", "1 g/cm³ = 1 000 kg/m³", "7,0 g/cm³ = 7 000 kg/m³", "1 g/cm³ = 1 g/mL = 1 kg/L",
               "l’objet occupe 42 − 30 = 12 mL, soit 12 cm³", "Un morceau de bois de 0,60 g/cm³ flotte sur l’eau", "un caillou de 2,6 g/cm³ coule"):
    ok(ex_faq in faq, f"FAQ : « {ex_faq} » absent")
ok(F("0.6") < 1 < F("2.6") and F(100, 40) == F("2.5") and F("0.8") * 50 == 40 and 90 / F("1.5") == 60, "FAQ : calculs")
# exemples de la FAQ : absents des exercices
for deja in ("2{,}5", "$40$", "0{,}80", "$90$", "$60$ mL", "7{,}0", "7\\,000", "$30$ mL", "$42$", "$12$", "0{,}60", "2{,}6"):
    ok(deja not in CORPS, f"exemple de la FAQ repris dans les exercices : {deja}")
# contextes et données : pas déjà dans les pages liées ni dans les autres exercices de physique-chimie
autres = [(FRONT / "contenu" / chemin / "formulaire.md").read_text(encoding="utf-8") for chemin in INFO["liees"]]
autres += [p_.read_text(encoding="utf-8") for p_ in (FRONT / "contenu" / "exercices-corriges-physique-chimie").glob("*/formulaire.md") if p_.parent.name != SLUG]
for autre in autres:
    for propre in ("sirop d’érable", "grenadine", "marée noire", "pétrolier", "Chloé", "Nathan", "Léa", "perle", "écrou", "cylindre de métal", "$178$", "$330$ g", "colonne de liquides"):
        ok(propre not in autre, f"contexte déjà présent dans une page voisine : {propre}")

print(f"{controles} contrôles ({stats['egalites']} égalités, {stats['arrondis']} arrondis, {stats['comparaisons']} comparaisons, "
      f"{stats['unites']} avec unités des deux côtés, {stats['symboles']} unités de grandeurs nommées, {stats['nommees']} relations entre grandeurs nommées), "
      f"{len(erreurs)} erreur(s)")
for e_ in erreurs[:40]:
    print("  ✗", e_)
sys.exit(1 if erreurs else 0)
