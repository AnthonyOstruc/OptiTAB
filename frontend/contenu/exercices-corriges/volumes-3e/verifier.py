# -*- coding: utf-8 -*-
"""Vérification de la page « Exercices corrigés sur les volumes : 3e ».

    python -X utf8 contenu/exercices-corriges/volumes-3e/verifier.py

1. Chaque relation entre nombres écrite dans la page (« = », « ≈ », « < »,
   « > », « \\leq ») est recalculée exactement avec sympy, π compris : une
   égalité doit être exacte, un « ≈ » doit être l'arrondi au nombre de
   décimales écrit, une comparaison doit être vraie. Les calculs écrits en texte
   (FAQ, textes des images) sont recalculés aussi.
2. Les données sont lues dans les énoncés de la page ; chaque réponse est
   recalculée à partir d'elles seules, puis chaque phrase d'étape, de résultat
   et d'erreur fréquente est refaite avec ces valeurs et cherchée dans la page.
3. Les schémas ont les données de la page et sont rigoureux : mêmes valeurs
   que l'énoncé, même échelle pour les solides d'une même figure, ellipses de
   rapport sin(élévation), génératrices des cônes tangentes à la base (contrôle
   dans figures.py), nombre d'arêtes et d'arcs cachés en pointillés, cuve en
   coupe et barres à l'échelle ; les schémas des énoncés ne donnent pas les
   réponses.
4. Référencement et forme de la page (4 exercices, consigne du 08/12/2026 ;
   en 3e, le dernier exercice est « Type brevet »).
"""
import json
import math
import re
import sys
from fractions import Fraction as F
from pathlib import Path

import sympy as sp

ICI = Path(__file__).resolve().parent
FRONT = ICI.parents[2]
TEXTE = (ICI / "formulaire.md").read_text(encoding="utf-8")
INFO = json.loads(TEXTE.split("---")[1])
CORPS = TEXTE.split("<!-- optitab:1 -->", 1)[1]
erreurs = []
controles = 0


def ok(cond, quoi):
    global controles
    controles += 1
    if not cond:
        erreurs.append(quoi)


def ecrit(fragment, quoi):
    ok(fragment in CORPS, f"absent de la page : {quoi} ({fragment})")


def n(x, k=None):
    """Écriture LaTeX à la française : 28\\,800 ; 17{,}7 ; 2\\,880\\,000\\,000. Sans k, x doit être un décimal exact."""
    x = F(x)
    if k is None:
        k = 0
        while (x * 10 ** k).denominator != 1:
            k += 1
            ok(k <= 8, f"décimal exact attendu : {x}")
            if k > 8:
                break
    s = f"{float(x):.{k}f}" if k < 9 else str(float(x))
    neg = s.startswith("-")
    e, _, dc = s.lstrip("-").partition(".")
    groupes = []
    while len(e) > 3:
        groupes.insert(0, e[-3:])
        e = e[:-3]
    e = "\\,".join([e] + groupes)
    return ("-" if neg else "") + e + ("{,}" + dc if dc else "")


def t_(x, k=None):
    """Écriture en texte simple (FAQ, textes des images) : 28 800 ; 17,7."""
    return n(x, k).replace("{,}", ",").replace("\\,", " ")


def r_(x, k):
    """Arrondi de x (nombre réel) à k décimales, en Fraction."""
    return F(round(float(x) * 10 ** k)) / 10 ** k


sys.path.insert(0, str(ICI / "figures"))
import figures as FIG  # noqa: E402

PI = math.pi


# ---------------------------------------------------------------- Lecture des nombres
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
            if j >= len(s) or s[j] != "{":
                return None
            f1 = accolade(s, j)
            if f1 + 1 >= len(s) or s[f1 + 1] != "{":
                return None
            f2 = accolade(s, f1 + 1)
            s = s[:i] + f"(({s[j + 1:f1]})/({s[f1 + 2:f2]}))" + s[f2 + 1:]
    return s


UNITES = r"\\text\{\s*(?:cm|dm|mm|m|L)\s*\}(?:\^\{?[23]\}?)?"


def sans_milliers(s):
    return re.sub(r"(?<=\d)\\,(?=\d{3}(?!\d))", "", s)


def valeur(s):
    """Valeur exacte (sympy) d'une expression numérique LaTeX, π compris, ou None."""
    s = re.sub(UNITES, "", s).strip()
    if not s:
        return None
    s = sans_milliers(s)
    s = s.replace("\\left", "").replace("\\right", "")
    s = s.replace("{,}", ".").replace("\\times", "*").replace("\\div", "/").replace("\\ ", " ").replace("\\,", " ")
    s = re.sub(r"(\d)\s*\\pi", r"\1*\\pi", s)
    s = re.sub(r"\)\s*\\pi", r")*\\pi", s)
    s = dfrac(s)
    if s is None:
        return None
    s = s.replace("\\pi", "PI")
    if re.search(r"[A-Za-z\\_'\[\];:]", s.replace("PI", "")):
        return None
    s = s.replace("{", "(").replace("}", ")").replace("^", "**")
    s = re.sub(r"(\d+\.\d+|\d+)", r"R('\1')", s)
    try:
        v = eval(s, {"R": sp.Rational, "PI": sp.pi, "__builtins__": {}})
    except Exception:
        return None
    return sp.nsimplify(v) if not isinstance(v, sp.Basic) else v


def lire(motif, n_, quoi):
    """Nombres lus dans la page (groupes du motif), en fractions exactes."""
    m = re.search(motif, CORPS)
    ok(m is not None, f"donnée illisible dans la page : {quoi}")
    if m is None:
        return [F(-999)] * n_
    vals = []
    for g in m.groups():
        v = valeur(g)
        vals.append(F(str(v)) if v is not None and v.is_Rational else None)
    ok(len(vals) == n_ and None not in vals, f"donnée illisible dans la page : {quoi} {m.groups()}")
    return [v if v is not None else F(-999) for v in vals]


NB = r"(\d+(?:\\,\d{3})*(?:\{,\}\d+)?)"

# ---------------------------------------------------------------- Données lues dans les énoncés (pas dans les figures)
L1, l1, h1 = lire(rf"\*\*pavé droit\*\* de \${NB}\$ cm de long, \${NB}\$ cm de large et \${NB}\$ cm de haut", 3, "Ex1 jardinière")
D1, H1 = lire(rf"un pot \*\*cylindrique\*\* de \${NB}\$ cm de diamètre et de \${NB}\$ cm de haut", 2, "Ex1 pot")
C1, HA = lire(rf"les côtés de l’angle droit mesurent \${NB}\$ cm, et sa hauteur est de \${NB}\$ cm", 2, "Ex1 jardinière d’angle")
SAC, = lire(rf"Le terreau est vendu en sacs de \${NB}\$ L\.", 1, "Ex1 sacs")
CP2, HP2 = lire(rf"une \*\*pyramide\*\* à base carrée de \${NB}\$ cm de côté et de \${NB}\$ cm de hauteur", 2, "Ex2 pyramide")
DC2, HC2 = lire(rf"un \*\*cône\*\* de révolution de \${NB}\$ cm de diamètre et de \${NB}\$ cm de hauteur", 2, "Ex2 cône")
DB2, = lire(rf"une truffe en forme de \*\*boule\*\* de \${NB}\$ cm de diamètre", 1, "Ex2 truffe")
NBAL, LIT = lire(rf"Un ballotin contient \${NB}\$ chocolats de chaque forme : combien de ballotins complets peut-on remplir avec \${NB}\$ L de chocolat fondu", 2, "Ex2 ballotin")
C3, H3 = lire(rf"\*\*pyramide\*\* régulière à base carrée, de \${NB}\$ m de côté et de \${NB}\$ m de hauteur", 2, "Ex3 salle")
E3, E3b = lire(rf"\*\*maquette au \$1/{NB}\$\*\* : toutes les longueurs réelles sont divisées par \${NB}\$", 2, "Ex3 échelle")
VPP, = lire(rf"une autre réduction de la pyramide, de volume \${NB}\$ cm³", 1, "Ex3 presse-papier")
D4, H4 = lire(rf"\*\*cuve cylindrique\*\* de \${NB}\$ m de diamètre intérieur et de \${NB}\$ m de hauteur intérieure", 2, "Ex4 cuve")
J4, NV, LV, PMAX = lire(rf"vide la cuve tous les \${NB}\$ jours\. Le troupeau compte \${NB}\$ vaches, et chaque vache donne en moyenne \${NB}\$ L de lait par jour\. "
                        rf"Pour des raisons d’hygiène, la cuve ne doit pas être remplie à plus de \${NB}\$ % de sa contenance\.", 4, "Ex4 ferme")
