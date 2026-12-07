# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Statistiques et diagrammes » (4e, notion 260).

Tous les calculs refaits en nombres exacts (fractions) : effectifs totaux, fréquences, moyennes simples et
pondérées, médianes (séries rangées, effectifs pairs et impairs, tableaux d'effectifs avec rangs cumulés),
étendues, angles des diagrammes circulaires, fréquence lue sur le diagramme en barres, rapport visuel d'un axe
coupé ; chaque choix relu et comparé ; nombres dessinés dans les figures relus ; figures d'énoncé et du contexte
sans vert ; données absentes du cours, des exercices et de la fiche.

    python verif_quiz.py
"""
import re
import sys
from fractions import Fraction as F
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402
import quiz_verif_commun  # noqa: E402

quiz_verif_commun.VERTS += ("noteV", "barreV")  # notes et barres vertes (corrigés)

V = Verif(__file__)
Q, FIG, MF = V.Q, V.FIG, V.FIGM
EXO = V.QUIZ["quiz"][3]
DOSSIER = Path(__file__).resolve().parents[1]
SOURCES = "".join((DOSSIER / n).read_text(encoding="utf-8") for n in ("cours_255.txt", "exercices.txt", "fiche_175.txt"))
DN = MF.DONNEES


def moyenne(vals, poids=None):
    poids = poids or [1] * len(vals)
    return F(sum(F(v) * p for v, p in zip(vals, poids)), sum(poids))


def mediane(vals):
    s = sorted(vals)
    n = len(s)
    return F(s[n // 2]) if n % 2 else F(s[n // 2 - 1] + s[n // 2], 2)


def deplie(valeurs, effectifs):
    return [v for v, e in zip(valeurs, effectifs) for _ in range(e)]


V.titre("Structure")
V.structure()
P = V.QUIZ["parties"]
V.ok([b["parties"] for b in V.QUIZ["quiz"][:3]] == [P[0:2], P[2:3], P[3:5]], "quiz 1 : parties I-II ; quiz 2 : III ; quiz 3 : IV-V")
V.ok(all({q["partie"] for q in b["questions"]} == set(b["parties"]) for b in V.QUIZ["quiz"][:3]), "chaque quiz couvre exactement ses parties")
V.ok([[q["niveau"][0] for q in b["questions"]] for b in V.QUIZ["quiz"][:3]] == [list("DDEEA"), list("DEEEA"), list("DEEEA")],
     "niveaux : D D E E A, puis D E E E A deux fois")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok([q["partie"] for q in EXO["questions"]] == [P[0], P[0], P[1], P[2], P[2], P[3], P[3], P[4]],
     "épreuve : parties I, I, II, III, III, IV, IV, V (ordre du cours)")
V.ok(EXO["duree"] == 25, "épreuve : 25 minutes")
cours = (DOSSIER / "cours_255.txt").read_text(encoding="utf-8")
V.ok(all(f"## {r}. {p}\n" in cours for r, p in zip(("I", "II", "III", "IV", "V"), P)) and len(P) == 5, "parties = titres des cinq sections du cours")
V.ok(all("::: attention Erreur fréquente" in q["explication"] and re.search(r"^1\. \*\*.*\n2\. \*\*.*\n3\. \*\*", q["explication"], re.M)
         for q in V.QUESTIONS), "chaque correction : 3 étapes numérotées, un résultat et une erreur fréquente")
V.ok(all("(figure)" in q["explication"] for q in V.QUESTIONS), "chaque correction renvoie à son schéma « (figure) »")
V.ok(all(q.get("figure_corrige") for q in V.QUESTIONS), "un schéma dans chaque correction")
V.ok(sum(1 for q in V.QUESTIONS if q["type"] == "vf" and q["reponse"]) == 2
     and sum(1 for q in V.QUESTIONS if q["type"] == "vf" and not q["reponse"]) == 2, "vrai-faux : 2 vrais, 2 faux")
V.ok(all("brevet" not in str(b).lower() for b in V.QUIZ["quiz"]), "le mot « brevet » n'apparaît pas")
V.ok([(q["id"], q["figure"]) for q in V.QUESTIONS if q.get("figure")] == [("b4", "b4"), ("c4", "c4")]
     and EXO.get("contexte_figure") == "x_contexte" and all("otGreen" not in FIG[n] and "barreV" not in FIG[n] for n in ("b4", "c4", "x_contexte")),
     "figures d'énoncé (b4, c4, contexte) sans vert")
V.ok(len({tuple(q["bonnes"]) for q in V.QUESTIONS if q["type"] == "multi"}) == 4, "les quatre questions à cocher ont des grilles différentes")
V.ok(all(q["explication"].split("::: resultat\n")[1].startswith("Vraies : ") for q in V.QUESTIONS if q["type"] == "multi"),
     "résultats des questions à cocher : « Vraies : … »")

V.titre("Données")
for mot in ("archer", "flèche", "passager", "chat", "$9$ sur $36$", "$18$ sur $24$", "$7$ sur $35$", "Inès", "Malo", "basketteuse",
            "$17$ ; $8$", "$13$ ; $20$", "$-4$", "séance", "$83$", "$162", "[40", "fraise", "kiwi", "banane", "$92$", "$95$", "A2:A30"):
    V.ok(mot not in SOURCES, f"donnée « {mot} » absente du cours, des exercices et de la fiche")

# ====================================================================== épreuve
IDS_AD = ['x8']

# ---------------------------------------------------------------- aucun choix nommé A, B, C ou D (lettres des boutons du site)
_LETTRE_AD = re.compile(r"(?<![\w'’\\°])[A-D](?![\w'’])")


def _lettres_ad(t_):
    return _LETTRE_AD.findall(re.sub(r"\\(?:text\w*|mathrm|mathbf|widehat|overrightarrow)\b", " ", t_.replace("$", " ")))


def _textes_ad(code):
    """Textes des nœuds TikZ « ... at (x,y) {texte}; » d'une figure."""
    return re.findall(r"\] at \([^()]*\) \{(.*)\};", code)


V.ok(not any(_lettres_ad(c_) for q_ in V.QUESTIONS if q_["type"] in ("qcm", "associer")
             for c_ in q_.get("choix", []) + q_.get("gauche", []) + q_.get("droite", [])),
     "qcm et associer : aucun choix ne contient une lettre A, B, C ou D seule (le site donne déjà ces lettres aux boutons)")
for _id in IDS_AD:
    V.ok(not any(_lettres_ad(t_) for t_ in [Q[_id]["enonce"], Q[_id]["explication"]] + _textes_ad(FIG.get(_id + "_enonce", "")) + _textes_ad(FIG.get(_id + "_corrige", ""))),
         f"{_id} : aucun point ni objet nommé A, B, C ou D, ni dans l'énoncé, ni dans le corrigé, ni dans les figures")

V.titre("Épreuve : le club de tir à l'arc")
VA, EF = DN["arc"]
SERIE = deplie(VA, EF)
N = len(SERIE)
V.ok(VA == [6, 7, 8, 9, 10] and EF == [2, 3, 5, 8, 7], "contexte : 6 → 2, 7 → 3, 8 → 5, 9 → 8, 10 → 7")
_ux, _dx = .36, 1.2
V.ok(all(r"rectangle (%.3f,%.3f);" % ((i + .7) * _dx + .1, e * _ux) in FIG["x_contexte"] for i, e in enumerate(EF)),
     "contexte : hauteur de chaque bâton = effectif dessiné")
V.ok(N == 25 and Q["x1"]["reponses"] == ["25"], "x1 : effectif total 25")
V.ok(sum(VA) == 40 and "40" not in Q["x1"]["acceptees"] and "40" in Q["x1"]["refusees"], "x1 : leurre 40 (somme des valeurs) refusé")
fr10 = F(EF[4], N)
V.ok(fr10 == F(28, 100), "x2 : fréquence de 10 = 7/25 = 28 %")
V.cle(Q["x2"], [c == r"$28\ \%$" for c in Q["x2"]["choix"]])
m = moyenne(VA, EF)
V.ok(m == F(43, 5) and sum(v * e for v, e in zip(VA, EF)) == 215, "x3 : moyenne 215/25 = 8,6")
V.saisies(Q["x3"], F(43, 5))
med = mediane(SERIE)
V.ok(med == 9 and sorted(SERIE)[12] == 9, "x4 : médiane = 13e valeur = 9")
V.cle(Q["x4"], [c == "$%d$" % med for c in Q["x4"]["choix"]])
V.ok(mediane(VA) == 8 and "$8$" in Q["x4"]["choix"] and r"$8{,}6$" in Q["x4"]["choix"], "x4 : leurres 8 (médiane des valeurs seules) et 8,6 (moyenne)")
et = max(SERIE) - min(SERIE)
V.vf(Q["x5"], et == 6)
V.ok(et == 4 and max(EF) - min(EF) == 6, "x5 : étendue 4 ; 6 = écart des effectifs (le piège)")
ang = F(EF[4], N) * 360
V.ok(ang == F(504, 5) and DN["angles"][4] == 100.8, "x6 : angle 7/25 × 360 = 100,8°")
V.saisies(Q["x6"], F(504, 5))
V.ok(abs(sum(DN["angles"]) - 360) < 1e-9, "x6 : les cinq secteurs font 360°")
au_moins_9 = F(EF[3] + EF[4], N)
v7 = [EF.index(max(EF)) == 3, au_moins_9 == F(60, 100), False, F(EF[0], N) * 360 == F(144, 5), False]
V.cle(Q["x7"], v7)
V.ok("$60\\ \\%$" in Q["x7"]["choix"][1] and r"$28{,}8^\circ$" in Q["x7"]["choix"][3], "x7 : 60 % et 28,8° dans les choix vrais")
V.ok(m < F(87, 10) and et < 9, "x8 : moyennes 8,6 < 8,7 très proches ; étendues 4 < 9")
V.cle(Q["x8"], [c.startswith("Les moyennes sont très proches, mais notre club est bien plus régulier") for c in Q["x8"]["choix"]])
V.ok("$1$ flèche" not in Q["x8"]["explication"], "x8 : aucune borne inventée pour le club voisin")

# ====================================================================== quiz 1
V.titre("Quiz 1 : effectifs, fréquences et moyenne")
PV, PE = DN["passagers"]
V.ok(sum(PE) == 28 and sum(PV) == 15 and len(PV) == 5, "a1 : N = 28 ; leurres 15 (valeurs) et 5 (colonnes)")
V.cle(Q["a1"], [c == "$28$ voitures" for c in Q["a1"]["choix"]])
V.ok(all("$%d$ avec $%d$" % (e, v) in Q["a1"]["enonce"] for v, e in zip(PV[1:], PE[1:])) and "$9$ voitures avec $1$ passager" in Q["a1"]["enonce"],
     "a1 : énoncé = tableau de la figure")
V.vf(Q["a2"], F(11, 25) == F(44, 100))
V.ok(FIG["a2_corrige"].count("otGreen!45") == 11 and FIG["a2_corrige"].count("rectangle") == 25, "a2 : 11 cases vertes sur 25")
paires = [(9, 36), (3, 20), (18, 24), (7, 35)]
V.ok([F(a, b) * 100 for a, b in paires] == [25, 15, 75, 20], "a3 : 25 %, 15 %, 75 %, 20 %")
V.ok(Q["a3"]["droite"] == [r"$%d\ \%%$" % (F(a, b) * 100) for a, b in paires], "a3 : paires dans l'ordre du calcul")
NI = DN["notes_ines"]
mi = moyenne([n for n, _ in NI], [c for _, c in NI])
V.ok(mi == 12 and moyenne([n for n, _ in NI]) == 11, "a4 : moyenne pondérée 72/6 = 12 ; leurre moyenne simple 11")
V.saisies(Q["a4"], 12)
s4 = 13 * 4
v5 = [s4 == 52, F(s4 + 18, 5) == 14, F(s4 + 18, 5) == F(31, 2), False, moyenne([n + 2 for n in (11, 12, 14, 15)]) == moyenne([11, 12, 14, 15]) + 2]
V.cle(Q["a5"], v5)
V.ok(F(13 + 18, 2) == F(31, 2) and moyenne([11, 14]) == F(25, 2), "a5 : leurre 15,5 ; contre-exemple 11 et 14 → 12,5")

# ====================================================================== quiz 2
V.titre("Quiz 2 : médiane et étendue")
PT = DN["points"]
V.ok(mediane(PT) == 11 and PT[3] == 10 and moyenne(PT) == F(89, 7) and (min(PT) + max(PT)) / 2 == 14,
     "b1 : médiane 11 ; leurres 10 (non rangé), 89/7 ≈ 12,7 (moyenne), 14 (milieu des extrêmes)")
V.ok(abs(float(moyenne(PT)) - 12.7) < .05, "b1 : 89/7 arrondi à 12,7")
V.cle(Q["b1"], [c == "$11$ points" for c in Q["b1"]["choix"]])
V.ok(all("$%d$" % v in Q["b1"]["enonce"] for v in PT), "b1 : série de l'énoncé = série dessinée")
LI = DN["livres"]
V.vf(Q["b2"], mediane(LI) == 8)
V.ok(mediane(LI) == 9 and LI == sorted(LI), "b2 : médiane (8 + 10)/2 = 9")
TE = DN["temperatures"]
V.ok(max(TE) - min(TE) == 10 and 6 - 4 == 2 and 6 - (-2) == 8, "b3 : étendue 6 − (−4) = 10 ; leurres 2 et 8")
V.saisies(Q["b3"], 10)
V.ok(all("$%d$" % v in Q["b3"]["enonce"] for v in TE), "b3 : températures de l'énoncé = figure")
SV, SE = DN["seances"]
ser = deplie(SV, SE)
cumul = [sum(SE[:i + 1]) for i in range(len(SE))]
V.ok(len(ser) == 21 and (21 + 1) // 2 == 11 and cumul[:3] == [3, 8, 14] and mediane(ser) == 2, "b4 : N = 21, rang 11, cumuls 3, 8, 14, médiane 2")
V.ok(all("$%d$" % e in FIG["b4"] for e in SE) and "rangs" not in FIG["b4"], "b4 : tableau de l'énoncé sans les rangs")
TR = DN["trajets"]
v_b5 = [False, mediane(TR) == 13, moyenne(TR) == 23, moyenne(TR[:-1]) == 23, max(TR) - min(TR) == 74]
V.cle(Q["b5"], v_b5)
V.ok(sum(TR) == 161 and moyenne(TR[:-1]) == 13 and sum(1 for t in TR if t < 20) == 6, "b5 : somme 161, sans 83 : 78/6 = 13 ; six trajets sous 20 min")

# ====================================================================== quiz 3
V.titre("Quiz 3 : diagrammes, tableur et regard critique")
V.ok(F(45, 100) * 360 == 162 and F(45, 100) * 180 == 81, "c1 : 45 % → 162° ; leurre 81° (demi-disque)")
V.cle(Q["c1"], [c == r"$162^\circ$" for c in Q["c1"]["choix"]])
V.ok(162 + 198 == 360, "c1 : secteurs de la figure 162° + 198° = 360°")
V.vf(Q["c2"], 40 <= 40 < 50 and not (40 <= 50 < 50))
V.ok(Q["c3"]["droite"] == ["`=SOMME(A2:A30)`", "`=MOYENNE(A2:A30)`", "`=MEDIANE(A2:A30)`", "`=MAX(A2:A30)-MIN(A2:A30)`"]
     and 30 - 2 + 1 == 29, "c3 : fonctions du cours, plage A2:A30 de 29 valeurs")
FN, FE = DN["fruits"]
V.ok(sum(FE) == 20 and F(FE[FN.index("fraise")], 20) * 100 == 35, "c4 : N = 20, fraise 7/20 = 35 %")
V.saisies(Q["c4"], 35)
V.ok(all("%.3f);" % (e * .4) in FIG["c4"] for e in FE), "c4 : hauteurs des barres = effectifs")
a, b = DN["scores"]
V.ok(F(b - 90, a - 90) == F(5, 2), "c5 : axe coupé à 90 : rapport visuel 5/2 = 2,5")
V.cle(Q["c5"], [True, False, True, True, False])

V.fin()
