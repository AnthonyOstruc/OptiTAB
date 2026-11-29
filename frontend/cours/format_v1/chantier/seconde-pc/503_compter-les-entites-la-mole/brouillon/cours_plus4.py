import pathlib
p = pathlib.Path(__file__).resolve().parent.parent / "cours_505.txt"
t = p.read_text(encoding="utf-8")
a = "avec $n$ en mol et $N_A$ en $\\text{mol}^{-1}$. Inversement, $N = n \\times N_A$.\n:::\n"
b = r"""
::: remarque Notation
On précise l’espèce entre parenthèses : $n(\text{H}_2\text{O})$ se lit « quantité de matière d’eau » et $N(\text{Fe})$ « nombre d’atomes de fer ». Cette notation évite toute confusion lorsque plusieurs espèces interviennent dans un même calcul.
:::
"""
assert t.count(a) == 1
t = t.replace(a, a + b)
p.write_text(t, encoding="utf-8")
print(len(t))
