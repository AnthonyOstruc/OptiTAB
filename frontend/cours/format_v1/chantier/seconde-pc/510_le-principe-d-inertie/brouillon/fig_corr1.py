import pathlib
p = pathlib.Path(__file__).resolve().parent.parent / "figures" / "figures.py"
s = p.read_text(encoding="utf-8")
R = [
 ('s += lab(P2[0][0] + 0.2, P2[0][1] + 0.25, f"$\\\\vec{{v}}$ : ${fr(V_PAL2, 2)}$ m/s", "leg", "south west")',
  's += lab(-0.3, 1.05, f"vecteurs vitesse : ${fr(V_PAL2, 2)}$ m/s chacun", "leg", "west")'),
 ('ETOILES3 = [(-0.6, 1.4), (0.9, -1.2), (2.6, 1.6), (4.3, -1.35), (5.6, 1.3), (7.1, -1.0), (7.4, 1.55)]',
  'ETOILES3 = [(-0.5, 1.4), (0.9, -1.2), (2.6, 1.6), (4.3, -1.35), (5.4, 1.45), (6.6, -1.0), (6.9, 1.5)]'),
 ('s += "\\\\draw[traj] (-0.9,0) -- (7.6,0);\\n" + sonde(1.2, 0)', 's += "\\\\draw[traj] (-0.6,0) -- (7.1,0);\\n" + sonde(1.2, 0)'),
 ('s += "\\\\draw[traj] (-0.9,0) -- (7.6,0);\\n"\n    for i in range(5):', 's += "\\\\draw[traj] (-0.6,0) -- (7.1,0);\\n"\n    for i in range(5):'),
 ('"positions à intervalles de temps égaux : même écart, même vecteur vitesse", "legG", "west")',
  '"positions à intervalles de temps égaux :\\\\\\\\même écart, même vecteur vitesse", "legG", "west")'),
 ('s += pt(0, 0) + lab(-0.1, 0.12, "A", "leg", "south east")', 's += pt(0, 0) + lab(0.1, 0, "A", "leg", "west")'),
 ('"\\\\draw[otInk!30,line width=0.4pt,dash pattern=on 2pt off 2pt] (0,0) -- (1.35,0);\\n"', '"\\\\draw[otInk!30,line width=0.4pt,dash pattern=on 2pt off 2pt] (0.45,0) -- (1.35,0);\\n"'),
 ('s += lab(-0.6, 0.55, "vecteurs vitesse reportés à partir d’une même ligne (m/s)", "legG", "south west")',
  's += lab(-0.6, 0.55, "vecteurs vitesse (m/s), reportés\\\\\\\\à partir d’une même ligne", "legG", "south west")'),
 ('"vert : vitesse constante (B, D) ; orange : vitesse qui varie (A, C)", "legG", "north west")',
  '"vert : vitesse constante (B, D)\\\\\\\\orange : vitesse qui varie (A, C)", "legG", "north west")'),
 ('s += lab(x, -1.95, f"phase {k + 1}', 's += lab(x, -2.3, f"phase {k + 1}'),
 ('s += lab(-1.6, -2.8, f"$P = {milliers', 's += lab(-1.6, -3.2, f"$P = {milliers'),
 ('\\\\clip (-4.6,-4.8) rectangle (4.6,', '\\\\clip (-4.3,-4.8) rectangle (4.4,'),
 ('s += lab(bx + LS * nx / 2 - 0.1, by + LS * ny / 2, "$\\\\sum\\\\vec{F}$", "legP", "east")',
  's += lab(bx + 0.2, by + LS * ny * 0.7, "$\\\\sum\\\\vec{F}$", "legP", "west")'),
 ('s += lab(-1.6, -1.2, "sur le verglas', 's += lab(-0.2, -1.3, "sur le verglas'),
 ('s += etiquettes(P_, nomsM(7), sauf=(0,)) + lab(0.08, 0.1, "M$_0$", "leg", "south west")',
  's += etiquettes(P_, nomsM(7), sauf=(0, 4) if forces else (0,)) + lab(0.1, -0.08, "M$_0$", "leg", "north west")\n    if forces:\n        s += lab(P_[4][0], P_[4][1] + 0.12, "M$_4$", "leg", "south")'),
 ('"forces horizontales (modèle du point G) : $1$ cm pour $250$ N", "legN", "north west")',
  '"forces horizontales (modèle du point G)\\\\\\\\$1$ cm pour $250$ N", "legN", "north west")'),
]
for a, b in R:
    assert s.count(a) == 1, a
    s = s.replace(a, b)
p.write_text(s, encoding="utf-8")
print("ok")
