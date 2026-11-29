import pathlib
p = pathlib.Path(__file__).resolve().parent.parent / "figures" / "figures.py"
s = p.read_text(encoding="utf-8")
R = [
 ("def demi_cylindre():", "def demi_cylindre(cor=False):"),
 ('''    s += lab(-2.0 * sin(a) - 0.1, 2.0 * cos(a), "laser", "legR", "east")
    return s + "\\\\end{tikzpicture}"''',
  '''    s += lab(-2.0 * sin(a) - 0.1, 2.0 * cos(a), "laser", "legR", "east")
    if cor:
        xs, ys = 1.5 * sin(b), -1.5 * cos(b)
        ux, uy = sin(b), -cos(b)
        vx, vy = -uy, ux
        q = 0.18
        s += f"\\\\draw[otInk!80,line width=0.6pt] ({xs - q * ux:.3f},{ys - q * uy:.3f}) -- ({xs - q * ux + q * vx:.3f},{ys - q * uy + q * vy:.3f}) -- ({xs + q * vx:.3f},{ys + q * vy:.3f});\\n"
        s += lab(-2.1, -2.35, "le faisceau suit un rayon du demi-cercle :\\\\\\\\il arrive perpendiculairement à la face courbe", "legP", "north west")
    return s + "\\\\end{tikzpicture}"'''),
 ('FIGURES["ex7_cor"] = ex7_graphe()', 'FIGURES["ex7_cor"] = ex7_graphe()\nFIGURES["ex7_cor2"] = demi_cylindre(cor=True)'),
]
for a, b in R:
    assert s.count(a) == 1, a[:80]
    s = s.replace(a, b)
p.write_text(s, encoding="utf-8")
print("ok")
