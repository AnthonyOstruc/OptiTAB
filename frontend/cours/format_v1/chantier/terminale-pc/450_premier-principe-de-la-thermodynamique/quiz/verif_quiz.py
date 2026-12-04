# -*- coding: utf-8 -*-
"""Vérifications du quiz « Premier principe de la thermodynamique » (notion 450).

Toutes les réponses refaites par le calcul (ΔU = W + Q, ΔEm + ΔU = 0, m c Δθ, m L, températures d'équilibre,
rendement, ébullition), distracteurs reproduits, figures relues dans le code TikZ (molécules et flèches dans leur
boîte, glaçon plus petit à la même température, diagrammes d'énergie, barres à l'échelle, courbes calculées),
énoncés sans vert, données absentes du cours et des exercices.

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
G, CE = 9.81, 4180


def proche(a, b, tol=1e-9):
    return abs(a - b) <= tol


def val(choix):
    """« $3{,}65 \\times 10^{5}\\ \\mathrm{J}$ » -> 365000 ; « $\\Delta U = -550\\ ... » -> -550."""
    m = re.search(r"([+-]?)(\d+(?:\\,\d+)?(?:\{,\}\d+)?)(?: \\times 10\^\{(-?\d+)\})?\\ ", choix)
    v = float(m.group(2).replace("\\,", "").replace("{,}", "."))
    v = v * 10 ** int(m.group(3)) if m.group(3) else v
    return -v if m.group(1) == "-" else v


V.titre("Structure")
V.structure()
V.ok(all("::: resultat" in q["explication"] for q in V.QUESTIONS), "chaque question a un résultat")
V.ok(all("::: attention Erreur fréquente" in q["explication"] for q in V.QUESTIONS),
     "chaque question signale une erreur fréquente")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_451.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
V.ok(all(f"## {n}. {p}" in cours for n, p in zip(("I", "II", "III"), V.QUIZ["parties"])), "parties = titres du cours")
for mot in ("chauffe-plat", "paraffine", "granit", "perceuse", "cycliste", "friteuse", "forgeron", "fer à cheval",
            "inox", "aquarium", "grille-pain", "avion", "kérosène", "pâte à modeler", "congélateur",
            "1\\,800", "320\\ \\mathrm{g}", "850", "75\\ ^\\circ", "900\\ \\mathrm{J}", "600\\ \\mathrm{W}"):
    V.ok(mot not in cours and mot not in exos, f"donnée « {mot} » absente du cours et des exercices")
VERTS_STYLES = ("legV", "coteV", "boiteV", "recu", "otGreen", "GUIDE_V")
for q in V.QUESTIONS:
    for nom in [q.get("figure")] + q.get("choix_figures", []):
        if nom:
            V.ok(not any(m in FIG[nom] for m in VERTS_STYLES), f"{q['id']} : figure « {nom} » sans aucun style vert")
V.ok(not any(m in FIG["ex_enonce"] for m in VERTS_STYLES), "épreuve : figure du contexte sans aucun style vert")


def fleches_dans(liste, L, boite, ox=0.0, marge=0.1, ecart=0.2):
    """Chaque flèche (x, y, angle) reste dans la boîte et loin des autres molécules."""
    x0, y0, x1, y1 = boite
    bon = True
    for i, (x, y, a) in enumerate(liste):
        tx, ty = x + ox + L * math.cos(math.radians(a)), y + L * math.sin(math.radians(a))
        bon &= x0 + marge <= tx <= x1 - marge and y0 + marge <= ty <= y1 - marge
        bon &= all(math.hypot(tx - (u + ox), ty - v) >= ecart for j, (u, v, _) in enumerate(liste) if j != i)
    return bon


# ====================================================================== quiz 1
V.titre("a1 : fusion à 0 °C")
V.vf(Q["a1"], True)
p = POINTS["a1"]
V.ok(p["a_fin"] < p["a_debut"], "a1 : glaçon plus petit dix minutes plus tard")
V.ok(FIG["a1_enonce"].count("{$0\\ ^\\circ$C}") == 2, "a1 : le thermomètre indique 0 °C dans les deux verres")
c = POINTS["a1c"]
V.ok(len(c["solide"]) == len(c["liquide"]) == 12, "a1 : 12 molécules dans chaque boîte")
V.ok(fleches_dans(c["solide"], c["L"], (0, 0, 2.2, 1.6)) and fleches_dans(c["liquide"], c["L"], (3.0, 0, 5.2, 1.6), ox=3.0),
     "a1 : flèches d'agitation dans leur boîte, loin des autres molécules")
V.ok(FIG["a1_corrige"].count("\\draw[vit]") == 24 and len(set(re.findall(r"\\draw\[vit\] \S+ -- \S+", FIG["a1_corrige"]))) == 24,
     "a1 : une flèche par molécule, de même longueur (même température)")
lg = [math.hypot(float(b[0]) - float(a[0]), float(b[1]) - float(a[1]))
      for a, b in [((m[0], m[1]), (m[2], m[3])) for m in re.findall(r"\\draw\[vit\] \((-?[\d.]+),(-?[\d.]+)\) -- \((-?[\d.]+),(-?[\d.]+)\)", FIG["a1_corrige"])]]
V.ok(len(lg) == 24 and max(lg) - min(lg) < 2e-3, "a1 : agitation identique dans la glace et dans l'eau liquide")
V.ok(FIG["a1_corrige"].count("\\draw[liaison]") == 17 + 5, "a1 : 17 liaisons dans le cristal, 5 seulement dans le liquide")

V.titre("a2 : énergie mécanique et énergie interne")
V.ok(len(Q["a2"]["gauche"]) == 4 and "E_{\\mathrm{m}}" in Q["a2"]["droite"][0] and "E_{\\mathrm{m}}" in Q["a2"]["droite"][1]
     and "$U$" in Q["a2"]["droite"][2] and "$U$" in Q["a2"]["droite"][3], "a2 : vitesse et altitude dans Em ; agitation et liaisons dans U")
cx, cy, r = POINTS["a2"]["cercle"]
V.ok(all(math.hypot(x - cx, y - cy) <= r - 0.15 for x, y in POINTS["a2"]["kero"]), "a2 : molécule de kérosène dans la loupe")
V.ok(all(math.hypot(x + 0.3 * math.cos(math.radians(a)) - cx, y + 0.3 * math.sin(math.radians(a)) - cy) <= r - 0.1
         and math.hypot(x - cx, y - cy) <= r - 0.15 for x, y, a in POINTS["a2"]["air"]), "a2 : molécules d'air et flèches dans la loupe")

V.titre("a3 : quand U augmente")
V.cle(Q["a3"], [True, False, True, True, False])

V.titre("a4 : bougie chauffe-plat")
p = POINTS["a4"]
E4 = 12 * 42e3
P4 = E4 / (4.0 * 3600)
V.ok(proche(P4, 35.0, 1e-9) and proche(p["P"], P4), f"a4 : P = {P4:.1f} W")
V.saisies(Q["a4"], P4, tol=Q["a4"]["tolerance"])
V.ok(round(E4 / 4.0 / 1e3) == 126 and round(E4 / 240) == 2100 and round(E4 / 14400 / 1e3, 3) == 0.035,
     "a4 : distracteurs heures (126), minutes (2 100), kilowatts (0,035)")

V.titre("a5 : énergie totale constante")
ch = POINTS["a5"]["choix"]
tot0 = sum(POINTS["a5"]["avant"])
justes = [n for n, (u, e) in ch.items() if proche(u + e, tot0) and e == 0 and u > POINTS["a5"]["avant"][0]]
V.ok(justes == ["a5_c"] and Q["a5"]["choix_figures"][Q["a5"]["bonne"]] == "a5_c", "a5 : seul a5_c garde E constante avec Em = 0 à l'arrêt")
V.ok(not proche(sum(ch["a5_a"]), tot0) and not proche(sum(ch["a5_b"]), tot0) and not proche(sum(ch["a5_d"]), tot0),
     "a5 : les trois autres diagrammes violent la conservation de E")
V.ok("rectangle (2.800,2.000)" in FIG["a5_corrige"] and "(0.15,2.0) -- (3.05,2.0)" in FIG["a5_corrige"],
     "a5 : corrigé, barre « après » de même hauteur totale, repère de E constante")

# ====================================================================== quiz 2
V.titre("b1 : sens du transfert thermique")
V.vf(Q["b1"], False)
V.ok("\\draw[recu] (3.0,1.22) -- (3.0,0.40)" in FIG["b1_corrige"] and "(3.0,1.52) circle" in FIG["b1_corrige"],
     "b1 : flèche Q de la bille (60 °C) vers le bloc (10 °C)")

V.titre("b2 : modes et signes")
V.ok(Q["b2"]["droite"] == ["$W > 0$", "$Q > 0$", "$Q < 0$", "$W < 0$"], "b2 : grille-pain W>0, aquarium Q>0, lait Q<0, gaz W<0")

V.titre("b3 : ΔU = W + Q")
p = POINTS["b3"]
V.ok(p["dU"] == 550, "b3 : ΔU = −350 + 900 = +550 J")
vals = [val(c) for c in Q["b3"]["choix"]]
V.ok(vals == [550, 1250, -550, -1250], f"b3 : choix {vals} = juste, travail compté +, signes inversés")
V.cle(Q["b3"], [v == p["dU"] for v in vals])

V.titre("b4 : perceuse en régime permanent")
p = POINTS["b4"]
Q4 = -(600 * 60 - 450 * 60)
V.ok(Q4 == -9000 == p["Q"], f"b4 : Q = {Q4} J")
V.saisies(Q["b4"], Q4 / 1e3, tol=Q["b4"]["tolerance"])
V.ok((600 + 450) * 60 / 1e3 == 63, "b4 : distracteur somme des puissances (63 kJ)")

V.titre("b5 : cycliste")
p = POINTS["b5"]
dEc = 0.5 * 85 * (15 ** 2 - 5 ** 2)
dEp = -85 * G * 120
dU5 = -(dEc + dEp)
V.ok(dEc == 8500 and abs(dEp + 100062) < 1 and abs(dU5 - 91562) < 1 and proche(p["dU"], dU5, 1e-6), f"b5 : ΔU = {dU5:.0f} J")
V.saisies(Q["b5"], dU5 / 1e3, tol=Q["b5"]["tolerance"])
V.ok(round(-dEp / 1e3) == 100 and round((-dEp + dEc) / 1e3, 1) == 108.6, "b5 : distracteurs 100 et 108,6 kJ")
k = p["k"]
V.ok(f"rectangle ({2.6 + dEc / 1e3 * k:.3f},1.35)" in FIG["b5_corrige"] and f"({2.6 + dEp / 1e3 * k:.3f},0.45)" in FIG["b5_corrige"]
     and f"rectangle ({2.6 + dU5 / 1e3 * k:.3f},0.15)" in FIG["b5_corrige"], "b5 : barres ΔEc, ΔEpp, ΔU à l'échelle")
(b0, b1), = [p["v1_fleche"]]
lv1 = math.hypot(b1[0] - b0[0], b1[1] - b0[1])
m2 = re.search(r"\\draw\[vecN\] \(4\.55,([\d.]+)\) -- \(([\d.]+),", FIG["b5_enonce"])
lv2 = float(m2.group(2)) - 4.55
V.ok(abs(lv2 / lv1 - 3.0) < 0.01, "b5 : flèche v2 trois fois plus longue que v1 (15 et 5,0 m/s)")
V.ok(abs((b1[1] - b0[1]) / (b1[0] - b0[0]) - (0.3 - 2.0) / 4.2) < 1e-6, "b5 : v1 parallèle à la pente")

# ====================================================================== quiz 3
V.titre("c1 : écart en °C et en K")
V.vf(Q["c1"], False)
V.ok("$293{,}15$ K" in FIG["c1_corrige"] and "$308{,}15$ K" in FIG["c1_corrige"] and proche(308.15 - 293.15, 15, 1e-9),
     "c1 : 293,15 K et 308,15 K, écart de 15 K")

V.titre("c2 : friteuse")
dU2 = 1.2 * 2000 * (170 - 18)
vals = [val(c) for c in Q["c2"]["choix"]]
att = [dU2, dU2 * 1e3, 1.2 * 2000 * 170, 1.2 * CE * 152]
V.ok(abs(dU2 - 364800) < 1 and all(abs(v - a) / a < 0.005 for v, a in zip(vals, att)), f"c2 : choix {vals}")
V.cle(Q["c2"], [abs(v - dU2) / dU2 < 0.005 for v in vals])

V.titre("c3 : aluminium dans le calorimètre")
p = POINTS["c3"]
tf = (0.400 * CE * 15 + 0.250 * 897 * 75) / (0.400 * CE + 0.250 * 897)
V.ok(abs(tf - 22.10) < 0.01 and proche(p["thf"], tf), f"c3 : θf = {tf:.2f} °C")
V.cle(Q["c3"], [True, True, False, True, False])
V.ok(round(75 - tf, 1) == 52.9 and round(tf - 15, 1) == 7.1 and round(0.400 * CE / (0.250 * 897), 1) == 7.5,
     "c3 : −52,9 °C pour l'aluminium, +7,1 °C pour l'eau, capacités dans un rapport 7,5")
V.ok(f"{{{tf:.3f}}}" in FIG["c3_corrige"], "c3 : asymptote verte à θf")

V.titre("c4 : bac à glaçons")
Q4c = -(0.320 * CE * 22 + 0.320 * 334e3)
V.ok(abs(Q4c + 136307) < 1 and proche(POINTS["c4"]["Q"], Q4c, 1e-6), f"c4 : Q = {Q4c:.0f} J")
V.saisies(Q["c4"], Q4c / 1e3, tol=Q["c4"]["tolerance"])
V.ok(round(0.320 * CE * 22 / 1e3, 1) == 29.4 and round(0.320 * 334, 1) == 106.9 and round(0.320 * 334 - 0.320 * CE * 22 / 1e3, 1) == 77.5,
     "c4 : 29,4 et 106,9 kJ ; distracteur différence 77,5")
V.ok(f"({0.320 * CE * 22 / 1e3:.3f},0)" in FIG["c4_corrige"] and f"({-Q4c / 1e3:.3f},0)" in FIG["c4_corrige"], "c4 : courbe à l'échelle")

V.titre("c5 : fer à cheval")
tf5 = (5.0 * CE * 16 + 0.400 * 444 * 850) / (5.0 * CE + 0.400 * 444)
V.ok(abs(tf5 - 23.03) < 0.01 and proche(POINTS["c5"]["thf"], tf5), f"c5 : θf = {tf5:.2f} °C")
V.saisies(Q["c5"], tf5, tol=Q["c5"]["tolerance"])
faux = (5.0 * CE * 16 - 0.400 * 444 * 850) / (5.0 * CE - 0.400 * 444)
V.ok(round(faux, 2) == 8.85 and round((5.0 * 16 + 0.4 * 850) / 5.4, 1) == 77.8, "c5 : distracteurs signe (8,85) et sans c (77,8)")
dUe = 5.0 * CE * (tf5 - 16)
V.ok(round(dUe / 1e3) == 147 and round(5.0 * CE / (0.4 * 444)) == 118, "c5 : 147 kJ échangés ; capacités dans un rapport près de 120")
d = dUe / 1e3 * POINTS["c5"]["k"]
V.ok(f"({2.6 - d:.3f},0.75) rectangle (2.6,1.05)" in FIG["c5_corrige"] and f"(2.6,0.0) rectangle ({2.6 + d:.3f},0.3)" in FIG["c5_corrige"],
     "c5 : barres opposées de même longueur (ΔU fer = −ΔU eau)")

# ====================================================================== épreuve
V.titre("Épreuve : la casserole oubliée sur le feu")
p = POINTS["ex"]
V.cle(Q["x1"], [True, False, False, False])
V.vf(Q["x2"], False)
V.ok(len(Q["x3"]["etapes"]) == 5, "x3 : 5 étapes")
Qx = (2.0 * CE + 0.600 * 500) * 88
V.ok(abs(Qx - 762080) < 1e-6 and proche(p["Q"], Qx, 1e-6), f"x4 : Q = {Qx:.0f} J")
V.saisies(Q["x4"], Qx / 1e3, tol=Q["x4"]["tolerance"])
V.ok(round(2.0 * CE * 88 / 1e3) == 736 and round((2.0 * CE + 300) * 100 / 1e3) == 866, "x4 : distracteurs 736 et 866 kJ")
V.ok(round(p["qe"], 1) == 735.7 and round(p["qc"], 1) == 26.4, "x4 : barres eau 735,7 kJ et casserole 26,4 kJ")
dt = Qx / (0.70 * 1800)
V.ok(abs(dt - 604.8) < 0.1 and abs(dt / 60 - 10.08) < 0.01, f"x5 : Δt = {dt:.1f} s = {dt / 60:.2f} min")
V.saisies(Q["x5"], dt / 60, tol=Q["x5"]["tolerance"])
V.ok(round(Qx / 1800 / 60, 1) == 7.1 and round(Qx * 0.7 / 1800 / 60, 1) == 4.9, "x5 : distracteurs 7,1 et 4,9 min")
mv = 0.70 * 1800 * 600 / 2257e3
V.ok(abs(mv - 0.33496) < 1e-4 and proche(p["m_vap"], mv), f"x6 : m = {mv * 1e3:.1f} g")
V.saisies(Q["x6"], mv * 1e3, tol=Q["x6"]["tolerance"])
V.ok(round(1800 * 600 / 2257e3 * 1e3) == 479 and round(2.0 - mv, 2) == 1.67, "x6 : distracteur sans rendement 479 g ; reste 1,67 kg")
V.ok(abs(p["t1"] - dt / 60) < 1e-9 and abs(p["t2"] - p["t1"] - 10) < 1e-9, "x6 : courbe, chauffage 10,1 min puis palier de 10 min")
Q7 = (1.67 * CE + 0.600 * 500) * (40 - 100)
V.ok(abs(Q7 + 436836) < 1 and proche(p["Q7"], Q7, 1e-6), f"x7 : Q = {Q7:.0f} J")
V.saisies(Q["x7"], Q7 / 1e3, tol=Q["x7"]["tolerance"])
V.ok(round(1.67 * CE * 60 / 1e3) == 419, "x7 : distracteur sans casserole (−419 kJ)")
V.cle(Q["x8"], [True, True, False, False, True])
V.ok(abs(2257 / (4.18 * 88) - 6.14) < 0.01, "x8 : vaporisation 6,1 fois plus coûteuse que le chauffage de 12 à 100 °C")

V.fin()
