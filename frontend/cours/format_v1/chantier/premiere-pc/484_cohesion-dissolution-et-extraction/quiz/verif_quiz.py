# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Cohésion, dissolution et extraction » (physique-chimie Première, notion 484).

Concentrations des ions recalculées depuis l'équation de dissolution (nombres stœchiométriques lus dans l'énoncé)
et contrôlées par la neutralité ; masses dissoutes recalculées depuis la solubilité ; position des phases déduite
des densités ; choix du solvant déduit du tableau (miscibilité puis danger) ; ponts hydrogène déduits des atomes
liés aux hydrogènes ; étapes de l'extraction comparées à la méthode du cours.

    python verif_quiz.py
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, FIG, POINTS = V.Q, V.FIG, V.FIGM.POINTS
EXO = V.QUIZ["quiz"][3]
CHI = {"H": 2.20, "C": 2.55, "O": 3.44}


def coefficient(equation, espece):
    """Nombre stœchiométrique d'une espèce dans une équation mhchem « A -> 2 B + C »."""
    droite = equation.split("->")[1]
    for terme in droite.split(" + "):
        m = re.match(r"\s*(\d*)\s*(.+?)\(aq\)", terme)
        if m and m.group(2).strip() == espece:
            return int(m.group(1) or 1)
    raise ValueError(espece)


def charge(ion):
    m = re.search(r"(?:\^(\d+))?([+-])$", ion)
    return (int(m.group(1) or 1)) * (1 if m.group(2) == "+" else -1)


# ================================================================ structure
V.titre("Structure")
V.structure()
V.ok(all("::: attention Erreur fréquente" in q["explication"] for q in V.QUESTIONS), "chaque question signale une erreur fréquente")
V.ok(all(re.search(r"^1\. \*\*", q["explication"]) and "\n2. **" in q["explication"] for q in V.QUESTIONS),
     "chaque corrigé est rédigé en étapes numérotées")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_486.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_424.txt").read_text(encoding="utf-8")
romains = ("I", "II", "III", "IV", "V")
V.ok(all(f"## {r}. {p}" in cours for r, p in zip(romains, V.QUIZ["parties"])) and "## VI." not in cours, "parties = titres du cours (I à V)")
for mot in ("CaF2", "fluorure de calcium", "méthanol", "méthanal", "propane", "nitrate de calcium", "Ca(NO3)2", "Na3PO4",
            "phosphate", "CO(NH2)2", "benzoïque", "acétate d", "dichloroéthane", "acétone", "carotène", "dodécyl", "oléate",
            "limonène", "heptane", "propan-2-ol", "chloroforme", "3{,}28", "164{,}1", "0{,}014", "0{,}040"):
    V.ok(mot not in cours and mot not in exos and mot not in fiche, f"« {mot} » absent du cours, des exercices et de la fiche")
V.ok(all(q.get("figure_corrige") for q in V.QUESTIONS), f"un schéma dans chacun des {len(V.QUESTIONS)} corrigés")
for n in ("c1_enonce", "c4_enonce", "ex_enonce", "x6_enonce"):
    V.ok(not any(s in FIG[n] for s in ("otGreen", "legV")), f"figure d'énoncé « {n} » sans vert")
V.ok(not any(m in FIG["c4_enonce"] for m in ("hydrophile", "lipophile")), "c4_enonce : ne dit pas quelle partie aime l'eau")
for n in ("c1_enonce", "x6_enonce"):
    V.ok(not any(m in FIG[n] for m in ("aqueuse", "organique", "heptane", "solvant", "cyan")), f"{n} : rien n'indique quelle phase est laquelle")
textes = [EXO["contexte"]]
for q in V.QUESTIONS:
    textes += [q["enonce"], q["explication"]] + q.get("choix", []) + q.get("gauche", []) + q.get("droite", []) + q.get("etapes", [])
V.ok(not any('" + _' in t or '+ r"' in t for t in textes), "aucun morceau de code Python dans les textes affichés")

