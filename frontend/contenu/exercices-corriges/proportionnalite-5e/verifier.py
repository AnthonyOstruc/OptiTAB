# -*- coding: utf-8 -*-
"""Vérification de la page « Exercices corrigés de proportionnalité : 5e ».

    python -X utf8 contenu/exercices-corriges/proportionnalite-5e/verifier.py

1. Chaque relation entre nombres écrite dans la page ou dans un schéma (« = »,
   « ≈ », « < », « > », « ≠ ») est recalculée en fractions exactes : une égalité
   doit être exacte, un « ≈ » doit être l'arrondi au nombre de décimales écrit,
   une comparaison doit être vraie. Les calculs écrits en texte (FAQ, textes des
   images) sont recalculés aussi.
2. Les données sont lues dans les énoncés de la page ; chaque réponse est
   recalculée à partir d'elles seules (quotients, coefficient, droite du paddle,
   quatrièmes proportionnelles, reste, proportions, pourcentages, échelles,
   aires) ; chaque phrase de méthode, d'étape, de résultat et d'erreur
   fréquente est refaite avec ces valeurs, puis cherchée dans la page.
3. Les données des schémas sont celles de la page : cases des tableaux relues,
   points des graphiques à leurs coordonnées et alignés, barres et bandes à
   l'échelle, 28 perles sur le bracelet, 35 cases sur 100, jardins aux bonnes
   proportions ; les schémas des énoncés et leurs textes ne donnent pas les
   réponses.
4. Référencement et forme de la page (4 exercices, consigne du 08/12/2026 ;
   en 5e, le dernier exercice est une « Synthèse » et le mot « brevet » est
   interdit).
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


def d(x, n=2):
    """Écriture LaTeX à la française, au plus n décimales : 1{,}8 ; 86{,}4 ; 12."""
    s = f"{float(x):.{n}f}"
    if "." in s:
        s = s.rstrip("0").rstrip(".")
    return s.replace(".", "{,}")


def prix(x):
    """Prix à deux décimales : 3{,}60 ; 21{,}60."""
    return f"{float(x):.2f}".replace(".", "{,}")


def mille(x):
    ok(F(x).denominator == 1, f"nombre entier attendu : {x}")
    s = str(int(x))
    return s if len(s) <= 3 else f"{s[:-3]}\\,{s[-3:]}"


def t_(x, n=2):
    """Écriture en texte simple (FAQ, textes des images) : 1,8 ; 1 500 ; 86,4."""
    s = d(x, n).replace("{,}", ",")
    e, _, dc = s.partition(",")
    if len(e) > 3:
        e = f"{e[:-3]} {e[-3:]}"
    return e + ("," + dc if dc else "")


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


def lire(motif, n, quoi):
    """Nombres lus dans la page (groupes du motif), en fractions exactes."""
    m = re.search(motif, CORPS)
    ok(m is not None, f"donnée illisible dans la page : {quoi}")
    if m is None:
        return [F(-999)] * n
    vals = [valeur(g) for g in m.groups()]
    ok(len(vals) == n and None not in vals, f"donnée illisible dans la page : {quoi} {m.groups()}")
    return vals


NB = r"(\d+(?:\\,\d{3})?(?:\{,\}\d+)?)"

# ---------------------------------------------------------------- Données lues dans les énoncés (pas dans les figures)
v = lire(rf"\${NB}\$ stylos coûtent \${NB}\$ €, \${NB}\$ stylos coûtent \${NB}\$ € et \${NB}\$ stylos coûtent \${NB}\$ €", 6, "Ex1 A")
A0, A1 = v[0::2], v[1::2]
v = lire(rf"\${NB}\$ h coûte \${NB}\$ €, \${NB}\$ h coûtent \${NB}\$ € et \${NB}\$ h coûtent \${NB}\$ €", 6, "Ex1 B")
B0, B1 = v[0::2], v[1::2]
v = lire(rf"pour un côté de \${NB}\$ cm, \${NB}\$ cm et \${NB}\$ cm, le périmètre vaut \${NB}\$ cm, \${NB}\$ cm et \${NB}\$ cm", 6, "Ex1 C")
C0, C1 = v[:3], v[3:]
N1, = lire(rf"En déduire le prix de \${NB}\$ stylos\.", 1, "Ex1 Q2")
H1, = lire(rf"calculer le prix d’une location de \${NB}\$ h\.", 1, "Ex1 Q4")
BC, P = lire(rf"Pour \${NB}\$ bracelets, elle utilise \${NB}\$ perles\. Le nombre de perles est proportionnel au nombre de bracelets\.", 2, "Ex2")
N8, = lire(rf"puis le nombre de perles nécessaires pour \${NB}\$ bracelets\.", 1, "Ex2 Q1")
N15, N13 = lire(rf"nécessaires pour \${NB}\$ bracelets, puis pour \${NB}\$ bracelets\.", 2, "Ex2 Q2")
Q2P, = lire(rf"Combien de bracelets Léna peut-elle fabriquer avec \${NB}\$ perles \?", 1, "Ex2 Q3")
S2, = lire(rf"Léna a une réserve de \${NB}\$ perles\.", 1, "Ex2 Q4")
T, BD, DVD = lire(rf"Samedi, \${NB}\$ documents ont été empruntés : \${NB}\$ bandes dessinées, \${NB}\$ DVD, et des livres pour le reste\.", 3, "Ex3 samedi")
T2, BD2 = lire(rf"Dimanche, \${NB}\$ documents ont été empruntés, dont \${NB}\$ bandes dessinées\.", 2, "Ex3 dimanche")
CARTE, RED, HAU = lire(rf"La carte annuelle de la médiathèque coûte \${NB}\$ €\. Les jeunes de moins de \$18\$ ans ont une réduction de \${NB}\$ % ; l’an prochain, le prix de la carte augmentera de \${NB}\$ %\.", 3, "Ex3 Q4")
E4, PL0, PL1 = lire(rf"dessiné à l’échelle \$\\dfrac\{{1\}}\{{{NB}\}}\$, il mesure \${NB}\$ cm de long et \${NB}\$ cm de large\.", 3, "Ex4")
AL, = lire(rf"une allée droite de \${NB}\$ m, parallèle au grand côté\.", 1, "Ex4 Q2")
POT, = lire(rf"Le potager occupe \${NB}\$ % de l’aire du jardin\.", 1, "Ex4 Q3")
AFF, = lire(rf"la longueur du jardin ne mesure que \${NB}\$ cm\.", 1, "Ex4 Q4")

# ---------------------------------------------------------------- 1. Chaque relation entre nombres
OPS = r"(=|<|>|\\leqslant|\\geqslant|\\neq|\\approx)"
stats = {"egalites": 0, "arrondis": 0, "comparaisons": 0, "illisibles": 0}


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
                ok(not re.search(r"\d", membres[i]) or not re.search(r"\d", membres[i + 1]) or "text" in brut,
                   f"{ou} : relation illisible « {brut} »")
            continue
        if op == "\\approx":
            ecrit_ = membres[i + 1].strip()
            m = re.fullmatch(r"-?\d+(?:\{,\}(\d+))?", ecrit_)
            if not m:
                continue
            n = len(m.group(1) or "")
            stats["arrondis"] += 1
            ok(abs(a - b) <= F(1, 2 * 10 ** n), f"{ou} : arrondi faux « {brut} » ({float(a)})")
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
ok(stats["egalites"] >= 70 and stats["arrondis"] >= 3 and stats["comparaisons"] >= 3 and stats["illisibles"] == 0, f"relations lues : {stats}")
NB_PAGE = dict(stats)

# calculs écrits en texte simple (FAQ, textes des images) : « 1 800 ÷ 4,5 = 400 »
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
# Exercice 1
qA = [b / a for a, b in zip(A0, A1)]
qB = [b / a for a, b in zip(B0, B1)]
qC = [b / a for a, b in zip(C0, C1)]
ok(len(set(qA)) == 1 and len(set(qC)) == 1 and qB[0] != qB[1], "Ex1 : A et C proportionnelles, B non (deux premiers quotients différents)")
cA = qA[0]
pente = (B1[1] - B1[0]) / (B0[1] - B0[0])
ordo = B1[0] - pente * B0[0]
ok(all(b == ordo + pente * a for a, b in zip(B0, B1)) and ordo != 0, "Ex1 : points de B alignés, droite qui ne passe pas par l’origine")
ok(B0[0] == 1 and B0[1] == 2 * B0[0], "Ex1 : « 1 h », puis le double de la durée")
prixH = ordo + pente * H1


def pt(a, b):
    return rf"$({d(a)}\,;\,{d(b)})$"


for phrase, quoi in (
        ("::: etape Situation A\n" + " ; ".join(rf"${prix(b)} \div {d(a)} = {d(q)}$" for a, b, q in zip(A0, A1, qA)) + ". Les trois quotients sont égaux.", "Ex1 Q1 : A"),
        (rf"${d(B1[0])} \div {d(B0[0])} = {d(qB[0])}$ et ${d(B1[1])} \div {d(B0[1])} = {d(qB[1])}$ : ${d(qB[0])} \neq {d(qB[1])}$. Deux quotients différents suffisent", "Ex1 Q1 : B"),
        ("::: etape Situation C\n" + " ; ".join(rf"${d(b)} \div {d(a)} = {d(q)}$" for a, b, q in zip(C0, C1, qC)) + ". Les trois quotients sont égaux.", "Ex1 Q1 : C"),
        ("Les situations A et C sont des situations de proportionnalité ; la situation B n’en est pas une.", "Ex1 Q1"),
        (rf"${d(B0[1])}$ h coûtent ${d(B1[1])}$ €, et non ${d(B0[1])} \times {d(B1[0])} = {d(B0[1] * B1[0])}$ € : doubler la durée ne double pas le prix.", "Ex1 Q1 : erreur"),
        (rf"${prix(A1[0])} \div {d(A0[0])} = {d(cA)}$. On vérifie sur les autres colonnes : ${d(A0[1])} \times {d(cA)} = {d(A1[1])}$ et ${d(A0[2])} \times {d(cA)} = {d(A1[2])}$.", "Ex1 Q2 : coefficient"),
        (rf"Pour $1$ stylo, le prix vaut $1 \times {d(cA)} = {d(cA)}$ : le coefficient est le prix d’un stylo, ${prix(cA)}$ €.", "Ex1 Q2 : sens"),
        (rf"::: etape Le prix de {d(N1)} stylos" + "\n" + rf"${d(N1)} \times {d(cA)} = {d(N1 * cA)}$, soit ${prix(N1 * cA)}$ €.", "Ex1 Q2 : prix"),
        (rf"Le coefficient de proportionnalité vaut ${d(cA)}$ : un stylo coûte ${prix(cA)}$ €, et ${d(N1)}$ stylos coûtent ${prix(N1 * cA)}$ €.", "Ex1 Q2"),
        (rf"${d(A0[0])} \div {prix(A1[0])} \approx {d(A0[0] / A1[0])}$. Ce nombre n’est pas le prix d’un stylo", "Ex1 Q2 : erreur"),
        (rf"le coefficient est prix $\div$ nombre de stylos, ${d(cA)}$.", "Ex1 Q2 : erreur, sens"),
        ("Situation B : les points " + ", ".join(pt(a, b) for a, b in zip(B0[:-1], B1[:-1])) + f" et {pt(B0[-1], B1[-1])}. Situation C : les points "
         + ", ".join(pt(a, b) for a, b in zip(C0[:-1], C1[:-1])) + f" et {pt(C0[-1], C1[-1])}.", "Ex1 Q3 : points"),
        (rf"leur droite coupe l’axe des ordonnées au point $(0\,;\,{d(ordo)})$, et non à l’origine.", "Ex1 Q3 : B"),
        (rf"de ${d(B0[0])}$ h à ${d(B0[1])}$ h, le prix augmente de ${d(B1[1])} - {d(B1[0])} = {d(B1[1] - B1[0])}$ €, puis encore de ${d(B1[2])} - {d(B1[1])} = {d(B1[2] - B1[1])}$ € de ${d(B0[1])}$ h à ${d(B0[2])}$ h.", "Ex1 Q3 : erreur"),
        (rf"De ${d(B0[0])}$ h à ${d(B0[1])}$ h, le prix passe de ${d(B1[0])}$ € à ${d(B1[1])}$ € : une heure coûte ${d(B1[1])} - {d(B1[0])} = {d(pente)}$ €.", "Ex1 Q4 : prix par heure"),
        (rf"Pour ${d(B0[0])}$ h : ${d(B1[0])} - {d(pente)} = {d(ordo)}$ €. On vérifie pour ${d(B0[2])}$ h : ${d(ordo)} + {d(pente)} \times {d(B0[2])} = {d(B1[2])}$ €.", "Ex1 Q4 : forfait"),
        (rf"::: etape Le prix pour {d(H1)} heures" + "\n" + rf"${d(ordo)} + {d(pente)} \times {d(H1)} = {d(ordo)} + {d(pente * H1)} = {d(prixH)}$ €.", "Ex1 Q4 : prix pour 5 h"),
        (rf"Le forfait est de ${d(ordo)}$ € et l’heure coûte ${d(pente)}$ € : une location de ${d(H1)}$ h coûte ${d(prixH)}$ €.", "Ex1 Q4"),
        (rf"${d(H1)} \times {d(B1[0])} = {d(H1 * B1[0])}$ €. Ce calcul paie le forfait cinq fois, une fois avec chaque heure ; on ne le paie qu’une fois, et le prix est ${d(prixH)}$ €.", "Ex1 Q4 : erreur")):
    ecrit(phrase, quoi)
ok(H1 == 5 and H1 * B1[0] != prixH, "Ex1 Q4 : « cinq fois », et l’erreur donne un autre prix")

# Exercice 2
u = P / BC
fac = N15 / BC
n_c = S2 // u
reste = S2 - n_c * u
ok(u.denominator == 1 and fac.denominator == 1 and N13 == N8 + BC and (Q2P / u).denominator == 1, "Ex2 : nombres entiers, 13 = 8 + 5")
ok(0 < reste < u and (n_c + 1) * u > S2 and round(S2 / u) == n_c + 1, "Ex2 Q4 : reste plus petit qu’un bracelet ; l’arrondi donne le bracelet de trop")
for phrase, quoi in (
        ("::: etape Pour un bracelet\n" + rf"${d(P)} \div {d(BC)} = {d(u)}$ perles.", "Ex2 Q1 : unité"),
        (rf"::: etape Pour {d(N8)} bracelets" + "\n" + rf"${d(N8)} \times {d(u)} = {d(N8 * u)}$ perles.", "Ex2 Q1 : 8 bracelets"),
        (rf"Un bracelet compte ${d(u)}$ perles, et il faut ${d(N8 * u)}$ perles pour ${d(N8)}$ bracelets.", "Ex2 Q1"),
        (rf"« ${d(N8)}$ bracelets, c’est ${d(N8 - BC)}$ de plus que ${d(BC)}$, donc ${d(P)} + {d(N8 - BC)} = {d(P + N8 - BC)}$ perles ». Les ${d(N8 - BC)}$ bracelets de plus demandent "
         rf"${d(N8 - BC)} \times {d(u)} = {d((N8 - BC) * u)}$ perles de plus, soit ${d(P)} + {d((N8 - BC) * u)} = {d(P + (N8 - BC) * u)}$ perles.", "Ex2 Q1 : erreur"),
        (rf"${d(N15)} = {d(fac)} \times {d(BC)}$, donc il faut ${d(fac)} \times {d(P)} = {d(fac * P)}$ perles.", "Ex2 Q2 : 15"),
        (rf"${d(N13)} = {d(N8)} + {d(BC)}$, donc il faut ${d(N8 * u)} + {d(P)} = {d(N8 * u + P)}$ perles, avec le résultat de la question 1 pour ${d(N8)}$ bracelets.", "Ex2 Q2 : 13"),
        (rf"Il faut ${d(N15 * u)}$ perles pour ${d(N15)}$ bracelets et ${d(N13 * u)}$ perles pour ${d(N13)}$ bracelets.", "Ex2 Q2"),
        (rf"« ${d(N15)} = {d(BC)} + {d(N15 - BC)}$, donc ${d(P)} + {d(N15 - BC)} = {d(P + N15 - BC)}$ perles ». On additionne des colonnes entières : ${d(N15 - BC)}$ bracelets demandent "
         rf"${d((N15 - BC) / BC)} \times {d(P)} = {d((N15 - BC) * u)}$ perles, et ${d(P)} + {d((N15 - BC) * u)} = {d(N15 * u)}$ perles.", "Ex2 Q2 : erreur"),
        (rf"${d(P)} \div {d(BC)} = {d(u)}$ : on multiplie le nombre de bracelets par ${d(u)}$.", "Ex2 Q3 : coefficient"),
        (rf"${d(Q2P)} \div {d(u)} = {d(Q2P / u)}$. On vérifie : ${d(Q2P / u)} \times {d(u)} = {d(Q2P)}$.", "Ex2 Q3 : bracelets"),
        (rf"Le coefficient de proportionnalité vaut ${d(u)}$, et Léna peut fabriquer ${d(Q2P / u)}$ bracelets avec ${d(Q2P)}$ perles.", "Ex2 Q3"),
        (rf"${d(Q2P)} \times {d(u)} = {mille(Q2P * u)}$ bracelets, un résultat absurde. Pour passer des perles aux bracelets, on fait l’inverse de « $\times\ {d(u)}$ », c’est-à-dire « $\div\ {d(u)}$ ».", "Ex2 Q3 : erreur"),
        (rf"On cherche combien de fois ${d(u)}$ perles tiennent dans ${mille(S2)}$ perles.", "Ex2 Q4 : méthode"),
        (rf"${mille(S2)} \div {d(u)} \approx {d(S2 / u, 1)}$ : on peut fabriquer ${n_c}$ bracelets complets, pas ${n_c + 1}$.", "Ex2 Q4 : division"),
        (rf"${n_c} \times {d(u)} = {mille(n_c * u)}$ perles.", "Ex2 Q4 : perles utilisées"),
        (rf"${mille(S2)} - {mille(n_c * u)} = {d(reste)}$ perles, moins que les ${d(u)}$ perles d’un bracelet.", "Ex2 Q4 : reste"),
        (rf"Avec ${mille(S2)}$ perles, Léna peut fabriquer ${n_c}$ bracelets complets, et il lui restera ${d(reste)}$ perles.", "Ex2 Q4"),
        (rf"Arrondir ${d(S2 / u, 1)}$ à ${n_c + 1}$ : ${n_c + 1}$ bracelets demanderaient ${n_c + 1} \times {d(u)} = {mille((n_c + 1) * u)}$ perles, alors que Léna n’en a que ${mille(S2)}$.", "Ex2 Q4 : erreur")):
    ecrit(phrase, quoi)

# Exercice 3
LIV = T - BD - DVD
pBD, pDVD, pL, pD = (100 * x / y for x, y in ((BD, T), (DVD, T), (LIV, T), (BD2, T2)))
ok(all(p.denominator == 1 for p in (pBD, pDVD, pL, pD)) and pBD + pDVD + pL == 100, "Ex3 : pourcentages entiers, somme 100")
ok(pD > pBD and BD2 < BD and T2 < T, "Ex3 Q3 : moins de BD dimanche, mais une plus grande part")
r_, h_ = CARTE * RED / 100, CARTE * HAU / 100
ok(RED == 25 and CARTE / 4 == r_, "Ex3 Q4 : 25 % = le quart")
for phrase, quoi in (
        (rf"$\dfrac{{{d(BD)}}}{{{d(T)}}} = {d(BD)} \div {d(T)} = {d(BD / T)}$.", "Ex3 Q1 : proportion"),
        (rf"${d(BD / T)} = \dfrac{{{d(pBD)}}}{{100}}$, c’est-à-dire ${d(pBD)}$ %.", "Ex3 Q1 : pourcentage"),
        (rf"Samedi, la proportion de bandes dessinées est $\dfrac{{{d(pBD)}}}{{100}}$ : ${d(pBD)}$ % des documents empruntés sont des bandes dessinées.", "Ex3 Q1"),
        (rf"${d(T)} \div {d(BD)} \approx {d(T / BD)}$, un nombre plus grand que $1$.", "Ex3 Q1 : erreur"),
        (rf"${d(DVD)} \div {d(T)} = {d(DVD / T)}$, soit ${d(pDVD)}$ %.", "Ex3 Q2 : DVD"),
        (rf"${d(T)} - {d(BD)} - {d(DVD)} = {d(LIV)}$ livres, et ${d(LIV)} \div {d(T)} = {d(LIV / T)}$, soit ${d(pL)}$ %.", "Ex3 Q2 : livres"),
        (rf"${d(pBD)} + {d(pDVD)} + {d(pL)} = 100$ : les trois catégories forment bien tous les documents.", "Ex3 Q2 : vérification"),
        (rf"Samedi, les DVD représentent ${d(pDVD)}$ % des documents empruntés et les livres ${d(pL)}$ %.", "Ex3 Q2"),
        (rf"« $100 - {d(pBD)} - {d(DVD)} = {d(100 - pBD - DVD)}$ % de livres ». On retire des pourcentages à des pourcentages : $100 - {d(pBD)} - {d(pDVD)} = {d(pL)}$ %.", "Ex3 Q2 : erreur"),
        (rf"${d(BD2)} \div {d(T2)} = {d(BD2 / T2)}$, soit ${d(pD)}$ %.", "Ex3 Q3 : dimanche"),
        (rf"Samedi : ${d(pBD)}$ %. Dimanche : ${d(pD)}$ %. Et ${d(pD)} > {d(pBD)}$.", "Ex3 Q3 : comparer"),
        (rf"Non : dimanche, on a emprunté moins de bandes dessinées, ${d(BD2)}$ contre ${d(BD)}$, mais elles représentent une plus grande part des emprunts, ${d(pD)}$ % contre ${d(pBD)}$ %.", "Ex3 Q3"),
        (rf"${d(BD2)} < {d(BD)}$, donc « la part est plus petite dimanche ». C’est faux, car dimanche on a emprunté moins de documents en tout, ${d(T2)}$ au lieu de ${d(T)}$.", "Ex3 Q3 : erreur"),
        (rf"${d(RED)}$ % de ${d(CARTE)}$ € : ${d(CARTE)} \times {d(RED)} \div 100 = {d(r_)}$ €. Prix pour un jeune : ${d(CARTE)} - {d(r_)} = {d(CARTE - r_)}$ €.", "Ex3 Q4 : réduction"),
        (rf"${d(HAU)}$ % de ${d(CARTE)}$ € : ${d(CARTE)} \times {d(HAU)} \div 100 = {d(h_)}$ €. Prix l’an prochain : ${d(CARTE)} + {prix(h_)} = {prix(CARTE + h_)}$ €.", "Ex3 Q4 : hausse"),
        (rf"Un jeune de moins de $18$ ans paie la carte ${d(CARTE - r_)}$ €, et l’an prochain la carte coûtera ${prix(CARTE + h_)}$ €.", "Ex3 Q4"),
        (rf"Retirer ${d(RED)}$ € au lieu de ${d(RED)}$ % : ${d(CARTE)} - {d(RED)} = {d(CARTE - RED)}$ €, un prix impossible. Une réduction de ${d(RED)}$ % retire le quart du prix, ici ${d(CARTE)} \div 4 = {d(r_)}$ €.", "Ex3 Q4 : erreur")):
    ecrit(phrase, quoi)

# Exercice 4
LM, LG = PL0 * E4 / 100, PL1 * E4 / 100
AP = AL * 100 / E4
AIRE = LM * LG
APOT = AIRE * POT / 100
ECH = LM * 100 / AFF
ok(AP < PL0 and ECH.denominator == 1 and LM / AFF != ECH, "Ex4 : l’allée tient sur le plan ; échelle entière ; l’erreur donne une autre échelle")
for phrase, quoi in (
        (rf"L’échelle $\dfrac{{1}}{{{d(E4)}}}$ signifie que $1$ cm sur le plan représente ${d(E4)}$ cm en réalité.", "Ex4 Q1 : sens de l’échelle"),
        (rf"${d(PL0)} \times {d(E4)} = {mille(PL0 * E4)}$ cm, et ${mille(PL0 * E4)}$ cm $= {d(LM)}$ m.", "Ex4 Q1 : longueur"),
        (rf"${d(PL1)} \times {d(E4)} = {mille(PL1 * E4)}$ cm, et ${mille(PL1 * E4)}$ cm $= {d(LG)}$ m.", "Ex4 Q1 : largeur"),
        (rf"Sur ce plan, $1$ cm représente ${d(E4)}$ cm, soit ${d(E4 / 100)}$ m. Le jardin mesure ${d(LM)}$ m de long et ${d(LG)}$ m de large.", "Ex4 Q1"),
        (rf"écrire que le jardin mesure ${mille(PL0 * E4)}$ m de long, près de $2$ km. Le nombre ${mille(PL0 * E4)}$ compte des **centimètres** : ${mille(PL0 * E4)} \div 100 = {d(LM)}$ m.", "Ex4 Q1 : erreur"),
        (rf"${d(AL)}$ m $= {d(AL)} \times 100 = {mille(AL * 100)}$ cm.", "Ex4 Q2 : convertir"),
        (rf"::: etape Diviser par {d(E4)}" + "\n" + rf"${mille(AL * 100)} \div {d(E4)} = {d(AP)}$ cm.", "Ex4 Q2 : diviser"),
        (rf"Sur le plan, l’allée mesurera ${d(AP)}$ cm : elle tient bien dans les ${d(PL0)}$ cm de longueur du jardin.", "Ex4 Q2"),
        (rf"Diviser des mètres par ${d(E4)}$ : ${d(AL)} \div {d(E4)} = {d(AL / E4, 3)}$ cm, moins d’un millimètre. Les deux longueurs doivent être en centimètres : ${mille(AL * 100)}$ cm en réalité donnent ${d(AP)}$ cm sur le plan.", "Ex4 Q2 : erreur"),
        (rf"${d(LM)} \times {d(LG)} = {d(AIRE)}$ m².", "Ex4 Q3 : aire"),
        (rf"${d(AIRE)} \times {d(POT)} \div 100 = {d(APOT)}$ m².", "Ex4 Q3 : potager"),
        (rf"Le jardin a une aire de ${d(AIRE)}$ m², et le potager en occupe ${d(APOT)}$ m². Il reste ${d(AIRE)} - {d(APOT)} = {d(AIRE - APOT)}$ m² de gazon.", "Ex4 Q3"),
        (rf"${d(PL0)} \times {d(PL1)} = {d(PL0 * PL1)}$ cm², puis ${d(PL0 * PL1)} \times {d(POT)} \div 100 = {d(PL0 * PL1 * POT / 100)}$ cm².", "Ex4 Q3 : erreur"),
        (rf"${d(LM)}$ m $= {mille(LM * 100)}$ cm.", "Ex4 Q4 : convertir"),
        (rf"${mille(LM * 100)} \div {d(AFF)} = {d(ECH)}$ : $1$ cm sur l’affiche représente ${d(ECH)}$ cm en réalité.", "Ex4 Q4 : rapport"),
        (rf"L’échelle de l’affiche est $\dfrac{{1}}{{{d(ECH)}}}$ : sur l’affiche, $1$ cm représente ${d(ECH)}$ cm, soit ${d(ECH / 100)}$ m.", "Ex4 Q4"),
        (rf"${d(LM)} \div {d(AFF)} = {d(LM / AFF)}$, et conclure à une échelle $\dfrac{{1}}{{{d(LM / AFF)}}}$. Une échelle compare deux longueurs dans la même unité : ${mille(LM * 100)}$ cm pour ${d(AFF)}$ cm donnent $\dfrac{{1}}{{{d(ECH)}}}$.", "Ex4 Q4 : erreur")):
    ecrit(phrase, quoi)
ok(PL0 * E4 >= 1500, "Ex4 Q1 : « près de 2 km » suppose une longueur d’au moins 1 500")

# ---------------------------------------------------------------- 3. Figures
ok((FIG.EX1_A, FIG.EX1_B, FIG.EX1_C) == ((A0, A1), (B0, B1), (C0, C1)) or
   ([list(map(F, FIG.EX1_A[0])), list(FIG.EX1_A[1]), list(map(F, FIG.EX1_B[0])), list(FIG.EX1_B[1]), list(map(F, FIG.EX1_C[0])), list(FIG.EX1_C[1])]
    == [A0, A1, B0, B1, C0, C1]), "figures : tableaux de l’exercice 1 ≠ page")
ok((FIG.EX1_STYLOS, FIG.EX1_FORFAIT, FIG.EX1_PAR_HEURE, FIG.EX1_HEURES) == (N1, ordo, pente, H1), "figures : paramètres de l’exercice 1 ≠ page")
ok((FIG.EX2_BRACELETS, FIG.EX2_PERLES, FIG.EX2_HUIT, FIG.EX2_TRIPLE, FIG.EX2_SOMME, FIG.EX2_CHERCHE, FIG.EX2_STOCK) == (BC, P, N8, N15, N13, Q2P, S2), "figures : exercice 2 ≠ page")
ok((FIG.EX3_SAMEDI, FIG.EX3_DIMANCHE, FIG.EX3_CARTE, FIG.EX3_REDUC, FIG.EX3_HAUSSE) == ({"total": T, "BD": BD, "DVD": DVD}, {"total": T2, "BD": BD2}, CARTE, RED, HAU), "figures : exercice 3 ≠ page")
ok((FIG.EX4_ECHELLE, FIG.EX4_PLAN, FIG.EX4_POTAGER, FIG.EX4_ALLEE, FIG.EX4_AFFICHE) == (E4, (PL0, PL1), POT, AL, AFF), "figures : exercice 4 ≠ page")
noms_fig = list(FIG.FIGURES)
code = FIG.FIGURES
N_ = noms_fig
for nom in noms_fig[:-1]:
    ok("$$" not in code[nom], f"figure {nom} : « $$ » dans le code")
    for brut in enonces(code[nom]):
        relations(brut, f"figure {nom}")
ok(stats["egalites"] - NB_PAGE["egalites"] >= 25, f"figures : trop peu de relations lues ({stats} / {NB_PAGE})")


def textes(code_):
    """Textes écrits sur une figure : contenu des nœuds « … {texte}; »."""
    res = []
    for m in re.finditer(r"(?:\]|\))\s*\{", code_):
        fin = accolade(code_, m.end() - 1)
        if code_[fin + 1:fin + 3].lstrip().startswith(";"):
            res.append(code_[m.end():fin])
    return res


def cellules(code_):
    """Textes des cases des tableaux, dans l'ordre (ligne par ligne)."""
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


