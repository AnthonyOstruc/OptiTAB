# -*- coding: utf-8 -*-
"""Chapitre 88 : formules trop larges pour le téléphone.
- Les vérifications en ligne « $F'(x) = A = B = f(x)$ » trop larges deviennent des formules centrées alignées,
  une égalité par ligne (une ligne encore trop large est coupée sur un + ou un - de premier niveau).
- Quatre formules corrigées à la main."""
import re
import sys
from pathlib import Path

d = Path(sys.argv[1])


def visible(s):  # même mesure que outils/chaine/verif_pied.py
    s = re.sub(r"\\(mathrm|text|ce|operatorname)\{([^{}]*)\}", r"\2", s)
    for _ in range(3):
        s = re.sub(r"\\[dt]?frac\{([^{}]*)\}\{([^{}]*)\}",
                   lambda m: m.group(1) if len(m.group(1)) > len(m.group(2)) else m.group(2), s)
    s = re.sub(r"\\(times|cdot|approx|leq|geq|le|ge|lt|gt|quad|qquad|longrightarrow|rightarrow|to|iff)\b", " x ", s)
    s = re.sub(r"\\(eta|Delta|rho|tau|lambda|sigma|mu|pi|theta|omega|alpha|beta|gamma|varphi|phi|Pi|varepsilon|ell)\b", "x", s)
    s = re.sub(r"\\(sin|cos|tan|log|ln|exp|sum)\b", "fff", s)
    s = re.sub(r"\\[a-zA-Z]+", "", s)
    s = s.replace("{,}", ",").replace("->", ">")
    s = re.sub(r"[{}&^_\\]", "", s)
    return len(s.replace(" ", ""))


def coupe(expr, sep):
    """Découpe expr sur sep au niveau 0 des accolades et des \\left/\\right."""
    parts, prof, cur, i = [], 0, "", 0
    while i < len(expr):
        if expr.startswith(r"\left", i):
            prof += 1
        elif expr.startswith(r"\right", i):
            prof -= 1
        c = expr[i]
        if c == "{":
            prof += 1
        elif c == "}":
            prof -= 1
        if prof == 0 and expr.startswith(sep, i):
            parts.append(cur)
            cur = ""
            i += len(sep)
            continue
        cur += c
        i += 1
    parts.append(cur)
    return [p.strip() for p in parts]


def ligne_aligned(rhs):
    """Une ou deux lignes d'aligned pour « &= rhs », coupée sur + ou - de premier niveau si trop large."""
    if visible(rhs) <= 26:
        return ["&= " + rhs]
    for sep in (" + ", " - "):
        morceaux = coupe(rhs, sep)
        if len(morceaux) >= 2:
            k = len(morceaux) // 2
            gauche, droite = sep.join(morceaux[:k]), sep.join(morceaux[k:])
            return ["&= " + gauche, "&\\quad " + sep.strip() + " " + droite]
    return ["&= " + rhs]


e = d / "exercices.txt"
L = e.read_text(encoding="utf-8").split("\n")
sortie, n = [], 0
for l in L:
    m = re.search(r"\$(F'\(x\) = [^$]+)\$", l)
    if m and "$$" not in l and visible(m.group(1)) > 28:
        termes = coupe(m.group(1), " = ")
        if len(termes) >= 3:
            avant, apres = l[:m.start()].rstrip(), l[m.end():]
            lignes = [termes[0] + " " + ligne_aligned(termes[1])[0]] + ligne_aligned(termes[1])[1:]
            for tt in termes[2:]:
                lignes += ligne_aligned(tt)
            bloc = ["$$", "\\begin{aligned}"] + [x + " \\\\" for x in lignes[:-1]] + [lignes[-1], "\\end{aligned}", "$$"]
            if avant:
                sortie += [avant, ""]
            sortie += bloc
            reste = apres.strip()
            if reste and reste != ".":
                if reste.startswith("et "):
                    reste = "De plus, " + reste[3:]
                elif reste.startswith(", "):
                    reste = reste[2:]
                    reste = reste[0].upper() + reste[1:]
                sortie += ["", reste]
            n += 1
            continue
    sortie.append(l)
t = "\n".join(sortie)


def remplace(texte, a, b):
    assert texte.count(a) == 1, (a[:70], texte.count(a))
    return texte.replace(a, b)


t = remplace(t, r"$$q(t) = 40e^{-0{,}1t} \quad \text{(en litres par minute)}$$", "$$q(t) = 40e^{-0{,}1t}$$\n\n(en litres par minute)")
t = remplace(t, "V(10) - V(5) &= \\left(500 - 400e^{-1}\\right) - \\left(500 - 400e^{-0{,}5}\\right) \\\\\n",
             "V(10) - V(5) &= \\left(500 - 400e^{-1}\\right) \\\\\n&\\quad - \\left(500 - 400e^{-0{,}5}\\right) \\\\\n")
e.write_text(t, encoding="utf-8")
c = d / "cours_93.txt"
u = c.read_text(encoding="utf-8")
u = remplace(u, r"$G(x_0) = y_0 \iff F(x_0) + C = y_0 \iff C = y_0 - F(x_0)$",
             r"$G(x_0) = y_0 \iff F(x_0) + C = y_0$, c’est-à-dire $C = y_0 - F(x_0)$")
m = re.search(r"\$\\displaystyle\\int_a\^b u\(t\)v'\(t\)\\,\\mathrm\{d\}t = \\Big\[u\(t\)v\(t\)\\Big\]_a\^b - \\int_a\^b u'\(t\)v\(t\)\\,\\mathrm\{d\}t\$", u)
assert m, "formule IPP introuvable"
u = u[:m.start()] + "\n\n$$\n\\begin{aligned}\n\\int_a^b u(t)v'(t)\\,\\mathrm{d}t &= \\Big[u(t)v(t)\\Big]_a^b \\\\\n&\\quad - \\int_a^b u'(t)v(t)\\,\\mathrm{d}t\n\\end{aligned}\n$$\n\n" + u[m.end():].lstrip()
c.write_text(u, encoding="utf-8")
print("vérifications passées en formule centrée :", n)
