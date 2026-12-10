# -*- coding: utf-8 -*-
"""Vérification de la page « Exercices corrigés de pourcentages : Seconde ».

    python -X utf8 contenu/exercices-corriges/pourcentages-seconde/verifier.py

1. Chaque relation entre nombres écrite dans la page ou dans un schéma (« = »,
   « ≈ », « < », « > », « ≠ ») est recalculée en fractions exactes : une égalité
   doit être exacte, un « ≈ » doit être l'arrondi au nombre de décimales écrit,
   une comparaison doit être vraie. Les calculs écrits en texte (FAQ, textes des
   images) sont recalculés aussi. Les égalités avec une lettre (« N × 0,36 =
   1 368 ») sont laissées de côté : leurs valeurs sont contrôlées par les
   phrases refaites au point 2.
2. Les données sont lues dans les énoncés de la page ; chaque réponse est
   recalculée à partir d'elles seules (proportions, proportion de proportion,
   effectif total, taux d'évolution, coefficients multiplicateurs, valeur
   initiale, évolutions successives et réciproques, points de pourcentage) ;
   chaque phrase d'étape, de résultat et d'erreur fréquente est refaite avec
   ces valeurs, puis cherchée dans la page.
3. Les données des schémas sont celles de la page : cases du tableau relues,
   35 cases sur 100, bandes et rectangles aux bonnes proportions, barres à
   l'échelle depuis zéro, base 100 des hausses successives ; les schémas des
   énoncés et leurs textes ne donnent pas les réponses.
4. Référencement et forme de la page (4 exercices, consigne du 08/12/2026 ;
   au lycée, le dernier exercice est « Type bac »).
"""
import json
import re
import sys
from fractions import Fraction as F
from pathlib import Path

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


def chiffres(x):
    """Nombre de décimales d'un décimal exact (au plus 8), sinon None."""
    x = F(x)
    for k in range(9):
        if (x * 10 ** k).denominator == 1:
            return k
    return None


def n(x, k=None):
    """Écriture LaTeX à la française : 3\\,200 ; 0{,}35 ; 2\\,073{,}6 ; -0{,}143.
    Sans k, le nombre doit être un décimal exact, écrit en entier ; avec k, il est arrondi à k décimales."""
    x = F(x)
    if k is None:
        k = chiffres(x)
        ok(k is not None, f"décimal exact attendu : {x}")
        k = k or 0
    s = f"{float(x):.{k}f}"
    neg = s.startswith("-")
    e, _, dc = s.lstrip("-").partition(".")
    if len(e) > 3:
        e = f"{e[:-3]}\\,{e[-3:]}"
    return ("-" if neg else "") + e + ("{,}" + dc if dc else "")


def prix(x):
    """Prix à deux décimales : 13{,}80 ; 11{,}73."""
    return f"{float(x):.2f}".replace(".", "{,}")


def t_(x, k=None):
    """Écriture en texte simple (FAQ, textes des images) : 3 200 ; 0,35 ; 2 073,6."""
    return n(x, k).replace("{,}", ",").replace("\\,", " ")


def tp(x):
    return prix(x).replace("{,}", ",")


sys.path.insert(0, str(ICI / "figures"))
import figures as FIG  # noqa: E402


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


def valeur(s):
    """Valeur exacte (Fraction) d'une expression numérique LaTeX, ou None."""
    s = s.strip()
    if not s:
        return None
    s = re.sub(r"(\d)\\,(\d{3})(?!\d)", r"\1\2", s)
    s = s.replace("\\%", "").replace("\\left", "").replace("\\right", "")
    s = s.replace("{,}", ".").replace("\\times", "*").replace("\\div", "/").replace("\\ ", " ").replace("\\,", " ").replace("\\quad", " ")
    s = dfrac(s)
    if s is None or re.search(r"[A-Za-z\\_'\[\];:]", s):
        return None
    s = s.replace("{", "(").replace("}", ")").replace("^", "**")
    s = re.sub(r"(\d+\.\d+|\d+)", r"F('\1')", s)
    try:
        v = eval(s, {"F": F, "__builtins__": {}})
    except Exception:
        return None
    return F(v)


def lire(motif, n_, quoi):
    """Nombres lus dans la page (groupes du motif), en fractions exactes."""
    m = re.search(motif, CORPS)
    ok(m is not None, f"donnée illisible dans la page : {quoi}")
    if m is None:
        return [F(-999)] * n_
    vals = [valeur(g) for g in m.groups()]
    ok(len(vals) == n_ and None not in vals, f"donnée illisible dans la page : {quoi} {m.groups()}")
    return vals


NB = r"(\d+(?:\\,\d{3})?(?:\{,\}\d+)?)"

# ---------------------------------------------------------------- Données lues dans les énoncés (pas dans les figures)
PART, FEM, ARR, PREM, AVF, AVP = lire(
    rf"Au marathon d’une ville, \${NB}\$ coureurs ont pris le départ, dont \${NB}\$ femmes\. \${NB}\$ % des partants ont franchi la ligne d’arrivée\. "
    rf"Parmi les femmes, \${NB}\$ % couraient leur premier marathon\. L’an dernier, \${NB}\$ femmes avaient pris le départ, et elles représentaient \${NB}\$ % des partants\.", 6, "Ex1")
V0, V1, B, PB, HB, S0, S1 = lire(
    rf"Un musée a reçu \${NB}\$ visiteurs en 2023 et \${NB}\$ visiteurs en 2024\. En 2025, à cause de travaux, la fréquentation a baissé de \${NB}\$ % par rapport à 2024\. "
    rf"En 2024, le billet plein tarif coûtait \${NB}\$ €, après une hausse de \${NB}\$ % par rapport à 2023\. Les visites scolaires sont passées de \${NB}\$ en 2024 à \${NB}\$ en 2025\.", 7, "Ex2")
D, J, FV, PN, FIN = lire(
    rf"Le 1er janvier, une chaîne de vidéos de cuisine comptait \${NB}\$ abonnés\. Le nombre d’abonnés a augmenté de \${NB}\$ % en janvier, puis baissé de \${NB}\$ % en février\. "
    rf"En mars, une panne de la plateforme a fait baisser le nombre d’abonnés de \${NB}\$ %\. Le 31 décembre, la chaîne comptait \${NB}\$ abonnés\.", 5, "Ex3")
ES, = lire(rf"Fin février, l’auteur de la chaîne espérait une hausse de \${NB}\$ % par mois en mars, en avril et en mai\.", 1, "Ex3 Q2")
MO = 3                                     # mars, avril et mai
TT, TR, BT, EP = lire(
    rf"En 2022, une commune a collecté \${NB}\$ tonnes de déchets ménagers, dont \${NB}\$ tonnes de déchets triés : verre, papier et emballages\. "
    rf"En 2023, la masse totale de déchets a baissé de \${NB}\$ %, tandis que la masse de déchets triés a augmenté de \${NB}\$ %\.", 4, "Ex4")
AF, = lire(rf"un élu affirme : « la part des déchets triés a augmenté de \${NB}\$ % »", 1, "Ex4 Q3")
BT2, OB = lire(rf"la masse totale de déchets baisse encore de \${NB}\$ %, et les déchets triés en représentent \${NB}\$ %\.", 2, "Ex4 Q4")
ET = -BT
ok(BT2 == BT, "Ex4 Q4 : « baisse encore de » la même baisse qu’en 2023")

# ---------------------------------------------------------------- 1. Chaque relation entre nombres
OPS = r"(=|<|>|\\leqslant|\\geqslant|\\neq|\\approx)"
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
    sortie = []
    for r in res:
        for morceau in r.split("\\qquad"):
            morceau = re.sub(r"\\text\{[^{}]*\}\s*:", " ", morceau)
            sortie.append(" ".join(morceau.split()))
    return sortie


def algebrique(m):
    """Membre qui contient une lettre (inconnue, nom de grandeur) hors des commandes LaTeX."""
    return re.search(r"[A-Za-z]", re.sub(r"\\[A-Za-z]+", "", m)) is not None