NV2, K4 = lire(rf"L’éleveur veut passer à \${NB}\$ vaches\. La cuve actuelle suffira-t-elle encore \? Sinon, une cuve qui est un \*\*agrandissement de rapport \${NB}\$\*\*", 2, "Ex4 projet")
ok(E3 == E3b, "Ex3 : échelle 1/200 et division par 200")

# les figures utilisent les mêmes données
ok(FIG.EX1_PAVE == (L1, l1, h1) and FIG.EX1_POT == (D1, H1) and FIG.EX1_ANGLE == (C1, HA) and FIG.EX1_SAC == SAC, "figures ≠ énoncé (Ex1)")
ok(FIG.EX2_PYR == (CP2, HP2) and FIG.EX2_CONE == (DC2, HC2) and FIG.EX2_BOULE == DB2 and FIG.EX2_BALLOTIN == NBAL, "figures ≠ énoncé (Ex2)")
ok(FIG.EX3_PYR == (C3, H3) and FIG.EX3_ECHELLE == E3 and FIG.EX3_PRESSE == VPP, "figures ≠ énoncé (Ex3)")
ok(FIG.EX4_CUVE == (D4, H4) and (FIG.EX4_VACHES, FIG.EX4_LAIT, FIG.EX4_JOURS, FIG.EX4_MAX) == (NV, LV, J4, PMAX) and (FIG.EX4_VACHES2, FIG.EX4_K) == (NV2, K4),
   "figures ≠ énoncé (Ex4)")

# ---------------------------------------------------------------- 1. Chaque relation entre nombres
OPS = r"(=|<|>|\\leq|\\geq|\\neq|\\approx)"
stats = {"egalites": 0, "arrondis": 0, "comparaisons": 0, "illisibles": 0, "algebre": 0}


def enonces(txt):
    res = []
    for bloc in re.findall(r"\$\$(.+?)\$\$", txt, re.S):
        bloc = re.sub(r"\\(begin|end)\{aligned\}", " ", bloc)
        courant = None
        for ligne in bloc.split("\\\\"):
            ligne = " ".join(ligne.split())
            if not ligne:
                continue
            suite = ligne.startswith("&")
            ligne = ligne.replace("&", " ")
            if suite and courant is not None:
                courant += " " + ligne
            else:
                if courant is not None:
                    res.append(courant)
                courant = ligne
        if courant is not None:
            res.append(courant)
    res += re.findall(r"\$([^$]+)\$", re.sub(r"\$\$.+?\$\$", " ", txt, flags=re.S))
    return [" ".join(r.split()) for r in res]


def algebrique(m):
    """Membre qui contient une lettre (inconnue, nom de grandeur) hors des commandes LaTeX et des unités."""
    m = re.sub(UNITES, "", m)
    return re.search(r"[A-Za-z]", re.sub(r"\\[A-Za-z]+", "", m)) is not None


def decimales(ecrit_):
    m = re.fullmatch(r"-?\d+(?:\\,\d{3})*(?:\{,\}(\d+))?", re.sub(UNITES, "", ecrit_).strip())
    return None if m is None else len(m.group(1) or "")


def relations(brut, ou):
    morceaux = re.split(OPS, brut)
    if len(morceaux) < 3:
        return
    membres, ops = morceaux[0::2], morceaux[1::2]
    vals = [valeur(m) for m in membres]
    for i, op in enumerate(ops):
        a, b = vals[i], vals[i + 1]
        if a is None or b is None:
            if not re.sub(UNITES, "", membres[i]).strip() or not re.sub(UNITES, "", membres[i + 1]).strip():
                continue
            if algebrique(membres[i]) or algebrique(membres[i + 1]):
                stats["algebre"] += 1
                continue
            stats["illisibles"] += 1
            ok(False, f"{ou} : relation illisible « {brut} »")
            continue
        if op == "\\approx":
            k = decimales(membres[i + 1])
            ok(k is not None, f"{ou} : arrondi illisible « {brut} »")
            if k is None:
                continue
            stats["arrondis"] += 1
            ok(abs(float(a) - float(b)) <= 0.5 * 10 ** -k + 1e-12, f"{ou} : arrondi faux « {brut} » ({float(a)})")
        elif op == "=":
            stats["egalites"] += 1
            ok(sp.simplify(a - b) == 0, f"{ou} : égalité fausse « {brut} » ({membres[i].strip()} = {float(a)}, pas {float(b)})")
        else:
            fa, fb = float(a), float(b)
            stats["comparaisons"] += 1
            ok({"<": fa < fb, ">": fa > fb, "\\leq": fa <= fb, "\\geq": fa >= fb, "\\neq": fa != fb}[op], f"{ou} : comparaison fausse « {brut} »")


parties = re.split(r"^## Exercice (\d+) :", CORPS, flags=re.M)
for i in range(1, len(parties), 2):
    for brut in enonces(parties[i + 1]):
        relations(brut, f"Ex{parties[i]}")
for brut in enonces(parties[0]):
    relations(brut, "introduction")
ok(stats["egalites"] >= 80 and stats["arrondis"] >= 17 and stats["comparaisons"] >= 2 and stats["illisibles"] == 0 and stats["algebre"] <= 38,
   f"relations lues : {stats}")

# calculs écrits en texte simple (FAQ, textes des images) : « π × 25 × 10 = 250π ≈ 785,4 »
texte_stats = {"FAQ": 0, "images": 0}
NT = r"\d+(?: \d{3})*(?:,\d+)?[²³]?π?"
TERME = rf"(?:π|{NT}(?:/{NT})?)"
EXPR = rf"{TERME}(?: [×÷+−] {TERME})*"


def calcul_texte(e):
    e = re.sub(r"(\d) (\d{3})", r"\1\2", e)
    e = re.sub(r"(\d) (\d{3})", r"\1\2", e)
    e = e.replace(",", ".").replace("×", "*").replace("÷", "/").replace("−", "-").replace("²", "**2").replace("³", "**3")
    e = re.sub(r"(\d)π", r"\1*PI", e).replace("π", "PI")
    e = re.sub(r"(\d+\.\d+|\d+)", r"R('\1')", e)
    return eval(e, {"R": sp.Rational, "PI": sp.pi, "__builtins__": {}})


def relations_texte(txt, ou, cle):
    for m in re.finditer(rf"(?<![\d,])(?<![×÷+−] ){EXPR}(?: (?:=|≈) {EXPR})+(?![\d,]\d)(?! [×÷+−] )", txt):
        morceaux = re.split(r" (=|≈) ", m.group(0))
        membres, ops = morceaux[0::2], morceaux[1::2]
        vals = [calcul_texte(x) for x in membres]
        for i, op in enumerate(ops):
            texte_stats[cle] += 1
            if op == "=":
                ok(sp.simplify(vals[i] - vals[i + 1]) == 0, f"{ou} : calcul faux « {m.group(0)} »")
            else:
                dec = membres[i + 1].split(",")[1] if "," in membres[i + 1] else ""
                ok(abs(float(vals[i]) - float(vals[i + 1])) <= 0.5 * 10 ** -len(dec) + 1e-12, f"{ou} : arrondi faux « {m.group(0)} »")


