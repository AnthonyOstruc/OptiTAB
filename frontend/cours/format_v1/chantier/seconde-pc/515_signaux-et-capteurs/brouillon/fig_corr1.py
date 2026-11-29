"""Corrections de mise en page après la première relecture des schémas (chapitre 515)."""
import pathlib

p = pathlib.Path(__file__).resolve().parent.parent / "figures" / "figures.py"
s = p.read_text(encoding="utf-8")


def remplace(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:80])
    s = s.replace(a, b)


def bloc(debut, fin, nouveau):
    global s
    i = s.index(debut)
    j = s.index(fin, i)
    s = s[:i] + nouveau + s[j:]


# ---- circuit à deux mailles : noms sur le schéma, valeurs en légende sous le schéma
bloc("def deux_mailles(", 'FIGURES["c_lois"]', r'''def deux_mailles(tensions=True, courants=True, ex11=False, lampe_retiree=False, parcours=False, legende=(), val_A=""):
    s = "\\begin{tikzpicture}\n"
    xn, x2 = (3.4, 5.3) if ex11 else (2.8, 4.6)
    s += dip(0, -1.5, 0, 1.5, "G", plus=True) + lab(-0.45, 0, "$G$", "leg", "east")
    if ex11:
        s += dip(0, 1.5, 1.6, 1.5, "A", "A", "otNavy") + dip(1.6, 1.5, xn, 1.5, "R")
        xr1 = (1.6 + xn) / 2
        if val_A:
            s += lab(0.8, 1.88, val_A, "legO", "south")
    else:
        s += dip(0, 1.5, xn, 1.5, "R")
        xr1 = xn / 2
    s += ligne((xn, 1.5), (x2, 1.5)) + ligne((x2, -1.5), (0, -1.5))
    if lampe_retiree:
        s += ligne((xn, 1.5), (xn, 0.55)) + ligne((xn, -0.55), (xn, -1.5))
        s += "\\draw[otMuted,line width=0.8pt,dash pattern=on 2pt off 1.5pt] (" + f"{xn:.3f}" + ",0) circle (0.25);\n"
        s += lab(xn + 0.33, 0.05, "lampe\\\\retirée", "legG", "west")
    else:
        s += dip(xn, 1.5, xn, -1.5, "L") + lab(xn + 0.3, -0.35, "$L$", "leg", "west")
    s += dip(x2, 1.5, x2, -1.5, "R") + lab(x2 - 0.2, -0.75 if ex11 else -0.35, "$R_2$", "leg", "east")
    s += noeud(xn, 1.5, "N", "south") + noeud(xn, -1.5, "M", "north")
    s += lab(xr1, 1.33, "$R_1$", "leg", "north")
    if ex11:
        s += I_fl(0.75, -1.5, "g", "$I$", "south")
    else:
        s += I_fl(0.55, 1.5, "d", "$I$", "north")
    if tensions:
        s += U_fl(0.5, -0.45, 0.5, 0.45, "$U_G$", 0.62, 0.0, "west")
        s += U_fl(xr1 + 0.45, 1.95, xr1 - 0.45, 1.95, "$U_1$", xr1, 2.03, "south")
        if not lampe_retiree:
            s += U_fl(xn - 0.45, -0.45, xn - 0.45, 0.45, "$U_L$", xn - 0.57, 0.0, "east")
        s += U_fl(x2 + 0.45, -0.45, x2 + 0.45, 0.45, "$U_2$", x2 + 0.57, 0, "west")
    if courants:
        if not lampe_retiree:
            s += I_fl(xn, 1.0, "b", "$I_L$", "west")
        s += I_fl(x2, 1.0, "b", "$I_2$" if not lampe_retiree else "$I$", "west")
    if parcours:
        s += "\\draw[parcours] (1.0,0.75) arc (180:-150:0.36);\n"
    for k, t in enumerate(legende):
        s += lab(-0.8, -2.0 - 0.45 * k, t, "legP" if k else "legP", "north west")
    return s + "\\end{tikzpicture}"


''')
remplace('FIGURES["c_lois"] = deux_mailles(cor=True)', 'FIGURES["c_lois"] = deux_mailles()')

bloc("# ====================================================================== exercice 11", "# ====================================================================== exercice 12", r'''# ====================================================================== exercice 11 : circuit à deux mailles
FIGURES["en11_circuit"] = deux_mailles(courants=False, ex11=True, val_A="$0{,}25$ A",
                                       legende=("$U_G = 12{,}0$ V ; $R_1 = 20\\ \\Omega$ ; $R_2 = 50\\ \\Omega$",))
FIGURES["ex11_cor"] = deux_mailles(courants=False, ex11=True, val_A="$0{,}25$ A", parcours=True,
                                   legende=("sens de parcours (vert) : $U_G - U_1 - U_L = 0$",
                                            "$U_1 = 5{,}0$ V ; $U_L = U_2 = 7{,}0$ V"))
FIGURES["ex11_cor2"] = deux_mailles(tensions=False, ex11=True, val_A="$0{,}25$ A",
                                    legende=("nœud N : $I = I_L + I_2$",
                                             "$0{,}25$ A $= 0{,}11$ A $+ 0{,}14$ A"))
FIGURES["ex11_cor3"] = deux_mailles(ex11=True, lampe_retiree=True, val_A="$0{,}17$ A",
                                    legende=("$I = 0{,}17$ A ; $U_1 = 3{,}4$ V ; $U_2 = 8{,}6$ V",))


''')

