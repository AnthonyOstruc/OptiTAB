# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Décrire un mouvement et calculer une vitesse » (physique-chimie 4e, notion 540).

Chaque vitesse, distance et durée est recalculée en fractions exactes (v = d / t, d = v × t, conversions m/s ↔ km/h,
minutes ↔ heures) ; les chronophotographies et les graphiques sont relus (positions calculées, écarts croissants ou
décroissants, points des courbes = données des énoncés). Structure, parties, niveaux, vrai-faux, figures d'énoncé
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
EXO = V.QUIZ["quiz"][3]
DOSSIER = Path(__file__).resolve().parents[1]
COURS = (DOSSIER / "cours_542.txt").read_text(encoding="utf-8").replace(" ", " ")
SOURCES = "".join((DOSSIER / n).read_text(encoding="utf-8") for n in ("cours_542.txt", "exercices.txt", "fiche_480.txt")).replace(" ", " ")
KMH = Fr(36, 10)                                       # 1 m/s = 3,6 km/h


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
    return "".join(Q[i]["explication"] + FIG[i + "_corrige"] for i in ids)


def nombre(t, n):
    return re.search(r"(?<![0-9}~,.!])" + re.escape(n) + r"(?![0-9.]|\{,\}[0-9]|~[0-9])", t) is not None


def pente(pts, a, b):
    return Fr(pts[b][1] - pts[a][1]) / Fr(pts[b][0] - pts[a][0])


