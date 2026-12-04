# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Description d’un fluide au repos » (physique-chimie Première, notion 489).

Pressions absolues et surpressions, forces pressantes (F = P S, conversions d'aires), loi de Mariotte (P V constant,
graphique de P en fonction de 1/V, hyperbole), loi de la statique (pressions en profondeur, en altitude, variations
dans quatre fluides, manomètre en U, profondeur d'un capteur) recalculées ; forces à l'échelle, tracées depuis le centre
de la face pressée ; niveaux des vases et de l'arrosoir ; rayons des bulles en racine cubique des volumes ; distracteurs
des saisies = erreurs typiques.

    python verif_quiz.py
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif, lire  # noqa: E402

V = Verif(__file__)
Q, FIG, POINTS = V.Q, V.FIG, V.FIGM.POINTS
EXO = V.QUIZ["quiz"][3]
g, PATM, RHO_MER = 9.8, 1.013e5, 1025.0


def f(v):
    return f"{v:.3f}"


def fleche(nom, x0, y0, x1, y1):
    return f"({f(x0)},{f(y0)}) -- ({f(x1)},{f(y1)})" in FIG[nom]


def nombre(t):
    """Premier nombre d'un texte LaTeX ($3\\,060$, $1{,}2 \\times 10^{5}$, $-1{,}2 …)."""
    m = re.search(r"([+-]?)([\d\\,{}]+)(?: \\times 10\^\{(-?\d+)\})?", t.replace("$", ""))
    v = float(m.group(2).replace("\\,", "").replace("{,}", "."))
    if m.group(3):
        v *= 10 ** int(m.group(3))
    return -v if m.group(1) == "-" else v


# ================================================================ structure
V.titre("Structure")
V.structure()
V.ok(all("::: attention Erreur fréquente" in q["explication"] for q in V.QUESTIONS), "chaque question signale une erreur fréquente")
V.ok(all(re.search(r"^1\. \*\*", q["explication"]) and "\n2. **" in q["explication"] for q in V.QUESTIONS),
     "chaque corrigé est rédigé en étapes numérotées")
V.ok(all("::: resultat" in q["explication"] for q in V.QUESTIONS), "chaque corrigé se termine par un résultat encadré")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_491.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_429.txt").read_text(encoding="utf-8")
tout = cours + exos + fiche
romains = ("I", "II", "III", "IV")
V.ok(all(f"## {r}. {p}" in cours for r, p in zip(romains, V.QUIZ["parties"])) and "## V." not in cours,
     "parties = titres du cours (I à IV)")
V.ok(EXO["parties"] == V.QUIZ["parties"], "l'épreuve couvre les quatre parties du cours")
for mot in ("champagne", "compresseur", "aquarium", "arrosoir", "chips", "pompe à vélo", "soigneuse", "fosse",
            "conduite de gaz", "lac de montagne", "1\\,415", "6{,}5$ bar", "2{,}5\\ \\mathrm{cm^2}", "50\\ \\mathrm{cm^2}",
            "0{,}80 \\times 10^{5}", "22$ cm", "1\\,020", "12$ mL", "36$ mL", "0{,}90$ L", "700$ hPa", "8{,}0$ m",
            "6{,}0$ m", "1{,}5\\ \\mathrm{m^2}", "5{,}0\\ \\mathrm{cm^3}", "kPa", "30$ cm", "12{,}5$ mL"):
    V.ok(mot not in tout, f"« {mot} » absent du cours, des exercices et de la fiche")
V.ok(all(q.get("figure_corrige") for q in V.QUESTIONS), f"un schéma dans chacun des {len(V.QUESTIONS)} corrigés")
for n in ("a5_enonce", "b5_enonce", "c1_enonce", "c5_enonce", "ex_enonce"):
    V.ok(not any(s in FIG[n] for s in ("otGreen", "legV")), f"figure d'énoncé « {n} » sans vert")
V.ok("vec" not in FIG["a5_enonce"], "a5_enonce : aucune force dessinée")
V.ok(not re.search(r"15\$ m(?!L)", tout), "« 15$ m » (profondeur du lac) absent du cours, des exercices et de la fiche")
V.ok("domain" not in FIG["b5_enonce"] and "(80,400)" not in FIG["b5_enonce"], "b5_enonce : points seuls, ni droite ni prévision")
V.ok("P_A" not in FIG["c1_enonce"], "c1_enonce : aucune comparaison des pressions")
V.ok("$A$" not in FIG["c5_enonce"] and "P_A" not in FIG["c5_enonce"], "c5_enonce : ni points A et B ni relation")
V.ok("4{,}0" not in FIG["ex_enonce"] and "6{,}0" not in FIG["ex_enonce"], "ex_enonce : profondeurs du capteur et de la soigneuse non données")

# ================================================================ quiz 1
V.titre("Quiz 1 : deux échelles, pression et force pressante")
q = Q["a1"]
V.cle(q, ["plus vite" in c for c in q["choix"]])
V.ok("plus vite" in cours or "vitesse moyenne" in cours, "a1 : le cours relie température et vitesse moyenne")
V.vf(Q["a2"], False)
A2 = POINTS["a2"]
dp = 1000 * g * A2["H"] / 100
V.ok(abs(dp - 49) < 0.01 and "$49$ hPa" in Q["a2"]["explication"], f"a2 : surpression au fond = {dp:.1f} hPa")
Hc = A2["H"] * A2["ech"]
for d, L in zip(A2["z"], A2["L"]):
    y = Hc - d * A2["ech"]
    V.ok(fleche("a2_corrige", A2["W"], y, A2["W"] + L, y) and fleche("a2_corrige", 0, y, -L, y),
         f"a2_corrige : forces horizontales à {d * 100:g} cm, longueur {L:.3f} cm ∝ P = {(1013 + 98 * d):.1f} hPa")
V.ok(A2["L"] == sorted(A2["L"]) and A2["Lf"] > A2["L"][-1], "a2_corrige : forces croissantes avec la profondeur")
q = Q["a3"]
F = 6.0e5 * 2.5e-4
V.saisies(q, F, 1)
V.ok(abs(F - 150) < 1e-9 and abs(6.0e5 * 2.5 - 1.5e6) < 1e-6 and round(F / g) == 15, f"a3 : F = {F:g} N ; aire en cm² → 1,5e6 N")
V.ok(fleche("a3_corrige", 0.5, 0.6, 0.5, 0.6 + POINTS["a3"]["L"]) and abs(POINTS["a3"]["L"] - 1.5) < 1e-9,
     "a3_corrige : force verticale vers le haut depuis le bas du bouchon, 1,5 cm pour 150 N")
q = Q["a4"]
attendu = {"La masse volumique": "nombre d'entités", "La température": "vitesse moyenne",
           "La pression": "chocs", "Un gaz se comprime facilement": "espaces vides"}
V.ok(all(attendu[gch] in d for gch, d in zip(q["gauche"], q["droite"])), "a4 : associations conformes au cours")
V.ok(all(m in cours for m in ("agitation", "chocs des entités sur les parois", "compressible")), "a4 : notions présentes dans le cours")
q = Q["a5"]
P = 6.5 + 1.0
F1, F2 = P * 1e5 * 50e-4, 1.0e5 * 50e-4
V.ok(abs(F1 - 3750) < 1e-6 and abs(F2 - 500) < 1e-6 and abs(F1 - F2 - 3250) < 1e-6 and abs(6.5e5 * 50e-4 - 3250) < 1e-6,
     f"a5 : P = {P} bar, F1 = {F1:g} N, F2 = {F2:g} N, bilan = {F1 - F2:g} N = surpression × S")
V.cle(q, [abs(P - 7.5) < 1e-9, abs(P - 5.5) < 1e-9, abs(F1 - 3.75e3) < 1, abs(F1 - F2 - 3.25e3) < 1, False])
A5 = POINTS["a5"]
for i, (dep, L) in enumerate(zip((-0.06, 0.06, 0.0), A5["L"])):
    c = 0.85 + 2.25 * i
    V.ok(fleche("a5_corrige", c, dep, c, dep + L), f"a5_corrige : vignette {i + 1}, force de {L * 1000:+g} N depuis sa face")
V.ok(A5["L"][0] > 0 and A5["L"][1] < 0 and abs(A5["L"][0] + A5["L"][1] - A5["L"][2]) < 1e-9,
     "a5_corrige : air de la cuve vers l'extérieur, air extérieur vers l'intérieur, bilan = somme")

# ================================================================ quiz 2
V.titre("Quiz 2 : la loi de Mariotte")
q = Q["b1"]
P2 = 1020 * 12 / 36
V.cle(q, [abs(nombre(c) - P2) < 0.5 for c in q["choix"]])
V.ok(abs(nombre(q["choix"][0]) - 1020 * 3) < 1 and abs(nombre(q["choix"][3]) - 1020 / 9) < 1, "b1 : distracteurs ×3 et ÷9")
B1 = POINTS["b1"]
V.ok(abs(B1["V2"] * B1["ech"] - 3 * B1["V1"] * B1["ech"]) < 1e-9 and abs(B1["P2"] - 340) < 1e-9,
     "b1_corrige : seringues à l'échelle (36 mL = 3 × 12 mL)")
V.vf(Q["b2"], False)
q = Q["b3"]
V2 = 1010 * 0.90 / 700
V.saisies(q, V2, 0.01)
V.ok(abs(700 * 0.90 / 1010 - 0.624) < 0.001, f"b3 : V2 = {V2:.4f} L ; rapport inversé = 0,624 L")
B3 = POINTS["b3"]
V.ok(abs(B3["V2"] - V2) < 1e-12 and abs(B3["k"] / B3["V2"] - 700) < 1e-9 and f"{B3['k']:g}/x" in FIG["b3_corrige"],
     "b3_corrige : hyperbole P = 909/V passant par les deux états")
q = Q["b4"]
V.ok(len(q["etapes"]) == 4 and q["etapes"][0].startswith("Vérifier") and "P_1 V_1 = P_2 V_2" in q["etapes"][1],
     "b4 : conditions d'abord, puis la loi, puis l'inconnue, puis le calcul")
q = Q["b5"]
B5 = POINTS["b5"]
prod = [v * p for v, p in zip(B5["V"], B5["P"])]
Pp = prod[0] / 12.5
V.ok(len(set(prod)) == 1 and prod[0] == 5000 and Pp == 400, f"b5 : P V = {prod} ; P(12,5 mL) = {Pp:g} kPa")
V.cle(q, [len(set(prod)) == 1 and abs(prod[0] - 5.0e3) < 1e-9, False, abs(Pp - 400) < 1e-9, False, False])
V.ok("5*x" in FIG["b5_corrige"] and "(80,400)" in FIG["b5_corrige"] and all(f"({1000 / v:g},{p})" in FIG["b5_enonce"]
                                                                            for v, p in zip(B5["V"], B5["P"])),
     "b5 : points mesurés, droite de pente 5 kPa·L et point prévu (80 ; 400)")

# ================================================================ quiz 3
V.titre("Quiz 3 : la loi fondamentale de la statique")
q = Q["c1"]
V.cle(q, [c.startswith("$P_A = P_B = P_C$") for c in q["choix"]])
V.ok(abs(1000 * g * 0.30 - 2940) < 1e-6 and "2{,}9 \\times 10^{3}" in q["explication"], "c1 : ρgh = 2,9e3 Pa")
C1 = POINTS["c1"]
h = C1["h"]
V.ok(FIG["c1_enonce"].count(f",{f(h)})") >= 6 and abs(C1["ech"] * 30 - h) < 1e-9, "c1 : même hauteur d'eau dessinée dans les trois récipients")
V.vf(Q["c2"], False)
C2 = POINTS["c2"]
yu, yl = C2["murs"]
V.ok(0 < yl < yu < C2["niveau"] < 2.0, "c2 : le bec part du bas du réservoir et le niveau est sous ses bords")
V.ok(f"({f(C2['bec'][0])},{f(C2['niveau'])}) -- ({f(C2['bec'][1])},{f(C2['niveau'])})" in FIG["c2_corrige"]
     and f"(0,{f(C2['niveau'])}) -- (2.2,{f(C2['niveau'])})" in FIG["c2_corrige"], "c2_corrige : surfaces du réservoir et du bec au même niveau")
q = Q["c3"]
PB = 0.80e5 + 1000 * g * 15
V.saisies(q, PB / 1e5, 0.03)
V.ok(abs(PB - 2.27e5) < 1 and abs((PATM + 1000 * g * 15) / 1e5 - 2.483) < 0.001, f"c3 : P_B = {PB:.0f} Pa ; avec 1,013 → 2,48")
C3 = POINTS["c3"]
V.ok(abs(C3["PB"] - PB) < 1e-9 and abs(C3["ech"] * C3["h"] - 2.25) < 1e-9, "c3_corrige : profondeur de 15 m à l'échelle")
q = Q["c4"]
dz = {"Descendre de $10$ m dans l'eau": (1000, -10), "Descendre de $1{,}0$ m dans du mercure": (13600, -1.0),
      "Descendre de $2{,}0$ m dans de l'huile": (920, -2.0), "Monter de $100$ m dans l'air": (1.2, 100)}
for gch, d in zip(q["gauche"], q["droite"]):
    rho, z = dz[gch]
    dP = -rho * g * z
    V.ok(abs(nombre(d) - dP) / abs(dP) < 0.05, f"c4 : {gch} → {dP:+.4g} Pa (affiché {d})")
vals = [nombre(d) for d in q["droite"]]
V.ok(len(set(vals)) == 4 and min(abs(a - b) / max(abs(a), abs(b)) for i, a in enumerate(vals) for b in vals[i + 1:]) > 0.2,
     "c4 : quatre variations bien distinctes")
q = Q["c5"]
C5 = POINTS["c5"]
dP = 1000 * g * 0.22
V.ok(abs(dP - 2156) < 1e-6 and abs(C5["dP"] - dP) < 1e-9, f"c5 : ρgh = {dP:.0f} Pa = {dP / 100:.1f} hPa")
V.cle(q, [C5["yR"] > C5["yL"], abs(dP / 100 - 22) < 1, abs(dP - 2.2e5) < 1e3, 13.6 < 1, True])
V.ok(abs(1000 * g * 22 - 2.2e5) / 2.2e5 < 0.03, "c5 : 2,2e5 Pa = h laissée en centimètres")
V.ok(abs(C5["yR"] - C5["yL"] - 22 * C5["ech"]) < 1e-9, "c5 : dénivellation de 22 cm à l'échelle (surface de droite plus haute)")

# ================================================================ épreuve
V.titre("Épreuve de synthèse : le bassin d'un aquarium public")
EX = POINTS["ex"]
q = Q["x1"]
V.cle(q, ["au contact" in c for c in q["choix"]])
V.vf(Q["x2"], True)
V.ok(f"({f(EX['M'])},{f(0)}) circle" in FIG["ex_enonce"] and f"({f(EX['N'])},{f(0)}) circle" in FIG["ex_enonce"]
     and EX["fen"][0] < EX["N"] < EX["fen"][1], "x2 : M au pied de la paroi et N au centre de la baie, même niveau")
Pf = PATM + RHO_MER * g * 8.0
V.saisies(Q["x3"], Pf / 1e5, 0.02)
V.ok(abs(RHO_MER * g * 8.0 - 80360) < 1e-6 and abs(Pf - 1.8166e5) < 1, f"x3 : ρgH = 80 360 Pa ; P_fond = {Pf:.0f} Pa")
Feau = Pf * 1.5
V.saisies(Q["x4"], Feau / 1e5, 0.03)
Fair = PATM * 1.5
V.ok(abs(Fair - 1.5195e5) < 1 and abs((Feau - Fair) - 80360 * 1.5) < 1e-6, f"x4/x8 : F_eau = {Feau:.4g} N, F_air = {Fair:.4g} N")
P1 = PATM + RHO_MER * g * 6.0
V2b = 5.0 * P1 / PATM
V.saisies(Q["x5"], V2b, 0.05)
V.ok(abs(P1 - 1.6157e5) < 1 and abs(5.0 * PATM / P1 - 3.13) < 0.01, f"x5 : P1 = {P1:.0f} Pa ; V2 = {V2b:.3f} cm³ ; inverse 3,13")
rapport = P1 / PATM
prof_double = PATM / (RHO_MER * g)
V.cle(Q["x6"], [True, abs(rapport - 2) < 0.05, True, False, True])
V.ok(abs(rapport - 1.595) < 0.001 and 9.9 < prof_double < 10.2, f"x6 : rapport des volumes {rapport:.3f} ; doublement vers {prof_double:.1f} m")
X5 = POINTS["x5"]
V.ok(abs((X5["r2"] / X5["r1"]) ** 3 - V2b / 5.0) < 1e-9, "x5_corrige : rayons des bulles dans le rapport des racines cubiques des volumes")
X6 = POINTS["x6"]
V.ok(abs(X6["w2"] / X6["w1"] - rapport) < 0.01, "x6_corrige : boîtes de largeurs dans le rapport des volumes (même hauteur)")
hc = (1.415e5 - PATM) / (RHO_MER * g)
V.saisies(Q["x7"], hc, 0.05)
V.ok(abs(1.415e5 / (RHO_MER * g) - 14.09) < 0.01 and abs(EX["capteur"] - hc) < 0.01,
     f"x7 : h = {hc:.3f} m ; sans P_atm 14,1 m ; capteur dessiné à 4,0 m")
q = Q["x8"]
V.cle(q, [abs(nombre(c) - (Feau - Fair)) < 0.06e5 and "bas" in c for c in q["choix"]])
V.ok(abs(nombre(q["choix"][3]) - (Feau + Fair)) < 0.06e5, "x8 : distracteur = somme des forces")
X4 = POINTS["x4"]
V.ok(abs(X4["Feau"] - Feau) < 1e-6 and abs(X4["Fair"] - Fair) < 1e-6, "x4/x8 : forces des figures = forces calculées")
for i, (dep, L) in enumerate(zip((0.06, -0.06, 0.0), X4["L"])):
    c = 0.85 + 2.1 * i
    V.ok(fleche("x8_corrige", c, dep, c, dep + L), f"x8_corrige : vignette {i + 1}, {L:+.3f} cm depuis sa face")
V.ok(fleche("x4_corrige", 0.85, 0.06, 0.85, 0.06 + X4["L"][0]), "x4_corrige : force de l'eau depuis la face supérieure, vers le bas")
V.ok(abs(sum(X4["L"][:2]) - X4["L"][2]) < 1e-9 and X4["L"][2] < 0, "x8_corrige : bilan vers le bas = somme des deux forces")
V.ok(abs(EX["H"] * EX["ech"] - 2.4) < 1e-9 and abs(EX["plongeuse"] - 6.0) < 1e-9, "ex_enonce : bassin de 8,0 m à l'échelle, soigneuse à 6,0 m")

# ================================================================ figures
V.titre("Figures")
for q in V.QUESTIONS:
    n = q["figure_corrige"]
    V.ok(n in FIG and "otGreenDark" in FIG[n], f"{n} : présente et en vert")
V.fin()
