# -*- coding: utf-8 -*-
"""Vérification de la page « Exercices corrigés sur les fractions : 6e ».

    python -X utf8 contenu/exercices-corriges/fractions-6e/verifier.py

1. Chaque relation entre nombres écrite dans la page ou dans un schéma (« = »,
   « < », « > », « ≠ ») est recalculée en fractions exactes ; les calculs écrits
   en texte simple (FAQ, textes des images, avec « 8/12 » pour une fraction)
   aussi.
2. Les données sont lues dans les énoncés de la page (et, pour ce que seul un
   schéma montre, dans les données du schéma, elles-mêmes mesurées sur le
   dessin) ; chaque réponse est recalculée à partir d'elles seules ; chaque
   phrase de méthode, d'étape, de résultat et d'erreur fréquente est refaite
   avec ces valeurs, puis cherchée dans la page.
3. Les schémas sont mesurés dans le TikZ : parts égales et parts coloriées,
   secteurs du disque, points des demi-droites à leur abscisse, bandes de même
   longueur quand on les compare, segments du parcours et de la frise des
   horaires à l'échelle ; les schémas des énoncés et leurs textes ne donnent
   pas les réponses.
4. Référencement et forme de la page (4 exercices, consigne du 08/12/2026 ;
   en 6e, le dernier exercice est une « Synthèse » et le mot « brevet » est
   interdit).

FR6_TEXTE (variable d'environnement) : autre formulaire.md à vérifier, pour le
test de mutation.
"""
import json
import os
import re
import sys
from fractions import Fraction as F
from math import gcd
from pathlib import Path

ICI = Path(__file__).resolve().parent
FRONT = ICI.parents[2]
SOURCE = Path(os.environ.get("FR6_TEXTE", ICI / "formulaire.md"))
TEXTE = SOURCE.read_text(encoding="utf-8")
INFO = json.loads(TEXTE.split("---")[1])
CORPS = TEXTE.split("<!-- optitab:1 -->", 1)[1]
erreurs = []
controles = 0


def ok(cond, quoi):
    global controles
    controles += 1
    if not cond:
        erreurs.append(quoi)


COUVERT = []


def ecrit(fragment, quoi):
    """Le fragment doit être dans la page ; chaque endroit où il se trouve est « couvert »."""
    ok(fragment in CORPS, f"absent de la page : {quoi} ({fragment})")
    i = CORPS.find(fragment)
    while i >= 0 and fragment:
        COUVERT.append((i, i + len(fragment)))
        i = CORPS.find(fragment, i + 1)


def d(x, n=3):
    """Écriture LaTeX à la française, au plus n décimales : 0{,}75 ; 2{,}2 ; 12."""
    s = f"{float(x):.{n}f}"
    if "." in s:
        s = s.rstrip("0").rstrip(".")
    return s.replace(".", "{,}")


def t_(x, n=3):
    return d(x, n).replace("{,}", ",")


def fp(a, b):
    """\\dfrac{a}{b} tel quel (a et b peuvent être des écritures : « 8 \\div 4 »)."""
    return rf"\dfrac{{{a}}}{{{b}}}"


def fq(q):
    """Fraction irréductible (ou entier) en LaTeX."""
    q = F(q)
    return str(q.numerator) if q.denominator == 1 else fp(q.numerator, q.denominator)


def ft(q):
    """Fraction irréductible en texte simple : 3/8."""
    q = F(q)
    return str(q.numerator) if q.denominator == 1 else f"{q.numerator}/{q.denominator}"


sys.path.insert(0, os.environ.get("FR6_FIGURES", str(ICI / "figures")))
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
            f2_ = accolade(s, f1 + 1)
            s = s[:i] + f"(({s[j + 1:f1]})/({s[f1 + 2:f2_]}))" + s[f2_ + 1:]
    return s


def valeur(s):
    """Valeur exacte (Fraction) d'une expression numérique LaTeX, ou None."""
    s = s.strip()
    if not s:
        return None
    s = re.sub(r"(\d)\\,(\d{3})(?!\d)", r"\1\2", s)
    s = s.replace("\\left", "").replace("\\right", "")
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


def lire(motif, n, quoi):
    m = re.search(motif, CORPS)
    ok(m is not None, f"donnée illisible dans la page : {quoi}")
    if m is not None:
        COUVERT.append(m.span())
    if m is None:
        return [F(-999)] * n
    vals = [valeur(g) for g in m.groups()]
    ok(len(vals) == n and None not in vals, f"donnée illisible dans la page : {quoi} {m.groups()}")
    return [v if v is not None else F(-999) for v in vals]


NB = r"(\d+)"
FR = r"\\dfrac\{(\d+)\}\{(\d+)\}"


def entier(x):
    ok(F(x).denominator == 1, f"entier attendu : {x}")
    return int(x)


# ---------------------------------------------------------------- Données lues dans les énoncés
G, AM = map(entier, lire(rf"On partage équitablement \${NB}\$ galettes identiques entre \${NB}\$ amis\.", 2, "Ex1 Q2"))
cn, cd = map(entier, lire(rf"placer sur la demi-droite le point \$C\$ d’abscisse \${FR}\$\.", 2, "Ex1 Q3"))
cn4, cd4 = map(entier, lire(rf"4\. Écrire \${FR}\$ comme la somme d’un entier", 2, "Ex1 Q4"))
ok((cn4, cd4) == (cn, cd), "Ex1 Q4 : la même fraction que le point C")
v = list(map(entier, lire(rf"Jade a gagné \${NB}\$ matchs sur \${NB}\$, Lina \${NB}\$ matchs sur \${NB}\$, Mia \${NB}\$ matchs sur \${NB}\$ et Zoé \${NB}\$ matchs sur \${NB}\$\.", 8, "Ex2")))
R2 = {"Jade": (v[0], v[1]), "Lina": (v[2], v[3]), "Mia": (v[4], v[5]), "Zoé": (v[6], v[7])}
q1n, q1d = map(entier, lire(rf"Montrer que cette fraction est égale à \${FR}\$\.", 2, "Ex2 Q1"))
KM, mn_, md_, an_, ad_ = map(entier, lire(rf"Le parcours mesure \${NB}\$ km\. Le matin, le groupe parcourt les \${FR}\$ du parcours ; l’après-midi, il en parcourt la moitié, \${FR}\$, puis", 5, "Ex3"))
MAT, APM = F(mn_, md_), F(an_, ad_)
TOURS, tn_, td_ = map(entier, lire(rf"le groupe fait \${NB}\$ fois le tour d’une île ; un tour mesure \${FR}\$ km\.", 3, "Ex3 Q4"))
TOUR = F(tn_, td_)
LIM, = map(entier, lire(rf"Est-ce plus ou moins de \${NB}\$ km \?", 1, "Ex3 Q4 : comparaison"))
H4, ch_n, ch_d, th_n, th_d, da_n, da_d = map(entier, lire(rf"dure \${NB}\$ h en tout\. La chorale occupe \${FR}\$ de cette durée, le théâtre \${FR}\$ et la danse \${FR}\$ ; le reste du temps est l’entracte\.", 7, "Ex4"))
P4 = {"chorale": F(ch_n, ch_d), "théâtre": F(th_n, th_d), "danse": F(da_n, da_d)}
HD, MD = map(entier, lire(rf"Le spectacle commence à \${NB}\$ h \${NB}\$, dans cet ordre : chorale, théâtre, entracte, danse\.", 2, "Ex4 Q4"))

# ce que seul le schéma de l'énoncé montre : rectangle a, disque b, points A et B (mesurés plus bas sur le dessin)
R8, R3 = FIG.EX1_RECT
D6, D5 = FIG.EX1_DISQUE
DEN = FIG.EX1_DEN
A_, B_ = FIG.EX1_A, FIG.EX1_B

# les données des schémas sont celles de la page
ok(FIG.EX1_GALETTES == G and FIG.EX1_AMIS == AM, "schémas : galettes et amis")
ok(FIG.EX1_C == F(cn, cd) and cd == DEN, "schémas : point C, en cinquièmes comme la graduation")
ok(FIG.EX2 == R2, f"schémas : résultats du tournoi {FIG.EX2} ≠ {R2}")
ok(FIG.EX3_KM == KM and FIG.EX3_MATIN == MAT and FIG.EX3_APM == APM and FIG.EX3_TOURS == TOURS and FIG.EX3_TOUR == TOUR, "schémas : parcours en canoë")
ok(FIG.EX4_DUREE == 60 * H4 and FIG.EX4_PARTS == P4 and FIG.EX4_DEBUT == (HD, MD) and FIG.EX4_ORDRE == ("chorale", "théâtre", "entracte", "danse"), "schémas : spectacle")

# ---------------------------------------------------------------- 1. Chaque relation entre nombres
OPS = r"(=|<|>|\\leqslant|\\geqslant|\\neq|\\approx)"
stats = {"egalites": 0, "comparaisons": 0, "illisibles": 0}


def enonces(txt):
    res = []
    for bloc in re.findall(r"\$\$(.+?)\$\$", txt, re.S):
        res.append(" ".join(bloc.split()))
    res += re.findall(r"\$([^$]+)\$", re.sub(r"\$\$.+?\$\$", " ", txt, flags=re.S))
    sortie = []
    for r in res:
        for morceau in re.split(r"\\qquad|\\quad", r):
            sortie.append(" ".join(morceau.split()))
    return sortie


def relations(brut, ou):
    morceaux = re.split(OPS, brut)
    if len(morceaux) < 3:
        return
    membres, ops = morceaux[0::2], morceaux[1::2]
    vals = [valeur(m) for m in membres]
    for i, op in enumerate(ops):
        a, b = vals[i], vals[i + 1]
        if a is None or b is None:
            if membres[i].strip() and membres[i + 1].strip():
                stats["illisibles"] += 1
                ok(not re.search(r"\d", membres[i]) or not re.search(r"\d", membres[i + 1]), f"{ou} : relation illisible « {brut} »")
            continue
        if op == "=":
            stats["egalites"] += 1
            ok(a == b, f"{ou} : égalité fausse « {brut} » ({membres[i].strip()} = {a}, pas {b})")
        elif op == "\\approx":
            ok(False, f"{ou} : « ≈ » inattendu dans cette page « {brut} »")
        else:
            stats["comparaisons"] += 1
            ok({"<": a < b, ">": a > b, "\\leqslant": a <= b, "\\geqslant": a >= b, "\\neq": a != b}[op], f"{ou} : comparaison fausse « {brut} »")


parties = re.split(r"^## Exercice (\d+) :", CORPS, flags=re.M)
for i in range(1, len(parties), 2):
    for brut in enonces(parties[i + 1]):
        relations(brut, f"Ex{parties[i]}")
