# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Les constituants de l'atome » (physique-chimie 3e, notion 519).

Chaque clé est recalculée : compositions (Z, A − Z, électrons) et charges, neutralité, notations ^A_Z X lues
dans le texte, isotopes, ions (électrons perdus ou gagnés, signe), rapports de tailles et masses avec des fractions
exactes, ordre des tailles par les logarithmes. Réalisme : isotopes réellement présents dans la nature, taille du noyau
de zinc par la formule r ≈ 1,2 fm × A^(1/3), masse du fluor cohérente entre c2 et c3.
Schémas : protons, neutrons et électrons recomptés dans le code TikZ ; échelle de b4 recalculée. Structure, parties,
niveaux, vrai-faux, figures d'énoncé sans vert, largeurs, données absentes du cours, des exercices et de la fiche.

    python verif_quiz.py
"""
import re
import sys
from fractions import Fraction as Fr
from math import log10
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, MF = V.Q, V.FIGM
FIG = MF.FIGURES
D = MF.DONNEES
EXO = V.QUIZ["quiz"][3]
DOSSIER = Path(__file__).resolve().parents[1]


def norm(t):
    return t.replace(" ", " ").replace(" ", " ")


COURS = norm((DOSSIER / "cours_521.txt").read_text(encoding="utf-8"))
SOURCES = norm("".join((DOSSIER / n).read_text(encoding="utf-8") for n in ("cours_521.txt", "exercices.txt", "fiche_459.txt")))
# Isotopes naturels (abondance en %) — valeurs de référence IUPAC
NATURELS = {"K": {39: 93.3, 41: 6.7}, "Mg": {24: 79.0, 25: 10.0, 26: 11.0}, "F": {19: 100.0},
            "Zn": {64: 49.2, 66: 27.7, 67: 4.0, 68: 18.5, 70: 0.6}}
NUM = {"H": 1, "N": 7, "F": 9, "Mg": 12, "Si": 14, "P": 15, "S": 16, "Ar": 18, "K": 19, "Ca": 20, "Zn": 30}
M_NUC, M_E = Fr("1.67e-27"), Fr("9.11e-31")


def absent(tok):
    motif = re.escape(tok)
    if tok[0].isdigit():
        motif = r"(?<![0-9}])" + motif
    if tok[-1].isdigit():
        motif += r"(?![0-9]|\{,\}[0-9])"
    return re.search(motif, SOURCES) is None


def dans_cours(*morceaux):
    return all(norm(m) in COURS for m in morceaux)


def particules(code):
    """(protons, neutrons, électrons) dessinés dans un code TikZ."""
    return (code.count(f"ball color={MF.C_P}]"), code.count(f"ball color={MF.C_N}]"), code.count(f"\\fill[{MF.C_E}]"))


def nombre(texte):
    """« $1{,}10 \\times 10^{-25}$ » → Fraction ; « $27\\,000$ » → 27000."""
    t = texte.replace("{,}", ".").replace("\\,", "")
    m = re.search(r"([0-9.]+)\s*\\times\s*10\^\{(-?\d+)\}", t)
    if m:
        return Fr(m.group(1)) * Fr(10) ** int(m.group(2))
    return Fr(re.search(r"[0-9.]+", t).group(0))


def notation(texte):
    m = re.search(r"\{\}\^\{(\d+)\}_\{(\d+)\}\\(?:text|mathrm)\{([A-Z][a-z]?)\}", texte)
    return int(m.group(1)), int(m.group(2)), m.group(3)


V.titre("Structure")
V.structure()
PP = V.QUIZ["parties"]
V.ok([b["parties"] for b in V.QUIZ["quiz"][:3]] == [PP[0:2], PP[2:4], PP[4:6]], "quiz 1 : I-II ; quiz 2 : III-IV ; quiz 3 : V-VI")
V.ok(all({q["partie"] for q in b["questions"]} == set(b["parties"]) for b in V.QUIZ["quiz"][:3]), "chaque quiz couvre exactement ses parties")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(EXO["parties"] == PP and [q["partie"] for q in EXO["questions"]] == [PP[0], PP[1], PP[2], PP[2], PP[3], PP[4], PP[5], PP[5]],
     "épreuve : les six parties dans l'ordre")
V.ok(EXO["duree"] <= 30 and EXO.get("contexte_figure") == "x_contexte", "épreuve : 30 minutes au plus, tableau des données en figure de contexte")
ROM = ("I", "II", "III", "IV", "V", "VI")
V.ok(len(PP) == 6 and all(f"## {r}. {p}\n" in COURS for r, p in zip(ROM, PP)), "parties = titres des six sections du cours")
V.ok(all("::: attention Erreur fréquente" in q["explication"] and re.search(r"^1\. \*\*.*\n2\. \*\*.*\n3\. \*\*", q["explication"], re.M)
         for q in V.QUESTIONS), "chaque correction : 3 étapes numérotées, un résultat et une erreur fréquente")
V.ok(all("(figure)" in q["explication"] for q in V.QUESTIONS), "chaque correction renvoie à son schéma « (figure) »")
V.ok(all(q.get("figure_corrige") == q["id"] + "_corrige" and q["id"] + "_corrige" in FIG for q in V.QUESTIONS), "un schéma par correction")
ENONCES = {"a5"}
V.ok({q["id"] for q in V.QUESTIONS if q.get("figure")} == ENONCES, "figure d'énoncé : a5")
V.ok(all(Q[i]["figure"] == i + "_enonce" for i in ENONCES), "figures d'énoncé nommées <id>_enonce")
V.ok(all("(figure)" in Q[i]["enonce"] for i in ENONCES) and not any("figure" in q["enonce"] for q in V.QUESTIONS if q["id"] not in ENONCES),
     "les énoncés renvoient à leur figure, et seulement s'il y en a une")
V.ok("otGreen" not in FIG["x_contexte"] and "otGreen" not in FIG["a5_enonce"], "contexte et énoncé a5 sans vert")
V.ok(sum(1 for q in V.QUESTIONS if q["type"] == "vf" and q["reponse"]) == 2
     and sum(1 for q in V.QUESTIONS if q["type"] == "vf" and not q["reponse"]) == 2, "vrai-faux : 2 vrais, 2 faux")
for q in V.QUESTIONS:
    if q["type"] == "multi":
        V.ok(re.search(r"::: resultat\nVraies : ", q["explication"]) is not None, f"{q['id']} : résultat « Vraies : … »")
V.ok(not any("brevet" in q["enonce"] for q in V.QUESTIONS), "aucun énoncé ne parle du brevet")

V.titre("Largeurs (téléphone)")
from PIL import Image  # noqa: E402
IMG = Path(__file__).resolve().parent / "figures" / "images"
larg = {n: Image.open(IMG / (n + ".png")).size[0] for n in FIG}
V.ok(max(larg.values()) <= 730, f"les {len(FIG)} images font au plus 730 px de large (max {max(larg.values())} px)")

V.titre("Données")
for mot in ("phosphore", "silicium", "39", "magnésium", "Mg", "virus", "globule", "sable", "ping-pong", "4{,}5", "fluor", "31{,}7",
            "3\\,900", "calcium", "Ca}^{2+}", "S}^{2-}", "sulfure", "azote", "zinc", "Zn", "66", "2{,}7", "27\\,000", "10^{-14}",
            "1{,}10", "gouttière"):
    V.ok(absent(mot), f"donnée « {mot} » absente du cours, des exercices et de la fiche")
V.ok(not absent("Rutherford"), "contrôle du balayage : « Rutherford » (cours et exercices) est bien trouvé")

# ================================================================== quiz 1
V.titre("Quiz 1 : modèle de l'atome et charges")
V.ok(dans_cours("formé de **protons** et de **neutrons** (appelés ensemble les **nucléons**)"), "cours : noyau = protons + neutrons")
V.cle(Q["a1"], [c == "Des protons et des neutrons." for c in Q["a1"]["choix"]])
V.ok(particules(FIG["a1_corrige"]) == (D["a1"][0], D["a1"][1], D["a1"][0]), f"a1 : atome dessiné neutre {particules(FIG['a1_corrige'])}")
V.ok(dans_cours("Les cercles en pointillés ne sont pas des « routes »"), "cours : les pointillés ne sont pas des routes")
V.vf(Q["a2"], False)
V.ok(particules(FIG["a2_corrige"]) == (D["a2"][0], D["a2"][1], D["a2"][0]), f"a2 : atome dessiné neutre {particules(FIG['a2_corrige'])}")
Z3, N3 = D["a3"]
V.ok(f"${Z3}$ protons et ${N3}$ neutrons" in Q["a3"]["enonce"] and Z3 == NUM["P"], "a3 : phosphore, 15 protons et 16 neutrons")
V.ok(particules(FIG["a3_corrige"]) == (Z3, N3, Z3), f"a3 : schéma {particules(FIG['a3_corrige'])} recompté")
V.saisies(Q["a3"], Z3)
CHARGE = {"proton": 1, "électron": -1, "neutron": 0}
zN = 7 * CHARGE["proton"] + 7 * CHARGE["neutron"]


def ecrire_charge(q):
    if q == 0:
        return "Aucune charge"
    return f"${'+' if q > 0 else '-'}{'' if abs(q) == 1 else abs(q)}{'' if abs(q) == 1 else chr(92) + ','}e$"


V.ok(Q["a4"]["droite"] == [ecrire_charge(CHARGE["proton"]), ecrire_charge(CHARGE["électron"]), ecrire_charge(0), ecrire_charge(zN)]
     and "$7$ protons et $7$ neutrons" in Q["a4"]["gauche"][3] and NUM["N"] == 7, f"a4 : charges recalculées (noyau d'azote {zN:+d} e)")
V.ok("$7 \\times (+e) = +7\\,e$" in FIG["a4_corrige"], "a4 : schéma « 7 × (+e) = +7 e »")
Z5, N5 = D["a5"]
V.ok(tuple(a - 1 for a in particules(FIG["a5_enonce"])) == (Z5, N5, Z5), "a5 : énoncé, 4 protons, 5 neutrons, 4 électrons (+ légende)")
V.ok(particules(FIG["a5_corrige"]) == (Z5, N5, Z5), "a5 : corrigé, même atome")
E5 = Z5
ver5 = []
for k, c in enumerate(Q["a5"]["choix"]):
    if "noyau porte" in c:
        ver5.append(int(re.search(r"\+(\d+)", c).group(1)) == Z5)
    elif "électriquement neutre" in c:
        ver5.append(Z5 - E5 == 0)
    elif "autant de neutrons" in c:
        ver5.append(False)                    # la neutralité se lit sur les protons, jamais sur les neutrons
    else:
        ver5.append(int(re.search(r"-(\d+)", c).group(1)) == E5)
V.cle(Q["a5"], ver5)

# ================================================================== quiz 2
V.titre("Quiz 2 : Z et A, un atome presque vide")
V.ok(dans_cours("Le **numéro atomique** $Z$ est le nombre de **protons**", "$N = A - Z$"), "cours : Z = protons, N = A − Z")
V.ok(MF._cours.ELEMENTS[13] == "Si" and MF._cours.NOMS[13] == "silicium", "b1 : case 14 = silicium Si (classification du cours)")
V.cle(Q["b1"], [c == "Le noyau d’un atome de silicium contient $14$ protons." for c in Q["b1"]["choix"]])
A2, Z2, X2 = notation(Q["b2"]["enonce"])
V.ok((A2, Z2) == D["b2"] and Z2 == NUM[X2] and A2 in NATURELS[X2] and NATURELS[X2][A2] > 50, "b2 : potassium 39, l'isotope le plus courant")
V.ok(f"${A2 - Z2}$ neutrons" in FIG["b2_corrige"], "b2 : schéma, 20 neutrons")
V.saisies(Q["b2"], A2 - Z2)
(A31, Z31), (A32, Z32) = D["b3"]
V.ok(all(a in NATURELS["Mg"] for a in (A31, A32)) and Z31 == Z32 == NUM["Mg"], "b3 : magnésium 24 et 26, isotopes naturels")
V.ok(f"${A31} - {Z31} = {A31 - Z31}$" in FIG["b3_corrige"] and f"${A32} - {Z32} = {A32 - Z32}$" in FIG["b3_corrige"], "b3 : neutrons 12 et 14 au schéma")
V.ok(dans_cours("**même nombre de protons** (même $Z$) mais un **nombre de neutrons différent**"), "cours : définition des isotopes")
V.vf(Q["b3"], Z31 == Z32 and A31 != A32)
vals = [Fr(str(m)) * Fr(10) ** e for _, m, e in MF.B4]
V.ok(vals == sorted(vals) and len(set(vals)) == 5, "b4 : objets rangés par taille croissante")
V.ok(all(nom in et and nombre(et) == v for (nom, _, _), et, v in zip(MF.B4, Q["b4"]["etapes"], vals)),
     "b4 : étapes de l'ordre = tailles croissantes, valeurs identiques au schéma")
ys = [MF.y_b4(m, e) for _, m, e in MF.B4]
V.ok(all(abs(y - (log10(float(v)) + 15) * MF.KB4) < 1e-9 for y, v in zip(ys, vals)), "b4 : échelle des puissances de 10 (0,42 cm par facteur 10)")
V.ok(min(b - a for a, b in zip(ys, ys[1:])) > 0.5, f"b4 : étiquettes espacées d'au moins 0,5 cm ({min(b - a for a, b in zip(ys, ys[1:])):.2f} cm)")
V.ok(all(f"{r}. {nom}" in FIG["b4_corrige"] for r, (nom, _, _) in enumerate(MF.B4, 1)), "b4 : schéma numéroté 1 à 5")
b5 = D["b5"]
V.ok(dans_cours("environ $10^{5} = 100\\,000$ fois plus petit") and b5["rapport"] == 100000, "b5 : rapport 100 000 du cours")
atome_m = Fr(b5["balle_cm"] * b5["rapport"], 100)
UNITE = {"km": 1000, "m": 1}
V.cle(Q["b5"], [nombre(c) * UNITE[re.search(r"\$ (k?m)\.", c).group(1)] == atome_m for c in Q["b5"]["choix"]])

# ================================================================== quiz 3
V.titre("Quiz 3 : masse de l'atome et ions")
V.ok(dans_cours("Presque toute la masse d’un atome est donc concentrée dans son noyau"), "cours : masse dans le noyau")
V.cle(Q["c1"], [c == "Dans son noyau." for c in Q["c1"]["choix"]])
c2 = D["c2"]
V.ok(dans_cours("$1{,}67 \\times 10^{-27}$ kg", "$9{,}11 \\times 10^{-31}$ kg"), "cours : masses du nucléon et de l'électron")
A_F, Z_F, X_F = notation(Q["c2"]["enonce"])
V.ok((A_F, Z_F) == (c2["A"], c2["Z"]) and NUM[X_F] == Z_F and A_F in NATURELS[X_F], "c2 : fluor 19, 9 protons")
m_F = c2["A"] * Fr(str(c2["m_nucleon"]))
V.saisies(Q["c2"], m_F, tol=0.05)
c3 = D["c3"]
m_el = c3["electrons"] * M_E
rap = Fr(str(c3["m_atome"])) / m_el
V.ok(c3["electrons"] == Z_F and abs(Fr(str(c3["m_atome"])) - m_F * Fr(10) ** -27) / (m_F * Fr(10) ** -27) < Fr(1, 50),
     "c3 : même atome de fluor que c2 (3,2 × 10⁻²⁶ kg ≈ 31,7 × 10⁻²⁷ kg, 9 électrons)")
V.ok(round(float(m_el), 31) == 8.2e-30 or abs(float(m_el) - 8.2e-30) < 0.01e-30, f"c3 : 9 électrons = {float(m_el):.3e} kg ≈ 8,2 × 10⁻³⁰ kg")
V.ok(round(float(rap), -2) == 3900 and "3\\,900" in Q["c3"]["explication"], f"c3 : rapport {float(rap):.0f} ≈ 3 900")
V.vf(Q["c3"], m_el / Fr(str(c3["m_atome"])) > Fr(1, 20))
c4 = D["c4"]
Zc, qc = c4["Z"], c4["charge"]
V.ok(Zc == NUM["Ca"] and "Ca}^{2+}" in Q["c4"]["enonce"], "c4 : calcium Z = 20, ion Ca²⁺")
V.ok(dans_cours("S’il **perd** des électrons, il a plus de charges $+$ que de charges $-$ : c’est un ion **positif**"),
     "cours : perte d'électrons → ion positif")
ver4 = []
for c in Q["c4"]["choix"]:
    if "gagné" in c:
        ver4.append(False)                    # 2+ : électrons perdus
    elif "électrons" in c:
        ver4.append(int(re.search(r"\$(\d+)\$ électrons", c).group(1)) == Zc - qc)
    elif "protons" in c:
        ver4.append(int(re.search(r"\$(\d+)\$ protons", c).group(1)) == Zc)
    else:
        ver4.append(True)                     # même noyau ; ion positif
V.cle(Q["c4"], ver4)
V.ok(f"${Zc} - {qc} = {Zc - qc}$" in FIG["c4_corrige"], "c4 : schéma 20 − 2 = 18")
c5 = D["c5"]
Zs, gs = c5["Z"], c5["gagnes"]
Es = Zs + gs
ver5c = []
for c in Q["c5"]["choix"]:
    if "argon" in c:
        ver5c.append(Zs == NUM["Ar"])
    else:
        signe = re.search(r"\^\{2([+-])\}", c).group(1)
        n_e = int(re.search(r"\$(\d+)\$ électrons", c).group(1))
        ver5c.append(n_e == Es and signe == ("-" if Es > Zs else "+") and Zs - Es == -2)
V.cle(Q["c5"], ver5c)
V.ok(Zs == NUM["S"] and f"${Zs}$ protons, ${Es}$ électrons" in FIG["c5_corrige"] and f"-{gs}\\,e" in FIG["c5_corrige"],
     "c5 : schéma 16 protons, 18 électrons, charge −2 e")

# ================================================================== épreuve
V.titre("Épreuve : le zinc d'une gouttière")
zn = D["zn"]
Zz, Az = zn["Z"], zn["A"]
Nz = Az - Zz
V.ok(Zz == NUM["Zn"] and Az in NATURELS["Zn"], "zinc : Z = 30, zinc 66 isotope naturel")
V.ok(f"$Z = {Zz}$" in FIG["x_contexte"] and f"$A = {Az}$" in FIG["x_contexte"] and "$2{,}7 \\times 10^{-10}$ m" in FIG["x_contexte"]
     and "$1 \\times 10^{-14}$ m" in FIG["x_contexte"] and "$1{,}67 \\times 10^{-27}$ kg" in FIG["x_contexte"], "contexte : données du tableau")
d_noyau_th = 2 * 1.2e-15 * Az ** (1 / 3)
V.ok(abs(d_noyau_th - zn["d_noyau"]) / zn["d_noyau"] < 0.1, f"réalisme : noyau de zinc 66 ≈ {d_noyau_th:.2e} m (formule 1,2 fm × A^(1/3))")
V.ok(abs(zn["d_atome"] - 2 * 134e-12) / zn["d_atome"] < 0.02, "réalisme : atome de zinc ≈ 2 × 134 pm")
V.cle(Q["x1"], [c == "Un noyau de protons et de neutrons, entouré d’électrons." for c in Q["x1"]["choix"]])
V.ok(f"${Zz}$ électrons" in Q["x2"]["enonce"] and f"${Zz}$ protons" in Q["x2"]["enonce"], "x2 : 30 électrons pour 30 protons")
V.vf(Q["x2"], Zz * 1 + Zz * -1 == 0)
V.ok(f"$+{Zz}\\,e$" in FIG["x2_corrige"] and f"$-{Zz}\\,e$" in FIG["x2_corrige"] and f"${Nz}$" in FIG["x2_corrige"], "x2 : schéma des charges")
V.saisies(Q["x3"], Nz)
V.ok(f"$N = {Az} - {Zz} = {Nz}$" in FIG["x3_corrige"], "x3 : schéma N = 66 − 30 = 36")
V.cle(Q["x4"], [notation(c)[:2] == (Az, Zz) for c in Q["x4"]["choix"]])
rapport = Fr(str(zn["d_atome"])) / Fr(str(zn["d_noyau"]))
V.saisies(Q["x5"], rapport)
V.ok(rapport == 27000 and "27\\,000" in FIG["x5_corrige"], "x5 : 2,7 × 10⁻¹⁰ / 10⁻¹⁴ = 27 000 (schéma)")
m_zn = Az * M_NUC
V.cle(Q["x6"], [abs(nombre(c) - m_zn) / m_zn < Fr(1, 100) for c in Q["x6"]["choix"]])
V.ok(abs(nombre(Q["x6"]["choix"][1]) - Zz * M_NUC) / (Zz * M_NUC) < Fr(1, 50), "x6 : le piège 5,0 × 10⁻²⁶ kg = 30 protons seuls")
V.ok("1{,}10 \\times 10^{-25}" in FIG["x6_corrige"], "x6 : schéma 1,10 × 10⁻²⁵ kg")
p = zn["perdus"]
V.ok("Zn}^{2+}" in EXO["contexte"] and p == 2, "contexte : ion Zn²⁺, 2 électrons perdus")
V.saisies(Q["x7"], Zz - p)
V.ok(f"${Zz}$ protons, ${Zz - p}$ électrons" in FIG["x7_corrige"], "x7 : schéma 30 protons, 28 électrons")
ver8 = [f"${Zz}$ protons et ${Nz}$ neutrons" in Q["x8"]["choix"][0],
        f"$+{Zz}\\,e - {Zz - p}\\,e = +{p}\\,e$" in Q["x8"]["choix"][1] and Zz - (Zz - p) == p,
        False,                                                     # électrons perdus : ion positif
        p * M_E / m_zn < Fr(1, 10000),                             # 2 électrons : moins d'un dix-millième de la masse
        False]                                                     # les protons ne changent pas
V.cle(Q["x8"], ver8)

V.fin()
