# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Algorithmique et programmation » (3e, notion 248).

Chaque script Scratch des figures (figures/figures.py, SCRIPTS) est traduit en Python et EXÉCUTÉ (module du cours
scratch.py) : valeurs dites, variables, nombre de passages dans les boucles, positions, orientations et tracés du lutin.
Toutes les réponses, tous les choix et toutes les réponses refusées sont recalculés à partir de ces exécutions ;
les versions modifiées demandées par les questions (étoile (80), nombre aléatoire, compteur dans la boucle, p < 2…)
sont exécutées aussi. Structure, parties, niveaux, vrai-faux, figures d'énoncé sans vert, largeurs des images,
données absentes du cours, des exercices et de la fiche.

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
S = MF.SCRIPTS
EXO = V.QUIZ["quiz"][3]
DOSSIER = Path(__file__).resolve().parents[1]
SOURCES = "".join((DOSSIER / n).read_text(encoding="utf-8") for n in ("cours_243.txt", "exercices.txt", "fiche_163.txt")).replace(" ", " ")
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


def longueur(sg):
    (a, b), (c, d) = sg
    return math.hypot(c - a, d - b)


def lutin(cle, **kw):
    return ex(S[cle], **kw).lutins["lutin"]


V.titre("Structure")
V.structure()
PP = V.QUIZ["parties"]
V.ok([b["parties"] for b in V.QUIZ["quiz"][:3]] == [PP[0:3], PP[3:5], PP[5:7]], "quiz 1 : parties I-III ; quiz 2 : IV-V ; quiz 3 : VI-VII")
V.ok(all({q["partie"] for q in b["questions"]} == set(b["parties"]) for b in V.QUIZ["quiz"][:3]), "chaque quiz couvre exactement ses parties")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(EXO["parties"] == PP and [q["partie"] for q in EXO["questions"]] == [PP[0], PP[1], PP[2], PP[3], PP[4], PP[4], PP[5], PP[6]],
     "épreuve : les sept parties, dans l'ordre (deux questions pour le tracé)")
V.ok(EXO["duree"] <= 30 and EXO.get("contexte_figure") == "x_etoiles", "épreuve : 30 minutes au plus, scripts d'Inès en figure de contexte")
cours = (DOSSIER / "cours_243.txt").read_text(encoding="utf-8")
ROM = ("I", "II", "III", "IV", "V", "VI", "VII")
V.ok(len(PP) == 7 and all(f"## {r}. {p}\n" in cours for r, p in zip(ROM, PP)), "parties = titres des sept sections du cours")
V.ok(all("::: attention Erreur fréquente" in q["explication"] and re.search(r"^1\. \*\*.*\n2\. \*\*.*\n3\. \*\*", q["explication"], re.M)
         for q in V.QUESTIONS), "chaque correction : 3 étapes numérotées, un résultat et une erreur fréquente")
V.ok(all("(figure)" in q["explication"] for q in V.QUESTIONS), "chaque correction renvoie à son schéma « (figure) »")
V.ok(all(q.get("figure_corrige") == q["id"] + "_corrige" and q["id"] + "_corrige" in FIG for q in V.QUESTIONS), "un schéma par correction")
ENONCES = {"a1", "a2", "a3", "a4", "a5", "b1", "b3", "b4", "b5", "c1", "c2", "c3", "c5"}
V.ok({q["id"] for q in V.QUESTIONS if q.get("figure")} == ENONCES, "figures d'énoncé : le script de chaque question qui en a un")
V.ok(all(Q[i]["figure"] == i + "_enonce" for i in ENONCES), "figures d'énoncé nommées <id>_enonce")
V.ok(not any(re.search(r"\\ ;\\ -", str(q)) for q in V.QUESTIONS), "coordonnées : second nombre négatif entre accolades (pas d'espace après le signe moins)")
V.ok(all("figure" in Q[i]["enonce"] for i in ENONCES - {"a1"}) and "figure" not in Q["b2"]["enonce"] + Q["c4"]["enonce"],
     "les énoncés renvoient à leur script, et seulement s'il existe")
V.ok(sum(1 for q in V.QUESTIONS if q["type"] == "vf" and q["reponse"]) == 2
     and sum(1 for q in V.QUESTIONS if q["type"] == "vf" and not q["reponse"]) == 2, "vrai-faux : 2 vrais, 2 faux")
for q in V.QUESTIONS:
    if q["type"] == "multi":
        V.ok(re.search(r"::: resultat\nVraies : ", q["explication"]) is not None, f"{q['id']} : résultat « Vraies : … »")

