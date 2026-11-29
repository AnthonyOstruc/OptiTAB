import pathlib
p = pathlib.Path(__file__).resolve().parent.parent / "figures" / "figures.py"
s = p.read_text(encoding="utf-8")
R = [
 ('''def construction(f, OA, AB, k, h_lent=None, xmax_extra=0.8, rayons=(1, 2, 3), image=True, noms=True, objet=True,
                 couleurs=("ray", "ray2", "ray3")):''',
  '''def construction(f, OA, AB, k, h_lent=None, xmax_extra=0.8, rayons=(1, 2, 3), image=True, noms=True, objet=True,
                 couleurs=("ray", "ray2", "ray3"), foyers=True):'''),
 ('''    s = repere(xmin, xmax, f, k) + lentille(h)
    if objet:''', '''    s = repere(xmin, xmax, f, k, foyers=foyers) + lentille(h)
    if objet:'''),
 ('''    s, (OA2, A2B2) = construction(F10, OA10, AB10, K10, rayons=(1, 2, 3) if cor else (1,), image=True, xmax_extra=0.9)
    if not cor:
        s = s.replace("\\\\draw[otInk!80,line width=0.7pt] (-2.000,-0.08) -- (-2.000,0.08);\\n", "").replace("\\\\draw[otInk!80,line width=0.7pt] (2.000,-0.08) -- (2.000,0.08);\\n", "")
        s = s.replace("F$'$", "").replace("{F}", "{}")
''',
  '''    s, (OA2, A2B2) = construction(F10, OA10, AB10, K10, rayons=(1, 2, 3) if cor else (), image=True, xmax_extra=0.9, foyers=cor)
'''),
]
for a, b in R:
    assert s.count(a) == 1, a[:80]
    s = s.replace(a, b)
# fonction ex2 inutilisée
i = s.index("def ex2(cor=False):")
j = s.index('FIGURES["en2_foyers"]')
s = s[:i] + s[j:]
# restes « if False »
s = s.replace('''        s += lab(2.25, -0.55, "image\\\\\\\\renversée", "legP", "north east") if False else lab(2.7, -0.4, "image renversée", "legP", "west")''',
              '''        s += lab(2.7, -0.4, "image renversée", "legP", "west")''')
s = s.replace('''    s += lab((600 - lmin) * KX_P, KY_P + 0.12, "visible", "legG", "south") if False else ""\n''', "")
assert "if False" not in s, "reste un if False"
p.write_text(s, encoding="utf-8")
print("ok")
