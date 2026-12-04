# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Dénombrement » (MPSI, notion 473).

Tout est recalculé deux fois : par énumération complète des objets (itertools : listes, listes d'éléments
distincts, parties, applications, partages) et par les formules du cours ; affirmations générales testées sur
tous les petits ensembles ; choix, paires et étapes relus dans l'ordre ; valeurs des figures relues dans POINTS ;
données absentes du cours, des exercices et de la fiche.

    python verif_quiz.py
"""
import itertools as it
import math
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, FIG, POINTS, FM = V.Q, V.FIG, V.FIGM.POINTS, V.FIGM
EXO = V.QUIZ["quiz"][3]
EQ = {q["id"]: q for q in EXO["questions"]}
BS = chr(92)
C = math.comb
E9 = range(1, 10)


def textes(code):
    return [s.replace("\\strut ", "") for s in re.findall(r"\] at \([-0-9.,]+\) \{(.*)\};", code)]


def norm(s):
    s = s.replace("−", "-").replace(BS + "dfrac", BS + "frac").replace(BS + "dbinom", BS + "binom").replace("$", "").replace("’", "'")
    for p_, q_ in ((BS + "leqslant", BS + "le"), (BS + "geqslant", BS + "ge"), (BS + "gt", ">"), (BS + "lt", "<"),
                   (BS + "left", ""), (BS + "right", ""), (BS + ",", ""), (BS + ";", ""), (BS + " ", ""),
                   (BS + "displaystyle", ""), (BS + "mid", "|"), (BS + "bigl", ""), (BS + "bigr", ""),
                   (BS + "big", ""), (BS + "Big", "")):
        s = s.replace(p_, q_)
    return re.sub(r"\s+", "", s)


def entier(s):
    return int(norm(s).replace(BS, "").replace(",", ""))


def parties(E):
    E = list(E)
    return [frozenset(A) for r in range(len(E) + 1) for A in it.combinations(E, r)]


def applis(E, F):
    E = list(E)
    return [dict(zip(E, im)) for im in it.product(list(F), repeat=len(E))]


def injective(f):
    return len(set(f.values())) == len(f)


def surjective(f, F):
    return set(f.values()) == set(F)


# ================================================================ structure
V.titre("Structure")
V.structure()
V.ok(all("::: attention Erreur fréquente" in q["explication"] for q in V.QUESTIONS), "chaque question signale une erreur fréquente")
V.ok(all(re.search(r"^1\. \*\*", q["explication"]) and "\n2. **" in q["explication"] and "\n3. **" in q["explication"]
         for q in V.QUESTIONS), "chaque corrigé est rédigé en étapes numérotées (au moins trois)")
V.ok(all("(figure" in q["explication"] or "figure)" in q["explication"] for q in V.QUESTIONS), "chaque corrigé renvoie à son schéma")
V.ok(all(q.get("figure_corrige") in FIG for q in V.QUESTIONS), f"un schéma compilé dans chacun des {len(V.QUESTIONS)} corrigés")
rang_re = re.compile(r"(la|le) (1re|1er|2e|3e|4e|5e)( |,|\.)|choix [A-E]\b|(première|deuxième|seconde|troisième|"
                     r"quatrième|cinquième|dernière) (affirmation|proposition|réponse|égalité|ligne|fraction|suite|fonction|"
                     r"famille|partie|couple|vecteur|système|matrice|permutation|colonne|somme|inégalité)|\*\*(Le|La) dernier", re.I)
V.ok(not [q["id"] for q in V.QUESTIONS if rang_re.search(q["explication"] + q["enonce"])],
     "aucun choix cité par son rang (les choix sont mélangés à l'affichage)")
V.ok(not [q["id"] for q in V.QUESTIONS for e in q.get("etapes", []) if not e.endswith(".$")],
     "étapes d'ordre : le point final est dans la formule (pas de point seul en début de ligne)")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_474.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_412.txt").read_text(encoding="utf-8")
tout = cours + exos + fiche
romains = ("I", "II", "III", "IV")
P4 = V.QUIZ["parties"]
V.ok(len(P4) == 4 and all(f"## {r}. {p}" in cours for r, p in zip(romains, P4)) and "## V." not in cours,
     "parties = titres du cours (I à IV)")
QZ = V.QUIZ["quiz"][:3]
V.ok([bl["parties"] for bl in QZ] == [P4[0:2], P4[2:3], P4[3:4]], "les trois quiz se partagent les quatre parties (2 + 1 + 1)")
V.ok([bl["duree"] for bl in QZ] == [8, 8, 8], "durées : 8 min par quiz (au plus deux parties chacun)")
for bl in QZ:
    types = [q["type"] for q in bl["questions"]]
    V.ok(len(types) == 5 and {"qcm", "vf", "saisie", "multi"} <= set(types) and ({"associer", "ordre"} & set(types)),
         f"« {bl['titre']} » : 5 questions, qcm, vf, saisie, multi et associer ou ordre")
    niv = [q["niveau"][0] for q in bl["questions"]]
    V.ok(niv == sorted(niv, key="DEA".index) and set(niv) == set("DEA"), f"« {bl['titre']} » : Découverte → Entraînement → Approfondissement")
    V.ok({q["partie"] for q in bl["questions"]} == set(bl["parties"]), f"« {bl['titre']} » : chaque partie a au moins une question")
V.ok(EXO["parties"] == P4, "l'épreuve porte sur les quatre parties")
V.ok({q["partie"] for q in EXO["questions"]} == set(EXO["parties"]) and len(EXO["questions"]) == 8,
     "l'épreuve a une question dans chacune de ses parties (8 questions)")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(EXO["duree"] <= 30 and not EXO.get("contexte_figure"), "épreuve : 30 min au plus ; pas de figure de contexte (aucune réponse dévoilée)")
V.ok("{" not in EXO["titre"] and "^" not in EXO["titre"], "titre de l'épreuve en texte simple (pas de formule brute)")
vfs = [q["reponse"] for q in V.QUESTIONS if q["type"] == "vf"]
V.ok(vfs.count(True) >= 2 and vfs.count(False) >= 2, "vrai-faux : réponses vraies et fausses mêlées")

# --- données absentes des sources
enonces = " ".join(q["enonce"] + " " + " ".join(q.get("choix", []) + q.get("gauche", []) + q.get("droite", []) + q.get("etapes", []))
                   for q in V.QUESTIONS) + " " + EXO["contexte"]
tout_txt = enonces + " ".join(q["explication"] for q in V.QUESTIONS)
DONNEES = [
    r"18 \le k \le 96", r"|A| = 12", r"|A \cup B| = 17", r"somme égale à $7$", r"|F| = 6", r"|E| = 10", r"|E| = 21",
    r"$7$ lettres A, B, C, D, E, F, G", r"$12$ éléments", r"$7$ femmes et $5$ hommes", r"$11$ joueurs",
    r"p\binom{n}{p} = n\binom{n-1}{p-1}", r"\binom{7}{3}$ listes", r"\sum_{k=0}^{8}", r"$14$ boules", r"$4$ parfums",
    r"codes de $5$ chiffres", r"au moins un $7$", r"\binom{2n}{2} = 2\binom{n}{2} + n^2", r"$12$ filles et $15$ garçons",
    r"table ronde", r"ELLE", r"binômes", r"$4$ droites horizontales", r"E = \{1, 2, \dots, 9\}", r"somme paire",
    r"9^2 = 81", r"2^9 - 2^5 = 480", r"9^3 - 8^3", r"= 1680", r"m \le 7", r"|A| = 6",
]
absentes = [d for d in DONNEES if norm(d) not in norm(enonces)]
V.ok(not absentes, f"les {len(DONNEES)} données contrôlées figurent bien dans les énoncés {absentes}")
reprises = [d for d in DONNEES if norm(d) in norm(tout)]
V.ok(not reprises, f"aucune des {len(DONNEES)} données des énoncés n'est reprise des sources {reprises}")
deja = [r"ANANAS", r"n2^{n-1}", r"\binom{2n}{n}", r"A \subset B", r"croissants", r"$45$ étudiants", r"$8 \times 7 \times 6 = 336$",
        r"\binom{10}{3} - \binom{6}{3}", r"multiples de $6$"]
V.ok(all(norm(d) in norm(tout) for d in deja) and not [d for d in deja if norm(d) in norm(tout_txt)],
     "exemples relevés dans les sources (ANANAS, parties pointées, Vandermonde, parties emboîtées, croissants, "
     "classe de 45, podium, étagère, multiples de 6 et 10) : aucun n'est repris")

# ================================================================ quiz 1
V.titre("Quiz 1 : cardinaux, applications et parties")
pairs_ = [k for k in range(18, 97) if k % 2 == 0]
c_a1 = [entier(c) for c in Q["a1"]["choix"]]
V.cle(Q["a1"], [c == len(pairs_) for c in c_a1])
V.ok(len(pairs_) == 40 == 48 - 9 + 1 and c_a1[1] == (96 - 18) // 2 and c_a1[2] == 96 - 18 and c_a1[3] == 96 - 18 + 1
     and POINTS["a1"] == (40, 18, 96), "a1 : 40 pairs (j de 9 à 48) ; 39, 78, 79 = erreurs des piquets ; tableau")
ok2 = all(len(A | B) != 17 or len(A & B) == 4 for A in [frozenset(range(12))] for B in
          [frozenset(range(12 - i, 21 - i)) for i in range(10)] if len(B) == 9)
V.vf(Q["a2"], ok2 and 12 + 9 - 17 == 4)
V.ok(POINTS["a2"] == (8, 4, 5) and len(frozenset(range(12)) | frozenset(range(8, 17))) == 17,
     "a2 : |A ∩ B| = 12 + 9 − 17 = 4 (exemple A = {0..11}, B = {8..16}) ; zones 8, 4, 5")
D2 = list(it.product(range(1, 7), repeat=2))
cA3 = {c for c in D2 if 6 in c}
cB3 = {c for c in D2 if sum(c) == 7}
V.saisies(Q["a3"], len(cA3 | cB3), 0)
V.ok(len(cA3) == 11 and len(cB3) == 6 and cA3 & cB3 == {(1, 6), (6, 1)} and len(cA3 | cB3) == 15 and len(cA3) + len(cB3) == 17
     and POINTS["a3"] == (11, 6, 2, 15), "a3 : 11 + 6 − 2 = 15 couples (énumération des 36) ; 17 = sans retirer l'intersection ; tableau")
E3, F6 = range(3), range(6)
v4 = [len(applis(E3, F6)), len(applis(F6, E3)), sum(1 for f in applis(E3, F6) if injective(f)), len(parties(F6))]
V.ok([norm(g) for g in Q["a4"]["gauche"]] == [norm(t) for t in ("les applications de $E$ dans $F$", "les applications de $F$ dans $E$",
                                                                  "les injections de $E$ dans $F$", "les parties de $F$")]
     and [entier(d) for d in Q["a4"]["droite"]] == v4 == [216, 729, 120, 64] and POINTS["a4"] == tuple(v4),
     "a4 : 216, 729, 120, 64 obtenus par énumération (paires dans l'ordre) ; tableau")
pet = [(range(p), range(n)) for p in range(0, 5) for n in range(0, 5)]
t0 = all(injective(f) for E_, F_ in pet if len(E_) == len(F_) for f in applis(E_, F_) if surjective(f, F_))
t1 = all(len(E_) <= len(F_) for E_, F_ in pet for f in applis(E_, F_) if injective(f))
t2 = all(injective(f) for E_, F_ in pet if len(E_) <= len(F_) for f in applis(E_, F_))
t3 = all(max(list(f.values()).count(y) for y in range(3)) >= 4 for f in [dict(zip(range(10), im)) for im in it.product(range(3), repeat=10)])
t4 = 21 // 3 == 6
V.cle(Q["a5"], [t0, t1, t2, t3, t4])
V.ok(21 // 3 == 7 and POINTS["a5"] == (10, 9), "a5 : testé sur toutes les applications entre ensembles de 0 à 4 éléments ; "
     "les 3¹⁰ applications de 10 éléments dans 3 ; bergers : |F| = 7 ; figure")

# ================================================================ quiz 2
V.titre("Quiz 2 : listes et combinaisons")
mots = list(it.product("ABCDEFG", repeat=4))
c_b1 = [entier(c) for c in Q["b1"]["choix"]]
V.cle(Q["b1"], [c == len(mots) for c in c_b1])
V.ok(len(mots) == 2401 and c_b1[1] == len(list(it.permutations("ABCDEFG", 4))) and c_b1[2] == C(7, 4) and c_b1[3] == 4 ** 7
     and POINTS["b1"] == 2401, "b1 : 7⁴ = 2401 ; 840 sans répétition, 35 parties, 4⁷ exposant inversé ; schéma")
P12 = parties(range(12))
n3, n9 = sum(1 for A in P12 if len(A) == 3), sum(1 for A in P12 if len(A) == 9)
V.vf(Q["b2"], n3 == n9)
V.ok(n3 == 220 and {frozenset(range(12)) - A for A in P12 if len(A) == 3} == {A for A in P12 if len(A) == 9}
     and POINTS["b2"][:2] == (220, 220), "b2 : A ↦ E \\ A échange les 220 parties à 3 et à 9 éléments ; schéma")
grp = [("f", i) for i in range(7)] + [("h", i) for i in range(5)]
com2 = sum(1 for c in it.combinations(grp, 4) if sum(1 for p in c if p[0] == "f") == 2)
V.saisies(Q["b3"], com2, 0)
V.ok(com2 == 210 == C(7, 2) * C(5, 2) and C(12, 4) == 495 and POINTS["b3"] == (21, 10, 210),
     "b3 : 210 comités (énumération des 495) ; 31 = somme au lieu du produit ; schéma")
l3 = list(it.permutations(range(11), 3))
tr = {frozenset(l) for l in l3}
ant = {A: sum(1 for l in l3 if frozenset(l) == A) for A in list(tr)[:20]}
et_b4 = Q["b4"]["etapes"]
V.ok(len(l3) == 990 and len(tr) == 165 == C(11, 3) and set(ant.values()) == {6}
     and [e.split()[0] for e in et_b4] == ["Compter", "Associer", "Compter", "Diviser"] and et_b4[3].endswith("165.$")
     and POINTS["b4"] == (990, 6, 165), "b4 : 990 listes, 6 antécédents par trio, 165 trios (énumération) ; étapes dans l'ordre ; schéma")
s0 = len(parties(range(5))) == 32 and sum(1 for A in parties(range(5)) if len(A) == 2) == 10
s1 = len(list(it.permutations(range(5)))) == 5 ** 5
s2 = all(p * C(n, p) == n * C(n - 1, p - 1) for n in range(1, 15) for p in range(1, n + 1))
s2b = all(sum(1 for A in parties(range(n)) if len(A) == p) * p
          == len([(A, c) for A in parties(range(n)) if len(A) == p for c in A]) == n * C(n - 1, p - 1)
          for n in range(1, 7) for p in range(1, n + 1))
s3 = len(list(it.permutations(range(7), 3))) == C(7, 3)
s4 = sum(C(8, k) for k in range(9)) == 256
V.cle(Q["b5"], [s0, s1, s2, s3, s4])
V.ok(s2b and POINTS["b5"] == (32, 10, 120, 20, 20, 210, 35, 256),
     "b5 : comités à capitaine énumérés pour n ≤ 6 ; 5! = 120 ; 210 listes contre 35 parties ; 2⁸ = 256 ; tableau")

# ================================================================ quiz 3
V.titre("Quiz 3 : méthodes de dénombrement")
u = range(14)
v_c1 = (len(list(it.product(u, repeat=3))), len(list(it.permutations(u, 3))), len(list(it.combinations(u, 3))))
c_c1 = [entier(c) for c in Q["c1"]["choix"]]
V.cle(Q["c1"], [c == v_c1[2] for c in c_c1])
V.ok(v_c1 == (2744, 2184, 364) and c_c1[1:3] == [2744, 2184] and c_c1[3] == 14 * 3 and POINTS["c1"] == v_c1,
     "c1 : 364 parties ; 2744 avec remise, 2184 sans remise ; tableau")
cornets = list(it.combinations_with_replacement(range(4), 2))
V.vf(Q["c2"], len(cornets) == C(4, 2))
V.ok(len(cornets) == 10 == C(4, 2) + 4 and POINTS["c2"] == (10, 6), "c2 : 10 cornets = 6 + 4 (énumération) ; tableau")
codes = sum(1 for c in it.product(range(10), repeat=5) if 7 in c)
V.saisies(Q["c3"], codes, 0)
un7 = sum(1 for c in it.product(range(10), repeat=5) if c.count(7) == 1)
V.ok(codes == 40951 == 10 ** 5 - 9 ** 5 and un7 == 32805 and POINTS["c3"] == (100000, 59049, 40951),
     "c3 : 40 951 codes (énumération des 100 000) ; 32 805 = exactement un 7 ; 50 000 = recomptage ; schéma")
ok_c4 = True
for n in range(2, 8):
    el = [("g", i) for i in range(n)] + [("f", i) for i in range(n)]
    pr = list(it.combinations(el, 2))
    cas = [sum(1 for p in pr if sum(1 for q in p if q[0] == "f") == k) for k in range(3)]
    ok_c4 = ok_c4 and cas == [C(n, 2), n * n, C(n, 2)] and len(pr) == C(2 * n, 2) == 2 * C(n, 2) + n * n
et_c4 = Q["c4"]["etapes"]
V.ok(ok_c4 and [e.split()[0] for e in et_c4] == ["Compter", "Classer", "Compter", "Additionner"]
     and POINTS["c4"] == ([3, 9, 3], 15), "c4 : paires classées par nombre de filles, pour n = 2 à 7 ; étapes dans l'ordre ; tableau")
cl = [("f", i) for i in range(12)] + [("g", i) for i in range(15)]
juste = sum(1 for c in it.combinations(cl, 3) if any(p[0] == "f" for p in c))
faux_ = 12 * C(26, 2)
r0 = faux_ != juste
pl = list(it.permutations(range(6)))
orbites = {min(tuple(p[(i + k) % 6] for i in range(6)) for k in range(6)) for p in pl}
r1 = len(orbites) == 120
r2 = len(set(it.permutations("ELLE"))) == 24
part_b = {frozenset(frozenset(p[2 * i:2 * i + 2]) for i in range(3)) for p in pl}
r3 = len(part_b) == 90
rect = sum(1 for h in it.combinations(range(4), 2) for w in it.combinations(range(5), 2))
r4 = rect == 60
V.cle(Q["c5"], [r0, r1, r2, r3, r4])
V.ok(juste == 2470 and faux_ == 3900 and len(set(it.permutations("ELLE"))) == 6 and len(part_b) == 15
     and POINTS["c5"] == (2470, 3900, 120, 6, 15, 60),
     "c5 : 2470 groupes avec une fille (énumération), 3900 par le faux calcul ; 120 placements à rotation près ; "
     "ELLE : 6 ; 15 répartitions en binômes ; 60 rectangles ; tableau")

# ================================================================ épreuve
V.titre("Épreuve : compter dans {1, …, 9}")
PE = parties(E9)
A1 = {k for k in E9 if k % 2 == 0}
B1 = {k for k in E9 if k % 3 == 0}
c_x1 = [entier(c) for c in EQ["x1"]["choix"]]
V.cle(EQ["x1"], [c == len(A1 | B1) for c in c_x1])
V.ok(len(A1 | B1) == 6 and c_x1[1] == len(A1) + len(B1) and POINTS["x1"][4] == 6 and POINTS["x1"][3] == [1, 5, 7],
     "x1 : |{2, 3, 4, 6, 8, 9}| = 6 ; 7 = intersection comptée deux fois ; diagramme")
apps = list(it.product((0, 1), repeat=9))
V.vf(EQ["x2"], len(apps) == 81)
V.ok(len(apps) == 512 == len(PE) and len(list(it.product(E9, repeat=2))) == 81 and POINTS["x2"] == (512, 81),
     "x2 : 2⁹ = 512 applications de E dans {0, 1} (autant que de parties) ; 81 = sens inverse ; tableau")
p3 = [A for A in PE if len(A) == 3]
spaire = sum(1 for A in p3 if sum(A) % 2 == 0)
V.saisies(EQ["x3"], spaire, 0)
V.ok(spaire == 44 == C(4, 3) + C(5, 2) * 4 and len(p3) == 84 and POINTS["x3"] == ([4, 30, 40, 10], 44, 84),
     "x3 : 44 parties de somme paire (énumération des 84) ; 40 = cas « trois pairs » oublié ; tableau")
v_x4 = [len(list(it.product(E9, repeat=3))), len(list(it.permutations(E9, 3))), len(p3), len(PE)]
V.ok([norm(g) for g in EQ["x4"]["gauche"]] == [norm(t) for t in ("les listes de $3$ éléments de $E$", "les listes de $3$ éléments distincts de $E$",
                                                                   "les parties de $E$ à $3$ éléments", "les parties de $E$")]
     and [entier(d) for d in EQ["x4"]["droite"]] == v_x4 == [729, 504, 84, 512] and POINTS["x4"] == tuple(v_x4),
     "x4 : 729, 504, 84, 512 par énumération (paires dans l'ordre) ; tableau")
g = {A: len(A) for A in PE}
surj = set(g.values()) == set(range(10))
inj = len(set(g.values())) == len(PE)
V.cle(EQ["x5"], [surj and not inj, inj and not surj, inj and surj, not inj and not surj])
V.ok(POINTS["x5"] == [C(9, k) for k in range(10)] and max(POINTS["x5"]) == 126 and sum(POINTS["x5"]) == 512,
     "x5 : g surjective (chaque k de 0 à 9 atteint), pas injective (512 > 10) ; antécédents C(9, k) ; diagramme")
y0 = sum(1 for A in PE if any(k % 2 == 0 for k in A)) == 2 ** 9 - 2 ** 5 == 480
y1 = sum(1 for A in p3 if any(k % 2 == 0 for k in A)) == 4 * C(8, 2)
y2 = sum(1 for l in it.product(E9, repeat=3) if 9 in l) == 9 ** 3 - 8 ** 3
part3 = {frozenset(frozenset(p[3 * i:3 * i + 3]) for i in range(3)) for p in it.permutations(E9)}
y3 = len(part3) == 1680
y4 = sum(1 for A in PE if {1, 2} <= A) == 2 ** 7
V.cle(EQ["x6"], [y0, y1, y2, y3, y4])
V.ok(len(part3) == 280 and sum(1 for A in p3 if any(k % 2 == 0 for k in A)) == 74 and 4 * C(8, 2) == 112
     and POINTS["x6"] == (480, 74, 112, 217, 280, 128),
     "x6 : 480, 217, 128 justes ; 74 et non 112 ; 280 partages (énumération des 9! rangements) et non 1680 ; tableau")
p4 = [A for A in PE if len(A) == 4]
m7 = sum(1 for A in p4 if max(A) <= 7)
V.saisies(EQ["x7"], m7, 0)
V.ok(m7 == 35 == C(7, 4) == sum(C(m - 1, 3) for m in range(4, 8)) and sum(1 for A in p4 if max(A) == 7) == 20
     and POINTS["x7"][1] == 35 and POINTS["x7"][0] == {m: C(m - 1, 3) for m in range(4, 10)},
     "x7 : 1 + 4 + 10 + 20 = 35 = C(7, 4) (énumération) ; 20 = cas m = 7 seul ; tableau")
z0 = all(A == frozenset(E9) for A in PE if len(A) == 9)
z1 = all(len(A - B) == len(A) - len(B) for A in PE for B in PE)
z2 = len(list(it.product(E9, repeat=2))) == 81
z3 = any(len(A) + len(frozenset(E9) - A) == 10 for A in PE)
z4 = all(len(A & B) >= 2 for A in PE if len(A) == 6 for B in PE if len(B) == 5)
V.cle(EQ["x8"], [z0, z1, z2, z3, z4])
V.ok(min(len(A & B) for A in PE if len(A) == 6 for B in PE if len(B) == 5) == 2 == POINTS["x8"],
     "x8 : testé sur toutes les parties de E ; |A ∩ B| ≥ 2 atteint ; diagramme")

# ================================================================ figures
V.titre("Figures")
larg = [nom for nom, code in FIG.items() for s in textes(code) if "\\lt" in s or "\\gt" in s]
V.ok(not larg, f"aucune commande \\lt ou \\gt dans les figures (inconnues de LaTeX) {larg}")
V.ok(sorted(FIG) == sorted(f"{q['id']}_corrige" for q in V.QUESTIONS), f"{len(FIG)} figures : un corrigé par question")

V.fin()
