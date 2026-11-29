import pathlib

ici = pathlib.Path(__file__).resolve().parent
p = ici / "e509b.txt"
t = p.read_text(encoding="utf-8")
print("occurrences :", t.count("4{,}95"))
t = t.replace("4{,}95", "5{,}0")
p.write_text(t, encoding="utf-8")
v = ici / "v509_milieu.py"
u = v.read_text(encoding="utf-8")
a = 'sci(FM.F_TL / 4, 4.95, 3, "ex5 distance doublée")'
print("vérif :", u.count(a))
v.write_text(u.replace(a, 'sci(FM.F_TL / 4, 5.0, 2, "ex5 distance doublée")'), encoding="utf-8")
