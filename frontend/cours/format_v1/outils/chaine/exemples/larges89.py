# -*- coding: utf-8 -*-
"""Chapitre 89 : formules trop larges pour le téléphone (≤ 30 caractères visibles en bloc, ≤ 28 en ligne)."""
import sys
from pathlib import Path

D = Path(sys.argv[1])
IPP_COURT = r"$\displaystyle\int_a^b uv' = \big[uv\big]_a^b - \int_a^b u'v$"
COURS = [
    (r"Soit $f$ et $g$ continues sur un intervalle $I$, $a$, $b$, $c$ des réels de $I$ et $\lambda$ un réel.",
     r"Soit $f$ et $g$ continues sur un intervalle $I$, $a$, $b$, $c$ des réels de $I$ et $\lambda$ un réel. On note $\displaystyle\int_a^b f$ pour $\displaystyle\int_a^b f(x)\,\mathrm{d}x$."),
    (r"- **Linéarité :** $\displaystyle\int_a^b \big(f(x) + g(x)\big)\,\mathrm{d}x = \int_a^b f(x)\,\mathrm{d}x + \int_a^b g(x)\,\mathrm{d}x$ et $\displaystyle\int_a^b \lambda f(x)\,\mathrm{d}x = \lambda\int_a^b f(x)\,\mathrm{d}x$.",
     r"- **Linéarité :** $\displaystyle\int_a^b (f + g) = \int_a^b f + \int_a^b g$ et $\displaystyle\int_a^b \lambda f = \lambda\int_a^b f$."),
    (r"- **Relation de Chasles :** $\displaystyle\int_a^c f(x)\,\mathrm{d}x = \int_a^b f(x)\,\mathrm{d}x + \int_b^c f(x)\,\mathrm{d}x$.",
     r"- **Relation de Chasles :** $\displaystyle\int_a^c f = \int_a^b f + \int_b^c f$."),
    ("$$\\int_a^b u(x)\\,v'(x)\\,\\mathrm{d}x = \\big[u(x)\\,v(x)\\big]_a^b - \\int_a^b u'(x)\\,v(x)\\,\\mathrm{d}x$$",
     "$$\n\\begin{aligned}\n\\int_a^b u(x)\\,v'(x)\\,\\mathrm{d}x &= \\big[u(x)\\,v(x)\\big]_a^b \\\\\n&\\quad - \\int_a^b u'(x)\\,v(x)\\,\\mathrm{d}x\n\\end{aligned}\n$$"),
    ("$$\\big[u(x)\\,v(x)\\big]_a^b = \\int_a^b u'(x)\\,v(x)\\,\\mathrm{d}x + \\int_a^b u(x)\\,v'(x)\\,\\mathrm{d}x$$",
     "$$\n\\begin{aligned}\n\\big[u(x)\\,v(x)\\big]_a^b &= \\int_a^b u'(x)\\,v(x)\\,\\mathrm{d}x \\\\\n&\\quad + \\int_a^b u(x)\\,v'(x)\\,\\mathrm{d}x\n\\end{aligned}\n$$"),
]
EXOS = [
    (r"$\displaystyle\int_a^b f(x)\,\mathrm{d}x + \int_b^c f(x)\,\mathrm{d}x = \int_a^c f(x)\,\mathrm{d}x$",
     r"$\displaystyle\int_a^b f + \int_b^c f = \int_a^c f$", 1),
    (r"$2x^2 - (x^4 - 2x^2) = 4x^2 - x^4 = x^2(4 - x^2) \ge 0$",
     r"$2x^2 - (x^4 - 2x^2) = 4x^2 - x^4$, soit $x^2(4 - x^2) \ge 0$", 1),
    (r"ce qui transforme l’intégrale en $\displaystyle\int_{u(0)}^{u(2)} u^3\,\mathrm{d}u = \int_1^5 u^3\,\mathrm{d}u = \left[\frac{u^4}{4}\right]_1^5 = 156$.",
     r"ce qui transforme l’intégrale en $\displaystyle\int_1^5 u^3\,\mathrm{d}u = \left[\frac{u^4}{4}\right]_1^5 = 156$, car $u(0) = 1$ et $u(2) = 5$.", 1),
    (r"$\displaystyle\int_a^b u(x)\,v'(x)\,\mathrm{d}x = \big[u(x)\,v(x)\big]_a^b - \int_a^b u'(x)\,v(x)\,\mathrm{d}x$",
     IPP_COURT, 2),
    ("\\int_0^{\\pi/2} x\\cos x\\,\\mathrm{d}x &= \\big[x\\sin x\\big]_0^{\\pi/2} - \\int_0^{\\pi/2} \\sin x\\,\\mathrm{d}x \\\\",
     "\\int_0^{\\pi/2} x\\cos x\\,\\mathrm{d}x &= \\big[x\\sin x\\big]_0^{\\pi/2} \\\\\n&\\quad - \\int_0^{\\pi/2} \\sin x\\,\\mathrm{d}x \\\\", 1),
    ("\\int_0^1 xe^{2x}\\,\\mathrm{d}x &= \\left[\\frac{1}{2}xe^{2x}\\right]_0^1 - \\frac{1}{2}\\int_0^1 e^{2x}\\,\\mathrm{d}x \\\\",
     "\\int_0^1 xe^{2x}\\,\\mathrm{d}x &= \\left[\\frac{1}{2}xe^{2x}\\right]_0^1 \\\\\n&\\quad - \\frac{1}{2}\\int_0^1 e^{2x}\\,\\mathrm{d}x \\\\", 1),
    ("\\int_0^{\\pi} x\\sin x\\,\\mathrm{d}x &= \\big[-x\\cos x\\big]_0^{\\pi} - \\int_0^{\\pi} (-\\cos x)\\,\\mathrm{d}x \\\\",
     "\\int_0^{\\pi} x\\sin x\\,\\mathrm{d}x &= \\big[-x\\cos x\\big]_0^{\\pi} \\\\\n&\\quad - \\int_0^{\\pi} (-\\cos x)\\,\\mathrm{d}x \\\\", 1),
    (r"$\dfrac{1\,000}{0{,}02}e^{0{,}02t} = 50\,000\,e^{0{,}02t}$",
     r"$\dfrac{1\,000}{0{,}02}e^{0{,}02t}$, soit $50\,000\,e^{0{,}02t}$", 1),
    ("\\int_0^{10} 1\\,000\\,e^{0{,}02t}\\,\\mathrm{d}t &= \\big[50\\,000\\,e^{0{,}02t}\\big]_0^{10} \\\\",
     "&\\int_0^{10} 1\\,000\\,e^{0{,}02t}\\,\\mathrm{d}t \\\\\n&= \\big[50\\,000\\,e^{0{,}02t}\\big]_0^{10} \\\\", 1),
    ("\\int_0^3 (3t^2 - 6t + 2)\\,\\mathrm{d}t &= \\big[t^3 - 3t^2 + 2t\\big]_0^3 \\\\",
     "&\\int_0^3 (3t^2 - 6t + 2)\\,\\mathrm{d}t \\\\\n&= \\big[t^3 - 3t^2 + 2t\\big]_0^3 \\\\", 1),
    ("\\int_0^{10} T(t)\\,\\mathrm{d}t &= \\big[20t - 800e^{-0{,}1t}\\big]_0^{10} \\\\",
     "&\\int_0^{10} T(t)\\,\\mathrm{d}t \\\\\n&= \\big[20t - 800e^{-0{,}1t}\\big]_0^{10} \\\\", 1),
    ("\\int_0^{12} V(t)\\,\\mathrm{d}t &= \\left[-8\\,000\\left(1 - \\frac{t}{24}\\right)^3\\right]_0^{12} \\\\",
     "&\\int_0^{12} V(t)\\,\\mathrm{d}t \\\\\n&= \\left[-8\\,000\\left(1 - \\frac{t}{24}\\right)^3\\right]_0^{12} \\\\", 1),
    ("$$\\frac{1}{4}f\\left(\\frac{k + 1}{4}\\right) \\le \\int_{k/4}^{(k+1)/4} f(x)\\,\\mathrm{d}x \\le \\frac{1}{4}f\\left(\\frac{k}{4}\\right)$$",
     "$$\n\\begin{aligned}\n\\frac{1}{4}f\\left(\\frac{k + 1}{4}\\right) &\\le \\int_{k/4}^{(k+1)/4} f(x)\\,\\mathrm{d}x \\\\\n&\\le \\frac{1}{4}f\\left(\\frac{k}{4}\\right)\n\\end{aligned}\n$$", 1),
    ("\\int_1^e x\\ln x\\,\\mathrm{d}x &= \\left[\\frac{x^2}{2}\\ln x\\right]_1^e - \\int_1^e \\frac{1}{x} \\times \\frac{x^2}{2}\\,\\mathrm{d}x \\\\",
     "\\int_1^e x\\ln x\\,\\mathrm{d}x &= \\left[\\frac{x^2}{2}\\ln x\\right]_1^e \\\\\n&\\quad - \\int_1^e \\frac{1}{x} \\times \\frac{x^2}{2}\\,\\mathrm{d}x \\\\", 1),
    (r"$I_{n+1} = \big[x^{n+1}e^x\big]_0^1 - (n + 1)I_n = e - (n + 1)I_n$.",
     r"$I_{n+1} = \big[x^{n+1}e^x\big]_0^1 - (n + 1)I_n$, soit $I_{n+1} = e - (n + 1)I_n$.", 1),
]
c = D / "cours_97.txt"
t = c.read_text(encoding="utf-8")
for a, b in COURS:
    assert t.count(a) == 1, ("cours", a[:70], t.count(a))
    t = t.replace(a, b)
c.write_text(t, encoding="utf-8")
e = D / "exercices.txt"
t = e.read_text(encoding="utf-8")
for a, b, n in EXOS:
    assert t.count(a) == n, ("exos", a[:70], t.count(a))
    t = t.replace(a, b)
e.write_text(t, encoding="utf-8")
print("ok")
