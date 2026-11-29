import pathlib
p = pathlib.Path(__file__).resolve().parent.parent / "figures" / "figures.py"
s = p.read_text(encoding="utf-8")
R = [
 # titre de l’axe des longueurs d’onde décalé après « 800 »
 ('        s += lab(xl(l2) + 0.15, y - 0.12, "$\\\\lambda$ (nm)", "leg", "north west")',
  '        s += lab(xl(l2) + 0.38, y - 0.12, "$\\\\lambda$ (nm)", "leg", "north west")'),
 # noms des couleurs sur deux rangées
 ('    for (a, b, nom) in ((400, 450, "violet"), (450, 500, "bleu"), (500, 565, "vert"), (565, 590, "jaune"), (590, 625, "orange"), (625, 800, "rouge")):\n        s += lab(xl((a + b) / 2), 0.7, nom, "leg", "south")',
  '    for k, (a, b, nom) in enumerate(((400, 450, "violet"), (450, 500, "bleu"), (500, 565, "vert"), (565, 590, "jaune"), (590, 625, "orange"), (625, 800, "rouge"))):\n        s += lab(xl((a + b) / 2), 0.68 + 0.38 * (k % 2), nom, "leg", "south")'),
 # profils : note sous la légende
 ('    s += lab(4.2, -1.0, "bande colorée :\\\\\\\\domaine visible", "legG", "north west")',
  '    s += lab(0, -1.0 - 0.45 * len(noms), "bande colorée : domaine visible", "legG", "north west")'),
 ('FIGURES["c_corps_chaud"] = profils([3000, 4500, 6000], ["red!75!black", "otOrange!85!black", "otNavy"],\n                                   ["$3\\\\,000$ K (braise)", "$4\\\\,500$ K", "$6\\\\,000$ K (surface du Soleil)"])',
  'FIGURES["c_corps_chaud"] = profils([3000, 4500, 6000], ["red!75!black", "otOrange!85!black", "otNavy"],\n                                   ["$3\\\\,000$ K (braise)", "$4\\\\,500$ K", "$6\\\\,000$ K (surface du Soleil)"], norme_commune=False,\n                                   titre="intensité relative (maximum de chaque profil $= 1$)")'),
 # écran moins haut, paramétrable
 ('def ombre(xs, ys, xo, h_obj, xe, etendue=False, rayons=True, cotes=None):', 'def ombre(xs, ys, xo, h_obj, xe, etendue=False, rayons=True, h_ecran=2.2):'),
 ('    s += f"\\\\fill[otInk!8] ({xe:.3f},{ys - 2.2:.3f}) rectangle ({xe + 0.15:.3f},{ys + 2.2:.3f});\\n"',
  '    s += f"\\\\fill[otInk!8] ({xe:.3f},{ys - h_ecran:.3f}) rectangle ({xe + 0.15:.3f},{ys + h_ecran:.3f});\\n"'),
 # ombre et pénombre : zones corrigées (ombre = aucun point de la source visible)
 ('        o_b, o_h = b + (y1 - b) * kk, a + (y2 - a) * kk\n        p_b, p_h = a + (y1 - a) * kk, b + (y2 - b) * kk',
  '        o_b, o_h = a + (y1 - a) * kk, b + (y2 - b) * kk\n        p_b, p_h = b + (y1 - b) * kk, a + (y2 - a) * kk'),
 ('    o, (yb, yh) = ombre(0, 0, 2.0, 0.6, 6.0)\n', '    o, (yb, yh) = ombre(0, 0, 2.0, 0.6, 6.0, h_ecran=1.25)\n'),
 ('lab(6.1, 2.25, "écran", "legG", "south")', 'lab(6.1, 1.3, "écran", "legG", "south")'),
 ('    o, (yb, yh) = ombre(0, 0, xo, D1_OBJ / K1, D1_ECRAN / K1, rayons=cor)\n', '    o, (yb, yh) = ombre(0, 0, xo, D1_OBJ / K1, D1_ECRAN / K1, rayons=cor, h_ecran=1.7)\n'),
 ('lab(D1_ECRAN / K1 + 0.1, 2.25, "écran", "legG", "south")', 'lab(D1_ECRAN / K1 + 0.1, 1.75, "écran", "legG", "south")'),
 ('    o, (ob, oh, pb, ph) = ombre(0, 0, xo, D1_OBJ / K1, xe, etendue=True)\n', '    o, (ob, oh, pb, ph) = ombre(0, 0, xo, D1_OBJ / K1, xe, etendue=True, h_ecran=1.8)\n'),
 # Lune : nom à droite
 ('astre(7.3, 0, 0.1, "otInk!25", "Lune")', 'astre(7.3, 0, 0.1, "otInk!25", "")\n    s += lab(7.48, 0, "Lune", "legN", "west")'),
 # laser : cote plus bas
 ('        s += f"\\\\draw[cote] (0,-1.35) -- (7.0,-1.35);\\n" + lab(3.5, -1.43, "$d = 3{,}84 \\\\times 10^{8}$ m (centre à centre, ordre de grandeur)", "leg", "north")',
  '        s += f"\\\\draw[cote] (0,-1.55) -- (7.0,-1.55);\\n" + lab(3.5, -1.63, "$d \\\\approx 3{,}84 \\\\times 10^{8}$ m", "leg", "north")'),
 ('    s += lab(0, -1.9 if cor else -1.3, "tailles et distances non respectées", "legG", "north west")',
  '    s += lab(0, -2.15 if cor else -1.45, "tailles et distances non respectées", "legG", "north west")'),
 # nébuleuse : pas de date fixe
 ('    for an, x in ((680, 0.0), (2024, 7.0)):\n        s += f"\\\\draw[otInk!70,line width=0.5pt] ({x:.2f},0) -- ({x:.2f},-0.1);\\n" + lab(x, -0.12, f"an ${an}$", "legG", "north")',
  '    for txt, x in (("il y a $1\\\\,344$ ans", 0.0), ("aujourd’hui", 7.0)):\n        s += f"\\\\draw[otInk!70,line width=0.5pt] ({x:.2f},0) -- ({x:.2f},-0.1);\\n" + lab(x, -0.12, txt, "legG", "north")'),
]
for a, b in R:
    assert s.count(a) == 1, a[:90]
    s = s.replace(a, b)
p.write_text(s, encoding="utf-8")
print("ok")
