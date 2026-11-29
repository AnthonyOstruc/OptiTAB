import pathlib
p = pathlib.Path(__file__).resolve().parent.parent / "figures" / "figures.py"
s = p.read_text(encoding="utf-8")
ajout = r'''


# ====================================================================== exercice 9, question 1 : distances algébriques
def ex9_sens():
    k = 6.0
    xa, ya = OA9[0] / k, AB9 / k
    xi, yi = OA2_9[0] / k, AB9 * OA2_9[0] / OA9[0] / k
    s = "\\begin{tikzpicture}\n"
    s += f"\\draw[axe] (-2.4,0) -- (3.7,0);\n" + lentille(0.9) + pt(0, 0) + lab(-0.06, -0.1, "O", "leg", "north east")
    s += f"\\draw[objet] ({xa:.3f},0) -- ({xa:.3f},{ya:.3f});\n" + lab(xa - 0.04, -0.1, "A", "legO", "north east")
    s += f"\\draw[image] ({xi:.3f},0) -- ({xi:.3f},{yi:.3f});\n" + lab(xi + 0.08, yi / 2, "A$'$", "legP", "west")
    s += f"\\draw[-{{Stealth}},otOrange!85!black,line width=0.9pt] (0,1.2) -- ({xa:.3f},1.2);\n"
    s += lab(xa / 2, 1.28, "$\\overline{OA} = -9$ cm", "legO", "south")
    s += f"\\draw[-{{Stealth}},violet!80!black,line width=0.9pt] (0,-1.75) -- ({xi:.3f},-1.75);\n"
    s += lab(xi / 2, -1.83, "$\\overline{OA'} = +18$ cm", "legP", "north")
    s += "\\draw[-{Stealth},otInk!80,line width=0.9pt] (1.2,1.95) -- (2.4,1.95);\n"
    s += lab(2.5, 1.95, "sens de la lumière : sens positif", "leg", "west")
    s += lab(-2.4, -1.0, "$1$ cm pour $6$ cm", "legG", "north west")
    return s + "\\end{tikzpicture}"


FIGURES["ex9_cor1"] = ex9_sens()
'''
assert 'FIGURES["ex9_cor1"]' not in s
s = s.rstrip("\n") + ajout
p.write_text(s, encoding="utf-8")
print("ok")