def relations(brut, ou):
    morceaux = re.split(OPS, brut)
    if len(morceaux) < 3:
        return
    membres, ops = morceaux[0::2], morceaux[1::2]
    vals = [valeur(m) for m in membres]
    for i, op in enumerate(ops):
        a, b = vals[i], vals[i + 1]
        if a is None or b is None:
            if not membres[i].strip() or not membres[i + 1].strip():
                continue
            if algebrique(membres[i]) or algebrique(membres[i + 1]):
                stats["algebre"] += 1
                continue
            stats["illisibles"] += 1
            ok(False, f"{ou} : relation illisible « {brut} »")
            continue
        if op == "\\approx":
            ecrit_ = membres[i + 1].strip()
            m = re.fullmatch(r"-?\d+(?:\\,\d{3})?(?:\{,\}(\d+))?", ecrit_)
            ok(m is not None, f"{ou} : arrondi illisible « {brut} »")
            if not m:
                continue
            k = len(m.group(1) or "")
            stats["arrondis"] += 1
            ok(abs(a - b) <= F(1, 2 * 10 ** k), f"{ou} : arrondi faux « {brut} » ({float(a)})")
        elif op == "=":
            stats["egalites"] += 1
            ok(a == b, f"{ou} : égalité fausse « {brut} » ({membres[i].strip()} = {float(a)}, pas {float(b)})")
        else:
            stats["comparaisons"] += 1
            ok({"<": a < b, ">": a > b, "\\leqslant": a <= b, "\\geqslant": a >= b, "\\neq": a != b}[op], f"{ou} : comparaison fausse « {brut} »")


parties = re.split(r"^## Exercice (\d+) :", CORPS, flags=re.M)
for i in range(1, len(parties), 2):
    for brut in enonces(parties[i + 1]):
        relations(brut, f"Ex{parties[i]}")
for brut in enonces(parties[0]):
    relations(brut, "introduction")
ok(stats["egalites"] >= 80 and stats["arrondis"] >= 4 and stats["comparaisons"] >= 2 and stats["illisibles"] == 0 and stats["algebre"] <= 16,
   f"relations lues : {stats}")
NB_PAGE = dict(stats)

# calculs écrits en texte simple (FAQ, textes des images) : « 1 368 ÷ 0,36 = 3 800 »
NT = r"\d+(?: \d{3})*(?:,\d+)?"
EXPR = rf"{NT}(?: [×÷+−] {NT})*"
texte_stats = {"FAQ": 0, "images": 0}


def calcul_texte(e):
    e = re.sub(r"(\d) (\d{3})", r"\1\2", e).replace(",", ".").replace("×", "*").replace("÷", "/").replace("−", "-")
    return F(eval(re.sub(r"(\d+\.\d+|\d+)", r"F('\1')", e), {"F": F, "__builtins__": {}}))


def relations_texte(txt, ou, cle):
    for m in re.finditer(rf"(?<![\d,]){EXPR}(?: = {EXPR})+(?![\d,]\d)", txt):
        membres = m.group(0).split(" = ")
        vals = [calcul_texte(x) for x in membres]
        texte_stats[cle] += len(vals) - 1
        ok(len(set(vals)) == 1, f"{ou} : calcul faux « {m.group(0)} »")


# ---------------------------------------------------------------- 2. Chaque réponse, recalculée depuis l'énoncé
def c(t):
    """Coefficient multiplicateur d'une évolution de t %."""
    return 1 + F(t) / 100


def pc(x):
    return F(x) / 100


# Exercice 1 : le marathon
pF = FEM / PART
NARR = PART * pc(ARR)
AB = PART - NARR
pAB = AB / PART
pP = pF * pc(PREM)
NP = FEM * pc(PREM)
TOT = AVF / pc(AVP)
ERR3 = pF * 100 + PREM
ok(all(x.denominator == 1 for x in (NARR, NP, TOT)) and pAB * 100 == 100 - ARR and NP == PART * pP, "Ex1 : effectifs entiers et cohérents")
ok(PART * pc(ERR3) > FEM and (AVF * pc(AVP)).denominator != 1 and AVF * pc(AVP) < AVF and PART * ARR > PART, "Ex1 : les erreurs fréquentes donnent bien des résultats absurdes")
for phrase, quoi in (
        (rf"$\dfrac{{{n(FEM)}}}{{{n(PART)}}} = {n(FEM)} \div {n(PART)} = {n(pF)}$.", "Ex1 Q1 : quotient"),
        (rf"${n(pF)} = \dfrac{{{n(pF * 100)}}}{{100}}$, soit ${n(pF * 100)}$ %.", "Ex1 Q1 : pourcentage"),
        (rf"La proportion de femmes parmi les partants est ${n(pF)}$ : ${n(pF * 100)}$ % des partants sont des femmes.", "Ex1 Q1"),
        (rf"${n(PART)} \div {n(FEM)} \approx {n(PART / FEM, 2)}$. Une proportion est toujours comprise entre $0$ et $1$ : on divise la partie, ${n(FEM)}$, par le tout, ${n(PART)}$.", "Ex1 Q1 : erreur"),
        (rf"${n(PART)} \times {n(pc(ARR))} = {n(NARR)}$ coureurs.", "Ex1 Q2 : arrivées"),
        (rf"${n(PART)} - {n(NARR)} = {n(AB)}$ coureurs, et $\dfrac{{{n(AB)}}}{{{n(PART)}}} = {n(pAB)}$, soit ${n(pAB * 100)}$ %.", "Ex1 Q2 : abandons"),
        (rf"${n(NARR)}$ coureurs ont franchi la ligne d’arrivée et ${n(AB)}$ ont abandonné, soit ${n(pAB * 100)}$ % des partants. On vérifie : ${n(ARR)} + {n(pAB * 100)} = 100$.", "Ex1 Q2"),
        (rf"Multiplier par ${n(ARR)}$ au lieu de ${n(pc(ARR))}$ : ${n(PART)} \times {n(ARR)} = {n(PART * ARR)}$ coureurs, bien plus que les partants. ${n(ARR)}$ % signifie $\dfrac{{{n(ARR)}}}{{100}}$ : on multiplie par ${n(pc(ARR))}$.", "Ex1 Q2 : erreur"),
        (rf"Les femmes parmi les partants : ${n(pF)}$. Le premier marathon parmi les femmes : ${n(PREM)}$ %, soit ${n(pc(PREM))}$.", "Ex1 Q3 : proportions"),
        (rf"${n(pF)} \times {n(pc(PREM))} = {n(pP)}$, soit ${n(pP * 100)}$ % des partants.", "Ex1 Q3 : produit"),
        (rf"${n(FEM)} \times {n(pc(PREM))} = {n(NP)}$. Contrôle : ${n(PART)} \times {n(pP)} = {n(NP)}$.", "Ex1 Q3 : effectif"),
        (rf"Les femmes qui couraient leur premier marathon représentent ${n(pP * 100)}$ % des partants : elles sont ${n(NP)}$.", "Ex1 Q3"),
        (rf"Additionner les pourcentages : ${n(pF * 100)} + {n(PREM)} = {n(ERR3)}$ %, soit ${n(PART)} \times {n(pc(ERR3))} = {n(PART * pc(ERR3))}$ coureuses, plus que les ${n(FEM)}$ femmes au départ.", "Ex1 Q3 : erreur"),
        (rf"Si $N$ est le nombre de partants de l’an dernier : $N \times {n(pc(AVP))} = {n(AVF)}$.", "Ex1 Q4 : équation"),
        (rf"$N = {n(AVF)} \div {n(pc(AVP))} = {n(TOT)}$.", "Ex1 Q4 : division"),
        (rf"${n(TOT)} \times {n(pc(AVP))} = {n(AVF)}$ : on retrouve bien le nombre de femmes.", "Ex1 Q4 : contrôle"),
        (rf"L’an dernier, ${n(TOT)}$ coureurs avaient pris le départ.", "Ex1 Q4"),
        (rf"${n(AVF)} \times {n(pc(AVP))} = {n(AVF * pc(AVP))}$, un nombre de coureurs qui n’est même pas entier, et plus petit que le nombre de femmes.", "Ex1 Q4 : erreur")):
    ecrit(phrase, quoi)