def ligne(titre, vals):
    return [titre] + vals


def nb(x):
    return f"${d(x)}$"


def pc_(x):
    return f"${prix(x)}$"


def quot(q):
    return nb(q) if (q * 100).denominator == 1 else rf"$\approx {d(q)}$"


# cases des tableaux
TAB_A = ligne("stylos", [nb(a) for a in A0]) + ligne("prix (€)", [pc_(b) for b in A1])
TAB_B = ligne("durée (h)", [nb(a) for a in B0]) + ligne("prix (€)", [nb(b) for b in B1])
TAB_C = ligne("côté (cm)", [nb(a) for a in C0]) + ligne("périmètre (cm)", [nb(b) for b in C1])
ATTENDU = {
    N_[0]: TAB_A + TAB_B + TAB_C,
    N_[1]: TAB_A + ligne("quotient", [quot(q) for q in qA]) + TAB_B + ligne("quotient", [quot(q) for q in qB]) + TAB_C + ligne("quotient", [quot(q) for q in qC]),
    N_[2]: ligne("stylos", [nb(a) for a in A0] + [nb(N1)]) + ligne("prix (€)", [pc_(b) for b in A1] + [pc_(N1 * cA)]),
    N_[5]: ligne("bracelets", [nb(BC), "$1$", nb(N8), nb(N15), nb(N13), "?"]) + ligne("perles", [nb(P), "?", "?", "?", "?", nb(Q2P)]),
    N_[6]: ligne("bracelets", [nb(BC), "$1$", nb(N8)]) + ligne("perles", [nb(P), nb(u), nb(N8 * u)]),
    N_[7]: ligne("bracelets", [nb(BC), nb(N15), nb(N8), nb(N13)]) + ligne("perles", [nb(P), nb(N15 * u), nb(N8 * u), nb(N13 * u)]),
    N_[8]: ligne("bracelets", [nb(BC), nb(N8), nb(N15), nb(N13), nb(Q2P / u)]) + ligne("perles", [nb(P), nb(N8 * u), nb(N15 * u), nb(N13 * u), nb(Q2P)]),
}
for nom, att in ATTENDU.items():
    ok(cellules(code[nom]) == att, f"figure {nom} : cases {cellules(code[nom])} au lieu de {att}")
