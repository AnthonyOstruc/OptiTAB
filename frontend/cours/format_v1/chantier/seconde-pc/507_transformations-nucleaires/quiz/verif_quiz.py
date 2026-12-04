# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Transformations nucléaires » (physique-chimie Seconde, notion 507).

Chaque écriture ${}^{A}_{Z}\text{X}$ des énoncés et des corrections est relue (le symbole correspond au nombre de charge) ;
chaque équation nucléaire est relue (conservation de A et de Z, inconnue recalculée) ; équations chimiques relues atome
par atome ; nucléons comptés sur les schémas ; énergies et nombres recalculés ; programmes Python exécutés et
affichages comparés aux affirmations ; énoncés sans vert ; données absentes du cours, des exercices et de la fiche.

    python verif_quiz.py
"""
import contextlib
import io
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402
import quiz_verif_commun  # noqa: E402

quiz_verif_commun.VERTS += ("legV", "flV", "grosV")  # notes, flèches et écritures vertes de ce chapitre

V = Verif(__file__)
Q, FIG, POINTS, MF = V.Q, V.FIG, V.FIGM.POINTS, V.FIGM
EXO = V.QUIZ["quiz"][3]
DOSSIER = Path(__file__).resolve().parents[1]
SOURCES = "".join((DOSSIER / n).read_text(encoding="utf-8") for n in ("cours_509.txt", "exercices.txt", "fiche_447.txt"))

Z_DE = {"H": 1, "He": 2, "Li": 3, "C": 6, "O": 8, "Ne": 10, "Na": 11, "Mg": 12, "Ar": 18, "Ca": 20, "Cu": 29, "Rb": 37, "Zr": 40,
        "Te": 52, "I": 53, "Xe": 54, "Cs": 55, "Ra": 88, "Th": 90, "U": 92, "Np": 93, "Pu": 94, "Am": 95, "Cm": 96, "n": 0, "p": 1}
SYMB = {z: x for x, z in Z_DE.items() if x not in ("n", "p")}
NOYAU = re.compile(r"(?:(\d+)\\,)?\{\}\^\{(-?\w+)\}_\{(-?\w+)\}\\text\{(\w+)\}")


# ---------------------------------------------------------------- écritures et équations nucléaires
def termes(texte):
    """« 3\\,{}^{1}_{0}\\text{n} + … » → liste (coef, A, Z, X) ; A ou Z inconnus restent des lettres."""
    out = []
    for c, a, z, x in NOYAU.findall(texte):
        conv = (lambda v: int(v) if re.fullmatch(r"-?\d+", v) else v)
        out.append((int(c) if c else 1, conv(a), conv(z), x))
    return out


def equation(texte):
    """Membres d'une équation nucléaire écrite en LaTeX (éventuellement sur deux lignes $$ … $$)."""
    eq = " ".join(re.findall(r"\$\$(.*?)\$\$", texte, re.S)) or texte
    g, d = eq.split("\\rightarrow")
    return termes(g), termes(d)


def somme(membre, k):
    return sum(c * t[k] for c, *t in membre)


def conservee(g, d):
    return somme(g, 0) == somme(d, 0) and somme(g, 1) == somme(d, 1)


def textes(q):
    yield q.get("enonce", "")
    yield q.get("explication", "")
    for cle in ("gauche", "droite"):
        yield from q.get(cle, [])
    if q["id"] != "a1":                       # a1 : écritures fausses proposées exprès
        yield from q.get("choix", [])


# ---------------------------------------------------------------- équations chimiques
def compo(formule):
    tot = Counter()
    for el, n in re.findall(r"([A-Z][a-z]?)(?:_\{?(\d+)\}?)?", formule):
        tot[el] += int(n or 1)
    return tot


def chimique(eq):
    eq = re.sub(r"\((s|l|g|aq)\)", "", eq)
    g, d = eq.split(" \\rightarrow ")

    def bilan(m):
        tot = Counter()
        for e in m.split(" + "):
            mm = re.fullmatch(r"(\d+)\\,(.+)", e.strip())
            k, f = (int(mm.group(1)), mm.group(2)) if mm else (1, e.strip())
            for el, n in compo(f).items():
                tot[el] += k * n
        return tot
    return bilan(g) == bilan(d), set(bilan(g)) == set(bilan(d))


def programme(enonce):
    return re.search(r"```python\n(.*?)```", enonce, re.S).group(1)


def executer(code):
    sortie = io.StringIO()
    with contextlib.redirect_stdout(sortie):
        exec(code, {})
    return sortie.getvalue().split("\n")[:-1]


