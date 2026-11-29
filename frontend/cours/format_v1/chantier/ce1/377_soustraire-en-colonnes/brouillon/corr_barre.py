import pathlib

p = pathlib.Path(__file__).resolve().parents[4] / "outils" / "album_ce1.py"
s = p.read_text(encoding="utf-8")
a = '''                o += t(cx, yy, ch, "moy")
                if i == 0 and k in nouveaux:
                    o += f"\\\\draw[red!70!black,line width=1.1pt] ({cx - 0.2:.3f},{yy - 0.24:.3f}) -- ({cx + 0.2:.3f},{yy + 0.24:.3f});\\n"
                    o += t(cx, yr, str(nouveaux[k]), "a,text=red!70!black")'''
b = '''                if i == 0 and k in nouveaux:
                    o += t(cx, yy, chiffre_barre(ch), "moy")
                    o += t(cx, yr, str(nouveaux[k]), "a,text=red!70!black")
                else:
                    o += t(cx, yy, ch, "moy")'''
assert s.count(a) == 1, "bloc introuvable"
s = s.replace(a, b)
a2 = "def soustraction_posee("
b2 = '''def chiffre_barre(ch):
    """Chiffre barré d’un trait rouge en biais ; le trait fait partie du texte (le détecteur de chevauchements l’ignore)."""
    return (r"\\ooalign{" + ch + r"\\cr\\hidewidth\\textcolor{red!70!black}{\\rotatebox[origin=c]{-35}{\\rule[-0.12em]{0.075em}{1.0em}}}"
            r"\\hidewidth\\cr}")


def soustraction_posee('''
assert s.count(a2) == 1
s = s.replace(a2, b2)
p.write_text(s, encoding="utf-8")
print("ok")
