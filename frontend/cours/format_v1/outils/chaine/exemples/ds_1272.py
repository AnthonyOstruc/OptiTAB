# -*- coding: utf-8 -*-
"""Exercice 1272 : « DS » → « Type bac » à 10 questions numérotées (A1→1 … E2→10)."""
import re
import sys
from pathlib import Path

p = Path(sys.argv[1]) / "exercices.txt"
t = p.read_text(encoding="utf-8")
blocs = t.split("\n===\n")
k = [i for i, b in enumerate(blocs) if re.search(r"^Id: 1272$", b, re.M)][0]
b = blocs[k]
NUM = {c: str(i) for i, c in enumerate(["A1", "A2", "B1", "B2", "C1", "C2", "D1", "D2", "E1", "E2"], 1)}

b = b.replace("=== DS - Devoir surveillé complet", "=== Type bac - Synthèse : dénombrer dans des situations variées", 1)
b = b.replace("Ce devoir surveillé couvre l’ensemble du chapitre sur la combinatoire et le dénombrement.",
              "Cet exercice de synthèse mobilise toutes les méthodes du chapitre. Les parties sont indépendantes.", 1)
tete, reste = b.split("\nÉtapes:", 1)
et, sol = reste.split("\nSolution:", 1)


def num_enonce(m):
    txt = m.group(2)
    return f"{NUM[m.group(1)]}. {txt[0].upper()}{txt[1:]}"


tete, n = re.subn(r"^- \*\*Question ([A-E][12]) :\*\* (.+)$", num_enonce, tete, flags=re.M)
assert n == 10, n
tete = re.sub(r"^  - ([a-c]\))", r"   - \1", tete, flags=re.M)

et, n = re.subn(r"^## Partie [A-E] : [^\n]*\n\n", "", et, flags=re.M)
assert n == 5, n
et, n = re.subn(r"^## Question ([A-E][12]) :", lambda m: f"## Question {NUM[m.group(1)]} :", et, flags=re.M)
assert n == 10, n
a = "## Question 10 : Le tournoi\n\n"
assert et.count(a) == 1
et = et.replace(a, a + "::: methode\nPour chaque question, on se demande si l’ordre compte : choisir un groupe d’équipes, c’est choisir une partie ; pour des matchs non numérotés, on évite de compter plusieurs fois la même répartition.\n:::\n\n")

nouvelle_sol = """
<!-- optitab:1 -->
1. $4 \\times 6 \\times 5 = 120$ menus.
2. $7! = 5\\,040$ façons.
3. $A_{12}^3 = 1\\,320$ podiums.
4. $\\dbinom{15}{5} = 3\\,003$ groupes.
5. $26 \\times 25 \\times 10^3 = 650\\,000$ codes.
6. $\\dbinom{9}{4} \\times \\dbinom{5}{3} = 1\\,260$ rangements.
7. $1\\,848 + 672 + 70 = 2\\,590$ comités.
8. $\\dbinom{7}{3} \\times A_{26}^3 \\times 10^4 = 5\\,460\\,000\\,000$ mots de passe.
9. Relation de Pascal démontrée (parties contenant ou non un élément fixé).
10. a) $\\dbinom{16}{8} = 12\\,870$ ; b) $7 \\times 5 \\times 3 \\times 1 = 105$ ; c) $\\dbinom{8}{4} = 70$.
"""
fin = sol[sol.index("**Partie E**"):]
fin = fin[fin.index("- E2."):]
fin = fin[fin.index("\n"):] if "\n" in fin else ""
blocs[k] = tete + "\nÉtapes:" + et + "\nSolution:" + nouvelle_sol.rstrip("\n") + "\n" + fin.lstrip("\n")
p.write_text("\n===\n".join(blocs), encoding="utf-8")
print("ok")
