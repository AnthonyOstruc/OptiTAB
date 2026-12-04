# -*- coding: utf-8 -*-
"""Vérifications du quiz « Mouvement dans un champ de gravitation » (notion 447).

Champs (Mars, altitude R_T), vitesses et périodes (Jason-3, deux orbites), lois de Kepler (ellipse par l'équation
de Kepler : vitesse minimale à l'aphélie, secteurs de même aire), comète 67P (période, vitesses), géostationnaire
(vitesse, altitude, erreur des 24 h), masse de Saturne, programme Python exécuté, épreuve 51 Pegasi b refaite ;
distracteurs reproduits ; vecteurs des figures relus dans le code TikZ ; données absentes du cours et des exercices.

    python verif_quiz.py
"""
import contextlib
import io
import math
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, FIG, FM = V.Q, V.FIG, V.FIGM
POINTS = FM.POINTS
G, M_T, R_T = 6.67e-11, 5.97e24, 6.37e6
GM = G * M_T
JOUR = 86400
T_SID = 86164


def executer(enonce):
    code = re.search(r"```python\n(.*?)```", enonce, re.S).group(1)
    sortie = io.StringIO()
    with contextlib.redirect_stdout(sortie):
        exec(code, {})
    return sortie.getvalue().strip()


def proche(a, b, tol=1e-9):
    return abs(a - b) <= tol


def deux_chiffres(x):
    e = math.floor(math.log10(abs(x)))
    return round(x / 10 ** e, 1) * 10 ** e


def val(choix, unite):
    """« $5{,}7 \\times 10^{26}\\ \\mathrm{kg}$ » -> 5.7e26."""
    m = re.search(r"(\d+(?:\{,\}\d+)?)(?: \\times 10\^\{(-?\d+)\})?\\ \\mathrm\{" + re.escape(unite), choix)
    x = float(m.group(1).replace("{,}", "."))
    return x * 10 ** int(m.group(2)) if m.group(2) else x


def fleches(code, style):
    """Flèches « \\draw[style] (x0,y0) -- (x1,y1) » d'une figure."""
    motif = r"\\draw\[" + re.escape(style) + r"(?:[^\[\]]|\[[^\]]*\])*\] \((-?[\d.]+),(-?[\d.]+)\) -- \((-?[\d.]+),(-?[\d.]+)\)"
    return [tuple(map(float, m)) for m in re.findall(motif, code)]


def r_orbite(T):
    return (GM * T ** 2 / (4 * math.pi ** 2)) ** (1 / 3)


V.titre("Structure")
V.structure()
for nom, code in FIG.items():
    if nom.endswith("_corrige"):
        V.ok("otGreenDark" in code, f"{nom} : vert « réponse » écrit en clair")
V.ok(all("::: resultat" in q["explication"] for q in V.QUESTIONS), "chaque question a un résultat")
V.ok(all("::: attention Erreur fréquente" in q["explication"] for q in V.QUESTIONS if q["type"] != "vf"),
     "chaque question (hors vrai/faux) signale une erreur fréquente")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_448.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
V.ok(all(f"## {n}. {p}" in cours for n, p in zip(("I", "II", "III", "IV"), V.QUIZ["parties"])), "parties = titres du cours")
for mot in ("Jason", "67P", "Titan", "51 Pegasi", "1\\,336", "3\\,390", "10\\,000\\ \\mathrm{km}"):
    V.ok(mot not in cours and mot not in exos, f"donnée « {mot} » absente du cours et des exercices")

# ====================================================================== quiz 1
V.titre("a1 : champ à l'altitude h = R_T")
g0 = GM / R_T ** 2
gB = GM / (2 * R_T) ** 2
V.ok(proche(gB / g0, 0.25) and abs(g0 - 9.81) < 0.01 and abs(gB - 2.45) < 0.01, f"a1 : g_A = {g0:.3f}, g_B = {gB:.3f} = g_A / 4")
V.vf(Q["a1"], proche(gB / g0, 0.5))
R, k = POINTS["a1"]["R"], POINTS["a1"]["k"]
fl = fleches(FIG["a1_corrige"], "vecV")
V.ok(len(fl) == 2 and all(f[0] == f[2] == 0 for f in fl) and proche(fl[0][1] - fl[0][3], k * g0, 2e-3)
     and proche(fl[1][1] - fl[1][3], k * g0 / 4, 2e-3) and fl[0][3] < fl[0][1] and fl[1][3] < fl[1][1],
     "a1 : deux vecteurs g verticaux vers le centre, longueurs dans le rapport 4 (à l'échelle)")
