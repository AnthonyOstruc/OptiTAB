# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Modéliser le hasard, calculer des probabilités » (mathématiques Seconde, notion 175).

Tout est recalculé en valeurs exactes (fractions) et par dénombrement : univers et événements (ensembles Python),
lois de probabilité, contraire et réunion, tableaux à double entrée (deux dés, dé à 4 faces × dé à 6 faces, deux
tours de roue), fréquence observée et intervalle de fluctuation [p − 1/√n ; p + 1/√n], tableau croisé et
probabilité « parmi », arbres pondérés (sommes à 1, chemins, probabilité totale, probabilité inversée), test de
dépistage par effectifs ; valeurs des figures relues dans POINTS et dans les données des figures ; énoncés sans
vert ni réponse ; données absentes du cours, des exercices et de la fiche.

    python verif_quiz.py
"""
import math
import re
import sys
from fractions import Fraction as Fr
from itertools import product
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, FIG, POINTS = V.Q, V.FIG, V.FIGM.POINTS
EXO = V.QUIZ["quiz"][3]
FM = V.FIGM
BS = chr(92)


def proche(a, b, e=1e-9):
    return abs(float(a) - float(b)) < e


def nombre(t):
    """« $0{,}72$ », « $\\dfrac{2}{3}$ », « $-0{,}1$ » → Fraction."""
    t = t.strip().strip("$").replace("−", "-").replace(" ", "")
    m = re.fullmatch(r"(-?)" + re.escape(BS) + r"d?frac\{(\d+)\}\{(\d+)\}", t)
    if m:
        return (-1 if m.group(1) else 1) * Fr(int(m.group(2)), int(m.group(3)))
    return Fr(t.replace("{,}", ".").replace(BS + ",", ""))


def nombres(t):
    """Tous les nombres d'un texte « $a$ ; $b$ ; $c$ »."""
    return [nombre(m) for m in re.findall(r"\$([^$]*)\$", t)]


def ensemble(t):
    return {int(v) for v in re.findall(r"\d+", t)}


def textes(code):
    return [t.replace("\\strut ", "") for t in re.findall(r"\] at \([-0-9.,]+\) \{(.*)\};", code)]


# ================================================================ structure
V.titre("Structure")
V.structure()
V.ok(all("::: attention Erreur fréquente" in q["explication"] for q in V.QUESTIONS), "chaque question signale une erreur fréquente")
V.ok(all("::: resultat" in q["explication"] for q in V.QUESTIONS), "chaque corrigé se termine par un résultat encadré")
V.ok(all(re.search(r"^1\. \*\*", q["explication"]) and "\n2. **" in q["explication"] and "\n3. **" in q["explication"]
         for q in V.QUESTIONS), "chaque corrigé est rédigé en étapes numérotées (au moins trois)")
V.ok(all("(figure" in q["explication"] or "figure)" in q["explication"] for q in V.QUESTIONS), "chaque corrigé renvoie à son schéma")
V.ok(all(q.get("figure_corrige") in FIG for q in V.QUESTIONS), f"un schéma compilé dans chacun des {len(V.QUESTIONS)} corrigés")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_222.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_145.txt").read_text(encoding="utf-8")
tout = cours + exos + fiche
romains = ("I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X")
P10 = V.QUIZ["parties"]
V.ok(len(P10) == 10 and all(f"## {r}. {p}" in cours for r, p in zip(romains, P10)) and "## XI." not in cours,
     "parties = titres du cours (I à X)")
QZ = V.QUIZ["quiz"][:3]
V.ok([b["parties"] for b in QZ] == [P10[0:3], P10[3:6], P10[6:10]], "les trois quiz se partagent les dix parties (3 + 3 + 4)")
V.ok(all({q["partie"] for q in b["questions"]} == set(b["parties"]) for b in QZ), "chaque partie d'un quiz a au moins une question")
for b in QZ:
    types = [q["type"] for q in b["questions"]]
    V.ok(len(types) == 5 and {"qcm", "vf", "saisie", "multi"} <= set(types) and ({"associer", "ordre"} & set(types)),
         f"« {b['titre']} » : 5 questions, qcm, vf, saisie, multi et associer ou ordre")
    niv = [q["niveau"][0] for q in b["questions"]]
    V.ok(niv == sorted(niv, key="DEA".index) and set(niv) == set("DEA"), f"« {b['titre']} » : Découverte → Entraînement → Approfondissement")
