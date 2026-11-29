import pathlib

base = pathlib.Path(__file__).resolve().parents[4]
p = base / "outils" / "album_ce1.py"
s = p.read_text(encoding="utf-8")


def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a)
    s = s.replace(a, b)


R('def frise(lettres, x=0.0, y=0.0, pas=0.82, numeros=None, surligne=(), groupes=0, vides=(), pale=()):',
  'def frise(lettres, x=0.0, y=0.0, pas=0.82, numeros=None, surligne=(), groupes=0, vides=(), pale=(), r=0.32):')
R('            o += jeton(cx, y, l, pale=(k in pale))', '            o += jeton(cx, y, l, r=r, pale=(k in pale))')
R('''def file_personnes(n_avant, n_apres, rang=None, x=0.0, y=0.0, pas=0.62, max_cote=4, legendes=True, sens=True):''',
  '''def file_personnes(n_avant, n_apres, rang=None, x=0.0, y=0.0, pas=0.62, max_cote=4, legendes=True, sens=True,
                   cotes=("devant", "derriere")):''')
R('''        o += bonhomme(xc, y) + t(xc, y - 0.2, "1er", "petit", "north")''',
  '''        o += bonhomme(xc, y) + t(xc, y - 0.2, "1\\\\textsuperscript{er}", "petit", "north")''')
R('''    if legendes and n_avant:''', '''    if legendes and n_avant and "devant" in cotes:''')
R('''    if legendes and n_apres:''', '''    if legendes and n_apres and "derriere" in cotes:''')
p.write_text(s, encoding="utf-8")

f = pathlib.Path(__file__).resolve().parent.parent / "figures" / "figures.py"
s = f.read_text(encoding="utf-8")
R('''    return bande([e(r) for r in range(debut, fin + 1)], 0, 0, w=w, ecart=0.1,
                 trouves=tuple(r - debut for r in vert), surligne=tuple(r - debut for r in orange))''',
  '''    return bande([e(r) for r in range(debut, fin + 1)], 0, 0, w=w, ecart=0.1,
                 trouves=tuple(r - debut for r in vert), surligne=tuple(r - debut for r in orange), police="a")''')
R('''FIGURES["en3"] = tikz(bande([e(1), e(2), e(3), "…", e(104), e(105)], 0, 0, w=1.3, ecart=0.1)''',
  '''FIGURES["en3"] = tikz(bande([e(1), e(2), e(3), "…", e(104), e(105)], 0, 0, w=1.3, ecart=0.1, police="a")''')
R('''.replace("circle (0.46)", "circle (0.36)"))''', '''.replace("circle (0.46)", "circle (0.33)"))''')
R('''FIGURES["c_loin"] = tikz(frise([lettre_au_rang("ABC", r) for r in range(1, 16)], numeros=1, groupes=3, surligne=(13,), pas=0.62)''',
  '''FIGURES["c_loin"] = tikz(frise([lettre_au_rang("ABC", r) for r in range(1, 16)], numeros=1, groupes=3, surligne=(13,), pas=0.62, r=0.24)''')
# doubler : on montre les sauts réels (+3, +6, +12…)
R('''FIGURES["c_double"] = tikz(bande(["3", "6", "12", "24", "48"], 0, 0, w=1.3, sauts="double"))''',
  '''FIGURES["c_double"] = None''')
R('''FIGURES["en6"] = suite(S6, "double", inconnues=(4, 5), w=1.2)
FIGURES["ex6_q1"] = suite(S6, "double", trouves=(4, 5), w=1.2)
FIGURES["ex6_q2"] = suite(S6[:4], "double", trouves=(0, 1, 2, 3), w=1.2)
FIGURES["ex6_q3"] = suite([32, 64, 128], "double", trouves=(2,), w=1.3)''',
  '''FIGURES["en6"] = suite_grandit(S6[:4] + [32, 64], inconnues=(4, 5), w=1.1)
FIGURES["ex6_q1"] = suite_grandit(S6, trouves=(4, 5), w=1.1)
FIGURES["ex6_q2"] = suite_grandit(S6[:4], trouves=(0, 1, 2, 3), w=1.2)
FIGURES["ex6_q3"] = suite_grandit([32, 64, 128], trouves=(2,), w=1.4)
FIGURES["c_double"] = suite_grandit([3, 6, 12, 24, 48], w=1.25)''')
R('''FIGURES["ex9_q1"] = tikz(file_personnes(36, 63, e(37), legendes=True).replace("36 devant", " "))
FIGURES["ex9_q2"] = tikz(file_personnes(36, 63, e(37), legendes=True).replace("63 derrière", " "))''',
  '''FIGURES["ex9_q1"] = tikz(file_personnes(36, 63, e(37), cotes=("derriere",)))
FIGURES["ex9_q2"] = tikz(file_personnes(36, 63, e(37), cotes=("devant",)))''')
f.write_text(s, encoding="utf-8")
print("ok")