V.ok(proche(fl[1][1], 2 * R) and proche(fl[0][1], R), "a1 : A au sol, B à r = 2 R_T")

V.titre("a2 : Mars")
P = POINTS["a2"]
gM = G * P["M"] / P["R"] ** 2
V.ok(abs(gM - 3.726) < 0.001, f"a2 : g = {gM:.4f} N/kg")
V.saisies(Q["a2"], gM, tol=Q["a2"]["tolerance"])
V.ok(abs(G * P["M"] / (P["R"] / 1e3) ** 2 - 3726160) < 100, "a2 : distracteur R en km (3,73 × 10⁶)")
V.ok(abs(g0 / gM - 2.6) < 0.05, "a2 : 2,6 fois moins que sur Terre (explication)")
fl = fleches(FIG["a2_corrige"], "vecV")
V.ok(len(fl) == 2 and all(proche(f[1] - f[3], P["k"] * gM, 2e-3) for f in fl), "a2 : vecteur g de Mars à l'échelle (deux fois)")
V.ok(f"-- ({fl[1][0] + 1.2:.3f},{1.2 - P['k'] * g0:.3f})" in FIG["a2_corrige"], "a2 : flèche Terre à la même échelle")

V.titre("a3 : vecteurs v et a")
P = POINTS["a3"]
Sx, Sy = P["r"] * math.cos(math.radians(P["angle"])), P["r"] * math.sin(math.radians(P["angle"]))


def directions(nom, sty_v="vecN", sty_a="vecO"):
    code = FIG[nom]
    v = [f for f in fleches(code, sty_v) if proche(f[0], Sx, 2e-3) and proche(f[1], Sy, 2e-3)]
    a = [f for f in fleches(code, sty_a) if proche(f[0], Sx, 2e-3) and proche(f[1], Sy, 2e-3)]
    return v, a


def juste(v, a):
    if len(v) != 1 or len(a) != 1:
        return False
    vx, vy = v[0][2] - Sx, v[0][3] - Sy
    ax, ay = a[0][2] - Sx, a[0][3] - Sy
    tang = abs(vx * Sx + vy * Sy) < 1e-2 and (Sx * vy - Sy * vx) > 0        # tangente, sens direct
    centre = abs(ax * Sy - ay * Sx) < 1e-2 and (ax * Sx + ay * Sy) < 0      # radiale, vers le centre
    return tang and centre


verites = [juste(*directions(n)) for n in Q["a3"]["choix_figures"]]
V.cle(Q["a3"], verites)
fl = [f for f in fleches(FIG["a3_corrige"], "vecV") if proche(f[0], Sx, 2e-3) and proche(f[1], Sy, 2e-3)]
V.ok(len(fl) == 2 and juste([fl[0]], [fl[1]]), "a3 : corrigé = vitesse tangente (sens direct) et accélération centripète")
vv, aa = directions("a3_b")
V.ok(len(vv) == 1 and len(aa) == 0 and "\\vec{a} = \\vec{0}" in FIG["a3_b"], "a3 : choix b = accélération nulle")
vv, aa = directions("a3_d")
V.ok(len(aa) == 1 and (aa[0][2] - Sx) * Sx + (aa[0][3] - Sy) * Sy > 0, "a3 : choix d = accélération vers l'extérieur")

V.titre("a4 : Jason-3")
r4 = R_T + POINTS["a4"]["h"]
v4 = math.sqrt(GM / r4) / 1e3
V.ok(abs(v4 - 7.188) < 0.001, f"a4 : v = {v4:.4f} km/s")
V.saisies(Q["a4"], v4, tol=Q["a4"]["tolerance"])
V.ok(abs(math.sqrt(GM / POINTS["a4"]["h"]) / 1e3 - 17.3) < 0.05 and abs(math.sqrt(GM / R_T) / 1e3 - 7.91) < 0.005, "a4 : distracteurs r = h et r = R_T")
V.ok(abs(v4 * 3600 - 26000) < 200, "a4 : près de 26 000 km/h")
V.ok("1\\,336" in FIG["a4_enonce"] and "7{,}19" in FIG["a4_corrige"] and "7{,}19" not in FIG["a4_enonce"], "a4 : figures")

