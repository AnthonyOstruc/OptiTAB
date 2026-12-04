# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Le modèle de l'atome » (physique-chimie Seconde, notion 501).

Compositions, charges, masses et rapports de tailles refaits en fractions exactes ; configurations électroniques,
électrons de valence et positions dans le tableau recalculés par un remplissage indépendant (1s, 2s, 2p, 3s, 3p) ;
écritures conventionnelles relues pour les isotopes ; programmes Python des énoncés exécutés et leurs affichages
comparés aux affirmations ; valeurs des schémas relues dans POINTS ; énoncés sans vert ; données absentes du cours,
des exercices et de la fiche.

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


def remplir(Z):
    """Configuration électronique (Z ≤ 18), calculée sans le module des figures."""
    conf, reste = [], Z
    for nom, cap in ORDRE:
        n = min(reste, cap)
        if n:
            conf.append((nom, n))
        reste -= n
    assert reste == 0, Z
    return conf


def valence_de(conf):
    nmax = max(int(nom[0]) for nom, _ in conf)
    return sum(n for nom, n in conf if int(nom[0]) == nmax), nmax


def colonne_de(Z):
    if Z == 2:
        return 18  # l'hélium, rangé avec les gaz nobles
    v, _ = valence_de(remplir(Z))
    return v if v <= 2 else v + 10


def ecrire(conf):
    return "$" + "\\,".join(f"{nom}^{n}" for nom, n in conf) + "$"


def lire_conf(tex):
    return [(m.group(1), int(m.group(2))) for m in re.finditer(r"(\d[sp])\^\{?(\d+)\}?", tex)]


def notations(tex):
    return [(int(a), int(z), x) for a, z, x in re.findall(r"\^\{(\d+)\}_\{(\d+)\}\\text\{([A-Z][a-z]?)\}", tex)]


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
cours = (dossier / "cours_503.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_441.txt").read_text(encoding="utf-8")
tout = cours + exos + fiche
romains = ("I", "II", "III", "IV", "V", "VI")
P6 = V.QUIZ["parties"]
V.ok(len(P6) == 6 and all(f"## {r}. {p}" in cours for r, p in zip(romains, P6)) and "## VII." not in cours, "parties = titres du cours (I à VI)")
QZ = V.QUIZ["quiz"][:3]
V.ok([bl["parties"] for bl in QZ] == [P6[0:2], P6[2:4], P6[4:6]], "les trois quiz se partagent les six parties (2 + 2 + 2)")
for bl in QZ:
    types = [q["type"] for q in bl["questions"]]
    V.ok(len(types) == 5 and {"qcm", "vf", "saisie", "multi"} <= set(types) and ({"associer", "ordre"} & set(types)),
         f"« {bl['titre']} » : 5 questions, qcm, vf, saisie, multi et associer ou ordre")
    niv = [q["niveau"][0] for q in bl["questions"]]
    V.ok(niv == sorted(niv, key="DEA".index) and set(niv) == set("DEA"), f"« {bl['titre']} » : Découverte → Entraînement → Approfondissement")
    V.ok({q["partie"] for q in bl["questions"]} == set(bl["parties"]), f"« {bl['titre']} » : chacune de ses parties est interrogée")
V.ok(EXO["parties"] == P6 and {q["partie"] for q in EXO["questions"]} == set(P6) and len(EXO["questions"]) == 8,
     "l'épreuve porte sur les six parties, chacune avec au moins une question (8 questions)")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(EXO["duree"] <= 30 and EXO["contexte_figure"] == "ex_enonce", "épreuve : 30 min au plus ; carotte de glace dans le contexte")
V.ok(not vert(FIG["ex_enonce"]), "figure d'énoncé « ex_enonce » sans vert")
V.ok(not any(t in FIG["ex_enonce"] for t in ("neutron", "proton", "10$", "3{,}01", "2p^")),"la figure de l'énoncé ne donne aucune réponse")
textes = [EXO["contexte"]] + [q["enonce"] + q["explication"] + " ".join(q.get("choix", [])) for q in V.QUESTIONS]
V.ok(not any('" + _' in t or '+ r"' in t for t in textes), "aucun morceau de code Python dans les textes affichés")

DONNEES = ["^{31}_{15}", "2{,}88", "^{11}_{5}", "bore", "1{,}84", "5{,}4 \\times 10^{22}", "^{32}_{16}", "^{34}_{16}",
           "^{36}_{16}", "^{36}_{18}", "\\text{Mg}^{2+}", "Antarctique", "glace", "^{18}_{8}", "6{,}0 \\times 10^{-11}",
           "3{,}0 \\times 10^{-15}", "3{,}01", "$2$ mm", "$40$ m", "for A in [16, 18]", "print(len(conf))"]
