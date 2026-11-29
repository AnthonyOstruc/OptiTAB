# -*- coding: utf-8 -*-
"""Coupe les formules EN LIGNE trop larges pour un téléphone (> 28 caractères visibles).

Usage : python outils/coupe_en_ligne.py <fichier.txt> [--ecrire]

Une formule `$A = B = C$` trop large devient `$A = B$ $= C$` : le navigateur peut alors
passer à la ligne entre les deux morceaux. On coupe seulement au niveau 0 des accolades,
devant « = », « \\approx », « \\lt », « \\gt », « \\le », « \\ge ». Les formules centrées
($$…$$) et les blocs de code ne sont pas touchés (voir decoupe_formules.py pour les premières).
Sans --ecrire : simulation, liste des coupes et des formules impossibles à couper.
"""
import re
import sys
from pathlib import Path

LIMITE = 28
RELATIONS = (" = ", " \\approx ", " \\lt ", " \\gt ", " \\le ", " \\ge ")


def visible(s):
    s = re.sub(r"\\(mathrm|text|ce|operatorname)\{([^{}]*)\}", r"\2", s)
    for _ in range(3):
        s = re.sub(r"\\[dt]?frac\{([^{}]*)\}\{([^{}]*)\}",
                   lambda m: m.group(1) if len(m.group(1)) > len(m.group(2)) else m.group(2), s)
    s = re.sub(r"\\(times|cdot|approx|leq|geq|le|ge|lt|gt|quad|qquad|longrightarrow|to|iff)\b", " x ", s)
    s = re.sub(r"\\(eta|Delta|rho|tau|lambda|sigma|mu|pi|theta|omega|alpha|beta|gamma|varphi|phi|Pi)\b", "x", s)
    s = re.sub(r"\\(sin|cos|tan|log|ln|exp)\b", "fff", s)
    s = re.sub(r"\\[a-zA-Z]+", "", s)
    s = s.replace("{,}", ",").replace("->", ">")
    s = re.sub(r"[{}&^_\\]", "", s)
    return len(s.replace(" ", ""))


def points_de_coupe(f):
    """Positions (niveau 0 d'accolades) où commence une relation."""
    pts, prof, i = [], 0, 0
    while i < len(f):
        c = f[i]
        if c == "{":
            prof += 1
        elif c == "}":
            prof -= 1
        elif prof == 0:
            for r in RELATIONS:
                if f.startswith(r, i):
                    pts.append(i)
                    break
        i += 1
    return pts


def couper(f):
    """Renvoie la liste des morceaux, chacun ≤ LIMITE si possible."""
    pts = points_de_coupe(f)
    morceaux, debut = [], 0
    while visible(f[debut:]) > LIMITE:
        candidats = [p for p in pts if p > debut and visible(f[debut:p]) <= LIMITE]
        if not candidats:
            return None
        p = candidats[-1]
        morceaux.append(f[debut:p].strip())
        debut = p
    morceaux.append(f[debut:].strip())
    return morceaux


def traiter(texte):
    sortie, coupes, echecs = [], 0, []
    # on isole code et formules centrées
    parties = re.split(r"(```.*?```|\$\$.*?\$\$)", texte, flags=re.S)
    for k, partie in enumerate(parties):
        if k % 2 == 1:
            sortie.append(partie)
            continue

        def rempl(m):
            nonlocal coupes
            f = m.group(1)
            if visible(f) <= LIMITE:
                return m.group(0)
            morceaux = couper(f)
            if not morceaux or len(morceaux) < 2:
                echecs.append(f)
                return m.group(0)
            coupes += 1
            return " ".join(f"${x}$" for x in morceaux)

        sortie.append(re.sub(r"\$([^$\n]+)\$", rempl, partie))
    return "".join(sortie), coupes, echecs


if __name__ == "__main__":
    p = Path(sys.argv[1])
    nouveau, n, echecs = traiter(p.read_text(encoding="utf-8"))
    print(f"{n} formule(s) en ligne coupée(s)")
    for e in echecs:
        print("  impossible :", e[:110])
    if "--ecrire" in sys.argv:
        p.write_text(nouveau, encoding="utf-8")
        print("écrit :", p)
    else:
        print("simulation (ajouter --ecrire)")
