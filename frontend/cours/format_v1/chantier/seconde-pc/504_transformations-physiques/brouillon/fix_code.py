import pathlib
p = pathlib.Path(__file__).resolve().parent.parent / "cours_506.txt"
t = p.read_text(encoding="utf-8")
a = "    Q_fus = m * L_fus\n    Q_vap = m * L_vap\n    print(m, round(Q_fus), round(Q_vap))\n"
b = "    Q_fus = round(m * L_fus)\n    Q_vap = round(m * L_vap)\n    print(m, Q_fus, Q_vap)\n"
assert t.count(a) == 1
t = t.replace(a, b)
p.write_text(t, encoding="utf-8")
print("ok")
