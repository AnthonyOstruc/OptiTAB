# -*- coding: utf-8 -*-
"""Vérification de la page « Exercices corrigés sur les nombres décimaux : 6e ».

    python -X utf8 -B contenu/exercices-corriges/nombres-decimaux-6e/verifier.py

1. Chaque relation entre nombres écrite dans la page ou dans un schéma (« = »,
   « < », « > », « ≠ ») est recalculée en nombres exacts ; les calculs écrits en
   texte simple (FAQ, textes des images) aussi.
2. Les données sont lues dans les énoncés de la page (et, pour l'abscisse du
   point M, que seul le schéma montre, mesurée sur le dessin) ; chaque réponse
   est recalculée à partir d'elles seules (arrondi à la valeur la plus proche,
   division posée simulée chiffre par chiffre, nombre écrit en lettres…) ;
   chaque phrase de méthode, d'étape, de résultat et d'erreur fréquente est
   refaite avec ces valeurs, puis cherchée dans la page.
3. Les schémas sont mesurés dans le TikZ : chaque chiffre des tableaux de
   numération est relu dans sa colonne ; les opérations posées sont relues
   chiffre par chiffre (virgule sous virgule pour l'addition et la
   soustraction, chiffres alignés à droite pour la multiplication, chaque ligne
   de la division) ; points des demi-droites à leur abscisse, graduations
   régulières ; plan de la course et bandes à l'échelle ; les schémas des
   énoncés et leurs textes ne donnent pas les réponses.
4. Référencement et forme de la page (4 exercices, consigne du 08/12/2026 ; en
   6e, le dernier exercice est une « Synthèse » et le mot « brevet » est
   interdit).

ND6_TEXTE et ND6_FIGURES (variables d'environnement) : autre formulaire.md, ou
autre dossier de figures, à vérifier, pour les tests de mutation.
"""
import json
import os
import re
import sys
from fractions import Fraction as F
from math import floor, hypot
from pathlib import Path

ICI = Path(__file__).resolve().parent
FRONT = ICI.parents[2]
SOURCE = Path(os.environ.get("ND6_TEXTE", ICI / "formulaire.md"))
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


# ---------------------------------------------------------------- Écriture des nombres
def dec(q, mini=0):
    """Écriture décimale exacte, texte simple, sans séparateur : 12,405 ; au moins `mini` décimales."""
    q = F(q)
    signe = "-" if q < 0 else ""
    q = abs(q)
    e, r = divmod(q.numerator, q.denominator)
    s = ""
    while r or len(s) < mini:
        r *= 10
        c, r = divmod(r, q.denominator)
        s += str(c)
        if len(s) > 9:
            raise ValueError(f"écriture décimale illimitée : {q}")
    return signe + str(e) + ("," + s if s else "")


def d(q, mini=0):
    """Écriture LaTeX : 12{,}405 ; 1\\,820 (espace fine dès 4 chiffres)."""
    ent, _, s = dec(q, mini).partition(",")
    if len(ent.lstrip("-")) >= 4:
        ent = re.sub(r"(?<=\d)(?=(?:\d{3})+$)", r"\\,", ent)
    return ent + ("{,}" + s if s else "")


def tg(q, mini=0):
    """Écriture des légendes des schémas (police du site) : 12,405 ; 1\\,000."""
    return d(q, mini).replace("{,}", ",")


def fp(a, b):
    return rf"\dfrac{{{a}}}{{{b}}}"


def ch(q, r):
    """Chiffre de rang r de q (0 = unités, -1 = dixièmes…)."""
    return floor(F(q) * F(10) ** (-r)) % 10


def ndec(q):
    """Nombre de chiffres après la virgule de l'écriture décimale de q."""
    return len(dec(q).partition(",")[2])


def arrondi(q, n=1):
    """Arrondi à 10^-n, valeur la plus proche (calcul direct, sans la règle des chiffres)."""
    return F(floor(F(q) * 10 ** n + F(1, 2)), 10 ** n)