V.ok({q["type"] for q in V.QUESTIONS} == {"qcm", "vf", "saisie", "associer", "multi", "ordre"}, "les six types de question sont présents")
V.ok(set(EXO["parties"]) <= set(P10) and len(EXO["parties"]) == 7, "l'épreuve porte sur sept parties du cours")
V.ok({q["partie"] for q in EXO["questions"]} == set(EXO["parties"]) and len(EXO["questions"]) == 8,
     "l'épreuve a au moins une question dans chacune de ses parties (8 questions)")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(EXO["duree"] <= 30, "épreuve : 30 min au plus")
V.ok(not any("```" in q["enonce"] for q in V.QUESTIONS), "aucun programme dans les énoncés (rien à couper sur téléphone)")


# --- données absentes des sources
def norm(t):
    t = t.replace("−", "-").replace(BS + "dfrac", BS + "frac").replace("$", "").replace("’", "'")
    t = re.sub(re.escape(BS) + r"lt(?![a-z])", "<", t)
    t = re.sub(re.escape(BS) + r"gt(?![a-z])", ">", t)
    return re.sub(r"\s+", "", t)


enonces = " ".join(q["enonce"] + " " + " ".join(q.get("choix", []) + q.get("gauche", []) + q.get("droite", []) + q.get("etapes", []))
                   for q in V.QUESTIONS) + " " + EXO["contexte"]
DONNEES = ["$12$ boules", "multiple de $4$", "inférieur ou égal à $2$", "$8$ cartes numérotées de $1$ à $8$", "$0{,}72$", "$P(S) = 0{,}45$",
           "$P(S \\cap M) = 0{,}12$", "$5$ jetons numérotés de $1$ à $5$", "$500$ fois", "$140$ fois", "$400$ spectateurs",
           "$70\\,\\%$ sont des tulipes", "$90\\,\\%$ fleurissent", "$5\\,\\%$ d'une population de $2\\,000$",
           "sensibilité de $96\\,\\%$", "spécificité de $92\\,\\%$", "$P(A) = 0{,}5$, $P(B) = 0{,}4$",
           "$5$ secteurs", "$3$ boules gagnantes et $1$ perdante", "$96$ ont été gagnées"]
absentes = [d for d in DONNEES if norm(d) not in norm(enonces)]
V.ok(not absentes, f"les {len(DONNEES)} données contrôlées figurent bien dans les énoncés {absentes}")
reprises = [d for d in DONNEES if norm(d) in norm(tout)]
V.ok(not reprises, f"aucune des {len(DONNEES)} données des énoncés n'est reprise des sources {reprises}")
for mot in ("kermesse", "pop-corn", "bulbe", "tulipe", "jonquille", "basket", "lancer franc", "spectateur"):
    V.ok(mot not in tout.lower(), f"« {mot} » absent du cours, des exercices et de la fiche")

# --- figures d'énoncé : ni vert, ni orange, ni réponse
for nom in ("a3_enonce", "c1_enonce", "c2_enonce", "ex_enonce"):
    V.ok("otGreen" not in FIG[nom] and "otOrange" not in FIG[nom], f"{nom} : énoncé sans vert ni orange")
ta3 = textes(FIG["a3_enonce"])
V.ok("?" in ta3 and not any("0{,}3$" == t or "0{,}55" in t or "pair" in t for t in ta3), f"a3_enonce : face 6 effacée, ni 0,3 ni 0,55 {ta3}")
tc1 = " ".join(textes(FIG["c1_enonce"]))
V.ok("0{,}6" not in tc1 and "frac" not in tc1 and "$90$" in tc1 and "$150$" in tc1, "c1_enonce : effectifs seulement, sans le quotient 90/150")
tc2 = " ".join(textes(FIG["c2_enonce"]))
V.ok("0{,}42" not in tc2 and "times" not in tc2 and "$0{,}6$" in tc2 and "$0{,}7$" in tc2, "c2_enonce : poids de l'arbre sans le produit 0,42")
tex = " ".join(textes(FIG["ex_enonce"]))
V.ok("0{," not in tex and "frac" not in tex, "ex_enonce : roue et urnes, aucune probabilité écrite")

