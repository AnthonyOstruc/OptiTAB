import pathlib

p = pathlib.Path(__file__).resolve().parents[4] / "outils" / "album_ce1.py"
s = p.read_text(encoding="utf-8")
lignes = s.split("\n")
for i, l in enumerate(lignes):
    if l.strip().startswith("moy/.style="):
        lignes[i] = r"  moy/.style={font=\otRegular\fontsize{19}{22}\selectfont,text=otInk,inner sep=1pt},"
s = "\n".join(lignes)
assert "\x0c" not in s
p.write_text(s, encoding="utf-8")
print("ok")
