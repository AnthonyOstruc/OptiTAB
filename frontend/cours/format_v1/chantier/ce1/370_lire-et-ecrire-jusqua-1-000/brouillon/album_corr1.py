import pathlib

p = pathlib.Path(__file__).resolve().parents[4] / "outils" / "album_ce1.py"
s = p.read_text(encoding="utf-8")


def R(a, b):
    global s
    assert s.count(a) == 1, a
    s = s.replace(a, b)


R(r"\colorlet{colD}{blue!62!otNavy}", r"\definecolor{colD}{HTML}{2C6BC9}")
R(r"  moy/.style={font=\otRegular\fontsize{19}{22}\selectfont,text=otInk,inner sep=1pt},",
  r"  moy/.style={font=\otRegular\fontsize{17}{20}\selectfont,text=otInk,inner sep=1pt},")
R("def tableau(x, y, chiffres, w=1.85, h=1.15,", "def tableau(x, y, chiffres, w=2.0, h=1.15,")
R('def bande(nombres, x=0.0, y=0.0, w=1.45, h=0.95,', 'def bande(nombres, x=0.0, y=0.0, w=1.5, h=0.95,')

# collection : écart automatique entre groupes quand on écrit les étiquettes dessous
R('''    L = 10 * s
    o, xc = "", x
    morceaux = []
    for rang, n in (("C", c), ("D", d), ("U", u)):''', '''    L = 10 * s
    o, xc = "", x
    morceaux = []
    larg_prec = None
    for rang, n in (("C", c), ("D", d), ("U", u)):''')
R('''        if n == 0:
            if vides:
                w = 0.55
                o += vide(xc, y, w, L)
                morceaux.append((rang, n, xc, w))
                xc += w + ecart
            continue''', '''        if etiquettes and (n or vides):
            mot = NOMS[rang][0] if n <= 1 else NOMS[rang][1]
            lw = 0.215 * len(mot)
            if larg_prec is not None:
                w_est = 0.55 if n == 0 else {"C": min(n, 5) * 10 * s + (min(n, 5) - 1) * 0.18,
                                             "D": n * s + (n - 1) * 0.1, "U": math.ceil(n / 5) * (s + 0.07)}[rang]
                besoin = (larg_prec[1] + lw) / 2 + 0.3 - (larg_prec[0] + w_est) / 2
                xc += max(0.0, besoin - ecart)
        if n == 0:
            if vides:
                w = 0.55
                o += vide(xc, y, w, L)
                morceaux.append((rang, n, xc, w))
                if etiquettes:
                    larg_prec = (w, lw)
                xc += w + ecart
            continue''')
R('''        o += g
        morceaux.append((rang, n, xc, w))
        xc += w + ecart''', '''        o += g
        morceaux.append((rang, n, xc, w))
        if etiquettes:
            larg_prec = (w, lw)
        xc += w + ecart''')

# faux / vrai : croix et coche au-dessus des cartes, jamais sur leur bord
R('''def faux_vrai(faux, vrai, x=0.0, y=0.0, w=2.6, h=1.25, ecart=0.6, legende_f="", legende_v=""):''',
  '''def faux_vrai(faux, vrai, x=0.0, y=0.0, w=2.6, h=1.25, ecart=1.1, legende_f="", legende_v=""):''')
R('''    o += croix(xf + w / 2 - 0.05, y + h / 2 + 0.05, 0.9) + coche(xv + w / 2 - 0.05, y + h / 2 + 0.05, 0.9)''',
  '''    o += croix(xf, y + h / 2 + 0.42, 0.9) + coche(xv, y + h / 2 + 0.42, 0.9)''')

p.write_text(s, encoding="utf-8")
print("ok")