# ================================================================ quiz 1
V.titre("Quiz 1 : univers, événements et loi de probabilité")
O12 = set(range(1, 13))
A1 = {n for n in O12 if n % 4 == 0}
V.cle(Q["a1"], [ensemble(c) == A1 for c in Q["a1"]["choix"]])
V.ok(A1 == {4, 8, 12} and not ensemble(Q["a1"]["choix"][3]) <= O12 and ensemble(Q["a1"]["choix"][2]) == {d for d in O12 if 4 % d == 0}
     and POINTS["a1"]["A"] == [4, 8, 12], "a1 : A = {4 ; 8 ; 12} ; distracteurs : diviseurs de 4, 16 hors de l'univers")

O6 = set(range(1, 7))
A2, B2 = {n for n in O6 if n <= 2}, {n for n in O6 if n % 3 == 0}
V.vf(Q["a2"], not (A2 & B2))
V.ok(A2 == {1, 2} and B2 == {3, 6} and A2 | B2 != O6 and O6 - (A2 | B2) == {4, 5} and POINTS["a2"] == {"A": [1, 2], "B": [3, 6]},
     "a2 : A ∩ B = ∅ mais A ∪ B ≠ Ω (4 et 5) : incompatibles, pas contraires")

loi = FM.LOI3 + [FM.P6]
V.ok(FM.LOI3 == [Fr(1, 10), Fr(15, 100), Fr(2, 10), Fr(1, 10), Fr(15, 100)] and FM.P6 == Fr(3, 10) and sum(loi) == 1
     and all(0 <= p <= 1 for p in loi), "a3 : la face 6 vaut 1 − 0,7 = 0,3 et la loi a pour somme 1")
p_pair = loi[1] + loi[3] + loi[5]
V.ok(p_pair == Fr(55, 100) and proche(POINTS["a3"]["pair"], 0.55) and proche(POINTS["a3"]["p6"], 0.3), "a3 : P(pair) = 0,15 + 0,1 + 0,3 = 0,55")
V.saisies(Q["a3"], p_pair, 0)

O8 = set(range(1, 9))
A4, B4 = {n for n in O8 if n % 2}, {n for n in O8 if n >= 5}
att4 = [A4 & B4, A4 | B4, O8 - A4, O8 - (A4 | B4)]
V.ok([ensemble(d) for d in Q["a4"]["droite"]] == att4 and len({frozenset(e) for e in att4}) == 4,
     "a4 : A ∩ B = {5 ; 7}, A ∪ B, contraire de A, contraire de A ∪ B associés dans l'ordre")
V.ok(POINTS["a4"] == {"A": sorted(A4), "B": sorted(B4)}, "a4_corrige : A et B du diagramme")


def est_loi(ps):
    return all(0 <= p <= 1 for p in ps) and sum(ps) == 1


lois5 = [nombres(c) for c in Q["a5"]["choix"]]
V.ok(all(len(ps) == 3 for ps in lois5), "a5 : trois valeurs lues par ligne")
V.cle(Q["a5"], [est_loi(ps) for ps in lois5])
V.ok(sum(lois5[1]) == Fr(12, 10) and sum(lois5[3]) == 1 and min(lois5[3]) < 0, "a5 : 0,4 × 3 = 1,2 ; 0,7 − 0,1 + 0,4 = 1 mais −0,1 < 0 (piège)")
V.ok([r[0] for r in FM.A5] == Q["a5"]["choix"] and POINTS["a5"] == [est_loi(ps) for ps in lois5], "a5_corrige : mêmes lignes, mêmes verdicts")

