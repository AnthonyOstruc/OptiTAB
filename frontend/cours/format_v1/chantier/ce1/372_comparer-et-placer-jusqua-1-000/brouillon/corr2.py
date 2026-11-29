import pathlib

base = pathlib.Path(__file__).resolve().parents[4]
p = base / "outils" / "album_ce1.py"
s = p.read_text(encoding="utf-8")


def R(a, b):
    global s
    assert s.count(a) == 1, a
    s = s.replace(a, b)


# bande : taille des nombres réglable (police="moy" par défaut, "a" pour les longues bandes)
R('def bande(nombres, x=0.0, y=0.0, w=1.65, h=0.95, ecart=0.15, sauts=None, trouves=(), surligne=()):',
  'def bande(nombres, x=0.0, y=0.0, w=1.65, h=0.95, ecart=0.15, sauts=None, trouves=(), surligne=(), police="moy"):')
R('o += carte(cx, y, "?", w, h, "otMuted", "moy,text=otMuted", fond=4, tirets=True)', 'o += carte(cx, y, "?", w, h, "otMuted", police + ",text=otMuted", fond=4, tirets=True)')
R('o += carte(cx, y, v, w, h, "otGreenDark", "moy,text=otGreenDark", fond=12, epais=1.3)', 'o += carte(cx, y, v, w, h, "otGreenDark", police + ",text=otGreenDark", fond=12, epais=1.3)')
R('o += carte(cx, y, v, w, h, "colC", "moy,text=colC!80!black", fond=14, epais=1.3)', 'o += carte(cx, y, v, w, h, "colC", police + ",text=colC!80!black", fond=14, epais=1.3)')
R('o += carte(cx, y, v, w, h, "otNavy", "moy,text=otNavy", fond=7)', 'o += carte(cx, y, v, w, h, "otNavy", police + ",text=otNavy", fond=7)')
p.write_text(s, encoding="utf-8")

f = pathlib.Path(__file__).resolve().parent.parent / "figures" / "figures.py"
s = f.read_text(encoding="utf-8")
R('bande(["497", "498", "499", "500", "501", "502"], 0, 0, w=1.35, ecart=0.1, trouves=(1, 2, 3, 4))',
  'bande(["497", "498", "499", "500", "501", "502"], 0, 0, w=1.35, ecart=0.1, trouves=(1, 2, 3, 4), police="a")')
R('''        if k in vert:
            o += carte(cx, y, n, w, h, "otGreenDark", "moy,text=otGreenDark", 12, epais=1.3)
        else:
            o += carte(cx, y, n, w, h, "otNavy", "moy,text=otNavy", 7)''',
  '''        pol = "moy" if len(nombres) <= 4 else "a"
        if k in vert:
            o += carte(cx, y, n, w, h, "otGreenDark", pol + ",text=otGreenDark", 12, epais=1.3)
        else:
            o += carte(cx, y, n, w, h, "otNavy", pol + ",text=otNavy", 7)''')
R('L8 = dict(unite=0.85, etiquettes=[240, 241, 242])', 'L8 = dict(unite=1.0, etiquettes=[240, 241, 242])')
s = s.replace("ligne(238, 247, 1,", "ligne(238, 246, 1,")
R('FIGURES["ex8_q5"] = tikz(ligne(238, 246, 1, unite=0.85, etiquettes=[238, 246],', 'FIGURES["ex8_q5"] = tikz(ligne(238, 246, 1, unite=1.0, etiquettes=[238, 246],')
f.write_text(s, encoding="utf-8")
print("ok")
