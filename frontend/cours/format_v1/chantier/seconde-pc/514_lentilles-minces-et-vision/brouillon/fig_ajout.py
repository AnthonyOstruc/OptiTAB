import pathlib
p = pathlib.Path(__file__).resolve().parent.parent / "figures" / "figures.py"
s = p.read_text(encoding="utf-8")
ajout = '''


# ====================================================================== exercice 3 : un schéma par rayon particulier
def ex3_rayon(n):
    s, (OA2, A2B2) = construction(F3, OA3, AB3, K3, rayons=(n,), image=False, objet=False, xmax_extra=1.2)
    s = "\\\\begin{tikzpicture}\\n" + s + pt(OA3 / K3, AB3 / K3, "otOrange!85!black", 0.07) + lab(OA3 / K3 - 0.1, AB3 / K3, "B", "legO", "east")
    return s + "\\\\end{tikzpicture}"


FIGURES["ex3_cor1"] = ex3_rayon(1)
FIGURES["ex3_cor2"] = ex3_rayon(2)
FIGURES["ex3_cor3"] = ex3_rayon(3)
'''
assert 'FIGURES["ex3_cor1"]' not in s
s = s.rstrip("\\n") + ajout
p.write_text(s, encoding="utf-8")
print("ok")