def ecrit(q, *morceaux):
    texte = q["enonce"] + q.get("explication", "") + "".join(q.get("choix", []))
    return all(m in texte for m in morceaux)


V.titre("Structure")
V.structure()
P = V.QUIZ["parties"]
V.ok([b["parties"] for b in V.QUIZ["quiz"][:3]] == [P[0:2], P[1:3], P[3:5]], "quiz 1 : parties I-II ; quiz 2 : II-III ; quiz 3 : IV-V")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(set(EXO["parties"]) == set(P) and {q["partie"] for q in EXO["questions"]} == set(P), "épreuve : les cinq parties du cours")
cours = (DOSSIER / "cours_509.txt").read_text(encoding="utf-8")
V.ok(all(f". {p}" in cours for p in P), "parties = titres des sections du cours")
V.ok(all("::: attention Erreur fréquente" in q["explication"] and re.search(r"^1\. \*\*.*\n2\. \*\*.*\n3\. \*\*", q["explication"], re.M)
         for q in V.QUESTIONS), "chaque correction : 3 étapes numérotées, un résultat et une erreur fréquente")
V.ok(all("(figure)" in q["explication"] for q in V.QUESTIONS), "chaque correction renvoie à son schéma « (figure) »")
for q in V.QUESTIONS:
    for bloc in re.findall(r"```python\n(.*?)```", q["enonce"], re.S):
        V.ok(max(len(l) for l in bloc.split("\n")) <= 36, f"{q['id']} : lignes de code de 36 caractères au plus (téléphone)")

V.titre("Écritures symboliques")
n_ecr = 0
for q in V.QUESTIONS + [{"id": "contexte", "enonce": EXO["contexte"]}]:
    for texte in textes(q):
        for c, a, z, x in termes(texte):
            if isinstance(z, int):
                n_ecr += 1
                V.ok(Z_DE.get(x) == z or (x == "e" and z in (-1, 1)), f"{q['id']} : {x} {a} avec Z = {z}")
_fichiers = "".join((Path(__file__).with_name(n)).read_text(encoding="utf-8") for n in ("quiz.py", "exercice.py"))
_attendu = len(re.findall(r"\{\}\^\{\d+\}_\{-?\d+\}", _fichiers)) - len(Q["a1"]["choix"])
V.ok(n_ecr >= _attendu, f"{n_ecr} écritures relues (au moins {_attendu} : toutes sauf les choix volontairement faux du a1)")

V.titre("Données")
for mot in ("lithium", "argon", "calcium", "sodium", "cuivre", "américium", "plutonium", "zirconium", "propane", "Perseverance",
            "MOXIE", "thermocouple", "2{,}9 \\times 10^{-12}", "6{,}5 \\times 10^{-19}", "9{,}0 \\times 10^{-13}", "5{,}5",
            "_{94}", "_{95}", "_{37}", "_{55}", "{}^{131}", "{}^{22}_{11}", "{}^{40}_{18}", "{}^{239}", "{}^{103}"):
    V.ok(mot not in SOURCES, f"donnée « {mot} » absente du cours, des exercices et de la fiche")

V.titre("Quiz 1 : noyaux, isotopes et désintégrations")
A1, Z1 = POINTS["a1"]["noyau"]
V.ok(POINTS["a1"]["compte"] == (Z1 + 1, A1 - Z1 + 1), f"a1 : schéma = {Z1} protons et {A1 - Z1} neutrons (légende comprise : {POINTS['a1']['compte']})")
V.cle(Q["a1"], [termes(c)[0][1:] == (A1, Z1, "Li") for c in Q["a1"]["choix"]])
(Aa, Za, _), (Ac, Zc, _) = POINTS["a2"]
V.vf(Q["a2"], Za == Zc)
V.ok(Aa == Ac and Za != Zc and ecrit(Q["a2"], f"${Aa - Za}$ et ${Ac - Zc}$"), "a2 : même A, Z différents (22 et 20 neutrons)")
g3 = termes(Q["a3"]["enonce"])
V.ok(g3[0][1:] == (131, 53, "I") and g3[1][1:] == (0, -1, "e"), "a3 : iode 131 et électron")
z3 = 53 - (-1)
V.saisies(Q["a3"], z3, 0)
V.ok(SYMB[z3] == "Xe" and POINTS["a3"]["Z_forme"] == z3 and "52" in Q["a3"]["refusees"] and conservee([(1, 131, 53, "I")], [(1, 131, 54, "Xe"), (1, 0, -1, "e")]),
     "a3 : Z = 54, le xénon ; 53 − 1 = 52 refusé")