V.titre("a5 : deux orbites")
P = POINTS["a5"]
vA, vB = math.sqrt(GM / P["rA"]), math.sqrt(GM / P["rB"])
TA, TB = 2 * math.pi * P["rA"] / vA, 2 * math.pi * P["rB"] / vB
V.ok(proche(vB / vA, 0.5) and proche(TB / TA, 8), f"a5 : v_B / v_A = {vB / vA}, T_B / T_A = {TB / TA}")
V.cle(Q["a5"], [True, False, False, False])
V.ok(abs(vA / 1e3 - 6.3) < 0.05 and abs(vB / 1e3 - 3.2) < 0.05 and abs(TA / 3600 - 2.8) < 0.05 and abs(TB / 3600 - 22) < 0.5,
     "a5 : valeurs de contrôle (6,3 ; 3,2 km/s ; 2,8 h ; 22 h)")
fl = fleches(FIG["a5_corrige"], "vecV")
lg = sorted(math.hypot(f[2] - f[0], f[3] - f[1]) for f in fl)
V.ok(len(fl) == 2 and proche(lg[1] / lg[0], 2, 2e-3), "a5 : vecteurs vitesse à l'échelle (rapport 2)")
V.ok(proche(P["rB"] / P["rA"], 4), "a5 : r_B = 4 r_A sur la figure")

# ====================================================================== quiz 2
V.titre("b1 : loi des orbites")
V.vf(Q["b1"], False)
a, e = POINTS["b1"]["a"], POINTS["b1"]["e"]
V.ok(f"\\shade[ball color=otOrange!70] ({a * e:.3f},0)" in FIG["b1_corrige"] and "ball color" not in FIG["b1_enonce"], "b1 : Soleil au foyer F dans le corrigé seulement")

V.titre("b2 : appariement")
V.ok("ellipse" in Q["b2"]["droite"][0] and "aires" in Q["b2"]["droite"][1] and "T^2" in Q["b2"]["droite"][2]
     and "moitié" in Q["b2"]["droite"][3], "b2 : lois 1, 2, 3 et demi-grand axe")

V.titre("b3 : vitesse minimale")
P = POINTS["b3"]
vit = []
for tt in P["t"]:
    x_, y_, _, _ = FM.point_ellipse(P["a"], P["e"], tt)
    vit.append(FM.vitesse_relative(P["a"], x_, y_))
V.cle(Q["b3"], [v == min(vit) for v in vit])
V.ok(proche(max(vit) / min(vit), (1 + P["e"]) / (1 - P["e"]), 1e-6), "b3 : v_P / v_A = (1 + e)/(1 − e) = 4")


def aire(poly):
    return abs(sum(x0 * y1 - x1 * y0 for (x0, y0), (x1, y1) in zip(poly, poly[1:] + poly[:1]))) / 2


aires = []
for t0 in (0.0, 0.5):
    pts = [(0.0, 0.0)] + [FM.point_ellipse(P["a"], P["e"], t0 - 0.04 + 0.08 * i / 400)[:2] for i in range(401)]
    aires.append(aire(pts))
V.ok(abs(aires[0] / aires[1] - 1) < 1e-3, f"b3 : secteurs de même aire ({aires[0]:.4f} et {aires[1]:.4f} cm²)")
fl = fleches(FIG["b3_corrige"], "vecV")
V.ok(len(fl) == 4 and min(range(4), key=lambda i: math.hypot(fl[i][2] - fl[i][0], fl[i][3] - fl[i][1])) == 2, "b3 : plus petite flèche en M3")

