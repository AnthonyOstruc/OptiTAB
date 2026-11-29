import pathlib
p = pathlib.Path(__file__).resolve().parent.parent / "figures" / "figures.py"
t = p.read_text(encoding="utf-8")
BS = "\\"
R = [
 ('d = {"south": (0, 0.08), "north": (0, -0.08), "east": (-0.1, 0), "west": (0.1, 0)}[ou]',
  'd = {"south": (0, 0.08), "north": (0, -0.08), "east": (-0.1, 0), "west": (0.1, 0), "south west": (0.08, 0.06)}[ou]'),
 ("{modélisé par le point G, le ballon suit une courbe simple ;" + BS * 4 + "on perd l’information sur sa rotation}",
  "{modélisé par son centre G, le ballon suit" + BS * 4 + "une courbe simple ; on perd l’information" + BS * 4 + "sur sa rotation}"),
 ("X0_ROUE = 2.4", "X0_ROUE = 2.0"),
 ("{point P de la roue}", "{point P}"),
 ("{référentiel du vélo :" + BS * 4 + "un cercle}", "{dans le" + BS * 4 + "référentiel" + BS * 4 + "du vélo :" + BS * 4 + "un cercle}"),
 ("{temps de passage (s), mesurés depuis le coup de pistolet}", "{temps de passage (s),\\\\\\\\mesurés depuis le coup de pistolet}".replace("\\\\\\\\", BS * 4)),
 ('s += pt(x, y, f"M$_{i}$", "east" if i else "south")', 's += pt(x, y, f"M$_{i}$", "south west")'),
 ("{référentiel géocentrique" + BS * 4 + "(vue depuis le pôle Nord)}", "{référentiel géocentrique" + BS * 4 + "(vu du pôle Nord)}"),
 ("(5.4,0) circle (0.35);" + BS + "n" + BS * 2 + "node[leg,anchor=north] at (5.4,-0.4) {Soleil}", "(4.6,0) circle (0.35);" + BS + "n" + BS * 2 + "node[leg,anchor=north] at (4.6,-0.4) {Soleil}"),
 ("(5.4,0) circle (1.9)", "(4.6,0) circle (1.6)"),
 ("(7.3,0) circle (0.18);" + BS + "n" + BS * 2 + "draw[vit] (7.3,0.2) -- (7.3,1.2)", "(6.2,0) circle (0.18);" + BS + "n" + BS * 2 + "draw[vit] (6.2,0.2) -- (6.2,1.2)"),
 ("at (7.35,-0.1) {Terre}", "at (6.3,-0.12) {Terre}"),
 ("at (5.4,-2.0) {référentiel héliocentrique", "at (4.6,-1.75) {référentiel héliocentrique"),
 ("node[legV,anchor=east] at (7.2,1.05) {$30$ km/s}", "node[legV,anchor=west] at (6.3,1.0) {$30$ km/s}"),
]
for a, b in R:
    n = t.count(a)
    if n != 1:
        print("PROBLÈME", n, a[:70])
        continue
    t = t.replace(a, b)
# étiquettes des vecteurs de l’exercice 6 : sous le vecteur, à droite de son extrémité (la corde est sous la courbe)
a = "s += code + f" + '"' + BS * 2 + "node[legR,anchor=west] at ({bout[0] + 0.05:.3f},{bout[1]:.3f}) {{$" + BS * 2 + "vec{{v}}_{i}$}};" + BS + 'n"'
b = "s += code + f" + '"' + BS * 2 + "node[legR,anchor=north west] at ({bout[0] + 0.02:.3f},{bout[1] - 0.1:.3f}) {{$" + BS * 2 + "vec{{v}}_{i}$}};" + BS + 'n"'
print("ex6 étiquettes :", t.count(a))
t = t.replace(a, b)
p.write_text(t, encoding="utf-8")
print("fini")