enonces = " ".join(textes) + " ".join(" ".join(q.get("gauche", []) + q.get("droite", []) + q.get("etapes", [])) for q in V.QUESTIONS)
absentes = [d for d in DONNEES if d not in enonces]
V.ok(not absentes, f"les {len(DONNEES)} données contrôlées figurent dans les énoncés {absentes}")
reprises = [d for d in DONNEES if d in tout]
V.ok(not reprises, f"aucune des {len(DONNEES)} données n'est reprise du cours, des exercices ou de la fiche {reprises}")
V.ok(programme(Q["c5"]["enonce"]) not in cours and "Z = 12" in programme(Q["c5"]["enonce"]) and "Z = 17" in cours,
     "c5 : programme du cours repris avec un autre atome (Z = 12 au lieu de 17) et une ligne de plus")
V.ok(not any(lire_conf(" ".join(Q["c4"]["gauche"]))[i:i + 3] == [("1s", 2), ("2s", 2), ("2p", 5)] for i in range(1))
     and "$1s^2\\,2s^2$\"" not in str(Q["c4"]["gauche"]), "c4 : configurations différentes de l'exercice « Se repérer dans le tableau »")

# ---------------------------------------------------------------- remplissage indépendant = module des figures
V.ok(all(remplir(z) == [tuple(t) for t in V.FIGM.configuration(z)] for z in range(1, 19)), "configurations des figures = remplissage indépendant (Z = 1 à 18)")
V.ok(all(valence_de(remplir(z))[0] == V.FIGM.valence(z) for z in range(1, 19)), "électrons de valence des figures = calcul indépendant")
V.ok(all(int(V.FIGM.COLS[V.FIGM.position(z)[1]]) == colonne_de(z) and V.FIGM.position(z)[0] == valence_de(remplir(z))[1]
         for z in range(1, 19)), "positions des figures (période, colonne) = calcul indépendant")

# ================================================================ quiz 1
V.titre("Quiz 1 : constitution, masse et taille de l'atome")
(A1, Z1, X1), = notations(Q["a1"]["enonce"])
V.ok((A1, Z1, X1) == (31, 15, "P") and Q["a1"]["choix"][Q["a1"]["bonne"]] == f"${A1 - Z1}$", "a1 : N = 31 − 15 = 16")
V.ok(POINTS["a1"] == {"A": 31, "Z": 15, "N": 16} and "$15$" in Q["a1"]["choix"] and "$46$" in Q["a1"]["choix"], "a1 : schéma ; pièges Z et A + Z")
V.vf(Q["a2"], False)
V.ok("neutre" in cours and POINTS["a2"]["Z"] == POINTS["a2"]["electrons"], "a2 : seul l'atome est neutre (le noyau porte +Ze)")
Z3 = Fr(288, 100) * Fr(1, 10 ** 18) / (Fr(160, 100) * Fr(1, 10 ** 19))
V.ok(Z3 == 18 and abs(POINTS["a3"]["Z"] - 18) < 1e-9, "a3 : 2,88 × 10⁻¹⁸ / 1,60 × 10⁻¹⁹ = 18")
V.saisies(Q["a3"], Z3, Q["a3"]["tolerance"])
V.ok("1{,}60 \\times 10^{-19}" in cours and "1{,}60 \\times 10^{-19}" in Q["a3"]["enonce"], "a3 : charge élémentaire du cours")
VAL4 = ["10^{-10}", "10^{-15}", "1{,}67 \\times 10^{-27}", "9{,}11 \\times 10^{-31}"]
V.ok(all(v in d and v in cours for v, d in zip(VAL4, Q["a4"]["droite"])) and
     [("atome" in g, "noyau" in g, "nucléon" in g, "électron" in g) for g in Q["a4"]["gauche"]] ==
     [(True, False, False, False), (False, True, False, False), (False, False, True, False), (False, False, False, True)],
     "a4 : paires relues et valeurs du cours")
mn, me = Fr(167, 100) * Fr(1, 10 ** 27), Fr(911, 100) * Fr(1, 10 ** 31)
m5 = 11 * mn
N5 = Fr(1, 1000) / m5
V.ok(round(float(m5 / Fr(1, 10 ** 26)), 2) == 1.84 and round(float(N5 / 10 ** 22), 1) == 5.4 and float(5 * me / m5) < 3e-4,
     "a5 : m = 1,84 × 10⁻²⁶ kg ; 5,4 × 10²² atomes dans 1,0 g ; électrons ≈ 0,02 % de la masse")
