import pathlib
p = pathlib.Path(__file__).resolve().parent.parent / "figures" / "figures.py"
s = p.read_text(encoding="utf-8")
R = [
 # compressions plus visibles
 ("L_MOTIF, A_MOTIF = 2.4, 0.09", "L_MOTIF, A_MOTIF = 2.4, 0.11"),
 # graduations en puissances de 10 + titre de l’axe
 ('GRAD_F = [(1, "$1$ Hz"), (10, "$10$"), (100, "$100$"), (1e3, "$1$ kHz"), (1e4, "$10$ kHz"), (1e5, "$100$ k"), (1e6, "$1$ MHz"), (1e7, "$10$ M")]',
  'GRAD_F = [(1, "$1$"), (10, "$10$")] + [(10 ** k, f"$10^{k}$") for k in range(2, 8)]'),
 ("        s += f\"\\\\draw[otInk!70,line width=0.6pt] ({xf(f):.3f},0) -- ({xf(f):.3f},-0.1);\\n\" + lab(xf(f), -0.12, t, \"legG\", \"north\")\n    for k, (f, nom, rang)",
  "        s += f\"\\\\draw[otInk!70,line width=0.6pt] ({xf(f):.3f},0) -- ({xf(f):.3f},-0.1);\\n\" + lab(xf(f), -0.12, t, \"legG\", \"north\")\n    s += lab(xmax + 0.4, 0, \"$f$ (Hz)\", \"leg\", \"west\")\n    for k, (f, nom, rang)"),
 ('SOURCES3 = [(5, "séisme", 0), (440, "diapason", 0), (2.5e4, "sifflet à chien", 0), (2e6, "échographie", 0)]',
  'SOURCES3 = [(5, "séisme", 0), (440, "diapason", 0), (2.5e4, "sifflet à chien", 1), (2e6, "échographie", 0)]'),
 ("    for f, t in GRAD_F[:6]:\n        s += f\"\\\\draw[otInk!70,line width=0.6pt] ({xf(f):.3f},-1.0) -- ({xf(f):.3f},-1.1);\\n\" + lab(xf(f), -1.12, t, \"legG\", \"north\")\n",
  "    for f, t in GRAD_F[:6]:\n        s += f\"\\\\draw[otInk!70,line width=0.6pt] ({xf(f):.3f},-1.0) -- ({xf(f):.3f},-1.1);\\n\" + lab(xf(f), -1.12, t, \"legG\", \"north\")\n    s += lab(xf(1e5) + 0.4, -1.0, \"$f$ (Hz)\", \"leg\", \"west\")\n"),
 # claquoir plus à gauche
 ('"\\\\filldraw[fill=otOrange!25,draw=otInk!70,line width=0.6pt] (-0.9,0.2) rectangle (-0.35,0.35) (-0.9,0.4) rectangle (-0.35,0.55);\\n"\n    s += lab(-0.62, 0.6, "claquoir", "legO", "south")',
  '"\\\\filldraw[fill=otOrange!25,draw=otInk!70,line width=0.6pt] (-1.65,0.2) rectangle (-1.1,0.35) (-1.65,0.4) rectangle (-1.1,0.55);\\n"\n    s += lab(-1.37, 0.6, "claquoir", "legO", "south")'),
 # titres des axes de temps après la dernière graduation
 ('    s += lab(7 * k + 0.35, -0.12, "$t$ (s)", "leg", "north")', '    s += lab(7 * k + 0.3, -0.12, "$t$ (s)", "leg", "north west")'),
 ('    s += lab(0.5 * k + 0.35, -0.12, "$t$ (s)", "leg", "north")', '    s += lab(0.5 * k + 0.3, -0.12, "$t$ (s)", "leg", "north west")'),
 ('    s += lab(16 * k + 0.35, -0.12, "$t$ (ms)", "leg", "north")', '    s += lab(16 * k + 0.3, -0.12, "$t$ (ms)", "leg", "north west")'),
 ('    s += lab(0.6 * k + 0.35, -0.12, "$t$ (s)", "leg", "north")', '    s += lab(0.6 * k + 0.3, -0.12, "$t$ (s)", "leg", "north west")'),
 # sonar : étiquettes des échos
 ('    s += lab(0, 1.65, "émission", "legN", "south")\n    if cor:\n        for t, nom, h in ((DT_BANC8, "poissons", 1.5), (DT_ECHO8, "fond", 1.5)):\n            s += lab(t * k, h, f"écho du {nom}" if nom == "fond" else "écho des poissons", "legN", "south")\n',
  '    s += lab(-0.1, 1.65, "émission", "legN", "south west")\n    if cor:\n        s += lab(DT_BANC8 * k, 1.12, "écho des poissons", "legN", "south") + lab(DT_ECHO8 * k, 1.3, "écho du fond", "legN", "south")\n'),
 # échelle des décibels : étiquettes espacées d’au moins 0,36 cm
 ('    for v, nom in exemples:\n        s += f"\\\\draw[otInk!60,line width=0.5pt] (0.5,{v * K_DB:.3f}) -- (0.75,{v * K_DB:.3f});\\n"\n        s += lab(0.8, v * K_DB, f"${v}$ : {nom}", "leg", "west")\n',
  '    yl = -1.0\n    for v, nom in sorted(exemples):\n        yl = max(v * K_DB, yl + 0.36)\n        s += f"\\\\draw[otInk!60,line width=0.5pt] (0.5,{v * K_DB:.3f}) -- (0.62,{v * K_DB:.3f}) -- (0.75,{yl:.3f});\\n"\n        s += lab(0.8, yl, f"${v}$ : {nom}", "leg", "west")\n'),
]
for a, b in R:
    assert s.count(a) == 1, a[:90]
    s = s.replace(a, b)
