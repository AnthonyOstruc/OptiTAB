# -*- coding: utf-8 -*-
"""Outils de vérification des quiz de chimie : lecture des formules \\ce{…} (notation mhchem simple).

    from quiz_chimie import espece, membre, equilibree, ce

- espece("SO4^2-") -> (Counter({'S': 1, 'O': 4}), -2) ; « NH4+ » : charge +1 (le chiffre avant + est un indice) ;
- membre("CO2,H2O + HCO3-") : somme des atomes et des charges d'un membre (CO2,H2O compte CO2 + H2O) ;
- equilibree("A + B -> C + D") : conservation des éléments ET de la charge (accepte ->, =, <=>) ;
- ce(texte) : liste des contenus des \\ce{…} d'un texte LaTeX.
Première utilisation : 432/quiz/verif_quiz.py (transformations acide-base).
"""
import re
from collections import Counter


def espece(f):
    f = f.strip()
    m = re.fullmatch(r"(\d*)\s*([A-Za-z0-9\-()]*?)(?:(?:\^(\d+))?([+-]))?(?:\((?:aq|s|l|g)\))?", f)  # « 2 HO- » ou « 2HO- »
    coef, corps, n, signe = m.group(1), m.group(2), m.group(3), m.group(4)
    k = int(coef) if coef else 1
    corps = re.sub(r"\((aq|s|l|g)\)$", "", corps).replace("-", "")
    z = 0 if not signe else (int(n) if n else 1) * (1 if signe == "+" else -1)
    at = Counter()
    # groupes entre parenthèses : (OH)2
    def compte(txt, mult):
        for grp, nb in re.findall(r"\(([^()]*)\)(\d*)", txt):
            compte(grp, mult * (int(nb) if nb else 1))
        txt = re.sub(r"\([^()]*\)\d*", "", txt)
        for el, q in re.findall(r"([A-Z][a-z]?)(\d*)", txt):
            at[el] += mult * (int(q) if q else 1)
    compte(corps, k)
    return at, k * z


def membre(s):
    tot, z = Counter(), 0
    for e in re.split(r"\s\+\s", s.strip()):
        for part in e.split(","):
            a, c = espece(part.strip())
            tot += a
            z += c
    return tot, z


def equilibree(eq):
    eq = eq.replace(r"\ce{", "").strip("{}$ ")
    g, d = re.split(r"\s*(?:->|=|<=>)\s*", eq)
    return membre(g) == membre(d)


def ce(tex):
    return re.findall(r"\\ce\{([^{}]*(?:\{[^{}]*\}[^{}]*)*)\}", tex)
