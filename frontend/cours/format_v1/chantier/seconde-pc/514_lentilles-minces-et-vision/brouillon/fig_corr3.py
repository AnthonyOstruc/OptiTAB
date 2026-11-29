import pathlib
p = pathlib.Path(__file__).resolve().parent.parent / "figures" / "figures.py"
s = p.read_text(encoding="utf-8")
R = [
 ('(36, 24, "appareil tenu horizontalement"), (24, 36, "appareil tenu verticalement")',
  '(36, 24, "appareil tenu\\\\\\\\horizontalement"), (24, 36, "appareil tenu\\\\\\\\verticalement")'),
 ('''        s += lab(2.45, -0.3, "image\\\\\\\\renversée\\\\\\\\$\\\\approx 2{,}0$ mm", "legP", "west")''',
  '''        s += lab(2.45, -0.25, "image\\\\\\\\renversée\\\\\\\\$\\\\approx 2{,}0$ mm", "legP", "north west")'''),
 ('''    s += "\\\\draw[axe] (-4.3,0) -- (2.8,0);\\n\\\\draw[objet] (-4.0,0) -- (-4.0,1.4);\\n"''',
  '''    s += "\\\\draw[axe] (-4.3,0) -- (2.35,0);\\n\\\\draw[objet] (-4.0,0) -- (-4.0,1.4);\\n"'''),
]
for a, b in R:
    assert s.count(a) == 1, a[:90]
    s = s.replace(a, b)
p.write_text(s, encoding="utf-8")
print("ok")