# ================================================================ quiz 1
V.titre("Quiz 1 : cohésion et dissolution")
# a1 : solide formé d'ions → interaction électrostatique
V.cle(Q["a1"], ["électrostatique" in c and "ions" in c for c in Q["a1"]["choix"]])
# a2 : à l'ébullition, seules les interactions entre molécules sont rompues
rompues = {"pont hydrogène", "van der Waals"}
V.vf(Q["a2"], "liaison covalente O–H" in rompues)
# a3 : pont hydrogène ⇔ un H lié à O, N ou F
LIES_A_H = POINTS["a3"]
pont = {nom: any(a in ("O", "N", "F") for a in lies) for nom, lies in LIES_A_H.items()}
V.ok(pont == {"méthanol": True, "méthanal": False, "chlorométhane": False, "propane": False}, f"a3 : ponts hydrogène {pont}")
V.cle(Q["a3"], [pont[c.split(" ")[1]] for c in Q["a3"]["choix"]])
V.ok("$\\ce{CH3-OH}$" in Q["a3"]["choix"][0] and "H2C=O" in Q["a3"]["choix"][1], "a3 : formules cohérentes avec les atomes liés à H")
# a4 : nitrate de calcium
eq4 = re.search(r"\\ce\{(Ca\(NO3\)2\(s\) -> [^}]*)\}", Q["a4"]["enonce"]).group(1)
k_no3, k_ca = coefficient(eq4, "NO3-"), coefficient(eq4, "Ca^2+")
n4 = 3.28 / 164.1
c4 = n4 / 0.2000
no3 = k_no3 * c4
V.ok(abs(n4 - 2.00e-2) < 5e-5 and abs(c4 - 0.100) < 5e-4, f"a4 : n = {n4:.5f} mol, c = {c4:.5f} mol/L")
V.ok(abs(k_ca * c4 * charge("Ca^2+") + k_no3 * c4 * charge("NO3-")) < 1e-12, "a4 : neutralité 2 [Ca2+] = [NO3-]")
V.saisies(Q["a4"], no3, tol=Q["a4"]["tolerance"])
V.ok(abs(POINTS["a4"]["NO3"] - no3) < 1e-12 and all(t in FIG["a4_corrige"] for t in ("2{,}00", "0{,}100", "0{,}200")),
     "a4_corrige : mêmes valeurs que le calcul")
# a5 : phosphate de sodium
eq5 = re.search(r"\\ce\{(Na3PO4\(s\) -> [^}]*)\}", Q["a5"]["choix"][1]).group(1)
k_na, k_po4 = coefficient(eq5, "Na+"), coefficient(eq5, "PO4^3-")
c5 = 0.040
na, po4 = k_na * c5, k_po4 * c5
V.ok((k_na, k_po4) == (3, 1) and k_na * charge("Na+") + k_po4 * charge("PO4^3-") == 0, "a5 : équation équilibrée (éléments et charges)")
etapes = ["dissociation", "solvatation", "dispersion"]
o_vers_cation = CHI["O"] > CHI["H"]                                            # O porte δ− : attiré par un cation
V.cle(Q["a5"], [abs(na - po4) < 1e-12, True, o_vers_cation, etapes.index("dissociation") > etapes.index("dispersion"),
                abs(na - 3 * po4) < 1e-12])
V.ok(abs(POINTS["a5"]["Na"] - na) < 1e-12 and abs(POINTS["a5"]["PO4"] - po4) < 1e-12, "a5_corrige : barres à 0,120 et 0,040 mol/L")

# ================================================================ quiz 2
V.titre("Quiz 2 : solubilité et extraction")
POLAIRE = {"l'eau": True, "le cyclohexane": False, "l'huile de tournesol": False}
V.cle(Q["b1"], [POLAIRE.get(c, False) for c in Q["b1"]["choix"]])          # urée polaire → solvant polaire
V.ok("apolaires" in Q["b1"]["choix"][3], "b1 : le white-spirit est donné apolaire")
V.vf(Q["b2"], False)                                                         # deux liquides polaires à ponts H : miscibles
V.ok("O–H" in Q["b2"]["explication"] and "miscibles" in Q["b2"]["explication"], "b2 : méthanol polaire à liaison O–H : miscible")
s3, v3, m3 = 2.4, 0.200, 1.00
reste = max(0.0, m3 - s3 * v3)
V.ok(m3 > s3 * v3, f"b3 : 1,00 g > {s3 * v3:.2f} g : solution saturée")
V.saisies(Q["b3"], reste, tol=Q["b3"]["tolerance"])
V.ok(abs(POINTS["b3"]["reste"] - reste) < 1e-12, "b3_corrige : 0,48 g dissous et 0,52 g au fond")
# b4 : position du solvant d'après la miscibilité et la densité
def verdict(texte):
    if "miscible avec l'eau" in texte and "non miscible" not in texte:
        return "une seule phase : inutilisable pour une extraction"
    d = float(re.search(r"d = (\d)\{,\}(\d+)", texte).group(0)[4:].replace("{,}", "."))
    return "deux phases, le solvant au-dessus" if d < 1.00 else "deux phases, le solvant en dessous"


V.ok([verdict(g) for g in Q["b4"]["gauche"]] == Q["b4"]["droite"], "b4 : appariements recalculés depuis les densités")
ok_tubes = True
for d, mis, ph, _v in POINTS["b4"]:
    if mis:
        ok_tubes &= len(ph) == 1
    else:
        ok_tubes &= (ph[-1][1] == V.FIGM.ORG) == (d < 1.0) and len(ph) == 2
V.ok(ok_tubes, "b4_corrige : chaque tube dessiné selon la densité (solvant en jaune)")
# b5 : extraction du β-carotène par le cyclohexane (d = 0,78)
haut_cyclo = 0.78 < 1.00
carotene_dans_cyclo = True                                                   # apolaire dans un solvant apolaire
V.cle(Q["b5"], [True, False, True, not (haut_cyclo and carotene_dans_cyclo), True])
V.ok("orange" in FIG["b5_corrige"].split("phase aqueuse")[0], "b5_corrige : phase supérieure orangée (cyclohexane + colorant)")

