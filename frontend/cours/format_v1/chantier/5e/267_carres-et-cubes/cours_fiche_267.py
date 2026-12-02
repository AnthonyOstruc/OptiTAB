# -*- coding: utf-8 -*-
# 30/11 : le cours et la fiche du 267 gardent leurs calculs (verif_267_origine les recalcule) ; on ajoute les
# figures de la transition et on raccourcit quelques phrases. Repart de la sauvegarde : relançable.
# Ensuite : outils/chaine/transition.py images <dossier> (numérote les [IMAGE:nom]).
from pathlib import Path

ICI = Path(__file__).resolve().parent
SAUVE = ICI / "sauvegardes" / "avant_transition_20261130"
NB = chr(160)

COURS = [
    ("::: objectifs\n- Comprendre les notations $a^2$ (« $a$ au carré ») et $a^3$ (« $a$ au cube ») comme des produits de facteurs égaux.\n"
     "- Relier le carré à l'aire d'un carré et le cube au volume d'un cube, avec les unités cm² et cm³.\n"
     "- Connaître les carrés des entiers de $0$ à $12$ et le cube de $10$ ; écrire un nombre sous la forme d'un carré ou d'un cube.\n"
     "- Calculer une expression numérique contenant des carrés et des cubes, en respectant les priorités.\n"
     "- Calculer une expression littérale contenant $x^2$ ou $x^3$, et tester une égalité.\n:::\n",
     "::: objectifs\n- Lire et calculer $a^2$ et $a^3$.\n- Relier le carré à l'aire et le cube au volume.\n"
     "- Connaître les carrés de $0$ à $12$ et $10^3$.\n- Calculer avec des carrés et des cubes, avec ou sans lettre.\n:::\n"),
    ("- $1{,}1^2 = 1{,}1 \\times 1{,}1 = 1{,}21$.\n:::\n",
     "- $0{,}5^2 = 0{,}5 \\times 0{,}5 = 0{,}25$.\n:::\n\n[IMAGE:cours_decimal]\n"),
    ("Dans $a^2$ et $a^3$, le petit nombre écrit en haut s'appelle l'**exposant** : il indique **combien de facteurs égaux** on multiplie. "
     "On dit que $a^2$ et $a^3$ sont des **puissances** de $a$. On rencontrera d'autres puissances en 4e, par exemple $2 \\times 2 \\times 2 \\times 2 = 2^4$.",
     "Le petit nombre en haut est l'**exposant** : il compte les **facteurs égaux**. $a^2$ et $a^3$ sont des **puissances** de $a$."),
    ("- $0{,}7^2 = 0{,}49$, et non $1{,}4$ (le double) ni $4{,}9$.\n:::\n",
     "- $0{,}7^2 = 0{,}49$, et non $1{,}4$ (le double) ni $4{,}9$.\n:::\n\n[IMAGE:cours_carre_double]\n"),
    ("$25$, … sont des carrés parfaits.\n:::\n",
     "$25$, … sont des carrés parfaits.\n:::\n\n[IMAGE:cours_carres_parfaits]\n"),
    ("Le cube de $10$ est à connaître : $10^3 = 1\\,000$.\n",
     "Le cube de $10$ est à connaître : $10^3 = 1\\,000$.\n\n[IMAGE:cours_cubes_parfaits]\n"),
    ("On calcule **séparément** les deux membres pour la valeur donnée. S'ils sont égaux, l'égalité est vraie pour cette valeur ; "
     "sinon, elle est fausse pour cette valeur. Un seul cas où elle est fausse suffit à prouver qu'elle n'est pas toujours vraie : c'est un **contre-exemple**.",
     "On calcule **séparément** les deux membres pour la valeur donnée. Un seul cas où ils diffèrent prouve que l'égalité "
     "n'est pas toujours vraie : c'est un **contre-exemple**."),
    ("Si on multiplie le côté d'un carré par $10$, son aire est multipliée par $10^2 = 100$, et non par $10$. "
     "Si on multiplie l'arête d'un cube par $10$, son volume est multiplié par $10^3 = 1\\,000$.\n:::\n",
     "Côté d'un carré multiplié par $2$ : aire multipliée par $2^2 = 4$, et non par $2$. Par $10$ : aire multipliée par $10^2 = 100$. "
     "Arête d'un cube multipliée par $10$ : volume multiplié par $10^3 = 1\\,000$.\n:::\n\n[IMAGE:cours_agrandir]\n"),
]
FICHE = [
    ("::: objectifs\nRetenir l'essentiel : notations $a^2$ et $a^3$, carrés de $0$ à $12$, priorités, expressions avec une lettre, "
     "aires, volumes et unités.\n:::\n\n", ""),
    ("$$a^2 = a \\times a \\qquad\\qquad a^3 = a \\times a \\times a$$\n:::\n",
     "$$a^2 = a \\times a \\qquad\\qquad a^3 = a \\times a \\times a$$\n:::\n\n[IMAGE:cours_carre_double]\n"),
    ("| $a$ | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ |\n|---|---|---|---|---|---|---|---|\n"
     "| $a^2$ | $0$ | $1$ | $4$ | $9$ | $16$ | $25$ | $36$ |\n\n"
     "| $a$ | $7$ | $8$ | $9$ | $10$ | $11$ | $12$ |\n|---|---|---|---|---|---|---|\n"
     "| $a^2$ | $49$ | $64$ | $81$ | $100$ | $121$ | $144$ |\n\n",
     "[IMAGE:cours_carres_parfaits]\n\n- Carrés : de $0^2 = 0$ à $10^2 = 100$ ci-dessus ; $11^2 = 121$ ; $12^2 = 144$.\n"),
    ("- $4 \\times 3^2 - 5 = 36 - 5 = 31$, mais $(4 \\times 3)^2 - 5 = 144 - 5 = 139$.\n",
     "- $4 \\times 3^2 - 5 = 36 - 5 = 31$, mais $(4 \\times 3)^2 - 5 = 144 - 5 = 139$.\n\n[IMAGE:cours_priorite_carre]\n\n"),
    ("5. Croire qu'en doublant le côté, l'aire double : elle est multipliée par $2^2 = 4$ (et le volume d'un cube par $2^3 = 8$).\n:::",
     "5. Croire qu'en doublant le côté, l'aire double : elle est multipliée par $2^2 = 4$ (et le volume d'un cube par $2^3 = 8$).\n:::\n\n[IMAGE:cours_agrandir]"),
]
for nom, reps in (("cours_262.txt", COURS), ("fiche_182.txt", FICHE)):
    brut = (SAUVE / nom).read_bytes().decode("utf-8")
    crlf = "\r\n" in brut
    t = brut.replace("\r\n", "\n")
    for a, n in reps:
        tn = t.replace(NB, " ")
        assert tn.count(a) == 1, (nom, a[:60])
        k = tn.index(a)
        t = t[:k] + n + t[k + len(a):]
    (ICI / nom).write_bytes((t.replace("\n", "\r\n") if crlf else t).encode("utf-8"))
    print(nom, len(t))
