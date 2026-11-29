import pathlib
p = pathlib.Path(__file__).resolve().parent.parent / "cours_505.txt"
t = p.read_text(encoding="utf-8")
AJOUTS = [
 ("Un résultat très éloigné de ces valeurs signale une erreur de calcul.\n:::\n",
  r"""
::: attention Lire correctement une formule
Un indice ne porte que sur le symbole qui le précède : dans $\text{H}_2\text{O}$, il y a $2$ atomes d’hydrogène et $1$ seul atome d’oxygène. Dans $(\text{NH}_4)_2\text{SO}_4$, l’indice $2$ placé après la parenthèse multiplie tout le groupe : $2$ atomes d’azote et $8$ atomes d’hydrogène.
:::
"""),
 ("une mole de soufre $32{,}0$ g. Les quantités de matière permettent ainsi de comparer des nombres d’entités, et non des masses.\n:::\n",
  r"""
::: exemple Une mole d’eau dans une cuillère
Une mole d’eau a une masse de $18{,}0$ g. Comme un millilitre d’eau a une masse d’environ $1$ g, une mole d’eau occupe environ $18$ mL : à peine plus qu’une cuillère à soupe. Elle contient pourtant $6{,}02 \times 10^{23}$ molécules.
:::
"""),
]
for a, b in AJOUTS:
    assert t.count(a) == 1, a[:70]
    t = t.replace(a, a + b)
p.write_text(t, encoding="utf-8")
print(len(t))