V.titre("Largeurs (téléphone)")
from PIL import Image  # noqa: E402
IMG = Path(__file__).resolve().parent / "figures" / "images"
for p in sorted(IMG.glob("*.png")):
    w = Image.open(p).size[0]
    nom = p.stem
    lim = 1000 if nom == "c5_enonce" else (900 if nom in MF.TOLERE else 730)
    if w > lim or nom == "c5_enonce":
        V.ok(w <= lim, f"{nom} : {w} px ≤ {lim} px")
V.ok(all(Image.open(IMG / (n + ".png")).size[0] <= (1000 if n == "c5_enonce" else 900 if n in MF.TOLERE else 730) for n in FIG),
     f"les {len(FIG)} images : schémas ≤ 730 px, scripts ≤ 900 px (c5 : bloc « nombre aléatoire » dans une boucle, ≤ 1 000 px)")

V.titre("Données")
for mot in ("total à", "Température", "agréable", "multiple de 6", "octogone", "motif", "Robot", "Fusée", "bonus", "gains",
            "étoile", "guirlande", "Inès", "144", "2{,}4", "155", "38", "spirale", "boules numérotées", "Chef", "720"):
    V.ok(absent(mot), f"donnée « {mot} » absente du cours, des exercices et de la fiche")
QUESTIONS_DEMANDER = ("Nombre ?", "Température ?", "Entier ?", "Combien d'étoiles ?")
SCRIPTS_COURS = (DOSSIER / "figures" / "figures.py").read_text(encoding="utf-8")
V.ok(all(absent(t) and t not in SCRIPTS_COURS for t in QUESTIONS_DEMANDER) and "Choisis un nombre" in SCRIPTS_COURS,
     "les blocs « demander » du quiz posent d'autres questions que ceux du cours et des exercices")

V.titre("Quiz 1 : scripts, variables, conditions")
f1 = MF.FORMES
V.ok([b.genre for _, b, _ in f1] == ["chapeau", "C", "seul", "seul"] and f1[2][1].items[0].bool and not f1[3][1].items[0].bool,
     "a1 : chapeau, bloc C, hexagone (condition), arrondi (valeur) : les vraies formes du module Scratch")
V.ok([r for _, _, r in f1][1].startswith("contient") and Q["a1"]["droite"][2].startswith("une condition"), "a1 : rôles de la figure = colonne de droite")
r = ex(S["a2"])
V.ok(r.dits == [4], "a2 : le lutin dit 4 (exécution)")
V.vf(Q["a2"], r.dits[0] == 8 + 5 + 4)
r = ex(S["a3"], entrees=[Fr(12, 5)])
V.ok(r.dits == [9], "a3 : avec 2,4 le lutin dit 9 (exécution exacte)")
V.saisies(Q["a3"], 9)
n = Fr(12, 5)
V.ok([num(x) for x in Q["a3"]["refusees"]] == [(n + 6) * 5 / 2, n * 5 + 6, n * 5 + Fr(6, 2)],
     "a3 : refusées = (2,4 + 6) × 5 / 2, oubli de / 2, 6 / 2 ajouté")
V.cle(Q["a4"], [ex(S["a4"], entrees=[num(c)]).dits == ["agréable"] for c in Q["a4"]["choix"]])
V.ok(all(ex(S["a4"], entrees=[v]).dits == ["à éviter"] for v in (15, 25)), "a4 : valeurs frontières 15 et 25 exclues")
ATT = [(12, "multiple de 6"), (21, "multiple de 6"), (8, "pair"), (15, "impair"), (30, "pair")]
V.ok(all(f"Avec ${v}$" in c and f"« {d} »" in c for (v, d), c in zip(ATT, Q["a5"]["choix"])), "a5 : choix lus dans l'ordre (valeur, réponse annoncée)")
V.cle(Q["a5"], [ex(S["a5"], entrees=[v]).dits == [d] for v, d in ATT])
V.ok(ex(S["a5"], entrees=[21]).dits == ["impair"] and ex(S["a5"], entrees=[30]).dits == ["multiple de 6"], "a5 : 21 → impair, 30 → multiple de 6")

V.titre("Quiz 2 : boucles et tracés")
r = ex(S["b1"])
V.cle(Q["b1"], [num(c) == r.dits[0] for c in Q["b1"]["choix"]])
V.ok(r.dits == [38] and [num(c) for c in Q["b1"]["choix"][1:]] == [7 * 4, 10 + 4, 10 + 8 * 4], "b1 : 38 ; pièges 28 (sans départ), 14 (un tour), 42 (8 tours)")
lu = MF.Lutin("t")
lu.orienter(-90)
lu.tourner_droite(90)
V.vf(Q["b2"], lu.direction == 180)
V.ok(lu.direction == 0, "b2 : orientation −90 puis ↻ 90 → 0 (vers le haut)")
r = ex(S["b3"])
V.ok(r.pas == 4 and r.dits == [20], f"b3 : {r.pas} passages dans la boucle, le lutin dit 20")
V.saisies(Q["b3"], r.pas)
lu = lutin("b4")
pts = lu.positions[1:]
V.ok(pts == [(num(e.split(r"\ ;\ ")[0].strip("$(")), num(e.split(r"\ ;\ ")[1].strip("$)"))) for e in Q["b4"]["etapes"]],
     f"b4 : positions successives {pts} = étapes dans l'ordre")
