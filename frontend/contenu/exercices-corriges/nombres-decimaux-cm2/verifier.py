# -*- coding: utf-8 -*-
"""Vérification de la page « Exercices corrigés sur les nombres décimaux : CM2 ».

    python -X utf8 -B contenu/exercices-corriges/nombres-decimaux-cm2/verifier.py

1. Chaque relation écrite dans la page ou dans un schéma (égalités et
   comparaisons, avec des fractions \\dfrac et des nombres décimaux) est
   recalculée en nombres exacts.
2. Les données sont lues dans les énoncés (les nombres dictés sont relus en
   lettres) ; chaque réponse est recalculée à partir d'elles seules ; chaque
   phrase de méthode, d'étape, de résultat et d'erreur fréquente est refaite
   avec ces valeurs, puis cherchée dans la page.
3. Les schémas sont relus dans le TikZ : tableaux de numération et opérations
   posées chiffre par chiffre (virgule sous virgule, retenues recalculées,
   division refaite), droites graduées régulières et points à l'échelle,
   parcours à l'échelle des distances ; les schémas des énoncés ne donnent pas
   les réponses.
4. Référencement et forme de la page (CM2 : 3 exercices de 3 questions,
   consigne du 10/12/2026 ; le dernier est une « Synthèse », jamais « brevet »).

NDCM2_TEXTE et NDCM2_FIGURES (variables d'environnement) : autre formulaire.md,
ou autre dossier de figures, à vérifier, pour les tests de mutation.
"""
import json
import os
import re
import sys
from fractions import Fraction as F
from math import floor
from pathlib import Path

ICI = Path(__file__).resolve().parent
FRONT = ICI.parents[2]
SOURCE = Path(os.environ.get("NDCM2_TEXTE", ICI / "formulaire.md"))
TEXTE = SOURCE.read_text(encoding="utf-8")
INFO = json.loads(TEXTE.split("---")[1])
CORPS = TEXTE.split("<!-- optitab:1 -->", 1)[1]
SLUG = "exercices-corriges/nombres-decimaux-cm2"
erreurs = []
controles = 0


def ok(cond, quoi):
    global controles
    controles += 1
    if not cond:
        erreurs.append(quoi)


COUVERT = []


def arret_si(cond, quoi):
    """Données de l’énoncé illisibles : la suite n’aurait pas de sens, on s’arrête proprement."""
    if cond:
        print(f"{controles} contrôles : {quoi}, vérification arrêtée ; {len(erreurs)} erreur(s)")
        for e_ in erreurs[:40]:
            print("  ✗", e_)
        sys.exit(1)


def ecrit(fragment, quoi):
    """Le fragment doit être dans la page ; chaque endroit où il se trouve est « couvert »."""
    ok(fragment in CORPS, f"absent de la page : {quoi} ({fragment})")
    i = CORPS.find(fragment)
    while i >= 0 and fragment:
        COUVERT.append((i, i + len(fragment)))
        i = CORPS.find(fragment, i + 1)


def lire(motif, quoi):
    m_ = re.search(motif, CORPS)
    ok(m_ is not None, f"donnée illisible dans la page : {quoi}")
    if m_ is None:
        return None
    COUVERT.append(m_.span())
    return m_.groups()


sys.path.insert(0, os.environ.get("NDCM2_FIGURES", str(ICI / "figures")))
import figures as FIG  # noqa: E402

MOINS = "\u2212"


# ---------------------------------------------------------------- Écriture et lecture des nombres
def dec(q, mini=0):
    """Écriture décimale exacte, texte simple : 3,028 ; au moins `mini` décimales."""
    q = F(q)
    e, r_ = divmod(q.numerator, q.denominator)
    s = ""
    while r_ or len(s) < mini:
        r_ *= 10
        c, r_ = divmod(r_, q.denominator)
        s += str(c)
        if len(s) > 8:
            return "?"
    return str(e) + ("," + s if s else "")


def d(q, mini=0):
    """Écriture LaTeX : 3{,}028 ; 1\\,000 (espace fine dès 4 chiffres)."""
    ent, _, s = dec(q, mini).partition(",")
    if len(ent) >= 4:
        ent = re.sub(r"(?<=\d)(?=(?:\d{3})+$)", r"\\,", ent)
    return ent + ("{,}" + s if s else "")


def tg(q, mini=0):
    """Écriture des légendes des schémas (police du site) : 3,028."""
    return d(q, mini).replace("{,}", ",")


def fp(a, b):
    return rf"\dfrac{{{a}}}{{{b}}}"


def ch(q, r):
    """Chiffre de rang r de q (0 = unités, -1 = dixièmes…)."""
    return floor(F(q) * F(10) ** (-r)) % 10


def ndec(q):
    return len(dec(q).partition(",")[2])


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
    c, r_ = divmod(n, 100)
    tete = "cent" if c == 1 else u[c] + "-cent" + ("s" if r_ == 0 else "")
    return tete + ("-" + lettres(r_) if r_ else "")


EN_CHIFFRES = {lettres(n): n for n in range(1000)}
RANG_MOT = {"dixièmes": 10, "centièmes": 100, "millièmes": 1000, "dixième": 10, "centième": 100, "millième": 1000}


def cap(s):
    return s[:1].upper() + s[1:]


def nombre_dicte(mots):
    """« trois unités et vingt-huit millièmes » → 3,028 ; None si illisible."""
    m_ = re.fullmatch(r"(?:([\w-]+) unités et )?([\w-]+) (\w+)", mots)
    if not m_ or m_.group(3) not in RANG_MOT:
        return None
    e_ = EN_CHIFFRES.get(m_.group(1), None) if m_.group(1) else 0
    n_ = EN_CHIFFRES.get(m_.group(2))
    if e_ is None or n_ is None or n_ >= RANG_MOT[m_.group(3)]:
        return None
    return e_ + F(n_, RANG_MOT[m_.group(3)])


def accolade_fin(s, j):
    prof = 0
    for i in range(j, len(s)):
        prof += {"{": 1, "}": -1}.get(s[i], 0)
        if prof == 0:
            return i
    raise ValueError(s)


def dfrac(s):
    while "\\dfrac" in s:
        i = s.index("\\dfrac")
        j = i + len("\\dfrac")
        if j >= len(s) or s[j] != "{":
            return None
        f1 = accolade_fin(s, j)
        if f1 + 1 >= len(s) or s[f1 + 1] != "{":
            return None
        f2_ = accolade_fin(s, f1 + 1)
        s = s[:i] + f"(({s[j + 1:f1]})/({s[f2_ - (f2_ - f1 - 2):f2_]}))" + s[f2_ + 1:]
    return s


def valeur(s):
    """Valeur exacte (Fraction) d'une expression numérique LaTeX, ou None."""
    s = s.strip()
    if not s:
        return None
    s = re.sub(r"(\d)\\,(\d{3})(?!\d)", r"\1\2", s)
    s = re.sub(r"(\d)\\,(\d{3})(?!\d)", r"\1\2", s)
    s = s.replace("{,}", ".").replace("\\times", "*").replace("\\div", "/")
    s = dfrac(s)
    if s is None or re.search(r"[A-Za-z\\_'\[\];:€]", s):
        return None
    s = s.replace("{", "(").replace("}", ")")
    s = re.sub(r"(\d+\.\d+|\d+)", r"F('\1')", s)
    try:
        return F(eval(s, {"F": F, "__builtins__": {}}))
    except Exception:
        return None


DEC = r"(\d+(?:\{,\}\d+)?)"


def nb(s):
    return F(s.replace("{,}", ".").replace(",", "."))


# ======================================================================= Exercice 1 : dictée de nombres
ecrit("Pendant la dictée de nombres, l’enseignante lit trois nombres :", "Ex1 énoncé")
DICTE = []
for mm in re.finditer(r"^- \$([A-Z])\$ : ([\w\- ]+?)(?: ;|\.)$", CORPS, re.M):
    DICTE.append((mm.group(1), mm.group(2), nombre_dicte(mm.group(2))))
    COUVERT.append(mm.span())
