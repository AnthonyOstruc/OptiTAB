# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Solutions aqueuses » (physique-chimie Seconde, notion 500).

Calculs refaits en fractions exactes (concentrations, masses à peser, facteurs de dilution, solubilité, lecture de la
droite d'étalonnage) ; choix numériques relus et comparés au calcul ; programmes Python des énoncés exécutés et leurs
affichages comparés aux affirmations ; échelles de teintes relues dans POINTS (teintes croissantes, inconnue entre
les deux étalons annoncés) ; énoncés sans vert ; données absentes du cours, des exercices et de la fiche.

    python verif_quiz.py
"""
import contextlib
import io
import re
import sys
from fractions import Fraction as Fr
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif, vert  # noqa: E402
import quiz_verif_commun  # noqa: E402

quiz_verif_commun.VERTS += ("legV", "flV")  # notes et flèches vertes de ce chapitre

V = Verif(__file__)
Q, FIG, POINTS = V.Q, V.FIG, V.FIGM.POINTS
EXO = V.QUIZ["quiz"][3]


def nombre(tex):
    r"""Valeur exacte du premier nombre écrit en LaTeX : « $0{,}045$ g/L », « $1\,000$ »."""
    s = tex.replace("$", "").replace(r"\,", "").replace("{,}", ".")
    m = re.search(r"(\d+(?:\.\d+)?)", s)
    return Fr(m.group(1))


def executer(code):
    sortie, env = io.StringIO(), {}
    with contextlib.redirect_stdout(sortie):
        exec(code, env)  # noqa: S102 — programme de l'énoncé, écrit dans ce dépôt
    return env, sortie.getvalue().splitlines()


def programme(enonce):
    return re.search(r"```python\n(.*?)```", enonce, re.S).group(1)


def entre(gamme, x):
    """Les deux étalons qui encadrent x."""
    bas = max(g for g in gamme if g < x)
    haut = min(g for g in gamme if g > x)
    return bas, haut


# ================================================================ structure
V.titre("Structure")
V.structure()
V.ok(all("::: attention Erreur fréquente" in q["explication"] for q in V.QUESTIONS), "chaque question signale une erreur fréquente")
V.ok(all(re.search(r"^1\. \*\*", q["explication"]) and "\n2. **" in q["explication"] and "\n3. **" in q["explication"]
         for q in V.QUESTIONS), "chaque corrigé est rédigé en étapes numérotées (au moins trois)")
V.ok(all("(figure)" in q["explication"] for q in V.QUESTIONS), "chaque corrigé renvoie à son schéma")
V.ok(all(q.get("figure_corrige") in FIG for q in V.QUESTIONS), f"un schéma compilé dans chacun des {len(V.QUESTIONS)} corrigés")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_502.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_440.txt").read_text(encoding="utf-8")
tout = cours + exos + fiche
romains = ("I", "II", "III", "IV", "V", "VI")
P6 = V.QUIZ["parties"]
V.ok(len(P6) == 6 and all(f"## {r}. {p}" in cours for r, p in zip(romains, P6)) and "## VII." not in cours, "parties = titres du cours (I à VI)")
QZ = V.QUIZ["quiz"][:3]
V.ok([bl["parties"] for bl in QZ] == [P6[0:2], P6[2:4], P6[4:6]], "les trois quiz se partagent les six parties (2 + 2 + 2)")
for bl in QZ:
    types = [q["type"] for q in bl["questions"]]
    V.ok(len(types) == 5 and {"qcm", "vf", "saisie", "multi"} <= set(types) and ({"associer", "ordre"} & set(types)),
         f"« {bl['titre']} » : 5 questions, qcm, vf, saisie, multi et associer ou ordre")
    niv = [q["niveau"][0] for q in bl["questions"]]
    V.ok(niv == sorted(niv, key="DEA".index) and set(niv) == set("DEA"), f"« {bl['titre']} » : Découverte → Entraînement → Approfondissement")
    V.ok({q["partie"] for q in bl["questions"]} == set(bl["parties"]), f"« {bl['titre']} » : chacune de ses parties est interrogée")
V.ok(EXO["parties"] == P6 and {q["partie"] for q in EXO["questions"]} == set(P6) and len(EXO["questions"]) == 8,
     "l'épreuve porte sur les six parties, chacune avec au moins une question (8 questions)")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(EXO["duree"] <= 30 and EXO["contexte_figure"] == "ex_enonce", "épreuve : 30 min au plus ; échelle de teintes dans le contexte")
for nom in ("ex_enonce", "c1_enonce", "c3_enonce"):
    V.ok(not vert(FIG[nom]), f"figure d'énoncé « {nom} » sans vert")
V.ok("10{,}5" not in FIG["ex_enonce"] and "15$ g/L $<" not in FIG["c1_enonce"] and "75" not in FIG["c3_enonce"].replace("0.75", ""),
     "les figures d'énoncé ne donnent pas la réponse")
textes = [EXO["contexte"]] + [q["enonce"] + q["explication"] + " ".join(q.get("choix", [])) for q in V.QUESTIONS]
V.ok(not any('" + _' in t or '+ r"' in t for t in textes), "aucun morceau de code Python dans les textes affichés")

DONNEES = ["eau iodée", "diiode", "iodure de potassium", "sulfate de magnésium", "3{,}6", "150{,}0", "$45$ mg/L",
           "$0{,}25$ g/mL", "$1{,}2$ g", "nitrate de potassium", "$316$", "63{,}2", "16{,}8", "79{,}0",
           "chlorure de potassium", "erlenmeyer", "C_0 = 7{,}5$ g/L", "500{,}0", "sulfate de cuivre", "$25$ g/L", "1{,}030", "C = 25.0",
           "bleu de méthylène", "aquarium", "$12$ g/L", "$30$ mg/L", "$3$, $6$, $9$, $12$ et $15$", "12000.0", "10500.0"]
enonces = " ".join(textes) + " ".join(" ".join(q.get("gauche", []) + q.get("droite", []) + q.get("etapes", [])) for q in V.QUESTIONS)
absentes = [d for d in DONNEES if d not in enonces]
V.ok(not absentes, f"les {len(DONNEES)} données contrôlées figurent dans les énoncés {absentes}")
reprises = [d for d in DONNEES if d in tout]
V.ok(not reprises, f"aucune des {len(DONNEES)} données n'est reprise du cours, des exercices ou de la fiche {reprises}")

# ================================================================ quiz 1
V.titre("Quiz 1 : solutions et concentration en masse")
V.ok(Q["a1"]["choix"][Q["a1"]["bonne"]] == "le diiode et l'iodure de potassium" and POINTS["a1"]["solutes"] == 2, "a1 : deux solutés")
V.vf(Q["a2"], False)
V.ok("volume de la **solution**" in cours, "a2 : le cours définit V comme le volume de la solution")
C3 = Fr("3.6") / Fr("0.1500")
V.ok(C3 == 24 and abs(POINTS["a3"]["C"] - 24) < 1e-9, "a3 : 3,6 / 0,1500 = 24 g/L")
V.saisies(Q["a3"], C3, Q["a3"]["tolerance"])
V.ok([round(float(x), 6) for x in (Fr("3.6") / 150, Fr("3.6") * 150, Fr(150) / Fr("3.6"), Fr("3.6") * Fr("0.15"))]
     == [0.024, 540.0, round(150 / 3.6, 6), 0.54], "a3 : refusées = oublis de conversion et inversions")
res4 = [Fr(45, 1000), Fr("0.25") * 1000, Fr("1.2") / Fr("0.200"), 15 * Fr("0.040")]
V.ok([nombre(d) for d in Q["a4"]["droite"]] == res4 and res4 == [Fr("0.045"), 250, 6, Fr("0.6")], "a4 : quatre résultats recalculés, dans l'ordre")
V.ok([nombre(g) for g in Q["a4"]["gauche"]] == [45, Fr("0.25"), Fr("1.2"), 40], "a4 : données relues")
s, eau, verse = 316, Fr("0.200"), 80
mx = s * eau
V.ok(mx == Fr("63.2") and verse - mx == Fr("16.8") and s * Fr("0.250") == 79, "a5 : 63,2 g au plus ; 16,8 g au fond ; 79,0 g avec 250 mL")
V.cle(Q["a5"], [nombre(Q["a5"]["choix"][0]) == mx, s * Fr("0.250") >= verse, verse > mx, nombre(Q["a5"]["choix"][3]) == verse - mx, False])
V.ok(abs(POINTS["a5"]["max"] - 63.2) < 1e-9 and abs(POINTS["a5"]["max250"] - 79.0) < 1e-9, "a5 : chaîne du schéma")

# ================================================================ quiz 2
V.titre("Quiz 2 : dissolution et dilution")
V.ok(Q["b1"]["choix"][Q["b1"]["bonne"]] == "une fiole jaugée" and "Fiole jaugée | volume final précis" in cours, "b1 : fiole jaugée (tableau du cours)")
V0, ajout = Fr("20.0"), Fr("100.0")
V.vf(Q["b2"], (V0 + ajout) / V0 == 5)
V.ok((V0 + ajout) / V0 == 6 and POINTS["b2"]["F_faux"] == 6 and POINTS["b2"]["F"] == 5, "b2 : ajouter 100,0 mL donne F = 6 ; compléter à 100,0 mL donne F = 5")
m3 = 12 * Fr("0.2500")
V.ok(m3 == 3 and POINTS["b3"]["m"] == 3, "b3 : 12 × 0,2500 = 3,0 g")
V.saisies(Q["b3"], m3, Q["b3"]["tolerance"])
V.ok([e.split()[0] for e in Q["b4"]["etapes"]] == ["Verser", "Prélever", "Verser", "Compléter", "Boucher"]
     and "bécher" in Q["b4"]["etapes"][0] and "fiole" in Q["b4"]["etapes"][2], "b4 : étapes dans l'ordre du protocole")
F5 = Fr("500.0") / Fr("20.0")
C1 = Fr("7.5") / F5
m5 = Fr("7.5") * Fr("0.0200")
V.ok(F5 == 25 and C1 == Fr("0.3") and m5 == Fr("0.15") and C1 * Fr("0.5000") == m5, "b5 : F = 25 ; C1 = 0,30 g/L ; 0,15 g conservés")
V.cle(Q["b5"], [nombre(Q["b5"]["choix"][0]) == F5, nombre(Q["b5"]["choix"][1]) == C1, Fr("500.0") - Fr("20.0") == Fr("500.0"),
                nombre(Q["b5"]["choix"][3]) == m5, False])
V.ok(abs(POINTS["b5"]["C1"] - 0.3) < 1e-12 and abs(POINTS["b5"]["m"] - 0.15) < 1e-12, "b5 : valeurs du schéma")

# ================================================================ quiz 3
V.titre("Quiz 3 : étalonnage et dilutions successives")
P1 = POINTS["c1"]
V.ok(P1["teintes"][:5] == sorted(P1["teintes"][:5]) and len(set(P1["teintes"])) == 6, "c1 : teintes de plus en plus foncées, S distincte")
b, h = entre(P1["gamme"], P1["S"])
k = sorted(P1["gamme"] + [P1["S"]]).index(P1["S"])
V.ok((b, h) == (15, 20) and sorted(P1["teintes"])[k] == P1["teintes"][5], "c1 : S entre 15 et 20 g/L, sa teinte aussi")
V.ok(Q["c1"]["choix"][Q["c1"]["bonne"]] == f"${b}$ g/L $< C_m < {h}$ g/L", "c1 : bonne réponse = encadrement du schéma")
V.vf(Q["c2"], False)
P2 = POINTS["c2"]
V.ok(P2["S"] > P2["max"] and entre(P1["gamme"], P2["dilue"]) == (15, 20) and (2 * 15, 2 * 20) == (30, 40), "c2 : S > 25 g/L ; diluée 2 fois entre 15 et 20 ; donc entre 30 et 40")
P3 = POINTS["c3"]
pente = Fr(str(P3["pente"]))
V.ok(all(Fr(str(r_)) == 1 + pente * c for c, r_ in P3["gamme"]), "c3 : les cinq étalons sont sur la droite tracée")
C3c = (Fr("1.030") - 1) / pente
V.ok(C3c == 75 and P3["C"] == 75 and P3["rho"] == 1.030 and 0 < C3c < 200, "c3 : (1,030 − 1) / 0,0004 = 75 g/L, dans la gamme")
V.saisies(Q["c3"], C3c, Q["c3"]["tolerance"])
V.ok(Q["c4"]["droite"][0].endswith("échelle de teintes") and "masse volumique" in Q["c4"]["droite"][1]
     and "diluer" in Q["c4"]["droite"][2] and "encadrer" in Q["c4"]["droite"][3] and "incolore" in Q["c4"]["gauche"][1], "c4 : paires relues")
env5, out5 = executer(programme(Q["c5"]["enonce"]))
V.ok(out5 == ["1 5.0", "2 1.0", "3 0.2"] and [float(x) for x in POINTS["c5"]["valeurs"][1:]] == [5.0, 1.0, 0.2], f"c5 : affichage exécuté {out5}")
V.cle(Q["c5"], [5 * 5 * 5 == 15, len(out5) == 3, out5[1] == "2 1.0", False, abs(env5["C"] - 0.2) < 1e-12 and Fr(2, 10) * 1000 == 200])
_, out5b = executer(programme(Q["c5"]["enonce"]).replace("C / 5", "C / 4"))
V.ok(len(out5b) == 3, "c5 : remplacer C / 5 par C / 4 laisse trois dilutions")

# ================================================================ épreuve
V.titre("Épreuve : le bleu de méthylène de l'aquarium")
ctx = EXO["contexte"]
for t in ("$12$ g/L", "$1$ mL de solution pour $10$ L", "$30$ mg/L", "$50{,}0$ mL", "$1\\,000$ fois", "trois dilutions successives au dixième"):
    V.ok(t in ctx, f"contexte : « {t} »")
V.ok(Q["x1"]["choix"][Q["x1"]["bonne"]] == "le soluté", "x1 : le bleu de méthylène est le soluté")
m2 = 12 * Fr(1, 1000) * 1000
V.vf(Q["x2"], m2 == 12)
V.ok(POINTS["x2"]["m_mg"] == 12 and POINTS["x2"]["C_aquarium"] == 1.2, "x2 : 12 mg pour 10 L, soit 1,2 mg/L")
m3x = 30 * Fr("0.2000")
V.ok(m3x == 6 and POINTS["x3"]["m_mg"] == 6, "x3 : 30 × 0,2000 = 6,0 mg")
V.saisies(Q["x3"], m3x, Q["x3"]["tolerance"])
V0x = [Fr(50) * nombre(g) / 30 for g in Q["x4"]["gauche"]]
V.ok([nombre(d) for d in Q["x4"]["droite"]] == V0x == [5, 10, 20, 25], "x4 : V0 = 50,0 × C / 30 pour chaque étalon, dans l'ordre")
V.ok({k_: Fr(str(v)) for k_, v in POINTS["x4"]["V0"].items()} == {3: 5, 6: 10, 12: 20, 15: 25}, "x4 : tableau du schéma")
PX = POINTS["epreuve"]
V.ok(PX["teintes"][:5] == sorted(PX["teintes"][:5]) and len(set(PX["teintes"])) == 6 and PX["gamme"] == [3, 6, 9, 12, 15], "épreuve : échelle de teintes croissante")
bX, hX = entre(PX["gamme"], PX["D"])
kX = sorted(PX["gamme"] + [PX["D"]]).index(PX["D"])
V.ok((bX, hX) == (9, 12) and sorted(PX["teintes"])[kX] == PX["teintes"][5], "x5 : D entre les étalons à 9 et 12 mg/L, sa teinte aussi")
V.ok(Q["x5"]["choix"][Q["x5"]["bonne"]] == f"${bX}$ mg/L $< C_D < {hX}$ mg/L", "x5 : bonne réponse = encadrement du schéma")
CD = Fr(bX + hX, 2)
flacon = CD * 1000 / 1000
V.ok(CD == Fr("10.5") and flacon == Fr("10.5") and POINTS["x6"]["flacon_gL"] == 10.5, "x6 : (9 + 12) / 2 = 10,5 mg/L ; × 1 000 → 10,5 g/L")
V.saisies(Q["x6"], flacon, Q["x6"]["tolerance"])
V.ok(not (bX < 12 < hX) and 12 == hX and Q["x7"]["bonne"] == 0 and "Non conforme" in Q["x7"]["choix"][0], "x7 : 12 g/L hors de l'intervalle ouvert ]9 ; 12[ : non conforme")
code8 = programme(Q["x8"]["enonce"])
env8, out8 = executer(code8)
_, out8b = executer(code8.replace("12000.0", "10500.0"))
V.ok(out8 == ["1 1200.0", "2 120.0", "3 12.0"] and out8b[-1] == "3 10.5", f"x8 : affichages exécutés {out8} puis {out8b[-1]}")
V.cle(Q["x8"], [Fr(12) * 1000 == 12000, len(out8) == 4, out8[-1] == "3 12.0", 10 ** 3 == 30, out8b[-1].split()[1] == "10.5"])
V.ok(POINTS["x8"] == [True, False, True, False, True], "x8 : verdicts du schéma")

V.fin()
