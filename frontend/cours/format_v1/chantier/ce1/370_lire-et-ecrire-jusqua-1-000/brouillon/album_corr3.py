import pathlib

p = pathlib.Path(__file__).resolve().parents[4] / "outils" / "album_ce1.py"
s = p.read_text(encoding="utf-8")
a = '            o += t((x1 + x2) / 2, y + h / 2 + 0.45, sauts, "a,text=otNavy", "south")'
assert s.count(a) == 1
s = s.replace(a, '            o += t((x1 + x2) / 2, y + h / 2 + 0.14 + 0.25 * (x2 - x1), sauts, "a,text=otNavy", "south")')
p.write_text(s, encoding="utf-8")
print("ok")
