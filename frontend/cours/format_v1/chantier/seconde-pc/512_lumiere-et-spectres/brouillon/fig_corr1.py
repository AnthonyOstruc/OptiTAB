import pathlib
p = pathlib.Path(__file__).resolve().parent.parent / "figures" / "figures.py"
s = p.read_text(encoding="utf-8")
R = [
 ("K_NM = 0.018                         # cm par nm", "K_NM = 0.016                         # cm par nm"),
 # spectre visible : bandes UV/IR étroites, légende sur trois lignes
 ('    s += "\\\\fill[violet!12] (-1.6,0) rectangle (0,0.6);\\n\\\\fill[red!10] (7.2,0) rectangle (8.8,0.6);\\n"\n    s += lab(-0.8, 0.3, "UV", "legP", "center") + lab(8.0, 0.3, "IR", "legR", "center")',
  '    s += "\\\\fill[violet!12] (-0.9,0) rectangle (0,0.6);\\n\\\\fill[red!10] (6.4,0) rectangle (7.3,0.6);\\n"\n    s += lab(-0.45, 0.3, "UV", "legP", "center") + lab(6.85, 0.3, "IR", "legR", "center")'),
 ('    s += f"\\\\draw[otInk!60,line width=0.5pt] (-1.6,0) rectangle (8.8,0.6);\\n"\n    s += axe_nm(0, titre=False) + lab(8.85, -0.12, "$\\\\lambda$ (nm)", "leg", "north east")',
  '    s += f"\\\\draw[otInk!60,line width=0.5pt] (-0.9,0) rectangle (7.3,0.6);\\n"\n    s += axe_nm(0, titre=False) + lab(7.3, -0.55, "$\\\\lambda$ (nm)", "leg", "north east")'),
 ('    s += lab(-1.6, -0.8, "ultraviolet : $\\\\lambda < 400$ nm ; visible : de $400$ à $800$ nm ; infrarouge : $\\\\lambda > 800$ nm", "legG", "north west")',
  '    s += lab(-0.9, -0.95, "ultraviolet : $\\\\lambda < 400$ nm\\\\\\\\visible : de $400$ à $800$ nm\\\\\\\\infrarouge : $\\\\lambda > 800$ nm", "legG", "north west")'),
 # spectres du cours : titres sur deux lignes
 ('"(a) lumière blanche d’une lampe à incandescence : spectre continu", "legN", "south west")',
  '"(a) lampe à incandescence (lumière blanche) :\\\\\\\\spectre continu", "legN", "south west")'),
 # exercice 3 : remarques sous chaque spectre
 ('        y = -1.35 * k\n        s += lab(0, y + 0.65, titre, "legN", "south west")',
  '        y = -(1.85 if cor else 1.35) * k\n        s += lab(0, y + 0.65, titre, "legN", "south west")'),
 ('            s += lab(xl(800) + 0.1, y + 0.27, notes[typ].replace(" : ", " :\\\\\\\\"), "legP", "west")\n    s += axe_nm(-2 * 1.35)',
  '            s += lab(0, y - 0.08, notes[typ], "legP", "north west")\n    s += axe_nm(-2 * (1.85 if cor else 1.35) - (0.55 if cor else 0))'),
 # exercice 6 : nom court, « mêmes raies » à gauche
 ('    rangs = REF6 + [("lampe inconnue", INCONNU6)]', '    rangs = REF6 + [("inconnue", INCONNU6)]'),
 ('        s += lab(xl(800) + 0.1, -0.75 * 3 + 0.22, "mêmes raies", "legO", "west")',
  '        s += lab(-0.1, yb - 0.05, "mêmes raies\\\\\\\\que le mercure", "legO", "north east")'),
 # année-lumière
 ('astre(6.6, 0, 0.3, "red!45!orange", "Proxima du Centaure")', 'astre(6.6, 0, 0.3, "red!45!orange", "Proxima")'),
 ('        s += lab(3.3, -0.1, "$d \\\\approx 4{,}0 \\\\times 10^{16}$ m ; la lumière met $4{,}2$ ans", "legO", "north")\n    s += lab(0, -1.35,',
  '        s += lab(3.3, -0.75, "$d \\\\approx 4{,}0 \\\\times 10^{16}$ m\\\\\\\\la lumière met $4{,}2$ ans", "legO", "north")\n    s += lab(0, -1.75 if cor else -1.35,'),
 # chambre noire plus étroite
 ("H8_OBJ, D8_OBJ, D8_BOITE, K8 = 12.0, 30.0, 15.0, 6.0      # cm ; cm ; cm ; cm réels par cm",
  "H8_OBJ, D8_OBJ, D8_BOITE, K8 = 12.0, 30.0, 15.0, 7.5      # cm ; cm ; cm ; cm réels par cm"),
 # feux d’artifice : identification à gauche
 ('        s += spectre_raies(y, 0.45, [l]) + lab(-0.1, y + 0.22, f"feu {nom}", "legN", "east")\n        if cor:\n            el = [e for e in ELEMENTS10 if e[1] == l][0]\n            s += lab(xl(800) + 0.1, y + 0.22, f"${l}$ nm : {el[0]}, {el[2]}", "legP", "west")\n',
  '        el = [e for e in ELEMENTS10 if e[1] == l][0]\n        s += spectre_raies(y, 0.45, [l]) + lab(-0.1, y + 0.22, f"feu {nom} : {el[0]}" if cor else f"feu {nom}", "legN", "east")\n'),
 ('"feu blanc (particules de magnésium très chaudes) : spectre continu", "legN", "south west")',
  '"feu blanc (magnésium très chaud) :\\\\\\\\spectre continu", "legN", "south west")'),
 # laser : étiquette du réflecteur plus haut
 ('lab(6.65, 0.35, "réflecteur", "legG", "south")', 'lab(6.65, 0.5, "réflecteur", "legG", "south")'),
]
for a, b in R:
    assert s.count(a) == 1, a[:90]
    s = s.replace(a, b)
p.write_text(s, encoding="utf-8")
print("ok")
