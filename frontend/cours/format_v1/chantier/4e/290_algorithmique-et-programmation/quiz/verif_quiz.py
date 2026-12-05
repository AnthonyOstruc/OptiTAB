# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Algorithmique et programmation » (4e, notion 290).

Chaque script Scratch des figures (figures/figures.py, SCRIPTS) est traduit en Python et EXÉCUTÉ (module du cours
scratch.py) : valeurs dites, variables, nombre de passages dans les boucles, boucle infinie, positions, orientations
et tracés du lutin, touches pressées. Toutes les réponses, tous les choix et toutes les réponses refusées sont
recalculés à partir de ces exécutions ; les versions modifiées évoquées par les questions (« t < 0 », « mettre t à 45 »,
message sans « et attendre », Fleur à 4 tours, créneau (c) pour tout c, touche espace…) sont exécutées aussi.
Structure, parties, niveaux, vrai-faux, figures d'énoncé sans vert, largeurs des images, données absentes du cours,
des exercices et de la fiche.

    python verif_quiz.py
"""
import math
import re
import sys
from fractions import Fraction as Fr
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, MF = V.Q, V.FIGM
S = MF.SCRIPTS
EXO = V.QUIZ["quiz"][3]
DOSSIER = Path(__file__).resolve().parents[1]
SOURCES = "".join((DOSSIER / n).read_text(encoding="utf-8") for n in ("cours_289.txt", "exercices.txt", "fiche_224.txt")).replace(" ", " ")
FIG = MF.FIGURES
ex = MF.executer


def absent(tok):
    motif = re.escape(tok)
    if tok[0].isdigit():
        motif = r"(?<![0-9}])" + motif
    if tok[-1].isdigit():
        motif += r"(?![0-9]|\{,\}[0-9])"
    return re.search(motif, SOURCES) is None


def num(t):
    return Fr(t.replace("$", "").replace("{,}", ".").replace("{", "").replace("}", "").replace("−", "-").replace(" ", ""))


def coords(t):
    a, b = t.strip("$").strip("()").split(r"\ ;\ ")
    return num(a.strip("(")), num(b.strip(")"))


def longueur(sg):
    (a, b), (c, d) = sg
    return math.hypot(c - a, d - b)


def lutin(cle, nom="lutin", **kw):
    return ex(S[cle], **kw).lutins[nom]


V.titre("Structure")
V.structure()
PP = V.QUIZ["parties"]
V.ok([b["parties"] for b in V.QUIZ["quiz"][:3]] == [PP[0:2], PP[2:4], PP[4:7]], "quiz 1 : parties I-II ; quiz 2 : III-IV ; quiz 3 : V-VII")
V.ok(all({q["partie"] for q in b["questions"]} == set(b["parties"]) for b in V.QUIZ["quiz"][:3]), "chaque quiz couvre exactement ses parties")
V.ok([[q["niveau"][0] for q in b["questions"]] for b in V.QUIZ["quiz"][:3]] == [list("DDEEA"), list("DEEEA"), list("DEEEA")],
     "niveaux : quiz 1 D D E E A ; quiz 2 et 3 D E E E A")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(EXO["parties"] == PP and [q["partie"] for q in EXO["questions"]] == [PP[0], PP[1], PP[2], PP[3], PP[4], PP[4], PP[5], PP[6]],
     "épreuve : les sept parties, dans l'ordre (deux questions pour le tracé)")
V.ok(EXO["duree"] == 25 and EXO.get("contexte_figure") == "x_rempart", "épreuve : 25 minutes, scripts de Sami en figure de contexte")
cours = (DOSSIER / "cours_289.txt").read_text(encoding="utf-8")
ROM = ("I", "II", "III", "IV", "V", "VI", "VII")
V.ok(len(PP) == 7 and all(f"## {r}. {p}\n" in cours for r, p in zip(ROM, PP)), "parties = titres des sept sections du cours")
V.ok(all("::: attention Erreur fréquente" in q["explication"] and re.search(r"^1\. \*\*.*\n2\. \*\*.*\n3\. \*\*", q["explication"], re.M)
         for q in V.QUESTIONS), "chaque correction : 3 étapes numérotées, un résultat et une erreur fréquente")
V.ok(all("(figure)" in q["explication"] for q in V.QUESTIONS), "chaque correction renvoie à son schéma « (figure) »")
V.ok(all(q.get("figure_corrige") == q["id"] + "_corrige" and q["id"] + "_corrige" in FIG for q in V.QUESTIONS), "un schéma par correction")
ENONCES = {"a1", "a2", "a3", "a5", "b1", "b2", "b3", "b4", "b5", "c1", "c2", "c3", "c4", "c5"}
V.ok({q["id"] for q in V.QUESTIONS if q.get("figure")} == ENONCES, "figures d'énoncé : le script de chaque question qui en a un")
V.ok(all(Q[i]["figure"] == i + "_enonce" for i in ENONCES), "figures d'énoncé nommées <id>_enonce")
V.ok(all("figure" in Q[i]["enonce"] for i in ENONCES) and all("figure" not in q["enonce"] for q in V.QUESTIONS if q["id"] not in ENONCES),
     "les énoncés renvoient à leur script, et seulement s'il existe")
V.ok(not any(re.search(r"\\ ;\\ -", str(q)) for q in V.QUESTIONS), "coordonnées : second nombre négatif entre accolades")
V.ok(sum(1 for q in V.QUESTIONS if q["type"] == "vf" and q["reponse"]) == 2
     and sum(1 for q in V.QUESTIONS if q["type"] == "vf" and not q["reponse"]) == 2, "vrai-faux : 2 vrais, 2 faux")
GRILLES = [tuple(sorted(q["bonnes"])) for q in V.QUESTIONS if q["type"] == "multi"]
V.ok(len(set(GRILLES)) == len(GRILLES), f"réponses multiples : grilles toutes différentes {GRILLES}")
for q in V.QUESTIONS:
    if q["type"] == "multi":
        V.ok(re.search(r"::: resultat\nVraies : ", q["explication"]) is not None, f"{q['id']} : résultat « Vraies : … »")
V.ok(not any("brevet" in str(q).lower() for q in V.QUESTIONS), "jamais le mot « brevet »")

V.titre("Largeurs (téléphone)")
from PIL import Image  # noqa: E402
IMG = Path(__file__).resolve().parent / "figures" / "images"


def limite(nom):
    if nom == "b3_enonce":     # condition « (âge < 6) ou (âge > 70) » dans un « si » : environ 970 px
        return 1000
    return 900 if nom in MF.TOLERE else 730


for n in FIG:
    w = Image.open(IMG / (n + ".png")).size[0]
    if w > limite(n) or n == "b3_enonce":
        V.ok(w <= limite(n), f"{n} : {w} px ≤ {limite(n)} px")
V.ok(all(Image.open(IMG / (n + ".png")).size[0] <= limite(n) for n in FIG),
     f"les {len(FIG)} images : schémas ≤ 730 px, scripts ≤ 900 px (b3 : condition « ou » dans un « si », ≤ 1 000 px)")

V.titre("Données")
for mot in ("Abeille", "miel", "récolte", "créneau", "rempart", "Sami", "escalier", "Vitesse correcte", "Trop vite", "km/h",
            "Entrée gratuite", "Entrée payante", "score", "162", "décagone", "Script rangé"):
    V.ok(absent(mot), f"donnée « {mot} » absente du cours, des exercices et de la fiche")
QUESTIONS_DEMANDER = ("Un nombre ?", "Nombre de départ ?", "Ton nombre ?", "Ta vitesse en km/h ?", "Ton âge ?", "Combien de créneaux ?")
SCRIPTS_COURS = (DOSSIER / "figures" / "figures.py").read_text(encoding="utf-8")
V.ok(all(absent(t) and f'"{t}"' not in SCRIPTS_COURS for t in QUESTIONS_DEMANDER) and "Choisis un nombre" in SCRIPTS_COURS,
     "les blocs « demander » du quiz posent d'autres questions que ceux du cours et des exercices")

V.titre("Quiz 1 : scripts, variables, programmes de calcul")
NOMS_FAM = {"evenement": "Événements", "controle": "Contrôle", "variable": "Variables", "stylo": "Stylo"}
V.ok([NOMS_FAM[b.fam] for _, b in MF.FAM] == [n for n, _ in MF.FAM] == Q["a1"]["droite"],
     "a1 : familles du module Scratch (couleurs officielles) = noms du corrigé = colonne de droite")
V.ok(all(k in g for k, g in zip(("drapeau", "répéter 8", "ajouter 1 à score", "stylo en position"), Q["a1"]["gauche"]))
     and MF.FAM[1][1].items[1].py() == "8", "a1 : blocs de la figure = colonne de gauche, dans le même ordre")
r = ex(S["a2"])
V.ok(r.dits == [11] and r.vars["a"] == 2, "a2 : le lutin dit 11, a vaut 2 à la fin (exécution)")
V.vf(Q["a2"], r.dits[0] == 6)
r = ex(S["a3"], entrees=[-5])
V.ok(r.dits == [-1], "a3 : avec −5 le lutin dit −1 (exécution)")
V.saisies(Q["a3"], -1)
n = -5
V.ok([num(x) for x in Q["a3"]["refusees"]] == [n + 7 * 4 - 9, (n + 7) * 4, (n + 7) * 4 + 9, 1],
     "a3 : refusées = priorités oubliées, dernier bloc oublié, + 9, erreur de signe")
P4 = S["a4"]["Lutin"][0]
E4 = Q["a4"]["etapes"]
V.ok([b.fam for b in P4] == ["evenement", "capteur", "variable", "variable", "variable", "apparence"]
     and "drapeau" in E4[0] and "demander Nombre de départ ?" in E4[1] and "mettre n à réponse" in E4[2]
     and r"n $\ast$ 6" in E4[3] and "ajouter −1 à r" in E4[4] and "dire r" in E4[5], "a4 : étapes = blocs du script rangé, dans l'ordre")
V.ok(all(ex(S["a4"], entrees=[v]).dits == [6 * v - 1] for v in (-3, 0, 2, 7)), "a4 : le script rangé dit 6 × n − 1")
S["a4_echange"] = {"Lutin": [[P4[0], P4[1], P4[2], P4[4], P4[3], P4[5]]]}
V.ok(ex(S["a4_echange"], entrees=[7]).dits == [42], "a4 : « ajouter −1 » avant « mettre r à n ∗ 6 » est perdu (dit 42 au lieu de 41)")
nn = sp.Symbol("n")
rs = ex(S["a5"], entrees=[nn]).vars["r"]
V.ok(sp.simplify(rs - 15) == 0 and sp.expand(3 * (nn + 5) - 3 * nn - rs) == 0, f"a5 : avec la lettre n, le script calcule {rs} = 3(n + 5) − 3n = 15")
d = {v: ex(S["a5"], entrees=[v]).dits[0] for v in (2, -4, -5, Fr(7, 3), 100)}
V.ok(all(x == 15 for x in d.values()), "a5 : 15 pour 2, −4, −5, 7/3 et 100")
V.cle(Q["a5"], [d[2] == 15, d[-4] == 3, True, all(x == 15 for x in d.values()), d[-5] == 0])

V.titre("Quiz 2 : conditions et boucles")
r = ex(S["b1"], entrees=[50])
DITS_B1 = [["Vitesse correcte"], ["Trop vite !"], ["Trop vite !", "Vitesse correcte"], []]
V.ok(all(all(t in c for t in dd) for dd, c in zip(DITS_B1, Q["b1"]["choix"])), "b1 : choix lus = sorties envisagées")
V.cle(Q["b1"], [r.dits == dd for dd in DITS_B1])
V.ok(ex(S["b1"], entrees=[51]).dits == ["Trop vite !"] and ex(S["b1"], entrees=[49]).dits == ["Vitesse correcte"], "b1 : 49 et 51 (tableau du corrigé)")
r = ex(S["b2"])
V.ok(r.dits == [162], "b2 : le lutin dit 162 (exécution)")
V.saisies(Q["b2"], 162)
V.ok([num(x) for x in Q["b2"]["refusees"]] == [2 + 4 * 3, 2 * 3 ** 3, 2 * 3 ** 5, 2 * 3 * 4], "b2 : refusées 2 + 4 × 3, 3 tours, 5 tours, 2 × 3 × 4")
age = {v: ex(S["b3"], entrees=[v]).dits for v in (5, 6, 70, 71)}
V.ok(age[5] == age[71] == ["Entrée gratuite"] and age[6] == age[70] == ["Entrée payante"], "b3 : 5 et 71 gratuites ; 6 et 70 payantes")
V.vf(Q["b3"], age[70] == ["Entrée gratuite"])
r = ex(S["b4"])
V.cle(Q["b4"], [num(c) == r.dits[0] for c in Q["b4"]["choix"]])
V.ok(r.dits == [67] and r.pas == 5 and [num(c) for c in Q["b4"]["choix"][1:]] == [60, 67 - 12, 67 + 12],
     "b4 : 67 après 5 tours ; pièges 60 (seuil), 55 (un tour de moins), 79 (un tour de plus)")
r = ex(S["b5"], max_pas=100_000)
JQ = MF.JusquA
S["b5_neg"] = {"Lutin": [[MF.Drapeau(), MF.Mettre("t", 50), JQ(MF.Cmp(MF.V("t"), "<", 0), [MF.Ajouter("t", -15)]), MF.Dire(MF.V("t"))]]}
S["b5_45"] = {"Lutin": [[MF.Drapeau(), MF.Mettre("t", 45), JQ(MF.Cmp(MF.V("t"), "=", 0), [MF.Ajouter("t", -15)]), MF.Dire(MF.V("t"))]]}
rn, r45 = ex(S["b5_neg"]), ex(S["b5_45"])
V.ok(r.infinie and r.dits == [] and not rn.infinie and not r45.infinie, "b5 : « t = 0 » : boucle infinie ; « t < 0 » et départ 45 : arrêt")
V.cle(Q["b5"], [r.infinie, rn.dits == [-10], r.dits == [5], r45.pas == 3 and r45.dits == [0], rn.pas == 3])
V.ok(rn.pas == 4, "b5 : avec « t < 0 », 4 passages (35, 20, 5, −10)")

V.titre("Quiz 3 : tracés, blocs personnalisés, événements et messages")
lu = lutin("c1")
V.ok((lu.x, lu.y) == (-90, 30) and len(lu.segments) == 2, "c1 : arrivée en (−90 ; 30), 2 traits")
V.cle(Q["c1"], [coords(c) == (lu.x, lu.y) for c in Q["c1"]["choix"]])
V.ok([coords(c) for c in Q["c1"]["choix"][1:]] == [(-120 - 30, 50 + 20), (-120, 50), (-120 - 20, 50 + 30)],
     "c1 : pièges signes inversés, lutin immobile, x et y échangés")
lu = lutin("c2")
L2 = [longueur(s) for s in lu.segments]
ang = []
for (a, b), (_, c) in zip(lu.segments, lu.segments[1:] + lu.segments[:1]):
    u1, u2 = (b[0] - a[0], b[1] - a[1]), (c[0] - b[0], c[1] - b[1])
    ang.append(math.degrees(math.atan2(u1[0] * u2[1] - u1[1] * u2[0], u1[0] * u2[0] + u1[1] * u2[1])))
regulier = len(L2) == 10 and all(abs(x - 30) < 1e-6 for x in L2) and all(abs(a + 36) < 1e-6 for a in ang)
V.vf(Q["c2"], regulier and abs(lu.x) < 1e-6 and abs(lu.y) < 1e-6)
V.ok(abs(sum(ang) + 360) < 1e-6 and lu.direction == 90, "c2 : 10 virages de 36° vers la droite, 360° en tout, orientation finale 90")
lu = lutin("c3")
V.ok((lu.x, lu.y) == (10, 30) and len(lu.segments) == 6 and all(abs(longueur(s) - 20) < 1e-9 for s in lu.segments),
     "c3 : 6 traits de 20, arrivée en (10 ; 30)")
V.saisies(Q["c3"], lu.y)
V.ok([num(x) for x in Q["c3"]["refusees"]] == [3 * 20, lu.x, -30 + 20], "c3 : refusées 3 × 20, l'abscisse 10, une seule marche")
T4 = MF._TOUCHES
V.ok(", ".join(T4) + "." in Q["c4"]["enonce"], "c4 : touches de l'énoncé = touches du corrigé")
lu = lutin("c4", touches=T4)
V.ok((lu.x, lu.y) == (0, -15), "c4 : arrivée en (0 ; −15) (exécution des scripts de touches)")
V.cle(Q["c4"], [coords(c) == (lu.x, lu.y) for c in Q["c4"]["choix"]])
sans_espace = lutin("c4", touches=[t for t in T4 if t != "espace"])
V.ok(coords(Q["c4"]["choix"][1]) == (sans_espace.x, sans_espace.y), "c4 : piège (0 ; 30) = touche espace oubliée")
r = ex(S["c5"])
fleur = S["c5"]["Fleur"][0]
S["c5_sans"] = {"Abeille": [[MF.Drapeau(), MF.Mettre("miel", 10), MF.Envoyer("récolte"),
                             MF.Mettre("miel", MF.Op(MF.V("miel"), "*", 2)), MF.Dire(MF.V("miel"))]]}
S["c5_4"] = {"Abeille": S["c5"]["Abeille"], "Fleur": [[MF.Recoit("récolte"), MF.Repeter(4, [MF.Ajouter("miel", 5)])]]}
V.ok(any("et attendre" == str(getattr(i, "t", i)) for i in S["c5"]["Abeille"][0][2].items) or "attendre" in str(S["c5"]["Abeille"][0][2].items[-1].__dict__),
     "c5 : le bloc d'envoi est « envoyer à tous récolte et attendre »")
V.cle(Q["c5"], [r.dits == [50], not hasattr(fleur[0], "message"), r.dits == [10 * 2 + 15],
                ex(S["c5_sans"]).dits == [20], ex(S["c5_4"]).dits == [60]])
V.ok(hasattr(fleur[0], "message") and fleur[0].message == "récolte", "c5 : la Fleur démarre à la réception du message « récolte »")

V.titre("Épreuve : le rempart du château")
princ, defc = S["x"]["Lutin"]
code1 = ["".join(b.py(0)) for b in princ[1:]]
V.ok(princ[0].genre == "chapeau" and not hasattr(princ[0], "message") and not hasattr(princ[0], "touche") and defc[0].genre == "definir",
     "x1 : le script principal commence par « quand le drapeau est cliqué »")
ordre = {k: next(i for i, c in enumerate(code1) if k in c) for k in ("effacer_tout", "demander", "aller_a", "créneau")}
V.cle(Q["x1"], [ordre[k] == 0 for k in ("effacer_tout", "demander", "aller_a", "créneau")])
r = ex(S["x"], entrees=[3])
V.vf(Q["x2"], r.vars["n"] == 3 and len(r.lutins["lutin"].segments) == 12)
V.ok(not any("n =" in "".join(b.py(0)) for b in defc[1:]), "x2 : le bloc « créneau » ne modifie pas n")
V.cle(Q["x3"], [ex(S["x"], entrees=[int(num(c))]).vars["n"] != num(c) for c in Q["x3"]["choix"]])
V.ok(ex(S["x"], entrees=[6]).vars["n"] == 6 and len(ex(S["x"], entrees=[6]).lutins["lutin"].segments) == 24, "x3 : avec 6, 6 créneaux sans passer par « mettre n à 6 »")
lu = ex(S["x"], entrees=[4]).lutins["lutin"]
tot = sum(longueur(s) for s in lu.segments)
horiz = sum(longueur(s) for s in lu.segments if s[0][1] == s[1][1])
V.saisies(Q["x4"], tot)
V.ok(tot == 480 and horiz == 240 and [num(x) for x in Q["x4"]["refusees"]] == [120, horiz, 3 * 30 * 4],
     "x4 : 480 pas ; refusées un créneau, l'horizontal seul (240), 3 traits par créneau")
lu = ex(S["x"], entrees=[1]).lutins["lutin"]
V.ok(lu.positions[1:] == [coords(e) for e in Q["x5"]["etapes"]], f"x5 : positions successives {lu.positions[1:]} = étapes dans l'ordre")
l1, l2, l3, l6 = (ex(S["x"], entrees=[k]).lutins["lutin"] for k in (1, 2, 3, 6))
monte = l1.positions[2][0] == l1.positions[1][0] and l1.positions[2][1] > l1.positions[1][1]
V.cle(Q["x6"], [l1.direction == 90, (-90, -10) in l2.positions, not monte, max(p[0] for s in l6.segments for p in s) > 240,
                (l3.x, l3.y) == (0, -40)])
V.ok(max(p[0] for s in l6.segments for p in s) == 180, "x6 : avec 6 créneaux, le rempart s'arrête en x = 180 < 240")


def fin_x(c):
    return ex({"Lutin": [MF.principal(c), MF.def_creneau()]}, entrees=[6]).lutins["lutin"].x


V.ok([c for c in range(1, 120) if fin_x(c) == 240] == [35] and ex(S["x7"], entrees=[6]).lutins["lutin"].x == 240,
     "x7 : seul c = 35 fait finir 6 créneaux en x = 240 (S[\"x7\"] exécuté)")
V.saisies(Q["x7"], 35)
V.ok([num(x) for x in Q["x7"]["refusees"]] == [420 / 6, 240 / 6, 240 / 12], "x7 : refusées 420 / 6, 240 / 6, 240 / 12")
lu = ex(S["x8"], entrees=[2], touches=["espace"] * 3).lutins["lutin"]
V.ok((lu.x, lu.y) == (120, -40) and len(lu.segments) == 20, "x8 : 5 créneaux (2 + 3 touches), arrivée en (120 ; −40)")
V.cle(Q["x8"], [coords(c) == (lu.x, lu.y) for c in Q["x8"]["choix"]])
V.ok([coords(c)[0] for c in Q["x8"]["choix"][1:]] == [-180 + 3 * 60, -180 + 2 * 60, -180 + 4 * 60],
     "x8 : pièges 3 créneaux depuis le départ, touches oubliées, un créneau de moins")
V.ok(MF.DONNEES["x8"] == {"reponse": 2, "espace": 3} and MF.DONNEES["x7_c"] == 35, "figures : données du corrigé = données des questions")
V.fin()
