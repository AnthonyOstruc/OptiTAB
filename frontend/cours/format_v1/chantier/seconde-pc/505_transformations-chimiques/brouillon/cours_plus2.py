import pathlib
p = pathlib.Path(__file__).resolve().parent.parent / "cours_507.txt"
t = p.read_text(encoding="utf-8")
a = "- L’**état final** est l’état du système quand la transformation est terminée.\n:::\n"
b = r"""
::: exemple Décrire un état initial
Dans un bécher, on verse de la poudre de fer dans une solution bleue de sulfate de cuivre. L’état initial se décrit ainsi : $5{,}0 \times 10^{-2}$ mol de fer solide, $2{,}0 \times 10^{-2}$ mol d’ions cuivre $\mathrm{Cu^{2+}}$ et autant d’ions sulfate dans l’eau, à $20$ °C et sous la pression atmosphérique. Dans l’état final, un dépôt rouge de cuivre est apparu et la solution est devenue vert pâle : des ions fer $\mathrm{Fe^{2+}}$ se sont formés.
:::
"""
assert t.count(a) == 1
t = t.replace(a, a + b)
p.write_text(t, encoding="utf-8")
print(len(t))
