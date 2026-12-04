# -*- coding: utf-8 -*-
"""Vérifications du quiz « Écoulement des fluides » (notion 448).

Poussée d'Archimède (bouée, pièce d'aluminium au dynamomètre, œuf, densimètre), débits (canal, conservation,
canalisation à quatre départs), relation de Bernoulli (Venturi, plongeuse, Torricelli, Δh), épreuve du bateau-pompe
refaite ; distracteurs reproduits ; vecteurs des figures relus dans le code TikZ (forces à l'échelle, vitesses dans
le rapport des sections) ; données absentes du cours et des exercices.

    python verif_quiz.py
"""
import math
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, FIG, FM = V.Q, V.FIG, V.FIGM
POINTS = FM.POINTS
g = 9.81
RHO_MER = 1025


def proche(a, b, tol=1e-9):
    return abs(a - b) <= tol


def val(choix):
    """« $5{,}7 \\times 10^{26}\\ \\mathrm{kg}$ » -> 5.7e26 ; « $172\\ \\mathrm{m^3}$ » -> 172."""
    m = re.search(r"\$(\d+(?:\{,\}\d+)?)(?: \\times 10\^\{(-?\d+)\})?\\ ", choix)
    x = float(m.group(1).replace("{,}", "."))
    return x * 10 ** int(m.group(2)) if m.group(2) else x


def fleches(code, style):
    """Flèches « \\draw[style] (x0,y0) -- (x1,y1) » d'une figure."""
    motif = r"\\draw\[" + re.escape(style) + r"(?:[^\[\]]|\[[^\]]*\])*\] \((-?[\d.]+),(-?[\d.]+)\) -- \((-?[\d.]+),(-?[\d.]+)\)"
    return [tuple(map(float, m)) for m in re.findall(motif, code)]


def longueur(fl):
    return math.hypot(fl[2] - fl[0], fl[3] - fl[1])


V.titre("Structure")
V.structure()
for nom, code in FIG.items():
    if nom.endswith("_corrige"):
        V.ok("otGreenDark" in code, f"{nom} : vert « réponse » écrit en clair")
V.ok(all("::: resultat" in q["explication"] for q in V.QUESTIONS), "chaque question a un résultat")
V.ok(all("::: attention Erreur fréquente" in q["explication"] for q in V.QUESTIONS if q["type"] != "vf"),
     "chaque question (hors vrai/faux) signale une erreur fréquente")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_449.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
V.ok(all(f"## {n}. {p}" in cours for n, p in zip(("I", "II", "III"), V.QUIZ["parties"])), "parties = titres du cours")
for mot in ("bateau-pompe", "densimètre", "glycérine", "plongeu", "bouée", "aluminium", "irrigation", "émulseur",
            "1{,}62", "0{,}30\\ \\mathrm{m^3}", "6{,}0\\ \\mathrm{cm^2}", "0{,}60\\ \\mathrm{m\\cdot s^{-1}}",
            "45\\ \\mathrm{cm}", "18\\ \\mathrm{t}", "3\\,000\\ \\mathrm{L", "2{,}5\\ \\mathrm{cm}"):
    V.ok(mot not in cours and mot not in exos, f"donnée « {mot} » absente du cours et des exercices")

# ====================================================================== quiz 1
V.titre("a1 : poussée et profondeur")
V.vf(Q["a1"], False)
fl = fleches(FIG["a1_corrige"], "vecV")
V.ok(len(fl) == 2 and all(f[0] == f[2] and f[3] > f[1] for f in fl) and proche(longueur(fl[0]), longueur(fl[1]), 1e-6),
     "a1 : deux poussées verticales vers le haut, de même longueur")
V.ok([(f[0], f[1]) for f in fl] == [(-1.1, -0.6), (1.1, -2.5)], "a1 : poussées appliquées au centre de chaque cube")

