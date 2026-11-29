import pathlib
p = pathlib.Path(__file__).resolve().parent.parent / "cours_504.txt"
t = p.read_text(encoding="utf-8")
ancien = 'atomes = {"C": 4, "N": 5, "O": 6, "F": 7}\n'
neuf = 'atomes = {"C": 4, "N": 5,\n          "O": 6, "F": 7}\n'
assert t.count(ancien) == 1
p.write_text(t.replace(ancien, neuf), encoding="utf-8")
print("ok")