# Exercice 2 : le musée
VAR = V1 - V0
T = VAR / V0
CM = 1 + T
V2 = V1 * c(-B)
BA = V1 * pc(B)
P0 = PB / c(HB)
E3 = PB * c(-HB)
TS = (S1 - S0) / S0
DS = S0 - S1
ok(V2.denominator == 1 and P0.denominator == 1 and CM == V1 / V0, "Ex2 : visiteurs et prix entiers")
ok(DS < BA and -TS * 100 > B and E3 * c(HB) != PB, "Ex2 Q3-Q4 : les erreurs mènent à une conclusion fausse")
for phrase, quoi in (
        (rf"${n(V1)} - {n(V0)} = {n(VAR)}$ visiteurs de plus.", "Ex2 Q1 : variation"),
        (rf"$t = \dfrac{{{n(VAR)}}}{{{n(V0)}}} = {n(T)}$, soit $+{n(T * 100)}$ %.", "Ex2 Q1 : taux"),
        (rf"$1 + {n(T)} = {n(CM)}$. Contrôle : $\dfrac{{{n(V1)}}}{{{n(V0)}}} = {n(CM)}$, et ${n(V0)} \times {n(CM)} = {n(V1)}$.", "Ex2 Q1 : coefficient"),
        (rf"le musée a gagné ${n(VAR)}$ visiteurs : le taux d’évolution est de $+{n(T * 100)}$ %, et le coefficient multiplicateur vaut ${n(CM)}$.", "Ex2 Q1"),
        (rf"Diviser par la valeur d’arrivée : $\dfrac{{{n(VAR)}}}{{{n(V1)}}} \approx {n(VAR / V1, 3)}$, soit environ ${n(VAR / V1 * 100, 1)}$ %. Un taux d’évolution se calcule toujours par rapport à la valeur de départ, ici ${n(V0)}$.", "Ex2 Q1 : erreur"),
        (rf"$1 - \dfrac{{{n(B)}}}{{100}} = 1 - {n(pc(B))} = {n(c(-B))}$.", "Ex2 Q2 : coefficient"),
        (rf"${n(V1)} \times {n(c(-B))} = {n(V2)}$.", "Ex2 Q2 : visiteurs 2025"),
        (rf"En 2025, le musée a reçu ${n(V2)}$ visiteurs, soit ${n(V1)} - {n(V2)} = {n(BA)}$ de moins qu’en 2024.", "Ex2 Q2"),
        (rf"S’arrêter à ${n(V1)} \times {n(pc(B))} = {n(BA)}$ : ce nombre est la **baisse**, pas le nombre de visiteurs. Il faut encore la retirer, ${n(V1)} - {n(BA)} = {n(V2)}$, ou multiplier directement par ${n(c(-B))}$.", "Ex2 Q2 : erreur"),
        (rf"le coefficient $1 + \dfrac{{{n(HB)}}}{{100}} = {n(c(HB))}$ pour donner ${prix(PB)}$ €.", "Ex2 Q3 : méthode"),
        (rf"Si $P$ est le prix de 2023, en euros : $P \times {n(c(HB))} = {prix(PB)}$.", "Ex2 Q3 : équation"),
        (rf"$P = {prix(PB)} \div {n(c(HB))} = {n(P0)}$.", "Ex2 Q3 : division"),
        (rf"${n(P0)} \times {n(c(HB))} = {prix(PB)}$ : on retrouve bien le prix de 2024.", "Ex2 Q3 : contrôle"),
        (rf"En 2023, le billet plein tarif coûtait ${n(P0)}$ €.", "Ex2 Q3"),
        (rf"Appliquer une baisse de ${n(HB)}$ % au prix de 2024 : ${prix(PB)} \times {n(c(-HB))} = {prix(E3)}$ €. Mais ${prix(E3)} \times {n(c(HB))} \approx {prix(E3 * c(HB))}$, et non ${prix(PB)}$", "Ex2 Q3 : erreur"),
        (rf"$t = \dfrac{{{n(S1)} - {n(S0)}}}{{{n(S0)}}} = \dfrac{{-{n(DS)}}}{{{n(S0)}}} = {n(TS)}$, soit ${n(TS * 100)}$ %.", "Ex2 Q4 : taux"),
        (rf"Les visites scolaires ont baissé de ${n(-TS * 100)}$ %, l’ensemble des visites de ${n(B)}$ %, et ${n(-TS * 100)} > {n(B)}$.", "Ex2 Q4 : comparer"),
        (rf"Les visites scolaires ont baissé de ${n(-TS * 100)}$ % entre 2024 et 2025, bien plus vite que l’ensemble des visites, qui n’ont baissé que de ${n(B)}$ %.", "Ex2 Q4"),
        (rf"${n(DS)} < {n(BA)}$, et conclure que les visites scolaires ont moins baissé. Une baisse de ${n(DS)}$ sur ${n(S0)}$ pèse plus lourd qu’une baisse de ${n(BA)}$ sur ${n(V1)}$ : en proportion, ${n(-TS * 100)}$ % contre ${n(B)}$ %.", "Ex2 Q4 : erreur")):
    ecrit(phrase, quoi)

# Exercice 3 : la chaîne de vidéos
cJ, cF, cP = c(J), c(-FV), c(-PN)
FJ = D * cJ
FF = FJ * cF
cG = cJ * cF
c1 = c(ES)
cE = c1 ** MO
FM = FF * cP
cR = 1 / cP
cA = FIN / D
cFi = FIN / FM
S_ = (cG - 1) * 100 - PN + (cFi - 1) * 100
ok(all(x.denominator == 1 for x in (FJ, FF, FM)) and cG * cP * cFi == cA, "Ex3 : effectifs entiers ; produit des coefficients = coefficient de l’année")
ok(cG > 1 and J - FV != (cG - 1) * 100 and (cE - 1) * 100 != MO * ES and cR - 1 != PN / 100 and S_ != (cA - 1) * 100, "Ex3 : chaque erreur fréquente donne un autre résultat")
for phrase, quoi in (
        (rf"Hausse de ${n(J)}$ % : $1 + {n(pc(J))} = {n(cJ)}$. Baisse de ${n(FV)}$ % : $1 - {n(pc(FV))} = {n(cF)}$.", "Ex3 Q1 : coefficients"),
        (rf"Fin janvier : ${n(D)} \times {n(cJ)} = {n(FJ)}$. Fin février : ${n(FJ)} \times {n(cF)} = {n(FF)}$.", "Ex3 Q1 : effectifs"),
        (rf"${n(cJ)} \times {n(cF)} = {n(cG)}$, et ${n(cG)} - 1 = {n(cG - 1)}$. Contrôle : ${n(D)} \times {n(cG)} = {n(FF)}$.", "Ex3 Q1 : taux global"),
        (rf"La chaîne compte ${n(FJ)}$ abonnés fin janvier et ${n(FF)}$ fin février : sur ces deux mois, le nombre d’abonnés a augmenté de ${n((cG - 1) * 100)}$ %.", "Ex3 Q1"),
        (rf"Additionner les taux : $+{n(J)} - {n(FV)} = +{n(J - FV)}$ %, ce qui donnerait ${n(D)} \times {n(c(J - FV))} = {n(D * c(J - FV))}$ abonnés, et non ${n(FF)}$.", "Ex3 Q1 : erreur"),
        (rf"Trois hausses successives de ${n(ES)}$ % multiplient trois fois par ${n(c1)}$ : le coefficient global est ${n(c1)}^{MO}$.", "Ex3 Q2 : méthode"),
        (rf"${n(c1)} \times {n(c1)} \times {n(c1)} = {n(c1)}^{MO} = {n(cE)}$.", "Ex3 Q2 : coefficient"),
        (rf"${n(cE)} - 1 = {n(cE - 1)}$, soit $+{n((cE - 1) * 100)}$ %.", "Ex3 Q2 : taux"),
        (rf"Avec trois hausses de ${n(ES)}$ %, le nombre d’abonnés aurait augmenté de ${n((cE - 1) * 100)}$ % en trois mois.", "Ex3 Q2"),
        (rf"Compter ${MO} \times {n(ES)} = {n(MO * ES)}$ % : chaque hausse de ${n(ES)}$ % porte sur un nombre déjà augmenté. Sur une base de $100$, on obtient ${n(100 * c1)}$, puis ${n(100 * c1 ** 2)}$, puis ${n(100 * c1 ** 3)}$, et non ${n(100 + MO * ES)}$.", "Ex3 Q2 : erreur"),
        (rf"La baisse de ${n(PN)}$ % multiplie par $1 - {n(pc(PN))} = {n(cP)}$. Pour revenir à la valeur de départ, il faut multiplier par l’inverse, $\dfrac{{1}}{{{n(cP)}}}$", "Ex3 Q3 : méthode"),
        (rf"${n(FF)} \times {n(cP)} = {n(FM)}$ abonnés.", "Ex3 Q3 : fin mars"),
        (rf"$\dfrac{{1}}{{{n(cP)}}} = {n(cR)}$, et ${n(cR)} - 1 = {n(cR - 1)}$, soit $+{n((cR - 1) * 100)}$ %.", "Ex3 Q3 : réciproque"),
        (rf"${n(FM)} \times {n(cR)} = {n(FF)}$ : on retrouve le nombre d’abonnés de fin février.", "Ex3 Q3 : contrôle"),
        (rf"Fin mars, la chaîne ne compte plus que ${n(FM)}$ abonnés. Pour retrouver les ${n(FF)}$ abonnés de fin février, il aurait fallu une hausse de ${n((cR - 1) * 100)}$ %.", "Ex3 Q3"),
        (rf"Croire qu’une hausse de ${n(PN)}$ % compense une baisse de ${n(PN)}$ % : ${n(FM)} \times {n(c(PN))} = {n(FM * c(PN))}$, bien moins que ${n(FF)}$. La hausse porte sur un nombre plus petit : il faut $+{n((cR - 1) * 100)}$ %.", "Ex3 Q3 : erreur"),
        (rf"$\dfrac{{{n(FIN)}}}{{{n(D)}}} = {n(cA)}$, et ${n(cA)} - 1 = {n(cA - 1)}$, soit $+{n((cA - 1) * 100)}$ %.", "Ex3 Q4 : année"),
        (rf"$\dfrac{{{n(FIN)}}}{{{n(FM)}}} = {n(cFi)}$, et ${n(cFi)} - 1 = {n(cFi - 1)}$, soit $+{n((cFi - 1) * 100)}$ %.", "Ex3 Q4 : fin mars → décembre"),
        (rf"${n(cG)} \times {n(cP)} \times {n(cFi)} = {n(cA)}$ : le produit des coefficients des trois périodes redonne le coefficient de l’année.", "Ex3 Q4 : contrôle"),
        (rf"Sur l’année, le nombre d’abonnés a augmenté de ${n((cA - 1) * 100)}$ %. Entre fin mars et le 31 décembre, il a augmenté de ${n((cFi - 1) * 100)}$ %.", "Ex3 Q4"),
        (rf"Additionner les taux des trois périodes : ${n((cG - 1) * 100)} - {n(PN)} + {n((cFi - 1) * 100)} = {n(S_)}$ %. Ce taux donnerait ${n(D)} \times {n(c(S_))} = {n(D * c(S_))}$ abonnés, et non ${n(FIN)}$", "Ex3 Q4 : erreur")):
    ecrit(phrase, quoi)