V.titre("a2 : bouée")
Pi2 = RHO_MER * 0.30 * g
V.ok(abs(Pi2 - 3016.6) < 0.1, f"a2 : Π = {Pi2:.1f} N")
V.saisies(Q["a2"], Pi2, tol=Q["a2"]["tolerance"])
V.ok(round(1000 * 0.30 * g) == 2943 and round(RHO_MER * 0.30) == 308, "a2 : distracteurs eau douce (2 943 N) et sans g (308)")
V.ok("3{,}02\\ \\mathrm{kN}" in FIG["a2_corrige"], "a2 : figure Π ≈ 3,02 kN")

V.titre("a3 : dynamomètre")
p = POINTS["a3"]
P3, Pi3 = p["m"] * g, 1000 * p["m"] / p["rho"] * g
T3 = P3 - Pi3
V.ok(abs(T3 - 10.006) < 0.001 and round(P3, 1) == 15.9 and round(Pi3, 1) == 5.9, f"a3 : P = {P3:.3f}, Π = {Pi3:.3f}, T = {T3:.3f} N")
vals = [val(c) for c in Q["a3"]["choix"]]
V.ok(vals == [round(T3, 1), round(P3, 1), round(Pi3, 1), round(P3 + Pi3, 1)], f"a3 : choix {vals} = T, P, Π, P + Π")
V.cle(Q["a3"], [proche(v, round(T3, 1)) for v in vals])
k, (gx, gy), (hx, hy) = p["k"], p["G"], p["haut"]
fo, fr, fv = fleches(FIG["a3_corrige"], "vecO"), fleches(FIG["a3_corrige"], "vecR"), fleches(FIG["a3_corrige"], "vecV")
V.ok(len(fo) == 1 and fo[0][:2] == (gx, gy) and fo[0][3] < gy and proche(longueur(fo[0]), round(k * P3, 3), 1e-6),
     "a3 : poids depuis G, vers le bas, à l'échelle")
V.ok(len(fr) == 1 and fr[0][:2] == (gx, gy) and fr[0][3] > gy and proche(longueur(fr[0]), round(k * Pi3, 3), 1e-6),
     "a3 : poussée depuis le centre de poussée (G, pièce homogène entièrement immergée), vers le haut, à l'échelle")
V.ok(len(fv) == 1 and fv[0][:2] == (hx, hy) and fv[0][3] > hy and proche(longueur(fv[0]), round(k * T3, 3), 1e-6),
     "a3 : tension depuis le point d'attache, vers le haut, à l'échelle")
V.ok(abs(longueur(fv[0]) + longueur(fr[0]) - longueur(fo[0])) < 2e-3, "a3 : T + Π = P sur la figure")

V.titre("a4 : l'œuf")
p = POINTS["a4"]
rhos = [int(re.search(r"\(\$([\d\\,]+)\\ ", c).group(1).replace("\\,", "")) for c in Q["a4"]["choix"]]
V.ok(sorted(rhos) == sorted(r for _, r in p["liquides"]), f"a4 : masses volumiques des choix = celles de la figure {rhos}")
V.cle(Q["a4"], [r > p["oeuf"] for r in rhos])
V.ok(FIG["a4_corrige"].count("{flotte}") == 2 and FIG["a4_corrige"].count("{coule}") == 3, "a4 : figure, 2 « flotte » et 3 « coule »")

V.titre("a5 : densimètre")
p = POINTS["a5"]
dl = (p["m"] / p["rho_alc"] - p["m"] / p["rho_eau"]) / p["s"]
V.ok(proche(dl, 10.0, 1e-9), f"a5 : Δℓ = {dl} cm")
V.saisies(Q["a5"], dl, tol=Q["a5"]["tolerance"])
V.ok(proche(p["m"] / p["rho_alc"] - p["m"] / p["rho_eau"], 4) and proche(p["m"] / p["s"], 40) and proche(p["m"] * (1 - 0.8) / p["s"], 8),
     "a5 : distracteurs 4 (volume), 40 (volume total / s), 8")