arret_si([x[0] for x in DICTE] != ["A", "B", "C"] or any(x[2] is None for x in DICTE), f"nombres dictés illisibles {DICTE}")
A, B, C = (x[2] for x in DICTE)
MOTS = {x[0]: x[1] for x in DICTE}
ok(tuple((lt, mots, v) for lt, mots, v in DICTE) == tuple(FIG.EX1), "schémas : nombres dictés")
lire(r"1\. Écrire les nombres \$A\$, \$B\$ et \$C\$ en chiffres\.", "Ex1 Q1")
lire(r"2\. Dans le nombre \$B\$, que vaut chacun des chiffres écrits après la virgule \? Peut-on effacer son chiffre \$0\$ \?", "Ex1 Q2")
lire(r"3\. Décomposer \$B\$ et \$C\$ avec des fractions décimales, puis écrire chacun avec une seule fraction\.", "Ex1 Q3")
eA, eB = int(A), int(B)
tA = int((A - eA) * 10)
mB = int((B - eB) * 1000)
nC = int(C * 1000)
c2, c3 = ch(B, -2), ch(B, -3)
FAUX_B = eB + F(mB, 100)
ok(ndec(A) == 1 and MOTS["A"] == f"{lettres(eA)} unités et {lettres(tA)} dixièmes", "Ex1 : A en unités et dixièmes")
ok(ndec(B) == 3 and 10 <= mB < 100 and ch(B, -1) == 0 and MOTS["B"] == f"{lettres(eB)} unités et {lettres(mB)} millièmes", "Ex1 : B, des millièmes à deux chiffres (un 0 aux dixièmes)")
ok(C < 1 and ndec(C) == 3 and ch(C, -2) == 0 and 100 <= nC and MOTS["C"] == f"{lettres(nC)} millièmes", "Ex1 : C, des millièmes sans unité, 0 aux centièmes")
ok(A * 10 % 10 != 0 and c2 > 0 and c3 > 0, "Ex1 : chiffres non nuls attendus par les phrases")
for phrase, quoi in (
        (r"Le dernier mot donne le rang du dernier chiffre : avec des dixièmes, il y a $1$ chiffre après la virgule ; avec des centièmes, $2$ ; avec des millièmes, $3$.", "Ex1 Q1 méthode"),
        (rf"{cap(lettres(eA))} unités et {lettres(tA)} dixièmes : ${eA}$ avant la virgule et ${tA}$ au rang des dixièmes, donc $A = {d(A)}$. {cap(lettres(nC))} millièmes : "
         rf"il n’y a aucune unité et ${nC}$ millièmes prennent $3$ chiffres après la virgule, donc $C = {d(C)}$.", "Ex1 Q1 étape 1"),
        (rf"{cap(lettres(mB))} millièmes s’écrivent avec $3$ chiffres après la virgule : ${fp(mB, d(1000))} = {d(F(mB, 1000))}$. Le ${c3}$ est au rang des millièmes "
         rf"et un $0$ occupe le rang des dixièmes, donc $B = {d(B)}$.", "Ex1 Q1 étape 2"),
        (rf"$A = {d(A)}$ ; $B = {d(B)}$ ; $C = {d(C)}$.", "Ex1 Q1 résultat"),
        (rf"Écrire « ${d(FAUX_B)}$ » pour $B$. Or ${d(FAUX_B)}$, ce sont ${eB}$ unités et ${mB}$ centièmes, et ${d(FAUX_B)} = {d(FAUX_B, 3)}$ : les millièmes demandent $3$ chiffres après "
         rf"la virgule, $B = {d(B)}$.", "Ex1 Q1 erreur"),
        (r"Après la virgule, on lit les rangs de gauche à droite : dixièmes, centièmes, millièmes. Chaque rang vaut $10$ fois moins que celui de sa gauche.", "Ex1 Q2 méthode"),
        (rf"Dans ${d(B)}$ : le $0$ est au rang des dixièmes, le ${c2}$ vaut ${c2}$ centièmes, ${fp(c2, 100)} = {d(F(c2, 100))}$, et le ${c3}$ vaut ${c3}$ millièmes, "
         rf"${fp(c3, d(1000))} = {d(F(c3, 1000))}$.", "Ex1 Q2 étape 1"),
        (rf"Si on efface ce $0$, le ${c2}$ passe au rang des dixièmes et l’on obtient ${d(FAUX_B)}$, un autre nombre : ${d(B)} < {d(FAUX_B)}$. Seul un $0$ écrit tout à la fin "
         rf"de la partie décimale est inutile, comme dans ${d(A)} = {d(A, 2)}$.", "Ex1 Q2 étape 2"),
        (rf"Dans $B = {d(B)}$, le ${c2}$ vaut ${c2}$ centièmes et le ${c3}$ vaut ${c3}$ millièmes. Le $0$ des dixièmes ne peut pas être effacé.", "Ex1 Q2 résultat"),
        (rf"Croire que tous les zéros d’un nombre décimal sont inutiles et effacer celui de ${d(B)}$ : on écrit alors « ${d(FAUX_B)}$ », un nombre plus grand, car "
         rf"${d(FAUX_B)} - {d(B)} = {d(FAUX_B - B)}$.", "Ex1 Q2 erreur"),
        (r"On écrit chaque chiffre de la partie décimale qui n’est pas $0$ avec la fraction de son rang. Pour une seule fraction, on compte tout le nombre en millièmes.", "Ex1 Q3 méthode"),
        (rf"${d(B)} = {eB} + {fp(c2, 100)} + {fp(c3, d(1000))}$ et ${d(C)} = {fp(ch(C, -1), 10)} + {fp(ch(C, -3), d(1000))}$.", "Ex1 Q3 étape 1"),
        (rf"Une unité, ce sont ${d(1000)}$ millièmes, donc ${eB}$ unités font ${d(eB * 1000)}$ millièmes : ${d(B)} = {fp(d(B * 1000), d(1000))}$. "
         rf"De même, ${d(C)} = {fp(d(C * 1000), d(1000))}$.", "Ex1 Q3 étape 2"),
        (rf"$B = {eB} + {fp(c2, 100)} + {fp(c3, d(1000))} = {fp(d(B * 1000), d(1000))}$ et $C = {fp(ch(C, -1), 10)} + {fp(ch(C, -3), d(1000))} = {fp(d(C * 1000), d(1000))}$.",
         "Ex1 Q3 résultat"),
        (rf"Oublier les unités et écrire « ${fp(mB, d(1000))}$ » pour $B$. Or ${fp(mB, d(1000))} = {d(F(mB, 1000))}$ : il manque les ${eB}$ unités, et "
         rf"${eB} + {d(F(mB, 1000))} = {d(B)}$.", "Ex1 Q3 erreur")):
    ecrit(phrase, quoi)
ok(eB > 1 and ch(C, -1) > 0 and ch(C, -3) > 0, "Ex1 : formes des phrases (pluriels, chiffres non nuls de C)")

# ======================================================================= Exercice 2 : course d'escargots
ecrit("À la fête de l’école, quatre escargots font la course. Au bout de vingt minutes, on mesure la distance parcourue par chacun, en mètres :", "Ex2 énoncé")
ESC = []
for mm in re.finditer(r"^- (\w+) : \$" + DEC + r"\$ m(?: ;|\.)$", CORPS, re.M):
    ESC.append((mm.group(1), nb(mm.group(2))))
    COUVERT.append(mm.span())
arret_si(len(ESC) != 4, f"distances des escargots illisibles {ESC}")
V = dict(ESC)
NOMS = [n for n, _ in ESC]
ok(tuple(ESC) == tuple(FIG.EX2), "schémas : distances des escargots")
lire(r"1\. Ranger les quatre distances dans l’ordre croissant\. Quel escargot a gagné \?", "Ex2 Q1")
g = lire(r"2\. Encadrer la distance de (\w+) entre deux nombres qui se suivent, écrits avec deux chiffres après la virgule\. Praline, un cinquième escargot, a parcouru plus que (\w+) "
         r"mais moins que (\w+) : proposer une distance possible\.", "Ex2 Q2")
arret_si(g is None or g[0] not in V or g[1] not in V or g[2] not in V, "escargots de la question 2 illisibles")
CA, BI = g[2], g[1]
ok(g[0] == CA and V[BI] < V[CA], "Ex2 Q2 : Praline entre Biscotte et Caramel, encadrement de Caramel")
g = lire(r"3\. Le juge arrondit chaque distance au dixième de mètre\. Écrire les quatre arrondis\. Peut-on encore départager (\w+) et (\w+) \?", "Ex2 Q3")
ok(g is not None and set(g) == {BI, CA}, "Ex2 Q3 : mêmes escargots qu’à la question 2")
ordre = sorted(NOMS, key=lambda n: V[n])
TU, NO = ordre[-1], ordre[0]
E2 = {int(V[n]) for n in NOMS}
ok(len(E2) == 1 and all(ndec(V[n]) <= 3 for n in NOMS), "Ex2 : même partie entière, au plus des millièmes")
E2 = E2.pop()
dix = {n: ch(V[n], -1) for n in NOMS}
autres = [n for n in NOMS if n != NO]
ok(len({dix[n] for n in autres}) == 1 and dix[NO] < dix[autres[0]], "Ex2 : le plus petit se voit aux dixièmes")
cen = {n: ch(V[n], -2) for n in NOMS}
deux = [n for n in autres if n != TU]
ok(len({cen[n] for n in deux}) == 1 and cen[TU] > cen[deux[0]] and deux == [CA, BI] and ch(V[CA], -3) > ch(V[BI], -3), "Ex2 : Turbo se voit aux centièmes, Caramel aux millièmes")
completes = [n for n in NOMS if ndec(V[n]) < 3]
for phrase, quoi in (
        (r"On écrit les quatre nombres avec $3$ chiffres après la virgule, en ajoutant des zéros à la fin, puis on compare rang par rang : unités, dixièmes, centièmes, millièmes.", "Ex2 Q1 méthode"),
        (" et ".join(f"${d(V[n])} = {d(V[n], 3)}$" for n in completes) + f". Les quatre parties entières valent ${E2}$ : on regarde les dixièmes.", "Ex2 Q1 étape 1"),
        (rf"{NO} a ${dix[NO]}$ dixième, les trois autres en ont ${dix[TU]}$ : ${d(V[NO])}$ est le plus petit. Aux centièmes, {TU} a ${cen[TU]}$, {CA} et {BI} ont ${cen[CA]}$. "
         rf"Aux millièmes, {CA} a ${ch(V[CA], -3)}$ et {BI} ${ch(V[BI], -3)}$.", "Ex2 Q1 étape 2"),
        ("$" + " < ".join(d(V[n]) for n in ordre) + "$ : " + ", ".join(ordre[:-1]) + f", puis {ordre[-1]}. {TU} a gagné la course.", "Ex2 Q1 résultat")):
    ecrit(phrase, quoi)
ok(dix[NO] <= 1, "Ex2 Q1 : « dixième » au singulier")
# le piège : la partie décimale de Caramel, lue comme un entier, dépasse celle de Turbo
pdC, pdT = int(dec(V[CA]).partition(",")[2]), int(dec(V[TU]).partition(",")[2])
ok(pdC > pdT and V[CA] < V[TU], "Ex2 Q1 : le piège existe (207 > 27)")
ecrit(rf"Classer {CA} devant {TU} parce que « ${pdC}$ » est plus grand que « ${pdT}$ ». On compare rang par rang : ${d(V[TU])} = {d(V[TU], 3)}$ et, aux centièmes, "
      rf"${cen[TU]} > {cen[CA]}$, donc ${d(V[TU])} > {d(V[CA])}$.", "Ex2 Q1 erreur")
BAS = F(floor(V[CA] * 100), 100)
HAUT = BAS + F(1, 100)
g = lire(r"Par exemple : \$" + DEC + r" < " + DEC + r" < " + DEC + r"\$\.", "Ex2 Q2 : distance de Praline")
PR = nb(g[1]) if g else F(-1)
ok(g is not None and nb(g[0]) == V[BI] and nb(g[2]) == V[CA] and V[BI] < PR < V[CA] and ndec(PR) == 3, "Ex2 Q2 : Praline entre Biscotte et Caramel")
ok(FIG.EX2_PRALINE == PR, "schémas : distance de Praline")
ENTRE = [V[BI] + F(k, 1000) for k in range(1, int((V[CA] - V[BI]) * 1000))]
for phrase, quoi in (
        (r"Deux nombres qui se suivent avec deux chiffres après la virgule sont séparés d’un centième. Pour intercaler, on écrit les nombres avec $3$ chiffres après la virgule : "
         r"entre eux, on trouve des millièmes.", "Ex2 Q2 méthode"),
        (rf"${d(V[CA])} = {d(BAS, 2)} + {d(V[CA] - BAS)}$, et ${d(V[CA] - BAS)} < 0{{,}}01$ : ${d(BAS, 2)} < {d(V[CA])} < {d(HAUT)}$.", "Ex2 Q2 étape 1"),
        (rf"${d(V[BI])} = {d(V[BI], 3)}$. Entre ${d(V[BI], 3)}$ et ${d(V[CA])}$ se trouvent " + ", ".join(f"${d(x)}$" for x in ENTRE[:-1]) + f" et ${d(ENTRE[-1])}$. "
         rf"Par exemple : ${d(V[BI])} < {d(PR)} < {d(V[CA])}$.", "Ex2 Q2 étape 2"),
        (rf"${d(BAS, 2)} < {d(V[CA])} < {d(HAUT)}$. Praline a pu parcourir ${d(PR)}$ m, ou toute autre distance comprise entre ${d(V[BI])}$ m et ${d(V[CA])}$ m.", "Ex2 Q2 résultat"),
        (rf"Croire qu’il n’existe aucun nombre entre ${d(V[BI])}$ et ${d(V[CA])}$, comme entre deux nombres entiers qui se suivent. En écrivant ${d(V[BI])} = {d(V[BI], 3)}$, "
         rf"on voit l’écart de ${int((V[CA] - V[BI]) * 1000)}$ millièmes : ${d(V[CA])} - {d(V[BI], 3)} = {d(V[CA] - V[BI])}$.", "Ex2 Q2 erreur")):
    ecrit(phrase, quoi)