# ---- chaîne de mesure : boîtes placées les unes sous les autres (bibliothèque positioning)
bloc("def chaine(", 'FIGURES["c_chaine"]', r'''def chaine(boites, notes=None, titre=""):
    s = "\\begin{tikzpicture}\n"
    for j, b in enumerate(boites):
        pos = "at (0,0)" if j == 0 else f"[below=0.42cm of b{j - 1}]"
        if j == 0:
            s += f"\\node[boite,text width=3.6cm] (b0) at (0,0) {{{b}}};\n"
        else:
            s += f"\\node[boite,text width=3.6cm,below=0.42cm of b{j - 1}] (b{j}) {{{b}}};\n"
            s += f"\\draw[fleche] (b{j - 1}.south) -- (b{j}.north);\n"
        if notes and notes[j]:
            s += f"\\node[legG,anchor=west] at ([xshift=0.3cm]b{j}.east) {{{notes[j]}}};\n"
    if titre:
        s += f"\\node[legN,anchor=south] at ([yshift=0.12cm]b0.north) {{{titre}}};\n"
    return s + "\\end{tikzpicture}"


''')

# ---- circuit de mesure : nom du dipôle à gauche quand il n’y a pas de flèche de tension, plus loin d’une lampe
remplace('''def mesure(kind="R", app=("A", "V"), nom="$R$", notes=False, vals=None, fleches=True, amp_bas=False, courant_partout=False,
           note_bas=""):''', '''def mesure(kind="R", app=("A", "V"), nom="$R$", notes=False, vals=None, fleches=True, amp_bas=False, courant_partout=False,
           note_bas="", nom_gauche=False):''')
remplace('''    s += dip(3.2, 1.4, 3.2, -1.4, kind) + lab(3.42, 0, nom, "leg", "west")''',
         '''    if nom_gauche:
        s += dip(3.2, 1.4, 3.2, -1.4, kind) + lab(2.75 if kind != "L" else 2.88, 0, nom, "leg", "east")
    else:
        s += dip(3.2, 1.4, 3.2, -1.4, kind) + lab(3.42 if kind != "L" else 3.5, 0, nom, "leg", "west")''')
remplace('''FIGURES["en5_circuit"] = mesure("R", ("A", "V"), "$R = 470\\\\ \\\\Omega$", vals=("$7{,}0$ mA", "$3{,}3$ V"), fleches=True)''',
         '''FIGURES["en5_circuit"] = mesure("R", ("A", "V"), "$R = 470\\\\ \\\\Omega$", vals=("$7{,}0$ mA", "$3{,}3$ V"), fleches=True, nom_gauche=True)''')
remplace('''FIGURES["en12_montage"] = mesure("CTN", ("A", "V"), "CTN", vals=("$0{,}60$ mA", "$2{,}4$ V"), fleches=True)''',
         '''FIGURES["en12_montage"] = mesure("CTN", ("A", "V"), "thermistance\\\\\\\\(CTN)", vals=("$0{,}60$ mA", "$2{,}4$ V"), fleches=True, nom_gauche=True)''')

# ---- point P : étiquette sous la courbe de la pile, à droite (zone libre)
remplace('''        s += lab(P[0] * kx + 0.12, P[1] * ky + 0.08, "P", "legP", "south west")''',
         '''        s += lab(P[0] * kx + 0.12, P[1] * ky - 0.12, "P", "legP", "north west")''')

# ---- exercice 2 : étiquettes des courants écartées
remplace('''        s += I_fl(2.05, 1.6, "d", "$I$", "north") + I_fl(2.6, 1.28, "b", "$I_1$", "east") + I_fl(3.6, 1.6, "d", "$I_2$", "north")''',
         '''        s += I_fl(2.05, 1.6, "d", "$I$", "south") + I_fl(2.6, 1.3, "b", "$I_1$", "west") + I_fl(3.6, 1.6, "d", "$I_2$", "north")''')
remplace('''    s += lab(2.9, -0.85, "L$_1$" + ("\\\\\\\\dévissée" if devissee else ""), "legG" if devissee else "leg", "west")''',
         '''    if devissee:
        s += lab(2.3, -0.85, "L$_1$\\\\\\\\dévissée", "legG", "east")
    else:
        s += lab(2.9, -0.85, "L$_1$", "leg", "west")''')

# ---- exercice 4 : sens de parcours dans la partie haute de la maille, légende sous le schéma
remplace('''        s += "\\\\draw[parcours] (1.25,-0.55) arc (200:-140:0.42);\\n"
        s += lab(1.6, -1.25, "sens de parcours", "legV", "south")''',
         '''        s += "\\\\draw[parcours] (1.84,0.62) arc (180:-150:0.36);\\n"
        s += lab(-0.8, -1.75, "sens de parcours (vert) : $U_G - U_R - U_L = 0$", "legV", "north west")''')

p.write_text(s, encoding="utf-8")
print("ok")
