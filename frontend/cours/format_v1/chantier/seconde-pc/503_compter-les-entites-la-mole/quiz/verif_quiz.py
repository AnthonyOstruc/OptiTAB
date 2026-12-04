# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Compter les entités : la mole » (physique-chimie Seconde, notion 503).

Masses des atomes comparées à celles du cours (figures du cours, MASSES) ; masses des entités recalculées atome par
atome ; N = m / m_entité, n = N / N_A, m = n × N_A × m_entité et masses d'une mole recalculées et comparées aux
valeurs écrites (énoncés, choix, corrigés, schémas) ; clés des qcm, vrai-faux et cases à cocher recalculées ;
programmes Python des énoncés exécutés et leurs affichages comparés aux affirmations ; erreurs fréquentes chiffrées ;
énoncés sans vert ; données absentes du cours, des exercices et de la fiche.

    python verif_quiz.py
"""
import contextlib
import importlib.util
import io
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402
import quiz_verif_commun  # noqa: E402

quiz_verif_commun.VERTS += ("legV", "flV")  # notes et flèches vertes de ce chapitre

V = Verif(__file__)
Q, FIG, POINTS, MF = V.Q, V.FIG, V.FIGM.POINTS, V.FIGM.M
EXO = V.QUIZ["quiz"][3]
NA = 6.02e23
DOSSIER = Path(__file__).resolve().parents[1]
SOURCES = "".join((DOSSIER / n).read_text(encoding="utf-8") for n in ("cours_505.txt", "exercices.txt", "fiche_443.txt"))

_spec = importlib.util.spec_from_file_location("cours503", DOSSIER / "figures" / "figures.py")
_cours = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_cours)

# masses des atomes du quiz (indépendantes du module des figures, relues ensuite)
M = {"H": 1.67e-27, "He": 6.65e-27, "C": 1.99e-26, "N": 2.33e-26, "O": 2.66e-26, "Ne": 3.35e-26, "Mg": 4.04e-26,
     "Al": 4.48e-26, "Si": 4.66e-26, "S": 5.32e-26, "Ar": 6.63e-26, "Ti": 7.95e-26, "Zn": 1.09e-25, "Ag": 1.79e-25,
     "Pb": 3.44e-25}
U = 1.66054e-27   # unité de masse atomique (kg), pour contrôler les masses ajoutées
MASSE_ATOMIQUE = {"He": 4.0026, "Ne": 20.180, "Mg": 24.305, "Si": 28.086, "Ar": 39.948, "Ti": 47.867, "Zn": 65.38,
                  "Ag": 107.87, "Pb": 207.2}


def m_ent(formule):
    return sum(k * M[el] for el, k in formule.items())


def sci(v, ch=3):
    e = 0
    while abs(v) >= 10:
        v /= 10
        e += 1
    while abs(v) < 1:
        v *= 10
        e -= 1
    return f"{v:.{ch - 1}f}".replace(".", "{,}") + f" \\times 10^{{{e}}}"


def dec(v, nd):
    return f"{v:.{nd}f}".replace(".", "{,}")


def proche(a, b, rel=1e-9):
    return abs(a - b) <= rel * max(abs(a), abs(b))


def programme(enonce):
    return re.search(r"```python\n(.*?)```", enonce, re.S).group(1)


def executer(code):
    sortie = io.StringIO()
    with contextlib.redirect_stdout(sortie):
        exec(code, {})
    return sortie.getvalue().split("\n")[:-1]


def ecrit(q, *morceaux):
    texte = q["enonce"] + q.get("explication", "") + "".join(q.get("choix", []))
    return all(m in texte for m in morceaux)


V.titre("Structure")
V.structure()
V.ok([b["parties"] for b in V.QUIZ["quiz"][:3]] == [V.QUIZ["parties"][0:2], V.QUIZ["parties"][2:4], V.QUIZ["parties"][4:6]],
     "quiz 1 : parties I-II ; quiz 2 : III-IV ; quiz 3 : V-VI")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(all("::: attention Erreur fréquente" in q["explication"] and re.search(r"^1\. \*\*.*\n2\. \*\*.*\n3\. \*\*", q["explication"], re.M)
         for q in V.QUESTIONS), "chaque correction : 3 étapes numérotées, un résultat et une erreur fréquente")
V.ok(all("(figure)" in q["explication"] for q in V.QUESTIONS), "chaque correction renvoie à son schéma « (figure) »")
V.ok(all(q.get("figure_corrige") for q in V.QUESTIONS), "un schéma dans chaque correction")
for q in V.QUESTIONS:
    for bloc in re.findall(r"```python\n(.*?)```", q["enonce"], re.S):
        V.ok(max(len(l) for l in bloc.split("\n")) <= 36, f"{q['id']} : lignes de code de 36 caractères au plus (téléphone)")

V.titre("Données")
V.ok(all(MF[el] == v for el, v in M.items()) and len(MF) == len(M), "masses des atomes : figures = vérification")
V.ok(all(M[el] == _cours.MASSES[el] for el in _cours.MASSES if el in M), "masses des atomes communes avec le cours identiques")
V.ok(_cours.NA == NA == V.FIGM.NA, "N_A = 6,02e23 partout")
for el, a in MASSE_ATOMIQUE.items():
    V.ok(f"{a * U:.2e}" == f"{M[el]:.2e}", f"masse d'un atome {el} : {M[el]:.3g} kg = {a} × 1,66e-27 kg arrondi à 3 chiffres")
V.ok(V.FIGM.ELECTRON == 9.11e-31, "masse de l'électron 9,11e-31 kg")
for mot in ("SO}_2", "magnésium", "vitamine", "caféine", "protoxyde", "zinc", "argent", "titane", "néon", "plomb", "silicium",
            "briquet", "butane", "propane", "diazote", "dihydrogène", "argon", "hélium",
            "9{,}03", "4{,}36", "0{,}0664", "0{,}15$ mol", "250$ mg", "80$ mg", "18{,}40", "15{,}50", "2{,}90", "0{,}12$ mol", "1{,}50$ g"):
    V.ok(mot not in SOURCES, f"donnée « {mot} » absente du cours, des exercices et de la fiche")

V.ok(not re.search(r"(?<![mM])éthane|C\}_2\\text\{H\}_6(?!\\text)", SOURCES), "éthane C2H6 absent des sources (l'éthanol C2H6O y figure)")

V.titre("Quiz 1 : masse d'une entité, nombre d'entités")
mSO2 = m_ent({"S": 1, "O": 2})
V.ok(proche(POINTS["a1"]["m"], mSO2) and sci(mSO2) in Q["a1"]["choix"][0] and sci(mSO2) in FIG["a1_corrige"], f"a1 : m(SO2) = {mSO2:.4g} kg")
cand = [mSO2, M["S"] + M["O"], 2 * M["S"] + M["O"], mSO2 / 10]
V.ok([sci(c) for c in cand] == [re.search(r"\$(.*)\$", c).group(1) for c in Q["a1"]["choix"]],
     "a1 : choix = bonne masse, un seul O, S2O, puissance de dix décalée")
V.cle(Q["a1"], [abs(c - mSO2) < 1e-30 for c in cand])
perdu = 2 * 9.11e-31
V.vf(Q["a2"], perdu / M["Mg"] > 0.01)
V.ok(ecrit(Q["a2"], sci(perdu), "4{,}5 \\times 10^{-5}", "0{,}0045") and abs(perdu / M["Mg"] - 4.5e-5) < 0.05e-5
     and proche(POINTS["a2"]["perdu"], perdu), f"a2 : masse perdue {perdu:.3g} kg, rapport {perdu / M['Mg']:.2e}")
N3 = 1.50e-3 / M["Mg"]
V.saisies(Q["a3"], N3 / 1e22, Q["a3"]["tolerance"])
V.ok(sci(N3) in FIG["a3_corrige"] and ecrit(Q["a3"], sci(N3), sci(M["Mg"] / 1.50e-3)), f"a3 : N = {N3:.4g} ; erreur inverse {M['Mg'] / 1.50e-3:.3g}")
N4 = [2.0e-3 / M[el] for el in ("He", "Mg", "Ti", "Ag")]
V.ok([sci(v, 2) for v in N4] == [re.search(r"\$(.*)\$", d).group(1) for d in Q["a4"]["droite"]], f"a4 : appariements {[f'{v:.3g}' for v in N4]}")
V.ok(len({sci(v, 2) for v in N4}) == 4 and all(sci(v, 2) in FIG["a4_corrige"] for v in N4), "a4 : quatre valeurs distinctes, reprises dans le schéma")
VC = {"C": 6, "H": 8, "O": 6}
mVC, NVC = m_ent(VC), 2.50e-4 / m_ent(VC)
V.ok(sci(mVC) == "2{,}92 \\times 10^{-25}" and sci(NVC) == "8{,}55 \\times 10^{20}" and proche(POINTS["a5"]["N"], NVC),
     f"a5 : m = {mVC:.4g} kg ; N = {NVC:.4g}")
V.cle(Q["a5"], [sum(VC.values()) == 20, sci(mVC) in Q["a5"]["choix"][1], False, sci(NVC) in Q["a5"]["choix"][3],
                8 * M["H"] / mVC > 0.5])
V.ok(8 * M["H"] / mVC < 0.05 and ecrit(Q["a5"], "moins de $5\\,\\%$"), f"a5 : part de l'hydrogène {8 * M['H'] / mVC:.1%}")

V.titre("Quiz 2 : la mole, masse et quantité de matière")
n1 = 9.03e23 / NA
cand = [n1, NA / 9.03e23, 9.03e23 * NA, 9.03e23]
V.ok(Q["b1"]["choix"][0] == f"${dec(n1, 2)}$ mol" and Q["b1"]["choix"][1] == f"${dec(cand[1], 3)}$ mol"
     and sci(cand[2]) in Q["b1"]["choix"][2], f"b1 : n = {n1:.4g} mol ; inverse {cand[1]:.3g} ; produit {cand[2]:.3g}")
V.cle(Q["b1"], [abs(c - 1.5) < 1e-9 for c in cand])
V.vf(Q["b2"], 2 * NA == NA)
V.ok(ecrit(Q["b2"], sci(2 * NA)) and sci(2 * NA) in FIG["b2_corrige"], "b2 : 2 mol d'atomes N, 1,20e24 atomes")
N3b = 4.36e-3 / M["Zn"]
n3b = N3b / NA
V.saisies(Q["b3"], n3b, Q["b3"]["tolerance"])
V.ok(ecrit(Q["b3"], sci(N3b), sci(n3b), dec(n3b * 1000, 1)) and sci(n3b) in FIG["b3_corrige"], f"b3 : N = {N3b:.4g} ; n = {n3b:.4g} mol ; sans conversion {n3b * 1000:.3g}")
N4b = 0.15 * NA
m4b = N4b * M["Ag"]
V.ok(ecrit(Q["b4"], sci(N4b), sci(m4b), f"${round(m4b * 1000)}$ g", sci(0.15 * M["Ag"], 2)) and sci(m4b) in FIG["b4_corrige"],
     f"b4 : N = {N4b:.4g} ; m = {m4b:.4g} kg ; sans N_A {0.15 * M['Ag']:.2g} kg")
V.ok([e.split(" ")[0] for e in Q["b4"]["etapes"]] == ["Relever", "Calculer", "Calculer", "Convertir", "Contrôler"]
     and "N = n \\times N_A" in Q["b4"]["etapes"][1] and "m = N \\times" in Q["b4"]["etapes"][2], "b4 : ordre relever, N, m (kg), conversion, contrôle")
CAF = {"C": 8, "H": 10, "N": 4, "O": 2}
mcaf, meau = m_ent(CAF), m_ent({"H": 2, "O": 1})
N5, = (8.0e-5 / 3.22e-25,)
V.ok(sci(mcaf) == "3{,}22 \\times 10^{-25}" and sci(meau) == "2{,}99 \\times 10^{-26}" and ecrit(Q["b5"], sci(mcaf), sci(meau)),
     f"b5 : masses données recalculées (caféine {mcaf:.4g}, eau {meau:.4g} kg)")
V.ok(sci(N5, 2) == "2{,}5 \\times 10^{20}" and sci(N5 / NA, 2) == "4{,}1 \\times 10^{-4}" and round(3.22e-25 / 2.99e-26) == 11,
     f"b5 : N = {N5:.3g} ; n = {N5 / NA:.3g} mol ; rapport eau {3.22e-25 / 2.99e-26:.2f}")
V.cle(Q["b5"], [sum(CAF.values()) == 24, 80e-6 == 8.0e-2, sci(N5 / NA, 2) in Q["b5"]["choix"][2], 80e-6 / meau < 80e-6 / mcaf, CAF["N"] == 4])

V.titre("Quiz 3 : masse d'une mole et Python")
m1 = NA * M["Ne"]
cand = [m1 * 1000, m1, M["Ne"], M["Ne"] / NA]
V.ok(Q["c1"]["choix"][0] == f"${dec(m1 * 1000, 1)}$ g" and sci(m1) in Q["c1"]["choix"][1] and sci(M["Ne"] / NA) in Q["c1"]["choix"][3],
     f"c1 : une mole de néon {m1 * 1000:.4g} g ; erreurs {m1:.3g} et {M['Ne'] / NA:.3g}")
V.cle(Q["c1"], [abs(c - 20.2) < 0.05 for c in cand])
mPb, mAl = NA * M["Pb"] * 1000, NA * M["Al"] * 1000
V.vf(Q["c2"], False)
V.ok(f"${round(mPb)}$ g" in Q["c2"]["enonce"] and f"${dec(mAl, 1)}$ g" in Q["c2"]["enonce"] and round(M["Pb"] / M["Al"]) == 8,
     f"c2 : une mole de plomb {mPb:.4g} g, d'aluminium {mAl:.4g} g, rapport {M['Pb'] / M['Al']:.2f}")
ET = {"C": 2, "H": 6}
m3 = NA * m_ent(ET) * 1000
V.saisies(Q["c3"], m3, Q["c3"]["tolerance"])
err = [NA * (2 * M["C"] + M["H"]) * 1000, NA * 2 * M["C"] * 1000, NA * (2 * M["C"] + 6 * 1.67e-26) * 1000]
V.ok([dec(e, 1) for e in err] == ["25{,}0", "24{,}0", "84{,}3"] and all(r.replace(",", "{,}") in [dec(e, 1) for e in err] or r == "0,030"
                                                                       for r in Q["c3"]["refusees"]),
     f"c3 : une mole d'éthane {m3:.4g} g ; refusées = un seul H, carbone seul, H × 10, kg")
V.ok(ecrit(Q["c3"], sci(m_ent(ET)), dec(err[0], 1)) and dec(m3, 1) in FIG["c3_corrige"], "c3 : calcul écrit et repris dans le schéma")
mm = [NA * m_ent(c) * 1000 for c in ({"H": 2}, {"He": 1}, {"N": 2}, {"Ar": 1})]
V.ok([dec(mm[0], 2), dec(mm[1], 2), dec(mm[2], 1), dec(mm[3], 1)] == [re.search(r"\$(.*)\$", d).group(1) for d in Q["c4"]["droite"]],
     f"c4 : appariements {[f'{v:.4g}' for v in mm]}")
V.ok(ecrit(Q["c4"], dec(mm[0] / 2, 2), dec(mm[2] / 2, 1)), "c4 : erreur fréquente chiffrée (1,01 g et 14,0 g)")
out5 = executer(programme(Q["c5"]["enonce"]))
V.ok(out5 == ["0.5 14.0", "1 28.1", "2 56.1"] and out5 == POINTS["c5"]["lignes"], f"c5 : affichage exécuté {out5}")
V.cle(Q["c5"], ["N = n * NA" in programme(Q["c5"]["enonce"]) and "m = N * m_atome" in programme(Q["c5"]["enonce"]),
                "`0.5 14.0`" in Q["c5"]["choix"][1] and "0.5 14.0" in out5, False,
                "1 28.1" in out5 and "2 56.1" in out5 and abs(56.1 - 2 * 28.05) < 0.1, False])

V.titre("Épreuve : le gaz d'un briquet")
BU = {"C": 4, "H": 10}
mbu = m_ent(BU)
V.ok(sci(mbu) == "9{,}63 \\times 10^{-26}" and proche(POINTS["x2"]["m"], mbu), f"x2 : m(C4H10) = {mbu:.4g} kg")
V.cle(Q["x1"], [sum(BU.values()) == 14 and "$14$" in Q["x1"]["choix"][0], False, False, False])
V.vf(Q["x2"], sci(mbu) in Q["x2"]["enonce"])
ml = (18.40 - 15.50) * 1e-3
N = ml / mbu
V.saisies(Q["x3"], N / 1e22, Q["x3"]["tolerance"])
V.ok({r.replace(",", ".") for r in Q["x3"]["refusees"]} >= {f"{18.40e-3 / mbu / 1e23:.2f}", f"{15.50e-3 / mbu / 1e23:.2f}", f"{mbu / ml * 1e23:.2f}"},
     "x3 : refusées = masse avant, masse après, division inversée")
n = N / NA
vals = [sci(N), sci(n), dec(4 * n, 3), dec(10 * n, 3)]
V.ok(all(v in d for v, d in zip(vals, Q["x4"]["droite"])) and all(v in FIG["x4_corrige"] for v in vals), f"x4 : N = {N:.4g} ; n = {n:.4g} ; n(C) = {4 * n:.4g} ; n(H) = {10 * n:.4g}")
m5 = 0.12 * NA * mbu
V.saisies(Q["x5"], m5 * 1000, Q["x5"]["tolerance"])
V.ok(ecrit(Q["x5"], sci(0.12 * NA), sci(m5)) and dec(m5 * 1000, 1) == "7{,}0", f"x5 : m = {m5 * 1000:.4g} g")
Mp, Mb = NA * m_ent({"C": 3, "H": 8}) * 1000, NA * mbu * 1000
V.ok(dec(Mp, 1) == "44{,}0" and dec(Mb, 1) == "58{,}0" and ecrit(Q["x6"], "44{,}0", "58{,}0"), f"x6 : une mole de propane {Mp:.4g} g, de butane {Mb:.4g} g")
V.ok(ecrit(Q["x6"], dec(2.90 / 44.0, 4), dec(2.90 / 58.0, 4)) and dec(2.90 / 44.0, 4) in FIG["x6_corrige"], "x6 : 0,0659 mol contre 0,0500 mol")
V.cle(Q["x6"], [2.90 / 44.0 > 2.90 / 58.0, 2.90 / 58.0 > 2.90 / 44.0, False, False])
pc = 4 * M["C"] / mbu
V.ok(round(pc * 100) == 83 and abs(2.90 / Mb - n) < 1e-4, f"x7 : part du carbone {pc:.1%} ; 2,90 / 58,0 = {2.90 / Mb:.4f} mol (= n)")
V.cle(Q["x7"], [dec(Mb, 1) in Q["x7"]["choix"][0], Mb == 14, abs(2.90 / 58.0 - 0.05) < 1e-9, False, round(pc * 100) == 83])
code8 = programme(EXO["questions"][7]["enonce"])
out8 = executer(code8)
V.ok(out8 == ["18.4 0.0", "17.24 0.02", "15.5 0.05"] and out8 == POINTS["x8"]["lignes"], f"x8 : affichage exécuté {out8}")
sans = executer(code8.replace(" / 1000", ""))
V.ok(all(float(b.split()[1]) > 999 * float(a.split()[1]) for a, b in zip(out8[1:], sans[1:])), f"x8 : sans / 1000, valeurs 1 000 fois plus grandes {sans}")
V.cle(Q["x8"], ["/ 1000" in code8, len(out8) == 3, "15.5 0.05" in out8, False, False])

V.titre("Résultats cités par leur contenu")
for q in V.QUESTIONS:
    if q["type"] == "multi":
        res = re.search(r"::: resultat\n(.*?)\n:::", q["explication"], re.S).group(1)
        V.ok(res.startswith("Vraies : ") and res.count(" ; ") == len(q["bonnes"]) - 1, f"{q['id']} : résultat « Vraies : … » ({len(q['bonnes'])} éléments)")

V.fin()
