import pathlib
p = pathlib.Path(__file__).resolve().parent.parent / "figures" / "figures.py"
s = p.read_text(encoding="utf-8")
R = [
 # périscope : deux miroirs « \ » parallèles, ouvertures en haut à gauche et en bas à droite
 ('''    s += "\\\\draw[otInk!60,line width=0.8pt] (-0.5,0) -- (-0.5,3.6) (0.5,0.4) -- (0.5,4.0);\\n"
    for (x1, y1, x2, y2) in ((-0.5, 3.1, 0.5, 4.1), (-0.5, -0.1, 0.5, 0.9)):''',
  '''    s += "\\\\draw[otInk!60,line width=0.8pt] (-0.5,0.9) -- (-0.5,3.3) (0.5,0.7) -- (0.5,3.1);\\n"
    for (x1, y1, x2, y2) in MIROIRS_PERISCOPE:'''),
 ('def periscope():', 'MIROIRS_PERISCOPE = ((-0.5, 4.1, 0.5, 3.1), (-0.5, 0.9, 0.5, -0.1))\n\n\ndef periscope():'),
 # lettre I sous la surface, à gauche
 ('lab(-0.08, 0.08, "I", "leg", "south east")\n    return s + "\\\\end{tikzpicture}"\n\n\nFIGURES["c_lois"]',
  'lab(-0.1, -0.08, "I", "leg", "north east")\n    return s + "\\\\end{tikzpicture}"\n\n\nFIGURES["c_lois"]'),
 ('lab(0.1, 2.3, "4", "legN", "north west") + lab(-0.08, 0.08, "I", "leg", "south east")',
  'lab(0.1, 2.3, "4", "legN", "north west") + lab(-0.1, -0.08, "I", "leg", "north east")'),
 # eau vers air : texte plus haut
 ('''        s += lab(-3.1, -1.25, "le rayon s’écarte''', '''        s += lab(-3.1, -0.95, "le rayon s’écarte'''),
 # Python : valeurs réfractées en légende
 ('''            s += lab(2.4 * sin(b), -2.4 * cos(b), f"${fr(refr(N_AIR, N_EAU, i1))}°$", "legR", "north west")\n''', ''),
 ('''    s += lab(3.1, 2.25, "air", "legN", "north east") + lab(-3.1, -2.25, "eau", "legN", "south west")
    return s + "\\\\end{tikzpicture}"


FIGURES["en9_python"]''',
  '''    if cor:
        s += lab(-3.1, -0.2, "\\\\\\\\".join(f"${i1}° \\\\rightarrow {fr(refr(N_AIR, N_EAU, i1))}°$" for i1 in I1_9), "legR", "north west")
    s += lab(3.1, 2.25, "air", "legN", "north east") + lab(-3.1, -2.25, "eau", "legN", "south west")
    return s + "\\\\end{tikzpicture}"


FIGURES["en9_python"]'''),
 # arc-en-ciel : étiquettes séparées
 ('''        s += lab(x + 0.05, y, nom, "legR" if ang == 42 else "legP", "west")''',
  '''        s += lab(x - 0.1, y + 0.05, nom, "legR", "south east") if ang == 42 else lab(x + 0.12, y - 0.05, nom, "legP", "north west")'''),
]
for a, b in R:
    assert s.count(a) == 1, a[:100]
    s = s.replace(a, b)
# prisme à l’entrée : note sur l’écart
a = '''    return s + "\\\\end{tikzpicture}"


FIGURES["en8_prisme"]'''
assert s.count(a) == 1
s = s.replace(a, '''    s += lab(-3.1, -0.75, "rayons presque confondus :\\\\\\\\écart de $0{,}8°$", "legP", "north west")
    return s + "\\\\end{tikzpicture}"


FIGURES["en8_prisme"]''')
p.write_text(s, encoding="utf-8")
print("ok")
