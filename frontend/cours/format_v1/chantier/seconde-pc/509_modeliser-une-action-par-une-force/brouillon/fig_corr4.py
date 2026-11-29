import pathlib

p = pathlib.Path(__file__).resolve().parent.parent / "figures" / "figures.py"
t = p.read_text(encoding="utf-8")
R = [
    ('node[legR,anchor=west] at (0.35,1.95)', 'node[legR,anchor=west] at (0.15,1.0)'),
    ('(3.0, "station", "$400$ km")', '(3.3, "station", "$400$ km")'),
    ('(1.37,0) -- (2.93,0) (3.07,0) -- (5.73,0)', '(1.37,0) -- (3.23,0) (3.37,0) -- (5.73,0)'),
]
for a, b in R:
    n = t.count(a)
    if n != 1:
        print("PROBLÈME", n, a[:70])
        continue
    t = t.replace(a, b)
p.write_text(t, encoding="utf-8")
print("fini")
