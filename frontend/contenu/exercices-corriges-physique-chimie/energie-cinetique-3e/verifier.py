# -*- coding: utf-8 -*-
"""Vérification de la page « Énergie cinétique : exercices corrigés (3e) ».

    python -X utf8 contenu/exercices-corriges-physique-chimie/energie-cinetique-3e/verifier.py

1. Chaque relation entre grandeurs écrite dans la page, la FAQ, les textes des
   images et les schémas (« = », « ≈ », « < », « > », « , soit ») est
   recalculée en fractions exactes, AVEC SES UNITÉS (kg, g, t, m, km, s, J,
   m/s, km/h, N/kg) ; les puissances (« 30² ») et les racines carrées
   (« √625 ») sont lues exactement. Une égalité doit être exacte, un « ≈ »
   l'arrondi au dernier chiffre écrit (un millier pour « 252 000 »), une
   comparaison vraie. Une grandeur nommée en tête de chaîne (Ec, Ep, Em, v, m,
   h, dR, dF, dA…) impose sa dimension ; dans chaque question, les grandeurs
   nommées reçoivent leur valeur et chaque relation qui les cite est recalculée.
2. Les données sont les mêmes dans les énoncés, dans figures.py et dans la
   réalité (palet réglementaire, record du monde de ski de vitesse) ; chaque
   réponse est recalculée à partir des seules données lues dans l'énoncé ;
   chaque nombre écrit dans un exercice est une donnée, un résultat ou une
   conversion de cet exercice.
3. Les schémas sont fidèles : barres d'énergie à l'échelle (vitesse divisée
   par 2, énergie divisée par 4 ; énergie mécanique conservée), courbe
   Ec = ½ × m × v² point par point, hauteurs, distances et train à l'échelle,
   points du document de freinage et droite de proportionnalité, skieur posé
   sur la pente, bilan d'énergie à l'échelle ; textes et descriptions des
   images exacts ; les images des énoncés ne donnent pas les réponses.
4. Référencement et forme de la page (4 exercices, « Type brevet » en
   dernier), redirection de l'ancien chapitre, liens retour, contextes absents
   des pages voisines et des chapitres du site.

Variables d'environnement (tests de mutation) : EC_TEXTE (autre texte), EC_FIGURES (autre dossier
de figures), EC_ARRET=1 (s'arrêter à la première faute).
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
TEXTE = Path(os.environ.get("EC_TEXTE", ICI / "formulaire.md")).read_text(encoding="utf-8")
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
        if os.environ.get("EC_ARRET"):          # tests de mutation : s'arrêter à la première faute
            print("ERREUR :", quoi)
            sys.exit(1)


sys.path.insert(0, str(Path(os.environ.get("EC_FIGURES", ICI / "figures"))))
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
ENERGIE, VITESSE, PESANT = (1, 2, -2), (0, 1, -1), (0, 1, -2)


def dim(*parts):
    return tuple(sum(p[i] * e for p, e in parts) for i in range(3))


UNITES = {"kg": (F(1), MASSE), "g": (F(1, 1000), MASSE), "t": (F(1000), MASSE), "m": (F(1), LONG), "km": (F(1000), LONG),
          "s": (F(1), DUREE), "J": (F(1), ENERGIE), "mpars": (F(1), VITESSE), "kmparh": (F(10, 36), VITESSE), "Nparkg": (F(1), PESANT)}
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
    s = racines(s).replace("½", "((1)/(2))")
    s = indices(s)
    s = s.replace("\\ell", " ell ")
    s = dfrac(s)
    s = re.sub(r"\\text\{\s*([^{}]*?)\s*\}", r" \1 ", s)
    s = s.replace("N/kg", " Nparkg ").replace("km/h", " kmparh ").replace("m/s", " mpars ")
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


SYMB_DIM = {"Ec": ENERGIE, "Ec'": ENERGIE, "Ep": ENERGIE, "Em": ENERGIE, "m": MASSE, "v": VITESSE, "g": PESANT, "h": LONG,
            "dR": LONG, "dF": LONG, "dA": LONG, "tR": DUREE}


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


# rappel du cours : conversion des vitesses, pesanteur, formules
RAPPEL = boites(CORPS, "rappel")
ok(len(RAPPEL) == 1, "un seul rappel du cours")
RAPPEL = RAPPEL[0] if RAPPEL else ""
kmh = lire(1, r"\*\*Conversion des vitesses\*\* : \$1\$ m/s \$= " + NB + r"\$ km/h\.", "conversion des vitesses (rappel)", RAPPEL)
g = lire(1, r"Près du sol, \$E_p = m \\times g \\times h\$, avec \$g = " + NB + r"\$ N/kg", "pesanteur (rappel)", RAPPEL)
ok(kmh == FIG.KMH == F(3600, 1000) and g == FIG.G_TERRE == F("9.8"), "rappel : 1 m/s = 3,6 km/h (3 600 m en 3 600 s) et g = 9,8 N/kg")
ok("$E_c = \\dfrac{1}{2} \\times m \\times v^2$, avec la masse $m$ en kilogrammes, la vitesse $v$ en mètres par seconde et $E_c$ en joules (J)." in RAPPEL
   and "quand la vitesse est multipliée par $2$, l’énergie cinétique est multipliée par $2^2 = 4$ ; quand elle est multipliée par $3$, l’énergie cinétique est "
       "multipliée par $3^2 = 9$." in RAPPEL
   and "l’énergie mécanique $E_m = E_c + E_p$ se conserve s’il n’y a pas de frottements ; avec des frottements, une partie est convertie en énergie thermique." in RAPPEL
   and "$d_A = d_R + d_F$, avec la distance de réaction $d_R = v \\times t_R$, parcourue avant de freiner, et la distance de freinage $d_F$, qui augmente comme le carré "
       "de la vitesse." in RAPPEL, "rappel du cours : formules")

# Exercice 1 : le tir au hockey sur glace
m1g = lire(1, r"Lors d’un tir, elle frappe le palet, de masse \$" + NB + r"\$ g, qui part", "masse du palet")
v1k = lire(1, r"qui part à la vitesse de \$" + NB + r"\$ km/h\.", "vitesse du tir")
vp = lire(1, r"le palet part deux fois moins vite, à \$" + NB + r"\$ m/s\.", "vitesse de la passe")
ecv = lire(1, r"pour que son énergie cinétique vaille \$" + NB + r"\$ J \?", "énergie visée")
ok((m1g, v1k, vp, ecv) == (FIG.EX1_M_G, FIG.EX1_V_KMH, FIG.EX1_V_PASSE, FIG.EX1_EC_VISEE), "Ex1 : données ≠ figures.py")
m1 = m1g / 1000
v1 = v1k / kmh
ec1 = F(1, 2) * m1 * v1 ** 2
ecp = F(1, 2) * m1 * vp ** 2
v2v = 2 * ecv / m1
vv = rac(v2v)
vvk = vv * kmh
ok((m1, v1, ec1, ecp, v2v, vv, vvk) == (FIG.EX1_M, FIG.EX1_V, FIG.EX1_EC, FIG.EX1_EC_PASSE, FIG.EX1_V2_VISEE, FIG.EX1_V_VISEE, FIG.EX1_V_VISEE_KMH),
   "Ex1 : calculs de figures.py ≠ calculs refaits")
ok(v1 == 2 * vp and ec1 == 4 * ecp and v1.denominator == vv.denominator == 1 and vp < vv < v1, "Ex1 : passe deux fois moins rapide, vitesses entières")
ok(156 <= m1g <= 170 and 80 <= v1k <= 180, "Ex1 : palet réglementaire (156 à 170 g) et tir vraisemblable")
ok("Margaux joue au hockey sur glace." in EN[1], "Ex1 : situation")
ok(resultat(1, 1) == f"Le palet part à la vitesse de ${fr(v1)}$ m/s.", "Ex1 Q1 : résultat")
ok(f"En une heure, soit $3\\,600$ s, un objet qui avance à $1$ m/s parcourt $3\\,600$ m, soit ${fr(kmh)}$ km : $1$ m/s $= {fr(kmh)}$ km/h." in question(1, 1)
   and f"v = \\dfrac{{{fr(v1k)}}}{{{fr(kmh)}}} = {fr(v1)}\\ \\text{{m/s}}" in question(1, 1), "Ex1 Q1 : règle et calcul")
ok(f"Multiplier par ${fr(kmh)}$ au lieu de diviser : ${fr(v1k)} \\times {fr(kmh)} = {fr(v1k * kmh)}$ m/s, plus que la vitesse du son dans l’air, environ $340$ m/s."
   in erreur(1, 1) and v1k * kmh > 340 > v1 and f"${fr(v1k)} \\div {fr(kmh)} = {fr(v1)}$ m/s" in erreur(1, 1), "Ex1 Q1 : erreur fréquente")
ok(resultat(1, 2) == f"Juste après le tir, l’énergie cinétique du palet vaut ${fr(ec1)}$ J.", "Ex1 Q2 : résultat")
ok(f"$m = {fr(m1g)}$ g $= {fr(m1, 3)}$ kg, et $v = {fr(v1)}$ m/s." in question(1, 2)
   and f"&= \\dfrac{{1}}{{2}} \\times {fr(m1, 3)} \\times {fr(v1)}^2 \\\\\n&= 0{{,}}5 \\times {fr(m1, 3)} \\times {fr(v1 ** 2)} = {fr(ec1)}\\ \\text{{J}}" in question(1, 2),
   "Ex1 Q2 : calcul")
ok(f"Garder la masse en grammes : $0{{,}}5 \\times {fr(m1g)} \\times {fr(v1 ** 2)} = {fr(F(1, 2) * m1g * v1 ** 2)}$ J, mille fois trop." in erreur(1, 2)
   and f"${fr(m1g)}$ g $= {fr(m1, 3)}$ kg" in erreur(1, 2), "Ex1 Q2 : erreur fréquente")
ok(resultat(1, 3) == f"Lors de la passe, l’énergie cinétique du palet vaut ${fr(ecp)}$ J : elle est ${fr(ec1 / ecp)}$ fois plus petite que lors du tir, "
   f"pour une vitesse ${fr(v1 / vp)}$ fois plus petite.", "Ex1 Q3 : résultat")
ok(f"E_c' &= \\dfrac{{1}}{{2}} \\times {fr(m1, 3)} \\times {fr(vp)}^2 \\\\\n&= 0{{,}}5 \\times {fr(m1, 3)} \\times {fr(vp ** 2)} = {fr(ecp)}\\ \\text{{J}}" in question(1, 3)
   and f"\\dfrac{{{fr(ec1)}}}{{{fr(ecp)}}} = {fr(ec1 / ecp)}" in question(1, 3) and f"(${fr(v1)} \\div {fr(vp)} = {fr(v1 / vp)}$)" in question(1, 3),
   "Ex1 Q3 : calcul et comparaison")
ok(f"Penser que l’énergie cinétique est divisée par $2$ comme la vitesse : ${fr(ec1)} \\div 2 = {fr(ec1 / 2)}$ J." in erreur(1, 3)
   and f"${fr(vp)}^2 = {fr(vp ** 2)}$ et ${fr(v1)}^2 = {fr(v1 ** 2)}$, quatre fois plus, d’où ${fr(ec1)} \\div 4 = {fr(ecp)}$ J" in erreur(1, 3), "Ex1 Q3 : erreur fréquente")
ok(resultat(1, 4) == f"Pour avoir une énergie cinétique de ${fr(ecv)}$ J, le palet doit partir à ${fr(vv)}$ m/s, soit ${fr(vvk)}$ km/h.", "Ex1 Q4 : résultat")
ok(f"v^2 = \\dfrac{{2 \\times E_c}}{{m}} = \\dfrac{{2 \\times {fr(ecv)}}}{{{fr(m1, 3)}}} = {fr(v2v)}" in question(1, 4)
   and f"v = \\sqrt{{{fr(v2v)}}} = {fr(vv)}\\ \\text{{m/s}}" in question(1, 4) and f"${fr(vv)} \\times {fr(kmh)} = {fr(vvk)}$ km/h" in question(1, 4), "Ex1 Q4 : calcul")
ok(f"Oublier la racine carrée et annoncer une vitesse de ${fr(v2v)}$ m/s, soit ${fr(v2v * kmh)}$ km/h, impossible pour un palet." in erreur(1, 4)
   and f"la vitesse vaut $\\sqrt{{{fr(v2v)}}} = {fr(vv)}$ m/s" in erreur(1, 4), "Ex1 Q4 : erreur fréquente")

# Exercice 2 : la noix lâchée par la corneille
h2 = lire(2, r"la lâche, sans vitesse, à \$" + NB + r"\$ m au-dessus de la route\.", "hauteur")
m2g = lire(2, r"La noix a une masse de \$" + NB + r"\$ g\.", "masse de la noix")
g2 = lire(2, r"- Intensité de la pesanteur : \$g = " + NB + r"\$ N/kg\.", "pesanteur")
hmi = lire(2, r"quand elle passe à mi-hauteur, à \$" + NB + r"\$ m au-dessus de la route\.", "mi-hauteur")
vvis = lire(2, r"La corneille veut qu’elle arrive deux fois plus vite sur la route, à \$" + NB + r"\$ m/s\.", "vitesse visée")
ok((h2, m2g, g2, hmi, vvis) == (FIG.EX2_H, FIG.EX2_M_G, FIG.G_TERRE, FIG.EX2_H_MI, FIG.EX2_V_VISEE) and g2 == g, "Ex2 : données ≠ figures.py")
m2 = m2g / 1000
ep0 = m2 * g2 * h2
epmi = m2 * g2 * hmi
ecmi = ep0 - epmi
v2s = 2 * ep0 / m2
vs = rac(v2s)
vsk = vs * kmh
ecvis = F(1, 2) * m2 * vvis ** 2
hvis = ecvis / (m2 * g2)
ok((m2, ep0, epmi, ecmi, v2s, vs, vsk, ecvis, hvis) == (FIG.EX2_M, FIG.EX2_EP0, FIG.EX2_EP_MI, FIG.EX2_EC_MI, FIG.EX2_V2_SOL, FIG.EX2_V_SOL, FIG.EX2_V_SOL_KMH,
                                                       FIG.EX2_EC_VISEE, FIG.EX2_H_VISEE), "Ex2 : calculs de figures.py ≠ calculs refaits")
ok(2 * hmi == h2 and ecmi == epmi and vvis == 2 * vs and hvis == 4 * h2 and vs.denominator == hvis.denominator == 1, "Ex2 : mi-hauteur, vitesse double, hauteur quadruple")
ok(5 <= m2g <= 20 and 3 <= h2 <= 20, "Ex2 : noix et hauteur vraisemblables")
ok("Pour casser la coquille d’une noix, une corneille l’emporte en vol" in EN[2] and "On néglige les frottements de l’air." in EN[2]
   and "- Énergie de position d’un objet de masse $m$ situé à la hauteur $h$ au-dessus de la route : $E_p = m \\times g \\times h$, en joules, avec $m$ en kg et "
       "$h$ en m.\n- Énergie mécanique : $E_m = E_c + E_p$. Sans frottements, elle se conserve pendant la chute." in EN[2], "Ex2 : données de l’énoncé")
ok(resultat(2, 1) == f"Au moment où elle est lâchée, la noix a une énergie cinétique nulle, une énergie de position de ${fr(ep0)}$ J et une énergie mécanique "
   f"de ${fr(ep0)}$ J.", "Ex2 Q1 : résultat")
ok("La noix est lâchée sans vitesse : $v = 0$ m/s, donc son énergie cinétique est nulle, $E_c = 0$ J." in question(2, 1)
   and f"$m = {fr(m2g)}$ g $= {fr(m2, 3)}$ kg." in question(2, 1) and f"&= {fr(m2, 3)} \\times {fr(g2)} \\times {fr(h2)} = {fr(ep0)}\\ \\text{{J}}" in question(2, 1)
   and f"E_m = E_c + E_p = 0 + {fr(ep0)} = {fr(ep0)}\\ \\text{{J}}" in question(2, 1), "Ex2 Q1 : calculs")
ok(f"Oublier l’intensité de la pesanteur : ${fr(m2, 3)} \\times {fr(h2)} = {fr(m2 * h2)}$ J, presque dix fois trop peu." in erreur(2, 1) and 9 < ep0 / (m2 * h2) < 10
   and f"${fr(m2, 3)} \\times {fr(g2)} \\times {fr(h2)} = {fr(ep0)}$ J" in erreur(2, 1), "Ex2 Q1 : erreur fréquente")
ok(resultat(2, 2) == f"À ${fr(hmi)}$ m au-dessus de la route, la noix a une énergie de position de ${fr(epmi)}$ J et une énergie cinétique de ${fr(ecmi)}$ J : "
   f"leur somme vaut toujours ${fr(ep0)}$ J.", "Ex2 Q2 : résultat")
ok(f"E_p = {fr(m2, 3)} \\times {fr(g2)} \\times {fr(hmi)} = {fr(epmi)}\\ \\text{{J}}" in question(2, 2) and f"&= {fr(ep0)} - {fr(epmi)} = {fr(ecmi)}\\ \\text{{J}}" in question(2, 2)
   and "À mi-hauteur, la moitié de l’énergie de position du départ s’est convertie en énergie cinétique." in question(2, 2) and 2 * ecmi == ep0, "Ex2 Q2 : calculs")
ok(f"Garder la hauteur du départ : on trouve une énergie de position de ${fr(m2, 3)} \\times {fr(g2)} \\times {fr(h2)} = {fr(ep0)}$ J, puis une énergie cinétique de "
   f"${fr(ep0)} - {fr(ep0)} = 0$ J, comme si la noix n’avait pas bougé. À mi-hauteur, $h = {fr(hmi)}$ m." in erreur(2, 2), "Ex2 Q2 : erreur fréquente")
ok(resultat(2, 3) == f"Juste avant de toucher la route, la noix a une énergie cinétique de ${fr(ep0)}$ J et une vitesse de ${fr(vs)}$ m/s, soit ${fr(vsk)}$ km/h.",
   "Ex2 Q3 : résultat")
ok("Sur la route, $h = 0$ m : l’énergie de position est nulle" in question(2, 3) and f"E_c = E_m = {fr(ep0)}\\ \\text{{J}}" in question(2, 3)
   and f"v^2 &= \\dfrac{{2 \\times E_c}}{{m}} = \\dfrac{{2 \\times {fr(ep0)}}}{{{fr(m2, 3)}}} = {fr(v2s)} \\\\\nv &= \\sqrt{{{fr(v2s)}}} = {fr(vs)}\\ \\text{{m/s}}" in question(2, 3)
   and f"${fr(vs)} \\times {fr(kmh)} = {fr(vsk)}$ km/h" in question(2, 3), "Ex2 Q3 : calculs")
ok(f"Oublier le facteur $2$ : ${fr(ep0)} \\div {fr(m2, 3)} = {fr(ep0 / m2)}$, d’où une vitesse d’environ ${fr(rac(ep0 / m2), 1)}$ m/s." in erreur(2, 3)
   and f"v^2 = \\dfrac{{2 \\times {fr(ep0)}}}{{{fr(m2, 3)}}} = {fr(v2s)}$, d’où ${fr(vs)}$ m/s" in erreur(2, 3), "Ex2 Q3 : erreur fréquente")
ok(resultat(2, 4) == f"La corneille doit lâcher la noix à ${fr(hvis)}$ m au-dessus de la route : pour une vitesse deux fois plus grande, il faut une hauteur quatre fois "
   "plus grande.", "Ex2 Q4 : résultat")
ok(f"E_c &= \\dfrac{{1}}{{2}} \\times {fr(m2, 3)} \\times {fr(vvis)}^2 \\\\\n&= 0{{,}}5 \\times {fr(m2, 3)} \\times {fr(vvis ** 2)} = {fr(ecvis)}\\ \\text{{J}}" in question(2, 4)
   and f"h = \\dfrac{{E_p}}{{m \\times g}} = \\dfrac{{{fr(ecvis)}}}{{{fr(m2, 3)} \\times {fr(g2)}}} = {fr(hvis)}\\ \\text{{m}}" in question(2, 4)
   and f"La vitesse est multipliée par $2$, l’énergie par $2^2 = 4$, donc la hauteur aussi : ${fr(h2)} \\times 4 = {fr(hvis)}$ m." in question(2, 4), "Ex2 Q4 : calculs")
ok(f"Doubler la hauteur : lâchée de ${fr(2 * h2)}$ m, la noix arrive avec une énergie cinétique de ${fr(m2, 3)} \\times {fr(g2)} \\times {fr(2 * h2)} = {fr(2 * ep0)}$ J, "
   f"soit une vitesse de $\\sqrt{{{fr(4 * ep0 / m2)}}} \\approx {fr(rac(4 * ep0 / m2), 1)}$ m/s, et non ${fr(vvis)}$ m/s." in erreur(2, 4)
   and f"L’énergie varie comme le carré de la vitesse : il faut une hauteur ${fr(hvis / h2)}$ fois plus grande." in erreur(2, 4), "Ex2 Q4 : erreur fréquente")

# Exercice 3 : le train et le passage à niveau
mt = lire(3, r"Un TER de masse \$" + NB + r"\$ t roule à", "masse du train")
v3k = lire(3, r"t roule à \$" + NB + r"\$ km/h\.", "vitesse du train")
obst = lire(3, r"aperçoit un tracteur arrêté sur un passage à niveau, à \$" + NB + r"\$ m devant le train\.", "distance du passage à niveau")
tR = lire(3, r"Le temps de réaction du conducteur vaut \$t_R = " + NB + r"\$ s\.", "temps de réaction")
mv = lire(3, r"celle d’une voiture de \$" + NB + r"\$ kg qui roule à la même vitesse", "masse de la voiture")
lig_v = re.search(r"^\| Vitesse \$v\$ \(km/h\) \|(.*)\|$", EN[3], re.M)
lig_d = re.search(r"^\| Distance de freinage \$d_F\$ \(m\) \|(.*)\|$", EN[3], re.M)
ok(lig_v is not None and lig_d is not None and "**Document : distance de freinage du train**" in EN[3], "Ex3 : document")
table = list(zip([F(x) for x in re.findall(r"\$(\d+)\$", lig_v.group(1))] if lig_v else [], [F(x) for x in re.findall(r"\$(\d+)\$", lig_d.group(1))] if lig_d else []))
ok((mt, v3k, obst, tR, mv) == (FIG.EX3_M_T, FIG.EX3_V_KMH, FIG.EX3_OBSTACLE, FIG.EX3_TR, FIG.EX3_M_VOITURE) and len(table) == 5
   and table == [(F(a_), F(b_)) for a_, b_ in FIG.EX3_TABLE], "Ex3 : données ≠ figures.py")
# freinage du train à 0,5 m/s² : d_F = v² ÷ (2 × 0,5) = v² (v en m/s), soit environ 770 m à 100 km/h (SNCF : « environ 800 m »)
ok(all(d_ == (v_ / kmh) ** 2 / (2 * F(1, 2)) for v_, d_ in table) and [v_ for v_, _ in table] == sorted(v_ for v_, _ in table), "Ex3 : document de freinage vraisemblable")
m3 = mt * 1000
v3 = v3k / kmh
ec3 = F(1, 2) * m3 * v3 ** 2
ecv3 = F(1, 2) * mv * v3 ** 2
rap = ec3 / ecv3
dR = v3 * tR
dF = dict(table).get(v3k, F(-1))
dA = dR + dF
d54 = dict(table).get(v3k / 2, F(-1))
ok((m3, v3, ec3, ecv3, rap, dR, dF, dA) == (FIG.EX3_M, FIG.EX3_V, FIG.EX3_EC, FIG.EX3_EC_VOITURE, FIG.EX3_RAPPORT, FIG.EX3_DR, FIG.EX3_DF, FIG.EX3_DA),
   "Ex3 : calculs de figures.py ≠ calculs refaits")
ok(rap == m3 / mv and dR < obst < dF < dA and 100 <= mt <= 250 and 1000 <= mv <= 2000 and F(1, 2) <= tR <= 2 and dF == 4 * d54,
   "Ex3 : train, voiture et temps de réaction vraisemblables ; arrêt impossible avant le passage à niveau")
ok(resultat(3, 1) == f"Le train roule à ${fr(v3)}$ m/s ; son énergie cinétique vaut ${fr(ec3)}$ J, ${fr(rap)}$ fois celle de la voiture.", "Ex3 Q1 : résultat")
ok("($1$ t $= 1\\,000$ kg)" in question(3, 1) and f"$v = \\dfrac{{{fr(v3k)}}}{{{fr(kmh)}}} = {fr(v3)}$ m/s et $m = {fr(mt)}$ t $= {fr(m3)}$ kg." in question(3, 1)
   and f"E_c &= \\dfrac{{1}}{{2}} \\times {fr(m3)} \\times {fr(v3)}^2 \\\\\n&= {fr(ec3)}\\ \\text{{J}}" in question(3, 1)
   and f"Pour la voiture : $\\dfrac{{1}}{{2}} \\times {fr(mv)} \\times {fr(v3)}^2 = {fr(ecv3)}$ J, et" in question(3, 1)
   and f"\\dfrac{{{fr(ec3)}}}{{{fr(ecv3)}}} = {fr(rap)}" in question(3, 1)
   and f"le train est ${fr(rap)}$ fois plus lourd (${fr(m3)} \\div {fr(mv)} = {fr(rap)}$)" in question(3, 1), "Ex3 Q1 : calculs")
ok(f"Calculer avec la vitesse en km/h : $0{{,}}5 \\times {fr(m3)} \\times {fr(v3k)}^2 = {fr(F(1, 2) * m3 * v3k ** 2)}$ J, près de $13$ fois trop, "
   f"car ${fr(kmh)}^2 \\approx 13$." in erreur(3, 1) and arr(kmh ** 2, 0) == 13 and f"la vitesse est en m/s : ${fr(v3)}$ m/s." in erreur(3, 1), "Ex3 Q1 : erreur fréquente")
ok(resultat(3, 2) == f"Pendant le temps de réaction de son conducteur, le train parcourt ${fr(dR)}$ m sans ralentir.", "Ex3 Q2 : résultat")
ok(f"$v = {fr(v3)}$ m/s et $t_R = {fr(tR)}$ s." in question(3, 2) and f"d_R = v \\times t_R = {fr(v3)} \\times {fr(tR)} = {fr(dR)}\\ \\text{{m}}" in question(3, 2),
   "Ex3 Q2 : calcul")
ok(f"Utiliser la vitesse en km/h : ${fr(v3k)} \\times {fr(tR)} = {fr(v3k * tR)}$ m." in erreur(3, 2) and f"${fr(v3)} \\times {fr(tR)} = {fr(dR)}$ m" in erreur(3, 2),
   "Ex3 Q2 : erreur fréquente")
ok(resultat(3, 3) == f"La distance d’arrêt du train vaut ${fr(dA)}$ m, bien plus que les ${fr(obst)}$ m qui le séparent du passage à niveau : il ne peut pas "
   "s’arrêter à temps. Un train ne peut pas s’arrêter devant un obstacle proche : on ne s’arrête jamais sur un passage à niveau.", "Ex3 Q3 : résultat")
ok(f"À ${fr(v3k)}$ km/h, le document donne $d_F = {fr(dF)}$ m." in question(3, 3) and f"d_A = d_R + d_F = {fr(dR)} + {fr(dF)} = {fr(dA)}\\ \\text{{m}}" in question(3, 3)
   and f"${fr(dA)}$ m $> {fr(obst)}$ m : le train ne s’arrêterait que ${fr(dA)} - {fr(obst)} = {fr(dA - obst)}$ m après le passage à niveau." in question(3, 3),
   "Ex3 Q3 : calculs")
ok(f"Oublier la distance de réaction et prendre une distance d’arrêt de ${fr(dF)}$ m. Le train parcourt d’abord ${fr(dR)}$ m sans freiner : "
   f"${fr(dR)} + {fr(dF)} = {fr(dA)}$ m." in erreur(3, 3), "Ex3 Q3 : erreur fréquente")
quot_ = " ; ".join(f"$\\dfrac{{{fr(d_)}}}{{{fr(v_)}}} \\approx {fr(d_ / v_, 1)}$" for v_, d_ in (table[0], table[1], table[4])) if len(table) == 5 else "?"
ok(f"{quot_} : les quotients ne sont pas égaux." in question(3, 4) and len({d_ / v_ for v_, d_ in table}) == 5
   and all((d_ / v_ * 10).denominator != 1 for v_, d_ in table), "Ex3 Q4 : quotients")
ok(f"On compare ensuite les distances de freinage à ${fr(v3k / 2)}$ km/h et à ${fr(v3k)}$ km/h, deux fois plus vite." in question(3, 4)
   and f"${fr(v3k / 2)} \\times 2 = {fr(v3k)}$ km/h, et" in question(3, 4) and f"\\dfrac{{{fr(dF)}}}{{{fr(d54)}}} = {fr(dF / d54)}" in question(3, 4),
   "Ex3 Q4 : vitesse doublée")
ok(resultat(3, 4) == "La distance de freinage n’est pas proportionnelle à la vitesse : quand la vitesse double, elle devient $4$ fois plus grande.", "Ex3 Q4 : résultat")
ok(f"Penser qu’à vitesse double, la distance de freinage double : ${fr(d54)} \\times 2 = {fr(2 * d54)}$ m à ${fr(v3k)}$ km/h. Le document donne ${fr(dF)}$ m "
   f"$= {fr(d54)} \\times 4$" in erreur(3, 4), "Ex3 Q4 : erreur fréquente")

# Exercice 4 : le record de ski de vitesse (type brevet)
doc1_, _, doc2_ = EN[4].partition("**Document 2 : données**")
ok("**Document 1 : le ski de vitesse**" in doc1_ and doc2_ != "", "Ex4 : deux documents")
vrec = lire(4, r"un skieur français a établi le record du monde : \$" + NB + r"\$ km/h\.", "record", doc1_)
m4 = lire(4, r"- Masse du skieur et de son équipement : \$m = " + NB + r"\$ kg\. Il part sans vitesse\.", "masse", doc2_)
h4 = lire(4, r"le skieur descend d’une hauteur \$h = " + NB + r"\$ m\.", "hauteur", doc2_)
g4 = lire(4, r"- Intensité de la pesanteur : \$g = " + NB + r"\$ N/kg\.", "pesanteur", doc2_)
ok((vrec, m4, h4, g4) == (FIG.EX4_V_KMH, FIG.EX4_M, FIG.EX4_H, FIG.G_TERRE) and g4 == g, "Ex4 : données ≠ figures.py")
# réalité : record du monde de ski de vitesse, 255,5 km/h, Vars (Hautes-Alpes), 22 mars 2023 (fédération internationale de ski)
ok("Le $22$ mars $2023$, à Vars, dans les Hautes-Alpes, un skieur français a établi le record du monde" in doc1_ and vrec == F("255.5"),
   "Ex4 : record du monde réel (255,5 km/h, Vars, 22 mars 2023)")
ok("- On admet qu’entre le départ et la zone de mesure, le skieur descend d’une hauteur" in doc2_
   and "- Lors d’une descente d’une hauteur $h$, l’énergie de position d’un objet de masse $m$ diminue de $m \\times g \\times h$, en joules, avec $m$ en kg et $h$ "
       "en m." in doc2_ and "combinaison moulante et un casque profilé" in doc1_, "Ex4 : documents")
ok(80 <= m4 <= 110 and 300 <= h4 <= 500, "Ex4 : skieur équipé et dénivelé de la piste vraisemblables")
v4 = vrec / kmh
v4a = arr(v4, 1)
ec4 = F(1, 2) * m4 * v4a ** 2
ec4a = arr(ec4, -3)
ep4 = m4 * g4 * h4
perte = ep4 - ec4a
tiers = arr(ep4 / 3, -3)
v2f = 2 * ep4 / m4
ok((v4, v4a, ec4, ec4a, ep4, perte) == (FIG.EX4_V, FIG.EX4_V_ARR, FIG.EX4_EC, FIG.EX4_EC_ARR, FIG.EX4_EP, FIG.EX4_PERTE), "Ex4 : calculs de figures.py ≠ calculs refaits")
ok(ec4a < ep4 and perte > ep4 / 3 and rac(v2f) * kmh > vrec, "Ex4 : plus du tiers perdu ; sans frottements, la vitesse dépasserait le record")
ok(resultat(4, 1) == f"La vitesse record vaut environ ${fr(v4a, 1)}$ m/s : le skieur parcourt plus de $70$ m chaque seconde." and v4 > 70, "Ex4 Q1 : résultat")
ok(f"v = \\dfrac{{{fr(vrec)}}}{{{fr(kmh)}}} \\approx {fr(v4, 2)}\\ \\text{{m/s}}" in question(4, 1)
   and f"${fr(v4, 2)}$ est entre ${fr(v4a - F(1, 10), 1)}$ et ${fr(v4a, 1)}$, plus près de ${fr(v4a, 1)}$ : $v \\approx {fr(v4a, 1)}$ m/s." in question(4, 1)
   and v4a - F(1, 10) < arr(v4, 2) < v4a and v4a - v4 < F(1, 20), "Ex4 Q1 : calcul et arrondi")
ok(f"Diviser seulement par $3\\,600$ : ${fr(vrec)} \\div 3\\,600 \\approx {fr(vrec / 3600, 3)}$ m/s, mille fois trop peu." in erreur(4, 1)
   and f"${fr(vrec * 1000)}$ m en $3\\,600$ s, et ${fr(vrec * 1000)} \\div 3\\,600 \\approx {fr(v4a, 1)}$ m/s" in erreur(4, 1), "Ex4 Q1 : erreur fréquente")
ok(resultat(4, 2) == f"Dans la zone de mesure, l’énergie cinétique du skieur vaut environ ${fr(ec4a)}$ J.", "Ex4 Q2 : résultat")
ok(f"$m = {fr(m4)}$ kg et $v \\approx {fr(v4a, 1)}$ m/s." in question(4, 2) and "avec la vitesse en m/s trouvée à la question 1." in question(4, 2)
   and f"&\\approx \\dfrac{{1}}{{2}} \\times {fr(m4)} \\times {fr(v4a, 1)}^2 \\\\\n&= {fr(ec4)}\\ \\text{{J}} \\approx {fr(ec4a)}\\ \\text{{J}}" in question(4, 2), "Ex4 Q2 : calcul")
ok(f"Oublier le carré : $0{{,}}5 \\times {fr(m4)} \\times {fr(v4a, 1)} = {fr(F(1, 2) * m4 * v4a)}$ J, ${fr(ec4 / (F(1, 2) * m4 * v4a))}$ fois trop peu." in erreur(4, 2)
   and f"${fr(v4a, 1)}^2 = {fr(v4a ** 2)}$, d’où $0{{,}}5 \\times {fr(m4)} \\times {fr(v4a ** 2)} = {fr(ec4)}$ J" in erreur(4, 2), "Ex4 Q2 : erreur fréquente")
ok(resultat(4, 3) == f"Entre le départ et la zone de mesure, le skieur perd ${fr(ep4)}$ J d’énergie de position.", "Ex4 Q3 : résultat")
ok("D’après le document 2, l’énergie de position perdue lors d’une descente d’une hauteur $h$ vaut $m \\times g \\times h$" in question(4, 3)
   and f"$m = {fr(m4)}$ kg, $g = {fr(g4)}$ N/kg et $h = {fr(h4)}$ m." in question(4, 3)
   and f"m \\times g \\times h &= {fr(m4)} \\times {fr(g4)} \\times {fr(h4)} \\\\\n&= {fr(ep4)}\\ \\text{{J}}" in question(4, 3), "Ex4 Q3 : calcul")
ok(f"Ajouter le facteur $\\dfrac{{1}}{{2}}$ de l’énergie cinétique : $0{{,}}5 \\times {fr(m4)} \\times {fr(g4)} \\times {fr(h4)} = {fr(ep4 / 2)}$ J." in erreur(4, 3)
   and f"L’énergie de position n’a pas de facteur $\\dfrac{{1}}{{2}}$ : ${fr(m4)} \\times {fr(g4)} \\times {fr(h4)} = {fr(ep4)}$ J" in erreur(4, 3), "Ex4 Q3 : erreur fréquente")
ok(f"${fr(ec4a)}$ J $< {fr(ep4)}$ J" in question(4, 4) and f"{fr(ep4)} - {fr(ec4a)} = {fr(perte)}\\ \\text{{J}}" in question(4, 4)
   and f"C’est plus du tiers de l’énergie de position perdue : ${fr(ep4)} \\div 3 \\approx {fr(tiers)}$ J." in question(4, 4)
   and f"Ces ${fr(perte)}$ J sont convertis en énergie thermique par les frottements de l’air et de la neige." in question(4, 4)
   and "Le skieur part sans vitesse : sans frottements, toute l’énergie de position perdue deviendrait de l’énergie cinétique." in question(4, 4), "Ex4 Q4 : bilan")
ok(resultat(4, 4) == f"L’énergie cinétique du skieur, environ ${fr(ec4a)}$ J, est plus petite que l’énergie de position perdue, ${fr(ep4)}$ J : environ ${fr(perte)}$ J "
   "sont convertis en énergie thermique par les frottements. La combinaison et le casque réduisent les frottements de l’air pour gagner de la vitesse.", "Ex4 Q4 : résultat")
ok(f"on trouverait $\\dfrac{{2 \\times {fr(ep4)}}}{{{fr(m4)}}} = {fr(v2f)}$ pour $v^2$, d’où une vitesse de $\\sqrt{{{fr(v2f)}}} \\approx {fr(rac(v2f), 1)}$ m/s, "
   f"environ ${fr(rac(v2f) * kmh, 0)}$ km/h, bien plus que le record." in erreur(4, 4), "Ex4 Q4 : erreur fréquente")
ok("1. Convertir la vitesse record en m/s ; arrondir au dixième." in EN[4] and "4. Comparer les résultats des questions 2 et 3." in EN[4], "Ex4 : questions")


# grandeurs nommées : leur valeur dans chaque question, relue dans chaque relation qui les cite
def G_(v, u=None):
    if u is None:
        return Grandeur(F(v), F(v), None)
    fac, d = UNITES[u]
    return Grandeur(F(v) * fac, F(v), d)


VALEURS = {
    (1, 1): {"v": G_(v1, "mpars")},
    (1, 2): {"m": G_(m1, "kg"), "v": G_(v1, "mpars"), "Ec": G_(ec1, "J")},
    (1, 3): {"Ec'": G_(ecp, "J")},
    (1, 4): {"Ec": G_(ecv, "J"), "m": G_(m1, "kg"), "v": G_(vv, "mpars")},
    (2, 1): {"m": G_(m2, "kg"), "g": G_(g2, "Nparkg"), "h": G_(h2, "m"), "Ep": G_(ep0, "J"), "Em": G_(ep0, "J"), "Ec": G_(0, "J"), "v": G_(0, "mpars")},
    (2, 2): {"Ep": G_(epmi, "J"), "Ec": G_(ecmi, "J"), "Em": G_(ep0, "J"), "h": G_(hmi, "m")},
    (2, 3): {"Ec": G_(ep0, "J"), "Em": G_(ep0, "J"), "m": G_(m2, "kg"), "v": G_(vs, "mpars"), "h": G_(0, "m")},
    (2, 4): {"Ec": G_(ecvis, "J"), "Ep": G_(ecvis, "J"), "m": G_(m2, "kg"), "g": G_(g2, "Nparkg"), "h": G_(hvis, "m")},
    (3, 1): {"v": G_(v3, "mpars"), "m": G_(m3, "kg"), "Ec": G_(ec3, "J")},
    (3, 2): {"v": G_(v3, "mpars"), "tR": G_(tR, "s"), "dR": G_(dR, "m")},
    (3, 3): {"dA": G_(dA, "m"), "dR": G_(dR, "m"), "dF": G_(dF, "m")},
    (3, 4): {},
    (4, 1): {"v": G_(v4, "mpars")},
    (4, 2): {"m": G_(m4, "kg"), "v": G_(v4, "mpars"), "Ec": G_(F(1, 2) * m4 * v4 ** 2, "J")},
    (4, 3): {"m": G_(m4, "kg"), "g": G_(g4, "Nparkg"), "h": G_(h4, "m")},
    (4, 4): {},
}
ok(sorted(VALEURS) == [(k, q) for k in sorted(CO) for q in range(1, QUESTIONS[k] + 1)], "grandeurs nommées : une entrée par question")
for (k, q), val_ in VALEURS.items():
    for ligne in une_ligne(question(k, q)).splitlines():
        relations(ligne, f"Ex{k} Q{q} (grandeurs nommées)", val_)
    mots = {t[1] for t in jetons(une_ligne(question(k, q))) if t[0] == "autre"}
    for nom_ in val_:
        ok(nom_ in mots, f"Ex{k} Q{q} : la grandeur {nom_} n’est pas écrite")
ok(stats["nommees"] >= 58, f"grandeurs nommées : {stats['nommees']} relations relues")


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


CONVERSIONS = [(1, None), (2, None), (F(1, 2), None), (1, "mpars")]
NOMBRES = {
    1: deux((m1g, "g"), (v1k, "kmparh"), (vp, "mpars"), (ecv, "J"), (kmh, "kmparh"), (kmh, "km"), (3600, "s"), (3600, "m"), (v1, "mpars"), (v1k * kmh, "mpars"),
            (340, "mpars"), (m1, "kg"), (v1 ** 2, None), (ec1, "J"), (F(1, 2) * m1g * v1 ** 2, "J"), (vp ** 2, None), (ecp, "J"), (ec1 / ecp, None), (v1 / vp, None),
            (ec1 / 2, "J"), (v2v, "mpars"), (vv, "mpars"), (vvk, "kmparh"), (v2v * kmh, "kmparh")),
    2: deux((h2, "m"), (m2g, "g"), (g2, "Nparkg"), (hmi, "m"), (vvis, "mpars"), (0, "mpars"), (0, "J"), (0, "m"), (m2, "kg"), (ep0, "J"), (m2 * h2, "J"), (epmi, "J"),
            (ecmi, "J"), (v2s, None), (vs, "mpars"), (kmh, None), (vsk, "kmparh"), (ep0 / m2, None), (arr(rac(ep0 / m2), 1), "mpars"), (vvis ** 2, None), (ecvis, "J"),
            (hvis, "m"), (4, None), (2 * h2, "m"), (2 * ep0, "J"), (4 * ep0 / m2, None), (arr(rac(4 * ep0 / m2), 1), "mpars")),
    3: deux((mt, "t"), (v3k, "kmparh"), (obst, "m"), (tR, "s"), (mv, "kg"), (1, "t"), (1000, "kg"), (kmh, None), (v3, "mpars"), (m3, "kg"), (ec3, "J"), (ecv3, "J"),
            (rap, None), (F(1, 2) * m3 * v3k ** 2, "J"), (13, None), (dR, "m"), (v3k * tR, "m"), (dF, "m"), (dA, "m"), (dA - obst, "m"), (v3k / 2, "kmparh"),
            (dF / d54, None), (2 * d54, "m"), (4, None))
       + [(v_, None) for v_, _ in table] + [(d_, None) for _, d_ in table] + [(arr(d_ / v_, 1), None) for v_, d_ in table],
    4: deux((22, None), (2023, None), (vrec, "kmparh"), (m4, "kg"), (h4, "m"), (g4, "Nparkg"), (kmh, None), (arr(v4, 2), "mpars"), (v4a - F(1, 10), None),
            (v4a, "mpars"), (70, "m"), (3600, "s"), (arr(vrec / 3600, 3), "mpars"), (vrec * 1000, "m"), (ec4, "J"), (ec4a, "J"), (F(1, 2) * m4 * v4a, "J"),
            (ec4 / (F(1, 2) * m4 * v4a), None), (v4a ** 2, None), (ep4, "J"), (ep4 / 2, "J"), (perte, "J"), (3, None), (tiers, "J"), (v2f, None),
            (arr(rac(v2f), 1), "mpars"), (arr(rac(v2f) * kmh, 0), "kmparh")),
}


def inventaire(zone, liste, ou):
    si_ok, nus_ok = permis(liste + CONVERSIONS)
    zone = re.sub(r"^\*[^*\n]+\*$", " ", zone, flags=re.M)                        # ligne de thème (relue plus loin)
    zone = re.sub(r"^(?:\d+\. |#### Question \d+ :)", " ", zone, flags=re.M)     # numéros des questions (relus plus loin)
    zone = re.sub(r"\[IMAGE_\d+\]|\{Collège\}|\*\*Document \d", " ", zone)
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


for k in sorted(EN):
    lus_ = inventaire(EN[k] + CO[k], NOMBRES[k], f"Ex{k}")
    ok(lus_ >= {1: 100, 2: 100, 3: 100, 4: 88}[k], f"Ex{k} : {lus_} nombres relus")
ok(inventaire(RAPPEL, [(kmh, "kmparh"), (kmh, None), (3, None), (4, None), (9, None), (g, "Nparkg")], "rappel du cours") >= 12, "rappel du cours : nombres relus")
# grandeurs écrites dans les corrigés : seulement celles dont la dimension est connue
for k in sorted(CO):
    for g_ in re.findall(r"(?<![\\\w{])([A-Za-z](?:_\{?\\?\w+(?:\{\w+\})?\}?)?'?)(?:\^2)?\s*&?=", CO[k]):
        ok(norm(g_).strip() in SYMB_DIM, f"Ex{k} : grandeur inconnue {g_}")
# classes citées : la 3e seulement
for champ in ("titre", "titreSeo", "titreCourt", "description", "chapo", "resume", "theme"):
    classes = re.findall(r"\b(\d)e\b", INFO[champ])
    ok(not classes or set(classes) == {"3"}, f"{champ} : classes citées {classes}")
ok(all(c_ == "3" for c_ in re.findall(r"(?<![\w/-])(\d)e\b", re.sub(r"\]\([^)]*\)", "", CORPS))), "classes citées dans la page")
ok("Les [formules de physique-chimie du brevet](/ressources-gratuites/physique-chimie/formules-physique-chimie-brevet/) rassemblent celles de toute l’année de 3e, "
   "les [exercices corrigés sur la vitesse](/ressources-gratuites/exercices-corriges-physique-chimie/vitesse-4e/) entraînent aux conversions entre km/h et m/s, "
   "et ceux sur [le poids et la masse](/ressources-gratuites/exercices-corriges-physique-chimie/poids-et-masse-3e/) reviennent sur l’intensité de la pesanteur $g$."
   in CORPS, "paragraphe des liens : texte des liens")
# la vitesse toujours au carré dans l'énergie cinétique, jamais au carré dans la distance de réaction
carres_v = re.findall(r"(?<![\\\w])v\^\{?(\d+)", CORPS) + re.findall(r"× v([²³]?)", " ".join([INFO["description"], INFO["chapo"], INFO["resume"]] + [r_ for _, r_ in INFO["faq"]]))
ok(len(carres_v) >= 10 and set(carres_v) <= {"2", "²"}, f"énergie cinétique : la vitesse toujours au carré ({carres_v})")
ok(re.search(r"d_R = v \\times t_R(?!\^)", CORPS) is not None and "t_R^" not in CORPS, "distance de réaction : d_R = v × t_R")
ok("presque dix fois trop peu" in CORPS and "mille fois trop." in CORPS and "mille fois trop peu." in CORPS
   and "$71$ fois trop peu" in CORPS, "ordres de grandeur écrits en lettres")


# ---------------------------------------------------------------- 3. Schémas
NBX = r"(-?\d+(?:\.\d+)?)"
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
    """Lignes brisées « \\draw[options] (x,y) -- (x,y) -- … ; » dont les options commencent par debut : listes de points."""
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


def F_(x):
    return float(x)


TEXTES = {
    'tir-du-palet-de-hockey': ['$v = 108$ km/h', 'palet de $160$ g', 'but', 'crosse'],
    'conversion-108-km-h-en-30-m-s': ['$v = 108$ km/h', '$\\div\\ 3{,}6$', '$v = 30$ m/s', '$1$ m/s $= 3{,}6$ km/h', '$108 \\div 3{,}6 = 30$'],
    'energie-cinetique-du-palet-72-j': ['$m = 0{,}160$ kg et $v = 30$ m/s', '$E_c = \\tfrac{1}{2} \\times m \\times v^2$', '$E_c = 72$ J', '$0{,}5 \\times 0{,}160 \\times 30^2 = 72$ J'],
    'vitesse-divisee-par-2-energie-divisee-par-4': ['$18$ J', 'passe : $15$ m/s', '$72$ J', 'tir : $30$ m/s', 'vitesse $\\times\\ 2$ : énergie cinétique $\\times\\ 4$', '$72 \\div 18 = 4$'],
    'vitesse-du-palet-pour-50-j': ['$0$', '$10$', '$20$', '$30$', '$0$', '$20$', '$40$', '$60$', '$80$', '$100$', '$v$ (m/s)', '$E_c$ (J)', '$50$ J',
                                   '$v^2 = \\dfrac{2 \\times 50}{0{,}160} = 625$', '$v = \\sqrt{625} = 25$ m/s $= 90$ km/h'],
    'corneille-qui-lache-une-noix': ['$h = 10$ m', 'noix de $10$ g', 'route', 'lâchée sans vitesse'],
    'energies-de-la-noix-au-depart': ['$E_p = 0{,}98$ J', 'de position', '$E_c = 0$ J', 'cinétique', '$E_m = 0{,}98$ J', 'mécanique', '$E_p = 0{,}010 \\times 9{,}8 \\times 10 = 0{,}98$ J',
                                      'lâchée sans vitesse : $E_c = 0$ J'],
    'energies-de-la-noix-a-mi-hauteur': ['$E_p = 0{,}98$ J', '$h = 10$ m', '$E_p = 0{,}49$ J', '$E_c = 0{,}49$ J', '$h = 5$ m', '$E_m = 0{,}98$ J', '$E_p = 0{,}010 \\times 9{,}8 \\times 5 = 0{,}49$ J',
                                         '$E_c = 0{,}98 - 0{,}49 = 0{,}49$ J'],
    'vitesse-de-la-noix-au-sol-14-m-s': ['$E_c = E_m = 0{,}98$ J', '$v^2 = \\tfrac{2 \\times E_c}{m}$', '$v^2 = 196$', 'racine carrée', '$v = 14$ m/s', '$\\dfrac{2 \\times 0{,}98}{0{,}010} = 196$',
                                         '$14 \\times 3{,}6 = 50{,}4$ km/h'],
    'hauteur-quatre-fois-plus-grande': ['$10$ m', '$14$ m/s au sol', '$40$ m', '$28$ m/s au sol', 'hauteur $\\times\\ 4$', 'vitesse $\\times\\ 2$',
                                        '$E_c = 0{,}5 \\times 0{,}010 \\times 28^2 = 3{,}92$ J', '$h = \\dfrac{3{,}92}{0{,}010 \\times 9{,}8} = 40$ m'],
    'train-et-passage-a-niveau': ['$108$ km/h', 'passage à niveau', '$500$ m', 'sans échelle'],
    'energie-cinetique-du-train-et-de-la-voiture': ['train', 'voiture', 'un carré : $675\\,000$ J', 'train : $100$ carrés', 'train : $0{,}5 \\times 150\\,000 \\times 30^2 = 67\\,500\\,000$ J',
                                                    'voiture : $0{,}5 \\times 1\\,500 \\times 30^2 = 675\\,000$ J', '$67\\,500\\,000 \\div 675\\,000 = 100$'],
    'distance-de-reaction-du-train-30-m': ['$d_R = 30$ m', 'il voit le tracteur', 'il freine', 'pendant $t_R = 1$ s, vitesse constante : $30$ m/s', '$d_R = 30 \\times 1 = 30$ m'],
    'distance-d-arret-du-train-930-m': ['passage à niveau, à $500$ m', '$d_R = 30$ m', '$d_F = 900$ m', '$d_A = 930$ m', '$d_A = 30 + 900 = 930$ m',
                                        '$930$ m $> 500$ m : pas d’arrêt avant le passage'],
    'distance-de-freinage-et-vitesse': ['$0$', '$20$', '$40$', '$60$', '$80$', '$100$', '$120$', '$0$', '$200$', '$400$', '$600$', '$800$', '$1\\,000$', '$v$ (km/h)', '$d_F$ (m)',
                                        '$450$ m', '$\\times$ : les points du document, sur une courbe', 'en pointillés : ce que donnerait la proportionnalité',
                                        'vitesse $\\times\\ 2$ : $225$ m $\\to$ $900$ m, $\\times\\ 4$'],
    'piste-de-ski-de-vitesse': ['zone de mesure', 'départ', '$h = 400$ m', 'sans échelle'],
    'vitesse-record-en-m-s': ['$v = 255{,}5$ km/h', '$\\div\\ 3{,}6$', '$v \\approx 71{,}0$ m/s', '$255{,}5 \\div 3{,}6 \\approx 70{,}97$', 'au dixième : $71{,}0$ m/s'],
    'energie-cinetique-du-skieur': ['$m = 100$ kg et $v \\approx 71{,}0$ m/s', '$E_c = \\tfrac{1}{2} \\times m \\times v^2$', '$E_c \\approx 252\\,000$ J',
                                    '$0{,}5 \\times 100 \\times 71{,}0^2 = 252\\,050$ J'],
    'energie-de-position-perdue-392-000-j': ['$m = 100$ kg, $h = 400$ m', '$\\times\\ g = 9{,}8$ N/kg', '$392\\,000$ J', '$m \\times g \\times h = 100 \\times 9{,}8 \\times 400 = 392\\,000$ J'],
    'bilan-d-energie-du-skieur': ['$E_c \\approx 252\\,000$ J', '$140\\,000$ J', 'énergie de position perdue : $392\\,000$ J', 'énergie cinétique', 'énergie thermique',
                                  '$392\\,000 - 252\\,000 = 140\\,000$ J', 'les frottements de l’air et de la neige', 'convertissent plus du tiers de l’énergie'],
    'carte-exercices-energie-cinetique': ['Énergie cinétique', 'Exercices corrigés · 3e', 'Le tir au hockey sur glace', 'La noix lâchée par la corneille', 'Le train et le passage à niveau',
                                          'Type brevet : le record de ski de vitesse', '$v$'],
}
ok(list(TEXTES) == noms_fig, "figures : liste ou ordre ≠ TEXTES")
for nom, attendus in TEXTES.items():
    ok(textes(code.get(nom, "")) == attendus, f"{nom} : textes du schéma ≠ attendus ({textes(code.get(nom, ''))[:4]}…)")
# les textes reprennent les valeurs recalculées de la page
T_ = TEXTES
ok(f"${fr(v1k)} \\div {fr(kmh)} = {fr(v1)}$" in T_["conversion-108-km-h-en-30-m-s"]
   and f"$0{{,}}5 \\times {fr(m1, 3)} \\times {fr(v1)}^2 = {fr(ec1)}$ J" in T_["energie-cinetique-du-palet-72-j"]
   and [f"${fr(ecp)}$ J", f"passe : ${fr(vp)}$ m/s", f"${fr(ec1)}$ J", f"tir : ${fr(v1)}$ m/s"] == T_["vitesse-divisee-par-2-energie-divisee-par-4"][:4]
   and f"$v = \\sqrt{{{fr(v2v)}}} = {fr(vv)}$ m/s $= {fr(vvk)}$ km/h" in T_["vitesse-du-palet-pour-50-j"]
   and f"$E_p = {fr(m2, 3)} \\times {fr(g2)} \\times {fr(h2)} = {fr(ep0)}$ J" in T_["energies-de-la-noix-au-depart"]
   and f"$E_c = {fr(ep0)} - {fr(epmi)} = {fr(ecmi)}$ J" in T_["energies-de-la-noix-a-mi-hauteur"]
   and f"${fr(vs)} \\times {fr(kmh)} = {fr(vsk)}$ km/h" in T_["vitesse-de-la-noix-au-sol-14-m-s"]
   and f"$h = \\dfrac{{{fr(ecvis)}}}{{{fr(m2, 3)} \\times {fr(g2)}}} = {fr(hvis)}$ m" in T_["hauteur-quatre-fois-plus-grande"]
   and f"${fr(ec3)} \\div {fr(ecv3)} = {fr(rap)}$" in T_["energie-cinetique-du-train-et-de-la-voiture"]
   and f"$d_R = {fr(v3)} \\times {fr(tR)} = {fr(dR)}$ m" in T_["distance-de-reaction-du-train-30-m"]
   and f"$d_A = {fr(dR)} + {fr(dF)} = {fr(dA)}$ m" in T_["distance-d-arret-du-train-930-m"]
   and f"${fr(2 * d54)}$ m" in T_["distance-de-freinage-et-vitesse"]
   and f"${fr(vrec)} \\div {fr(kmh)} \\approx {fr(v4, 2)}$" in T_["vitesse-record-en-m-s"]
   and f"$0{{,}}5 \\times {fr(m4)} \\times {fr(v4a, 1)}^2 = {fr(ec4)}$ J" in T_["energie-cinetique-du-skieur"]
   and f"$m \\times g \\times h = {fr(m4)} \\times {fr(g4)} \\times {fr(h4)} = {fr(ep4)}$ J" in T_["energie-de-position-perdue-392-000-j"]
   and f"${fr(ep4)} - {fr(ec4a)} = {fr(perte)}$ J" in T_["bilan-d-energie-du-skieur"], "textes attendus ≠ valeurs recalculées")
# les images des énoncés ne donnent pas les réponses
REPONSES = {
    "tir-du-palet-de-hockey": ["30", "m/s", "72", "J", "0,160", "0{,}160", "25", "90"],
    "corneille-qui-lache-une-noix": ["0,98", "0{,}98", "J", "14", "m/s", "0,49", "0{,}49", "40"],
    "train-et-passage-a-niveau": ["30", "930", "900", "J", "m/s", "67", "430"],
    "piste-de-ski-de-vitesse": ["71", "m/s", "J", "392", "252", "140", "70,97", "70{,}97"],
}
for nom, reps in REPONSES.items():
    tout = " ".join(textes(code.get(nom, ""))) + " " + next((f["alt"] for f in INFO["figures"] if f["nom"] == nom), "")
    for rep in reps:
        ok(not re.search(rf"(?<![\w]){re.escape(rep)}(?![\w])", tout), f"{nom} : l’énoncé donne une réponse ({rep})")


def palet_(c_, quoi):
    """Palet : flanc (deux demi-ellipses) et dessus ; renvoie (x du centre, bas, milieu de la hauteur, demi-largeur)."""
    m = re.search(rf"\\draw\[otInk, line width=0\.7pt, fill=otInk!85\] {PT} arc \(180:360:{NBX} and {NBX}\) -- {PT} arc \(0:180:{NBX} and {NBX}\) -- cycle;", c_)
    dessus = [e for e in ellipses(c_) if "fill=otInk!60" in e[0]]
    ok(m is not None and len(dessus) == 1, f"{quoi} : le palet")
    if not (m and dessus):
        return 0.0, 0.0, 0.0, 0.0
    xg, yb, rx, ry, xd, yh, rx2, ry2 = (float(v_) for v_ in m.groups())
    _, cx, cy, ex, ey = dessus[0]
    ok(proche(xg, cx - rx) and proche(xd, cx + rx) and proche(yh, cy) and proche(rx, ex) and proche(ry, ey) and rx == rx2 and ry == ry2 and yh > yb,
       f"{quoi} : flanc et dessus du palet ajustés")
    return cx, yb - ry, (yb + yh) / 2, rx


def fleche_vitesse(c_, quoi, cx, ym, rx, x_max):
    """Flèche de la vitesse du palet : horizontale, à mi-hauteur du palet, partant juste devant lui, vers la droite."""
    f_ = [s for s in segments(c_) if s[0].startswith("otNavy, line width=1.4pt") and "Stealth" in s[0]]
    ok(len(f_) == 1, f"{quoi} : une flèche de vitesse")
    if f_:
        _, x1, y1, x2, y2 = f_[0]
        ok(proche(y1, ym) and proche(y2, ym) and cx + rx < x1 < cx + rx + 0.2 and x1 < x2 < x_max, f"{quoi} : la vitesse part du palet, horizontale, vers l’avant")
    return f_[0] if f_ else ("", 0.0, 0.0, 0.0, 0.0)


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


# --- énoncé 1 : le palet posé sur la glace, frappé par la crosse, la flèche de sa vitesse vers le but
c1 = code.get("tir-du-palet-de-hockey", "")
glace = [s for s in segments(c1) if s[0] == "otInk!60, line width=0.9pt" and proche(s[2], s[4])]
ok(len(glace) == 1, "énoncé 1 : surface de la glace")
yg = glace[0][2] if glace else 0.0
cx1, bas1, ym1, rx1 = palet_(c1, "énoncé 1")
ok(proche(bas1, yg), "énoncé 1 : le palet est posé sur la glace")
but = re.search(rf"\\draw\[cBut, line width=1\.6pt\] {PT} -- {PT} -- {PT} -- {PT};", c1)
ok(but is not None, "énoncé 1 : le but")
xb1 = float(but.group(1)) if but else 0.0
if but:
    b_ = [float(v_) for v_ in but.groups()]
    ok(proche(b_[1], yg) and proche(b_[7], yg) and proche(b_[0], b_[2]) and proche(b_[4], b_[6]) and proche(b_[3], b_[5]) and b_[3] > yg, "énoncé 1 : le but est posé sur la glace")
fv1 = fleche_vitesse(c1, "énoncé 1", cx1, ym1, rx1, xb1)
n_v = noeud(c1, f"$v = {fr(v1k)}$ km/h")
ok(proche(n_v[1], (fv1[1] + fv1[3]) / 2, 0.05) and n_v[2] > ym1 and "anchor=south" in n_v[0], "énoncé 1 : la vitesse écrite au-dessus de sa flèche")
lame = [s for s in segments(c1) if s[0].startswith("cCrosse, line width=4pt")]
ok(len(lame) == 1 and proche(lame[0][2], lame[0][4]) and proche(lame[0][2] - 4 / 72.27 * 2.54 / 2, yg) and 0 < cx1 - rx1 - lame[0][3] < 0.2,
   "énoncé 1 : la palette de la crosse touche la glace, juste derrière le palet")
n_p = noeud(c1, f"palet de ${fr(m1g)}$ g")
ok(proche(n_p[1], cx1) and n_p[2] < yg, "énoncé 1 : masse écrite sous le palet")
# --- calculs en chaîne
verifie_chaine(code.get("conversion-108-km-h-en-30-m-s", ""), "Ex1 Q1", [f"$v = {fr(v1k)}$ km/h", f"$v = {fr(v1)}$ m/s"], [f"$\\div\\ {fr(kmh)}$"])
verifie_chaine(code.get("energie-cinetique-du-palet-72-j", ""), "Ex1 Q2", [f"$m = {fr(m1, 3)}$ kg et $v = {fr(v1)}$ m/s", f"$E_c = {fr(ec1)}$ J"],
               ["$E_c = \\tfrac{1}{2} \\times m \\times v^2$"])
verifie_chaine(code.get("vitesse-de-la-noix-au-sol-14-m-s", ""), "Ex2 Q3", [f"$E_c = E_m = {fr(ep0)}$ J", f"$v^2 = {fr(v2s)}$", f"$v = {fr(vs)}$ m/s"],
               ["$v^2 = \\tfrac{2 \\times E_c}{m}$", "racine carrée"])
verifie_chaine(code.get("vitesse-record-en-m-s", ""), "Ex4 Q1", [f"$v = {fr(vrec)}$ km/h", f"$v \\approx {fr(v4a, 1)}$ m/s"], [f"$\\div\\ {fr(kmh)}$"])
verifie_chaine(code.get("energie-cinetique-du-skieur", ""), "Ex4 Q2", [f"$m = {fr(m4)}$ kg et $v \\approx {fr(v4a, 1)}$ m/s", f"$E_c \\approx {fr(ec4a)}$ J"],
               ["$E_c = \\tfrac{1}{2} \\times m \\times v^2$"])
verifie_chaine(code.get("energie-de-position-perdue-392-000-j", ""), "Ex4 Q3", [f"$m = {fr(m4)}$ kg, $h = {fr(h4)}$ m", f"${fr(ep4)}$ J"],
               [f"$\\times\\ g = {fr(g4)}$ N/kg"])
# --- Ex1 Q3 : barres de la passe et du tir, à la même échelle ; la barre du tir partagée en quatre barres de la passe
c4 = code.get("vitesse-divisee-par-2-energie-divisee-par-4", "")
k4 = F_(FIG.EX1_BARRE)
b4 = sorted([r for r in rectangles(c4) if "fill=fEc" in r[0]], key=lambda r: r[1])
axe4 = [s for s in segments(c4) if s[0] == "otInk, line width=0.9pt" and proche(s[2], s[4])]
ok(len(b4) == 2 and all(r[0].startswith("cEc") for r in b4) and len(axe4) == 1 and all(proche(r[2], axe4[0][2]) for r in b4)
   and proche(b4[0][3] - b4[0][1], b4[1][3] - b4[1][1]), "Ex1 Q3 : deux barres de même largeur, posées sur l’axe")
for r, ec_, v_, nom_ in zip(b4, (ecp, ec1), (vp, v1), ("passe", "tir")):
    ok(proche(r[4] - r[2], k4 * F_(ec_)), f"Ex1 Q3 : barre de la {nom_} à l’échelle")
    n_ = noeud(c4, f"${fr(ec_)}$ J")
    ok(proche(n_[1], (r[1] + r[3]) / 2) and proche(n_[2], r[4] + 0.06), f"Ex1 Q3 : énergie de la {nom_} en haut de sa barre")
    n_ = noeud(c4, f"{nom_} : ${fr(v_)}$ m/s")
    ok(proche(n_[1], (r[1] + r[3]) / 2) and n_[2] < r[2], f"Ex1 Q3 : vitesse de la {nom_} sous sa barre")
tirets4 = sorted([s for s in segments(c4) if "dash pattern" in s[0]], key=lambda s: s[2])
ok(len(b4) == 2 and len(tirets4) == round(ec1 / ecp) - 1
   and all(proche(s[2], b4[1][2] + k4 * F_(ecp) * (j + 1)) and proche(s[2], s[4]) and proche(s[1], b4[1][1]) and proche(s[3], b4[1][3]) for j, s in enumerate(tirets4)),
   "Ex1 Q3 : la barre du tir partagée en barres de la passe")
# --- Ex1 Q4 : courbe Ec = ½ × m × v², lecture à 50 J
c5 = code.get("vitesse-du-palet-pour-50-j", "")
gx5 = lambda v_: F_(FIG.EX1_X0 + FIG.EX1_GX * F(v_))
gy5 = lambda e_: F_(FIG.EX1_Y0 + FIG.EX1_GY * F(e_))
courbe5 = chemins(c5, "cEc, line width=1.3pt")
ok(len(courbe5) == 1 and len(courbe5[0]) >= 50, "Ex1 Q4 : une courbe")
if courbe5:
    pts5 = courbe5[0]
    vit5 = [(x - F_(FIG.EX1_X0)) / F_(FIG.EX1_GX) for x, _ in pts5]
    ok(proche(pts5[0][0], gx5(0)) and proche(pts5[0][1], gy5(0)) and proche(vit5[-1], 35, 0.02) and all(a_ < b_ for a_, b_ in zip(vit5, vit5[1:])),
       "Ex1 Q4 : la courbe part de l’origine et va jusqu’à 35 m/s")
    ok(all(proche(y, gy5(0) + F_(FIG.EX1_GY) * 0.5 * F_(m1) * v_ ** 2) for (_, y), v_ in zip(pts5, vit5)), "Ex1 Q4 : tous les points de la courbe vérifient Ec = ½ × m × v²")
lect5 = re.search(rf"\\draw\[otOrange, line width=1\.2pt, dash pattern=on 3pt off 2pt\] {PT} -- {PT} -- {PT};", c5)
ok(lect5 is not None and [float(v_) for v_ in lect5.groups()] == [round(x, 3) for x in (gx5(0), gy5(ecv), gx5(vv), gy5(ecv), gx5(vv), gy5(0))]
   and F(1, 2) * m1 * vv ** 2 == ecv, "Ex1 Q4 : lecture à 50 J, jusqu’à la courbe, puis jusqu’à l’axe des vitesses")
ok(any(proche(c_[1], gx5(vv)) and proche(c_[2], gy5(ecv)) and c_[0] == "otOrange" for c_ in cercles(c5)), "Ex1 Q4 : point de lecture sur la courbe")
for v_ in range(0, 31, 10):
    ok(any(n_[3] == f"${v_}$" and "anchor=north," in n_[0] and proche(n_[1], gx5(v_)) for n_ in noeuds(c5)), f"Ex1 Q4 : graduation {v_} m/s")
for e_ in range(0, 101, 20):
    ok(any(n_[3] == f"${e_}$" and "anchor=east" in n_[0] and proche(n_[2], gy5(e_)) for n_ in noeuds(c5)), f"Ex1 Q4 : graduation {e_} J")
grille5 = [s for s in segments(c5) if s[0] == "otInk!12, line width=0.4pt"]
ok(sorted(round(s[1], 3) for s in grille5 if proche(s[1], s[3])) == [round(gx5(v_), 3) for v_ in range(0, 36, 5)]
   and sorted(round(s[2], 3) for s in grille5 if proche(s[2], s[4])) == [round(gy5(e_), 3) for e_ in range(0, 101, 10)], "Ex1 Q4 : quadrillage tous les 5 m/s et tous les 10 J")
# --- énoncé 2 : la noix lâchée à 10 m au-dessus de la route
c6 = code.get("corneille-qui-lache-une-noix", "")
route6 = [s for s in segments(c6) if s[0] == "cRoute, line width=1pt"]
noix6 = [c_ for c_ in cercles(c6) if "fill=cNoix" in c_[0]]
ok(len(route6) == 1 and len(noix6) == 1, "énoncé 2 : la route et la noix")
if route6 and noix6:
    yr6, (_, xn6, yn6, rn6) = route6[0][2], noix6[0]
    cv6 = [c_ for c_ in cotes(c6) if proche(c_[1], c_[3])]
    ok(len(cv6) == 1 and proche(cv6[0][2], yr6) and proche(cv6[0][4], yn6) and cv6[0][1] > xn6 + rn6, "énoncé 2 : la hauteur se mesure de la route au centre de la noix")
    if cv6:
        n_ = noeud(c6, f"$h = {fr(h2)}$ m")
        ok(proche(n_[1], cv6[0][1] + 0.14) and proche(n_[2], (yr6 + yn6) / 2), "énoncé 2 : hauteur écrite le long de sa cote")
    ok(proche((yn6 - yr6) / F_(h2), 0.3), "énoncé 2 : hauteur à l’échelle (0,3 cm par mètre)")
    chute6 = [s for s in segments(c6) if "dash pattern" in s[0]]
    ok(len(chute6) == 1 and proche(chute6[0][1], xn6) and proche(chute6[0][3], xn6) and chute6[0][2] < yn6 - rn6 and proche(chute6[0][4], yr6 + 0.06),
       "énoncé 2 : la chute, verticale, de la noix à la route")
    fl6 = [s for s in segments(c6) if s[0].startswith("otMuted, line width=0.8pt")]
    ok(len(fl6) == 1 and rn6 < math.hypot(fl6[0][3] - xn6, fl6[0][4] - yn6) < rn6 + 0.1, "énoncé 2 : la flèche « lâchée sans vitesse » désigne la noix")
    corps6 = re.findall(rf"\\fill\[otInk!90\] {PT} ellipse \(0\.55 and 0\.22\);", c6)
    ok(len(corps6) == 1 and float(corps6[0][0]) < xn6 < float(corps6[0][0]) + 0.95 and float(corps6[0][1]) > yn6, "énoncé 2 : la corneille, au-dessus de la noix qu’elle vient de lâcher")
# --- Ex2 Q1 : barres au départ
c7 = code.get("energies-de-la-noix-au-depart", "")
k7 = F_(FIG.EX2_BARRE)
axe7 = [s for s in segments(c7) if s[0] == "otInk, line width=0.9pt" and proche(s[2], s[4])]
bp7 = [r for r in rectangles(c7) if "fill=fEp" in r[0]]
bm7 = [r for r in rectangles(c7) if "fill=otInk!15" in r[0]]
ok(len(axe7) == 1 and len(bp7) == 1 and len(bm7) == 1 and not any("fill=fEc" in r[0] for r in rectangles(c7)), "Ex2 Q1 : une barre pour Ep, une pour Em, aucune pour Ec")
if axe7 and bp7 and bm7:
    for r, quoi_, t_ in ((bp7[0], "énergie de position", f"$E_p = {fr(ep0)}$ J"), (bm7[0], "énergie mécanique", f"$E_m = {fr(ep0)}$ J")):
        ok(proche(r[2], axe7[0][2]) and proche(r[4] - r[2], k7 * F_(ep0)), f"Ex2 Q1 : barre de l’{quoi_} à l’échelle, sur l’axe")
        n_ = noeud(c7, t_)
        ok(proche(n_[1], (r[1] + r[3]) / 2) and proche(n_[2], r[4] + 0.06), f"Ex2 Q1 : valeur de l’{quoi_} en haut de sa barre")
    ok(bp7[0][0].startswith("cEp") and noeud(c7, f"$E_p = {fr(ep0)}$ J")[0].count("text=cEp") == 1, "Ex2 Q1 : énergie de position en bleu")
    n_ = noeud(c7, "$E_c = 0$ J")
    ok(proche(n_[1], ((bp7[0][1] + bp7[0][3]) / 2 + (bm7[0][1] + bm7[0][3]) / 2) / 2) and proche(n_[2], axe7[0][2] + 0.06) and "text=cEc" in n_[0],
       "Ex2 Q1 : énergie cinétique nulle, sans barre, entre les deux autres")
    for t_, x_ in (("de position", (bp7[0][1] + bp7[0][3]) / 2), ("cinétique", n_[1]), ("mécanique", (bm7[0][1] + bm7[0][3]) / 2)):
        nn = noeud(c7, t_)
        ok(proche(nn[1], x_) and nn[2] < axe7[0][2], f"Ex2 Q1 : nom « {t_} » sous sa colonne")
# --- Ex2 Q2 : barres empilées, énergie mécanique conservée
c8 = code.get("energies-de-la-noix-a-mi-hauteur", "")
k8 = F_(FIG.EX2_BARRE)
bp8 = sorted([r for r in rectangles(c8) if "fill=fEp" in r[0]], key=lambda r: r[1])
bc8 = [r for r in rectangles(c8) if "fill=fEc" in r[0]]
ok(len(bp8) == 2 and len(bc8) == 1 and all(r[0].startswith("cEp") for r in bp8) and bc8[0][0].startswith("cEc"), "Ex2 Q2 : deux barres de Ep (bleu), une de Ec (orange)")
if len(bp8) == 2 and bc8:
    ok(proche(bp8[0][2], bp8[1][2]) and proche(bp8[0][4] - bp8[0][2], k8 * F_(ep0)) and proche(bp8[1][4] - bp8[1][2], k8 * F_(epmi)), "Ex2 Q2 : énergies de position à l’échelle")
    ok(proche(bc8[0][1], bp8[1][1]) and proche(bc8[0][3], bp8[1][3]) and proche(bc8[0][2], bp8[1][4]) and proche(bc8[0][4] - bc8[0][2], k8 * F_(ecmi)),
       "Ex2 Q2 : énergie cinétique empilée sur l’énergie de position, à l’échelle")
    ok(proche(bc8[0][4], bp8[0][4]), "Ex2 Q2 : les deux colonnes ont la même hauteur (énergie mécanique conservée)")
    em8 = [s for s in segments(c8) if "dash pattern" in s[0]]
    ok(len(em8) == 1 and proche(em8[0][2], bp8[0][4]) and proche(em8[0][4], bp8[0][4]) and em8[0][1] <= bp8[0][1] and em8[0][3] >= bp8[1][3], "Ex2 Q2 : ligne de l’énergie mécanique")
    for r, t_, coul_ in ((bp8[0], f"$E_p = {fr(ep0)}$ J", "cEp"), (bp8[1], f"$E_p = {fr(epmi)}$ J", "cEp"), (bc8[0], f"$E_c = {fr(ecmi)}$ J", "cEc")):
        n_ = noeud(c8, t_)
        ok(proche(n_[1], r[3] + 0.08) and proche(n_[2], (r[2] + r[4]) / 2) and f"text={coul_}" in n_[0], f"Ex2 Q2 : « {t_} » à droite de sa barre, dans sa couleur")
    for r, h_ in ((bp8[0], h2), (bp8[1], hmi)):
        n_ = noeud(c8, f"$h = {fr(h_)}$ m")
        ok(proche(n_[1], (r[1] + r[3]) / 2) and n_[2] < r[2], f"Ex2 Q2 : hauteur {fr(h_)} m sous sa colonne")
# --- Ex2 Q4 : deux noix à 10 m et 40 m, à l'échelle
c10 = code.get("hauteur-quatre-fois-plus-grande", "")
route10 = [s for s in segments(c10) if s[0] == "cRoute, line width=1pt"]
noix10 = sorted([c_ for c_ in cercles(c10) if "fill=cNoix" in c_[0]], key=lambda c_: c_[1])
cv10 = sorted([c_ for c_ in cotes(c10) if proche(c_[1], c_[3])], key=lambda c_: c_[1])
ok(len(route10) == 1 and len(noix10) == 2 and len(cv10) == 2, "Ex2 Q4 : la route, deux noix, deux cotes")
if len(route10) == 1 and len(noix10) == 2 and len(cv10) == 2:
    yr10 = route10[0][2]
    for (_, xn, yn, rn), cv, h_, v_ in zip(noix10, cv10, (h2, hvis), (vs, vvis)):
        ok(proche(yn - yr10, F_(FIG.EX2_HAUT) * F_(h_)), f"Ex2 Q4 : noix à {fr(h_)} m, à l’échelle")
        ok(proche(cv[2], yr10) and proche(cv[4], yn) and xn + rn < cv[1] < xn + 0.5, f"Ex2 Q4 : cote de {fr(h_)} m, de la route au centre de la noix")
        n_ = noeud(c10, f"${fr(h_)}$ m")
        ok(proche(n_[1], cv[1] + 0.14) and proche(n_[2], (yr10 + yn) / 2), f"Ex2 Q4 : hauteur {fr(h_)} m le long de sa cote")
        n_ = noeud(c10, f"${fr(v_)}$ m/s au sol")
        ok(proche(n_[1], xn) and n_[2] < yr10, f"Ex2 Q4 : vitesse au sol sous la noix de {fr(h_)} m")
# --- énoncé 3 : le train, le passage à niveau à 500 m, le tracteur sur la voie
c11 = code.get("train-et-passage-a-niveau", "")


def train_(c_, quoi, y_rail):
    m = re.search(rf"\\draw\[otInk, line width=0\.8pt, fill=cTrain!75, rounded corners=2pt\] ({PT}(?: -- {PT})+) -- cycle;", c_)
    ok(m is not None, f"{quoi} : le train")
    if not m:
        return 0.0, 0.0
    pts = [(float(x), float(y)) for x, y in re.findall(PT, m.group(1))]
    roues = [c_ for c_ in cercles(c_) if c_[0] == "otInk, line width=0.6pt, fill=otInk!60"]
    ok(len(roues) == 4 and all(proche(r[2] - r[3], y_rail) for r in roues) and all(min(x for x, _ in pts) < r[1] < max(x for x, _ in pts) for r in roues),
       f"{quoi} : les quatre roues du train sur le rail")
    return min(x for x, _ in pts), max(x for x, _ in pts)


rail11 = [s for s in segments(c11) if s[0] == "cRail, line width=1.2pt"]
ok(len(rail11) == 1 and proche(rail11[0][2], rail11[0][4]), "énoncé 3 : le rail")
yr11 = rail11[0][2] if rail11 else 0.0
_, nez11 = train_(c11, "énoncé 3", yr11)
route11 = [r for r in rectangles(c11) if r[0] == "cRoute!25"]
roues11 = [c_ for c_ in cercles(c11) if c_[0] == "otInk, line width=0.7pt, fill=otInk!70"]
ok(len(route11) == 1 and len(roues11) == 2 and all(proche(r[2] - r[3], yr11) and route11[0][1] < r[1] < route11[0][3] for r in roues11),
   "énoncé 3 : le tracteur, roues sur la voie, sur le passage à niveau")
ch11 = [c_ for c_ in cotes(c11) if proche(c_[2], c_[4])]
ok(len(ch11) == 1 and route11 and proche(ch11[0][1], nez11) and proche(ch11[0][3], route11[0][1]), "énoncé 3 : les 500 m se mesurent de l’avant du train au passage à niveau")
fv11 = [s for s in segments(c11) if s[0].startswith("otNavy, line width=1.4pt")]
ok(len(fv11) == 1 and proche(fv11[0][2], fv11[0][4]) and nez11 < fv11[0][1] < fv11[0][3] < (route11[0][1] if route11 else 0), "énoncé 3 : la vitesse du train vers le passage à niveau")
# --- Ex3 Q1 : 100 carrés contre 1
c12 = code.get("energie-cinetique-du-train-et-de-la-voiture", "")
car12 = [r for r in rectangles(c12) if "fill=fEc" in r[0]]
cote12 = {round(r[3] - r[1], 3) for r in car12} | {round(r[4] - r[2], 3) for r in car12}
ok(len(car12) == rap + 1 and len(cote12) == 1, "Ex3 Q1 : 101 carrés identiques")
if len(car12) == rap + 1 and len(cote12) == 1:
    xs12, ys12 = sorted({round(r[1], 3) for r in car12}), sorted({round(r[2], 3) for r in car12})
    voit12 = max(car12, key=lambda r: r[1])
    bloc12 = [r for r in car12 if r is not voit12]
    xb12, yb12 = sorted({round(r[1], 3) for r in bloc12}), sorted({round(r[2], 3) for r in bloc12})
    c_12 = cote12.pop()
    ok(len(xb12) == len(yb12) == 10 and {(round(r[1], 3), round(r[2], 3)) for r in bloc12} == {(x, y) for x in xb12 for y in yb12}
       and all(proche(b_ - a_, c_12) for a_, b_ in zip(xb12, xb12[1:])) and all(proche(b_ - a_, c_12) for a_, b_ in zip(yb12, yb12[1:])), "Ex3 Q1 : un carré de 10 × 10 carrés jointifs")
    ok(voit12[1] > xb12[-1] + c_12 + 0.5 and proche(voit12[2], yb12[0]), "Ex3 Q1 : le carré de la voiture à part, sur la même base")
    ok(proche(noeud(c12, "train")[1], (xb12[0] + xb12[-1] + c_12) / 2) and proche(noeud(c12, "voiture")[1], voit12[1] + c_12 / 2), "Ex3 Q1 : noms sous les carrés")
ok(f"un carré : ${fr(ecv3)}$ J" in TEXTES["energie-cinetique-du-train-et-de-la-voiture"] and f"train : ${fr(rap)}$ carrés" in TEXTES["energie-cinetique-du-train-et-de-la-voiture"],
   "Ex3 Q1 : légende des carrés")
# --- Ex3 Q2 : le train et la distance de réaction à la même échelle
c13 = code.get("distance-de-reaction-du-train-30-m", "")
k13 = F_(FIG.EX3_ECH_Q2)
rail13 = [s for s in segments(c13) if s[0] == "cRail, line width=1.2pt"]
yr13 = rail13[0][2] if rail13 else 0.0
queue13, nez13 = train_(c13, "Ex3 Q2", yr13)
ok(proche(nez13 - queue13, k13 * FIG.EX3_LONGUEUR) and 50 <= FIG.EX3_LONGUEUR <= 80, "Ex3 Q2 : train de 60 m dessiné à l’échelle")
fr13 = [s for s in segments(c13) if s[0].startswith("otNavy") and "dash pattern" in s[0]]
ok(len(fr13) == 1 and proche(fr13[0][1], nez13 + k13 * F_(dR)) and proche(fr13[0][1], fr13[0][3]) and proche(fr13[0][2], yr13), "Ex3 Q2 : point de freinage à 30 m de l’avant du train")
ch13 = [c_ for c_ in cotes(c13) if proche(c_[2], c_[4])]
ok(len(ch13) == 1 and fr13 and proche(ch13[0][1], nez13) and proche(ch13[0][3], fr13[0][1]) and ch13[0][0] == "otOrange", "Ex3 Q2 : cote de la distance de réaction")
if ch13:
    n_ = noeud(c13, f"$d_R = {fr(dR)}$ m")
    ok(proche(n_[1], (ch13[0][1] + ch13[0][3]) / 2) and n_[2] > ch13[0][2], "Ex3 Q2 : distance de réaction écrite au-dessus de sa cote")
ok(proche(noeud(c13, "il voit le tracteur")[1], nez13) and fr13 and proche(noeud(c13, "il freine")[1], fr13[0][1]), "Ex3 Q2 : les deux instants sous la voie")
# --- Ex3 Q3 : distance d'arrêt à l'échelle, passage à niveau à 500 m
c14 = code.get("distance-d-arret-du-train-930-m", "")
k14 = F_(FIG.EX3_DIST)
r14 = [s for s in segments(c14) if s[0] == "otOrange, line width=5pt"]
f14 = [s for s in segments(c14) if s[0] == "cTh, line width=5pt"]
p14 = [s for s in segments(c14) if s[0] == "otInk, line width=1.2pt"]
ok(len(r14) == len(f14) == len(p14) == 1, "Ex3 Q3 : distance de réaction, distance de freinage, passage à niveau")
if r14 and f14 and p14:
    x0_, y14 = r14[0][1], r14[0][2]
    ok(proche(r14[0][3] - x0_, k14 * F_(dR)) and proche(f14[0][1], r14[0][3]) and proche(f14[0][3] - f14[0][1], k14 * F_(dF)) and proche(f14[0][2], y14) and proche(f14[0][4], y14),
       "Ex3 Q3 : les deux distances bout à bout, à l’échelle")
    ok(proche(p14[0][1], x0_ + k14 * F_(obst)) and proche(p14[0][1], p14[0][3]) and p14[0][2] < y14 < p14[0][4] and r14[0][3] < p14[0][1] < f14[0][3],
       "Ex3 Q3 : passage à niveau à 500 m, pendant le freinage")
    ca14 = [c_ for c_ in cotes(c14) if proche(c_[2], c_[4])]
    ok(len(ca14) == 1 and proche(ca14[0][1], x0_) and proche(ca14[0][3], f14[0][3]) and ca14[0][2] < y14, "Ex3 Q3 : cote de la distance d’arrêt")
    n_ = noeud(c14, f"$d_F = {fr(dF)}$ m")
    ok(p14[0][1] + 0.9 < n_[1] < f14[0][3] - 0.9 and n_[2] < y14 and "text=cTh" in n_[0], "Ex3 Q3 : distance de freinage écrite sous sa barre, loin du passage à niveau")
    n_ = noeud(c14, f"$d_R = {fr(dR)}$ m")
    ok(proche(n_[1], x0_) and n_[2] < y14 and "anchor=north west" in n_[0], "Ex3 Q3 : distance de réaction écrite sous sa barre")
    n_ = noeud(c14, f"passage à niveau, à ${fr(obst)}$ m")
    ok(proche(n_[1], p14[0][1]) and n_[2] > p14[0][4], "Ex3 Q3 : nom du passage à niveau au-dessus de son trait")
# --- Ex3 Q4 : points du document, droite de proportionnalité en pointillés
c15 = code.get("distance-de-freinage-et-vitesse", "")
gx15 = lambda v_: F_(FIG.EX3_X0 + FIG.EX3_GX * F(v_))
gy15 = lambda d_: F_(FIG.EX3_Y0 + FIG.EX3_GY * F(d_))
croix15 = [[float(v_) for v_ in s] for s in re.findall(rf"\\draw\[cTh, line width=1\.1pt\] {PT} -- {PT} {PT} -- {PT};", c15)]
ok(len(croix15) == 5 and all(proche((s[0] + s[2]) / 2, gx15(v_)) and proche((s[1] + s[3]) / 2, gy15(d_)) and proche((s[4] + s[6]) / 2, gx15(v_))
                             and proche((s[5] + s[7]) / 2, gy15(d_)) for s, (v_, d_) in zip(croix15, table)), "Ex3 Q4 : les cinq points du document")
dr15 = [s for s in segments(c15) if "dash pattern" in s[0]]
ok(len(dr15) == 1 and proche(dr15[0][1], gx15(0)) and proche(dr15[0][2], gy15(0)) and proche(dr15[0][3], gx15(v3k)) and proche(dr15[0][4], gy15(2 * d54)),
   "Ex3 Q4 : droite de proportionnalité, de l’origine au point à 54 km/h prolongé")
ok(2 * d54 * (v3k / 2) == d54 * v3k, "Ex3 Q4 : la droite passe par le point à 54 km/h")
if dr15:
    n_ = noeud(c15, f"${fr(2 * d54)}$ m")
    ok(proche(n_[1], dr15[0][3] + 0.12) and proche(n_[2], dr15[0][4]), "Ex3 Q4 : 450 m au bout de la droite")
for v_ in range(0, 121, 20):
    ok(any(n_[3] == f"${v_}$" and "anchor=north," in n_[0] and proche(n_[1], gx15(v_)) for n_ in noeuds(c15)), f"Ex3 Q4 : graduation {v_} km/h")
for d_ in range(0, 1001, 200):
    ok(any(n_[3] == f"${fr(d_)}$" and "anchor=east" in n_[0] and proche(n_[2], gy15(d_)) for n_ in noeuds(c15)), f"Ex3 Q4 : graduation {d_} m")
# --- énoncé 4 : la piste, le skieur sur la pente, la zone de mesure, la hauteur descendue
c16 = code.get("piste-de-ski-de-vitesse", "")
piste16 = chemins(c16, "otInk!70, line width=1.2pt")
ok(len(piste16) == 1 and piste16[0] == [(round(x, 3), round(y, 3)) for x, y in FIG.EX4_PISTE], "énoncé 4 : profil de la piste")
(xa16, ya16), (xb16, yb16) = FIG.EX4_PISTE[2], FIG.EX4_PISTE[3]
lg16 = math.hypot(xb16 - xa16, yb16 - ya16)
ux16, uy16 = (xb16 - xa16) / lg16, (yb16 - ya16) / lg16
ok(proche(max(abs((yb_ - ya_) / (xb_ - xa_)) for (xa_, ya_), (xb_, yb_) in zip(FIG.EX4_PISTE, FIG.EX4_PISTE[1:])), abs(uy16 / ux16), 1e-9), "énoncé 4 : la partie la plus raide")


def dist16(x, y):
    """Distance signée à la pente raide (positive au-dessus)."""
    return (x - xa16) * -uy16 + (y - ya16) * ux16


skis16 = [s for s in segments(c16) if s[0] == "otInk, line width=1.4pt"]
ok(len(skis16) == 1 and abs((skis16[0][3] - skis16[0][1]) * uy16 - (skis16[0][4] - skis16[0][2]) * ux16) < 0.003
   and all(proche(dist16(x, y), 0.03) and xa16 < x < xb16 for x, y in ((skis16[0][1], skis16[0][2]), (skis16[0][3], skis16[0][4]))), "énoncé 4 : les skis sur la pente, parallèles à elle")
corps16 = [e for e in ellipses(c16) if "fill=cSkieur" in e[0]]
ang16 = re.search(r"rotate around=\{(-?\d+\.\d):", corps16[0][0]) if corps16 else None
ok(len(corps16) == 1 and ang16 is not None and proche(float(ang16.group(1)), math.degrees(math.atan2(uy16, ux16)), 0.05) and proche(dist16(corps16[0][1], corps16[0][2]), 0.24)
   and corps16[0][4] < corps16[0][3], "énoncé 4 : le skieur recroquevillé, allongé dans le sens de la pente")
zone16 = sorted([s for s in segments(c16) if s[0] == "otNavy, line width=1.2pt"], key=lambda s: s[1])
ok(len(zone16) == 2 and [round(s[1], 3) for s in zone16] == [round(x, 3) for x in FIG.EX4_ZONE] and all(proche(s[2], FIG.y_piste(s[1])) and proche(s[1], s[3]) and s[4] > s[2]
                                                                                                            and xa16 < s[1] < xb16 for s in zone16),
   "énoncé 4 : zone de mesure sur la pente, repères verticaux posés sur la piste")
xz16 = sum(FIG.EX4_ZONE) / 2
ref16 = re.search(rf"\\draw\[otInk!50, line width=0\.6pt, dash pattern=on 3pt off 2pt\] {PT} -- {PT} {PT} -- {PT};", c16)
cv16 = [c_ for c_ in cotes(c16) if proche(c_[1], c_[3])]
ok(ref16 is not None and len(cv16) == 1, "énoncé 4 : lignes de rappel et cote de la hauteur")
if ref16 and cv16:
    r_ = [float(v_) for v_ in ref16.groups()]
    ok((r_[0], r_[1]) == FIG.EX4_PISTE[1] and proche(r_[1], r_[3]) and proche(r_[4], xz16) and proche(r_[5], FIG.y_piste(xz16)) and proche(r_[5], r_[7]),
       "énoncé 4 : lignes de rappel depuis le départ et depuis le milieu de la zone de mesure")
    ok(proche(cv16[0][2], r_[5]) and proche(cv16[0][4], r_[1]) and r_[4] < cv16[0][1] < r_[2] and r_[6] > cv16[0][1], "énoncé 4 : la hauteur va de la zone de mesure au départ")
    n_ = noeud(c16, f"$h = {fr(h4)}$ m")
    ok(proche(n_[1], cv16[0][1] + 0.14) and proche(n_[2], (cv16[0][2] + cv16[0][4]) / 2), "énoncé 4 : hauteur écrite le long de sa cote")
# --- Ex4 Q4 : bilan à l'échelle
c20 = code.get("bilan-d-energie-du-skieur", "")
k20 = F_(FIG.EX4_BARRE)
bc20 = [r for r in rectangles(c20) if "fill=fEc" in r[0]]
bt20 = [r for r in rectangles(c20) if "fill=fTh" in r[0]]
ok(len(bc20) == len(bt20) == 1, "Ex4 Q4 : part cinétique et part thermique")
if bc20 and bt20:
    a_, b_ = bc20[0], bt20[0]
    ok(proche(a_[3] - a_[1], k20 * F_(ec4a)) and proche(b_[1], a_[3]) and proche(b_[3] - b_[1], k20 * F_(perte)) and proche(a_[2], b_[2]) and proche(a_[4], b_[4]),
       "Ex4 Q4 : les deux parts bout à bout, à l’échelle")
    ct20 = [c_ for c_ in cotes(c20) if proche(c_[2], c_[4])]
    ok(len(ct20) == 1 and proche(ct20[0][1], a_[1]) and proche(ct20[0][3], b_[3]) and proche(ct20[0][3] - ct20[0][1], k20 * F_(ep4), 0.006) and ct20[0][2] > a_[4],
       "Ex4 Q4 : l’énergie de position perdue couvre les deux parts")
    for r, t_ in ((a_, f"$E_c \\approx {fr(ec4a)}$ J"), (b_, f"${fr(perte)}$ J")):
        n_ = noeud(c20, t_)
        ok(proche(n_[1], (r[1] + r[3]) / 2) and proche(n_[2], (r[2] + r[4]) / 2), f"Ex4 Q4 : « {t_} » au milieu de sa part")
    ok(proche((b_[3] - b_[1]) / (ct20[0][3] - ct20[0][1] if ct20 else 1), F_(perte / ep4), 0.002) and perte / ep4 > F(1, 3), "Ex4 Q4 : plus du tiers, à l’échelle")
# --- carte : le palet sur la glace et la flèche de sa vitesse
c21 = code.get("carte-exercices-energie-cinetique", "")
sol21 = [s for s in segments(c21) if s[0] == "otInk!60, line width=0.8pt" and proche(s[2], s[4])]
cx21, bas21, ym21, rx21 = palet_(c21, "carte")
ok(len(sol21) == 1 and proche(bas21, sol21[0][2]) and sol21[0][1] < cx21 - rx21, "carte : le palet posé sur la glace")
fleche_vitesse(c21, "carte", cx21, ym21, rx21, 8.9)
ok([th.strip() if k != "4" else f"Type brevet : {th.strip()[0].lower()}{th.strip()[1:]}" for k, th in re.findall(r"^\| (\d) \| ([^|]+) \| [^|]+ \|$", CORPS, re.M)]
   == TEXTES["carte-exercices-energie-cinetique"][2:6], "carte : titres des exercices")
# une couleur par énergie : cinétique en orange, de position en bleu, thermique en rouge
for nom, c_ in code.items():
    for r in rectangles(c_):
        for fond_, traits_ in (("fill=fEp", ("cEp",)), ("fill=fEc", ("cEc", "otInk", "otInk!70")), ("fill=fTh", ("otInk",))):
            if fond_ in r[0]:
                ok(r[0].split(",")[0] in traits_, f"{nom} : couleur d’une barre ({r[0]})")
    for n_ in noeuds(c_):
        if n_[3].startswith("$E_p ="):
            ok("text=cEp" in n_[0] or "text=otInk" in n_[0], f"{nom} : couleur de « {n_[3]} »")
        if n_[3].startswith("$E_c =") and "fEc" in c_:
            ok("text=cEc" in n_[0] or "text=otInk" in n_[0], f"{nom} : couleur de « {n_[3]} »")


# --- descriptions des images (exactes)
ALTS_ATTENDUS = [
    "Une crosse de hockey vient de frapper un palet de 160 g posé sur la glace ; le palet part vers le but à la vitesse v = 108 km/h",
    "Calcul en chaîne : v = 108 km/h, divisé par 3,6, donne v = 30 m/s ; 1 m/s = 3,6 km/h et 108 ÷ 3,6 = 30",
    "Calcul en chaîne : m = 0,160 kg et v = 30 m/s, avec Ec = ½ × m × v², donnent Ec = 72 J ; 0,5 × 0,160 × 30² = 72 J",
    "Deux barres à la même échelle : 18 J pour la passe à 15 m/s et 72 J pour le tir à 30 m/s, quatre fois plus haute ; vitesse multipliée par 2, énergie cinétique "
    "multipliée par 4 ; 72 ÷ 18 = 4",
    "Courbe de l’énergie cinétique Ec du palet en joules en fonction de sa vitesse v en m/s : la lecture à 50 J donne 25 m/s ; v² = 2 × 50 ÷ 0,160 = 625, v = √625 = 25 m/s "
    "= 90 km/h",
    "Une corneille en vol lâche sans vitesse une noix de 10 g à la hauteur h = 10 m au-dessus de la route",
    "Barres des énergies de la noix au départ : énergie de position Ep = 0,98 J, énergie cinétique Ec = 0 J, énergie mécanique Em = 0,98 J ; Ep = 0,010 × 9,8 × 10 = 0,98 J",
    "Barres empilées des énergies de la noix : à h = 10 m, Ep = 0,98 J ; à h = 5 m, Ep = 0,49 J et Ec = 0,49 J ; l’énergie mécanique reste Em = 0,98 J ; "
    "Ec = 0,98 − 0,49 = 0,49 J",
    "Calcul en chaîne : Ec = Em = 0,98 J, puis v² = 2 × Ec ÷ m = 196, puis la racine carrée donne v = 14 m/s ; 14 × 3,6 = 50,4 km/h",
    "Deux noix lâchées au-dessus de la route, dessinées à l’échelle : de 10 m, elle arrive au sol à 14 m/s ; de 40 m, quatre fois plus haut, à 28 m/s, deux fois plus vite ; "
    "Ec = 0,5 × 0,010 × 28² = 3,92 J et h = 3,92 ÷ (0,010 × 9,8) = 40 m",
    "Un train roule à 108 km/h vers un passage à niveau situé 500 m plus loin, où un tracteur est arrêté sur la voie ; sans échelle",
    "Un grand carré de 100 petits carrés pour le train et un seul petit carré pour la voiture, chaque petit carré valant 675 000 J ; train : 0,5 × 150 000 × 30² = 67 500 000 J ; "
    "voiture : 0,5 × 1 500 × 30² = 675 000 J ; 67 500 000 ÷ 675 000 = 100",
    "Le train sur la voie au moment où le conducteur voit le tracteur, et le point où il commence à freiner, 30 m plus loin, à la même échelle que le train ; pendant tR = 1 s, "
    "la vitesse reste 30 m/s ; dR = 30 × 1 = 30 m",
    "Barre à l’échelle de la distance d’arrêt : distance de réaction dR = 30 m puis distance de freinage dF = 900 m, en tout dA = 930 m, qui dépasse le passage à niveau situé "
    "à 500 m ; dA = 30 + 900 = 930 m",
    "Graphique de la distance de freinage dF en mètres en fonction de la vitesse v en km/h : les cinq points du document sont sur une courbe, pas sur la droite en pointillés "
    "qui passe par l’origine et par le point à 54 km/h, et qui donnerait 450 m à 108 km/h ; à vitesse doublée, 225 m deviennent 900 m, quatre fois plus",
    "Profil de la piste de ski de vitesse : un skieur recroquevillé descend la pente raide depuis le départ ; la zone de mesure est plus bas, et la hauteur descendue entre "
    "le départ et la zone de mesure vaut h = 400 m ; sans échelle",
    "Calcul en chaîne : v = 255,5 km/h, divisé par 3,6, donne v ≈ 71,0 m/s ; 255,5 ÷ 3,6 ≈ 70,97, soit environ 71,0 m/s au dixième",
    "Calcul en chaîne : m = 100 kg et v ≈ 71,0 m/s, avec Ec = ½ × m × v², donnent Ec ≈ 252 000 J ; 0,5 × 100 × 71,0² = 252 050 J",
    "Calcul en chaîne : m = 100 kg et h = 400 m, multipliés par g = 9,8 N/kg, donnent 392 000 J ; m × g × h = 100 × 9,8 × 400 = 392 000 J",
    "Barre à l’échelle de l’énergie de position perdue, 392 000 J, partagée entre l’énergie cinétique du skieur, Ec ≈ 252 000 J, et l’énergie thermique due aux frottements, "
    "140 000 J ; 392 000 − 252 000 = 140 000 J, plus du tiers de l’énergie",
    "Aperçu : exercices corrigés sur l’énergie cinétique en 3e, avec un palet de hockey qui glisse et la flèche de sa vitesse",
]
ok([f["alt"] for f in INFO["figures"]] == ALTS_ATTENDUS, "descriptions des images ≠ attendues")


def txt(x, d=None):
    return fr(x, d).replace("\\,", " ").replace("{,}", ",")


ok(f"v² = 2 × {txt(ecv)} ÷ {txt(m1, 3)} = {txt(v2v)}, v = √{txt(v2v)} = {txt(vv)} m/s = {txt(vvk)} km/h" in ALTS_ATTENDUS[4]
   and f"train : 0,5 × {txt(m3)} × {txt(v3)}² = {txt(ec3)} J" in ALTS_ATTENDUS[11] and f"dA = {txt(dR)} + {txt(dF)} = {txt(dA)} m" in ALTS_ATTENDUS[13]
   and f"{txt(ep4)} − {txt(ec4a)} = {txt(perte)} J" in ALTS_ATTENDUS[19] and f"0,5 × {txt(m4)} × {txt(v4a, 1)}² = {txt(ec4)} J" in ALTS_ATTENDUS[17], "descriptions : valeurs recalculées")
FAQ_ATTENDUE = [
    ["Comment calculer l’énergie cinétique ?",
     "Avec Ec = ½ × m × v², où m est la masse en kilogrammes, v la vitesse en mètres par seconde et Ec l’énergie cinétique en joules. Un ballon de 0,4 kg lancé à 20 m/s "
     "a une énergie cinétique de 0,5 × 0,4 × 20² = 80 J."],
    ["Quelle est l’unité de l’énergie cinétique ?",
     "Le joule, de symbole J. Pour obtenir des joules avec Ec = ½ × m × v², la masse doit être en kilogrammes et la vitesse en mètres par seconde : une vitesse en km/h "
     "se divise d’abord par 3,6. Un objet de 2 kg qui va à 18 km/h, c’est-à-dire à 18 ÷ 3,6 = 5 m/s, a une énergie cinétique de 0,5 × 2 × 5² = 25 J."],
    ["Que devient l’énergie cinétique quand la vitesse double ?",
     "Elle est multipliée par 4, car la vitesse est au carré dans Ec = ½ × m × v² : 2² = 4. Si la vitesse triple, l’énergie cinétique est multipliée par 3² = 9. "
     "À l’inverse, à vitesse divisée par 2, l’énergie cinétique est divisée par 4."],
    ["Comment calculer une vitesse à partir de l’énergie cinétique ?",
     "On isole v² dans Ec = ½ × m × v² : v² = 2 × Ec ÷ m, puis on prend la racine carrée. Pour un objet de 3 kg qui a une énergie cinétique de 150 J, "
     "v² = 2 × 150 ÷ 3 = 100, donc v = 10 m/s."],
    ["Qu’est-ce que l’énergie mécanique ?",
     "C’est la somme de l’énergie cinétique, liée à la vitesse, et de l’énergie de position, liée à la hauteur : Em = Ec + Ep. Pendant une chute sans frottements, "
     "elle se conserve : l’énergie de position diminue et l’énergie cinétique augmente d’autant. Avec des frottements, une partie est convertie en énergie thermique."],
    ["Quelle est la différence entre distance de réaction, de freinage et d’arrêt ?",
     "La distance de réaction est parcourue pendant le temps de réaction du conducteur, avant qu’il freine : à 18 m/s, avec un temps de réaction de 1 s, elle vaut "
     "18 × 1 = 18 m. La distance de freinage est parcourue pendant le freinage. La distance d’arrêt est leur somme : avec une distance de freinage de 24 m, "
     "elle vaut 18 + 24 = 42 m."],
]
ok(INFO["faq"] == FAQ_ATTENDUE, "FAQ ≠ attendue")
PLAT = re.sub(r"\\[,;]", " ", CORPS.replace("{,}", ",")).replace("$", "")
for deja in ("ballon", "0,4 kg", "20 m/s", "80 J", "18 km/h", "5 m/s", "25 J", "3 kg", "150 J", "10 m/s", "18 m/s", "18 m", "24 m", "42 m"):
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

EXAMEN = "Type brevet"
ok(len(INFO["titreSeo"]) <= 65, f"titreSeo trop long ({len(INFO['titreSeo'])})")
ok(140 <= len(INFO["description"]) <= 160, f"description : {len(INFO['description'])} caractères")
ok(all(re.search(r"\b4 exercices\b", INFO[c_]) for c_ in ("description", "chapo", "resume")), "nombre d'exercices annoncé")
ok(INFO["niveaux"] == ["Collège"] and INFO["theme"] == "3e · Énergie cinétique" and INFO.get("section") == "3e" and "chapitresLies" not in INFO
   and "anciennesAdresses" not in INFO, "niveau, thème et classe")
ok(ICI.parent.name == "exercices-corriges-physique-chimie" and INFO["slug"] == SLUG == "energie-cinetique-3e" and INFO["titreCourt"] == "Énergie cinétique",
   "rubrique, adresse et titre court")
ok(INFO["titre"] == "Énergie cinétique : exercices corrigés (3e)" and "type bac" not in TEXTE.lower() and " bac " not in TEXTE.lower(), "titre ; pas de « bac » au collège")
ok(INFO["titreSeo"] == "Énergie cinétique : exercices corrigés 3e, type brevet", "titre pour les moteurs de recherche")
ok(INFO["chapo"] == "Calculer une énergie cinétique avec Ec = ½ × m × v², convertir une vitesse en m/s, voir pourquoi l’énergie est multipliée par 4 quand "
   "la vitesse double, suivre la conversion de l’énergie de position en énergie cinétique, calculer une distance d’arrêt, puis un exercice type brevet sur le record "
   "du monde de ski de vitesse : 4 exercices de physique-chimie corrigés pas à pas, avec un schéma à chaque question." and INFO["resume"] == "4 exercices : "
   "Ec = ½ × m × v², énergie de position, distance d’arrêt, type brevet", "chapeau et résumé")
ok(INFO["description"] == "4 exercices corrigés sur l’énergie cinétique en 3e : Ec = ½ × m × v², vitesse en m/s, énergie de position, distance d’arrêt, type brevet sur "
   "le ski de vitesse.", "description")
ok(INFO["ordre"] == 11 and INFO["vignette"] == "carte-exercices-energie-cinetique", "ordre et vignette")
ordres = {json.loads(p_.read_text(encoding="utf-8").split("\n---\n")[0].removeprefix("---\n")).get("ordre")
          for p_ in (FRONT / "contenu" / "exercices-corriges-physique-chimie").glob("*/formulaire.md") if p_.parent.name != SLUG}
ok(INFO["ordre"] not in ordres, f"ordre déjà pris par une autre page ({sorted(o for o in ordres if o is not None)})")
ok(len(INFO["motsCles"]) == len(set(INFO["motsCles"])) >= 10 and INFO["motsCles"][0] == "exercices corrigés énergie cinétique"
   and "unité de l’énergie cinétique" in INFO["motsCles"], "mots-clés")
ok("Les exercices vont du **calcul d’une énergie cinétique** à un **exercice type brevet**" in CORPS
   and "(kilogrammes, mètres par seconde, mètres)" in CORPS, "conseils de l’introduction")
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
THEMES = ["*Énergie cinétique, conversion des vitesses, influence de la vitesse · Facile · 15 minutes*",
          "*Énergie de position, énergie cinétique, conservation de l’énergie · Moyen · 25 minutes*",
          "*Énergie cinétique, distance de réaction, distance de freinage, distance d’arrêt · Moyen · 25 minutes*",
          "*Énergie cinétique, énergie de position, conversions d’énergie · Type brevet · 30 minutes*"]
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
        ok(qq.index("[IMAGE_") < qq.index("::: resultat"), f"Ex{k} « {qq.splitlines()[0]} » : le schéma doit précéder le résultat")
ok(CORPS.count("[ABONNEMENT]") == 1 and CORPS.count("[OUTIL]") == 0 and "outil" not in INFO, "marqueurs : abonnement, pas d’outil")
ok(CORPS.index("## Exercice 2") < CORPS.index("[ABONNEMENT]") < CORPS.index("## Exercice 3"), "abonnement après l’exercice 2")
ok(CORPS.count("[CORRECTION]") == CORPS.count("[FIN_CORRECTION]") == 4
   and all(l_ in ("[CORRECTION]", "[FIN_CORRECTION]") for l_ in re.findall(r"^.*\[(?:FIN_)?CORRECTION\].*$", CORPS, re.M)), "4 corrections repliées, marqueurs seuls sur leur ligne")
ok("«" not in CORPS and "»" not in CORPS, "pas de guillemets dans les exercices")
ok(INFO["liees"] == ["physique-chimie/formules-physique-chimie-brevet", "exercices-corriges-physique-chimie/vitesse-4e", "exercices-corriges-physique-chimie/poids-et-masse-3e",
                     "physique-chimie/unites-si-constantes-physiques", "exercices-corriges-physique-chimie/energie-mecanique-premiere"], "pages liées")
for chemin in INFO["liees"]:
    ok((FRONT / "contenu" / chemin / "formulaire.md").exists(), f"page liée introuvable : {chemin}")
brevet = (FRONT / "contenu" / "physique-chimie" / "formules-physique-chimie-brevet" / "formulaire.md").read_text(encoding="utf-8")
retour = json.loads(brevet.split("\n---\n")[0].removeprefix("---\n"))
ok(f"exercices-corriges-physique-chimie/{SLUG}" in retour.get("liees", []), "lien retour absent : formules du brevet")
partie_vii = brevet.split("## VII. L’énergie cinétique et la conservation de l’énergie {Collège}", 1)[-1].split("## VIII.", 1)[0]
ok(f"Les [exercices corrigés sur l’énergie cinétique](/ressources-gratuites/exercices-corriges-physique-chimie/{SLUG}/) entraînent à ces calculs" in partie_vii
   and "## VII. L’énergie cinétique" in brevet, "lien dans le texte absent : partie VII des formules du brevet")
for lien in re.findall(r"\]\((/ressources-gratuites/[^)]*)\)", CORPS):
    ok(lien.endswith("/"), f"lien sans « / » final : {lien}")
    ok((FRONT / "contenu" / lien.removeprefix("/ressources-gratuites/").strip("/") / "formulaire.md").exists(), f"lien mort : {lien}")
ok(len(re.findall(r"\]\((/ressources-gratuites/[^)]*)\)", CORPS)) == 4, "quatre liens dans le texte")
# lien vers la suite, au lycée : à la fin du paragraphe des liens
ok("reviennent sur l’intensité de la pesanteur $g$. Au lycée, les [exercices corrigés sur l’énergie mécanique]"
   "(/ressources-gratuites/exercices-corriges-physique-chimie/energie-mecanique-premiere/) ajoutent l’énergie potentielle de pesanteur, la conservation "
   "de l’énergie mécanique et les frottements.\n" in CORPS, "lien vers l’énergie mécanique (Première) : fin du paragraphe des liens")
# redirection de l'ancien chapitre « énergie cinétique et sécurité routière » (3e) (retraits.mjs)
retraits = (FRONT / "scripts" / "ressources" / "retraits.mjs").read_text(encoding="utf-8")
bloc_r = re.search(rf"'{SLUG}': \[(.*?)\]", retraits, re.S)
CHAP = {"3e/energie-cinetique-et-securite-routiere"}
ok(bloc_r is not None and set(re.findall(r"'([^']+)'", bloc_r.group(1))) == CHAP, "retraits.mjs : le chapitre de l’énergie cinétique n’est pas redirigé vers la page")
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
    ok(not re.search(r"(?<![\\A-Za-z])(imes|frac|dfrac|times|div|approx|text|mathrm|qquad|quad|vec|left|right|sqrt)\b", f_), f"commande LaTeX sans antislash : {f_[:40]}")
    ok(f_.count("{") == f_.count("}") and f_.count("\\left") == f_.count("\\right"), f"accolades ou parenthèses déséquilibrées : {f_[:40]}")
    ok(f_.count("\\begin{aligned}") == f_.count("\\end{aligned}"), f"bloc aligné mal fermé : {f_[:40]}")
# unités : jamais un résultat sans unité dans un encadré « résultat »
UNITES_TXT = r"(?:kg|g|t|J|m|km|s|m/s|km/h|N/kg|fois)"
for k in sorted(CO):
    for r_ in boites(CO[k], "resultat"):
        for m in re.finditer(r"\$([^$]*\d[^$]*)\$(?!\s*" + UNITES_TXT + r"(?![\w]))", r_):
            ok(False, f"Ex{k} : nombre sans unité dans un résultat ({m.group(1)})")
# contextes : pas déjà dans les pages liées, les autres exercices de physique-chimie ni les chapitres du site
CHANTIER = FRONT / "cours" / "format_v1" / "chantier"
chapitres = []
for dossier, num in (("3e-pc", "527"), ("3e-pc", "526"), ("3e-pc", "523"), ("4e-pc", "542"), ("4e-pc", "540"), ("5e-pc", "558"), ("5e-pc", "556"),
                     ("premiere-pc", "492"), ("premiere-pc", "493")):
    d_ = next(CHANTIER.joinpath(dossier).glob(f"{num}_*"), None)
    ok(d_ is not None, f"chapitre {num} introuvable")
    if d_:
        chapitres += [p_.read_text(encoding="utf-8") for p_ in d_.glob("*.txt")]
ok(len(chapitres) >= 30, f"chapitres du site : cours, fiches et exercices lus ({len(chapitres)})")
autres = [(FRONT / "contenu" / chemin / "formulaire.md").read_text(encoding="utf-8") for chemin in INFO["liees"]]
autres += [p_.read_text(encoding="utf-8") for p_ in (FRONT / "contenu" / "exercices-corriges-physique-chimie").glob("*/formulaire.md") if p_.parent.name != SLUG]
autres += [(FRONT / "contenu" / "physique-chimie" / n_ / "formulaire.md").read_text(encoding="utf-8") for n_ in ("formules-de-mecanique", "formulaire-mecanique-prepa")]
for autre in autres + chapitres:
    for propre in ("hockey", "corneille", "noix", "TER", "tracteur", "passage à niveau", "ski de vitesse", "Vars", "Margaux", "255,5", "255{,}5", "150 t", "$150$ t",
                   "160 g", "$160$ g", "0,98 J", "$0{,}98$ J", "67 500 000", "67\\,500\\,000", "392 000", "392\\,000"):
        ok(not re.search(rf"(?<![\w]){re.escape(propre)}(?![\w])", autre), f"contexte déjà présent dans une page voisine : {propre}")
for mot in ("cycliste", "vélo", "scooter", "crash-test", "moto", "car scolaire", "VAE", "téléphone", "panneau", "TGV", "téléski", "voiture de 1 000 kg", "1 200 kg",
            "45 km/h", "12,5 m/s", "78 125", "312 500", "64 km/h", "250 kg", "85 kg", "12 t", "sprinteur", "bille", "pendule", "skateboard", "roller", "toboggan",
            "montagnes russes", "balançoire", "barrage", "éolienne"):
    ok(not re.search(rf"(?<![\w-]){re.escape(mot)}(?![\w])", PLAT), f"contexte repris d’un chapitre du site ou d’une page liée : {mot}")

ok(stats["egalites"] >= 255 and stats["arrondis"] >= 27 and stats["comparaisons"] >= 5 and stats["unites"] >= 70 and stats["symboles"] >= 235 and stats["nommees"] >= 58,
   f"relations lues : {stats}")
print(f"{controles} contrôles ({stats['egalites']} égalités, {stats['arrondis']} arrondis, {stats['comparaisons']} comparaisons, "
      f"{stats['unites']} avec unités des deux côtés, {stats['symboles']} unités de grandeurs nommées, {stats['nommees']} relations entre grandeurs nommées), "
      f"{len(erreurs)} erreur(s)")
for e_ in erreurs[:40]:
    print("  ✗", e_)
sys.exit(1 if erreurs else 0)
