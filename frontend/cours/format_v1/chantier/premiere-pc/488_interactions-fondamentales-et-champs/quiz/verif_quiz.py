# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Interactions fondamentales et champs » (physique-chimie Première, notion 488).

Charges et nombres d'électrons, forces de Coulomb et de gravitation, champs d'un astre, d'une charge ponctuelle et
d'un condensateur recalculés ; facteurs de variation de la loi de Coulomb ; sens des forces déduit du signe des
charges ; ligne de champ du dipôle tangente au champ total ; points de la carte du condensateur placés entre les
lignes ; échelles des figures (distances, vecteurs champ en 1/d²) ; distracteurs des saisies = erreurs typiques.

    python verif_quiz.py
"""
import re
import sys
from math import atan2, cos, hypot, radians, sin, degrees
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif, lire  # noqa: E402

V = Verif(__file__)
Q, FIG, POINTS = V.Q, V.FIG, V.FIGM.POINTS
EXO = V.QUIZ["quiz"][3]
e, k, G = 1.60e-19, 9.0e9, 6.67e-11

# ================================================================ structure
V.titre("Structure")
V.structure()
V.ok(all("::: attention Erreur fréquente" in q["explication"] for q in V.QUESTIONS), "chaque question signale une erreur fréquente")
V.ok(all(re.search(r"^1\. \*\*", q["explication"]) and "\n2. **" in q["explication"] for q in V.QUESTIONS),
     "chaque corrigé est rédigé en étapes numérotées")
V.ok(all("::: resultat" in q["explication"] for q in V.QUESTIONS), "chaque corrigé se termine par un résultat encadré")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_490.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_428.txt").read_text(encoding="utf-8")
tout = cours + exos + fiche
romains = ("I", "II", "III", "IV", "V")
V.ok(all(f"## {r}. {p}" in cours for r, p in zip(romains, V.QUIZ["parties"])) and "## VI." not in cours,
     "parties = titres du cours (I à V)")
V.ok(EXO["parties"] == V.QUIZ["parties"], "l'épreuve couvre les cinq parties du cours")
for mot in ("chiffon", "aluminium", "électroscope", "Phobos", "Mars", "rover", "imprimante", "jet d'encre",
            "générateur électrostatique", "1\\,025", "6{,}42", "1{,}07", "9{,}38", "3\\,390", "0{,}80", "3{,}0$ nC",
            "4{,}0$ nC", "1\\,500", "5{,}0$ mm", "600$ V", "1{,}2 \\times 10^{-4}", "6{,}0\\ \\mathrm{\\mu C}", "0{,}40$ g", "60$ cm", "1{,}5$ kg",
            "7{,}3 \\times 10^{3}", "1\\,000$ km"):
    V.ok(mot not in tout, f"« {mot} » absent du cours, des exercices et de la fiche")
V.ok(all(q.get("figure_corrige") for q in V.QUESTIONS), f"un schéma dans chacun des {len(V.QUESTIONS)} corrigés")
for n in ("a5_enonce", "c5_enonce", "ex_enonce", "x7_enonce"):
    V.ok(not any(s in FIG[n] for s in ("otGreen", "legV")), f"figure d'énoncé « {n} » sans vert")
V.ok("ligne,-{Stealth" not in FIG["c5_enonce"], "c5_enonce : lignes sans flèche (le sens se déduit des signes des plaques)")
V.ok("vecf" not in FIG["x7_enonce"] and "E_A" not in FIG["x7_enonce"], "x7_enonce : aucun vecteur champ dessiné")
V.ok("F_" not in FIG["a5_enonce"], "a5_enonce : aucune force dessinée")

# ================================================================ quiz 1
V.titre("Quiz 1 : charges et loi de Coulomb")
q = Q["a1"]
V.cle(q, ["électrons sont passés du chiffon à la règle" in c for c in q["choix"]])
V.ok("seuls des électrons se déplacent" in cours, "a1 : le cours dit que seuls des électrons se déplacent")
V.vf(Q["a2"], False)
V.ok("**Par influence**" in cours and "conducteur" in cours, "a2 : influence et conducteurs dans le cours")
q = Q["a3"]
qa3 = 5.0e9 * e
V.saisies(q, qa3 / 1e-9, 0.005)
V.ok(abs(qa3 - 8.0e-10) < 1e-15, f"a3 : q = {qa3:.3e} C")
q = Q["a4"]
modif = {"La distance est doublée": (1, 2), "Une des deux charges est triplée": (3, 1),
         "La distance est divisée par 3": (1, 1 / 3), "Les deux charges et la distance sont doublées": (4, 2)}
val = {r"$\dfrac{F}{4}$": 0.25, r"$3F$": 3, r"$9F$": 9, r"$F$": 1}
for g, d in zip(q["gauche"], q["droite"]):
    fq, fd = modif[g]
    V.ok(abs(fq / fd ** 2 - val[d]) < 1e-9, f"a4 : {g} → facteur {fq / fd ** 2:g}")
V.ok(len(set(val[d] for d in q["droite"])) == 4, "a4 : quatre facteurs distincts")
q = Q["a5"]
qA, qB, d = 3.0e-9, -4.0e-9, 0.030
F = k * abs(qA * qB) / d ** 2
F_cm = k * abs(qA * qB) / 3.0 ** 2
V.ok(abs(F - 1.2e-4) < 1e-9 and abs(F_cm - 1.2e-8) < 1e-12, f"a5 : F = {F:.3e} N ; avec d en cm : {F_cm:.2e} N")
V.cle(q, [qA * qB < 0, False, abs(F - 1.2e-4) < 1e-9, abs(F - 1.2e-8) < 1e-12, qA * qB < 0])
P = POINTS["a5"]
V.ok(abs((P["xB"] - P["xA"]) * P["echelle_cm"] - 3.0) < 1e-9, "a5 : distance AB dessinée à l'échelle 1 (3,0 cm)")
V.ok(FIG["a5_corrige"].count(f"vec,{V.FIGM.VD}") == 2 and "F_{B/A}" in FIG["a5_corrige"] and "F_{A/B}" in FIG["a5_corrige"],
     "a5_corrige : deux forces de même longueur, depuis A et depuis B")
V.ok(f"({P['xA']:.3f},0.000) -- ({P['xA'] + P['F']:.3f},0.000)" in FIG["a5_corrige"]
     and f"({P['xB']:.3f},0.000) -- ({P['xB'] - P['F']:.3f},0.000)" in FIG["a5_corrige"],
     "a5_corrige : F_B/A part de A vers B, F_A/B part de B vers A (attraction)")

# ================================================================ quiz 2
V.titre("Quiz 2 : gravitation et champ de gravitation")
MT, RT = 5.97e24, 6.37e6
g1000 = G * MT / (RT + 1.0e6) ** 2
V.ok(abs(1000 * g1000 - 7.3e3) < 60, f"b1 : g à 1 000 km = {g1000:.2f} N/kg (≈ 7,3 kN pour une tonne)")
V.cle(Q["b1"], [False, True, False, False])
V.ok("$\\vec F_{B/A} = -\\vec F_{A/B}$" in cours, "b1 : principe des actions réciproques dans le cours")
V.vf(Q["b2"], False)
V.ok("$d$ est la distance entre leurs centres" in cours, "b2 : distance entre les centres (cours)")
B2 = POINTS["b2"]
V.ok(abs(B2["d"] / B2["R"] - 9.38 / 3.39) < 1e-9, f"b2_corrige : Phobos à {B2['d']:.2f} R (à l'échelle)")
M, m, dP = 6.42e23, 1.07e16, 9.38e6
Fb3 = G * M * m / dP ** 2
Fh = G * M * m / (dP - 3.39e6) ** 2
V.saisies(Q["b3"], Fb3 / 1e15, 0.05)
V.ok(round(Fb3 / 1e15, 1) == 5.2 and round(Fh / 1e16, 2) == 1.28, f"b3 : F = {Fb3:.3e} N ; avec l'altitude : {Fh:.3e} N")
V.ok("6{,}87 \\times 10^{39}" in Q["b3"]["explication"] and abs(M * m / 1e39 - 6.87) < 0.005, "b3 : produit des masses")
q = Q["b4"]
V.ok(["R + h" in q["etapes"][0], "G M" in q["etapes"][1], "F = m g" in q["etapes"][2], "centre" in q["etapes"][3]] == [True] * 4,
     "b4 : distance, champ, force, sens (méthode du cours)")
V.ok("**Calculer** la valeur du champ" in cours and "**Multiplier** par la masse" in cours and "**Donner le sens**" in cours,
     "b4 : méthode « champ, puis force, puis sens » du cours")
q = Q["b5"]
RM = 3.39e6
g0 = G * M / RM ** 2
Frov = 1025 * g0
ratio = (3390 / 3690) ** 2
V.ok(round(g0, 2) == 3.73 and round(Frov, -2) == 3800 and round(ratio, 2) == 0.84, f"b5 : g0 = {g0:.3f}, F = {Frov:.0f} N, rapport {ratio:.3f}")
V.cle(q, [abs(g0 - 3.7) < 0.05, abs(Frov - 3.8e3) < 50, False, False, ratio > 0.80])
V.ok(round(9.8 / g0, 1) == 2.6, f"b5 : force {9.8 / g0:.2f} fois plus faible que sur Terre")

# ================================================================ quiz 3
V.titre("Quiz 3 : champ électrostatique et cartes de champ")
q = Q["c1"]
V.cle(q, ["vers le bas" in c for c in q["choix"]])
V.ok("de sens opposé au champ" in cours, "c1 : le cours traite la charge négative")
V.vf(Q["c2"], False)
V.ok("deux lignes de champ ne se coupent jamais" in cours, "c2 : règle du cours")
C2 = POINTS["c2"]
(e1x, e1y), (e2x, e2y), (ex_, ey_) = C2["E1"], C2["E2"], C2["E"]
V.ok(abs(e1x + e2x - ex_) < 1e-12 and abs(e1y + e2y - ey_) < 1e-12, "c2_corrige : E = E1 + E2")
V.ok(e1x > 0 and e1y > 0 and e2x > 0 and e2y < 0, "c2_corrige : E1 s'éloigne de +q, E2 se dirige vers −q")
pts = C2["ligne"]
mx, my = V.FIGM.C2["M"]
i = min(range(len(pts)), key=lambda j: hypot(pts[j][0] - mx, pts[j][1] - my))
(xa, ya), (xb, yb) = pts[i - 1], pts[i + 1]
ang_l = degrees(atan2(yb - ya, xb - xa))
ang_e = degrees(atan2(ey_, ex_))
V.ok(hypot(pts[i][0] - mx, pts[i][1] - my) < 1e-9 and abs(ang_l - ang_e) < 3, f"c2_corrige : ligne passant par M, tangente à E ({ang_l:.1f}° / {ang_e:.1f}°)")
V.ok(hypot(pts[0][0] + 1, pts[0][1]) < 0.35 and hypot(pts[-1][0] - 1, pts[-1][1]) < 0.35, "c2_corrige : la ligne va de +q à −q")
q = Q["c3"]
Ec3 = 1500 / 5.0e-3
V.saisies(q, Ec3, 1000)
V.ok(Ec3 == 3.0e5 and 1500 / 5.0 == 300, f"c3 : E = {Ec3:.2e} V/m ; avec d en mm : 300")
q = Q["c4"]
regle = [("Segments parallèles", "condensateur"), ("Demi-droites", "positive"), ("Courbes", "signes contraires"),
         ("Verticales", "Terre")]
V.ok(all(a in g and b in d for g, d, (a, b) in zip(q["gauche"], q["droite"], regle)), "c4 : chaque carte et sa source")
V.ok("lignes de champ sont alors parallèles et verticales" in cours and "segments parallèles" in cours,
     "c4 : pesanteur près du sol et condensateur décrits par le cours")
q = Q["c5"]
C5 = POINTS["c5"]
Ec5 = C5["U"] / (C5["d_cm"] / 100)
V.ok(abs(Ec5 - 2.0e4) < 1e-6, f"c5 : E = {Ec5:.2e} V/m")
V.cle(q, [True, False, abs(Ec5 - 2.0e4) < 1e-6, False, True])
L, H = C5["L"], C5["H"]
for nom in ("M", "N"):
    x, y = C5[nom]
    V.ok(0 < x < L and 0.6 < y < H and min(abs(x - xl) for xl in C5["xs"]) >= 0.25,
         f"c5 : {nom} entre les plaques, loin des bords, entre deux lignes")
xP, yP = C5["P"]
V.ok(L < xP < L + 0.75 * C5["bord"] and 0 < yP < H, "c5 : P près du bord, dans la zone des lignes incurvées")
V.ok(all(C5[n][1] - 0.6 > 0.05 for n in ("M", "N")), "c5_corrige : les vecteurs champ restent entre les plaques")
V.ok("$U = 600$ V" in q["enonce"] and "$d = 3{,}0$ cm" in q["enonce"], "c5 : données de l'énoncé")

# ================================================================ épreuve
V.titre("Épreuve : la sphère du générateur électrostatique")
ctx = EXO["contexte"]
Qs, Rs, Ms, mb, qb, db = 6.0e-6, 0.20, 1.5, 0.40e-3, 2.0e-9, 0.60
for t in ("$R = 20$ cm", "$M_s = 1{,}5$ kg", "$Q = +6{,}0\\ \\mathrm{\\mu C}", "$m = 0{,}40$ g", "$q = +2{,}0$ nC",
          "$d = 60$ cm", "$g_0 = 9{,}8"):
    V.ok(t in ctx, f"épreuve : donnée « {t} »")
V.cle(Q["x1"], ["retiré des électrons" in c for c in Q["x1"]["choix"]])
N = Qs / e
V.saisies(Q["x2"], N / 1e13, 0.05)
V.ok(abs(N - 3.75e13) < 1e9, f"x2 : N = {N:.3e}")
F = k * Qs * qb / db ** 2
V.saisies(Q["x3"], F / 1e-4, 0.05)
V.ok(abs(F - 3.0e-4) < 1e-9 and abs(k * Qs * qb / 0.40 ** 2 - 6.75e-4) < 1e-9 and abs(k * Qs * qb / db - 1.8e-4) < 1e-9,
     f"x3 : F = {F:.2e} N ; distracteurs 6,75e-4 (surface) et 1,8e-4 (sans carré)")
Pb = mb * 9.8
Fg = G * Ms * mb / db ** 2
V.ok(round(Pb, 5) == 0.00392 and abs(Fg - 1.11e-13) < 0.01e-13 and round(Pb / F) == 13 and 1e9 < F / Fg < 5e9,
     f"x4 : P = {Pb:.3e} N, Fg = {Fg:.3e} N, P/F = {Pb / F:.1f}, F/Fg = {F / Fg:.2e}")
V.cle(Q["x4"], [abs(Pb - 3.9e-3) < 0.05e-3, F > Pb, abs(Fg - 1e-13) < 0.2e-13, False, F / Fg > 1e6])
E = k * Qs / db ** 2
V.saisies(Q["x5"], E / 1e5, 0.02)
V.ok(abs(E - 1.5e5) < 1e-6 and abs(qb * E - F) < 1e-12 and abs(k * Qs / db / 1e5 - 0.9) < 1e-9
     and abs(k * Qs / Rs ** 2 / 1e5 - 13.5) < 1e-9, f"x5 : E = {E:.2e} V/m ; qE = F ; distracteurs 0,9 et 13,5")
V.ok(k * Qs / Rs ** 2 < 3e6, "x5 : champ à la surface de la sphère sous le seuil de claquage de l'air (3 MV/m)")
V.cle(Q["x6"], ["vers le centre" in c for c in Q["x6"]["choix"]])
V.ok(abs(e * E - 2.4e-14) < 1e-17 and "2{,}4 \\times 10^{-14}" in Q["x6"]["explication"], "x6 : F = eE = 2,4e-14 N")
V.vf(Q["x7"], False)
X7 = POINTS["x7"]
V.ok(abs(X7["B"] / X7["A"] - 2) < 1e-9, "x7 : B deux fois plus loin du centre que A")
eb = X7["EA"] * (X7["A"] / X7["B"]) ** 2
V.ok(f"({X7['B']:.3f},0.000) -- ({X7['B'] + eb:.3f},0.000)" in FIG["x7_corrige"] and abs(X7["EA"] / eb - 4) < 1e-9,
     "x7_corrige : vecteurs en 1/d² (E_A = 4 E_B)")
dl = min(abs(((180 / X7["n"] + 360 / X7["n"] * j) + 180) % 360 - 180) for j in range(X7["n"]))
V.ok(dl >= 20, f"x7 : A et B à {dl:.1f}° de la ligne la plus proche (aucun point posé sur une ligne)")
q = Q["x8"]
dist = []
for c in q["choix"]:
    v = float(re.search(r"\$([\d{},]+)\$", c).group(1).replace("{,}", "."))
    dist.append(v / 100 if "cm" in c else v)
V.cle(q, [abs(k * Qs * qb / dd ** 2 - F / 4) < 1e-12 for dd in dist])
V.ok(abs(k * Qs * qb / 1.20 ** 2 - 7.5e-5) < 1e-12, "x8 : F' = 7,5e-5 N")
EXF = POINTS["ex"]
V.ok(abs(EXF["R"] - 20 * EXF["echelle"]) < 1e-9 and abs(EXF["d"] - 60 * EXF["echelle"]) < 1e-9,
     "ex_enonce : sphère et distance dessinées à la même échelle (R = 20 cm, d = 60 cm)")
V.ok("$d = 60$ cm" in FIG["ex_enonce"], "ex_enonce : même distance que le texte")

# ================================================================ figures
V.titre("Figures")
for q in V.QUESTIONS:
    n = q["figure_corrige"]
    V.ok(n in FIG and "otGreenDark" in FIG[n], f"{n} : présente et en vert")
V.fin()
