import pathlib
p = pathlib.Path(__file__).resolve().parent.parent / "figures" / "figures.py"
s = p.read_text(encoding="utf-8")
R = [
 ('NIV7 = [(40, "bibliothèque"), (70, "rue animée"), (80, "cantine bruyante"), (90, "tondeuse à gazon"), (105, "concert"), (120, "sirène, de près")]',
  'NIV7 = [(40, "bibliothèque"), (70, "rue animée"), (80, "cantine bruyante"), (91, "tondeuse à gazon"), (106, "concert"), (120, "sirène, de près")]'),
 ('FIGURES["ex6_cor"] = ex6(cor=True)\n',
  'FIGURES["ex6_cor"] = ex6(cor=True)\n\n\n'
  'def timbres6():\n'
  '    c, nx, ny = 0.7, 6, 4\n'
  '    T_div = 1000 / F6["A"] / BASE6\n'
  '    s = "\\\\begin{tikzpicture}\\n"\n'
  '    s += ecran(0, 0, nx, ny, c, [(periodique("flute", T_div, 1.5, 0.2), "signal"), (periodique("violon", T_div, 1.5, 0.2), "signal2")])\n'
  '    s += cote_haut(0, 0, nx, ny, c, 0.2, 0.2 + T_div, "même période $T$")\n'
  '    s += lab(0, -0.12, "bleu : A (flûte) ; orange : B (violon)\\\\\\\\même période, formes différentes", "legG", "north west")\n'
  '    return s + "\\\\end{tikzpicture}"\n\n\n'
  'FIGURES["ex6_cor2"] = timbres6()\n'),
]
for a, b in R:
    assert s.count(a) == 1, a[:80]
    s = s.replace(a, b)
# frise de la chauve-souris : jusqu’à 60 ms, deuxième cri à 50 ms
i = s.index("def frise10():")
j = s.index('FIGURES["en10_chauvesouris"]')
s = s[:i] + '''PERIODE_CRIS10 = 50e-3                      # s entre deux cris


def frise10():
    s = "\\\\begin{tikzpicture}\\n"
    k = 0.12                                   # cm par ms
    s += f"\\\\draw[otInk!70,line width=0.8pt,-{{Stealth[length=2mm]}}] (0,0) -- ({60 * k + 0.3:.2f},0);\\n"
    for t in range(0, 61, 10):
        s += f"\\\\draw[otInk!70,line width=0.5pt] ({t * k:.2f},0) -- ({t * k:.2f},-0.1);\\n" + lab(t * k, -0.12, f"${t}$", "legG", "north")
    s += lab(60 * k + 0.3, -0.12, "$t$ (ms)", "leg", "north west")
    for t0, txt in ((0, "cri"), (PERIODE_CRIS10 * 1000, "cri suivant")):
        s += f"\\\\fill[otNavy] ({t0 * k:.3f},0.1) rectangle ({(t0 + 1.5) * k:.3f},0.6);\\n" + lab(t0 * k, 0.65, txt, "legN", "south")
    s += f"\\\\fill[otGreenDark] ({DT10 * 1000 * k:.3f},0.1) rectangle ({(DT10 * 1000 + 1.5) * k:.3f},0.4);\\n" + lab(DT10 * 1000 * k + 0.2, 0.65, "écho", "legV", "south west")
    s += f"\\\\draw[cote] (0,-0.75) -- ({DT10 * 1000 * k:.3f},-0.75);\\n" + lab(DT10 * 1000 * k + 0.1, -0.75, f"$\\\\Delta t = {DT10 * 1000:.0f}$ ms (aller et retour)", "leg", "west")
    return s + "\\\\end{tikzpicture}"


''' + s[j:]
p.write_text(s, encoding="utf-8")
print("ok")
