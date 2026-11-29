# -*- coding: utf-8 -*-
"""Contrôles communs des chapitres « album » du CE1 (importés par les verif_<id>.py)."""
import re

UNITES = ["zéro", "un", "deux", "trois", "quatre", "cinq", "six", "sept", "huit", "neuf", "dix", "onze", "douze",
          "treize", "quatorze", "quinze", "seize"]
DIZ = {2: "vingt", 3: "trente", 4: "quarante", 5: "cinquante", 6: "soixante"}


def _moins_de_cent(n):
    if n < 17:
        return UNITES[n]
    if n < 20:
        return "dix-" + UNITES[n - 10]
    d, u = divmod(n, 10)
    if d in DIZ:
        return DIZ[d] + ("" if u == 0 else "-et-un" if u == 1 else "-" + UNITES[u])
    if d == 7:
        return "soixante-" + ("et-onze" if u == 1 else _moins_de_cent(10 + u))
    if d == 8:
        return "quatre-vingts" if u == 0 else "quatre-vingt-" + UNITES[u]
    return "quatre-vingt-" + _moins_de_cent(10 + u)


def lettres(n):
    """Orthographe rectifiée de 1990 (traits d’union partout), celle des programmes de l’école."""
    if n == 1000:
        return "mille"
    c, r = divmod(n, 100)
    if c == 0:
        return _moins_de_cent(r)
    debut = "cent" if c == 1 else UNITES[c] + "-cent" + ("s" if r == 0 else "")
    return debut if r == 0 else debut + "-" + _moins_de_cent(r)


def val(c, d, u):
    return 100 * c + 10 * d + u


def chiffres_tableau(fig):
    """Chiffres écrits dans les cases d’un tableau C | D | U (style big, bigC, bigD, bigU)."""
    return re.findall(r"\\node\[big[CDU]?,anchor=center\][^{]*\{(\d|\?)\}", fig)


def compteurs(fig):
    """Nombres écrits dans les cartes « compteur » (dans l’ordre du dessin)."""
    return [int(x) for x in re.findall(r"\\node\[big[CDU],anchor=center\][^{]*\{(\d+)\}", fig)]


def pieces(fig):
    """(plaques, barres, cubes) dessinés en taille normale dans une figure."""
    return (fig.count("\\fill[colC!20]"), fig.count("\\fill[colD!18]"), fig.count("fill=colU!28"))
