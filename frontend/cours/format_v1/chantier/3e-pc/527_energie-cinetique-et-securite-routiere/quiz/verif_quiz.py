# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Énergie cinétique et sécurité routière » (physique-chimie 3e, notion 527).

Chaque clé est recalculée : unité de Ec, sens de la conversion km/h ↔ m/s, Ec = ½ m v² (unités, carré, signe),
conversions de vitesses, effet du carré de la vitesse, rangement d'énergies cinétiques, vitesse retrouvée à partir
de Ec, freinage (cinétique → thermique, récupératif, choc), distance de réaction d_R = v t_R, distance de freinage
proportionnelle à v², effet de la pluie, distance d'arrêt d_A = d_R + d_F, vitesse sûre. Réalisme : balle de
tennis, drone, camionnette, camion, minibus (décélérations plausibles).
Structure, parties, niveaux, vrai-faux, schémas d'énoncé sans vert et sans réponse, barres à l'échelle, largeurs,
données absentes du cours, des exercices et de la fiche.

    python verif_quiz.py
"""
import math
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, MF = V.Q, V.FIGM
FIG = MF.FIGURES
EXO = V.QUIZ["quiz"][3]
DOSSIER = Path(__file__).resolve().parents[1]


def norm(t):
    return t.replace(" ", " ").replace(" ", " ")


COURS = norm((DOSSIER / "cours_529.txt").read_text(encoding="utf-8"))
SOURCES = norm("".join((DOSSIER / n).read_text(encoding="utf-8") for n in ("cours_529.txt", "exercices.txt", "fiche_467.txt")))


def absent(tok):
    """Donnée absente des sources (un nombre n'est pas confondu avec un autre : 24 ≠ 1 024, 1,4 ≠ 1,45)."""
    motif = re.escape(tok)
    if tok[0].isdigit():
        motif = r"(?<![0-9}{])(?<!\\,)(?<!\{,\})" + motif
    if tok[-1].isdigit():
        motif += r"(?![0-9]|\{,\}[0-9]|\\,[0-9])"
    return re.search(motif, SOURCES) is None


def dans_cours(*morceaux):
    return all(norm(m) in COURS for m in morceaux)


pos, nb, mill, ec = MF.f, MF.nb, MF.mill, MF.ec


def rect(x0, y0, x1, y1):
    return f"({pos(x0)},{pos(y0)}) rectangle ({pos(x1)},{pos(y1)})"


def barres_ok(nom, valeurs, k, x_lab, h=0.32, pas=0.5):
    """Barres horizontales à l'échelle : longueur = valeur × k, la première en haut."""
    n = len(valeurs)
    return all(rect(x_lab, pas * (n - 1 - i) - h / 2, x_lab + v * k, pas * (n - 1 - i) + h / 2) in FIG[nom] for i, v in enumerate(valeurs))


def empile_ok(nom, y, segs, k, x0=0.0, h=0.34):
    """Barre empilée (réaction puis freinage) à l'échelle."""
    x, ok = x0, True
    for v in segs:
        ok = ok and rect(x, y - h / 2, x + v * k, y + h / 2) in FIG[nom]
        x += v * k
    return ok


ENONCES = {"b5", "c3"}

V.titre("Structure")
V.structure()
PP = V.QUIZ["parties"]
V.ok([b["parties"] for b in V.QUIZ["quiz"][:3]] == [PP[0:2], PP[2:4], PP[4:6]], "quiz 1 : I-II ; quiz 2 : III-IV ; quiz 3 : V-VI")
V.ok(all({q["partie"] for q in b["questions"]} == set(b["parties"]) for b in V.QUIZ["quiz"][:3]), "chaque quiz couvre exactement ses parties")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(EXO["parties"] == PP and [q["partie"] for q in EXO["questions"]] == [PP[0], PP[1], PP[2], PP[3], PP[4], PP[4], PP[5], PP[5]],
     "épreuve : les six parties dans l'ordre")
V.ok(EXO["duree"] <= 30 and EXO.get("contexte_figure") == "x_contexte", "épreuve : 30 minutes au plus, schéma de contexte")
ROM = ("I", "II", "III", "IV", "V", "VI")
V.ok(len(PP) == 6 and all(f"## {r}. {p}\n" in COURS for r, p in zip(ROM, PP)), "parties = titres des six sections du cours")
V.ok(all("::: attention Erreur fréquente" in q["explication"] and re.search(r"^1\. \*\*.*\n2\. \*\*.*\n3\. \*\*", q["explication"], re.M)
         for q in V.QUESTIONS), "chaque correction : 3 étapes numérotées, un résultat et une erreur fréquente")
V.ok(all("(figure)" in q["explication"].split("\n")[0] for q in V.QUESTIONS), "chaque correction renvoie à son schéma dès l'étape 1")
V.ok(all(q.get("figure_corrige") == q["id"] + "_corrige" and q["id"] + "_corrige" in FIG for q in V.QUESTIONS), "un schéma par correction")
V.ok({q["id"] for q in V.QUESTIONS if q.get("figure")} == ENONCES, f"schémas d'énoncé seulement là où il y a une situation à voir : {sorted(ENONCES)}")
V.ok(all(q["figure"] == q["id"] + "_enonce" and "(figure)" in q["enonce"] for q in V.QUESTIONS if q.get("figure")), "chaque énoncé à schéma y renvoie")
V.ok(not any("(figure)" in q["enonce"] for q in V.QUESTIONS if not q.get("figure")), "aucun énoncé sans schéma n'y renvoie")
V.ok(all("otGreen" not in FIG[q["figure"]] and "green" not in FIG[q["figure"]] for q in V.QUESTIONS if q.get("figure")),
     "schémas d'énoncé sans vert (aucune réponse)")
V.ok("(figure)" in EXO["contexte"] and "otGreen" not in FIG["x_contexte"] and "green" not in FIG["x_contexte"], "contexte : renvoie au schéma, sans vert")
V.ok(all("otGreen" in FIG[q["id"] + "_corrige"] for q in V.QUESTIONS), "chaque schéma de correction porte la réponse en vert")
V.ok(not any("green" in c for c in MF.COUL.values()) and len(set(MF.COUL.values())) == len(MF.COUL), "une couleur par forme d'énergie, jamais de vert")
V.ok(sum(1 for q in V.QUESTIONS if q["type"] == "vf" and q["reponse"]) == 2
     and sum(1 for q in V.QUESTIONS if q["type"] == "vf" and not q["reponse"]) == 2, "vrai-faux : 2 vrais, 2 faux")
V.ok({q["type"] for q in V.QUESTIONS} == {"qcm", "vf", "saisie", "multi", "associer", "ordre"}, "les six types de questions")
for q in V.QUESTIONS:
    if q["type"] == "multi":
        V.ok(re.search(r"::: resultat\nVraies : ", q["explication"]) is not None, f"{q['id']} : résultat « Vraies : … »")
V.ok(not any("brevet" in q["enonce"] for q in V.QUESTIONS), "aucun énoncé ne parle du brevet")
V.ok(not any(re.search(r"(premi|deuxi|troisi|derni)[eè]re? (proposition|réponse|affirmation)", q["explication"]) for q in V.QUESTIONS),
     "aucune correction ne désigne un choix par sa place")

V.titre("Largeurs (téléphone)")
from PIL import Image  # noqa: E402
IMG = Path(__file__).resolve().parent / "figures" / "images"
larg = {n: Image.open(IMG / (n + ".png")).size[0] for n in FIG}
V.ok(max(larg.values()) <= 730, f"les {len(FIG)} images font au plus 730 px de large (max {max(larg.values())} px)")

V.titre("Données")
for mot in ("tennis", "drone", "joggeur", "patineur", "trottinette", "poney", "skieur", "camionnette", "minibus", "tracteur", "handball", "Inès",
            "58", "72{,}5", "1{,}6", "46{,}8", "135{,}2", "43{,}2", "27", "63", "153", "17{,}5", "42{,}5", "95", "$300$ kg",
            "2\\,327", "2\\,835", "3\\,327", "3\\,750", "2\\,800", "315\\,000", "225", "1\\,600", "81", "405\\,000",
            "117", "32{,}5", "1{,}4", "45{,}5", "163{,}8", "$35$ km/h", "$70$ km/h", "$15$ m", "$28$ m/s", "106{,}4", "126", "108", "157{,}5", "122{,}5",
            "3\\,200", "24", "921\\,600", "230\\,400", "691\\,200", "86{,}4", "$75$ m", "48", "120", "58{,}5", "82{,}5", "$12$ m/s"):
    V.ok(absent(mot), f"donnée « {mot} » absente du cours, des exercices et de la fiche")
V.ok(not absent("1\\,000") and not absent("3{,}6") and not absent("crash-test"), "contrôle du balayage : « 1 000 », « 3,6 », « crash-test » bien trouvés")
V.ok(dans_cours("$$E_c = \\dfrac{1}{2} \\times m \\times v^2$$", "avec $m$ en kilogrammes (kg), $v$ en mètres par seconde (m/s) et $E_c$ en joules (J)"),
     "cours : Ec = ½ m v², unités")

# ================================================================== quiz 1
V.titre("Quiz 1 : énergie cinétique et vitesses")
V.cle(Q["a1"], [c == "En joules (J)." for c in Q["a1"]["choix"]])
V.ok("{joule (J)}" in FIG["a1_corrige"] and "otGreen!16" in FIG["a1_corrige"], "a1 : unité en vert dans le tableau")
V.ok(dans_cours("Pour passer de m/s en km/h, on **multiplie par $3{,}6$**", "Pour passer de km/h en m/s, on **divise par $3{,}6$**"), "cours : sens des conversions")
V.vf(Q["a2"], "on divise par" in Q["a2"]["enonce"] and dans_cours("Pour passer de m/s en km/h, on **divise par $3{,}6$**"))
v2 = MF.A2["v"]
V.ok(f"{v2} \\times 3{{,}}6 = {nb(v2 * 3.6)}" in FIG["a2_corrige"] and abs(v2 * 3.6 - 43.2) < 1e-9, "a2 : 12 m/s = 43,2 km/h sur le schéma")
m3, vv3 = MF.A3["m_g"] / 1000, MF.A3["v"]
E3 = ec(m3, vv3)
V.ok(f"${MF.A3['m_g']}$ g" in Q["a3"]["enonce"] and f"${vv3}$ m/s" in Q["a3"]["enonce"], "a3 : 58 g et 50 m/s dans l'énoncé")
V.saisies(Q["a3"], E3, tol=1e-9)
V.ok([float(r.replace(",", ".")) for r in Q["a3"]["refusees"]] == [ec(MF.A3["m_g"], vv3), round(0.5 * m3 * vv3, 2), round(m3 * vv3 * vv3, 1)],
     "a3 : refusées, masse en grammes, oubli du carré, oubli du ½")
V.ok(f"= {nb(E3)}$ J" in FIG["a3_corrige"] and 55 <= MF.A3["m_g"] <= 60 and 40 <= vv3 <= 65, "a3 : 72,5 J sur le schéma ; réalisme, balle de 58 g servie à 180 km/h")
att4 = [f"${nb(vk / 3.6)}$ m/s" for _, vk in MF.A4]
V.ok(att4 == Q["a4"]["droite"] and len(set(att4)) == 4 and all(f"${vk}$ km/h" in g for (_, vk), g in zip(MF.A4, Q["a4"]["gauche"])),
     f"a4 : conversions recalculées {att4}")
V.ok(all(f"${nb(vk / 3.6)}$" in FIG["a4_corrige"] for _, vk in MF.A4), "a4 : tableau du schéma")
m5, v5 = MF.A5["m"], MF.A5["vk"] / 3.6
E5 = ec(m5, v5)
c5a = Q["a5"]["choix"]
faux5 = ec(m5, MF.A5["vk"])
V.cle(Q["a5"], ["négative" in c5a[0] and E5 < 0, f"${nb(v5)}$ m/s" in c5a[1], ec(m5, 0) == 0 and "nulle" in c5a[2],
                f"{mill(faux5)}$ J" in c5a[3] and abs(faux5 - E5) < 1e-9, f"${nb(E5)}$ J" in c5a[4]])
V.ok(f"${nb(m5)}$ kg" in Q["a5"]["enonce"] and f"${nb(MF.A5['vk'])}$ km/h" in Q["a5"]["enonce"] and f"= {nb(E5)}$ J" in FIG["a5_corrige"], "a5 : données et calcul du schéma")

# ================================================================== quiz 2
V.titre("Quiz 2 : masse, vitesse et freinage")
V.ok(dans_cours("si la vitesse est multipliée par $2$, l’énergie cinétique est multipliée par $2^2 = 4$"), "cours : Ec proportionnelle à v²")
k1 = MF.B1["k"]
V.cle(Q["b1"], [c == f"Elle est divisée par ${k1 ** 2}$." for c in Q["b1"]["choix"]])
V.ok(barres_ok("b1_corrige", [k1 ** 2, 1], 0.4, 2.4), "b1 : barres à l'échelle (9 pour 1)")
E2 = {n: ec(m, v) for n, m, v, _ in MF.B2}
rang = sorted(E2, key=E2.get)
V.ok(rang == Q["b2"]["etapes"], f"b2 : ordre recalculé {[E2[n] for n in rang]} J")
V.ok([t[0] for t in sorted(MF.B2, key=lambda t: t[1])] != rang and [t[0] for t in sorted(MF.B2, key=lambda t: t[2])] != rang,
     "b2 : piège, ni l'ordre des masses ni celui des vitesses")
for n, m, v, _ in MF.B2:
    V.ok(f"${m}$ kg" in Q["b2"]["enonce"] and f"${v}$ m/s" in Q["b2"]["enonce"] and nb(ec(m, v)) in Q["b2"]["explication"], f"b2 : {n.lower()} ({ec(m, v)} J)")
ordre_en = [t[0] for t in sorted(MF.B2, key=lambda t: Q["b2"]["enonce"].index(f"${t[1]}$ kg"))]
V.ok(ordre_en not in (rang, rang[::-1]), "b2 : l'énoncé ne cite les objets ni dans l'ordre ni dans l'ordre inverse")
V.ok(barres_ok("b2_corrige", [E2[n] for n in rang], 3.0 / E2[rang[-1]], 1.9), "b2 : barres à l'échelle")
mb3, Eb3 = MF.B3["m"], MF.B3["E"]
vb3 = math.sqrt(2 * Eb3 / mb3)
V.ok(f"${mill(mb3)}$ kg" in Q["b3"]["enonce"] and f"${mill(Eb3)}$ J" in Q["b3"]["enonce"], "b3 : données dans l'énoncé")
V.saisies(Q["b3"], vb3)
V.ok(dans_cours("$v^2 = \\dfrac{2 \\times E_c}{m}$"), "cours : v² = 2 Ec / m")
ref3 = [float(r.replace(",", ".")) for r in Q["b3"]["refusees"]]
V.ok(abs(ref3[0] - vb3 ** 2) < 1e-9 and abs(ref3[1] - Eb3 / mb3) < 1e-9 and abs(ref3[2] - math.sqrt(Eb3 / mb3)) < 0.05 and abs(ref3[3] - vb3 * 3.6) < 1e-9,
     "b3 : refusées, v², oubli du 2, racine de E/m, vitesse en km/h")
V.ok(f"\\sqrt{{{nb(vb3 ** 2)}}} = {nb(vb3)}$ m/s" in FIG["b3_corrige"] and 2000 <= mb3 <= 3500, "b3 : schéma ; réalisme, camionnette de 2,8 t à 54 km/h")
V.ok(dans_cours("les freins la **convertissent en énergie thermique**"), "cours : freins, cinétique → thermique")
V.vf(Q["b4"], True)
V.ok(f"text={MF.COUL['cinétique']},anchor=south]" in FIG["b4_corrige"] and f"text={MF.COUL['thermique']},anchor=south]" in FIG["b4_corrige"] and "{freins}" in FIG["b4_corrige"],
     "b4 : diagramme cinétique → freins → thermique")
mb5, vb5 = MF.B5["m"], MF.B5["vk"] / 3.6
Eb5 = ec(mb5, vb5)
V.ok(round(Eb5) == 405000 and abs(vb5 - 22.5) < 1e-9, "b5 : 22,5 m/s ; 405 000 J")
V.ok(dans_cours("freinage récupératif", "convertie en **déformation** de la carrosserie et en énergie thermique"), "cours : freinage récupératif ; choc")
c5b = Q["b5"]["choix"]
V.cle(Q["b5"], [f"${mill(Eb5)}$ J" in c5b[0], "disparu" in c5b[1] and False, "récupératif" in c5b[2], "thermique en énergie cinétique" in c5b[3] and False,
                "déformation" in c5b[4]])
V.ok(f"${mill(mb5)}$ kg" in Q["b5"]["enonce"] and f"${MF.B5['vk']}$ km/h" in Q["b5"]["enonce"] and f"${MF.B5['vk']}$ km/h" in FIG["b5_enonce"]
     and mill(mb5) in FIG["b5_enonce"] and "405" not in FIG["b5_enonce"], "b5 : l'énoncé montre la voiture, aucun résultat")
V.ok(f"= {mill(Eb5)}$ J" in FIG["b5_corrige"], "b5 : calcul du schéma")

# ================================================================== quiz 3
V.titre("Quiz 3 : distance d'arrêt et facteurs")
V.ok(dans_cours("le véhicule continue à la même vitesse", "$$d_R = v \\times t_R$$", "$$d_A = d_R + d_F$$"), "cours : réaction à vitesse constante ; d_R ; d_A")
V.cle(Q["c1"], [c == "Elle continue à la même vitesse." for c in Q["c1"]["choix"]])
V.ok(empile_ok("c1_corrige", -0.95, [20.0], 0.1) and empile_ok("c1_corrige", -0.95, [400 / 14], 0.1, x0=2.0), "c1 : réaction puis freinage, à l'échelle")
vc2, tr2 = MF.C2["vk"] / 3.6, MF.C2["tr"]
dR2 = vc2 * tr2
V.ok(f"${MF.C2['vk']}$ km/h" in Q["c2"]["enonce"] and f"${nb(tr2)}$ s" in Q["c2"]["enonce"], "c2 : données dans l'énoncé")
V.saisies(Q["c2"], dR2, tol=1e-9)
ref2 = [float(r.replace(",", ".")) for r in Q["c2"]["refusees"]]
V.ok(abs(ref2[0] - MF.C2["vk"] * tr2) < 1e-9 and abs(ref2[1] - vc2) < 1e-9 and abs(ref2[2] - vc2 / tr2) < 0.05, "c2 : refusées, km/h, oubli de t_R, division")
V.ok(f"= {nb(dR2)}$ m" in FIG["c2_corrige"] and 1.0 <= tr2 <= 2.0, "c2 : 45,5 m sur le schéma ; réalisme, temps de réaction d'un conducteur fatigué")
V.ok(dans_cours("la distance de freinage est proportionnelle au **carré de la vitesse**"), "cours : d_F proportionnelle à v²")
C3 = MF.C3
d2 = C3["d1"] * (C3["v2"] / C3["v1"]) ** 2
V.vf(Q["c3"], abs(d2 - C3["d1"] * C3["v2"] / C3["v1"]) < 1e-9)
V.ok(f"il lui faudra ${round(C3['d1'] * C3['v2'] / C3['v1'])}$ m pour freiner" in Q["c3"]["enonce"]
     and f"il lui faudra ${nb(d2)}$ m pour freiner" in Q["c3"]["explication"], "c3 : 30 m annoncés, 60 m calculés")
V.ok(f"${nb(d2)}$ m" in FIG["c3_corrige"] and "{?}" in FIG["c3_enonce"] and nb(d2) + "$" not in FIG["c3_enonce"], "c3 : l'énoncé montre « ? », la correction 60 m")
a_camion = (C3["v1"] / 3.6) ** 2 / (2 * C3["d1"])
V.ok(2.5 <= a_camion <= 5, f"réalisme : décélération du camion {a_camion:.1f} m/s²")
V.ok(dans_cours("Sur route mouillée, les pneus adhèrent moins bien : la distance de freinage augmente"), "cours : la pluie allonge le freinage")
V.cle(Q["c4"], [c.startswith("La distance de freinage") for c in Q["c4"]["choix"]])
v4 = MF.C4["v"]
V.ok(empile_ok("c4_corrige", 0.45, [v4, v4 * v4 / 14], 0.03, x0=2.3) and empile_ok("c4_corrige", -0.15, [v4, v4 * v4 / 10], 0.03, x0=2.3),
     "c4 : même réaction, freinage plus long sur route mouillée (à l'échelle)")
V.ok(dans_cours("et sur route mouillée $d_F \\approx \\dfrac{v^2}{10}$", "$$d_F \\approx \\dfrac{v^2}{14}$$"), "cours : d_F = v²/14 (sèche), v²/10 (mouillée)")
w1, w2 = MF.C5["v1k"] / 3.6, MF.C5["v2k"] / 3.6
dA1, dA2 = w1 + w1 ** 2 / 10, w2 + w2 ** 2 / 10
c5c = Q["c5"]["choix"]
V.cle(Q["c5"], ["seule sa distance de freinage" in c5c[0] and False, f"${nb(w1)}$ m" in c5c[1], "plus grande" in c5c[2] and w1 ** 2 / 14 > w1 ** 2 / 10,
                f"${nb(dA1)}$ m" in c5c[3], f"${MF.C5['v2k']}$ km/h" in c5c[4] and f"${nb(dA2)}$ m" in c5c[4]])
V.ok(abs(dA1 - 157.5) < 1e-9 and abs(dA2 - 120) < 1e-9 and f"${MF.C5['v1k']}$ km/h" in Q["c5"]["enonce"], "c5 : 157,5 m à 126 km/h ; 120 m à 108 km/h")
V.ok(empile_ok("c5_corrige", 0.3, [w1, w1 ** 2 / 10], 0.025, x0=1.6) and empile_ok("c5_corrige", -0.3, [w2, w2 ** 2 / 10], 0.025, x0=1.6), "c5 : barres à l'échelle")

# ================================================================== épreuve
V.titre("Épreuve : le minibus et le tracteur")
X = MF.X
m, v, ob = X["m"], X["v"], X["obst"]
V.ok(all(t in EXO["contexte"] for t in (f"${mill(m)}$ kg", f"${v}$ m/s", f"${ob}$ m", f"\\dfrac{{v^2}}{{{X['k_sec']}}}", f"\\dfrac{{v^2}}{{{X['k_mou']}}}", f"${X['lim']}$ km/h")),
     "contexte : masse, vitesse, distance du tracteur, d_F sèche et mouillée, limitation")
xa = 1.2
V.ok(f"({pos(xa)},-0.75) -- ({pos(xa + ob * MF.KX)},-0.75)" in FIG["x_contexte"] and f"${ob}$ m" in FIG["x_contexte"] and f"{{{X['lim']}}}" in FIG["x_contexte"],
     "contexte : 75 m à l'échelle, panneau 80")
a_sec, a_mou = v * v / (2 * v * v / X["k_sec"]), v * v / (2 * v * v / X["k_mou"])
V.ok(5 <= a_sec <= 8 and 3 <= a_mou <= 5.5 and 2500 <= m <= 3500, f"réalisme : minibus de {m} kg, décélérations {a_sec:g} et {a_mou:g} m/s²")
V.cle(Q["x1"], [c == "De sa masse et de sa vitesse." for c in Q["x1"]["choix"]])
E1, E2x = ec(m, v), ec(m, X["v2"])
V.ok(f"= {mill(E1)}$ J" in FIG["x1_corrige"] and mill(E1) in Q["x1"]["explication"], "x1 : 921 600 J sur le schéma et dans la correction")
V.vf(Q["x2"], v * 3.6 > X["lim"])
V.ok(f"= {nb(v * 3.6)}$ km/h" in FIG["x2_corrige"], "x2 : 86,4 km/h sur le schéma")
V.ok(E1 / E2x == 4 and X["v2"] * 2 == v, "x3 : vitesse divisée par 2, énergie divisée par 4")
V.cle(Q["x3"], [f"divisée par ${round(E1 / E2x)}$" in c and f"${mill(E2x)}$ J" in c for c in Q["x3"]["choix"]])
V.ok(f"${mill(E1 / 2)}$ J" in Q["x3"]["choix"][1] and f"${mill(E1 / 8)}$ J" in Q["x3"]["choix"][2], "x3 : distracteurs (÷ 2, ÷ 8)")
V.ok(barres_ok("x3_corrige", [E1, E2x], 3.6 / E1, 1.2), "x3 : barres à l'échelle")
V.cle(Q["x4"], [c == f"${mill(E1 - E2x)}$ J" for c in Q["x4"]["choix"]])
V.ok({c for c in Q["x4"]["choix"][1:]} == {f"${mill(E2x)}$ J", f"${mill(E1 / 2)}$ J", f"${mill(E1)}$ J"}, "x4 : distracteurs (énergie restante, moitié, énergie de départ)")
V.ok(barres_ok("x4_corrige", [E1, E2x, E1 - E2x], 3.6 / E1, 1.2), "x4 : barres à l'échelle (avant = après + freins)")
dR, dF = v * X["tr"], v * v / X["k_sec"]
V.saisies(Q["x5"], dR + dF)
V.ok([int(r) for r in Q["x5"]["refusees"]] == [dF, dR, dR + v / X["k_sec"]], "x5 : refusées, oubli de d_R, oubli de d_F, oubli du carré")
V.ok(empile_ok("x5_corrige", 0.0, [dR, dF], 0.06) and f"({pos(ob * 0.06)},-0.350) -- ({pos(ob * 0.06)},0.500)" in FIG["x5_corrige"], "x5 : barre et tracteur à l'échelle")
c6 = Q["x6"]["choix"]
v6 = X["v2"]
dA6 = v6 * X["tr"] + v6 * v6 / X["k_sec"]
V.cle(Q["x6"], [f"${nb(ob - dR - dF)}$ m avant" in c6[0] and ob > dR + dF, f"${nb(dR)}$ m sans ralentir" in c6[1],
                f"freinage serait de ${nb(2 * v6)}$ m" in c6[2] and v6 * v6 / X["k_sec"] == 2 * v6, f"arrêt serait de ${nb(dA6)}$ m" in c6[3],
                "ne dépend que de la vitesse" in c6[4] and X["k_sec"] == X["k_mou"]])
V.ok(empile_ok("x6_corrige", 0.4, [dR, dF], 0.06, x0=1.1) and empile_ok("x6_corrige", -0.2, [v6, v6 * v6 / X["k_sec"]], 0.06, x0=1.1), "x6 : barres à l'échelle")
dR7, dF7 = v * X["tr_tel"], v * v / X["k_mou"]
V.saisies(Q["x7"], dR7 + dF7)
V.ok([int(r) for r in Q["x7"]["refusees"]] == [dR + dF7, dF7, dR7] and dR + dF7 == dR7 + dF,
     "x7 : refusées, pluie seule (= téléphone seul), freinage seul, réaction seule")
V.ok(empile_ok("x7_corrige", 0.0, [dR7, dF7], 0.045) and dR7 + dF7 > ob, "x7 : barre à l'échelle, plus longue que 75 m")
dA = {w: w * X["tr"] + w * w / X["k_mou"] for w in X["choix8"]}
best = max(w for w in X["choix8"] if dA[w] < ob)
V.cle(Q["x8"], [c == f"${best}$ m/s" for c in Q["x8"]["choix"]])
V.ok(all(f"{nb(w)} + {nb(w * w / X['k_mou'])} = {nb(dA[w])}" in FIG["x8_corrige"] for w in X["choix8"]) and best == 20, "x8 : tableau des distances d'arrêt")

V.fin()