V.titre("b4 : période de 67P")
P = POINTS["b4"]
a67 = (P["dP"] + P["dA"]) / 2
T67 = a67 ** 1.5
V.ok(proche(a67, 3.46) and abs(T67 - 6.436) < 0.001, f"b4 : a = {a67} UA, T = {T67:.4f} ans")
V.saisies(Q["b4"], T67, tol=Q["b4"]["tolerance"])
V.ok(abs(P["dA"] ** 1.5 - 13.5) < 0.05 and abs((2 * a67) ** 1.5 - 18.2) < 0.05 and abs(a67 ** (2 / 3) - 2.29) < 0.005, "b4 : distracteurs")
V.ok(5.20 < P["dA"], "b4 : l'aphélie est au-delà de l'orbite de Jupiter (5,20 UA), comme sur la figure")

V.titre("b5 : vitesses de 67P")
vA67 = P["vP"] * P["dP"] / P["dA"]
vals = [val(c, "km") for c in Q["b5"]["choix"]]
V.cle(Q["b5"], [proche(v, round(vA67, 1)) for v in vals])
V.ok(proche(vals[1], round(P["vP"] * P["dA"] / P["dP"])) and proche(vals[2], P["vP"]) and proche(vals[3], round(P["vP"] * (P["dP"] / P["dA"]) ** 2, 1)), "b5 : distracteurs")
GMs, UA = 1.327e20, 1.496e11
vP_reel = math.sqrt(GMs * (2 / (P["dP"] * UA) - 1 / (a67 * UA))) / 1e3
V.ok(abs(vP_reel - P["vP"]) < 0.1, f"b5 : v_P = 34,3 km/s cohérent avec l'orbite (calcul : {vP_reel:.2f})")
V.ok(abs(P["dA"] / P["dP"] - 4.6) < 0.05, "b5 : rapport 4,6")
fl = fleches(FIG["b5_corrige"], "vecV")
lg = sorted(abs(f[3] - f[1]) for f in fl)
V.ok(len(fl) == 2 and proche(lg[1] / lg[0], P["dA"] / P["dP"], 5e-3), "b5 : vecteurs à l'échelle (rapport 5,68 / 1,24)")

# ====================================================================== quiz 3
V.titre("c1 : géostationnaire")
rg = r_orbite(T_SID)
vg = 2 * math.pi * rg / T_SID
V.ok(abs(vg / 1e3 - 3.07) < 0.005, f"c1 : v = {vg / 1e3:.3f} km/s")
V.vf(Q["c1"], False)
V.ok(proche(POINTS["c1"]["R"] / POINTS["c1"]["r"], 6371 / 42164), "c1 : Terre et orbite à l'échelle")

V.titre("c2 : conditions")
h_geo = (rg - R_T) / 1e3
V.ok(abs(rg / 1e3 - 42100) < 100 and abs(h_geo - 35800) < 50, f"c2 : r = {rg / 1e3:.0f} km, h = {h_geo:.0f} km")
V.cle(Q["c2"], [True, T_SID == 86400, abs(h_geo - 35800) < 50, False])

V.titre("c3 : masse de Saturne")
P = POINTS["c3"]
Ts = P["T_j"] * JOUR
Msat = 4 * math.pi ** 2 * P["r"] ** 3 / (G * Ts ** 2)
vals = [val(c, "kg") for c in Q["c3"]["choix"]]
V.cle(Q["c3"], [proche(v, deux_chiffres(Msat), 1e20) for v in vals])
V.ok(proche(vals[1], deux_chiffres(Msat / (4 * math.pi ** 2)), 1e19) and proche(vals[2], deux_chiffres(4 * math.pi ** 2 * P["r"] ** 3 / (G * P["T_j"] ** 2)), 1e30)
     and proche(vals[3], deux_chiffres(4 * math.pi ** 2 * (P["r"] / 1e3) ** 3 / (G * Ts ** 2)), 1e11), "c3 : distracteurs (4π², jours, km)")
V.ok(abs(Msat / M_T - 95) < 1, f"c3 : {Msat / M_T:.1f} masses terrestres")
V.ok("1{,}22 \\times 10^{6}\\ \\mathrm{km}" in Q["c3"]["enonce"] and proche(P["r"], 1.22e9), "c3 : r donné en km dans l'énoncé")

