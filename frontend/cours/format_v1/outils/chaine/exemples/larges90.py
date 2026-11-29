# -*- coding: utf-8 -*-
"""Chapitre 90 : formules trop larges pour le téléphone."""
import sys
from pathlib import Path

D = Path(sys.argv[1])
COURS = [
    ("(y - y_p)' - a(y - y_p) &= (y' - ay) - (y_p' - ay_p) \\\\\n&= y' - ay - f.",
     "&(y - y_p)' - a(y - y_p) \\\\\n&= (y' - ay) - (y_p' - ay_p) \\\\\n&= y' - ay - f."),
]
EXOS = [
    ("$$T'(t) = 80 \\times (-0{,}1)e^{-0{,}1t} = -8e^{-0{,}1t}.$$",
     "$$\n\\begin{aligned}\nT'(t) &= 80 \\times (-0{,}1)e^{-0{,}1t} \\\\\n&= -8e^{-0{,}1t}\n\\end{aligned}\n$$"),
    ("-0{,}1\\big(T(t) - 20\\big) &= -0{,}1\\left(20 + 80e^{-0{,}1t} - 20\\right) \\\\",
     "&-0{,}1\\big(T(t) - 20\\big) \\\\\n&= -0{,}1\\left(20 + 80e^{-0{,}1t} - 20\\right) \\\\"),
    ("$$0{,}05P(t) = 0{,}05 \\times 100e^{0{,}05t} = 5e^{0{,}05t}$$",
     "$$\n\\begin{aligned}\n0{,}05P(t) &= 0{,}05 \\times 100e^{0{,}05t} \\\\\n&= 5e^{0{,}05t}\n\\end{aligned}\n$$"),
    ("$$P(10) = 5\\,000e^{0{,}03 \\times 10} = 5\\,000e^{0{,}3} \\approx 6\\,749{,}29$$",
     "$$\n\\begin{aligned}\nP(10) &= 5\\,000e^{0{,}03 \\times 10} \\\\\n&= 5\\,000e^{0{,}3} \\approx 6\\,749{,}29\n\\end{aligned}\n$$"),
    ("$$T(10) = 20 + 60e^{-0{,}1 \\times 10} = 20 + 60e^{-1} \\approx 42{,}07$$",
     "$$\n\\begin{aligned}\nT(10) &= 20 + 60e^{-0{,}1 \\times 10} \\\\\n&= 20 + 60e^{-1} \\approx 42{,}07\n\\end{aligned}\n$$"),
    ("$$Q(t) = 50 - 50e^{-0{,}02t} = 50\\left(1 - e^{-0{,}02t}\\right)$$",
     "$$\n\\begin{aligned}\nQ(t) &= 50 - 50e^{-0{,}02t} \\\\\n&= 50\\left(1 - e^{-0{,}02t}\\right)\n\\end{aligned}\n$$"),
    ("$$P(20) = \\frac{1\\,000}{1 + 9e^{-0{,}1 \\times 20}} = \\frac{1\\,000}{1 + 9e^{-2}} \\approx 450{,}85$$",
     "$$\n\\begin{aligned}\nP(20) &= \\frac{1\\,000}{1 + 9e^{-0{,}1 \\times 20}} \\\\\n&= \\frac{1\\,000}{1 + 9e^{-2}} \\approx 450{,}85\n\\end{aligned}\n$$"),
    ("1. $z' = -\\frac{P'}{P^2} = -\\frac{0{,}1}{P} + \\frac{0{,}1}{1\\,000} = -0{,}1z + 0{,}000\\,1$.",
     "1. $z' = -\\frac{P'}{P^2} = -\\frac{0{,}1}{P} + \\frac{0{,}1}{1\\,000}$, soit $z' = -0{,}1z + 0{,}000\\,1$."),
    ("$f'(x) = 2e^{-x} - (2x + 1)e^{-x} = (1 - 2x)e^{-x}$.",
     "$f'(x) = 2e^{-x} - (2x + 1)e^{-x}$, soit $f'(x) = (1 - 2x)e^{-x}$."),
]
for nom, liste in (("cours_92.txt", COURS), ("exercices.txt", EXOS)):
    f = D / nom
    t = f.read_text(encoding="utf-8")
    for a, b in liste:
        assert t.count(a) == 1, (nom, a[:60], t.count(a))
        t = t.replace(a, b)
    f.write_text(t, encoding="utf-8")
print("ok")
