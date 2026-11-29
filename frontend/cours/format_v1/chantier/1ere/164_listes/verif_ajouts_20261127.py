# -*- coding: utf-8 -*-
"""Valeurs écrites le 27/11 (couverture du programme 2026) : supprimer un élément (cours II.3), fréquence des lettres
(cours IV, exercice « français ou anglais ? », figures). Les sorties « console » sont aussi comparées par
verif_listes.py ; ici, on recalcule les effectifs à partir des deux textes de référence."""
import re
from pathlib import Path

ICI = Path(__file__).resolve().parent
COURS = (ICI / "cours_152.txt").read_text(encoding="utf-8")
FICHE = (ICI / "fiche_62.txt").read_text(encoding="utf-8")
EXOS = (ICI / "exercices.txt").read_text(encoding="utf-8")
FIG = (ICI / "figures" / "figures.py").read_text(encoding="utf-8")
N_ = [0]


def ok(c, m):
    N_[0] += 1
    assert c, m


BLOCS = {re.search(r"^Id: (\S+)", b, re.M).group(1): b for b in EXOS.split("\n===\n") if re.search(r"^Id: \S+", b, re.M)}
LT = next(b for b in BLOCS.values() if "Fréquence des lettres d’un texte : français ou anglais ?" in b)

# ---------------- cours : supprimer
L = [4, 7, 1, 7, 9]
L.remove(7)
a = list(L)
x = L.pop(0)
del L[-1]
ok(a == [4, 1, 7, 9] and x == 4 and L == [1, 7], "cours : remove, pop, del")
ok("### 3. Supprimer un élément" in COURS and "### 4. Indices et rangs d’une suite" in COURS, "cours : numérotation II")

# ---------------- cours : fréquence de e dans « le chat et le chien »
M = [c for c in "le chat et le chien" if c != " "]
ok(len(M) == 15 and M.count("e") == 4 and abs(4 / 15 - 0.26666666666666666) < 1e-15, "cours : 15 lettres, 4 e")
ok("\\frac{4}{15} \\approx 27\\,\\%" in COURS, "cours : 27 %")

# ---------------- exercice : questions 1 à 3
L = list("le chat dort")
ok(len(L) == 12 and [i for i, c in enumerate(L) if c == " "] == [2, 7], "Q1 : 12 caractères, espaces aux indices 2 et 7")
while " " in L:
    L.remove(" ")
ok(L == list("lechatdort") and len(L) == 10, "Q1 : 10 lettres")
ok(L.count("t") / len(L) == 0.2 and L.count("e") / len(L) == 0.1, "Q3 : 0.2 et 0.1")

# ---------------- exercice : question 4 (textes de référence, non montrés aux élèves)
A = "the white horse walks with the children through the woods while the wind blows over the hills"
B = "chaque jour un pigeon vient sur le toit de notre maison pour manger le pain que nous laissons pour lui"
LA = [c for c in A if c != " "]
LB = [c for c in B if c != " "]
ok(len(LA) == 77 and len(LB) == 83, "Q4 : totaux 77 et 83")
eff_a = {l: LA.count(l) for l in "ehuw"}
eff_b = {l: LB.count(l) for l in "ehuw"}
ok(eff_a == {"e": 10, "h": 13, "u": 1, "w": 7} and eff_b == {"e": 9, "h": 1, "u": 9, "w": 0}, f"Q4 : effectifs {eff_a} {eff_b}")
for l in "ehuw":
    ok(f"| {l} | ${eff_a[l]}$ | ${eff_b[l]}$ |" in LT, f"Q4 : ligne {l} du tableau")
ok("| total | $77$ | $83$ |" in LT, "Q4 : ligne total")
ok(round(13 / 77, 3) == 0.169 and round(1 / 77, 3) == 0.013 and round(1 / 83, 3) == 0.012 and round(9 / 83, 3) == 0.108
   and round(7 / 77, 3) == 0.091, "Q4 : fréquences")
ok(round(100 * 13 / 77) == 17 and round(100 * 1 / 77) == 1 and round(100 * 1 / 83) == 1 and round(100 * 9 / 83) == 11, "Q4 : pourcentages arrondis")
ok('EFF_A = {"e": 10, "h": 13, "u": 1, "w": 7}' in FIG and 'EFF_B = {"e": 9, "h": 1, "u": 9, "w": 0}' in FIG, "figure : effectifs")
ok(all(c not in B for c in "éèêàâîïôûùç") and "the" in A, "textes sans accents")

# ---------------- exercice : question 5
L = ["e", "e", "t"]
for x in L:
    if x == "e":
        L.remove(x)
ok(L == ["e", "t"], "Q5 : le programme de l’élève laisse un e")
L = ["e", "e", "t"]
while "e" in L:
    L.remove("e")
ok(L == ["t"] and [x for x in ["e", "e", "t"] if x != "e"] == ["t"], "Q5 : corrections")

# ---------------- textes
ok(EXOS.count("::: attention Erreur fréquente") == EXOS.count("## Question "), "une erreur fréquente par question")
ok(len(BLOCS) == 10 and "Id: 4947\n" not in EXOS, "10 exercices, 4947 retiré")
ok("- Supprimer : `L.remove(v)`" in COURS and "6. Supprimer des éléments pendant un parcours" in COURS
   and "« `L.remove(3)` supprime l’élément d’indice $3$ » : **faux**" in COURS, "cours : À retenir, erreurs, vrai / faux")
ok("- Supprimer : `L.remove(v)` enlève la première valeur" in FICHE and "Fréquence d’une lettre" in FICHE, "fiche")
print(f"TOUT EST JUSTE ({N_[0]} contrôles)")