ok(len(ENTRE) >= 2 and BAS == floor(V[BI] * 100) / F(100) and ndec(V[BI]) == 1, "Ex2 Q2 : Biscotte sur la borne basse, des millièmes entre les deux")


def arrondi_dixieme(v):
    """Arrondi au dixième par la valeur la plus proche (calcul direct, pas la règle des chiffres)."""
    return F(floor(v * 10 + F(1, 2)), 10)


AR = {n: arrondi_dixieme(V[n]) for n in NOMS}
ok(all(abs(V[n] * 100 % 10 - 5) > 0 or ndec(V[n]) > 2 for n in NOMS), "Ex2 Q3 : aucun cas « au milieu »")
ok([n for n in NOMS if list(AR.values()).count(AR[n]) > 1] == [CA, BI], "Ex2 Q3 : seuls Caramel et Biscotte ont le même arrondi")
haut_ = [n for n in NOMS if cen[n] >= 5]
ok(haut_ == [TU, NO], "Ex2 Q3 : Turbo et Noisette s’arrondissent au-dessus")


def phrase_arrondi(n):
    lo = F(floor(V[n] * 10), 10)
    return rf"${d(lo)} < {d(V[n])} < {d(lo + F(1, 10))}$ et le chiffre des centièmes de ${d(V[n])}$ est ${cen[n]}$ : l’arrondi est ${d(AR[n])}$."


lo_t = F(floor(V[TU] * 10), 10)
for phrase, quoi in (
        (r"Pour arrondir au dixième, on regarde le chiffre des centièmes : s’il vaut $0$, $1$, $2$, $3$ ou $4$, on garde le chiffre des dixièmes ; s’il vaut $5$, $6$, $7$, $8$ ou $9$, "
         r"on ajoute un dixième.", "Ex2 Q3 méthode"),
        (phrase_arrondi(TU) + " " + phrase_arrondi(NO), "Ex2 Q3 étape 1"),
        (phrase_arrondi(CA) + f" {BI} a parcouru ${d(V[BI])}$ m, un nombre de dixièmes : son arrondi est ${d(AR[BI])}$.", "Ex2 Q3 étape 2"),
        (", ".join(f"{n} ${d(AR[n])}$ m" for n in NOMS[:-1]) + f" et {NOMS[-1]} ${d(AR[NOMS[-1]])}$ m. Avec les arrondis, {BI} et {CA} sont à égalité : seules les distances "
         rf"exactes les départagent, ${d(V[CA])} > {d(V[BI])}$.", "Ex2 Q3 résultat"),
        (rf"Couper le nombre après les dixièmes et écrire « ${d(lo_t)}$ » pour {TU}. ${d(V[TU])}$ est plus près de ${d(AR[TU])}$ que de ${d(lo_t)}$ : "
         rf"${d(AR[TU])} - {d(V[TU])} = {d(AR[TU] - V[TU])}$ et ${d(V[TU])} - {d(lo_t)} = {d(V[TU] - lo_t)}$.", "Ex2 Q3 erreur")):
    ecrit(phrase, quoi)
ok(AR[TU] > lo_t and AR[BI] == V[BI], "Ex2 Q3 : formes des phrases")

# ======================================================================= Exercice 3 : sortie à vélo
g = lire(r"La classe part en sortie à vélo pendant trois jours\. Les étapes mesurent \$" + DEC + r"\$ km le lundi, \$" + DEC + r"\$ km le mardi et \$" + DEC + r"\$ km le mercredi\.",
         "Ex3 énoncé")
arret_si(g is None, "énoncé de l’exercice 3 illisible")
ETAPES = [nb(x) for x in g]
e1, e2, e3 = ETAPES
lire(r"1\. Quelle distance la classe parcourt-elle en tout \? Commencer par calculer un ordre de grandeur\.", "Ex3 Q1")
g = lire(r"2\. Le défi de la classe est de parcourir \$(\d+)\$ km en tout\. Combien de kilomètres manque-t-il \?", "Ex3 Q2")
DEFI = int(g[0]) if g else 0
g = lire(r"3\. Le mercredi, le moniteur partage l’étape en \$(\d+)\$ tronçons de même longueur, avec une pause à la fin de chacun\. Quelle est la longueur d’un tronçon \?", "Ex3 Q3")
NT = int(g[0]) if g else 1
ok([km for _, km in FIG.EX3_ETAPES] == ETAPES and [j for j, _ in FIG.EX3_ETAPES] == ["lundi", "mardi", "mercredi"] and FIG.EX3_DEFI == DEFI and FIG.EX3_TRONCONS == NT,
   "schémas : étapes, défi et tronçons")
TOT = sum(ETAPES)
OG = [floor(x + F(1, 2)) for x in ETAPES]
og = sum(OG)
ND = max(ndec(x) for x in ETAPES)
FAUX1 = F(sum(int(x * 10 ** ndec(x)) for x in ETAPES), 10 ** ND)
COL = [ch(x, -2) for x in ETAPES]
peu = min(ETAPES, key=ndec)
ok(abs(TOT - og) < 1 and sum(ch(x, -3) for x in ETAPES) < 10 and sum(COL) >= 10, "Ex3 Q1 : ordre de grandeur proche, retenue aux centièmes seulement depuis eux")
for phrase, quoi in (
        (r"On calcule d’abord un ordre de grandeur avec des nombres entiers proches. Puis on pose l’addition en alignant les virgules, et on complète par des zéros.", "Ex3 Q1 méthode"),
        (rf"${d(e1)}$ est proche de ${OG[0]}$, ${d(e2)}$ de ${OG[1]}$ et ${d(e3)}$ de ${OG[2]}$ : ${OG[0]} + {OG[1]} + {OG[2]} = {og}$.", "Ex3 Q1 étape 1"),
        (rf"Virgule sous virgule : ${d(e1, 3)} + {d(e2, 3)} + {d(e3, 3)} = {d(TOT)}$. Aux centièmes, ${COL[0]} + {COL[1]} + {COL[2]} = {sum(COL)}$ : on écrit ${sum(COL) % 10}$ "
         rf"et on retient ${sum(COL) // 10}$ dixième.", "Ex3 Q1 étape 2"),
        (rf"La classe parcourt ${d(TOT)}$ km en tout, un résultat proche de l’ordre de grandeur, ${og}$ km.", "Ex3 Q1 résultat"),
        (rf"Aligner les nombres à droite, comme des nombres entiers, et trouver « ${d(FAUX1)}$ » km. L’ordre de grandeur, ${og}$ km, montre l’erreur : il faut aligner les virgules "
         rf"et écrire ${d(peu)} = {d(peu, 3)}$.", "Ex3 Q1 erreur")):
    ecrit(phrase, quoi)
ok(ndec(TOT) == 3 and abs(FAUX1 - og) > 10, "Ex3 Q1 : l’erreur se voit à l’ordre de grandeur")
E3 = floor(TOT) + 1
MANQUE = DEFI - TOT
mil = int((TOT - floor(TOT)) * 1000)
FAUX2 = DEFI - floor(TOT) + (TOT - floor(TOT))
for phrase, quoi in (
        (rf"On cherche ce qu’il faut ajouter à ${d(TOT)}$ pour atteindre ${DEFI}$ : on avance par sauts, d’abord jusqu’au nombre entier suivant, ${E3}$, puis jusqu’à ${DEFI}$.", "Ex3 Q2 méthode"),
        (rf"De ${d(TOT)}$ à ${E3}$ : ${d(E3 - TOT)}$, car ${mil} + {1000 - mil} = {d(1000)}$ millièmes. De ${E3}$ à ${DEFI}$ : ${DEFI - E3}$. En tout, "
         rf"${d(E3 - TOT)} + {DEFI - E3} = {d(MANQUE)}$.", "Ex3 Q2 étape 1"),
        (rf"${d(TOT)} + {d(MANQUE)} = {DEFI}$ : c’est aussi le résultat de la soustraction ${DEFI} - {d(TOT)}$.", "Ex3 Q2 étape 2"),
        (rf"Il manque ${d(MANQUE)}$ km pour atteindre ${DEFI}$ km.", "Ex3 Q2 résultat"),
        (rf"Calculer ${DEFI} - {floor(TOT)} = {DEFI - floor(TOT)}$ et recopier la partie décimale : « ${d(FAUX2)}$ » km. La vérification montre l’erreur : "
         rf"${d(TOT)} + {d(FAUX2)} = {d(TOT + FAUX2)}$, pas ${DEFI}$.", "Ex3 Q2 erreur")):
    ecrit(phrase, quoi)
ok(TOT < DEFI and DEFI - E3 > 1 and 100 <= mil, "Ex3 Q2 : forme des sauts")
QT = e3 / NT


def division_posee(dividende, diviseur):
    """Division posée chiffre par chiffre : lignes [(nombre, rang du dernier chiffre)], produits et restes alternés."""
    chiffres_ = [(r, ch(dividende, r)) for r in range(len(str(floor(dividende))) - 1, -ndec(dividende) - 1, -1)]
    cur, commence, lignes = 0, False, []
    for r, c in chiffres_:
        cur = cur * 10 + c
        if not commence and cur < diviseur:
            continue
        if commence:
            lignes.append((cur, r))
        commence = True
        qd, cur = divmod(cur, diviseur)
        lignes.append((qd * diviseur, r))
    lignes.append((cur, chiffres_[-1][0]))
    return lignes