for g, d, (A, Z, X) in zip(Q["a4"]["gauche"], Q["a4"]["droite"], POINTS["a4"]):
    V.ok(termes(g)[0][1:] == (A, Z, X) and d == f"${Z}$ protons et ${A - Z}$ neutrons", f"a4 : {X} {A} → {Z} protons, {A - Z} neutrons")
V.ok(POINTS["a4"][2][1] == POINTS["a4"][3][1] and ecrit(Q["a4"], "isotopes du cuivre"), "a4 : cuivre 63 et 65 isotopes")
g5 = termes(Q["a5"]["enonce"])
A5, Z5 = g5[0][1], g5[0][2]
A5f, Z5f = A5 - 0, Z5 - 1
V.ok(g5[1][1:] == (0, 1, "e") and (A5f, Z5f) == POINTS["a5"]["apres"] and SYMB[Z5f] == "Ne", "a5 : sodium 22 → néon 22 + positon")
V.ok(POINTS["a5"]["compte"] == (Z5 + Z5f + 1, (A5 - Z5) + (A5f - Z5f) + 1), f"a5 : nucléons dessinés {POINTS['a5']['compte']}")
V.cle(Q["a5"], [A5f == 22, Z5f == 12, SYMB[Z5f] == "Ne", Z5f == Z5, Z5f == Z5 - 1 and A5f - Z5f == A5 - Z5 + 1])

V.titre("Quiz 2 : désintégrations, fission et fusion")
V.cle(Q["b1"], ["légers" in c and "plus lourd" in c for c in Q["b1"]["choix"]])
nb1 = POINTS["b1"]["noyaux"]
V.ok(conservee([(1, *nb1[0], ""), (1, *nb1[1], "")], [(1, *nb1[2], ""), (1, *nb1[3], "")]) and max(a for a, _ in nb1[2:]) > max(a for a, _ in nb1[:2]),
     "b1 : H 2 + He 3 → He 4 + p conservée, noyau formé plus lourd")
V.ok(POINTS["b1"]["compte"] == (sum(z for _, z in nb1) + 1, sum(a - z for a, z in nb1) + 1), f"b1 : nucléons dessinés {POINTS['b1']['compte']}")
V.vf(Q["b2"], False)
(a, z, x), (a2, z2, x2) = POINTS["b2"]
V.ok(conservee([(1, a, z, x)], [(1, a2, z2, x2), (1, 4, 2, "He")]) and SYMB[z2] == x2 and z2 != z and ecrit(Q["b2"], "${}^{237}_{93}\\text{Np}$"),
     "b2 : américium 241 → neptunium 237 + hélium 4 ; l'élément change")
g, d = equation(Q["b3"]["enonce"])
A_zr = somme(g, 0) - sum(c * t[0] for c, *t in d if isinstance(t[0], int))
V.saisies(Q["b3"], A_zr, 0)
d_ok = [(c, A_zr if t[0] == "A" else t[0], t[1], t[2]) for c, *t in d]
V.ok(A_zr == 103 and conservee(g, d_ok) and POINTS["b3"]["apres"][1] == (103, 40) and SYMB[40] == "Zr",
     f"b3 : A = {A_zr} ; nombre de charge conservé")
V.ok(["105", "102", "106"] == Q["b3"]["refusees"] and 240 - 134 - 1 == 105 and 239 - 134 - 3 == 102 and 240 - 134 == 106,
     "b3 : erreurs refusées (un seul neutron, neutron incident oublié, neutrons oubliés)")
et = Q["b4"]["etapes"]
V.ok("frappe" in et[0] and "se casse" in et[1] and "libérés" in et[2] and "barres" in et[3] and "nouvelle fission" in et[4],
     "b4 : neutron incident, fission, neutrons libérés, barres, nouvelle fission")
V.ok(POINTS["b4"]["num_x"] == sorted(POINTS["b4"]["num_x"]), "b4 : étapes numérotées de gauche à droite sur le schéma")
g, d = equation(Q["b5"]["enonce"])
gA, dA = [t[0] for _, *t in g], [t[0] for _, *t in d]
V.ok([(c, *t[:2]) for c, *t in g] == [(1, 3, 2), (1, 3, 2)] and conservee(g, d), "b5 : He 3 + He 3 → He 4 + 2 H 1 conservée")
V.ok(POINTS["b5"]["compte"] == (2 + 2 + 2 + 1 + 1 + 1, 1 + 1 + 2 + 1), f"b5 : nucléons dessinés {POINTS['b5']['compte']}")
V.cle(Q["b5"], [somme(g, 0) == somme(d, 0), somme(g, 1) == somme(d, 1), max(dA) < max(gA), all(t[1] > 0 for _, *t in g), 3 - 2 == 4 - 2])

