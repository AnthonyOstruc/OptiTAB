# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Vocabulaire ensembliste et logique » (mathématiques Seconde, notion 568).

Les ensembles sont construits élément par élément (population du sondage, adhérents du club, produit cartésien) et
leurs cardinaux recomptés ; les intervalles sont testés entier par entier ; chaque proposition, négation,
implication, réciproque ou contraposée est évaluée sur des grilles de valeurs (rationnels exacts) ou sur toutes les
situations possibles (tableaux de vérité, toutes les répartitions des trains, toutes les parties d'un petit
ensemble) ; la primalité est testée par divisions ; valeurs des figures relues dans POINTS ; figures d'énoncé sans
vert ni réponse ; données absentes du cours, des exercices et de la fiche.

    python verif_quiz.py
"""
import itertools
import re
import sys
from fractions import Fraction as Fr
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, FIG, POINTS = V.Q, V.FIG, V.FIGM.POINTS
EXO = V.QUIZ["quiz"][3]
BS = chr(92)
GRILLE = [Fr(k, 4) for k in range(-40, 41)]          # réels testés : de −10 à 10 par pas de 1/4


def textes(code):
    return [t.replace("\\strut ", "") for t in re.findall(r"\] at \([-0-9.,]+\) \{(.*)\};", code)]


def entier(t):
    m = re.fullmatch(r"\$(-?\d+)\$", t.strip())
    return int(m.group(1)) if m else None


def premier(n):
    return n >= 2 and all(n % d for d in range(2, int(n ** 0.5) + 1))


def implique(p, q, valeurs):
    return all(q(v) for v in valeurs if p(v))


def equivalentes(p, q, valeurs):
    return all(bool(p(v)) == bool(q(v)) for v in valeurs)


# ================================================================ structure
V.titre("Structure")
V.structure()
V.ok(all("::: attention Erreur fréquente" in q["explication"] for q in V.QUESTIONS), "chaque question signale une erreur fréquente")
V.ok(all(re.search(r"^1\. \*\*", q["explication"]) and "\n2. **" in q["explication"] and "\n3. **" in q["explication"]
         for q in V.QUESTIONS), "chaque corrigé est rédigé en étapes numérotées (au moins trois)")
V.ok(all("(figure" in q["explication"] or "figure)" in q["explication"] for q in V.QUESTIONS), "chaque corrigé renvoie à son schéma")
V.ok(all(q.get("figure_corrige") in FIG for q in V.QUESTIONS), f"un schéma compilé dans chacun des {len(V.QUESTIONS)} corrigés")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_570.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_508.txt").read_text(encoding="utf-8")
tout = cours + exos + fiche
romains = ("I", "II", "III", "IV", "V", "VI", "VII")
P7 = V.QUIZ["parties"]
V.ok(len(P7) == 7 and all(f"## {r}. {p}" in cours for r, p in zip(romains, P7)) and "## VIII." not in cours,
     "parties = titres du cours (I à VII)")
QZ = V.QUIZ["quiz"][:3]
V.ok([b["parties"] for b in QZ] == [P7[0:3], P7[3:5], P7[5:7]], "les trois quiz se partagent les sept parties (3 + 2 + 2)")
for b in QZ:
    types = [q["type"] for q in b["questions"]]
    V.ok(len(types) == 5 and {"qcm", "vf", "saisie", "multi"} <= set(types) and ({"associer", "ordre"} & set(types)),
         f"« {b['titre']} » : 5 questions, qcm, vf, saisie, multi et associer ou ordre")
    niv = [q["niveau"][0] for q in b["questions"]]
    V.ok(niv == sorted(niv, key="DEA".index) and set(niv) == set("DEA"), f"« {b['titre']} » : Découverte → Entraînement → Approfondissement")
V.ok(EXO["parties"] == P7[1:7], "l'épreuve porte sur les parties II à VII")
V.ok({q["partie"] for q in EXO["questions"]} == set(EXO["parties"]) and len(EXO["questions"]) == 8,
     "l'épreuve a au moins une question dans chacune de ses parties (8 questions)")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(EXO["duree"] <= 30, "épreuve : 30 min au plus")


# --- données absentes des sources
def norm(t):
    t = t.replace("−", "-").replace(BS + "dfrac", BS + "frac").replace("$", "").replace("’", "'")
    for a, b in ((BS + "leqslant", BS + "le"), (BS + "geqslant", BS + "ge"), (BS + "gt", ">"), (BS + "lt", "<"),
                 (BS + "mathopen{]}", "]"), (BS + ",", ""), (BS + ";", "")):
        t = t.replace(a, b)
    return re.sub(r"\s+", "", t)


enonces = " ".join(q["enonce"] + " " + " ".join(q.get("choix", []) + q.get("gauche", []) + q.get("droite", []) + q.get("etapes", []))
                   for q in V.QUESTIONS) + " " + EXO["contexte"]
DONNEES = ["-\\dfrac{9}{4}", "\\dfrac{14}{8}", "[-5\\,;2[", "]-1\\,;6]", "$42$ adhérents", "$22$ jouent au tennis",
           "$14$ au badminton", "\\{2\\,;3\\,;7\\,;8\\}", "\\{x\\,;y\\,;z\\}", "x \\le -2", "trains de la journée",
           "n \\gt 6", "x^2 = 25", "x \\gt 4 \\Rightarrow x \\gt 1", "x^3 \\ge x", "multiple de $10$", "n^2 + n + 11",
           "deux angles obtus", "$120$ élèves", "\\mathrm{Card}(A) = 70", "\\mathrm{Card}(B) = 85",
           "\\mathrm{Card}(A \\cap B) = 48"]
absentes = [d for d in DONNEES if norm(d) not in norm(enonces)]
V.ok(not absentes, f"les {len(DONNEES)} données contrôlées figurent bien dans les énoncés {absentes}")
reprises = [d for d in DONNEES if norm(d) in norm(tout)]
V.ok(not reprises, f"aucune des {len(DONNEES)} données des énoncés n'est reprise des sources {reprises}")
for mot in ("tennis", "badminton", "train", "cantine", "sondage", "obtus"):
    V.ok(mot not in tout.lower(), f"« {mot} » absent du cours, des exercices et de la fiche")

# ================================================================ quiz 1
V.titre("Quiz 1 : ensembles, intervalles, cardinaux")


def decimal(r):
    d = Fr(r).denominator
    for p in (2, 5):
        while d % p == 0:
            d //= p
    return d == 1


def plus_petit(r):
    r = Fr(r)
    if r.denominator == 1:
        return "N" if r >= 0 else "Z"
    return "D" if decimal(r) else "Q"


v1 = Fr(-9, 4)
ens = {"\\mathbb{D}": "D", "\\mathbb{Z}": "Z", "\\mathbb{Q}": "Q", "\\mathbb{N}": "N"}
V.cle(Q["a1"], [ens[c.strip("$")] == plus_petit(v1) for c in Q["a1"]["choix"]])
V.ok(v1 == Fr(-225, 100) and float(v1) == -2.25 and POINTS["a1"] == v1, "a1 : −9/4 = −225/100 = −2,25, décimal non entier")

v2 = Fr(14, 8)
V.vf(Q["a2"], decimal(v2))
V.ok(v2 == Fr(7, 4) == Fr(175, 100) and POINTS["a2"] == v2 and not decimal(Fr(1, 3)), "a2 : 14/8 = 7/4 = 1,75 ; 1/3 n'est pas décimal")


def dans(v, a, ga, b, gb):
    return (a < v or (ga == "f" and v == a)) and (v < b or (gb == "f" and v == b))


V.ok("[-5\\,;2[" in Q["a3"]["enonce"] and "\\mathopen{]}-1\\,;6]" in Q["a3"]["enonce"], "a3 : I = [−5 ; 2[ et J = ]−1 ; 6] dans l'énoncé")
Z = range(-20, 21)
inter3 = [n for n in Z if dans(n, -5, "f", 2, "o") and dans(n, -1, "o", 6, "f")]
V.saisies(Q["a3"], len(inter3), 0)
large3 = [n for n in Z if -1 <= n <= 2]
V.ok(inter3 == [0, 1] and POINTS["a3"] == inter3 and len(large3) == 4
     and all(dans(Fr(k, 10), -1, "o", 2, "o") == (dans(Fr(k, 10), -5, "f", 2, "o") and dans(Fr(k, 10), -1, "o", 6, "f")) for k in range(-80, 80)),
     "a3 : I ∩ J = ]−1 ; 2[ (testé au dixième), entiers 0 et 1 ; en gardant les bornes on en compterait 4")

club = [("T", "B")] * 5 + [("T",)] * 17 + [("B",)] * 9 + [()] * 11
T4 = {i for i, m in enumerate(club) if "T" in m}
B4 = {i for i, m in enumerate(club) if "B" in m}
V.ok((len(club), len(T4), len(B4), len(T4 & B4)) == (42, 22, 14, 5), "a4 : club reconstruit adhérent par adhérent : 42, 22, 14, 5")
tout4 = set(range(len(club)))
calc4 = [len(T4 - B4), len(B4 - T4), len(T4 | B4), len(tout4 - (T4 | B4))]
V.ok([entier(d) for d in Q["a4"]["droite"]] == calc4 and POINTS["a4"] == tuple(calc4), f"a4 : effectifs {calc4} associés dans l'ordre")
V.ok(len(set(calc4)) == 4 and 22 + 14 == 36, "a4 : quatre effectifs distincts ; 22 + 14 = 36 compterait deux fois les 5")
tex4 = textes(FIG["a4_enonce"])
V.ok(not any(f"${v}$" in t for t in tex4 for v in calc4) and "$5$" in tex4, "a4_enonce : données seulement (5 au centre), aucun effectif cherché")

A5, B5 = [2, 3, 7, 8], ["x", "y", "z"]
AB = list(itertools.product(A5, B5))
BA = list(itertools.product(B5, A5))
v5 = [len(AB) == 12, ("x", 2) in AB, (7, "z") in AB, len(BA) == len(AB), len(set(A5) | set(B5)) == 12]
V.cle(Q["a5"], v5)
V.ok(len(set(map(str, A5)) | set(B5)) == 7 and POINTS["a5"] == AB, "a5 : A × B a 12 couples ; A ∪ B a 7 éléments")

# ================================================================ quiz 2
V.titre("Quiz 2 : négation et implication")
p1 = lambda x: x <= -2  # noqa: E731
c1 = [lambda x: x > -2, lambda x: x >= -2, lambda x: x < -2, lambda x: x >= 2]
V.ok([c.strip("$") for c in Q["b1"]["choix"]] == ["x \\gt -2", "x \\ge -2", "x \\lt -2", "x \\ge 2"], "b1 : choix relus")
V.cle(Q["b1"], [equivalentes(c, lambda x: not p1(x), GRILLE) for c in c1])
V.ok(p1(-2) and c1[1](-2), "b1 : −2 vérifierait à la fois x ≤ −2 et x ≥ −2 (erreur fréquente)")

confs = list(itertools.product([True, False], repeat=6))
neg_ok = all((not all(c)) == (not all(c)) for c in confs)
aucun_neg = all((not all(c)) == all(not t for t in c) for c in confs)
V.vf(Q["b2"], aucun_neg)
t2 = POINTS["b2"]
V.ok(neg_ok and len(t2) == 6 and t2.count(False) == 1 and not all(t2) and not all(not t for t in t2),
     "b2 : sur les 64 répartitions, « aucun » n'est pas la négation de « tous » ; avec un seul retard, les deux sont fausses")

E3 = range(1, 11)
P3 = {n: n % 2 == 0 or n > 6 for n in E3}
non3 = [n for n in E3 if not P3[n]]
V.ok(all((not P3[n]) == (n % 2 == 1 and n <= 6) for n in E3), "b3 : non « pair ou > 6 » = « impair et ≤ 6 » (testé de 1 à 10)")
V.saisies(Q["b3"], len(non3), 0)
garde_ou = [n for n in E3 if n % 2 == 1 or n <= 6]
V.ok(non3 == [1, 3, 5] and POINTS["b3"] == non3 and sum(P3.values()) == 7 and len(garde_ou) == 8,
     "b3 : 1, 3, 5 ; P vraie pour 7 entiers ; « impair ou ≤ 6 » vrai pour 8 (erreur fréquente)")

Pb = lambda x: x == 5  # noqa: E731
Qb = lambda x: x * x == 25  # noqa: E731
formes = {"implication": (Pb, Qb), "réciproque": (Qb, Pb), "contraposée": (lambda x: not Qb(x), lambda x: not Pb(x))}
G4 = GRILLE + [Fr(-5), Fr(5)]


def lire_si(t):
    m = re.fullmatch(r"« Si \$(.*)\$, alors \$(.*)\$ »", t)
    return m.groups() if m else None


traduc = {"x = 5": Pb, "x^2 = 25": Qb, "x^2 \\neq 25": lambda x: not Qb(x), "x \\neq 5": lambda x: not Pb(x)}
role4 = []
for g in Q["b4"]["gauche"]:
    si = lire_si(g)
    if si:
        h, c = traduc[si[0]], traduc[si[1]]
        role = [r for r, (hh, cc) in formes.items() if equivalentes(h, hh, G4) and equivalentes(c, cc, G4)]
        role4.append(role[0] if len(role) == 1 else None)
    else:
        m = re.fullmatch(r"« \$(.*)\$ et \$(.*)\$ »", g)
        h, c = traduc[m.group(1)], traduc[m.group(2)]
        role4.append("cas" if equivalentes(lambda x: h(x) and c(x), lambda x: Pb(x) and not Qb(x), G4) else None)
attendu4 = {"réciproque": "La réciproque", "contraposée": "La contraposée", "cas": "Le seul cas qui rendrait l'implication fausse",
            "implication": "L'implication elle-même"}
V.ok([attendu4.get(r) for r in role4] == Q["b4"]["droite"], f"b4 : rôles reconnus {role4}, associés dans l'ordre")
imp4, rec4, con4 = (implique(h, c, G4) for h, c in formes.values())
cas4 = [x for x in G4 if Pb(x) and not Qb(x)]
V.ok(imp4 and not rec4 and con4 and not cas4 and Qb(Fr(-5)) and POINTS["b4"] == (True, False, True, []),
     "b4 : implication et contraposée vraies, réciproque fausse (x = −5), le cas « x = 5 et x² ≠ 25 » n'arrive jamais")

g4, g1 = (lambda x: x > 4), (lambda x: x > 1)
v5b = [implique(g1, g4, GRILLE), implique(g4, g1, GRILLE), implique(g1, g4, GRILLE), implique(g4, g1, GRILLE),
       implique(lambda x: x <= 1, lambda x: x <= 4, GRILLE)]
V.cle(Q["b5"], v5b)
V.ok(g1(2) and not g4(2) and POINTS["b5"] == (True, False), "b5 : x = 2 contredit la réciproque (point orange du schéma)")

# ================================================================ quiz 3
V.titre("Quiz 3 : raisonner")
h = Fr(1, 2)
v1c = [h ** 3 < h, 2 ** 3 < 2, all(x ** 3 < x for x in GRILLE), any(x ** 3 < x for x in (1, 2, 3))]
V.cle(Q["c1"], v1c)
V.ok(h ** 3 == Fr(1, 8) and [(v, v ** 3, v ** 3 >= v) for v in (Fr(2), Fr(1), h)] == POINTS["c1"],
     "c1 : 0,5³ = 0,125 < 0,5 ; tableau du schéma recalculé")

N = range(-200, 201)
imp2 = implique(lambda n: n % 10 == 0, lambda n: n % 2 == 0, N)
rec2 = implique(lambda n: n % 2 == 0, lambda n: n % 10 == 0, N)
V.vf(Q["c2"], rec2)
V.ok(imp2 and 12 % 2 == 0 and 12 % 10 != 0 and POINTS["c2"] == (True, False, True)
     and implique(lambda n: n % 2 == 1, lambda n: n % 10 != 0, N), "c2 : implication vraie, réciproque fausse (12), contraposée vraie")

vals3 = [(n, n * n + n + 11) for n in range(0, 11)]
ce3 = next(n for n in range(0, 100) if not premier(n * n + n + 11))
V.saisies(Q["c3"], ce3, 0)
V.ok(ce3 == 10 and 10 * 10 + 10 + 11 == 121 == 11 * 11 and POINTS["c3"] == vals3
     and [v for _n, v in vals3[:10]] == [11, 13, 17, 23, 31, 41, 53, 67, 83, 101] and all(premier(v) for _n, v in vals3[:10])
     and not premier(11 * 11 + 11 + 11) and premier(101), "c3 : 11, 13, …, 101 premiers ; 121 = 11² ; 11 et 9 refusés à bon droit")

et4 = Q["c4"]["etapes"]
cles4 = ["Supposons", "additionnant", "Comme", "contradiction", "La supposition est fausse"]
V.ok(all(k in e for k, e in zip(cles4, et4)) and len(et4) == 5, "c4 : supposition, addition, troisième angle, contradiction, conclusion")
deg = range(1, 180)
V.ok(all(a + b > 180 for a in deg for b in deg if a > 90 and b > 90)
     and not any(a > 90 and b > 90 and 180 - a - b > 0 for a in deg for b in deg) and POINTS["c4"] == (110, 110, 220),
     "c4 : deux angles obtus dépassent 180° ; aucun troisième angle positif possible (testé degré par degré)")

ZN = range(-60, 61)
v5c = [all((n * n - n) % 2 == 0 for n in ZN) and all((n * (n - 1)) % 2 == 0 for n in ZN if n % 2 == 0)
       and all((n * (n - 1)) % 2 == 0 for n in ZN if n % 2 == 1),
       False,                                      # un exemple (n = 3) ne démontre pas un « pour tout »
       any(x * x < x for x in GRILLE),
       not (implique(lambda x: x > 4, lambda x: x > 1, GRILLE) and not implique(lambda x: x > 1, lambda x: x > 4, GRILLE)),
       equivalentes(lambda n: (n * n) % 2 == 0 or n % 2 == 1, lambda n: n % 2 == 1 or (n * n) % 2 == 0, ZN)
       and implique(lambda n: n % 2 == 0, lambda n: (n * n) % 2 == 0, ZN)]
V.cle(Q["c5"], v5c)
V.ok(3 * 3 - 3 == 6 and Fr(1, 4) < Fr(1, 2) and POINTS["c5"] == v5c,
     "c5 : n² − n pair dans les deux cas ; 0,25 < 0,5 ; une réciproque vraie n'entraîne pas l'implication ; verdicts du schéma")

# ================================================================ épreuve
V.titre("Épreuve : le sondage du lycée")
ctx = EXO["contexte"]
nE = int(re.search(r"interroge \$(\d+)\$ élèves", ctx).group(1))
nA = int(re.search(r"\\mathrm\{Card\}\(A\) = (\d+)", ctx).group(1))
nB = int(re.search(r"\\mathrm\{Card\}\(B\) = (\d+)", ctx).group(1))
nAB = int(re.search(r"\\mathrm\{Card\}\(A \\cap B\) = (\d+)", ctx).group(1))
pop = [(True, True)] * nAB + [(True, False)] * (nA - nAB) + [(False, True)] * (nB - nAB)
pop += [(False, False)] * (nE - len(pop))
E = set(range(nE))
A = {i for i, (b, c) in enumerate(pop) if b}
B = {i for i, (b, c) in enumerate(pop) if c}
V.ok((len(pop), len(A), len(B), len(A & B)) == (120, 70, 85, 48), "population reconstruite élève par élève : 120, 70, 85, 48")
V.ok(POINTS["ex"] == (120, 70, 85, 48, 22, 37, 107, 13), "valeurs du schéma : 22, 37, 107, 13")
texE = textes(FIG["ex_enonce"])
V.ok("$48$" in texE and any("70" in t for t in texE) and any("85" in t for t in texE) and any("120" in t for t in texE)
     and not any(f"${v}$" in t or f"{v}$" in t for t in texE for v in (22, 37, 107, 13, 50)), "ex_enonce : 120, 70, 85 et 48 ; aucune réponse")

non = lambda S: E - S  # noqa: E731
ens1 = {"$A \\cap \\overline{B}$": A & non(B), "$A \\cup \\overline{B}$": A | non(B), "$\\overline{A} \\cap B$": non(A) & B,
        "$\\overline{A \\cap B}$": non(A & B)}
cible1 = {i for i, (b, c) in enumerate(pop) if b and not c}
V.cle(Q["x1"], [ens1[c] == cible1 for c in Q["x1"]["choix"]])

V.vf(Q["x2"], len(non(A)) == 50)
V.ok(len(non(A)) == 120 - 70, "x2 : Card(Ā) = 120 − 70 = 50")

V.saisies(Q["x3"], len(A | B), 0)
V.ok(len(A | B) == 70 + 85 - 48 == 107 and 70 + 85 == 155, "x3 : 70 + 85 − 48 = 107 ; 155 compterait deux fois les 48")

ens4 = {"$A \\cap B$": A & B, "$A \\cap \\overline{B}$": A & non(B), "$\\overline{A} \\cap B$": non(A) & B,
        "$\\overline{A} \\cap \\overline{B}$": non(A) & non(B)}
c4x = [len(ens4[g]) for g in Q["x4"]["gauche"]]
V.ok([entier(d) for d in Q["x4"]["droite"]] == c4x == [48, 22, 37, 13] and sum(c4x) == 120, "x4 : 48, 22, 37, 13 associés dans l'ordre ; total 120")

pops = [p for k in range(1, 4) for p in itertools.product(itertools.product([True, False], repeat=2), repeat=k)]
phrase5 = lambda p: all(b or c for b, c in p)  # noqa: E731
choix5 = [lambda p: any(not b and not c for b, c in p), lambda p: all(not b and not c for b, c in p),
          lambda p: any(not b or not c for b, c in p), lambda p: all(not b and not c for b, c in p)]
mots5 = [("Au moins un", " et "), ("Aucun", " ni "), ("Au moins un", " ou "), ("Tous", " et ")]
V.ok(all(m1 in c and m2 in c for (m1, m2), c in zip(mots5, Q["x5"]["choix"])), "x5 : choix relus (quantificateur et connecteur)")
V.cle(Q["x5"], [all(f(p) == (not phrase5(p)) for p in pops) for f in choix5])
V.ok(choix5[0](pop) and not phrase5(pop), "x5 : sur le sondage, la négation est vraie (13 élèves)")

ce6 = [i for i in E if i in A and i not in B]
V.saisies(Q["x6"], len(ce6), 0)
V.ok(len(ce6) == 22 and len([i for i in E if i in B and i not in A]) == 37, "x6 : 22 contre-exemples (37 = ceux de la réciproque, refusé)")

et7 = Q["x7"]["etapes"]
cles7 = ["contraposée", "Supposons", "formule", "La contraposée est vraie", "107"]
V.ok(all(k in e for k, e in zip(cles7, et7)) and len(et7) == 5, "x7 : annonce, supposition, formule, conclusion, application")
U = range(5)
parties = [frozenset(c) for k in range(6) for c in itertools.combinations(U, k)]
V.ok(all(len(X | Y) == len(X) + len(Y) for X in parties for Y in parties if not X & Y)
     and all(X & Y for X in parties for Y in parties if len(X | Y) < len(X) + len(Y)) and 107 < 70 + 85,
     "x7 : sur toutes les parties de {0 ; … ; 4}, A ∩ B = ∅ donne l'égalité, et Card(A ∪ B) < Card A + Card B force un élément commun")

v8 = [all(b for b, c in pop if c),
      all(len(X | Y) <= len(X) + len(Y) for X in parties for Y in parties),
      (A & B) <= (A | B) and len(A & B) == 48,
      any(len(X & Y) > len(X) for X in parties for Y in parties),
      True]
contra = {("ne mange pas à la cantine", "ne prend pas le bus"): ("prend le bus", "mange à la cantine")}
nier = {"ne mange pas à la cantine": "mange à la cantine", "ne prend pas le bus": "prend le bus"}
hyp, conc = "ne mange pas à la cantine", "ne prend pas le bus"
v8[4] = (nier[conc], nier[hyp]) == contra[(hyp, conc)] and "« si un élève prend le bus, alors il mange à la cantine »" in Q["x8"]["choix"][4]
imp8 = lambda b, c: c or not b          # « non cantine ⇒ non bus »  # noqa: E731
con8 = lambda b, c: (not b) or c        # « bus ⇒ cantine »  # noqa: E731
v8[4] = v8[4] and all(imp8(b, c) == con8(b, c) for b in (True, False) for c in (True, False))
V.cle(Q["x8"], v8)
V.ok(POINTS["x8"] == v8, "x8 : verdicts du schéma")

V.fin()