# Exercice 4 : le tri des déchets (type bac)
cT, cTr = c(ET), c(EP)
T23, R23 = TT * cT, TR * cTr
p22, p23 = TR / TT, R23 / T23
N22, N23 = TT - TR, T23 - R23
tN = (N23 - N22) / N22
T24 = T23 * cT
R24 = T24 * pc(OB)
c24 = R24 / R23
ok(p23 / p22 == cTr / cT and EP - ET == AF and (p23 / p22 - 1) * 100 != AF, "Ex4 Q3 : la part évolue de cTr/cT, l’élu a soustrait les taux")
ok(pc(OB) / p23 != c24 and R23 * pc(OB) / p23 != R24, "Ex4 Q4 : raisonner sur les parts donne un autre résultat")
for phrase, quoi in (
        (rf"Masse totale : ${n(TT)} \times {n(cT)} = {n(T23)}$ t. Déchets triés : ${n(TR)} \times {n(cTr)} = {n(R23)}$ t.", "Ex4 Q1 : masses"),
        (rf"En 2022 : $\dfrac{{{n(TR)}}}{{{n(TT)}}} = {n(p22)}$, soit ${n(p22 * 100)}$ %. En 2023 : $\dfrac{{{n(R23)}}}{{{n(T23)}}} = {n(p23)}$, soit ${n(p23 * 100)}$ %.", "Ex4 Q1 : parts"),
        (rf"La part des déchets triés est passée de ${n(p22 * 100)}$ % en 2022 à ${n(p23 * 100)}$ % en 2023.", "Ex4 Q1"),
        (rf"$\dfrac{{{n(R23)}}}{{{n(TT)}}} = {n(R23 / TT)}$, soit ${n(R23 / TT * 100)}$ %. En 2023, la masse totale n’est plus que de ${n(T23)}$ t", "Ex4 Q1 : erreur"),
        (rf"En 2022 : ${n(TT)} - {n(TR)} = {n(N22)}$ t. En 2023 : ${n(T23)} - {n(R23)} = {n(N23)}$ t.", "Ex4 Q2 : masses"),
        (rf"$t = \dfrac{{{n(N23)} - {n(N22)}}}{{{n(N22)}}} = \dfrac{{-{n(N22 - N23)}}}{{{n(N22)}}} \approx {n(tN, 3)}$, soit environ ${n(tN * 100, 1)}$ %.", "Ex4 Q2 : taux"),
        (rf"La masse de déchets non triés a baissé d’environ ${n(-tN * 100, 1)}$ % entre 2022 et 2023.", "Ex4 Q2"),
        (rf"Appliquer aux déchets non triés la baisse de ${n(BT)}$ % de la masse totale : ${n(N22)} \times {n(cT)} = {n(N22 * cT)}$ t, alors qu’il en reste ${n(N23)}$ t.", "Ex4 Q2 : erreur"),
        (rf"${n(p23 * 100)} - {n(p22 * 100)} = {n((p23 - p22) * 100)}$ : la part a gagné ${n((p23 - p22) * 100)}$ points.", "Ex4 Q3 : points"),
        (rf"$\dfrac{{{n(p23)}}}{{{n(p22)}}} = {n(p23 / p22)}$, et ${n(p23 / p22)} - 1 = {n(p23 / p22 - 1)}$, soit une hausse de ${n((p23 / p22 - 1) * 100)}$ %.", "Ex4 Q3 : pourcentage"),
        (rf"son coefficient est le quotient des coefficients : $\dfrac{{{n(cTr)}}}{{{n(cT)}}} = {n(cTr / cT)}$.", "Ex4 Q3 : autre calcul"),
        (rf"L’affirmation est inexacte : la part des déchets triés a augmenté de ${n((p23 / p22 - 1) * 100)}$ %, et non de ${n(AF)}$ %. Elle a gagné ${n((p23 - p22) * 100)}$ points de pourcentage, de ${n(p22 * 100)}$ % à ${n(p23 * 100)}$ %.", "Ex4 Q3"),
        (rf"Soustraire les taux, comme l’élu : ${n(EP)} - ({n(ET)}) = {n(AF)}$ %. Les coefficients se divisent, ils ne se soustraient pas : $\dfrac{{{n(cTr)}}}{{{n(cT)}}} = {n(cTr / cT)}$, soit $+{n((cTr / cT - 1) * 100)}$ %. "
         rf"Il ne faut pas non plus confondre $+{n((p23 - p22) * 100)}$ points avec $+{n((p23 - p22) * 100)}$ %.", "Ex4 Q3 : erreur"),
        (rf"${n(T23)} \times {n(cT)} = {n(T24)}$ t.", "Ex4 Q4 : masse totale"),
        (rf"${n(T24)} \times {n(pc(OB))} = {n(R24)}$ t.", "Ex4 Q4 : triés visés"),
        (rf"$\dfrac{{{n(R24)}}}{{{n(R23)}}} = {n(c24)}$, et ${n(c24)} - 1 = {n(c24 - 1)}$, soit $+{n((c24 - 1) * 100)}$ %.", "Ex4 Q4 : coefficient"),
        (rf"la commune doit augmenter la masse de déchets triés de ${n((c24 - 1) * 100)}$ % entre 2023 et 2024, de ${n(R23)}$ t à ${n(R24)}$ t.", "Ex4 Q4"),
        (rf"Raisonner sur les parts seulement : $\dfrac{{{n(pc(OB))}}}{{{n(p23)}}} = {n(pc(OB) / p23)}$, soit $+{n((pc(OB) / p23 - 1) * 100)}$ %. Ce calcul oublie que la masse totale baisse encore de ${n(BT)}$ % : "
         rf"il donnerait ${n(R23)} \times {n(pc(OB) / p23)} = {n(R23 * pc(OB) / p23)}$ t, alors que ${n(OB)}$ % de ${n(T24)}$ t font ${n(R24)}$ t.", "Ex4 Q4 : erreur")):
    ecrit(phrase, quoi)