# ================================================================ quiz 2
V.titre("Quiz 2 : contraire, réunion, deux épreuves, modèle")
p_rate = 1 - Fr(72, 100)
V.cle(Q["b1"], [nombre(c) == p_rate for c in Q["b1"]["choix"]])
V.ok(p_rate == Fr(28, 100) and proche(POINTS["b1"]["manque"], 0.28), "b1 : 1 − 0,72 = 0,28")

des = list(product(range(1, 7), repeat=2))
n4, n10 = sum(a + b == 4 for a, b in des), sum(a + b == 10 for a, b in des)
V.vf(Q["b2"], Fr(n4, 36) == Fr(n10, 36))
V.ok(len(des) == 36 and n4 == n10 == 3 and POINTS["b2"]["s4"] == 3, "b2 : 3 cases sur 36 pour chacune des sommes 4 et 10")

pS, pM, pSM = Fr(45, 100), Fr(3, 10), Fr(12, 100)
pU = pS + pM - pSM
V.ok(pU == Fr(63, 100) and proche(POINTS["b3"]["S_seul"], 0.33) and proche(POINTS["b3"]["M_seul"], 0.18) and proche(POINTS["b3"]["ni"], 0.37)
     and Fr(33, 100) + pSM + Fr(18, 100) + Fr(37, 100) == 1, "b3 : 0,45 + 0,3 − 0,12 = 0,63 ; diagramme 0,33 ; 0,12 ; 0,18 ; 0,37")
V.saisies(Q["b3"], pU, 0)

couples = list(product(range(1, 6), range(1, 7)))
impairs = sum((a * b) % 2 for a, b in couples)
p_pair4 = 1 - Fr(impairs, len(couples))
et4 = Q["b4"]["etapes"]
V.ok(len(couples) == 30 and impairs == 9 and p_pair4 == Fr(7, 10) and POINTS["b4"]["impairs"] == 9,
     "b4 : 30 couples, 9 produits impairs (3 × 3), P(pair) = 1 − 9/30 = 7/10")
V.ok("30" in et4[0] and "impair" in et4[1] and "3 \\times 3 = 9" in et4[2] and "dfrac{9}{30}" in et4[3] and "dfrac{7}{10}" in et4[4],
     "b4 : étapes dans l'ordre (issues, contraire, comptage, probabilité du contraire, conclusion)")

f5, p5, n5 = Fr(140, 500), Fr(1, 6), 500
hors = abs(float(f5) - float(p5)) > 1 / math.sqrt(n5)
V.cle(Q["b5"], [f5 == Fr(28, 100), False, hors, False, True])
V.ok(round(500 / 6) == 83 and round(float(p5), 2) == 0.17 and float(p5) + 1 / math.sqrt(n5) < 0.22 < float(f5)
     and proche(POINTS["b5"]["f"], 0.28), "b5 : 0,28 hors de [1/6 − 1/√500 ; 1/6 + 1/√500] ≈ [0,12 ; 0,21] ; ≈ 83 six attendus")

# ================================================================ quiz 3
V.titre("Quiz 3 : probabilités conditionnelles, arbres et tests")
T1 = POINTS["c1"]["tab"]
V.ok(all(r[0] + r[1] == r[2] for r in T1) and [T1[0][j] + T1[1][j] for j in range(3)] == T1[2] and T1[2][2] == 400,
     "c1 : marges du tableau cohérentes (160, 240, 250, 150, 400)")
V.ok([[nombre(c) for c in r[1:]] for r in FM.C1[1:]] == [[Fr(v) for v in r] for r in T1], "c1_enonce : tableau recopié des données")
p1 = Fr(T1[1][0], T1[1][2])
V.cle(Q["c1"], [nombre(c) == p1 for c in Q["c1"]["choix"]])
V.ok(p1 == Fr(6, 10) and [nombre(c) for c in Q["c1"]["choix"][1:]] == [Fr(90, 400), Fr(90, 160), Fr(150, 400)],
     "c1 : 90/150 = 0,6 ; distracteurs 90/400, 90/160, 150/400")

