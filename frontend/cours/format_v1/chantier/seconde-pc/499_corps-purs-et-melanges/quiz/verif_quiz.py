# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Corps purs et mélanges » (physique-chimie Seconde, notion 499).

Calculs refaits en fractions exactes (masses volumiques, rapports frontaux, pourcentages en masse et en volume) ;
choix numériques relus et comparés au calcul ; programmes Python des énoncés exécutés et leurs affichages
comparés aux affirmations ; chromatogrammes relus dans POINTS ; énoncés sans vert ; données absentes du cours,
des exercices et de la fiche.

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

quiz_verif_commun.VERTS += ("legV",)  # notes vertes de ce chapitre (style legV)

V = Verif(__file__)
Q, FIG, POINTS = V.Q, V.FIG, V.FIGM.POINTS
EXO = V.QUIZ["quiz"][3]


def nombre(tex):
    r"""Valeur exacte du premier nombre écrit en LaTeX : « $73{,}5$ L », « environ $9{,}8\ \%$ »."""
    s = tex.replace("$", "").replace(r"\,", "").replace("{,}", ".")
    m = re.search(r"(\d+(?:\.\d+)?)", s)
    return Fr(m.group(1))


def executer(enonce):
    code = re.search(r"```python\n(.*?)```", enonce, re.S).group(1)
    sortie, env = io.StringIO(), {}
    with contextlib.redirect_stdout(sortie):
        exec(code, env)  # noqa: S102 — programme de l'énoncé, écrit dans ce dépôt
    return env, sortie.getvalue().splitlines()


# ================================================================ structure
V.titre("Structure")
V.structure()
V.ok(all("::: attention Erreur fréquente" in q["explication"] for q in V.QUESTIONS), "chaque question signale une erreur fréquente")
V.ok(all(re.search(r"^1\. \*\*", q["explication"]) and "\n2. **" in q["explication"] and "\n3. **" in q["explication"]
         for q in V.QUESTIONS), "chaque corrigé est rédigé en étapes numérotées (au moins trois)")
V.ok(all("(figure" in q["explication"] or "figure)" in q["explication"] for q in V.QUESTIONS), "chaque corrigé renvoie à son schéma")
V.ok(all(q.get("figure_corrige") in FIG for q in V.QUESTIONS), f"un schéma compilé dans chacun des {len(V.QUESTIONS)} corrigés")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_501.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_439.txt").read_text(encoding="utf-8")
tout = cours + exos + fiche
romains = ("I", "II", "III", "IV")
P4 = V.QUIZ["parties"]
V.ok(len(P4) == 4 and all(f"## {r}. {p}" in cours for r, p in zip(romains, P4)) and "## V." not in cours, "parties = titres du cours (I à IV)")
QZ = V.QUIZ["quiz"][:3]
V.ok([bl["parties"] for bl in QZ] == [P4[0:1], P4[1:2], P4[2:4]], "les trois quiz se partagent les quatre parties (1 + 1 + 2)")
for bl in QZ:
    types = [q["type"] for q in bl["questions"]]
    V.ok(len(types) == 5 and {"qcm", "vf", "saisie", "multi"} <= set(types) and ({"associer", "ordre"} & set(types)),
         f"« {bl['titre']} » : 5 questions, qcm, vf, saisie, multi et associer ou ordre")
    niv = [q["niveau"][0] for q in bl["questions"]]
    V.ok(niv == sorted(niv, key="DEA".index) and set(niv) == set("DEA"), f"« {bl['titre']} » : Découverte → Entraînement → Approfondissement")
V.ok(EXO["parties"] == P4 and {q["partie"] for q in EXO["questions"]} == set(P4) and len(EXO["questions"]) == 8,
     "l'épreuve porte sur les quatre parties, chacune avec au moins une question (8 questions)")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(EXO["duree"] <= 30 and EXO["contexte_figure"] == "ex_enonce", "épreuve : 30 min au plus ; chromatogramme dans le contexte")
