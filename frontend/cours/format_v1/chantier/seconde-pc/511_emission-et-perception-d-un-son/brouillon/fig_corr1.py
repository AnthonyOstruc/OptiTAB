import pathlib
p = pathlib.Path(__file__).resolve().parent.parent / "figures" / "figures.py"
s = p.read_text(encoding="utf-8")
R = [
 # axe des fréquences : plus étroit, rangées d’étiquettes choisies, « infrasons » à gauche du repère 20 Hz
 ("K_DEC = 1.15                                # cm par facteur 10", "K_DEC = 1.0                                 # cm par facteur 10"),
 ('        s += lab(x20 / 2, 0.225, "infra-\\\\\\\\sons", "leg", "center") if False else lab(x20 / 2, 0.5, "infrasons", "legB", "south")\n',
  '        s += lab(x20 - 0.1, 0.5, "infrasons", "legB", "south east")\n'),
 ("    for k, (f, nom) in enumerate(sources):\n        y = -0.95 - 0.5 * (k % 2)\n",
  "    for k, (f, nom, rang) in enumerate(sources):\n        y = -0.95 - 0.5 * rang\n"),
 ('"échelle non proportionnelle : chaque graduation multiplie la fréquence par $10$", "legG", "north west")',
  '"échelle non proportionnelle :\\\\\\\\chaque graduation multiplie la fréquence par $10$", "legG", "north west")'),
 ('SOURCES_C = [(15, "éléphant"), (200, "voix"), (3000, "sifflet"), (5e4, "chauve-souris"), (3e6, "échographie")]',
  'SOURCES_C = [(15, "éléphant", 0), (200, "voix", 1), (3000, "sifflet", 0), (5e4, "chauve-souris", 1), (3e6, "échographie", 0)]'),
 ('SOURCES3 = [(10, "houle"), (440, "diapason"), (1.5e4, "moustique"), (2.5e4, "sifflet à chien"), (2e6, "échographie")]',
  'SOURCES3 = [(5, "séisme", 0), (440, "diapason", 0), (2.5e4, "sifflet à chien", 0), (2e6, "échographie", 0)]'),
 # échelle des niveaux
 ('(135, "avion au décollage, à $50$ m")', '(135, "avion, à $50$ m")'),
 # cloche : boîte de la pompe plus large
 ("(1.7,-1.4) rectangle (2.7,-0.6)", "(1.5,-1.4) rectangle (2.9,-0.6)"),
 # diapason : légendes plus étroites
 ('"amplitude :\\\\\\\\$3$ div", "leg", "west")', '"amplitude\\\\\\\\$3$ div", "leg", "west")'),
 ('"pointillés : $440$ Hz ; orange : $880$ Hz, période deux fois plus courte", "legO", "north west")',
  '"pointillés : $440$ Hz ; orange : $880$ Hz,\\\\\\\\période deux fois plus courte", "legO", "north west")'),
 # ouïe selon l’âge : noms à gauche, limite dans la barre
 ('        s += lab(xf(fmax) + 0.1, y + 0.2, f"{txt} : jusqu’à ${fmax / 1000:.0f}$ kHz", "leg", "west")',
  '        s += lab(x20 - 0.1, y + 0.2, txt, "leg", "east") + lab(xf(fmax) - 0.08, y + 0.2, f"jusqu’à ${fmax / 1000:.0f}$ kHz", "legV", "east")'),
 # vitesse du son : boîte de l’interface plus large
 ('"\\\\filldraw[fill=otNavy!10,draw=otNavy!70,line width=0.6pt,rounded corners=3pt] (5.6,-0.4) rectangle (6.9,0.15);\\n" + lab(6.25, -0.125, "interface", "legN", "center")',
  '"\\\\filldraw[fill=otNavy!10,draw=otNavy!70,line width=0.6pt,rounded corners=3pt] (5.6,-0.45) rectangle (7.3,0.2);\\n" + lab(6.45, -0.125, "interface", "legN", "center")'),
 # orage : texte plus haut, frise plus étroite
 ('lab(2.7, 1.3, "éclair vu, puis tonnerre\\\\\\\\entendu $6{,}0$ s plus tard", "legN", "west")',
  'lab(2.4, 2.05, "éclair vu, puis tonnerre\\\\\\\\entendu $6{,}0$ s plus tard", "legN", "west")'),
 ("    k = 1.1                                   # cm par seconde", "    k = 0.95                                  # cm par seconde"),
 ('lab(0, -0.75, f"le son parcourt $d = {fr(V_AIR, 0)} \\\\times {fr(DT5)} \\\\approx {fr(D5 / 1000)}$ km pendant ces $6{{,}}0$ s", "legN", "north west")',
  'lab(0, -0.75, f"distance parcourue par le son : $d = {fr(V_AIR, 0)} \\\\times {fr(DT5)} \\\\approx {fr(D5 / 1000)}$ km", "legN", "north west")'),
 # sonar : étiquette sous les poissons
 ('lab(2.75, -1.45, "banc de poissons", "legG", "south")', 'lab(2.75, -1.5, "banc de poissons", "legG", "north")'),
 # clavier et périodes
 ('    s += lab(7 * w + 0.2, h / 2, "en orange :\\\\\\\\notes jouées\\\\\\\\par le programme", "legO", "west")',
  '    s += lab(0, -0.6, "en orange : notes jouées par le programme", "legO", "north west")'),
 ("    k = 1.4                                    # cm par ms", "    k = 1.2                                    # cm par ms"),
 # caisse de résonance : écrans plus petits, légendes sur deux lignes
 ("    c, nx, ny = 0.45, 10, 6\n    for k, (caisse, A, titre)", "    c, nx, ny = 0.38, 10, 6\n    for k, (caisse, A, titre)"),
 ('f"même période ; amplitude : ${fr(A11_SEUL)}$ div sans caisse, ${fr(A11_CAISSE)}$ div avec la caisse", "legP", "north west")',
  'f"même période ; amplitude : ${fr(A11_SEUL)}$ div sans caisse,\\\\\\\\${fr(A11_CAISSE)}$ div avec la caisse", "legP", "north west")'),
 ('    s += lab(0, -1.3 if cor else -0.75, f"pour les deux : $1$ div $= {fr(BASE11, 0)}$ ms horizontalement, ${fr(SENS11)}$ V verticalement", "legG", "north west")',
  '    s += lab(0, -1.6 if cor else -0.75, f"pour les deux : $1$ div $= {fr(BASE11, 0)}$ ms horizontalement,\\\\\\\\${fr(SENS11)}$ V verticalement", "legG", "north west")'),
]
for a, b in R:
    assert s.count(a) == 1, a
    s = s.replace(a, b)
p.write_text(s, encoding="utf-8")
print("ok")