# ---------------------------------------------------------------- 2. Chaque réponse, recalculée depuis l'énoncé
# Exercice 1 : les jardinières
BASE1 = L1 * l1
V1 = BASE1 * h1
R1 = D1 / 2
VPOT = R1 ** 2 * H1                        # × π
VPOT_N = float(VPOT) * PI
VA = C1 * C1 / 2 * HA
TOT = F(V1, 1000) + r_(VPOT_N / 1000, 3) + F(VA, 1000)
NS = math.ceil(float(TOT) / float(SAC))
ok(NS == 3 and F(V1, 1000) < SAC * NS, "Ex1 : 3 sacs (la phrase « deux sacs ne suffisent pas » en dépend)")
for phrase, quoi in (
        (rf"La base est un rectangle de ${n(L1)}$ cm sur ${n(l1)}$ cm, d’aire ${n(L1)} \times {n(l1)} = {n(BASE1)}$ cm², et la hauteur vaut ${n(h1)}$ cm :", "Ex1 Q1 : base"),
        (rf"V = {n(BASE1)} \times {n(h1)} = {n(V1)} \text{{ cm}}^3", "Ex1 Q1 : volume"),
        (rf"$1$ L $= 1\,000$ cm³, donc on divise par $1\,000$ : ${n(V1)} \div 1\,000 = {n(F(V1, 1000))}$.", "Ex1 Q1 : litres"),
        (rf"La jardinière a un volume de ${n(V1)}$ cm³, soit ${n(F(V1, 1000))}$ L.", "Ex1 Q1"),
        (rf"Diviser par $100$ au lieu de $1\,000$ : ${n(V1)} \div 100 = {n(F(V1, 100))}$ L, dix fois trop.", "Ex1 Q1 : erreur"),
        (rf"$r = {n(D1)} \div 2 = {n(R1)}$ cm.", "Ex1 Q2 : rayon"),
        (rf"V &= \pi \times {n(R1)}^2 \times {n(H1)} \\", "Ex1 Q2 : formule"),
        (rf"&= \pi \times {n(R1 ** 2)} \times {n(H1)} = {n(VPOT)}\pi \text{{ cm}}^3 \\", "Ex1 Q2 : valeur exacte"),
        (rf"&\approx {n(r_(VPOT_N, 0))} \text{{ cm}}^3", "Ex1 Q2 : arrondi"),
        (rf"En litres : ${n(r_(VPOT_N, 0))} \div 1\,000 = {n(r_(VPOT_N, 0) / 1000)}$, soit ${n(r_(VPOT_N / 1000, 1))}$ L au dixième près.", "Ex1 Q2 : litres"),
        (rf"Le pot a un volume de ${n(VPOT)}\pi$ cm³ (valeur exacte), soit environ ${n(r_(VPOT_N / 1000, 1))}$ L.", "Ex1 Q2"),
        (rf"$\pi \times {n(D1)}^2 \times {n(H1)} = {n(D1 ** 2 * H1)}\pi \approx {n(r_(float(D1 ** 2 * H1) * PI, 0))}$ cm³, quatre fois trop", "Ex1 Q2 : erreur"),
        (rf"\text{{aire de la base}} &= \dfrac{{{n(C1)} \times {n(C1)}}}{{2}} \\", "Ex1 Q3 : base"),
        (rf"&= \dfrac{{{n(C1 * C1)}}}{{2}} = {n(C1 * C1 / 2)} \text{{ cm}}^2", "Ex1 Q3 : aire de la base"),
        (rf"$V = {n(C1 * C1 / 2)} \times {n(HA)} = {n(VA)}$ cm³, et ${n(VA)} \div 1\,000 = {n(VA / 1000)}$ L.", "Ex1 Q3 : volume"),
        (rf"La jardinière d’angle a un volume de ${n(VA)}$ cm³, soit ${n(VA / 1000)}$ L.", "Ex1 Q3"),
        (rf"${n(C1)} \times {n(C1)} \times {n(HA)} = {n(C1 * C1 * HA)}$ cm³, c’est le volume d’un pavé droit, le double de celui du prisme.", "Ex1 Q3 : erreur"),
        (rf"${n(F(V1, 1000))} + {n(r_(VPOT_N / 1000, 3))} + {n(VA / 1000)} = {n(TOT)}$, soit environ ${n(r_(TOT, 1))}$ L de terreau.", "Ex1 Q4 : total"),
        (rf"${n(TOT)} \div {n(SAC)} \approx {n(r_(TOT / SAC, 1))}$ : deux sacs ne suffisent pas, il en faut ${NS}$, soit ${NS} \times {n(SAC)} = {n(NS * SAC)}$ L.", "Ex1 Q4 : sacs"),
        (rf"Lina doit acheter ${NS}$ sacs de terreau ; il lui restera environ ${n(NS * SAC)} - {n(r_(TOT, 1))} = {n(NS * SAC - r_(TOT, 1))}$ L.", "Ex1 Q4"),
        (rf"Arrondir ${n(r_(TOT / SAC, 1))}$ à ${NS - 1}$ sacs : avec ${NS - 1} \times {n(SAC)} = {n((NS - 1) * SAC)}$ L, il manquerait environ ${n(r_(TOT, 1))} - {n((NS - 1) * SAC)} = {n(r_(TOT, 1) - (NS - 1) * SAC)}$ L de terreau.", "Ex1 Q4 : erreur")):
    ecrit(phrase, quoi)