for nom in ("ex_enonce", "b5_enonce"):
    V.ok(not vert(FIG[nom]) and "R_f" not in FIG[nom] and "0{,}60" not in FIG[nom] and "0{,}75" not in FIG[nom],
         f"figure d'énoncé « {nom} » sans vert ni rapport frontal")
textes = [EXO["contexte"]] + [q["enonce"] + q["explication"] + " ".join(q.get("choix", [])) for q in V.QUESTIONS]
V.ok(not any('" + _' in t or '+ r"' in t for t in textes), "aucun morceau de code Python dans les textes affichés")

DONNEES = ["sable dans de l'eau", "glace obtenue", "diamant", "extincteur", "diazote liquide", "eau et du pétrole", "acétone",
           "dichlorométhane", "1{,}33", "56{,}5", "45{,}0", "40{,}0", "feutre noir", "D = 8{,}0", "$350$ L", "confiture",
           "$450$ g", "$270$ g", "4{,}10", "centimes", "$24$ g de sel", "$0{,}24$ kg", "6{,}25", "cidre", "390.0",
           "sirop de menthe", "E102", "E131", "15{,}0", "19{,}8", "D = 7{,}5", "d = 4{,}5", "$70$ cL", "$62\\ \\%$", "$280$ mL"]
enonces = " ".join(textes) + " ".join(" ".join(q.get("gauche", []) + q.get("droite", []) + q.get("etapes", [])) for q in V.QUESTIONS)
absentes = [d for d in DONNEES if d not in enonces]
V.ok(not absentes, f"les {len(DONNEES)} données contrôlées figurent dans les énoncés {absentes}")
reprises = [d for d in DONNEES if d in tout]
V.ok(not reprises, f"aucune des {len(DONNEES)} données n'est reprise du cours, des exercices ou de la fiche {reprises}")

# ================================================================ quiz 1
V.titre("Quiz 1 : corps purs et mélanges")
V.ok(Q["a1"]["choix"][Q["a1"]["bonne"]] == "du sable dans de l'eau" and "hétérogène" in cours and "eau salée" in cours,
     "a1 : seul le sable reste visible (cours : eau salée homogène)")
V.vf(Q["a2"], True)
purs = {"eau distillée", "diamant (carbone)", "dioxyde de carbone d'un extincteur"}
liste = [s.strip() for s in Q["a3"]["enonce"].split(":")[1].rstrip(" ?").split(",")]
V.ok(len(liste) == 6 and purs <= set(liste) and set(liste) - purs == {"air", "eau de mer", "vinaigre"}, f"a3 : six produits relus {liste}")
V.saisies(Q["a3"], len(purs), 0)
V.ok(Q["a4"]["droite"] == ["corps pur", "mélange homogène de gaz", "mélange hétérogène : deux couches",
                           "mélange homogène de deux liquides miscibles"] and "diazote" in Q["a4"]["gauche"][0]
     and "pétrole" in Q["a4"]["gauche"][2] and "acétone" in Q["a4"]["gauche"][3], "a4 : paires relues dans l'ordre")
rho_eau, rho_dcm = Fr("1.00"), Fr("1.33")
V.cle(Q["a5"], [rho_dcm > rho_eau, False, True, False, True])
V.ok(POINTS["a5"]["bas"] == "dichloromethane" and POINTS["a5"]["rho"]["dichloromethane"] > POINTS["a5"]["rho"]["eau"],
     "a5 : le schéma place le dichlorométhane en bas")

# ================================================================ quiz 2
V.titre("Quiz 2 : identifier une espèce chimique")
V.ok(Q["b1"]["choix"][Q["b1"]["bonne"]] == "le dioxygène" and "rallume une bûchette" in cours, "b1 : bûchette rallumée = dioxygène (cours)")
V.vf(Q["b2"], False)
V.ok(POINTS["b2"]["debut"] == -1 and POINTS["b2"]["fin"] == -6 and POINTS["b2"]["courbe"][1] == (3, -1)
     and POINTS["b2"]["courbe"][2] == (10, -6), "b2 : courbe du schéma de −1 °C à −6 °C pendant la solidification")
