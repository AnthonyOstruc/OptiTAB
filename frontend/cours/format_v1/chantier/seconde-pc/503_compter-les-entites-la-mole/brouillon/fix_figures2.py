import pathlib
p = pathlib.Path(__file__).resolve().parent.parent / "figures" / "figures.py"
t = p.read_text(encoding="utf-8")
R = [
 ('UNE_MOLE = [("carbone", {"C": 1}), ("eau", EAU), ("soufre", {"S": 1})]',
  'UNE_MOLE = [("de carbone", {"C": 1}), ("d’eau", EAU), ("de soufre", {"S": 1})]'),
 ("{{$1$ mol de {nom}\\\\\\\\", "{{$1$ mol {nom}\\\\\\\\"),
 ("    s += tas(0, 0, \"otInk!80\", larg=0.6, haut=0.5)", "    s += tas(0, 0, \"otInk!80\", larg=0.6, haut=0.5)"),
 ('    s += "\\\\fill[otNavy!18] (2.25,0.02) rectangle (2.95,0.42);\\n\\\\draw[otInk!70,line width=0.7pt] (2.25,0.75) -- (2.25,0) -- (2.95,0) -- (2.95,0.75);\\n"',
  '    s += "\\\\fill[otNavy!18] (2.55,0.02) rectangle (3.25,0.42);\\n\\\\draw[otInk!70,line width=0.7pt] (2.55,0.75) -- (2.55,0) -- (3.25,0) -- (3.25,0.75);\\n"'),
 ('    s += tas(5.2, 0, "yellow!80!orange", larg=0.85, haut=0.65)', '    s += tas(5.8, 0, "yellow!80!orange", larg=0.85, haut=0.65)'),
 ("    for x, (nom, f) in zip((0, 2.6, 5.2), UNE_MOLE):", "    for x, (nom, f) in zip((0, 2.9, 5.8), UNE_MOLE):"),
 ("        s += sphere(-0.9 + 1.9 * k, -1.55, 0.14, el)\n        s += f\"\\\\node[leg,anchor=west] at ({-0.72 + 1.9 * k:.2f},-1.55) {{atome {el}}};\\n\"",
  "        s += sphere(-0.9 + 2.2 * k, -1.55, 0.14, el)\n        s += f\"\\\\node[leg,anchor=west] at ({-0.72 + 2.2 * k:.2f},-1.55) {{atome {el}}};\\n\""),
]
for a, b in R:
    n = t.count(a)
    if n != 1:
        print("PROBLÈME", n, a[:60])
    t = t.replace(a, b)
p.write_text(t, encoding="utf-8")
print("fini")
