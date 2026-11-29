import pathlib

p = pathlib.Path(__file__).resolve().parent.parent / "figures" / "figures.py"
t = p.read_text(encoding="utf-8")
B = "\\"
R = [
    ('"(c) l’aimant attire le trombone"', '"(c) l’aimant attire' + B * 4 + 'le trombone"'),
    ('"(d) la perche tire le skieur"', '"(d) la perche' + B * 4 + 'tire le skieur"'),
    ('node[legV,anchor=north] at (1.9,-0.55) {{{rep}}}', 'node[legV,anchor=north] at (1.9,{-0.55 if oy == 0 else -0.95}) {{{rep}}}'),
    ('node[leg,anchor=east] at ({x0 - 0.08:.2f},{Y_G_LAMPE2:.3f}) {{G}}', 'node[leg,anchor=west] at ({x0 + 0.07:.2f},{Y_G_LAMPE2:.3f}) {{G}}'),
    ('node[leg,anchor=south] at (5.2,0.52) {ficelle}', 'node[leg,anchor=south] at (4.75,0.52) {ficelle}'),
    ('node[leg,anchor=west] at ({Gp[0] + 0.08:.2f},{Gp[1] + 0.12:.2f}) {{G}}', 'node[leg,anchor=north west] at ({Gp[0] + 0.08:.2f},{Gp[1] - 0.03:.2f}) {{G}}'),
]
for a, b in R:
    n = t.count(a)
    if n != 1:
        print("PROBLÈME", n, a[:70])
        continue
    t = t.replace(a, b)
p.write_text(t, encoding="utf-8")
print("fini")