rho_b3 = Fr("56.5") / (Fr("45.0") - Fr("40.0"))
V.ok(rho_b3 == Fr("11.3") and abs(POINTS["b3"]["rho"] - 11.3) < 1e-12, "b3 : ρ = 56,5 / 5,0 = 11,3 g/cm³ (plomb)")
V.saisies(Q["b3"], rho_b3, Q["b3"]["tolerance"])
V.ok([e.split()[0] for e in Q["b4"]["etapes"]] == ["Tracer", "Déposer", "Placer", "Retirer", "Révéler"], "b4 : étapes dans l'ordre")
P5 = POINTS["b5"]
D5 = Fr(str(P5["D"]))
hN = [Fr(str(h)) for h in P5["N"]]
refs = {k: [Fr(str(h)) for h in v] for k, v in P5["refs"].items()}
V.ok(D5 == 8 and hN == [2, 6] and refs == {"J": [2], "R": [Fr("4.4")], "B": [6]} and "8{,}0" in Q["b5"]["enonce"]
     and "$2{,}0$ cm" in Q["b5"]["enonce"] and "$6{,}0$ cm" in Q["b5"]["enonce"], "b5 : plaque du schéma = données de l'énoncé")
V.cle(Q["b5"], [len(hN) > 1, refs["R"][0] in hN, max(hN) / D5 == Fr(3, 4) and nombre(Q["b5"]["choix"][2]) == Fr("0.75"),
                min(hN) / D5 == nombre(Q["b5"]["choix"][3]), refs["J"][0] in hN and refs["B"][0] in hN])
V.ok(min(hN) / D5 == Fr(1, 4) and D5 / min(hN) == 4, "b5 : R_f bas = 0,25 ; 4,0 est l'inverse D/d")

# ================================================================ quiz 3
V.titre("Quiz 3 : composition d'un mélange")
v1 = 350 * Fr(78, 100)
V.ok(v1 == 273, "c1 : 350 × 78 % = 273 L")
V.cle(Q["c1"], [nombre(c) == v1 for c in Q["c1"]["choix"]])
V.ok(nombre(Q["c1"]["choix"][1]) == 350 * Fr(21, 100) and round(350 / Fr("0.78")) == nombre(Q["c1"]["choix"][3]),
     "c1 : distracteurs = dioxygène (73,5 L) et division par 0,78 (449 L)")
V.vf(Q["c2"], Fr(270, 450) * 100 == 60)
m3 = Fr("4.10") * Fr(89, 100)
V.saisies(Q["c3"], m3, Q["c3"]["tolerance"])
V.ok(round(float(m3), 2) == 3.65 and round(float(Fr("4.10") - m3), 2) == 0.45, "c3 : 3,65 g de cuivre, 0,45 g d'autres métaux")
pc4 = [Fr(24, 300), Fr(9, 30), Fr("0.24") / Fr("2.0"), Fr("6.25") / 125]
V.ok([100 * p for p in pc4] == [nombre(d) for d in Q["c4"]["droite"]] == [8, 30, 12, 5], "c4 : 8 %, 30 %, 12 %, 5 % dans l'ordre")
V.ok(abs(Fr("0.24") / 2000 * 100 - Fr("0.012")) == 0, "c4 : kilogrammes divisés par grammes donneraient 0,012 %")
env5, out5 = executer(Q["c5"]["enonce"])
tot5 = env5["total"]
env5b = dict(env5)
env5b["volumes"] = dict(env5["volumes"], **{"dioxygène": 110.0})
x_b = env5b["volumes"]["diazote"] / sum(env5b["volumes"].values()) * 100
V.cle(Q["c5"], [tot5 == 500.0, "dioxygène 21.0" in out5, False,
                abs(sum(float(l.split()[-1]) for l in out5) - 100) < 1e-9, round(x_b, 1) == 78.0])