LIGNES_DIV = division_posee(e3, NT)
PARTIELS = [floor(e3)] + [n for k, (n, _) in enumerate(LIGNES_DIV) if k % 2 == 1][:-1]
QR = [divmod(p, NT) for p in PARTIELS]
ok(QT.denominator in (1, 2, 4, 5, 8, 10, 20, 25, 40, 50, 100, 125, 200, 250, 500, 1000) and ndec(QT) == 3 and len(QR) == 4 and floor(e3) >= NT
   and all(r_ for _, r_ in QR[:3]) and QR[3][1] == 0 and LIGNES_DIV[-1][0] == 0, "Ex3 Q3 : division exacte en 4 étapes, restes non nuls sauf le dernier")
etape_div = (rf"${PARTIELS[0]} = {NT} \times {QR[0][0]} + {QR[0][1]}$ : on écrit ${QR[0][0]}$, il reste ${QR[0][1]}$ unités. On abaisse le ${ch(e3, -1)}$ des dixièmes et on écrit "
             rf"la virgule : ${PARTIELS[1]} = {NT} \times {QR[1][0]} + {QR[1][1]}$. Puis ${PARTIELS[2]} = {NT} \times {QR[2][0]} + {QR[2][1]}$ et ${PARTIELS[3]} = {NT} \times {QR[3][0]}$ : "
             rf"on écrit ${QR[2][0]}$, puis ${QR[3][0]}$.")
for phrase, quoi in (
        (rf"On partage ${d(e3)}$ km en ${NT}$ parts égales : on pose la division de ${d(e3)}$ par ${NT}$ et on écrit la virgule au quotient quand on abaisse le chiffre des dixièmes.", "Ex3 Q3 méthode"),
        (etape_div, "Ex3 Q3 étape 1"),
        (rf"${NT} \times {d(QT)} = {d(e3)}$ : on retrouve l’étape du mercredi.", "Ex3 Q3 étape 2"),
        (rf"Un tronçon mesure ${d(QT)}$ km.", "Ex3 Q3 résultat"),
        (rf"Oublier d’écrire la virgule au quotient et annoncer « ${d(QT * 1000)}$ » km. Un tronçon serait alors plus long que toute l’étape, car ${d(QT * 1000)} > {d(e3)}$.", "Ex3 Q3 erreur")):
    ecrit(phrase, quoi)
ok(QR[0][1] > 1 and [q for q, _ in QR] == [ch(QT, r) for r in (0, -1, -2, -3)], "Ex3 Q3 : chiffres du quotient")

# ======================================================================= 1. Chaque relation
OPS = r"(=|<|>)"
stats = {"egalites": 0, "comparaisons": 0, "affectations": 0}


def enonces(txt):
    sortie = []
    for r_ in re.findall(r"\$([^$]+)\$", txt):
        for morceau in re.split(r"\\qquad|\\quad", r_):
            sortie.append(" ".join(morceau.split()))
    return sortie


def relations(brut, ou):
    morceaux = re.split(OPS, brut)
    if len(morceaux) < 3:
        return
    membres, ops = [x.strip() for x in morceaux[0::2]], morceaux[1::2]
    if not all(membres):
        ok(False, f"{ou} : relation incomplète « {brut} »")
        return
    for i, op in enumerate(ops):
        a_, b_ = membres[i], membres[i + 1]
        if op == "=" and re.fullmatch(r"[A-Z]", a_) and valeur(b_) is not None:
            stats["affectations"] += 1
            continue
        va, vb = valeur(a_), valeur(b_)
        if va is None or vb is None:
            ok(False, f"{ou} : relation illisible « {brut} »")
            continue
        if op == "=":
            stats["egalites"] += 1
            ok(va == vb, f"{ou} : égalité fausse « {brut} » ({a_} ≠ {b_})")
        else:
            stats["comparaisons"] += 1
            ok({"<": va < vb, ">": va > vb}[op], f"{ou} : comparaison fausse « {brut} »")


parties = re.split(r"^## Exercice (\d+) :", CORPS, flags=re.M)
for i in range(1, len(parties), 2):
    for brut in enonces(parties[i + 1]):
        relations(brut, f"Ex{parties[i]}")
for brut in enonces(parties[0]):
    relations(brut, "introduction")
ok(stats["egalites"] >= 40 and stats["comparaisons"] >= 20 and stats["affectations"] >= 8, f"relations lues : {stats}")

# calculs en texte simple (FAQ, textes des images) : « 6,70 + 2,48 = 9,18 »
NBT = r"[+\u2212]?\d+(?:,\d+)?(?:/\d+)?"
MEMBRE = rf"{NBT}(?: [+\u2212×÷] {NBT})*"
CHAINE = rf"(?<![\w,./])(?<![\w)] [+\u2212×÷] ){MEMBRE}(?: (?:=|<|>) {MEMBRE})+(?![\w(/])(?!,\d)(?! [+\u2212×÷] [\w(])"
texte_stats = {"FAQ": 0, "images": 0, "schémas": 0}


def calcul_texte(e):
    e = e.replace(MOINS, "-").replace("×", "*").replace("÷", "/")
    e = re.sub(r"(\d),(\d)", r"\1.\2", e)
    if not re.fullmatch(r"[\d.()+\-*/ ]+", e):
        return None
    try:
        return F(eval(re.sub(r"(\d+\.\d+|\d+)", r"F('\1')", e), {"F": F, "__builtins__": {}}))
    except Exception:
        return None


def relations_texte(txt, ou, cle):
    for m_ in re.finditer(CHAINE, txt):
        brut = m_.group(0)
        morceaux = re.split(r" (=|<|>) ", brut)
        vals = [calcul_texte(x) for x in morceaux[0::2]]
        for k, op in enumerate(morceaux[1::2]):
            a_, b_ = vals[k], vals[k + 1]
            if a_ is None or b_ is None:
                ok(False, f"{ou} : calcul illisible « {brut} »")
                continue
            texte_stats[cle] += 1
            ok({"=": a_ == b_, "<": a_ < b_, ">": a_ > b_}[op], f"{ou} : calcul faux « {brut} »")


# ======================================================================= 3. Les schémas
N_ = list(FIG.FIGURES)
fig = dict(FIG.FIGURES)
NUM = r"(-?\d+\.\d{3})"
P2 = rf"\({NUM},{NUM}\)"


def textes(code_):
    res = []
    for m_ in re.finditer(r"(?:\]|\))\s*\{", code_):
        fin = accolade_fin(code_, m_.end() - 1)
        if code_[fin + 1:fin + 3].lstrip().startswith(";"):
            res.append(code_[m_.end():fin])
    return res


def proche(a, b, eps=0.0011):
    return abs(float(a) - float(b)) <= eps


def noeuds(code_):
    """(options, x, y, texte) de chaque \\node placé."""
    return [(o, float(x), float(y), t_) for o, x, y, t_ in re.findall(r"^\\node\[([^\]]*)\] at " + P2 + r" \{(.*)\};$", code_, re.M)]


def couleur(o):
    return re.search(r"text=([^,]+)", o).group(1)


def chiffres(code_, taille="13"):
    """Chiffres posés (anchor=base), d'une taille de police donnée : (x, y, chiffre, couleur)."""
    return [(x, y, t_, couleur(o)) for o, x, y, t_ in noeuds(code_) if "anchor=base," in o and "inner sep=0pt" in o and f"fontsize{{{taille}}}" in o and re.fullmatch(r"\d", t_)]


def virgules(code_):
    """Virgules dessinées : (x, ligne de base)."""
    return [(float(x), float(y) - 0.045) for x, y in re.findall(r"\\fill\[otRed\] " + P2 + r" circle \(0\.05\);", code_)]


def points(code_):
    return [(c, float(x), float(y)) for c, x, y in re.findall(r"\\fill\[([^\]]+)\] " + P2 + r" circle \(0\.065\);", code_)]


def cellules(code_):
    """Cellules de tableau : (fond, x1, y1, x2, y2)."""
    return [(f_, float(x1), float(y1), float(x2), float(y2)) for f_, x1, y1, x2, y2 in
            re.findall(r"\\filldraw\[fill=([^,\]]+), draw=otMuted!70, line width=0\.6pt\] " + P2 + " rectangle " + P2 + ";", code_)]


RANG = {"centaines": 2, "dizaines": 1, "unités": 0, "dixièmes": -1, "centièmes": -2, "millièmes": -3}


def tableau_lu(code_, quoi):
    """Tableau de numération relu : chaque chiffre dans la colonne de son en-tête → [(valeur, {rang: (chiffre, couleur)}, y)] de haut en bas."""
    tetes = [(x, RANG[t_]) for o, x, y, t_ in noeuds(code_) if t_ in RANG]
    xs = {r: x for x, r in tetes}
    ok(len(tetes) == len(xs) and all(proche(xs[r] - xs[r - 1], xs[max(xs)] - xs[max(xs) - 1]) for r in xs if r - 1 in xs), f"{quoi} : colonnes du tableau régulières")
    ok(sorted(xs, reverse=True) == [r for _, r in sorted(tetes)], f"{quoi} : colonnes rangées des dizaines aux millièmes")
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
    """Opération posée relue ligne par ligne : [{y, xs, s, nd, val, couls}] de haut en bas (nd = chiffres après la virgule)."""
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
    ok(len(vir) == sum(1 for li in res if li["nd"]), f"{quoi} : virgules en trop")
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
    return [(x, y, t_) for o, x, y, t_ in noeuds(code_) if "anchor=base," in o and "fontsize{13}" in o and re.fullmatch(r"\$[^$\d]*\$", t_)]