# ---------------------------------------------------------------- 3. Figures
ok((FIG.EX1_PARTANTS, FIG.EX1_FEMMES, FIG.EX1_ARRIVEE, FIG.EX1_PREMIER, FIG.EX1_AVANT_FEMMES, FIG.EX1_AVANT_PART) == (PART, FEM, ARR, PREM, AVF, AVP), "figures : exercice 1 ≠ page")
ok((FIG.EX2_VISITEURS, FIG.EX2_BAISSE, FIG.EX2_BILLET, FIG.EX2_HAUSSE_BILLET, FIG.EX2_SCOLAIRES) == ({2023: V0, 2024: V1}, B, PB, HB, (S0, S1)), "figures : exercice 2 ≠ page")
ok((FIG.EX3_DEPART, FIG.EX3_JANVIER, FIG.EX3_FEVRIER, FIG.EX3_ESPOIR, FIG.EX3_MOIS, FIG.EX3_PANNE, FIG.EX3_FIN) == (D, J, -FV, ES, MO, -PN, FIN), "figures : exercice 3 ≠ page")
ok((FIG.EX4_TOTAL, FIG.EX4_TRIES, FIG.EX4_EVOL_TOTAL, FIG.EX4_EVOL_TRI, FIG.EX4_OBJECTIF) == (TT, TR, ET, EP, OB), "figures : exercice 4 ≠ page")
noms_fig = list(FIG.FIGURES)
code = FIG.FIGURES
N_ = noms_fig
for nom in noms_fig[:-1]:
    ok("$$" not in code[nom], f"figure {nom} : « $$ » dans le code")
    for brut in enonces(code[nom]):
        relations(brut, f"figure {nom}")
ok(stats["egalites"] - NB_PAGE["egalites"] >= 30 and stats["illisibles"] == 0, f"figures : relations lues ({stats} / {NB_PAGE})")


def textes(code_):
    """Textes écrits sur une figure : contenu des nœuds « … {texte}; »."""
    res = []
    for m in re.finditer(r"(?:\]|\))\s*\{", code_):
        fin = accolade(code_, m.end() - 1)
        if code_[fin + 1:fin + 3].lstrip().startswith(";"):
            res.append(code_[m.end():fin])
    return res


def cellules(code_):
    """Textes des cases du tableau, dans l'ordre (ligne par ligne)."""
    return re.findall(r"font=\\otRegular\\fontsize\{9\.5\}\{11\}\\selectfont, inner sep=1\.3pt\] at \([-\d.]+,[-\d.]+\) \{(.*?)\};", code_)


RECT = r"\\filldraw\[fill=([^,\]]+), draw=([^,\]]+), line width=([\d.]+)pt(?:, rounded corners=[\d.]+pt)?\] \(([-\d.]+),([-\d.]+)\) rectangle \(([-\d.]+),([-\d.]+)\);"


def rects(code_, fill=None, lw=None):
    res = []
    for f_, dr, l_, x1, y1, x2, y2 in re.findall(RECT, code_):
        if (fill is None or f_ == fill) and (lw is None or l_ == lw):
            res.append((float(x1), float(y1), float(x2), float(y2)))
    return res


def proche(a, b, eps=0.0011):
    return abs(float(a) - float(b)) <= eps


# Ex1 : tableau de l'énoncé, 35 cases sur 100, bandes et rectangles aux bonnes proportions
ok(cellules(code[N_[0]]) == ["partants", f"${n(PART)}$", "dont femmes", f"${n(FEM)}$", "à l’arrivée", rf"${n(ARR)}$ \% des partants",
                             r"1\textsuperscript{er} marathon", rf"${n(PREM)}$ \% des femmes", "l’an dernier", rf"${n(AVF)}$ femmes, ${n(AVP)}$ \% des partants"],
   f"figure {N_[0]} : cases {cellules(code[N_[0]])}")
g = code[N_[1]]
ok(g.count("draw=otMuted!70, line width=0.4pt") == 100 and g.count("fill=otOrange!45, draw=otMuted!70") == pF * 100, "figure : 35 cases coloriées sur 100")
g = code[N_[2]]
v_ = rects(g, "otGreen!35", "0.8")
r_ = rects(g, "otRed!30", "0.8")
ok(len(v_) == len(r_) == 1 and proche(v_[0][0], 0) and proche(v_[0][2] - v_[0][0], float(NARR) * 8 / float(PART)) and proche(r_[0][0], v_[0][2])
   and proche(r_[0][2], 8), f"figure : bande des arrivées et des abandons {v_} {r_}")
g = code[N_[3]]
tout = rects(g, "white", "0.9")
fem = rects(g, "otOrange!15", "0.8")
prem = rects(g, "otOrange!55", "0.8")
ok(len(tout) == len(fem) == len(prem) == 1, "figure : rectangles de la proportion de proportion")
if len(tout) == len(fem) == len(prem) == 1:
    W_, H_ = tout[0][2] - tout[0][0], tout[0][3] - tout[0][1]
    ok(proche((fem[0][2] - fem[0][0]) / W_, pF, 0.0005) and proche(fem[0][3] - fem[0][1], H_) and proche(fem[0][0], tout[0][0]), "figure : bande des femmes = 35 % de la largeur")
    ok(proche((prem[0][3] - prem[0][1]) / H_, pc(PREM), 0.0005) and proche(prem[0][2] - prem[0][0], fem[0][2] - fem[0][0]) and proche(prem[0][1], 0), "figure : premier marathon = 40 % de la hauteur des femmes")
    ok(proche((prem[0][2] - prem[0][0]) * (prem[0][3] - prem[0][1]) / (W_ * H_), pP, 0.0005), "figure : aire du premier marathon = 14 % de l’aire totale")
g = code[N_[4]]
tout = rects(g, "white", "0.8")
part = rects(g, "otOrange!45", "0.8")
ok(len(tout) == len(part) == 1 and proche(part[0][0], tout[0][0]) and proche((part[0][2] - part[0][0]) / (tout[0][2] - tout[0][0]), pc(AVP), 0.0005), "figure : 36 % de la bande des partants")

# Ex2 : barres des visiteurs à l'échelle K2 depuis zéro, baisses à l'échelle
K2 = FIG.K2
for nom, hauteurs in ((N_[5], [V0, V1]), (N_[6], [V0, V0]), (N_[7], [V1, V2])):
    hs = rects(code[nom], "otNavy!30", "0.8")
    ok(len(hs) == 2 and all(proche(r[1], 0) and proche(r[3] - r[1], float(h) * K2) for r, h in zip(hs, hauteurs)), f"figure {nom} : barres {hs}")
    for gr in (0, 20000, 40000, 60000, 80000):
        ok(f"{{${n(gr)}$}}" in code[nom] and f",{gr * K2:.3f}) {{${n(gr)}$}}" in code[nom], f"figure {nom} : graduation {gr}")
hv = rects(code[N_[6]], "otGreen!60", "0.8")
ok(len(hv) == 1 and proche(hv[0][1], float(V0) * K2) and proche(hv[0][3] - hv[0][1], float(VAR) * K2), "figure : hausse de 7 500 visiteurs posée sur la barre de 2023")
ok(re.search(rf"dash pattern=on 3pt off 2pt\] \([\d.]+,{float(V2) * K2:.3f}\) rectangle \([\d.]+,{float(V1) * K2:.3f}\)", code[N_[7]]), "figure : baisse de 4 200 en pointillés")
g = code[N_[9]]
k_ = 0.32
br = rects(g, "otRed!35", "0.8")
bo = rects(g, "otOrange!35", "0.8")
ok(len(br) == len(bo) == 1 and proche(br[0][2] - br[0][0], float(-TS * 100) * k_) and proche(bo[0][2] - bo[0][0], float(B) * k_) and proche(br[0][0], bo[0][0]),
   "figure : baisses de 15 % et de 6 % à la même échelle")
for gr in (0, 5, 10, 15):
    ok(f"{{${gr}$}}" in g, f"figure : graduation {gr} % des baisses")

# Ex3 : base 100, trois hausses de 10 %
g = code[N_[12]]
k3 = 0.025
vals = [100 * c1 ** i for i in range(MO + 1)]
bases = rects(g, "otNavy!25", "0.8")
hausses = rects(g, "otGreen!60", "0.8")
ok(len(bases) == MO + 1 and len(hausses) == MO, "figure : 4 barres et 3 hausses")
ok(all(proche(r[1], 0) and proche(r[3], float(vals[max(i - 1, 0)]) * k3) for i, r in enumerate(bases)), f"figure : barres de base {bases}")
ok(all(proche(r[1], float(vals[i]) * k3) and proche(r[3] - r[1], float(vals[i + 1] - vals[i]) * k3) for i, r in enumerate(hausses)), f"figure : hausses {hausses}")
for v in vals:
    ok(f"{{${n(v)}$}}" in g, f"figure : valeur {v} sur la base 100")