V.ok(out5 == ["diazote 78.0", "dioxygène 21.0", "argon 1.0"] and round(x_b, 1) == 77.2, f"c5 : affichage exécuté {out5} ; avec 110.0, diazote {x_b:.1f}")

# ================================================================ épreuve
V.titre("Épreuve : le sirop de menthe")
ctx = EXO["contexte"]
for t in ("$62\\ \\%$", "$70$ cL", "D = 7{,}5", "E102", "E131"):
    V.ok(t in ctx, f"contexte : « {t} »")
V.ok(Q["x1"]["choix"][Q["x1"]["bonne"]] == "un mélange homogène", "x1 : mélange homogène")
V.vf(Q["x2"], False)
rho = Fr("19.8") / Fr("15.0")
V.ok(rho == Fr("1.32") and abs(POINTS["x3"]["rho"] - 1.32) < 1e-12, "x3 : ρ = 19,8 / 15,0 = 1,32 g/mL")
V.saisies(Q["x3"], rho, Q["x3"]["tolerance"])
Px = POINTS["epreuve"]
D, dE = Fr(str(Px["D"])), Fr(str(Px["E131"]))
V.ok(D == Fr("7.5") and dE == Fr("4.5") and Px["S"] == [Px["E102"], Px["E131"]], "x4 : plaque du contexte (S = E102 + E131)")
rf = dE / D
V.cle(Q["x4"], [nombre(c) == rf for c in Q["x4"]["choix"]])
V.ok(rf == Fr("0.6") and round(float(D / dE), 1) == 1.7 and nombre(Q["x4"]["choix"][3]) == D - dE, "x4 : R_f = 0,60 ; D/d ≈ 1,7 ; D − d = 3,0")
V.ok(len(Q["x5"]["gauche"]) == 4 and "eau" in Q["x5"]["droite"][0] and "deux" in Q["x5"]["droite"][1]
     and "E102 et E131" in Q["x5"]["droite"][2] and Q["x5"]["droite"][3] == "Le sirop est un mélange.", "x5 : paires relues dans l'ordre")
m_sirop = rho * 700
sucre = m_sirop * Fr(62, 100)
V.ok(m_sirop == 924 and round(float(sucre)) == 573, f"x6 : 924 g de sirop, {float(sucre):.2f} g de sucre")
V.saisies(Q["x6"], sucre, Q["x6"]["tolerance"])
V.ok(abs(POINTS["x6"]["m_sucre"] - float(sucre)) < 1e-9, "x6 : chaîne du schéma")
ms = rho * 40
su = ms * Fr(62, 100)
w = su / (ms + 280) * 100
V.ok(ms == Fr("52.8") and round(float(su), 1) == 32.7 and round(float(w), 1) == 9.8, f"x7 : sucre {float(su):.3f} g dans {float(ms + 280)} g : {float(w):.2f} %")
V.cle(Q["x7"], [abs(nombre(c) - w) < Fr(1, 20) for c in Q["x7"]["choix"]])
V.ok(round(62 / 8, 1) == 7.8 and round(float(su / 280 * 100), 1) == 11.7, "x7 : distracteurs 62/8 ≈ 7,8 % et sucre / eau ≈ 11,7 %")
env8, out8 = executer(Q["x8"]["enonce"])
V.ok(abs(env8["masses"]["sucre"] - round(float(su), 1)) < 1e-9 and abs(env8["masses"]["autres"] - round(float(ms - su), 1)) < 1e-9
     and env8["masses"]["eau"] == 280.0, "x8 : masses du programme = celles de la question précédente")
V.cle(Q["x8"], [abs(env8["total"] - 332.8) < 1e-9, "sucre 9.8" in out8, "eau 100.0" in out8, False, w < 62])
V.ok(out8 == ["eau 84.1", "sucre 9.8", "autres 6.0"] and POINTS["x8"] == [True, True, False, False, True],
     f"x8 : affichage exécuté {out8} ; verdicts du schéma")

V.fin()
