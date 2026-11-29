import pathlib
p = pathlib.Path(__file__).resolve().parent.parent / "figures" / "figures.py"
s = p.read_text(encoding="utf-8")
R = [
 ('''    s += "\\\\draw[normale] (0,0) -- (0,2.4);\\n" + lab(-0.08, 2.35, "normale", "legG", "north east")''',
  '''    s += "\\\\draw[normale] (0,0) -- (0,2.4);\\n"'''),
 ('''        s += lab(-3.1, -0.2, f"1 : incident ; 2 : réfléchi\\\\\\\\3 : réfracté ; 4 : normale\\\\\\\\$i_1 = r = {I1_2}°$ ; $i_2 = {fr(I2_2)}°$", "legP", "north west")''',
  '''        s += lab(1.65, -0.25, "1 : incident\\\\\\\\2 : réfléchi\\\\\\\\3 : réfracté\\\\\\\\4 : normale", "legP", "north west")
        s += lab(-3.1, -0.2, f"$i_1 = r = {I1_2}°$\\\\\\\\$i_2 = {fr(I2_2)}°$", "legR", "north west")'''),
 ('''    s += lab(e[0] - 2.6, e[1] - 0.1, "lumière du Soleil", "leg", "north west")''',
  '''    s += lab(e[0] - 0.9, e[1] - 0.1, "lumière du Soleil", "leg", "north east")'''),
]
for a, b in R:
    assert s.count(a) == 1, a[:100]
    s = s.replace(a, b)
p.write_text(s, encoding="utf-8")
print("ok")