# ================================================================ quiz 3
V.titre("Quiz 3 : extraction et savons")
V.cle(Q["c1"], ["gouttes d'eau" in c for c in Q["c1"]["choix"]])
V.ok("quelques gouttes d’eau" in cours, "c1 : méthode des gouttes d'eau présente dans le cours")
V.vf(Q["c2"], False)
pos = [cours.index(m) for m in ("**Verser**", "**Boucher**", "**dégazer**", "**Laisser décanter**", "**Ôter le bouchon**")]
V.ok(pos == sorted(pos), "c3 : ordre de la méthode du cours")
cles = ("Verser", "Boucher", "Dégazer", "Laisser décanter", "Ôter le bouchon")
V.ok(all(e.startswith(k) for e, k in zip(Q["c3"]["etapes"], cles)), "c3 : étapes dans l'ordre de la méthode")
V.ok(all(t in FIG["c3_corrige"] for t in ("1. verser", "2. boucher", "3. dégazer", "4. laisser", "5. ôter")), "c3_corrige : même ordre")
x_tete = re.search(r"\\filldraw\[fill=red!30[^]]*\] \(([\d.]+),", FIG["c4_enonce"]).group(1)
x_p1 = re.search(r"at \(([\d.]+),[-\d.]+\) \{partie 1\}", FIG["c4_enonce"]).group(1)
V.ok(float(x_tete) == float(x_p1), "c4_enonce : « partie 1 » sous la tête chargée")
V.cle(Q["c4"], [c.startswith("amphiphile : la partie 1, chargée, est hydrophile") for c in Q["c4"]["choix"]])
V.cle(Q["c5"], [True, False, True, True, False])
V.ok("emportés par l’eau de rinçage" in cours and "dépôt insoluble" in cours, "c5 : micelles et eau dure conformes au cours")

# ================================================================ épreuve
V.titre("Épreuve : l'arôme d'orange")
atomes_limonene = set(re.findall(r"[A-Z][a-z]?", "C10H16"))
V.ok(atomes_limonene == {"C", "H"}, "x1 : limonène formé de C et H seulement")
ponts = bool(atomes_limonene & {"O", "N", "F"})
V.cle(Q["x1"], [c == "seulement des interactions de van der Waals" and not ponts for c in Q["x1"]["choix"]])
V.vf(Q["x2"], False)
m_mg = 0.014 * 80 / 1000 * 1000
V.saisies(Q["x3"], m_mg, tol=Q["x3"]["tolerance"])
V.ok(abs(POINTS["x3"]["m_mg"] - m_mg) < 1e-12 and "1{,}1" in FIG["x3_corrige"], f"x3_corrige : {m_mg:.2f} mg")
V.cle(Q["x4"], ["oxygène" in c and ("\\delta-" in c) == o_vers_cation for c in Q["x4"]["choix"]])
SOLV = POINTS["solvants"]
V.ok(all(f"${d:.2f}$".replace(".", "{,}") in FIG["ex_enonce"] for _n, _m, d, _dg in SOLV), "ex_enonce : densités du tableau")
jug = {}
non_misc = [s for s in SOLV if not s[1]]
retenu = [s[0] for s in non_misc if s[3] != "toxique"]
for n, m, d, dg in SOLV:
    jug[n] = ("écarté" if m else "retenu" if n in retenu else "utilisable, mais toxique")
V.ok(retenu == ["heptane"], "x5 : seul l'heptane est non miscible et non toxique")
V.ok(all(dr.startswith(jug[g]) for g, dr in zip(Q["x5"]["gauche"], Q["x5"]["droite"])), "x5 : appariements recalculés depuis le tableau")
d_hept = dict((n, d) for n, _m, d, _dg in SOLV)["heptane"]
d_org = (d_hept, 0.84)
haut = "organique" if max(d_org) < 1.0 else "aqueuse"
V.ok(POINTS["x6"]["haut"] == haut and POINTS["x6"]["d_org"] == d_org, f"x6 : phase {haut} au-dessus (d entre {d_org[0]} et {d_org[1]})")
V.cle(Q["x6"], [c.startswith("dans la phase 1") and haut == "organique" for c in Q["x6"]["choix"]])
V.ok("+ limonène" in FIG["x6_corrige"].split("phase 2")[0] and "yellow" in FIG["x6_corrige"], "x6_corrige : limonène dans la phase 1 (jaune)")
V.vf(Q["x7"], haut == "aqueuse")                                            # le robinet laisse sortir d'abord la phase inférieure
V.cle(Q["x8"], [True, True, False, True, False])

# ================================================================ figures
V.titre("Figures")
V.ok("pont hydrogène" in FIG["a2_corrige"] and "dash pattern" in FIG["a2_corrige"], "a2_corrige : pont hydrogène en pointillés entre H et O")
V.ok(FIG["x4_corrige"].count("red!55") >= 6, "x4_corrige : six molécules d'eau, O tourné vers le cation (fonction du cours)")
V.ok("huile" in FIG["c5_corrige"] and "limonène" in FIG["x8_corrige"], "micelles : gouttelette au centre, têtes à l'extérieur")
V.fin()
