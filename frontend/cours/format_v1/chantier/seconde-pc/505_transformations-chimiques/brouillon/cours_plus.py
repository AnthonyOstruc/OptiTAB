import pathlib
p = pathlib.Path(__file__).resolve().parent.parent / "cours_507.txt"
t = p.read_text(encoding="utf-8")
AJOUTS = [
 ("- Espèce spectatrice : le diazote, qui ne réagit pas.\n:::\n",
  r"""
::: exemple Un comprimé effervescent
Dans l’état initial, le verre contient de l’eau et un comprimé contenant de l’hydrogénocarbonate de sodium et de l’acide citrique. Dans l’état final, le comprimé a disparu, des bulles de dioxyde de carbone se sont dégagées et la solution contient de nouveaux ions. Les ions hydrogénocarbonate et l’acide ont réagi : ce sont les réactifs ; le dioxyde de carbone est l’un des produits ; l’eau du verre et les ions sodium sont spectateurs.
:::

::: attention Transformation physique ou chimique ?
Lors d’un changement d’état ou d’une dissolution, les espèces restent les mêmes : c’est une transformation physique. Lors d’une transformation chimique, de nouvelles espèces apparaissent. Un indice : un dégagement gazeux, un changement de couleur ou l’apparition d’un solide signalent souvent une transformation chimique, mais seule l’identification des espèces permet de conclure.
:::
"""),
 ("Les ions nitrate et sodium sont spectateurs.\n:::\n",
  r"""
::: exemple Ajuster pas à pas : la combustion de l’éthylène
On part de $\mathrm{C_2H_4 + O_2 \rightarrow CO_2 + H_2O}$.
- Carbone : $2$ à gauche, il faut $2\,\mathrm{CO_2}$.
- Hydrogène : $4$ à gauche, il faut $2\,\mathrm{H_2O}$.
- Oxygène : $2 \times 2 + 2 = 6$ atomes dans les produits, donc $3\,\mathrm{O_2}$.
On obtient $\mathrm{C_2H_4 + 3\,O_2 \rightarrow 2\,CO_2 + 2\,H_2O}$, et l’on vérifie : $2$ C, $4$ H et $6$ O de chaque côté.
:::
"""),
 ("Éléments : $1$ Zn et $2$ H de chaque côté. Charges : $2 \\times (+1) = +2$ à gauche et $+2$ à droite.\n:::\n",
  r"""
::: remarque Les états physiques
On peut préciser l’état physique de chaque espèce dans l’équation : $(s)$ pour un solide, $(l)$ pour un liquide, $(g)$ pour un gaz et $(aq)$ pour une espèce dissoute dans l’eau. Cette écriture aide à comprendre ce que l’on observe : un $(g)$ dans les produits annonce un dégagement gazeux, un $(s)$ l’apparition d’un solide.
:::
"""),
 ("- Produits : $3 \\times 0{,}10 = 0{,}30$ mol de $\\mathrm{CO_2}$ et $4 \\times 0{,}10 = 0{,}40$ mol d’eau.\n:::\n",
  r"""
::: methode Présenter le bilan
On résume l’état initial et l’état final dans un tableau. Pour l’exemple du propane :

| Espèce | État initial (mol) | État final (mol) |
|---|---|---|
| $\mathrm{C_3H_8}$ | $0{,}10$ | $0$ |
| $\mathrm{O_2}$ | $0{,}60$ | $0{,}10$ |
| $\mathrm{CO_2}$ | $0$ | $0{,}30$ |
| $\mathrm{H_2O}$ | $0$ | $0{,}40$ |
:::

::: exemple Un mélange stœchiométrique
Pour $\mathrm{2\,H_2 + O_2 \rightarrow 2\,H_2O}$, on mélange $0{,}40$ mol de dihydrogène et $0{,}20$ mol de dioxygène. Les quotients sont égaux : $\dfrac{0{,}40}{2} = \dfrac{0{,}20}{1} = 0{,}20$. Les deux réactifs disparaissent entièrement et il se forme $2 \times 0{,}20 = 0{,}40$ mol d’eau : le mélange est stœchiométrique.
:::
"""),
 ("il faut chauffer le four en permanence pour qu’elle se poursuive.\n:::\n",
  r"""
::: remarque Énergie et liaisons
Pendant une transformation chimique, des liaisons sont rompues dans les réactifs, ce qui demande de l’énergie, et de nouvelles liaisons se forment dans les produits, ce qui en libère. Si l’énergie libérée l’emporte, la transformation est exothermique ; sinon, elle est endothermique. C’est le cas des combustions, qui forment des liaisons très solides dans le dioxyde de carbone et dans l’eau.
:::
"""),
 ("Le réactif dont il ne reste rien est le réactif limitant.\n:::\n",
  r"""
::: remarque Adapter le programme
Pour une autre réaction, il suffit de modifier les deux dictionnaires. Avec `nu = {"H2": 2, "O2": 1}` et `n = {"H2": 0.40, "O2": 0.20}`, le programme trouve $x = 0{,}2$ et une quantité restante nulle pour les deux réactifs : le mélange est stœchiométrique.
:::
"""),
]
for a, b in AJOUTS:
    assert t.count(a) == 1, a[:70]
    t = t.replace(a, a + b)
p.write_text(t, encoding="utf-8")
print(len(t))