V.titre("Quiz 3 : énergie et nature des transformations")
V.cle(Q["c1"], [c == "chauffer de l'eau" for c in Q["c1"]["choix"]])
eq_c2 = re.search(r"\\mathrm\{(.*?)\}\$", Q["c2"]["enonce"]).group(1)
V.ok(chimique(eq_c2) == (True, True) and eq_c2 == POINTS["c2"], "c2 : combustion du propane conservée, mêmes éléments")
V.vf(Q["c2"], not chimique(eq_c2)[1])
E_f, E_c = POINTS["c3"]["fusion"], POINTS["c3"]["combustion"]
V.saisies(Q["c3"], E_f / E_c, Q["c3"]["tolerance"])
V.ok(ecrit(Q["c3"], "2{,}9 \\times 10^{-12}", "6{,}5 \\times 10^{-19}") and f"{E_c / E_f:.1e}" == "2.2e-07" and "2,2×10^-7" in Q["c3"]["refusees"]
     and 1e5 < E_f / E_c < 1e7, f"c3 : rapport {E_f / E_c:.3g} ; l'inverse 2,2 × 10⁻⁷ est refusé")
V.ok(abs(E_c * 6.022e23 - 393.5e3) / 393.5e3 < 0.01, f"c3 : 6,5 × 10⁻¹⁹ J × N_A = {E_c * 6.022e23 / 1e3:.0f} kJ/mol (combustion du carbone : 393,5 kJ/mol)")
V.ok(abs(E_f / 1.602e-13 - 18.35) < 0.5, f"c3 : 2,9 × 10⁻¹² J = {E_f / 1.602e-13:.1f} MeV (fusion D + He 3 : 18,3 MeV)")
NATURE = {"fond": "transformation physique", "brûle": "transformation chimique", "forment un noyau": "transformation nucléaire : fusion",
          "se casse": "transformation nucléaire : fission"}
for g4, d4 in zip(Q["c4"]["gauche"], Q["c4"]["droite"]):
    V.ok([v for k, v in NATURE.items() if k in g4] == [d4], f"c4 : « {g4[:30]}… » → {d4}")
V.ok(chimique("2\\,Mg + O_2 \\rightarrow 2\\,MgO") == (True, True) and conservee([(3, 4, 2, "He")], [(1, 12, 6, "C")]),
     "c4 : magnésium conservé ; 3 He 4 → C 12 conservée")
code5 = programme(Q["c5"]["enonce"])
out5 = executer(code5)
out_co = executer(code5.replace('{"Pu"}', '{"C", "O"}').replace('{"Xe", "Zr"}', '{"C", "O"}'))
out_eau = executer(code5.replace('{"Pu"}', '{"H", "O"}').replace('{"Xe", "Zr"}', '{"H", "O"}'))
V.ok(out5 == ["nouveaux éléments"] and out_co == out_eau == ["mêmes éléments"], f"c5 : affichages {out5}, {out_co}, {out_eau}")
V.ok([r[1] for r in POINTS["c5"]] == [False, True, True], "c5 : tableau de la correction conforme aux exécutions")
V.cle(Q["c5"], [out5 == ["nouveaux éléments"], out5 == ["nouveaux éléments"], out_co == ["nouveaux éléments"], out_co == out_eau,
                re.search(r"\bA\b", code5) is not None])

V.titre("Épreuve : le générateur d'un rover martien")
E = POINTS["epreuve"]
V.ok(all(m in EXO["contexte"] for m in ("${}^{238}_{94}\\text{Pu}$", "9{,}0 \\times 10^{-13}", "2\\,000", "5{,}5")), "épreuve : données du contexte")
V.ok(abs(E["E"] / 1.602e-13 - 5.59) < 0.05, f"épreuve : 9,0 × 10⁻¹³ J = {E['E'] / 1.602e-13:.2f} MeV (désintégration du plutonium 238 : 5,59 MeV)")
x1 = POINTS["x1"]
V.cle(Q["x1"], [("même nombre de protons" in c) == (x1[0][1] == x1[1][1] and x1[0][0] - x1[0][1] != x1[1][0] - x1[1][1]) and "isotopes" in c
                for c in Q["x1"]["choix"]])