def axe(code_, y, quoi, pas, gros):
    """Droite graduée d'ordonnée y : graduations régulières, grandes graduations étiquetées ; renvoie la fonction abscisse → x (lue sur les étiquettes)."""
    traits_ = [(w_, float(x1), float(y1), float(y2)) for w_, x1, y1, x2, y2 in
               re.findall(r"\\draw\[otInk, line width=(0\.9|0\.5)pt\] " + P2 + " -- " + P2 + ";", code_) if x1 == x2 and proche((float(y1) + float(y2)) / 2, y)]
    tous = sorted(x for _, x, _, _ in traits_)
    grands = sorted(x for w_, x, _, _ in traits_ if w_ == "0.9")
    etq = sorted((x, nb(t_)) for o, x, yy, t_ in noeuds(code_) if "anchor=north," in o and "text=otInk," in o and proche(yy, y - 0.17) and re.fullmatch(r"\d+(?:,\d+)?", t_))
    ok(len(etq) >= 2 and [x for x, _ in etq] == grands, f"{quoi} : chaque grande graduation est étiquetée")
    if len(etq) < 2:
        return lambda v: -99.0
    (xa, va), (xb, vb) = etq[0], etq[-1]
    u = (xb - xa) / float(vb - va)
    X = lambda v: xa + float(F(v) - va) * u  # noqa: E731
    ok(all(proche(X(v), x) for x, v in etq), f"{quoi} : étiquettes régulières")
    n = (vb - va) / pas
    ok(n.denominator == 1 and len(tous) == n + 1 and all(proche(X(va + k * pas), x) for k, x in enumerate(tous)), f"{quoi} : {n + 1} graduations, une tous les {dec(pas)}")
    ok(all((F(v) - va) % gros == 0 for _, v in etq) and len(grands) == (vb - va) / gros + 1, f"{quoi} : une grande graduation tous les {dec(gros)}")
    return X


def fleches(code_):
    """Flèches droites : (couleur, x départ, y départ, x arrivée, y arrivée)."""
    return [(c, float(a), float(b), float(e), float(f_)) for c, a, b, e, f_ in
            re.findall(r"\\draw\[([^,\]]+), line width=0\.9pt, -\{Stealth\[length=1\.8mm\]\}\] " + P2 + " -- " + P2 + ";", code_)]


def a_x(pts_, coul, x):
    return [p for p in pts_ if p[0] == coul and proche(p[1], x)]


ROUGE, NAVY, ORANGE, VERT = "otRed", "otNavy", "otOrange!90!black", "otGreenDark"

# --- Exercice 1, énoncé : la dictée en lettres, le tableau vide
code = fig[N_[0]]
t0 = textes(code)
ok([x for x in t0 if re.match(r"\$[A-Z]\$ : ", x)] == [f"${lt}$ : {MOTS[lt]}" for lt in "ABC"], "énoncé Ex1 : les trois nombres dictés, en lettres, comme dans le texte")
ok(not chiffres(code) and not virgules(code) and not any(re.search(r"\d", x) for x in t0), "énoncé Ex1 : aucun chiffre, tableau vide")
ok([x for x in t0 if x in RANG] == ["dizaines", "unités", "dixièmes", "centièmes", "millièmes"], "énoncé Ex1 : colonnes des dizaines aux millièmes")
# --- Ex1 Q1 : tableau de numération
code = fig[N_[1]]
lu, xs1 = tableau_lu(code, "Ex1 Q1")
ok([v for v, *_ in lu] == [A, B, C], f"Ex1 Q1 : A, B et C dans le tableau (lu : {[dec(v) for v, *_ in lu]})")
for (v, rg, _), lt in zip(lu, "ABC"):
    attendu = {r: (NAVY if r >= 0 else ORANGE) for r in rg}
    if lt == "B":
        attendu[-1] = ROUGE
    ok({r: c_ for r, (_, c_) in rg.items()} == attendu, f"Ex1 Q1 : couleurs de {lt} (partie entière en bleu, décimales en orange, 0 de B en rouge)")
ok(rg_b := (lu[1][1] if len(lu) > 1 else {}), "Ex1 Q1 : ligne de B")
ok(rg_b.get(-1, ("?",))[0] == "0", "Ex1 Q1 : le 0 de B au rang des dixièmes")
t1 = textes(code)
ok([x for x in t1 if x in ("$A$", "$B$", "$C$")] == ["$A$", "$B$", "$C$"] and [x for x in t1 if re.fullmatch(r"\d+,\d+", x)] == [tg(A), tg(B), tg(C)], "Ex1 Q1 : lettres et colonne « nombre »")
# --- Ex1 Q2 : le nombre B écrit en grand, flèches vers la valeur de chaque chiffre
code = fig[N_[2]]
gros = operation(code, "Ex1 Q2", taille="24", w=0.6)
ok(len(gros) == 1 and gros[0]["val"] == B and gros[0]["couls"] == ["otInk", ROUGE, NAVY, ORANGE], "Ex1 Q2 : B écrit en grand, chiffres colorés")
if gros:
    g0 = gros[0]
    fl = fleches(code)
    dep = {c_: x for c_, x, *_ in fl}
    ok(len(fl) == 4 and len(dep) == 4 and proche(dep.get("otMuted", -9), g0["xs"][0]) and abs(dep.get(ROUGE, -9) - g0["xs"][1]) < 0.06
       and proche(dep.get(NAVY, -9), g0["xs"][2]) and proche(dep.get(ORANGE, -9), g0["xs"][3]), "Ex1 Q2 : une flèche depuis chaque chiffre")
    for c_, xa_, ya_, xb_, yb_ in fl:
        lab = [(x, y, t_) for o, x, y, t_ in noeuds(code) if couleur(o) == c_ and "anchor=west" in o]
        ok(len(lab) == 1 and abs(lab[0][1] - yb_) < 0.5, f"Ex1 Q2 : la flèche {c_} mène à son étiquette")
# --- Ex1 Q3 : décompositions posées
code = fig[N_[3]]
gauche = operation(code, "Ex1 Q3 : B", xmax=4.5)
droite = operation(code, "Ex1 Q3 : C", xmin=4.5)
for lignes_, attendu, quoi, x_min, x_max in ((gauche, [F(eB), F(c2, 100), F(c3, 1000), B], "B", -99, 4.5), (droite, [F(ch(C, -1), 10), F(ch(C, -3), 1000), C], "C", 4.5, 99)):
    xu = colonne_unites(lignes_)
    vals = [valeur_rangs(li, xu) for li in lignes_]
    ok([v for v, _ in vals] == attendu and all(j for _, j in vals), f"Ex1 Q3 : décomposition de {quoi} posée virgule sous virgule (lu : {[dec(v) for v, _ in vals]})")
    for li, v in zip(lignes_[:-1], attendu[:-1]):
        lab = [t_ for o, x, y, t_ in noeuds(code) if proche(y, li["y"] + 0.12) and li["xs"][-1] < x < x_max]
        ok(len(lab) == 1 and (valeur(lab[0].strip("$")) == v or lab[0] == f"{dec(v)} unités"), f"Ex1 Q3 : fraction écrite à côté de {dec(v)} ({lab})")
ok(sorted(t_ for *_, t_ in signes(code)) == ["$+$"] * 3, "Ex1 Q3 : trois signes +")
# --- Ex2, énoncé : escargots alignés, noms et distances
code = fig[N_[4]]
coq = [(float(x), float(y)) for x, y in re.findall(r"\\filldraw\[fill=otRed!35, draw=otOrange!60!black, line width=0\.7pt\] " + P2 + r" circle \(0\.38\);", code)]
ok(len(coq) == 4 and len({round(y, 3) for _, y in coq}) == 1 and all(proche(coq[k + 1][0] - coq[k][0], coq[1][0] - coq[0][0]) for k in range(3)),
   "énoncé Ex2 : quatre escargots alignés, régulièrement espacés (le dessin ne donne pas le classement)")
noms_l = sorted((x, t_) for o, x, y, t_ in noeuds(code) if t_ in V)
dist_l = sorted((x, t_) for o, x, y, t_ in noeuds(code) if t_.endswith(" m"))
ok([t_ for _, t_ in noms_l] == NOMS and [t_ for _, t_ in dist_l] == [f"{tg(V[n])} m" for n in NOMS] and all(proche(a[0], b[0]) for a, b in zip(noms_l, dist_l)),
   "énoncé Ex2 : chaque escargot avec son nom et sa distance")
# --- Ex2 Q1 : tableau avec les zéros ajoutés
code = fig[N_[5]]
lu, _ = tableau_lu(code, "Ex2 Q1")
ok([v for v, *_ in lu] == [V[n] for n in NOMS] and all(min(rg) == -3 for _, rg, _ in lu), f"Ex2 Q1 : les quatre distances, trois chiffres après la virgule (lu : {[dec(v) for v, *_ in lu]})")
for (v, rg, _), n in zip(lu, NOMS):
    ok(all(c_ == ("otMuted" if r < -ndec(V[n]) else "otInk") for r, (_, c_) in rg.items()), f"Ex2 Q1 : zéros ajoutés en gris pour {n}")
ok([t_ for *_, t_ in noeuds(code) if t_ in V] == NOMS, "Ex2 Q1 : noms des escargots")
# --- Ex2 Q2 : droite graduée en millièmes
code = fig[N_[6]]
X7 = axe(code, 1.7, "Ex2 Q2", F(1, 1000), F(1, 100))
etq7 = sorted(nb(t_) for o, x, y, t_ in noeuds(code) if "anchor=north," in o and re.fullmatch(r"\d+,\d+", t_))
ok(etq7 == [BAS, HAUT], f"Ex2 Q2 : droite de {dec(BAS, 2)} à {dec(HAUT, 2)}")
pts7 = points(code)
ok(len(pts7) == 3, "Ex2 Q2 : trois points")
for lettre, v, c_ in (("B", V[BI], NAVY), ("P", PR, VERT), ("C", V[CA], ORANGE)):
    x = X7(v)
    ok(len(a_x(pts7, c_, x)) == 1, f"Ex2 Q2 : point {lettre} à {dec(v)}")
    ok(any(t_ == f"${lettre}$" and proche(xx, x) for o, xx, y, t_ in noeuds(code)) and any(t_ == tg(v) and proche(xx, x) for o, xx, y, t_ in noeuds(code)),
       f"Ex2 Q2 : lettre {lettre} et valeur {dec(v)} au-dessus de son point")
ok(rf"$B$ : {BI} \quad $P$ : Praline \quad $C$ : {CA}" in textes(code), "Ex2 Q2 : légende des lettres")
# --- Ex2 Q3 : tableau des arrondis
code = fig[N_[7]]
cel = cellules(code)
lignes8 = {}
for f_, x1, y1, x2, y2 in cel:
    tx_ = [t_ for o, x, y, t_ in noeuds(code) if x1 < x < x2 and y1 < y < y2]
    lignes8.setdefault(round(y1, 3), []).append((x1, tx_[0] if len(tx_) == 1 else None, f_))
