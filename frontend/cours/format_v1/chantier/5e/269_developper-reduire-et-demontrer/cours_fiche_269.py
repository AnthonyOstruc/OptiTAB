# -*- coding: utf-8 -*-
# 30/11 : le cours et la fiche du 269 gardent leurs calculs (verif_269_origine les recalcule) ; on ajoute les figures
# de la transition et on raccourcit quelques phrases et exemples. Repart de la sauvegarde : relançable.
# Ensuite : outils/chaine/finir_textes.py puis outils/chaine/transition.py images <dossier>.
from pathlib import Path

ICI = Path(__file__).resolve().parent
SAUVE = ICI / "sauvegardes" / "avant_transition_20261130"
NB = chr(160)

COURS = [
    ("::: objectifs\n- Reconnaître si une expression est une somme, une différence ou un produit.\n"
     "- Utiliser la distributivité simple $k \\times (a + b) = k \\times a + k \\times b$ pour développer, factoriser et calculer mentalement.\n"
     "- Réduire une expression littérale, comme $3x + 5x$ ou $2a + 3 + 4a$.\n"
     "- Tester une égalité en remplaçant la lettre par des nombres.\n"
     "- Démontrer qu'une propriété est toujours vraie avec une lettre, ou prouver qu'elle est fausse avec un contre-exemple.\n:::\n",
     "::: objectifs\n- Reconnaître une somme ou un produit.\n"
     "- Développer, factoriser et calculer de tête avec $k(a + b) = ka + kb$.\n"
     "- Réduire une expression ; tester une égalité ; démontrer ou réfuter.\n:::\n"),
    ("On cherche la **dernière opération** à effectuer, en respectant les priorités. C'est elle qui donne la nature de l'expression.",
     "La **dernière opération** effectuée (avec les priorités) donne la nature de l'expression."),
    ("- $4 \\times x + 2$ : on multiplie d'abord, puis on ajoute $2$. La dernière opération est une addition : c'est une **somme**.\n"
     "- $4(x + 2)$ : on calcule d'abord la parenthèse, puis on multiplie par $4$. C'est un **produit**.\n",
     "- $4 \\times x + 2$ : la dernière opération est $+$ : c'est une **somme**.\n"
     "- $4(x + 2)$ : la dernière opération est $\\times$ : c'est un **produit**.\n"),
    ("Les deux calculs donnent le même résultat.\n:::\n", ":::\n\n[IMAGE:cours_6x13]\n"),
    ("$$\n\\begin{aligned}\n0{,}5(x + 8) &= 0{,}5 \\times x + 0{,}5 \\times 8 \\\\\n&= 0{,}5x + 4\n\\end{aligned}\n$$\n", ""),
    ("1. On repère un nombre qui est un **facteur** de chaque terme (un facteur commun).\n"
     "2. On fait apparaître ce facteur dans chaque terme.\n"
     "3. On l'écrit devant une parenthèse qui contient ce qui reste.\n"
     "4. On contrôle en développant.\n",
     "1. On repère un **facteur commun** à chaque terme.\n"
     "2. On l'écrit devant une parenthèse qui contient ce qui reste.\n"
     "3. On contrôle en développant.\n"),
    ("$$\n\\begin{aligned}\n7a - 7b &= 7 \\times a - 7 \\times b \\\\\n&= 7(a - b)\n\\end{aligned}\n$$\n", ""),
    ("Contrôle : $5(x + 4) = 5x + 20$.\n:::\n", "Contrôle : $5(x + 4) = 5x + 20$.\n:::\n\n[IMAGE:cours_5x20]\n"),
    ("La distributivité permet de remplacer un calcul difficile par des calculs faciles.\n\n", ""),
    ("&= 1\\,188\n\\end{aligned}\n$$\n:::\n", "&= 1\\,188\n\\end{aligned}\n$$\n:::\n\n[IMAGE:cours_8x103]\n"),
    ("Trois barres de longueur $x$ suivies de cinq barres de longueur $x$ forment huit barres de longueur $x$ :",
     "Trois barres $x$ et cinq barres $x$ font huit barres $x$ :"),
    ("$$\n\\begin{aligned}\n2{,}5y + 4 + y + 1 &= 2{,}5y + y + 4 + 1 \\\\\n&= 3{,}5y + 5\n\\end{aligned}\n$$\n", ""),
    ("On rappelle que $x = 1x$ et $y = 1y$.\n:::\n", "On rappelle que $x = 1x$.\n:::\n\n[IMAGE:cours_reduire]\n"),
    ("Une égalité qui contient une lettre peut être vraie pour certaines valeurs de la lettre et fausse pour d'autres.",
     "Une égalité avec une lettre peut être vraie pour certaines valeurs et fausse pour d'autres."),
    ("L'égalité est fausse pour $x = 2$.\n:::\n", "L'égalité est fausse pour $x = 2$.\n:::\n\n[IMAGE:cours_balance]\n"),
    ("Une égalité vraie pour **toutes** les valeurs de la lettre, comme $3(x + 5) = 3x + 15$, exprime que deux expressions sont égales. "
     "Il ne suffit pas de la tester : il faut le démontrer (partie V).",
     "Pour une égalité vraie pour **toutes** les valeurs, comme $3(x + 5) = 3x + 15$, des tests ne suffisent pas : "
     "il faut la démontrer (partie V)."),
    ("la somme est le double d'un entier : elle est paire.\n:::\n",
     "la somme est le double d'un entier : elle est paire.\n:::\n\n[IMAGE:cours_pairs]\n"),
    ("L'égalité $2x + 3 = 5x$ est vraie pour $x = 1$, mais elle n'est pas toujours vraie. Plusieurs essais réussis ne démontrent rien : "
     "seul un raisonnement avec une lettre prouve qu'une propriété est toujours vraie.",
     "L'égalité $2x + 3 = 5x$ est vraie pour $x = 1$, mais pas toujours. Des essais réussis ne démontrent rien : "
     "seul un raisonnement avec une lettre le fait."),
]
FICHE = [
    ("::: objectifs\nRetenir l'essentiel : somme ou produit, distributivité simple, réduire, tester une égalité, "
     "démontrer ou trouver un contre-exemple.\n:::\n\n", ""),
    ("- **Factoriser** (somme → produit) : $5x + 20 = 5(x + 4)$ ; $4x + 4 = 4(x + 1)$.\n",
     "- **Factoriser** (somme → produit) : $5x + 20 = 5(x + 4)$ ; $4x + 4 = 4(x + 1)$.\n\n[IMAGE:cours_5x20]\n\n"),
    ("- Développer puis réduire : $2(x + 4) + 3x = 2x + 8 + 3x = 5x + 8$.\n",
     "- Développer puis réduire : $2(x + 4) + 3x = 2x + 8 + 3x = 5x + 8$.\n\n[IMAGE:cours_reduire]\n"),
    ("$2x + 3 = 5x$ est fausse pour $x = 2$ ($7 \\neq 10$).\n",
     "$2x + 3 = 5x$ est fausse pour $x = 2$ ($7 \\neq 10$).\n\n[IMAGE:cours_balance]\n"),
]
for nom, reps in (("cours_264.txt", COURS), ("fiche_184.txt", FICHE)):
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
