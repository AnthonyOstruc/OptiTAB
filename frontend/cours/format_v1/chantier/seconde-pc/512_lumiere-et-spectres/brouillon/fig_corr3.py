import pathlib
p = pathlib.Path(__file__).resolve().parent.parent / "figures" / "figures.py"
s = p.read_text(encoding="utf-8")
R = [
 ("RAIES12 = [434, 486, 501, 656]", "RAIES12 = [410, 434, 486, 501, 656]"),
 ('FIGURES["ex6_cor"] = ex6(cor=True)\n',
  'FIGURES["ex6_cor"] = ex6(cor=True)\n\n\n'
  'def melange6():\n'
  '    s = "\\\\begin{tikzpicture}\\n"\n'
  '    s += spectre_raies(0.8, 0.45, RAIES_HG) + lab(-0.1, 1.02, "mercure", "legN", "east")\n'
  '    s += spectre_raies(0, 0.45, RAIES_NA) + lab(-0.1, 0.22, "sodium", "legN", "east")\n'
  '    s += spectre_raies(-0.95, 0.45, sorted(RAIES_HG + RAIES_NA)) + lab(-0.1, -0.73, "mélange", "legO", "east")\n'
  '    s += lab(-1.6, -1.65, "le mélange émet les raies des deux éléments", "legP", "north west")\n'
  '    s += axe_nm(-1.0)\n'
  '    return s + "\\\\end{tikzpicture}"\n\n\n'
  'FIGURES["ex6_cor2"] = melange6()\n'),
]
for a, b in R:
    assert s.count(a) == 1, a[:60]
    s = s.replace(a, b)
p.write_text(s, encoding="utf-8")
print("ok")