# chauve-souris redessinée : corps, tête et oreilles, ailes festonnées en haut et en bas
i = s.index("def chauve_souris(")
j = s.index("def insecte(")
s = s[:i] + '''def chauve_souris(x, y, k=1.0):
    def aile(sg):
        pts = [(x - 0.15, y), (x - 0.05, y + sg * 0.15), (x - 0.25, y + sg * 0.55), (x - 0.45, y + sg * 0.62),
               (x - 0.5, y + sg * 0.42), (x - 0.62, y + sg * 0.38), (x - 0.62, y + sg * 0.2), (x - 0.72, y + sg * 0.12), (x - 0.45, y)]
        return "\\\\filldraw[fill=otInk!65,draw=otInk!85,line width=0.4pt] " + " -- ".join(f"({a * 1:.3f},{b * 1:.3f})" for a, b in pts) + " -- cycle;\\n"
    return (aile(1) + aile(-1)
            + f"\\\\filldraw[fill=otInk!80,draw=otInk!90] ({x - 0.3:.3f},{y:.3f}) ellipse (0.3 and 0.1);\\n"
            + f"\\\\filldraw[fill=otInk!80,draw=otInk!90] ({x + 0.05:.3f},{y:.3f}) circle (0.1);\\n"
            + f"\\\\fill[otInk!90] ({x + 0.0:.3f},{y + 0.07:.3f}) -- ({x + 0.03:.3f},{y + 0.22:.3f}) -- ({x + 0.08:.3f},{y + 0.08:.3f}) -- cycle;\\n")


''' + s[j:]
s = s.replace('''def insecte(x, y):
    return (f"\\\\fill[otInk!80] ({x:.2f},{y:.2f}) ellipse (0.1 and 0.05);\\n"
            f"\\\\filldraw[fill=otSky!30,draw=otInk!60,line width=0.4pt] ({x - 0.02:.2f},{y + 0.03:.2f}) ellipse (0.07 and 0.13);\\n")''',
'''def insecte(x, y):
    return (f"\\\\filldraw[fill=otSky!30,draw=otInk!60,line width=0.4pt] ({x - 0.05:.2f},{y + 0.12:.2f}) ellipse (0.08 and 0.15);\\n"
            f"\\\\filldraw[fill=otSky!30,draw=otInk!60,line width=0.4pt] ({x + 0.07:.2f},{y + 0.12:.2f}) ellipse (0.08 and 0.15);\\n"
            f"\\\\fill[otInk!80] ({x:.2f},{y:.2f}) ellipse (0.16 and 0.06);\\n")''')
p.write_text(s, encoding="utf-8")
print("ok")