for brut in enonces(parties[0]):
    relations(brut, "introduction")
ok(stats["egalites"] >= 90 and stats["comparaisons"] >= 15 and stats["illisibles"] <= 2, f"relations lues : {stats}")

# calculs en texte simple (FAQ, textes des images) : « 18/24 = 3/4 », « 35 ÷ 5 × 2 = 14 », « 5/12 < 8/12 »
NT = r"\d+(?:,\d+)?"
EXPR = rf"{NT}(?:(?: [×÷+−] |/){NT})*"
texte_stats = {"FAQ": 0, "images": 0}


def calcul_texte(e):
    e = e.replace(",", ".").replace("×", "*").replace("÷", "/").replace("−", "-")
    return F(eval(re.sub(r"(\d+\.\d+|\d+)", r"F('\1')", e), {"F": F, "__builtins__": {}}))


def relations_texte(txt, ou, cle):
    for m in re.finditer(rf"(?<![\d,/]){EXPR}(?: (?:=|<|>) {EXPR})+(?![\d,/]\d)", txt):
        morceaux = re.split(r" (=|<|>) ", m.group(0))
        vals = [calcul_texte(x) for x in morceaux[0::2]]
        for k, op in enumerate(morceaux[1::2]):
            texte_stats[cle] += 1
            a, b = vals[k], vals[k + 1]
            ok({"=": a == b, "<": a < b, ">": a > b}[op], f"{ou} : calcul faux « {m.group(0)} »")


# ---------------------------------------------------------------- 2. Chaque réponse, recalculée depuis l'énoncé
MOTS_N = {1: "un", 2: "deux", 3: "trois", 4: "quatre", 5: "cinq", 6: "six", 7: "sept"}
MOTS_D = {2: "demis", 3: "tiers", 4: "quarts", 5: "cinquièmes", 6: "sixièmes", 8: "huitièmes", 12: "douzièmes"}

# Exercice 1
ok(R3 < R8 and D5 < D6, "Ex1 : moins de parts coloriées que de parts")
ok(AM == 4, "Ex1 Q2 : « quarts » suppose 4 amis")
pg = F(G, AM)
ok(F(AM, G) > 1 and AM * F(AM, G) > G, "Ex1 Q2 : l’erreur donne plus d’une galette par ami")
c = F(cn, cd)
E, r = divmod(cn, DEN)
ok(r == 1 and E >= 1, "Ex1 Q3 : C est « un intervalle après » un entier")
ok((A_ * DEN).denominator == 1 and (B_ * DEN).denominator == 1 and 0 < A_ < 1 < B_ < 2, "Ex1 : A entre 0 et 1, B entre 1 et 2, sur des graduations")
a5, b5 = int(A_ * DEN), int(B_ * DEN)
for phrase, quoi in (
        (rf"Le rectangle est partagé en ${R8}$ parts égales, et ${R3}$ sont coloriées : ${fp(R3, R8)}$ du rectangle est colorié.", "Ex1 Q1 : a"),
        (rf"Le disque est partagé en ${D6}$ parts égales, et ${D5}$ sont coloriées : ${fp(D5, D6)}$ du disque est colorié.", "Ex1 Q1 : b"),
        (rf"Figure a : ${fp(R3, R8)}$, {MOTS_N[R3]} {MOTS_D[R8]}. Figure b : ${fp(D5, D6)}$, {MOTS_N[D5]} {MOTS_D[D6]}.", "Ex1 Q1"),
        (rf"« ${R3}$ parts coloriées et ${R8 - R3}$ blanches, donc ${fp(R3, R8 - R3)}$ ». Le dénominateur compte **toutes** les parts de la figure : ${R3} + {R8 - R3} = {R8}$, donc ${fp(R3, R8)}$.", "Ex1 Q1 : erreur"),
        (rf"Partager ${G}$ galettes en ${AM}$ parts égales, c’est calculer ${G} \div {AM}$.", "Ex1 Q2 : méthode"),
        (rf"En tout, ${G} \times {AM} = {G * AM}$ quarts, soit ${G * AM} \div {AM} = {G}$ quarts pour chaque ami.", "Ex1 Q2 : quarts"),
        (rf"${G}$ quarts de galette, c’est ${fp(G, AM)}$ de galette.", "Ex1 Q2 : fraction"),
        (rf"${fp(G, AM)} = {G} \div {AM} = {d(pg)}$. On vérifie : ${AM} \times {d(pg)} = {G}$, les ${AM}$ parts redonnent bien les ${G}$ galettes.", "Ex1 Q2 : quotient"),
        (rf"Chaque ami reçoit ${fp(G, AM)}$ de galette, c’est-à-dire ${G} \div {AM} = {d(pg)}$ galette.", "Ex1 Q2"),
        (rf"« ${fp(AM, G)}$ de galette ». Comme ${fp(AM, G)} > 1$, chaque ami aurait plus d’une galette, et les ${AM}$ amis en auraient ${AM} \times {fp(AM, G)} = {fp(AM * AM, G)}$, plus que les ${G}$ galettes. On divise le nombre de galettes par le nombre d’amis : ${G} \div {AM}$.", "Ex1 Q2 : erreur"),
        (rf"De $0$ à $1$, il y a ${DEN}$ intervalles égaux : chaque intervalle vaut ${fp(1, DEN)}$.", "Ex1 Q3 : graduation"),
        (rf"Le point $A$ est à ${a5}$ intervalles de l’origine : son abscisse est ${fp(a5, DEN)}$. Le point $B$ est à ${b5}$ intervalles : son abscisse est ${fp(b5, DEN)}$.", "Ex1 Q3 : A et B"),
        (rf"On compte ${cn}$ intervalles depuis l’origine : ${E} = {fp(E * DEN, DEN)}$, donc $C$ est un intervalle après le ${E}$.", "Ex1 Q3 : C"),
        (rf"$A$ a pour abscisse ${fp(a5, DEN)}$ et $B$ a pour abscisse ${fp(b5, DEN)}$ ; le point $C$ est placé ${cn}$ intervalles après l’origine, juste après le ${E}$.", "Ex1 Q3"),
        (rf"de $0$ à $1$, on voit ${DEN + 1}$ traits, mais seulement ${DEN}$ intervalles. Avec ${DEN + 1}$ parts, on lirait « ${fp(a5, DEN + 1)}$ » pour le point $A$, alors que son abscisse est ${fp(a5, DEN)}$.", "Ex1 Q3 : erreur"),
        (rf"On cherche le plus grand multiple de ${DEN}$ qui ne dépasse pas ${cn}$", "Ex1 Q4 : méthode"),
        (rf"${cn} = {E} \times {DEN} + {r}$, donc ${fp(cn, DEN)} = {fp(E * DEN, DEN)} + {fp(r, DEN)} = {E} + {fp(r, DEN)}$.", "Ex1 Q4 : décomposer"),
        (rf"${fp(r, DEN)}$ est compris entre $0$ et $1$, donc ${fp(cn, DEN)}$ est compris entre ${E}$ et ${E + 1}$ : ${fp(E * DEN, DEN)} < {fp(cn, DEN)} < {fp((E + 1) * DEN, DEN)}$.", "Ex1 Q4 : encadrer"),
        (rf"${fp(cn, DEN)} = {E} + {fp(r, DEN)}$, et ${E} < {fp(cn, DEN)} < {E + 1}$.", "Ex1 Q4"),
        (rf"« ${fp(cn, DEN)}$ est entre ${cn}$ et ${cn + 1}$ ». Or ${fp(cn, DEN)} = {cn} \div {DEN} = {d(c)}$ : le nombre est entre ${E}$ et ${E + 1}$.", "Ex1 Q4 : erreur")):
    ecrit(phrase, quoi)