V.ok(len(lu.segments) == 3 and lu.direction == -90, "b4 : 3 traits (stylo baissé après « aller à »), lutin tourné vers la gauche")
lu = lutin("b5")
L5 = [longueur(s) for s in lu.segments]
angles = []
for (a, b), (_, c) in zip(lu.segments, lu.segments[1:] + lu.segments[:1]):
    u1, u2 = (b[0] - a[0], b[1] - a[1]), (c[0] - b[0], c[1] - b[1])
    angles.append(math.degrees(math.atan2(u1[0] * u2[1] - u1[1] * u2[0], u1[0] * u2[0] + u1[1] * u2[1])))
regulier = len(L5) == 8 and all(abs(x - 25) < 1e-6 for x in L5) and all(abs(a - 45) < 1e-6 for a in angles)
V.cle(Q["b5"], [regulier, abs(sum(angles) - 360) < 1e-6, abs(180 - angles[0] - 45) < 1e-6, abs(sum(L5) - 200) < 1e-6, lu.direction == 180])
V.ok(abs(180 - angles[0] - 135) < 1e-6 and lu.positions[-1] == (0.0, 0.0) and lu.direction == 90, "b5 : angle intérieur 135°, retour au départ, orientation 90")

V.titre("Quiz 3 : blocs personnalisés, messages, hasard")
lu = lutin("c1")
L1 = [round(longueur(s), 9) for s in lu.segments]
V.ok(L1 == [60, 30, 60, 30] and lu.positions[-1] == (0.0, 0.0), "c1 : traits 60, 30, 60, 30, figure fermée")
V.cle(Q["c1"], [L1 == [60, 30, 60, 30], L1 == [60] * 4, L1 == [60, 120, 60, 120], L1 == [30] * 4])
r = ex(S["c2"])
V.vf(Q["c2"], sorted(r.dits) == sorted(["Je pars !", "Décollage !"]))
lu = lutin("c3")
L3 = [round(longueur(s), 9) for s in lu.segments]
V.ok(L3 == [10, 20, 30, 40], "c3 : traits 10, 20, 30, 40 (paramètre lu à chaque appel)")
V.saisies(Q["c3"], sum(L3))
V.ok([num(x) for x in Q["c3"]["refusees"]] == [4 * 10, 4 * 40, 10 + 20 + 30 + 40 + 50], "c3 : refusées 4 × 10, 4 × 40, cinq traits")
g = Q["c4"]["gauche"]
d = Q["c4"]["droite"]
V.ok("attendre" not in g[0] and "continue aussitôt" in d[0] and "et attendre" in g[1] and "attend" in d[1]
     and "quand je reçois" in g[2] and "arrivée du message" in d[2] and "aléatoire entre 1 et 6" in g[3] and "dé" in d[3],
     "c4 : paires bloc → effet")
proba = Fr(sum(1 for p in range(1, 6) if p < 3), 5)
freqs = [ex(S["c5"], graine=k).dits[0] for k in range(30)]
moy = sum(freqs) / len(freqs)
S["c5_dans"] = {"Lutin": [[MF.Drapeau(), MF.Repeter(500, [MF.Mettre("gains", 0), MF.Mettre("p", MF.Alea(1, 5)),
                                                         MF.Si(MF.Cmp(MF.V("p"), "<", 3), [MF.Ajouter("gains", 1)])]),
                           MF.Dire(MF.Op(MF.V("gains"), "/", 500))]]}
S["c5_2"] = {"Lutin": [[MF.Drapeau(), MF.Mettre("gains", 0),
                        MF.Repeter(500, [MF.Mettre("p", MF.Alea(1, 5)), MF.Si(MF.Cmp(MF.V("p"), "<", 2), [MF.Ajouter("gains", 1)])]),
                        MF.Dire(MF.Op(MF.V("gains"), "/", 500))]]}
dans = [ex(S["c5_dans"], graine=k).dits[0] for k in range(10)]
moy2 = sum(ex(S["c5_2"], graine=k).dits[0] for k in range(30)) / 30
V.cle(Q["c5"], [proba == Fr(2, 5), all(abs(x - .4) < 1e-12 for x in freqs), abs(moy - .4) < .02 and len(set(freqs)) > 5,
                all(abs(x - .4) < .1 for x in dans), abs(moy2 - .2) < .02 and Fr(1, 5) == Fr(sum(1 for p in range(1, 6) if p < 2), 5)])
