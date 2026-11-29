import pathlib
p = pathlib.Path(__file__).resolve().parent.parent / "figures" / "figures.py"
t = p.read_text(encoding="utf-8")
R = [
 # flèches d'eau plus courtes, étiquettes plus proches
 ('return (f"\\draw[eauF] (1.6,{bas}) -- (0.98,{bas});\n"', 'return (f"\\draw[eauF] (1.4,{bas}) -- (0.98,{bas});\n"'),
 ('f"\\draw[eauF] (0.98,{haut}) -- (1.6,{haut});\n")', 'f"\\draw[eauF] (0.98,{haut}) -- (1.4,{haut});\n")'),
 ('noms = {"refrigerant": "1 : réfrigérant à eau", "ballon": "4 : ballon", "melange": "5 : mélange réactionnel\\\\et pierre ponce",\n                "chauffe": "6 : chauffe-ballon", "support": "7 : support élévateur"}',
  'noms = {"refrigerant": "1 : réfrigérant\\\\à eau", "ballon": "4 : ballon", "melange": "5 : mélange\\\\réactionnel et\\\\pierre ponce",\n                "chauffe": "6 : chauffe-ballon", "support": "7 : support\\\\élévateur"}'),
 # pictos : fonction simplifiée
 ('        elif mode == "en":\n            s += f"\\node[num] at ({x + 1.1:.2f},{y}) {{{i + 1}}};\n"\n        else:\n            s += f"\\node[num] at ({x + 1.1:.2f},{y + 0.3:.2f}) {{{i + 1}}};\n"\n            s += f"\\node[legV,anchor=north west,align=left] at ({x + 0.9:.2f},{y + 0.05:.2f}) {{{sens.replace(chr(92) * 2, \' \')}}};\n"\n    if mode == "cor":\n        pass\n',
  '        else:\n            s += f"\\node[num] at ({x + 1.1:.2f},{y}) {{{i + 1}}};\n"\n'),
 ('        x, y = 4.3 * (i % 2), -2.3 * (i // 2)', '        x, y = 4.5 * (i % 2), -2.3 * (i // 2)'),
 # Rf écrits juste à droite de la plaque
 ('notes += f"\\node[legV,anchor=west] at (4.75,{(1.0 + h) * K5:.3f})', 'notes += f"\\node[legV,anchor=west] at (2.5,{(1.0 + h) * K5:.3f})'),
 ('notes += f"\\node[legV,anchor=west] at (4.75,{(1.0 + TACHE9) * K9:.3f})', 'notes += f"\\node[legV,anchor=west] at (2.5,{(1.0 + TACHE9) * K9:.3f})'),
]
for a, b in R:
    n = t.count(a)
    if n != 1:
        print("PROBLÈME", n, a[:80])
        continue
    t = t.replace(a, b)
p.write_text(t, encoding="utf-8")
print("fini")