# Ex4 : barres empilées à l'échelle K4 depuis zéro
K4 = FIG.K4


def empilees(nom):
    return rects(code[nom], "otGreen!40", "0.8"), rects(code[nom], "otMuted!18", "0.8")


for nom, couples in ((N_[15], [(TR, N22)]), (N_[16], [(TR, N22), (R23, N23)]), (N_[19], [(R23, N23), (R24, T24 - R24)])):
    ve, gr_ = empilees(nom)
    ok(len(ve) == len(gr_) == len(couples), f"figure {nom} : nombre de barres")
    for v, g_, (tri, non) in zip(ve, gr_, couples):
        ok(proche(v[1], 0) and proche(v[3], float(tri) * K4) and proche(g_[1], v[3]) and proche(g_[3] - g_[1], float(non) * K4) and proche(v[0], g_[0]) and proche(v[2], g_[2]),
           f"figure {nom} : barre empilée {tri} + {non}")
    for gr in (0, 1000, 2000, 3000, 4000, 5000):
        ok(f",{gr * K4:.3f}) {{${n(gr)}$}}" in code[nom], f"figure {nom} : graduation {gr} t")
ve, gr_ = empilees(N_[17])
ok(not ve and len(gr_) == 2 and all(proche(r[1], 0) and proche(r[3], float(h) * K4) for r, h in zip(gr_, (N22, N23))), "figure : déchets non triés à l’échelle")
ok(re.search(rf"dash pattern=on 3pt off 2pt\] \([\d.]+,{float(N23) * K4:.3f}\) rectangle \([\d.]+,{float(N22) * K4:.3f}\)", code[N_[17]]), "figure : baisse de 500 t en pointillés")
g = code[N_[18]]
k4 = 0.075
fonds = rects(g, "otMuted!18", "0.7")
parts = rects(g, "otGreen!40", "0.8")
ok(len(fonds) == len(parts) == 2 and all(proche(r[2] - r[0], 100 * k4) for r in fonds)
   and all(proche(p_[2] - p_[0], float(q) * 100 * k4) and proche(p_[0], f_[0]) for p_, f_, q in zip(parts, fonds, (p22, p23))), "figure : parts triées sur des barres de 100 %")

# légendes écrites en mots : refaites à partir des données de la page
LEGENDES = {
    N_[1]: [rf"${n(FEM)}$ femmes", rf"sur ${n(PART)}$ partants", rf"$\dfrac{{{n(FEM)}}}{{{n(PART)}}} = {n(pF)}$", rf"soit ${n(pF * 100)}$ cases sur $100$ : ${n(pF * 100)}$ \%"],
    N_[2]: [rf"${n(PART)}$ partants", rf"${n(NARR)}$ à l’arrivée : ${n(ARR)}$ \%", rf"${n(AB)}$ : ${n(pAB * 100)}$ \%",
            rf"à l’arrivée : ${n(PART)} \times {n(pc(ARR))} = {n(NARR)}$", rf"abandons : ${n(PART)} - {n(NARR)} = {n(AB)}$"],
    N_[3]: [rf"${n(NP)}$", rf"femmes : ${n(pF * 100)}$ \%", rf"hommes : ${n(100 - pF * 100)}$ \%", rf"${n(PREM)}$ \%",
            rf"premier marathon : ${n(pF)} \times {n(pc(PREM))} = {n(pP)}$", rf"soit ${n(pP * 100)}$ \% des partants : ${n(NP)}$ coureuses"],
    N_[4]: [rf"${n(AVP)}$ \% : ${n(AVF)}$ femmes", rf"$100$ \% : ${n(TOT)}$ partants", rf"${n(AVF)} \div {n(pc(AVP))} = {n(TOT)}$", rf"contrôle : ${n(TOT)} \times {n(pc(AVP))} = {n(AVF)}$"],
    N_[5]: [f"${n(V0)}$", f"${n(V1)}$", "billet 2024", rf"${prix(PB)}$ €", "$2023$", "$2024$", "visiteurs"],
    N_[6]: [f"${n(V0)}$", f"${n(V1)}$", rf"$+{n(VAR)}$", rf"$\times {n(CM)}$",
            rf"$t = \dfrac{{{n(V1)} - {n(V0)}}}{{{n(V0)}}} = \dfrac{{{n(VAR)}}}{{{n(V0)}}} = {n(T)}$", rf"soit $+{n(T * 100)}$ \% ; coefficient : $1 + {n(T)} = {n(CM)}$"],
    N_[7]: [f"${n(V1)}$", f"${n(V2)}$", rf"$-{n(BA)}$", rf"$\times {n(c(-B))}$", rf"${n(B)}$ \% de ${n(V1)}$ : ${n(V1)} \times {n(pc(B))} = {n(BA)}$",
            rf"2025 : ${n(V1)} \times {n(c(-B))} = {n(V2)}$ visiteurs", "$2025$"],
    N_[8]: [rf"${prix(P0)}$ €", rf"${prix(PB)}$ €", rf"$+{n(HB)}$ \% : $\times {n(c(HB))}$", rf"retour : $\div {n(c(HB))}$", "2023", "2024",
            rf"${prix(PB)} \div {n(c(HB))} = {n(P0)}$", rf"contrôle : ${n(P0)} \times {n(c(HB))} = {prix(PB)}$"],
    N_[9]: ["visites scolaires", "toutes les visites", rf"${n(-TS * 100)}$ \%", rf"${n(B)}$ \%", r"baisse entre 2024 et 2025 (en \%)",
            rf"scolaires : $\dfrac{{{n(S1)} - {n(S0)}}}{{{n(S0)}}} = {n(TS)}$", rf"toutes les visites : $-{n(B)}$ \% (question 2)"],
    N_[10]: [r"1\textsuperscript{er} janvier", rf"${n(D)}$ abonnés", "janvier", rf"$+{n(J)}$ \%", "février", rf"$-{n(FV)}$ \%", "mars : une panne", rf"$-{n(PN)}$ \%",
             "31 décembre", rf"${n(FIN)}$ abonnés"],
    N_[11]: [f"${n(D)}$", f"${n(FJ)}$", f"${n(FF)}$", rf"$\times {n(cJ)}$", rf"$\times {n(cF)}$", rf"$\times {n(cG)}$ : $+{n((cG - 1) * 100)}$ \% en deux mois",
             rf"${n(cJ)} \times {n(cF)} = {n(cG)}$, et non $+{n(J)} - {n(FV)} = +{n(J - FV)}$ \%"],
    N_[12]: ["départ", "mars", "avril", "mai"] + [rf"$+{n(vals[i + 1] - vals[i])}$" for i in range(MO)]
            + [rf"${n(c1)} \times {n(c1)} \times {n(c1)} = {n(cE)}$", rf"soit $+{n((cE - 1) * 100)}$ \% en trois mois, et non $+{n(MO * ES)}$ \%"],
    N_[13]: [f"${n(FF)}$", f"${n(FM)}$", rf"$\times {n(cP)}$", rf"$\times {n(cR)}$", "fin février", "fin mars", "retour",
             rf"$\dfrac{{1}}{{{n(cP)}}} = {n(cR)}$, soit $+{n((cR - 1) * 100)}$ \%", rf"$+{n(PN)}$ \% ne suffit pas : ${n(FM)} \times {n(c(PN))} = {n(FM * c(PN))}$"],
    N_[14]: [f"${n(D)}$", f"${n(FF)}$", f"${n(FM)}$", f"${n(FIN)}$", rf"$\times {n(cG)}$", rf"$\times {n(cP)}$", rf"$\times {n(cFi)}$",
             rf"sur l’année : $\times {n(cA)}$, soit $+{n((cA - 1) * 100)}$ \%", rf"fin mars $\to$ 31 décembre : $\dfrac{{{n(FIN)}}}{{{n(FM)}}} = {n(cFi)}$, soit $+{n((cFi - 1) * 100)}$ \%"],
    N_[15]: [f"${n(TR)}$", rf"${n(TT)}$ t", "triés", "non triés", "en 2023 :", rf"masse totale : ${n(ET)}$ \%", rf"déchets triés : $+{n(EP)}$ \%", "déchets (t)", "2022"],
    N_[16]: [f"${n(TR)}$", f"${n(N22)}$", rf"${n(TT)}$ t", f"${n(R23)}$", f"${n(N23)}$", rf"${n(T23)}$ t", "2022", "2023",
             rf"total 2023 : ${n(TT)} \times {n(cT)} = {n(T23)}$ t", rf"triés 2023 : ${n(TR)} \times {n(cTr)} = {n(R23)}$ t",
             rf"part triée : $\dfrac{{{n(TR)}}}{{{n(TT)}}} = {n(p22)}$ puis $\dfrac{{{n(R23)}}}{{{n(T23)}}} = {n(p23)}$"],
    N_[17]: [rf"${n(N22)}$ t", rf"${n(N23)}$ t", rf"$-{n(N22 - N23)}$ t", "non triés",
             rf"$t = \dfrac{{{n(N23)} - {n(N22)}}}{{{n(N22)}}} = \dfrac{{-{n(N22 - N23)}}}{{{n(N22)}}} \approx {n(tN, 3)}$", rf"soit environ ${n(tN * 100, 1)}$ \%"],
    N_[18]: ["2022", "2023", rf"${n(p22 * 100)}$ \%", rf"${n(p23 * 100)}$ \%", rf"$+{n((p23 - p22) * 100)}$ points", r"$100$ \%",
             rf"$\dfrac{{{n(p23)}}}{{{n(p22)}}} = {n(p23 / p22)}$ : la part triée augmente de ${n((p23 / p22 - 1) * 100)}$ \%", rf"ou : $\dfrac{{{n(cTr)}}}{{{n(cT)}}} = {n(cTr / cT)}$"],
    N_[19]: [f"${n(R23)}$", f"${n(N23)}$", rf"${n(T23)}$ t", f"${n(R24)}$", f"${n(T24 - R24)}$", rf"${n(T24)}$ t", "2023", "2024 (objectif)",
             rf"total 2024 : ${n(T23)} \times {n(cT)} = {n(T24)}$ t", rf"triés visés : ${n(T24)} \times {n(pc(OB))} = {n(R24)}$ t",
             rf"$\dfrac{{{n(R24)}}}{{{n(R23)}}} = {n(c24)}$ : le tri doit augmenter de ${n((c24 - 1) * 100)}$ \%"],
}
for nom, attendus in LEGENDES.items():
    ecrits = textes(code[nom])
    for a_ in attendus:
        ok(a_ in ecrits, f"figure {nom} : texte attendu « {a_} »")
