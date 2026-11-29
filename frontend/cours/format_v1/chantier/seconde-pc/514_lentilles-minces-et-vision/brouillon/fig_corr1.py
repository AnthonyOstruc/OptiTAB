import pathlib
p = pathlib.Path(__file__).resolve().parent.parent / "figures" / "figures.py"
s = p.read_text(encoding="utf-8")
R = [
 # étiquettes O, F, F' dans les quadrants libres de rayons
 ('''    if noms:
        s += lab(0.06, y_lab, "O", "leg", "north west")
    if foyers:
        for x, nom in ((-f / k, "F"), (f / k, "F$'$")):
            s += f"\\\\draw[otInk!80,line width=0.7pt] ({x:.3f},-0.08) -- ({x:.3f},0.08);\\n" + lab(x, y_lab - 0.05, nom, "leg", "north")''',
  '''    if noms:
        s += lab(-0.06, -0.1, "O", "leg", "north east")
    if foyers:
        s += f"\\\\draw[otInk!80,line width=0.7pt] ({-f / k:.3f},-0.08) -- ({-f / k:.3f},0.08);\\n" + lab(-f / k - 0.05, -0.1, "F", "leg", "north east")
        s += f"\\\\draw[otInk!80,line width=0.7pt] ({f / k:.3f},-0.08) -- ({f / k:.3f},0.08);\\n" + lab(f / k + 0.05, 0.1, "F$'$", "leg", "south west")'''),
 # B' en bas à gauche de l’image
 ('''            s += lab(xi + 0.1, yi, "B$'$", "leg", "west")''', '''            s += lab(xi - 0.1, yi - 0.06, "B$'$", "leg", "north east")'''),
 ('''        s += pt(OA2 / K3, A2B2 / K3, "violet!75!black", 0.07) + lab(OA2 / K3 + 0.12, A2B2 / K3, "B$'$", "legP", "west")''',
  '''        s += pt(OA2 / K3, A2B2 / K3, "violet!75!black", 0.07) + lab(OA2 / K3 - 0.1, A2B2 / K3 - 0.06, "B$'$", "legP", "north east")'''),
 # cours : textes sous la construction
 ('''    s += lab(-2.9, -1.35, f"$f' = {F_C:.0f}$ cm ; $OA = {abs(OA_C):.0f}$ cm ; $AB = {fr(AB_C)}$ cm ; $1$ cm pour ${K_C:.0f}$ cm", "legG", "north west")
    s += lab(-2.9, -1.85, f"image : $OA' = {OA2:.0f}$ cm, $A'B' = {fr(abs(A2B2))}$ cm, renversée", "legP", "north west")''',
  '''    s += lab(-2.9, -1.6, f"$f' = {F_C:.0f}$ cm ; $OA = {abs(OA_C):.0f}$ cm ; $AB = {fr(AB_C)}$ cm\\\\\\\\échelle : $1$ cm pour ${K_C:.0f}$ cm", "legG", "north west")
    s += lab(-2.9, -2.5, f"image : $OA' = {OA2:.0f}$ cm, $A'B' = {fr(abs(A2B2))}$ cm, renversée", "legP", "north west")'''),
 # œil : étiquettes hors des tracés
 ('''    s += lab(-1.3, 1.05, "iris", "leg", "south east") + lab(-0.75, -0.5, "cristallin", "legN", "north") + lab(1.0, 1.1, "rétine", "legR", "south west")
    s += lab(0, -1.35, "œil réel (simplifié)", "legG", "north")''',
  '''    s += lab(-1.5, 0.9, "iris", "leg", "east") + lab(-0.75, -1.3, "cristallin", "legN", "north") + lab(1.0, 1.1, "rétine", "legR", "south west")
    s += lab(0, -1.85, "œil réel (simplifié)", "legG", "north")'''),
 ('''    s += lab(x0 - 0.05, 0.95, "diaphragme", "leg", "south") + lab(x0 + 0.3, 0.72, "lentille", "legN", "south west")''',
  '''    s += lab(x0 - 0.1, 0.75, "diaphragme", "leg", "east") + lab(x0 + 0.25, 0.95, "lentille", "legN", "south")'''),
 ('''    s += lab(x0 + 1.0, -1.75, "œil réduit (modèle)", "legG", "north")''', '''    s += lab(x0 + 1.0, -1.85, "œil réduit (modèle)", "legG", "north")'''),
 # exercice 1 : texte sur deux lignes, étiquette du Soleil à gauche
 ('''"vues de profil : (a) bords minces, centre épais ; (b) bords épais, centre mince", "legG", "north west")''',
  '''"vues de profil : (a) bords minces, centre épais ;\\\\\\\\(b) bords épais, centre mince", "legG", "north west")'''),
 ('''lab(-1.7, 0.85, "lumière du Soleil", "legO", "south west")''', '''lab(-0.5, 0.95, "lumière du Soleil", "legO", "south east")'''),
 # exercice 2 : texte sous la lentille
 ('''lab(-2.9, -0.6, "lentille de distance focale $f' = 5{,}0$ cm", "legG", "north west")''', '''lab(-2.9, -1.2, "lentille de distance focale $f' = 5{,}0$ cm", "legG", "north west")'''),
 # exercice 4 : texte sous la figure
 ('''    s += lab(OA4 / K4 - 0.4, -0.55, f"$f' = {fr(F4)}$ cm ; $OA = {fr(abs(OA4))}$ cm ; $AB = {fr(AB4)}$ cm ; $1$ cm pour ${fr(K4)}$ cm", "legG", "north west")''',
  '''    s += lab(OA4 / K4 - 0.4, -1.75, f"$f' = {fr(F4)}$ cm ; $OA = {fr(abs(OA4))}$ cm ; $AB = {fr(AB4)}$ cm\\\\\\\\échelle : $1$ cm pour ${fr(K4)}$ cm", "legG", "north west")'''),
 # exercice 5 : lampe plus à gauche ; textes plus bas
 ('''    s += "\\\\fill[otInk!20] (-2.6,-0.9) rectangle (6.6,-0.75);\\n"
    s += "\\\\filldraw[fill=yellow!50!orange,draw=otOrange!80!black] (-2.45,0.25) rectangle (-2.15,0.75);\\n" + lab(-2.3, 0.8, "lampe", "legO", "south")''',
  '''    s += "\\\\fill[otInk!20] (-3.4,-0.9) rectangle (6.6,-0.75);\\n"
    s += "\\\\filldraw[fill=yellow!50!orange,draw=otOrange!80!black] (-3.25,0.25) rectangle (-2.95,0.75);\\n" + lab(-3.1, 0.8, "lampe", "legO", "south")'''),
 ('''    s += lab(-2.5, -1.55, f"$\\\\gamma = \\\\dfrac{{A'B'}}{{AB}} = \\\\dfrac{{-12}}{{4{{,}}0}} = -3$", "legP", "north west")
    s += lab(-2.5, -2.4, "$1$ cm pour $10$ cm", "legG", "north west")''',
  '''    s += lab(-2.5, -1.75, f"$\\\\gamma = \\\\dfrac{{A'B'}}{{AB}} = \\\\dfrac{{-12}}{{4{{,}}0}} = -3$", "legP", "north west")
    s += lab(-2.5, -2.6, "échelle : $1$ cm pour $10$ cm", "legG", "north west")'''),
 # exercice 6 : étiquettes
 ('''        s += lab(5.95, 0.7, "image\\\\\\\\renversée\\\\\\\\$\\\\times 20$", "legP", "east")
        s += lab(-1.2, -0.2, "diapositive\\\\\\\\à l’envers", "legO", "east")''',
  '''        s += lab(5.95, -0.15, "image renversée,\\\\\\\\$20$ fois plus grande", "legP", "north east")'''),
 ('''    s += "\\\\draw[otInk!70,line width=1.0pt] (-1.1,-0.45) rectangle (-1.0,0.45);\\n" + lab(-1.05, 0.5, "diapositive", "leg", "south")''',
  '''    s += "\\\\draw[otInk!70,line width=1.0pt] (-1.1,-0.45) rectangle (-1.0,0.45);\\n" + lab(-1.05, 0.5, "diapositive\\\\\\\\(placée à l’envers)" if cor else "diapositive", "leg", "south")'''),
]
for a, b in R:
    assert s.count(a) == 1, a[:90]
    s = s.replace(a, b)
p.write_text(s, encoding="utf-8")
print("ok")
