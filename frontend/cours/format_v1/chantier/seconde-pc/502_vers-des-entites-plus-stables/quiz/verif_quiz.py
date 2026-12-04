# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Vers des entités plus stables » (physique-chimie Seconde, notion 502).

Configurations et couches recalculées par un remplissage indépendant ; charges des ions par le gaz noble le plus
proche ; formules des solides ioniques par l'électroneutralité ; schémas de Lewis recomptés à partir des électrons
de valence (liaisons, doublets non liants, duet et octet) ; énergies et conversions eV → J en fractions exactes ;
programmes Python des énoncés exécutés et leurs affichages comparés aux affirmations ; valeurs des schémas relues
dans POINTS ; énoncés sans vert ; données absentes du cours, des exercices et de la fiche.

    python verif_quiz.py
"""
import contextlib
import io
import re
import sys
from fractions import Fraction as Fr
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif, vert  # noqa: E402
import quiz_verif_commun  # noqa: E402

quiz_verif_commun.VERTS += ("legV", "flV")  # notes et flèches vertes de ce chapitre

V = Verif(__file__)
Q, FIG, POINTS = V.Q, V.FIG, V.FIGM.POINTS
EXO = V.QUIZ["quiz"][3]
ORDRE = [("1s", 2), ("2s", 2), ("2p", 6), ("3s", 2), ("3p", 6)]
GAZ = [2, 10, 18]
VALENCE = {"H": 1, "C": 4, "N": 5, "O": 6, "F": 7, "Cl": 7}


def remplir(n):
    conf, reste = [], n
    for nom, cap in ORDRE:
        k = min(reste, cap)
        if k:
            conf.append((nom, k))
        reste -= k
    return conf


def par_couche(n):
    c = {}
    for nom, k in remplir(n):
        c[int(nom[0])] = c.get(int(nom[0]), 0) + k
    return [c[i] for i in sorted(c)]


def charge(Z):
    return Z - min(GAZ, key=lambda g: abs(Z - g))


def lire_conf(tex):
    return [(m.group(1), int(m.group(2))) for m in re.finditer(r"(\d[sp])\^\{?(\d+)\}?", tex)]


def nombre(tex):
    s = tex.replace("$", "").replace(r"\,", "").replace("{,}", ".")
    m = re.search(r"(\d+(?:\.\d+)?)(?:\s*\\times\s*10\^\{(-?\d+)\})?", s)
    v = Fr(m.group(1))
    return v * Fr(10) ** int(m.group(2)) if m.group(2) else v


def lewis_attendu(atomes, chaine):
    """Liaisons et doublets non liants d'après les électrons de valence (H : duet ; autres : octet)."""
    liaisons = {a: (2 if a == "H" else 8) - VALENCE[a] for a in atomes}
    non_liants = {a: (VALENCE[a] - liaisons[a]) // 2 for a in atomes}
    return liaisons, non_liants


def executer(code):
    sortie, env = io.StringIO(), {}
    with contextlib.redirect_stdout(sortie):
        exec(code, env)  # noqa: S102 — programme de l'énoncé, écrit dans ce dépôt
    return env, sortie.getvalue().splitlines()


def programme(enonce):
    return re.search(r"```python\n(.*?)```", enonce, re.S).group(1)


# ================================================================ structure
V.titre("Structure")
V.structure()
V.ok(all("::: attention Erreur fréquente" in q["explication"] for q in V.QUESTIONS), "chaque question signale une erreur fréquente")
V.ok(all(re.search(r"^1\. \*\*", q["explication"]) and "\n2. **" in q["explication"] and "\n3. **" in q["explication"]
         for q in V.QUESTIONS), "chaque corrigé est rédigé en étapes numérotées (au moins trois)")
V.ok(all("(figure)" in q["explication"] for q in V.QUESTIONS), "chaque corrigé renvoie à son schéma")
V.ok(all(q.get("figure_corrige") in FIG for q in V.QUESTIONS), f"un schéma compilé dans chacun des {len(V.QUESTIONS)} corrigés")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_504.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_442.txt").read_text(encoding="utf-8")
tout = cours + exos + fiche
romains = ("I", "II", "III", "IV", "V")
P5 = V.QUIZ["parties"]
V.ok(len(P5) == 5 and all(f"## {r}. {p}" in cours for r, p in zip(romains, P5)) and "## VI." not in cours, "parties = titres du cours (I à V)")
QZ = V.QUIZ["quiz"][:3]
V.ok([bl["parties"] for bl in QZ] == [P5[0:2], P5[1:3], P5[3:5]], "trois quiz : I-II, II-III, IV-V (la partie II, la plus longue, est partagée)")
for bl in QZ:
    types = [q["type"] for q in bl["questions"]]
    V.ok(len(types) == 5 and {"qcm", "vf", "saisie", "multi"} <= set(types) and ({"associer", "ordre"} & set(types)),
         f"« {bl['titre']} » : 5 questions, qcm, vf, saisie, multi et associer ou ordre")
    niv = [q["niveau"][0] for q in bl["questions"]]
    V.ok(niv == sorted(niv, key="DEA".index) and set(niv) == set("DEA"), f"« {bl['titre']} » : Découverte → Entraînement → Approfondissement")
    V.ok({q["partie"] for q in bl["questions"]} == set(bl["parties"]), f"« {bl['titre']} » : chacune de ses parties est interrogée")
V.ok(EXO["parties"] == P5 and {q["partie"] for q in EXO["questions"]} == set(P5) and len(EXO["questions"]) == 8,
     "l'épreuve porte sur les cinq parties, chacune avec au moins une question (8 questions)")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(EXO["duree"] <= 30 and EXO["contexte_figure"] == "ex_enonce", "épreuve : 30 min au plus ; dentifrice, fluorine et difluor dans le contexte")
for nom in ("ex_enonce", "c3_enonce"):
    V.ok(not vert(FIG[nom]), f"figure d'énoncé « {nom} » sans vert")
V.ok(not any(t in FIG["ex_enonce"] for t in ("CaF", "NaF", "F$^{-}", "1{,}6")) and not any(t in FIG["c3_enonce"] for t in ("8{,}3", "16")),
     "les figures d'énoncé ne donnent aucune réponse")
textes = [EXO["contexte"]] + [q["enonce"] + q["explication"] + " ".join(q.get("choix", [])) for q in V.QUESTIONS]
V.ok(not any('" + _' in t or '+ r"' in t for t in textes), "aucun morceau de code Python dans les textes affichés")

DONNEES = ["^{9}_{4}", "\\text{Be}^{2+}", "hydroxyde d'aluminium", "\\text{Al(OH)}_3", "\\text{Al(NO}_3)_3", "sulfate d'aluminium",
           "piscines", "\\text{CH}_3\\text{Cl}", "\\text{H}_2\\text{O}_2", "eau oxygénée", "3{,}7", "9{,}2", "8{,}3", "16{,}6",
           "$0{,}50$ eV", "$5{,}0$ eV", "$2{,}0$ eV", "cible = 2", "dentifrice", "fluorine", "\\text{CaF}_2", "\\text{NaF}",
           "$1{,}6$ eV", "2{,}56", "charge = Z - 10", "brûlures d'estomac"]
enonces = " ".join(textes) + " ".join(" ".join(q.get("gauche", []) + q.get("droite", []) + q.get("etapes", [])) for q in V.QUESTIONS)
absentes = [d for d in DONNEES if d not in enonces]
V.ok(not absentes, f"les {len(DONNEES)} données contrôlées figurent dans les énoncés {absentes}")
reprises = [d for d in DONNEES if d in tout]
V.ok(not reprises, f"aucune des {len(DONNEES)} données n'est reprise du cours, des exercices ou de la fiche {reprises}")
V.ok(programme(Q["c5"]["enonce"]) not in cours and "8 - v" in cours and "cible" not in cours,
     "c5 : programme du cours prolongé par la règle du duet (variable cible), absent du cours")

# ================================================================ quiz 1
V.titre("Quiz 1 : gaz nobles et ions monoatomiques")
c1 = lire_conf(Q["a1"]["enonce"])
n1 = sum(k for _, k in c1)
V.ok(c1 == remplir(n1) and n1 == 18 and par_couche(n1) == [2, 8, 8] and POINTS["a1"]["couches"] == par_couche(n1),
     "a1 : 18 électrons, couches 2, 8, 8 (schéma conforme)")
V.ok(par_couche(n1)[-1] == 8 and "$8$ électrons" in Q["a1"]["choix"][Q["a1"]["bonne"]] and n1 in GAZ, "a1 : octet, gaz noble (argon)")
V.vf(Q["a2"], False)
V.ok(par_couche(2) == [2] and par_couche(10) == [2, 8] and POINTS["a2"] == {"He": [2], "Ne": [2, 8]}, "a2 : hélium 2 (duet), néon 2, 8 (octet)")
m3 = re.search(r"\^\{(\d+)\}_\{(\d+)\}\\text\{Be\}\^\{(\d)\+\}", Q["a3"]["enonce"])
A3, Z3, q3 = int(m3.group(1)), int(m3.group(2)), int(m3.group(3))
e3 = Z3 - q3
V.ok((A3, Z3, q3) == (9, 4, 2) and charge(Z3) == q3 and e3 == 2 and POINTS["a3"] == {"atome": par_couche(4), "ion": par_couche(2)},
     "a3 : Be (Z = 4) perd 2 électrons → 2 électrons, comme l'hélium")
V.saisies(Q["a3"], e3, Q["a3"]["tolerance"])
attendu4 = []
for g in Q["a4"]["gauche"]:
    z = int(re.search(r"\d+", g).group(0))
    q = charge(z)
    txt = ("cation" if q > 0 else "anion") + " de charge $" + ("+" if q > 0 else "-") + ("" if abs(q) == 1 else str(abs(q))) + "e$"
    attendu4.append(txt)
V.ok(Q["a4"]["droite"] == attendu4 and POINTS["a4"]["charges"] == [charge(z) for z in POINTS["a4"]["Z"]], f"a4 : charges recalculées {attendu4}")
nHO = Fr(3, 1)
V.ok(nHO == 3 and 3 - 3 == 0 and POINTS["a5"] == {"cation": 3, "anions": [-1, -1, -1]}, "a5 : un Al³⁺ pour trois HO⁻")
V.cle(Q["a5"], ["\\text{Al(OH)}_3" in Q["a5"]["choix"][0] and nHO == 3, nHO == 2, 3 + 3 * (-1) == 0 and "= 0" in Q["a5"]["choix"][2],
                13 - 3 == 13, "\\text{Al(NO}_3)_3" in Q["a5"]["choix"][4] and Fr(3, 1) == 3])

# ================================================================ quiz 2
V.titre("Quiz 2 : solides ioniques et molécules")


def nb_atomes(tex):
    corps = re.sub(r"\^\{[^}]*\}", "", tex.replace("$", "").replace("\\text{", "").replace("}", ""))
    total = 0
    for sym, ind in re.findall(r"([A-Z][a-z]?)_?(\d*)", corps):
        total += int(ind) if ind else 1
    return total


atomes_b1 = [nb_atomes(c) for c in Q["b1"]["choix"]]
V.ok(atomes_b1 == [4, 1, 1, 1] and Q["b1"]["bonne"] == 0 and "ion nitrate" in cours and POINTS["b1"]["atomes"]["NO3-"] == 4,
     f"b1 : seul NO₃⁻ compte plusieurs atomes {atomes_b1}")
V.vf(Q["b2"], False)
V.ok("un apporté par chaque atome" in cours and POINTS["b2"] == {"H": 1, "F": 7}, "b2 : un électron par atome (définition du cours)")
n3 = Fr(2 * 3, 2)
V.ok(n3 == 3 and 2 * 3 - n3 * 2 == 0 and POINTS["b3"] == {"cations": [3, 3], "anions": [-2, -2, -2]}, "b3 : 2 × (+3) = 3 × 2 → 3 ions sulfate")
V.saisies(Q["b3"], n3, Q["b3"]["tolerance"])
li4, nl4 = lewis_attendu(["C", "H", "Cl"], None)
V.ok([e.split()[0] for e in Q["b4"]["etapes"]] == ["Compter", "En", "Placer", "Ajouter", "Vérifier"]
     and (li4["C"], li4["H"], li4["Cl"], nl4["Cl"]) == (4, 1, 1, 3), "b4 : étapes dans l'ordre de la méthode ; C 4, H 1, Cl 1 liaisons, 3 doublets sur Cl")
V.ok(POINTS["b4"] == {"doublets": (4, 3), "C": 8, "Cl": 8, "H": 2}, "b4 : schéma de Lewis dessiné : 4 liants, 3 non liants, octets et duets")
li5, nl5 = lewis_attendu(["H", "O"], None)
val5 = 2 * VALENCE["H"] + 2 * VALENCE["O"]
liants5 = (2 * li5["H"] + 2 * li5["O"]) // 2
V.ok(val5 == 14 and liants5 == 3 and nl5["O"] == 2 and POINTS["b5"] == {"doublets": (3, 4), "valence": 14, "O": 8, "H": 2},
     "b5 : H₂O₂ : 14 électrons, 3 doublets liants, 2 non liants par O (schéma conforme)")
ordre_OO = [n for a, b, n in V.FIGM.MQ["H2O2"][1] if {a, b} == {"o1", "o2"}][0]
V.cle(Q["b5"], [liants5 == 3, nl5["O"] == 2, ordre_OO == 2, liants5 + 2 * nl5["O"] == 7 and val5 // 2 == 7, POINTS["b5"]["H"] == 8])

# ================================================================ quiz 3
V.titre("Quiz 3 : énergie de liaison et Python")
bonne1 = Q["c1"]["choix"][Q["c1"]["bonne"]]
V.ok("fournir" in bonne1 and "séparer" in bonne1 and "$3{,}7$ eV" in Q["c1"]["enonce"] and POINTS["c1"]["E"] == 3.7, "c1 : énergie à fournir pour séparer les atomes")
V.vf(Q["c2"], POINTS["c2"]["C#N"] < POINTS["c2"]["C-N"])
V.ok(POINTS["c2"]["C-N"] < POINTS["c2"]["C=N"] < POINTS["c2"]["C#N"] and "liaison double est plus solide qu’une simple" in cours,
     "c2 : simple < double < triple (règle du cours)")
doubles = sum(1 for _, _, n in V.FIGM.MQ["CO2"][1] if n == 2)
E3 = doubles * Fr("8.3")
V.ok(doubles == 2 and E3 == Fr("16.6") and POINTS["c3"]["liaisons_doubles"] == 2 and abs(POINTS["c3"]["E"] - 16.6) < 1e-9,
     "c3 : deux liaisons doubles C=O : 2 × 8,3 = 16,6 eV")
V.saisies(Q["c3"], E3, Q["c3"]["tolerance"])
V.ok(Q["c3"].get("figure") == "c3_enonce" and "O=C=O" not in Q["c3"]["enonce"], "c3 : schéma de Lewis donné en figure d'énoncé")
conv = [nombre(g) * Fr("1.60") * Fr(10) ** -19 for g in Q["c4"]["gauche"]]
V.ok([nombre(d) for d in Q["c4"]["droite"]] == conv, "c4 : chaque énergie × 1,60 × 10⁻¹⁹ J, dans l'ordre")
V.ok([Fr(str(x)) for x in POINTS["c4"]["J"]] == conv, "c4 : tableau du schéma")
code5 = programme(Q["c5"]["enonce"])
_, out5 = executer(code5)
sans_if = code5.replace('    if nom == "H":\n        cible = 2\n    else:\n        cible = 8\n', "    cible = 8\n")
_, out5b = executer(sans_if)
V.ok(out5 == ["H 1 0", "C 4 0", "N 3 1", "O 2 2", "Cl 1 3"] and out5b[0] == "H 7 -3" and sans_if != code5, f"c5 : affichages exécutés {out5} ; sans le test : {out5b[0]}")
V.ok(POINTS["c5"]["lignes"] == out5 and POINTS["c5"]["sans_if_H"] == (7, -3), "c5 : tableau du schéma = exécution")
li_c5, nl_c5 = lewis_attendu(["H", "C", "N", "O", "Cl"], None)
V.ok([f"{a} {li_c5[a]} {nl_c5[a]}" for a in ("H", "C", "N", "O", "Cl")] == out5, "c5 : affichage = liaisons et doublets non liants attendus")
V.cle(Q["c5"], [len(out5) == 5, "`H 1 0`" in Q["c5"]["choix"][1] and out5[0] == "H 1 0", f"`{out5b[0]}`" in Q["c5"]["choix"][2],
                out5[-1] == "Cl 7 3", False])

# ================================================================ épreuve
V.titre("Épreuve : le fluor du dentifrice")
ctx = EXO["contexte"]
for t in ("fluor $Z = 9$", "néon $Z = 10$", "sodium $Z = 11$", "$1{,}6$ eV", "1{,}60 \\times 10^{-19}", "\\text{Ca}^{2+}", "\\text{Na}^{+}"):
    V.ok(t in ctx, f"contexte : « {t} »")
V.ok(min(GAZ, key=lambda g: abs(9 - g)) == 10 and "néon" in Q["x1"]["choix"][Q["x1"]["bonne"]] and POINTS["x1"]["ecarts"] == {2: 7, 10: 1, 18: 9},
     "x1 : le néon, à 1 case du fluor (hélium 7, argon 9)")
V.vf(Q["x2"], charge(9) > 0)
V.ok(charge(9) == -1 and POINTS["x2"] == {"atome": par_couche(9), "ion": par_couche(10)}, "x2 : F gagne un électron → F⁻, anion (couches 2, 7 → 2, 8)")
nF = Fr(2, 1)
V.ok(Q["x3"]["choix"][Q["x3"]["bonne"]] == "$\\text{CaF}_2$" and nF == 2 and POINTS["x3"] == {"cation": 2, "anions": [-1, -1]},
     "x3 : un Ca²⁺ pour deux F⁻ : CaF₂, cation en premier")
li4F, nl4F = lewis_attendu(["F"], None)
att4 = [li4F["F"] * 2 // 2, 2 * nl4F["F"], 2 * nl4F["F"] + 2 * li4F["F"], 2 * VALENCE["F"]]
V.ok([int(nombre(d)) for d in Q["x4"]["droite"]] == att4 == [1, 6, 8, 14], f"x4 : F₂ : {att4}")
V.ok(POINTS["x4"] == {"doublets": (1, 6), "autour": 8, "valence": 14}, "x4 : schéma de Lewis dessiné conforme")
E5 = Fr("1.6") * Fr("1.60")
V.ok(E5 == Fr("2.56") and abs(POINTS["x5"]["E_J"] - 2.56e-19) < 1e-30, "x5 : 1,6 × 1,60 × 10⁻¹⁹ = 2,56 × 10⁻¹⁹ J")
V.saisies(Q["x5"], E5, Q["x5"]["tolerance"])
V.ok(Q["x6"]["bonne"] == 0 and POINTS["x6"]["F-F"] < POINTS["x6"]["C-C"] < POINTS["x6"]["H-H"] and "$4{,}5$ eV" in cours and "$3{,}6$ eV" in cours,
     "x6 : F–F (1,6 eV) plus faible que C–C (3,6) et H–H (4,5), valeurs du cours")
eNa, eF = 11 - charge(11), 9 - charge(9)
V.ok(eNa == eF == 10 and remplir(10) == lire_conf("1s^2 2s^2 2p^6") and POINTS["x7"] == {"electrons_Na+": 10, "electrons_F-": 10},
     "x7 : Na⁺ et F⁻ ont 10 électrons, 1s² 2s² 2p⁶")
V.cle(Q["x7"], [charge(11) + charge(9) == 0, False, eNa == eF and "1s^2" in Q["x7"]["choix"][2], eNa == 11, li4F["F"] == 1])
code8 = programme(Q["x8"]["enonce"])
_, out8 = executer(code8)
V.ok(out8 == ["Na 1 10", "F -1 10", "Mg 2 10", "O -2 10"] and POINTS["x8"]["lignes"] == out8, f"x8 : affichage exécuté {out8}")
V.ok(all(int(l.split()[1]) == charge(Z) for l, Z in zip(out8, (11, 9, 12, 8))), "x8 : les charges affichées sont les bonnes pour ces quatre atomes")
V.cle(Q["x8"], [len(out8) == 4 and all(l.endswith(" 10") for l in out8), "F -1 10" in out8 and "`F -1 10`" in Q["x8"]["choix"][1],
                False, False, 17 - 10 != charge(17) and POINTS["x8"]["Cl"] == 7])

V.fin()