V.ok(p["dy"] < 0, "a5 : figure, densimètre plus enfoncé dans l'alcool")

# ====================================================================== quiz 2
V.titre("b1 : conservation du débit")
V.vf(Q["b1"], True)
p = POINTS["b1"]
V.ok(proche(p["L1"] * p["h1"] ** 2, p["L2"] * p["h2"] ** 2, 1e-9), "b1 : tranches S1 v1 Δt et S2 v2 Δt de même volume (S ∝ d²)")
fl = fleches(FIG["b1_corrige"], "vecN")
V.ok(len(fl) == 2 and abs(longueur(fl[1]) / longueur(fl[0]) - (p["h1"] / p["h2"]) ** 2) < 0.01, "b1 : v2 / v1 = S1 / S2 sur la figure")

V.titre("b2 : canal")
p = POINTS["b2"]
D2 = p["l"] * p["h"] * p["v"]
V.ok(proche(D2, 2.7, 1e-9), f"b2 : D = {D2} m³/s")
V.saisies(Q["b2"], D2, tol=Q["b2"]["tolerance"])
V.ok(proche(p["l"] * p["h"] / p["v"], 4.8) and proche(p["l"] * p["h"], 3.6), "b2 : distracteurs S / v et S seule")

V.titre("b3 : section, diamètre et vitesse")
facteurs = []
for gch in Q["b3"]["gauche"]:
    n = float(re.search(r"\$(\d+)\$", gch).group(1))
    fS = (n if "multiplié" in gch else 1 / n) ** (2 if "diamètre" in gch else 1)
    facteurs.append(1 / fS)
lus = []
for d in Q["b3"]["droite"]:
    n = float(re.search(r"\$(\d+)\$", d).group(1))
    lus.append(n if "multipliée" in d else 1 / n)
V.ok(all(proche(a, b, 1e-9) for a, b in zip(facteurs, lus)), f"b3 : facteurs de vitesse {lus}")

V.titre("b4 : vecteurs vitesse")
p = POINTS["b4"]
rapport = (p["h1"] / p["h2"]) ** 2
verites = []
for nom in Q["b4"]["choix_figures"]:
    fl = fleches(FIG[nom], "vecN")
    vA, vB = longueur(fl[0]), longueur(fl[1])
    verites.append(abs(vB / vA - rapport) < 1e-6 and all(f[1] == f[3] and f[2] > f[0] for f in fl))
V.cle(Q["b4"], verites)
V.ok(proche(rapport, 4), "b4 : diamètre ÷ 2, section ÷ 4")
rap = [longueur(fleches(FIG[n], "vecN")[1]) / longueur(fleches(FIG[n], "vecN")[0]) for n in Q["b4"]["choix_figures"]]
V.ok([round(r, 2) for r in rap] == [4.0, 2.0, 1.0, 0.25], f"b4 : rapports des choix {rap} (×4, ×2 diamètres, égaux, ralentit)")

V.titre("b5 : quatre départs")
p = POINTS["b5"]
v5 = p["v1"] * (p["d1"] / p["d2"]) ** 2 / p["n"]
V.ok(proche(v5, 4.8, 1e-9) and proche(p["h1"] / p["h2"], p["d1"] / p["d2"]), f"b5 : v = {v5} m/s ; figure à l'échelle des diamètres")
V.saisies(Q["b5"], v5, tol=Q["b5"]["tolerance"])
V.ok(proche(p["v1"] * (p["d1"] / p["d2"]) ** 2, 19.2) and proche(p["v1"] * (p["d1"] / p["d2"]) / p["n"], 1.2), "b5 : distracteurs 19,2 et 1,2")
D5 = math.pi * p["d1"] ** 2 / 4 * p["v1"] * 1e3
V.ok(abs(D5 - 9.42) < 0.01 and abs(D5 / 4 - 2.36) < 0.01, f"b5 : D = {D5:.3f} L/s, {D5 / 4:.3f} par tuyau")

