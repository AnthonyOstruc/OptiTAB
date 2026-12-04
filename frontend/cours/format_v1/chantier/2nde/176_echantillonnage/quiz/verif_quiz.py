# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Échantillonnage » (mathématiques Seconde, notion 176).

Tout est recalculé en valeurs exactes (fractions) : fréquences, écarts 1/√n (√n entier), intervalles
[p − 1/√n ; p + 1/√n] et [f − 1/√n ; f + 1/√n] (bornes arrondies vers l'extérieur), tailles minimales n ≥ 1/e²
(comparaison exacte), indépendance des lancers (dénombrement), loi binomiale exacte pour le « au moins 95 % » ;
les programmes Python des énoncés sont exécutés (tirages imposés, puis simulation) ; valeurs des figures relues
dans POINTS et dans les données des figures ; énoncés sans vert ni réponse ; données absentes du cours, des
exercices et de la fiche.

    python verif_quiz.py
"""
import math
import random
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
    """« $0{,}375$ », « $6\\,400$ », « $\\dfrac{2}{3}$ » → Fraction."""
    t = t.strip().strip("$").replace("−", "-").replace(" ", "").replace(BS + ",", "")
    m = re.fullmatch(r"(-?)" + re.escape(BS) + r"d?frac\{(\d+)\}\{(\d+)\}", t)
    if m:
        return (-1 if m.group(1) else 1) * Fr(int(m.group(2)), int(m.group(3)))
    return Fr(t.replace("{,}", "."))


def intervalle(t):
    """« $[0{,}375\\,;0{,}625]$ » → (Fraction, Fraction)."""
    m = re.search(r"\[(-?[0-9{},]+)" + re.escape(BS) + r",;(-?[0-9{},]+)\]", t)
    return nombre(m.group(1)), nombre(m.group(2))


def racine_inv(n):
    """1/√n exact quand n est un carré parfait."""
    r = math.isqrt(n)
    assert r * r == n, n
    return Fr(1, r)


def defaut(x, d=3):
    return Fr(math.floor(x * 10 ** d), 10 ** d)


def exces(x, d=3):
    return Fr(math.ceil(x * 10 ** d), 10 ** d)


def binom_entre(n, p, a, b):
    """P(a ≤ X ≤ b) pour X de loi binomiale B(n, p) (calcul en flottants, exact à 1e-12 près)."""
    return sum(math.comb(n, k) * p ** k * (1 - p) ** (n - k) for k in range(a, b + 1))


def textes(code):
    return [t.replace("\\strut ", "") for t in re.findall(r"\] at \([-0-9.,]+\) \{(.*)\};", code)]


def programme(enonce):
    m = re.search(r"```python\n(.*?)```", enonce, re.S)
    return m.group(1) if m else None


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
cours = (dossier / "cours_216.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_146.txt").read_text(encoding="utf-8")
tout = cours + exos + fiche
romains = ("I", "II", "III", "IV", "V", "VI", "VII")
P7 = V.QUIZ["parties"]
V.ok(len(P7) == 7 and all(f"## {r}. {p}" in cours for r, p in zip(romains, P7)) and "## VIII." not in cours,
     "parties = titres du cours (I à VII)")
QZ = V.QUIZ["quiz"][:3]
V.ok([b["parties"] for b in QZ] == [P7[0:2], P7[2:4], P7[4:7]], "les trois quiz se partagent les sept parties (2 + 2 + 3)")
V.ok(all({q["partie"] for q in b["questions"]} == set(b["parties"]) for b in QZ), "chaque partie d'un quiz a au moins une question")
for b in QZ:
    types = [q["type"] for q in b["questions"]]
    V.ok(len(types) == 5 and {"qcm", "vf", "saisie", "multi"} <= set(types) and ({"associer", "ordre"} & set(types)),
         f"« {b['titre']} » : 5 questions, qcm, vf, saisie, multi et associer ou ordre")
    niv = [q["niveau"][0] for q in b["questions"]]
    V.ok(niv == sorted(niv, key="DEA".index) and set(niv) == set("DEA"), f"« {b['titre']} » : Découverte → Entraînement → Approfondissement")
V.ok({q["type"] for q in V.QUESTIONS} == {"qcm", "vf", "saisie", "associer", "multi", "ordre"}, "les six types de question sont présents")
V.ok(EXO["parties"] == P7, "l'épreuve porte sur les sept parties du cours")
V.ok({q["partie"] for q in EXO["questions"]} == set(EXO["parties"]) and len(EXO["questions"]) == 8,
     "l'épreuve a au moins une question dans chacune de ses parties (8 questions)")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(EXO["duree"] <= 30, "épreuve : 30 min au plus")
codes = {q["id"]: programme(q["enonce"]) for q in V.QUESTIONS if programme(q["enonce"])}
V.ok(sorted(codes) == ["c1", "x7"], f"programmes dans les énoncés de c1 et x7 seulement {sorted(codes)}")
for i, c in codes.items():
    longues = [ligne for ligne in c.splitlines() if len(ligne) > 38]
    V.ok(not longues, f"{i} : lignes de code de 38 caractères au plus (téléphone) {longues}")
    compile(c, i, "exec")
    V.ok(True, f"{i} : le programme est du Python valide")


# --- données absentes des sources
def norm(t):
    t = t.replace("−", "-").replace(BS + "dfrac", BS + "frac").replace("$", "").replace("’", "'")
    return re.sub(r"\s+", "", t)


enonces = " ".join(q["enonce"] + " " + " ".join(q.get("choix", []) + q.get("gauche", []) + q.get("droite", []) + q.get("etapes", []))
                   for q in V.QUESTIONS) + " " + EXO["contexte"]
DONNEES = ["$75$ adhérents", "six fois de suite", "$4\\,\\%$ de ses bouchons", "$250$ bouchons", "$13$ sont défectueux",
           "$64$ fois une pièce", "$256$ habitants", "$96$ vont au travail", "$30\\,\\%$ de ses clients", "$625$ clients",
           "$160$ clients", "$6\\,400$ pièces", "$448$ sont défectueuses", "au plus égal à $0{,}035$", "$85\\,\\%$ de ses graines",
           "$324$ graines", "dont $261$ germent", "$3\\,600$ graines", "dont $2\\,952$ germent", "à $0{,}015$ près"]
absentes = [d for d in DONNEES if norm(d) not in norm(enonces)]
V.ok(not absentes, f"les {len(DONNEES)} données contrôlées figurent bien dans les énoncés {absentes}")
reprises = [d for d in DONNEES if norm(d) in norm(tout)]
V.ok(not reprises, f"aucune des {len(DONNEES)} données des énoncés n'est reprise des sources {reprises}")
for mot in ("gobelet", "bouchon", "graine", "semencier", "natation", "vélo", "fidélité", "essai("):
    V.ok(mot not in tout.lower(), f"« {mot} » absent du cours, des exercices et de la fiche")
tailles_sources = {int(v.replace(BS + ",", "").replace(" ", "")) for v in re.findall(r"\$n = ([0-9\\, ]+)\$", tout)}
V.ok(not ({64, 256, 625, 6400, 324, 3600} & tailles_sources), f"tailles d'échantillon absentes des sources {sorted(tailles_sources)}")

# --- figures d'énoncé : ni vert, ni orange, ni réponse
for nom in ("a3_enonce", "ex_enonce"):
    V.ok("otGreen" not in FIG[nom] and "otOrange" not in FIG[nom], f"{nom} : énoncé sans vert ni orange")
ta3 = " ".join(textes(FIG["a3_enonce"]))
V.ok("0{," not in ta3 and "frac" not in ta3 and "8\\,280" in ta3, "a3_enonce : effectifs seulement, aucune fréquence")
tex = " ".join(textes(FIG["ex_enonce"]))
V.ok("0{," not in tex and "frac" not in tex and "$261$" in tex and "2\\,952" in tex, "ex_enonce : effectifs des deux lots, aucune fréquence")

# ================================================================ quiz 1
V.titre("Quiz 1 : fréquence et loi des grands nombres")
f1 = Fr(24, 75)
V.cle(Q["a1"], [nombre(c) == f1 for c in Q["a1"]["choix"]])
V.ok(f1 == Fr(32, 100) and round(float(Fr(24, 51)), 2) == 0.47 and Fr(75, 24) == Fr(3125, 1000) and proche(POINTS["a1"]["f"], 0.32),
     "a1 : 24/75 = 0,32 ; distracteurs 24/51 ≈ 0,47 et 75/24 = 3,125")

suites = list(product("PF", repeat=7))
six_pile = [s for s in suites if s[:6] == tuple("PPPPPP")]
p_face = Fr(sum(s[6] == "F" for s in six_pile), len(six_pile))
V.vf(Q["a2"], p_face > Fr(1, 2))
V.ok(p_face == Fr(1, 2) and POINTS["a2"]["p_face"] == 0.5, "a2 : sachant six « pile », P(face au 7e) = 1/2 (128 suites équiprobables)")

A3 = FM.A3
f3 = [Fr(k, n) for n, k in A3]
V.ok([n for n, _ in A3] == sorted(n for n, _ in A3) and A3[-1] == (12000, 8280) and f3[-1] == Fr(69, 100),
     "a3 : la plus grande série (12 000 lancers) donne f = 0,69")
V.ok([round(float(x), 2) for x in f3] == [0.63, 0.71, 0.70, 0.69] and len(FM.F3) == 4
     and all(nombre(t.replace(BS + "approx ", "")) == Fr(round(float(x) * 100), 100) for t, x in zip(FM.F3, f3)),
     "a3_corrige : fréquences 0,63 ; 0,71 ; 0,70 ; 0,69 (arrondies au centième)")
V.ok(round(float(sum(f3) / 4), 2) == 0.68, "a3 : la moyenne des fréquences ≈ 0,68 est refusée")
V.saisies(Q["a3"], f3[-1], 0)

f4 = Fr(13, 250)
V.ok([nombre(d) for d in Q["a4"]["droite"]] == [250, 13, f4, Fr(4, 100)] and f4 == Fr(52, 1000), "a4 : n = 250, k = 13, f = 0,052, p = 0,04 associés dans l'ordre")
V.ok(proche(POINTS["a4"]["f"], 0.052) and POINTS["a4"]["p"] == 0.04, "a4_corrige : f et p du schéma")

p_5000 = math.exp(math.lgamma(10001) - 2 * math.lgamma(5001) - 10000 * math.log(2))
V.cle(Q["a5"], [True, p_5000 > 0.5, True, p_face > Fr(1, 2), True])
V.ok(p_5000 < 0.01 and POINTS["a5"] == [True, False, True, False, True], f"a5 : P(exactement 5 000 « pile ») ≈ {p_5000:.4f} ; verdicts du tableau")

# ================================================================ quiz 2
V.titre("Quiz 2 : écart 1/√n, juger, estimer")
e64 = racine_inv(64)
lo1, hi1 = Fr(1, 2) - e64, Fr(1, 2) + e64
V.cle(Q["b1"], [intervalle(c) == (lo1, hi1) for c in Q["b1"]["choix"]])
V.ok((lo1, hi1) == (Fr(375, 1000), Fr(625, 1000)) and intervalle(Q["b1"]["choix"][1]) == (Fr(484, 1000), Fr(516, 1000))
     and round(0.5 - 1 / 64, 3) == 0.484 and intervalle(Q["b1"]["choix"][2]) == (Fr(42, 100), Fr(58, 100)),
     "b1 : 0,5 ± 1/8 ; distracteurs 0,5 ± 1/64 et 0,5 ± 0,08")
pb1 = binom_entre(64, 0.5, math.ceil(64 * lo1), math.floor(64 * hi1))
V.ok(pb1 >= 0.95, f"b1 : avec B(64 ; 0,5), P(0,375 ≤ f ≤ 0,625) ≈ {pb1:.3f} ≥ 0,95")

f2 = Fr(96, 256)
e256 = racine_inv(256)
V.vf(Q["b2"], (f2 - e256, f2 + e256) == intervalle(Q["b2"]["enonce"]))
V.ok(f2 == Fr(375, 1000) and e256 == Fr(625, 10000) and proche(POINTS["b2"]["f"], 0.375), "b2 : f = 0,375 ; écart 1/16 = 0,0625")

e625 = racine_inv(625)
lo3 = Fr(3, 10) - e625
V.ok(e625 == Fr(4, 100) and lo3 == Fr(26, 100) and Fr(3, 10) - Fr(1, 625) == Fr(2984, 10000) and proche(POINTS["b3"]["lo"], 0.26),
     "b3 : 0,3 − 1/25 = 0,26 ; 0,3 − 1/625 = 0,2984 refusée")
V.saisies(Q["b3"], lo3, 0)

f4b = Fr(448, 6400)
e6400 = racine_inv(6400)
et4 = Q["b4"]["etapes"]
V.ok(f4b == Fr(7, 100) and e6400 == Fr(125, 10000) and (f4b - e6400, f4b + e6400) == (Fr(575, 10000), Fr(825, 10000))
     and "0{,}07" in et4[0] and "0{,}0125" in et4[1] and "0{,}0575" in et4[2] and intervalle(et4[3]) == (f4b - e6400, f4b + e6400)
     and "5{,}75" in et4[4] and "8{,}25" in et4[4], "b4 : f = 0,07, écart 1/80, [0,0575 ; 0,0825] ; étapes dans l'ordre")

f5 = Fr(160, 625)
ec5 = abs(f5 - Fr(3, 10))
V.cle(Q["b5"], [f5 == Fr(256, 1000), ec5 < e625, ec5 > e625, False, ec5 > e6400 and e6400 < e625])
V.ok(ec5 == Fr(44, 1000) and not (Fr(26, 100) <= f5 <= Fr(34, 100)) and proche(POINTS["b5"]["ecart"], 0.044), "b5 : |0,256 − 0,3| = 0,044 > 0,04")

# ================================================================ quiz 3
V.titre("Quiz 3 : simulation, taille, réflexes")
espace = {}
exec(codes["c1"], espace)
imposes = [0.05, 0.1999, 0.2, 0.75]
espace["random"] = lambda: imposes.pop(0)
sorties = [espace["essai"](0.2) for _ in range(4)]
V.ok(sorties == [1, 1, 0, 0], f"c1 : essai(0.2) renvoie 1 si random() < 0,2, sinon 0 {sorties}")
V.cle(Q["c1"], [True, False, False, False])
V.ok(POINTS["c1"]["succes"] == 0.2, "c1_corrige : [0 ; 0,2[ a pour longueur 0,2")

V.vf(Q["c2"], Fr(1, math.isqrt(9 * 64)) == e64 / 3)
V.ok(racine_inv(576) == Fr(1, 24) and proche(POINTS["c2"]["e576"], 1 / 24) and Fr(1, math.isqrt(576)) != e64 / 9, "c2 : 1/√576 = 1/24 = 0,125 ÷ 3")

e = Fr(35, 1000)
nmin = next(n for n in range(1, 10 ** 5) if n * e * e >= 1)
V.ok(nmin == 817 and 816 * e * e < 1 and math.ceil(1 / 0.035) == 29 and POINTS["c3"]["n"] == 817, "c3 : 816 × 0,035² < 1 ≤ 817 × 0,035² : n = 817")
V.saisies(Q["c3"], nmin, 0)

c4 = [abs(Fr(6, 10) - Fr(1, 2)) <= e64, abs(Fr(53, 100) - Fr(1, 2)) <= e6400]
V.ok(c4 == [True, False] and Q["c4"]["droite"][0].startswith("Compatible") and Q["c4"]["droite"][1].startswith("On peut douter"),
     "c4 : 0,1 ≤ 0,125 (compatible) ; 0,03 > 0,0125 (on peut douter)")
V.ok([intervalle(d) for d in Q["c4"]["droite"][2:]] == [(Fr(1, 4) - e64, Fr(1, 4) + e64), (Fr(1, 4) - e6400, Fr(1, 4) + e6400)],
     "c4 : estimations [0,125 ; 0,375] et [0,2375 ; 0,2625]")
V.ok(FM.C4[0][2] == "compatible" and "douter" in FM.C4[1][2] and [intervalle(t[2]) for t in FM.C4[2:]] == [intervalle(d) for d in Q["c4"]["droite"][2:]]
     and [norm(t[0]).split(";")[0] for t in FM.C4] == ["n=64", "n=6" + BS + ",400", "n=64", "n=6" + BS + ",400"],
     "c4_corrige : mêmes situations et conclusions que l'énoncé")

f5c = Fr(85, 1000)
V.cle(Q["c5"], [False, 2 * e64 == Fr(1, 4), (f5c - e64, f5c + e64) == (Fr(-4, 100), Fr(21, 100)), False, abs(Fr(42, 64) - Fr(1, 2)) > e64])
V.ok(Fr(2, math.isqrt(4 * 64)) == 2 * e64 / 2 and POINTS["c5"] == [False, True, True, False, True], "c5 : 4n divise l'amplitude par 2 ; verdicts du tableau")

# ================================================================ épreuve
V.titre("Épreuve : les graines du semencier")
p = Fr(85, 100)
(n1, k1), (n2, k2) = FM.LOTS
V.ok(((n1, k1), (n2, k2)) == ((324, 261), (3600, 2952)), "lots : 261 sur 324 et 2 952 sur 3 600")
g1 = Fr(k1, n1)
V.cle(Q["x1"], [round(float(g1), 3) == float(nombre(c)) for c in Q["x1"]["choix"]])
V.ok(round(float(Fr(n1 - k1, n1)), 3) == 0.194 and round(n1 / k1, 3) == 1.241 and proche(POINTS["x1"]["f"], float(g1)), "x1 : 261/324 ≈ 0,806 ; 63/324 ≈ 0,194 ; 324/261 ≈ 1,241")

E = [1 / math.sqrt(n) for n, _t in FM.X2]
V.vf(Q["x2"], E == sorted(E, reverse=True))
V.ok([n for n, _t in FM.X2] == [324, 3600, 40000] and [t for _n, t in FM.X2] == [f"$\\pm {nb}$" for nb in ("0{,}056", "0{,}017", "0{,}005")]
     and [round(x, 3) for x in E] == [0.056, 0.017, 0.005], "x2_corrige : écarts 0,056 ; 0,017 ; 0,005")

e1 = racine_inv(n1)
ec1 = abs(g1 - p)
lo, hi = defaut(p - e1), exces(p + e1)
att3 = [round(float(e1), 3), round(float(ec1), 3), (lo, hi), ec1 <= e1]
V.ok(att3 == [0.056, 0.044, (Fr(794, 1000), Fr(906, 1000)), True] and lo <= g1 <= hi, "x3 : 1/18 ≈ 0,056 ; |f − p| ≈ 0,044 ; [0,794 ; 0,906] ; compatible")
dr3 = Q["x3"]["droite"]
V.ok(float(nombre(dr3[0].replace(BS + "approx ", ""))) == att3[0] and float(nombre(dr3[1].replace(BS + "approx ", ""))) == att3[1]
     and intervalle(dr3[2]) == att3[2] and dr3[3].startswith("Compatible"), "x3 : associations dans l'ordre")

g2 = Fr(k2, n2)
e2 = racine_inv(n2)
ec2 = abs(g2 - p)
V.cle(Q["x4"], [ec2 > e2, ec2 <= e2, False, False])
V.ok(g2 == Fr(82, 100) and ec2 == Fr(3, 100) and e2 == Fr(1, 60) and round(float(e2), 3) == 0.017
     and (defaut(p - e2), exces(p + e2)) == (Fr(833, 1000), Fr(867, 1000)), "x4 : f = 0,82 ; 0,03 > 1/60 ≈ 0,017 ; intervalle ≈ [0,833 ; 0,867]")

lo5, hi5 = defaut(g2 - e2), exces(g2 + e2)
et5 = Q["x5"]["etapes"]
V.ok((lo5, hi5) == (Fr(803, 1000), Fr(837, 1000)) and not (lo5 <= p <= hi5) and intervalle(et5[3]) == (lo5, hi5)
     and "0{,}82" in et5[0] and "dfrac{1}{60}" in et5[1] and "0{,}8033" in et5[2] and "0{,}8367" in et5[2] and "0{,}85" in et5[4],
     "x5 : [0,803 ; 0,837] (arrondi vers l'extérieur), 0,85 dehors ; étapes dans l'ordre")
V.ok(round(float(g2 - e2), 4) == 0.8033 and round(float(g2 + e2), 4) == 0.8367 and proche(POINTS["x5"]["lo"], float(g2 - e2)), "x5_corrige : bornes du schéma")

e6 = Fr(15, 1000)
n6 = next(n for n in range(1, 10 ** 6) if n * e6 * e6 >= 1)
V.ok(n6 == 4445 and 4444 * e6 * e6 < 1 and math.ceil(1 / 0.015) == 67 and POINTS["x6"]["n"] == 4445, "x6 : 4 444 × 0,015² < 1 ≤ 4 445 × 0,015²")
V.saisies(Q["x6"], n6, 0)

a7, b7 = math.ceil(324 * (p - e1)), math.floor(324 * (p + e1))
px7 = binom_entre(324, 0.85, a7, b7)
espace = {}
exec(codes["x7"], espace)
espace["random"] = random.Random(176).random
sim = espace["proportion"](1000)
V.ok((a7, b7) == (258, 293) and px7 >= 0.95 and abs(px7 - 0.994) < 0.005,
     f"x7 : P(258 ≤ X ≤ 293) pour B(324 ; 0,85) ≈ {px7:.4f} : 0,994 est un résultat de simulation plausible (≥ 95 %)")
espace2 = {}
exec(codes["x7"], espace2)
espace2["random"] = random.Random(2).random
V.ok(espace2["proportion"](1000) == 0.994, "x7 : 0.994 est exactement ce que renvoie le programme (graine 2)")
V.ok(abs(sim - px7) < 0.03, f"x7 : le programme exécuté renvoie {sim} (simulation de 1 000 lots)")
V.cle(Q["x7"], [True, False, False, False])
V.ok(POINTS["x7"] == {"N": 1000, "c": 994}, "x7_corrige : 994 lots sur 1 000")

v8 = [ec1 <= e1, False, 2 * e2 < 2 * e1, False, round(float(2 * e1), 3) == 0.111]
V.cle(Q["x8"], v8)
V.ok(POINTS["x8"] == [bool(t) for t in v8], "x8_corrige : verdicts du tableau")

V.fin()
