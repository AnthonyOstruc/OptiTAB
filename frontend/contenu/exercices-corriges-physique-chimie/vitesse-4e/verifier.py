# -*- coding: utf-8 -*-
"""Vérification de la page « Vitesse : exercices corrigés (4e et 3e) ».

    python -X utf8 contenu/exercices-corriges-physique-chimie/vitesse-4e/verifier.py

1. Chaque relation entre grandeurs écrite dans la page, la FAQ, les textes des
   images et les schémas (« = », « ≈ », « < », « > », « , soit ») est
   recalculée en fractions exactes, AVEC SES UNITÉS (m, km, s, min, h, m/s,
   km/h) ; une durée « 13 h 20 min » est lue comme 13 h + 20 min. Une égalité
   doit être exacte, un « ≈ » l'arrondi au dernier chiffre écrit, une
   comparaison vraie. Une grandeur nommée en tête de chaîne (d, t, v…) impose
   sa dimension ; dans chaque question, les grandeurs nommées reçoivent leur
   valeur et chaque relation qui les cite est recalculée.
2. Les données sont les mêmes dans les énoncés, dans figures.py et dans la
   réalité (vitesses vraisemblables, Douvres – cap Gris-Nez) ; chaque réponse
   est recalculée à partir des seules données lues dans l'énoncé (les trois
   phases du mouvement sont retrouvées à partir des écarts) ; chaque nombre
   écrit dans un exercice est une donnée, un résultat ou une conversion de
   cet exercice.
3. Les schémas sont fidèles : aiguille du chronomètre, sens de la course,
   mobiles côte à côte qui avancent ensemble, chronophotographie et règle à
   l'échelle, barres des distances, graphique distance-temps (points, lectures,
   triangles), carte de la Manche à l'échelle (ligne droite et trajectoire en S
   mesurée sur la courbe de Bézier, en mer), frise des heures, barres des
   durées, calculs en chaîne ; textes et descriptions des images exacts ; les
   images des énoncés ne donnent pas les réponses.
4. Référencement et forme de la page (4 exercices, « Type brevet » en
   dernier), redirection des anciens chapitres, lien retour, contextes absents
   des pages voisines et des chapitres du site.

Variables d'environnement (tests de mutation) : VT_TEXTE (autre texte), VT_FIGURES (autre dossier
de figures), VT_ARRET=1 (s'arrêter à la première faute).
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
TEXTE = Path(os.environ.get("VT_TEXTE", ICI / "formulaire.md")).read_text(encoding="utf-8")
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
        if os.environ.get("VT_ARRET"):          # tests de mutation : s'arrêter à la première faute
            print("ERREUR :", quoi)
            sys.exit(1)


sys.path.insert(0, str(Path(os.environ.get("VT_FIGURES", ICI / "figures"))))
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


LONG, DUREE, ZERO = (1, 0), (0, 1), (0, 0)
VIT = (1, -1)


def dim(*parts):
    return tuple(sum(p[i] * e for p, e in parts) for i in range(2))


UNITES = {"m": (F(1), LONG), "km": (F(1000), LONG), "s": (F(1), DUREE), "min": (F(60), DUREE), "h": (F(3600), DUREE),
          "mps": (F(1), VIT), "kmph": (F(1000, 3600), VIT)}


def norm(s):
    """Texte (LaTeX ou Unicode) → suite de nombres, unités, opérations et relations."""
    s = s.replace("$", " ")
    s = re.sub(r"\\(?:begin|end)\{aligned\}", " ", s).replace("&", " ").replace("\\\\", " ")
    s = re.sub(r"_\{\\(?:mathrm|text)\{([^{}]*)\}\}", lambda m: m.group(1).replace(" ", ""), s)   # v_{\text{moy}} → vmoy
    s = re.sub(r"_\{(\d+)\}", r"_\1", s)                                                           # M_{10} → M_10
    s = dfrac(s)
    s = re.sub(r"\\text\{\s*([^{}]*?)\s*\}", r" \1 ", s)
    s = re.sub(r"\\q?quad\b", " ; ", s)
    s = s.replace("{,}", ",")
    for _ in range(3):
        s = re.sub(r"(\d)\\,(\d{3})(?!\d)", r"\1\2", s)
        s = re.sub(r"(\d)[\u00a0\u202f\u2009 ](\d{3})(?![\d,])", r"\1\2", s)
    s = re.sub(r"(\d),(\d)", r"\1.\2", s)
    s = s.replace("km/h", " kmph ").replace("m/s", " mps ")
    s = re.sub(r"(?<![\d.])(\d+)/(\d+)\s+(h|min)\b", r" ( \1 / \2 ) \3 ", s)      # « 40/3 h » des textes d'images
    for a, b in (("\\times", "*"), ("\\div", "/"), ("\\approx", "≈"), ("\\leqslant", "≤"), ("\\geqslant", "≥"),
                 ("\\leq", "≤"), ("\\geq", "≥"), ("\\neq", "≠"), ("\\left", " "), ("\\right", " "),
                 ("×", "*"), ("÷", "/"), ("−", "-"), ("⩽", "≤"), ("⩾", "≥")):
        s = s.replace(a, b)
    s = re.sub(r"\\[,;:! ]", " ", s)
    s = s.replace("{", " ").replace("}", " ")
    s = re.sub(r"(?<![\d.])(\d+)\s+h\s+(\d+)\s+min\b", r" ( \1 h + \2 min ) ", s)   # une durée « 13 h 20 min »
    s = re.sub(r",\s*soit\s+environ\b", " ≈ ", s)
    s = re.sub(r",\s*soit\b", " = ", s)
    return s


TOK = re.compile(r"(\d+(?:\.\d+)?)|([A-Za-zÀ-ÖØ-öø-ÿ][A-Za-z0-9À-ÖØ-öø-ÿ_’']*)|(≈|≤|≥|≠|=|<|>)|([-+*/()])|(\S)")


def nombre_lu(n):
    """(valeur exacte, pas du dernier chiffre écrit)."""
    d = len(n.split(".")[1]) if "." in n else 0
    return F(n), F(1, 10 ** d)


def jetons(s):
    res = []
    for m in TOK.finditer(norm(s)):
        n, mot, rel, op, autre = m.groups()
        if n:
            v, pas = nombre_lu(n)
            res.append(("num", (v, pas, n)))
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
    return " ".join(t[1][2] if t[0] == "num" else str(t[1]) for t in run)


class Grandeur:
    def __init__(self, si, brut, d):
        self.si, self.brut, self.d = si, brut, d


def evaluer(toks, valeurs=None):
    """expr := terme (± terme)* ; terme := facteur (× ou ÷ facteur)* ;
    facteur := −facteur | (expr) [unité] | nombre [unité] | grandeur nommée dont la valeur est connue."""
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
            if g.d is not None:
                raise ValueError("deux unités")
            fac, d = UNITES[prendre()[1]]
            g = Grandeur(g.si * fac, g.brut, d)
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
            if (g.d is None) != (h.d is None):
                raise ValueError("somme d’un nombre et d’une grandeur")
            s = 1 if op == "+" else -1
            g = Grandeur(g.si + s * h.si, g.brut + s * h.brut, g.d)
        return g

    g = expr()
    if pos[0] != len(toks):
        raise ValueError("reste")
    return g


NUMERIQUE = ("num", "unit", "op")


def cote_rel(toks, i, sens, valeurs=None):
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


SYMB_DIM = {"d": LONG, "d_2": LONG, "t": DUREE, "t_2": DUREE, "t'": DUREE, "v": VIT, "v_1": VIT, "v_2": VIT, "vmoy": VIT}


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
        rg, g = cote_rel(toks, i, -1, valeurs)
        rd, d = cote_rel(toks, i, +1, valeurs)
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
        if g.d is not None and d.d is not None:
            stats["unites"] += 1
            ok(g.d == d.d, f"unités incompatibles, {lien}")
            a, b = g.si, d.si
            unite_d = [t[1] for t in rd if t[0] == "unit"]
            fac = UNITES[unite_d[-1]][0] if unite_d else F(1)
        else:
            a, b, fac = g.brut, d.brut, F(1)     # un calcul sans unité : les nombres, dans l'unité de l'autre côté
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
ok(stats["egalites"] >= 110 and stats["arrondis"] >= 8 and stats["comparaisons"] >= 4 and stats["unites"] >= 25 and stats["symboles"] >= 30,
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


NB = r"(\d+(?:\{,\}\d+)?)"


def lire(k, motif, quoi, ou=None):
    m = re.search(motif, EN[k] if ou is None else ou)
    ok(m is not None, f"Ex{k} : donnée introuvable ({quoi})")
    if not m:
        return F(-1)
    return F(m.group(1).replace("{,}", "."))


def fr(x, d=None):
    """Nombre écrit comme dans la page : 2\\,700 ; 10{,}8 ; avec d décimales si d est donné."""
    x = F(x)
    if d is None:
        q = Decimal(x.numerator) / Decimal(x.denominator)
        ok(q * 10 ** 6 == int(q * 10 ** 6), f"nombre non décimal écrit sans arrondi : {float(x)}")
        s = format(q.normalize(), "f")
    else:
        s = str((Decimal(x.numerator) / Decimal(x.denominator)).quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP))
    ent, _, frac = s.partition(".")
    g = []
    while len(ent) > 3 and ent.isdigit():
        g.insert(0, ent[-3:])
        ent = ent[:-3]
    ent = "\\,".join([ent] + g)
    return ent + ("{,}" + frac if frac else "")


def arr(x, d):
    """Valeur arrondie à d décimales (demi vers le haut), comme dans la page."""
    x = F(x)
    return F((Decimal(x.numerator) / Decimal(x.denominator)).quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP))


def hmin(x_h):
    """Durée en heures → (heures, minutes) entières."""
    tot = F(x_h) * 60
    ok(tot.denominator == 1, f"durée qui ne tombe pas sur une minute : {float(x_h)} h")
    return int(tot) // 60, int(tot) % 60


def M(i):
    return f"M_{{{i}}}" if i >= 10 else f"M_{i}"


# Exercice 1 : le cross
tours = lire(1, r"Élise fait \$" + NB + r"\$ tours", "nombre de tours")
boucle = lire(1, r"tours d’une boucle de \$" + NB + r"\$ m\.", "longueur de la boucle")
duree1 = lire(1, r"Son chronomètre indique \$" + NB + r"\$ min quand elle franchit la ligne d’arrivée", "durée de la course")
v_amie = lire(1, r"fait le même parcours à la vitesse moyenne de \$" + NB + r"\$ km/h\.", "vitesse de Maëlle")
ok((tours, boucle, duree1, v_amie) == (FIG.EX1_TOURS, FIG.EX1_BOUCLE_M, FIG.EX1_DUREE_MIN, FIG.EX1_V_AMIE_KMH), "Ex1 : données ≠ figures.py")
d1 = tours * boucle
t1 = duree1 * 60
v1 = d1 / t1
v1k = v1 * F(36, 10)
t_amie = d1 / 1000 / v_amie
t_amie_min = t_amie * 60
avance = t_amie_min - duree1
ok((d1, t1, v1, v1k, t_amie_min) == (FIG.EX1_D_M, FIG.EX1_T_S, FIG.EX1_V, FIG.EX1_V_KMH, FIG.EX1_T_AMIE_MIN), "Ex1 : calculs de figures.py ≠ calculs refaits")
ok(resultat(1, 1) == "Pendant le dernier tour, Élise est immobile par rapport à son professeur et en mouvement par rapport à la ligne d’arrivée : "
   "le mouvement dépend de l’objet de référence choisi.", "Ex1 Q1 : résultat")
ok(f"leur écart change de ${fr(boucle)} - {fr(boucle)} = 0$ m" in question(1, 1), "Ex1 Q1 : erreur fréquente (un tour chacun)")
ok(resultat(1, 2) == f"Élise parcourt ${fr(d1)}$ m en ${fr(t1)}$ s : sa vitesse moyenne est de ${fr(v1)}$ m/s.", "Ex1 Q2 : résultat")
ok(f"$\\dfrac{{{fr(boucle)}}}{{{fr(t1)}}} = {fr(boucle / t1)}$ m/s" in question(1, 2) and "les trois tours" in question(1, 2) and tours == 3, "Ex1 Q2 : erreur fréquente")
ok(resultat(1, 3) == f"La vitesse moyenne d’Élise est de ${fr(v1k)}$ km/h.", "Ex1 Q3 : résultat")
ok(f"$\\dfrac{{{fr(v1)}}}{{3{{,}}6}} \\approx {fr(v1 / F(36, 10), 2)}$ km/h, moins vite qu’un enfant qui marche" in question(1, 3) and v1 / F(36, 10) < 3,
   "Ex1 Q3 : erreur fréquente (plus lent qu’un enfant qui marche)")
ok(resultat(1, 4) == f"Maëlle court pendant ${fr(t_amie_min)}$ min. Élise arrive la première, avec ${fr(avance)}$ min d’avance." and avance > 0 and v1k > v_amie,
   "Ex1 Q4 : résultat")
ok(f"Lire ${fr(t_amie, 1)}$ h comme ${fr(t_amie * 100)}$ min, puis annoncer ${fr(t_amie * 100)} - {fr(duree1)} = {fr(t_amie * 100 - duree1)}$ min d’avance" in question(1, 4),
   "Ex1 Q4 : erreur fréquente (une heure de 100 minutes)")
ok(f"t = {fr(t_amie)} \\times 60\\ \\text{{min}} = {fr(t_amie_min)}\\ \\text{{min}}" in question(1, 4), "Ex1 Q4 : conversion en minutes")
ok(F(2) <= v1 <= F(5), f"Ex1 : vitesse invraisemblable pour une collégienne au cross ({float(v1)} m/s)")
ok(F(7) <= v_amie <= F(14), "Ex1 : vitesse de Maëlle invraisemblable")
# Exercice 2 : la voiture radiocommandée
dt = lire(2, r"la position de l’avant de la voiture toutes les \$" + NB + r"\$ s", "intervalle de temps")
lignes_pos = re.findall(r"^\| Position \|(.*)\|$", EN[2], re.M)
lignes_d = re.findall(r"^\| Distance \(m\) \|(.*)\|$", EN[2], re.M)
noms_pos = [int(x) for l_ in lignes_pos for x in re.findall(r"\$M_\{?(\d+)\}?\$", l_)]
pos = [F(x.replace("{,}", ".")) for l_ in lignes_d for x in re.findall(r"\$(\d+(?:\{,\}\d+)?)\$", l_)]
ok(len(lignes_pos) == len(lignes_d) == 2 and noms_pos == list(range(11)) and len(pos) == 11, "Ex2 : tableau des positions M0 à M10")
ok(pos == FIG.EX2_POS and dt == FIG.EX2_DT, "Ex2 : données ≠ figures.py")
n_pos = len(pos)
ec = [b - a for a, b in zip(pos, pos[1:])]
ok(ec == FIG.EX2_ECARTS, "Ex2 : écarts de figures.py ≠ écarts recalculés")
egales = [(i, j) for i in range(len(ec)) for j in range(i + 2, len(ec) + 1) if len(set(ec[i:j])) == 1]
pa, pb = max(egales, key=lambda p: p[1] - p[0]) if egales else (0, 0)
ok(all(ec[i] < ec[i + 1] for i in range(pa)) and all(ec[i] > ec[i + 1] for i in range(pb - 1, len(ec) - 1)) and 0 < pa < pb < len(ec),
   "Ex2 : écarts croissants, puis égaux, puis décroissants")
ok(FIG.EX2_PHASES == (("accéléré", 0, pa), ("uniforme", pa, pb), ("ralenti", pb, len(ec))), "Ex2 : phases de figures.py ≠ phases retrouvées")
v_unif = ec[pa] / dt
duree2 = dt * (n_pos - 1)
vmoy2 = pos[-1] / duree2
ok((v_unif, duree2, vmoy2) == (FIG.EX2_V_UNIF, FIG.EX2_DUREE, FIG.EX2_V_MOY), "Ex2 : calculs de figures.py ≠ calculs refaits")
ok(resultat(2, 1) == "Les positions sont repérées dans le référentiel terrestre (le sol de la cour), et la trajectoire de la voiture est rectiligne.", "Ex2 Q1 : résultat")
ok(f"la voiture parcourt ${fr(ec[0])} - 0 = {fr(ec[0])}$ m pendant le premier intervalle et ${fr(pos[4], 1)} - {fr(pos[3], 1)} = {fr(ec[3])}$ m pendant le quatrième" in question(2, 1)
   and ec[0] != ec[3], "Ex2 Q1 : erreur fréquente (rectiligne n’est pas uniforme)")
ok(resultat(2, 2) == f"Le mouvement est accéléré de ${M(0)}$ à ${M(pa)}$, uniforme de ${M(pa)}$ à ${M(pb)}$, puis ralenti de ${M(pb)}$ à ${M(n_pos - 1)}$.", "Ex2 Q2 : résultat")
lignes_tab = re.findall(r"^\| (\$M.*) \|$", question(2, 2), re.M)
attendu_tab = [" | ".join([", ".join(f"${M(i)}{M(i + 1)}$" for i in range(a_, b_)),
                           ("$" + fr(ec[a_]) + "$ m à chaque fois") if len(set(ec[a_:b_])) == 1 else " ; ".join(f"${fr(ec[i])}$ m" for i in range(a_, b_))])
               for _, a_, b_ in FIG.EX2_PHASES]
ok(lignes_tab == attendu_tab, f"Ex2 Q2 : tableau des distances parcourues ({lignes_tab[:1]})")
ok(f"par exemple ${M(3)}{M(4)} = {fr(pos[4], 1)} - {fr(pos[3], 1)} = {fr(ec[3])}$ m" in question(2, 2), "Ex2 Q2 : exemple de calcul d’écart")
for (nom_, a_, b_), mot in zip(FIG.EX2_PHASES, ("les distances augmentent", "elles sont égales", "elles diminuent")):
    ok(f"- de ${M(a_)}$ à ${M(b_)}$, {mot}" in question(2, 2), f"Ex2 Q2 : phase {nom_}")
ok(f"elles augmentent jusqu’au bout (${fr(pos[8], 1)}$ m, puis ${fr(pos[9], 1)}$ m, puis ${fr(pos[10], 1)}$ m)" in question(2, 2)
   and f"${fr(pos[9], 1)} - {fr(pos[8], 1)} = {fr(ec[8])}$ m, puis ${fr(pos[10], 1)} - {fr(pos[9], 1)} = {fr(ec[9])}$ m" in question(2, 2), "Ex2 Q2 : erreur fréquente")
ok(resultat(2, 3) == f"Pendant la phase uniforme, la voiture roule à ${fr(v_unif)}$ m/s, soit ${fr(v_unif * F(36, 10))}$ km/h.", "Ex2 Q3 : résultat")
ok(f"La voiture parcourt ${fr(ec[pa])}$ m en ${fr(dt)}$ s" in question(2, 3) and f"De ${M(pa)}$ à ${M(pb)}$, il y a ${pb - pa}$ intervalles" in question(2, 3)
   and f"\\dfrac{{{fr(pos[pb], 1)} - {fr(pos[pa], 1)}}}{{{pb - pa} \\times {fr(dt)}}}" in question(2, 3), "Ex2 Q3 : calcul sur un intervalle et sur toute la phase")
ok(f"Prendre $1$ s pour la durée d’un intervalle : $\\dfrac{{{fr(ec[pa])}}}{{1}} = {fr(ec[pa])}$ m/s, deux fois trop peu" in question(2, 3) and dt == F(1, 2),
   "Ex2 Q3 : erreur fréquente (deux fois trop peu)")
ok(resultat(2, 4) == f"La vitesse moyenne de la voiture est de ${fr(vmoy2)}$ m/s. Elle est plus petite que ${fr(v_unif)}$ m/s, "
   "car la voiture est plus lente au démarrage et au freinage." and vmoy2 < v_unif, "Ex2 Q4 : résultat")
ok(f"La voiture va de ${M(0)}$ à ${M(n_pos - 1)}$ : $d = {fr(pos[-1])}$ m. Entre ces deux positions, il y a ${n_pos - 1}$ intervalles" in question(2, 4)
   and f"Compter ${n_pos}$ intervalles parce qu’il y a ${n_pos}$ positions : ${n_pos} \\times {fr(dt)} = {fr(n_pos * dt)}$ s" in question(2, 4)
   and f"il n’y a que ${n_pos - 1}$ intervalles, soit ${fr(duree2, 1)}$ s" in question(2, 4), "Ex2 Q4 : nombre d’intervalles")
ok(f"chacun des ${n_pos - 1}$ intervalles de ${fr(dt)}$ s" in EN[2], "Ex2 : nombre d’intervalles de l’énoncé")
ok(F(1, 2) <= v_unif <= F(5) and F(3) <= pos[-1] <= F(15), "Ex2 : voiture radiocommandée invraisemblable")
# Exercice 3 : la sortie en rollers (données lues sur le graphique)
(m0, k0), (m1, k1), (m2, k2), (m3, k3) = (tuple(map(F, p_)) for p_ in FIG.EX3_POINTS)
ok((m0, k0) == (0, 0) and k1 == k2 and m3 == 60 and m0 < m1 < m2 < m3 and k2 < k3, "Ex3 : départ à l’origine, une pause, fin à 60 min")
v31 = (k1 - k0) / ((m1 - m0) / 60)
v32 = (k3 - k2) / ((m3 - m2) / 60)
v3m = k3 / (m3 / 60)
ok((v31, v32, v3m) == (FIG.EX3_V1, FIG.EX3_V2, FIG.EX3_V_MOY), "Ex3 : calculs de figures.py ≠ calculs refaits")
ok(resultat(3, 1) == f"Au bout de ${fr(m1)}$ min, Mathis a parcouru ${fr(k1)}$ km. Entre ${fr(m1)}$ min et ${fr(m2)}$ min, il est arrêté : il fait une pause de ${fr(m2 - m1)}$ min.",
   "Ex3 Q1 : résultat")
ok(f"Quelle distance Mathis a-t-il parcourue au bout de ${fr(m1)}$ min ? Que se passe-t-il entre ${fr(m1)}$ et ${fr(m2)}$ min ?" in EN[3]
   and f"pendant les ${fr(m1)}$ premières minutes" in EN[3] and f"entre ${fr(m2)}$ et ${fr(m3)}$ min" in EN[3], "Ex3 : instants des questions ≠ graphique")
ok(f"il parcourt ${fr(k2)} - {fr(k1)} = 0$ km, sa vitesse est nulle" in question(3, 1), "Ex3 Q1 : erreur fréquente")
ok(resultat(3, 2) == f"Pendant la première partie (${fr(m1)}$ min), la vitesse moyenne de Mathis est de ${fr(v31)}$ km/h.", "Ex3 Q2 : résultat")
ok(f"$\\dfrac{{{fr(k1)}}}{{{fr(m1)}}} = {fr(k1 / m1)}$, qui est une vitesse en kilomètres par **minute**" in question(3, 2)
   and f"${fr(k1 / m1)} \\times 60 = {fr(v31)}$ km/h" in question(3, 2), "Ex3 Q2 : erreur fréquente")
ok(f"En $1$ h, c’est-à-dire ${fr(60 / m1)}$ fois ${fr(m1)}$ min, Mathis parcourrait à cette vitesse ${fr(60 / m1)} \\times {fr(k1)} = {fr(v31)}$ km" in question(3, 2),
   "Ex3 Q2 : vérification")
ok(resultat(3, 3) == f"Entre ${fr(m2)}$ min et ${fr(m3)}$ min, la vitesse moyenne de Mathis est de ${fr(v32)}$ km/h. Il va plus vite dans la première partie, "
   "où la ligne du graphique est plus pentue." and v31 > v32, "Ex3 Q3 : résultat")
ok(f"${fr(k1)}$ km en ${fr(m1)}$ min, contre ${fr(k3 - k2)}$ km en ${fr(m3 - m2)}$ min" in question(3, 3), "Ex3 Q3 : comparaison des pentes")
ok(f"$\\dfrac{{{fr(k3)}}}{{{fr((m3 - m2) / 60)}}} = {fr(k3 / ((m3 - m2) / 60))}$ km/h" in question(3, 3)
   and f"Les ${fr(k1)}$ premiers kilomètres ont été parcourus avant : il faut ${fr(k3)} - {fr(k2)} = {fr(k3 - k2)}$ km" in question(3, 3), "Ex3 Q3 : erreur fréquente")
ok(resultat(3, 4) == f"Sur toute la sortie, pause comprise, la vitesse moyenne de Mathis est de ${fr(v3m)}$ km/h. Ce n’est pas la moyenne des vitesses des questions 2 et 3 : "
   "elle est plus petite que chacune d’elles, à cause de la pause." and v3m < min(v31, v32), "Ex3 Q4 : résultat")
ok(f"$\\dfrac{{{fr(v31)} + {fr(v32)}}}{{2}} = {fr((v31 + v32) / 2)}$ km/h" in question(3, 4) and (v31 + v32) / 2 != v3m
   and f"donne le même poids à ${fr(m1 - m0)}$ min et à ${fr(m3 - m2)}$ min de roller" in question(3, 4), "Ex3 Q4 : erreur fréquente")
ok(F(8) <= v32 < v31 <= F(20), "Ex3 : vitesses de roller invraisemblables")
# Exercice 4 : la traversée de la Manche
d_droite = lire(4, r"Douvres et le cap Gris-Nez sont distants de \$" + NB + r"\$ km\.", "distance en ligne droite")
d_traj = lire(4, r"son trajet forme un S et mesure \$" + NB + r"\$ km\.", "longueur de la trajectoire")
hh = re.search(r"Manon part de Douvres à \$(\d+)\$ h \$(\d\d)\$ et touche la côte française à \$(\d+)\$ h \$(\d\d)\$, le même jour\.", EN[4])
ok(hh is not None, "Ex4 : heures de départ et d’arrivée")
dep, arr_ = ((int(hh.group(1)), int(hh.group(2))), (int(hh.group(3)), int(hh.group(4)))) if hh else ((0, 0), (0, 0))
ok((d_droite, d_traj, dep, arr_) == (FIG.EX4_D_DROITE, FIG.EX4_D_TRAJ, FIG.EX4_DEPART, FIG.EX4_ARRIVEE), "Ex4 : données ≠ figures.py")
T4 = F(arr_[0] - dep[0]) + F(arr_[1] - dep[1], 60)
v4 = d_traj / T4
v4ms = v4 / F(36, 10)
t4d = d_droite / v4
perte = T4 - t4d
ok((T4, v4, v4ms, t4d, perte) == (FIG.EX4_T_H, FIG.EX4_V_KMH, FIG.EX4_V_MS, FIG.EX4_T_DROITE, FIG.EX4_PERTE_H), "Ex4 : calculs de figures.py ≠ calculs refaits")
h4, mn4 = hmin(T4)
hp, mp = hmin(perte)
ok(resultat(4, 1) == "Manon est immobile par rapport au bateau pilote et en mouvement par rapport à la côte. Dans le référentiel terrestre, sa trajectoire est curviligne.",
   "Ex4 Q1 : résultat")
ok(f"une droite de ${fr(d_droite)}$ km" in question(4, 1) and f"il mesure ${fr(d_traj)}$ km : c’est ${fr(d_traj)} - {fr(d_droite)} = {fr(d_traj - d_droite)}$ km de plus" in question(4, 1),
   "Ex4 Q1 : erreur fréquente")
ok(resultat(4, 2) == f"La traversée dure ${h4}$ h ${mn4}$ min, soit exactement $\\dfrac{{{T4.numerator}}}{{{T4.denominator}}}$ h, environ ${fr(T4, 1)}$ h.", "Ex4 Q2 : résultat")
ok(f"t = {arr_[0]}\\ \\text{{h}}\\ {arr_[1]}\\ \\text{{min}} - {dep[0]}\\ \\text{{h}} = {h4}\\ \\text{{h}}\\ {mn4}\\ \\text{{min}}" in question(4, 2) and dep[1] == 0,
   "Ex4 Q2 : durée en heures et minutes")
ok(f"t = {h4} + \\dfrac{{1}}{{3}} = \\dfrac{{{T4.numerator}}}{{{T4.denominator}}}\\ \\text{{h}} \\approx {fr(T4, 1)}\\ \\text{{h}}" in question(4, 2) and T4 - h4 == F(1, 3),
   "Ex4 Q2 : conversion en heures")
ok(f"Écrire ${fr(h4 + F(mn4, 100), 1)}$ h pour ${h4}$ h ${mn4}$ min" in question(4, 2) and f"donc $t \\approx {fr(T4, 1)}$ h, et non ${fr(h4 + F(mn4, 100), 1)}$ h" in question(4, 2),
   "Ex4 Q2 : erreur fréquente (20 min ne font pas 0,2 h)")
ok(resultat(4, 3) == f"La vitesse moyenne de Manon sur sa trajectoire est de ${fr(v4)}$ km/h, soit environ ${fr(v4ms, 2)}$ m/s.", "Ex4 Q3 : résultat")
ok(f"v = {fr(d_traj)} \\div \\dfrac{{{T4.numerator}}}{{{T4.denominator}}} = {fr(d_traj)} \\times \\dfrac{{{T4.denominator}}}{{{T4.numerator}}} = {fr(v4)}\\ \\text{{km/h}}" in question(4, 3),
   "Ex4 Q3 : division par une fraction")
ok(f"Prendre la distance en ligne droite : ${fr(d_droite)} \\times \\dfrac{{{T4.denominator}}}{{{T4.numerator}}} \\approx {fr(d_droite / T4, 1)}$ km/h" in question(4, 3),
   "Ex4 Q3 : erreur fréquente")
ok(resultat(4, 4) == f"En ligne droite, la traversée aurait duré ${fr(t4d)}$ h : les courants ont fait perdre ${hp}$ h ${mp}$ min à Manon.", "Ex4 Q4 : résultat")
ok(f"t' = \\dfrac{{{fr(d_droite)}}}{{{fr(v4)}}} = {fr(t4d)}\\ \\text{{h}}" in question(4, 4)
   and f"{h4}\\ \\text{{h}}\\ {mn4}\\ \\text{{min}} - {fr(t4d)}\\ \\text{{h}} = {hp}\\ \\text{{h}}\\ {mp}\\ \\text{{min}}" in question(4, 4), "Ex4 Q4 : étapes")
fr_ = arr(T4, 1) - t4d          # 13,3 − 10 = 3,3 h, lu à tort 3 h 30 min
ok(f"lire ${fr(arr(T4, 1))} - {fr(t4d)} = {fr(fr_)}$ h comme ${int(fr_)}$ h ${int(round((fr_ - int(fr_)) * 100))}$ min" in question(4, 4)
   and f"$\\dfrac{{{T4.numerator}}}{{{T4.denominator}}} - {fr(t4d)} = \\dfrac{{{perte.numerator}}}{{{perte.denominator}}}$ h, soit ${hp}$ h ${mp}$ min" in question(4, 4),
   "Ex4 Q4 : erreur fréquente (3,3 h ne font pas 3 h 30 min)")
ok(F(5, 2) <= v4 <= F(9, 2) and F(9) <= T4 <= F(20), "Ex4 : vitesse ou durée de traversée invraisemblable")
# Douvres (Shakespeare Beach) – cap Gris-Nez : distance et direction réelles
LAT_D, LON_D, LAT_G, LON_G = 51.1120, 1.2905, 50.8697, 1.5838
nord = (LAT_G - LAT_D) * 111.19
est = (LON_G - LON_D) * 111.19 * math.cos(math.radians((LAT_D + LAT_G) / 2))
ok(abs(math.hypot(nord, est) - float(d_droite)) / float(d_droite) < 0.04, f"Ex4 : Douvres – cap Gris-Nez = {math.hypot(nord, est):.1f} km en réalité")
ok(abs(math.degrees(math.atan2(nord, est)) - FIG.EX4_CAP_ANGLE) < 1.5, f"Ex4 : direction de la carte ≠ réalité ({math.degrees(math.atan2(nord, est)):.1f}°)")
ok(F(4, 3) == d_traj / d_droite, "Ex4 : trajectoire de 44 km pour 33 km en ligne droite")


# grandeurs nommées : leur valeur dans chaque question, relue dans chaque relation qui les cite
def G(v, u=None):
    if u is None:
        return Grandeur(F(v), F(v), None)
    fac, d = UNITES[u]
    return Grandeur(F(v) * fac, F(v), d)


VALEURS = {
    (1, 1): {},
    (1, 2): {"d": G(d1, "m"), "t": G(t1, "s"), "v": G(v1, "mps")},
    (1, 3): {"v": G(v1k, "kmph")},
    (1, 4): {"d": G(d1 / 1000, "km"), "v": G(v_amie, "kmph"), "t": G(t_amie, "h")},
    (2, 1): {},
    (2, 2): {},
    (2, 3): {},
    (2, 4): {"d": G(pos[-1], "m"), "t": G(duree2, "s"), "vmoy": G(vmoy2, "mps")},
    (3, 1): {"t": G(m1, "min"), "d": G(k1, "km")},
    (3, 2): {"t": G(F(m1, 60), "h"), "d": G(k1, "km"), "v_1": G(v31, "kmph")},
    (3, 3): {"d_2": G(k3 - k2, "km")},
    (3, 4): {"d": G(k3, "km"), "t": G(F(m3, 60), "h"), "vmoy": G(v3m, "kmph")},
    (4, 1): {},
    (4, 2): {"t": G(T4, "h")},
    (4, 3): {},
    (4, 4): {"t'": G(t4d, "h"), "t": G(T4, "h")},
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


CONVERSIONS = [(1, "h"), (60, "min"), (3600, "s"), (1, "min"), (60, "s"), (60, None), (3600, None), (F("3.6"), None), (1, "mps"), (F("3.6"), "kmph"),
               (1, "km"), (1000, "m"), (3600, "m"), (F("3.6"), "km"), (1, None)]
NOMBRES = {
    1: [(tours, None), (boucle, "m"), (duree1, "min"), (v_amie, "kmph"), (d1, "m"), (t1, "s"), (v1, "mps"), (v1k, "kmph"), (d1 / 1000, "km"),
        (t_amie, "h"), (t_amie_min, "min"), (avance, "min"), (duree1, None), (boucle, None), (d1, None), (t1, None), (v1, None), (t_amie, None),
        (v1 * 3600, "m"), (v1 * 3600 / 1000, "km"), (0, "m"), (boucle / t1, "mps"), (arr(v1 / F(36, 10), 2), "kmph"), (t_amie * 100, "min"),
        (t_amie * 100 - duree1, "min"), (100, None), (t_amie_min, None), (v1k, None), (v_amie, None)],
    2: [(dt, "s"), (dt, None), (n_pos - 1, None), (n_pos, None), (len(FIG.EX2_PHASES), None), (pb - pa, None), (v_unif, "mps"), (v_unif, None),
        (v_unif * F(36, 10), "kmph"), (pos[pb] - pos[pa], None), ((pb - pa) * dt, None), (duree2, "s"), (vmoy2, "mps"), (n_pos * dt, "s"),
        (arr(pos[-1] / (n_pos * dt), 2), "mps"), (ec[pa], "mps"), (1, "s"), (0, None)]
       + [(p_, "m") for p_ in pos] + [(p_, None) for p_ in pos] + [(e_, "m") for e_ in ec] + [(e_, None) for e_ in ec] + [(i, None) for i in range(n_pos)],
    3: [(m1, "min"), (m2, "min"), (m3, "min"), (m1, None), (m2, None), (m3, None), (k1, "km"), (k3, "km"), (k1, None), (k3, None),
        (m2 - m1, "min"), (m2 - m1, None), (0, "km"), (F(m1, 60), "h"), (v31, "kmph"), (v32, "kmph"), (v3m, "kmph"), (k3 - k2, "km"), (k3 - k2, None),
        (m3 - m2, "min"), (F(m3 - m2, 60), "h"), (F(m3 - m2, 60), None), (k1 / m1, None), (v31, None), (v32, None), (60 / m1, None),
        (k3 / ((m3 - m2) / 60), "kmph"), ((v31 + v32) / 2, "kmph"), (m3 / 60, "h"), (m3 / 60, None), (k3, None), (v31, "km"), (k3 - k2, "km"), (2, None)],
    4: [(d_droite, "km"), (d_traj, "km"), (dep[0], "h"), (dep[1], None), (arr_[0], "h"), (arr_[1], None), (d_droite, None), (d_traj, None),
        (T4, "h"), (h4, "h"), (mn4, "min"), (mn4, None), (F(mn4, 60), "h"), (F(1, 3), "h"), (h4, None), (T4.numerator, None), (T4.denominator, None),
        (v4, "kmph"), (v4, None), (v4ms, "mps"), (t4d, "h"), (t4d, None), (hp, "h"), (mp, "min"), (perte.numerator, None), (perte.denominator, None),
        (F(1, 3), None), (F("0.33"), "h"), (fr_, "h"), (fr_, None), (F("13.2"), "h"), (F("13.2"), None), (F("13.3"), "h"), (F("13.3"), None),
        (int(fr_), "h"), (int(round((fr_ - int(fr_)) * 100)), "min"), (d_traj - d_droite, "km"), (arr(d_droite / T4, 1), "kmph"), (arr(v4ms, 2), "mps")],
}


def inventaire(zone, liste, ou):
    si_ok, nus_ok = permis(liste + CONVERSIONS)
    zone = re.sub(r"^\*[^*\n]+\*$", " ", zone, flags=re.M)                        # ligne de thème (relue plus loin)
    zone = re.sub(r"^(?:\d+\. |#### Question \d+ :)", " ", zone, flags=re.M)     # numéros des questions (relus plus loin)
    zone = re.sub(r"\[IMAGE_\d+\]|\{Collège\}", " ", zone)
    zone = re.sub(r"\$M_\{?\d+\}?(?:M_\{?\d+\}?)?\$", " ", zone)                    # noms des positions M0 à M10 (relus à part)
    zone = re.sub(r"\$[tvd]_[12]\$|questions 2 et 3", " ", zone)
    lus = 0
    for ligne in une_ligne(zone).splitlines():
        toks = jetons(ligne)
        for i_, t_ in enumerate(toks):
            if t_[0] != "num" or (i_ and toks[i_ - 1][0] == "autre" and toks[i_ - 1][1].endswith("_")):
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
    ok(lus_ >= 45, f"Ex{k} : {lus_} nombres relus")
rappel_ = boites(CORPS, "rappel")
ok(len(rappel_) == 1 and inventaire(rappel_[0], [], "rappel du cours") >= 5, "rappel du cours : nombres relus")
ok("Exprimer la vitesse moyenne d’Élise en km/h." in EN[1] and "questions 2 et 3" in EN[3] and "questions 2 et 3" in resultat(3, 4), "renvois aux questions")
# grandeurs écrites dans les corrigés : seulement celles dont la dimension est connue
for k in sorted(CO):
    for g_, ind in re.findall(r"(?<![\\\w{])([dtv])(_\{\\text\{moy\}\}|_\d|')?\s*=", CO[k]):
        ok(g_ + ("moy" if "moy" in ind else ind) in SYMB_DIM, f"Ex{k} : grandeur inconnue {g_}{ind}")
# toute grandeur à indice écrite (dans une fraction aussi) : une grandeur connue
for g_, ind in re.findall(r"(?<![\\\w{])([dtv])_\{?(\d+)\}?", CORPS):
    ok(f"{g_}_{ind}" in SYMB_DIM, f"grandeur inconnue {g_}_{ind}")
ok("v_1 = \\dfrac{d}{t}" in question(3, 2) and "v_2 = \\dfrac{d_2}{t_2}" in question(3, 3), "Ex3 : formules des vitesses v1 et v2")
# noms des positions : « de M_a à M_b » est l'ensemble des positions ou une phase ; le point de départ est M0
TOUT = CORPS + json.dumps(INFO, ensure_ascii=False)
paires = [(int(a_), int(b_)) for a_, b_ in re.findall(r"M_\{?(\d+)\}?\$? à \$?M_\{?(\d+)\}?", TOUT)]
permises = {(0, n_pos - 1)} | {(a_, b_) for _, a_, b_ in FIG.EX2_PHASES}
ok(len(paires) >= 6 and all(p_ in permises for p_ in paires), f"positions « de M_a à M_b » : {paires}")
ok(re.findall(r"point de départ \$M_\{?(\d+)\}?\$", TOUT) == ["0", "0"], "le point de départ est M0")
for i_ in re.findall(r"M_\{?(\d+)\}?", TOUT):
    ok(int(i_) < n_pos, f"position inconnue M{i_}")
# classes citées : la 4e et la 3e seulement
for champ in ("titre", "titreSeo", "titreCourt", "description", "chapo", "resume", "theme"):
    classes = re.findall(r"\b(\d)e\b", INFO[champ])
    ok(not classes or sorted(set(classes)) == ["3", "4"] or classes == ["4"], f"{champ} : classes citées {classes}")
ok(all(c_ in ("3", "4") for c_ in re.findall(r"(?<![\w/-])(\d)e\b", re.sub(r"\]\([^)]*\)", "", CORPS))), "classes citées dans la page")
ok("rassemblent celles de toute l’année de 3e" in CORPS, "formules du brevet : l’année de 3e")
# phrases qui ne passent pas par une égalité
ok(f"$d$ reste égale à ${fr(k1)}$ km" in question(3, 1), "Ex3 Q1 : la distance pendant la pause")
ok(f"la durée entre ${dep[0]}$ h ${dep[1]:02d}$ et ${arr_[0]}$ h ${arr_[1]:02d}$" in question(4, 2), "Ex4 Q2 : heures de départ et d’arrivée")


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


def noeud(c_, texte, rang=0):
    res = [n_ for n_ in noeuds(c_) if n_[3] == texte]
    ok(len(res) > rang, f"texte « {texte} » : {len(res)} fois")
    return res[rang] if len(res) > rang else ("", 0.0, 0.0, "")


def cotes(c_):
    """Lignes de cote : (x1, x2, y)."""
    return [(float(a), float(e), float(c)) for a, b, a2, b2, a3, c, e, c2, e2, f2_, e3, f3 in
            re.findall(rf"\\draw\[{OPT}\] \({NBX},{NBX}\) -- \({NBX},{NBX}\) \({NBX},{NBX}\) -- \({NBX},{NBX}\) \({NBX},{NBX}\) -- \({NBX},{NBX}\);", c_)
            if a == a2 == a3 and e == e2 == e3]


def proche(a, b, tol=0.003):
    return abs(float(a) - float(b)) <= tol


TEXTES = {
    'boucle-du-cross-de-900-m-et-chronometre': ['boucle de $900$ m', 'Élise fait $3$ tours', 'départ et arrivée', '$15$ min', 'chronomètre'],
    'elise-immobile-par-rapport-a-son-professeur': ['à $t_1$', 'distance à l’arrivée', 'à $t_2$', 'distance à l’arrivée', 'Élise', 'professeur', 'Élise est immobile par rapport au professeur', 'Élise est en mouvement par rapport à l’arrivée'],
    'vitesse-moyenne-d-elise-3-m-s': ['$d = 3 \\times 900 = 2\\,700$ m', '$\\div\\, t = 900$ s', '$v = 3$ m/s', '$t = 15 \\times 60 = 900$ s', '$v = \\dfrac{2\\,700}{900} = 3$ m/s'],
    'conversion-3-m-s-en-10-8-km-h': ['$3$ m/s', '$10{,}8$ km/h', '$\\times\\, 3{,}6$', '$\\div\\, 3{,}6$', 'en $1$ h $= 3\\,600$ s : $3 \\times 3\\,600 = 10\\,800$ m', '$10\\,800$ m $= 10{,}8$ km, donc $10{,}8$ km/h'],
    'duree-de-maelle-18-min-contre-15-min': ['Élise', '$15$ min', 'Maëlle', '$18$ min', '$0$', '$5$', '$10$', '$15$', '$20$', 'min', '$3$ min', '$t = 2{,}7 \\div 9 = 0{,}3$ h', '$0{,}3$ h $= 0{,}3 \\times 60$ min $= 18$ min'],
    'chronophotographie-de-la-voiture-radiocommandee': ['$0$', '$1$', '$2$', '$3$', '$4$', '$5$', '$6$', '$7$', '$8$', '$9$', '$10$', '$0$', '$1$', '$2$', '$3$', '$4$', '$5$', '$6$', 'm', 'positions $M_0$ à $M_{10}$ de la voiture, vue de dessus', 'une position toutes les $0{,}5$ s'],
    'trajectoire-rectiligne-de-la-voiture': ['$0$', '$1$', '$2$', '$3$', '$4$', '$5$', '$6$', '$7$', '$8$', '$9$', '$10$', '$0$', '$1$', '$2$', '$3$', '$4$', '$5$', '$6$', 'm', 'trajectoire : une portion de droite', 'référentiel terrestre : le sol de la cour', 'points alignés : trajectoire rectiligne'],
    'distances-parcourues-toutes-les-0-5-s': ['$0{,}0$', '$0{,}2$', '$0{,}4$', '$0{,}6$', '$0{,}8$', 'm', '$1$', '$2$', '$3$', 'accéléré', '$4$', '$5$', '$6$', '$7$', 'uniforme', '$8$', '$9$', '$10$', 'ralenti', 'intervalle de $0{,}5$ s n° $1$ à $10$', 'barre : distance parcourue en $0{,}5$ s'],
    'vitesse-de-la-phase-uniforme-1-6-m-s': ['$M_3$', '$M_4$', '$M_5$', '$M_6$', '$M_7$', '$0{,}8$ m', '$0{,}5$ s', '$0{,}8$ m', '$0{,}5$ s', '$0{,}8$ m', '$0{,}5$ s', '$0{,}8$ m', '$0{,}5$ s', '$v = \\dfrac{0{,}8}{0{,}5} = 1{,}6$ m/s', '$1{,}6 \\times 3{,}6 = 5{,}76$ km/h'],
    'vitesse-moyenne-de-la-voiture-1-12-m-s': ['$0$', '$1$', '$2$', '$3$', '$4$', '$5$', '$6$', '$7$', '$8$', '$9$', '$10$', '$0$', '$1$', '$2$', '$3$', '$4$', '$5$', '$6$', 'm', '$5{,}6$ m de $M_0$ à $M_{10}$', 'durée : $10 \\times 0{,}5 = 5{,}0$ s', '$v_{\\text{moy}} = \\dfrac{5{,}6}{5{,}0} = 1{,}12$ m/s', '$1{,}12$ m/s $< 1{,}6$ m/s'],
    'graphique-distance-temps-de-la-sortie-en-rollers': ['$0$', '$10$', '$20$', '$30$', '$40$', '$50$', '$60$', '$0$', '$2$', '$4$', '$6$', '$8$', '$10$', '$12$', '$t$ (min)', '$d$ (km)'],
    'lecture-du-graphique-5-km-et-pause': ['$0$', '$10$', '$20$', '$30$', '$40$', '$50$', '$60$', '$0$', '$2$', '$4$', '$6$', '$8$', '$10$', '$12$', '$t$ (min)', '$d$ (km)', 'pause de $10$ min', 'à $20$ min : $d = 5$ km', 'de $20$ à $30$ min, $d$ reste égale à $5$ km'],
    'vitesse-de-la-premiere-partie-15-km-h': ['$0$', '$10$', '$20$', '$30$', '$40$', '$50$', '$60$', '$0$', '$2$', '$4$', '$6$', '$8$', '$10$', '$12$', '$t$ (min)', '$d$ (km)', '$5$ km en $20$ min', '$20$ min $= \\dfrac{20}{60}$ h $= \\dfrac{1}{3}$ h', '$v_1 = 5 \\div \\dfrac{1}{3} = 5 \\times 3 = 15$ km/h'],
    'vitesse-de-la-deuxieme-partie-12-km-h': ['$0$', '$10$', '$20$', '$30$', '$40$', '$50$', '$60$', '$0$', '$2$', '$4$', '$6$', '$8$', '$10$', '$12$', '$t$ (min)', '$d$ (km)', '$30$ min', '$6$ km', '$v_2 = \\dfrac{6}{0{,}5} = 12$ km/h', '$15 > 12$ : la première partie est plus rapide'],
    'vitesse-moyenne-de-la-sortie-11-km-h': ['$0$', '$10$', '$20$', '$30$', '$40$', '$50$', '$60$', '$0$', '$2$', '$4$', '$6$', '$8$', '$10$', '$12$', '$t$ (min)', '$d$ (km)', '$11$ km en $60$ min, pause comprise', '$60$ min $= 1$ h', '$v_{\\text{moy}} = \\dfrac{11}{1} = 11$ km/h'],
    'carte-de-la-traversee-de-la-manche': ['Angleterre', 'France', '\\textit{la Manche}', 'trajectoire de Manon', '$44$ km', 'Douvres', 'cap Gris-Nez', '$33$ km', '$10$ km', 'N'],
    'manon-immobile-par-rapport-au-bateau-pilote': ['à $t_1$', 'distance à la côte', 'à $t_2$', 'distance à la côte', 'Manon', 'bateau pilote', 'Manon est immobile par rapport au bateau pilote', 'Manon est en mouvement par rapport à la côte', 'trajectoire en S : elle est curviligne'],
    'duree-de-la-traversee-13-h-20-min': ['$6$ h', '$8$ h', '$10$ h', '$12$ h', '$14$ h', '$16$ h', '$18$ h', '$20$ h', 'départ $6$ h $00$', 'arrivée $19$ h $20$', '$13$ h $20$ min', '$20$ min $= \\dfrac{20}{60}$ h $= \\dfrac{1}{3}$ h', '$t = 13 + \\dfrac{1}{3} = \\dfrac{40}{3}$ h $\\approx 13{,}3$ h'],
    'vitesse-moyenne-de-manon-3-3-km-h': ['$d = 44$ km', '$\\div\\, t = \\dfrac{40}{3}$ h', '$v = 3{,}3$ km/h', '$\\div\\, 3{,}6$', '$v \\approx 0{,}92$ m/s', '$44 \\times \\dfrac{3}{40} = 3{,}3$ km/h'],
    'dix-heures-en-ligne-droite': ['en ligne droite', '$33$ km : $10$ h', 'trajectoire réelle', '$44$ km : $13$ h $20$ min', '$3$ h $20$ min', '$0$', '$2$', '$4$', '$6$', '$8$', '$10$', '$12$', '$14$', 'h', '$t = 33 \\div 3{,}3 = 10$ h', '$13$ h $20$ min $-$ $10$ h $= 3$ h $20$ min perdues'],
    'carte-exercices-vitesse': ['Vitesse', 'Exercices corrigés · 4e et 3e', 'Le cross du collège', 'La voiture radiocommandée', 'La sortie en rollers', 'Type brevet : la Manche à la nage'],
}
ok(list(TEXTES) == noms_fig, "figures : liste ou ordre ≠ TEXTES")
for nom, attendus in TEXTES.items():
    ok(textes(code.get(nom, "")) == attendus, f"{nom} : textes du schéma ≠ attendus ({textes(code.get(nom, ''))[:4]}…)")
# les textes reprennent les valeurs recalculées de la page
ok(f"$v = {fr(v1)}$ m/s" in TEXTES["vitesse-moyenne-d-elise-3-m-s"] and f"${fr(v1k)}$ km/h" in TEXTES["conversion-3-m-s-en-10-8-km-h"]
   and f"$v = \\dfrac{{{fr(ec[pa])}}}{{{fr(dt)}}} = {fr(v_unif)}$ m/s" in TEXTES["vitesse-de-la-phase-uniforme-1-6-m-s"]
   and f"$v = {fr(v4)}$ km/h" in TEXTES["vitesse-moyenne-de-manon-3-3-km-h"] and f"$v \\approx {fr(v4ms, 2)}$ m/s" in TEXTES["vitesse-moyenne-de-manon-3-3-km-h"],
   "textes attendus ≠ valeurs recalculées")
# les images des énoncés ne donnent pas les réponses
REPONSES = {
    "boucle-du-cross-de-900-m-et-chronometre": [fr(d1), "2 700", "2700", "900 s", f"${fr(v1)}$ m/s", f"{fr(v1)} m/s", fr(v1k), "10,8", "18 min", "immobile"],
    "chronophotographie-de-la-voiture-radiocommandee": ["accéléré", "uniforme", "ralenti", "rectiligne", "1{,}6", "1,6 m", "1{,}12", "1,12", "5{,}76", "5,76", "terrestre"],
    "graphique-distance-temps-de-la-sortie-en-rollers": ["pause", "arrêt", "15 km/h", "12 km/h", "11 km/h", "km/h"],
    "carte-de-la-traversee-de-la-manche": ["40/3", "13 h 20", "13,3", "3{,}3", "3,3 km", "0,92", "10 h", "curviligne", "immobile"],
}
for nom, reps in REPONSES.items():
    tout = " ".join(textes(code.get(nom, ""))) + " " + next((f["alt"] for f in INFO["figures"] if f["nom"] == nom), "")
    for rep in reps:
        ok(rep not in tout, f"{nom} : l’énoncé donne une réponse ({rep})")

# --- énoncé 1 : la boucle et le chronomètre
c1 = code.get("boucle-du-cross-de-900-m-et-chronometre", "")
xa, xb, yc, r_ = FIG.EX1_PISTE
piste = re.findall(rf"\\draw\[otInk!30, line width=5pt\] \({NBX},{NBX}\) -- \({NBX},{NBX}\) arc \(-90:90:{NBX}\) -- \({NBX},{NBX}\) arc \(90:270:{NBX}\) -- cycle;", c1)
ok(len(piste) == 1 and all(proche(float(v), w) for v, w in zip(piste[0], [xa, yc - r_, xb, yc - r_, r_, xa, yc + r_, r_])),
   "énoncé 1 : la boucle (deux lignes droites, deux demi-cercles)")
fl1 = [s for s in segments(c1) if "Stealth" in s[0]]
haut1 = [s for s in fl1 if proche(s[2], yc + r_) and proche(s[4], yc + r_)]
bas1 = [s for s in fl1 if proche(s[2], yc - r_) and proche(s[4], yc - r_)]
ok(len(fl1) == 2 and len(haut1) == 1 and len(bas1) == 1 and haut1[0][3] < haut1[0][1] and bas1[0][3] > bas1[0][1]
   and all(xa < min(s[1], s[3]) and max(s[1], s[3]) < xb for s in fl1), "énoncé 1 : sens de la course (inverse des aiguilles d’une montre), flèches sur les lignes droites")
ligne1 = [s for s in segments(c1) if s[0] == "otInk, line width=1.6pt"]
ok(len(ligne1) == 1 and proche(ligne1[0][1], FIG.EX1_ARRIVEE_X) and proche(ligne1[0][3], FIG.EX1_ARRIVEE_X) and xa < FIG.EX1_ARRIVEE_X < xb
   and ligne1[0][2] < yc - r_ < ligne1[0][4], "énoncé 1 : ligne de départ et d’arrivée en travers de la piste")
ok(proche(noeud(c1, "départ et arrivée")[1], FIG.EX1_ARRIVEE_X) and bas1 and bas1[0][1] > FIG.EX1_ARRIVEE_X, "énoncé 1 : départ et arrivée sous la ligne, flèche qui en part")
cx, cy, cr = FIG.EX1_CHRONO
cad = [c for c in cercles(c1) if c[0] == "otInk, line width=1pt, fill=white"]
ok(len(cad) == 1 and proche(cad[0][1], cx) and proche(cad[0][2], cy) and proche(cad[0][3], cr), "énoncé 1 : cadran du chronomètre")
aig = [s for s in segments(c1) if s[0] == "cCoral, line width=1.2pt"]
ok(len(aig) == 1 and proche(aig[0][1], cx) and proche(aig[0][2], cy), "énoncé 1 : aiguille qui part du centre")
if aig:
    ang = math.degrees(math.atan2(aig[0][4] - cy, aig[0][3] - cx))
    ok(abs(((90 - ang) / 360 * FIG.EX1_CHRONO_MIN) % FIG.EX1_CHRONO_MIN - float(duree1)) < 0.05 and FIG.EX1_CHRONO_MIN == 60,
       "énoncé 1 : l’aiguille n’indique pas la durée de la course")
grad1 = [s for s in segments(c1) if s[0] == "otInk, line width=0.6pt"]
ok(len(grad1) == 12 and all(proche(math.hypot(s[3] - cx, s[4] - cy), cr, 0.004) for s in grad1), "énoncé 1 : 12 graduations au bord du cadran")
longues1 = sorted(round((90 - math.degrees(math.atan2(s[4] - cy, s[3] - cx))) % 360) for s in grad1 if math.hypot(s[3] - s[1], s[4] - s[2]) > 0.09)
ok(longues1 == [0, 90, 180, 270], f"énoncé 1 : grandes graduations aux quarts d’heure (0, 15, 30, 45 min) : {longues1}")
ok(proche(noeud(c1, "$15$ min")[1], cx) and proche(noeud(c1, "boucle de $900$ m")[1], (xa + xb) / 2), "énoncé 1 : textes centrés")


# --- Q1 des exercices 1 et 4 : deux mobiles côte à côte à deux instants
def deux_instants(c_, fonds, quoi, bande):
    bandes = sorted([r for r in rectangles(c_) if r[0] == bande], key=lambda r: -r[2])
    ok(len(bandes) == 2 and proche(bandes[0][1], bandes[1][1]) and proche(bandes[0][3], bandes[1][3]), f"{quoi} : deux bandes identiques")
    fixes = [s for s in segments(c_) if s[0] == "otInk, line width=1.6pt"]
    ok(len(fixes) == 2 and proche(fixes[0][1], fixes[1][1]) and all(proche(s[1], s[3]) for s in fixes), f"{quoi} : le repère fixe ne bouge pas")
    xf = fixes[0][1] if fixes else 0
    xs_, longueurs = [], set()
    for b_ in bandes:
        mob = [c for c in cercles(c_) if b_[2] < c[2] < b_[4] and any(f"fill={f_}" in c[0] for f_ in fonds)]
        ok(len(mob) == 2 and proche(mob[0][1], mob[1][1]) and {re.search(r"fill=(\w+)", c[0]).group(1) for c in mob} == set(fonds),
           f"{quoi} : deux mobiles côte à côte dans chaque bande")
        if mob:
            xs_.append(mob[0][1])
            for c in mob:
                fl_ = [s for s in segments(c_) if "Stealth" in s[0] and proche(s[2], c[2]) and proche(s[4], c[2]) and s[1] > c[1]]
                ok(len(fl_) == 1 and proche(fl_[0][1], c[1] + 0.24), f"{quoi} : une flèche devant chaque mobile")
                longueurs.update(round(s[3] - s[1], 3) for s in fl_)
            ct = [ct_ for ct_ in cotes(c_) if b_[4] < ct_[2] < b_[4] + 0.5]
            ok(len(ct) == 1 and proche(ct[0][0], mob[0][1]) and proche(ct[0][1], xf), f"{quoi} : la cote va du mobile au repère fixe")
    ok(len(longueurs) == 1, f"{quoi} : même vitesse pour les deux mobiles, aux deux instants")
    ok(len(xs_) == 2 and xs_[0] < xs_[1] < xf, f"{quoi} : à t2, les mobiles se sont rapprochés du repère fixe")
    leg = [c for c in cercles(c_) if c[2] < 0]
    ok(sorted(re.search(r"fill=(\w+)", c[0]).group(1) for c in leg) == sorted(fonds), f"{quoi} : légende des deux mobiles")


deux_instants(code.get("elise-immobile-par-rapport-a-son-professeur", ""), ("fElise", "fProf"), "Ex1 Q1", "otInk!7")
deux_instants(code.get("manon-immobile-par-rapport-au-bateau-pilote", ""), ("fElise", "fProf"), "Ex4 Q1", "fMer")
for nom, noms_ in (("elise-immobile-par-rapport-a-son-professeur", ("Élise", "professeur")), ("manon-immobile-par-rapport-au-bateau-pilote", ("Manon", "bateau pilote"))):
    c_ = code.get(nom, "")
    leg = sorted([c for c in cercles(c_) if c[2] < 0], key=lambda c: c[1])
    for c, n_ in zip(leg, noms_):
        t_ = noeud(c_, n_)
        ok(proche(t_[2], c[2]) and proche(t_[1], c[1] + 0.25), f"{nom} : nom « {n_} » à côté de sa pastille")
    ok(len(leg) == 2 and {re.search(r"fill=(\w+)", leg[0][0]).group(1)} == {"fElise"}, f"{nom} : pastille de la personne en premier")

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


cols3 = verifie_chaine(code.get("vitesse-moyenne-d-elise-3-m-s", ""), "Ex1 Q2", 2)
cols19 = verifie_chaine(code.get("vitesse-moyenne-de-manon-3-3-km-h", ""), "Ex4 Q3", 3)
for c_, col, txts in ((code.get("vitesse-moyenne-d-elise-3-m-s", ""), cols3, ("$d = 3 \\times 900 = 2\\,700$ m", "$v = 3$ m/s")),
                      (code.get("vitesse-moyenne-de-manon-3-3-km-h", ""), cols19, ("$d = 44$ km", "$v = 3{,}3$ km/h", "$v \\approx 0{,}92$ m/s"))):
    bx_ = sorted([r for v in col.values() for r in v], key=lambda r: -r[2])
    for r, t_ in zip(bx_, txts):
        n_ = noeud(c_, t_)
        ok(proche(n_[1], (r[1] + r[3]) / 2) and proche(n_[2], (r[2] + r[4]) / 2), f"chaîne : « {t_} » dans son encadré")

# --- Ex1 Q3 : m/s ⇄ km/h
c4 = code.get("conversion-3-m-s-en-10-8-km-h", "")
bx4 = sorted([r for r in rectangles(c4) if "rounded corners=4pt" in r[0]], key=lambda r: r[1])
fl4 = [s for s in segments(c4) if "Stealth" in s[0]]
ok(len(bx4) == 2 and len(fl4) == 2, "Ex1 Q3 : deux encadrés, deux flèches")
if len(bx4) == 2 and len(fl4) == 2:
    mul = [s for s in fl4 if s[0].startswith("otOrange")]
    div = [s for s in fl4 if s[0].startswith("otMuted")]
    ok(len(mul) == 1 and proche(mul[0][1], bx4[0][3] + 0.1) and proche(mul[0][3], bx4[1][1] - 0.1), "Ex1 Q3 : × 3,6 va des m/s vers les km/h")
    ok(len(div) == 1 and proche(div[0][1], bx4[1][1] - 0.1) and proche(div[0][3], bx4[0][3] + 0.1), "Ex1 Q3 : ÷ 3,6 va des km/h vers les m/s")
    ok(all(bx4[0][2] < s[2] < bx4[0][4] for s in fl4), "Ex1 Q3 : flèches à hauteur des encadrés")
    ok(mul and div and noeud(c4, "$\\times\\, 3{,}6$")[2] > mul[0][2] and noeud(c4, "$\\div\\, 3{,}6$")[2] < div[0][2] and mul[0][2] > div[0][2],
       "Ex1 Q3 : chaque opération écrite à côté de sa flèche")
    ok(proche(noeud(c4, "$3$ m/s")[1], (bx4[0][1] + bx4[0][3]) / 2) and proche(noeud(c4, "$10{,}8$ km/h")[1], (bx4[1][1] + bx4[1][3]) / 2), "Ex1 Q3 : vitesses dans leurs encadrés")


# --- barres de durées (Ex1 Q4, Ex4 Q4)
def barres_durees(c_, fonds_durees, k, quoi):
    rs = {re.search(r"fill=(\w+)", r[0]).group(1): r for r in rectangles(c_) if "fill=" in r[0]}
    x0s = set()
    for f_, du in fonds_durees:
        r = rs.get(f_)
        ok(r is not None and proche(r[3] - r[1], k * float(du)), f"{quoi} : barre {f_} à l’échelle ({float(du)})")
        if r:
            x0s.add(r[1])
    ok(len(x0s) == 1, f"{quoi} : les barres partent du même instant")
    return rs, (x0s.pop() if len(x0s) == 1 else 0)


c5 = code.get("duree-de-maelle-18-min-contre-15-min", "")
k5 = float(FIG.EX1_BARRE_CM)
rs5, x05 = barres_durees(c5, (("fElise", duree1), ("fProf", t_amie_min)), k5, "Ex1 Q4")
grad5 = [s for s in segments(c5) if s[0] == "otInk, line width=0.6pt"]
ok([round((s[1] - x05) / k5, 3) for s in grad5] == [0, 5, 10, 15, 20], "Ex1 Q4 : graduations tous les 5 min")
for s, v in zip(grad5, range(0, 21, 5)):
    ok(proche(noeud(c5, f"${v}$")[1], s[1]), "Ex1 Q4 : nombre sous sa graduation")
ct5 = cotes(c5)
ok(len(ct5) == 1 and proche(ct5[0][0], x05 + k5 * float(duree1)) and proche(ct5[0][1], x05 + k5 * float(t_amie_min)) and noeud(c5, f"${fr(avance)}$ min")[2] > ct5[0][2],
   "Ex1 Q4 : la cote de l’avance va du bout d’une barre au bout de l’autre")
ti5 = [s for s in segments(c5) if "dash pattern" in s[0]]
ok(sorted(round(s[1], 3) for s in ti5) == sorted(round(x05 + k5 * float(v), 3) for v in (duree1, t_amie_min)) and all(proche(s[1], s[3]) for s in ti5)
   and all(any(proche(min(s[2], s[4]), r[4]) for r in rs5.values()) for s in ti5), "Ex1 Q4 : pointillés qui partent du haut des barres")
for f_, t_ in (("fElise", f"${fr(duree1)}$ min"), ("fProf", f"${fr(t_amie_min)}$ min")):
    r = rs5.get(f_, ("", 0, 0, 0, 0))
    n_ = noeud(c5, t_)
    ok(proche(n_[1], r[3] - 0.1) and r[2] < n_[2] < r[4], f"Ex1 Q4 : durée « {t_} » dans sa barre")
ok(noeud(c5, "Élise")[2] > noeud(c5, "Maëlle")[2] and proche(noeud(c5, "Élise")[2], (rs5.get("fElise", (0, 0, 0, 0, 0))[2] + rs5.get("fElise", (0, 0, 0, 0, 0))[4]) / 2),
   "Ex1 Q4 : noms devant leurs barres")

c20 = code.get("dix-heures-en-ligne-droite", "")
k20 = float(FIG.EX4_BARRE_CM)
rs20, x020 = barres_durees(c20, (("fProf", t4d), ("fElise", T4)), k20, "Ex4 Q4")
grad20 = [s for s in segments(c20) if s[0] == "otInk, line width=0.6pt"]
ok([round((s[1] - x020) / k20, 3) for s in grad20] == list(range(0, 15, 2)), "Ex4 Q4 : graduations toutes les 2 h")
ct20 = cotes(c20)
ok(len(ct20) == 1 and proche(ct20[0][0], x020 + k20 * float(t4d)) and proche(ct20[0][1], x020 + k20 * float(T4)), "Ex4 Q4 : cote du temps perdu")
ti20 = [s for s in segments(c20) if "dash pattern" in s[0]]
ok(sorted(round(s[1], 3) for s in ti20) == sorted(round(x020 + k20 * float(v), 3) for v in (t4d, T4))
   and all(any(proche(min(s[2], s[4]), r[4] + 0.05) or proche(min(s[2], s[4]), r[4]) for r in rs20.values()) for s in ti20), "Ex4 Q4 : pointillés qui partent du haut des barres")
for f_, t_ in (("fProf", f"${fr(d_droite)}$ km : ${fr(t4d)}$ h"), ("fElise", f"${fr(d_traj)}$ km : ${h4}$ h ${mn4}$ min")):
    r = rs20.get(f_, ("", 0, 0, 0, 0))
    n_ = noeud(c20, t_)
    ok(proche(n_[1], (r[1] + r[3]) / 2) and proche(n_[2], (r[2] + r[4]) / 2), f"Ex4 Q4 : « {t_} » au milieu de sa barre")


# --- exercice 2 : la chronophotographie
def chrono(c_, k, quoi, x0=0.4):
    pts = sorted([c for c in cercles(c_) if c[0] == "otNavy" and proche(c[3], 0.055)], key=lambda c: c[1])
    ok(len(pts) == n_pos and len({c[2] for c in pts}) == 1, f"{quoi} : {n_pos} positions alignées")
    ok(all(proche(c[1], x0 + k * float(p_)) for c, p_ in zip(pts, pos)), f"{quoi} : positions à l’échelle de la règle")
    regle = [s for s in segments(c_) if s[0] == "otInk, line width=0.5pt"]
    ok(len(regle) == 31 and all(proche(s[1], x0 + k * i / 5) for i, s in enumerate(regle)), f"{quoi} : règle graduée tous les 0,2 m")
    ok(all(proche(s[4] - s[2], 0.16 if i % 5 == 0 else 0.08) for i, s in enumerate(regle)), f"{quoi} : graduations des mètres plus longues")
    yreg = regle[0][2] if regle else 0
    for m_ in range(7):
        ok(any(n_[3] == f"${m_}$" and proche(n_[1], x0 + k * m_) and n_[2] < yreg for n_ in noeuds(c_)), f"{quoi} : « {m_} » sous la graduation de {m_} m")
    if pts and any(n_[2] > pts[0][2] for n_ in noeuds(c_) if n_[3] == "$0$"):
        for i, c in enumerate(pts):
            ok(any(n_[3] == f"${i}$" and proche(n_[1], c[1]) and n_[2] > c[2] for n_ in noeuds(c_)), f"{quoi} : numéro {i} au-dessus de sa position")
    return pts


k2c = float(FIG.EX2_CHRONO_CM)
chrono(code.get("chronophotographie-de-la-voiture-radiocommandee", ""), k2c, "énoncé 2")
p7 = chrono(code.get("trajectoire-rectiligne-de-la-voiture", ""), k2c, "Ex2 Q1")
tr7 = [s for s in segments(code.get("trajectoire-rectiligne-de-la-voiture", "")) if "opacity" in s[0]]
ok(len(tr7) == 1 and p7 and proche(tr7[0][2], p7[0][2]) and proche(tr7[0][4], p7[0][2]) and tr7[0][1] < p7[0][1] and tr7[0][3] > p7[-1][1], "Ex2 Q1 : la trajectoire passe par toutes les positions")
p10 = chrono(code.get("vitesse-moyenne-de-la-voiture-1-12-m-s", ""), k2c, "Ex2 Q4")
ct10 = cotes(code.get("vitesse-moyenne-de-la-voiture-1-12-m-s", ""))
ok(len(ct10) == 1 and p10 and proche(ct10[0][0], p10[0][1]) and proche(ct10[0][1], p10[-1][1]), "Ex2 Q4 : la cote va de M0 à M10")
# Q2 : les barres des distances parcourues
c8 = code.get("distances-parcourues-toutes-les-0-5-s", "")
kb = float(FIG.EX2_BARRES_CM)
FOND_PHASE = {"accéléré": "fAccel", "uniforme": "fUnif", "ralenti": "fRalenti"}
b8 = sorted([r for r in rectangles(c8) if "fill=" in r[0]], key=lambda r: r[1])
ok(len(b8) == len(ec) and all(proche(r[2], 0) and proche(r[4], kb * float(e_)) for r, e_ in zip(b8, ec)), "Ex2 Q2 : hauteurs des barres = distances parcourues")
ok(len({round(b8[i + 1][1] - b8[i][1], 3) for i in range(len(b8) - 1)}) == 1 and len({round(r[3] - r[1], 3) for r in b8}) == 1, "Ex2 Q2 : barres régulières")
for nom_, a_, b_ in FIG.EX2_PHASES:
    grp = b8[a_:b_]
    ok(all(f"fill={FOND_PHASE[nom_]}" in r[0] for r in grp), f"Ex2 Q2 : couleur de la phase {nom_}")
    n_ = noeud(c8, nom_)
    if grp:
        ok(proche(n_[1], (grp[0][1] + grp[-1][3]) / 2) and n_[2] > max(r[4] for r in grp), f"Ex2 Q2 : « {nom_} » au-dessus de ses barres")
for i, r in enumerate(b8):
    ok(any(n_[3] == f"${i + 1}$" and proche(n_[1], (r[1] + r[3]) / 2) and n_[2] < 0 for n_ in noeuds(c8)), f"Ex2 Q2 : numéro {i + 1} sous sa barre")
gr8 = [s for s in segments(c8) if s[0] == "otInk, line width=0.6pt"]
ok([round(s[2] / kb, 3) for s in gr8] == [0, 0.2, 0.4, 0.6, 0.8], "Ex2 Q2 : graduations de l’axe tous les 0,2 m")
for s, v in zip(gr8, ("0{,}0", "0{,}2", "0{,}4", "0{,}6", "0{,}8")):
    ok(proche(noeud(c8, f"${v}$")[2], s[2]), f"Ex2 Q2 : « {v} » devant sa graduation")
# Q3 : l'agrandissement de la phase uniforme
c9 = code.get("vitesse-de-la-phase-uniforme-1-6-m-s", "")
kz = float(FIG.EX2_ZOOM_CM)
p9 = sorted([c for c in cercles(c9) if c[0] == "otNavy"], key=lambda c: c[1])
ok(len(p9) == pb - pa + 1 and all(proche(c[1] - p9[0][1], kz * float(pos[pa + j] - pos[pa])) for j, c in enumerate(p9)) and len({c[2] for c in p9}) == 1,
   "Ex2 Q3 : positions de la phase uniforme à l’échelle")
for j, c in enumerate(p9):
    ok(proche(noeud(c9, f"${M(pa + j)}$")[1], c[1]), f"Ex2 Q3 : nom {M(pa + j)} sous son point")
ct9 = sorted(cotes(c9))
ok(len(ct9) == pb - pa and all(proche(ct9[j][0], p9[j][1]) and proche(ct9[j][1], p9[j + 1][1]) for j in range(min(len(ct9), len(p9) - 1))),
   "Ex2 Q3 : une cote entre deux positions successives")
ok(sum(1 for n_ in noeuds(c9) if n_[3] == f"${fr(ec[pa])}$ m") == pb - pa and sum(1 for n_ in noeuds(c9) if n_[3] == f"${fr(dt)}$ s") == pb - pa
   and all(proche(n_[1], (ct9[j][0] + ct9[j][1]) / 2) for j, n_ in enumerate(n_ for n_ in noeuds(c9) if n_[3] == f"${fr(ec[pa])}$ m")), "Ex2 Q3 : écarts et durées écrits au milieu")

# --- exercice 3 : le graphique distance-temps
X0, Y0, KX, KY = FIG.EX3_X0, FIG.EX3_Y0, FIG.EX3_KX, FIG.EX3_KY


def gx(m):
    return float(X0 + KX * m)


def gy(km):
    return float(Y0 + KY * km)


GRAPHES = ("graphique-distance-temps-de-la-sortie-en-rollers", "lecture-du-graphique-5-km-et-pause", "vitesse-de-la-premiere-partie-15-km-h",
           "vitesse-de-la-deuxieme-partie-12-km-h", "vitesse-moyenne-de-la-sortie-11-km-h")
for nom in GRAPHES:
    c_ = code.get(nom, "")
    courbe = re.findall(r"\\draw\[otNavy, line width=1\.6pt, line join=round\] (.*);", c_)
    pts_ = [(float(a), float(b)) for a, b in re.findall(rf"\({NBX},{NBX}\)", courbe[0])] if courbe else []
    ok(len(courbe) == 1 and len(pts_) == len(FIG.EX3_POINTS) and all(proche(x, gx(m)) and proche(y, gy(km)) for (x, y), (m, km) in zip(pts_, FIG.EX3_POINTS)),
       f"{nom} : la ligne du graphique passe par les points de la sortie")
    gr_ = [s for s in segments(c_) if s[0] == "otInk!12, line width=0.4pt"]
    ok(sorted(round((s[1] - float(X0)) / float(KX), 3) for s in gr_ if proche(s[1], s[3])) == list(range(0, 61, 5))
       and sorted(round((s[2] - float(Y0)) / float(KY), 3) for s in gr_ if proche(s[2], s[4])) == list(range(13)), f"{nom} : quadrillage (5 min, 1 km)")
    for m_ in range(0, 61, 10):
        ok(any(n_[3] == f"${m_}$" and proche(n_[1], gx(m_)) and n_[2] < gy(0) for n_ in noeuds(c_)), f"{nom} : « {m_} » sous l’axe des temps")
    for km_ in range(0, 13, 2):
        ok(any(n_[3] == f"${km_}$" and proche(n_[2], gy(km_)) and n_[1] < gx(0) for n_ in noeuds(c_)), f"{nom} : « {km_} » devant l’axe des distances")
c12 = code.get("lecture-du-graphique-5-km-et-pause", "")
lec = re.findall(rf"\\draw\[otOrange, line width=1\.2pt, dash pattern=on 3pt off 2pt\] \({NBX},{NBX}\) -- \({NBX},{NBX}\) -- \({NBX},{NBX}\);", c12)
ok(len(lec) == 1 and all(proche(float(v), w) for v, w in zip(lec[0], [gx(m1), gy(0), gx(m1), gy(k1), gx(0), gy(k1)])), "Ex3 Q1 : lecture en pointillés de l’axe des temps au point, puis à l’axe des distances")
hl12 = [s for s in segments(c12) if "opacity" in s[0]]
ok(len(hl12) == 1 and proche(hl12[0][1], gx(m1)) and proche(hl12[0][3], gx(m2)) and proche(hl12[0][2], gy(k1)) and proche(hl12[0][4], gy(k2)), "Ex3 Q1 : la pause surlignée")
ct12 = cotes(c12)
ok(len(ct12) == 1 and proche(ct12[0][0], gx(m1)) and proche(ct12[0][1], gx(m2)) and ct12[0][2] < gy(0), "Ex3 Q1 : cote de la pause sous l’axe")
c13 = code.get("vitesse-de-la-premiere-partie-15-km-h", "")
hl13 = [s for s in segments(c13) if "opacity" in s[0]]
ok(len(hl13) == 1 and all(proche(v, w) for v, w in zip(hl13[0][1:], [gx(m0), gy(k0), gx(m1), gy(k1)])), "Ex3 Q2 : la première partie surlignée")
ct13 = cotes(c13)
ok(len(ct13) == 1 and proche(ct13[0][0], gx(m0)) and proche(ct13[0][1], gx(m1)), "Ex3 Q2 : cote des 20 premières minutes")
c14 = code.get("vitesse-de-la-deuxieme-partie-12-km-h", "")
tri = re.findall(rf"\\draw\[cParc, line width=1\.2pt\] \({NBX},{NBX}\) -- \({NBX},{NBX}\) -- \({NBX},{NBX}\);", c14)
ok(len(tri) == 1 and all(proche(float(v), w) for v, w in zip(tri[0], [gx(m2), gy(k2), gx(m3), gy(k2), gx(m3), gy(k3)])), "Ex3 Q3 : triangle de la deuxième partie")
ct14 = cotes(c14)
ok(len(ct14) == 1 and proche(ct14[0][0], gx(m2)) and proche(ct14[0][1], gx(m3)), "Ex3 Q3 : cote des 30 min")
n14 = noeud(c14, f"${fr(k3 - k2)}$ km")
ok(n14[1] > gx(m3) and proche(n14[2], (gy(k2) + gy(k3)) / 2), "Ex3 Q3 : « 6 km » à côté du côté vertical")
c15 = code.get("vitesse-moyenne-de-la-sortie-11-km-h", "")
moy = [s for s in segments(c15) if "dash pattern" in s[0]]
ok(len(moy) == 1 and all(proche(v, w) for v, w in zip(moy[0][1:], [gx(m0), gy(k0), gx(m3), gy(k3)])), "Ex3 Q4 : droite de la vitesse moyenne, de l’origine au dernier point")
ct15 = cotes(c15)
ok(len(ct15) == 1 and proche(ct15[0][0], gx(m0)) and proche(ct15[0][1], gx(m3)), "Ex3 Q4 : cote de toute la sortie")

# --- énoncé 4 : la carte de la Manche
c16 = code.get("carte-de-la-traversee-de-la-manche", "")
kc = float(FIG.EX4_CARTE_CM)
pts16 = [c for c in cercles(c16) if c[0] == "otInk" and proche(c[3], 0.06)]
ok(len(pts16) == 2, "énoncé 4 : Douvres et le cap Gris-Nez")
(xd, yd), (xg, yg) = FIG.EX4_DOUVRES, FIG.EX4_CAP
ok(any(proche(c[1], xd) and proche(c[2], yd) for c in pts16) and any(proche(c[1], xg) and proche(c[2], yg) for c in pts16), "énoncé 4 : points aux bonnes places")
ok(abs(math.hypot(xg - xd, yg - yd) - kc * float(d_droite)) < 0.005, "énoncé 4 : Douvres – cap Gris-Nez = 33 km à l’échelle")
dr16 = [s for s in segments(c16) if "dash pattern" in s[0]]
ok(len(dr16) == 1 and {(round(dr16[0][1], 2), round(dr16[0][2], 2)), (round(dr16[0][3], 2), round(dr16[0][4], 2))} == {(round(xd, 2), round(yd, 2)), (round(xg, 2), round(yg, 2))},
   "énoncé 4 : la ligne droite relie les deux points")
pb16 = [(float(a), float(b)) for a, b in re.findall(rf"\({NBX},{NBX}\)", re.findall(r"\\draw\[otOrange, line width=1\.5pt\] (.*);", c16)[0])] \
    if re.findall(r"\\draw\[otOrange, line width=1\.5pt\] (.*);", c16) else []
ok(len(pb16) == 7 and proche(pb16[0][0], xd) and proche(pb16[0][1], yd) and proche(pb16[-1][0], xg) and proche(pb16[-1][1], yg), "énoncé 4 : la trajectoire va de Douvres au cap Gris-Nez")
courbe16 = []
if len(pb16) == 7:
    courbe16 = FIG.bezier(*pb16[:4], n=2000) + FIG.bezier(*pb16[3:], n=2000)[1:]
    L16 = FIG.longueur(courbe16)
    ok(abs(L16 / kc - float(d_traj)) / float(d_traj) < 0.005, f"énoncé 4 : la trajectoire mesure {L16 / kc:.2f} km sur la carte, pas {d_traj}")
    ux, uy = (xg - xd), (yg - yd)
    cot = [ux * (y - yd) - uy * (x - xd) for x, y in courbe16]
    sg = [c_ > 0 for c_ in cot if abs(c_) > 1e-6]
    ok(sum(1 for a_, b_ in zip(sg, sg[1:]) if a_ != b_) == 1 and max(cot) > 0.1 and min(cot) < -0.1, "énoncé 4 : une trajectoire en S, qui coupe une fois la ligne droite")


def dedans(x, y, poly):
    res = False
    for (x1, y1), (x2, y2) in zip(poly, poly[1:] + poly[:1]):
        if (y1 > y) != (y2 > y) and x < x1 + (y - y1) * (x2 - x1) / (y2 - y1):
            res = not res
    return res


terres = [[(float(a), float(b)) for a, b in re.findall(rf"\({NBX},{NBX}\)", t_)] for t_ in re.findall(r"\\fill\[fTerre\] (.*?) -- cycle;", c16)]
ok(len(terres) == 2, "énoncé 4 : deux côtes")
ok(all(not dedans(x, y, t_) for x, y in courbe16[20:-20] for t_ in terres) and len(courbe16) > 100, "énoncé 4 : la nageuse reste en mer")
ok(list(FIG.EX4_DOUVRES) in [list(p_) for p_ in FIG.COTE_ANGLAISE] and tuple(FIG.EX4_CAP) in [tuple(p_) for p_ in FIG.cote_francaise()], "énoncé 4 : points sur les côtes")
ech = [s for s in segments(c16) if s[0] == "otInk, line width=0.9pt"]
ok(len(ech) == 1 and proche(ech[0][3] - ech[0][1], 10 * kc) and proche(noeud(c16, "$10$ km")[1], (ech[0][1] + ech[0][3]) / 2), "énoncé 4 : barre d’échelle de 10 km")
bouts16 = [tuple(map(float, b_)) for b_ in re.findall(rf"\\draw\[otInk, line width=0\.9pt\] \({NBX},{NBX}\) -- \({NBX},{NBX}\) \({NBX},{NBX}\) -- \({NBX},{NBX}\);", c16)]
ok(len(ech) == 1 and len(bouts16) == 1 and proche(bouts16[0][0], ech[0][1]) and proche(bouts16[0][2], ech[0][1]) and proche(bouts16[0][4], ech[0][3])
   and proche(bouts16[0][6], ech[0][3]) and bouts16[0][1] < ech[0][2] < bouts16[0][3], "énoncé 4 : petits traits aux deux bouts de l’échelle")
nord_ = [s for s in segments(c16) if "Stealth" in s[0]]
ok(len(nord_) == 1 and proche(nord_[0][1], nord_[0][3]) and nord_[0][4] > nord_[0][2] and proche(noeud(c16, "N")[1], nord_[0][1]), "énoncé 4 : la flèche du nord vers le haut")
n33 = noeud(c16, "$33$ km")
ok(abs(uy * (n33[1] + 0.12 - xd) - ux * (n33[2] - yd)) / math.hypot(ux, uy) < 0.01 if len(pb16) == 7 else False, "énoncé 4 : « 33 km » contre la ligne droite")
ok(noeud(c16, "Douvres")[1] < xd and noeud(c16, "cap Gris-Nez")[1] > xg and proche(noeud(c16, "cap Gris-Nez")[2], yg - 0.15), "énoncé 4 : noms à côté de leurs points")
ok(noeud(c16, "Angleterre")[2] > yd and noeud(c16, "France")[2] < yg, "énoncé 4 : l’Angleterre au nord, la France au sud")
# --- Ex4 Q2 : la frise
c18 = code.get("duree-de-la-traversee-13-h-20-min", "")
kf = float(FIG.EX4_FRISE_CM)
gr18 = [s for s in segments(c18) if s[0] == "otInk, line width=0.6pt"]
x18 = gr18[0][1] if gr18 else 0
ok(len(gr18) == 15 and all(proche(s[1], x18 + kf * i) for i, s in enumerate(gr18)), "Ex4 Q2 : une graduation par heure, de 6 h à 20 h")
for h in range(6, 21, 2):
    ok(proche(noeud(c18, f"${h}$ h")[1], x18 + kf * (h - 6)), f"Ex4 Q2 : « {h} h » sous sa graduation")
dep18 = [c for c in cercles(c18) if c[0] == "otOrange"]
hd, ha = dep[0] + F(dep[1], 60), arr_[0] + F(arr_[1], 60)
ok(len(dep18) == 2 and sorted(round(c[1], 3) for c in dep18) == [round(x18 + kf * float(hd - 6), 3), round(x18 + kf * float(ha - 6), 3)], "Ex4 Q2 : départ et arrivée sur la frise")
ct18 = cotes(c18)
ok(len(ct18) == 1 and proche(ct18[0][0], x18 + kf * float(hd - 6)) and proche(ct18[0][1], x18 + kf * float(ha - 6)), "Ex4 Q2 : la cote va du départ à l’arrivée")

# --- carte
cc_ = code.get("carte-exercices-vitesse", "")
pc_ = sorted([c for c in cercles(cc_)], key=lambda c: c[1])
pts_c = [c for c in pc_ if proche(c[2], 4.9)]
ok(len(pts_c) == 7 and all(proche(c[1] - pts_c[0][1], 0.62 * float(p_ - pos[1])) for c, p_ in zip(pts_c, pos[1:8])), "carte : une chronophotographie fidèle aux positions M1 à M7")
sens_c = [s for s in segments(cc_) if "Stealth" in s[0]]
ok(len(sens_c) == 1 and len(pts_c) == 7 and proche(sens_c[0][2], 4.9) and proche(sens_c[0][4], 4.9) and pts_c[-1][1] < sens_c[0][1] < sens_c[0][3] < 8.9 - 0.2,
   "carte : la flèche suit les points, dans le sens du mouvement, dans le cadre")

# --- descriptions des images (exactes)
ALTS_ATTENDUS = [
    "Le parcours du cross vu de dessus : une boucle de 900 m que l’on parcourt dans le sens inverse des aiguilles d’une montre, avec la ligne de départ et d’arrivée ; Élise fait 3 tours, et son chronomètre indique 15 min",
    "Élise et son professeur côte à côte à deux instants t1 et t2, avec deux flèches de même longueur : la distance entre eux ne change pas, tandis que la distance qui les sépare de la ligne d’arrivée diminue",
    "Calcul en chaîne : d = 3 × 900 = 2 700 m, divisé par t = 15 × 60 = 900 s, donne v = 2 700 ÷ 900 = 3 m/s",
    "Passage des m/s aux km/h : 3 m/s multiplié par 3,6 donne 10,8 km/h, et l’on revient en divisant par 3,6 ; en 1 h = 3 600 s, Élise parcourrait 3 × 3 600 = 10 800 m, soit 10,8 km",
    "Deux barres de durée sur un axe gradué en minutes : 15 min pour Élise et 18 min pour Maëlle, soit 3 min d’écart ; t = 2,7 ÷ 9 = 0,3 h = 0,3 × 60 min = 18 min",
    "Chronophotographie vue de dessus : les positions M0 à M10 de la voiture, une toutes les 0,5 s, au-dessus d’une règle graduée de 0 à 6 m ; les points sont d’abord rapprochés, puis espacés, puis de nouveau rapprochés",
    "La chronophotographie avec la trajectoire surlignée : les positions M0 à M10 sont alignées sur une même droite, la trajectoire est rectiligne dans le référentiel terrestre",
    "Diagramme en barres des distances parcourues pendant chaque intervalle de 0,5 s : 0,2 m, 0,4 m et 0,6 m (accéléré), quatre fois 0,8 m (uniforme), puis 0,6 m, 0,4 m et 0,2 m (ralenti)",
    "Agrandissement de la phase uniforme, de M3 à M7 : quatre écarts de 0,8 m, chacun parcouru en 0,5 s ; v = 0,8 ÷ 0,5 = 1,6 m/s et 1,6 × 3,6 = 5,76 km/h",
    "La chronophotographie avec la cote de 5,6 m de M0 à M10 : durée 10 × 0,5 = 5,0 s et vitesse moyenne 5,6 ÷ 5,0 = 1,12 m/s, plus petite que 1,6 m/s",
    "Graphique de la distance d en kilomètres en fonction du temps t en minutes, de 0 à 60 min : une ligne qui monte jusqu’au point (20 min ; 5 km), reste horizontale jusqu’à 30 min, puis remonte jusqu’au point (60 min ; 11 km)",
    "Lecture du graphique en pointillés : à 20 min, la distance vaut 5 km ; le segment horizontal de 20 à 30 min est surligné, c’est une pause de 10 min",
    "La première partie du graphique surlignée, 5 km en 20 min ; 20 min = 1/3 h et v1 = 5 × 3 = 15 km/h",
    "La deuxième partie du graphique avec un triangle de 30 min et de 6 km ; v2 = 6 ÷ 0,5 = 12 km/h, plus petite que 15 km/h",
    "Le graphique avec, en pointillés, la droite qui va de l’origine au point (60 min ; 11 km) : 11 km en 60 min, pause comprise, soit une vitesse moyenne de 11 ÷ 1 = 11 km/h",
    "Carte de la Manche entre Douvres, en Angleterre, et le cap Gris-Nez, en France, avec une échelle de 10 km et la flèche du nord : la ligne droite en pointillés mesure 33 km, la trajectoire de Manon, en forme de S, mesure 44 km",
    "Manon et le bateau pilote côte à côte en mer à deux instants t1 et t2 : la distance entre eux ne change pas, tandis que la distance qui les sépare de la côte diminue",
    "Frise des heures de 6 h à 20 h : départ à 6 h 00 et arrivée à 19 h 20 : la traversée dure 13 h 20 min ; 20 min = 1/3 h et t = 13 + 1/3 = 40/3 h, environ 13,3 h",
    "Calcul en chaîne : d = 44 km, divisé par t = 40/3 h, donne v = 3,3 km/h, puis, divisé par 3,6, donne environ 0,92 m/s ; 44 × 3/40 = 3,3 km/h",
    "Deux barres de durée sur un axe gradué en heures : 33 km en ligne droite en 10 h, 44 km sur la trajectoire réelle en 13 h 20 min : 3 h 20 min sont perdues ; t = 33 ÷ 3,3 = 10 h",
    "Aperçu : exercices corrigés sur la vitesse en 4e et 3e, avec une chronophotographie dont les points s’écartent puis restent régulièrement espacés",
]
ok([f["alt"] for f in INFO["figures"]] == ALTS_ATTENDUS, "descriptions des images ≠ attendues")
ok(sum(1 for e_ in ec if e_ == ec[pa]) == 4 and "quatre fois 0,8 m" in ALTS_ATTENDUS[7] and "quatre écarts de 0,8 m" in ALTS_ATTENDUS[8] and pb - pa == 4,
   "descriptions : quatre écarts égaux")
FAQ_ATTENDUE = [
    ["Quelle est la formule de la vitesse moyenne ?", "v = d ÷ t : la vitesse moyenne est la distance parcourue divisée par la durée du parcours. Avec d en mètres et t en secondes, v est en m/s ; avec d en kilomètres et t en heures, v est en km/h. Un voilier qui parcourt 1 200 m en 300 s avance à 1 200 ÷ 300 = 4 m/s."],
    ["Comment convertir des km/h en m/s, et des m/s en km/h ?", "1 m/s = 3,6 km/h, car à 1 m/s on parcourt en une heure, c’est-à-dire en 3 600 s, une distance de 3 600 m, soit 3,6 km. On multiplie par 3,6 pour passer des m/s aux km/h, et on divise par 3,6 dans l’autre sens : 5 m/s donnent 5 × 3,6 = 18 km/h, et 72 km/h donnent 72 ÷ 3,6 = 20 m/s."],
    ["Comment calculer une distance ou une durée à partir de la vitesse ?", "On utilise d = v × t et t = d ÷ v, avec des unités accordées. À 60 km/h pendant 2,5 h, une voiture parcourt 60 × 2,5 = 150 km. Pour parcourir 45 km à 30 km/h, il faut 45 ÷ 30 = 1,5 h, soit 1 h 30 min."],
    ["Comment convertir des minutes en heures pour calculer une vitesse ?", "On divise les minutes par 60 : 45 min font 45 ÷ 60 = 0,75 h, et 1 h 12 min font 1 + 12 ÷ 60 = 1,2 h. Attention, 1 h 12 min ne s’écrit pas 1,12 h. Dans l’autre sens, on multiplie la partie décimale par 60 : 0,4 h font 0,4 × 60 = 24 min."],
    ["Comment reconnaître un mouvement uniforme, accéléré ou ralenti ?", "Sur une chronophotographie dont les images sont prises à intervalles de temps égaux, on compare les écarts entre deux positions successives : s’ils augmentent, le mouvement est accéléré ; s’ils restent égaux, il est uniforme ; s’ils diminuent, il est ralenti. Des écarts de 0,4 m toutes les 0,2 s indiquent un mouvement uniforme à 0,4 ÷ 0,2 = 2 m/s."],
    ["Pourquoi dit-on que le mouvement est relatif ?", "Parce qu’un même objet peut être immobile par rapport à un objet de référence et en mouvement par rapport à un autre. Un voyageur assis dans un téléphérique est immobile par rapport à sa cabine, mais en mouvement par rapport à la montagne. Il faut donc toujours préciser le référentiel : le référentiel terrestre a pour référence le sol."],
]
ok(INFO["faq"] == FAQ_ATTENDUE, "FAQ ≠ attendue")
ok(F(45, 60) == F("0.75") and 1 + F(12, 60) == F("1.2") and F("0.4") * 60 == 24 and F(1200, 300) == 4, "FAQ : conversions")
for deja in ("1 200 m", "300 s", "72 km/h", "150 km", "0,75 h", "1,2 h", "voilier", "téléphérique"):
    ok(deja not in CORPS, f"exemple de la FAQ repris dans les exercices : {deja}")


# ---------------------------------------------------------------- 4. Forme de la page
from PIL import Image  # noqa: E402

EXAMEN = "Type brevet"
ok(len(INFO["titreSeo"]) <= 65, f"titreSeo trop long ({len(INFO['titreSeo'])})")
ok(140 <= len(INFO["description"]) <= 160, f"description : {len(INFO['description'])} caractères")
ok(all(re.search(r"\b4 exercices\b", INFO[c_]) for c_ in ("description", "chapo", "resume")), "nombre d'exercices annoncé")
ok(INFO["niveaux"] == ["Collège"] and INFO["theme"] == "4e · Vitesse" and INFO.get("section") == "4e" and "chapitresLies" not in INFO
   and "anciennesAdresses" not in INFO, "niveau, thème et classe")
ok(ICI.parent.name == "exercices-corriges-physique-chimie" and INFO["slug"] == SLUG == "vitesse-4e" and INFO["titreCourt"] == "Vitesse", "rubrique, adresse et titre court")
ok(INFO["titre"] == "Vitesse : exercices corrigés (4e et 3e)" and "type bac" not in TEXTE.lower(), "titre ; pas de « bac » au collège")
ok(INFO["titreSeo"] == "Vitesse moyenne : exercices corrigés 4e-3e, km/h et m/s", "titre pour les moteurs de recherche")
ok(INFO["ordre"] == 6 and INFO["vignette"] == "carte-exercices-vitesse", "ordre et vignette")
ok("Les exercices vont du **calcul direct d’une vitesse moyenne** à un **exercice type brevet**" in CORPS
   and "(mètres et secondes, ou kilomètres et heures)" in CORPS, "conseils de l’introduction")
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
THEMES = ["*Vitesse moyenne, conversions, relativité du mouvement · Facile · 15 minutes*",
          "*Chronophotographie, trajectoire, nature du mouvement · Moyen · 25 minutes*",
          "*Graphique distance-temps, vitesse moyenne · Moyen · 25 minutes*",
          "*Référentiel, trajectoire, vitesse moyenne, durée · Type brevet · 30 minutes*"]
ok(re.findall(r"^\*[^*\n]+\*$", CORPS, re.M) == THEMES, "lignes de thème des exercices")
ok("**Document : la traversée de Manon**" in EN[4], "Ex4 : document type brevet")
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
        ok(re.search(r"\$[^$]*\d[^$]*\$", attention) is not None, f"Ex{k} « {qq.splitlines()[0]} » : l’erreur fréquente sans calcul")
        ok(qq.index("[IMAGE_") < qq.index("::: resultat"), f"Ex{k} « {qq.splitlines()[0]} » : le schéma doit précéder le résultat")
ok(CORPS.count("[ABONNEMENT]") == 1 and CORPS.count("[OUTIL]") == 0 and "outil" not in INFO, "marqueurs : abonnement, pas d’outil")
ok(CORPS.index("## Exercice 2") < CORPS.index("[ABONNEMENT]") < CORPS.index("## Exercice 3"), "abonnement après l’exercice 2")
ok(CORPS.count("[CORRECTION]") == CORPS.count("[FIN_CORRECTION]") == 4
   and all(l_ in ("[CORRECTION]", "[FIN_CORRECTION]") for l_ in re.findall(r"^.*\[(?:FIN_)?CORRECTION\].*$", CORPS, re.M)), "4 corrections repliées, marqueurs seuls sur leur ligne")
ok("«" not in CORPS and "»" not in CORPS, "pas de guillemets dans les exercices")
ok(INFO["liees"] == ["physique-chimie/formules-physique-chimie-brevet", "methodes/convertisseur-d-unites", "methodes/calculer-une-duree",
                     "physique-chimie/unites-si-constantes-physiques"], "pages liées")
for chemin in INFO["liees"]:
    ok((FRONT / "contenu" / chemin / "formulaire.md").exists(), f"page liée introuvable : {chemin}")
brevet = (FRONT / "contenu" / "physique-chimie" / "formules-physique-chimie-brevet" / "formulaire.md").read_text(encoding="utf-8")
retour = json.loads(brevet.split("\n---\n")[0].removeprefix("---\n"))
ok(f"exercices-corriges-physique-chimie/{SLUG}" in retour.get("liees", []), "lien retour absent : formules du brevet")
partie_iii = brevet.split("## III. La vitesse {Collège}", 1)[-1].split("## IV.", 1)[0]
ok(f"/ressources-gratuites/exercices-corriges-physique-chimie/{SLUG}/" in partie_iii, "lien dans le texte absent : partie III des formules du brevet")
for lien in re.findall(r"\]\((/ressources-gratuites/[^)]*)\)", CORPS):
    ok(lien.endswith("/"), f"lien sans « / » final : {lien}")
    ok((FRONT / "contenu" / lien.removeprefix("/ressources-gratuites/").strip("/") / "formulaire.md").exists(), f"lien mort : {lien}")
ok(len(re.findall(r"\]\((/ressources-gratuites/[^)]*)\)", CORPS)) == 3, "trois liens dans le texte")
# redirection des anciens chapitres « décrire un mouvement » du collège (retraits.mjs)
retraits = (FRONT / "scripts" / "ressources" / "retraits.mjs").read_text(encoding="utf-8")
bloc_r = re.search(rf"'{SLUG}': \[(.*?)\]", retraits, re.S)
CHAP = {"5e/decrire-un-mouvement", "4e/decrire-un-mouvement-et-calculer-une-vitesse", "3e/decrire-un-mouvement"}
ok(bloc_r is not None and set(re.findall(r"'([^']+)'", bloc_r.group(1))) == CHAP, "retraits.mjs : les chapitres « décrire un mouvement » ne sont pas redirigés vers la page")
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
ok(len(formules) > 300, f"formules lues : {len(formules)}")
for f_ in formules:
    ok(not re.search(r"(?<![\\A-Za-z])(imes|frac|dfrac|times|div|approx|text|mathrm|qquad)\b", f_), f"commande LaTeX sans antislash : {f_[:40]}")
    ok(f_.count("{") == f_.count("}"), f"accolades déséquilibrées : {f_[:40]}")
# unités : jamais un résultat sans unité dans un encadré « résultat »
for k in sorted(CO):
    for r_ in boites(CO[k], "resultat"):
        for m in re.finditer(r"\$(\d[\d{},\\ ]*)\$(?!\s*(?:m|km|s|min|h|m/s|km/h)(?![\w]))", r_):
            ok(False, f"Ex{k} : nombre sans unité dans un résultat ({m.group(1)})")
# contextes : pas déjà dans les pages liées, les autres exercices de physique-chimie ni les chapitres du site
CHANTIER = FRONT / "cours" / "format_v1" / "chantier"
chapitres = []
for dossier, num in (("5e-pc", "556"), ("4e-pc", "540"), ("3e-pc", "523")):
    d_ = next(CHANTIER.joinpath(dossier).glob(f"{num}_*"), None)
    ok(d_ is not None, f"chapitre {num} introuvable")
    if d_:
        chapitres += [p_.read_text(encoding="utf-8") for p_ in d_.glob("*.txt")]
ok(len(chapitres) >= 9, "chapitres du site : cours, fiches et exercices lus")
autres = [(FRONT / "contenu" / chemin / "formulaire.md").read_text(encoding="utf-8") for chemin in INFO["liees"]]
autres += [p_.read_text(encoding="utf-8") for p_ in (FRONT / "contenu" / "exercices-corriges-physique-chimie").glob("*/formulaire.md") if p_.parent.name != SLUG]
for autre in autres + chapitres:
    for propre in ("cross", "radiocommandée", "rollers", "Manche", "Douvres", "Gris-Nez", "Élise", "Maëlle", "Ilyes", "Mathis", "Manon", "voie verte",
                   "bateau pilote", "voilier", "téléphérique", "1 200 m en 300 s", "72 km/h"):
        ok(not re.search(rf"\b{re.escape(propre)}\b", autre), f"contexte déjà présent dans une page voisine : {propre}")
for mot in ("bus", "train", "TGV", "skate", "billes", "grande roue", "radar", "cycliste", "curling", "station spatiale", "kayak", "parachut", "ascenseur",
            "randonn", "guépard", "trottinette", "scooter", "crash", "moto", "piéton", "avion", "Terre", "Soleil", "36 km", "24 km/h", "90 km/h"):
    ok(not re.search(rf"\b{re.escape(mot)}", CORPS + json.dumps(INFO, ensure_ascii=False)), f"contexte repris d’un chapitre du site ou d’une page liée : {mot}")

print(f"{controles} contrôles ({stats['egalites']} égalités, {stats['arrondis']} arrondis, {stats['comparaisons']} comparaisons, "
      f"{stats['unites']} avec unités des deux côtés, {stats['symboles']} unités de grandeurs nommées, {stats['nommees']} relations entre grandeurs nommées), "
      f"{len(erreurs)} erreur(s)")
for e_ in erreurs[:40]:
    print("  ✗", e_)
sys.exit(1 if erreurs else 0)