# Exercice 2
gj, jj = R2["Jade"]
kj = gcd(gj, jj)
ok(F(gj, jj) == F(q1n, q1d) and (q1n, q1d) == (gj // kj, jj // kj), "Ex2 Q1 : la fraction de Jade est bien égale à celle de l’énoncé, irréductible")
s6 = 6
ok(F(gj - s6, jj - s6) != F(gj, jj), "Ex2 Q1 : l’erreur donne une autre fraction")
ecrit("::: etape Diviser par " + str(kj) + "\n", "Ex2 Q1 : titre de l’étape")
for phrase, quoi in (
        (rf"Jade a gagné ${gj}$ matchs sur ${jj}$ : la fraction est ${fp(gj, jj)}$.", "Ex2 Q1 : fraction"),
        (rf"${gj}$ et ${jj}$ sont tous les deux dans la table de ${kj}$ : ${fp(gj, jj)} = {fp(rf'{gj} \div {kj}', rf'{jj} \div {kj}')} = {fp(gj // kj, jj // kj)}$.", "Ex2 Q1 : diviser"),
        (rf"Jade a gagné ${fp(gj, jj)}$ de ses matchs, et ${fp(gj, jj)} = {fp(q1n, q1d)}$ : elle a gagné deux matchs sur trois.", "Ex2 Q1"),
        (rf"${gj} - {s6} = {gj - s6}$ et ${jj} - {s6} = {jj - s6}$, ce qui donne ${fp(gj - s6, jj - s6)}$. Or ${fp(gj - s6, jj - s6)} = {fq(F(gj - s6, jj - s6))}$, et ${fq(F(gj - s6, jj - s6))} \neq {fp(q1n, q1d)}$", "Ex2 Q1 : erreur")):
    ecrit(phrase, quoi)
ok(F(q1n, q1d) == F(2, 3), "Ex2 Q1 : « deux matchs sur trois »")

simpl = {}
for nom in ("Lina", "Zoé"):
    a, b = R2[nom]
    k = gcd(a, b)
    ok(k == 3, f"Ex2 Q2 : {nom}, simplification par 3 (schéma « ÷ 3 »)")
    simpl[nom] = (a // k, b // k)
    ecrit(rf"::: etape {nom}" + "\n" + rf"${a}$ et ${b}$ sont dans la table de ${k}$ : ${fp(a, b)} = {fp(rf'{a} \div {k}', rf'{b} \div {k}')} = {fp(a // k, b // k)}$.", f"Ex2 Q2 : {nom}")
am, bm = R2["Mia"]
ok(gcd(am, bm) == 1 and all(am % p for p in range(2, am)) and bm % am != 0, "Ex2 Q2 : Mia irréductible, numérateur premier")
gz, jz = R2["Zoé"]
for phrase, quoi in (
        (rf"${am}$ n’est divisible que par $1$ et par ${am}$, et ${bm}$ n’est pas dans la table de ${am}$ : ${fp(am, bm)}$ ne se simplifie pas.", "Ex2 Q2 : Mia"),
        (rf"Lina : ${fp(*R2['Lina'])} = {fp(*simpl['Lina'])}$. Mia : ${fp(am, bm)}$, irréductible. Zoé : ${fp(gz, jz)} = {fp(*simpl['Zoé'])}$.", "Ex2 Q2"),
        (rf"${gz} \div 3 = {gz // 3}$ mais ${jz} \div 2 = {jz // 2}$, ce qui donne ${fp(gz // 3, jz // 2)}$. Or ${fp(gz // 3, jz // 2)} = {fq(F(gz // 3, jz // 2))}$, alors que ${fp(gz, jz)} = {fp(*simpl['Zoé'])}$, et ${fq(F(gz // 3, jz // 2))} \neq {fp(*simpl['Zoé'])}$.", "Ex2 Q2 : erreur")):
    ecrit(phrase, quoi)

meme = [n for n in ("Jade", "Mia", "Zoé") if R2[n][1] == R2["Jade"][1]]
ok(meme == ["Jade", "Mia", "Zoé"] and R2["Lina"][1] != R2["Jade"][1], "Ex2 Q3 : Jade, Mia et Zoé ont joué le même nombre de matchs, pas Lina")
n12 = R2["Jade"][1]
ordre3 = sorted(meme, key=lambda n: R2[n][0])
ok(ordre3 == ["Mia", "Jade", "Zoé"], f"Ex2 Q3 : ordre {ordre3}")
ok(F(*simpl["Zoé"]) > F(q1n, q1d) and q1d < simpl["Zoé"][1], "Ex2 Q3 : l’erreur (plus petit dénominateur) donne le mauvais sens")
for phrase, quoi in (
        (rf"Jade, Mia et Zoé ont joué ${n12}$ matchs chacune : leurs fractions ont le même dénominateur, ${n12}$.", "Ex2 Q3 : méthode"),
        (rf"Jade : ${fp(*R2['Jade'])}$ ; Mia : ${fp(*R2['Mia'])}$ ; Zoé : ${fp(*R2['Zoé'])}$.", "Ex2 Q3 : fractions"),
        (rf"${R2['Mia'][0]} < {R2['Jade'][0]} < {R2['Zoé'][0]}$, donc ${fp(*R2['Mia'])} < {fp(*R2['Jade'])} < {fp(*R2['Zoé'])}$.", "Ex2 Q3 : comparer"),
        (rf"Zoé a gagné la plus grande part de ses matchs, puis Jade, puis Mia : ${fp(*R2['Mia'])} < {fp(*R2['Jade'])} < {fp(*R2['Zoé'])}$.", "Ex2 Q3"),
        (rf"« ${fp(q1n, q1d)}$ a le plus petit dénominateur, donc Jade a fait mieux que Zoé ». Avec le même dénominateur, ${fp(q1n, q1d)} = {fp(*R2['Jade'])}$ et ${fp(*simpl['Zoé'])} = {fp(*R2['Zoé'])}$, et ${fp(*R2['Jade'])} < {fp(*R2['Zoé'])}$ : Zoé a fait mieux.", "Ex2 Q3 : erreur")):
    ecrit(phrase, quoi)

nl = R2["Lina"][1]
ok(nl == 2 * n12, "Ex2 Q4 : Lina a joué deux fois plus de matchs")
en24 = {n: R2[n][0] * nl // R2[n][1] for n in R2}
classement = sorted(R2, key=lambda n: -F(*R2[n]))
ok(len(set(F(*x) for x in R2.values())) == 4, "Ex2 Q4 : pas d’ex æquo")
ok(classement == ["Zoé", "Jade", "Lina", "Mia"], f"Ex2 Q4 : classement {classement}")
ok(max(R2, key=lambda n: R2[n][0]) == "Lina" and classement[0] != "Lina" and F(*R2["Lina"]) < F(*R2["Jade"]), "Ex2 Q4 : Lina a le plus de victoires, mais n’est pas première")
for phrase, quoi in (
        (rf"Lina a joué ${nl}$ matchs : sa fraction n’a pas le même dénominateur que les autres. Comme ${nl} = 2 \times {n12}$,", "Ex2 Q4 : méthode"),
        (rf"Jade : ${fp(*R2['Jade'])} = {fp(rf'{gj} \times 2', rf'{jj} \times 2')} = {fp(en24['Jade'], nl)}$. Mia : ${fp(*R2['Mia'])} = {fp(en24['Mia'], nl)}$. Zoé : ${fp(*R2['Zoé'])} = {fp(en24['Zoé'], nl)}$. Lina : ${fp(*R2['Lina'])}$.", "Ex2 Q4 : en 24es"),
        ("$" + " > ".join(str(en24[n]) for n in classement) + "$, donc $" + " > ".join(fp(en24[n], nl) for n in classement) + "$.", "Ex2 Q4 : ranger"),
        ("Classement : " + ", puis ".join(f"{n} (${fp(*R2[n])}$)" for n in classement) + ".", "Ex2 Q4"),
        (rf"Lina en a gagné le plus, ${R2['Lina'][0]}$, et serait première. Mais elle a joué ${nl}$ matchs, deux fois plus que les autres : ${fp(*R2['Lina'])} < {fp(en24['Jade'], nl)}$, elle a gagné une plus petite part de ses matchs que Jade.", "Ex2 Q4 : erreur")):
    ecrit(phrase, quoi)

# Exercice 3
k3 = md_ // ad_
ok(md_ % ad_ == 0 and APM == F(1, 2), "Ex3 Q1 : 8 est un multiple de 2 ; « la moitié »")
jour = MAT + APM
reste = 1 - jour
km_m, km_a, km_r = KM * MAT, KM * APM, KM * reste
ok(all(x.denominator == 1 for x in (km_m, km_a, km_r)), "Ex3 Q3 : kilomètres entiers")
ok(KM // md_ * md_ == KM and KM % mn_ == 0 and KM // mn_ * md_ > KM, "Ex3 Q3 : l’erreur (÷ numérateur) dépasse le parcours")
tot = TOURS * TOUR
ok(tot < LIM and LIM * TOUR.denominator == tot.numerator + 1, "Ex3 Q4 : un huitième de moins que 2 km")
ok(F(4, 10) < APM, "Ex3 Q1 : l’erreur donne moins que l’après-midi")
for phrase, quoi in (
        (rf"Ici, ${md_}$ est un multiple de ${ad_}$ : on écrit ${fp(an_, ad_)}$ en huitièmes", "Ex3 Q1 : méthode"),
        (rf"${fp(an_, ad_)} = {fp(rf'{an_} \times {k3}', rf'{ad_} \times {k3}')} = {fp(an_ * k3, md_)}$.", "Ex3 Q1 : moitié en huitièmes"),
        (rf"${fp(mn_, md_)} + {fp(an_ * k3, md_)} = {fp(f'{mn_} + {an_ * k3}', md_)} = {fp(jour.numerator, md_)}$.", "Ex3 Q1 : additionner"),
        (rf"Dans la journée, le groupe a fait ${fp(mn_, md_)} + {fp(an_, ad_)} = {fq(jour)}$ du parcours.", "Ex3 Q1"),
        (rf"${mn_} + {an_} = {mn_ + an_}$ et ${md_} + {ad_} = {md_ + ad_}$, ce qui donne ${fp(mn_ + an_, md_ + ad_)}$. Or ${fp(mn_ + an_, md_ + ad_)} < {fp(an_, ad_)}$", "Ex3 Q1 : erreur"),
        (rf"Le parcours entier, c’est $1 = {fp(md_, md_)}$.", "Ex3 Q2 : méthode"),
        (rf"${fp(md_, md_)} - {fq(jour)} = {fp(f'{md_} - {jour.numerator}', md_)} = {fq(reste)}$.", "Ex3 Q2 : soustraire"),
        (rf"Il reste ${fq(reste)}$ du parcours pour le lendemain.", "Ex3 Q2"),
        (rf"Calculer ${md_} - {jour.numerator} = {reste.numerator}$ et répondre « il reste ${reste.numerator}$ », sans dénominateur.", "Ex3 Q2 : erreur"),
        (rf"Pour prendre les $\dfrac{{a}}{{b}}$ de ${KM}$ km, on divise ${KM}$ par $b$", "Ex3 Q3 : méthode"),
        (rf"Les ${fp(mn_, md_)}$ de ${KM}$ km : ${KM} \div {md_} = {KM // md_}$, puis ${KM // md_} \times {mn_} = {km_m}$ km.", "Ex3 Q3 : matin"),
        (rf"La moitié de ${KM}$ km : ${KM} \div 2 = {km_a}$ km.", "Ex3 Q3 : après-midi"),
        (rf"${fq(reste)}$ de ${KM}$ km : ${KM} \div {md_} = {km_r}$ km. On vérifie : ${km_m} + {km_a} + {km_r} = {KM}$ km, et les ${fq(jour)}$ de ${KM}$ km font ${KM} \div {md_} \times {jour.numerator} = {KM * jour}$ km, soit ${km_m} + {km_a}$.", "Ex3 Q3 : reste"),
        (rf"Le groupe a parcouru ${km_m}$ km le matin et ${km_a}$ km l’après-midi, soit ${km_m + km_a}$ km ; il reste ${km_r}$ km.", "Ex3 Q3"),
        (rf"${KM} \div {mn_} \times {md_} = {KM // mn_ * md_}$ km pour le matin, plus que tout le parcours ! On divise par le dénominateur, ${md_}$, puis on multiplie par le numérateur, ${mn_}$.", "Ex3 Q3 : erreur"),
        (rf"${TOURS}$ tours de ${fp(tn_, td_)}$ km, c’est ${TOURS} \times {fp(tn_, td_)}$ km.", "Ex3 Q4 : méthode"),
        (rf"${TOURS} \times {fp(tn_, td_)} = " + " + ".join([fp(tn_, td_)] * TOURS) + rf" = {fp(rf'{TOURS} \times {tn_}', td_)} = {fp(tot.numerator, td_)}$ km.", "Ex3 Q4 : distance"),
        (rf"${LIM} = {fp(LIM * td_, td_)}$ et ${tot.numerator} < {LIM * td_}$, donc ${fp(tot.numerator, td_)} < {LIM}$ : il manque ${fq(LIM - tot)}$ km pour atteindre ${LIM}$ km.", "Ex3 Q4 : comparer"),
        (rf"${fp(tot.numerator, td_)} = {tot.numerator} \div {td_} = {d(tot)}$ km.", "Ex3 Q4 : décimal"),
        (rf"Autour de l’île, le groupe fait ${fp(tot.numerator, td_)}$ km, soit ${d(tot)}$ km : c’est moins de ${LIM}$ km.", "Ex3 Q4"),
        (rf"${fp(rf'{TOURS} \times {tn_}', rf'{TOURS} \times {td_}')} = {fp(TOURS * tn_, TOURS * td_)}$. Mais ${fp(TOURS * tn_, TOURS * td_)} = {fp(tn_, td_)}$, la longueur d’un seul tour", "Ex3 Q4 : erreur")):
    ecrit(phrase, quoi)
ok(tot.denominator == td_, "Ex3 Q4 : 15/8 irréductible")

# Exercice 4
MIN = 60 * H4
d12 = {n: q * 12 for n, q in P4.items()}
ok(all(x.denominator == 1 for x in d12.values()) and P4["théâtre"].denominator == 12, "Ex4 : tout s’écrit en douzièmes")
d12 = {n: int(x) for n, x in d12.items()}
somme = sum(P4.values())
ent = 1 - somme
ok(somme == F(11, 12) and ent == F(1, 12), "Ex4 : 11/12 et 1/12")
mins = {n: MIN * q for n, q in P4.items()}
mins["entracte"] = MIN * ent
ok(all(x.denominator == 1 for x in mins.values()) and sum(mins.values()) == MIN, "Ex4 Q3 : minutes entières, total")
mins = {n: int(x) for n, x in mins.items()}
ok(P4["théâtre"] > P4["chorale"] and P4["théâtre"] / P4["chorale"] < 5, "Ex4 Q2 : théâtre plus long, mais pas 5 fois")
ok(F(1 + 5 + 1, 3 + 12 + 6) == P4["chorale"], "Ex4 Q1 : l’erreur redonne la part de la chorale")
ok((H4 * 100) % 3 != 0, "Ex4 Q3 : 200 ÷ 3 ne tombe pas juste")
# horaires
fins, t_min = {}, HD * 60 + MD
for n in ("chorale", "théâtre", "entracte", "danse"):
    t_min += mins[n]
    fins[n] = divmod(t_min, 60)
ok(fins["danse"] == divmod(HD * 60 + MD + MIN, 60), "Ex4 Q4 : le spectacle finit 2 h après le début")


def hm(h, m):
    return rf"${h}$ h ${m:02d}$"


fc, ft_, fe, fd = fins["chorale"], fins["théâtre"], fins["entracte"], fins["danse"]
somme12 = f"{d12['chorale']} + {d12['théâtre']} + {d12['danse']}"
ok(MD + mins["chorale"] >= 60 and ft_[1] == 0, "Ex4 Q4 : la chorale passe l’heure, le théâtre finit à l’heure pile")
for phrase, quoi in (
        (rf"${fp(1, 3)} = {fp(r'1 \times 4', r'3 \times 4')} = {fp(d12['chorale'], 12)}$ et ${fp(1, 6)} = {fp(r'1 \times 2', r'6 \times 2')} = {fp(d12['danse'], 12)}$.", "Ex4 Q1 : douzièmes"),
        (rf"${fp(d12['chorale'], 12)} + {fp(d12['théâtre'], 12)} + {fp(d12['danse'], 12)} = {fp(somme12, 12)} = {fq(somme)}$.", "Ex4 Q1 : additionner"),
        (rf"La chorale, le théâtre et la danse occupent ensemble ${fq(somme)}$ de la durée du spectacle.", "Ex4 Q1"),
        (rf"$1 + 5 + 1 = 7$ et $3 + 12 + 6 = 21$, ce qui donne ${fp(7, 21)}$. Or ${fp(7, 21)} = {fq(P4['chorale'])}$, la part de la chorale seule", "Ex4 Q1 : erreur"),
        (rf"${fp(12, 12)} - {fq(somme)} = {fp('12 - 11', 12)} = {fq(ent)}$.", "Ex4 Q2 : entracte"),
        (rf"Théâtre : ${fq(P4['théâtre'])}$ ; chorale : ${fq(P4['chorale'])} = {fp(d12['chorale'], 12)}$. Et ${fq(P4['théâtre'])} > {fp(d12['chorale'], 12)}$.", "Ex4 Q2 : comparer"),
        (rf"L’entracte occupe ${fq(ent)}$ de la durée, et le théâtre dure plus longtemps que la chorale : ${fq(P4['théâtre'])} > {fq(P4['chorale'])}$.", "Ex4 Q2"),
        (rf"un tiers, c’est ${d12['chorale']}$ douzièmes, car ${fp(1, 3)} = {fp(d12['chorale'], 12)}$, et le théâtre dure ${d12['théâtre']}$ douzièmes, à peine plus.", "Ex4 Q2 : erreur"),
        (rf"${H4}$ h, c’est ${H4} \times 60 = {MIN}$ min.", "Ex4 Q3 : méthode"),
        (rf"Chorale : ${MIN} \div 3 = {mins['chorale']}$ min. Danse : ${MIN} \div 6 = {mins['danse']}$ min.", "Ex4 Q3 : chorale et danse"),
        (rf"Théâtre : ${MIN} \div 12 = {MIN // 12}$, puis ${MIN // 12} \times 5 = {mins['théâtre']}$ min. Entracte : ${MIN} \div 12 = {mins['entracte']}$ min.", "Ex4 Q3 : théâtre et entracte"),
        (rf"${mins['chorale']} + {mins['théâtre']} + {mins['danse']} + {mins['entracte']} = {MIN}$ min, c’est-à-dire ${H4}$ h.", "Ex4 Q3 : total"),
        (rf"Chorale : ${mins['chorale']}$ min ; théâtre : ${mins['théâtre']}$ min ; danse : ${mins['danse']}$ min ; entracte : ${mins['entracte']}$ min. Le total fait bien ${MIN}$ min, soit ${H4}$ h.", "Ex4 Q3"),
        (rf"Compter une heure comme $100$ min, donc ${H4}$ h comme ${H4 * 100}$ min : la division ${H4 * 100} \div 3$ ne tombe même pas juste. Une heure dure $60$ min, donc ${H4} \times 60 = {MIN}$ min, et l’entracte dure ${MIN} \div 12 = {mins['entracte']}$ min.", "Ex4 Q3 : erreur"),
        (hm(HD, MD) + rf" et ${mins['chorale']}$ min : ${MD} + {mins['chorale']} = {MD + mins['chorale']}$ et ${MD + mins['chorale']} = 60 + {MD + mins['chorale'] - 60}$, donc la chorale finit à " + hm(*fc) + ".", "Ex4 Q4 : chorale"),
        (hm(*fc) + rf" et ${mins['théâtre']}$ min : ${fc[1]} + {mins['théâtre']} = {fc[1] + mins['théâtre']}$, donc le théâtre finit à " + hm(*ft_) + rf". L’entracte dure ${mins['entracte']}$ min : il finit à " + hm(*fe) + ".", "Ex4 Q4 : théâtre et entracte"),
        ("La danse commence à " + hm(*fe) + rf" et dure ${mins['danse']}$ min : elle finit à " + hm(*fd) + ". On vérifie : de " + hm(HD, MD) + " à " + hm(*fd) + rf", il y a bien ${H4}$ h.", "Ex4 Q4 : danse"),
        ("La danse commence à " + hm(*fe) + ", et le spectacle se termine à " + hm(*fd) + ".", "Ex4 Q4"),
        (rf"${HD}{{,}}{MD} + 0{{,}}{mins['chorale']} = {HD}{{,}}{MD + mins['chorale']}$, puis lire « ${HD}$ h ${MD + mins['chorale']}$ ». Une heure n’a que $60$ minutes : ${MD} + {mins['chorale']} = {MD + mins['chorale']}$ min, c’est $1$ h et ${MD + mins['chorale'] - 60}$ min, donc la chorale finit à " + hm(*fc) + ".", "Ex4 Q4 : erreur")):
    ecrit(phrase, quoi)
ok(fe == (fe[0], fe[1]) and fins["théâtre"] < fins["entracte"] < fins["danse"], "Ex4 Q4 : ordre des horaires")

# ---------------------------------------------------------------- 3. Les schémas
noms_fig = list(FIG.FIGURES)
code = FIG.FIGURES
N_ = noms_fig
NUM = r"(-?\d+\.\d{3})"


def textes(code_):
    res = []
    for m in re.finditer(r"(?:\]|\))\s*\{", code_):
        fin = accolade(code_, m.end() - 1)
        if code_[fin + 1:fin + 3].lstrip().startswith(";"):
            res.append(code_[m.end():fin])
    return res


def proche(a, b, eps=0.0011):
    return abs(float(a) - float(b)) <= eps


def cases(code_, bord="otInk!55"):
    """Rectangles « \\filldraw[fill=…, draw=bord, …] (x1,y1) rectangle (x2,y2) » : (remplissage, x1, y1, x2, y2)."""
    res = []
    for m in re.finditer(rf"\\filldraw\[fill=([^,\]]+), draw={re.escape(bord)}, line width=[\d.]+pt\] \({NUM},{NUM}\) rectangle \({NUM},{NUM}\);", code_):
        res.append((m.group(1),) + tuple(float(m.group(k)) for k in range(2, 6)))
    return res


def bandes(code_):
    """Bandes : parts groupées par hauteur, triées de gauche à droite → [(y, [(remplissage, x1, x2)])], de haut en bas."""
    groupes = {}
    for fill, x1, y1, x2, y2 in cases(code_):
        groupes.setdefault((y1, y2), []).append((fill, x1, x2))
    return [(y, sorted(p, key=lambda z: z[1])) for y, p in sorted(groupes.items(), key=lambda z: -z[0][0])]


def bande_ok(parts, n, colories, quoi, coul=None):
    """n parts égales et contiguës ; les « colories » premières remplies (couleur coul si donnée), les autres blanches."""
    ok(len(parts) == n, f"{quoi} : {len(parts)} parts au lieu de {n}")
    if len(parts) != n:
        return 0, 0
    larg = [x2 - x1 for _, x1, x2 in parts]
    ok(max(larg) - min(larg) < 0.002 and all(proche(parts[k][2], parts[k + 1][1]) for k in range(n - 1)), f"{quoi} : parts inégales ou disjointes")
    remplies = [f for f, _, _ in parts if f != "white"]
    ok(len(remplies) == colories and all(f != "white" for f, _, _ in parts[:colories]), f"{quoi} : {len(remplies)} parts coloriées au lieu de {colories}")
    if coul is not None:
        ok(all(f == coul for f in remplies), f"{quoi} : couleur des parts coloriées")
    return parts[0][1], parts[-1][2]


# rectangle a et disque b (énoncé et question 1)
for nom in (N_[0], N_[1]):
    cel = cases(code[nom])
    ok(len(cel) == R8 and len({round(x2 - x1, 3) for _, x1, _, x2, _ in cel}) == 1 and len({round(y2 - y1, 3) for _, _, y1, _, y2 in cel}) == 1, f"{nom} : {R8} cases égales")
    ok(sum(f == FIG.C_COL for f, *_ in cel) == R3 and sum(f == "white" for f, *_ in cel) == R8 - R3, f"{nom} : {R3} cases coloriées")
    xs = sorted({round(x1, 3) for _, x1, _, _, _ in cel} | {round(x2, 3) for _, _, _, x2, _ in cel})
    ys = sorted({round(y1, 3) for _, _, y1, _, _ in cel} | {round(y2, 3) for _, _, _, _, y2 in cel})
    ok(proche(xs[0], FIG.RX) and proche(xs[-1], FIG.RX + FIG.RL) and proche(ys[0], FIG.RY) and proche(ys[-1], FIG.RY + FIG.RH), f"{nom} : cases dans le rectangle")
    secs = re.findall(r"\\fill\[" + re.escape(FIG.C_COL) + r"\] \(" + NUM + "," + NUM + r"\) -- \([^)]*\) arc\[start angle=(-?[\d.]+), end angle=(-?[\d.]+), radius=" + NUM + r"\]", code[nom])
    rayons = re.findall(r"\\draw\[otInk!55, line width=0\.5pt\] \(" + f"{FIG.DX:.3f},{FIG.DY:.3f}" + r"\) -- ", code[nom])
    ok(len(rayons) == D6 and len(secs) == D5 and all(proche(float(b_) - float(a_), 360 / D6, 0.06) for _, _, a_, b_, _ in secs), f"{nom} : disque en {D6} secteurs égaux, {D5} coloriés")
    ok(len({(a_, b_) for _, _, a_, b_, _ in secs}) == D5, f"{nom} : secteurs coloriés distincts")

# points A, B (et C) sur la demi-droite, à leur abscisse et sur une graduation
for nom, attendus in ((N_[0], [A_, B_]), (N_[3], [A_, B_, c])):
    pts = re.findall(r"\\fill\[[^\]]+\] \(" + NUM + "," + NUM + r"\) circle \(0\.065\);", code[nom])
    absc = [F(round((float(x) - FIG.AX) / FIG.AU * DEN)) / DEN for x, _ in pts]
    ok(len(pts) == len(attendus) and all(proche((float(x) - FIG.AX) / FIG.AU, q, 0.002) for (x, _), q in zip(pts, attendus)), f"{nom} : points aux abscisses {attendus} (lu : {absc})")
    ticks = re.findall(r"\\draw\[otInk, line width=0\.[69]pt\] \(" + NUM + "," + NUM + r"\) -- \(" + NUM + "," + NUM + r"\);", code[nom])
    ok(len(ticks) == DEN * FIG.EX1_MAX + 1 and all(proche(float(t[0]), FIG.AX + k * FIG.AU / DEN) for k, t in enumerate(ticks)), f"{nom} : {DEN * FIG.EX1_MAX + 1} graduations régulières")
ok("C" not in " ".join(textes(code[N_[0]])) and "dfrac" not in code[N_[0]], "énoncé Ex1 : ni le point C ni une fraction")
ok(all(fq(q) in " ".join(textes(code[N_[3]])) for q in (A_, B_, c)), "Ex1 Q3 : abscisses écrites sous les points")
acc = re.findall(r"decoration=\{brace, amplitude=4pt\}\] \(" + NUM + "," + NUM + r"\) -- \(" + NUM + "," + NUM + r"\);", code[N_[4]])
ok(len(acc) == 2 and proche(acc[0][0], FIG.AX) and proche(acc[0][2], FIG.AX + E * FIG.AU) and proche(acc[1][0], FIG.AX + E * FIG.AU)
   and proche(acc[1][2], FIG.AX + float(c) * FIG.AU), "Ex1 Q4 : accolades de 0 à 2, puis de 2 à C")
# galettes : un quart orange par galette ; la part d'un ami : 3 quarts
gal = re.findall(r"\\fill\[otOrange!16\] \(" + NUM + "," + NUM + r"\) circle", code[N_[2]])
quarts = re.findall(r"\\fill\[otOrange!85\] \(" + NUM + "," + NUM + r"\) -- ", code[N_[2]])
ok(len(gal) == G and len(quarts) == G + G, f"Ex1 Q2 : {G} galettes, un quart chacune, et la part de {G} quarts")
ok(all(len(re.findall(r"\\draw\[otInk!55, line width=0\.5pt\] \(" + re.escape(f"{x},{y}") + r"\) -- ", code[N_[2]])) == AM for x, y in gal), "Ex1 Q2 : chaque galette coupée en quarts")

# tableau du tournoi
cel = [x for x in textes(code[N_[5]])]
ok(cel[3:3 + 12] == [z for n in ("Jade", "Lina", "Mia", "Zoé") for z in (n, f"${R2[n][0]}$", f"${R2[n][1]}$")], f"énoncé Ex2 : cases du tableau {cel}")
ok("dfrac" not in code[N_[5]] and "rréductible" not in code[N_[5]], "énoncé Ex2 : aucune fraction")
# 8/12 = 2/3 : deux bandes de même longueur, parties coloriées de même longueur
b_ = bandes(code[N_[6]])
ok(len(b_) == 2, "Ex2 Q1 : deux bandes")
if len(b_) == 2:
    x0a, x1a = bande_ok(b_[0][1], jj, gj, "Ex2 Q1 : bande de Jade")
    x0b, x1b = bande_ok(b_[1][1], q1d, q1n, "Ex2 Q1 : bande des tiers")
    ok(proche(x0a, x0b) and proche(x1a, x1b), "Ex2 Q1 : bandes de même longueur")
    ok(proche(b_[0][1][gj - 1][2], b_[1][1][q1n - 1][2]), "Ex2 Q1 : parties coloriées de même longueur")
for nom, (a, b) in (("Lina", R2["Lina"]), ("Zoé", R2["Zoé"])):
    ok(f"${fp(a, b)}$" in textes(code[N_[7]]) and f"${fp(*simpl[nom])}$" in textes(code[N_[7]]), f"Ex2 Q2 : {nom} dans le schéma")
ok(code[N_[7]].count(r"$\div\, 3$") == 4, "Ex2 Q2 : flèches « ÷ 3 »")
b_ = bandes(code[N_[8]])
noms3 = [x for x in textes(code[N_[8]]) if x in R2]
ok(noms3 == ["Mia", "Jade", "Zoé"] and len(b_) == 3, f"Ex2 Q3 : trois bandes {noms3}")
for (y, parts), nom in zip(b_, noms3):
    bande_ok(parts, R2[nom][1], R2[nom][0], f"Ex2 Q3 : bande de {nom}", FIG.COUL2[nom])
ok(len({(p[0][1], p[-1][2]) for _, p in b_}) == 1, "Ex2 Q3 : bandes de même longueur, alignées")
b_ = bandes(code[N_[9]])
rangs = [x for x in textes(code[N_[9]]) if re.fullmatch(r"\d\. \w+", x)]
ok(rangs == [f"{i + 1}. {n}" for i, n in enumerate(classement)] and len(b_) == 4, f"Ex2 Q4 : classement dessiné {rangs}")
for (y, parts), nom in zip(b_, classement):
    bande_ok(parts, nl, en24[nom], f"Ex2 Q4 : bande de {nom}", FIG.COUL2[nom])
ok(len({(round(p[0][1], 3), round(p[-1][2], 3)) for _, p in b_}) == 1, "Ex2 Q4 : bandes de même longueur")

# canoë : bandes du parcours
b_ = bandes(code[N_[11]])
ok(len(b_) == 1, "Ex3 Q1 : une bande")
if b_:
    parts = b_[0][1]
    ok(len(parts) == md_ and [f for f, _, _ in parts] == ["otNavy!40"] * mn_ + ["otGreen!50"] * (an_ * k3) + ["white"] * (md_ - jour.numerator), "Ex3 Q1 : 3 huitièmes, puis 4, puis la part restante")
    bande_ok(parts, md_, jour.numerator, "Ex3 Q1 : bande")
b_ = bandes(code[N_[12]])
if b_:
    parts = b_[0][1]
    ok([f for f, _, _ in parts] == ["otMuted!35"] * jour.numerator + ["otOrange!85"] * reste.numerator, "Ex3 Q2 : 7 parts faites, 1 restante")
    bande_ok(parts, md_, md_, "Ex3 Q2 : bande")
seg = cases(code[N_[13]])
k_km = FIG.L3 / KM
ok(len(seg) == 3 and [round((x2 - x1) / k_km, 3) for _, x1, _, x2, _ in seg] == [km_m, km_a, km_r] and proche(seg[0][1], FIG.X3) and proche(seg[-1][3], FIG.X3 + FIG.L3)
   and all(proche(seg[k][3], seg[k + 1][1]) for k in range(2)), "Ex3 Q3 : segments de 9, 12 et 3 km à l’échelle")
sep = re.findall(r"\\draw\[otInk!55, line width=0\.5pt\] \(" + NUM + "," + NUM + r"\) -- ", code[N_[13]])
ok(len(sep) == md_ - 1 and all(proche((float(x) - FIG.X3) / k_km, 3 * (i + 1)) for i, (x, _) in enumerate(sep)), "Ex3 Q3 : parts de 3 km")
grads = [x for x in textes(code[N_[13]]) if re.fullmatch(r"\$\d+\$", x)]
ok(grads == [f"${g}$" for g in range(0, KM + 1, KM // md_)], "Ex3 Q3 : graduations tous les 3 km")
bonds = re.findall(r"\\draw\[otOrange!90!black, line width=1pt, -\{Stealth\[length=1\.8mm\]\}\] \(" + NUM + "," + NUM + r"\) \.\. controls \([^)]*\) \.\. \(" + NUM + "," + NUM + r"\);", code[N_[14]])
x0q, uq = 0.45, 3.5
ok(len(bonds) == TOURS and all(proche((float(a) - x0q) / uq, TOUR * i) and proche((float(b) - x0q) / uq, TOUR * (i + 1)) for i, (a, _, b, _) in enumerate(bonds)), f"Ex3 Q4 : {TOURS} bonds de 5/8")
pt = re.findall(r"\\fill\[otNavy\] \(" + NUM + "," + NUM + r"\) circle", code[N_[14]])
ok(len(pt) == 1 and proche((float(pt[0][0]) - x0q) / uq, tot), "Ex3 Q4 : le point d’arrivée à 15/8")
ticks = re.findall(r"\\draw\[otInk, line width=0\.[69]pt\] \(" + NUM + "," + NUM + r"\) -- ", code[N_[14]])
ok(len(ticks) == 2 * td_ + 1, "Ex3 Q4 : demi-droite graduée en huitièmes de 0 à 2")

# spectacle : bandes en douzièmes
COUL4 = FIG.COUL4
b_ = bandes(code[N_[16]])
if len(b_) == 1:
    ok([f for f, _, _ in b_[0][1]] == [COUL4["chorale"]] * d12["chorale"] + [COUL4["théâtre"]] * d12["théâtre"] + [COUL4["danse"]] * d12["danse"] + ["white"], "Ex4 Q1 : 4, 5 et 2 douzièmes, entracte en blanc")
    bande_ok(b_[0][1], 12, 11, "Ex4 Q1 : bande")
else:
    ok(False, "Ex4 Q1 : une bande")
b_ = bandes(code[N_[17]])
ok(len(b_) == 3, "Ex4 Q2 : trois bandes")
if len(b_) == 3:
    ok([f for f, _, _ in b_[0][1]] == ["otMuted!30"] * 11 + [COUL4["entracte"]], "Ex4 Q2 : entracte = la dernière douzième")
    bande_ok(b_[1][1], d12["chorale"], d12["chorale"], "Ex4 Q2 : chorale", COUL4["chorale"])
    bande_ok(b_[2][1], d12["théâtre"], d12["théâtre"], "Ex4 Q2 : théâtre", COUL4["théâtre"])
    w = {round(x2 - x1, 3) for _, p in b_ for _, x1, x2 in p}
    ok(len(w) == 1, "Ex4 Q2 : toutes les parts sont des douzièmes de même largeur")
    ok(proche(b_[1][1][0][1], b_[2][1][0][1]), "Ex4 Q2 : chorale et théâtre alignés à gauche")
b_ = bandes(code[N_[18]])
if len(b_) == 1:
    ok([f for f, _, _ in b_[0][1]] == [COUL4["chorale"]] * d12["chorale"] + [COUL4["théâtre"]] * d12["théâtre"] + [COUL4["danse"]] * d12["danse"] + [COUL4["entracte"]] * 1, "Ex4 Q3 : 12 parts de 10 min")
    bande_ok(b_[0][1], 12, 12, "Ex4 Q3 : bande")
grads = re.findall(r"at \(" + NUM + "," + NUM + r"\) \{\$(\d+)\$\};", code[N_[18]])
cumul = [0, mins["chorale"], mins["chorale"] + mins["théâtre"], MIN - mins["entracte"], MIN]
ok([int(g) for *_, g in grads] == cumul and all(proche((float(x) - FIG.X4) / FIG.L4 * MIN, g) for x, _, g in [(a, b, int(g)) for a, b, g in grads]), f"Ex4 Q3 : graduations {cumul} à l’échelle")
seg = cases(code[N_[19]])
ok([round((x2 - x1) / 0.065, 2) for _, x1, _, x2, _ in seg] == [mins[n] for n in FIG.EX4_ORDRE] and [f for f, *_ in seg] == [COUL4[n] for n in FIG.EX4_ORDRE]
   and all(proche(seg[k][3], seg[k + 1][1]) for k in range(3)), "Ex4 Q4 : frise à l’échelle, dans l’ordre du programme")
heures = [x for x in textes(code[N_[19]]) if " h " in x]
att = [hm(HD, MD)] + [hm(*fins[n]) for n in FIG.EX4_ORDRE]
ok(heures == att, f"Ex4 Q4 : horaires de la frise {heures} ≠ {att}")

# légendes écrites dans les schémas
LEGENDES = {
    N_[1]: [rf"${R3}$ parts coloriées sur ${R8}$", rf"${fp(R3, R8)}$ : {MOTS_N[R3]} {MOTS_D[R8]}", rf"${D5}$ parts coloriées sur ${D6}$", rf"${fp(D5, D6)}$ : {MOTS_N[D5]} {MOTS_D[D6]}"],
    N_[2]: ["un quart de chaque galette", rf"\begin{{tabular}}{{@{{}}c@{{}}}}la part d’un ami :\\${G}$ quarts $=$ ${fp(G, AM)}$ de galette\end{{tabular}}", rf"${G} \div {AM} = {d(pg)}$"],
    N_[3]: [f"${fp(1, DEN)}$", "$A$", "$B$", "$C$"],
    N_[4]: [rf"${E} = {fp(E * DEN, DEN)}$", f"${fp(r, DEN)}$", rf"${fp(cn, DEN)} = {E} + {fp(r, DEN)}$ \quad donc \quad ${E} < {fp(cn, DEN)} < {E + 1}$"],
    N_[6]: [f"${fp(gj, jj)}$", f"${fp(q1n, q1d)}$", rf"${fp(gj, jj)} = {fp(rf'{gj} \div {kj}', rf'{jj} \div {kj}')} = {fp(q1n, q1d)}$"],
    N_[7]: [rf"$15 = 3 \times 5$ et $24 = 3 \times 8$", rf"$9 = 3 \times 3$ et $12 = 3 \times 4$", rf"irréductible : ${bm}$ n’est pas dans la table de ${am}$"],
    N_[8]: [rf"${fp(*R2['Mia'])} < {fp(*R2['Jade'])} < {fp(*R2['Zoé'])}$"] + [f"${fp(*R2[n])}$" for n in noms3],
    N_[9]: [f"${fp(*R2[n])} = {fp(en24[n], nl)}$" for n in classement if n != "Lina"] + [f"${fp(*R2['Lina'])}$"],
    N_[10]: ["départ", "arrivée", "$24$ km", rf"matin : les ${fp(mn_, md_)}$ du parcours", "après-midi : la moitié du parcours", rf"l’île : un tour $=$ ${fp(tn_, td_)}$ km"],
    N_[11]: [rf"matin : ${fp(mn_, md_)}$", rf"après-midi : ${fp(an_, ad_)} = {fp(an_ * k3, md_)}$", rf"${fp(mn_, md_)} + {fp(an_ * k3, md_)} = {fp(jour.numerator, md_)}$ du parcours"],
    N_[12]: [rf"fait dans la journée : ${fq(jour)}$", rf"reste : ${fq(reste)}$", rf"${fp(md_, md_)} - {fq(jour)} = {fq(reste)}$"],
    N_[13]: [rf"une part : ${KM} \div {md_} = {KM // md_}$ km \quad ; \quad ${km_m} + {km_a} + {km_r} = {KM}$"]
    + [rf"\begin{{tabular}}{{@{{}}c@{{}}}}{n}\\${x}$ km\end{{tabular}}" for n, x in (("matin", km_m), ("après-midi", km_a), ("reste", km_r))],
    N_[14]: [f"${fq(TOUR)}$", f"${fq(tot)}$", rf"il manque ${fq(LIM - tot)}$ km", rf"${LIM} = {fp(LIM * td_, td_)}$"],
    N_[15]: ["Spectacle de fin d’année", rf"durée totale : ${H4}$ h", rf"chorale : ${fq(P4['chorale'])}$ de la durée", rf"théâtre : ${fq(P4['théâtre'])}$ de la durée",
             rf"danse : ${fq(P4['danse'])}$ de la durée", "entracte : le reste du temps", rf"début : ${HD}$ h ${MD}$"],
    N_[16]: ["chorale", "théâtre", "danse", rf"${fp(1, 3)} = {fp(d12['chorale'], 12)}$", f"${fp(d12['théâtre'], 12)}$", rf"${fp(1, 6)} = {fp(d12['danse'], 12)}$",
             rf"${fp(d12['chorale'], 12)} + {fp(d12['théâtre'], 12)} + {fp(d12['danse'], 12)} = {fq(somme)}$"],
    N_[17]: [rf"entracte : ${fp(12, 12)} - {fq(somme)} = {fq(ent)}$", rf"${fp(1, 3)} = {fp(d12['chorale'], 12)}$", f"${fq(P4['théâtre'])}$"],
    N_[18]: [rf"\begin{{tabular}}{{@{{}}c@{{}}}}{n}\\${mins[n]}$ min\end{{tabular}}" for n in ("chorale", "théâtre", "danse", "entracte")]
    + [rf"une part : ${MIN} \div 12 = {MIN // 12}$ min \quad ; \quad ${mins['chorale']} + {mins['théâtre']} + {mins['danse']} + {mins['entracte']} = {MIN}$"],
    N_[19]: list(FIG.EX4_ORDRE),
}
for nom, attendus in LEGENDES.items():
    ecrits = textes(code[nom])
    for a_ in attendus:
        ok(a_ in ecrits, f"figure {nom} : texte attendu « {a_} »")
# relations écrites dans les schémas
fig_rel = 0
for nom in N_:
    for tx in textes(code[nom]):
        for brut in enonces(tx):
            avant = stats["egalites"] + stats["comparaisons"]
            relations(brut, f"figure {nom}")
            fig_rel += stats["egalites"] + stats["comparaisons"] - avant
ok(fig_rel >= 25, f"relations des schémas lues : {fig_rel}")

# schémas des énoncés : aucune réponse
ENONCES = {N_[0]: ("dfrac", "huiti", "sixi", "$C$"),
           N_[5]: ("dfrac", "rréductible", "\\div"),
           N_[10]: (fp(jour.numerator, md_), fp(reste.numerator, md_), f"${km_m}$", f"${km_a}$ km", f"${km_r}$ km", fp(tot.numerator, td_), "camp", "\\div"),
           N_[15]: (fq(somme), fq(ent), f"${mins['chorale']}$", f"${mins['théâtre']}$", "19", "$20$", "min")}
for nom, interdits in ENONCES.items():
    ecrits = " | ".join(textes(code[nom]))
    ok(not any(z in ecrits for z in interdits), f"énoncé : le schéma {nom} donne une réponse ({[z for z in interdits if z in ecrits]})")
alts = {f["nom"]: f["alt"] for f in INFO["figures"]}
for nom, interdits in ((N_[0], (ft(F(R3, R8)), ft(F(D5, D6)), ft(A_), ft(B_), "huitièmes", "sixièmes")),
                       (N_[5], ("2/3", ft(F(*simpl["Lina"])), ft(F(*simpl["Zoé"])), "irréductible")),
                       (N_[10], (ft(jour), ft(reste), f"{km_m} km", f"{km_r} km", ft(tot))),
                       (N_[15], (ft(somme), ft(ent), f"{mins['chorale']} min", "20 h"))):
    ok(not any(z in alts[nom] for z in interdits), f"énoncé : le texte de l’image {nom} donne une réponse ({[z for z in interdits if z in alts[nom]]})")
MAXI = FIG.EX1_MAX
mots = lambda n, d_: f"{MOTS_N[n]} {MOTS_D[d_]}"
ALTS = [
    f"Figure a : un rectangle partagé en {R8} parts égales, dont {R3} sont coloriées ; figure b : un disque partagé en {D6} parts égales, dont {D5} sont coloriées ; "
    f"une demi-droite graduée de 0 à {MAXI}, avec les points A et B",
    f"Le rectangle a, {R3} parts coloriées sur {R8}, soit {R3}/{R8} ({mots(R3, R8)}), et le disque b, {D5} parts coloriées sur {D6}, soit {D5}/{D6} ({mots(D5, D6)})",
    f"{MOTS_N[G].capitalize()} galettes coupées chacune en {AM} quarts : un ami reçoit un quart de chaque galette, soit {G} quarts, c’est-à-dire {G}/{AM} de galette ; "
    f"{G} ÷ {AM} = {t_(pg)}",
    f"Demi-droite graduée en {MOTS_D[DEN]} de 0 à {MAXI} : le point A d’abscisse {ft(A_)}, le point B d’abscisse {ft(B_)} et le point C d’abscisse {ft(c)}, "
    f"une graduation après le {E}",
    f"Sur la demi-droite graduée en {MOTS_D[DEN]}, {cn}/{DEN} = {E * DEN}/{DEN} + {r}/{DEN} = {E} + {r}/{DEN} : le point C est entre {E} et {E + 1}",
    "Tableau des résultats du tournoi de tennis de table : " + " ; ".join(f"{n}, {R2[n][0]}" + (" matchs gagnés" if n == "Jade" else "") + f" sur {R2[n][1]}" for n in R2),
    f"Deux bandes de même longueur : l’une partagée en {jj} parts dont {gj} coloriées, l’autre en {q1d} parts dont {q1n} coloriées ; "
    f"les parties coloriées ont la même longueur, donc {gj}/{jj} = {q1n}/{q1d}",
    f"Simplifications par 3 : {R2['Lina'][0]}/{R2['Lina'][1]} = {ft(F(*simpl['Lina']))} et {gz}/{jz} = {ft(F(*simpl['Zoé']))}, avec les flèches « ÷ 3 » "
    f"sur le numérateur et sur le dénominateur ; {am}/{bm} est irréductible",
    f"Trois bandes partagées en {n12} parts : Mia en a {R2['Mia'][0]} coloriées, Jade {R2['Jade'][0]} et Zoé {R2['Zoé'][0]} ; "
    + " < ".join(f"{R2[n][0]}/{R2[n][1]}" for n in ordre3),
    f"Quatre bandes partagées en {nl} parts, rangées : " + ", ".join(f"{n} {en24[n]}/{nl}" for n in classement[:-1]) + f" et {classement[-1]} {en24[classement[-1]]}/{nl}",
    f"Le parcours en canoë sur la rivière, du départ à l’arrivée : {KM} km ; le matin, les {mn_}/{md_} du parcours, l’après-midi, la moitié ; "
    f"une île dont un tour mesure {ft(TOUR)} km",
    f"Une bande partagée en {md_} parts : {mn_} {MOTS_D[md_]} pour le matin et {an_ * k3} {MOTS_D[md_]} pour l’après-midi, car {an_}/{ad_} = {an_ * k3}/{md_} ; "
    f"en tout {ft(jour)} du parcours",
    f"La bande du parcours en {md_} parts : {jour.numerator} parts faites, {reste.numerator} part restante, car {md_}/{md_} − {ft(jour)} = {ft(reste)}",
    f"Le parcours de {KM} km gradué tous les {KM // md_} km : {km_m} km le matin, {km_a} km l’après-midi et {km_r} km restants ; {km_m} + {km_a} + {km_r} = {KM}",
    f"Demi-droite graduée en {MOTS_D[td_]} de 0 à {LIM} : {MOTS_N[TOURS]} bonds de {ft(TOUR)} km mènent à {ft(tot)} km, un huitième avant {LIM} = {LIM * td_}/{td_}",
    f"Affiche du spectacle de fin d’année : durée {H4} h ; chorale {ft(P4['chorale'])} de la durée, théâtre {ft(P4['théâtre'])}, danse {ft(P4['danse'])}, "
    f"entracte le reste ; début à {HD} h {MD}",
    f"Une bande partagée en 12 parts : {d12['chorale']} douzièmes pour la chorale, {d12['théâtre']} pour le théâtre et {d12['danse']} pour la danse, "
    f"soit {ft(somme)} de la durée",
    f"La bande des 12 douzièmes avec l’entracte, {ft(ent)}, et la comparaison du théâtre, {ft(P4['théâtre'])}, et de la chorale, {ft(P4['chorale'])} = {d12['chorale']}/12",
    f"Les {MIN} minutes du spectacle partagées en 12 parts de {MIN // 12} minutes : chorale {mins['chorale']} min, théâtre {mins['théâtre']} min, "
    f"danse {mins['danse']} min et entracte {mins['entracte']} min",
    f"Frise des horaires du spectacle : chorale de {HD} h {MD} à {fc[0]} h {fc[1]:02d}, théâtre jusqu’à {ft_[0]} h {ft_[1]:02d}, "
    f"entracte jusqu’à {fe[0]} h {fe[1]:02d}, danse jusqu’à {fd[0]} h {fd[1]:02d}",
    "Aperçu : exercices corrigés sur les fractions de 6e, avec un disque partagé en quarts dont trois sont coloriés",
]
ok(len(ALTS) == len(figs_ := INFO["figures"]), "textes des images : nombre")
for f_, attendu in zip(figs_, ALTS):
    ok(f_["alt"] == attendu, f"texte de l’image {f_['nom']} :\n      écrit   « {f_['alt']} »\n      attendu « {attendu} »")
carte_ = re.findall(r"\\fill\[otOrange!80\] ", code[N_[-1]])
ok(len(carte_) == 3 and len(re.findall(r"\\draw\[otInk!55, line width=0\.5pt\]", code[N_[-1]])) == 4, "carte : disque en 4 quarts dont 3 coloriés")
for f_ in INFO["figures"]:
    relations_texte(f_["alt"], f"alt {f_['nom']}", "images")
ok(texte_stats["images"] >= 13, f"calculs des textes des images lus : {texte_stats}")

EXAMEN = "Synthèse"
# ---------------------------------------------------------------- 4. Forme de la page
from PIL import Image  # noqa: E402

ok(len(INFO["titreSeo"]) <= 65, f"titreSeo trop long ({len(INFO['titreSeo'])})")
ok(140 <= len(INFO["description"]) <= 160, f"description : {len(INFO['description'])} caractères")
ok(all(re.search(r"\b4 exercices\b", INFO[c_]) for c_ in ("description", "chapo", "resume")), "nombre d'exercices annoncé")
ok(INFO["section"] == "6e" and INFO["niveaux"] == ["Collège"] and INFO["ordre"] == 2, "classe, niveau et ordre")
ok(INFO["chapitresLies"] == ["6e/comparer-et-calculer-des-fractions", "6e/les-fractions-comme-nombres"], "chapitres remplacés (redirection des anciennes pages)")
ok(len(re.findall(r"^## Exercice \d+ :", CORPS, re.M)) == 4, "4 exercices")
niveaux = re.findall(r"^\| (\d) \| [^|]+ \| ([^|]+) \|$", CORPS, re.M)
ok([k for k, _ in niveaux] == list("1234"), "tableau des exercices")
for k, niv in niveaux:
    ok(re.search(rf"^## Exercice {k} :.*\n\n\*[^*\n]*· {re.escape(niv.strip())} ·", CORPS, re.M) is not None, f"Ex{k} : niveau du tableau ≠ niveau de l'exercice")
ok([niv.strip() for _, niv in niveaux].count(EXAMEN) == 1 and niveaux[-1][1].strip() == EXAMEN, f"le dernier exercice, et lui seul, est « {EXAMEN} »")
ok(re.search(r"^## Exercice 4 : (?!Synthèse|Type)[^\n]+\{Collège\}$", CORPS, re.M) is not None, "titre de l’exercice de synthèse sans préfixe")
ok("brevet" not in TEXTE.lower(), "« brevet » interdit en 6e")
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
for chemin in INFO["liees"]:
    fichier = FRONT / "contenu" / chemin / "formulaire.md"
    ok(fichier.exists(), f"page liée introuvable : {chemin}")
    if fichier.exists():
        retour = json.loads(fichier.read_text(encoding="utf-8").split("---")[1])
        ok("exercices-corriges/fractions-6e" in retour.get("liees", []), f"lien retour absent : {chemin}")
ok("/ressources-gratuites/exercices-corriges/fractions-6e/" in (FRONT / "contenu" / "methodes" / "calculer-avec-des-fractions" / "formulaire.md").read_text(encoding="utf-8"),
   "lien dans le texte de la méthode « calculer avec des fractions »")
for lien in re.findall(r"\]\((/ressources-gratuites/[^)]*)\)", CORPS):
    ok(lien.endswith("/"), f"lien sans « / » final : {lien}")
    ok((FRONT / "contenu" / lien.removeprefix("/ressources-gratuites/").strip("/") / "formulaire.md").exists(), f"lien mort : {lien}")
sans_code = re.sub(r"`[^`]*`", "", re.sub(r"\$[^$]+\$", "", re.sub(r"\$\$.+?\$\$", "", CORPS, flags=re.S)))
ok("'" not in sans_code, "apostrophes typographiques")
ok("'" not in json.dumps(INFO, ensure_ascii=False), "apostrophes typographiques (en-tête)")
ok("sweelco" not in TEXTE.lower(), "nom interdit")
ok(not re.search(r"\b(\d+) (?:chapitres|exercices corrigés en ligne)", TEXTE), "aucun chiffre du site écrit en dur")
for fichier in (SOURCE, ICI / "figures" / "figures.py", ICI / "verifier.py"):
    octets = fichier.read_bytes()
    ok(not any(c_ in octets for c_ in (b"\t", b"\x0c", b"\x08", b"\x07", b"\x0b", b"\r")), f"{fichier.name} : caractère de contrôle ou fin de ligne CRLF")
formules = re.findall(r"\$\$(.+?)\$\$", CORPS, re.S) + re.findall(r"\$([^$]+)\$", re.sub(r"\$\$.+?\$\$", " ", CORPS, flags=re.S))
ok(len(formules) > 300, f"formules lues : {len(formules)}")
for f_ in formules:
    ok(not re.search(r"(?<![\\A-Za-z])(imes|frac|dfrac|neq|times|div|approx|text|qquad|leqslant|geqslant)\b", f_), f"commande LaTeX sans antislash : {f_[:40]}")
    ok(f_.count("{") == f_.count("}"), f"accolades déséquilibrées : {f_[:40]}")
ok("%" not in re.sub(r"\\%", "", " ".join(formules)), "un « % » dans une formule doit s’écrire \\%")
ok(not re.search(r"\\text\{[^}]*[éèêàùçôî]", CORPS), "pas de \\text{…} avec accents")
ok(not re.search(r"^#{2,4} [^\n]*\$", CORPS, re.M), "pas de formule dans un titre")

# exemples de la FAQ : justes, et absents des exercices
faq = " ".join(r_ for _, r_ in INFO["faq"])
ok(5 <= len(INFO["faq"]) <= 6 and "$" not in faq and "\\" not in faq, "FAQ : 5 à 6 questions, sans LaTeX")
relations_texte(faq, "FAQ", "FAQ")
ok(texte_stats["FAQ"] >= 12, f"calculs de la FAQ lus : {texte_stats}")
REP = [r_ for _, r_ in INFO["faq"]]
GABARITS = [
    r"On divise le numérateur et le dénominateur par un même nombre, que l’on cherche dans les tables de multiplication\. Par exemple, (\d+) et (\d+) sont tous les deux "
    r"dans la table de (\d+) : \1 ÷ \3 = (\d+) et \2 ÷ \3 = (\d+), donc \1/\2 = \4/\5\. Quand aucun nombre autre que 1 ne divise les deux termes, la fraction est irréductible\.",
    r"On les écrit avec le même dénominateur, puis on compare les numérateurs\. Pour comparer (\d+)/(\d+) et (\d+)/(\d+), on écrit \1/\2 = (\d+)/\4 ; "
    r"comme \5 est plus petit que \3, \1/\2 est plus petit que \3/\4\. En 6e, on choisit les exemples pour que l’un des dénominateurs soit un multiple de l’autre\.",
    r"Si elles ont le même dénominateur, on additionne les numérateurs et on garde le dénominateur : (\d+)/(\d+) \+ (\d+)/\2 = (\d+)/\2\. Sinon, on les écrit "
    r"d’abord avec le même dénominateur : (\d+)/(\d+) \+ (\d+)/(\d+) = \5/\6 \+ (\d+)/\6 = (\d+)/\6\. On n’additionne jamais les dénominateurs\.",
    r"Oui : la fraction a/b est le quotient de a par b, c’est-à-dire le nombre qui, multiplié par b, donne a\. Par exemple, (\d+)/(\d+) = \1 ÷ \2 = (\d+,\d+), "
    r"et \2 × \3 = \1\. Une fraction peut donc être plus grande que 1, comme \1/\2\.",
    r"On divise la quantité par le dénominateur, puis on multiplie le résultat par le numérateur\. Les (\d+)/(\d+) d’une classe de (\d+) élèves font "
    r"\3 ÷ \2 × \1 = (\d+) élèves\. On peut aussi multiplier d’abord : \3 × \1 ÷ \2 = \4\.",
    r"On partage l’unité, de 0 à 1, en autant de parts égales que le dénominateur, puis on compte autant de parts que le numérateur à partir de l’origine\. "
    r"Pour placer (\d+)/(\d+), on partage l’unité en \2 et on compte \1 quarts : le point est un quart après le 1, car \1/\2 = 1 \+ 1/\2\.",
]
ok(len(REP) == len(GABARITS), "FAQ : 6 réponses")
lu = [re.fullmatch(g_, r_) for g_, r_ in zip(GABARITS, REP)]
for k_, m_ in enumerate(lu):
    ok(m_ is not None, f"FAQ : réponse {k_ + 1} hors gabarit (nombre ou texte changé) : {REP[k_][:90]}…")
if all(lu):
    a1, b1, k1, a2, b2 = (int(x) for x in lu[0].groups())
    ok(a1 % k1 == 0 and b1 % k1 == 0 and (a1 // k1, b1 // k1) == (a2, b2) and gcd(a2, b2) == 1, "FAQ 1 : simplification")
    n1, d1, n2, d2, n3 = (int(x) for x in lu[1].groups())
    ok(d2 % d1 == 0 and F(n1, d1) == F(n3, d2) and n3 < n2, "FAQ 2 : comparaison")
    x = [int(y) for y in lu[2].groups()]
    ok(F(x[0], x[1]) + F(x[2], x[1]) == F(x[3], x[1]) and x[0] + x[2] == x[3] and F(x[4], x[5]) + F(x[6], x[7]) == F(x[9], x[5])
       and F(x[6], x[7]) == F(x[8], x[5]) and x[5] % x[7] == 0, "FAQ 3 : additions")
    n4, d4, v4 = lu[3].groups()
    ok(F(int(n4), int(d4)) == F(v4.replace(",", ".")) and int(n4) > int(d4), "FAQ 4 : quotient")
    n5, d5, q5, r5 = (int(x) for x in lu[4].groups())
    ok(q5 % d5 == 0 and q5 // d5 * n5 == r5, "FAQ 5 : fraction d’une quantité")
    n6, d6 = (int(x) for x in lu[5].groups())
    ok(d6 == 4 and n6 == d6 + 1, "FAQ 6 : un quart après le 1")
for deja in (r"\dfrac{16}{20}", r"\dfrac{2}{5}", r"\dfrac{7}{10}", r"\dfrac{4}{11}", r"\dfrac{2}{9}", r"\dfrac{13}{4}", "3{,}25", r"\dfrac{5}{4}", r"35 \div 5", r"\dfrac{9}{11}"):
    ok(deja not in CORPS, f"exemple de la FAQ repris dans les exercices : {deja}")
# contextes et exemples : pas déjà dans les pages liées, ni dans les chapitres de 6e de la plateforme
CHANTIER = FRONT / "cours" / "format_v1" / "chantier" / "6e"
autres = [(chemin, (FRONT / "contenu" / chemin / "formulaire.md").read_text(encoding="utf-8")) for chemin in INFO["liees"]]
for dossier, fichiers in (("132_les-fractions-comme-nombres", ("exercices.txt", "cours_135.txt", "fiche_203.txt")),
                          ("284_comparer-et-calculer-des-fractions", ("exercices.txt", "cours_280.txt", "fiche_204.txt"))):
    for n_ in fichiers:
        p_ = CHANTIER / dossier / n_
        ok(p_.exists(), f"chapitre de la plateforme introuvable : {dossier}/{n_}")
        if p_.exists():
            autres.append((f"chapitre 6e {dossier}/{n_}", p_.read_text(encoding="utf-8")))
for chemin, autre in autres:
    for propre in ("galette", "tennis de table", "canoë", "l’île", "spectacle", "chorale", "entracte", "théâtre", "Jade", "Lina", "Mia ", "Zoé",
                   r"\dfrac{15}{24}", r"\dfrac{11}{5}", r"\dfrac{15}{8}", r"\dfrac{11}{12}"):
        ok(propre not in autre, f"contexte ou exemple déjà présent dans {chemin} : {propre}")

# phrases sans calcul propre, mais dont les nombres viennent des données
for phrase, quoi in (
        (rf"Sur le schéma, la figure a est un rectangle et la figure b un disque, tous deux partagés en parts égales. En dessous, une demi-droite graduée d’origine $0$.", "Ex1 énoncé"),
        (rf"4. Écrire ${fp(cn, cd)}$ comme la somme d’un entier et d’une fraction inférieure à $1$, puis encadrer ${fp(cn, cd)}$ entre deux entiers consécutifs.", "Ex1 Q4 énoncé"),
        (rf"On peut couper chaque galette en ${AM}$ quarts et donner à chaque ami un quart de chaque galette.", "Ex1 Q2 : méthode"),
        (rf"On compte en combien d’intervalles égaux l’unité, de $0$ à $1$, est partagée", "Ex1 Q3 : méthode"),
        (rf"Ce qui reste donne une fraction inférieure à $1$.", "Ex1 Q4 : méthode"),
        (rf"Une fraction est **irréductible** quand aucun nombre autre que $1$ ne divise ses deux termes.", "Ex2 Q2 : méthode"),
        (rf"on écrit les trois autres fractions avec le dénominateur ${nl}$, en multipliant leurs deux termes par ${nl // n12}$, puis on range les numérateurs.", "Ex2 Q4 : méthode"),
        (rf"Il ne reste ni ${reste.numerator}$ parcours ni ${reste.numerator}$ km, mais ${reste.numerator}$ huitième du parcours : ${fq(reste)}$.", "Ex3 Q2 : erreur"),
        (rf"Pour comparer à ${LIM}$, on écrit ${LIM}$ en huitièmes.", "Ex3 Q4 : méthode"),
        (rf"multiplier les deux termes par ${TOURS}$ ne change pas la fraction.", "Ex3 Q4 : erreur"),
        (rf"3. Calculer la durée de chaque partie en minutes, puis vérifier que le total fait bien ${H4}$ h.", "Ex4 Q3 énoncé"),
        (rf"${12}$ est un multiple de ${P4['chorale'].denominator}$ et de ${P4['danse'].denominator}$ : on écrit les trois fractions en douzièmes", "Ex4 Q1 : méthode"),
        (rf"Croire que le théâtre dure ${d12['théâtre']}$ fois plus longtemps que la chorale, parce que ${d12['théâtre']} = {d12['théâtre']} \times 1$.", "Ex4 Q2 : erreur"),
        (rf"Pour prendre les $\dfrac{{a}}{{b}}$ de ${MIN}$ min, on divise ${MIN}$ par $b$", "Ex4 Q3 : méthode"),
        (rf"quand les minutes atteignent $60$, on passe à l’heure suivante.", "Ex4 Q4 : méthode"),
        ("::: etape Le parcours entier en huitièmes\n" + rf"$1 = {fp(md_, md_)}$.", "Ex3 Q2 : le parcours entier"),
        (rf"Le spectacle entier, c’est $1 = {fp(12, 12)}$ : on lui retire les trois parties.", "Ex4 Q2 : méthode")):
    ecrit(phrase, quoi)
ok(P4["théâtre"].numerator == d12["théâtre"] and P4["chorale"].numerator == 1, "Ex4 Q2 : « 5 = 5 × 1 » compare 5 douzièmes à 1 tiers")
non_couvertes = []
for m_ in re.finditer(r"\$[^$\n]+\$", CORPS):
    if re.search(r"\d", m_.group(0)) and not any(a_ <= m_.start() and m_.end() <= b_ for a_, b_ in COUVERT):
        non_couvertes.append(CORPS[max(0, m_.start() - 40):m_.end() + 10].replace("\n", " ⏎ "))
ok(not non_couvertes, f"{len(non_couvertes)} formule(s) chiffrée(s) contrôlée(s) par aucune phrase : " + " | ".join(non_couvertes[:12]))

print(f"{controles} contrôles ({stats['egalites']} égalités, {stats['comparaisons']} comparaisons, dont {fig_rel} dans les schémas ; "
      f"{texte_stats['FAQ'] + texte_stats['images']} calculs en texte), {len(erreurs)} erreur(s)")
for e_ in erreurs[:40]:
    print("  ✗", e_)
sys.exit(1 if erreurs else 0)