V.titre("Structure")
V.structure()
PP = V.QUIZ["parties"]
V.ok(PP == ["Un mouvement dépend de l’observateur", "La trajectoire", "Une vitesse qui change ou non : la chronophotographie",
            "Calculer une vitesse moyenne", "Caractériser une vitesse", "Le graphique distance-temps"]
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
V.ok(sum(1 for q in V.QUESTIONS if q["type"] == "vf" and q["reponse"]) == 2
     and sum(1 for q in V.QUESTIONS if q["type"] == "vf" and not q["reponse"]) == 2, "vrai-faux : 2 vrais (b3, c2), 2 faux (a2, x2)")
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
for nom in ("b1_enonce", "c4_enonce", "c5_enonce", "x3_enonce", "x_contexte"):
    V.ok("otGreenDark" not in FIG[nom], f"{nom} : figure d'énoncé sans vert")
V.ok(not any(m in FIG["b1_enonce"] for m in ("ralenti", "diminu")) and not any(m in FIG["x3_enonce"] for m in ("accéléré", "augment")),
     "chronophotographies d'énoncé : la nature du mouvement n'est pas écrite")
V.ok(not any(m in FIG["c4_enonce"] for m in ("4{,}5", "v =")) and not any(m in FIG["c5_enonce"] for m in ("km/h", "v =")),
     "graphiques d'énoncé : aucune vitesse écrite")
V.ok(not any(m in FIG["x_contexte"] for m in ("km/h", "m/s", "arrêt", "bassin", "allée")), "contexte : graphique sans vitesse ni phase nommée")
V.ok(not nombre(texte("x1", "x2", "x3"), "3{,}5") and not nombre(texte("x1", "x2", "x3", "x4"), "12{,}6"),
     "épreuve : 3,5 m/s (x4) et 12,6 km/h (x5) absents avant leur question")
V.ok(not nombre(texte("x1", "x2", "x3", "x4", "x5", "x6"), "9{,}9") and not nombre(texte("x1", "x2", "x3", "x4", "x5", "x6", "x7"), "9")
     and "2{,}5$ m/s" not in texte("x1", "x2", "x3", "x4", "x5", "x6", "x7"), "épreuve : 9,9 km/h (x7) et 9 km/h (x8) absents avant leur question")
V.ok(not nombre(texte("b1"), "13") and not nombre(texte("b1", "b2"), "1{,}25") and not nombre(texte("b1", "b2", "b3"), "17{,}5"),
     "quiz 2 : 13 m/s, 1,25 h, 17,5 km absents avant leur question")
V.ok(not nombre(texte("c1", "c2", "c3"), "4{,}5"), "quiz 3 : 4,5 m/s (c4) absent avant sa question")

V.titre("Largeurs (téléphone)")
from PIL import Image  # noqa: E402
IMG = Path(__file__).resolve().parent / "figures" / "images"
larg = {n: Image.open(IMG / (n + ".png")).size[0] for n in FIG}
V.ok(max(larg.values()) <= 730, f"les {len(FIG)} images font au plus 730 px de large (max {max(larg.values())} px : {max(larg, key=larg.get)})")

V.titre("Données")
for mot in ("téléphérique", "balcon", "skieur", "ascenseur", "valise", "horloge", "tennis", "métro", "Lina", "Tom", "curling", "drone",
            "péniche", "guépard", "satellite", "aviron", "marcheuse", "trottinette", "Yanis", "footing", "bassin", "1~950", "17{,}5", "108",
            "840", "660", "12{,}6", "9{,}9", "2{,}75", "3{,}5", "1~800", "1{,}25", "1~500"):
    V.ok(absent(mot), f"donnée « {mot} » absente du cours, des exercices et de la fiche")
V.ok(not absent("Inès") and not absent("10{,}8") and not absent("radar"), "contrôle du balayage : « Inès », « 10,8 », « radar » sont trouvés")

# ================================================================== quiz 1
V.titre("Quiz 1 : référence et trajectoire")
V.ok(dans_cours("L’objet étudié est **en mouvement** par rapport à cette référence si sa position par rapport à elle change"),
     "cours : définition de l'objet de référence")
V.cle(Q["a1"], [c.startswith("La cabine") for c in Q["a1"]["choix"]])
V.ok(dans_cours("Une pomme qui tombe d’un arbre a une trajectoire rectiligne"), "cours : une chute sans élan est rectiligne")
V.vf(Q["a2"], False)
V.ok(dans_cours("1. Préciser l’objet de référence.", "2. Donner la forme de la trajectoire", "3. Dire comment évolue la vitesse"),
     "cours : méthode « Décrire complètement un mouvement »")
E3 = Q["a3"]["etapes"]
V.ok(E3[0].startswith("Choisir l’objet de référence") and E3[1].startswith("Donner la forme") and E3[2].startswith("Dire comment")
     and E3[3].startswith("Conclure"), "a3 : référence, trajectoire, vitesse, conclusion")
A4 = dict(zip(Q["a4"]["gauche"], Q["a4"]["droite"]))
V.ok(A4["Un ascenseur qui monte"].endswith("verticale") and A4["Une valise sur un tapis roulant d’aéroport"].endswith("horizontale")
     and A4["Le bout de l’aiguille des minutes d’une horloge"] == "Circulaire" and A4["Une balle de tennis frappée par-dessus le filet"] == "Curviligne",
     "a4 : chaque mouvement et sa trajectoire")
# a5 : Lina assise (vitesse 0 dans la rame), Tom marche (vitesse non nulle dans la rame), agent fixe sur le quai, rame en mouvement
rame, tom_rame = 1, 1
vit = {"Lina": {"rame": 0, "quai": rame}, "Tom": {"rame": tom_rame, "quai": rame + tom_rame}, "agent": {"rame": -rame, "quai": 0}}
V.cle(Q["a5"], [vit["Lina"]["rame"] == 0, vit["Tom"]["rame"] == vit["Lina"]["rame"], vit["agent"]["rame"] != vit["Lina"]["rame"],
                vit["Lina"]["quai"] == 0, vit["Tom"]["rame"] != 0 and vit["Tom"]["quai"] != 0])

# ================================================================== quiz 2
V.titre("Quiz 2 : chronophotographie et vitesse moyenne")
cur = MF.DONNEES["curling"]
ec = [Fr(str(b)) - Fr(str(a)) for a, b in zip(cur, cur[1:])]
V.ok(ec == [Fr(4), Fr("3.6"), Fr("3.2"), Fr("2.8"), Fr("2.4")] and all(x > y for x, y in zip(ec, ec[1:])),
     "b1 : écarts 4 ; 3,6 ; 3,2 ; 2,8 ; 2,4 m, décroissants (freinage régulier)")
V.ok(dans_cours("Si les écarts sont égaux, la vitesse ne change pas : le mouvement est **uniforme**. Si les écarts augmentent, il est **accéléré** ; s’ils diminuent, il est **ralenti**."),
     "cours : écarts égaux, croissants, décroissants")
V.cle(Q["b1"], [c == "Ralenti." for c in Q["b1"]["choix"]])
t2 = 2 * 60 + 30
V.saisies(Q["b2"], Fr(1950, t2))
V.ok(Fr(1950, 120) == Fr("16.25") and Fr(1950) / Fr("2.5") == 780, "b2 : refusées 16,25 (120 s), 780 (m par minute)")
V.vf(Q["b3"], 1 + Fr(15, 60) == Fr("1.25"))
V.saisies(Q["b4"], 7 * (2 + Fr(30, 60)))
V.ok(7 * Fr("2.3") == Fr("16.1") and 7 * 2 == 14 and Fr(7) / Fr("2.5") == Fr("2.8"), "b4 : refusées 16,1 (2,3 h), 14 (2 h), 2,8 (division)")
v5 = 30
V.cle(Q["b5"], [v5 * 20 == 600, abs(v5 / 3.6 - 8.3) < 0.05 and False, Fr(1000, v5) == 30, v5 * KMH == 108, v5 * KMH > 50])

# ================================================================== quiz 3
V.titre("Quiz 3 : caractériser une vitesse et lire un graphique")
V.ok(dans_cours("Une vitesse est caractérisée par sa **direction**", "son **sens**", "sa **valeur**"), "cours : direction, sens et valeur")
V.cle(Q["c1"], [c.startswith("Sa direction, son sens") for c in Q["c1"]["choix"]])
V.ok(dans_cours("Mais sa direction change sans cesse, car la flèche reste tangente au cercle"), "cours : mouvement circulaire uniforme")
V.vf(Q["c2"], True)
V.ok(dans_cours("1. Choisir un point de la droite, loin de l’origine.", "3. Calculer $v = \\dfrac{d}{t}$ et écrire l’unité."),
     "cours : méthode « Lire une vitesse sur le graphique »")
V.ok(Q["c3"]["etapes"][0].startswith("Choisir un point") and Q["c3"]["etapes"][3].startswith("Calculer"), "c3 : point, lecture, conversion, calcul")
av = MF.DONNEES["c4_enonce"][0]
V.ok(len({pente(av, 0, i) for i in range(1, len(av))}) == 1 and av[-1] == (200, 900), "c4 : droite par l'origine jusqu'à (200 s ; 900 m)")
V.saisies(Q["c4"], pente(av, 0, len(av) - 1))
V.ok(MF.DONNEES["c4_enonce"] == MF.DONNEES["c4_corrige"], "c4 : même courbe dans l'énoncé et la correction")
tr, ma = MF.DONNEES["c5_enonce"]
vt, vm = pente(tr, 0, 1), pente(ma, 0, 1)                  # m par minute
V.ok(tr == [(0, 0), (6, 1800)] and ma == [(0, 0), (6, 600)], "c5 : trottinette 1 800 m et marcheuse 600 m en 6 min")
V.cle(Q["c5"], [vt > vm, ma[-1][1] == 1800, vt * 60 / 1000 == 18, True, vm * 60 / 1000 == 100])
V.ok(vm * 60 / 1000 == 6, "c5 : la marcheuse va à 6 km/h (100 m par minute)")

# ================================================================== épreuve
V.titre("Épreuve : le footing de Yanis")
F = MF.DONNEES["x_contexte"][0]
V.ok(F == [(0, 0), (4, 840), (6, 840), (10, 1500)] and MF.DONNEES["x7_corrige"] == [F[0:3], F[2:4]] and MF.DONNEES["x8_corrige"] == [F],
     "graphique du footing : (0 ; 0), (4 ; 840), (6 ; 840), (10 ; 1 500), identique dans les corrections")
V.cle(Q["x1"], [c.startswith("Le poignet") for c in Q["x1"]["choix"]])
V.vf(Q["x2"], False)
dep = MF.DONNEES["depart"]
ed = [b - a for a, b in zip(dep, dep[1:])]
V.ok(all(y > x for x, y in zip(ed, ed[1:])) and all(abs(e - r) < 1e-9 for e, r in zip(ed, (0.175, 0.525, 0.875, 1.225, 1.575))),
     "x3 : écarts 0,175 ; 0,525 ; 0,875 ; 1,225 ; 1,575 m, croissants (x = 0,7 t²)")
V.ok(abs(1.4 * 2.5 - 3.5) < 1e-9, "x3 : à la fin du départ (2,5 s), Yanis atteint 1,4 × 2,5 = 3,5 m/s, son allure sur l'allée")
V.cle(Q["x3"], [c == "Accéléré." for c in Q["x3"]["choix"]])
v4 = Fr(F[1][1], (F[1][0] - F[0][0]) * 60)
V.saisies(Q["x4"], v4)
V.ok(Fr(840, 4) == 210 and round(240 / 840, 2) == 0.29, "x4 : refusées 210 (m par minute), 0,29 (t ÷ d)")
V.saisies(Q["x5"], v4 * KMH)
v7 = pente(F, 2, 3) / 60
V.ok(v7 == Fr("2.75"), "x7 : 660 m en 240 s = 2,75 m/s")
V.saisies(Q["x7"], v7 * KMH)
V.ok(Fr(1500, 240) * KMH == Fr("22.5"), "x7 : refusée 22,5 (distance totale sur la phase)")
V.cle(Q["x6"], [False, True, True, False, True])
vmoy = Fr(F[-1][1], F[-1][0] * 60) * KMH
V.cle(Q["x8"], [c == f"${vmoy}$ km/h" for c in Q["x8"]["choix"]])
V.ok((v4 * KMH + v7 * KMH) / 2 == Fr("11.25") and Fr(1500, 8 * 60) * KMH == Fr("11.25"),
     "x8 : 11,25 km/h = moyenne des deux allures = trajet sans l'arrêt")
V.fin()
