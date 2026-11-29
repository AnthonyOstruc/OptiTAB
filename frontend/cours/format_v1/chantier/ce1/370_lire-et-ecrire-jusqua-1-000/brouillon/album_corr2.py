import pathlib

base = pathlib.Path(__file__).resolve().parents[4]
p = base / "outils" / "album_ce1.py"
s = p.read_text(encoding="utf-8")


def R(a, b, txt=None):
    global s
    assert s.count(a) == 1, a
    s = s.replace(a, b)


R(r"  moy/.style={font=\otRegular\fontsize{17}{20}\selectfont,text=otInk,inner sep=1pt},",
  r"  moy/.style={font=\otRegular\fontsize{16}{19}\selectfont,text=otInk,inner sep=1pt},")
R('def bande(nombres, x=0.0, y=0.0, w=1.5, h=0.95, ecart=0.12,', 'def bande(nombres, x=0.0, y=0.0, w=1.65, h=0.95, ecart=0.15,')
R('            o += t((x1 + x2) / 2, y + h / 2 + 0.42, sauts, "petit,text=otNavy", "south")',
  '            o += t((x1 + x2) / 2, y + h / 2 + 0.45, sauts, "a,text=otNavy", "south")')
R('            lw = 0.215 * len(mot)', '            lw = 0.27 * len(mot)')
R('                besoin = (larg_prec[1] + lw) / 2 + 0.3 - (larg_prec[0] + w_est) / 2',
  '                besoin = (larg_prec[1] + lw) / 2 + 0.45 - (larg_prec[0] + w_est) / 2')
p.write_text(s, encoding="utf-8")

f = base / "chantier" / "ce1" / "370_lire-et-ecrire-jusqua-1-000" / "figures" / "figures.py"
s = f.read_text(encoding="utf-8")
R('        o += t(k * 1.6, 0, f"\\\\textcolor{{colC!80!black}}{{{n[0]}}}\\\\textcolor{{otMuted}}{{{n[1:]}}}", "big", "west")',
  '        o += t(k * 1.75, 0, f"\\\\textcolor{{colC!80!black}}{{{n[0]}}}\\\\textcolor{{otMuted}}{{{n[1:]}}}", "moy", "west")')
R('    w, h = (1.05, 0.75) if v == "100" else (0.75, 0.6)', '    w, h = (1.15, 0.75) if v == "100" else (0.8, 0.6)')
R('        x += 1.17\n', '        x += 1.27\n')
R('        x += 0.85\n', '        x += 0.9\n')
R('FIGURES["ex5_q4"] = tikz(bande(["998", "999", "1\\\\,000"], 0, 0, w=1.95,', 'FIGURES["ex5_q4"] = tikz(bande(["998", "999", "1\\\\,000"], 0, 0, w=2.05,')
R('o += carte(x, y, n, 2.6, 1.15, "otNavy", "big,text=otNavy", 8) + t(x - 1.3, y + 0.62, lettre, "aG", "south west")',
  'o += carte(x, y, n, 2.9, 1.15, "otNavy", "big,text=otNavy", 8) + t(x - 1.45, y + 0.62, lettre, "aG", "south west")')
R('        x = 1.3 + (k % 2) * 3.2\n', '        x = 1.45 + (k % 2) * 3.4\n')
f.write_text(s, encoding="utf-8")
print("ok")
