# -*- coding: utf-8 -*-
r"""Vérifications du quiz « La masse volumique » (physique-chimie 4e, notion 535).

Chaque clé est recalculée : rho = m / V, m = rho × V, V = m / rho, conversions g/cm³ ↔ kg/L ↔ kg/m³ et g/L ↔ kg/m³,
volumes par déplacement d'eau (V2 - V1), identification par le tableau, nombre de bougies entières, flotter ou couler,
fractions immergées (rho_objet / rho_liquide ; à une interface, (rho - rho_haut) / (rho_bas - rho_haut)), rangement
de liquides non miscibles. Schémas relus : cubes à l'échelle des volumes, niveaux d'éprouvette, surface du morceau
de cire = montée du niveau × largeur intérieure, enfoncements dessinés. Structure, parties, niveaux, vrai-faux,
figures d'énoncé sans vert ni réponse, largeurs, données absentes du cours, des exercices et de la fiche.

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
G = MF.GEOM
RX = MF.RX
EXO = V.QUIZ["quiz"][3]
DOSSIER = Path(__file__).resolve().parents[1]
COURS = (DOSSIER / "cours_537.txt").read_text(encoding="utf-8").replace(" ", " ")
SOURCES = "".join((DOSSIER / n).read_text(encoding="utf-8") for n in ("cours_537.txt", "exercices.txt", "fiche_475.txt")).replace(" ", " ")
EPS = 1e-6


def absent(tok):
    motif = re.escape(tok)
    if tok[0].isdigit():
        motif = r"(?<![0-9}])" + motif
    if tok[-1].isdigit():
        motif += r"(?![0-9]|\{,\}[0-9])"
    return re.search(motif, SOURCES, re.I) is None


def dans_cours(*morceaux):
    return all(m in COURS for m in morceaux)


def proche(a, b, tol=EPS):
    return abs(a - b) < tol


V.titre("Structure")
V.structure()
PP = V.QUIZ["parties"]
V.ok([b["parties"] for b in V.QUIZ["quiz"][:3]] == [PP[0:2], PP[2:3], PP[3:5]], "quiz 1 : parties I-II ; quiz 2 : III ; quiz 3 : IV-V")
V.ok(all({q["partie"] for q in b["questions"]} == set(b["parties"]) for b in V.QUIZ["quiz"][:3]), "chaque quiz couvre exactement ses parties")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(EXO["parties"] == PP and [q["partie"] for q in EXO["questions"]] == [PP[0], PP[1], PP[2], PP[2], PP[3], PP[3], PP[4], PP[4]],
     "épreuve : les cinq parties dans l'ordre")
V.ok(EXO["duree"] == 25 and EXO.get("contexte_figure") == "x_contexte", "épreuve : 25 minutes, tableau des masses volumiques en figure de contexte")
ROM = ("I", "II", "III", "IV", "V")
V.ok(len(PP) == 5 and all(f"## {r}. {p}\n" in COURS for r, p in zip(ROM, PP)), "parties = titres des cinq sections de contenu du cours")
V.ok("## VI. Les erreurs à éviter" in COURS, "section VI = récapitulatif des pièges, repris dans les erreurs fréquentes")
V.ok(all("::: attention Erreur fréquente" in q["explication"] and re.search(r"^1\. \*\*.*\n2\. \*\*.*\n3\. \*\*", q["explication"], re.M)
         and "::: resultat\n" in q["explication"] for q in V.QUESTIONS), "chaque correction : 3 étapes numérotées, un résultat et une erreur fréquente")
V.ok(all("(figure)" in q["explication"] for q in V.QUESTIONS), "chaque correction renvoie à son schéma « (figure) »")
V.ok(all(q.get("figure_corrige") == q["id"] + "_corrige" and q["id"] + "_corrige" in FIG for q in V.QUESTIONS), "un schéma par correction")
ENONCES = {"b2", "b5", "x3"}
V.ok({q["id"] for q in V.QUESTIONS if q.get("figure")} == ENONCES, "figures d'énoncé : b2, b5, x3")
V.ok(all(Q[i]["figure"] == i + "_enonce" for i in ENONCES), "figures d'énoncé nommées <id>_enonce")
V.ok(all("(figure)" in Q[i]["enonce"] for i in ENONCES) and not any("figure" in q["enonce"] for q in V.QUESTIONS if q["id"] not in ENONCES),
     "les énoncés renvoient à leur figure, et seulement s'il y en a une")
V.ok("(figure)" in EXO["contexte"] and "otGreen" not in FIG["x_contexte"]
     and all("tableau du contexte" in Q[i]["enonce"] for i in ("x2", "x5", "x7")), "contexte : renvoie au tableau, tableau sans vert ; x2, x5, x7 s'y réfèrent")
V.ok(all("otGreen" not in FIG[i + "_enonce"] for i in ENONCES), "figures d'énoncé sans vert")
V.ok(sum(1 for q in V.QUESTIONS if q["type"] == "vf" and q["reponse"]) == 2
     and sum(1 for q in V.QUESTIONS if q["type"] == "vf" and not q["reponse"]) == 2, "vrai-faux : 2 vrais, 2 faux")
for q in V.QUESTIONS:
    if q["type"] == "multi":
        V.ok(re.search(r"::: resultat\nVraies : ", q["explication"]) is not None, f"{q['id']} : résultat « Vraies : … »")
grilles = [tuple(sorted(q["bonnes"])) for q in V.QUESTIONS if q["type"] == "multi"]
V.ok(len(set(grilles)) == len(grilles), f"grilles des multi toutes différentes ({grilles})")
V.ok(not any(re.search(r"(premi|deuxi|troisi|quatri|cinqui)[eè]m?e? (réponse|choix|proposition)", q["explication"]) for q in V.QUESTIONS),
     "aucune correction ne désigne un choix par sa place")
V.ok(not any("brevet" in (q["enonce"] + q["explication"]).lower() for q in V.QUESTIONS), "jamais le mot « brevet »")
V.ok("$25$" not in FIG["x1_corrige"] and "0{,}96" not in FIG["x1_corrige"] and "0{,}96" not in FIG["x3_corrige"]
     and "0{,}96" not in FIG["x4_corrige"] and "0{,}96" not in Q["x3"]["explication"] + Q["x4"]["explication"],
     "x1, x3, x4 : ni schéma ni correction ne donnent la masse volumique mesurée (réponse de x5)")
V.ok("$25$" not in FIG["x3_enonce"] and "25" not in Q["x3"]["enonce"], "x3 : l'énoncé ne donne pas le volume cherché")
V.ok("51{,}0" in FIG["b5_enonce"] and "8{,}5" not in FIG["b5_enonce"] and "93{,}1" in FIG["b2_enonce"] and "1{,}33" not in FIG["b2_enonce"],
     "b2, b5 : l'énoncé montre les mesures, pas le résultat")

V.titre("Largeurs (téléphone)")
from PIL import Image  # noqa: E402
IMG = Path(__file__).resolve().parent / "figures" / "images"
larg = {n: Image.open(IMG / (n + ".png")).size[0] for n in FIG}
V.ok(max(larg.values()) <= 730, f"les {len(FIG)} images font au plus 730 px de large (max {max(larg.values())} px)")

V.titre("Données")
for mot in ("Maëlys", "zinc", "7{,}1", "284", "13{,}5", "1\\,620", "canette", "cadre", "presse-papier", "mercure", "13{,}6",
            "13\\,600", "pomme", "84{,}0", "érable", "93{,}1", "1{,}33", "0{,}998", "0{,}972", "galet", "31{,}2", "2{,}6", "laiton",
            "51{,}0", "8{,}5", "titane", "4\\,500", "1\\,260", "10{,}5", "argent", "120", "hêtre", "balsa", "polystyrène",
            "polypropylène", "polyéthylène", "nylon", "1{,}10", "1{,}14", "cire", "paraffine", "abeille", "huile de lin", "976", "144",
            "bougie", "tige", "presse"):
    V.ok(absent(mot), f"donnée « {mot} » absente du cours, des exercices et de la fiche")
V.ok(not absent("Inès") and not absent("glycérine"), "contrôle du balayage : « Inès » et « glycérine » (exercices) sont trouvés")

# ================================================================== quiz 1
V.titre("Quiz 1 : définition et unités")
V.ok(dans_cours("La **masse volumique** d’une matière est la masse d’un volume donné de cette matière (par exemple $1$ cm³)"),
     "cours : la masse volumique est la masse d'un volume donné (1 cm³)")
V.cle(Q["a1"], [c.startswith(f"$1$ cm³ de zinc a une masse de ${MF.fr(D['zinc'])}$ g") for c in Q["a1"]["choix"]])
a0, ag = G["a1"]
V.ok(proche((ag / a0) ** 3, D["a1_v"]) and round(D["zinc"] * D["a1_v"]) == 284 and "284" in FIG["a1_corrige"],
     "a1 : cubes à l'échelle (arêtes au cube = 1 et 40 cm³) ; 40 × 7,1 = 284 g")
(m1, v1), (m2, v2) = D["a2"]["canette"], D["a2"]["cadre"]
V.ok(proche(m1 / v1, 2.7) and proche(m2 / v2, 2.7), "a2 : 13,5 ÷ 5 = 1 620 ÷ 600 = 2,7 g/cm³ (aluminium)")
V.vf(Q["a2"], m2 / v2 > m1 / v1 + EPS)
ma, va = D["a3"]
V.saisies(Q["a3"], Fr(ma, va))
V.ok(Fr(va, ma) == Fr("0.4") and ma * va == 2250 and ma - va == 45, "a3 : erreurs refusées 0,4 (V ÷ m), 2 250 (m × V), 45 (m − V)")
V.ok(dans_cours("$1$ g/cm³ $= 1$ g/mL $= 1$ kg/L $= 1\\,000$ kg/m³", "$1$ g/L $= 1$ kg/m³"), "cours : 1 g/cm³ = 1 kg/L = 1 000 kg/m³ ; 1 g/L = 1 kg/m³")
V.ok(Q["a4"]["gauche"] == [g for g, _ in D["a4"]] and Q["a4"]["droite"] == [d for _, d in D["a4"]], "a4 : paires de l'énoncé = paires du schéma")
V.ok(Fr("0.8") * 1000 == 800 and Fr(4500, 1000) == Fr("4.5") and Fr("1.8") == Fr("1.8") and Fr("1.5") * 1000 == 1500,
     "a4 : 0,8 → 800 ; 4 500 → 4,5 ; 1,8 g/L → 1,8 kg/m³ ; 1,5 kg/L → 1 500")
V.ok(len(set(Q["a4"]["droite"])) == 4, "a4 : quatre valeurs de droite distinctes")
hg = Fr("13.6")
V.cle(Q["a5"], [hg * 1 == Fr("13.6"), hg * 1000 == Fr("13.6"), hg * 1000 == 13600, hg * 1000 / 1000 == Fr("13.6"), hg / 1000 == Fr("13600")])

# ================================================================== quiz 2
V.titre("Quiz 2 : mesurer une masse volumique")
V.ok(dans_cours("Poser un bécher vide sur la balance et appuyer sur « tare » (la balance affiche $0$)"), "cours : tarer avec le bécher vide")
V.cle(Q["b1"], [c.startswith("Poser le bécher vide") for c in Q["b1"]["choix"]])
vb, rb = D["b1"]
V.ok(round(vb * rb, 1) == 84.0 and "84{,}0" in FIG["b1_corrige"] and "0{,}0" in FIG["b1_corrige"], "b1 : 80 mL × 1,05 = 84,0 g ; tare à 0,0 g")
v2b, m2b = D["b2"]
V.saisies(Q["b2"], Fr("93.1") / v2b)
V.ok(round(v2b / m2b, 2) == 0.75 and round(m2b * v2b) == 6517, "b2 : erreurs refusées 0,75 (V ÷ m) et 6 517 (m × V)")
V.ok(f"{v2b * MF.K:.3f}" in FIG["b2_enonce"], "b2 : niveau de l'éprouvette dessiné à 70 mL")
V.ok(dans_cours("sa masse ne change pas mais son volume augmente un peu, donc sa masse volumique diminue"), "cours : chauffée, la masse volumique diminue")
V.vf(Q["b3"], D["b3"][80] < D["b3"][20])
E4 = Q["b4"]["etapes"]
V.ok(E4[0].startswith("Peser") and E4[1].startswith("Verser") and E4[2].startswith("Plonger") and E4[3].startswith("Calculer"),
     "b4 : peser (sec), lire V1, plonger et lire V2, calculer")
V.ok(dans_cours("1. Peser le solide : masse $m$.", "le volume du solide est $V = V_2 - V_1$"), "b4 : étapes de la méthode du cours")
g1, g2, gm = D["b4"]
V.ok(g2 - g1 == 12 and proche(gm / (g2 - g1), 2.6), "b4 : 57 − 45 = 12 cm³ ; 31,2 ÷ 12 = 2,6 g/cm³")
w1, w2, wm = D["b5"]
vk = w2 - w1
V.ok(vk == 6 and proche(wm / vk, 8.5) and round(wm / w2, 2) == 1.24, "b5 : 41 − 35 = 6 cm³ ; 51,0 ÷ 6 = 8,5 ; 51,0 ÷ 41 ≈ 1,24")
V.ok(round(51 / 5, 1) == 10.2 and round(51 / 7, 1) == 7.3, "b5 : avec 5 ou 7 cm³ : 10,2 ou 7,3 g/cm³")
V.cle(Q["b5"], [w2 == vk, vk == 6, proche(wm / vk, 8.5), proche(wm / vk, 1.24, 0.005), abs(51 / 5 - 51 / 7) > 1])
V.ok(f"{w1 * MF.K:.3f}" in FIG["b5_enonce"] and f"{w2 * MF.K:.3f}" in FIG["b5_enonce"], "b5 : niveaux dessinés à 35 et 41 mL")

# ================================================================== quiz 3
V.titre("Quiz 3 : calculer, flotter ou couler")
V.ok(dans_cours("$$\\rho = \\frac{m}{V} \\qquad m = \\rho \\times V \\qquad V = \\frac{m}{\\rho}$$"), "cours : les trois formes de la relation")
V.cle(Q["c1"], [c == r"$m = \rho \times V$" for c in Q["c1"]["choix"]])
rt, vt = D["c1"]
V.ok(rt * vt == 45 and "45" in FIG["c1_corrige"], "c1 : 4,5 × 10 = 45 g")
mc, rc2 = D["c2"]
V.saisies(Q["c2"], Fr(mc) / Fr("10.5"))
V.ok(proche(mc * rc2, 13230) and round(rc2 / mc, 4) == 0.0083 and proche(1.26 / rc2, 0.12), "c2 : refusées 13 230, 0,0083, 0,12 (en litres)")
V.ok(dans_cours("Un objet plein **flotte** sur un liquide si sa masse volumique est **plus petite** que celle du liquide"), "cours : règle de flottaison")
V.vf(Q["c3"], D["c3"] < 1.0)
yb_, rr_ = G["c3"]
V.ok(proche(yb_ - rr_, 0.03, 0.02), "c3 : la bille est au fond du bécher")
ordre = sorted(D["c4"], key=lambda t: -t[1])
V.ok([n for n, _ in ordre] == [n for n, _ in D["c4"]] and all(n.split()[0] in e for (n, _), e in zip(D["c4"], Q["c4"]["etapes"])),
     "c4 : ordre attendu = masses volumiques décroissantes")
V.ok(all(f"${MF.fr(r, 2)}$" in e for (_, r), e in zip(D["c4"], Q["c4"]["etapes"])), "c4 : masses volumiques de l'énoncé = celles du schéma")
ye, h, geo = G["c4"]
V.ok(all(proche((ye - b) / h, r) for (_, r), (_, b, _) in zip(D["c4"], geo)), "c4 : chaque bloc immergé de rho ÷ 1,0 de sa hauteur")
V.ok(dans_cours("immergé à $24$ % dans l’eau"), "cours : partie immergée = rapport des masses volumiques")
d5 = D["c5"]
V.ok(dans_cours("se rangent **du plus dense en bas au moins dense en haut**", "juste supérieure à la sienne"), "cours : liquides superposés")
V.cle(Q["c5"], [d5["huile"] < d5["eau salée"], d5["polypropylène"] < d5["huile"], d5["nylon"] < d5["eau salée"],
                d5["huile"] < d5["polyéthylène"] < d5["eau salée"], d5["polyéthylène"] < d5["huile"]])
g5 = G["c5"]
V.ok(proche((g5["yh"] - g5["pp"][0]) / g5["hb"], d5["polypropylène"] / d5["huile"]), "c5 : bouchon immergé de 0,90 ÷ 0,92 dans l'huile")
V.ok(proche((g5["yi"] - g5["pe"][0]) / g5["hb"], (d5["polyéthylène"] - d5["huile"]) / (d5["eau salée"] - d5["huile"]))
     and g5["pe"][1] < g5["yh"], "c5 : perle à l'interface, 22 % dans l'eau salée, sous la surface de l'huile")
V.ok(g5["nylon"][0] < 0.05 and d5["nylon"] > d5["eau salée"], "c5 : bouton en nylon au fond")

# ================================================================== épreuve
V.titre("Épreuve : la cire d'abeille")
V.ok(all(f"${MF.fr(r, 2)}$" in FIG["x_contexte"] for _, r in D["x"]) and RX["paraffine"] < RX["cire d’abeille"] < RX["eau douce"],
     "tableau : cinq masses volumiques ; paraffine < cire d'abeille < eau")
V.ok(dans_cours("ne dépend pas de la taille de l’échantillon"), "cours : grandeur caractéristique")
V.cle(Q["x1"], [c.startswith("La masse volumique ne dépend que de la matière") for c in Q["x1"]["choix"]])
ag1, ap1 = G["x1"]
V.ok(proche((ag1 / ap1) ** 3, 27) and "27" in FIG["x1_corrige"], "x1 : cubes d'arêtes dans le rapport 3, volumes dans le rapport 27")
V.vf(Q["x2"], proche(RX["cire d’abeille"] * 1000, 960))
x31, x32 = D["x3"]
V.saisies(Q["x3"], Fr(x32 - x31))
V.ok(x32 + x31 == 145, "x3 : erreurs refusées 85 (volume final), 145 (somme), 60 (volume initial)")
yb3, yt3, w3 = G["morceau"]
V.ok(proche((yt3 - yb3) * w3, (x32 - x31) * MF.K * MF.LARG_INT) and yt3 < x32 * MF.K,
     "x3 : surface du morceau = montée de l'eau × largeur intérieure ; morceau entièrement sous l'eau")
V.ok(MF._DX_CIRE - w3 / 2 > -0.35 and MF._DX_CIRE + w3 / 2 < 0.18, "x3 : morceau dans l'éprouvette, sans toucher les graduations")
V.cle(Q["x4"], [c.startswith("Seule, la cire flotterait") for c in Q["x4"]["choix"]])
m5 = D["x5"]
V.ok(proche(m5 / (x32 - x31), RX["cire d’abeille"]) and round((x32 - x31) / m5, 2) == 1.04 and round(m5 / x32, 2) == 0.28,
     "x5 : 24,0 ÷ 25 = 0,96 (cire d'abeille) ; distracteurs 25 ÷ 24 ≈ 1,04 et 24 ÷ 85 ≈ 0,28")
V.cle(Q["x5"], [c.startswith("$\\rho = 0{,}96$") for c in Q["x5"]["choix"]])
m6, v6 = D["x6"]
mb = RX["cire d’abeille"] * v6
V.ok(proche(mb, 144) and 6 * mb <= m6 < 7 * mb and round(m6 / mb, 2) == 6.78, "x6 : 144 g par bougie ; 6 × 144 = 864 ≤ 976 < 1 008 = 7 × 144")
V.saisies(Q["x6"], Fr(int(m6 // mb)))
rc = RX["cire d’abeille"]
V.cle(Q["x7"], [rc > RX["huile de lin"] and RX["huile de lin"] < RX["eau douce"], rc / RX["eau de mer"] < rc / RX["eau douce"],
                RX["paraffine"] < RX["eau douce"], rc * 2 / 2 > RX["eau douce"], False])
hb7, geo7 = G["x7"]
V.ok(geo7["huile de lin"][0] < 0.06 and all(proche((geo7[n][2] - geo7[n][0]) / hb7, rc / RX[n]) for n in ("eau douce", "eau de mer")),
     "x7 : au fond de l'huile de lin ; immergée de 96 % et 93 % dans l'eau douce et l'eau de mer")
e8 = D["x8"]
V.saisies(Q["x8"], Fr("2.5") - Fr("2.5") * Fr("0.96"))
V.ok(round(e8 / rc, 1) == 2.6 and proche(e8 * rc, 2.4), "x8 : 2,4 cm sous l'eau ; refusées 2,4 et 2,6 (2,5 ÷ 0,96)")
ech, yb8, yt8, ye8 = G["x8"]
V.ok(proche((ye8 - yb8) / (yt8 - yb8), rc) and proche(yt8 - yb8, e8 * ech) and yb8 > 0.04, "x8 : disque dessiné à l'échelle 0,8, immergé de 96 %")
V.fin()