(A5, Z5, _), = notations(Q["a5"]["enonce"])
V.cle(Q["a5"], [f"${Z5}$ protons et ${A5 - Z5}$ neutrons" in Q["a5"]["choix"][0],
                "1{,}84 \\times 10^{-26}" in Q["a5"]["choix"][1],
                float(5 * me / m5) > 0.4,
                "5{,}4 \\times 10^{22}" in Q["a5"]["choix"][3],
                Fr(1, 10 ** 10) / Fr(1, 10 ** 15) == 10])
V.ok(POINTS["a5"]["dessin"] == {"p": 5, "n": 6} and abs(POINTS["a5"]["m"] - float(m5)) < 1e-35, "a5 : noyau dessiné (5 p, 6 n) et masse du schéma")

# ================================================================ quiz 2
V.titre("Quiz 2 : élément chimique et cortège électronique")
iso = []
for c in Q["b1"]["choix"]:
    (a, z, _), (b, y, _) = notations(c)
    iso.append(z == y and a != b)
V.ok(iso == [i == Q["b1"]["bonne"] for i in range(4)], f"b1 : seule la bonne paire a même Z et A différents {iso}")
V.ok(POINTS["b1"] == {"S32": {"p": 16, "n": 16}, "S34": {"p": 16, "n": 18}}, "b1 : noyaux dessinés (16 p ; 16 et 18 n)")
V.vf(Q["b2"], True)
V.ok(POINTS["b2"] == {"atome": (12, 12), "ion": (12, 10)}, "b2 : Mg (12 p, 12 e) et Mg²⁺ (12 p, 10 e)")
v3, _ = valence_de(remplir(5))
V.ok(v3 == 3 and POINTS["b3"]["valence"] == 3 and "($Z = 5$)" in Q["b3"]["enonce"], "b3 : bore 1s² 2s² 2p¹ → 3 électrons de valence")
V.saisies(Q["b3"], v3, Q["b3"]["tolerance"])
V.ok(Q["b4"]["etapes"] == [f"${nom}^{n}$" for nom, n in remplir(16)] and [tuple(t) for t in POINTS["b4"]["conf"]] == remplir(16),
     "b4 : soufre 1s² 2s² 2p⁶ 3s² 3p⁴, dans l'ordre de remplissage")
c5x = lire_conf(Q["b5"]["enonce"])
Zx = sum(n for _, n in c5x)
vx, nx = valence_de(c5x)
V.ok(c5x == remplir(Zx) and Zx == 13 and POINTS["b5"] == {"Z": 13, "valence": 3}, "b5 : X a Z = 13 ; configuration conforme au remplissage")
V.cle(Q["b5"], [f"$Z = {Zx}$" in Q["b5"]["choix"][0], f"${vx}$ électron de valence" in Q["b5"]["choix"][1], f"$n = {nx}$" in Q["b5"]["choix"][2],
                dict(c5x)["2p"] == 6 and "2p" in Q["b5"]["choix"][3], lire_conf(Q["b5"]["choix"][4]) == remplir(Zx)])

# ================================================================ quiz 3
V.titre("Quiz 3 : tableau périodique et configuration avec Python")
V.ok(Q["c1"]["choix"][Q["c1"]["bonne"]] == f"la colonne ${7 + 10}$" and POINTS["c1"]["colonne"] == 17
     and [colonne_de(z) for z in (9, 17)] == [17, 17], "c1 : 7 électrons de valence → colonne 17 (F, Cl)")
V.vf(Q["c2"], False)
V.ok(len({colonne_de(z) for z in range(11, 19)}) == 8 and POINTS["c2"]["periode3"][0] == "Na" and POINTS["c2"]["periode3"][-1] == "Ar",
     "c2 : une période couvre huit familles différentes (Na → Ar)")
Z3c = [z for z in range(1, 19) if colonne_de(z) == 17 and valence_de(remplir(z))[1] == 2]
V.ok(Z3c == [9] and POINTS["c3"]["Z"] == 9 and tuple(POINTS["c3"]["position"]) == V.FIGM.position(9), "c3 : période 2, colonne 17 → Z = 9 (fluor)")
V.saisies(Q["c3"], 9, Q["c3"]["tolerance"])
paires = []
for g, d in zip(Q["c4"]["gauche"], Q["c4"]["droite"]):
    cf = lire_conf(g)
    z = sum(n for _, n in cf)
    paires.append(cf == remplir(z) and d == f"colonne ${colonne_de(z)}$")
