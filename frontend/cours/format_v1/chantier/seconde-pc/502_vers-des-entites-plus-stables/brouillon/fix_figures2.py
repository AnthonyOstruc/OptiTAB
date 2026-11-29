import pathlib
p = pathlib.Path(__file__).resolve().parent.parent / "figures" / "figures.py"
t = p.read_text(encoding="utf-8")
R = [
 # flux : boîtes de 3,0 cm, textes sur trois lignes, flèche plus longue
 ("minimum width=3.3cm,minimum height=1.0cm", "minimum width=3.0cm,minimum height=1.2cm"),
 ('        s += f"\\\\node[boite] at (1.65,{y:.2f}) {{{gauche}}};\\n"\n        s += f"\\\\draw[fl] (3.45,{y:.2f}) -- (5.35,{y:.2f});\\n"\n        s += f"\\\\node[legV,anchor=south] at (4.4,{y + 0.08:.2f}) {{{action}}};\\n"\n        s += f"\\\\node[boite,draw=otGreenDark,fill=green!6] at (7.15,{y:.2f}) {{{droite}}};\\n"\n        s += f"\\\\node[legG,anchor=north] at (7.15,{y - 0.62:.2f}) {{{note}}};\\n"',
  '        s += f"\\\\node[boite] at (1.5,{y:.2f}) {{{gauche}}};\\n"\n        s += f"\\\\draw[fl] (3.15,{y:.2f}) -- (5.2,{y:.2f});\\n"\n        s += f"\\\\node[legV,anchor=south] at (4.17,{y + 0.08:.2f}) {{{action}}};\\n"\n        s += f"\\\\node[boite,draw=otGreenDark,fill=green!6] at (6.85,{y:.2f}) {{{droite}}};\\n"\n        s += f"\\\\node[legG,anchor=north] at (6.85,{y - 0.78:.2f}) {{{note}}};\\n"'),
 ('f"atome Mg ($Z = 12$)\\\\\\\\{conf_tex(12)}"', 'f"atome Mg\\\\\\\\($Z = 12$)\\\\\\\\{conf_tex(12)}"'),
 ('f"ion Mg$^{{2+}}$ : $10$ électrons\\\\\\\\{conf_tex(10)}"', 'f"ion Mg$^{{2+}}$\\\\\\\\$10$ électrons\\\\\\\\{conf_tex(10)}"'),
 ('f"atome O ($Z = 8$)\\\\\\\\{conf_tex(8)}"', 'f"atome O\\\\\\\\($Z = 8$)\\\\\\\\{conf_tex(8)}"'),
 ('f"ion O$^{{2-}}$ : $10$ électrons\\\\\\\\{conf_tex(10)}"', 'f"ion O$^{{2-}}$\\\\\\\\$10$ électrons\\\\\\\\{conf_tex(10)}"'),
 ('f"atome Na ($Z = 11$)\\\\\\\\{conf_tex(11)}"', 'f"atome Na\\\\\\\\($Z = 11$)\\\\\\\\{conf_tex(11)}"'),
 ('f"ion Na$^+$ : $10$ électrons\\\\\\\\{conf_tex(10)}"', 'f"ion Na$^+$\\\\\\\\$10$ électrons\\\\\\\\{conf_tex(10)}"'),
 ('f"atome Cl ($Z = 17$)\\\\\\\\{conf_tex(17)}"', 'f"atome Cl\\\\\\\\($Z = 17$)\\\\\\\\{conf_tex(17)}"'),
 ('f"ion Cl$^-$ : $18$ électrons\\\\\\\\{conf_tex(18)}"', 'f"ion Cl$^-$\\\\\\\\$18$ électrons\\\\\\\\{conf_tex(18)}"'),
 ("        y = -2.3 * k\n", "        y = -2.6 * k\n"),
 # énergie : textes décalés à droite de l'axe
 ("(0.3,0.5) -- (4.1,0.5);\\n\\\\draw[otNavy,line width=1.1pt] (0.3,2.7) -- (4.1,2.7);", "(0.4,0.5) -- (4.6,0.5);\\n\\\\draw[otNavy,line width=1.1pt] (0.4,2.7) -- (4.6,2.7);"),
 ("    s += lewis(at, li, dx=1.2 - (max(v[\"p\"][0] for v in at.values()) / 2), dy=0.95)", "    s += lewis(at, li, dx=1.9 - (max(v[\"p\"][0] for v in at.values()) / 2), dy=0.95)"),
 ('    s += f"\\\\node[legN,anchor=north] at (1.55,0.42) {{{titre_bas}}};\\n"', '    s += f"\\\\node[legN,anchor=north] at (2.2,0.42) {{{titre_bas}}};\\n"'),
 ("        s += lewis({\"x\": a}, [], dx=0.75 + 1.25 * k - a[\"p\"][0], dy=3.05 - a[\"p\"][1])", "        s += lewis({\"x\": a}, [], dx=1.35 + 1.25 * k - a[\"p\"][0], dy=3.05 - a[\"p\"][1])"),
 ('    s += f"\\\\node[legN,anchor=north] at (1.55,2.62) {{{titre_haut}}};\\n"', '    s += f"\\\\node[legN,anchor=north] at (2.2,2.62) {{{titre_haut}}};\\n"'),
 ("(3.7,0.55) -- (3.7,2.65);", "(4.25,0.55) -- (4.25,2.65);"),
 ("anchor=west,align=left] at (3.85,1.6) {{énergie de liaison", "anchor=west,align=left] at (4.4,1.6) {{énergie de liaison"),
]
for a, b in R:
    n = t.count(a)
    if n == 0:
        print("ABSENT :", a[:70])
    t = t.replace(a, b)
p.write_text(t, encoding="utf-8")
print("fini")
