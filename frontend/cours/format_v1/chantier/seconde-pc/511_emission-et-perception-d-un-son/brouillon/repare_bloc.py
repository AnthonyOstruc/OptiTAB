import pathlib
p = pathlib.Path(__file__).resolve().parent.parent / "figures" / "figures.py"
s = p.read_text(encoding="utf-8")
i = s.index("# ====================================================================== exercice 11, question 1")
bloc = s[i:]
for cmd in ("begin{", "end{", "draw["):
    bloc = bloc.replace("\\" + cmd, "\\\\" + cmd)
s = s[:i] + bloc
p.write_text(s, encoding="utf-8")
print(bloc.count("\\\\draw["), "tracés réparés")