AB = FM.AB
w1 = [nombre(t) for t in AB[2]]
w2 = [[nombre(t) for t in r] for r in AB[3]]
V.ok(sum(w1) == 1 and all(sum(r) == 1 for r in w2), "c2 : à chaque nœud, les poids ont pour somme 1")
V.vf(Q["c2"], w1[0] * w2[0][0] == Fr(42, 100))
V.ok(proche(POINTS["c2"]["AB"], 0.42) and w1[0] + w2[0][0] == Fr(13, 10), "c2 : 0,6 × 0,7 = 0,42 ; 0,6 + 0,7 = 1,3 (piège)")

pF = Fr(7, 10) * Fr(8, 10) + Fr(3, 10) * Fr(9, 10)
V.ok(pF == Fr(83, 100) and proche(POINTS["c3"]["F"], 0.83) and (Fr(8, 10) + Fr(9, 10)) / 2 == Fr(85, 100),
     "c3 : 0,56 + 0,27 = 0,83 ; la moyenne 0,85 est refusée")
V.saisies(Q["c3"], pF, 0)

N, prev, sens, spec = 2000, Fr(5, 100), Fr(96, 100), Fr(92, 100)
mal = prev * N
vp, fn = sens * mal, (1 - sens) * mal
sain = N - mal
vn, fp = spec * sain, (1 - spec) * sain
pos = vp + fp
ptm = vp / pos
V.ok((mal, vp, fn, sain, vn, fp, pos) == (100, 96, 4, 1900, 1748, 152, 248) and round(float(ptm), 2) == 0.39,
     "c4 : 100 malades (96 + 4), 1 900 non malades (1 748 + 152), 248 positifs, P_T(M) = 96/248 ≈ 0,39")
V.ok([nombre(d) for d in Q["c4"]["droite"]] == [fp, fn, pos, Fr(39, 100)], "c4 : faux positifs, faux négatifs, positifs, P_T(M) associés dans l'ordre")
V.ok(POINTS["c4"] == {"M": 100, "VP": 96, "FN": 4, "FP": 152, "VN": 1748} and fp > vp, "c4_corrige : effectifs de l'arbre ; plus de faux positifs que de vrais")
tc4 = " ".join(textes(FIG["c4_corrige"]))
V.ok("$0{,}08$" in tc4 and "$0{,}92$" in tc4 and "1\\,748" in tc4 and "286" not in tc4 and "190" not in tc4, "c4_corrige : poids 0,08 et 0,92, effectif 1 748")

pA, pB, pAB = Fr(5, 10), Fr(4, 10), Fr(2, 10)
V.cle(Q["c5"], [pAB / pA == Fr(4, 10), pAB / pB == Fr(4, 10), pA + pB - pAB == Fr(9, 10), 1 - pAB / pA == Fr(6, 10), True])
V.ok(pAB / pB == Fr(1, 2) and pA + pB - pAB == Fr(7, 10) and POINTS["c5"] == [True, False, False, True, True],
     "c5 : P_B(A) = 0,5 ; P(A ∪ B) = 0,7 ; verdicts du tableau")

# ================================================================ épreuve
V.titre("Épreuve : le jeu de la kermesse")
roue = FM.ROUE
pR = Fr(roue.count("R"), len(roue))
urneR, urneB = ["G", "G", "G", "P"], ["G", "P", "P", "P"]
pRG, pBG = Fr(urneR.count("G"), 4), Fr(urneB.count("G"), 4)
rouges = [i for i, c in enumerate(roue) if c == "R"]
V.ok(len(roue) == 5 and len(rouges) == 2 and (rouges[1] - rouges[0]) % 5 not in (1, 4), "roue : 5 secteurs égaux, 2 rouges non voisins")
V.ok("urne(3.4, 0.6, [\"G\", \"G\", \"G\", \"P\"]" in Path(FM.__file__).read_text(encoding="utf-8")
     and "urne(5.6, 0.6, [\"G\", \"P\", \"P\", \"P\"]" in Path(FM.__file__).read_text(encoding="utf-8"),
     "ex_enonce : urne R (3 G, 1 P) et urne B (1 G, 3 P) comme dans le contexte")