# Exercice 2 : les chocolats
VPYR = CP2 * CP2 * HP2 / 3
RC = DC2 / 2
VCONE = RC ** 2 * HC2 / 3                  # × π
RB = DB2 / 2
VBOULE = F(4, 3) * RB ** 3                 # × π
VBAL0, VBALPI = NBAL * VPYR, NBAL * (VCONE + VBOULE)
VBAL_N = float(VBAL0) + float(VBALPI) * PI
NBA = int(float(LIT) * 1000 // VBAL_N)
ok(float(VCONE) * PI < float(VPYR) < float(VBOULE) * PI, "Ex2 : ordre cône < pyramide < truffe")
ok(r_(float(LIT) * 1000 / VBAL_N, 1) == F(9, 2) and NBA == 4, "Ex2 : 4,5 arrondi à 4 ballotins")
for phrase, quoi in (
        (rf"La base est un carré de ${n(CP2)}$ cm de côté : ${n(CP2)} \times {n(CP2)} = {n(CP2 * CP2)}$ cm².", "Ex2 Q1 : base"),
        (rf"V = \dfrac{{{n(CP2 * CP2)} \times {n(HP2)}}}{{3}} = \dfrac{{{n(CP2 * CP2 * HP2)}}}{{3}} = {n(VPYR)} \text{{ cm}}^3", "Ex2 Q1 : volume"),
        (rf"Le chocolat en forme de pyramide a un volume de ${n(VPYR)}$ cm³.", "Ex2 Q1"),
        (rf"Oublier de diviser par $3$ : ${n(CP2 * CP2)} \times {n(HP2)} = {n(CP2 * CP2 * HP2)}$ cm³", "Ex2 Q1 : erreur"),
        (rf"$r = {n(DC2)} \div 2 = {n(RC)}$ cm, et ${n(RC)}^2 = {n(RC)} \times {n(RC)} = {n(RC ** 2)}$.", "Ex2 Q2 : rayon"),
        (rf"V &= \dfrac{{\pi \times {n(RC ** 2)} \times {n(HC2)}}}{{3}} = \dfrac{{{n(RC ** 2 * HC2)}\pi}}{{3}} \\", "Ex2 Q2 : formule"),
        (rf"&= {n(VCONE)}\pi \approx {n(r_(float(VCONE) * PI, 2))} \text{{ cm}}^3", "Ex2 Q2 : volume"),
        (rf"Le chocolat en forme de cône a un volume de ${n(VCONE)}\pi$ cm³ (valeur exacte), soit environ ${n(r_(float(VCONE) * PI, 2))}$ cm³.", "Ex2 Q2"),
        (rf"Calculer ${n(RC)}^2$ comme ${n(RC)} \times 2 = {n(RC * 2)}$ : on trouverait $\dfrac{{\pi \times {n(RC * 2)} \times {n(HC2)}}}{{3}} = {n(RC * 2 * HC2 / 3)}\pi \approx {n(r_(float(RC * 2 * HC2 / 3) * PI, 2))}$ cm³.", "Ex2 Q2 : erreur"),
        (rf"$r = {n(DB2)} \div 2 = {n(RB)}$ cm et ${n(RB)}^3 = {n(RB)} \times {n(RB)} \times {n(RB)} = {n(RB ** 3)}$.", "Ex2 Q3 : cube"),
        (rf"V &= \dfrac{{4}}{{3}} \times \pi \times {n(RB ** 3)} \\", "Ex2 Q3 : formule"),
        (rf"&= \dfrac{{{n(4 * RB ** 3)}\pi}}{{3}} = {n(VBOULE)}\pi \approx {n(r_(float(VBOULE) * PI, 2))} \text{{ cm}}^3", "Ex2 Q3 : volume"),
        (rf"La truffe a un volume de ${n(VBOULE)}\pi$ cm³ (valeur exacte), soit environ ${n(r_(float(VBOULE) * PI, 2))}$ cm³.", "Ex2 Q3"),
        (rf"$\dfrac{{4}}{{3}} \times \pi \times {n(DB2)}^3 = {n(F(4, 3) * DB2 ** 3)}\pi \approx {n(r_(float(F(4, 3) * DB2 ** 3) * PI, 1))}$ cm³, huit fois trop", "Ex2 Q3 : erreur"),
        (rf"${n(r_(float(VCONE) * PI, 2))} < {n(VPYR)} < {n(r_(float(VBOULE) * PI, 2))}$ : le cône est le plus petit, puis la pyramide, puis la truffe.", "Ex2 Q4 : ordre"),
        (rf"V_{{\text{{ballotin}}}} &= {n(NBAL)} \times ({n(VPYR)} + {n(VCONE)}\pi + {n(VBOULE)}\pi) \\", "Ex2 Q4 : ballotin"),
        (rf"&= {n(VBAL0)} + {n(VBALPI)}\pi \approx {n(r_(VBAL_N, 1))} \text{{ cm}}^3", "Ex2 Q4 : volume du ballotin"),
        (rf"Or ${n(LIT)}$ L $= 1\,000$ cm³ et $1\,000 \div {n(r_(VBAL_N, 1))} \approx {n(r_(1000 / float(r_(VBAL_N, 1)), 1))}$.", "Ex2 Q4 : division"),
        (rf"Avec ${n(LIT)}$ L de chocolat fondu, on remplit ${NBA}$ ballotins complets.", "Ex2 Q4"),
        (rf"Arrondir ${n(r_(1000 / float(r_(VBAL_N, 1)), 1))}$ à ${NBA + 1}$ ballotins : il faudrait ${NBA + 1} \times {n(r_(VBAL_N, 1))} = {n((NBA + 1) * r_(VBAL_N, 1))}$ cm³ de chocolat", "Ex2 Q4 : erreur")):
    ecrit(phrase, quoi)

# Exercice 3 : la salle de concert et sa maquette
B3 = C3 * C3
V3 = B3 * H3 / 3
C3M, H3M = C3 * 100 / E3, H3 * 100 / E3
B3M = C3M * C3M
V3M = B3M * H3M / 3
V3CM = V3 * 10 ** 6
K3 = F(VPP) / V3CM
KP = round(float(K3) ** (-1 / 3))
ok(F(1, KP ** 3) == K3, "Ex3 Q4 : k³ est l’inverse d’un cube entier")
ok(V3CM / E3 ** 3 == V3M and B3 * 10 ** 4 / E3 ** 2 == B3M, "Ex3 : coefficients k² et k³")
for phrase, quoi in (
        (rf"${n(C3)} \times {n(C3)} = {n(B3)}$ m².", "Ex3 Q1 : base"),
        (rf"V = \dfrac{{{n(B3)} \times {n(H3)}}}{{3}} = \dfrac{{{n(B3 * H3)}}}{{3}} = {n(V3)} \text{{ m}}^3", "Ex3 Q1 : volume"),
        (rf"La salle de concert a un volume de ${n(V3)}$ m³.", "Ex3 Q1"),
        (rf"${n(4 * C3)} \times {n(H3)} \div 3 = {n(4 * C3 * H3 / 3)}$ m³", "Ex3 Q1 : erreur"),
        (rf"- Côté : ${n(C3)}$ m $= {n(C3 * 100)}$ cm et ${n(C3 * 100)} \div {n(E3)} = {n(C3M)}$ cm.", "Ex3 Q2 : côté"),
        (rf"- Hauteur : ${n(H3)}$ m $= {n(H3 * 100)}$ cm et ${n(H3 * 100)} \div {n(E3)} = {n(H3M)}$ cm.", "Ex3 Q2 : hauteur"),
        (rf"${n(C3M)} \times {n(C3M)} = {n(B3M)}$ cm². Contrôle : l’aire réelle vaut ${n(B3)}$ m² $= {n(B3 * 10 ** 4)}$ cm², et comme ${n(E3)}^2 = {n(E3 ** 2)}$, on vérifie que ${n(B3 * 10 ** 4)} \div {n(E3 ** 2)} = {n(B3M)}$ : les aires sont divisées par ${n(E3)}^2$.", "Ex3 Q2 : aire"),
        (rf"La maquette a une base carrée de ${n(C3M)}$ cm de côté, d’aire ${n(B3M)}$ cm², et une hauteur de ${n(H3M)}$ cm.", "Ex3 Q2"),
        (rf"${n(B3 * 10 ** 4)} \div {n(E3)} = {n(B3 * 10 ** 4 / E3)}$ cm²", "Ex3 Q2 : erreur"),
        (rf"\left(\dfrac{{1}}{{{n(E3)}}}\right)^3 = \dfrac{{1}}{{{n(E3 ** 3)}}}$", "Ex3 Q3 : k³"),
        (rf"V_{{\text{{maquette}}}} &= \dfrac{{{n(B3M)} \times {n(H3M)}}}{{3}} \\", "Ex3 Q3 : formule"),
        (rf"&= \dfrac{{{n(B3M * H3M)}}}{{3}} = {n(V3M)} \text{{ cm}}^3", "Ex3 Q3 : formule"),
        (rf"donc ${n(V3)}$ m³ $= {n(V3CM)}$ cm³, puis ${n(V3CM)} \div {n(E3 ** 3)} = {n(V3M)}$ cm³.", "Ex3 Q3 : coefficient"),
        (rf"La maquette a un volume de ${n(V3M)}$ cm³ : les deux méthodes donnent le même résultat.", "Ex3 Q3"),
        (rf"${n(V3CM)} \div {n(E3)} = {n(V3CM / E3)}$ cm³, soit ${n(V3CM / E3 / 10 ** 6)}$ m³", "Ex3 Q3 : erreur"),
        (rf"k^3 = \dfrac{{{n(VPP)}}}{{{n(V3CM)}}} = \dfrac{{1}}{{{n(KP ** 3)}}}", "Ex3 Q4 : k³"),
        (rf"${KP}^3 = {KP} \times {KP} \times {KP} = {n(KP ** 3)}$, donc $k = \dfrac{{1}}{{{KP}}}$. Côté : ${n(C3 * 100)} \div {KP} = {n(C3 * 100 / KP)}$ cm ; hauteur : ${n(H3 * 100)} \div {KP} = {n(H3 * 100 / KP)}$ cm.", "Ex3 Q4 : k"),
        (rf"\dfrac{{{n(C3 * 100 / KP)} \times {n(C3 * 100 / KP)} \times {n(H3 * 100 / KP)}}}{{3}} = {n(VPP)}$ cm³", "Ex3 Q4 : contrôle"),
        (rf"le presse-papier a une base carrée de ${n(C3 * 100 / KP)}$ cm de côté et une hauteur de ${n(H3 * 100 / KP)}$ cm.", "Ex3 Q4"),
        (rf"${n(C3 * 100)} \times \dfrac{{{n(VPP)}}}{{{n(V3CM)}}} = {n(C3 * 100 * K3)}$ cm", "Ex3 Q4 : erreur")):
    ecrit(phrase, quoi)

# Exercice 4 : la cuve à lait (type brevet)
R4 = D4 / 2
V4 = R4 ** 2 * H4                          # × π (m³)
V4_N = float(V4) * PI
LAIT = NV * LV * J4
MAX_PI = V4 * PMAX / 100                   # × π (m³)
HL = float(LAIT) / 1000 / (float(R4 ** 2) * PI)
LAIT2 = NV2 * LV * J4
V4B_N = V4_N * float(K4) ** 3
ok(LAIT < r_(float(MAX_PI) * PI * 1000, 0) < LAIT2 <= r_(V4B_N * 1000, 0) * PMAX / 100, "Ex4 : la règle est respectée à 45 vaches, pas à 55, et la cuve agrandie convient")
for phrase, quoi in (
        (rf"le rayon $r = {n(D4)} \div 2 = {n(R4)}$ m.", "Ex4 Q1 : rayon"),
        (rf"V &= \pi \times {n(R4)}^2 \times {n(H4)} \\", "Ex4 Q1 : formule"),
        (rf"&= \pi \times {n(R4 ** 2)} \times {n(H4)} = {n(V4)}\pi \text{{ m}}^3", "Ex4 Q1 : valeur exacte"),
        (rf"${n(V4)}\pi \approx {n(r_(V4_N, 3))}$ m³, et ${n(r_(V4_N, 3))} \times 1\,000 = {n(r_(V4_N, 3) * 1000)}$ L.", "Ex4 Q1 : litres"),
        (rf"La cuve a un volume de ${n(V4)}\pi$ m³, soit environ ${n(r_(V4_N, 3))}$ m³ : sa contenance est d’environ ${n(r_(V4_N, 3) * 1000)}$ L.", "Ex4 Q1"),
        (rf"${n(r_(V4_N, 3))} \times 100 = {n(r_(V4_N, 3) * 100)}$ L, dix fois trop peu.", "Ex4 Q1 : erreur"),
        (rf"${n(NV)} \times {n(LV)} \times {n(J4)} = {n(LAIT)}$ L.", "Ex4 Q2 : lait"),
        (rf"${n(F(PMAX, 100))} \times {n(V4)}\pi = {n(MAX_PI)}\pi \approx {n(r_(float(MAX_PI) * PI, 3))}$ m³, soit environ ${n(r_(float(MAX_PI) * PI, 3) * 1000)}$ L.", "Ex4 Q2 : limite"),
        (rf"${n(LAIT)}$ L $< {n(r_(float(MAX_PI) * PI, 3) * 1000)}$ L : la règle des ${n(PMAX)}$ % est respectée.", "Ex4 Q2"),
        (rf"${n(NV)} \times {n(LV)} = {n(NV * LV)}$ L ne représente qu’une journée de traite", "Ex4 Q2 : erreur"),
        (rf"${n(LAIT)}$ L $= {n(F(LAIT, 1000))}$ m³ (on divise par $1\,000$).", "Ex4 Q3 : m³"),
        (rf"h = \dfrac{{{n(F(LAIT, 1000))}}}{{\pi \times {n(R4 ** 2)}}} \approx {n(r_(HL, 3))} \text{{ m}}", "Ex4 Q3 : hauteur"),
        (rf"Au centimètre près : $h \approx {n(r_(HL, 2))}$ m, soit ${n(r_(HL, 2) * 100)}$ cm. Contrôle : $\pi \times {n(R4 ** 2)} \times {n(r_(HL, 2))} \approx {n(r_(float(R4 ** 2 * r_(HL, 2)) * PI, 3))}$ m³, proche de ${n(F(LAIT, 1000))}$ m³.", "Ex4 Q3 : contrôle"),
        (rf"le lait atteint une hauteur d’environ ${n(r_(HL, 2))}$ m, sous la limite de ${n(F(PMAX, 100))} \times {n(H4)} = {n(F(PMAX, 100) * H4)}$ m.", "Ex4 Q3"),
        (rf"${n(LAIT)} \div (\pi \times {n(R4 ** 2)}) \approx {n(r_(float(LAIT) / (float(R4 ** 2) * PI), 0))}$ m, une hauteur absurde.", "Ex4 Q3 : erreur"),
        (rf"${n(NV2)} \times {n(LV)} \times {n(J4)} = {n(LAIT2)}$ L, et ${n(LAIT2)}$ L $> {n(r_(float(MAX_PI) * PI, 3) * 1000)}$ L : la cuve actuelle ne suffit plus.", "Ex4 Q4 : 55 vaches"),
        (rf"${n(K4)}^3 = {n(K4 ** 3)}$, donc $V' = {n(V4)}\pi \times {n(K4 ** 3)} \approx {n(r_(V4B_N, 3))}$ m³, soit environ ${n(r_(V4B_N, 3) * 1000)}$ L.", "Ex4 Q4 : volume agrandi"),
        (rf"Limite de ${n(PMAX)}$ % : ${n(F(PMAX, 100))} \times {n(r_(V4B_N, 3) * 1000)} \approx {n(r_(float(F(PMAX, 100) * r_(V4B_N, 3) * 1000), 0))}$ L.", "Ex4 Q4 : limite"),
        (rf"Ses dimensions : ${n(D4)} \times {n(K4)} = {n(D4 * K4)}$ m de diamètre et ${n(H4)} \times {n(K4)} = {n(H4 * K4)}$ m de hauteur.", "Ex4 Q4 : dimensions"),
        (rf"La cuve agrandie de rapport ${n(K4)}$ convient : ${n(LAIT2)}$ L $\leq {n(r_(float(F(PMAX, 100) * r_(V4B_N, 3) * 1000), 0))}$ L.", "Ex4 Q4"),
        (rf"${n(r_(V4_N, 3) * 1000)} \times {n(K4)} \approx {n(r_(float(r_(V4_N, 3) * 1000 * K4), 0))}$ L, dont ${n(PMAX)}$ % font environ ${n(r_(float(r_(V4_N, 3) * 1000 * K4) * float(PMAX) / 100, 0))}$ L.", "Ex4 Q4 : erreur")):
    ecrit(phrase, quoi)

# ---------------------------------------------------------------- 3. Figures
N_ = list(FIG.FIGURES)
noms_fig = N_
code = FIG.FIGURES


def textes(code_):
    """Textes des nœuds d'une figure (contenu entre accolades après « at (…) »)."""
    res = []
    for m in re.finditer(r"\\node\[[^\]]*\] at \([^)]*\) \{", code_):
        j = m.end() - 1
        res.append(code_[j + 1:accolade(code_, j)])
    return res


def segments(code_, style="geoTrait"):
    return [tuple(map(float, g)) for g in re.findall(rf"\\draw\[{re.escape(style)}\] \(([-\d.]+),([-\d.]+)\) -- \(([-\d.]+),([-\d.]+)\);", code_)]


def ellipses(code_):
    return [(float(a), float(b)) for a, b in re.findall(r"x radius=([-\d.]+), y radius=([-\d.]+)", code_)]


def longueur(sg):
    return math.hypot(sg[2] - sg[0], sg[3] - sg[1])


def proche(a, b, eps=0.004):
    return abs(a - b) <= eps


SE, CE, SP, CP = math.sin(FIG.ELEV), math.cos(FIG.ELEV), math.sin(FIG.PHI), math.cos(FIG.PHI)
ok(abs(math.degrees(FIG.ELEV) - 25) < 1e-9 and abs(math.degrees(FIG.PHI) + 24) < 1e-9, "projection : élévation 25°, azimut −24°")
CACHE_SEG = "otMuted, line width=0.7pt, dash pattern=on 3pt off 2pt"


def arete_x(L_, s):
    """Longueur dessinée d'une arête parallèle à l'axe x (longueur L_, échelle s)."""
    return float(L_) * s * math.hypot(CP, SP * SE)


def arete_z(L_, s):
    return float(L_) * s * math.hypot(SP, CP * SE)


# toutes les ellipses (bases, équateurs, dessus) ont le rapport sin(élévation) : vraie projection
for nom in N_:
    for a, b in ellipses(code[nom]):
        ok(proche(b / a, SE, 0.004 / max(a, 0.3) + 0.002), f"{nom} : ellipse de rapport {b / a:.3f} ≠ sin(élévation)")
ok(sum(len(ellipses(code[nom])) for nom in N_) >= 45, f"ellipses lues : {sum(len(ellipses(code[nom])) for nom in N_)}")

# arêtes cachées des polyèdres : 3 par pavé, prisme à base triangulaire ou pyramide (le sommet du fond)
for nom, nb in ((N_[0], 3), (N_[1], 3), (N_[2], 3), (N_[4], 3), (N_[6], 3), (N_[7], 3), (N_[11], 6), (N_[12], 3), (N_[13], 3), (N_[15], 3)):
    ok(len(segments(code[nom], CACHE_SEG)) == nb, f"{nom} : {len(segments(code[nom], CACHE_SEG))} arêtes cachées au lieu de {nb}")
# arcs cachés : un par cylindre, cône ou boule
for nom, nb in ((N_[1], 1), (N_[3], 1), (N_[6], 2), (N_[8], 1), (N_[9], 1), (N_[16], 1), (N_[17], 1), (N_[20], 2), (N_[21], 1)):
    ok(code[nom].count(f"\\draw[{CACHE_SEG}] (") - len(segments(code[nom], CACHE_SEG)) == nb, f"{nom} : arcs cachés")
# rayons intérieurs (cône, boule) en pointillés ; rayon d'un dessus vu (cylindre) en trait plein
ok("dash pattern=on 3pt off 1.6pt] (1.9,0)" in code[N_[8]] and code[N_[9]].count("line width=1.1pt, dash pattern") == 1, "rayons cachés en pointillés (cône, boule)")

# même échelle : Ex1 (deux figures de l'énoncé), Ex2 (énoncé), Ex4 Q4 (deux cuves)
s1 = FIG.S1
ok(any(proche(longueur(sg), arete_x(L1, s1)) for sg in segments(code[N_[0]])), "Ex1 énoncé : longueur de la jardinière à l’échelle S1")
ok(any(proche(longueur(sg), arete_z(l1, s1)) for sg in segments(code[N_[0]])), "Ex1 énoncé : largeur de la jardinière à l’échelle S1")
ok(any(proche(longueur(sg), float(h1) * s1 * CE) for sg in segments(code[N_[0]])), "Ex1 énoncé : hauteur de la jardinière à l’échelle S1")
ok(any(proche(a, float(R1) * s1) for a, _ in ellipses(code[N_[1]])), "Ex1 énoncé : pot à l’échelle S1")
ok(any(proche(longueur(sg), float(H1) * s1 * CE) for sg in segments(code[N_[1]])), "Ex1 énoncé : hauteur du pot à l’échelle S1")
ok(any(proche(longueur(sg), float(HA) * s1 * CE) for sg in segments(code[N_[1]])), "Ex1 énoncé : hauteur de la jardinière d’angle à l’échelle S1")
s2 = FIG.S2
ok(any(proche(longueur(sg), arete_x(CP2, s2)) for sg in segments(code[N_[6]])), "Ex2 énoncé : côté de la pyramide à l’échelle S2")


def cones(code_):
    """(rayon dessiné, hauteur dessinée du sommet au-dessus du centre de la base) de chaque cône rempli."""
    res = []
    for xs, ys, x0, y0, th, a, b in re.findall(r"\\fill\[[^\]]*\] \(([-\d.]+),([-\d.]+)\) -- \(([-\d.]+),([-\d.]+)\) arc\[start angle=([-\d.]+), end angle=[-\d.]+, x radius=([-\d.]+), y radius=([-\d.]+)\]", code_):
        cy = float(y0) - float(b) * math.sin(math.radians(float(th)))
        res.append((float(a), float(ys) - cy))
    return res


ok(any(proche(a, float(RC) * s2) and proche(h, float(HC2) * s2 * CE) for a, h in cones(code[N_[6]])), "Ex2 énoncé : cône (rayon et hauteur) à l’échelle S2")
ok(any(proche(a, float(RC) * 0.75) and proche(h, float(HC2) * 0.75 * CE) for a, h in cones(code[N_[8]])), "Ex2 Q2 : cône (rayon et hauteur) à l’échelle")
ok(f"circle ({float(RB) * s2:.3f})" in code[N_[6]], "Ex2 énoncé : truffe à l’échelle S2")
ex4 = ellipses(code[N_[20]])
ok(len(ex4) >= 4 and proche(max(a for a, _ in ex4) / min(a for a, _ in ex4), float(K4), 0.003), "Ex4 Q4 : cuve agrandie de rapport 1,1 (rayons)")
verts4 = sorted({round(longueur(sg), 3) for sg in segments(code[N_[20]]) if proche(sg[0], sg[2], 1e-6)})
ok(len(verts4) == 2 and proche(verts4[1] / verts4[0], float(K4), 0.003), f"Ex4 Q4 : hauteurs des cuves de rapport 1,1 ({verts4})")
# pyramide : sommet à la verticale du centre, hauteur dessinée = h·cos(élévation)·s
for nom, c_, h_, s_ in ((N_[7], CP2, HP2, 0.64), (N_[12], C3, H3, 0.11), (N_[13], C3M, H3M, 0.18)):
    ok(any(proche(longueur(sg), float(h_) * s_ * CE) and proche(sg[0], sg[2], 1e-6) for sg in segments(code[nom], "geoAide")), f"{nom} : hauteur de la pyramide à l’échelle")
    ok(any(proche(longueur(sg), arete_x(c_, s_)) for sg in segments(code[nom])), f"{nom} : côté de la base à l’échelle")
# cuve en coupe (Ex4 Q3) : rectangle 1,6 × 1,5, lait et ligne des 90 % à l'échelle
coupe = code[N_[19]]
rect = re.search(r"\\draw\[geoTrait\] \(([-\d.]+),([-\d.]+)\) -- \(([-\d.]+),([-\d.]+)\) -- \(([-\d.]+),([-\d.]+)\) -- \(([-\d.]+),([-\d.]+)\) -- cycle;", coupe)
lait = re.search(r"\\filldraw\[fill=\{?[^,\]]*\}?, draw=none\] \(([-\d.]+),([-\d.]+)\) rectangle \(([-\d.]+),([-\d.]+)\);", coupe)
seuil = re.search(r"\\draw\[seuil\] \(([-\d.]+),([-\d.]+)\) -- \(([-\d.]+),([-\d.]+)\);", coupe)
ok(rect and lait and seuil, "Ex4 Q3 : coupe illisible")
if rect and lait and seuil:
    xs = [float(rect.group(k)) for k in (1, 3, 5, 7)]
    ys = [float(rect.group(k)) for k in (2, 4, 6, 8)]
    w, h = max(xs) - min(xs), max(ys) - min(ys)
    ok(proche(w / h, float(D4 / H4), 0.003), "Ex4 Q3 : coupe de 1,6 m sur 1,5 m")
    ok(proche((float(lait.group(4)) - float(lait.group(2))) / h, HL / float(H4), 0.003), "Ex4 Q3 : niveau du lait à l’échelle")
    ok(proche((float(seuil.group(2)) - min(ys)) / h, float(PMAX) / 100, 0.003), "Ex4 Q3 : ligne des 90 % à l’échelle")
# barres à l'échelle (Ex1 Q4, Ex2 Q4, Ex4 Q2) : longueur proportionnelle à la valeur
for nom, valeurs in ((N_[5], [float(V1) / 1000, VPOT_N / 1000, float(VA) / 1000, float(SAC), float(SAC), float(SAC)]),
                     (N_[10], [float(VCONE) * PI, float(VPYR), float(VBOULE) * PI]),
                     (N_[18], [float(LAIT), float(MAX_PI) * PI * 1000, V4_N * 1000])):
    rs = [(float(a), float(c_)) for a, _, c_, _ in re.findall(r"\\filldraw\[fill=[^\]]*\] \(([-\d.]+),([-\d.]+)\) rectangle \(([-\d.]+),([-\d.]+)\);", code[nom])]
    lg = [c_ - a for a, c_ in rs]
    ok(len(lg) == len(valeurs), f"{nom} : {len(lg)} barres au lieu de {len(valeurs)}")
    if len(lg) == len(valeurs):
        k_ = lg[0] / valeurs[0]
        ok(all(proche(l_ / v, k_, 0.0015 / v + 1e-6) for l_, v in zip(lg, valeurs)), f"{nom} : barres pas à l’échelle")

# textes des figures : valeurs de la page
for nom, attendus in (
        (N_[0], [rf"${n(L1)}$ cm", rf"${n(l1)}$ cm", rf"${n(h1)}$ cm"]),
        (N_[1], [rf"${n(D1)}$ cm", rf"${n(H1)}$ cm", rf"${n(C1)}$ cm", rf"${n(HA)}$ cm"]),
        (N_[2], [rf"aire de la base : ${n(L1)} \times {n(l1)} = {n(BASE1)}$ cm²", rf"$V = {n(BASE1)} \times {n(h1)} = {n(V1)}$ cm³", rf"${n(V1)}$ cm³ $= {n(F(V1, 1000))}$ dm³ $= {n(F(V1, 1000))}$ L"]),
        (N_[3], [rf"$r = {n(D1)} \div 2 = {n(R1)}$ cm", rf"$V = \pi \times {n(R1)}^2 \times {n(H1)}$", rf"$V = {n(VPOT)}\pi$ cm³", rf"$V \approx {n(r_(VPOT_N, 0))}$ cm³ $\approx {n(r_(VPOT_N / 1000, 1))}$ L"]),
        (N_[4], [rf"$\dfrac{{{n(C1)} \times {n(C1)}}}{{2}} = {n(C1 * C1 / 2)}$ cm²", rf"$V = {n(C1 * C1 / 2)} \times {n(HA)}$", rf"$V = {n(VA)}$ cm³ $= {n(VA / 1000)}$ L"]),
        (N_[5], [rf"$\approx {n(r_(TOT, 1))}$ L", rf"${n(r_(TOT, 1))} \div {n(SAC)} \approx {n(r_(TOT / SAC, 1))}$ : il faut ${NS}$ sacs", rf"il reste environ ${n(NS * SAC)} - {n(r_(TOT, 1))} = {n(NS * SAC - r_(TOT, 1))}$ L"]),
        (N_[6], [rf"${n(CP2)}$ cm", rf"${n(HP2)}$ cm", rf"${n(HC2)}$ cm"]),
        (N_[7], [rf"aire : ${n(CP2)} \times {n(CP2)} = {n(CP2 * CP2)}$ cm²", rf"$V = \dfrac{{{n(CP2 * CP2)} \times {n(HP2)}}}{{3}}$", rf"$V = {n(VPYR)}$ cm³"]),
        (N_[8], [rf"$r = {n(DC2)} \div 2 = {n(RC)}$ cm", rf"$V = {n(VCONE)}\pi$ cm³", rf"$V \approx {n(r_(float(VCONE) * PI, 2))}$ cm³"]),
        (N_[9], [rf"$r = {n(DB2)} \div 2 = {n(RB)}$ cm", rf"$V = {n(VBOULE)}\pi$ cm³", rf"$V \approx {n(r_(float(VBOULE) * PI, 2))}$ cm³"]),
        (N_[10], [rf"${n(r_(float(VCONE) * PI, 2))}$ cm³", rf"${n(VPYR)}$ cm³", rf"${n(r_(float(VBOULE) * PI, 2))}$ cm³",
                  rf"ballotin : ${n(NBAL)} \times ({n(VPYR)} + {n(VCONE)}\pi + {n(VBOULE)}\pi) \approx {n(r_(VBAL_N, 1))}$ cm³"]),
        (N_[11], [rf"${n(C3)}$ m", rf"${n(H3)}$ m", "Maquette au 1/200"]),
        (N_[12], [rf"base : ${n(C3)} \times {n(C3)} = {n(B3)}$ m²", rf"$V = \dfrac{{{n(B3)} \times {n(H3)}}}{{3}}$", rf"$V = {n(V3)}$ m³"]),
        (N_[13], [rf"${n(C3M)}$ cm", rf"${n(H3M)}$ cm", rf"${n(C3 * 100)} \div {n(E3)} = {n(C3M)}$ cm", rf"${n(H3 * 100)} \div {n(E3)} = {n(H3M)}$ cm", rf"base : ${n(C3M)} \times {n(C3M)} = {n(B3M)}$ cm²"]),
        (N_[14], [rf"${n(C3)}$ m", rf"${n(C3M)}$ cm", rf"${n(B3)}$ m²", rf"${n(B3M)}$ cm²", rf"${n(V3)}$ m³", rf"${n(V3M)}$ cm³",
                  rf"${n(V3CM)} \div {n(E3 ** 3)} = {n(V3M)}$ cm³"]),
        (N_[15], [rf"${n(C3 * 100 / KP)}$ cm", rf"${n(H3 * 100 / KP)}$ cm", rf"$k^3 = \dfrac{{{n(VPP)}}}{{{n(V3CM)}}}$", rf"$k^3 = \dfrac{{1}}{{{n(KP ** 3)}}}$", rf"${KP}^3 = {n(KP ** 3)}$"]),
        (N_[16], [rf"${n(D4)}$ m", rf"${n(H4)}$ m", rf"${n(NV)}$ vaches", rf"${n(LV)}$ L par vache et par jour", rf"collecte tous les ${n(J4)}$ jours", rf"remplissage : ${n(PMAX)}$ \% au plus"]),
        (N_[17], [rf"$r = {n(D4)} \div 2 = {n(R4)}$ m", rf"$V = \pi \times {n(R4)}^2 \times {n(H4)}$", rf"$V = {n(V4)}\pi$ m³", rf"$V \approx {n(r_(V4_N, 3))}$ m³", rf"soit environ ${n(r_(V4_N, 3) * 1000)}$ L"]),
        (N_[18], [rf"${n(LAIT)}$ L", rf"$\approx {n(r_(float(MAX_PI) * PI, 3) * 1000)}$ L", rf"$\approx {n(r_(V4_N, 3) * 1000)}$ L", rf"${n(NV)} \times {n(LV)} \times {n(J4)} = {n(LAIT)}$ L"]),
        (N_[19], [rf"${n(LAIT)}$ L $= {n(F(LAIT, 1000))}$ m³", rf"$h = \dfrac{{{n(F(LAIT, 1000))}}}{{\pi \times {n(R4)}^2}}$", rf"$h \approx {n(r_(HL, 2))}$ m", rf"$\approx {n(r_(HL, 2))}$ m"]),
        (N_[20], [rf"${n(D4)}$ m", rf"${n(D4 * K4)}$ m", rf"${n(H4 * K4)}$ m", rf"${n(NV2)} \times {n(LV)} \times {n(J4)} = {n(LAIT2)}$ L",
                  rf"volume $\times\, {n(K4)}^3 = {n(K4 ** 3)}$ : $V' \approx {n(r_(V4B_N, 3) * 1000)}$ L"])):
    ecrits = textes(code[nom])
    for a_ in attendus:
        ok(a_ in ecrits, f"figure {nom} : texte attendu « {a_} »")

# schémas des énoncés : aucune réponse
ENONCES = {N_[0]: (n(V1), n(BASE1), "28{,}8", "\\times", "V ="),
           N_[1]: (n(VPOT), n(r_(VPOT_N, 0)), n(VA), "800", "\\pi", "V ="),
           N_[6]: (n(VPYR), "\\pi", n(r_(float(VCONE) * PI, 2)), n(r_(float(VBOULE) * PI, 2)), "V ="),
           N_[11]: (n(V3), n(C3M), n(H3M), n(B3), "576", "V ="),
           N_[16]: (n(r_(V4_N, 3)), n(LAIT), n(r_(V4_N, 3) * 1000), "\\pi", "V =")}
for nom, interdits in ENONCES.items():
    ecrits = " | ".join(textes(code[nom]))
    ok(len(textes(code[nom])) >= 2, f"énoncé : textes de {nom} non lus")
    ok(not any(z in ecrits for z in interdits), f"énoncé : le schéma {nom} donne une réponse ({[z for z in interdits if z in ecrits]})")
alts = {f["nom"]: f["alt"] for f in INFO["figures"]}
for nom, interdits in ((N_[0], (t_(V1), t_(BASE1), " L")), (N_[1], (t_(VPOT), "π", t_(VA), "800")), (N_[6], ("π", t_(VPYR), "9,42", "14,14")),
                       (N_[11], (t_(V3), t_(C3M), "7,5", "576")), (N_[16], ("π", t_(LAIT), "3,016", "3 016"))):
    ok(not any(z in alts[nom] for z in interdits), f"énoncé : le texte de l’image {nom} donne une réponse ({[z for z in interdits if z in alts[nom]]})")
for f_ in INFO["figures"]:
    relations_texte(f_["alt"], f"alt {f_['nom']}", "images")
ok(texte_stats["images"] >= 14, f"calculs des textes des images lus : {texte_stats}")
tous = " ".join(alts.values())
for frag in (f"{t_(L1)} cm de long, {t_(l1)} cm de large et {t_(h1)} cm de haut",
             f"{t_(D1)} cm de diamètre et {t_(H1)} cm de haut", f"côtés {t_(C1)} cm et {t_(C1)} cm, haute de {t_(HA)} cm",
             f"V = {t_(BASE1)} × {t_(h1)} = {t_(V1)} cm³ = {t_(F(V1, 1000))} L", f"V = π × {t_(R1)}² × {t_(H1)} = {t_(VPOT)}π cm³",
             f"{t_(C1)} × {t_(C1)} ÷ 2 = {t_(C1 * C1 / 2)} cm², V = {t_(C1 * C1 / 2)} × {t_(HA)} = {t_(VA)} cm³",
             f"{t_(NS)} sacs de {t_(SAC)} L" if NS != 3 else f"trois sacs de {t_(SAC)} L, soit {t_(NS * SAC)} L",
             f"V = {t_(CP2 * CP2)} × {t_(HP2)} ÷ 3 = {t_(VPYR)} cm³", f"V = π × {t_(RC)}² × {t_(HC2)} ÷ 3 = {t_(VCONE)}π",
             f"V = 4/3 × π × {t_(RB)}³ = {t_(VBOULE)}π", f"V = {t_(B3)} × {t_(H3)} ÷ 3 = {t_(V3)} m³",
             f"{t_(C3 * 100)} cm ÷ {t_(E3)} = {t_(C3M)} cm de côté, {t_(H3 * 100)} cm ÷ {t_(E3)} = {t_(H3M)} cm de hauteur",
             f"k³ = {t_(VPP)} ÷ {t_(V3CM)} = 1 ÷ {t_(KP ** 3)}", f"V = π × {t_(R4)}² × {t_(H4)} = {t_(V4)}π m³",
             f"{t_(LAIT)} L de lait en {t_(J4)} jours", f"{t_(D4 * K4)} m sur {t_(H4 * K4)} m"):
    ok(frag in tous, f"textes des images : « {frag} » absent")

EXAMEN = "Type brevet"
# ---------------------------------------------------------------- 4. Forme de la page (4 exercices, consigne du 08/12/2026)
from PIL import Image  # noqa: E402

ok(len(INFO["titreSeo"]) <= 65, f"titreSeo trop long ({len(INFO['titreSeo'])})")
ok(140 <= len(INFO["description"]) <= 160, f"description : {len(INFO['description'])} caractères")
ok(all(re.search(r"\b4 exercices\b", INFO[c_]) for c_ in ("description", "chapo", "resume")), "nombre d'exercices annoncé")
ok(INFO["section"] == "3e" and INFO["niveaux"] == ["Collège"] and INFO["ordre"] == 8, "classe, niveau et ordre")
ok(INFO["chapitresLies"] == ["3e/geometrie-dans-l-espace"], "chapitre de la plateforme (redirection de l’ancienne page)")
ok(len(re.findall(r"^## Exercice \d+ :", CORPS, re.M)) == 4, "4 exercices")
niveaux = re.findall(r"^\| (\d) \| [^|]+ \| ([^|]+) \|$", CORPS, re.M)
ok([k for k, _ in niveaux] == list("1234"), "tableau des exercices")
for k, niv in niveaux:
    ok(re.search(rf"^## Exercice {k} :.*\n\n\*[^*\n]*· {re.escape(niv.strip())} ·", CORPS, re.M) is not None,
       f"Ex{k} : niveau du tableau ≠ niveau de l'exercice")
ok([niv.strip() for _, niv in niveaux].count(EXAMEN) == 1 and niveaux[-1][1].strip() == EXAMEN, f"le dernier exercice, et lui seul, est « {EXAMEN} »")
ok(re.search(r"^## Exercice 4 : (?!Type|Sujet)[^\n]+\{Collège\}$", CORPS, re.M) is not None, "titre de l’exercice type brevet sans préfixe")
ok(all(re.search(rf"^## Exercice {k} : [^\n]+\{{Collège\}}$", CORPS, re.M) for k in "1234"), "exercices marqués {Collège}")
ok("type bac" not in TEXTE.lower(), "pas de « Type bac » sur une page de 3e")
figs = INFO["figures"]
appels = [int(k) for k in re.findall(r"\[IMAGE_(\d+)\]", CORPS)]
ok(appels == list(range(1, len(figs))), f"appels d'images {appels} pour {len(figs)} figures")
ok(figs[-1].get("carte") is True and all("carte" not in f for f in figs[:-1]), "la carte doit être la dernière figure")
ok(figs[-1]["nom"] == INFO["vignette"] == "carte-exercices-volumes-3e", "vignette = carte, dernière figure")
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
exos = re.split(r"^## Exercice (\d+) :", CORPS, flags=re.M)
for i in range(1, len(exos), 2):
    k, txt = exos[i], exos[i + 1]
    en, co = txt.split("[CORRECTION]")
    ok("[IMAGE_" in en, f"Ex{k} : il faut un schéma dans l’énoncé")
    posees = len(re.findall(r"^\d+\. ", en, re.M))
    corrigees = len(re.findall(r"^#### Question ", co, re.M))
    ok(posees == corrigees == 4, f"Ex{k} : {posees} questions posées, {corrigees} corrigées")
    for qq in re.split(r"^#### ", co.split("[FIN_CORRECTION]")[0], flags=re.M)[1:]:
        for boite in ("::: methode", "::: etape", "::: resultat", "::: attention Erreur fréquente", "[IMAGE_"):
            ok(boite in qq, f"Ex{k} « {qq.splitlines()[0]} » : il manque {boite}")
        attention = qq.split("::: attention Erreur fréquente", 1)[-1]
        ok(re.search(r"\$[^$]*\d[^$]*\$", attention) is not None, f"Ex{k} « {qq.splitlines()[0]} » : l’erreur fréquente sans calcul")
ok(CORPS.count("[ABONNEMENT]") == 1 and CORPS.count("[OUTIL]") == 0 and "outil" not in INFO, "marqueurs : abonnement, pas d’outil")
ok("## Exercice 2" in CORPS and "[ABONNEMENT]" in CORPS and "## Exercice 3" in CORPS
   and CORPS.index("## Exercice 2") < CORPS.index("[ABONNEMENT]") < CORPS.index("## Exercice 3"), "abonnement après l’exercice 2")
for chemin in INFO.get("liees", []):
    ok((FRONT / "contenu" / chemin / "formulaire.md").exists(), f"page liée introuvable : {chemin}")
for chemin in INFO["liees"]:
    retour = json.loads((FRONT / "contenu" / chemin / "formulaire.md").read_text(encoding="utf-8").split("---")[1])
    ok("exercices-corriges/volumes-3e" in retour.get("liees", []), f"lien retour absent : {chemin}")
ok("/ressources-gratuites/exercices-corriges/volumes-3e/" in
   (FRONT / "contenu" / "formulaires" / "aires-perimetres-volumes" / "formulaire.md").read_text(encoding="utf-8").split("---", 2)[2], "lien dans le texte du formulaire des volumes")
for chemin in INFO["liees"]:
    ok(f"/ressources-gratuites/{chemin}/" in CORPS, f"page liée sans lien dans le texte : {chemin}")
for lien in re.findall(r"\]\((/ressources-gratuites/[^)]*)\)", CORPS):
    ok(lien.endswith("/"), f"lien sans « / » final : {lien}")
    ok((FRONT / "contenu" / lien.removeprefix("/ressources-gratuites/").strip("/") / "formulaire.md").exists(), f"lien mort : {lien}")
sans_code = re.sub(r"`[^`]*`", "", re.sub(r"\$[^$]+\$", "", re.sub(r"\$\$.+?\$\$", "", CORPS, flags=re.S)))
ok("'" not in sans_code, "apostrophes typographiques")
ok("'" not in json.dumps(INFO, ensure_ascii=False), "apostrophes typographiques (en-tête)")
ok("sweelco" not in TEXTE.lower(), "nom interdit")
ok(not re.search(r"\b(\d+) (?:chapitres|exercices corrigés en ligne)", TEXTE), "aucun chiffre du site écrit en dur")
ok(not re.search(r"€\s?(?:par heure|de l[’']heure|/\s?h\b)", TEXTE), "aucun « € par heure » (lu comme un prix par le contrôle de cohérence)")
ok(b"\r\n" not in (ICI / "formulaire.md").read_bytes() and b"\r\n" not in (ICI / "figures" / "figures.py").read_bytes(), "fins de ligne LF")
for fichier in (ICI / "formulaire.md", ICI / "figures" / "figures.py", ICI / "verifier.py"):
    octets = fichier.read_bytes()
    ok(not any(c_ in octets for c_ in (b"\t", b"\x0c", b"\x08", b"\x07", b"\x0b", b"\r")), f"{fichier.name} : caractère de contrôle (antislash avalé ?)")
formules = re.findall(r"\$\$(.+?)\$\$", CORPS, re.S) + re.findall(r"\$([^$]+)\$", re.sub(r"\$\$.+?\$\$", " ", CORPS, flags=re.S))
ok(len(formules) > 250, f"formules lues : {len(formules)}")
for f_ in formules:
    ok(not re.search(r"(?<![\\A-Za-z])(imes|frac|dfrac|neq|times|div|approx|text|leq|geq|pi)\b", f_), f"commande LaTeX sans antislash : {f_[:40]}")
ok("%" not in re.sub(r"\\%", "", " ".join(formules)), "un « % » dans une formule doit s’écrire \\%")
ok(not re.search(r"[₀-₉⁰-⁹]", CORPS.replace("³", "").replace("²", "")), "pas d’indice ni d’exposant Unicode dans le texte (sauf cm², m³)")
ok(not any(re.search("[²³]", f_) for f_ in formules), "pas de ² ou ³ Unicode dans une formule")

# exemples de la FAQ : justes, et absents des exercices
faq = " ".join(r_ for _, r_ in INFO["faq"])
relations_texte(faq, "FAQ", "FAQ")
ok(texte_stats["FAQ"] >= 11, f"calculs de la FAQ lus : {texte_stats}")
for ex_faq in ("π × 25 × 10 = 250π ≈ 785,4 cm³", "4 × 4 × 9 ÷ 3 = 48 cm³", "4/3 × π × 216 = 288π ≈ 904,8 cm³", "2³ = 8", "4 500 ÷ 1 000 = 4,5 L",
               "2,5 × 1 000 = 2 500 L", "50 × 2³ = 400 cm³", "12 × 10 = 120 cm³", "120 ÷ 3 = 40 cm³"):
    ok(ex_faq in faq, f"FAQ : {ex_faq} absent")
for deja in ("250\\pi", "785{,}4", "288\\pi", "904{,}8", "4\\,500", "2\\,500", "216", "50 \\times 2"):
    ok(not re.search(r"(?<![\d{,])" + re.escape(deja) + r"(?![\d}])", CORPS), f"exemple de la FAQ repris dans les exercices : {deja}")
# contextes : pas déjà dans les pages liées, ni dans le chapitre de 3e de la plateforme (exercices retirés et quiz compris)
CHAPITRE = FRONT / "cours" / "format_v1" / "chantier" / "3e" / "247_geometrie-dans-l-espace"
autres = [(chemin, (FRONT / "contenu" / chemin / "formulaire.md").read_text(encoding="utf-8")) for chemin in INFO["liees"]]
autres += [(f"chapitre de 3e : {n_}", (CHAPITRE / n_).read_text(encoding="utf-8")) for n_ in
           ("exercices.txt", "cours_242.txt", "fiche_162.txt", "exercices_retires.txt", "quiz/quiz.py", "quiz/exercice.py") if (CHAPITRE / n_).exists()]
ok(len(autres) >= 10, "chapitre de 3e de la plateforme introuvable")
for chemin, autre in autres:
    for propre in ("jardinière", "terreau", "balcon", "chocolat", "truffe", "ballotin", "salle de concert", "maquette", "presse-papier",
                   "cuve à lait", "vache", "laiterie", "28\\,800", "5\\,625", "2\\,880", "0{,}96", "3\\,016"):
        ok(propre not in autre, f"contexte déjà présent dans {chemin} : {propre}")

print(f"{controles} contrôles ({stats['egalites']} égalités, {stats['arrondis']} arrondis, {stats['comparaisons']} comparaisons, {stats['algebre']} avec une lettre ; "
      f"{texte_stats['FAQ'] + texte_stats['images']} calculs en texte), {len(erreurs)} erreur(s)")
for e_ in erreurs[:40]:
    print("  ✗", e_)
sys.exit(1 if erreurs else 0)