# ====================================================================== quiz 3
V.titre("c1 : Venturi")
p = POINTS["c1"]
V.vf(Q["c1"], False)
V.ok(p["n2"] < p["n1"] and p["h2"] < 0.8, "c1 : figure, eau plus basse au-dessus de la partie étroite")

V.titre("c2 : plongeuse")
pP = (1.013e5 + RHO_MER * g * 18) / 1e5
V.ok(abs(pP - 2.823) < 0.001, f"c2 : p = {pP:.4f} × 10⁵ Pa")
V.saisies(Q["c2"], pP, tol=Q["c2"]["tolerance"])
V.ok(abs(RHO_MER * g * 18 / 1e5 - 1.81) < 0.005 and abs((1.013e5 + 1000 * g * 18) / 1e5 - 2.78) < 0.005, "c2 : distracteurs ρgh seul, eau douce")

V.titre("c3 : Torricelli")
v3 = math.sqrt(2 * g * 0.45)
vals = [val(c) for c in Q["c3"]["choix"]]
V.cle(Q["c3"], [abs(v - v3) < 0.05 for v in vals])
V.ok(proche(vals[1], round(2 * g * 0.45, 1)) and proche(vals[2], round(math.sqrt(g * 0.45), 1))
     and proche(vals[3], round(math.sqrt(2 * g * 0.045), 2)), "c3 : distracteurs 2gh, √(gh), h = 4,5 cm")
p = POINTS["c3"]
V.ok(proche((p["zs"] - p["zB"]) * p["echelle"], 0.45, 1e-9), "c3 : profondeur du robinet à l'échelle du dessin")

V.titre("c4 : Bernoulli ou Archimède")
V.cle(Q["c4"], [True, True, False, True, False])

V.titre("c5 : Δh d'un Venturi")
p = POINTS["c5"]
v2 = p["v1"] * p["S1"] / p["S2"]
dp = 0.5 * 1000 * (v2 ** 2 - p["v1"] ** 2)
dh = dp / (1000 * g) * 100
V.ok(proche(v2, 1.8, 1e-9) and proche(dp, 1440, 1e-6) and abs(dh - 14.68) < 0.01, f"c5 : v2 = {v2}, Δp = {dp}, Δh = {dh:.3f} cm")
V.saisies(Q["c5"], dh, tol=Q["c5"]["tolerance"])
V.ok(abs(0.5 * v2 ** 2 / g * 100 - 16.5) < 0.05 and abs(0.5 * (v2 - p["v1"]) ** 2 / g * 100 - 7.3) < 0.05, "c5 : distracteurs 16,5 et 7,3 cm")
V.ok(proche((0.8 / p["h2"]) ** 2, p["S1"] / p["S2"], 1e-9), "c5 : figure, rapport des sections 3 (diamètres √3)")
f1, f2 = fleches(FIG["c5_corrige"], "vecN")[0], fleches(FIG["c5_corrige"], "vecV")[0]
V.ok(proche(longueur(f2) / longueur(f1), v2 / p["v1"], 1e-6), "c5 : v2 = 3 v1 sur la figure")

