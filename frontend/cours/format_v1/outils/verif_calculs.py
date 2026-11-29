# -*- coding: utf-8 -*-
"""Relit tous les petits calculs écrits en clair dans un texte (« 246 + 10 = 256 », « 357 − 1 = 356 », « 100 + 30 + 2 = 132 »)
et renvoie ceux qui sont faux. Utilisé par les verif des chapitres « album » du CE1."""
import re

NB = r"\d{1,3}(?:[   ]\d{3})*"
CALC = re.compile(rf"(?<![\d,])({NB}(?:\s*[+−-]\s*{NB})+)\s*=\s*({NB})(?![\d,])(?!\s*[+−-]\s*\d)")


def _val(s):
    return int(re.sub(r"[   ]", "", s))


def calculs(texte):
    """Liste de (expression, résultat écrit, résultat juste)."""
    out = []
    for m in CALC.finditer(texte):
        expr, res = m.group(1), m.group(2)
        termes = re.split(r"\s*([+−-])\s*", expr)
        total = _val(termes[0])
        for k in range(1, len(termes), 2):
            total = total + _val(termes[k + 1]) if termes[k] == "+" else total - _val(termes[k + 1])
        out.append((m.group(0), _val(res), total))
    return out


def faux(texte):
    return [c for c in calculs(texte) if c[1] != c[2]]