for v in vals:
    ok(f"${n(v)}$" in textes(code[N_[12]]), f"figure : valeur {v}")

# schémas des énoncés : aucune réponse
ENONCES = {N_[0]: (f"${n(pF)}$", f"{{{n(pF)}}}", f"${n(pF * 100)}$", n(NARR), f"${n(AB)}$", f"${n(NP)}$", n(TOT), f"{{{n(pP)}}}", "\\times", "\\div"),
           N_[5]: (n(VAR), f"{{{n(T)}}}", n(CM), n(V2), n(BA), prix(P0), f"${n(P0)}$", f"{n(P0)} €", "\\times", "\\div", "2025"),
           N_[10]: (n(FJ), n(FF), n(FM), n(cG), n(cA), n(cR), n(cFi), "\\times", f"$+{n((cA - 1) * 100)}$", f"$+{n((cFi - 1) * 100)}$"),
           N_[15]: (n(N22), f"${n(N23)}$ t", n(T23), n(R23), f"{{{n(p22)}}}", n(p23 * 100), "\\times", "points", "2023 (")}
for nom, interdits in ENONCES.items():
    ecrits = " | ".join(textes(code[nom]))
    ok(len(textes(code[nom])) >= 5, f"énoncé : textes de {nom} non lus")
    ok(not any(z in ecrits or z in code[nom] for z in interdits), f"énoncé : le schéma {nom} donne une réponse ({[z for z in interdits if z in ecrits or z in code[nom]]})")
ok(len(rects(code[N_[15]], "otGreen!40", "0.8")) == 1 and f"${n(N22)}$" not in textes(code[N_[15]]), "énoncé : la masse de déchets non triés (question 2) n’est pas écrite")
alts = {f["nom"]: f["alt"] for f in INFO["figures"]}
for nom, interdits in ((N_[0], (t_(pF), f"{t_(pF * 100)} %", t_(NARR), t_(AB), t_(NP), t_(TOT), f"{t_(pP * 100)} %")),
                       (N_[5], (t_(VAR), f"{t_(T * 100)} %", t_(CM), t_(V2), t_(BA), f"{t_(P0)} €")),
                       (N_[10], (t_(FJ), t_(FF), t_(FM), t_(cG), f"{t_((cA - 1) * 100)} %", f"{t_((cR - 1) * 100)} %", f"{t_((cFi - 1) * 100)} %")),
                       (N_[15], (t_(N22), t_(N23), t_(T23), t_(R23), f"{t_(p22 * 100)} %", t_(p23 * 100), "points"))):
    ok(not any(z in alts[nom] for z in interdits), f"énoncé : le texte de l’image {nom} donne une réponse ({[z for z in interdits if z in alts[nom]]})")
tous = " ".join(alts.values())
for frag in (f"{t_(PART)} partants, dont {t_(FEM)} femmes ; {t_(ARR)} % des partants à l’arrivée ; {t_(PREM)} % des femmes courent leur premier marathon ; l’an dernier, {t_(AVF)} femmes, qui formaient {t_(AVP)} % des partants",
             f"100 cases dont {t_(pF * 100)} sont coloriées : {t_(FEM)} femmes sur {t_(PART)} partants, {t_(FEM)} ÷ {t_(PART)} = {t_(pF)}, soit {t_(pF * 100)} %",
             f"{t_(NARR)} coureurs à l’arrivée, soit {t_(ARR)} %, et {t_(AB)} abandons, soit {t_(pAB * 100)} % ; {t_(PART)} × {t_(pc(ARR))} = {t_(NARR)}",
             f"{t_(pF * 100)} % de la largeur, et dans cette bande, {t_(PREM)} % de la hauteur pour le premier marathon ; {t_(pF)} × {t_(pc(PREM))} = {t_(pP)}, soit {t_(pP * 100)} % des partants : {t_(NP)} coureuses",
             f"dont {t_(AVP)} % sont les {t_(AVF)} femmes : {t_(AVF)} ÷ {t_(pc(AVP))} = {t_(TOT)} partants",
             f"{t_(V0)} en 2023 et {t_(V1)} en 2024, et un billet plein tarif à {tp(PB)} € en 2024",
             f"{t_(V0)} puis {t_(V1)} visiteurs, soit {t_(VAR)} de plus ; taux {t_(VAR)} ÷ {t_(V0)} = {t_(T)}, soit +{t_(T * 100)} %, et coefficient multiplicateur {t_(CM)}",
             f"{t_(V1)} puis {t_(V2)} visiteurs ; baisse de {t_(B)} %, soit {t_(V1)} × {t_(pc(B))} = {t_(BA)} visiteurs de moins, et coefficient multiplicateur {t_(c(-B))}",
             f"de {t_(P0)} € en 2023 à {tp(PB)} € en 2024 en multipliant par {t_(c(HB))} ; pour revenir en arrière, on divise : {tp(PB)} ÷ {t_(c(HB))} = {t_(P0)}",
             f"{t_(-TS * 100)} % pour les visites scolaires, de {t_(S0)} à {t_(S1)}, et {t_(B)} % pour toutes les visites",
             f"{t_(D)} abonnés le 1er janvier, +{t_(J)} % en janvier, −{t_(FV)} % en février, −{t_(PN)} % en mars à cause d’une panne, {t_(FIN)} abonnés le 31 décembre",
             f"{t_(D)} multiplié par {t_(cJ)} donne {t_(FJ)}, puis multiplié par {t_(cF)} donne {t_(FF)} ; au total, {t_(cJ)} × {t_(cF)} = {t_(cG)}, soit +{t_((cG - 1) * 100)} % en deux mois, et non +{t_(J - FV)} %",
             f"100, puis {t_(vals[1])}, {t_(vals[2])} et {t_(vals[3])} après trois hausses de {t_(ES)} % ; {t_(c1)} × {t_(c1)} × {t_(c1)} = {t_(cE)}, soit +{t_((cE - 1) * 100)} % et non +{t_(MO * ES)} %",
             f"{t_(FF)} abonnés fin février, {t_(FM)} fin mars après la baisse de {t_(PN)} %, de coefficient {t_(cP)}, puis retour à {t_(FF)} en multipliant par 1 ÷ {t_(cP)} = {t_(cR)}, soit une hausse de {t_((cR - 1) * 100)} %",
             f"de {t_(D)} à {t_(FF)}, {t_(FM)} puis {t_(FIN)} abonnés, avec les coefficients {t_(cG)}, {t_(cP)} et {t_(cFi)} ; sur l’année, {t_(FIN)} ÷ {t_(D)} = {t_(cA)}, soit +{t_((cA - 1) * 100)} %",
             f"{t_(TT)} t, dont {t_(TR)} t de déchets triés en bas et les déchets non triés au-dessus ; en 2023, masse totale −{t_(BT)} % et déchets triés +{t_(EP)} %",
             f"{t_(TR)} t triées sur {t_(TT)} t, soit {t_(p22 * 100)} %, puis {t_(R23)} t triées sur {t_(T23)} t, soit {t_(p23 * 100)} %",
             f"{t_(N22)} t en 2022 et {t_(N23)} t en 2023, soit {t_(N22 - N23)} t de moins et une baisse d’environ {t_(-tN * 100, 1)} %",
             f"{t_(p22 * 100)} % en 2022 et {t_(p23 * 100)} % en 2023, soit +{t_((p23 - p22) * 100)} points ; {t_(p23)} ÷ {t_(p22)} = {t_(p23 / p22)}, soit une hausse de {t_((p23 / p22 - 1) * 100)} %",
             f"{t_(R23)} t triées sur {t_(T23)} t, puis {t_(R24)} t sur {t_(T24)} t ; {t_(R24)} ÷ {t_(R23)} = {t_(c24)}, soit +{t_((c24 - 1) * 100)} %"):
    ok(frag in tous, f"textes des images : « {frag} » absent")
