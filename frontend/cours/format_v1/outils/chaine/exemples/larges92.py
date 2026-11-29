# -*- coding: utf-8 -*-
"""Chapitre 92 : formules trop larges pour le téléphone."""
import sys
from pathlib import Path

D = Path(sys.argv[1])
AB_L = r"AB = \sqrt{(x_B - x_A)^2 + (y_B - y_A)^2 + (z_B - z_A)^2}"
COURS = [
    (r"$$\vec{u} \cdot \vec{v} = xx' + yy' + zz' \qquad \text{et} \qquad \|\vec{u}\| = \sqrt{x^2 + y^2 + z^2}$$",
     "$$\\vec{u} \\cdot \\vec{v} = xx' + yy' + zz'$$\n\net\n\n$$\\|\\vec{u}\\| = \\sqrt{x^2 + y^2 + z^2}$$"),
    (r"$$\overrightarrow{MH} \cdot \vec{u} = (t - 3) + 4t + (4t - 6) = 9t - 9 = 0 \iff t = 1$$",
     "$$\n\\begin{aligned}\n\\overrightarrow{MH} \\cdot \\vec{u} &= (t - 3) + 4t + (4t - 6) \\\\\n&= 9t - 9\n\\end{aligned}\n$$\n\net $9t - 9 = 0$ donne $t = 1$."),
    ("Dans un repère orthonormé : $" + AB_L + "$.",
     "Dans un repère orthonormé :\n$$" + AB_L + "$$"),
]
FICHE = [
    ("$AB = \\sqrt{(x_B - x_A)^2 + (y_B - y_A)^2 + (z_B - z_A)^2}$.",
     "$AB$ est la norme de $\\overrightarrow{AB}(x_B - x_A\\,;y_B - y_A\\,;z_B - z_A)$."),
]
EXOS = [
    ("$" + AB_L + "$ en repère orthonormé.",
     "En repère orthonormé :\n$$" + AB_L + "$$"),
    ("&= \\overrightarrow{AB} \\cdot \\overrightarrow{AB} + \\overrightarrow{AB} \\cdot \\overrightarrow{AD} + \\overrightarrow{AB} \\cdot \\overrightarrow{AE} + \\overrightarrow{AD} \\cdot \\overrightarrow{AB} + \\overrightarrow{AD} \\cdot \\overrightarrow{AD} + \\overrightarrow{AD} \\cdot \\overrightarrow{AE} \\\\",
     "&= \\overrightarrow{AB} \\cdot \\overrightarrow{AB} + \\overrightarrow{AB} \\cdot \\overrightarrow{AD} \\\\\n&\\quad + \\overrightarrow{AB} \\cdot \\overrightarrow{AE} + \\overrightarrow{AD} \\cdot \\overrightarrow{AB} \\\\\n&\\quad + \\overrightarrow{AD} \\cdot \\overrightarrow{AD} + \\overrightarrow{AD} \\cdot \\overrightarrow{AE} \\\\"),
    ("$$\\overrightarrow{BC}\\,(0 - 0\\,;0 - 1\\,;1 - 0), \\text{ soit } \\overrightarrow{BC}\\,(0\\,;-1\\,;1)$$",
     "$$\\overrightarrow{BC}\\,(0 - 0\\,;0 - 1\\,;1 - 0)$$\nsoit $\\overrightarrow{BC}\\,(0\\,;-1\\,;1)$."),
    ("$$\\overrightarrow{MA}\\,(1 - 0\\,;0 - (1 - x)\\,;0 - x), \\text{ soit } \\overrightarrow{MA}\\,(1\\,;x - 1\\,;-x)$$",
     "$$\\overrightarrow{MA}\\,(1 - 0\\,;0 - (1 - x)\\,;0 - x)$$\nsoit $\\overrightarrow{MA}\\,(1\\,;x - 1\\,;-x)$."),
    ("$$\\overrightarrow{MB}\\,(0\\,;1 - (1 - x)\\,;0 - x), \\text{ soit } \\overrightarrow{MB}\\,(0\\,;x\\,;-x)$$",
     "$$\\overrightarrow{MB}\\,(0\\,;1 - (1 - x)\\,;0 - x)$$\nsoit $\\overrightarrow{MB}\\,(0\\,;x\\,;-x)$."),
    ("Mal développer : $\\overrightarrow{AH} \\cdot \\vec{u} = (t - 3) + 2(2t - 3) + 2(2t + 3) = 9t - 3$.",
     "Mal développer : $(t - 3) + 2(2t - 3) + 2(2t + 3)$ vaut $9t - 3$."),
]
for nom, liste in (("cours_101.txt", COURS), ("fiche_44.txt", FICHE), ("exercices.txt", EXOS)):
    f = D / nom
    t = f.read_text(encoding="utf-8")
    for a, b in liste:
        assert t.count(a) == 1, (nom, a[:70], t.count(a))
        t = t.replace(a, b)
    f.write_text(t, encoding="utf-8")
print("ok")
