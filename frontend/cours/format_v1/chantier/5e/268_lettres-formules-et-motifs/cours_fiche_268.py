# -*- coding: utf-8 -*-
# 30/11 : le cours et la fiche du 268 gardent leurs calculs (verif_268_origine recalcule chaque égalité) ;
# on ajoute les figures de la transition et on raccourcit quelques phrases. Repart de la sauvegarde : relançable.
# Ensuite : outils/chaine/finir_textes.py puis outils/chaine/transition.py images <dossier>.
from pathlib import Path

ICI = Path(__file__).resolve().parent
SAUVE = ICI / "sauvegardes" / "avant_transition_20261130"
NB = chr(160)

COURS = [
    ("::: objectifs\n- Utiliser une lettre pour désigner un nombre.\n"
     "- Connaître les conventions d'écriture : $3x$, $x^2$, signe $\\times$ sous-entendu.\n"
     "- Produire une formule : périmètre, aire, prix, motif qui grandit.\n"
     "- Remplacer une lettre par un nombre pour calculer ; tester une égalité.\n"
     "- Traduire un programme de calcul par une expression.\n"
     "- Écrire une formule simple dans un tableur.\n:::\n",
     "::: objectifs\n- Écrire avec des lettres : $3x$, $x^2$, signe $\\times$ sous-entendu.\n"
     "- Produire une formule (aire, prix, motif) et calculer avec.\n"
     "- Tester une égalité ; traduire un programme de calcul ; écrire une formule de tableur.\n:::\n"),
    ("Un cahier coûte $2$ €. Pour $3$ cahiers, on paie $2 \\times 3 = 6$ € ; pour $10$ cahiers, $2 \\times 10 = 20$ €. "
     "Le calcul est toujours le même : seul le nombre de cahiers change. On le désigne par une lettre, par exemple $n$ : "
     "pour $n$ cahiers, on paie $2 \\times n$ euros.",
     "Un cahier coûte $2$ € : $3$ cahiers coûtent $2 \\times 3 = 6$ €, $10$ cahiers $2 \\times 10 = 20$ €. "
     "Pour $n$ cahiers, on paie $2 \\times n$ euros : la lettre $n$ désigne le nombre de cahiers."),
    ("| Le double de la somme de $a$ et de $1$ | $2 \\times (a + 1)$ |\n:::\n",
     "| Le double de la somme de $a$ et de $1$ | $2 \\times (a + 1)$ |\n:::\n\n[IMAGE:cours_barres]\n"),
    ("« Le double de la somme de $a$ et de $1$ » s'écrit avec des parenthèses : on calcule d'abord la somme $a + 1$, "
     "puis on la multiplie par $2$. Sans parenthèses, $2 \\times a + 1$ est « le double de $a$, augmenté de $1$ » : "
     "ce n'est pas le même nombre.",
     "« Le double de la somme de $a$ et de $1$ » s'écrit avec des parenthèses : $2 \\times (a + 1)$. "
     "Sans elles, $2 \\times a + 1$ est « le double de $a$, augmenté de $1$ »."),
    ("Le nombre s'écrit **devant** la lettre : $a \\times 5 = 5a$. Et $1 \\times a = a$.\n:::\n",
     "Le nombre s'écrit **devant** la lettre : $a \\times 5 = 5a$. Et $1 \\times a = a$.\n:::\n\n[IMAGE:cours_signe_x]\n"),
    ("Pour $10$ séances : $15 + 4 \\times 10 = 15 + 40 = 55$ €.\n:::\n",
     "Pour $10$ séances : $15 + 4 \\times 10 = 15 + 40 = 55$ €.\n:::\n\n[IMAGE:cours_escalade]\n"),
    ("&= 45 - 6 + 1 \\\\\n&= 40\n\\end{aligned}\n$$\n:::\n",
     "&= 45 - 6 + 1 \\\\\n&= 40\n\\end{aligned}\n$$\n:::\n\n[IMAGE:cours_calcul_E]\n"),
    ("Une égalité qui contient une lettre peut être **vraie pour certaines valeurs** de la lettre et **fausse pour d'autres**. "
     "Pour la tester, on remplace la lettre par la valeur choisie et on calcule **séparément** les deux membres :\n"
     "- s'ils sont égaux, l'égalité est vraie pour cette valeur ;\n- sinon, elle est fausse pour cette valeur.",
     "Une égalité avec une lettre peut être **vraie pour certaines valeurs** et **fausse pour d'autres**. "
     "On remplace la lettre par la valeur, puis on calcule **séparément** les deux membres."),
    ("Une égalité vraie pour une valeur n'est pas forcément vraie pour toutes. Pour montrer qu'une égalité n'est **pas toujours vraie**, "
     "il suffit d'**une seule** valeur pour laquelle elle est fausse : c'est un **contre-exemple**.",
     "Pour montrer qu'une égalité n'est **pas toujours vraie**, il suffit d'**une seule** valeur pour laquelle "
     "elle est fausse : c'est un **contre-exemple**."),
    ("Dans la feuille ci-dessus, la cellule B2 contient la formule `=3*A2+1` : elle calcule le nombre d'allumettes $3n + 1$ "
     "des carrés accolés. Recopiée vers le bas, elle donne $4$ ; $7$ ; $10$ ; $13$ ; $16$.",
     "Ci-dessus, B2 contient `=3*A2+1` : le nombre d'allumettes $3n + 1$ des carrés accolés. "
     "Recopiée vers le bas, elle donne $4$ ; $7$ ; $10$ ; $13$ ; $16$."),
]
FICHE = [
    ("::: objectifs\nRetenir l'essentiel : écrire avec des lettres, produire une formule, calculer, tester une égalité, "
     "programme de calcul et tableur.\n:::\n\n", ""),
    ("- $a^2 \\neq 2a$ : pour $a = 6$, $a^2 = 36$ et $2a = 12$.\n",
     "- $a^2 \\neq 2a$ : pour $a = 6$, $a^2 = 36$ et $2a = 12$.\n\n[IMAGE:cours_signe_x]\n"),
    ("- Un seul **contre-exemple** suffit pour montrer qu'une égalité n'est pas toujours vraie.\n",
     "- Un seul **contre-exemple** suffit pour montrer qu'une égalité n'est pas toujours vraie.\n\n[IMAGE:cours_balance]\n"),
]
for nom, reps in (("cours_263.txt", COURS), ("fiche_183.txt", FICHE)):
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
