import pathlib
p = pathlib.Path(__file__).resolve().parent.parent / "figures" / "figures.py"
t = p.read_text(encoding="utf-8")

# cube : couleur de base + pourcentage (les mélanges xcolor « otInk!40!70!white » sont invalides)
debut = t.index("def cube(x, y, a, fill, d=0.35):")
fin = t.index("def sucre(cor=False):")
t = t[:debut] + r'''def cube(x, y, a, base, pct, d=0.35):
    """Cube en perspective : face avant base!pct, dessus plus clair, côté plus foncé."""
    avant, dessus, cote = f"{base}!{pct}", f"{base}!{max(2, int(pct * 0.6))}", f"{base}!{min(95, int(pct * 1.35) + 4)}"
    s = f"\\filldraw[fill={avant},draw=otInk!60,line width=0.5pt] ({x:.2f},{y:.2f}) rectangle ({x + a:.2f},{y + a:.2f});\n"
    s += f"\\filldraw[fill={dessus},draw=otInk!60,line width=0.5pt] ({x:.2f},{y + a:.2f}) -- ({x + d:.2f},{y + a + d:.2f}) -- ({x + a + d:.2f},{y + a + d:.2f}) -- ({x + a:.2f},{y + a:.2f}) -- cycle;\n"
    s += f"\\filldraw[fill={cote},draw=otInk!60,line width=0.5pt] ({x + a:.2f},{y:.2f}) -- ({x + a + d:.2f},{y + d:.2f}) -- ({x + a + d:.2f},{y + a + d:.2f}) -- ({x + a:.2f},{y + a:.2f}) -- cycle;\n"
    return s


''' + t[fin:]
t = t.replace('    s += cube(-0.4, 0.58, 0.65, "white", d=0.25)', '    s += cube(-0.4, 0.58, 0.65, "otInk", 4, d=0.25)')
t = t.replace('        s += cube(x - a / 2 - 0.1, 0.58, a, "otInk!40" if el == "Fe" else "otInk!15", d=0.25)',
              '        s += cube(x - a / 2 - 0.1, 0.58, a, "otInk", 45 if el == "Fe" else 15, d=0.25)')
# cartes de l'exercice 2 plus larges
t = t.replace("        x = 3.6 * k\n        s += f\"\\\\filldraw[fill=otNavy!5,draw=otNavy,line width=0.7pt,rounded corners=4pt] ({x - 1.6:.2f},-0.55) rectangle ({x + 1.6:.2f},0.75);\\n\"",
              "        x = 4.3 * k\n        s += f\"\\\\filldraw[fill=otNavy!5,draw=otNavy,line width=0.7pt,rounded corners=4pt] ({x - 2.0:.2f},-0.55) rectangle ({x + 2.0:.2f},0.75);\\n\"")
t = t.replace('s += f"\\\\node[legV,anchor=north] at (3.6,-0.7) {{$n = \\\\dfrac', 's += f"\\\\node[legV,anchor=north] at (4.3,-0.7) {{$n = \\\\dfrac')
# une mole : légende sur deux lignes
t = t.replace("{même nombre d’entités, $6{,}02 \\\\times 10^{23}$, mais des masses différentes}", "{même nombre d’entités, $6{,}02 \\\\times 10^{23}$,\\\\\\\\mais des masses différentes}")
t = t.replace('"\\\\node[legG,anchor=north west] at (-1.0,-1.0) {même nombre', '"\\\\node[legG,anchor=north west,align=left] at (-1.0,-1.0) {même nombre')
p.write_text(t, encoding="utf-8")
print(t.count("x = 4.3 * k"), t.count("at (4.3,-0.7)"), t.count("mais des masses différentes"), t.count('"otInk", 4, d=0.25'), t.count('45 if el == "Fe" else 15'))
