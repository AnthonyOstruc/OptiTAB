import pathlib
p = pathlib.Path(__file__).resolve().parent.parent / "figures" / "figures.py"
s = p.read_text(encoding="utf-8")
R = [
 # c_chute : titre des vecteurs vitesse plus haut
 ('s += lab(1.25, 0.35, "vecteurs vitesse (m/s)", "legG", "south west")',
  's += lab(1.25, 0.62, "vecteurs vitesse (m/s)", "legG", "south west")'),
 # ex1_cor : légendes plus étroites
 ('"(a) $\\\\vec{P} + \\\\vec{R} = \\\\vec{0}$\\\\\\\\compensées :\\\\\\\\immobile"',
  '"(a) $\\\\vec{P} + \\\\vec{R} = \\\\vec{0}$\\\\\\\\livre\\\\\\\\immobile"'),
 ('"(b) $\\\\vec{P} + \\\\vec{F} = \\\\vec{0}$\\\\\\\\compensées : vitesse\\\\\\\\constante"',
  '"(b) $\\\\vec{P} + \\\\vec{F} = \\\\vec{0}$\\\\\\\\vitesse\\\\\\\\constante"'),
 # ex3_cor : étoiles loin du texte
 ('    for x, y in ETOILES3[:4] + ETOILES3[5:]:\n        s += etoile(x, y)\n    s += "\\\\draw[traj] (-0.6,0) -- (7.1,0);\\n"\n    for i in range(5):',
  '    for x, y in [(2.9, 1.35), (5.6, 1.2), (6.9, 0.75), (6.6, -1.05)]:\n        s += etoile(x, y)\n    s += "\\\\draw[traj] (-0.6,0) -- (7.1,0);\\n"\n    for i in range(5):'),
 # ex3_cor2 : modèle du point matériel
 ('    s = "\\\\begin{tikzpicture}\\n" + sonde(0, 0)\n    LF = F_SONDE3 / ECH_F3\n    s += "\\\\draw[vit] (0.3,0) -- (2.3,0);\\n"',
  '    s = "\\\\begin{tikzpicture}\\n" + lab(0, 0.15, "sonde (point G)", "legN", "south")\n    LF = F_SONDE3 / ECH_F3\n    s += "\\\\draw[vit] (0,0) -- (2.3,0);\\n"'),
 ('lab(1.3, 0.08, "$\\\\vec{v}$ (hors échelle)", "leg", "south")',
  'lab(1.4, -0.08, "$\\\\vec{v}$ (hors échelle)", "leg", "north")'),
 ('s += lab(-LF / 2 - 0.6, -0.12, f"$\\\\vec{{F}}$ : ${F_SONDE3}$ N", "legM", "north")',
  's += lab(-LF / 2, -0.08, f"$\\\\vec{{F}}$ : ${F_SONDE3}$ N", "legM", "north")'),
 # en4_peniche : A sous la proue, échelle plus bas
 ('s += pt(0, 0) + lab(0.1, 0, "A", "leg", "west")', 's += pt(0, 0) + lab(0.05, -0.2, "A", "leg", "north")'),
 ('"\\\\draw[otInk!30,line width=0.4pt,dash pattern=on 2pt off 2pt] (0.45,0) -- (1.35,0);\\n"', '"\\\\draw[otInk!30,line width=0.4pt,dash pattern=on 2pt off 2pt] (0.1,0) -- (1.35,0);\\n"'),
 ('s += echelle(-3.2, -1.35, "$1$ cm pour $1{,}0 \\\\times 10^4$ N")', 's += echelle(-3.2, -1.95, "$1$ cm pour $1{,}0 \\\\times 10^4$ N")'),
 ('s += echelle(-0.6, -1.5, "$1$ cm pour $1{,}0 \\\\times 10^4$ N")', 's += echelle(-0.6, -1.85, "$1$ cm pour $1{,}0 \\\\times 10^4$ N")'),
 # ex8_cor : numéros seuls
 ('f"phase {nom}" if nom == "2" else nom', 'nom'),
 # ex10_cor : échelle sous la construction
 ('s += lab(-4.4, -4.6, f"$1$ cm pour ${fr(ECH_V10)}$ m/s', 's += lab(-4.2, -5.15, f"$1$ cm pour ${fr(ECH_V10)}$ m/s'),
 # ex11_cor3 : valeur du poids lunaire sous la flèche
 ('s += lab(bx + 0.1, by - L + 0.25, f"$\\\\vec{{P}}_{{\\\\mathrm{{L}}}}$ : ${fr(M_BALLE11 * G_L11, 2)}$ N", "legR")',
  's += lab(bx, by - L - 0.1, f"$\\\\vec{{P}}_{{\\\\mathrm{{L}}}}$ : ${fr(M_BALLE11 * G_L11, 2)}$ N", "legR", "north")'),
 # ex12_cor : pas de cadre autour du point G
 ('    s += f"\\\\draw[otInk!25,line width=0.5pt,rounded corners=2pt] (-1.2,{y0 - 0.3:.2f}) rectangle (1.2,{y0 + 0.3:.2f});\\n"\n', ''),
]
for a, b in R:
    assert s.count(a) == 1, a
    s = s.replace(a, b)
p.write_text(s, encoding="utf-8")
print("ok")
