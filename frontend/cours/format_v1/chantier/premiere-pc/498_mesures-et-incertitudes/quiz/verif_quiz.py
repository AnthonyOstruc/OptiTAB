# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Mesures et incertitudes » (physique-chimie Première, notion 498).

Tout est recalculé : moyennes et écarts-types (division par n − 1), u = σ/√n (type A), lecture d'une graduation
(type B), incertitudes composées (somme des carrés), règle d'écriture (un chiffre significatif pour u, valeur
arrondie à la même position), écarts normalisés z et compatibilité (z ≤ 2) ; les séries tracées dans les figures
(histogramme, nuages de points) sont relues dans POINTS ; les quatre programmes Python sont EXÉCUTÉS et leurs
affichages comparés au texte ; les expressions Python du c4 sont évaluées ; données absentes du cours, des
exercices et de la fiche ; distracteurs = erreurs typiques.

    python verif_quiz.py
"""
import contextlib
import io
import re
import sys
from math import sqrt
from pathlib import Path
from statistics import mean, pstdev, stdev

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, FIG, POINTS = V.Q, V.FIG, V.FIGM.POINTS
EXO = V.QUIZ["quiz"][3]
FM = V.FIGM


def proche(a, b, rel=0.005):
    return abs(a - b) <= rel * abs(b)


def nb(t):
    """« 1{,}4 » → 1.4"""
    return float(t.replace("{,}", ".").replace("\\,", "").replace(" ", ""))


def programme(texte):
    code = re.findall(r"```python\n(.*?)\n```", texte, re.S)
    assert len(code) == 1, "un seul programme par énoncé"
    return code[0]


def executer(code):
    sortie = io.StringIO()
    with contextlib.redirect_stdout(sortie):
        exec(code, {})
    return sortie.getvalue().strip()


def courtes(code):
    return all(len(ligne) <= 36 for ligne in code.split("\n"))


def decimales(t):
    t = t.replace("{,}", ",")
    return len(t.split(",")[1]) if "," in t else 0


def significatifs(t):
    chiffres = t.replace("{,}", "").replace(",", "").lstrip("0")
    return len(chiffres)


def ecriture_correcte(texte):
    """Règle du cours : u avec un chiffre significatif, valeur arrondie à la même position, unité présente."""
    m = re.search(r"\(?([\d{},]+) \\pm ([\d{},]+)\)?(.*)$", texte)
    val, u, reste = m.group(1), m.group(2), m.group(3)
    return significatifs(u) == 1 and decimales(val) == decimales(u) and bool(reste.replace("$", "").strip())


def textes_figure(n):
    return " ".join(re.findall(r"\{([^{}]*)\};", FIG[n]))


# ================================================================ structure
V.titre("Structure")
V.structure()
V.ok(all("::: attention Erreur fréquente" in q["explication"] for q in V.QUESTIONS), "chaque question signale une erreur fréquente")
V.ok(all(re.search(r"^1\. \*\*", q["explication"]) and "\n2. **" in q["explication"] for q in V.QUESTIONS),
     "chaque corrigé est rédigé en étapes numérotées")
V.ok(all("::: resultat" in q["explication"] for q in V.QUESTIONS), "chaque corrigé se termine par un résultat encadré")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_500.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_438.txt").read_text(encoding="utf-8")
tout = (cours + exos + fiche).lower()
romains = ("I", "II", "III", "IV", "V", "VI")
V.ok(all(f"## {r}. {p}" in cours for r, p in zip(romains, V.QUIZ["parties"])) and "## VII." not in cours,
     "parties = titres du cours (I à VI)")
V.ok(EXO["parties"] == V.QUIZ["parties"], "l'épreuve couvre les six parties du cours")
for mot in ("cassé", "gps", "randonnée", "pile", "ohmmètre", "résistance", "chariot", "cuisine", "farine", "vidange",
            "bouteille", "huile", "olive", "capacité thermique", "lentille", "focale", "cuivre", "statuette", "argent",
            "maillechort", "antiquaire", "0{,}9137", "1{,}012", "0{,}998", "4{,}18", "125{,}5", "8{,}96"):
    V.ok(mot not in tout, f"« {mot} » absent du cours, des exercices et de la fiche")
V.ok(all(q.get("figure_corrige") for q in V.QUESTIONS), f"un schéma dans chacun des {len(V.QUESTIONS)} corrigés")
for n in ("a4_enonce", "a5_enonce", "ex_enonce"):
    V.ok(not any(s in FIG[n] for s in ("otGreen", "legV", "text=otGreenDark")), f"figure d'énoncé « {n} » sans vert")
V.ok(not re.search(r"\{\$\d+\$\};", FIG["a4_enonce"].split("effectif")[0].split("\\draw[otInk!80,line width=0.7pt,-")[0]),
     "a4_enonce : aucun effectif écrit sur les rectangles")
V.ok(not any(s in textes_figure("a5_enonce") for s in ("fidèle", "juste", "décalage")), "a5_enonce : aucune conclusion")
V.ok(not any(s in textes_figure("ex_enonce") for s in ("u =", "12{,}0", "\\rho", "argent")), "ex_enonce : lectures seulement")

# ================================================================ quiz 1
V.titre("Quiz 1 : erreurs et séries de mesures")
lu, bout, reel = POINTS["a1"]
V.cle(Q["a1"], [False, lu - reel == bout > 0, False, False])
pts, vrai, m_par_cm = POINTS["a2"]
cx, cy = mean(p[0] for p in pts), mean(p[1] for p in pts)
decal = sqrt((cx - vrai[0]) ** 2 + (cy - vrai[1]) ** 2) * m_par_cm
etal = max(sqrt((x - cx) ** 2 + (y - cy) ** 2) for x, y in pts) * m_par_cm
V.vf(Q["a2"], etal < decal / 4)
V.ok(abs(decal - 40) < 2 and cy > vrai[1] and abs(cx - vrai[0]) < 0.05,
     f"a2_corrige : décalage de {decal:.0f} m vers le nord, points groupés à {etal:.0f} m près (échelle 1 cm = 20 m)")
T = FM.TENSIONS
V.ok(T == [1.52, 1.55, 1.53, 1.56, 1.54] and all(f"${nb_}$".replace(".", "{,}") in Q["a3"]["enonce"] for nb_ in map(str, T)),
     "a3 : la figure utilise les cinq tensions de l'énoncé")
V.saisies(Q["a3"], stdev(T), 0.0006)
V.ok(proche(pstdev(T), 0.0141, 0.01) and proche(max(T) - min(T), 0.04) and proche(stdev(T) / sqrt(5), 0.0071, 0.01)
     and proche(stdev(T) ** 2, 0.00025, 0.01), "a3 : distracteurs σ avec n (0,014), étendue (0,04), σ/√n (0,0071), variance")
classes, eff = POINTS["a4"]
rep = [sum(eff), max(eff), sum(e for c, e in zip(classes, eff) if c < 47.0 - 1e-9),
       sum(e for c, e in zip(classes, eff) if c >= 47.2 - 1e-9)]
V.ok([nb(d.strip("$")) for d in Q["a4"]["droite"]] == rep and rep == [40, 13, 7, 9],
     f"a4 : total, classe la plus fréquente, sous 47,0, à partir de 47,2 = {rep}")
V.ok(eff.index(max(eff)) == 3 and classes[3] == 47.1, "a4 : la classe la plus fréquente va de 47,1 à 47,2 Ω")
m1, m2 = POINTS["a5"]
s1, s2, x1, x2 = stdev(m1), stdev(m2), mean(m1), mean(m2)
V.ok(len(m1) == len(m2) == 12 and abs(x2 - 1.50) < s2 / 2 and abs(x1 - 1.50) > 5 * s1,
     f"a5 : méthode 1 : moyenne {x1:.3f}, σ = {s1:.3f} ; méthode 2 : moyenne {x2:.3f}, σ = {s2:.3f}")
V.cle(Q["a5"], [s1 < s2, abs(x1 - 1.50) <= 2 * s1, s2 > s1, False, abs(x1 - 1.50) > 5 * s1])
V.ok(1.50 not in m1 + m2, "a5 : aucun point posé sur la ligne de référence")

# ================================================================ quiz 2
V.titre("Quiz 2 : incertitude-type et écriture d'un résultat")
ub = 5 / sqrt(12)
V.cle(Q["b1"], [abs(nb(c.strip("$").replace("$ g", "").replace(" g", "")) - ub) < 0.05 for c in Q["b1"]["choix"]])
V.ok(proche(5 / sqrt(3), 2.9, 0.01) and proche(5 / 12, 0.42, 0.01) and proche(POINTS["b1"][1], ub)
     and abs(POINTS["b1"][0] - 1005) < abs(POINTS["b1"][0] - 1000), "b1 : 1,4 g ; distracteurs 5/√3, 5/12 ; aiguille plus proche de 1 005 g")
ud = sqrt(0.3 ** 2 + 0.3 ** 2)
V.vf(Q["b2"], abs(ud - 0.6) < 0.01)
V.ok(round(ud, 2) == 0.42 and proche(POINTS["b2"][0], ud) and proche(POINTS["b2"][1], ud), "b2 : u(Δθ) = 0,42 °C (triangle à l'échelle)")
V.saisies(Q["b3"], 0.27 / 3, 0.004)
mv, sv, uv = POINTS["b3"]
V.ok(abs(mv - 38.6) < 1e-9 and round(sv, 2) == 0.27 and proche(uv, sv / 3), "b3_corrige : neuf durées de moyenne 38,6 s et σ = 0,27 s")
V.ok(proche(0.27 / 9, 0.03) and proche(0.27 / sqrt(12), 0.078, 0.01) and proche(0.27 * 3, 0.81),
     "b3 : distracteurs σ/n, σ/√12, σ × 3")
et = Q["b4"]["etapes"]
u4 = 0.0119 / sqrt(8)
V.ok(f"{u4:.5f}".replace(".", "{,}") in et[1] and "0{,}004" in et[2] and "0{,}914" in et[3]
     and ecriture_correcte(et[4].replace("Écrire ", "")), f"b4 : u = {u4:.5f} → 0,004 ; 0,9137 → 0,914 ; écriture correcte")
V.cle(Q["b5"], [ecriture_correcte(c) for c in Q["b5"]["choix"]])
V.ok([r[2] == "correcte" for r in POINTS["b5"]] == [ecriture_correcte(c) for c in Q["b5"]["choix"]],
     "b5_corrige : verdicts identiques à la règle")

# ================================================================ quiz 3
V.titre("Quiz 3 : comparer et programmer")
z1 = abs(1.012 - 0.998) / 0.006
V.cle(Q["c1"], [False, False, z1 > 2 and round(z1, 1) == 2.3, False])
V.ok(proche(0.006 / 0.014, 0.43, 0.01) and proche(POINTS["c1"][2], z1) and not (POINTS["c1"][0] <= 0.998 <= POINTS["c1"][1]),
     "c1 : z = 2,3 ; la référence est hors de l'intervalle mesure ± 2u ; distracteur u/écart = 0,43")
zA, zB = abs(4.05 - 4.18) / 0.08, abs(4.12 - 4.18) / 0.02
V.vf(Q["c2"], zB <= 2 and zA > 2)
c2 = POINTS["c2"]
V.ok(c2["A"][0] <= 4.18 <= c2["A"][1] and not (c2["B"][0] <= 4.18 <= c2["B"][1]) and round(zA, 1) == 1.6 and round(zB, 1) == 3.0,
     "c2 : A compatible (z = 1,6), B non compatible (z = 3,0) ; intervalles ± 2u de la figure cohérents")
q = Q["c3"]
code = programme(q["enonce"])
aff = executer(code)
V.ok(aff == "0.06" and "0{,}06" not in q["enonce"], "c3 : le programme affiche 0.06 (absent de l'énoncé)")
V.saisies(q, float(aff), 0.004)
F = FM.FOCALES
V.ok(all(str(v) in code for v in F) and proche(POINTS["c3"][2], stdev(F)) and round(stdev(F), 2) == 0.17
     and round(stdev(F) / 8, 2) == 0.02 and abs(mean(F) - 25.33) < 0.01, "c3 : distracteurs σ (0,17), σ/n (0,02), moyenne (25,33)")
V.ok(courtes(code), "c3 : lignes de code courtes (téléphone)")
q = Q["c4"]
L = [2.0, 3.0, 7.0, 4.0]
n = len(L)
m = sum(L) / n
s = sum((x - m) ** 2 for x in L)
sigma = sqrt(s / (n - 1))
u = sigma / sqrt(n)
ref = 3.5
cibles = [mean(L), stdev(L), stdev(L) / sqrt(n), abs(mean(L) - ref) / (stdev(L) / sqrt(n))]
env = {"L": L, "n": n, "m": m, "s": s, "sigma": sigma, "u": u, "ref": ref, "sqrt": sqrt}
valeurs = [eval(g.strip("`"), env) for g in q["gauche"]]
V.ok(all(proche(v, c, 1e-9) for v, c in zip(valeurs, cibles)), "c4 : chaque expression évaluée donne la grandeur associée")
q = Q["c5"]
code = programme(q["enonce"])
lignes = executer(code).split("\n")
V.ok(lignes == ["1.5 True", "3.2 False", "1.0 True", "1.3 True"] and all(f"`{l}`" in q["enonce"] for l in lignes),
     f"c5 : le programme affiche {lignes} (cité dans l'énoncé)")
zs = [float(l.split()[0]) for l in lignes]
ok_ = [l.endswith("True") for l in lignes]
V.cle(q, [sum(ok_) == 3, not ok_[3], not ok_[1], True, False])
V.ok(POINTS["c5"] == zs and max(abs(m_ - 8.96) for m_, _ in FM.CUIVRE) == abs(8.70 - 8.96), "c5_corrige : barres identiques ; groupe 4 le plus éloigné")
V.ok(courtes(code), "c5 : lignes de code courtes (téléphone)")

# ================================================================ épreuve
V.titre("Épreuve : une statuette en argent massif ?")
EX = {q["id"]: q for q in EXO["questions"]}
M = FM.MASSES
V.ok(all(f"${str(v).replace('.', '{,}')}$" in EXO["contexte"] for v in M) and "50{,}0" in EXO["contexte"] and "62{,}0" in EXO["contexte"],
     "contexte : six pesées et deux lectures")
V.cle(EX["x1"], [False, True, False, False])
V.saisies(EX["x2"], mean(M), 0.02)
V.ok(proche(sum(M) / 5, 150.6) and proche((min(M) + max(M)) / 2, 125.55) and proche(POINTS["x2"], mean(M)),
     "x2 : 125,5 g ; distracteurs ÷ 5 (150,6), milieu des extrêmes (125,55), valeur la plus fréquente (125,4), somme")
V.ok(round(stdev(M), 2) == 0.18, "x3 : l'écart-type des six pesées vaut bien 0,18 g")
um = stdev(M) / sqrt(6)
V.cle(EX["x3"], [nb(c.strip("$").replace("$ g", "")) == round(um, 2) for c in EX["x3"]["choix"]])
V.ok(round(0.18 / 6, 2) == 0.03 and round(0.18 / sqrt(12), 2) == 0.05, "x3 : distracteurs σ/6 et σ/√12")
u1 = 0.5 / sqrt(12)
uV = sqrt(2) * u1
V.saisies(EX["x4"], uV, 0.01)
V.ok(round(2 * u1, 2) == 0.29 and round(u1, 2) == 0.14 and proche(POINTS["x4"][1], uV), "x4 : 0,204 mL ; distracteurs somme (0,29), une lecture (0,14)")
rho = mean(M) / 12.0
rm, rv = 0.07 / mean(M), 0.2 / 12.0
urho = sqrt(rm ** 2 + rv ** 2) * rho
V.cle(EX["x5"], [abs(rm * 100 - 0.06) < 0.005, abs(rv * 100 - 1.7) < 0.05, rm > rv, abs(urho - 0.2) < 0.05,
                 abs((rm + rv) - sqrt(rm ** 2 + rv ** 2)) < 1e-12])
urho_exact = sqrt((um / mean(M)) ** 2 + (uV / 12) ** 2) * rho
V.ok(proche(urho_exact, 0.1780, 0.001) and "10{,}458333" in EX["x6"]["enonce"] and f"{rho:.6f}" == "10.458333",
     f"x6 : la calculatrice affiche ρ = {rho:.6f} et u(ρ) = {urho_exact:.4f}")
V.cle(EX["x6"], [ecriture_correcte(c) for c in EX["x6"]["choix"]])
zag, zmc = abs(rho - 10.5) / urho_exact, abs(rho - 8.7) / urho_exact
V.cle(EX["x7"], [zag < 1 and zmc > 2, False, False, False])
V.ok(round(zag, 1) == 0.2 and round(zmc, 1) == 9.9 and abs(10.5 - 10.5) / 0.2 == 0 and round(abs(10.5 - 8.7) / 0.2) == 9,
     f"x7 : z(argent) = {zag:.2f}, z(maillechort) = {zmc:.2f} ; avec 10,5 ± 0,2 : 0 et 9")
V.ok(round(abs(rho - 8.7) / 0.18, 1) == 9.8, "x7 : avec u = 0,18 (corrigé) : z = 9,8")
q = EX["x8"]
code = programme(q["enonce"])
lignes = executer(code).split("\n")
V.ok(lignes == ["125.5 0.07", "125.79 0.29"] and all(f"`{l}`" in q["enonce"] for l in lignes), f"x8 : le programme affiche {lignes}")
u_sans, u_avec = stdev(M) / sqrt(6), stdev(M + [127.5]) / sqrt(7)
V.cle(q, [False, 3.5 < u_avec / u_sans < 4.5, u_avec < u_sans, False])
V.ok(POINTS["x8"] == [(125.5, 0.07), (125.79, 0.29)], "x8_corrige : intervalles identiques à l'affichage")
V.ok(courtes(code), "x8 : lignes de code courtes (téléphone)")

# ================================================================ figures
V.titre("Figures")
V.ok("0{,}016" in FIG["a3_corrige"] and "0{,}0010" in FIG["a3_corrige"], "a3_corrige : somme 0,0010 et σ = 0,016 V")
V.ok("1{,}4" in FIG["b1_corrige"] and "0{,}09" in FIG["b3_corrige"] and "0{,}914 \\pm 0{,}004" in FIG["b4_corrige"],
     "b1, b3, b4 : résultats identiques aux corrigés")
V.ok("2{,}3" in FIG["c1_corrige"] and "1{,}6" in FIG["c2_corrige"] and "3{,}0" in FIG["c2_corrige"], "c1, c2 : écarts normalisés")
V.ok("0{,}073" in FIG["x3_corrige"] and "0{,}204" in FIG["x4_corrige"] and "10{,}5 \\pm 0{,}2" in FIG["x6_corrige"],
     "x3, x4, x6 : résultats identiques aux corrigés")
V.ok(abs(POINTS["x5"][0] - rm * 100) < 1e-9 and abs(POINTS["x5"][1] - rv * 100) < 1e-9, "x5_corrige : barres à l'échelle des incertitudes relatives")
V.ok(abs(POINTS["x7"][2] - abs(rho - 10.5) / 0.178) < 1e-9 and POINTS["x7"][0] < 10.5 < POINTS["x7"][1]
     and not (POINTS["x7"][0] < 8.7 < POINTS["x7"][1]), "x7_corrige : l'argent dans l'intervalle ± 2u, le maillechort dehors")
for q in V.QUESTIONS:
    n_ = q["figure_corrige"]
    V.ok(n_ in FIG and "otGreenDark" in FIG[n_], f"{n_} : présente et en vert")
V.fin()
