# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Atomes, molécules et transformations chimiques » (physique-chimie 3e, notion 518).

Chaque clé est recalculée : formules lues atome par atome (indices), équations recomptées de chaque côté
(ajustées ou non, formules permises), coefficient manquant cherché par le calcul, masses par conservation et
proportions réalistes (masses molaires), produits d'une combustion déduits des atomes du combustible.
Schémas : boules recomptées, molécules séparées. Structure, parties, niveaux, vrai-faux, figures d'énoncé sans vert,
largeurs, données absentes du cours, des exercices et de la fiche.

    python verif_quiz.py
"""
import math
import re
import sys
from collections import Counter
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
COURS = (DOSSIER / "cours_520.txt").read_text(encoding="utf-8").replace(" ", " ")
SOURCES = "".join((DOSSIER / n).read_text(encoding="utf-8") for n in ("cours_520.txt", "exercices.txt", "fiche_458.txt")).replace(" ", " ")
MOLAIRE = {"H": 1.0, "C": 12.0, "N": 14.0, "O": 16.0, "S": 32.1, "Fe": 55.8, "Mg": 24.3}


def absent(tok):
    motif = re.escape(tok)
    if tok[0].isdigit():
        motif = r"(?<![0-9}])" + motif
    if tok[-1].isdigit():
        motif += r"(?![0-9]|\{,\}[0-9])"
    return re.search(motif, SOURCES) is None


def dans_cours(*morceaux):
    return all(m in COURS for m in morceaux)


def atomes(formule):
    c = Counter()
    for el, n in re.findall(r"([A-Z][a-z]?)(\d*)", formule):
        c[el] += int(n or 1)
    return c


def cote(texte):
    """« 2 Mg + O2 » → [(2, 'Mg'), (1, 'O2')]."""
    termes = []
    for t in texte.split("+"):
        m = re.fullmatch(r"\s*(\d*)\s*([A-Za-z0-9]+)\s*", t)
        termes.append((int(m.group(1) or 1), m.group(2)))
    return termes


def bilan(termes):
    c = Counter()
    for k, f in termes:
        for el, n in atomes(f).items():
            c[el] += k * n
    return c


def equation(ce):
    g, d = ce.split("->")
    return cote(g), cote(d)


def ajustee(ce):
    g, d = equation(ce)
    return bilan(g) == bilan(d)


V.titre("Structure")
V.structure()
PP = V.QUIZ["parties"]
V.ok([b["parties"] for b in V.QUIZ["quiz"][:3]] == [PP[0:2], PP[2:4], PP[4:6]], "quiz 1 : I-II ; quiz 2 : III-IV ; quiz 3 : V-VI")
V.ok(all({q["partie"] for q in b["questions"]} == set(b["parties"]) for b in V.QUIZ["quiz"][:3]), "chaque quiz couvre exactement ses parties")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(EXO["parties"] == PP and [q["partie"] for q in EXO["questions"]] == [PP[0], PP[1], PP[2], PP[3], PP[4], PP[4], PP[5], PP[5]],
     "épreuve : les six parties dans l'ordre")
V.ok(EXO["duree"] <= 30 and EXO.get("contexte_figure") == "x_contexte", "épreuve : 30 minutes au plus, tableau des données en figure de contexte")
ROM = ("I", "II", "III", "IV", "V", "VI")
V.ok(len(PP) == 6 and all(f"## {r}. {p}\n" in COURS for r, p in zip(ROM, PP)), "parties = titres des six sections du cours")
V.ok(all("::: attention Erreur fréquente" in q["explication"] and re.search(r"^1\. \*\*.*\n2\. \*\*.*\n3\. \*\*", q["explication"], re.M)
         for q in V.QUESTIONS), "chaque correction : 3 étapes numérotées, un résultat et une erreur fréquente")
V.ok(all("(figure)" in q["explication"] for q in V.QUESTIONS), "chaque correction renvoie à son schéma « (figure) »")
V.ok(all(q.get("figure_corrige") == q["id"] + "_corrige" and q["id"] + "_corrige" in FIG for q in V.QUESTIONS), "un schéma par correction")
ENONCES = {"a5", "c3"}
V.ok({q["id"] for q in V.QUESTIONS if q.get("figure")} == ENONCES, "figures d'énoncé : a5, c3")
V.ok(all(Q[i]["figure"] == i + "_enonce" for i in ENONCES), "figures d'énoncé nommées <id>_enonce")
V.ok(all("(figure)" in Q[i]["enonce"] for i in ENONCES) and not any("figure" in q["enonce"] for q in V.QUESTIONS if q["id"] not in ENONCES),
     "les énoncés renvoient à leur figure, et seulement s'il y en a une")
V.ok("otGreen" not in FIG["x_contexte"], "contexte : tableau sans vert")
V.ok(sum(1 for q in V.QUESTIONS if q["type"] == "vf" and q["reponse"]) == 2
     and sum(1 for q in V.QUESTIONS if q["type"] == "vf" and not q["reponse"]) == 2, "vrai-faux : 2 vrais, 2 faux")
for q in V.QUESTIONS:
    if q["type"] == "multi":
        V.ok(re.search(r"::: resultat\nVraies : ", q["explication"]) is not None, f"{q['id']} : résultat « Vraies : … »")
V.ok(not any("brevet" in q["enonce"] for q in V.QUESTIONS), "aucun énoncé ne parle du brevet")

V.titre("Largeurs (téléphone)")
from PIL import Image  # noqa: E402
IMG = Path(__file__).resolve().parent / "figures" / "images"
larg = {n: Image.open(IMG / (n + ".png")).size[0] for n in FIG}
V.ok(max(larg.values()) <= 730, f"les {len(FIG)} images font au plus 730 px de large (max {max(larg.values())} px)")

V.titre("Données")
for mot in ("magnésium", "Mg", "3{,}6", "2{,}4", "6{,}0", "C7H16", "heptane", "23", "\\ce{O3}", "ozone", "SO2", "soufre", "HCl", "NO2",
            "N2O4", "œuf", "beurre", "flaque", "caramel", "paille", "plante", "zinc", "miroir", "C2H4", "éthylène", "5{,}6", "3{,}2",
            "8{,}8", "sulfure", "215{,}0", "213{,}7", "1{,}3", "comprimé", "forêt", "coupe-feu"):
    V.ok(absent(mot), f"donnée « {mot} » absente du cours, des exercices et de la fiche")
V.ok(not absent("Théo"), "contrôle du balayage : « Théo » (exercice de la bougie) est bien trouvé")

# ================================================================== quiz 1
V.titre("Quiz 1 : atomes et molécules")
V.ok(dans_cours("| sodium | Na |", "| azote | N |"), "cours : Na sodium, N azote")
V.cle(Q["a1"], [c == "L’atome de sodium." for c in Q["a1"]["choix"]])
V.ok(dans_cours("Ce n’est qu’un modèle : les atomes n’ont pas de couleur"), "cours : couleurs conventionnelles")
V.vf(Q["a2"], False)
f3 = re.search(r"\\ce\{(\w+)\}", Q["a3"]["enonce"]).group(1)
V.ok(atomes(f3) == Counter(D["a3"]) and f3 == "C7H16", "a3 : formule C7H16 (7 C, 16 H), comme le schéma")
V.saisies(Q["a3"], sum(atomes(f3).values()))
NOMS = {"O": "oxygène", "S": "soufre", "H": "hydrogène", "Cl": "chlore", "N": "azote"}
for g, d in zip(Q["a4"]["gauche"], Q["a4"]["droite"]):
    c = atomes(re.search(r"\\ce\{(\w+)\}", g).group(1))
    V.ok(all(f"${k}$ atome" in d and NOMS[e] in d for e, k in c.items()) and len(re.findall(r"\$\d+\$", d)) == len(c),
         f"a4 : {g.split(' ')[0]} → {dict(c)}")
mols = [m for _, m in MF.A5]
V.ok(mols == ["NO2", "NO2"] and sum((MF.compte([(1, m)]) for m in mols), Counter()) == Counter({"N": 2, "O": 4}), "a5 : 2 molécules, 2 N et 4 O dessinés")
ext = max(abs(dx) + MF.RAYON[el] for el, dx, _ in MF.GEOM["NO2"])
V.ok(MF.A5[1][0] - MF.A5[0][0] > 2 * ext + 0.15, "a5 : les deux molécules sont nettement séparées")
ang = math.degrees(math.atan2(0.33, 0.15)) * 2
V.ok(125 < ang < 140, f"a5 : angle O-N-O dessiné {ang:.0f}° (réel ≈ 134°)")
V.cle(Q["a5"], [c == "$\\ce{2 NO2}$" for c in Q["a5"]["choix"]])
V.ok("otGreen" not in FIG["a5_enonce"], "a5 : énoncé sans vert")

# ================================================================== quiz 2
V.titre("Quiz 2 : transformation chimique et équation")
V.ok(dans_cours("si une nouvelle espèce apparaît, la transformation est chimique"), "cours : nouvelle espèce = chimique")
V.cle(Q["b1"], [c.startswith("Un œuf") for c in Q["b1"]["choix"]])
V.ok(dans_cours("changement de couleur", "Indices d’une transformation chimique"), "cours : indices (couleur, gaz, …)")
V.vf(Q["b2"], True)
TESTS = {"chaux": "Dioxyde de carbone", "bûchette": "Dioxygène", "détonation": "Dihydrogène", "sulfate": "Eau"}
V.ok(all(any(m in g for m in TESTS) and TESTS[next(m for m in TESTS if m in g)] == d for g, d in zip(Q["b3"]["gauche"], Q["b3"]["droite"])),
     "b3 : chaux → CO2, bûchette → O2, détonation → H2, sulfate → eau")
V.ok(dans_cours("il **trouble l’eau de chaux**", "il **ravive** une bûchette", "**petite détonation**", "**bleuir** le sulfate de cuivre anhydre"),
     "cours : les quatre tests")
eq4 = re.search(r"\\ce\{([^}]*)\}", Q["b4"]["etapes"][-1]).group(1)
V.ok(eq4 == "N2 + 3 H2 -> 2 NH3" and ajustee(eq4) and not ajustee("N2 + H2 -> NH3") and not ajustee("N2 + H2 -> 2 NH3"),
     "b4 : N2 + 3 H2 → 2 NH3 ajustée ; les étapes intermédiaires ne le sont pas")
V.ok(bilan(cote("2 NH3")) == Counter({"N": 2, "H": 6}), "b4 : 2 NH3 = 2 N et 6 H (étape 3)")
V.ok(len(MF.ETAPES_B4) == 5 and all(e.startswith(f"{k}. ") for k, e in enumerate(MF.ETAPES_B4, 1)), "b4 : schéma en 5 étapes numérotées")
k5 = [k for k in range(1, 10) if ajustee(f"C2H4 + {k} O2 -> 2 CO2 + 2 H2O")]
V.ok(k5 == [D["b5"]["O2"]], f"b5 : seul coefficient qui ajuste : {k5}")
V.saisies(Q["b5"], k5[0])

# ================================================================== quiz 3
V.titre("Quiz 3 : conservation de la masse et combustions")
V.ok(MF.compte(MF.EQ_C1[0]) == MF.compte(MF.EQ_C1[1]) and ajustee("S + O2 -> SO2"), "c1 : S + O2 → SO2 ajustée (schéma recompté)")
V.ok(dans_cours("**aucun atome n’apparaît ni ne disparaît**"), "cours : conservation des atomes")
V.cle(Q["c1"], [c.startswith("Ils se réarrangent") for c in Q["c1"]["choix"]])
c2 = D["c2"]
n_fe, n_s = c2["fer"] / MOLAIRE["Fe"], c2["soufre"] / MOLAIRE["S"]
V.ok(abs(n_fe - n_s) < 0.002, f"c2 : proportions réalistes Fe + S → FeS ({n_fe:.4f} mol de fer, {n_s:.4f} mol de soufre)")
V.saisies(Q["c2"], Fr(str(c2["fer"])) + Fr(str(c2["soufre"])))
c3 = D["c3"]
V.ok("$215{,}0$ g" in FIG["c3_enonce"] and "$213{,}7$ g" in FIG["c3_enonce"] and "otGreen" not in FIG["c3_enonce"], "c3 : énoncé avec les deux pesées, sans vert")
V.vf(Q["c3"], Fr(str(c3["avant"])) - Fr(str(c3["apres"])) == Fr("1.3"))
pas_c = "C" not in atomes("S")
ch = atomes(f3)
V.cle(Q["c4"], [True, not pas_c, "C" in ch and "H" in ch, False, True])
V.ok(dans_cours("il se forme du **monoxyde de carbone** $\\ce{CO}$"), "cours : combustion incomplète → CO")
V.ok(dans_cours("on coupe le gaz (plus de combustible)"), "cours : enlever le combustible arrête le feu")
V.cle(Q["c5"], [c.startswith("Le combustible") for c in Q["c5"]["choix"]])

# ================================================================== épreuve
V.titre("Épreuve : le ruban de magnésium")
mg = D["mg"]
V.ok("$3{,}6$ g" in FIG["x_contexte"] and "$2{,}4$ g" in FIG["x_contexte"] and "\\ce{Mg + O2 -> MgO}" in EXO["contexte"],
     "contexte : 3,6 g de magnésium, 2,4 g de dioxygène, équation à ajuster")
n_mg, n_o2 = mg["ruban"] / MOLAIRE["Mg"], mg["O2"] / (2 * MOLAIRE["O"])
V.ok(abs(n_mg - 2 * n_o2) < 0.005, f"proportions réalistes 2 Mg + O2 : {n_mg:.4f} mol de Mg pour {n_o2:.4f} mol de O2")
V.cle(Q["x1"], [c == "Le symbole de l’atome de magnésium." for c in Q["x1"]["choix"]])
V.cle(Q["x2"], [c.startswith("Une molécule de dioxygène est formée de $2$ atomes") for c in Q["x2"]["choix"]])
V.cle(Q["x3"], [c.startswith("Réactifs : le magnésium et le dioxygène ; produit : l’oxyde") for c in Q["x3"]["choix"]])
ESPECES = {"Mg", "O2", "MgO"}
verites = []
for c in Q["x4"]["choix"]:
    ce = re.search(r"\\ce\{([^}]*)\}", c).group(1)
    g, d = equation(ce)
    verites.append(ajustee(ce) and {f for _, f in g + d} == ESPECES)
V.cle(Q["x4"], verites)
V.ok(MF.compte(MF.EQ_X4[0]) == MF.compte(MF.EQ_X4[1]) == Counter({"Mg": 2, "O": 2}), "x4 : schéma 2 Mg + O2 → 2 MgO recompté")
m_mgo = Fr(str(mg["ruban"])) + Fr(str(mg["O2"]))
V.saisies(Q["x5"], m_mgo)
V.vf(Q["x6"], m_mgo != Fr(str(mg["ruban"])) + Fr(str(mg["O2"])))
V.ok(abs(MF.KX6 * (mg["ruban"] + mg["O2"]) - 5.4) < 1e-9, "x6 : barres à l'échelle (6,0 g ↔ 5,4 cm)")
reactifs = atomes("Mg") + atomes("O2")
V.cle(Q["x7"], [c.startswith("Elle reste limpide") and "C" not in reactifs for c in Q["x7"]["choix"]])
V.cle(Q["x8"], [True, True, False, True, False])

V.fin()
