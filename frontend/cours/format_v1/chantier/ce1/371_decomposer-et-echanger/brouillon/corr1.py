import pathlib

base = pathlib.Path(__file__).resolve().parents[4]
p = base / "outils" / "album_ce1.py"
s = p.read_text(encoding="utf-8")
a = '''        o += t(x + 0.95, y - 0.2, "10 " + NOMS[petit][1], "a" + petit, "north")
        o += t(xg + larg / 2, y - 0.2, "1 " + NOMS[grand][0], "a" + grand, "north")'''
b = '''        o += t(x + 0.95, y - 0.2, "10 " + NOMS[petit][1], "a" + petit, "north")
        o += t(xg + larg + 0.25, y + 0.65, "1 " + NOMS[grand][0], "a" + grand, "west")'''
assert s.count(a) == 1
p.write_text(s.replace(a, b), encoding="utf-8")

f = pathlib.Path(__file__).resolve().parent.parent / "figures" / "figures.py"
s = f.read_text(encoding="utf-8")
for a, b in (
    ('t(2.8, -1.25, "300 + 50 + 2 = 352", "big", "north")', 't(2.8, -1.6, "300 + 50 + 2 = 352", "big", "north")'),
    ('+ t((9 * 0.23 + S) / 2, -0.4, "100", "bigD", "north"))', '+ t((9 * 0.23 + S) / 2, -0.4, "100", "moy,text=colD", "north"))'),
    ('+ t((10 * 0.23 + 11 * 0.23 + S) / 2, -0.4, "20", "bigD", "north"))', '+ t((10 * 0.23 + 11 * 0.23 + S) / 2 + 0.15, -0.4, "20", "moy,text=colD", "north"))'),
    ('t(1.5, -0.85, "perles à préparer", "aG", "north")', 't(1.5, -0.85, "perles\\\\à préparer", "aG", "north")'),
    ('o += plaque(4.1, -0.65) + croix(4.75, 0.0, 1.6) + t(4.75, -0.85, "pas de boîte de 100", "aR", "north")',
     'o += plaque(4.35, -0.65) + croix(5.0, 0.0, 1.6) + t(5.0, -0.85, "pas de boîte\\\\de 100", "aR", "north")'),
):
    assert s.count(a) == 1, a
    s = s.replace(a, b)
f.write_text(s, encoding="utf-8")
print("ok")