V.ok(max(dans) <= 1 / 500 + 1e-12, f"c5 : compteur remis à 0 dans la boucle → le lutin dit au plus 1/500 ; moyenne de 30 simulations {moy:.3f}")
for gr in range(2026, 2200):
    fr = ex(S["c5"], graine=gr).dits[0]
    if 0 < abs(fr - .4) < .015:
        break
V.ok(("%g" % fr).replace(".", "{,}") in FIG["c5_corrige"], f"c5 : la fréquence écrite dans le corrigé ({fr}) vient d'une vraie exécution")

V.titre("Épreuve : la guirlande d'étoiles")
princ, defe = S["x"]["Lutin"]
V.ok(princ[0].genre == "chapeau" and not hasattr(princ[0], "message") and not hasattr(princ[0], "touche") and defe[0].genre == "definir",
     "x1 : le script principal commence par « quand le drapeau est cliqué » ; « définir étoile » n'est pas un événement")
V.cle(Q["x1"], [True, False, False, False])
V.vf(Q["x2"], ex(S["x"], entrees=[1]).vars["x"] == -120)
r = ex(S["x"], entrees=[8])
V.ok(r.vars["n"] == 5 and len(r.lutins["lutin"].segments) == 25, "x3 : réponse 8 → n = 5, 25 traits (5 étoiles)")
V.saisies(Q["x3"], len(r.lutins["lutin"].segments) // 5)
r = ex(S["x"], entrees=[4])
V.saisies(Q["x4"], r.vars["x"])
V.ok(r.vars["x"] == 120 and [num(x) for x in Q["x4"]["refusees"]] == [-200 + 3 * 80, 4 * 80, -200 + 80], "x4 : x = 120 ; refusées 3 tours, 4 × 80, 1 tour")
etoile = MF.def_etoile()
V.ok(etoile[2].items[1].py() == "5" and "144" in str(etoile[2].branches[0][1][1].items[3].py()), "x5 : le bloc répète 5 fois « tourner ↻ de 144 »")
V.cle(Q["x5"], [num(c.replace(r"^\circ", "")) == 5 * 144 for c in Q["x5"]["choix"]])
seule = ex({"Lutin": [[MF.Drapeau(), MF.AllerA(0, 0), MF.Orienter(90), MF.Appel("étoile", [40])], MF.def_etoile()]}).lutins["lutin"]
xs = [p[0] for s in seule.segments for p in s]
V.ok(seule.positions[-1] == (0.0, 0.0) and seule.direction == 90 and abs(min(xs)) < 1e-9 and abs(max(xs) - 40) < 1e-9,
     "étoile : se referme, orientation finale 90, largeur exactement c = 40 (pointes en 0 et en 40)")
V.ok(all(abs(longueur(s) - 40) < 1e-9 for s in seule.segments) and len(seule.segments) == 5, "étoile : 5 traits de 40 pas")
r = ex(S["x"], entrees=[3])
segs = r.lutins["lutin"].segments
departs = [segs[5 * k][0] for k in range(3)]
largeur1 = max(p[0] for s in segs[:5] for p in s)
V.cle(Q["x6"], [all(p[1] == 0 for p in departs), largeur1 >= departs[1][0], departs[2] == (-40.0, 0.0),
                any(s[0][1] == s[1][1] == 0 and s[1][0] - s[0][0] > 40 for s in segs), r.lutins["lutin"].direction == 90])
V.ok(departs == [(-200.0, 0.0), (-120.0, 0.0), (-40.0, 0.0)] and departs[1][0] - largeur1 == 40, "x6 : départs −200, −120, −40 ; 40 pas entre deux étoiles")


def touche(c):
    sc = {"Lutin": [MF.principal(c), MF.def_etoile()]}
    sg = ex(sc, entrees=[2]).lutins["lutin"].segments
    return abs(max(p[0] for s in sg[:5] for p in s) - sg[5][0][0]) < 1e-9


V.saisies(Q["x7"], [c for c in range(10, 200, 10) if touche(c)][0])
V.ok([c for c in range(1, 200) if touche(c)] == [80], "x7 : seul c = 80 fait toucher les étoiles pointe contre pointe")
nb5 = sum(1 for v in range(1, 9) if ex(S["x8"], tirages=[v]).vars["n"] == 5)
p8 = Fr(nb5, 8)
V.ok(nb5 == 4, "x8 : tirages 5, 6, 7, 8 → 5 étoiles")
V.cle(Q["x8"], [num(c) == p8 for c in Q["x8"]["choix"]])
V.ok([num(c) for c in Q["x8"]["choix"][1:]] == [Fr(1, 8), Fr(5, 8), Fr(3, 8)], "x8 : pièges 1/8 (le seul 5), 5/8, 3/8 (6, 7, 8)")
V.fin()
