import pathlib
p = pathlib.Path(__file__).resolve().parent.parent / "cours_504.txt"
t = p.read_text(encoding="utf-8")
ancien = r"""| Atome | Électrons de valence | Liaisons | Doublets non liants |
|---|---|---|---|
| H | $1$ | $1$ | $0$ |
| C | $4$ | $4$ | $0$ |
| N | $5$ | $3$ | $1$ |
| O | $6$ | $2$ | $2$ |
| Cl | $7$ | $1$ | $3$ |"""
neuf = r"""| Atome (électrons de valence) | Liaisons | Doublets non liants |
|---|---|---|
| H ($1$) | $1$ | $0$ |
| C ($4$) | $4$ | $0$ |
| N ($5$) | $3$ | $1$ |
| O ($6$) | $2$ | $2$ |
| Cl ($7$) | $1$ | $3$ |"""
assert t.count(ancien) == 1
p.write_text(t.replace(ancien, neuf), encoding="utf-8")
print("ok")
