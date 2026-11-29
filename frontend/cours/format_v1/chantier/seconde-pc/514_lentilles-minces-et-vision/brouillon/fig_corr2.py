import pathlib
p = pathlib.Path(__file__).resolve().parent.parent / "figures" / "figures.py"
s = p.read_text(encoding="utf-8")
R = [
 # A : étiquette à gauche du pied de l’objet
 ('''            s += lab(xa, -0.12, "A", "leg", "north") + lab(xa - 0.08, yb, "B", "leg", "east")''',
  '''            s += lab(xa - 0.04, -0.1, "A", "leg", "north east") + lab(xa - 0.08, yb, "B", "leg", "east")'''),
 # projecteur : rayon par le centre optique, image à l’échelle de ce rayon, écran plus haut
 ('''    s += "\\\\draw[otInk!70,line width=2.4pt] (6.2,-1.6) -- (6.2,1.6);\\n" + lab(6.2, 1.65, "écran", "legG", "south")''',
  '''    s += "\\\\draw[otInk!70,line width=2.4pt] (6.2,-1.95) -- (6.2,1.95);\\n" + lab(6.2, 2.0, "écran", "legG", "south")'''),
 ('''        s += "\\\\draw[objet] (-1.05,0) -- (-1.05,-0.3);\\n\\\\draw[image] (6.05,0) -- (6.05,1.45);\\n"
        s += "\\\\draw[ray] (-1.05,-0.3) -- (6.05,1.45);\\n"''',
  '''        y_img = 0.3 * 6.05 / 1.05
        s += f"\\\\draw[objet] (-1.05,0) -- (-1.05,-0.3);\\n\\\\draw[image] (6.05,0) -- (6.05,{y_img:.3f});\\n"
        s += f"\\\\draw[ray] (-1.05,-0.3) -- (6.05,{y_img:.3f});\\n"'''),
 ('''    s += "\\\\draw[cote] (-1.05,-1.95) -- (0,-1.95);\\n\\\\draw[cote] (0,-1.95) -- (6.2,-1.95);\\n"
    s += lab(-0.52, -2.03, "$10{,}5$ cm", "leg", "north") + lab(3.1, -2.03, "$2{,}10$ m", "leg", "north")''',
  '''    s += "\\\\draw[cote] (-1.05,-2.25) -- (0,-2.25);\\n\\\\draw[cote] (0,-2.25) -- (6.2,-2.25);\\n"
    s += lab(-0.52, -2.33, "$10{,}5$ cm", "leg", "north") + lab(3.1, -2.33, "$2{,}10$ m", "leg", "north")'''),
 ('''    s += lab(-2.2, -2.5, "distances et tailles non respectées", "legG", "north west")
    return s + "\\\\end{tikzpicture}"


FIGURES["en6_projecteur"]''',
  '''    s += lab(-2.2, -2.8, "distances et tailles non respectées", "legG", "north west")
    return s + "\\\\end{tikzpicture}"


FIGURES["en6_projecteur"]'''),
 # œil et arbre : rayon par le centre optique
 ('''        s += "\\\\draw[ray] (-4.3,1.6) -- (1.9,-0.236);\\n\\\\draw[image] (1.75,0) -- (1.75,-0.236);\\n"
        s += lab(1.65, -0.45, "image renversée", "legP", "north east")''',
  '''        y_r = -1.6 * (1.9 - 0.15) / (0.15 + 4.3)
        s += f"\\\\draw[ray] (-4.3,1.6) -- (1.9,{y_r:.3f});\\n\\\\draw[image] (1.75,0) -- (1.75,{y_r * 1.6 / 1.75:.3f});\\n"
        s += lab(2.0, -0.45, "image\\\\\\\\renversée", "legP", "west")'''),
 # appareil photo : rayon par le centre de l’objectif
 ('''        s += "\\\\draw[ray] (-4.1,1.3) -- (2.45,-0.48);\\n\\\\draw[image] (2.3,0) -- (2.3,-0.48);\\n"''',
  '''        y_r = -1.3 * (2.45 - 0.6) / (0.6 + 4.1)
        s += f"\\\\draw[ray] (-4.1,1.3) -- (2.45,{y_r:.3f});\\n\\\\draw[image] (2.38,0) -- (2.38,{y_r * 1.78 / 1.85:.3f});\\n"'''),
 # smartphone : objectif plus loin du capteur, rayon par le centre
 ('''    s += lentille(0.45, 1.75) + "\\\\draw[otInk!85,line width=2.0pt] (2.25,-0.45) -- (2.25,0.45);\\n"''',
  '''    s += lentille(0.45, 1.75) + "\\\\draw[otInk!85,line width=2.0pt] (2.3,-0.45) -- (2.3,0.45);\\n"'''),
 ('''        s += "\\\\draw[ray] (-4.0,1.4) -- (2.25,-0.33);\\n\\\\draw[image] (2.17,0) -- (2.17,-0.33);\\n"''',
  '''        y_r = -1.4 * (2.3 - 1.75) / (1.75 + 4.0)
        s += f"\\\\draw[ray] (-4.0,1.4) -- (2.3,{y_r:.3f});\\n\\\\draw[image] (2.22,0) -- (2.22,{y_r * 0.47 / 0.55:.3f});\\n"'''),
 # capteur : légendes alignées
 ('''        s += lab(x0 + w * k / 2, -0.45 if h_img > hh else -0.1, titre, "legN", "north")''',
  '''        s += lab(x0 + w * k / 2, -0.45, titre, "legN", "north")'''),
 # exercice 9 : objets de 4,0 cm
 ("AB9 = 2.0", "AB9 = 4.0"),
]
for a, b in R:
    assert s.count(a) == 1, a[:90]
    s = s.replace(a, b)
p.write_text(s, encoding="utf-8")
print("ok")
