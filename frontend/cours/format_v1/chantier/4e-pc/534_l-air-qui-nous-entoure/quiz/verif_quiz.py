# -*- coding: utf-8 -*-
r"""Vérifications du quiz « L'air qui nous entoure » (physique-chimie 4e, notion 534).

Chaque clé est recalculée : composition (78 / 21 / 1 %, 4 molécules de diazote pour 1 de dioxygène), volumes et
masses d'air (× 0,21 ; m³ → L ; × 1,2 g/L), conversions bar ↔ hPa, lecture du manomètre, pressions lues dans le
tableau des altitudes, ordre des lieux par altitude, masses de gaz dissous. Molécules des schémas comptées (mêmes
molécules avant / après, nombres proportionnels aux pressions et aux solubilités, sans chevauchement, à l'intérieur des
récipients). Structure, parties, niveaux, vrai-faux, figures d'énoncé sans vert, largeurs, données absentes du cours,
des exercices et de la fiche.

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
C = MF.COMPTES
EXO = V.QUIZ["quiz"][3]
DOSSIER = Path(__file__).resolve().parents[1]
COURS = (DOSSIER / "cours_536.txt").read_text(encoding="utf-8").replace(" ", " ")
SOURCES = "".join((DOSSIER / n).read_text(encoding="utf-8") for n in ("cours_536.txt", "exercices.txt", "fiche_474.txt")).replace(" ", " ")
R = MF.R


def absent(tok):
    motif = re.escape(tok)
    if tok[0].isdigit():
        motif = r"(?<![0-9}])" + motif
    if tok[-1].isdigit():
        motif += r"(?![0-9]|\{,\}[0-9])"
    return re.search(motif, SOURCES) is None


def dans_cours(*morceaux):
    return all(m in COURS for m in morceaux)


def ecart_min(pts):
    return min(math.hypot(p[0] - q[0], p[1] - q[1]) for i, p in enumerate(pts) for q in pts[i + 1:])


ALT = {lieu: p for _, lieu, p in D["altitudes"] if lieu}

V.titre("Structure")
V.structure()
PP = V.QUIZ["parties"]
V.ok([b["parties"] for b in V.QUIZ["quiz"][:3]] == [PP[0:2], PP[2:3], PP[3:5]], "quiz 1 : parties I-II ; quiz 2 : III ; quiz 3 : IV-V")
V.ok(all({q["partie"] for q in b["questions"]} == set(b["parties"]) for b in V.QUIZ["quiz"][:3]), "chaque quiz couvre exactement ses parties")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(EXO["parties"] == PP and [q["partie"] for q in EXO["questions"]] == [PP[0], PP[1], PP[1], PP[2], PP[3], PP[3], PP[4], PP[4]],
     "épreuve : les cinq parties dans l'ordre")
V.ok(EXO["duree"] == 25 and EXO.get("contexte_figure") == "x_contexte", "épreuve : 25 minutes, tableau des altitudes en figure de contexte")
ROM = ("I", "II", "III", "IV", "V")
V.ok(len(PP) == 5 and all(f"## {r}. {p}\n" in COURS for r, p in zip(ROM, PP)), "parties = titres des cinq sections de contenu du cours")
V.ok("## VI. Les erreurs à éviter" in COURS, "section VI = récapitulatif des pièges, repris dans les erreurs fréquentes")
V.ok(all("::: attention Erreur fréquente" in q["explication"] and re.search(r"^1\. \*\*.*\n2\. \*\*.*\n3\. \*\*", q["explication"], re.M)
         and "::: resultat\n" in q["explication"] for q in V.QUESTIONS), "chaque correction : 3 étapes numérotées, un résultat et une erreur fréquente")
V.ok(all("(figure)" in q["explication"] for q in V.QUESTIONS), "chaque correction renvoie à son schéma « (figure) »")
V.ok(all(q.get("figure_corrige") == q["id"] + "_corrige" and q["id"] + "_corrige" in FIG for q in V.QUESTIONS), "un schéma par correction")
ENONCES = {"a2", "b2", "c5"}
V.ok({q["id"] for q in V.QUESTIONS if q.get("figure")} == ENONCES, "figures d'énoncé : a2, b2, c5")
V.ok(all(Q[i]["figure"] == i + "_enonce" for i in ENONCES), "figures d'énoncé nommées <id>_enonce")
V.ok(all("(figure)" in Q[i]["enonce"] for i in ENONCES) and not any("figure" in q["enonce"] for q in V.QUESTIONS if q["id"] not in ENONCES),
     "les énoncés renvoient à leur figure, et seulement s'il y en a une")
V.ok("(figure)" in EXO["contexte"] and "otGreen" not in FIG["x_contexte"] and "tableau du contexte" in Q["x5"]["enonce"],
     "contexte : renvoie au tableau, tableau sans vert ; x5 s'y réfère")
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
V.ok("5{,}4" not in FIG["x2_corrige"] and "208" not in FIG["x4_corrige"], "x2 et x4 : leur schéma ne donne pas la réponse d'une question suivante")

V.titre("Largeurs (téléphone)")
from PIL import Image  # noqa: E402
IMG = Path(__file__).resolve().parent / "figures" / "images"
larg = {n: Image.open(IMG / (n + ".png")).size[0] for n in FIG}
V.ok(max(larg.values()) <= 730, f"les {len(FIG)} images font au plus 730 px de large (max {max(larg.values())} px)")

V.titre("Données")
for mot in ("Jade", "450", "94{,}5", "351", "57{,}6", "48\\,000", "6{,}5", "6\\,500", "1\\,100", "1\\,800", "1{,}8", "505",
            "5\\,500", "430", "1\\,035", "2\\,877", "Chamonix", "Morte", "Midi", "400", "11{,}3", "4\\,520", "4{,}52", "10{,}8",
            "8{,}7", "2{,}1", "4{,}5", "5{,}4", "955", "747", "658", "208", "8{,}8", "6{,}6", "750", "omble", "garage",
            "coffre", "gymnastique", "compresseur", "centrale", "étang", "gourde", "rugby"):
    V.ok(absent(mot), f"donnée « {mot} » absente du cours, des exercices et de la fiche")
V.ok(not absent("Nora") and not absent("Lucas"), "contrôle du balayage : « Nora » et « Lucas » (exercices) sont trouvés")

# ================================================================== quiz 1
V.titre("Quiz 1 : la composition et la masse de l'air")
PCT = {"diazote": 78, "dioxygène": 21, "autres": 1}
V.ok(dans_cours("| diazote | $78$ % |", "| dioxygène | $21$ % |", "environ **$4$ molécules de diazote pour $1$ de dioxygène**"),
     "cours : 78 % de diazote, 21 % de dioxygène, 4 pour 1")
V.cle(Q["a1"], [c.startswith("Le " + max(PCT, key=PCT.get)) for c in Q["a1"]["choix"]])
V.ok(FIG["a1_corrige"].count("rectangle") == 100 + 3, "a1 : quadrillage de 100 carrés (1 carré = 1 %) et 3 carrés de légende")
n2, o2 = C["a2_enonce"]
bon = lambda a, b: abs(a / b - 78 / 21) < 0.5  # noqa: E731
V.ok((n2, o2) == (4, 16) and f"${n2}$ molécules de diazote et ${o2}$" in Q["a2"]["explication"], "a2 : le dessin compte 4 diazote et 16 dioxygène")
V.vf(Q["a2"], bon(n2, o2))
V.ok(C["a2_corrige"] == (16, 4) and bon(*C["a2_corrige"]), "a2 : correction 16 diazote pour 4 dioxygène (4 pour 1)")
V.ok(ecart_min(MF._A2_PTS) >= 2 * R + 0.05, f"a2 : molécules sans chevauchement (écart minimal {ecart_min(MF._A2_PTS):.2f} cm)")
V.saisies(Q["a3"], Fr(450) * Fr(21, 100))
V.ok(450 * 78 / 100 == 351 and round(450 / 0.21, 1) == 2142.9, "a3 : erreurs refusées 351 (diazote) et 2 142,9 (division)")
V.ok(dans_cours("Remplir complètement d’eau une éprouvette graduée et la retourner dans une cuve à eau, sans laisser entrer d’air",
                "Amener le gaz sous l’ouverture de l’éprouvette avec un tube", "le zéro est en haut"),
     "a4 : les quatre étapes sont celles de la méthode du cours")
E4 = Q["a4"]["etapes"]
V.ok(E4[0].startswith("Remplir") and E4[1].startswith("La retourner") and E4[2].startswith("Amener") and E4[3].startswith("Lire"),
     "a4 : remplir, retourner, amener le gaz, lire")
v5 = Fr(5) * 4 * Fr("2.4")
m5 = v5 * 1000 * Fr("1.2")
V.ok(v5 == 48 and m5 == 57600, "a5 : 5 × 4 × 2,4 = 48 m³ = 48 000 L ; 48 000 × 1,2 = 57 600 g = 57,6 kg")
V.ok(dans_cours("$1$ m³ $= 1\\,000$ L", "$m = V \\times 1{,}2$"), "cours : 1 m³ = 1 000 L ; m = V × 1,2")
V.cle(Q["a5"], [False, v5 == 48, v5 * 1000 == 48000, False, m5 / 1000 == Fr("57.6")])

# ================================================================== quiz 2
V.titre("Quiz 2 : compressibilité et pression")
V.ok(dans_cours("La pression vient de ces **chocs**"), "cours : la pression vient des chocs")
V.cle(Q["b1"], [c.startswith("Des chocs") for c in Q["b1"]["choix"]])
V.ok(C["b1"] == 10 and ecart_min(MF._B1) >= 2 * R + 0.1, "b1 : 10 molécules éloignées dans la boîte")
v = D["manometre"]
a = math.radians(225 - 27 * v)
V.ok(v == 6.5 and f"{1.05 * math.cos(a):.3f},{1.05 * math.sin(a):.3f}" in FIG["b2_enonce"], "b2 : aiguille du cadran à 6,5 bar (0 à 10 bar sur 270°)")
V.ok("otGreen" not in FIG["b2_enonce"] and "6{,}5" not in FIG["b2_enonce"], "b2 : l'énoncé montre le cadran, sans la valeur écrite")
V.ok(dans_cours("$1$ bar $= 1\\,000$ hPa"), "cours : 1 bar = 1 000 hPa")
V.saisies(Q["b2"], Fr("6.5") * 1000)
V.ok(dans_cours("**si l’on diminue son volume, sa pression augmente**"), "cours : volume plus petit, pression plus grande")
V.vf(Q["b3"], False)
pts = C["b3_pts"]
V.ok(C["b3"][0] == C["b3"][1] == len(MF._B3) and MF.KX * MF.KY < 1, f"b3 : mêmes {C['b3'][0]} molécules ; volume aplati plus petit ({MF.KX * MF.KY:.2f})")
V.ok(all(((x - 3.6) / MF.KX) ** 2 + (y / MF.KY) ** 2 < 1 for x, y in pts) and ecart_min(pts) >= 2 * R + 0.03
     and all(math.hypot(x, y) + R < 1.0 for x, y in MF._B3), "b3 : molécules dans le ballon, avant et après, sans chevauchement")
G4, D4 = Q["b4"]["gauche"], Q["b4"]["droite"]
V.ok("pompe" in G4[0] and D4[0].startswith("Plus de molécules") and "enfonce" in G4[1] and "plus petit" in D4[1]
     and "valve" in G4[2] and D4[2].startswith("Moins de molécules") and "tire" in G4[3] and "plus grand" in D4[3],
     "b4 : pomper → plus de molécules ; enfoncer → volume plus petit ; valve → moins ; tirer → volume plus grand")
p0, p1 = D["b5"]
n0, n1 = C["b5"]
V.ok(round(n0 * p1 / p0) == n1 and MF._B5[:n0] == MF._B5[:6], f"b5 : {n0} → {n1} molécules, proportionnel à {p0} → {p1} hPa (les {n0} premières gardées)")
V.ok(all(math.hypot(x, y) + R < 1.0 for x, y in MF._B5) and ecart_min(MF._B5) >= 2 * R + 0.05, "b5 : molécules dans le ballon, sans chevauchement")
V.cle(Q["b5"], [n1 > n0, False, True, Fr(p1, 1000) == Fr("1.8"), False])

# ================================================================== quiz 3
V.titre("Quiz 3 : pression atmosphérique et gaz dissous")
V.ok(dans_cours("**La pression atmosphérique diminue avec l’altitude**"), "cours : la pression diminue avec l'altitude")
V.cle(Q["c1"], [c == "Elle diminue." for c in Q["c1"]["choix"]])
(a_n, a_o), (b_n, b_o) = C["c1"]
V.ok(abs(D["c1"][5500] / D["c1"][0] - 0.5) < 0.01 and (b_n + b_o) * 2 == a_n + a_o and a_n == 4 * a_o and b_n == 4 * b_o,
     "c1 : à 5 500 m, 505 hPa ≈ la moitié de 1 013 : moitié des molécules, toujours 4 diazote pour 1 dioxygène")
lieux = sorted(D["c2"], key=lambda t: t[1])
V.ok([n for n, _ in lieux] == ["mer Morte", "plage", "Chamonix", "pic du Midi"], "c2 : altitudes croissantes = pressions décroissantes")
V.ok(all(n.split()[-1] in e for (n, _), e in zip(lieux, Q["c2"]["etapes"])), "c2 : l'ordre attendu suit les altitudes")
V.ok(dans_cours("Pour un gaz, elle **diminue quand la température augmente**"), "cours : la solubilité d'un gaz diminue quand la température augmente")
V.saisies(Q["c3"], Fr(400) * Fr("11.3") / 1000)
V.ok(round(400 / 11.3, 1) == 35.4 and round(11.3 / 400, 4) == 0.0283, "c3 : erreurs refusées 35,4 et 0,0283 (divisions)")
V.vf(Q["c4"], True)
C5 = D["c5"]
V.ok(round(C5[12] - C5[22], 1) == 2.1 and f"${C5[12]:.1f}$".replace(".", "{,}") in Q["c5"]["enonce"], "c5 : 10,8 − 8,7 = 2,1 mg/L")
V.cle(Q["c5"], [C5[22] == 8.7, C5[22] > C5[12], round(C5[12] - C5[22], 1) == 2.1, False, Fr("8.7") * 1000 / 1000 == Fr("8.7")])

# ================================================================== épreuve
V.titre("Épreuve : de la mer au lac de montagne")
V.ok([p for _, _, p in D["altitudes"]] == [1013, 955, 846, 747, 658], "tableau : pressions de l'atmosphère type (0 à 3 500 m)")
V.ok(all(a[2] > b[2] for a, b in zip(D["altitudes"], D["altitudes"][1:])), "tableau : la pression diminue avec l'altitude")
nx, ox = C["x1"]
V.ok(nx + ox == 25 and nx == 4 * ox, "x1 : 25 molécules = 20 diazote + 5 dioxygène")
V.cle(Q["x1"], [c == f"${ox}$" for c in Q["x1"]["choix"]])
V.ok(ecart_min(MF._X1_N + MF._X1_O) >= 2 * R + 0.05, "x1 : molécules sans chevauchement")
V.vf(Q["x2"], dans_cours("Comme toute matière, l’air a une masse"))
V.saisies(Q["x3"], Fr("4.5") * Fr("1.2"))
V.ok(Fr("4.5") / Fr("1.2") == Fr("3.75"), "x3 : erreur refusée 3,75 (division)")
V.ok(C["x4"][0] == C["x4"][1] == 8 and ALT["lac"] < ALT["village"], "x4 : mêmes 8 molécules ; dehors, 747 hPa au lac < 955 hPa au village")
xa, xb = C["x4_pts"]
V.ok(all(math.hypot(x, y) + R < 0.75 for x, y in xa) and all(math.hypot(x - 3.4, y) + R < 0.75 * MF.KB for x, y in xb),
     "x4 : molécules à l'intérieur des deux ballons")
V.cle(Q["x4"], [c.startswith("Ce sont les mêmes molécules") for c in Q["x4"]["choix"]])
V.saisies(Q["x5"], ALT["village"] - ALT["lac"])
V.ok(ALT["bord de mer"] - ALT["lac"] == 266 and ALT["village"] - 846 == 109, "x5 : erreurs refusées 266 (depuis la mer) et 109 (mauvaise ligne)")
V.ok(C["x6"][0] == C["x6"][1] and ecart_min(C["x6_pts"]) >= 0.2 + 0.03, "x6 : mêmes molécules dans la bouteille écrasée, sans chevauchement")
V.ok(all(abs(x - 3.6) + 0.1 < 0.55 * MF.KX6 for x, _ in C["x6_pts"]), "x6 : molécules à l'intérieur de la bouteille écrasée")
V.cle(Q["x6"], [True, ALT["village"] > ALT["lac"], False, "$747$ hPa" in Q["x6"]["choix"][3], False])
V.ok(dans_cours("les poissons respirent le dioxygène dissous dans l’eau") or dans_cours("Les poissons respirent le dioxygène dissous"),
     "cours : les poissons respirent le dioxygène dissous")
V.cle(Q["x7"], [c.startswith("Plus l’eau est froide") for c in Q["x7"]["choix"]])
X7 = D["x7"]
V.ok(round(MF.N_X7[1] * X7[6] / X7[25]) == MF.N_X7[0] and C["x7"] == MF.N_X7, "x7 : 9 et 6 molécules dessinées, dans le rapport 12,45 / 8,26")
V.saisies(Q["x8"], Fr(750, 1000) * Fr("8.8"))
V.ok(750 * Fr("8.8") == 6600 and round(8.8 / 0.75, 1) == 11.7, "x8 : erreurs refusées 6 600 (sans conversion) et 11,7 (division)")
V.fin()