V.titre("c4 : programme Python")
sortie = executer(Q["c4"]["enonce"])
V.ok(sortie == "16758 10388", f"c4 : le programme affiche « {sortie} »")
V.cle(Q["c4"], [c.strip("`") == sortie for c in Q["c4"]["choix"]])
r_prop = rg * 6 * 3600 / T_SID
V.ok(Q["c4"]["choix"][2] == f"`{round(r_prop / 1e3)} {round((r_prop - R_T) / 1e3)}`"
     and Q["c4"]["choix"][3] == f"`{round(rg / 1e3)} {round(h_geo)}`", "c4 : distracteurs (proportionnalité, géostationnaire)")
V.ok("16\\,758" in FIG["c4_corrige"], "c4 : valeur sur la figure")

V.titre("c5 : erreur des 24 h")
d = (r_orbite(86400) - rg) / 1e3
V.ok(abs(d - 76.9) < 0.05, f"c5 : écart {d:.2f} km")
V.saisies(Q["c5"], d, tol=Q["c5"]["tolerance"])
V.ok(abs(rg / 1e3 * (86400 / T_SID - 1) - 115) < 1, "c5 : distracteur proportionnel 115 km")
V.ok(abs(r_orbite(86400) / 1e3 - 42227) < 1 and abs(100 * (r_orbite(86400) / rg - 1) - 0.18) < 0.005, "c5 : r' = 42 227 km, + 0,18 %")
V.ok(abs(360 * (1 - T_SID / 86400) - 0.98) < 0.01, "c5 : dérive de près de 1° par jour")

# ====================================================================== épreuve
V.titre("Épreuve : 51 Pegasi b")
P = POINTS["ex"]
Tb = P["T_j"] * JOUR
vb = 2 * math.pi * P["r"] / Tb
ab = vb ** 2 / P["r"]
Mb = 4 * math.pi ** 2 * P["r"] ** 3 / (G * Tb ** 2)
V.ok(abs(vb / 1e3 - 134.1) < 0.05, f"x2 : v = {vb / 1e3:.2f} km/s")
V.saisies(Q["x2"], vb / 1e3, tol=Q["x2"]["tolerance"])
V.ok(abs(P["r"] / Tb / 1e3 - 21.3) < 0.05, "x2 : distracteur sans 2π")
vals = [val(c, "m") for c in Q["x3"]["choix"][:1] + Q["x3"]["choix"][2:]]
V.ok(abs(ab - 2.3) < 0.05 and proche(vals[0], round(ab, 1)) and proche(vals[2], deux_chiffres(vb / P["r"]), 1e-7), f"x3 : a = {ab:.3f} m/s² ; distracteur v/r")
V.cle(Q["x3"], [True, ab == 0, False, False])
vals = [val(c, "kg") for c in Q["x5"]["choix"]]
V.cle(Q["x5"], [proche(v, deux_chiffres(Mb), 1e27) for v in vals])
V.ok(proche(vals[1], deux_chiffres(Mb / (4 * math.pi ** 2)), 1e26) and proche(vals[2], deux_chiffres(4 * math.pi ** 2 * P["r"] ** 3 / (G * P["T_j"] ** 2)), 1e38)
     and proche(vals[3], P["m"], 1e20), "x5 : distracteurs (4π², jours, masse de la planète)")
V.ok(abs(Mb / 1.99e30 - 1.06) < 0.005, f"x5 : M = {Mb / 1.99e30:.3f} M_S")
kb, km = Tb ** 2 / P["r"] ** 3, (P["T_merc_j"] * JOUR) ** 2 / P["r_merc"] ** 3
vm = 2 * math.pi * P["r_merc"] / (P["T_merc_j"] * JOUR) / 1e3
V.ok("47{,}8" in Q["x6"]["explication"] and "47{{,}}8" not in FIG["x6_corrige"] and "47{,}8" in FIG["x6_corrige"], "x6 : vitesse de Mercure 47,8 km/s (texte et figure)")
V.ok(abs(P["r_merc"] / P["r"] - 7.4) < 0.05 and abs(vm - 47.85) < 0.01 and abs(kb - 2.81e-19) < 0.01e-19 and abs(km - 2.98e-19) < 0.01e-19
     and abs(km / kb - 1.06) < 0.005, "x6 : rapports 7,4 ; 47,8 km/s ; 2,81 et 2,98 × 10⁻¹⁹ (6 %)")