lu8 = [[t_ for _, t_, _ in sorted(lignes8[y])] for y in sorted(lignes8, reverse=True)]
ok(lu8[1:] == [[n, tg(V[n]), str(cen[n]), tg(AR[n])] for n in NOMS], f"Ex2 Q3 : tableau des arrondis {lu8[1:]}")
fonds8 = {round(y, 3): {f_ for _, _, f_ in v} for y, v in lignes8.items()}
surl = [n for n, y in zip(NOMS, sorted(lignes8, reverse=True)[1:]) if fonds8[y] == {"otOrange!14"}]
ok(surl == [CA, BI] and all(fonds8[y] in ({"otOrange!14"}, {"white"}) for y in sorted(lignes8, reverse=True)[1:]), "Ex2 Q3 : les deux escargots à égalité surlignés")
# --- Ex3, énoncé : parcours à l'échelle
code = fig[N_[8]]
seg = [(c_, float(x1), float(y1), float(x2), float(y2)) for c_, x1, y1, x2, y2 in re.findall(r"\\draw\[([^,\]]+), line width=2\.2pt\] " + P2 + " -- " + P2 + ";", code)]
ok(len(seg) == 3 and all(proche(seg[k][3], seg[k + 1][1]) and proche(seg[k][4], seg[k + 1][2]) for k in range(2)), "énoncé Ex3 : trois étapes bout à bout")
if len(seg) == 3:
    ech = [(s_[3] - s_[1]) / float(km) for s_, km in zip(seg, ETAPES)]
    ok(all(abs(e_ / ech[0] - 1) < 0.003 for e_ in ech), f"énoncé Ex3 : longueurs à l’échelle des distances {ech}")
    lab9 = [t_ for o, x, y, t_ in sorted(noeuds(code), key=lambda z: z[1]) if "tabular" in t_]
    ok(lab9 == [rf"\begin{{tabular}}{{@{{}}c@{{}}}}{j}\\{tg(km)} km\end{{tabular}}" for j, km in zip(("lundi", "mardi", "mercredi"), ETAPES)], "énoncé Ex3 : jour et distance de chaque étape")
    lieux = [(float(x), float(y)) for x, y in re.findall(r"\\filldraw\[fill=white, draw=otInk, line width=1pt\] " + P2 + r" circle \(0\.09\);", code)]
    ok(len(lieux) == 4 and all(proche(l_[0], x) for l_, x in zip(lieux, [seg[0][1]] + [s_[3] for s_ in seg])), "énoncé Ex3 : un lieu au bout de chaque étape")
ok(not any(d(TOT).replace("{,}", ",") in t_ or "=" in t_ for t_ in textes(code)), "énoncé Ex3 : le schéma ne donne pas le total")
# --- Ex3 Q1 : addition posée, zéros ajoutés, retenues
code = fig[N_[9]]
add = operation(code, "Ex3 Q1")
xu = colonne_unites(add)
vals = [valeur_rangs(li, xu) for li in add]
ok([v for v, _ in vals] == ETAPES + [TOT] and all(j for _, j in vals) and all(li["nd"] == 3 for li in add), f"Ex3 Q1 : addition posée virgule sous virgule (lu : {[dec(v) for v, _ in vals]})")
for li, x in zip(add[:3], ETAPES):
    nz = 3 - ndec(x)
    ok(li["couls"][len(li["couls"]) - nz:] == ["otMuted"] * nz and all(c_ != "otMuted" for c_ in li["couls"][:len(li["couls"]) - nz]), f"Ex3 Q1 : zéros ajoutés en gris pour {dec(x)}")
ok(sorted(t_ for *_, t_ in signes(code)) == ["$+$"] * 2, "Ex3 Q1 : deux signes +")
RET = []
ret = 0
for r in range(-3, 3):
    s_ = sum(ch(x, r) for x in ETAPES) + ret
    ret = s_ // 10
    if ret:
        RET.append((r + 1, ret))
petits = sorted((round((xu - x) / 0.44), t_) for o, x, y, t_ in noeuds(code) if "fontsize{7.5}" in o)
ok(petits == sorted((r, str(v)) for r, v in RET), f"Ex3 Q1 : retenues {petits} au lieu de {RET}")
# --- Ex3 Q2 : sauts sur la droite graduée
code = fig[N_[10]]
X11 = axe(code, 1.2, "Ex3 Q2", F(1, 10), F(1))
pts11 = points(code)
ok(len(pts11) == 1 and a_x(pts11, NAVY, X11(TOT)), f"Ex3 Q2 : point à {dec(TOT)}")
arcs = re.findall(r"^\\draw\[otGreenDark, line width=1\.1pt, -\{Stealth\[length=2\.2mm\]\}\] " + P2 + r" \.\. controls " + P2 + " and " + P2 + r" \.\. " + P2 + ";$", code, re.M)
sauts = sorted((float(a_[0]), float(a_[6])) for a_ in arcs)
ok(len(sauts) == 2 and proche(sauts[0][0], X11(TOT)) and proche(sauts[0][1], X11(E3)) and proche(sauts[1][0], X11(E3)) and proche(sauts[1][1], X11(DEFI)),
   f"Ex3 Q2 : sauts de {dec(TOT)} à {E3}, puis de {E3} à {DEFI}")
# --- Ex3 Q3 : division posée
code = fig[N_[11]]
xp = [float(x) for x, y1, x2, y2 in re.findall(r"\\draw\[otInk, line width=1pt\] " + P2 + " -- " + P2 + ";", code) if x == x2]
ok(len(xp) == 1, "Ex3 Q3 : potence")
xp = xp[0] if xp else 0
gch = operation(code, "Ex3 Q3 : colonne de gauche", xmax=xp)
dte = operation(code, "Ex3 Q3 : colonne de droite", xmin=xp)
ok(gch and gch[0]["val"] == e3 and gch[0]["nd"] == ndec(e3), "Ex3 Q3 : dividende")
if gch:
    xu3 = gch[0]["xs"][len(gch[0]["xs"]) - gch[0]["nd"] - 1]
    lues = [(int(li["s"]), round((xu3 - li["xs"][-1]) / 0.44)) for li in gch[1:]]
    ok(lues == LIGNES_DIV, f"Ex3 Q3 : lignes de la division {lues} ≠ {LIGNES_DIV}")
    ok(all(c_ == "otMuted" for li in gch[1:-1:2] for c_ in li["couls"]), "Ex3 Q3 : produits soustraits en gris")
