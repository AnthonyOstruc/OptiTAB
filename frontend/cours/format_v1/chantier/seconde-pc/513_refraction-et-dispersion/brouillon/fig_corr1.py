import pathlib
p = pathlib.Path(__file__).resolve().parent.parent / "figures" / "figures.py"
s = p.read_text(encoding="utf-8")
R = [
 # étiquettes d’angles : symboles dans les arcs, valeurs dans une légende
 ('''    if angles and incident:
        t = f"{noms_angles[0]} = ${fr(i1, 0)}°$" if valeurs else noms_angles[0]
        s += angle_arc(90, 90 + i1, 0.8, t, rl=1.25)
        if reflechi:
            s += angle_arc(90 - i1, 90, 0.65, f"{noms_angles[1]} = ${fr(i1, 0)}°$" if valeurs else noms_angles[1], rl=1.1)
        if refracte and i2 is not None:
            s += angle_arc(270, 270 + i2, 0.8, f"{noms_angles[2]} = ${fr(i2, 1)}°$" if valeurs else noms_angles[2], rl=1.3)
''',
  '''    if angles and incident:
        s += angle_arc(90, 90 + i1, 0.8, noms_angles[0], rl=1.15)
        lignes = [f"{noms_angles[0]} $= {fr(i1, 0)}°$"]
        if reflechi:
            s += angle_arc(90 - i1, 90, 0.65, noms_angles[1], rl=1.0)
            lignes.append(f"{noms_angles[1]} $= {fr(i1, 0)}°$")
        if refracte and i2 is not None:
            s += angle_arc(270, 270 + i2, 0.8, noms_angles[2], rl=1.15)
            lignes.append(f"{noms_angles[2]} $= {fr(i2, 1)}°$")
        if valeurs:
            s += lab(-3.1, -0.2, "\\\\\\\\".join(lignes), "legR", "north west")
'''),
 # cours : noms des rayons au bout des rayons
 ('''    s += lab(-2.2, 2.25, "rayon\\\\\\\\incident", "legR", "north") + lab(2.3, 1.25, "rayon\\\\\\\\réfléchi", "legR", "west") if False else ""
    s += lab(-2.0, 1.95, "incident", "legR", "south east") + lab(1.85, 1.75, "réfléchi", "legR", "south west") + lab(1.6, -1.95, "réfracté", "legR", "west")
    s += lab(0.08, 2.3, "normale", "legG", "north west") + lab(-0.08, 0.08, "I", "leg", "south east")''',
  '''    a, b = radians(I1_C), radians(I2_C)
    s += lab(-2.6 * sin(a) - 0.08, 2.6 * cos(a), "incident", "legR", "east") + lab(2.08 * sin(a) + 0.1, 2.08 * cos(a), "réfléchi", "legR", "west")
    s += lab(2.6 * sin(b) + 0.1, -2.6 * cos(b), "réfracté", "legR", "west")
    s += lab(-0.08, 2.3, "normale", "legG", "north east") + lab(-0.08, 0.08, "I", "leg", "south east")'''),
 # droite : texte de pente dans la légende du bas
 ('''    s = "\\\\begin{tikzpicture}\\n" + droite(pts, N_EAU, titre_droite="pente $\\\\approx 0{,}75$")
    s += lab(-0.6, -1.0, "air vers eau : les points sont alignés sur une droite passant par l’origine", "legG", "north west")''',
  '''    s = "\\\\begin{tikzpicture}\\n" + droite(pts, N_EAU)
    s += lab(-0.6, -1.0, "air vers eau : points alignés sur une droite\\\\\\\\passant par l’origine, de pente $\\\\approx 0{,}75$", "legG", "north west")'''),
 ('''    s = "\\\\begin{tikzpicture}\\n" + droite(pts, N_PLEXI, titre_droite="pente $\\\\approx 0{,}67$")
    s += lab(-0.6, -1.0, "droite passant par l’origine : $\\\\sin i_2 = 0{,}67 \\\\sin i_1$", "legG", "north west")''',
  '''    s = "\\\\begin{tikzpicture}\\n" + droite(pts, N_PLEXI)
    s += lab(-0.6, -1.0, "droite passant par l’origine :\\\\\\\\$\\\\sin i_2 = 0{,}67 \\\\sin i_1$", "legG", "north west")'''),
 # miroir : « normale » à gauche
 ('''    s += "\\\\draw[normale] (0,0) -- (0,2.4);\\n" + lab(0.08, 2.35, "normale", "legG", "north west")''',
  '''    s += "\\\\draw[normale] (0,0) -- (0,2.4);\\n" + lab(-0.08, 2.35, "normale", "legG", "north east")'''),
 # périscope : étiquettes hors du tube
 ('''    s += lab(0.6, 3.0, "miroir à $45°$", "legG", "west") + lab(-0.6, 0.6, "miroir à $45°$", "legG", "east")
    s += lab(0.15, 2.0, "chaque miroir\\\\\\\\dévie la lumière\\\\\\\\de $90°$", "legP", "west")''',
  '''    s += lab(0.65, 3.6, "miroir à $45°$", "legG", "west") + lab(-0.65, 0.4, "miroir à $45°$", "legG", "east")
    s += lab(0.65, 2.0, "chaque miroir\\\\\\\\dévie la lumière\\\\\\\\de $90°$", "legP", "west")'''),
 # vocabulaire : bloc des noms dans le verre, valeurs dans ce bloc
 ('''    s = "\\\\begin{tikzpicture}\\n" + dioptre(N_AIR, N_VERRE, I1_2, "air", "verre", fond2="otInk!10", angles=cor,
                                           noms_angles=("$i_1$", "$r$", "$i_2$"), valeurs=cor)''',
  '''    s = "\\\\begin{tikzpicture}\\n" + dioptre(N_AIR, N_VERRE, I1_2, "air", "verre", fond2="otInk!10", angles=cor,
                                           noms_angles=("$i_1$", "$r$", "$i_2$"), valeurs=False)'''),
 ('''        s += lab(-3.1, 1.0, "1 : incident\\\\\\\\2 : réfléchi\\\\\\\\3 : réfracté\\\\\\\\4 : normale", "legP", "west")''',
  '''        s += lab(-3.1, -0.2, f"1 : incident ; 2 : réfléchi\\\\\\\\3 : réfracté ; 4 : normale\\\\\\\\$i_1 = r = {I1_2}°$ ; $i_2 = {fr(I2_2)}°$", "legP", "north west")'''),
 # plexiglas : valeur de n plus bas
 ('''        s += lab(-3.1, -1.2, f"$n_2''', '''        s += lab(-3.1, -1.45, f"$n_2'''),
 # eau vers air : symboles dans les arcs, valeurs en légende
 ('''    s += angle_arc(90, 90 + I1_6, 0.8, f"$i_1 = {I1_6}°$", rl=1.35)''',
  '''    s += angle_arc(90, 90 + I1_6, 0.8, "$i_1$", rl=1.15)'''),
 ('''        s += angle_arc(270, 270 + I2_6, 0.8, f"$i_2 = {fr(I2_6)}°$", rl=1.45)
        s += lab(-3.1, -1.6, "le rayon s’écarte\\\\\\\\de la normale", "legP", "west")''',
  '''        s += angle_arc(270, 270 + I2_6, 0.8, "$i_2$", rl=1.15)
        s += lab(-3.1, -0.2, f"$i_1 = {I1_6}°$\\\\\\\\$i_2 = {fr(I2_6)}°$", "legR", "north west")
        s += lab(-3.1, -1.25, "le rayon s’écarte\\\\\\\\de la normale", "legP", "north west")'''),
 # demi-cylindre : étiquette hors du disque
 ('''lab(1.6, -0.75, "demi-cylindre\\\\\\\\de plexiglas", "legG", "west")''', '''lab(2.15, -0.9, "demi-cylindre\\\\\\\\de plexiglas", "legG", "west")'''),
 # goutte : texte sous le rayon incident
 ('''    s += lab(e[0] - 2.6, e[1] + 0.1, "lumière du Soleil", "leg", "south west")''',
  '''    s += lab(e[0] - 2.6, e[1] - 0.1, "lumière du Soleil", "leg", "north west")'''),
]
for a, b in R:
    assert s.count(a) == 1, a[:100]
    s = s.replace(a, b)
p.write_text(s, encoding="utf-8")
print("ok")
