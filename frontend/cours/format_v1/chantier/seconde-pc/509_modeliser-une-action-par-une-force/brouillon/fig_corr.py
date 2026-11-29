import pathlib

p = pathlib.Path(__file__).resolve().parent.parent / "figures" / "figures.py"
t = p.read_text(encoding="utf-8")
B = "\\"
R = [
    ('note="tailles et distances non respectées ; échelle des forces : $1$ cm pour $10^{22}$ N")',
     'note="tailles et distances non respectées ;' + B * 4 + 'échelle des forces : $1$ cm pour $10^{22}$ N")'),
    ('note="tailles et distances non respectées ; échelle : $1$ cm pour $10^{20}$ N")',
     'note="tailles et distances non respectées ;' + B * 4 + 'échelle des forces : $1$ cm pour $10^{20}$ N")'),
    ('node[leg,anchor=south east] at (-0.55,0.6) {$R_T$}', 'node[leg,anchor=south west] at (-0.5,0.62) {$R_T$}'),
    ('node[legR,anchor=west] at (0.15,{Gp[1] - L + 0.2:.2f})', 'node[legR,anchor=west] at (0.35,1.95)'),
    ('for (x, nom, h) in ((1.5, "au sol", "$0$ km"), (3.0, "station", "$400$ km"), (5.8, "satellite' + B * 4 + 'géostationnaire", "$36' + B * 2 + ',000$ km")):\n'
     '        s += f"' + B * 2 + 'fill[otOrange!85!black] ({x},0) circle (0.07);' + B + 'n' + B * 2 + 'node[leg,anchor=south] at ({x},0.12) {{{nom}}};' + B + 'n' + B * 2 + 'node[legG,anchor=north] at ({x},-0.12) {{{h}}};' + B + 'n"',
     'for (x, nom, h) in ((1.3, "au sol", "$0$ km"), (3.0, "station", "$400$ km"), (5.8, "satellite' + B * 4 + 'géostationnaire", "$36' + B * 2 + ',000$ km")):\n'
     '        a_ = "south west" if x < 2 else "south"\n'
     '        b_ = "north west" if x < 2 else "north"\n'
     '        s += f"' + B * 2 + 'fill[otOrange!85!black] ({x},0) circle (0.07);' + B + 'n' + B * 2 + 'node[leg,anchor={a_}] at ({x + (0.05 if x < 2 else 0)},0.12) {{{nom}}};' + B + 'n' + B * 2 + 'node[legG,anchor={b_}] at ({x + (0.05 if x < 2 else 0)},-0.12) {{{h}}};' + B + 'n"'),
    ('(1.57,0) -- (2.93,0)', '(1.37,0) -- (2.93,0)'),
    ('node[legO,anchor=west] at (4.68,{1.4 - L + 0.05:.2f}) {{$' + B * 2 + 'vec{{F}}_{{' + B * 2 + 'mathrm{{livre/table}}}}$}}',
     'node[legO,anchor=east] at (4.52,{1.4 - L + 0.05:.2f}) {{$' + B * 2 + 'vec{{F}}_{{' + B * 2 + 'mathrm{{L/T}}}}$}}'),
    ('{{$' + B * 2 + 'vec{{R}}_{{' + B * 2 + 'mathrm{{table/livre}}}}$}}', '{{$' + B * 2 + 'vec{{R}}_{{' + B * 2 + 'mathrm{{T/L}}}}$}}'),
]
for a, b in R:
    n = t.count(a)
    if n != 1:
        print("PROBLÈME", n, a[:70])
        continue
    t = t.replace(a, b)
# légende des indices de l’exercice 10
a = '+ echelle(-1.6, -0.75, "$1$ cm pour $6$ N")'
b = ('+ echelle(-1.6, -0.75, "$1$ cm pour $6$ N")\n    s += "' + B * 2 + 'node[legG,anchor=north west] at (-1.6,-1.15) {L : livre ; T : table ; $' + B * 2 + 'vec{F}_{' + B * 2
     + 'mathrm{L/T}}$ : force exercée par le livre sur la table};' + B + 'n"')
print("légende ex10 :", t.count(a))
t = t.replace(a, b)
p.write_text(t, encoding="utf-8")
print("fini")