ok(code[N_[1]].count(f"text={FIG.ROUGE}, font=\\otRegular\\fontsize{{9.5}}") == 3 and code[N_[1]].count(f"text={FIG.VERT}, font=\\otRegular\\fontsize{{9.5}}") == 6,
   "figure : quotients en vert (proportionnelle) et en rouge (non proportionnelle)")
for nom_, verdict in (("A.\\ \\ Stylos", "proportionnelle"), ("B.\\ \\ Paddle", "non proportionnelle"), ("C.\\ \\ Carré", "proportionnelle")):
    ok(f"{{{nom_} : {verdict}}}" in code[N_[1]], f"figure : verdict {nom_}")

# graphiques de l'exercice 1 : points aux coordonnées, alignés sur la droite tracée
g = code[N_[3]]
points = [(float(x), float(y)) for x, y in re.findall(r"\\fill\[otNavy\] \(([-\d.]+),([-\d.]+)\) circle \(0\.075\);", g)]
ECH_G = {"B": (1.5, 0.1, 0.0), "C": (0.75, 0.1, -5.85)}          # kx, ky, ordonnée de l'origine dans le dessin
att = [(float(a) * ECH_G["B"][0], ECH_G["B"][2] + float(b) * ECH_G["B"][1]) for a, b in zip(B0, B1)] + \
      [(float(a) * ECH_G["C"][0], ECH_G["C"][2] + float(b) * ECH_G["C"][1]) for a, b in zip(C0, C1)]