for f_ in INFO["figures"]:
    relations_texte(f_["alt"], f"alt {f_['nom']}", "images")
ok(texte_stats["images"] >= 12, f"calculs des textes des images lus : {texte_stats}")

EXAMEN = "Type bac"
# ---------------------------------------------------------------- 4. Forme de la page (4 exercices, consigne du 08/12/2026)
from PIL import Image  # noqa: E402

ok(len(INFO["titreSeo"]) <= 65, f"titreSeo trop long ({len(INFO['titreSeo'])})")
ok(140 <= len(INFO["description"]) <= 160, f"description : {len(INFO['description'])} caractères")
ok(all(re.search(r"\b4 exercices\b", INFO[c_]) for c_ in ("description", "chapo", "resume")), "nombre d'exercices annoncé")
ok(INFO["section"] == "seconde" and INFO["niveaux"] == ["Lycée"] and INFO["ordre"] == 3, "classe, niveau et ordre")
ok(INFO["chapitresLies"] == ["seconde/utiliser-l-information-chiffree-et-statistique-descriptive"], "chapitre remplacé (redirection de l’ancienne page)")
ok(len(re.findall(r"^## Exercice \d+ :", CORPS, re.M)) == 4, "4 exercices")
niveaux = re.findall(r"^\| (\d) \| [^|]+ \| ([^|]+) \|$", CORPS, re.M)
ok([k for k, _ in niveaux] == list("1234"), "tableau des exercices")
for k, niv in niveaux:
    ok(re.search(rf"^## Exercice {k} :.*\n\n\*[^*\n]*· {re.escape(niv.strip())} ·", CORPS, re.M) is not None,
       f"Ex{k} : niveau du tableau ≠ niveau de l'exercice")
ok([niv.strip() for _, niv in niveaux].count(EXAMEN) == 1 and niveaux[-1][1].strip() == EXAMEN, f"le dernier exercice, et lui seul, est « {EXAMEN} »")
ok(re.search(r"^## Exercice 4 : (?!Type|Sujet)[^\n]+\{Lycée\}$", CORPS, re.M) is not None, "titre de l’exercice type bac sans préfixe")
ok("brevet" not in TEXTE.lower(), "pas de « brevet » sur une page de lycée")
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
ok(CORPS.index("## Exercice 2") < CORPS.index("[ABONNEMENT]") < CORPS.index("## Exercice 3"), "abonnement après l’exercice 2")
for chemin in INFO.get("liees", []):
    ok((FRONT / "contenu" / chemin / "formulaire.md").exists(), f"page liée introuvable : {chemin}")
for chemin in INFO["liees"]:
    retour = json.loads((FRONT / "contenu" / chemin / "formulaire.md").read_text(encoding="utf-8").split("---")[1])
    ok("exercices-corriges/pourcentages-seconde" in retour.get("liees", []), f"lien retour absent : {chemin}")
ok("/ressources-gratuites/exercices-corriges/pourcentages-seconde/" in
   (FRONT / "contenu" / "tables" / "pourcentages-evolution" / "formulaire.md").read_text(encoding="utf-8").split("---", 2)[2], "lien dans le texte du tableau des pourcentages d’évolution")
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
    ok(not re.search(r"(?<![\\A-Za-z])(imes|frac|dfrac|neq|times|div|approx|text|qquad|leqslant|geqslant)\b", f_), f"commande LaTeX sans antislash : {f_[:40]}")
ok("%" not in re.sub(r"\\%", "", " ".join(formules)), "un « % » dans une formule doit s’écrire \\%")

# exemples de la FAQ : justes, et absents des exercices
faq = " ".join(r_ for _, r_ in INFO["faq"])
relations_texte(faq, "FAQ", "FAQ")
ok(texte_stats["FAQ"] >= 15, f"calculs de la FAQ lus : {texte_stats}")
for ex_faq in ("360 − 320 = 40", "40 ÷ 320 = 0,125", "12,5 %", "1 − 0,18 = 0,82", "250 × 0,82 = 205 €", "250 × 0,18 = 45 €", "250 − 45 = 205 €", "1,3 × 0,7 = 0,91",
               "baisse de 9 %", "200 × 1,3 = 260", "260 × 0,7 = 182", "182 ÷ 200 = 0,91", "1 ÷ 1,5, environ 0,667", "environ 33,3 %", "60 × 1,5 = 90", "90 ÷ 1,5 = 60",
               "0,45 × 0,6 = 0,27 : 27 %", "6 − 5 = 1 point", "1 ÷ 5 = 0,2, soit de 20 %"):
    ok(ex_faq in faq, f"FAQ : {ex_faq} absent")
ok(abs(F(1) / F(3, 2) - F(667, 1000)) <= F(1, 2000) and abs((1 - F(2, 3)) * 100 - F(333, 10)) <= F(1, 20), "FAQ : arrondis de l’évolution réciproque")
for deja in ("320", "360", "0{,}125", "12{,}5", "0{,}82", "0{,}18", "250", "1{,}3", "0{,}91", "182", "1{,}5", "0{,}667", "33{,}3", "0{,}27", "0{,}2"):
    ok(not re.search(r"(?<![\d{,])" + re.escape(deja) + r"(?![\d}])", CORPS), f"exemple de la FAQ repris dans les exercices : {deja}")
# contextes : pas déjà dans les pages liées, ni dans le chapitre de Seconde de la plateforme
CHAPITRE = FRONT / "cours" / "format_v1" / "chantier" / "2nde" / "174_utiliser-linformation-chiffree-et-statistique-desc"
autres = [(chemin, (FRONT / "contenu" / chemin / "formulaire.md").read_text(encoding="utf-8")) for chemin in INFO["liees"]]
autres += [(f"chapitre de Seconde : {n_}", (CHAPITRE / n_).read_text(encoding="utf-8")) for n_ in ("exercices.txt", "cours_219.txt", "fiche_144.txt") if (CHAPITRE / n_).exists()]
ok(len(autres) >= 7, "chapitre de Seconde de la plateforme introuvable")
for chemin, autre in autres:
    for propre in ("marathon", "coureu", "musée", "visites scolaires", "billet", "abonnés", "chaîne de vidéos", "panne", "déchets", "bulletin municipal", "adhérents", "sport collectif",
                   "60\\,480", "48\\,000", "62\\,500", "1{,}331", "1{,}152", "1{,}3 \\times 0{,}7", "250 \\times 0{,}82", "0{,}45 \\times 0{,}6"):
        ok(propre not in autre, f"contexte déjà présent dans {chemin} : {propre}")

print(f"{controles} contrôles ({stats['egalites']} égalités, {stats['arrondis']} arrondis, {stats['comparaisons']} comparaisons, {stats['algebre']} avec une lettre ; "
      f"{texte_stats['FAQ'] + texte_stats['images']} calculs en texte), {len(erreurs)} erreur(s)")
for e_ in erreurs[:40]:
    print("  ✗", e_)
sys.exit(1 if erreurs else 0)
