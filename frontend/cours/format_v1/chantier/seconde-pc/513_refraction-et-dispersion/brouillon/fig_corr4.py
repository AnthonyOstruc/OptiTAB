import pathlib
p = pathlib.Path(__file__).resolve().parent.parent / "figures" / "figures.py"
s = p.read_text(encoding="utf-8")
R = [
 ('lab(-2.2, 3.7, "lumière venant\\\\\\\\de l’objet", "legR", "south west")', 'lab(-0.9, 3.75, "lumière venant\\\\\\\\de l’objet", "legR", "south east")'),
 ('"rayons presque confondus :\\\\\\\\écart de $0{,}8°$"', '"rayons presque\\\\\\\\confondus :\\\\\\\\écart de $0{,}8°$"'),
]
for a, b in R:
    assert s.count(a) == 1, a[:80]
    s = s.replace(a, b)
p.write_text(s, encoding="utf-8")
print("ok")