ok(len(points) == 6 and all(proche(p[0], q[0]) and proche(p[1], q[1]) for p, q in zip(points, att)), f"figure : points des graphiques {points}")
for cle, coul, o_ in (("B", "otRed", ordo), ("C", "otGreenDark", F(0))):
    kx, ky, y0 = ECH_G[cle]
    m = re.search(rf"\\draw\[{coul}, line width=1\.1pt\] \(([-\d.]+),([-\d.]+)\) -- \(([-\d.]+),([-\d.]+)\);", g)
    md = re.search(rf"\\draw\[{coul}, line width=1\.1pt, dash pattern=on 3pt off 2pt\] \(0,([-\d.]+)\) --", g)
    ok(m is not None and md is not None, f"figure : droite {cle} absente")
    if m and md:
        x1, y1, x2, y2 = map(float, m.groups())
        pts_ = att[:3] if cle == "B" else att[3:]
        ok(all(abs((x2 - x1) * (py - y1) - (y2 - y1) * (px - x1)) < 0.003 for px, py in pts_), f"figure : points {cle} hors de la droite")
        ok(proche(md.group(1), y0 + float(o_) * ky), f"figure : la droite {cle} doit couper l’axe en {o_}")
        ok(proche((y2 - y1) / (x2 - x1), float(pente if cle == "B" else qC[0]) * ky / kx), f"figure : pente de la droite {cle}")
    for gr in ([0, 1, 2, 3, 4] if cle == "B" else [0, 2, 4, 6, 8]):
        ok(f"at ({gr * kx:.3f},{y0 - 0.1:.3f}) {{${gr}$}}" in g, f"figure : graduation {gr} de l’axe des abscisses {cle}")
    for gr in (0, 10, 20, 30):
        ok(f"at (-0.100,{y0 + gr * ky:.3f}) {{${gr}$}}" in g, f"figure : graduation {gr} de l’axe des ordonnées {cle}")
