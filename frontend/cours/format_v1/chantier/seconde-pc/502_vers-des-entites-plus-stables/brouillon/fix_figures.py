import pathlib
p = pathlib.Path(__file__).resolve().parent.parent / "figures" / "figures.py"
t = p.read_text(encoding="utf-8")

debut = t.index("def bille(x, y, nom, q):")
fin = t.index("COMPOSES4 = [")
nouveau = r'''def rayon_ion(nom, q):
    """Cation : petit cercle ; anion : plus grand ; ion polyatomique (formule avec indice) : encore plus grand."""
    if q > 0:
        return 0.3
    return 0.55 if "_" in nom else 0.36


def bille(x, y, nom, q):
    """Ion dessiné : cation orange, anion vert ; q = charge en e."""
    r = rayon_ion(nom, q)
    if q > 0:
        return (f"\\filldraw[fill=otOrange!28,draw=otOrange!80!black,line width=0.6pt] ({x:.2f},{y:.2f}) circle ({r});\n"
                f"\\node[petit] at ({x:.2f},{y:.2f}) {{{nom}}};\n")
    return (f"\\filldraw[fill=green!16,draw=otGreenDark,line width=0.6pt] ({x:.2f},{y:.2f}) circle ({r});\n"
            f"\\node[petit] at ({x:.2f},{y:.2f}) {{{nom}}};\n")


def solides(composes, cor, ncol=2, px=4.0):
    """composes : liste (cation, q+, anion, q-, n+, n-, formule), disposés en grille de ncol colonnes.
    Énoncé : un exemplaire de chaque ion ; corrigé : le bon nombre d'ions et la somme des charges."""
    py = 3.8 if cor else 1.9
    s = "\\begin{tikzpicture}\n"
    for i, (cat, qc, an, qa, nc, na, formule) in enumerate(composes):
        rg, cl = divmod(i, ncol)
        x0, y0 = px * cl, -py * rg
        rc, ra = rayon_ion(cat, qc), rayon_ion(an, qa)
        xc, xa = x0 - rc - 0.12, x0 + ra + 0.12
        if not cor:
            s += bille(xc, y0, cat, qc) + bille(xa, y0, an, qa)
            s += f"\\node[leg,anchor=north] at ({x0:.2f},{y0 - ra - 0.12:.2f}) {{formule ?}};\n"
            continue
        dc, da = 2 * rc + 0.12, 2 * ra + 0.1
        for k in range(nc):
            s += bille(xc, y0 + dc * ((nc - 1) / 2 - k), cat, qc)
        for k in range(na):
            s += bille(xa, y0 + da * ((na - 1) / 2 - k), an, qa)
        ytxt = y0 - max(nc * dc, na * da) / 2 - 0.1
        somme = nc * qc + na * qa
        s += f"\\node[legV,anchor=north] at ({x0:.2f},{ytxt:.2f}) {{{formule}\\\\${nc} \\times ({qc:+d}) + {na} \\times ({qa:+d}) = {somme}$}};\n"
    return s + "\\end{tikzpicture}"


'''
t = t[:debut] + nouveau + t[fin:]
t = t.replace('FIGURES["ex10_cor"] = solides(COMPOSES10, cor=True, pas=2.35)', 'FIGURES["ex10_cor"] = solides(COMPOSES10, cor=True)')

ancien7 = '''        dx = [0.6, 4.0, 6.9][i]
        t = nom
        if cor:
            dl, dnl = doublets(m)
            t += f"\\\\\\\\{dl} liants, {dnl} non liant{'s' if dnl > 1 else ''}"
        s += lewis(*M[m], dx=dx, titre=t, ytitre=-1.25)'''
neuf7 = '''        dx, dy = [(0.6, 0.0), (4.4, 0.0), (2.0, -3.4)][i]
        t = nom
        if cor:
            dl, dnl = doublets(m)
            t += f"\\\\\\\\{dl} liants, {dnl} non liant{'s' if dnl > 1 else ''}"
        s += lewis(*M[m], dx=dx, dy=dy, titre=t, ytitre=-1.25 + dy)'''
assert ancien7 in t, "mol7"
t = t.replace(ancien7, neuf7)
t = t.replace("rounded corners=5pt] (0,0) rectangle (5.6,-4.15);", "rounded corners=5pt] (0,0) rectangle (6.8,-4.15);")
t = t.replace("anchor=north] at (2.8,-0.1) {eau minérale : composition (mg/L)};", "anchor=north] at (3.4,-0.1) {eau minérale : composition (mg/L)};")
t = t.replace('s += f"\\\\node[leg,anchor=east] at (5.4,{y:.2f}) {{${v}$}};\\n"', 's += f"\\\\node[leg,anchor=east] at (6.6,{y:.2f}) {{${v}$}};\\n"')
p.write_text(t, encoding="utf-8")
print("ok", t.count("rectangle (6.8,-4.15)"), t.count("at (6.6,{y"), t.count("(2.0, -3.4)"))
