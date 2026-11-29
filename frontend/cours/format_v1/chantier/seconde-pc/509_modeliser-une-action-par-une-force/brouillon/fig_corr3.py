import pathlib

p = pathlib.Path(__file__).resolve().parent.parent / "figures" / "figures.py"
t = p.read_text(encoding="utf-8")
R = [
    # astronaute : étiquette de P sous G si la flèche est courte (Lune), à l’extrémité sinon (Terre)
    ('at ({Gp[0] + 0.25:.2f},{Gp[1] - L + 0.15:.2f}) {{$P = {M_ASTRO * g:.0f}$ N}}',
     'at ({Gp[0] + 0.35:.2f},{(Gp[1] - L + 0.15) if L > 1 else (Gp[1] - 0.6):.2f}) {{$P = {M_ASTRO * g:.0f}$ N}}'),
    # personne sur la Terre : G sous le bras
    ('node[leg,anchor=west] at ({Gp[0] + 0.12:.2f},{Gp[1] + 0.1:.2f}) {{G}}', 'node[leg,anchor=north west] at ({Gp[0] + 0.1:.2f},{Gp[1] - 0.03:.2f}) {{G}}'),
]
for a, b in R:
    n = t.count(a)
    if n != 1:
        print("PROBLÈME", n, a[:70])
        continue
    t = t.replace(a, b)
p.write_text(t, encoding="utf-8")
print("fini")
