import pathlib

f = pathlib.Path(__file__).resolve().parent.parent / "figures" / "figures.py"
s = f.read_text(encoding="utf-8")


def R(a, b):
    global s
    assert s.count(a) == 1, a
    s = s.replace(a, b)


# ordre : cartes un peu plus larges et signes plus serrés
R('''        cx = x + k * (w + 0.62) + w / 2''', '''        cx = x + k * (w + 0.5) + w / 2''')
R('''            o += t(cx + w / 2 + 0.31, y, f"${signe}$", "moy,text=colC!80!black")''',
  '''            o += t(cx + w / 2 + 0.25, y, f"${signe}$", "moy,text=colC!80!black")''')
s = s.replace(', w=1.3)', ', w=1.38)').replace(', w=1.3, vert=', ', w=1.38, vert=')
# intercaler : entre 497 et 502
R('''bande(["497", "498", "499", "500", "501", "502", "503"], 0, 0, w=1.2, ecart=0.1, trouves=(1, 2, 3, 4, 5))
                               + t(0, -0.85, "les nombres entre 497 et 503", "aG", "north west"))''',
  '''bande(["497", "498", "499", "500", "501", "502"], 0, 0, w=1.35, ecart=0.1, trouves=(1, 2, 3, 4))
                               + t(0, -0.85, "les nombres entre 497 et 502", "aG", "north west"))''')
# exercice 1 : pas d’étiquette 410 (trop près de 400)
R('L1 = dict(unite=0.62, etiquettes=[400, 410, 500])', 'L1 = dict(unite=0.62, etiquettes=[400, 500])')
R('FIGURES["ex1_q1"] = tikz(ligne(400, 500, 10, unite=0.62, etiquettes=[400, 410, 500], trouves=[420, 450, 480],',
  'FIGURES["ex1_q1"] = tikz(ligne(400, 500, 10, unite=0.62, etiquettes=[400, 500], trouves=[420, 450, 480],')
# exercice 6 : zoom de 500 à 1 000 pour les sauts, sans la lettre A au-dessus
R('''FIGURES["ex6_q3"] = tikz(ligne(0, 1000, 100, unite=0.62, etiquettes=[0, 1000], trouves=[800], points={600: "A"},
                               sauts=[(600, 700, "+100"), (700, 800, "+100")]))''',
  '''FIGURES["ex6_q3"] = tikz(ligne(500, 1000, 100, unite=1.3, etiquettes=[500, 600, 1000], trouves=[800], pastilles={600: "colC"},
                               sauts=[(600, 700, "+100"), (700, 800, "+100")]) + t(1.3, -1.05, "A", "aC", "north"))''')
R('''FIGURES["ex6_q4"] = tikz(ligne(0, 1000, 100, unite=0.62, etiquettes=[0, 1000], points={600: "A"},
                               sauts=[(600 + 100 * k, 700 + 100 * k, str(k + 1)) for k in range(4)]))''',
  '''FIGURES["ex6_q4"] = tikz(ligne(500, 1000, 100, unite=1.3, etiquettes=[500, 600, 1000], pastilles={600: "colC"},
                               sauts=[(600 + 100 * k, 700 + 100 * k, str(k + 1)) for k in range(4)]) + t(1.3, -1.05, "A", "aC", "north"))''')
# exercice 8 : ligne de 238 à 247, traits plus espacés
R('L8 = dict(unite=0.55, etiquettes=[240, 241, 242])', 'L8 = dict(unite=0.85, etiquettes=[240, 241, 242])')
R('FIGURES["en8"] = tikz(ligne(236, 250, 1, **L8))', 'FIGURES["en8"] = tikz(ligne(238, 247, 1, **L8))')
R('FIGURES["ex8_q2"] = tikz(ligne(236, 250, 1, trouves=[246], sauts=[(242, 246, "+4")], **L8))',
  'FIGURES["ex8_q2"] = tikz(ligne(238, 247, 1, trouves=[246], sauts=[(242, 246, "+4")], **L8))')
R('FIGURES["ex8_q3"] = tikz(ligne(236, 250, 1, trouves=[238], sauts=[(238, 242, "4")], **L8))',
  'FIGURES["ex8_q3"] = tikz(ligne(238, 247, 1, trouves=[238], sauts=[(238, 242, "4")], **L8))')
R('FIGURES["ex8_q5"] = tikz(ligne(236, 250, 1, unite=0.55, etiquettes=[238, 246],',
  'FIGURES["ex8_q5"] = tikz(ligne(238, 247, 1, unite=0.85, etiquettes=[238, 246],')
# exercice 10 : pas d’étiquette 960 à côté de la case 970
R('FIGURES["ex10_q2"] = tikz(ligne(940, 1000, 10, unite=1.0, etiquettes=[940, 960, 1000], trouves=[970],',
  'FIGURES["ex10_q2"] = tikz(ligne(940, 1000, 10, unite=1.0, etiquettes=[940, 1000], trouves=[970],')
f.write_text(s, encoding="utf-8")

c = pathlib.Path(__file__).resolve().parent.parent / "cours_373.txt"
t = c.read_text(encoding="utf-8")
a = "Entre 497 et 503, on peut placer 498, 499, 500, 501 et 502."
assert t.count(a) == 1
c.write_text(t.replace(a, "Entre 497 et 502, on peut placer 498, 499, 500 et 501."), encoding="utf-8")
p = pathlib.Path(__file__).resolve().parent.parent / "figures" / "plan.json"
u = p.read_text(encoding="utf-8")
a = '"c_intercaler": "Entre 497 et 503 : 498, 499, 500, 501, 502"'
assert u.count(a) == 1
p.write_text(u.replace(a, '"c_intercaler": "Entre 497 et 502 : 498, 499, 500, 501"'), encoding="utf-8")
print("ok")