V.vf(Q["x2"], False)
Af, Zf = E["Pu"][0] - E["He"][0], E["Pu"][1] - E["He"][1]
V.ok((Af, Zf) == E["forme"] and SYMB[Zf] == "U", f"x3 : noyau formé ({Af}, {Zf}) : uranium")
V.cle(Q["x3"], [termes(c)[0][1:] == (Af, Zf, SYMB[Zf]) for c in Q["x3"]["choix"]])
V.ok(termes(Q["x3"]["choix"][2])[0][1:3] == (E["Pu"][0] + 4, E["Pu"][1] + 2), "x3 : le piège des nombres additionnés")
g, d = equation(Q["x4"]["enonce"])
x_n = (somme(g, 0) - sum(c * t[0] for c, *t in d[:2])) // d[2][1]
V.saisies(Q["x4"], x_n, 0)
V.ok(x_n == POINTS["x4"]["x"] == 2 and conservee(g, d[:2] + [(x_n, 1, 0, "n")]), f"x4 : x = {x_n}, A et Z conservés")
n5 = E["P"] / E["E"]
V.saisies(Q["x5"], n5, Q["x5"]["tolerance"])
V.ok(abs(POINTS["x5"] - n5) < 1 and f"{E['E'] / E['P']:.1e}" == "4.5e-16" and "4,5×10^-16" in Q["x5"]["refusees"], f"x5 : {n5:.3g} désintégrations par seconde")
Pe = E["P"] * E["rendement"]
V.ok(abs(Pe - 110) < 1e-9 and abs(POINTS["x6"]["pertes"] - 1890) < 1e-9 and ecrit(Q["x6"], "1\\,890"), "x6 : 2 000 × 0,055 = 110 W ; pertes 1 890 W")
V.cle(Q["x6"], [True, False, abs(Pe - 110) < 1, False, True])
V.ok(all(chimique(e) == (True, True) for e in POINTS["x7"]["chimiques"]) and chimique("CO_2(s) \\rightarrow CO_2(g)") == (True, True),
     "x7 : Pu + O2 → PuO2 et 2 CO2 → 2 CO + O2 conservées, mêmes éléments")
V.ok(ecrit(Q["x7"], "\\mathrm{2\\,CO_2 \\rightarrow 2\\,CO + O_2}") and POINTS["x7"]["natures"] == ["nucléaire", "chimique", "physique", "chimique"],
     "x7 : natures du tableau de la correction")
V.cle(Q["x7"], [Zf != E["Pu"][1], False, True, chimique("2\\,CO_2 \\rightarrow 2\\,CO + O_2")[1], False])
code8 = programme(Q["x8"]["enonce"])
out8 = executer(code8)
out8e = executer(code8.replace("A, Z = A - 4, Z - 2", "A, Z = A, Z + 1"))
V.ok(out8 == POINTS["x8"]["lignes"] == ["234 92", "230 90", "226 88"], f"x8 : affichage exécuté {out8}")
V.ok([SYMB[int(l.split()[1])] for l in out8] == ["U", "Th", "Ra"] and POINTS["x8"]["noms"] == ["uranium", "thorium", "radium"],
     "x8 : uranium 234, thorium 230, radium 226")
V.ok(out8e == ["238 95", "238 96", "238 97"] and conservee([(1, 238, 94, "Pu")], [(1, 238, 95, "Am"), (1, 0, -1, "e")]),
     "x8 : avec A, Z = A, Z + 1 : A inchangé, Z + 1 (émission d'un électron)")
pas = [(int(a) - int(b), int(z) - int(w)) for (a, z), (b, w) in zip([l.split() for l in ["238 94"] + out8[:-1]], [l.split() for l in out8])]
V.cle(Q["x8"], [all(p == (4, 2) for p in pas), out8[0] == "234 92" and SYMB[92] == "U", len(out8) == 4,
                all(l.endswith(" 94") for l in out8), out8e[0] == "238 95"])

V.titre("Résultats cités par leur contenu")
for q in V.QUESTIONS:
    if q["type"] == "multi":
        res = re.search(r"::: resultat\n(.*?)\n:::", q["explication"], re.S).group(1)
        V.ok(res.startswith("Vraies : ") and res.count(" ; ") == len(q["bonnes"]) - 1, f"{q['id']} : résultat « Vraies : … » ({len(q['bonnes'])} éléments)")

V.fin()