V.cle(Q["x6"], [abs(P["r_merc"] / P["r"] - 7.4) < 0.05, vb / 1e3 < vm, abs(km / kb - 1) < 0.1, False])
F = G * 2.1e30 * P["m"] / P["r"] ** 2
V.ok(abs(F / 1e27 - 2.0) < 0.01 and abs(P["m"] * ab / 1e27 - 2.0) < 0.01, f"x7 : F = {F:.3e} N = m a")
V.saisies(Q["x7"], F / 1e27, tol=Q["x7"]["tolerance"])
Tp = P["T_j"] * 9 ** 1.5
V.ok(proche(9 ** 1.5, 27) and abs(Tp - 114.2) < 0.05, f"x8 : T' = {Tp:.2f} j")
V.cle(Q["x8"], [abs(float(re.search(r"\$([\d{},]+)\$", c).group(1).replace("{,}", ".")) - Tp) < 0.5 for c in Q["x8"]["choix"]])
V.ok([round(P["T_j"] * f, 1) for f in (9, 81, 3)] == [38.1, 342.6, 12.7], "x8 : distracteurs ×9, ×81, ×3")
fl = fleches(FIG["x6_corrige"], "vecV") + fleches(FIG["x6_corrige"], "vecN")
lg = [abs(f[2] - f[0]) for f in fl]
V.ok(len(fl) == 2 and abs(lg[0] / lg[1] - vb / 1e3 / vm) < 0.01, "x6 : vitesses à la même échelle")
V.ok("Stealth" not in FIG["ex_enonce"].replace("{Stealth[length=1.8mm]}-{Stealth[length=1.8mm]}", ""), "épreuve : figure du contexte sans vecteur")

# ====================================================================== relecture « en physicien » (02/12, 22 h 15)
V.titre("Perspective, sens de rotation et cotes")


def ordre(code, *morceaux):
    """Vrai si les morceaux apparaissent dans cet ordre dans le code TikZ (ordre de tracé = ordre de superposition)."""
    pos = [code.find(m) for m in morceaux]
    return all(p >= 0 for p in pos) and pos == sorted(pos)


c2 = FIG["c2_corrige"]
V.ok(ordre(c2, "otGreenDark,line width=1.0pt] (2.200,0) arc[start angle=0,end angle=180", "fill=otNavy!18",
           "otGreenDark,line width=1.0pt] (2.200,0) arc[start angle=0,end angle=-180"),
     "c2 : orbite verte, moitié arrière tracée AVANT la Terre (cachée), moitié avant APRÈS (devant la Terre)")
V.ok("dash pattern=on 2pt off 1.5pt] (0.750,0) arc[start angle=0,end angle=180" in c2,
     "c2 : moitié arrière de l'équateur terrestre en pointillés (cachée)")
k2 = math.sin(math.radians(FM.POINTS["c2"]["elev"]))
V.ok(f"ellipse ({2.2 * math.cos(math.radians(48.9)):.3f} and {2.2 * math.cos(math.radians(48.9)) * k2:.3f})" in c2
     and f"y radius={2.2 * k2:.3f}" in c2,
     "c2 : orbites orange et verte dans la même perspective (même rapport des axes)")
for nom in ("c3_enonce", "c3_corrige"):
    V.ok(ordre(FIG[nom], "arc[start angle=0,end angle=180,x radius=1.0", "ball color", "arc[start angle=0,end angle=-180,x radius=1.0"),
         f"{nom} : anneaux de Saturne, moitié arrière derrière la planète, moitié avant devant")
    V.ok("(0.000,0.000) -- (1.868,-1.308)" in FIG[nom], f"{nom} : la cote r part du CENTRE de Saturne")
for nom in ("ex_enonce", "x1_corrige", "x3_corrige"):
    V.ok("(0.000,0.000) -- (-2.049,0.746)" in FIG[nom], f"{nom} : la cote r part du CENTRE de l'étoile")
m = re.search(r"arc\[start angle=(\d+),end angle=(\d+),radius=[\d.]+\];\n\\node\[legO,anchor=south,align=center\] at \([\d.-]+,[\d.]+\) \{dérive vers l’ouest",
              FIG["c5_corrige"])
V.ok(m is not None and int(m.group(2)) < int(m.group(1)),
     "c5 : vu du pôle Nord, la dérive vers l'OUEST est tracée dans le sens horaire (angle décroissant)")

V.fin()