ok(re.search(rf"\\fill\[otRed\] \(0\.000,{float(ordo) * 0.1:.3f}\) circle", g) and re.search(r"\\fill\[otGreenDark\] \(0\.000,-5\.850\) circle", g), "figure : intersections avec l’axe")

# barres du paddle : forfait (orange) + prix des heures (bleu), échelle 0,075 cm par euro
g = code[N_[4]]
K = 0.075
oranges = [r for r in rects(g, "otOrange!40", "0.8") if proche(r[2] - r[0], 0.9)]
bleus = [r for r in rects(g, "otNavy!30", "0.8") if proche(r[2] - r[0], 0.9)]
heures = [B0[0], B0[1], B0[2], H1]
ok(len(oranges) == len(bleus) == 4 and all(proche(o[1], 0) and proche(o[3] - o[1], float(ordo) * K) for o in oranges), "figure : forfait du paddle")
ok(all(proche(b[1], o[3]) and proche(b[3] - b[1], float(pente * h) * K) for o, b, h in zip(oranges, bleus, heures)), "figure : prix des heures du paddle")
for h in heures:
    ok(f"${d(ordo + pente * h)}$ €" in textes(g), f"figure : prix du paddle pour {h} h")
for gr in (0, 10, 20, 30, 40):
    ok(f"at (-0.100,{gr * K:.3f}) {{${gr}$}}" in g, f"figure : graduation {gr} € du paddle")

# bracelet : 28 perles ; bande de 1 000 perles
ok(len(re.findall(r"circle \(0\.085\);", code[N_[6]])) == u, "figure : nombre de perles du bracelet")
g = code[N_[9]]
k4 = 0.0078
bandes = [r for r in rects(g, None, "0.3")]
reste_r = rects(g, "otOrange!45", "0.6")
ok(len(bandes) == n_c and all(proche(r[2] - r[0], float(u) * k4) for r in bandes), f"figure : {len(bandes)} bracelets dans la bande de perles")
ok(len(reste_r) == 1 and proche(reste_r[0][0], float(n_c * u) * k4) and proche(reste_r[0][2] - reste_r[0][0], float(reste) * k4), "figure : reste de la bande de perles")
ok(proche(reste_r[0][2], float(S2) * k4) if reste_r else False, "figure : la bande mesure 1 000 perles")

# exercice 3 : quadrillage, barres de 100 %, barres de prix
g = code[N_[11]]
ok(g.count("draw=otMuted!70, line width=0.4pt") == 100 and g.count("fill=otOrange!45, draw=otMuted!70") == pBD, "figure : cases coloriées sur 100")
g = code[N_[12]]
parts = rects(g, None, "0.7")
ok(len(parts) == 3 and all(proche(r[2] - r[0], float(p) * 0.08) for r, p in zip(parts, (pBD, pDVD, pL)))
   and proche(parts[0][2], parts[1][0]) and proche(parts[1][2], parts[2][0]), f"figure : barre de 100 % {parts}")
