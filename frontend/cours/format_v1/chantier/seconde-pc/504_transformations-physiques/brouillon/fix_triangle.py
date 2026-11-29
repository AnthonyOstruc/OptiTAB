import pathlib
p = pathlib.Path(__file__).resolve().parent.parent / "figures" / "figures.py"
t = p.read_text(encoding="utf-8")
debut = t.index("def triangle(noms=True, lettres=None):")
fin = t.index('FIGURES["c_changements"] = triangle()')
nouveau = r'''NUMEROS = {"fusion": 1, "vaporisation": 2, "sublimation": 3, "solidification": 4, "liquéfaction": 5, "condensation": 6}


def triangle(noms=True, lettres=None):
    """Flèches repérées par un numéro (ou une lettre) placé à côté de la flèche ; noms en légende (aucun texte sur un trait)."""
    s = "\\begin{tikzpicture}\n"
    for k, (x, y, nom) in ETATS.items():
        s += f"\\node[etat] ({k}) at ({x},{y}) {{{nom}}};\n"
    cx, cy = 3.0, 1.27          # centre du triangle
    for i, (a, b, nom, endo) in enumerate(CHANGEMENTS):
        (xa, ya, _), (xb, yb, _) = ETATS[a], ETATS[b]
        ux, uy = (xb - xa), (yb - ya)
        L = hypot(ux, uy)
        ux, uy = ux / L, uy / L
        nx, ny = -uy, ux
        mx, my = (xa + xb) / 2, (ya + yb) / 2
        vers_ext = 1 if (nx * (mx - cx) + ny * (my - cy)) > 0 else -1
        cote = vers_ext if endo else -vers_ext
        o = 0.16 * cote
        d0, d1 = 1.05, 1.05
        if a == "G" or b == "G":
            d0, d1 = (0.75, 1.05) if a == "G" else (1.05, 0.75)
        x0, y0 = xa + ux * d0 + nx * o, ya + uy * d0 + ny * o
        x1, y1 = xb - ux * d1 + nx * o, yb - uy * d1 + ny * o
        s += f"\\draw[{'flR' if endo else 'flB'}] ({x0:.3f},{y0:.3f}) -- ({x1:.3f},{y1:.3f});\n"
        repere = str(NUMEROS[nom]) if noms else lettres[i]
        lx, ly = mx + nx * 0.45 * cote, my + ny * 0.45 * cote
        s += (f"\\node[{'legR' if endo else 'legB'},circle,draw,inner sep=0.8pt,minimum size=0.42cm,"
              f"font=\\otRegular\\fontsize{{8.5}}{{10}}\\selectfont] at ({lx:.3f},{ly:.3f}) {{{repere}}};\n")
    y0 = -0.95
    if noms:
        for k, nom in enumerate(("fusion", "vaporisation", "sublimation")):
            s += f"\\node[legR,anchor=west] at (-0.9,{y0 - 0.45 * k:.2f}) {{{NUMEROS[nom]} : {nom}}};\n"
        for k, nom in enumerate(("solidification", "liquéfaction", "condensation")):
            s += f"\\node[legB,anchor=west] at (3.3,{y0 - 0.45 * k:.2f}) {{{NUMEROS[nom]} : {nom}}};\n"
        y0 -= 1.45
    s += f"\\draw[flR] (-0.9,{y0:.2f}) -- (-0.3,{y0:.2f});\n\\node[legR,anchor=west] at (-0.25,{y0:.2f}) {{le corps reçoit de l’énergie}};\n"
    s += f"\\draw[flB] (-0.9,{y0 - 0.45:.2f}) -- (-0.3,{y0 - 0.45:.2f});\n\\node[legB,anchor=west] at (-0.25,{y0 - 0.45:.2f}) {{le corps cède de l’énergie}};\n"
    return s + "\\end{tikzpicture}"


'''
t = t[:debut] + nouveau + t[fin:]
t = t.replace('("axis lines=left, width=8.6cm, height=5.0cm, xmin=0, xmax=3300', '("axis lines=left, width=7.2cm, height=5.0cm, xmin=0, xmax=3300')
t = t.replace("\\\\begin{axis}[otWeb, axis lines=left, width=8.6cm, height=5.0cm, xmin=0, xmax=3300", "\\\\begin{axis}[otWeb, axis lines=left, width=7.2cm, height=5.0cm, xmin=0, xmax=3300")
p.write_text(t, encoding="utf-8")
print(t.count("width=7.2cm, height=5.0cm"))
