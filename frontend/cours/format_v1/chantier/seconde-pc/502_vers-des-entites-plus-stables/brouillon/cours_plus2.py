import pathlib
p = pathlib.Path(__file__).resolve().parent.parent / "cours_504.txt"
t = p.read_text(encoding="utf-8")
a = "deux $\\text{K}^{+}$ pour un $\\text{S}^{2-}$ : $\\text{K}_2\\text{S}$.\n:::\n"
b = r"""
::: exemple Avec des ions polyatomiques
- Nitrate de potassium : $\text{K}^{+}$ et $\text{NO}_3^{-}$ ; $+1 - 1 = 0$ : formule $\text{KNO}_3$.
- Sulfate d’ammonium : il faut deux ions $\text{NH}_4^{+}$ pour compenser un ion $\text{SO}_4^{2-}$ : formule $(\text{NH}_4)_2\text{SO}_4$, avec des parenthèses car l’ion ammonium est répété.
:::
"""
assert t.count(a) == 1
t = t.replace(a, a + b)
p.write_text(t, encoding="utf-8")
print(len(t))