V.cle(Q["x1"], [nombre(c) == pR for c in Q["x1"]["choix"]])
V.ok(pR == Fr(2, 5) and proche(POINTS["ex"]["R"], 0.4), "x1 : 2 secteurs sur 5 : 0,4")

V.vf(Q["x2"], pRG == Fr(75, 100))
V.ok([nombre(t) for t in FM.KER[2]] == [pR, 1 - pR] and [[nombre(t) for t in r] for r in FM.KER[3]] == [[pRG, 1 - pRG], [pBG, 1 - pBG]],
     "arbre de l'épreuve : 0,4 / 0,6 puis 0,75 / 0,25 et 0,25 / 0,75")

ch = [pR * pRG, pR * (1 - pRG), (1 - pR) * pBG, (1 - pR) * (1 - pBG)]
V.ok([nombre(d) for d in Q["x3"]["droite"]] == ch and sum(ch) == 1 and len(set(ch)) == 4
     and all(proche(a, b) for a, b in zip(POINTS["ex"]["chemins"], ch)), "x3 : chemins 0,3 ; 0,1 ; 0,15 ; 0,45 (somme 1), associés dans l'ordre")

pG = ch[0] + ch[2]
V.ok(pG == Fr(45, 100) and 1 - pG == ch[1] + ch[3] == Fr(55, 100), "x4 : P(G) = 0,45 ; P(non G) = 0,55 = 0,1 + 0,45")
V.saisies(Q["x4"], 1 - pG, 0)

f5x, n5x = Fr(96, 200), 200
dans = abs(float(f5x) - float(pG)) <= 1 / math.sqrt(n5x)
V.cle(Q["x5"], [dans, False, False, False])
V.ok(f5x == Fr(48, 100) and pG * 200 == 90 and proche(POINTS["x5"]["f"], 0.48) and proche(POINTS["x5"]["attendu"], 90),
     "x5 : 96/200 = 0,48 dans [0,45 − 1/√200 ; 0,45 + 1/√200] ≈ [0,38 ; 0,52] ; 90 gains attendus")

pGR = ch[0] / pG
et6 = Q["x6"]["etapes"]
V.ok(pGR == Fr(2, 3) and proche(POINTS["x6"]["PGR"], 2 / 3) and round(float(pGR), 2) == 0.67, "x6 : P_G(R) = 0,3/0,45 = 2/3 ≈ 0,67")
V.ok("P_G(R)" in et6[0] and "0{,}4 \\times 0{,}75" in et6[1] and "0{,}3 + 0{,}15" in et6[2] and "dfrac{0{,}3}{0{,}45}" in et6[3]
     and "dfrac{2}{3}" in et6[4], "x6 : étapes dans l'ordre (objectif, intersection, P(G), formule, résultat)")

tours = list(product(range(5), repeat=2))
au_moins = sum(1 for a, b in tours if roue[a] == "R" or roue[b] == "R")
p7 = Fr(au_moins, len(tours))
V.ok(len(tours) == 25 and au_moins == 16 and p7 == 1 - Fr(9, 25) == Fr(64, 100) and POINTS["x7"]["au_moins"] == 16,
     "x7 : 25 issues, 9 « bleu-bleu », 16 avec au moins un rouge : 0,64")
V.ok(2 * pR == Fr(8, 10) and pR ** 2 == Fr(16, 100), "x7 : 0,4 + 0,4 = 0,8 et 0,4² = 0,16 sont refusées")
V.saisies(Q["x7"], p7, 0)

v8 = [pRG != pGR, pG == Fr(1, 2), pR * pRG + (1 - pR) * Fr(2, 4) == Fr(6, 10), ch[0] == 0, pG * 1000 == 450]
V.cle(Q["x8"], v8)
V.ok(POINTS["x8"] == [bool(t) for t in v8] and (pRG + pBG) / 2 == Fr(1, 2), "x8_corrige : verdicts du tableau ; moyenne des urnes 0,5 (piège)")

V.fin()
