# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Probabilités » (3e, notion 243).

Tous les calculs refaits en fractions exactes, par énumération des issues : événements (listes d'issues),
contraires, incompatibles, probabilités en situation d'équiprobabilité, événements contraires et incompatibles,
arbres (produits le long des chemins, sommes des chemins), tableau à double entrée, tirages sans remise, fréquences ;
chaque choix recalculé ; réponses refusées expliquées ; nombres des figures relus ; figures d'énoncé sans vert ni
réponse ; données absentes du cours, des exercices et de la fiche.

    python verif_quiz.py
"""
import re
import sys
from fractions import Fraction as Fr
from itertools import product
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402
import quiz_verif_commun  # noqa: E402

quiz_verif_commun.VERTS += ("noteV", "otGreen!")  # verts (corrigés)

V = Verif(__file__)
Q, MF = V.Q, V.FIGM
EXO = V.QUIZ["quiz"][3]
DOSSIER = Path(__file__).resolve().parents[1]
SOURCES = "".join((DOSSIER / n).read_text(encoding="utf-8") for n in ("cours_238.txt", "exercices.txt", "fiche_158.txt"))
DN = MF.DONNEES
FIG = MF.FIGURES


def R(v):
    return Fr(str(v).replace(",", "."))


def premier(n):
    return n > 1 and all(n % d for d in range(2, int(n ** .5) + 1))


def P(issues, evt):
    """Probabilité en équiprobabilité : issues favorables / issues possibles."""
    return Fr(sum(1 for i in issues if evt(i)), len(issues))


V.titre("Structure")
V.structure()
PP = V.QUIZ["parties"]
V.ok([b["parties"] for b in V.QUIZ["quiz"][:3]] == [PP[0:1], PP[1:2], PP[2:4]], "quiz 1 : partie I ; quiz 2 : II ; quiz 3 : III-IV")
V.ok(all({q["partie"] for q in b["questions"]} == set(b["parties"]) for b in V.QUIZ["quiz"][:3]), "chaque quiz couvre exactement ses parties")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(set(EXO["parties"]) == set(PP) and {q["partie"] for q in EXO["questions"]} == set(PP), "épreuve : les quatre parties du cours")
V.ok(EXO["duree"] <= 30 and EXO.get("contexte_figure") == "x_roue", "épreuve : 30 minutes au plus, roue en figure de contexte")
cours = (DOSSIER / "cours_238.txt").read_text(encoding="utf-8")
V.ok(all(f"## {r}. {p}\n" in cours for r, p in zip(("I", "II", "III", "IV"), PP)) and len(PP) == 4, "parties = titres des quatre sections du cours")
V.ok(all("::: attention Erreur fréquente" in q["explication"] and re.search(r"^1\. \*\*.*\n2\. \*\*.*\n3\. \*\*", q["explication"], re.M)
         for q in V.QUESTIONS), "chaque correction : 3 étapes numérotées, un résultat et une erreur fréquente")
V.ok(all("(figure)" in q["explication"] for q in V.QUESTIONS), "chaque correction renvoie à son schéma « (figure) »")
ENONCES = {"a4", "b1", "c3"}
V.ok({q["id"] for q in V.QUESTIONS if q.get("figure")} == ENONCES, "figures d'énoncé : cartes de 11 à 20, sac de boules, boîte de jetons")
for nom in [Q[i]["figure"] for i in sorted(ENONCES)] + ["x_roue"]:
    code = FIG[nom]
    V.ok(not any(m in code for m in ("otGreen", "noteV", "noteO", "dfrac", "P(")), f"{nom} : figure d'énoncé sans vert, sans calcul ni résultat")
V.ok(sum(1 for q in V.QUESTIONS if q["type"] == "vf" and q["reponse"]) == 2
     and sum(1 for q in V.QUESTIONS if q["type"] == "vf" and not q["reponse"]) == 2, "vrai-faux : 2 vrais, 2 faux")
V.ok(not any("brevet" in (q["theme"] + q["enonce"]).lower() for q in V.QUESTIONS), "aucun « brevet » dans les questions")

V.titre("Données")
for mot in ("8$ faces", "10$ faces", "gaucher", "bonbon", "punaise", "fraise", "citron", "menthe", "$40$", "0{,}35", "0{,}65", "0{,}55",
            "0{,}27", "0{,}73", "0{,}84", "21}{25}", "5}{12}", "5}{7}", "7}{12}", "10}{21}", "25}{49}", "2}{15}", "7}{24}", "0{,}28",
            "Malo", "jaune", "0{,}42", "0{,}18", "0{,}19", "0{,}81", "$600$", "0{,}12", "0{,}39", "0{,}49", "0{,}62", "1\\,000",
            "multiple de $4$", "multiple de $7$", "$17$", "$14$"):
    V.ok(mot not in SOURCES, f"donnée « {mot} » absente du cours, des exercices et de la fiche")
V.ok("$12$ cartes" not in Q["a4"]["enonce"] and "Douze cartes numérotées de $1$ à $12$" in SOURCES and "de $11$ à $20$" in Q["a4"]["enonce"],
     "les douze cartes de 1 à 12 de l'exercice ne sont pas reprises : ici dix cartes de 11 à 20")
V.ok("$3$ boules rouges" in SOURCES and "jetons bleus" in Q["c3"]["enonce"] and "$5$ jetons bleus et $2$ jetons jaunes" in Q["c3"]["enonce"],
     "le sac de 3 rouges et 2 bleues (avec et sans remise) n'est pas repris : ici 5 bleus et 2 jaunes")
V.ok("roue partagée en quatre secteurs" in SOURCES and "$10$ secteurs" in EXO["contexte"], "la roue à 4 secteurs de la kermesse n'est pas reprise : ici 10 secteurs colorés")

V.titre("Quiz 1 : vocabulaire")
V.ok(Q["a1"]["choix"][Q["a1"]["bonne"]].startswith("Tirer une carte au hasard") and 7 * 8 == 56,
     "a1 : seul le tirage au hasard est aléatoire ; 7 × 8 = 56 est connu d'avance")
d8 = DN["de8"]
m4 = {i for i in d8 if i % 4 == 0}
imp = {i for i in d8 if i % 2}
V.vf(Q["a2"], not (m4 & imp))
V.ok(d8 == list(range(1, 9)) and m4 == {4, 8} and imp == {1, 3, 5, 7} and set(d8) - m4 - imp == {2, 6}, "a2 : issues 4 ; 8 et 1 ; 3 ; 5 ; 7 ; 2 et 6 dans aucun")
j16, pr = DN["jetons16"]
V.ok(j16 == list(range(1, 17)) and pr == [i for i in j16 if premier(i)], "a3 : figure, jetons 1 à 16 et nombres premiers recalculés")
contraire = [i for i in j16 if not premier(i)]
V.saisies(Q["a3"], len(contraire))
V.ok(len(contraire) == 10 and 1 in contraire and [int(r) for r in Q["a3"]["refusees"]] == [len(pr), 16, len(contraire) - 1],
     "a3 : 10 issues ; refusées 6 (les premiers), 16 (toutes), 9 (1 compté comme premier)")
c10 = DN["cartes"]
E = {
    "le14": {i for i in c10 if i <= 14}, "ge15": {i for i in c10 if i >= 15}, "17": {17}, "pair": {i for i in c10 if i % 2 == 0},
    "m5": {i for i in c10 if i % 5 == 0}, "1ch": {i for i in c10 if i < 10},
}
toutes = set(c10)


def nature(a, b=None):
    if b is None:
        return "impossible" if not E[a] else "possible"
    if E[a] & E[b]:
        return "pas incompatibles"
    return "contraires" if E[a] | E[b] == toutes else "incompatibles, mais pas contraires"


calc = [nature("le14", "ge15"), nature("17", "pair"), nature("m5", "pair"), nature("1ch")]
V.ok(c10 == list(range(11, 21)) and calc == Q["a4"]["droite"], f"a4 : associations recalculées ({calc})")
V.ok(E["m5"] & E["pair"] == {20} and all(f"${i}$" in FIG["a4_enonce"] for i in c10), "a4 : 20 commun ; figure, cartes 11 à 20")
d10 = DN["de10"]
A, B, C = (set(d10[k]) for k in "ABC")
U10 = set(range(10))
V.ok(A == {i for i in U10 if premier(i)} and B == {i for i in U10 if i % 3 == 0} and C == {i for i in U10 if i >= 8}, "a5 : issues de A, B, C recalculées")
V.cle(Q["a5"], [not (A & C), not (A & B), U10 - C == {i for i in U10 if i <= 7}, len(B) == 3, 9 in B and 9 in C])
V.ok(A & B == {3} and len(B) == 4 and 0 in B, "a5 : 3 commun à A et B ; B a 4 issues, 0 compris")

V.titre("Quiz 2 : calculer une probabilité")
j, n = DN["sac"]
sac = ["J"] * j + ["N"] * n
pj = P(sac, lambda b: b == "J")
V.cle(Q["b1"], [pj == Fr(5, 12), pj == Fr(1, 2), pj == Fr(5, 7), pj == Fr(7, 12)])
V.ok((j, n) == (5, 7) and FIG["b1_enonce"].count(r"circle (0.24)") == 12 and "$5$ boules jaunes" in FIG["b1_enonce"] and "$7$ boules noires" in FIG["b1_enonce"],
     "b1 : figure, 12 boules dessinées (5 jaunes, 7 noires)")
V.vf(Q["b2"], 1 - R("0.27") == R("0.73"))
V.ok(1 - R("0.27") != R("0.83"), "b2 : l'erreur 0,83 est signalée")
tot, g = DN["classe"]
png = 1 - Fr(g, tot)
V.saisies(Q["b3"], png)
V.ok(png == Fr(21, 25) == R("0.84") and [R(r) if "/" not in r else Fr(r) for r in Q["b3"]["refusees"]] == [R("0.16"), 21, Fr(4, 25)]
     and FIG["b3_corrige"].count("circle (.17)") == 25 and FIG["b3_corrige"].count("otOrange!35") == 4,
     "b3 : 21/25 = 0,84 ; refusées 0,16 et 4/25 (gaucher), 21 (l'effectif) ; figure, 25 élèves dont 4 gauchers")
j30 = DN["jetons30"]
p7 = P(j30, lambda i: i % 7 == 0)
e4 = Q["b4"]["etapes"]
V.ok(j30 == list(range(1, 31)) and [i for i in j30 if i % 7 == 0] == [7, 14, 21, 28] and p7 == Fr(4, 30) == Fr(2, 15)
     and "$30$ issues" in e4[0] and "soit $4$" in e4[1] and r"\dfrac{4}{30}" in e4[2] and r"\dfrac{2}{15}" in e4[3] and "entre $0$ et $1$" in e4[4],
     "b4 : équiprobabilité → 4 issues → 4/30 → 2/15 → contrôle")
bb = dict(DN["bonbons"])
sachet = [k for k, v in bb.items() for _ in range(v)]
pf, pc, pm = (P(sachet, lambda b, k=k: b == k) for k in ("fraise", "citron", "menthe"))
V.ok(bb == {"fraise": 14, "citron": 18, "menthe": 8} and len(sachet) == 40, "b5 : 40 bonbons (14, 18, 8)")
V.cle(Q["b5"], [pf == R("0.35"), pf == Fr(1, 3), pc + pm == R("0.65"), 1 - pc == R("0.55"), pm == R("0.08")])
V.ok(pc == R("0.45") and pm == R("0.2") and P(sachet, lambda b: b != "citron") == R("0.55"), "b5 : citron 0,45 ; menthe 0,2 ; non citron 22/40")

V.titre("Quiz 3 : deux épreuves, fréquence")
issues_c1 = list(product("PF", range(1, 5)))
V.cle(Q["c1"], [len(issues_c1) == 8, len(issues_c1) == 6, len(issues_c1) == 4, len(issues_c1) == 16])
V.ok(all(f"${a}{b}$" in FIG["c1_corrige"] for a, b in issues_c1), "c1 : figure, les 8 issues au bout des chemins")
V.vf(Q["c2"], False)  # « forcément truqué » : 50 lancers ne prouvent rien
V.ok(Fr(14, 50) == R("0.28") and round(1 / 6, 2) == 0.17, "c2 : fréquence 14/50 = 0,28 ; 1/6 ≈ 0,17")
bl, ja = DN["boite"]
boite = ["B"] * bl + ["J"] * ja
tirages = [(boite[i], boite[k]) for i in range(len(boite)) for k in range(len(boite)) if i != k]
pbb = Fr(sum(1 for t in tirages if t == ("B", "B")), len(tirages))
V.saisies(Q["c3"], pbb)
V.ok(pbb == Fr(5, 7) * Fr(4, 6) == Fr(10, 21) and [Fr(r) for r in Q["c3"]["refusees"]] == [Fr(5, 7) ** 2, Fr(5, 7), Fr(4, 6)]
     and (bl, ja) == (5, 2) and FIG["c3_enonce"].count("circle (0.24)") == 7,
     "c3 : 10/21 (énumération des 42 tirages ordonnés) ; refusées 25/49 (avec remise), 5/7 et 2/3 (un seul tirage) ; figure, 7 jetons")
V.ok(all(t in FIG["c3_corrige"] for t in (r"$\dfrac{5}{7}$", r"$\dfrac{2}{7}$", r"$\dfrac{4}{6}$", r"$\dfrac{2}{6}$", r"$\dfrac{5}{6}$", r"$\dfrac{1}{6}$")),
     "c3 : figure, poids de l'arbre sans remise (5/7, 2/7 ; 4/6, 2/6 ; 5/6, 1/6)")
cases_c4 = list(product(range(1, 7), range(1, 5)))
fav = [(a, b) for a, b in cases_c4 if abs(a - b) == 1]
e5 = Q["c4"]["etapes"]
V.ok(len(cases_c4) == 24 and len(fav) == 7 and Fr(len(fav), 24) == Fr(7, 24)
     and "24" in e5[0] and "écart" in e5[1] and "$7$" in e5[2] and r"\dfrac{7}{24}" in e5[3],
     "c4 : 24 cases → écarts → 7 cases → 7/24")
V.ok(all(f"$({a}\\ ;\\ {b})$" in Q["c4"]["explication"] for a, b in fav), "c4 : les 7 cases favorables citées dans la correction")
f_haut = Fr(620, 1000)
V.cle(Q["c5"], [f_haut == R("0.62"), False, abs(f_haut - R("0.6")) < R("0.05"), False, 1 - f_haut == R("0.38")])

V.titre("Épreuve : la roue de la fête")
roue = DN["roue"]
V.ok(len(roue) == 10 and roue.count("R") == 1 and roue.count("J") == 4 and roue.count("B") == 5 and roue[0] == "R",
     "roue dessinée : 10 secteurs, 1 R, 4 J, 5 B")
pR, pJ, pB = (P(roue, lambda c, k=k: c == k) for k in "RJB")
V.ok((pR, pJ, pB) == (R("0.1"), R("0.4"), R("0.5")), "P(R) = 0,1 ; P(J) = 0,4 ; P(B) = 0,5")
evR, evB = {i for i, c in enumerate(roue) if c == "R"}, {i for i, c in enumerate(roue) if c == "B"}
V.cle(Q["x1"], [not (evR & evB) and evR | evB != set(range(10)), not (evR & evB) and evR | evB == set(range(10)), bool(evR & evB), False])
V.vf(Q["x2"], pJ == Fr(1, 3))
V.saisies(Q["x3"], 1 - pJ)
V.ok(1 - pJ == R("0.6") == pR + pB and [R(r) for r in Q["x3"]["refusees"]] == [pJ, 6, pB], "x3 : 0,6 ; refusées 0,4 (jaune), 6 (secteurs), 0,5 (bleu)")
deux = list(product(roue, roue))
pd = lambda evt: P(deux, evt)
meme = pd(lambda t: t[0] == t[1])
e4 = Q["x4"]["etapes"]
V.ok(meme == R("0.42") == pR ** 2 + pJ ** 2 + pB ** 2 and "0{,}01$ ; $0{,}16$ ; $0{,}25" in e4[2] and "0{,}42" in e4[3],
     "x4 : même couleur 0,01 + 0,16 + 0,25 = 0,42 (énumération des 100 couples)")
un = pd(lambda t: (t[0] == "R") + (t[1] == "R") == 1)
V.cle(Q["x5"], [un == R("0.18"), un == R("0.09"), un == R("0.2"), un == R("0.01")])
aucun = pd(lambda t: "R" not in t)
moins = pd(lambda t: "R" in t)
V.cle(Q["x6"], [aucun == R("0.81"), moins == R("0.19"), moins == R("0.2"), True, pd(lambda t: t == ("B", "B")) == 1])
V.ok(moins == 1 - aucun and pd(lambda t: t == ("B", "B")) == R("0.25") and pR + pR - pR * pR == moins,
     "x6 : au moins un = 1 − aucun ; 0,1 + 0,1 compte RR deux fois ; BB = 0,25")
V.ok(all(t in FIG["x4_corrige"] for t in ("$0{,}01$", "$0{,}16$", "$0{,}25$", "$0{,}2$", "$0{,}04$", "$0{,}05$")), "x4 : figure, produits des 9 chemins")
V.saisies(Q["x7"], 600 * pR)
V.ok(600 * pR == 60 and [R(r) for r in Q["x7"]["refusees"]] == [10, pR, 1], "x7 : 600 × 0,1 = 60 ; refusées 10, 0,1, 1")
rel = DN["releve"]
V.ok([(c, k) for c, k, _ in rel] == [("rouge", 24), ("jaune", 78), ("bleu", 98)] and sum(k for _, k, _ in rel) == 200
     and [R(p) for _, _, p in rel] == [pR, pJ, pB], "x8 : relevé 24 + 78 + 98 = 200 ; probabilités du tableau = celles de la roue")
fr = {c: Fr(k, 200) for c, k, _ in rel}
V.cle(Q["x8"], [fr["rouge"] == R("0.12"), False, fr["jaune"] == R("0.39") and fr["bleu"] == R("0.49"), True, False])
V.ok(max(abs(fr[c] - R(p)) for c, _, p in rel) == R("0.02"), "x8 : écarts entre fréquences et probabilités au plus 0,02")

V.titre("Résultats cités par leur contenu")
for q in V.QUESTIONS:
    if q["type"] == "multi":
        res = re.search(r"::: resultat\n(.*?)\n:::", q["explication"], re.S).group(1)
        V.ok(res.startswith("Vraies : ") and res.count(" ; ") == len(q["bonnes"]) - 1, f"{q['id']} : résultat « Vraies : … » ({len(q['bonnes'])} éléments)")

V.fin()