V.ok(all(paires) and len(set(Q["c4"]["droite"])) == 4, f"c4 : chaque configuration va avec sa colonne {paires}")
V.ok(POINTS["c4"] == {"Z": [16, 5, 7, 6], "valence": [6, 3, 5, 4], "colonne": [16, 13, 15, 14]}, "c4 : tableau du schéma")
code5 = programme(Q["c5"]["enonce"])
env5, out5 = executer(code5)
env20, out20 = executer(code5.replace("Z = 12", "Z = 20"))
V.ok(out5 == ["1s2 2s2 2p6 3s2", "4"] and env5["Z"] == 0, f"c5 : affichage exécuté {out5}, Z final = {env5['Z']}")
V.ok(env20["Z"] == 2 and out20[0] == "1s2 2s2 2p6 3s2 3p6", "c5 : avec Z = 20, 18 électrons placés, 2 restent")
V.cle(Q["c5"], [int(out5[1]) == valence_de(remplir(12))[0], f"`{out5[0]}`" in Q["c5"]["choix"][1], env20["Z"] == 0,
                env5["Z"] == 0 and "`0`" in Q["c5"]["choix"][3], "3p" not in out5[0]])
tours, Zr = [], 12
for nom, cap in ORDRE:
    n = min(Zr, cap)
    Zr -= n
    tours.append((nom, n, Zr))
V.ok(POINTS["c5"]["tours"] == tours, "c5 : tableau des tours du schéma")

# ================================================================ épreuve
V.titre("Épreuve : l'oxygène des glaces de l'Antarctique")
ctx = EXO["contexte"]
for t in ("$^{16}_{8}\\text{O}$", "$^{18}_{8}\\text{O}$", "1{,}67 \\times 10^{-27}", "6{,}0 \\times 10^{-11}", "3{,}0 \\times 10^{-15}"):
    V.ok(t in ctx, f"contexte : « {t} »")
V.ok(POINTS["epreuve"] == {"O16": (8, 8), "O18": (8, 10)}, "épreuve : compositions des deux isotopes")
V.ok(Q["x1"]["choix"][Q["x1"]["bonne"]] == f"$8$ protons, ${18 - 8}$ neutrons et $8$ électrons" and POINTS["x1"]["dessin"] == {"p": 8, "n": 10},
     "x1 : 8 protons, 10 neutrons, 8 électrons (noyau dessiné conforme)")
V.vf(Q["x2"], True)
V.ok(POINTS["x2"] == {"O16": {"p": 8, "n": 8}, "O18": {"p": 8, "n": 10}}, "x2 : même Z, A différents")
m3 = 18 * mn / Fr(1, 10 ** 26)
V.ok(round(float(m3), 2) == 3.01 and abs(POINTS["x3"]["m"] - float(18 * mn)) < 1e-35, "x3 : 18 × 1,67 × 10⁻²⁷ = 3,01 × 10⁻²⁶ kg")
V.saisies(Q["x3"], m3, Q["x3"]["tolerance"])
V.ok(Q["x4"]["choix"][Q["x4"]["bonne"]] == ecrire(remplir(8)) and ecrire(remplir(18)) in Q["x4"]["choix"]
     and [tuple(t) for t in POINTS["x4"]["conf"]] == remplir(8), "x4 : 1s² 2s² 2p⁴ (8 électrons) ; piège : 18 électrons")
p8, c8 = valence_de(remplir(8))[1], colonne_de(8)
V.ok(Q["x5"]["droite"] == [f"${p8}$", f"${c8}$", f"${valence_de(remplir(8))[0]}$", "bloc p"] and remplir(8)[-1][0][1] == "p",
     "x5 : période 2, colonne 16, 6 électrons de valence, bloc p")
rap = Fr(60, 10) * Fr(1, 10 ** 11) / (Fr(30, 10) * Fr(1, 10 ** 15))
R6 = 2 * rap / 1000
V.ok(rap == 20000 and R6 == 40 and POINTS["x6"]["rayon_m"] == 40, "x6 : rapport 2,0 × 10⁴ ; 2 mm × 2,0 × 10⁴ = 40 m")
V.saisies(Q["x6"], R6, Q["x6"]["tolerance"])
V.ok(valence_de(remplir(16))[0] == valence_de(remplir(8))[0] == 6 and colonne_de(16) == colonne_de(8) and Q["x7"]["bonne"] == 0
     and POINTS["x7"]["valences"] == (6, 6), "x7 : soufre et oxygène, 6 électrons de valence, même colonne")
code8 = programme(Q["x8"]["enonce"])
env8, out8 = executer(code8)
V.ok(out8 == ["16 8 2.67", "18 10 3.01"], f"x8 : affichage exécuté {out8}")
V.cle(Q["x8"], [False, len(out8) == 2, f"`{out8[0]}`" in Q["x8"]["choix"][2], out8[0].split()[2] == out8[1].split()[2],
                "N = A - 8" in code8 and 8 == 8])
V.ok(POINTS["x8"] == [False, True, True, False, True], "x8 : verdicts du schéma")

V.fin()
