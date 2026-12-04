# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Modéliser une action par une force » (physique-chimie Seconde, notion 509).

Forces gravitationnelles recalculées (Titan, Jupiter-Europe, Vénus) et réponses refusées expliquées ; poids, masses et
longueurs de flèches recalculés ; longueurs relues sur les schémas (POINTS) ; programmes Python exécutés et affichages
comparés aux affirmations ; énoncés sans vert ; données absentes du cours, des exercices et de la fiche.

    python verif_quiz.py
"""
import contextlib
import io
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402
import quiz_verif_commun  # noqa: E402

quiz_verif_commun.VERTS += ("legV", "flV", "fT", "coteV")  # notes, flèches de calcul et forces des fils en vert (corrigés)

V = Verif(__file__)
Q, FIG, POINTS, MF = V.Q, V.FIG, V.FIGM.POINTS, V.FIGM
EXO = V.QUIZ["quiz"][3]
DOSSIER = Path(__file__).resolve().parents[1]
SOURCES = "".join((DOSSIER / n).read_text(encoding="utf-8") for n in ("cours_511.txt", "exercices.txt", "fiche_449.txt"))
G = 6.67e-11


def programme(enonce):
    return re.search(r"```python\n(.*?)```", enonce, re.S).group(1)


def executer(code):
    sortie = io.StringIO()
    with contextlib.redirect_stdout(sortie):
        exec(code, {})
    return sortie.getvalue().split("\n")[:-1]


def ecrit(q, *morceaux):
    texte = q["enonce"] + q.get("explication", "") + "".join(q.get("choix", [])) + "".join(q.get("etapes", []))
    return all(m in texte for m in morceaux)


def sci(t):
    """« 1,6×10^9 » → 1.6e9."""
    t = t.replace(",", ".")
    if "×10^" in t:
        a, b = t.split("×10^")
        return float(a) * 10 ** int(b)
    return float(t)


V.titre("Structure")
V.structure()
P = V.QUIZ["parties"]
V.ok([b["parties"] for b in V.QUIZ["quiz"][:3]] == [P[0:2], P[2:4], P[4:6]], "quiz 1 : parties I-II ; quiz 2 : III-IV ; quiz 3 : V-VI")
V.ok(all({q["partie"] for q in b["questions"]} == set(b["parties"]) for b in V.QUIZ["quiz"][:3]), "chaque quiz couvre ses deux parties")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(set(EXO["parties"]) == set(P) and {q["partie"] for q in EXO["questions"]} == set(P), "épreuve : les six parties du cours")
cours = (DOSSIER / "cours_511.txt").read_text(encoding="utf-8")
V.ok(all(f". {p}" in cours for p in P) and len(P) == 6, "parties = titres des six sections du cours")
V.ok(all("::: attention Erreur fréquente" in q["explication"] and re.search(r"^1\. \*\*.*\n2\. \*\*.*\n3\. \*\*", q["explication"], re.M)
         for q in V.QUESTIONS), "chaque correction : 3 étapes numérotées, un résultat et une erreur fréquente")
V.ok(all("(figure)" in q["explication"] for q in V.QUESTIONS), "chaque correction renvoie à son schéma « (figure) »")
for q in V.QUESTIONS:
    for bloc in re.findall(r"```python\n(.*?)```", q["enonce"], re.S):
        V.ok(max(len(l) for l in bloc.split("\n")) <= 36, f"{q['id']} : lignes de code de 36 caractères au plus (téléphone)")

V.titre("Données")
for mot in ("boussole", "fléchette", "remorqueur", "chien", "laisse", "voile", "parachutiste", "peigne", "barque", "amarre", "Vénus",
            "Europe", "Jupiter", "marteau", "clou", "valise", "pot de fleurs", "pommes de terre", "enceinte", "lustre", "Titan", "sonde",
            "suspente", "Saturne", "étagère", "câble", "9\\,000", "2\\,000", "34{,}3", "23$ kg", "4{,}80", "6{,}71", "1{,}90", "4{,}87",
            "6\\,050", "1\\,200", "450", "1{,}35", "2{,}57", "613", "1{,}36", "3{,}0$ kg", "$30$ N", "pour $10$ N", "{30}{10}", "pour $200$ N"):
    V.ok(mot not in SOURCES, f"donnée « {mot} » absente du cours, des exercices et de la fiche")

V.titre("Épreuve : une sonde se pose sur Titan")
M_TI, R_TI, m_so = 1.35e23, 2.57e6, 450
F = G * M_TI * m_so / R_TI ** 2
g_ti = F / m_so
ctx = EXO["contexte"]
V.ok(all(t in ctx for t in ("$450$ kg", "6{,}67 \\times 10^{-11}", "1{,}35 \\times 10^{23}", "2{,}57 \\times 10^{6}", "9{,}8$ N/kg")),
     "contexte : masse, G, masse et rayon de Titan, g terrestre")
V.ok((MF.M_TI, MF.R_TI, MF.M_SO) == (M_TI, R_TI, m_so) and abs(POINTS["ex"]["F"] - F) < 1e-9, f"figures : mêmes données ; F = {F:.2f} N")
V.cle(Q["x1"], [c == "l'attraction de Titan" for c in Q["x1"]["choix"]])
V.vf(Q["x2"], False)
V.ok(abs(POINTS["x2"]["L"] - F / 200) < 1e-9 and abs(POINTS["x2"]["L"] - 3.07) < 0.01, f"x2 : flèche du poids {POINTS['x2']['L']:.3f} cm (1 cm pour 200 N)")
V.saisies(Q["x3"], F, Q["x3"]["tolerance"])
V.ok(round(F) == 613 and abs(R_TI ** 2 - 6.60e12) < 0.01e12 and ecrit(Q["x3"], "6{,}60 \\times 10^{12}", "613"), f"x3 : R² ≈ 6,60e12 ; F ≈ {F:.1f} N")
refus3 = [sci(r) for r in Q["x3"]["refusees"]]
V.ok(abs(refus3[0] - G * M_TI * m_so / R_TI) / refus3[0] < 0.02 and refus3[1] == m_so * 9.8 and abs(refus3[2] - g_ti) < 0.01,
     "x3 : refusés 1,6e9 (sans carré), 4 410 (poids sur Terre), 1,36 (g)")
V.saisies(Q["x4"], g_ti, Q["x4"]["tolerance"])
V.ok(round(g_ti, 2) == 1.36 and round(9.8 / g_ti) == 7 and round(m_so / 613, 2) == 0.73 and abs(POINTS["ex"]["g"] - g_ti) < 1e-12,
     f"x4 : g = {g_ti:.4f} N/kg ; 9,8 / g ≈ 7 ; 450 / 613 ≈ 0,73 refusé")
V.cle(Q["x5"], ["centre de Titan" in c and "vers la sonde" in c and "613" in c for c in Q["x5"]["choix"]])
V.ok(abs(POINTS["x5"] - F / 400) < 1e-9, f"x5 : flèches de {POINTS['x5']:.2f} cm (1 cm pour 400 N), même longueur des deux côtés")
V.ok(abs(POINTS["x6"] - F / 200) < 1e-9 and round(F / 200, 1) == 3.1, f"x6 : flèches P et R de {POINTS['x6']:.3f} cm ≈ 3,1 cm")
V.cle(Q["x6"], [True, round(F) == 613, False, round(F / 200, 1) == 3.1, False])
x7 = POINTS["x7"]
V.ok(abs(x7["altitude_R"] - F / 4) < 1e-9 and abs(x7["double"] - 2 * F) < 1e-9 and ecrit(Q["x7"], "2^2 = 4"),
     f"x7 : altitude R → {x7['altitude_R']:.1f} N (÷ 4) ; 900 kg → {x7['double']:.1f} N (× 2)")
V.cle(Q["x7"], [abs(x7["altitude_R"] - F / 4) < 1e-9, False, abs(x7["double"] - 2 * F) < 1e-9, False, True])
code8 = programme(Q["x8"]["enonce"])
out8 = executer(code8)
V.ok(out8 == ["450 613.5", "900 1227.0"], f"x8 : affichage exécuté {out8}")
V.ok("M, R = 1.35e23, 2.57e6" in code8 and "G = 6.67e-11" in code8, "x8 : données du programme = données du contexte")
g_sans_carre = G * M_TI / R_TI
V.ok(abs(g_sans_carre - 3.5e6) < 0.05e6 and ecrit(Q["x8"], "3{,}5 \\times 10^{6}"), f"x8 : sans le carré, {g_sans_carre:.3g} (écrit 3,5e6)")
V.cle(Q["x8"], [code8.index("g = G") < code8.index("for m"), out8[0] == "450 613.5",
                abs(float(out8[1].split()[1]) - 2 * float(out8[0].split()[1])) < 1e-9, False, False])

V.titre("Quiz 1 : actions mécaniques et forces")
V.cle(Q["a1"], [c == "une action à distance" for c in Q["a1"]["choix"]])
V.vf(Q["a2"], False)
V.saisies(Q["a3"], 9000 / 2000, Q["a3"]["tolerance"])
V.ok(POINTS["a3"]["L"] == 4.5 and POINTS["a3"]["cable"] > 4.5 and round(2000 / 9000, 2) == 0.22 and 9000 / 2000 * 10 == 45,
     f"a3 : 9 000 / 2 000 = 4,5 cm ; câble dessiné {POINTS['a3']['cable']:.2f} cm ; refusés 0,22 et 45")
attendu4 = {"voile": "le vent : action de contact", "parachutiste": "la Terre : action à distance", "cheveux": "un peigne frotté : action à distance",
            "barque": "son amarre : action de contact"}
V.ok(all(attendu4[next(k for k in attendu4 if k in g)] == d for g, d in zip(Q["a4"]["gauche"], Q["a4"]["droite"])), "a4 : paires voile, parachutiste, cheveux, barque")
V.ok(POINTS["a5"]["L"] == 3.0 and POINTS["a5"]["laisse"] > 3.2 and MF.F5 == 30 and MF.ECH5b == 10 and ecrit(Q["a5"], "$30$ N", "pour $10$ N", "{30}{10}"),
     f"a5 : 30 / 10 = 3,0 cm, flèche plus courte que la laisse ({POINTS['a5']['laisse']:.2f} cm)")
V.cle(Q["a5"], [True, True, "laisse/chien" in Q["a5"]["choix"][2], POINTS["a5"]["L"] == 3.0, False])

V.titre("Quiz 2 : actions réciproques et gravitation")
V.cle(Q["b1"], ["vers le haut, de même norme" in c for c in Q["b1"]["choix"]])
V.vf(Q["b2"], False)
V.ok(ecrit(Q["b2"], "3^2 = 9") or ecrit(Q["b2"], "9"), "b2 : distance × 3 → force ÷ 9")
F_JE = G * 1.90e27 * 4.80e22 / 6.71e8 ** 2
V.saisies(Q["b3"], F_JE, Q["b3"]["tolerance"])
r3 = [sci(r) for r in Q["b3"]["refusees"]]
V.ok(abs(POINTS["b3"] - F_JE) < 1e12 and abs(r3[0] / (F_JE * 6.71e8) - 1) < 0.01 and abs(r3[1] / (F_JE / G) - 1) < 0.02 and abs(r3[2] / (F_JE * 1e6) - 1) < 0.04,
     f"b3 : F = {F_JE:.4g} N ; refusés sans carré, sans G, distance en km")
d = 6050e3 + 250e3
F_VE = G * 4.87e24 * 1200 / d ** 2
et = Q["b4"]["etapes"]
V.ok(abs(POINTS["b4"] - F_VE) < 1e-6 and round(d ** 2 / 1e13, 2) == 3.97 and round(F_VE / 1e3, 1) == 9.8
     and ["6\\,300$ km" in et[0], "6{,}30 \\times 10^{6}$ m" in et[1], "3{,}97 \\times 10^{13}" in et[2], "9{,}8 \\times 10^{3}$ N" in et[3]] == [True] * 4,
     f"b4 : d = 6 300 km ; d² ≈ 3,97e13 m² ; F ≈ {F_VE:.0f} N ; chaque étape utilise la précédente")
V.cle(Q["b5"], [True, True, False, False, True])

V.titre("Quiz 3 : poids, support et fil")
V.cle(Q["c1"], [c == "$225$ N" for c in Q["c1"]["choix"]])
V.ok(round(23 * 9.8) == 225, "c1 : 23 × 9,8 ≈ 225 N")
V.vf(Q["c2"], False)
c2 = POINTS["c2"]
V.ok(abs(c2["L"] - 3.0 * 9.8 / 25) < 1e-9 and c2["A"][1] + c2["L"] < c2["plafond"] - 0.3, f"c2 : flèches de {c2['L']:.2f} cm (1 cm pour 25 N), sous le plafond")
V.saisies(Q["c3"], 34.3 / 9.8, Q["c3"]["tolerance"])
V.ok(round(34.3 * 9.8) == 336 and round(9.8 / 34.3, 2) == 0.29, "c3 : 34,3 / 9,8 = 3,5 kg ; refusés 336 (× au lieu de ÷), 0,29 (inverse), 34,3")
V.ok(["centre de gravité" in d and "bas" in d for d in Q["c4"]["droite"]][0] and "vers le haut" in Q["c4"]["droite"][1]
     and "câble" in Q["c4"]["droite"][2] and "étagère" in Q["c4"]["droite"][3] and "enceinte sur l'étagère" in Q["c4"]["gauche"][3],
     "c4 : poids → G ; étagère → vers le haut ; câble → point d'attache ; réciproque → sur l'étagère")
code5 = programme(Q["c5"]["enonce"])
out5 = executer(code5)
V.ok(out5 == ["0.5 4.9 1.0", "3.0 29.4 5.9", "4.5 44.1 8.8"] and [tuple(float(x) for x in o.split()) for o in out5] == POINTS["c5"],
     f"c5 : affichage exécuté {out5} = tableau du corrigé")
V.cle(Q["c5"], [out5[0] == "0.5 4.9 1.0", "ech = 5" in code5, False, out5[1].split()[2] == "5.9", False])

V.titre("Résultats cités par leur contenu")
for q in V.QUESTIONS:
    if q["type"] == "multi":
        res = re.search(r"::: resultat\n(.*?)\n:::", q["explication"], re.S).group(1)
        V.ok(res.startswith("Vraies : ") and res.count(" ; ") == len(q["bonnes"]) - 1, f"{q['id']} : résultat « Vraies : … » ({len(q['bonnes'])} éléments)")

V.fin()
