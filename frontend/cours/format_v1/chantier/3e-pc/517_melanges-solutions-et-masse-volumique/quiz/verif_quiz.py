# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Mélanges, solutions et masse volumique » (physique-chimie 3e, notion 517).

Chaque clé est recalculée : définitions relues dans le cours, masses conservées, masse maximale dissoute
(solubilité × volume), masses volumiques ρ = m / V, conversions d'unités, flotter si ρ objet < ρ liquide,
liquide séparateur entre les deux plastiques. Schémas : particules sans chevauchement, planche enfoncée de 0,45,
pomme de terre qui dépasse de 2 % de son volume, barres à l'échelle. Structure, parties, niveaux, vrai-faux,
figures d'énoncé sans vert, largeurs, données absentes du cours, des exercices et de la fiche.

    python verif_quiz.py
"""
import math
import re
import sys
from fractions import Fraction as Fr
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, MF = V.Q, V.FIGM
FIG = MF.FIGURES
D = MF.DONNEES
EXO = V.QUIZ["quiz"][3]
DOSSIER = Path(__file__).resolve().parents[1]
COURS = (DOSSIER / "cours_519.txt").read_text(encoding="utf-8").replace(" ", " ")
SOURCES = "".join((DOSSIER / n).read_text(encoding="utf-8") for n in ("cours_519.txt", "exercices.txt", "fiche_457.txt")).replace(" ", " ")


def absent(tok):
    motif = re.escape(tok)
    if tok[0].isdigit():
        motif = r"(?<![0-9}])" + motif
    if tok[-1].isdigit():
        motif += r"(?![0-9]|\{,\}[0-9])"
    return re.search(motif, SOURCES) is None


def dans_cours(*morceaux):
    return all(m in COURS for m in morceaux)


def nombre(t):
    """Premier nombre écrit en LaTeX français dans t : 1{,}30 ou 1\\,170."""
    m = re.search(r"\$([0-9][0-9\\,{}]*)\$", t)
    return Fr(m.group(1).replace("\\,", "").replace("{,}", ".")) if m else None


def flotte(rho_objet, rho_liquide):
    return rho_objet < rho_liquide


V.titre("Structure")
V.structure()
PP = V.QUIZ["parties"]
V.ok([b["parties"] for b in V.QUIZ["quiz"][:3]] == [PP[0:1], PP[1:3], PP[3:5]], "quiz 1 : partie I ; quiz 2 : II-III ; quiz 3 : IV-V")
V.ok(all({q["partie"] for q in b["questions"]} == set(b["parties"]) for b in V.QUIZ["quiz"][:3]), "chaque quiz couvre exactement ses parties")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(EXO["parties"] == PP and [q["partie"] for q in EXO["questions"]] == [PP[0], PP[1], PP[1], PP[1], PP[2], PP[3], PP[4], PP[4]],
     "épreuve : les cinq parties dans l'ordre")
V.ok(EXO["duree"] <= 30 and EXO.get("contexte_figure") == "x_contexte", "épreuve : 30 minutes au plus, tableau des données en figure de contexte")
ROM = ("I", "II", "III", "IV", "V")
V.ok(len(PP) == 5 and all(f"## {r}. {p}\n" in COURS for r, p in zip(ROM, PP)), "parties = titres des cinq sections du cours")
V.ok(all("::: attention Erreur fréquente" in q["explication"] and re.search(r"^1\. \*\*.*\n2\. \*\*.*\n3\. \*\*", q["explication"], re.M)
         for q in V.QUESTIONS), "chaque correction : 3 étapes numérotées, un résultat et une erreur fréquente")
V.ok(all("(figure)" in q["explication"] for q in V.QUESTIONS), "chaque correction renvoie à son schéma « (figure) »")
V.ok(all(q.get("figure_corrige") == q["id"] + "_corrige" and q["id"] + "_corrige" in FIG for q in V.QUESTIONS), "un schéma par correction")
ENONCES = {"c1", "c2"}
V.ok({q["id"] for q in V.QUESTIONS if q.get("figure")} == ENONCES, "figures d'énoncé : c1, c2")
V.ok(all(Q[i]["figure"] == i + "_enonce" for i in ENONCES), "figures d'énoncé nommées <id>_enonce")
V.ok(all("(figure)" in Q[i]["enonce"] for i in ENONCES) and not any("figure" in q["enonce"] for q in V.QUESTIONS if q["id"] not in ENONCES),
     "les énoncés renvoient à leur figure, et seulement s'il y en a une")
V.ok("otGreen" not in FIG["x_contexte"], "contexte : tableau sans vert")
V.ok(sum(1 for q in V.QUESTIONS if q["type"] == "vf" and q["reponse"]) == 2
     and sum(1 for q in V.QUESTIONS if q["type"] == "vf" and not q["reponse"]) == 2, "vrai-faux : 2 vrais, 2 faux")
for q in V.QUESTIONS:
    if q["type"] == "multi":
        V.ok(re.search(r"::: resultat\nVraies : ", q["explication"]) is not None, f"{q['id']} : résultat « Vraies : … »")
V.ok(not any(re.search(r"(premi|deuxi|troisi|quatri|cinqui)[eè]m?e? (réponse|choix|proposition)", q["explication"]) for q in V.QUESTIONS),
     "aucune correction ne désigne un choix par sa place")
V.ok(not any("brevet" in q["enonce"] for q in V.QUESTIONS), "aucun énoncé ne parle du brevet")

V.titre("Largeurs (téléphone)")
from PIL import Image  # noqa: E402
IMG = Path(__file__).resolve().parent / "figures" / "images"
larg = {n: Image.open(IMG / (n + ".png")).size[0] for n in FIG}
V.ok(max(larg.values()) <= 730, f"les {len(FIG)} images font au plus 730 px de large (max {max(larg.values())} px)")

V.titre("Données")
for mot in ("cuivre pur", "source", "soupe", "salade", "gazeuse", "pétrole", "farine", "permanganate", "160", "172", "60 g", "0{,}15",
            "54", "navigateur", "grenadine", "39{,}0", "30{,}0", "1{,}30", "figurine", "36{,}5", "22{,}0", "27{,}0", "7{,}3", "polystyrène",
            "sapin", "450", "0{,}45", "polypropylène", "PET", "0{,}91", "1{,}38", "1{,}60", "Lucie", "saumure", "olive", "argile",
            "pomme de terre", "155", "1\\,155", "1\\,050", "1{,}10", "1{,}08", "1{,}05", "0{,}65"):
    V.ok(absent(mot), f"donnée « {mot} » absente du cours, des exercices et de la fiche")
V.ok(not absent("Sofia"), "contrôle du balayage : « Sofia » (exercice de la boisson) est bien trouvée")

# ================================================================== quiz 1
V.titre("Quiz 1 : corps purs et mélanges")
V.ok(dans_cours("Un **corps pur** est constitué d’une seule espèce chimique", "Un **mélange** est constitué de plusieurs espèces chimiques"),
     "cours : corps pur = une espèce, mélange = plusieurs")
ESPECES_A1 = [1, 2, 3, 3]          # cuivre pur ; eau + sels ; eau, sucre, gaz ; diazote, dioxygène, autres gaz
V.cle(Q["a1"], [n == 1 for n in ESPECES_A1])
V.ok(len(MF.CUIVRE) == 20 and len(set(MF.CUIVRE)) == 20, "a1 : 20 atomes de cuivre identiques, rangés")
x0, x1, y0, y1 = MF.BOITE2
pts = MF.EAU_ROBINET
V.ok(sum(1 for p in pts if p[2] == MF.R_EAU) == 18 and sum(1 for p in pts if p[2] == MF.R_ION) == 4, "a1 : 18 molécules d'eau et 4 ions dissous")
V.ok(all(x0 < x - r and x + r < x1 and y0 < y - r and y + r < y1 for x, y, r in pts), "a1 : toutes les particules dans leur cadre")
V.ok(all(math.hypot(p[0] - q[0], p[1] - q[1]) >= p[2] + q[2] for i, p in enumerate(pts) for q in pts[i + 1:]), "a1 : particules sans chevauchement")
V.ok(dans_cours("on évapore quelques gouttes de filtrat : il reste un léger dépôt"), "cours : un dépôt après évaporation révèle des espèces dissoutes")
V.vf(Q["a2"], True)
V.ok(dans_cours("Il est **hétérogène** quand on distingue au moins deux constituants"), "cours : hétérogène = au moins deux constituants visibles")
CONSTITUANTS_VISIBLES = [1, 2, 1, 2, 2]     # thé ; bouillon + morceaux ; eau vinaigrée ; fruits ; liquide + bulles
V.cle(Q["a3"], [n == 1 for n in CONSTITUANTS_VISIBLES])
V.ok(dans_cours("S’il devient **bleu**, le liquide contient de l’eau"), "cours : sulfate de cuivre anhydre bleu = présence d'eau")
V.cle(Q["a4"], [c == "Le liquide contient de l’eau." for c in Q["a4"]["choix"]])
mots = [("pétrole", "pétrole au-dessus"), ("sable", "dépôt"), ("farine", "trouble"), ("sucre", "limpide")]
V.ok(all(a in g and b in d for (a, b), g, d in zip(mots, Q["a5"]["gauche"], Q["a5"]["droite"])), "a5 : pétrole → couches, sable → dépôt, farine → trouble, sucre → limpide")
V.ok([n.split("\\\\")[1] for n, *_ in MF.A5] == ["pétrole", "sable", "farine", "sucre"] and MF.A5[0][1][1][1] == MF.PETROLE,
     "a5 : schéma dans le même ordre, pétrole en couche du haut")

# ================================================================== quiz 2
V.titre("Quiz 2 : solutions et séparation")
V.ok(dans_cours("Le **soluté** est l’espèce qu’on dissout", "Le **solvant** est le liquide qui dissout"), "cours : soluté, solvant")
V.cle(Q["b1"], [c.startswith("Le permanganate est le soluté, l’eau le solvant") for c in Q["b1"]["choix"]])
V.ok(dans_cours("$$m_{\\text{solution}} = m_{\\text{solvant}} + m_{\\text{soluté}}$$"), "cours : la masse se conserve lors d'une dissolution")
V.saisies(Q["b2"], D["b2"]["eau"] + D["b2"]["sucre"])
mx3 = Fr(D["b3"]["solubilite"]) * Fr("0.15")
V.ok(D["b3"]["V"] == 0.15 and mx3 == 54 and "$360$ g/L" in Q["b3"]["enonce"] and "$0{,}15$ L" in Q["b3"]["enonce"] and "$60$ g" in Q["b3"]["enonce"],
     "b3 : 360 g/L × 0,15 L = 54 g au plus, 60 g versés")
V.ok(dans_cours("Sel dans l’eau à $20$ °C : environ $360$ g/L"), "cours : solubilité du sel 360 g/L à 20 °C")
V.vf(Q["b3"], D["b3"]["sel"] <= mx3)
V.ok(D["b3"]["sel"] - mx3 == 6 and "$60 - 54 = 6$ g" in Q["b3"]["explication"], "b3 : 6 g restent au fond")
cles = [("décant", "dépose"), ("filtr", "filtre"), ("coupelle", "filtrat"), ("chauff", "évapore"), ("récup", "sel")]
V.ok(all(a in e.lower() or b in e for (a, b), e in zip(cles, Q["b4"]["etapes"])) and len(MF.ETAPES_B4) == 5,
     "b4 : décanter, filtrer, filtrat en coupelle, chauffer, récupérer (schéma dans le même ordre)")
V.ok(all(e.startswith(f"{k}. ") for k, e in enumerate(MF.ETAPES_B4, 1)), "b4 : étapes du schéma numérotées dans l'ordre")
V.ok(dans_cours("On obtient ainsi de l’eau distillée à partir d’eau salée", "une vaporisation puis une liquéfaction"), "cours : distillation de l'eau salée")
V.cle(Q["b5"], [c.startswith("La distillation") for c in Q["b5"]["choix"]])

# ================================================================== quiz 3
V.titre("Quiz 3 : masse volumique, flotter ou couler")
m1, v1 = Fr(str(D["c1"]["m"])), Fr(str(D["c1"]["V"]))
rho1 = m1 / v1
attendus = [round(rho1, 2), round(v1 / m1, 2), m1 - v1, m1 * v1]
V.ok([nombre(c) for c in Q["c1"]["choix"]] == [Fr(str(float(a))) for a in attendus], "c1 : choix = m/V, V/m, m − V, m × V")
V.cle(Q["c1"], [nombre(c) == rho1 for c in Q["c1"]["choix"]])
V.ok("otGreen" not in FIG["c1_enonce"] and "$39{,}0$ g" in FIG["c1_enonce"], "c1 : énoncé sans vert, masse lue sur la balance")
c2 = D["c2"]
v2 = Fr(str(c2["apres"])) - Fr(str(c2["avant"]))
V.ok(v2 == 5 and "$36{,}5$ g" in Q["c2"]["enonce"], "c2 : volume de la figurine 27,0 − 22,0 = 5,0 cm³")
V.saisies(Q["c2"], Fr(str(c2["m"])) / v2)
V.ok(abs(0.34 * 0.47 + math.pi * 0.12 ** 2 - 0.7 * v2 * MF.K2) < 0.03, "c2 : figurine dessinée avec l'aire de 5 mL à l'échelle de l'éprouvette")
V.ok(dans_cours("$1$ g/mL $= 1$ g/cm³ $= 1$ kg/L $= 1\\,000$ kg/m³"), "cours : conversions")
G_PAR_CM3_EN_KG_PAR_L = Fr(1, 1000) / Fr(1, 1000)          # 1 g/cm³ = 0,001 kg / 0,001 L
G_PAR_ML_EN_KG_PAR_M3 = Fr(1, 1000) / Fr(1, 10 ** 6)       # 1 g/mL = 0,001 kg / 10⁻⁶ m³
V.cle(Q["c3"], [True, False, G_PAR_CM3_EN_KG_PAR_L == 1, G_PAR_ML_EN_KG_PAR_M3 == 1, True])
V.ok(G_PAR_ML_EN_KG_PAR_M3 == 1000, "c3 : 1 g/mL = 1 000 kg/m³")
rho4 = Fr(D["c4"]["sapin"], 1000)
V.vf(Q["c4"], not flotte(rho4, 1))
V.ok(abs(MF.ENFONCE_C4 - float(rho4) * MF.EPAIS_C4) < 1e-12, "c4 : planche enfoncée de 0,45 de son épaisseur (rapport des masses volumiques)")
c5 = D["c5"]
liquides = [nombre(c) for c in Q["c5"]["choix"][:3]]
V.ok(liquides == [Fr(str(c5[k])) for k in ("eau", "ethanol", "dense")], "c5 : liquides proposés = eau, éthanol, solution dense")
separe = [flotte(c5["PP"], float(r)) and not flotte(c5["PET"], float(r)) for r in liquides] + [False]
V.cle(Q["c5"], separe)
V.ok(not flotte(c5["PP"], c5["ethanol"]) and not flotte(c5["PET"], c5["ethanol"]) and flotte(c5["PP"], c5["dense"]) and flotte(c5["PET"], c5["dense"]),
     "c5 : dans l'éthanol les deux coulent, dans la solution dense les deux flottent")

# ================================================================== épreuve
V.titre("Épreuve : la saumure de Lucie")
s = D["saumure"]
V.ok("$155$ g de gros sel dans $1{,}000$ L" in EXO["contexte"] and "$1\\,050$ mL" in FIG["x_contexte"] and "$1{,}08$ g/mL" in FIG["x_contexte"],
     "contexte : 155 g de sel, 1,000 L d'eau, 1 050 mL, pomme de terre 1,08 g/mL")
V.cle(Q["x1"], [c.startswith("Un mélange homogène") for c in Q["x1"]["choix"]])
V.cle(Q["x2"], [c == "L’eau" for c in Q["x2"]["choix"]])
m_eau = Fr(str(s["V_eau"])) * 1000            # 1,00 g/mL × 1 000 mL
m_saumure = m_eau + s["sel"]
V.saisies(Q["x3"], m_saumure)
mx4 = Fr(s["solubilite"]) * Fr(str(s["V_eau"]))
V.vf(Q["x4"], s["sel"] <= mx4)
V.ok(abs(MF.KX4 * mx4 - 5.0) < 1e-9, "x4 : barres à l'échelle (360 g ↔ 5,0 cm, 155 g ↔ 2,15 cm)")
V.cle(Q["x5"], [c.startswith("Par filtration") for c in Q["x5"]["choix"]])
rho6 = m_saumure / s["V"]
V.ok(rho6 == Fr(11, 10), "x6 : 1 155 / 1 050 = 1,10 g/mL exactement")
V.saisies(Q["x6"], rho6)
V.cle(Q["x7"], [c.startswith("Elle flotte") for c in Q["x7"]["choix"]])
V.ok(flotte(s["pomme"], float(rho6)), "x7 : 1,08 < 1,10, la pomme de terre flotte")
a = MF.EMERGE7 / MF.RY7
cap = a * a * (3 - a) / 4
V.ok(abs(cap - (1 - s["pomme"] / float(rho6))) < 0.003, f"x7 : volume émergé {cap:.3f} ≈ 1 − 1,08/1,10 = {1 - s['pomme'] / float(rho6):.3f}")
V.cle(Q["x8"], [not flotte(s["pomme"], 1.00), not flotte(s["pomme"], float(rho6)), flotte(s["bois"], float(rho6)), False,
                not flotte(s["pomme"], s["dilue"])])
V.ok([r for _, r in MF.X8] == [1.00, s["dilue"], float(rho6)], "x8 : schéma avec l'eau, la saumure diluée et la saumure de Lucie")

V.fin()
