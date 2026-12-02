# -*- coding: utf-8 -*-
# 30/11 : le cours et la fiche du 266 gardent leurs calculs (verif_266_origine recalcule chaque égalité) ;
# on ajoute les figures de la transition et on retire quelques phrases. Repart de la sauvegarde : relançable.
from pathlib import Path

ICI = Path(__file__).resolve().parent
SAUVE = ICI / "sauvegardes" / "avant_transition_20261130"
NB = chr(160)

COURS = [
    ("Les parts ont toutes la même taille (des huitièmes) : on compte les parts, et leur taille ne change pas.\n\n", ""),
    ("\\dfrac{11}{6} - \\dfrac{5}{6} &= \\dfrac{6}{6} = 1\n\\end{aligned}\n$$\n:::\n",
     "\\dfrac{11}{6} - \\dfrac{5}{6} &= \\dfrac{6}{6} = 1\n\\end{aligned}\n$$\n:::\n\n[IMAGE:cours_soustraction]\n"),
    ("2 + \\dfrac{3}{5} &= \\dfrac{10}{5} + \\dfrac{3}{5} = \\dfrac{13}{5}\n\\end{aligned}\n$$\n:::\n",
     "2 + \\dfrac{3}{5} &= \\dfrac{10}{5} + \\dfrac{3}{5} = \\dfrac{13}{5}\n\\end{aligned}\n$$\n:::\n\n[IMAGE:cours_un_moins]\n\n[IMAGE:cours_entier]\n"),
    ("une somme ne peut pas être plus petite que l'un de ses termes.\n:::\n",
     "une somme ne peut pas être plus petite que l'un de ses termes.\n:::\n\n[IMAGE:cours_erreur]\n"),
    ("&= \\dfrac{5 \\div 5}{10 \\div 5} = \\dfrac{1}{2}\n\\end{aligned}\n$$\n:::\n",
     "&= \\dfrac{5 \\div 5}{10 \\div 5} = \\dfrac{1}{2}\n\\end{aligned}\n$$\n:::\n\n[IMAGE:cours_simplifier]\n"),
    ("$$\\dfrac{13}{5} = \\dfrac{10}{5} + \\dfrac{3}{5} = 2 + \\dfrac{3}{5}$$\n:::\n",
     "$$\\dfrac{13}{5} = \\dfrac{10}{5} + \\dfrac{3}{5} = 2 + \\dfrac{3}{5}$$\n:::\n\n[IMAGE:cours_superieur1]\n"),
    ("Quand plusieurs fractions portent sur **le même tout** (le même gâteau, le même terrain, le même trajet), on peut les additionner pour obtenir la part prise en tout.",
     "Des fractions du **même tout** (gâteau, terrain, trajet) s'additionnent : on obtient la part prise en tout."),
]
FICHE = [
    ("::: objectifs\nRetenir l'essentiel : même dénominateur, dénominateurs multiples l'un de l'autre, simplification, fraction d'un tout et part restante.\n:::\n\n", ""),
    ("- **Simplifier** : diviser numérateur et dénominateur par un même diviseur commun. $\\dfrac{5}{10} = \\dfrac{1}{2}$.\n",
     "- **Simplifier** : diviser numérateur et dénominateur par un même diviseur commun. $\\dfrac{5}{10} = \\dfrac{1}{2}$.\n\n[IMAGE:cours_simplifier]\n\n"),
]
for nom, reps in (("cours_261.txt", COURS), ("fiche_181.txt", FICHE)):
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
