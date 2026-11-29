import pathlib
d = pathlib.Path(__file__).resolve().parent.parent
ancien = r"$(23 + 35) \times 1{,}67 \times 10^{-27} = 9{,}69 \times 10^{-26}$ kg, la masse des électrons étant négligeable."
neuf = "$$m = (23 + 35) \\times 1{,}67 \\times 10^{-27}$$\n$$m = 9{,}69 \\times 10^{-26}\\ \\text{kg}$$\nLa masse des électrons est négligeable."
for f in (d / "exercices.txt", d / "brouillon" / "e502c.txt"):
    t = f.read_text(encoding="utf-8")
    assert t.count(ancien) == 1, f
    f.write_text(t.replace(ancien, neuf), encoding="utf-8")
print("ok")