ok(len(dte) == 2 and dte[0]["s"] == str(NT) and dte[1]["val"] == QT and dte[1]["nd"] == ndec(QT) and proche(dte[0]["y"], gch[0]["y"] if gch else 0), "Ex3 Q3 : diviseur et quotient")
ok([t_ for *_, t_ in signes(code)] == ["$-$"] * ((len(LIGNES_DIV) - 1) // 2 + (len(LIGNES_DIV) - 1) % 2), "Ex3 Q3 : un signe − par soustraction")
# --- carte
code = fig[N_[12]]
gros = operation(code, "carte", taille="24", w=0.6)
ok(len(gros) == 1 and gros[0]["val"] == B, "carte : le nombre B")

LEGENDES = {
    N_[0]: ["Dictée de nombres"] + [f"${lt}$" for lt in "ABC"],
    N_[1]: ["nombre", rf"${mB}$ millièmes : ${fp(mB, d(1000))} = {d(F(mB, 1000))}$", "le 0 en rouge garde la place des dixièmes"],
    N_[2]: [f"{eB} unités", "0 dixième", rf"{c2} centièmes : ${fp(c2, 100)} = {d(F(c2, 100))}$", rf"{c3} millièmes : ${fp(c3, d(1000))} = {d(F(c3, 1000))}$",
            rf"${d(A)} = {d(A, 2)}$ \quad mais \quad ${d(B)} < {d(FAUX_B)}$"],
    N_[3]: [f"{eB} unités", f"${fp(c2, 100)}$", f"${fp(c3, d(1000))}$", f"${fp(ch(C, -1), 10)}$", f"${fp(ch(C, -3), d(1000))}$",
            rf"${d(B)} = {fp(d(B * 1000), d(1000))}$", rf"${d(C)} = {fp(d(C * 1000), d(1000))}$"],
    N_[4]: ["Distances parcourues au bout de vingt minutes"],
    N_[5]: ["$" + " < ".join(d(V[n]) for n in ordre) + "$", "zéros ajoutés à la fin : en gris"],
    N_[6]: [rf"${d(BAS, 2)} < {d(V[CA])} < {d(HAUT)}$ \quad et \quad ${d(V[BI])} < {d(PR)} < {d(V[CA])}$"],
    N_[7]: ["Escargot", "Distance (m)", f"même arrondi pour {CA} et {BI},", rf"mais ${d(V[CA])} > {d(V[BI])}$ : {CA} est devant {BI}"],
    N_[8]: ["Les trois étapes de la sortie à vélo"] + list(FIG.EX3_LIEUX),
    N_[9]: ["ordre de grandeur :", "$" + " + ".join(str(o) for o in OG) + f" = {og}$", rf"${d(TOT)}$ est proche de ${og}$"],
    N_[10]: [tg(TOT), rf"$+{d(E3 - TOT)}$", rf"$+{DEFI - E3}$", rf"${d(E3 - TOT)} + {DEFI - E3} = {d(MANQUE)}$ \quad ${d(TOT)} + {d(MANQUE)} = {DEFI}$"],
    N_[11]: [rf"${p} = {NT} \times {q}" + (rf" + {r_}$" if r_ else "$") for p, (q, r_) in zip(PARTIELS, QR)] + [rf"${NT} \times {d(QT)} = {d(e3)}$"],
    N_[12]: ["Nombres décimaux", "Exercices corrigés · CM2", "Écrire jusqu’aux millièmes", "Comparer, ranger, arrondir", "Synthèse : la sortie à vélo"],
}
for nom, attendus in LEGENDES.items():
    ecrits = textes(fig[nom])
    for a_ in attendus:
        ok(a_ in ecrits, f"figure {nom} : texte attendu « {a_} »")
fig_rel = 0
for nom in N_:
    for tx_ in textes(fig[nom]):
        for brut in enonces(tx_):
            avant = sum(stats.values())
            relations(brut, f"figure {nom}")
            fig_rel += sum(stats.values()) - avant
        relations_texte(re.sub(r"\$[^$]*\$", " ", tx_), f"figure {nom}", "schémas")
ok(fig_rel >= 15, f"relations des schémas lues : {fig_rel}")
# schémas des énoncés : aucune réponse
for nom in (N_[0], N_[4], N_[8]):
    ecrits = " ".join(textes(fig[nom]))
    ok("=" not in ecrits and "<" not in ecrits and ">" not in ecrits, f"énoncé : le schéma {nom} donne un résultat")

# textes alternatifs, refaits avec les données
ALTS = [
    f"Dictée de nombres : A {MOTS['A']}, B {MOTS['B']}, C {MOTS['C']}, et un tableau de numération vide des dizaines aux millièmes",
    f"Tableau de numération des dizaines aux millièmes : A {dec(A)}, B {dec(B)} avec un 0 au rang des dixièmes, C {dec(C)}",
    f"Valeur des chiffres de {dec(B)} : {eB} unités, 0 dixième, {c2} centièmes soit {dec(F(c2, 100))} et {c3} millièmes soit {dec(F(c3, 1000))} ; "
    f"{dec(A)} = {dec(A, 2)} mais {dec(B)} < {dec(FAUX_B)}",
    f"Décompositions posées virgule sous virgule : {eB} + {dec(F(c2, 100))} + {dec(F(c3, 1000))} = {dec(B)} et {dec(F(ch(C, -1), 10))} + {dec(F(ch(C, -3), 1000))} = {dec(C)}",
    "Course d’escargots : " + ", ".join(f"{n} {dec(V[n])} m" for n in NOMS[:-1]) + f" et {NOMS[-1]} {dec(V[NOMS[-1]])} m",
    "Tableau de numération avec des zéros ajoutés : " + ", ".join(f"{n} {dec(V[n], 3)}" for n in NOMS[:-1]) + f" et {NOMS[-1]} {dec(V[NOMS[-1]], 3)} ; "
    + " < ".join(dec(V[n]) for n in ordre),
    f"Droite graduée de {dec(BAS, 2)} à {dec(HAUT)} en millièmes : {BI} {dec(V[BI])}, Praline {dec(PR)} et {CA} {dec(V[CA])} ; {dec(BAS, 2)} < {dec(V[CA])} < {dec(HAUT)}",
    "Arrondis au dixième : " + ", ".join(f"{n} {dec(V[n])} donne {dec(AR[n])}" for n in NOMS[:-1]) + f" et {BI} {dec(V[BI])} reste {dec(AR[BI])}",
    "Parcours de la sortie à vélo, à l’échelle : " + ", ".join(f"{j} {dec(km)} km" for j, km in zip(("lundi", "mardi"), ETAPES)) + f" et mercredi {dec(e3)} km",
    "Addition posée virgule sous virgule, avec des zéros ajoutés et trois retenues : " + " + ".join(dec(x, 3) for x in ETAPES) + f" = {dec(TOT)} ; ordre de grandeur "
    + " + ".join(str(o) for o in OG) + f" = {og}",
    f"Sauts sur une droite graduée : de {dec(TOT)} à {E3}, {dec(E3 - TOT)}, puis de {E3} à {DEFI}, {DEFI - E3} ; {dec(E3 - TOT)} + {DEFI - E3} = {dec(MANQUE)}",
    f"Division posée de {dec(e3)} par {NT} : quotient {dec(QT)} ; {NT} × {dec(QT)} = {dec(e3)}",
    "Aperçu : exercices corrigés sur les nombres décimaux en CM2, écrire, comparer, arrondir, additionner et diviser",
]
ok(len(RET) == 3 and BI == NOMS[-1], "alts : « trois retenues », Biscotte en dernier")
figs = INFO["figures"]
ok(len(ALTS) == len(figs), "un texte alternatif par figure")
for f_, a_ in zip(figs, ALTS):
    ok(f_["alt"] == a_, f"alt de {f_['nom']} :\n      page    : {f_['alt']}\n      attendu : {a_}")
for f_ in figs:
    relations_texte(f_["alt"], f"alt {f_['nom']}", "images")
ok(texte_stats["images"] >= 12, f"calculs des textes alternatifs lus : {texte_stats}")

# ======================================================================= 4. Forme de la page
from PIL import Image  # noqa: E402

EXAMEN = "Synthèse"
ok(len(INFO["titreSeo"]) <= 65, f"titreSeo trop long ({len(INFO['titreSeo'])})")
ok(140 <= len(INFO["description"]) <= 160, f"description : {len(INFO['description'])} caractères")
ok(all(re.search(r"\b3 exercices\b", INFO[c_]) for c_ in ("description", "chapo", "resume")), "nombre d'exercices annoncé")
ok(INFO["section"] == "cm2" and INFO["niveaux"] == ["Primaire"] and INFO["ordre"] == 2, "classe, niveau et ordre")
ok(INFO["chapitresLies"] == ["cm2/les-nombres-decimaux-jusqu-aux-milliemes", "cm2/calculer-avec-les-nombres-decimaux"], "chapitres remplacés (redirection des anciennes pages)")
ok(len(re.findall(r"^## Exercice \d+ :", CORPS, re.M)) == 3, "3 exercices (consigne CM2)")
niveaux = re.findall(r"^\| (\d) \| [^|]+ \| ([^|]+) \|$", CORPS, re.M)
ok([k for k, _ in niveaux] == list("123"), "tableau des exercices")
for k, niv in niveaux:
    ok(re.search(rf"^## Exercice {k} :.*\n\n\*[^*\n]*· {re.escape(niv.strip())} ·", CORPS, re.M) is not None, f"Ex{k} : niveau du tableau ≠ niveau de l'exercice")
titres = re.findall(r"^\| \d \| ([^|]+) \| [^|]+ \|$", CORPS, re.M)
ok([x.strip() for x in titres] == re.findall(r"^## Exercice \d+ : (.+) \{Primaire\}$", CORPS, re.M), "titres du tableau = titres des exercices")
ok([niv.strip() for _, niv in niveaux].count(EXAMEN) == 1 and niveaux[-1][1].strip() == EXAMEN, f"le dernier exercice, et lui seul, est « {EXAMEN} »")
ok("brevet" not in TEXTE.lower(), "« brevet » interdit avant la 3e")
appels = [int(k) for k in re.findall(r"\[IMAGE_(\d+)\]", CORPS)]
ok(appels == list(range(1, len(figs))), f"appels d'images {appels} pour {len(figs)} figures")
ok(figs[-1].get("carte") and figs[-1]["nom"] == INFO["vignette"] and figs[-1]["alt"].startswith("Aperçu : "), "la carte doit être la dernière figure")
ok(N_ == [f_["nom"] for f_ in figs], "ordre des figures : formulaire.md ≠ figures.py")
DOSSIER_IMG = ICI / "figures" / "images"
for f_ in figs:
    png = DOSSIER_IMG / (f_["nom"] + ".png")
    ok(png.exists(), f"image manquante : {png.name}")
    if png.exists():
        with Image.open(png) as im:
            ok(im.width <= 900, f"{png.name} : {im.width} px de large")
pngs = {q.stem for q in DOSSIER_IMG.glob("*.png")}
ok(pngs == {f_["nom"] for f_ in figs}, f"images en trop : {pngs - {f_['nom'] for f_ in figs}}")
exos = re.split(r"^## Exercice (\d+) :", CORPS, flags=re.M)
for i in range(1, len(exos), 2):
    k, txt = exos[i], exos[i + 1]
    en, co_ = txt.split("[CORRECTION]")
    ok("[IMAGE_" in en, f"Ex{k} : il faut un schéma dans l’énoncé")
    posees = len(re.findall(r"^\d+\. ", en, re.M))
    corrigees = len(re.findall(r"^#### Question ", co_, re.M))
    ok(posees == corrigees == 3, f"Ex{k} : {posees} questions posées, {corrigees} corrigées")
    for qq in re.split(r"^#### ", co_.split("[FIN_CORRECTION]")[0], flags=re.M)[1:]:
        for boite in ("::: methode", "::: etape", "::: resultat", "::: attention Erreur fréquente", "[IMAGE_"):
            ok(boite in qq, f"Ex{k} « {qq.splitlines()[0]} » : il manque {boite}")
        ok(qq.count("::: etape") == 2, f"Ex{k} « {qq.splitlines()[0]} » : deux étapes")
        attention = qq.split("::: attention Erreur fréquente", 1)[-1]
        ok(re.search(r"\$[^$]*\d[^$]*(?:=|<|>)[^$]*\$", attention) is not None, f"Ex{k} « {qq.splitlines()[0]} » : l’erreur fréquente sans calcul")
        for cite in re.findall(r"« ([^»]*)»", attention):
            ok(not re.search(r"\$[^$]*(=|<|>)[^$]*\$", cite), f"Ex{k} : relation fausse citée entre guillemets « {cite} »")
ok(CORPS.count("[ABONNEMENT]") == 1 and CORPS.count("[OUTIL]") == 0 and "outil" not in INFO, "marqueurs : abonnement, pas d’outil")
ok(CORPS.index("## Exercice 2") < CORPS.index("[ABONNEMENT]") < CORPS.index("## Exercice 3"), "abonnement après l’exercice 2")
for chemin in INFO["liees"]:
    fichier = FRONT / "contenu" / chemin / "formulaire.md"
    ok(fichier.exists(), f"page liée introuvable : {chemin}")
    if fichier.exists():
        retour = json.loads(fichier.read_text(encoding="utf-8").split("---")[1])
        ok(SLUG in retour.get("liees", []), f"lien retour absent : {chemin}")
    ok(f"/ressources-gratuites/{chemin}/" in CORPS, f"page liée sans lien dans le texte : {chemin}")
for lien in re.findall(r"\]\((/ressources-gratuites/[^)]*)\)", CORPS):
    ok(lien.endswith("/"), f"lien sans « / » final : {lien}")
    ok((FRONT / "contenu" / lien.removeprefix("/ressources-gratuites/").strip("/") / "formulaire.md").exists(), f"lien mort : {lien}")
sans_code = re.sub(r"`[^`]*`", "", re.sub(r"\$[^$]+\$", "", CORPS))
ok("'" not in sans_code and "'" not in json.dumps(INFO, ensure_ascii=False), "apostrophes typographiques")
ok("sweelco" not in TEXTE.lower(), "nom interdit")
ok(not re.search(r"\b(\d+) (?:chapitres|exercices corrigés en ligne)", TEXTE), "aucun chiffre du site écrit en dur")
for fichier in (SOURCE, ICI / "figures" / "figures.py", ICI / "verifier.py"):
    octets = fichier.read_bytes()
    ok(not any(c_ in octets for c_ in (b"\t", b"\x0c", b"\x08", b"\x07", b"\x0b", b"\r")), f"{fichier.name} : caractère de contrôle ou fin de ligne CRLF")
formules = re.findall(r"\$([^$]+)\$", CORPS)
ok(len(formules) > 150, f"formules lues : {len(formules)}")
for f_ in formules:
    ok(not re.search(r"(?<![\\A-Za-z])(imes|frac|dfrac|neq|times|div|text|qquad)\b", f_), f"commande LaTeX sans antislash : {f_[:40]}")
    ok(f_.count("{") == f_.count("}") and f_.count("(") == f_.count(")"), f"accolades ou parenthèses déséquilibrées : {f_[:40]}")
    ok(not re.search(r"\d,\d", f_), f"virgule décimale sans accolades : {f_[:40]}")
    ok(not re.search(r"\d{4}", f_.replace("{,}", ",")), f"nombre de 4 chiffres sans espace fine : {f_[:40]}")
    ok(MOINS not in f_, f"signe − Unicode dans une formule : {f_[:40]}")
    ok("\\frac{" not in f_, f"\\frac au lieu de \\dfrac : {f_[:40]}")
ok(not re.search(r"^#{2,4} [^\n]*\$", CORPS, re.M), "pas de formule dans un titre")

# lettres seules ($A$, $B$, $C$) : celles de l'exercice 1 seulement
morceaux_l = re.split(r"^## Exercice \d+ :", CORPS, flags=re.M)
ok(set(re.findall(r"\$([A-Za-z])\$", morceaux_l[1])) == {"A", "B", "C"} and not re.findall(r"\$([A-Za-z])\$", "".join(morceaux_l[2:])), "lettres seules : A, B, C dans l’exercice 1")
for lt in "ABC":
    for m_ in re.finditer(rf"\${lt} = ([^$]*)\$", morceaux_l[1]):
        premier = re.split(r" = ", m_.group(1))[0]
        ok(valeur(premier) == {"A": A, "B": B, "C": C}[lt], f"Ex1 : {lt} = {premier} ne correspond pas au nombre dicté")

# FAQ : exemples justes, et absents des exercices
faq = " ".join(r_ for _, r_ in INFO["faq"])
ok(len(INFO["faq"]) == 6 and "$" not in faq and "\\" not in faq, "FAQ : 6 questions, sans LaTeX")
relations_texte(faq, "FAQ", "FAQ")
ok(texte_stats["FAQ"] >= 8, f"calculs de la FAQ lus : {texte_stats}")
REP = [r_ for _, r_ in INFO["faq"]]
GABARITS = [
    r"Le dernier mot donne le rang du dernier chiffre : dixièmes, centièmes ou millièmes\. « ([\w-]+) unités et ([\w-]+) millièmes » s’écrit (\d+),(\d{3}) : (\d+) millièmes prennent "
    r"3 chiffres après la virgule, et le 0 occupe le rang des dixièmes\.",
    r"On compare d’abord les parties entières, puis les chiffres des dixièmes, des centièmes et des millièmes\. On peut ajouter des zéros à la fin : (\d+,\d) = (\d+,\d0) et \2 > (\d+,\d\d), "
    r"donc \1 > \3\.",
    r"On écrit les deux nombres avec un chiffre de plus après la virgule, en ajoutant un zéro : entre (\d+,\d) et (\d+,\d), c’est-à-dire entre (\d+,\d0) et (\d+,\d0), on trouve "
    r"(\d+,\d\d), (\d+,\d\d) ou (\d+,\d\d)\. Ainsi \1 < (\d+,\d\d) < \2\.",
    r"On regarde le chiffre des centièmes : s’il vaut 0, 1, 2, 3 ou 4, on garde le chiffre des dixièmes ; s’il vaut 5, 6, 7, 8 ou 9, on ajoute un dixième\. (\d+,\d\d) s’arrondit "
    r"à (\d+,\d) et (\d+,\d\d) à (\d+,\d)\.",
    r"On aligne les virgules, unités sous unités et dixièmes sous dixièmes, puis on complète par des zéros : (\d+,\d) \+ (\d+,\d\d) se pose comme (\d+,\d0) \+ \2 = (\d+,\d\d)\.",
    r"On pose la division comme avec des nombres entiers et on écrit la virgule au quotient au moment où l’on abaisse le chiffre des dixièmes : (\d+,\d) ÷ (\d+) = (\d+,\d), "
    r"et on vérifie que \2 × \3 = \1\.",
]
lu = [re.fullmatch(g_, r_) for g_, r_ in zip(GABARITS, REP)]
for k_, m_ in enumerate(lu):
    ok(m_ is not None, f"FAQ : réponse {k_ + 1} hors gabarit (nombre ou texte changé) : {REP[k_][:90]}…")
if all(lu):
    u1, m1, e1_, d1_, m1b = lu[0].groups()
    ok(EN_CHIFFRES.get(u1.lower()) == int(e1_) and EN_CHIFFRES.get(m1) == int(m1b) == int(d1_) and 10 <= int(m1b) < 100, "FAQ 1 : nombre dicté et écrit")
    a_, a0, b_ = (nb(x) for x in lu[1].groups())
    ok(a0 == a_ and int(a_) == int(b_) and int(lu[1].group(3).split(",")[1]) > int(lu[1].group(1).split(",")[1]), "FAQ 2 : le piège des centièmes")
    g_ = lu[2].groups()
    a_, b_ = nb(g_[0]), nb(g_[1])
    ok(nb(g_[2]) == a_ and nb(g_[3]) == b_ and b_ - a_ == F(1, 10) and all(a_ < nb(x) < b_ for x in g_[4:7]) and g_[7] in g_[4:7], "FAQ 3 : intercaler")
    g_ = lu[3].groups()
    ok(arrondi_dixieme(nb(g_[0])) == nb(g_[1]) and arrondi_dixieme(nb(g_[2])) == nb(g_[3]) and nb(g_[1]) != nb(g_[3]), "FAQ 4 : arrondis")
    g_ = lu[4].groups()
    ok(nb(g_[2]) == nb(g_[0]) and nb(g_[0]) + nb(g_[1]) == nb(g_[3]), "FAQ 5 : addition")
    g_ = lu[5].groups()
    ok(nb(g_[0]) / int(g_[1]) == nb(g_[2]), "FAQ 6 : division")
    # les exemples de la FAQ n'ont pas d'autre source qu'eux-mêmes : ils sont fixés ici (un exemple changé, même encore juste, est signalé)
    EXEMPLES_FAQ = [["5,042", "42"], ["8,6", "8,60", "8,59"], ["5,8", "5,9", "5,80", "5,90", "5,81", "5,86", "5,89"], ["6,48", "6,5", "6,43", "6,4"],
                    ["6,7", "2,48", "6,70", "9,18"], ["9,3", "3", "3,1"]]
    for k_, (r_, attendus) in enumerate(zip(REP, EXEMPLES_FAQ)):
        lus = list(dict.fromkeys(x for x in re.findall(r"\d+(?:,\d+)?", r_) if "," in x or len(x) > 1 or k_ == 5))
        ok(lus == attendus, f"FAQ {k_ + 1} : exemples {lus} au lieu de {attendus}")
    for deja in (f"{lu[0].group(3)}{{,}}{lu[0].group(4)}", lu[1].group(3).replace(",", "{,}"), lu[2].group(8).replace(",", "{,}"), lu[3].group(1).replace(",", "{,}"),
                 lu[4].group(2).replace(",", "{,}"), lu[5].group(1).replace(",", "{,}")):
        ok(not re.search(re.escape(deja) + r"(?!\d)", CORPS), f"exemple de la FAQ repris dans les exercices : {deja}")
# contextes et exemples : pas déjà dans les pages liées, ni dans les chapitres de CM2 de la plateforme
CHANTIER = FRONT / "cours" / "format_v1" / "chantier" / "cm2"
autres = [(chemin, (FRONT / "contenu" / chemin / "formulaire.md").read_text(encoding="utf-8")) for chemin in INFO["liees"]]
for dossier in ("296_les-nombres-decimaux-jusquaux-milliemes", "299_calculer-avec-les-nombres-decimaux"):
    fichiers = sorted((CHANTIER / dossier).glob("*.txt")) + sorted((CHANTIER / dossier / "quiz").glob("*.py"))
    ok(len(fichiers) >= 3, f"chapitre de la plateforme introuvable : {dossier}")
    for p_ in fichiers:
        autres.append((f"chapitre CM2 {dossier}/{p_.name}", p_.read_text(encoding="utf-8")))
PROPRES = ["dictée", "escargot", "Turbo", "Caramel", "Noisette", "Biscotte", "Praline", "vélo", "moniteur", d(A), d(B), d(C), d(V[TU]), d(V[CA]), d(V[NO]), d(PR),
           d(e1), d(e3), d(TOT), d(MANQUE), d(QT)]
for chemin, autre in autres:
    for propre in PROPRES:
        ok(not re.search(re.escape(propre) + (r"(?!\d)" if propre[-1].isdigit() else ""), autre), f"contexte ou exemple déjà présent dans {chemin} : {propre}")

# phrases sans calcul propre, mais dont les nombres viennent du cours
for phrase, quoi in (
        (r"Les schémas montrent les **rangs** : chaque chiffre vaut $10$ fois moins que celui de sa gauche.", "conseil"),
        (r"Après la virgule viennent les dixièmes, les centièmes et les millièmes : $0{,}1 = \dfrac{1}{10}$, $0{,}01 = \dfrac{1}{100}$ et $0{,}001 = \dfrac{1}{1\,000}$.", "rappel : rangs"),
        (r"Un zéro écrit à la fin de la partie décimale ne change pas le nombre : $2{,}5 = 2{,}50 = 2{,}500$. Un zéro placé avant d’autres chiffres compte : $2{,}05 < 2{,}5$.", "rappel : zéros")):
    ecrit(phrase, quoi)
non_couvertes = []
for m_ in re.finditer(r"\$[^$\n]+\$", CORPS):
    if re.search(r"\d", m_.group(0)) and not any(a_ <= m_.start() and m_.end() <= b_ for a_, b_ in COUVERT):
        non_couvertes.append(CORPS[max(0, m_.start() - 40):m_.end() + 10].replace("\n", " ⏎ "))
ok(not non_couvertes, f"{len(non_couvertes)} formule(s) chiffrée(s) contrôlée(s) par aucune phrase : " + " | ".join(non_couvertes[:12]))

print(f"{controles} contrôles ({stats['egalites']} égalités, {stats['comparaisons']} comparaisons, {stats['affectations']} affectations, dont {fig_rel} relations dans les schémas ; "
      f"{sum(texte_stats.values())} calculs en texte), {len(erreurs)} erreur(s)")
for e_ in erreurs[:40]:
    print("  ✗", e_)
sys.exit(1 if erreurs else 0)