g = code[N_[13]]
fonds = rects(g, "white", "0.6")
parts = rects(g, "otOrange!40", "0.7")
ok(len(fonds) == 2 and all(proche(r[2] - r[0], 100 * 0.065) for r in fonds), "figure : barres de 100 %")
ok(len(parts) == 2 and proche(parts[0][2] - parts[0][0], float(pBD) * 0.065) and proche(parts[1][2] - parts[1][0], float(pD) * 0.065), "figure : parts de BD samedi et dimanche")
g = code[N_[14]]
kp = 0.12
hb = [r[3] - r[1] for r in rects(g, "otNavy!30", "0.8")]
hv = [r[3] - r[1] for r in rects(g, "otGreenDark!30", "0.8")]
ho = rects(g, "otOrange!45", "0.8")
ok(len(hb) == 2 and all(proche(h, float(CARTE) * kp) for h in hb), "figure : prix de la carte")
ok(len(hv) == 1 and proche(hv[0], float(CARTE - r_) * kp), "figure : prix réduit")
ok(len(ho) == 1 and proche(ho[0][1], float(CARTE) * kp) and proche(ho[0][3] - ho[0][1], float(h_) * kp), "figure : hausse")
ok(re.search(rf"dash pattern=on 3pt off 2pt\] \([\d.]+,{float(CARTE - r_) * kp:.3f}\) rectangle \([\d.]+,{float(CARTE) * kp:.3f}\)", g), "figure : réduction en pointillés")

# exercice 4 : jardins aux bonnes proportions, potager = 40 % de l'aire, allée à l'échelle
JARD = ("otGreen!10", "1")


def jardins(nom):
    return rects(code[nom], *JARD)


def potagers(nom):
    return rects(code[nom], "otOrange!22", "0.8")


for nom, n_j in ((N_[15], 1), (N_[16], 2), (N_[17], 1), (N_[18], 1), (N_[19], 2)):
    js = jardins(nom)
    ok(len(js) == n_j and all(proche((r[2] - r[0]) / (r[3] - r[1]), PL0 / PL1, 0.002) for r in js), f"figure {nom} : jardin(s) {js}")
for nom in (N_[15], N_[17], N_[18]):
    j, p_ = jardins(nom)[0], potagers(nom)
    ok(len(p_) == 1 and proche(p_[0][0], j[0]) and proche(p_[0][2], j[2]) and proche(p_[0][3], j[3])
       and proche((p_[0][3] - p_[0][1]) / (j[3] - j[1]), POT / 100, 0.002), f"figure {nom} : le potager doit couvrir {POT} % le long d’un grand côté")
ok(proche(jardins(N_[15])[0][2], float(PL0) * 0.8) and proche(jardins(N_[17])[0][2], float(PL0) * 0.8), "figures : plans dessinés à 0,8")
j1 = jardins(N_[16])
ok(len(j1) == 2 and proche(j1[0][2], float(LM) * 0.3) and proche(j1[1][2] - j1[1][0], float(PL0) * 0.3), "figure : jardin réel et plan")
m = re.search(r"line width=2\.6pt, line cap=butt\] \(([-\d.]+),([-\d.]+)\) -- \(([-\d.]+),([-\d.]+)\);", code[N_[17]])
ok(m is not None, "figure : allée absente")
if m:
    xa, ya, xb, yb = map(float, m.groups())
    jj = jardins(N_[17])[0]
    ok(proche(ya, yb) and proche(xb - xa, float(AP) * 0.8) and xa > jj[0] and xb < jj[2] and jj[1] < ya < jj[1] + (jj[3] - jj[1]) * (1 - float(POT) / 100),
       "figure : allée parallèle au grand côté, à l’échelle, dans le gazon")
ok(proche(jardins(N_[18])[0][2], float(LM) * 0.4), "figure : jardin réel à 0,4 cm par mètre")
j4 = jardins(N_[19])
ok(len(j4) == 2 and proche((j4[1][2] - j4[1][0]) / (j4[0][2] - j4[0][0]), AFF / PL0, 0.002), "figure : affiche et plan aux bonnes proportions")

# légendes écrites en mots : refaites à partir des données de la page
LEGENDES = {
    N_[2]: [rf"coefficient : ${prix(A1[0])} \div {d(A0[0])} = {d(cA)}$", rf"un stylo coûte ${prix(cA)}$ €", rf"${d(N1)} \times {d(cA)} = {prix(N1 * cA)}$ €", rf"$\times {d(cA)}$"],
    N_[3]: [rf"la droite coupe l’axe en ${d(ordo)}$ : pas par l’origine", "points alignés avec l’origine : proportionnelle"],
    N_[4]: [rf"forfait : ${d(ordo)}$ €", rf"${d(pente)}$ € pour chaque heure", rf"${d(H1)}$ h : ${d(ordo)} + {d(pente)} \times {d(H1)} = {d(prixH)}$ €"],
    N_[5]: [rf"${d(P)}$ perles", rf"${d(BC)}$ bracelets identiques"],
    N_[6]: [rf"un bracelet : ${d(P)} \div {d(BC)} = {d(u)}$ perles", rf"${d(N8)}$ bracelets : ${d(N8)} \times {d(u)} = {d(N8 * u)}$ perles", rf"$\div {d(BC)}$", rf"$\times {d(N8)}$", rf"${d(u)}$"],
    N_[7]: [rf"${d(N15)} = {d(fac)} \times {d(BC)}$, donc ${d(fac)} \times {d(P)} = {d(N15 * u)}$ perles", rf"${d(N13)} = {d(N8)} + {d(BC)}$, donc ${d(N8 * u)} + {d(P)} = {d(N13 * u)}$ perles",
            rf"$\times {d(fac)}$", rf"$+\ {d(BC)}$", rf"$+\ {d(P)}$"],
    N_[8]: [rf"perles $=$ bracelets $\times\ {d(u)}$", rf"bracelets $=$ perles $\div\ {d(u)}$ : ${d(Q2P)} \div {d(u)} = {d(Q2P / u)}$", rf"$\times {d(u)}$", rf"$\div {d(u)}$"],
    N_[9]: [rf"${mille(S2)}$ perles", rf"${n_c}$ bracelets : ${n_c} \times {d(u)} = {mille(n_c * u)}$ perles", rf"reste : ${mille(S2)} - {mille(n_c * u)} = {d(reste)}$ perles",
            rf"${mille(S2)} \div {d(u)} \approx {d(S2 / u, 1)}$ : seulement ${n_c}$ bracelets complets"],
    N_[10]: [rf"${d(T)}$ documents empruntés", rf"${d(BD)}$ bandes dessinées", rf"${d(DVD)}$ DVD", "le reste : des livres", rf"${d(T2)}$ documents empruntés", rf"${d(BD2)}$ bandes dessinées"],
    N_[11]: [rf"${d(BD)}$ BD sur ${d(T)}$ documents", rf"$\dfrac{{{d(BD)}}}{{{d(T)}}} = {d(BD / T)} = \dfrac{{{d(pBD)}}}{{100}}$", rf"soit ${d(pBD)}$ cases sur $100$ : ${d(pBD)}$ \%"],
    N_[12]: [rf"BD : ${d(BD)} \div {d(T)} = {d(BD / T)}$", rf"DVD : ${d(DVD)} \div {d(T)} = {d(DVD / T)}$", rf"livres : ${d(T)} - {d(BD)} - {d(DVD)} = {d(LIV)}$, et ${d(LIV)} \div {d(T)} = {d(LIV / T)}$",
             rf"total : ${d(pBD)} + {d(pDVD)} + {d(pL)} = 100$ \%"] + [rf"${d(p)}$ \%" for p in (pBD, pDVD, pL)],
    N_[13]: [rf"${d(BD)}$ sur ${d(T)}$ : ${d(pBD)}$ \%", rf"${d(BD2)}$ sur ${d(T2)}$ : ${d(pD)}$ \%", rf"${d(pD)}$ \% $>$ ${d(pBD)}$ \% : la part de BD est plus grande dimanche",
             rf"même s’il y a moins de BD : ${d(BD2)} < {d(BD)}$"],
    N_[14]: [rf"${d(CARTE)}$ €", rf"$-\,{d(r_)}$ €", rf"${d(CARTE - r_)}$ €", rf"${prix(CARTE + h_)}$ €", rf"moins de $18$ ans",
             rf"réduction : ${d(RED)}$ \% de ${d(CARTE)}$ €, soit ${d(CARTE)} \times {d(RED)} \div 100 = {d(r_)}$ €",
             rf"hausse : ${d(HAU)}$ \% de ${d(CARTE)}$ €, soit ${d(CARTE)} \times {d(HAU)} \div 100 = {prix(h_)}$ €"],
    N_[15]: [rf"${d(PL0)}$ cm", rf"${d(PL1)}$ cm", rf"plan du jardin \quad échelle $\dfrac{{1}}{{{d(E4)}}}$", "potager", "gazon"],
    N_[16]: [rf"${d(PL0)} \times {d(E4)} = {mille(PL0 * E4)}$ cm $= {d(LM)}$ m", rf"${d(PL1)} \times {d(E4)} = {mille(PL1 * E4)}$ cm $= {d(LG)}$ m", rf"$\times {d(E4)}$",
             rf"${d(LM)}$ m", rf"${d(LG)}$ m", rf"${d(PL0)}$ cm", rf"${d(PL1)}$ cm", "en réalité", "sur le plan"],
    N_[17]: [rf"allée : ${d(AP)}$ cm sur le plan", rf"${d(AL)}$ m $= {mille(AL * 100)}$ cm en réalité", rf"${mille(AL * 100)} \div {d(E4)} = {d(AP)}$ cm sur le plan"],
    N_[18]: [rf"potager : ${d(APOT)}$ m$^2$", rf"gazon : ${d(AIRE - APOT)}$ m$^2$", rf"aire du jardin : ${d(LM)} \times {d(LG)} = {d(AIRE)}$ m$^2$",
             rf"potager : ${d(AIRE)} \times {d(POT)} \div 100 = {d(APOT)}$ m$^2$", rf"${d(LM)}$ m", rf"${d(LG)}$ m"],
    N_[19]: [rf"plan : $\dfrac{{1}}{{{d(E4)}}}$", rf"affiche : $\dfrac{{1}}{{{d(ECH)}}}$", rf"${d(LM)}$ m $= {mille(LM * 100)}$ cm en réalité", rf"${mille(LM * 100)} \div {d(AFF)} = {d(ECH)}$",
             rf"$1$ cm sur l’affiche représente ${d(ECH)}$ cm", rf"${d(AFF)}$ cm", rf"${d(AFF * PL1 / PL0)}$ cm"],
}
for nom, attendus in LEGENDES.items():
    ecrits = textes(code[nom])
    for a_ in attendus:
        ok(a_ in ecrits, f"figure {nom} : texte attendu « {a_} »")

