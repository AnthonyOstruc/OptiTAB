# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Actions mécaniques, forces et poids » (physique-chimie 4e, notion 541).

Chaque poids et chaque longueur de flèche est recalculé en fractions exactes (P = m × g, conversions g → kg,
longueur = valeur ÷ échelle, compensation sur un objet immobile) ; les flèches dessinées sont relues (longueurs à
l'échelle, points d'application, schéma juste de l'épreuve). Structure, parties, niveaux, vrai-faux, figures d'énoncé
et de contexte sans vert ni réponse, réponses non dévoilées avant leur question, largeurs, données absentes du cours,
des exercices et de la fiche.

    python verif_quiz.py
"""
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
COURS = (DOSSIER / "cours_543.txt").read_text(encoding="utf-8").replace(" ", " ")
SOURCES = "".join((DOSSIER / n).read_text(encoding="utf-8") for n in ("cours_543.txt", "exercices.txt", "fiche_481.txt")).replace(" ", " ")
GT, GL, GM = Fr("9.8"), Fr("1.6"), Fr("3.7")


def absent(tok):
    motif = re.escape(tok)
    if tok[0].isdigit():
        motif = r"(?<![0-9}~])" + motif
    elif tok[0].isalpha():
        motif = r"(?<!\w)" + motif
    if tok[-1].isdigit():
        motif += r"(?![0-9]|\{,\}[0-9]|~[0-9])"
    elif tok[-1].isalpha():
        motif += r"(?!\w)"
    return re.search(motif, SOURCES, re.I) is None


def dans_cours(*morceaux):
    return all(m in COURS for m in morceaux)


def texte(*ids):
    return "".join(Q[i]["enonce"] + Q[i]["explication"] + "".join(Q[i].get("choix", [])) + FIG[i + "_corrige"]
                   + FIG.get(i + "_enonce", "") for i in ids)


def nombre(t, n):
    return re.search(r"(?<![0-9}~,.!])" + re.escape(n) + r"(?![0-9.]|\{,\}[0-9]|~[0-9])", t) is not None


V.titre("Structure")
V.structure()
PP = V.QUIZ["parties"]
V.ok(PP == ["Les actions mécaniques", "Le diagramme objet-interactions", "Modéliser une action par une force", "Le poids",
            "Masse et poids : deux grandeurs différentes", "Un objet immobile posé sur un support"]
     and all(f"## {r}. {p}" in COURS for r, p in zip(("I", "II", "III", "IV", "V", "VI"), PP)),
     "parties = les six sections de contenu du cours (I à VI), dans l'ordre")
V.ok("## VII. Les erreurs à éviter" in COURS, "la section VII récapitule les pièges, repris dans les erreurs fréquentes")
B = V.QUIZ["quiz"]
V.ok(B[0]["parties"] == PP[0:2] and B[1]["parties"] == PP[2:4] and B[2]["parties"] == PP[4:6], "découpage 6 parties : [0:2], [2:4], [4:6]")
NIV = {"Découverte": "D", "Entraînement": "E", "Approfondissement": "A"}
V.ok(["".join(NIV[q["niveau"]] for q in b["questions"]) for b in B[:3]] == ["DDEEA", "DEEEA", "DEEEA"], "niveaux : DDEEA, DEEEA, DEEEA")
V.ok("".join(NIV[q["niveau"]] for q in EXO["questions"]) == "DDEEEAAA" and EXO["duree"] == 25, "épreuve : 8 questions DDEEEAAA, 25 min")
rangs = [PP.index(q["partie"]) for q in EXO["questions"]]
V.ok(rangs == sorted(rangs) and set(rangs) == set(range(6)), f"épreuve : parties dans l'ordre du cours, toutes présentes ({rangs})")
V.ok({q["type"] for q in V.QUESTIONS} == {"qcm", "vf", "ordre", "associer", "saisie", "multi"}, "les six types de questions sont présents")
vf = {q["id"]: q["reponse"] for q in V.QUESTIONS if q["type"] == "vf"}
V.ok(sorted(vf.values()) == [False, False, True, True], f"vrai-faux : 2 vrais, 2 faux ({vf})")
for q in V.QUESTIONS:
    if q["type"] == "multi":
        V.ok(re.search(r"::: resultat\nVraies : ", q["explication"]) is not None, f"{q['id']} : résultat « Vraies : … »")
    V.ok(re.search(r"^1\. \*\*.+\n2\. \*\*.+\n3\. \*\*.+\n\n::: resultat\n.+\n:::\n\n::: attention Erreur fréquente\n.+\n:::$",
                   q["explication"]) is not None, f"{q['id']} : correction 1-2-3, résultat, erreur fréquente")
    V.ok("(figure)" in q["explication"].split("\n")[0], f"{q['id']} : la première étape renvoie au schéma")
grilles = [tuple(sorted(q["bonnes"])) for q in V.QUESTIONS if q["type"] == "multi"]
V.ok(len(set(grilles)) == len(grilles), f"grilles des multi toutes différentes ({grilles})")
V.ok(not any(re.search(r"(premi|deuxi|troisi|quatri|cinqui)[eè]m?e? (réponse|choix|proposition)", q["explication"]) for q in V.QUESTIONS),
     "aucune correction ne désigne un choix par sa place")
V.ok(not any("brevet" in (q["enonce"] + q["explication"]).lower() for q in V.QUESTIONS), "jamais le mot « brevet »")

V.titre("Rien n'est dévoilé avant d'être demandé")
for nom in ("a4_enonce", "a5_enonce", "b5_enonce", "c5_enonce", "x8_enonce", "x_contexte"):
    V.ok("otGreenDark" not in FIG[nom], f"{nom} : figure d'énoncé sans vert")
V.ok("ficelle" in FIG["a4_enonce"] and "Terre" not in FIG["a4_enonce"] and "objets" not in FIG["a4_enonce"], "a4 : la scène ne compte pas les objets")
V.ok(not any(m in FIG["b5_enonce"] for m in ("34", "3{,}43", "3{,}4")), "b5 : ni la valeur du poids ni la longueur écrites")
V.ok("14{,}7" not in FIG["c5_enonce"] and "flR" not in FIG["c5_enonce"] and "Stealth[length=3mm]" not in FIG["c5_enonce"],
     "c5 : nichoir sans forces ni valeur")
V.ok("juste" not in FIG["x8_enonce"] and "rounded corners=4pt" not in FIG["x8_enonce"], "x8 : aucun schéma désigné comme juste")
V.ok(not any(m in FIG["x_contexte"] for m in ("4~410", " N}", "Stealth[length=3mm]")) and not nombre(FIG["x_contexte"], "450"),
     "contexte : ni force ni valeur dessinée")
V.ok("3$ objets" not in texte("a1", "a2", "a3") and "Trois objets" not in texte("a1", "a2", "a3"), "quiz 1 : « 3 objets » (a4) absent avant sa question")
V.ok(not nombre(texte("b1", "b2", "b3"), "5{,}88") and not nombre(texte("b1", "b2", "b3", "b4"), "34{,}3"),
     "quiz 2 : 5,88 N (b4) et 34,3 N (b5) absents avant leur question")
V.ok(not nombre(texte("c1"), "518") and not nombre(texte("c1", "c2", "c3", "c4"), "14{,}7"), "quiz 3 : 518 N (c2) et 14,7 N (c5) absents avant leur question")
avant = lambda k: "".join(texte(f"x{i}") for i in range(1, k)) + EXO["contexte"] + FIG["x_contexte"]  # noqa: E731
V.ok(not nombre(avant(4), "4~410") and not nombre(avant(5), "4{,}41") and not nombre(avant(6), "720")
     and not nombre(avant(7), "5~292") and not nombre(avant(7), "540"), "épreuve : 4 410 N, 4,41 cm, 720 N, 540 kg et 5 292 N absents avant leur question")
V.ok("schéma 3" not in avant(8) and "schéma" not in avant(8), "épreuve : le bon schéma (x8) n'est pas annoncé avant")

V.titre("Largeurs (téléphone)")
from PIL import Image  # noqa: E402
IMG = Path(__file__).resolve().parent / "figures" / "images"
larg = {n: Image.open(IMG / (n + ".png")).size[0] for n in FIG}
V.ok(max(larg.values()) <= 730, f"les {len(FIG)} images font au plus 730 px de large (max {max(larg.values())} px : {max(larg, key=larg.get)})")

V.titre("Données")
for mot in ("pâte à modeler", "peigne", "filet d’eau", "chariot", "luge", "bille", "goutte", "cerf-volant", "parachutiste", "remorque",
            "nautique", "réveil", "melon", "peinture", "carottes", "foreuse", "citrouille", "antenne", "réservoir", "assiettes", "buffet",
            "nichoir", "grue", "bac", "briques", "Nora", "Malik", "270", "600", "5{,}88", "3{,}5", "34{,}3", "140", "518", "29{,}4",
            "33{,}3", "1{,}5", "14{,}7", "450", "4~410", "4{,}41", "1~000", "720", "5~292"):
    V.ok(absent(mot), f"donnée « {mot} » absente du cours, des exercices et de la fiche")
V.ok(not absent("lampe") and not absent("3{,}9") and not absent("astronaute"), "contrôle du balayage : « lampe », « 3,9 », « astronaute » sont trouvés")

# ================================================================== quiz 1
V.titre("Quiz 1 : actions mécaniques et diagramme objet-interactions")
V.ok(dans_cours("le mettre en mouvement, modifier son mouvement (l’accélérer, le freiner, le dévier), le déformer ou le maintenir immobile"),
     "cours : les effets d'une action mécanique")
V.cle(Q["a1"], [c.startswith("Elle déforme") for c in Q["a1"]["choix"]])
V.ok(dans_cours("Elle peut aussi s’exercer **à distance**, sans contact"), "cours : actions à distance")
V.vf(Q["a2"], False)
A3 = dict(zip(Q["a3"]["gauche"], Q["a3"]["droite"]))
V.ok(A3["La main pousse un chariot par sa poignée"] == "De contact, localisée" and A3["La neige soutient une luge arrêtée"] == "De contact, répartie"
     and A3["Un aimant attire une bille d’acier posée à quelques centimètres"] == "À distance, magnétique"
     and A3["La Terre fait tomber une goutte de pluie"] == "À distance, attraction de la Terre", "a3 : chaque action et sa nature")
V.ok(dans_cours("Placer autour de lui, dans d’autres bulles, tous les objets qui agissent sur lui"), "cours : méthode du diagramme objet-interactions")
CV = {"ficelle": "contact", "air": "contact", "Terre": "distance"}       # l'enfant agit sur la ficelle, pas sur le cerf-volant
V.saisies(Q["a4"], len(CV))
V.ok(all(f"{{{n}}}" in FIG["a4_corrige"] for n in CV) and "{enfant}" not in FIG["a4_corrige"], "a4 : diagramme ficelle, air, Terre (sans l'enfant)")
PA = {"parachute": "contact", "air": "contact", "Terre": "distance"}
V.ok(all(f"{{{n}}}" in FIG["a5_enonce"] for n in PA) and FIG["a5_enonce"].count("dashed") == 1 + 1,
     "a5 : diagramme donné = parachute et air en traits pleins, Terre en pointillés (+ légende)")
V.cle(Q["a5"], [PA["parachute"] == "distance", len(PA) == 3, PA["air"] == "distance", PA["Terre"] == "distance", True])

# ================================================================== quiz 2
V.titre("Quiz 2 : modéliser une force et calculer un poids")
V.ok(dans_cours("Pour une action de contact localisée, au point de contact"), "cours : point d'application d'une action de contact localisée")
V.cle(Q["b1"], [c.startswith("Au point A") for c in Q["b1"]["choix"]])
V.ok(dans_cours("longueur (cm) $=$ valeur (N) $\\div$ nombre de newtons représentés par $1$ cm"), "cours : longueur d'une flèche")
V.saisies(Q["b2"], Fr(270, 60))
V.ok(abs(D["b2"][2] - 4.5) < 1e-9 and Fr(60, 270) < Fr(23, 100) and 270 * 60 == 16200, "b2 : flèche de 4,5 cm dessinée ; refusées 0,22 et 16 200")
V.ok(dans_cours("Le **poids** $P$ d’un objet est la force exercée à distance par la Terre sur cet objet"), "cours : définition du poids")
V.vf(Q["b3"], True)
V.saisies(Q["b4"], Fr(600, 1000) * GT)
V.ok(600 * GT == 5880, "b4 : refusée 5 880 (grammes non convertis)")
P5 = Fr("3.5") * GT
V.ok(P5 == Fr("34.3") and abs(D["b5"][2] - float(P5 / 10)) < 1e-9, "b5 : P = 34,3 N et flèche dessinée de 3,43 cm (1 cm pour 10 N)")
V.cle(Q["b5"], [True, False, round(P5) == 34, round(float(P5 / 10), 1) == 3.4, False])

# ================================================================== quiz 3
V.titre("Quiz 3 : masse, poids et objet immobile")
V.ok(dans_cours("| instrument | balance | dynamomètre |"), "cours : balance pour la masse, dynamomètre pour le poids")
V.cle(Q["c1"], [c.startswith("La masse") for c in Q["c1"]["choix"]])
V.ok(dans_cours("| Mars | $3{,}7$ |", "| Lune | $1{,}6$ |", "Sur la Terre, $g = 9{,}8$ N/kg"), "cours : g sur la Terre, la Lune et Mars")
V.saisies(Q["c2"], 140 * GM)
V.ok(140 * GT == 1372 and round(140 / 3.7, 1) == 37.8, "c2 : refusées 1 372 (g de la Terre) et 37,8 (division)")
C3 = [(n, m, Fr(str(g))) for n, m, g, _ in D["c3"]]
poids3 = [m * g for _, m, g in C3]
V.ok(poids3 == sorted(poids3) and len(set(poids3)) == 4, f"c3 : poids croissants {[float(p) for p in poids3]}")
V.ok(all(f"${m}$ kg" in e for (_, m, _), e in zip(C3, Q["c3"]["etapes"])), "c3 : les étapes sont dans l'ordre des poids croissants")
V.ok(sorted(m for _, m, _ in C3) != [m for _, m, _ in C3], "c3 : l'ordre des masses diffère de l'ordre des poids (piège)")
V.ok(dans_cours("Ces deux forces ont la même direction, des sens op"), "cours : deux forces qui se compensent")
V.vf(Q["c4"], False)
V.ok(D["c4"][0] == D["c4"][1], "c4 : flèches du poids et du buffet de même longueur")
P_n = Fr("1.5") * GT
V.ok(P_n == Fr("14.7") and abs(D["c5"][2] - float(P_n / 7)) < 1e-9, "c5 : P = 14,7 N et flèches de 2,1 cm (1 cm pour 7 N)")
V.cle(Q["c5"], [True, P_n == Fr("14.7"), False, True, False])

# ================================================================== épreuve
V.titre("Épreuve : le bac de briques du chantier")
m0 = 450
V.cle(Q["x1"], [c.startswith("Une action de contact localisée") for c in Q["x1"]["choix"]])
V.vf(Q["x2"], True)
A8 = dict(zip(Q["x3"]["gauche"], Q["x3"]["droite"]))
V.ok(A8["Point d’application"].startswith("L’anneau A") and A8["Direction"].startswith("La verticale") and A8["Sens"] == "Vers le haut"
     and A8["Unité de la valeur"] == "Le newton (N)", "x3 : les quatre caractéristiques de la force du crochet")
P0 = m0 * GT
V.saisies(Q["x4"], P0)
V.saisies(Q["x5"], P0 / 1000, tol=Fr(1, 100))
V.ok(abs(D["x5"][2] - float(P0 / 1000)) < 1e-9, "x5 : flèche du poids dessinée de 4,41 cm (1 cm pour 1 000 N)")
V.cle(Q["x6"], [True, False, True, m0 * GL == P0, m0 * GL == 720])
m7 = m0 + 30 * 3
V.saisies(Q["x7"], m7 * GT)
V.ok(m7 == 540 and 90 * GT == 882, "x7 : 540 kg ; refusée 882 (briques ajoutées seules)")
S8 = D["x8"]
justes = [k for k, v in S8.items() if v["poids_depuis"] == "G" and v["poids_vertical"] and v["crochet"] == v["poids"]]
V.ok(justes == [3], f"x8 : seul le schéma 3 a le poids depuis G, vertical, et deux flèches de même longueur ({justes})")
V.ok(S8[1]["poids_depuis"] == "A" and S8[2]["crochet"] < S8[2]["poids"] and not S8[4]["poids_vertical"], "x8 : une seule erreur dans chacun des autres schémas")
V.cle(Q["x8"], [c == f"Le schéma {justes[0]}." for c in Q["x8"]["choix"]])
V.fin()