# ====================================================================== épreuve
V.titre("Épreuve : le bateau-pompe")
p = POINTS["ex"]
Vimm = p["m"] / p["rho"]
vals = [val(c) for c in Q["x1"]["choix"]]
V.cle(Q["x1"], [proche(v, round(Vimm, 1)) for v in vals])
V.ok(vals[1] == round(p["m"] / 1000, 1) and abs(vals[2] - p["m"] / 1000 * 1.025) <= 0.051 and vals[3] == round(p["m"] * g / p["rho"]), f"x1 : V = {Vimm:.3f} m³ ; distracteurs {vals[1:]}")
dh2 = p["dm"] / p["rho"] / p["Sf"] * 100
V.ok(abs(dh2 - 6.098) < 0.001, f"x2 : Δh = {dh2:.3f} cm")
V.saisies(Q["x2"], dh2, tol=Q["x2"]["tolerance"])
V.ok(proche(p["dm"] / 1000 / p["Sf"] * 100, 6.25) and proche(p["dm"] / p["Sf"], 62.5), "x2 : distracteurs eau douce et m / S")
Dv = p["Dv_L_min"] / 60 / 1000
vA = Dv / (math.pi * p["dA"] ** 2 / 4)
vB = Dv / (math.pi * p["dB"] ** 2 / 4)
vals = [val(c) for c in Q["x3"]["choix"]]
V.cle(Q["x3"], [proche(v, round(vA, 1)) for v in vals])
V.ok(vals[1:] == [round(Dv / (math.pi * p["dA"] ** 2), 1), round(Dv * 60 / (math.pi * p["dA"] ** 2 / 4)), round(Dv / p["dA"], 2)],
     f"x3 : v_A = {vA:.3f} ; distracteurs {vals[1:]}")
V.ok(abs(vB - 39.79) < 0.01 and proche(vB / vA, 6.25, 1e-9), f"x4 : v_B = {vB:.3f} m/s = 6,25 v_A")
V.saisies(Q["x4"], vB, tol=Q["x4"]["tolerance"])
V.ok(abs(vA * 2.5 - 15.9) < 0.05 and abs(vB * 3.6 - 143) < 0.5, "x4 : distracteur ×2,5 ; 143 km/h")
h5 = vB ** 2 / (2 * g)
vals = [val(c) for c in Q["x5"]["choix"]]
V.cle(Q["x5"], [abs(v - h5) < 1 for v in vals])
V.ok(abs(h5 - 80.7) < 0.05 and proche(vals[1], round(vB ** 2 / g)) and proche(vals[2], round(vB / (2 * g), 1))
     and abs((vB * 3.6) ** 2 / (2 * g) - vals[3]) < 60, f"x5 : h = {h5:.2f} m ; distracteurs 161, 2,0, ~1 km")
dpA = 0.5 * p["rho"] * (vB ** 2 - vA ** 2) / 1e5
V.ok(abs(dpA - 7.906) < 0.001, f"x7 : p_A − p_atm = {dpA:.4f} × 10⁵ Pa")
V.saisies(Q["x7"], dpA, tol=Q["x7"]["tolerance"])
V.ok(abs(0.5 * p["rho"] * vB ** 2 / 1e5 - 8.11) < 0.01 and abs(dpA + 1.013 - 8.92) < 0.01
     and abs(0.5 * 1000 * (vB ** 2 - vA ** 2) / 1e5 - 7.71) < 0.01, "x7 : distracteurs 8,1 ; 8,9 ; 7,7")
V.ok(abs(512.5 * (39.8 ** 2 - 6.37 ** 2) / 1e5 - 7.9) < 0.02 and round(39.8 ** 2 - 6.37 ** 2) == 1543, "x7 : calcul écrit (512,5 × 1 543)")
V.cle(Q["x8"], [True, True, False, False, True])
V.ok(abs(1025 / 1.2 - 850) < 10, "x8 : rapport des masses volumiques eau / air ≈ 850")
pl = POINTS["lance"]
V.ok(proche(pl["vA"], vA, 1e-9) and proche(pl["vB"], vB, 1e-9) and proche((pl["hA"] / pl["hB"]) ** 2, 6.25, 1e-9),
     "lance : vitesses et diamètres des figures = ceux de l'épreuve")
for nom in ("x4_corrige", "x7_corrige"):
    fl = fleches(FIG[nom], "vecN") + fleches(FIG[nom], "vecV")
    lg = sorted(longueur(f) for f in fl)
    V.ok(len(fl) == 2 and abs(lg[1] / lg[0] - 6.25) < 0.01, f"{nom} : v_B = 6,25 v_A sur la figure")
V.ok("Stealth" not in FIG["ex_enonce"], "épreuve : figure du contexte sans vecteur")

V.fin()