def lettres(n):
    """Nombre entier (< 1 000) en lettres, orthographe recommandée de 1990 (traits d'union partout)."""
    u = ["zéro", "un", "deux", "trois", "quatre", "cinq", "six", "sept", "huit", "neuf", "dix", "onze", "douze", "treize", "quatorze", "quinze", "seize"]
    dz = {2: "vingt", 3: "trente", 4: "quarante", 5: "cinquante", 6: "soixante"}
    if n < 17:
        return u[n]
    if n < 20:
        return "dix-" + u[n - 10]
    if n < 70:
        return dz[n // 10] + ("-et-un" if n % 10 == 1 else ("-" + u[n % 10] if n % 10 else ""))
    if n < 80:
        return "soixante-" + ("et-onze" if n == 71 else lettres(n - 60))
    if n < 100:
        return "quatre-vingt" + ("s" if n == 80 else "-" + lettres(n - 80))
    c, r = divmod(n, 100)
    tete = "cent" if c == 1 else u[c] + "-cent" + ("s" if r == 0 else "")
    return tete + ("-" + lettres(r) if r else "")


sys.path.insert(0, os.environ.get("ND6_FIGURES", str(ICI / "figures")))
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
    s = re.sub(r"(\d)\\,(\d{3})(?!\d)", r"\1\2", s)
    s = s.replace("{,}", ".").replace("\\times", "*").replace("\\div", "/").replace("\\ ", " ").replace("\\,", " ").replace("\\quad", " ")
    s = dfrac(s)
    if s is None or re.search(r"[A-Za-z\\_'\[\];:€]", s):
        return None
    s = s.replace("{", "(").replace("}", ")")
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


DEC = r"(\d+(?:\{,\}\d+)?)"
ENT = r"(\d{1,3}(?:\\,\d{3})*)"
FRD = rf"\\dfrac\{{{ENT}\}}\{{{ENT}\}}"


def entier(x):
    ok(F(x).denominator == 1, f"entier attendu : {x}")
    return int(x)


# ---------------------------------------------------------------- Données lues dans les énoncés
N, = lire(rf"On considère le nombre \$N = {DEC}\$\. Le schéma montre un tableau de numération, encore vide\.", 1, "Ex1")
q4 = lire(rf"4\. Écrire chaque nombre avec une virgule : a\) \${FRD}\$ ; b\) \${FRD}\$ ; c\) \${FRD}\$ ; d\) \${ENT} \+ {FRD}\$\.", 9, "Ex1 Q4")
an, ad, bn, bd, cn, cd, dk, dn, dd = map(entier, q4)
Q4 = {"a": F(an, ad), "b": F(bn, bd), "c": F(cn, cd), "d": dk + F(dn, dd)}
m2 = lire(rf"cinq participants ont pesé leur citrouille : Anis \${DEC}\$ kg, Basile \${DEC}\$ kg, Coline \${DEC}\$ kg, Dario \${DEC}\$ kg et Elsa \${DEC}\$ kg\. "
          rf"Le schéma montre aussi une demi-droite graduée de \${DEC}\$ à \${DEC}\$\.", 7, "Ex2")
NOMS2 = ("Anis", "Basile", "Coline", "Dario", "Elsa")
M2 = dict(zip(NOMS2, m2[:5]))
AXE2 = (m2[5], m2[6])
qa, qb = map(entier, lire(rf"« Ma citrouille est moins lourde que celle de Basile, car \${ENT}\$ est plus grand que \${ENT}\$\. »", 2, "Ex2 Q1"))
INTER, = lire(rf"Le nombre \${DEC}\$ est compris entre la masse d’Anis et celle d’Elsa\.", 1, "Ex2 Q3 : nombre intercalé")
B1, B2, PRIX, MECHE = lire(rf"Elle a acheté deux blocs de cire, l’un de \${DEC}\$ kg et l’autre de \${DEC}\$ kg\. La cire coûte \${DEC}\$ € le kilogramme, et une mèche coûte \${DEC}\$ €\.", 4, "Ex3")
n10, n100, NPAIL, MPAIL = map(entier, lire(rf"2\. Calculer le prix de \${ENT}\$ mèches, puis de \${ENT}\$ mèches\. Un sachet de \${ENT}\$ paillettes dorées pèse \${ENT}\$ g : quelle est la masse d’une paillette \?", 4, "Ex3 Q2"))
NB, = map(entier, lire(rf"4\. Avec toute la cire, la classe coule \${ENT}\$ bougies identiques\.", 1, "Ex3 Q4"))
ETAPES = lire(rf"Les distances, mesurées le long du parcours, sont : \${DEC}\$ km du départ à la balise rouge, \${DEC}\$ km de la rouge à la verte, \${DEC}\$ km de la verte à la bleue "
              rf"et \${DEC}\$ km de la bleue à l’arrivée\.", 4, "Ex4")
AFF, = lire(rf"L’affiche annonce « environ \${DEC}\$ km » : est-ce l’arrondi au dixième de cette longueur \?", 1, "Ex4 Q1")
PART, INS, BOU = lire(rf"3\. Les \${ENT}\$ participants paient chacun \${DEC}\$ € d’inscription, et les organisateurs achètent une bouteille d’eau à \${DEC}\$ € pour chacun d’eux\.", 3, "Ex4 Q3")
PART = entier(PART)

# les données des schémas sont celles de la page
ok(FIG.EX1_N == N and [v for _, v in FIG.EX1_Q4] == list(Q4.values()), "schémas : nombre N et fractions de la question 4")
ok(FIG.EX2 == M2 and tuple(FIG.EX2_AXE) == AXE2 and FIG.EX2_INTER == INTER, "schémas : masses des citrouilles, demi-droite, nombre intercalé")
ok(FIG.EX2_POINTS == (("A", "Anis"), ("B", "Basile"), ("C", "Coline"), ("D", "Dario")), "schémas : points A, B, C, D")
ok(FIG.EX3_BLOCS == (B1, B2) and FIG.EX3_PRIX_KG == PRIX and FIG.EX3_MECHE == MECHE and FIG.EX3_PAILLETTES == (NPAIL, MPAIL) and FIG.EX3_BOUGIES == NB, "schémas : atelier de bougies")
ok([e for *_, e in FIG.EX4_ETAPES] == ETAPES and [(a, b) for a, b, _ in FIG.EX4_ETAPES] == [("départ", "rouge"), ("rouge", "verte"), ("verte", "bleue"), ("bleue", "arrivée")],
   "schémas : étapes de la course")
ok(FIG.EX4_PARTICIPANTS == PART and FIG.EX4_INSCRIPTION == INS and FIG.EX4_BOUTEILLE == BOU, "schémas : inscriptions et bouteilles")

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
                if os.environ.get("ND6_DEBUG"):
                    print("illisible :", ou, brut)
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
ok(stats["egalites"] >= 85 and stats["comparaisons"] >= 40 and stats["illisibles"] <= 1, f"relations lues : {stats}")  # la seule illisible : « N = 63,508 »

# calculs en texte simple (FAQ, textes des images) : « 12,4 > 12,36 », « 5,64 ÷ 2 = 2,82 », « 63508/1000 »
NT = r"\d+(?:,\d+)?"
EXPR = rf"{NT}(?:(?: [×÷+−] |/){NT})*"
texte_stats = {"FAQ": 0, "images": 0, "schémas": 0}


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
for phrase, quoi in (
        (r"Après la virgule viennent les dixièmes, les centièmes et les millièmes : $\dfrac{1}{10} = 0{,}1$, $\dfrac{1}{100} = 0{,}01$ et $\dfrac{1}{1\,000} = 0{,}001$.", "rappel : fractions décimales"),
        (r"On peut ajouter ou retirer des zéros à la fin de la partie décimale sans changer le nombre : $4{,}2 = 4{,}20$.", "rappel : zéros inutiles"),
        (r"Pour **arrondir** au dixième, on regarde le chiffre des centièmes : de $0$ à $4$, on garde le chiffre des dixièmes ; de $5$ à $9$, on lui ajoute $1$.", "rappel : arrondi")):
    ecrit(phrase, quoi)

# Exercice 1
C1 = {r: ch(N, r) for r in (1, 0, -1, -2, -3)}
ok(N == sum(F(c) * F(10) ** r for r, c in C1.items()) and 10 <= N < 100 and ndec(N) == 3, "Ex1 : N a deux chiffres avant la virgule et trois après")
ok(C1[-2] == 0 and C1[-1] != 0 and C1[-3] != 0, "Ex1 : centièmes nuls (« 0 centième », « oublier le 0 »), dixièmes et millièmes non nuls")
ENT1 = floor(N)
DP = N - ENT1
DP_ENT = int(dec(N).partition(",")[2])
DIX, MIL = F(C1[-1], 10), F(C1[-3], 1000)
v_dz = 10 * C1[1]
decomp = rf"{d(N)} = {v_dz} + {C1[0]} + {fp(C1[-1], 10)} + {fp(C1[-3], d(1000))}"
fraction_n = fp(d(N * 1000), d(1000))
en_lettres = f"{lettres(ENT1)} unités et {lettres(DP_ENT)} millièmes"
faux3 = v_dz + C1[0] + DIX + F(C1[-3], 100)
for phrase, quoi in (
        (rf"À gauche de la virgule : ${C1[1]}$ dizaines et ${C1[0]}$ unités. À droite : ${C1[-1]}$ dixièmes, ${C1[-2]}$ centième et ${C1[-3]}$ millièmes.", "Ex1 Q1 : placer"),
        (rf"La partie entière est ${ENT1}$ et la partie décimale est ${d(DP)}$ : ${d(N)} = {ENT1} + {d(DP)}$.", "Ex1 Q1 : parties"),
        (rf"Partie entière : ${ENT1}$. Partie décimale : ${d(DP)}$.", "Ex1 Q1"),
        (rf"Donner ${DP_ENT}$ comme partie décimale. Or ${ENT1} + {DP_ENT} = {ENT1 + DP_ENT}$ : la partie décimale est ${d(DP)}$, un nombre plus petit que $1$.", "Ex1 Q1 : erreur"),
        (rf"Le chiffre des dixièmes est ${C1[-1]}$ et le chiffre des millièmes est ${C1[-3]}$.", "Ex1 Q2 : chiffres"),
        (rf"Le ${C1[-1]}$ vaut ${C1[-1]}$ dixièmes : ${fp(C1[-1], 10)} = {d(DIX)}$. Le ${C1[-3]}$ vaut ${C1[-3]}$ millièmes : ${fp(C1[-3], d(1000))} = {d(MIL)}$.", "Ex1 Q2 : valeurs"),
        (rf"Chiffre des dixièmes : ${C1[-1]}$, qui vaut ${fp(C1[-1], 10)} = {d(DIX)}$. Chiffre des millièmes : ${C1[-3]}$, qui vaut ${fp(C1[-3], d(1000))} = {d(MIL)}$.", "Ex1 Q2"),
        (rf"Confondre les dixièmes et les dizaines. Le chiffre des dizaines est ${C1[1]}$ et vaut ${v_dz}$ ; le chiffre des dixièmes est ${C1[-1]}$ et vaut ${d(DIX)}$, et ${v_dz} \neq {d(DIX)}$.", "Ex1 Q2 : erreur"),
        (rf"On additionne les valeurs des chiffres non nuls : le ${C1[-2]}$ des centièmes ne compte pour rien, mais il garde sa place.", "Ex1 Q3 : méthode"),
        ("::: etape Décomposer\n" + rf"${decomp}$.", "Ex1 Q3 : décomposer"),
        (rf"${d(N)}$, c’est ${d(N * 1000)}$ millièmes : ${d(N)} = {fraction_n}$.", "Ex1 Q3 : fraction"),
        (f"On lit la partie entière, puis la partie décimale avec le nom de son dernier rang : {en_lettres}.", "Ex1 Q3 : en lettres"),
        (rf"${decomp}$ et ${d(N)} = {fraction_n}$, soit {en_lettres}.", "Ex1 Q3"),
        (rf"Écrire ${fp(C1[-3], 100)}$ pour le chiffre ${C1[-3]}$, en oubliant le ${C1[-2]}$ des centièmes : ${v_dz} + {C1[0]} + {fp(C1[-1], 10)} + {fp(C1[-3], 100)} = {d(faux3)}$, "
         rf"et ${d(faux3)} \neq {d(N)}$.", "Ex1 Q3 : erreur"),
        (r"Diviser par $10$, $100$ ou $1\,000$ fait reculer chaque chiffre de $1$, $2$ ou $3$ rangs vers la droite : le dernier chiffre du numérateur arrive au rang des dixièmes, "
         r"des centièmes ou des millièmes.", "Ex1 Q4 : méthode"),
        (r"3. Décomposer $N$ à l’aide des fractions $\dfrac{1}{10}$, $\dfrac{1}{100}$ et $\dfrac{1}{1\,000}$, puis écrire $N$ sous la forme d’une seule fraction décimale, et en lettres.", "Ex1 Q3 énoncé")):
    ecrit(phrase, quoi)
ok(ad == 10 and bd == 100 and cd == 1000 and dd == 100 and bn < 10 and dn < 10 and cn % 10 != 0 and an % 10 != 0, "Ex1 Q4 : dixièmes, centièmes à un chiffre, millièmes")
ok(ch(Q4["c"], -1) != 0 and ch(Q4["c"], -2) == 0, "Ex1 Q4 c : « 2, 0, 5 » (0 centième)")
for phrase, quoi in (
        (rf"${fp(an, ad)} = {d(Q4['a'])}$ : ${an}$ dixièmes, c’est ${floor(Q4['a'])}$ unités et ${ch(Q4['a'], -1)}$ dixièmes. ${fp(bn, bd)} = {d(Q4['b'])}$ : le ${bn}$ est au rang des centièmes, "
         rf"avec $0$ dixième.", "Ex1 Q4 : a et b"),
        (rf"${fp(d(cn), d(cd))} = {d(Q4['c'])}$ : le ${cn % 10}$ est au rang des millièmes. ${dk} + {fp(dn, dd)} = {d(Q4['d'])}$ : ${dn}$ centièmes et $0$ dixième.", "Ex1 Q4 : c et d"),
        (rf"a) ${d(Q4['a'])}$ ; b) ${d(Q4['b'])}$ ; c) ${d(Q4['c'])}$ ; d) ${d(Q4['d'])}$.", "Ex1 Q4"),
        (rf"Écrire « ${d(F(bn, 10))}$ » pour ${fp(bn, bd)}$. Or ${d(F(bn, 10))} = {fp(bn * 10, 100)}$, dix fois plus : le ${bn}$ doit être au rang des centièmes, d’où ${d(Q4['b'])}$.", "Ex1 Q4 : erreur")):
    ecrit(phrase, quoi)

# Exercice 2
A_, B_, C_, D_, E_ = (M2[n] for n in NOMS2)
ok(len({floor(v) for v in M2.values()}) == 1, "Ex2 : même partie entière pour les cinq masses")
ok(qa == int(dec(B_).partition(",")[2]) and qb == int(dec(A_).partition(",")[2]) and qa > qb and A_ > B_, "Ex2 Q1 : l’affirmation d’Anis compare 36 et 4, à tort")
ta, tb = ch(A_, -1), ch(B_, -1)
ca, cb = int(dec(A_, 2).partition(",")[2]), int(dec(B_, 2).partition(",")[2])
ok(ta > tb and ndec(A_) == 1 and ndec(B_) == 2, "Ex2 Q1 : 12,4 a plus de dixièmes, moins de chiffres")
for phrase, quoi in (
        (rf"${d(A_)}$ et ${d(B_)}$ ont la même partie entière, ${floor(A_)}$.", "Ex2 Q1 : parties entières"),
        (rf"${d(A_)}$ a ${ta}$ dixièmes et ${d(B_)}$ en a ${tb}$ : ${ta} > {tb}$, donc ${d(A_)} > {d(B_)}$.", "Ex2 Q1 : dixièmes"),
        (rf"${d(A_)} = {d(A_, 2)}$, et ${ca}$ centièmes, c’est plus que ${cb}$ centièmes : ${d(A_, 2)} > {d(B_)}$.", "Ex2 Q1 : centièmes"),
        (rf"Anis a tort : ${d(A_)} > {d(B_)}$, sa citrouille est plus lourde que celle de Basile.", "Ex2 Q1"),
        (rf"Comparer les parties décimales comme des nombres entiers, ${qa}$ et ${qb}$. Or ${ta}$ dixièmes valent ${ca}$ centièmes : ${d(F(ta, 10))} = {d(F(ta, 10), 2)}$ "
         rf"et ${d(F(ta, 10), 2)} > {d(B_ - floor(B_))}$.", "Ex2 Q1 : erreur")):
    ecrit(phrase, quoi)
a0, a1 = AXE2
ok(a0 == floor(a0) and a1 - a0 < 1, "Ex2 : demi-droite d’un entier à moins d’une unité plus loin")
haut_c = F(floor(C_ * 10) + 1, 10)
bas_b = F(floor(B_ * 10), 10)
kb = int((B_ - bas_b) * 100)
ok(C_ == haut_c - F(1, 100) and ndec(B_) == 2 and A_ * 10 == floor(A_ * 10) and D_ * 10 == floor(D_ * 10), "Ex2 Q2 : C une graduation avant, B en centièmes, A et D sur des graduations du dixième")
e_bas, e_haut = F(floor(E_ * 100), 100), F(floor(E_ * 100) + 1, 100)
ok(e_bas == A_ and E_ * 100 != floor(E_ * 100), "Ex2 Q2 : Elsa juste après A, entre deux graduations")
ordre = sorted(NOMS2, key=lambda n: M2[n])
ok(len(set(M2.values())) == 5, "Ex2 Q2 : masses différentes")
chaine_ordre = " < ".join(d(M2[n]) for n in ordre)
pr = {"Coline": 0, "Basile": 1, "Anis": 2, "Elsa": 3, "Dario": 4}
ok(ordre == sorted(pr, key=pr.get), f"Ex2 Q2 : ordre {ordre}")
ok(max(NOMS2, key=lambda n: ndec(M2[n])) == "Elsa" and E_ < D_, "Ex2 Q2 : le plus de chiffres n’est pas le plus grand")
for phrase, quoi in (
        (rf"Entre ${d(a0)}$ et ${d(a0 + F(1, 10))}$, la demi-droite compte $10$ petits intervalles : chacun vaut ${d(F(1, 100))}$.", "Ex2 Q2 : méthode"),
        (rf"$C$ : ${d(C_)}$, une petite graduation avant ${d(haut_c)}$. $B$ : ${d(B_)}$, ${kb}$ petites graduations après ${d(bas_b)}$. $A$ : ${d(A_)}$, sur une grande graduation. "
         rf"$D$ : ${d(D_)}$, sur une grande graduation.", "Ex2 Q2 : placer"),
        (rf"${d(E_)}$ est compris entre ${d(e_bas, 2)}$ et ${d(e_haut, 2)}$ : il est juste après $A$, entre deux petites graduations.", "Ex2 Q2 : Elsa"),
        ("::: etape Ranger\n" + f"${chaine_ordre}$.", "Ex2 Q2 : ranger"),
        (f"Dans l’ordre croissant : ${chaine_ordre}$, c’est-à-dire " + ", ".join(ordre[:-1]) + f", puis {ordre[-1]}.", "Ex2 Q2"),
        (rf"Croire que le nombre qui a le plus de chiffres est le plus grand, et placer ${d(E_)}$ après ${d(D_)}$. Or ${d(D_)} = {d(D_, 3)}$ et "
         rf"${int(dec(D_, 3).partition(',')[2])} > {int(dec(E_, 3).partition(',')[2])}$ : ${d(E_)} < {d(D_)}$.", "Ex2 Q2 : erreur")):
    ecrit(phrase, quoi)
u_b, u_h = floor(E_), floor(E_) + 1
x_b, x_h = F(floor(E_ * 10), 10), F(floor(E_ * 10) + 1, 10)
ok(A_ < INTER < E_ and ndec(INTER) == 3, "Ex2 Q3 : nombre intercalé entre Anis et Elsa, avec trois décimales")
enc = rf"${u_b} < {d(E_)} < {u_h}$ ; ${d(x_b)} < {d(E_)} < {d(x_h)}$ ; ${d(e_bas, 2)} < {d(E_)} < {d(e_haut, 2)}$"
for phrase, quoi in (
        (rf"${u_b} < {d(E_)} < {u_h}$ et ${d(x_b)} < {d(E_)} < {d(x_h)}$.", "Ex2 Q3 : unité et dixième"),
        ("::: etape Au centième\n" + rf"${d(e_bas, 2)} < {d(E_)} < {d(e_haut, 2)}$.", "Ex2 Q3 : centième"),
        (rf"${d(A_)} = {d(A_, 3)}$, donc par exemple ${d(A_, 3)} < {d(INTER)} < {d(E_)}$.", "Ex2 Q3 : intercaler"),
        (enc + rf". Le nombre ${d(INTER)}$ est compris", "Ex2 Q3"),
        (rf"Donner ${d(e_bas, 2)} < {d(E_)} < {d(e_haut, 2)}$ comme encadrement au dixième. Ses bornes ont deux chiffres après la virgule et sont distantes de "
         rf"${d(e_haut, 2)} - {d(e_bas, 2)} = {d(e_haut - e_bas)}$ : c’est l’encadrement au centième. Au dixième, l’écart est ${d(x_h)} - {d(x_b)} = {d(x_h - x_b)}$.", "Ex2 Q3 : erreur"),
        (r"Pour arrondir au dixième, on regarde le chiffre des centièmes : s’il vaut $0$, $1$, $2$, $3$ ou $4$, on garde le chiffre des dixièmes ; s’il vaut $5$, $6$, $7$, $8$ ou $9$, "
         r"on ajoute $1$ au chiffre des dixièmes.", "Ex2 Q4 : méthode")):
    ecrit(phrase, quoi)
AR = {n: arrondi(v) for n, v in M2.items()}
meme = [n for n in NOMS2 if AR[n] == AR["Anis"]]
ok(meme == ["Anis", "Basile", "Elsa"], f"Ex2 Q4 : même arrondi pour {meme}")
ok(ndec(A_) == 1 and ndec(D_) == 1, "Ex2 Q4 : Anis et Dario « restent » à leur arrondi")
ok(AR["Coline"] > C_ and floor(C_ * 10) / F(10) != AR["Coline"], "Ex2 Q4 : la troncature de Coline n’est pas son arrondi")
for phrase, quoi in (
        (rf"Anis : ${d(A_)}$ reste ${d(AR['Anis'])}$. Dario : ${d(D_)}$ reste ${d(AR['Dario'])}$. Elsa : dans ${d(E_)}$, le chiffre des centièmes est ${ch(E_, -2)}$, "
         rf"donc l’arrondi est ${d(AR['Elsa'])}$.", "Ex2 Q4 : Anis, Dario, Elsa"),
        (rf"Basile : dans ${d(B_)}$, le chiffre des centièmes est ${ch(B_, -2)}$, donc l’arrondi est ${d(AR['Basile'])}$. Coline : dans ${d(C_)}$, le chiffre des centièmes "
         rf"est ${ch(C_, -2)}$, donc l’arrondi est ${d(AR['Coline'])}$.", "Ex2 Q4 : Basile et Coline"),
        (rf"Anis, Basile et Elsa ont le même arrondi, ${d(AR['Anis'])}$ : il ne permet pas de les départager.", "Ex2 Q4 : départager"),
        ("Arrondis au dixième : " + " ; ".join(f"{n} ${d(AR[n])}$" for n in NOMS2) + ". Avec ces arrondis, le jury ne peut plus départager Anis, Basile et Elsa.", "Ex2 Q4"),
        (rf"pour ${d(C_)}$, on écrirait « ${d(F(floor(C_ * 10), 10), 1)}$ ». Or ${d(AR['Coline'])} - {d(C_)} = {d(AR['Coline'] - C_)}$ et ${d(C_)} - {floor(C_)} = {d(C_ - floor(C_))}$ : "
         rf"${d(C_)}$ est plus proche de ${d(AR['Coline'])}$.", "Ex2 Q4 : erreur")):
    ecrit(phrase, quoi)
ok(AR["Coline"] - C_ < C_ - floor(C_), "Ex2 Q4 : Coline plus proche de l’arrondi")

# Exercice 3
TOT = B1 + B2
DIFF = B1 - B2
k1, k2 = {r: ch(B1, r) for r in (0, -1, -2)}, {r: ch(B2, r) for r in (0, -1, -2)}
cent = k1[-2] + k2[-2]
dixs = k1[-1] + k2[-1]
ok(cent < 10 <= dixs and k1[0] + k2[0] + 1 == floor(TOT) and ndec(B2) == 1, "Ex3 Q1 : une seule retenue, au rang des dixièmes")
ok(k1[-2] >= k2[-2] and k1[-1] < k2[-1] and k1[0] - 1 - k2[0] == floor(DIFF) == 0, "Ex3 Q1 : un seul échange, au rang des dixièmes")
dp1, dp2 = int(dec(B1).partition(",")[2]), int(dec(B2).partition(",")[2])
faux1 = (k1[0] - k2[0]) + F(dp1 - dp2, 100)
for phrase, quoi in (
        (rf"On pose l’opération en alignant les virgules : unités sous unités, dixièmes sous dixièmes, centièmes sous centièmes. On complète par des zéros : ${d(B2)} = {d(B2, 2)}$.", "Ex3 Q1 : méthode"),
        (rf"${d(B1)} + {d(B2, 2)} = {d(TOT)}$ : ${k1[-2]} + {k2[-2]} = {cent}$ centièmes ; ${k1[-1]} + {k2[-1]} = {dixs}$ dixièmes, on écrit ${dixs - 10}$ et on retient $1$ ; "
         rf"${k1[0]} + {k2[0]} + 1 = {k1[0] + k2[0] + 1}$ unités.", "Ex3 Q1 : addition"),
        (rf"${d(B1)} - {d(B2, 2)} = {d(DIFF)}$ : ${k1[-2]} - {k2[-2]} = {k1[-2] - k2[-2]}$ centièmes ; on ne peut pas retirer ${k2[-1]}$ dixièmes de ${k1[-1]}$, on échange $1$ unité "
         rf"contre $10$ dixièmes, et ${10 + k1[-1]} - {k2[-1]} = {10 + k1[-1] - k2[-1]}$ dixièmes ; il reste ${k1[0]} - 1 - {k2[0]} = {k1[0] - 1 - k2[0]}$ unité.", "Ex3 Q1 : soustraction"),
        (rf"${d(DIFF)} + {d(B2)} = {d(B1)}$ : on retrouve la masse du premier bloc.", "Ex3 Q1 : vérifier"),
        (rf"La classe a ${d(TOT)}$ kg de cire en tout, et le premier bloc pèse ${d(DIFF)}$ kg de plus que le second.", "Ex3 Q1"),
        (rf"Soustraire les parties décimales comme des entiers : ${k1[0]} - {k2[0]} = {k1[0] - k2[0]}$ et ${dp1} - {dp2} = {dp1 - dp2}$, d’où « ${d(faux1)}$ kg ». La vérification le montre : "
         rf"${d(B2)} + {d(faux1)} = {d(B2 + faux1)}$, et ${d(B2 + faux1)} \neq {d(B1)}$.", "Ex3 Q1 : erreur")):
    ecrit(phrase, quoi)
ok(n10 == 10 and n100 == 100 and NPAIL == 1000 and 10 <= MPAIL < 100 and MECHE < 1 and ndec(MECHE) == 2, "Ex3 Q2 : 10, 100, 1 000 ; paillettes en dizaines de grammes")
PAIL = F(MPAIL, NPAIL)
for phrase, quoi in (
        (r"Multiplier par $10$ ou par $100$ rend chaque chiffre $10$ ou $100$ fois plus grand : il avance de $1$ ou $2$ rangs vers la gauche. Diviser par $1\,000$ fait reculer chaque chiffre "
         r"de $3$ rangs vers la droite.", "Ex3 Q2 : méthode"),
        (rf"${d(MECHE)} \times {n10} = {d(MECHE * n10)}$ : le ${ch(MECHE, -1)}$ des dixièmes passe aux unités. ${d(MECHE)} \times {n100} = {d(MECHE * n100)}$ : il passe aux dizaines.", "Ex3 Q2 : mèches"),
        (rf"${MPAIL} \div {d(NPAIL)} = {d(PAIL)}$ : le ${MPAIL % 10}$ des unités passe aux millièmes, et le ${MPAIL // 10}$ des dizaines aux centièmes.", "Ex3 Q2 : paillette"),
        (rf"${n10}$ mèches coûtent ${d(MECHE * n10, 2)}$ € et ${n100}$ mèches coûtent ${d(MECHE * n100)}$ € ; une paillette pèse ${d(PAIL)}$ g.", "Ex3 Q2"),
        (rf"Écrire deux zéros à droite et répondre « ${d(MECHE, 4)}$ € » pour ${n100}$ mèches. Or ${d(MECHE, 4)} = {d(MECHE)}$ : le nombre n’a pas changé. Ce sont les chiffres qui avancent : "
         rf"${d(MECHE)} \times {n100} = {d(MECHE * n100)}$.", "Ex3 Q2 : erreur")):
    ecrit(phrase, quoi)
og1, og2 = floor(TOT + F(1, 2)), floor(PRIX + F(1, 2))
P6 = PRIX.limit_denominator(10)
ok(P6 == PRIX and ndec(PRIX) == 1 and ndec(TOT) == 2, "Ex3 Q3 : 6,40 = 6,4, un chiffre après la virgule")
A3, B3 = int(TOT * 100), int(PRIX * 10)
n1, n2 = ndec(TOT), ndec(PRIX)
PROD = TOT * PRIX
p_u, p_d = A3 * (B3 % 10), A3 * (B3 // 10 * 10)
ok(p_u + p_d == A3 * B3 and F(A3 * B3, 10 ** (n1 + n2)) == PROD and B3 // 10 < 10, "Ex3 Q3 : produit sans les virgules, puis virgule")
faux3b = F(A3 * B3, 10 ** n1)
for phrase, quoi in (
        (rf"${d(TOT)}$ est proche de ${og1}$ et ${d(PRIX, 2)}$ est proche de ${og2}$ : ${og1} \times {og2} = {og1 * og2}$, le prix est proche de ${og1 * og2}$ €.", "Ex3 Q3 : ordre de grandeur"),
        (rf"${d(PRIX, 2)} = {d(PRIX)}$. On calcule ${A3} \times {B3}$ : ${A3} \times {B3 % 10} = {d(p_u)}$ et ${A3} \times {B3 // 10 * 10} = {d(p_d)}$, "
         rf"donc ${A3} \times {B3} = {d(p_u)} + {d(p_d)} = {d(A3 * B3)}$.", "Ex3 Q3 : sans les virgules"),
        (rf"${d(TOT)}$ a ${n1}$ chiffres après la virgule et ${d(PRIX)}$ en a ${n2}$ : le produit en a ${n1} + {n2} = {n1 + n2}$. Donc ${d(TOT)} \times {d(PRIX)} = {d(PROD, n1 + n2)} = {d(PROD)}$.",
         "Ex3 Q3 : virgule"),
        (rf"Toute la cire coûte ${d(PROD)}$ €, un prix proche de l’ordre de grandeur, ${og1 * og2}$ €.", "Ex3 Q3"),
        (rf"Garder seulement ${n1}$ chiffres après la virgule, comme dans ${d(TOT)}$ : on trouve « ${d(faux3b, n1)}$ € ». L’ordre de grandeur montre l’erreur : c’est environ $10$ fois trop, "
         rf"car ${d(faux3b, n1)} \div 10 = {d(PROD)}$.", "Ex3 Q3 : erreur")):
    ecrit(phrase, quoi)
ok(abs(PROD - og1 * og2) < 2, "Ex3 Q3 : l’ordre de grandeur est proche du résultat")


def division_posee(dividende, diviseur):
    """Division posée chiffre par chiffre : (chiffres du quotient, lignes [(nombre, rang du dernier chiffre)])."""
    chiffres_ = [(r, ch(dividende, r)) for r in range(len(str(floor(dividende))) - 1, -ndec(dividende) - 1, -1)]
    cur, commence, q, lignes = 0, False, [], []
    for r, c in chiffres_:
        cur = cur * 10 + c
        if not commence and cur < diviseur:
            q.append((r, 0))
            continue
        if commence:
            lignes.append((cur, r))
        commence = True
        qd, cur = divmod(cur, diviseur)
        q.append((r, qd))
        lignes.append((qd * diviseur, r))
    lignes.append((cur, chiffres_[-1][0]))
    return q, lignes, cur


QB = TOT / NB
qch, LIGNES_DIV, reste_div = division_posee(TOT, NB)
ok(reste_div == 0 and sum(F(c) * F(10) ** r for r, c in qch) == QB, "Ex3 Q4 : division exacte, quotient")
u4 = ch(TOT, 0)
n45, n35 = u4 * 10 + ch(TOT, -1), (u4 * 10 + ch(TOT, -1)) % NB * 10 + ch(TOT, -2)
q1_, r1_ = divmod(n45, NB)
q2_, r2_ = divmod(n35, NB)
ok(u4 < NB and r2_ == 0 and q1_ > 0 and r1_ > 0, "Ex3 Q4 : 0 au quotient, un reste puis aucun")
for phrase, quoi in (
        (rf"On pose la division de ${d(TOT)}$ par ${NB}$, et l’on écrit la virgule au quotient au moment où l’on abaisse le chiffre des dixièmes. Ensuite, $1$ kg $= {d(1000)}$ g.", "Ex3 Q4 : méthode"),
        (rf"${u4}$ unités : ${u4} < {NB}$, on écrit $0$ au quotient, puis la virgule. ${n45}$ dixièmes : ${n45} = {NB} \times {q1_} + {r1_}$, on écrit ${q1_}$ et il reste ${r1_}$ dixièmes. "
         rf"${n35}$ centièmes : ${n35} = {NB} \times {q2_}$, on écrit ${q2_}$ et il ne reste rien.", "Ex3 Q4 : division"),
        (rf"${d(TOT)} \div {NB} = {d(QB)}$. On vérifie : ${NB} \times {d(QB)} = {d(TOT)}$.", "Ex3 Q4 : quotient"),
        (rf"${d(QB)} \times {d(1000)} = {d(QB * 1000)}$ : ${d(QB)}$ kg, c’est ${d(QB * 1000)}$ g.", "Ex3 Q4 : grammes"),
        (rf"Chaque bougie contient ${d(QB)}$ kg de cire, c’est-à-dire ${d(QB * 1000)}$ g.", "Ex3 Q4"),
        (rf"Oublier d’écrire le $0$ au quotient quand ${u4} < {NB}$, et trouver « ${d(QB * 10)}$ kg ». La vérification le montre : ${NB} \times {d(QB * 10)} = {d(NB * QB * 10)}$, "
         rf"dix fois plus que ${d(TOT)}$ kg.", "Ex3 Q4 : erreur")):
    ecrit(phrase, quoi)

# Exercice 4
e1, e2, e3, e4 = ETAPES
CUM = [e1, e1 + e2, e1 + e2 + e3, e1 + e2 + e3 + e4]
L = CUM[-1]
ok(arrondi(L) == AFF and ch(L, -2) < 5, "Ex4 Q1 : l’affiche donne l’arrondi au dixième")
for phrase, quoi in (
        (r"On additionne les quatre distances en alignant les virgules. Pour arrondir au dixième, on regarde le chiffre des centièmes.", "Ex4 Q1 : méthode"),
        ("$" + " + ".join(d(x, 2) for x in ETAPES) + f" = {d(L)}$ km.", "Ex4 Q1 : addition"),
        (rf"${d(F(floor(L * 10), 10))} < {d(L)} < {d(F(floor(L * 10) + 1, 10))}$, et le chiffre des centièmes de ${d(L)}$ est ${ch(L, -2)}$ : l’arrondi au dixième est ${d(AFF)}$.", "Ex4 Q1 : arrondi"),
        (rf"Le parcours mesure ${d(L)}$ km : l’affiche a raison, l’arrondi au dixième est ${d(AFF)}$ km.", "Ex4 Q1"),
        (rf"pour ${d(e1)} + {d(e2)}$, on ajoute alors ${ch(e2, -1)}$ centièmes au lieu de ${ch(e2, -1)}$ dixièmes, et on trouve ${d(e1)} + {d(e2 / 10)} = {d(e1 + e2 / 10)}$. "
         rf"Or ${d(e2)} = {d(e2, 2)}$, donc ${d(e1)} + {d(e2, 2)} = {d(e1 + e2)}$.", "Ex4 Q1 : erreur")):
    ecrit(phrase, quoi)
ok(ndec(e2) == 1 and ndec(e1) == 2, "Ex4 Q1 : erreur d’alignement possible (1,35 + 0,8)")

# l'abscisse de M, que seul le schéma de l'énoncé montre, est mesurée plus bas ; on la relit d'abord dans la page
M4, = lire(r"Le point \$M\$ est \$\d+\$ petites graduations après \$\d+\$ : son abscisse est \$" + DEC + r"\$\.", 1, "Ex4 Q2 : abscisse de M")
for phrase, quoi in (
        (r"On ajoute les distances une à une depuis le départ. Sur la demi-droite, une grande graduation vaut $1$ km et une petite $0{,}1$ km.", "Ex4 Q2 : méthode"),
        (rf"Rouge : ${d(CUM[0])}$ km. Verte : ${d(CUM[0])} + {d(e2)} = {d(CUM[1])}$ km. Bleue : ${d(CUM[1])} + {d(e3)} = {d(CUM[2])}$ km. Arrivée : ${d(CUM[2])} + {d(e4)} = {d(L)}$ km.", "Ex4 Q2 : balises"),
        (rf"Le point $M$ est ${int((M4 - floor(M4)) * 10)}$ petites graduations après ${floor(M4)}$ : son abscisse est ${d(M4)}$.", "Ex4 Q2 : lire M"),
        (rf"${d(CUM[1])} < {d(M4)} < {d(CUM[2])}$ : Maël était entre la balise verte et la balise bleue. Il lui restait ${d(L)} - {d(M4)} = {d(L - M4)}$ km.", "Ex4 Q2 : situer M"),
        (rf"Les balises sont à ${d(CUM[0])}$ km, ${d(CUM[1])}$ km et ${d(CUM[2])}$ km du départ. Maël s’est arrêté à ${d(M4)}$ km, entre la balise verte et la balise bleue, à ${d(L - M4)}$ km "
         rf"de l’arrivée.", "Ex4 Q2"),
        (rf"on soustrait alors ${d(M4 / 10)}$ au lieu de ${d(M4)}$, et on trouve ${d(L)} - {d(M4 / 10)} = {d(L - M4 / 10)}$ km. La vérification le montre : "
         rf"${d(M4)} + {d(L - M4 / 10)} = {d(M4 + L - M4 / 10)}$, plus que les ${d(L)}$ km du parcours. Or ${d(M4)} = {d(M4, 2)}$, donc ${d(L)} - {d(M4, 2)} = {d(L - M4)}$.", "Ex4 Q2 : erreur")):
    ecrit(phrase, quoi)
ok(CUM[1] < M4 < CUM[2] and ndec(M4) == 1 and M4 + L - M4 / 10 > L, "Ex4 Q2 : M entre la verte et la bleue")
REC, DEP = INS * PART, BOU * PART
A4, B4 = int(INS * 100), int(BOU * 100)
og4 = floor(INS + F(1, 2))
ok(100 <= og4 * PART < 200 and REC.denominator == 1, "Ex4 Q3 : recette entière, « une centaine d’euros »")
for phrase, quoi in (
        (rf"${A4} \times {PART} = {d(A4 * PART)}$, donc ${d(INS)} \times {PART} = {d(REC, 2)} = {d(REC)}$ €.", "Ex4 Q3 : inscriptions"),
        (rf"${B4} \times {PART} = {d(B4 * PART)}$, donc ${d(BOU)} \times {PART} = {d(DEP, 2)} = {d(DEP)}$ €.", "Ex4 Q3 : bouteilles"),
        ("::: etape Ce qui reste\n" + rf"${d(REC)} - {d(DEP)} = {d(REC - DEP)}$ €.", "Ex4 Q3 : reste"),
        (rf"Il reste ${d(REC - DEP, 2)}$ € pour acheter les médailles.", "Ex4 Q3"),
        (rf"Oublier de placer la virgule et annoncer « ${d(A4 * PART)}$ € » d’inscriptions : chaque participant paierait ${d(A4 * PART)} \div {PART} = {A4}$ €. L’ordre de grandeur, "
         rf"${og4} \times {PART} = {og4 * PART}$ €, montre que la recette est d’une centaine d’euros.", "Ex4 Q3 : erreur")):
    ecrit(phrase, quoi)
MIL4 = L / 2
uL, tL, hL = ch(L, 0), ch(L, -1), ch(L, -2)
faux4 = F(uL // 2) + F(tL // 2, 10) + F(hL // 2, 100)
ok(uL % 2 == 1 and tL % 2 == 0 and hL % 2 == 0 and CUM[1] < MIL4 < CUM[2], "Ex4 Q4 : un reste aux unités seulement ; milieu entre la verte et la bleue")
for phrase, quoi in (
        (rf"Le milieu du parcours est à la moitié de sa longueur : on divise ${d(L)}$ par $2$, puis on compare le résultat aux distances des balises.", "Ex4 Q4 : méthode"),
        (rf"${d(L)} \div 2 = {d(MIL4)}$ km. On vérifie : $2 \times {d(MIL4)} = {d(L)}$.", "Ex4 Q4 : moitié"),
        (rf"${d(CUM[1])} < {d(MIL4)} < {d(CUM[2])}$ : il est entre la balise verte et la balise bleue, à ${d(MIL4)} - {d(CUM[1])} = {d(MIL4 - CUM[1])}$ km après la verte.", "Ex4 Q4 : situer"),
        (rf"Le ravitaillement est à ${d(MIL4)}$ km du départ, entre la balise verte et la balise bleue, ${d(MIL4 - CUM[1])}$ km après la balise verte.", "Ex4 Q4"),
        (rf"Oublier le reste de la division des unités : ${uL}$ unités divisées par $2$ donnent ${uL // 2}$, et il reste ${uL % 2}$ unité, soit $10$ dixièmes à ajouter aux ${tL}$ dixièmes. "
         rf"Sans ce reste, on trouve « ${d(faux4)}$ » : or $2 \times {d(faux4)} = {d(2 * faux4)}$, pas ${d(L)}$.", "Ex4 Q4 : erreur")):
    ecrit(phrase, quoi)

# ---------------------------------------------------------------- 3. Les schémas
N_ = list(FIG.FIGURES)
code = FIG.FIGURES
NUM = r"(-?\d+\.\d{3})"
P2 = rf"\({NUM},{NUM}\)"


def textes(code_):
    res = []
    for m in re.finditer(r"(?:\]|\))\s*\{", code_):
        fin = accolade(code_, m.end() - 1)
        if code_[fin + 1:fin + 3].lstrip().startswith(";"):
            res.append(code_[m.end():fin])
    return res


def proche(a, b, eps=0.0011):
    return abs(float(a) - float(b)) <= eps


def noeuds(code_):
    """(options, x, y, texte) de chaque \\node placé."""
    return [(o, float(x), float(y), t) for o, x, y, t in re.findall(r"^\\node\[([^\]]*)\] at " + P2 + r" \{(.*)\};$", code_, re.M)]


def chiffres(code_, taille="13"):
    """Chiffres posés (anchor=base), d'une taille de police donnée : (x, y, chiffre, couleur)."""
    res = []
    for o, x, y, t in noeuds(code_):
        if "anchor=base" in o and "inner sep=0pt" in o and f"fontsize{{{taille}}}" in o and re.fullmatch(r"\d", t):
            res.append((x, y, t, re.search(r"text=([^,]+)", o).group(1)))
    return res


def virgules(code_):
    """Virgules dessinées : (x, ligne de base)."""
    return [(float(x), float(y) - 0.045) for x, y in re.findall(r"\\fill\[otRed\] " + P2 + r" circle \(0\.05\);", code_)]


def points(code_):
    return [(c, float(x), float(y)) for c, x, y in re.findall(r"\\fill\[([^\]]+)\] " + P2 + r" circle \(0\.065\);", code_)]


def accolades(code_):
    return [(c, bool(m), float(x1), float(y1), float(x2), float(y2)) for c, m, x1, y1, x2, y2 in
            re.findall(r"\\draw\[([^,\]]+), line width=0\.8pt, decorate, decoration=\{brace, amplitude=4pt(, mirror)?\}\] " + P2 + " -- " + P2 + ";", code_)]


def rectangles(code_, bord="otInk!55", ep="0.5"):
    return [(f, float(x1), float(y1), float(x2), float(y2)) for f, x1, y1, x2, y2 in
            re.findall(rf"\\filldraw\[fill=([^,\]]+), draw={re.escape(bord)}, line width={re.escape(ep)}pt\] " + P2 + " rectangle " + P2 + ";", code_)]


RANG = {"centaines": 2, "dizaines": 1, "unités": 0, "dixièmes": -1, "centièmes": -2, "millièmes": -3}


def tableau_lu(code_, quoi):
    """Tableau de numération relu : chaque chiffre dans la colonne de son en-tête → [(valeur, {rang: (chiffre, couleur)}, y)] de haut en bas."""
    tetes = [(x, RANG[t]) for o, x, y, t in noeuds(code_) if t in RANG]
    xs = {r: x for x, r in tetes}
    ok(len(tetes) == len(xs) and all(proche(xs[r] - xs[r - 1], xs[max(xs)] - xs[max(xs) - 1]) for r in xs if r - 1 in xs), f"{quoi} : colonnes du tableau régulières")
    lignes = {}
    for x, y, c, coul in chiffres(code_):
        r = [rr for xx, rr in tetes if proche(xx, x)]
        ok(len(r) == 1, f"{quoi} : chiffre {c} hors des colonnes (x = {x})")
        if r:
            lignes.setdefault(round(y, 3), {})[r[0]] = (c, coul)
    xv = (xs[0] + xs[-1]) / 2 if 0 in xs and -1 in xs else None
    trait_v = re.findall(r"\\draw\[otRed, line width=1\.4pt\] " + P2 + " -- " + P2 + ";", code_)
    ok(len(trait_v) == 1 and xv is not None and proche(trait_v[0][0], xv) and proche(trait_v[0][2], xv), f"{quoi} : trait rouge entre les unités et les dixièmes")
    vir = virgules(code_)
    res = []
    for y in sorted(lignes, reverse=True):
        rg = lignes[y]
        ok(sorted(rg) == list(range(min(rg), max(rg) + 1)) and max(rg) >= 0, f"{quoi} : chiffres contigus jusqu’aux unités (ligne y = {y})")
        val = sum(F(int(c)) * F(10) ** r for r, (c, _) in rg.items())
        a_virgule = any(proche(vx, xv) and proche(vy, y) for vx, vy in vir)
        ok(a_virgule == (min(rg) < 0), f"{quoi} : virgule de la ligne {dec(val)}")
        res.append((val, rg, y))
    ok(len(vir) == sum(1 for _, rg, _ in res if min(rg) < 0), f"{quoi} : virgules en trop")
    return res, xs


def operation(code_, quoi, xmin=-99.0, xmax=99.0, taille="13", w=0.44):
    """Opération posée relue ligne par ligne : [{y, xs, s, nd, val}] de haut en bas (nd = chiffres après la virgule)."""
    lignes = {}
    for x, y, c, coul in chiffres(code_, taille):
        if xmin <= x < xmax:
            lignes.setdefault(round(y, 3), []).append((x, c, coul))
    vir = [(vx, vy) for vx, vy in virgules(code_) if xmin <= vx < xmax]
    res = []
    for y in sorted(lignes, reverse=True):
        r = sorted(lignes[y])
        xs = [x for x, _, _ in r]
        ok(all(proche(xs[k + 1] - xs[k], w) for k in range(len(xs) - 1)), f"{quoi} : chiffres régulièrement espacés (ligne y = {y})")
        s = "".join(c for _, c, _ in r)
        vx = [v for v, vy in vir if proche(vy, y)]
        nd = 0
        if vx:
            nd = sum(1 for x in xs if x > vx[0])
            ok(len(vx) == 1 and 0 < nd < len(xs) and proche(vx[0], xs[len(xs) - nd - 1] + w / 2), f"{quoi} : virgule entre deux chiffres (ligne {s})")
        res.append({"y": y, "xs": xs, "s": s, "nd": nd, "val": F(int(s), 10 ** nd), "couls": [c for _, _, c in r]})
    return res


def colonne_unites(lignes_):
    """x de la colonne des unités d'une addition posée (lu sur les lignes avec virgule)."""
    xu = {round(li["xs"][len(li["xs"]) - li["nd"] - 1], 3) for li in lignes_ if li["nd"]}
    ok(len(xu) == 1, f"virgules non alignées : {xu}")
    return xu.pop() if xu else 0.0


def valeur_rangs(li, xu, w=0.44):
    """Valeur d'une ligne d'après la colonne de chaque chiffre (pas d'après sa propre virgule)."""
    tot, juste = F(0), True
    for x, c in zip(li["xs"], li["s"]):
        r = (xu - x) / w
        juste &= abs(r - round(r)) < 0.01
        tot += int(c) * F(10) ** round(r)
    return tot, juste


def signes(code_):
    return [(float(x), float(y), t) for o, x, y, t in re.findall(r"^\\node\[([^\]]*)\] at " + P2 + r" \{(\$[^$]*\$)\};$", code_, re.M) if "anchor=base" in o and "fontsize{13}" in o]


def axe(code_, y, quoi, pas, gros, eps=0.0011):
    """Demi-droite graduée d'ordonnée y : graduations régulières, grandes graduations étiquetées ;
    renvoie la fonction abscisse → x (lue sur les étiquettes)."""
    traits = [(w_, float(x1), float(y1), float(y2)) for w_, x1, y1, x2, y2 in
              re.findall(r"\\draw\[otInk, line width=(0\.9|0\.5)pt\] " + P2 + " -- " + P2 + ";", code_) if x1 == x2 and proche((float(y1) + float(y2)) / 2, y)]
    tous = sorted(x for _, x, _, _ in traits)
    grands = sorted(x for w_, x, _, _ in traits if w_ == "0.9")
    etq = sorted((x, F(t.replace(",", "."))) for o, x, yy, t in noeuds(code_) if "anchor=north" in o and "text=otInk," in o and proche(yy, y - 0.17) and re.fullmatch(r"\d+(?:,\d+)?", t))
    ok(len(etq) >= 2 and [x for x, _ in etq] == grands, f"{quoi} : chaque grande graduation est étiquetée")
    if len(etq) < 2:
        return lambda v: -99.0
    (xa, va), (xb, vb) = etq[0], etq[-1]
    u = (xb - xa) / float(vb - va)
    X = lambda v: xa + float(F(v) - va) * u  # noqa: E731
    ok(all(proche(X(v), x, eps) for x, v in etq), f"{quoi} : étiquettes régulières")
    n = (vb - va) / pas
    ok(n.denominator == 1 and len(tous) == n + 1 and all(proche(X(va + k * pas), x, eps) for k, x in enumerate(tous)), f"{quoi} : {n + 1} graduations, une tous les {dec(pas)}")
    ok(all((F(v) - va) % gros == 0 for _, v in etq) and len(grands) == (vb - va) / gros + 1, f"{quoi} : une grande graduation tous les {dec(gros)}")
    return X


def a_x(pts_, coul, x):
    return [p for p in pts_ if p[0] == coul and proche(p[1], x)]


fig = {n: code[n] for n in N_}

# --- Exercice 1
nd1 = noeuds(fig[N_[0]])
ok(not chiffres(fig[N_[0]]) and not virgules(fig[N_[0]]), "énoncé Ex1 : tableau vide")
ok([t for *_, t in nd1 if t in RANG] == ["dizaines", "unités", "dixièmes", "centièmes", "millièmes"], "énoncé Ex1 : colonnes des dizaines aux millièmes")
lu, xs1 = tableau_lu(fig[N_[1]], "Ex1 Q1")
ok(len(lu) == 1 and lu[0][0] == N, f"Ex1 Q1 : {dec(N)} dans le tableau (lu : {[dec(v) for v, *_ in lu]})")
if lu:
    ok(all(coul == ("otNavy" if r >= 0 else "otOrange!90!black") for r, (_, coul) in lu[0][1].items()), "Ex1 Q1 : partie entière en bleu, partie décimale en orange")
lc1 = xs1[0] - xs1[1]
acc = sorted(accolades(fig[N_[1]]), key=lambda a: a[2])
ok(len(acc) == 2 and all(a[1] for a in acc) and proche(acc[0][2], xs1[max(xs1)] - lc1 / 2) and proche(acc[0][4], xs1[0] + lc1 / 2)
   and proche(acc[1][2], xs1[-1] - lc1 / 2) and proche(acc[1][4], xs1[min(xs1)] + lc1 / 2), "Ex1 Q1 : accolades sous la partie entière et sous la partie décimale")
gros = operation(fig[N_[2]], "Ex1 Q2", taille="22", w=0.55)
ok(len(gros) == 1 and gros and gros[0]["val"] == N, "Ex1 Q2 : le nombre écrit en grand")
if gros:
    g0 = gros[0]
    x_de = {r: g0["xs"][len(g0["xs"]) - g0["nd"] - 1 - r] for r in C1}
    fl = re.findall(r"\\draw\[([^,\]]+), line width=0\.[89]pt, -\{Stealth\[length=1\.8mm\]\}\] " + P2 + r" -- \([^)]*\);", fig[N_[2]])
    dep = {c: float(x) for c, x, *_ in fl}
    ok(len(fl) == 3 and proche(dep.get("otNavy", -9), x_de[-1]) and proche(dep.get("otOrange!90!black", -9), x_de[-3]) and abs(dep.get("otMuted", -9) - x_de[1]) < 0.1,
       "Ex1 Q2 : flèches depuis le chiffre des dixièmes, des millièmes et des dizaines")
    ok(g0["couls"][len(g0["xs"]) - g0["nd"]] == "otNavy" and g0["couls"][-1] == "otOrange!90!black", "Ex1 Q2 : couleurs des chiffres 5 et 8")
dec1 = operation(fig[N_[3]], "Ex1 Q3")
xu1 = colonne_unites(dec1)
vals1 = [valeur_rangs(li, xu1) for li in dec1]
termes1 = [F(v_dz), F(C1[0]), DIX, MIL]
ok([v for v, _ in vals1] == termes1 + [N] and all(j for _, j in vals1), f"Ex1 Q3 : décomposition posée virgule sous virgule (lu : {[dec(v) for v, _ in vals1]})")
ok(sum(termes1) == N and [t for *_, t in signes(fig[N_[3]])] == ["$+$"] * 3, "Ex1 Q3 : trois signes « + », la somme redonne N")
lu, xs5 = tableau_lu(fig[N_[4]], "Ex1 Q4")
ok([v for v, *_ in lu] == list(Q4.values()), f"Ex1 Q4 : les quatre nombres dans le tableau (lu : {[dec(v) for v, *_ in lu]})")
for (v, rg, _), (k, q) in zip(lu, Q4.items()):
    rang_dernier = {"a": -1, "b": -2, "c": -3, "d": -2}[k]
    orange = [r for r, (_, coul) in rg.items() if coul == "otOrange!90!black"]
    ok(orange == [rang_dernier] == [min(rg)], f"Ex1 Q4 {k} : le dernier chiffre, en orange, au rang du dénominateur")
ok(xs5 == {0: xs5[0], -1: xs5[-1], -2: xs5[-2], -3: xs5[-3]}, "Ex1 Q4 : colonnes des unités aux millièmes")

# --- Exercice 2
t6 = textes(fig[N_[5]])
ok([x for x in t6 if x in NOMS2] == list(NOMS2) and [x for x in t6 if x.endswith(" kg")] == [f"{tg(M2[n])} kg" for n in NOMS2], "énoncé Ex2 : noms et masses")
ok(len(re.findall(r"ellipse \(0\.500 and 0\.380\)", fig[N_[5]])) == 5, "énoncé Ex2 : cinq citrouilles")
X6 = axe(fig[N_[5]], 0.75, "énoncé Ex2", F(1, 100), F(1, 10))
ok(proche(X6(a0), min(x for o, x, y, t in noeuds(fig[N_[5]]) if t == tg(a0))) and tg(a1) in t6, "énoncé Ex2 : demi-droite de 12 à 12,6")
ok(not points(fig[N_[5]]) and "$A$" not in t6, "énoncé Ex2 : aucun point placé")
lu, xs7 = tableau_lu(fig[N_[6]], "Ex2 Q1")
ok([v for v, *_ in lu] == [A_, B_] and lu and -2 in lu[0][1] and lu[0][1][-2] == ("0", "otMuted"), "Ex2 Q1 : 12,40 (zéro en gris) et 12,36 dans le tableau")
fonds = [(x1 + x2) / 2 for f, x1, y1, x2, y2 in rectangles(fig[N_[6]], "otMuted!70", "0.6") if f == "otOrange!22"]
ok(len(fonds) == 2 and all(proche(x, xs7[-1]) for x in fonds), "Ex2 Q1 : colonne des dixièmes surlignée")
X8 = axe(fig[N_[7]], 1.6, "Ex2 Q2", F(1, 100), F(1, 10))
pts8 = points(fig[N_[7]])
ok(len(pts8) == 4, "Ex2 Q2 : quatre points")
for lettre, nom in (("A", "Anis"), ("B", "Basile"), ("C", "Coline"), ("D", "Dario")):
    x = X8(M2[nom])
    ok(len(a_x(pts8, "otNavy", x)) == 1, f"Ex2 Q2 : point {lettre} à {dec(M2[nom])}")
    ok(any(t == f"${lettre}$" and proche(xx, x) for o, xx, y, t in noeuds(fig[N_[7]])), f"Ex2 Q2 : lettre {lettre} au-dessus de son point")
    ok(any(t == tg(M2[nom]) and proche(xx, x) for o, xx, y, t in noeuds(fig[N_[7]])), f"Ex2 Q2 : abscisse de {lettre} écrite au-dessus")
Xh = axe(fig[N_[8]], 3.3, "Ex2 Q3 : demi-droite du haut", F(1, 100), F(1, 10))
Xb = axe(fig[N_[8]], 1.35, "Ex2 Q3 : loupe", F(1, 1000), F(1, 100))
pts9 = points(fig[N_[8]])
ok(len(pts9) == 5 and a_x(pts9, "otNavy", Xh(A_)) and a_x(pts9, "otOrange!90!black", Xh(E_)) and a_x(pts9, "otNavy", Xb(A_)) and a_x(pts9, "otGreenDark", Xb(INTER))
   and a_x(pts9, "otOrange!90!black", Xb(E_)), "Ex2 Q3 : A et E en haut ; A, I et E sur la loupe, à leur abscisse")
pt_l = re.findall(r"\\draw\[otMuted, line width=0\.5pt, dash pattern=on 2pt off 2pt\] " + P2 + " -- " + P2 + ";", fig[N_[8]])
ok(len(pt_l) == 2 and proche(pt_l[0][0], Xh(e_bas)) and proche(pt_l[0][2], Xb(e_bas)) and proche(pt_l[1][0], Xh(e_haut)) and proche(pt_l[1][2], Xb(e_haut)),
   "Ex2 Q3 : la loupe agrandit l’intervalle de 12,40 à 12,41")
t10 = textes(fig[N_[9]])
attendu10 = [x for n in NOMS2 for x in (n, tg(M2[n]), str(ch(M2[n], -2)), tg(AR[n]))]
ok(t10[4:] == attendu10, f"Ex2 Q4 : tableau des arrondis {t10[4:]}")
fonds10 = [(round(y1, 3)) for f, x1, y1, x2, y2 in rectangles(fig[N_[9]], "otMuted!70", "0.6") if f == "otOrange!14"]
ok(len(fonds10) == 4 * 3, "Ex2 Q4 : les trois lignes au même arrondi surlignées")

# --- Exercice 3
rect11 = rectangles(fig[N_[10]], "otOrange!55!black", "0.7")
faces = [(x2 - x1) * (y2 - y1) for f, x1, y1, x2, y2 in rect11 if f == "otOrange!12"]
ok(len(faces) == 2 and abs(faces[0] / faces[1] / float(B1 / B2) - 1) < 0.05, "énoncé Ex3 : blocs de cire à peu près proportionnels à leur masse (même épaisseur)")
t11 = textes(fig[N_[10]])
ok(t11[:2] == [f"{tg(B1)} kg", f"{tg(B2)} kg"], "énoncé Ex3 : masses des blocs")
xs_v = sorted(vx for vx, _ in virgules(fig[N_[11]]))
milieu = (xs_v[0] + xs_v[-1]) / 2 if xs_v else 0
gauche = operation(fig[N_[11]], "Ex3 Q1 : addition", xmax=milieu)
droite = operation(fig[N_[11]], "Ex3 Q1 : soustraction", xmin=milieu)
for lignes_, res_, sg, quoi in ((gauche, TOT, "$+$", "addition"), (droite, DIFF, "$-$", "soustraction")):
    xu = colonne_unites(lignes_)
    vals = [valeur_rangs(li, xu) for li in lignes_]
    ok([v for v, _ in vals] == [B1, B2, res_] and all(j for _, j in vals), f"Ex3 Q1 : {quoi} posée virgule sous virgule (lu : {[dec(v) for v, _ in vals]})")
    ok(lignes_ and lignes_[1]["s"][-1] == "0" and lignes_[1]["couls"][-1] == "otMuted", f"Ex3 Q1 : {quoi}, le zéro ajouté à 1,8 en gris")
    ok(any(t == sg and xmin_ for x, y, t in signes(fig[N_[11]]) for xmin_ in [(x < milieu) == (quoi == "addition")]), f"Ex3 Q1 : signe de l’{quoi}")
petits = [(x, y, t) for o, x, y, t in noeuds(fig[N_[11]]) if "fontsize{7.5}" in o]
xu_g, xu_d = colonne_unites(gauche), colonne_unites(droite)
ok(len(petits) == 3 and any(t == "1" and abs(x - xu_g) < 0.22 for x, y, t in petits) and any(t == "1" and proche(x, xu_d) for x, y, t in petits)
   and any(t == str(10 + k1[-1]) and proche(x, xu_d + 0.44) for x, y, t in petits), "Ex3 Q1 : retenue sur les unités ; échange : 1 au-dessus des unités, 17 au-dessus des dixièmes")
lu, _ = tableau_lu(fig[N_[12]], "Ex3 Q2")
ok([v for v, *_ in lu] == [MECHE, MECHE * n10, MECHE * n100, F(MPAIL), PAIL], f"Ex3 Q2 : tableau (lu : {[dec(v) for v, *_ in lu]})")
for (v, rg, _) in lu[:3]:
    ok(all(coul == {"3": "otNavy", "5": "otOrange!90!black", "0": "otMuted"}[c] for c, coul in rg.values()), "Ex3 Q2 : chaque chiffre de 0,35 garde sa couleur en avançant")
for (v, rg, _) in lu[3:]:
    ok(all(coul == {str(MPAIL // 10): "otGreenDark", str(MPAIL % 10): "otOrange!90!black", "0": "otMuted"}[c] for c, coul in rg.values()), "Ex3 Q2 : chaque chiffre de 56 garde sa couleur en reculant")
mul = operation(fig[N_[13]], "Ex3 Q3")
ok([li["val"] for li in mul] == [TOT, PRIX, p_u, p_d, PROD] and len({round(li["xs"][-1], 3) for li in mul}) == 1, f"Ex3 Q3 : multiplication posée, chiffres alignés à droite (lu : {[li['s'] for li in mul]})")
ok(mul and mul[-1]["nd"] == n1 + n2 and mul[0]["nd"] == n1 and mul[1]["nd"] == n2 and mul[3]["couls"][-1] == "otMuted", "Ex3 Q3 : 2 + 1 = 3 chiffres après la virgule ; zéro de décalage en gris")
ok([t for *_, t in signes(fig[N_[13]])] == [r"$\times$", "$+$"], "Ex3 Q3 : signes × et +")
xp = [float(x) for x, y1, x2, y2 in re.findall(r"\\draw\[otInk, line width=1pt\] " + P2 + " -- " + P2 + ";", fig[N_[14]]) if x == x2]
ok(len(xp) == 1, "Ex3 Q4 : potence")
xp = xp[0] if xp else 0
gch = operation(fig[N_[14]], "Ex3 Q4 : colonne de gauche", xmax=xp)
dte = operation(fig[N_[14]], "Ex3 Q4 : colonne de droite", xmin=xp)
ok(gch and gch[0]["val"] == TOT and gch[0]["nd"] == ndec(TOT), "Ex3 Q4 : dividende")
if gch:
    xu = gch[0]["xs"][len(gch[0]["xs"]) - gch[0]["nd"] - 1]
    lues = [(int(li["s"]), round((xu - li["xs"][-1]) / 0.44)) for li in gch[1:]]
    ok(lues == LIGNES_DIV, f"Ex3 Q4 : lignes de la division {lues} ≠ {LIGNES_DIV}")
ok(len(dte) == 2 and dte[0]["s"] == str(NB) and dte[1]["val"] == QB and proche(dte[0]["y"], gch[0]["y"] if gch else 0), "Ex3 Q4 : diviseur et quotient")
ok([t for *_, t in signes(fig[N_[14]])] == ["$-$", "$-$"], "Ex3 Q4 : deux soustractions")

# --- Exercice 4
seg = [tuple(map(float, s)) for s in re.findall(r"\\draw\[otInk!70, line width=1\.3pt\] " + P2 + " -- " + P2 + ";", fig[N_[15]])]
long_ = [hypot(x2 - x1, y2 - y1) for x1, y1, x2, y2 in seg]
ok(len(seg) == 4 and all(proche(seg[k][2], seg[k + 1][0]) and proche(seg[k][3], seg[k + 1][1]) for k in range(3)), "énoncé Ex4 : quatre étapes bout à bout")
ech = [lg / float(e) for lg, e in zip(long_, ETAPES)]
ok(len(ech) == 4 and max(ech) - min(ech) < 0.004, f"énoncé Ex4 : plan à l’échelle ({[round(x, 3) for x in ech]})")
mats = [(float(x), float(y)) for x, y, x2, y2 in re.findall(r"\\draw\[otInk, line width=0\.9pt\] " + P2 + " -- " + P2 + ";", fig[N_[15]]) if x == x2 and proche(float(y2) - float(y), 0.55)]
ok(len(seg) == 4 and len(mats) == 2 and proche(mats[0][0], seg[0][0]) and proche(mats[0][1], seg[0][1]) and proche(mats[1][0], seg[-1][2]) and proche(mats[1][1], seg[-1][3]),
   "énoncé Ex4 : drapeaux au départ et à l’arrivée")
bal = re.findall(r"\\filldraw\[fill=([^,]+), draw=white, line width=0\.8pt\] " + P2 + r" circle \(0\.14\);", fig[N_[15]])
ok([c for c, *_ in bal] == ["otRed", "otGreenDark", "otNavy"] and len(seg) == 4 and all(proche(float(x), seg[k][2]) and proche(float(y), seg[k][3]) for k, (_, x, y) in enumerate(bal)),
   "énoncé Ex4 : balises rouge, verte, bleue aux sommets du parcours")
for k, e in enumerate(ETAPES):
    lab = [(x, y) for o, x, y, t in noeuds(fig[N_[15]]) if t == f"{tg(e)} km"]
    if len(seg) == 4 and lab:
        mil = [((s[0] + s[2]) / 2, (s[1] + s[3]) / 2) for s in seg]
        plus_proche = min(range(4), key=lambda j: hypot(lab[0][0] - mil[j][0], lab[0][1] - mil[j][1]))
        ok(len(lab) == 1 and plus_proche == k, f"énoncé Ex4 : « {tg(e)} km » à côté de son étape")
    else:
        ok(False, f"énoncé Ex4 : étiquette « {tg(e)} km »")
X16 = axe(fig[N_[15]], 0.75, "énoncé Ex4", F(1, 10), F(1))
pm = [p for p in points(fig[N_[15]]) if p[0] == "otOrange!90!black"]
ok(len(pm) == 1, "énoncé Ex4 : le point M")
M_mesure = F(round((pm[0][1] - X16(0)) / (X16(1) - X16(0)) * 100), 100) if pm else F(-1)
ok(pm and proche(X16(M_mesure), pm[0][1]) and M_mesure == M4 == FIG.EX4_M, f"énoncé Ex4 : M mesuré à {dec(M_mesure)}, page {dec(M4)}")
ok(any(t == "$M$" and pm and proche(x, pm[0][1]) for o, x, y, t in noeuds(fig[N_[15]])), "énoncé Ex4 : lettre M au-dessus du point")
rect17 = rectangles(fig[N_[16]])
gr17 = sorted((float(x), int(t)) for (x, t) in [(x, t) for o, x, y, t in noeuds(fig[N_[16]]) if re.fullmatch(r"\d", t) and "anchor=north" in o])
ok([k for _, k in gr17] == list(range(7)), "Ex4 Q1 : graduations de 0 à 6 km")
u17 = (gr17[-1][0] - gr17[0][0]) / 6 if gr17 else 1
ok(all(proche(x, gr17[0][0] + k * u17) for x, k in gr17), "Ex4 Q1 : graduations régulières")
ok(len(rect17) == 4 and proche(rect17[0][1], gr17[0][0]) and all(proche(rect17[k][3], rect17[k + 1][1]) for k in range(3))
   and all(proche((x2 - x1) / u17, e, 0.002) for (f, x1, y1, x2, y2), e in zip(rect17, ETAPES)), "Ex4 Q1 : bandes des quatre étapes à l’échelle, bout à bout")
acc17 = [a for a in accolades(fig[N_[16]]) if not a[1]]
ok(len(acc17) == 4 and all(proche(a[2], r[1]) and proche(a[4], r[3]) for a, r in zip(acc17, rect17)), "Ex4 Q1 : une accolade par étape")
XZ = axe(fig[N_[16]], 0.45, "Ex4 Q1 : loupe", F(1, 100), F(1, 10))
pz = points(fig[N_[16]])
pointilles = re.findall(r"\\draw\[otMuted, line width=0\.7pt, dash pattern=on 2pt off 2pt\] \((-?\d+\.\d+),(-?\d+\.\d+)\) -- \((-?\d+\.\d+),(-?\d+\.\d+)\);", fig[N_[16]])
ok(len(pz) == 1 and proche(pz[0][1], XZ(L)) and len(pointilles) == 1 and proche(pointilles[0][0], XZ((F(floor(L * 10), 10) + F(floor(L * 10) + 1, 10)) / 2)),
   "Ex4 Q1 : 5,64 placé, avant le milieu de 5,6 et 5,7")
X18 = axe(fig[N_[17]], 1.75, "Ex4 Q2", F(1, 10), F(1))
bal18 = re.findall(r"\\filldraw\[fill=([^,]+), draw=white, line width=0\.8pt\] " + P2 + r" circle \(0\.14\);", fig[N_[17]])
ok([c for c, *_ in bal18] == ["otRed", "otGreenDark", "otNavy"] and all(proche(float(x), X18(v)) for (_, x, _), v in zip(bal18, CUM)), "Ex4 Q2 : balises à leur distance du départ")
p18 = points(fig[N_[17]])
ok(a_x(p18, "otInk", X18(L)) and a_x(p18, "otOrange!90!black", X18(M4)) and len(p18) == 2, "Ex4 Q2 : arrivée et M à leur abscisse")
acc18 = accolades(fig[N_[17]])
ok(len(acc18) == 1 and acc18[0][1] and proche(acc18[0][2], X18(M4)) and proche(acc18[0][4], X18(L)), "Ex4 Q2 : accolade de M à l’arrivée")
rect19 = rectangles(fig[N_[18]])
ok(len(rect19) == 2 and proche(rect19[0][3], rect19[1][1]), "Ex4 Q3 : bande des bouteilles, puis du reste")
if len(rect19) == 2:
    w_dep, w_tot = rect19[0][3] - rect19[0][1], rect19[1][3] - rect19[0][1]
    ok(abs(w_tot / w_dep - float(REC / DEP)) < 0.01, "Ex4 Q3 : bandes à l’échelle (105 € et 23,8 €)")
    acc19 = accolades(fig[N_[18]])
    ok(len(acc19) == 3 and any(not m and proche(x1, rect19[0][1]) and proche(x2, rect19[0][3]) for c, m, x1, y1, x2, y2 in acc19)
       and any(not m and proche(x1, rect19[1][1]) and proche(x2, rect19[1][3]) for c, m, x1, y1, x2, y2 in acc19)
       and any(m and proche(x1, rect19[0][1]) and proche(x2, rect19[1][3]) for c, m, x1, y1, x2, y2 in acc19), "Ex4 Q3 : accolades bouteilles, reste, inscriptions")
X20 = axe(fig[N_[19]], 1.75, "Ex4 Q4", F(1, 10), F(1))
bal20 = re.findall(r"\\filldraw\[fill=([^,]+), draw=white, line width=0\.8pt\] " + P2 + r" circle \(0\.14\);", fig[N_[19]])
ok([c for c, *_ in bal20] == ["otGreenDark", "otNavy"] and all(proche(float(x), X20(v)) for (_, x, _), v in zip(bal20, CUM[1:3])), "Ex4 Q4 : balises verte et bleue")
p20 = points(fig[N_[19]])
ok(a_x(p20, "otInk", X20(L)) and a_x(p20, "otOrange!90!black", X20(MIL4)), "Ex4 Q4 : arrivée et ravitaillement R à leur abscisse")
acc20 = sorted(accolades(fig[N_[19]]), key=lambda a: (a[1], a[2]))
ok(len(acc20) == 3 and not acc20[0][1] and proche(acc20[0][2], X20(CUM[1])) and proche(acc20[0][4], X20(MIL4))
   and proche(acc20[1][2], X20(0)) and proche(acc20[1][4], X20(MIL4)) and proche(acc20[2][2], X20(MIL4)) and proche(acc20[2][4], X20(L))
   and proche(acc20[1][4] - acc20[1][2], acc20[2][4] - acc20[2][2]), "Ex4 Q4 : deux moitiés égales ; écart depuis la balise verte")

# carte
car = operation(fig[N_[-1]], "carte", w=0.95)
ok(len(car) == 1 and car and car[0]["nd"] == 2 and "\\frac{1}{10}" in fig[N_[-1]] and "unités" in textes(fig[N_[-1]]), "carte : tableau unités, dixièmes, centièmes")

# légendes écrites dans les schémas
dl = FIG.deux_lignes
LEGENDES = {
    N_[0]: [rf"$N =$ {tg(N)}"],
    N_[1]: [dl("partie entière", tg(ENT1)), dl("partie décimale", tg(DP))],
    N_[2]: [f"{C1[1]} dizaines : {v_dz}", rf"{C1[-1]} dixièmes : ${fp(C1[-1], 10)} = {d(DIX)}$", rf"{C1[-3]} millièmes : ${fp(C1[-3], d(1000))} = {d(MIL)}$"],
    N_[3]: [f"${decomp}$", rf"${d(N)} = {fraction_n}$", dl(f"{lettres(ENT1)} unités", f"et {lettres(DP_ENT)} millièmes")],
    N_[4]: ["fraction", "nombre", f"${fp(an, ad)}$", f"${fp(bn, bd)}$", f"${fp(d(cn), d(cd))}$", rf"${dk} + {fp(dn, dd)}$"] + [tg(v) for v in Q4.values()],
    N_[5]: list(NOMS2) + [f"{tg(M2[n])} kg" for n in NOMS2],
    N_[6]: ["Anis", "Basile", rf"${ta} > {tb}$", rf"donc ${d(A_)} > {d(B_)}$"],
    N_[7]: [f"${chaine_ordre}$", rf"Elsa : {tg(E_)}, juste après $A$"],
    N_[8]: ["$A$", "$E$", "$I$", tg(INTER), tg(E_), rf"${u_b} < {d(E_)} < {u_h}$ \quad ; \quad ${d(x_b)} < {d(E_)} < {d(x_h)}$ \quad ; \quad ${d(e_bas, 2)} < {d(E_)} < {d(e_haut, 2)}$"],
    N_[9]: ["Participant", "Masse (kg)", dl("Chiffre des", "centièmes"), dl("Arrondi", "au dixième")],
    N_[10]: [f"cire : {tg(PRIX, 2)} € le kilogramme", f"mèche : {tg(MECHE)} €", f"sachet de {tg(NPAIL)} paillettes : {MPAIL} g"],
    N_[11]: [dl(f"retenue : {dixs} dixièmes", f"= 1 unité et {dixs - 10} dixièmes"), dl("1 unité échangée contre", f"10 dixièmes : {10 + k1[-1]} − {k2[-1]} = {10 + k1[-1] - k2[-1]}")],
    N_[12]: [tg(MECHE), rf"${d(MECHE)} \times {n10}$", rf"${d(MECHE)} \times {n100}$", str(MPAIL), rf"${MPAIL} \div {d(NPAIL)}$",
             dl(r"$\times 10$ : 1 rang vers la gauche \quad $\times 100$ : 2 rangs vers la gauche", r"$\div 1\,000$ : 3 rangs vers la droite")],
    N_[13]: [f"{n1} chiffres après la virgule", f"{n2} chiffre après la virgule", rf"${A3} \times {B3 % 10} = {d(p_u)}$", rf"${A3} \times {B3 // 10 * 10} = {d(p_d)}$",
             rf"${n1} + {n2} = {n1 + n2}$ chiffres après la virgule", rf"${d(TOT)} \times {d(PRIX)} = {d(PROD)}$ \quad ordre de grandeur : ${og1} \times {og2} = {og1 * og2}$"],
    N_[14]: [rf"${u4} < {NB}$ : on écrit $0$, puis la virgule", rf"${n45} = {NB} \times {q1_} + {r1_}$", rf"${n35} = {NB} \times {q2_}$",
             rf"${NB} \times {d(QB)} = {d(TOT)}$ \quad ; \quad ${d(QB)}$ kg $= {d(QB * 1000)}$ g"],
    N_[15]: [f"{tg(e)} km" for e in ETAPES] + ["départ", "arrivée", "balise rouge", "balise verte", "balise bleue", "km", "$M$"],
    N_[16]: [tg(e) for e in ETAPES] + ["$" + " + ".join(d(e) for e in ETAPES) + f" = {d(L)}$ km", "milieu", tg(L), tg(AFF), tg(AFF + F(1, 10))],
    N_[17]: [dl(n, tg(v)) for n, v in zip(("rouge", "verte", "bleue"), CUM)] + [dl("arrivée", tg(L)), f"$M$ : {tg(M4)}", rf"reste : ${d(L)} - {d(M4)} = {d(L - M4)}$ km"],
    N_[18]: [dl("bouteilles", f"{tg(DEP)} €"), rf"reste : ${d(REC)} - {d(DEP)} = {d(REC - DEP)}$ €", f"inscriptions : {tg(REC)} €",
             rf"${d(INS)} \times {PART} = {d(REC)}$ \quad ; \quad ${d(BOU)} \times {PART} = {d(DEP)}$"],
    N_[19]: [dl(n, tg(v)) for n, v in zip(("verte", "bleue"), CUM[1:3])] + [dl("arrivée", tg(L)), dl("$R$", tg(MIL4)), rf"${d(MIL4)} - {d(CUM[1])} = {d(MIL4 - CUM[1])}$ km",
                                                                         rf"${d(L)} \div 2 = {d(MIL4)}$ \quad ; \quad ${d(CUM[1])} < {d(MIL4)} < {d(CUM[2])}$"],
    N_[20]: ["Nombres décimaux", "Exercices corrigés · 6e", "Écrire et décomposer", "Comparer, ranger, arrondir", "Calculer avec des décimaux", "Synthèse : une course"],
}
ok(textes(fig[N_[19]]).count(f"{tg(MIL4)} km") == 2, "Ex4 Q4 : « 2,82 km » sous chaque moitié")
for nom, attendus in LEGENDES.items():
    ecrits = textes(fig[nom])
    for a_ in attendus:
        ok(a_ in ecrits, f"figure {nom} : texte attendu « {a_} »")
# relations écrites dans les schémas
fig_rel = 0
for nom in N_:
    for tx in textes(fig[nom]):
        for brut in enonces(tx):
            avant = stats["egalites"] + stats["comparaisons"]
            relations(brut, f"figure {nom}")
            fig_rel += stats["egalites"] + stats["comparaisons"] - avant
        relations_texte(re.sub(r"\$[^$]*\$", " ", tx), f"figure {nom}", "schémas")
ok(fig_rel >= 30 and texte_stats["schémas"] >= 1, f"relations des schémas lues : {fig_rel} ; {texte_stats}")

# schémas des énoncés : aucune réponse
ENONCES = {N_[0]: [tg(DP), "partie", "dixièmes :", "dizaines :"],
           N_[5]: ["$A$", "<", "arrondi", "juste après"],
           N_[10]: [tg(TOT), tg(DIFF), tg(PROD), tg(QB), tg(QB * 1000), tg(PAIL), tg(MECHE * n10)],
           N_[15]: [tg(CUM[1]), tg(CUM[2]), tg(L), tg(M4), tg(L - M4), tg(MIL4), tg(AFF)]}
for nom, interdits in ENONCES.items():
    ecrits = " | ".join(textes(fig[nom]))
    ok(not any(z in ecrits for z in interdits), f"énoncé : le schéma {nom} donne une réponse ({[z for z in interdits if z in ecrits]})")
alts = {f["nom"]: f["alt"] for f in INFO["figures"]}
for nom, interdits in ((N_[0], (dec(DP), "dizaines, 3", "partie")),
                       (N_[5], (" A ", " < ", dec(AR["Coline"]))),
                       (N_[10], (dec(TOT), dec(DIFF), dec(PROD), dec(QB))),
                       (N_[15], (dec(CUM[1]), dec(CUM[2]), dec(L), dec(M4), dec(MIL4)))):
    ok(not any(z in alts[nom] for z in interdits), f"énoncé : le texte de l’image {nom} donne une réponse ({[z for z in interdits if z in alts[nom]]})")
esp = "\u00a0" if "1\u00a0000 paillettes" in alts[N_[10]] else " "
ALTS = [
    f"Le nombre N = {dec(N)} et un tableau de numération vide, avec les colonnes des dizaines, des unités, des dixièmes, des centièmes et des millièmes",
    f"Le nombre {dec(N)} placé dans le tableau de numération : {C1[1]} dizaines, {C1[0]} unités, {C1[-1]} dixièmes, {C1[-2]} centième et {C1[-3]} millièmes ; "
    f"partie entière {ENT1}, partie décimale {dec(DP)}",
    f"Dans {dec(N)}, le chiffre {C1[-1]} vaut {C1[-1]} dixièmes, {C1[-1]}/10 = {dec(DIX)}, et le chiffre {C1[-3]} vaut {C1[-3]} millièmes, {C1[-3]}/1000 = {dec(MIL)} ; "
    f"le chiffre {C1[1]} vaut {C1[1]} dizaines, {v_dz}",
    f"Décomposition de {dec(N)} posée en colonnes, virgule sous virgule : {v_dz} + {C1[0]} + {dec(DIX)} + {dec(MIL)} = {dec(N)}, et {dec(N)} = {dec(N * 1000)}/1000",
    f"Tableau de numération : {an}/{ad} = {dec(Q4['a'])} ; {bn}/{bd} = {dec(Q4['b'])} ; {cn}/{cd} = {dec(Q4['c'])} et {dk} + {dn}/{dd} = {dec(Q4['d'])}, chaque dernier chiffre à son rang",
    "Les cinq citrouilles du concours avec leur masse : " + ", ".join(f"{n} {dec(M2[n])} kg" for n in NOMS2[:-1]) + f" et Elsa {dec(E_)} kg ; "
    f"une demi-droite graduée en centièmes de {dec(a0)} à {dec(a1)}",
    f"{dec(A_, 2)} et {dec(B_)} dans un tableau de numération : même partie entière, {floor(A_)} ; au rang des dixièmes, {ta} > {tb}, donc {dec(A_)} > {dec(B_)}",
    f"Demi-droite graduée en centièmes de {dec(a0)} à {dec(a1)} : C à {dec(C_)}, B à {dec(B_)}, A à {dec(A_)} et D à {dec(D_)} ; " + " < ".join(dec(M2[n]) for n in ordre),
    f"Une loupe sur la demi-droite entre {dec(e_bas, 2)} et {dec(e_haut, 2)}, graduée en millièmes : A à {dec(A_, 3)}, le point I à {dec(INTER)} et E à {dec(E_)} ; "
    f"{dec(e_bas, 2)} < {dec(E_)} < {dec(e_haut, 2)}",
    "Tableau des masses et de leurs arrondis au dixième : " + " ; ".join(f"{n} {dec(M2[n])} kg, arrondi {dec(AR[n])}" for n in NOMS2),
    f"Deux blocs de cire de {dec(B1)} kg et de {dec(B2)} kg, une bougie et les tarifs : cire {dec(PRIX, 2)} € le kilogramme, mèche {dec(MECHE)} € ; "
    f"un sachet de 1{esp}000 paillettes pèse {MPAIL} g",
    f"Addition et soustraction posées, virgule sous virgule : {dec(B1)} + {dec(B2, 2)} = {dec(TOT)} et {dec(B1)} − {dec(B2, 2)} = {dec(DIFF)}, avec la retenue et l’échange d’une unité "
    f"contre 10 dixièmes",
    f"Tableau de numération : {dec(MECHE)} × 10 = {dec(MECHE * 10)} et {dec(MECHE)} × 100 = {dec(MECHE * 100)}, les chiffres avancent de 1 ou 2 rangs ; {MPAIL} ÷ 1000 = {dec(PAIL)}, "
    f"les chiffres reculent de 3 rangs",
    f"Multiplication posée de {dec(TOT)} par {dec(PRIX)} : {A3} × {B3 % 10} = {p_u}, {A3} × {B3 // 10 * 10} = {p_d}, en tout {A3 * B3} ; {n1} + {n2} = {n1 + n2} chiffres après la virgule, "
    f"donc {dec(PROD, n1 + n2)} = {dec(PROD)}",
    f"Division posée de {dec(TOT)} par {NB} : quotient {dec(QB)}, avec les restes {u4}, puis {r1_}, puis {r2_} ; vérification {NB} × {dec(QB)} = {dec(TOT)}",
    f"Plan de la course d’orientation : départ, balise rouge à {dec(e1)} km, balise verte {dec(e2)} km plus loin, balise bleue {dec(e3)} km après la verte, arrivée {dec(e4)} km "
    f"après la bleue ; une demi-droite graduée de 0 à 6 km avec le point M",
    "Les quatre étapes mises bout à bout : " + " + ".join(dec(e) for e in ETAPES) + f" = {dec(L)} km ; sur une demi-droite graduée en centièmes, {dec(L)} est plus près de "
    f"{dec(AFF)} que de {dec(AFF + F(1, 10))}",
    f"Demi-droite de 0 à 6 km : balise rouge à {dec(CUM[0])} km, verte à {dec(CUM[1])} km, bleue à {dec(CUM[2])} km, arrivée à {dec(L)} km ; M à {dec(M4)} km, entre la verte et la bleue, "
    f"et {dec(L)} − {dec(M4)} = {dec(L - M4)} km jusqu’à l’arrivée",
    f"Les inscriptions : {dec(INS)} × {PART} = {dec(REC)} € ; les bouteilles d’eau : {dec(BOU)} × {PART} = {dec(DEP)} € ; il reste {dec(REC)} − {dec(DEP)} = {dec(REC - DEP)} € pour les médailles",
    f"Le ravitaillement au milieu du parcours : {dec(L)} ÷ 2 = {dec(MIL4)} km, entre la balise verte et la balise bleue, {dec(MIL4)} − {dec(CUM[1])} = {dec(MIL4 - CUM[1])} km après la verte",
    "Aperçu : exercices corrigés sur les nombres décimaux de 6e, avec un tableau de numération",
]
ok(len(ALTS) == len(figs_ := INFO["figures"]), "textes des images : nombre")
for f_, attendu in zip(figs_, ALTS):
    ok(f_["alt"] == attendu, f"texte de l’image {f_['nom']} :\n      écrit   « {f_['alt']} »\n      attendu « {attendu} »")
for f_ in INFO["figures"]:
    relations_texte(f_["alt"], f"alt {f_['nom']}", "images")
ok(texte_stats["images"] >= 30, f"calculs des textes des images lus : {texte_stats}")

EXAMEN = "Synthèse"
# ---------------------------------------------------------------- 4. Forme de la page
from PIL import Image  # noqa: E402

ok(len(INFO["titreSeo"]) <= 65, f"titreSeo trop long ({len(INFO['titreSeo'])})")
ok(140 <= len(INFO["description"]) <= 160, f"description : {len(INFO['description'])} caractères")
ok(all(re.search(r"\b4 exercices\b", INFO[c_]) for c_ in ("description", "chapo", "resume")), "nombre d'exercices annoncé")
ok(INFO["section"] == "6e" and INFO["niveaux"] == ["Collège"] and INFO["ordre"] == 3, "classe, niveau et ordre")
ok(INFO["chapitresLies"] == ["6e/entiers-et-decimaux", "6e/reperer-comparer-et-arrondir", "6e/calculer-avec-les-decimaux"], "chapitres remplacés (redirection des anciennes pages)")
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
ok(N_ == [f["nom"] for f in figs], "ordre des figures : formulaire.md ≠ figures.py")
DOSSIER_IMG = ICI / "figures" / "images"
for f in figs:
    ok(len(f["alt"]) >= 15, f"alt trop court : {f['nom']}")
    png = DOSSIER_IMG / (f["nom"] + ".png")
    ok(png.exists(), f"image manquante : {png.name}")
    if png.exists():
        with Image.open(png) as im:
            ok(im.width <= 900, f"{png.name} : {im.width} px de large")
pngs = {p.stem for p in DOSSIER_IMG.glob("*.png")}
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
        ok("exercices-corriges/nombres-decimaux-6e" in retour.get("liees", []), f"lien retour absent : {chemin}")
ok("/ressources-gratuites/exercices-corriges/nombres-decimaux-6e/" in (FRONT / "contenu" / "methodes" / "arrondir-un-nombre" / "formulaire.md").read_text(encoding="utf-8"),
   "lien dans le texte de la méthode « arrondir un nombre »")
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
ok(len(formules) > 350, f"formules lues : {len(formules)}")
for f_ in formules:
    ok(not re.search(r"(?<![\\A-Za-z])(imes|frac|dfrac|neq|times|div|approx|text|qquad|leqslant|geqslant)\b", f_), f"commande LaTeX sans antislash : {f_[:40]}")
    ok(f_.count("{") == f_.count("}"), f"accolades déséquilibrées : {f_[:40]}")
    ok(not re.search(r"\d,\d", f_), f"virgule décimale sans accolades (espace parasite en LaTeX) : {f_[:40]}")
ok("%" not in re.sub(r"\\%", "", " ".join(formules)), "un « % » dans une formule doit s’écrire \\%")
ok(not re.search(r"\\text\{[^}]*[éèêàùçôî]", CORPS), "pas de \\text{…} avec accents")
ok(not re.search(r"^#{2,4} [^\n]*\$", CORPS, re.M), "pas de formule dans un titre")
for f_ in formules:
    for nombre in re.findall(r"(?<![\d,{}\\])\d{4,}(?![\d])", f_):
        ok(False, f"nombre de 4 chiffres ou plus sans espace fine : {nombre} dans « {f_[:50]} »")

# exemples de la FAQ : justes, et absents des exercices
faq = " ".join(r_ for _, r_ in INFO["faq"])
ok(5 <= len(INFO["faq"]) <= 6 and "$" not in faq and "\\" not in faq, "FAQ : 5 à 6 questions, sans LaTeX")
relations_texte(faq, "FAQ", "FAQ")
ok(texte_stats["FAQ"] >= 16, f"calculs de la FAQ lus : {texte_stats}")
REP = [r_ for _, r_ in INFO["faq"]]
GABARITS = [
    r"On compare d’abord les parties entières\. Si elles sont égales, on compare les chiffres des dixièmes, puis ceux des centièmes, et ainsi de suite\. Par exemple, (\d+,\d+) > (\d+,\d+), "
    r"car (\d) dixièmes, c’est plus que (\d) dixièmes\. On peut aussi écrire \1 = (\d+,\d+) et comparer (\d+) centièmes à (\d+) centièmes\.",
    r"On regarde le chiffre des centièmes\. S’il vaut 0, 1, 2, 3 ou 4, on garde le chiffre des dixièmes : l’arrondi au dixième de (\d+,\d+) est (\d+,\d)\. S’il vaut 5, 6, 7, 8 ou 9, "
    r"on ajoute 1 au chiffre des dixièmes : l’arrondi au dixième de (\d+,\d+) est (\d+,\d)\.",
    r"Chaque chiffre prend une valeur 10, 100 ou 1 000 fois plus grande : il avance de 1, 2 ou 3 rangs vers la gauche dans le tableau de numération, et on complète par des zéros si besoin\. "
    r"Par exemple, (\d+,\d+) × 10 = (\d+,\d+) et \1 × 100 = (\d+) ; de même, (\d+,\d+) × 100 = (\d+)\.",
    r"On multiplie les deux nombres sans tenir compte des virgules, puis on place la virgule : le produit a autant de chiffres après la virgule que les deux facteurs ensemble\. "
    r"Par exemple, (\d+) × (\d+) = (\d+), donc (\d+,\d+) × (\d+,\d+) = (\d+,\d+), avec (\d) \+ (\d) = (\d) chiffres après la virgule\. L’ordre de grandeur, (\d+) × (\d+) = (\d+), "
    r"confirme la place de la virgule\.",
    r"Dans (\d+,\d+), le chiffre des dixièmes est (\d) : c’est le premier chiffre après la virgule\. Le nombre de dixièmes est (\d+), car \1 contient \3 dixièmes entiers : "
    r"\3 × 0,1 = (\d+,\d+), et il reste (\d) centièmes\.",
    r"On cherche les deux nombres les plus proches, l’un plus petit et l’autre plus grand, avec le nombre de chiffres demandé après la virgule\. Pour (\d+,\d+) : à l’unité, (\d+) < \1 < (\d+) ; "
    r"au dixième, (\d+,\d) < \1 < (\d+,\d) ; au centième, (\d+,\d\d) < \1 < (\d+,\d\d)\.",
]
ok(len(REP) == len(GABARITS), "FAQ : 6 réponses")
lu = [re.fullmatch(g_, r_) for g_, r_ in zip(GABARITS, REP)]
for k_, m_ in enumerate(lu):
    ok(m_ is not None, f"FAQ : réponse {k_ + 1} hors gabarit (nombre ou texte changé) : {REP[k_][:90]}…")
fq = lambda s: F(s.replace(",", "."))  # noqa: E731
if all(lu):
    a, b, ta_, tb_, a2, ca_, cb_ = lu[0].groups()
    a, b, a2 = fq(a), fq(b), fq(a2)
    ok(a > b and floor(a) == floor(b) and ch(a, -1) == int(ta_) and ch(b, -1) == int(tb_) and int(ta_) > int(tb_) and dec(a, 2) == dec(a2, 2) == lu[0].group(5)
       and int(ca_) == a * 100 - floor(a) * 100 and int(cb_) == b * 100 - floor(b) * 100 and ndec(a) < ndec(b), "FAQ 1 : comparaison")
    x1, r1, x2, r2 = (fq(g) for g in lu[1].groups())
    ok(ch(x1, -2) < 5 and arrondi(x1) == r1 and ch(x2, -2) >= 5 and arrondi(x2) == r2 and ndec(x1) == ndec(x2) == 2, "FAQ 2 : arrondis")
    x, x10, x100, y, y100 = (fq(g) for g in lu[2].groups())
    ok(x * 10 == x10 and x * 100 == x100 and y * 100 == y100 and ndec(y) == 1 and y100 % 10 == 0, "FAQ 3 : × 10 et × 100, avec un zéro à compléter")
    g4 = lu[3].groups()
    p, q_, pq, a4, b4, ab4 = int(g4[0]), int(g4[1]), int(g4[2]), fq(g4[3]), fq(g4[4]), fq(g4[5])
    ok(p * q_ == pq and a4 * 10 ** ndec(a4) == p and b4 * 10 ** ndec(b4) == q_ and a4 * b4 == ab4 and (int(g4[6]), int(g4[7]), int(g4[8])) == (ndec(a4), ndec(b4), ndec(a4) + ndec(b4))
       and ndec(ab4) == ndec(a4) + ndec(b4) and int(g4[9]) == floor(a4 + F(1, 2)) and int(g4[10]) == floor(b4 + F(1, 2)) and int(g4[9]) * int(g4[10]) == int(g4[11]), "FAQ 4 : produit")
    x5, c5, n5, y5, r5 = lu[4].groups()
    x5 = fq(x5)
    ok(ch(x5, -1) == int(c5) and floor(x5 * 10) == int(n5) and int(n5) != int(c5) and fq(y5) == F(int(n5), 10) and x5 - fq(y5) == F(int(r5), 100), "FAQ 5 : chiffre et nombre de dixièmes")
    g6 = lu[5].groups()
    x6 = fq(g6[0])
    ok(fq(g6[1]) == floor(x6) and fq(g6[2]) == floor(x6) + 1 and fq(g6[3]) == F(floor(x6 * 10), 10) and fq(g6[4]) == F(floor(x6 * 10) + 1, 10)
       and fq(g6[5]) == F(floor(x6 * 100), 100) and fq(g6[6]) == F(floor(x6 * 100) + 1, 100) and ndec(x6) == 3, "FAQ 6 : encadrements")
for deja in ("7{,}8", "7{,}65", "9{,}52", "9{,}57", "2{,}36", r"0{,}7 \times", r"2{,}5 \times 1{,}3", "14{,}26", "5{,}734"):
    ok(not re.search(r"(?<![\d,}])" + re.escape(deja), CORPS), f"exemple de la FAQ repris dans les exercices : {deja}")
# contextes et exemples : pas déjà dans les pages liées, ni dans les chapitres de 6e de la plateforme
CHANTIER = FRONT / "cours" / "format_v1" / "chantier" / "6e"
autres = [(chemin, (FRONT / "contenu" / chemin / "formulaire.md").read_text(encoding="utf-8")) for chemin in INFO["liees"]]
for dossier, fichiers in (("129_entiers-et-decimaux", ("exercices.txt", "cours_132.txt", "fiche_198.txt")),
                          ("130_reperer-comparer-et-arrondir", ("exercices.txt", "cours_133.txt", "fiche_200.txt")),
                          ("131_calculer-avec-les-decimaux", ("exercices.txt", "cours_134.txt", "fiche_201.txt"))):
    for n_ in fichiers:
        p_ = CHANTIER / dossier / n_
        ok(p_.exists(), f"chapitre de la plateforme introuvable : {dossier}/{n_}")
        if p_.exists():
            autres.append((f"chapitre 6e {dossier}/{n_}", p_.read_text(encoding="utf-8")))
for chemin, autre in autres:
    for propre in ("citrouille", "bougie", "orientation", "balise", "paillette", "ravitaillement", "Anis", "Basile", "Coline", "Dario", "Elsa", "Maël",
                   d(N), dec(N), d(E_), dec(E_), fp(an, ad), rf"\frac{{{an}}}{{{ad}}}", fp(bn, bd), rf"\frac{{{bn}}}{{{bd}}}", d(PAIL), d(PROD), dec(PROD), rf"{d(TOT)} \div {NB}", d(L), dec(L)):
        ok(propre not in autre, f"contexte ou exemple déjà présent dans {chemin} : {propre}")

# phrases sans calcul propre, mais dont les nombres viennent des données
for phrase, quoi in (
        (r"Pour **comparer** deux nombres décimaux, on compare les parties entières, puis les chiffres rang par rang : dixièmes, centièmes, millièmes.", "rappel : comparer"),
        (rf"Placer sur la demi-droite les points $A$, $B$, $C$ et $D$ qui représentent les masses d’Anis, de Basile, de Coline et de Dario", "Ex2 Q2 énoncé"),
        (rf"Calculer la longueur totale du parcours.", "Ex4 Q1 énoncé")):
    ecrit(phrase, quoi)
non_couvertes = []
for m_ in re.finditer(r"\$[^$\n]+\$", CORPS):
    if re.search(r"\d", m_.group(0)) and not any(a_ <= m_.start() and m_.end() <= b_ for a_, b_ in COUVERT):
        non_couvertes.append(CORPS[max(0, m_.start() - 40):m_.end() + 10].replace("\n", " ⏎ "))
ok(not non_couvertes, f"{len(non_couvertes)} formule(s) chiffrée(s) contrôlée(s) par aucune phrase : " + " | ".join(non_couvertes[:12]))

print(f"{controles} contrôles ({stats['egalites']} égalités, {stats['comparaisons']} comparaisons, dont {fig_rel} dans les schémas ; "
      f"{sum(texte_stats.values())} calculs en texte), {len(erreurs)} erreur(s)")
for e_ in erreurs[:40]:
    print("  ✗", e_)
sys.exit(1 if erreurs else 0)