# schémas des énoncés : aucune réponse
ENONCES = {N_[0]: ("quotient", "proportionnel", "1{,}8", "1{,}80", "21{,}60", "otRed", "otGreenDark", "\\times"),
           N_[5]: (f"${d(u)}$", f"${d(N8 * u)}$", f"${d(N15 * u)}$", f"${d(N13 * u)}$", f"${d(Q2P / u)}$", f"${n_c}$", "\\times", "\\div"),
           N_[10]: ("\\%", f"${d(pBD)}$", f"${d(pDVD)}$", f"${d(pL)}$", f"${d(LIV)}$", f"${d(pD)}$", "\\div", "€"),
           N_[15]: (f"${d(LM)}$", f"${d(LG)}$", "m$^2$", f"${d(AP)}$", f"${d(ECH)}$", f"${d(AIRE)}$", "allée", "\\times")}
for nom, interdits in ENONCES.items():
    ecrits = " | ".join(textes(code[nom]))
    ok(len(textes(code[nom])) >= 5, f"énoncé : textes de {nom} non lus")
    ok(not any(z in ecrits or z in code[nom] for z in interdits), f"énoncé : le schéma {nom} donne une réponse ({[z for z in interdits if z in ecrits or z in code[nom]]})")
ok("line width=2.6pt" not in code[N_[15]], "énoncé : l’allée ne doit pas être dessinée sur le plan de l’énoncé")
alts = {f["nom"]: f["alt"] for f in INFO["figures"]}
for nom, interdits in ((N_[0], ("proportionnel", "quotient", "1,8", "1,80", "21,60")),
                       (N_[5], (f"{t_(u)} perles", t_(N8 * u), t_(N15 * u), t_(N13 * u), f"{t_(Q2P / u)} bracelets", f"{n_c} bracelets")),
                       (N_[10], ("%", t_(LIV), "proportion", "part")),
                       (N_[15], (f"{t_(LM)} m", f"{t_(LG)} m", "m²", "allée", t_(ECH)))):
    ok(not any(z in alts[nom] for z in interdits), f"énoncé : le texte de l’image {nom} donne une réponse ({[z for z in interdits if z in alts[nom]]})")
ok(f"A, {t_(A0[0])}, {t_(A0[1])} et {t_(A0[2])} stylos pour " + ", ".join(prix(b).replace("{,}", ",") + " €" for b in A1[:-1])
   + f" et {prix(A1[-1]).replace('{,}', ',')} €" in alts[N_[0]], "alt : tableau A")
ok(f"un tableau à compléter : {t_(BC)}, 1, {t_(N8)}, {t_(N15)} et {t_(N13)} bracelets, et un nombre inconnu de bracelets pour {t_(Q2P)} perles" in alts[N_[5]], "alt : tableau des perles")
ok(f"samedi, {t_(T)} documents, dont {t_(BD)} bandes dessinées, {t_(DVD)} DVD et des livres pour le reste ; dimanche, {t_(T2)} documents, dont {t_(BD2)} bandes dessinées" in alts[N_[10]], "alt : médiathèque")
ok(f"un rectangle de {t_(PL0)} cm sur {t_(PL1)} cm" in alts[N_[15]] and f"1/{t_(E4)}" in alts[N_[15]], "alt : plan du jardin")
tous = " ".join(alts.values())
for frag in (f"{t_(cA)} trois fois pour les stylos, {t_(qB[0])}, {t_(qB[1])} et environ {t_(qB[2])} pour le paddle, {t_(qC[0])} trois fois pour le carré ; A et C sont proportionnelles, B ne l’est pas",
             f"{t_(N1)} stylos coûtent {t_(N1)} × {t_(cA)} = {prix(N1 * cA).replace('{,}', ',')} €", f"coupe l’axe des ordonnées en {t_(ordo)}",
             f"pour {t_(B0[0])}, {t_(B0[1])}, {t_(B0[2])} et {t_(H1)} heures : " + ", ".join(t_(ordo + pente * h) for h in heures[:-1]) + f" et {t_(prixH)} €",
             f"forfait de {t_(ordo)} € et de {t_(pente)} € pour chaque heure", f"Un bracelet de {t_(u)} perles", f"pour {t_(P)}, {t_(u)} et {t_(N8 * u)} perles",
             f"pour {t_(P)}, {t_(N15 * u)}, {t_(N8 * u)} et {t_(N13 * u)} perles", f"« × {t_(fac)} » de {t_(BC)} à {t_(N15)} bracelets et « + {t_(BC)} » de {t_(N8)} à {t_(N13)} bracelets",
             f"{t_(Q2P)} ÷ {t_(u)} = {t_(Q2P / u)} bracelets", f"{t_(S2)} perles découpée en {n_c} bracelets de {t_(u)} perles, soit {t_(n_c * u)} perles, et un reste de {t_(reste)} perles",
             f"{t_(BD)} ÷ {t_(T)} = {t_(BD / T)}, soit {t_(pBD)} % de bandes dessinées", f"100 cases dont {t_(pBD)} sont coloriées",
             f"{t_(pBD)} % de bandes dessinées, {t_(pDVD)} % de DVD et {t_(pL)} % de livres, soit {t_(BD)}, {t_(DVD)} et {t_(LIV)} documents sur {t_(T)}",
             f"{t_(BD)} bandes dessinées sur {t_(T)}, soit {t_(pBD)} %, le samedi, et {t_(BD2)} sur {t_(T2)}, soit {t_(pD)} %, le dimanche",
             f"{t_(CARTE)} €, puis {t_(CARTE - r_)} € avec la réduction de {t_(RED)} %, soit {t_(r_)} € de moins, et {prix(CARTE + h_).replace('{,}', ',')} € avec la hausse de {t_(HAU)} %, soit {prix(h_).replace('{,}', ',')} € de plus",
             f"en réalité, {t_(LM)} m sur {t_(LG)} m : chaque longueur est multipliée par {t_(E4)}", f"{t_(AL * 100)} ÷ {t_(E4)} = {t_(AP)} cm sur le plan",
             f"{t_(LM)} m sur {t_(LG)} m, soit {t_(AIRE)} m² : le potager couvre {t_(POT)} % de l’aire, soit {t_(APOT)} m², et le gazon {t_(AIRE - APOT)} m²",
             f"{t_(PL0)} cm de long à l’échelle 1/{t_(E4)}, et sur l’affiche, {t_(AFF)} cm de long : {t_(LM * 100)} ÷ {t_(AFF)} = {t_(ECH)}, donc l’échelle 1/{t_(ECH)}"):
    ok(frag in tous, f"textes des images : « {frag} » absent")
