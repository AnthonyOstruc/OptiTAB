# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Lumière : ondes et photons » (physique-chimie Première, notion 497).

Tout est recalculé avec les données des énoncés (h = 6,63e-34 J·s, c = 3,00e8 m/s, 1 eV = 1,60e-19 J) :
λ = c/ν et domaines, E = hc/λ en joules et en eV, N = P/E, écarts « niveau haut moins niveau bas » du lithium et de
l'oxygène, sens des transitions, nature des spectres ; les quatre programmes Python des énoncés sont EXÉCUTÉS et
leurs affichages comparés au texte et aux figures ; données absentes du cours, des exercices et de la fiche ;
distracteurs des saisies et des QCM = erreurs typiques (unités, addition des niveaux, durée oubliée…).

    python verif_quiz.py
"""
import contextlib
import io
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, FIG, POINTS = V.Q, V.FIG, V.FIGM.POINTS
EXO = V.QUIZ["quiz"][3]

# ---------------------------------------------------------------- données et relations du cours
H, C, E_CH = 6.63e-34, 3.00e8, 1.60e-19
LI = {1: -5.39, 2: -3.54, 3: -2.02, 4: -1.51}
OX = {1: -13.62, 2: -11.65, 3: -9.43}


def joules(lam_m):
    return H * C / lam_m


def ev(lam_nm):
    return joules(lam_nm * 1e-9) / E_CH


def lam_nm(de_ev):
    return H * C / (de_ev * E_CH) * 1e9


def proche(a, b, rel=0.005):
    return abs(a - b) <= rel * abs(b)


def sci(x):
    """Écriture « 5{,}38 \\times 10^{14} » à 3 chiffres significatifs."""
    m, e = f"{x:.2e}".split("e")
    return f"{m.replace('.', '{,}')} \\times 10^{{{int(e)}}}"


def sci2(x):
    m, e = f"{x:.1e}".split("e")
    return f"{m.replace('.', '{,}')} \\times 10^{{{int(e)}}}"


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


# ================================================================ structure
V.titre("Structure")
V.structure()
V.ok(all("::: attention Erreur fréquente" in q["explication"] for q in V.QUESTIONS), "chaque question signale une erreur fréquente")
V.ok(all(re.search(r"^1\. \*\*", q["explication"]) and "\n2. **" in q["explication"] for q in V.QUESTIONS),
     "chaque corrigé est rédigé en étapes numérotées")
V.ok(all("::: resultat" in q["explication"] for q in V.QUESTIONS), "chaque corrigé se termine par un résultat encadré")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_499.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_437.txt").read_text(encoding="utf-8")
tout = (cours + exos + fiche).lower()
romains = ("I", "II", "III", "IV", "V")
V.ok(all(f"## {r}. {p}" in cours for r, p in zip(romains, V.QUIZ["parties"])) and "## VI." not in cours,
     "parties = titres du cours (I à V)")
V.ok(EXO["parties"] == V.QUIZ["parties"], "l'épreuve couvre les cinq parties du cours")
for mot in ("wi-fi", "balise", "406", "blu-ray", "lithium", "feu d'artifice", "enseigne", "néon", "aurore",
            "oxygène", "1{,}31", "pixel", "halogène", "557", "630", "427", "13{,}62", "11{,}65", "9{,}43",
            "5{,}39", "fibre", "vélo", "280", "315"):
    V.ok(mot not in tout, f"« {mot} » absent du cours, des exercices et de la fiche")
V.ok(all(q.get("figure_corrige") for q in V.QUESTIONS), f"un schéma dans chacun des {len(V.QUESTIONS)} corrigés")
for n in ("b5_enonce", "c4_enonce", "ex_enonce"):
    V.ok(not any(s in FIG[n] for s in ("otGreen", "legV", "text=otGreenDark")), f"figure d'énoncé « {n} » sans vert")
V.ok(not any(s in FIG["ex_enonce"] for s in ("1{,}97", "2{,}22", "4{,}19", "631", "->")),
     "ex_enonce : niveaux et spectre seulement, aucune transition ni aucun écart")
textes_b5 = " ".join(re.findall(r"\{([^{}]*)\};", FIG["b5_enonce"]))
V.ok(not any(s in textes_b5 for s in ("610", "671", "lithium")), "b5_enonce : raies sans nom ni valeur")
V.ok(not any(s in FIG["c4_enonce"] for s in ("filament", "hélium", "laser")), "c4_enonce : spectres sans leur source")

# ================================================================ quiz 1
V.titre("Quiz 1 : ondes électromagnétiques et photons")
lam_wifi = C / 5.0e9
V.cle(Q["a1"], [False, False, False, 1e-3 < lam_wifi < 1])
V.ok(proche(lam_wifi, 0.06) and proche(POINTS["a1"], lam_wifi) and proche(C / 5.0, 6e7),
     "a1 : λ = 6,0 cm (micro-ondes, entre 1 mm et 1 m) ; sans conversion : 6 × 10⁷ m")
E_avant = joules(532e-9)
E_apres = joules(532e-9)  # même couleur : même longueur d'onde
V.vf(Q["a2"], proche(E_apres, 2 * E_avant))
V.ok(proche((2 * 1.0) / E_apres, 2 * (1.0 / E_avant)), "a2 : puissance doublée, même E : deux fois plus de photons")
lam_balise = C / 406e6
V.saisies(Q["a3"], lam_balise * 100, 0.2)
V.ok(proche(lam_balise, 0.739, 0.001) and proche(406e6 / C, 1.35, 0.005),
     "a3 : 0,739 m = 73,9 cm ; distracteurs 0,739 (en mètres), 7,39, 1,35 (ν/c)")
q = Q["a4"]
for g, d, nm in zip(q["gauche"], q["droite"], (300, 450, 700, 1550)):
    e = ev(nm)
    txt = (f"{e:.3f}" if e < 1 else f"{e:.2f}").replace(".", "{,}")
    nm_txt = "1\\,550" if nm == 1550 else str(nm)
    V.ok(f"{nm_txt}$ nm" in g and d == f"${txt}$ eV", f"a4 : {nm} nm ↔ {txt} eV")
V.ok(POINTS["a4"] == [(300, 4.14), (450, 2.76), (700, 1.78), (1550, 0.802)], "a4_corrige : points identiques aux calculs")
E405 = joules(405e-9)
N405 = 5.0e-3 / E405
E_rouge = joules(650e-9)
V.cle(Q["a5"], [proche(E405, 4.9e-19, 0.01), proche(joules(405e-9), 9.8e-19), proche(N405, 1.0e16, 0.03),
                5.0e-3 / E_rouge < N405, E405 > E_rouge])
V.ok(proche(POINTS["a5"]["E"], E405) and proche(POINTS["a5"]["N"], N405) and proche(5.0 / E405, 1.0e19, 0.03),
     "a5 : E = 4,91 × 10⁻¹⁹ J, N = 1,0 × 10¹⁶ /s ; en oubliant les mW : 10¹⁹ (mille fois trop)")
V.ok(proche(E405 / E_CH, 3.07, 0.002), "a5 : E = 3,07 eV")

# ================================================================ quiz 2
V.titre("Quiz 2 : niveaux d'énergie et spectres")
d21 = LI[2] - LI[1]
V.cle(Q["b1"], [False, round(d21, 2) == 1.85, False, False])
V.ok(round(abs(LI[2]) + abs(LI[1]), 2) == 8.93 and abs(LI[2]) == 3.54,
     "b1 : 1,85 eV émis ; distracteurs 8,93 (somme des valeurs absolues), 3,54 (un seul niveau), absorption (mauvais sens)")
lam_em = lam_nm(LI[2] - LI[1])
lam_abs = lam_nm(abs(LI[1] - LI[2]))
V.vf(Q["b2"], not proche(lam_em, lam_abs, 1e-9))
V.ok(abs(lam_em - 671) < 2, f"b2 : transition E2 ↔ E1 : {lam_em:.1f} nm, la raie rouge à 671 nm, dans les deux sens")
lam42 = lam_nm(LI[4] - LI[2])
V.saisies(Q["b3"], lam42, 1.5)
V.ok(abs(lam42 - 610) < 3 and proche(lam_nm(abs(LI[4]) + abs(LI[2])), 246, 0.005),
     f"b3 : {lam42:.1f} nm (raie mesurée 610 nm) ; distracteur 246 (niveaux additionnés), 6,12, 0,612")
V.ok(proche(POINTS["b3"], lam42), "b3_corrige : même longueur d'onde")
et = Q["b4"]["etapes"]
V.ok("décharge" in et[0] and "excités" in et[1] and "redescendent" in et[2] and "photon" in et[3] and "raies" in et[4],
     "b4 : décharge → excitation → désexcitation → photon → raies (étapes dans l'ordre)")
V.cle(Q["b5"], [True, False, True, abs(lam_nm(LI[2] - LI[1]) - 671) < 2, ev(671) > ev(610)])
V.ok(abs(lam_nm(LI[2] - LI[1]) - 671) < 2 and abs(lam_nm(LI[4] - LI[2]) - 610) < 3,
     "b5 : 671 nm = E2 → E1 (absorbée depuis l'état fondamental), 610 nm = E4 → E2 (pas d'absorption à froid)")

# ================================================================ quiz 3
V.titre("Quiz 3 : spectres et programmes")
V.cle(Q["c1"], ["filament" in ch.lower() for ch in Q["c1"]["choix"]])
q = Q["c2"]
code = programme(q["enonce"])
aff = float(executer(code))
V.vf(q, aff > 1e-3)
V.ok(proche(aff, 1.52e-19, 0.002) and proche(aff / E_CH, 0.949, 0.001) and proche(POINTS["c2"], aff),
     f"c2 : le programme affiche {aff:.3e} (joules) ; en eV : 0,949")
V.ok(courtes(code), "c2 : lignes de code courtes (téléphone)")
q = Q["c3"]
code = programme(q["enonce"])
aff = executer(code)
V.ok(aff == "641" and "641" not in q["enonce"], "c3 : le programme affiche 641 (absent de l'énoncé)")
V.saisies(q, int(aff), 0.4)
V.ok(proche(lam_nm(1.94), 640.8, 0.0005), "c3 : λ = 640,8 nm avant l'arrondi")
V.ok(courtes(code), "c3 : lignes de code courtes (téléphone)")
q = Q["c4"]
V.ok([d.split(" :")[0] for d in q["droite"]] == ["Spectre 1", "Spectre 2", "Spectre 3", "Spectre 4"]
     and "continue" in q["droite"][0] and "fond noir" in q["droite"][1] and "raies noires" in q["droite"][2]
     and "une seule raie" in q["droite"][3],
     "c4 : filament ↔ 1 (continu), tube ↔ 2 (émission), vapeur froide ↔ 3 (absorption), laser ↔ 4 (une raie)")
C4 = V.FIGM.C4
V.ok(C4[1][2] == C4[2][2] and C4[1][1] == "emission" and C4[2][1] == "absorption" and len(C4[3][2]) == 1
     and C4[0][1] == "continu", "c4_enonce : raies d'absorption de C aux places exactes des raies de B, une raie pour D")
q = Q["c5"]
code = programme(q["enonce"])
lignes = executer(code).split("\n")
V.ok(lignes == ["280 4.44 True", "315 3.95 True", "400 3.11 False", "700 1.78 False"]
     and all(f"`{l}`" in q["enonce"] for l in lignes), f"c5 : le programme affiche {lignes} (cité dans l'énoncé)")
V.cle(q, [ev(280) > 3.6 and ev(315) > 3.6, False, ev(700) < 3.6, ev(700) > ev(280), True])
V.ok(POINTS["c5"] == [(int(l.split()[0]), float(l.split()[1])) for l in lignes], "c5_corrige : barres identiques à l'affichage")
V.ok(courtes(code), "c5 : lignes de code courtes (téléphone)")

# ================================================================ épreuve
V.titre("Épreuve : les aurores polaires")
EX = {q["id"]: q for q in EXO["questions"]}
V.ok("427{,}8" in EXO["contexte"] and "557{,}7" in EXO["contexte"] and "630{,}0" in EXO["contexte"]
     and all(f"{v:.2f}".replace(".", "{,}").replace("-", "") in EXO["contexte"] for v in OX.values()),
     "contexte : trois raies et trois niveaux de l'oxygène")
nu = C / 557.7e-9
txt = [c.replace("$", "").replace(" Hz", "") for c in EX["x1"]["choix"]]
V.ok(txt == [sci(C / 557.7), sci(557.7e-9 * C), sci(nu), sci(1 / nu)],
     "x1 : choix = ν sans conversion, λ × c, ν juste, 1/ν")
V.cle(EX["x1"], [False, False, 3.75e14 < nu < 7.5e14 and proche(nu, 5.38e14, 0.001), False])
V.ok(proche(POINTS["x1"], nu), "x1_corrige : même fréquence")
V.vf(EX["x2"], proche(ev(557.7), 2 * ev(557.7)))
V.ok(round(ev(557.7), 2) == 2.23, "x2 : chaque photon vert : 2,23 eV")
l21 = lam_nm(OX[2] - OX[1])
V.saisies(EX["x3"], l21, 1.5)
V.ok(abs(l21 - 630.0) < 1.5 and proche(lam_nm(abs(OX[2]) + abs(OX[1])), 49, 0.01) and proche(POINTS["x3"], l21),
     f"x3 : {l21:.1f} nm ≈ raie rouge 630,0 nm ; distracteur 49 (niveaux additionnés), 6,31, 0,631")
d31, d32, d21o = OX[3] - OX[1], OX[3] - OX[2], OX[2] - OX[1]
V.ok((round(d31, 2), round(d32, 2), round(d21o, 2)) == (4.19, 2.22, 1.97) and abs(d32 + d21o - d31) < 1e-9,
     "x4 : écarts 4,19 = 2,22 + 1,97 eV")
V.cle(EX["x4"], [False, False, True, False])
V.cle(EX["x5"], [True, abs(lam_nm(d21o) - 630.0) < 1.5, False, True, ev(557.7) < ev(630.0)])
N = 2.0e-12 * 10 / joules(557.7e-9)
V.ok([c.strip("$") for c in EX["x6"]["choix"]]
     == [sci2(N / 10), sci2(N), sci2(joules(557.7e-9) / 2.0e-12), sci2(2.0e-12 * 10)],
     "x6 : choix = N par seconde (durée oubliée), N juste, E/P (rapport inversé), énergie reçue")
V.cle(EX["x6"], [False, proche(N, 5.6e7, 0.01), False, False])
V.ok(proche(POINTS["x6"], N), "x6_corrige : même nombre de photons")
l31 = lam_nm(d31)
V.cle(EX["x7"], [False, l31 < 400 and round(l31) == 297, False, False])
V.ok(proche(POINTS["x7"], l31) and round(lam_nm(d32)) == 560,
     f"x7 : E3 → E1 : {l31:.1f} nm (ultraviolet) ; distracteur 560 nm = E3 → E2")
q = EX["x8"]
code = programme(q["enonce"])
lignes = executer(code).split("\n")
V.ok(lignes == ["427.8 2.91", "557.7 2.23", "630.0 1.97"] and all(f"`{l}`" in q["enonce"] for l in lignes),
     f"x8 : le programme affiche {lignes} (cité dans l'énoncé)")
ecarts = (d21o, d32, d31)
correspond = [any(abs(float(l.split()[1]) - e) < 0.02 for e in ecarts) for l in lignes]
V.ok(correspond == [False, True, True], "x8 : 557,7 et 630,0 nm correspondent à des écarts de l'oxygène, pas 427,8 nm")
V.cle(q, [all(correspond), correspond == [False, True, True], ev(427.8) < ev(630.0), False])
V.ok(POINTS["x8"] == [(float(l.split()[0]), float(l.split()[1])) for l in lignes], "x8_corrige : tableau identique à l'affichage")
V.ok(courtes(code), "x8 : lignes de code courtes (téléphone)")

# ================================================================ figures
V.titre("Figures")
V.ok("73{,}9" in FIG["a3_corrige"], "a3_corrige : 73,9 cm")
V.ok("4{,}91" in FIG["a5_corrige"] and "1{,}0 \\times 10^{16}" in FIG["a5_corrige"], "a5_corrige : 4,91 × 10⁻¹⁹ J et 1,0 × 10¹⁶")
V.ok("612" in FIG["b3_corrige"] and "2{,}03" in FIG["b3_corrige"], "b3_corrige : 2,03 eV et 612 nm")
V.ok("1{,}52" in FIG["c2_corrige"] and "0{,}949" in FIG["c2_corrige"], "c2_corrige : 1,52 × 10⁻¹⁹ J puis 0,949 eV")
V.ok("640{,}8" in FIG["c3_corrige"] and "641" in FIG["c3_corrige"], "c3_corrige : 640,8 puis 641")
V.ok("5{,}6" in FIG["x6_corrige"] and "3{,}57" in FIG["x6_corrige"], "x6_corrige : 3,57 × 10⁻¹⁹ J et 5,6 × 10⁷")
V.ok("297" in FIG["x7_corrige"] and "4{,}19" in FIG["x7_corrige"], "x7_corrige : 4,19 eV et 297 nm")
for q in V.QUESTIONS:
    n = q["figure_corrige"]
    V.ok(n in FIG and "otGreenDark" in FIG[n], f"{n} : présente et en vert")
V.fin()