for f_ in INFO["figures"]:
    relations_texte(f_["alt"], f"alt {f_['nom']}", "images")
ok(texte_stats["images"] >= 5, f"calculs des textes des images lus : {texte_stats}")

EXAMEN = "Synthèse"
# ---------------------------------------------------------------- 4. Forme de la page (4 exercices, consigne du 08/12/2026)
from PIL import Image  # noqa: E402

ok(len(INFO["titreSeo"]) <= 65, f"titreSeo trop long ({len(INFO['titreSeo'])})")
ok(140 <= len(INFO["description"]) <= 160, f"description : {len(INFO['description'])} caractères")
ok(all(re.search(r"\b4 exercices\b", INFO[c_]) for c_ in ("description", "chapo", "resume")), "nombre d'exercices annoncé")
ok(INFO["section"] == "5e" and INFO["niveaux"] == ["Collège"] and INFO["ordre"] == 2, "classe, niveau et ordre")
ok(INFO["chapitresLies"] == ["5e/proportionnalite-et-pourcentages"], "chapitre remplacé (redirection de l’ancienne page)")
ok(len(re.findall(r"^## Exercice \d+ :", CORPS, re.M)) == 4, "4 exercices")
niveaux = re.findall(r"^\| (\d) \| [^|]+ \| ([^|]+) \|$", CORPS, re.M)
ok([k for k, _ in niveaux] == list("1234"), "tableau des exercices")
for k, niv in niveaux:
    ok(re.search(rf"^## Exercice {k} :.*\n\n\*[^*\n]*· {re.escape(niv.strip())} ·", CORPS, re.M) is not None,
       f"Ex{k} : niveau du tableau ≠ niveau de l'exercice")
ok([niv.strip() for _, niv in niveaux].count(EXAMEN) == 1 and niveaux[-1][1].strip() == EXAMEN, f"le dernier exercice, et lui seul, est « {EXAMEN} »")
ok(re.search(r"^## Exercice 4 : (?!Synthèse|Type)[^\n]+\{Collège\}$", CORPS, re.M) is not None, "titre de l’exercice de synthèse sans préfixe")
ok("brevet" not in TEXTE.lower(), "« brevet » interdit en 5e")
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
    ok("exercices-corriges/proportionnalite-5e" in retour.get("liees", []), f"lien retour absent : {chemin}")
ok("/ressources-gratuites/exercices-corriges/proportionnalite-5e/" in
   (FRONT / "contenu" / "formulaires" / "produit-en-croix-proportionnalite" / "formulaire.md").read_text(encoding="utf-8"), "lien dans le texte du formulaire du produit en croix")
for lien in re.findall(r"\]\((/ressources-gratuites/[^)]*)\)", CORPS):
    ok(lien.endswith("/"), f"lien sans « / » final : {lien}")
    ok((FRONT / "contenu" / lien.removeprefix("/ressources-gratuites/").strip("/") / "formulaire.md").exists(), f"lien mort : {lien}")
sans_code = re.sub(r"`[^`]*`", "", re.sub(r"\$[^$]+\$", "", re.sub(r"\$\$.+?\$\$", "", CORPS, flags=re.S)))
ok("'" not in sans_code, "apostrophes typographiques")
ok("'" not in json.dumps(INFO, ensure_ascii=False), "apostrophes typographiques (en-tête)")
ok("sweelco" not in TEXTE.lower(), "nom interdit")
ok(not re.search(r"\b(\d+) (?:chapitres|exercices corrigés en ligne)", TEXTE), "aucun chiffre du site écrit en dur")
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
ok(texte_stats["FAQ"] >= 10, f"calculs de la FAQ lus : {texte_stats}")
for ex_faq in ("10 ÷ 4 = 15 ÷ 6 = 25 ÷ 10 = 2,5", "11,40 ÷ 6 = 1,90", "4 × 1,90 = 7,60 €", "26 ÷ 4 = 6,50 €", "7 × 6,50 = 45,50 €", "45 × 20 ÷ 100 = 9",
               "6 × 20 = 120 cm, soit 1,2 m", "300 ÷ 20 = 15 cm", "3 ÷ 1 = 6 ÷ 2 = 12 ÷ 4 = 3", "(1 ; 3), (2 ; 6) et (4 ; 12)"):
    ok(ex_faq in faq, f"FAQ : {ex_faq} absent")
for deja in ("2{,}5", "11{,}40", "1{,}90", "6{,}50", "45{,}50", "\\dfrac{1}{20}", "26 \\div 4", "45 \\times 20", "6 \\times 20", "300 \\div 20", "(4\\,;\\,12)"):
    ok(not re.search(r"(?<![\d{])" + re.escape(deja) + r"(?![\d}])", CORPS), f"exemple de la FAQ repris dans les exercices : {deja}")
# contextes : pas déjà dans les pages liées, ni dans le chapitre de 5e de la plateforme
CHAPITRE = FRONT / "cours" / "format_v1" / "chantier" / "5e" / "271_proportionnalite-et-pourcentages"
autres = [(chemin, (FRONT / "contenu" / chemin / "formulaire.md").read_text(encoding="utf-8")) for chemin in INFO["liees"]]
autres += [(f"chapitre 5e : {n_}", (CHAPITRE / n_).read_text(encoding="utf-8")) for n_ in ("exercices.txt", "cours_266.txt", "fiche_186.txt") if (CHAPITRE / n_).exists()]
ok(len(autres) >= 6, "chapitre de 5e de la plateforme introuvable")
for chemin, autre in autres:
    for propre in ("stylo", "paddle", "bracelet", "perles", "Léna", "médiathèque", "bandes dessinées", "jardin partagé", "potager", "carte annuelle", "\\dfrac{1}{200}", "\\dfrac{1}{400}"):
        ok(propre not in autre, f"contexte déjà présent dans {chemin} : {propre}")

print(f"{controles} contrôles ({stats['egalites']} égalités, {stats['arrondis']} arrondis, {stats['comparaisons']} comparaisons ; "
      f"{texte_stats['FAQ'] + texte_stats['images']} calculs en texte), {len(erreurs)} erreur(s)")
for e_ in erreurs[:40]:
    print("  ✗", e_)
sys.exit(1 if erreurs else 0)
