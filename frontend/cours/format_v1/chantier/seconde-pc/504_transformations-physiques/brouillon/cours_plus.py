import pathlib
p = pathlib.Path(__file__).resolve().parent.parent / "cours_506.txt"
t = p.read_text(encoding="utf-8")
AJOUTS = [
 ("Seuls leur disposition et leur mouvement changent.\n:::\n",
  r"""
::: exemple Pourquoi la glace flotte
En général, un corps est plus dense à l’état solide qu’à l’état liquide. L’eau fait exception : sa masse volumique vaut $1{,}00$ g/mL à l’état liquide et environ $0{,}92$ g/mL à l’état solide. Les molécules d’eau de la glace sont ordonnées mais un peu plus espacées que dans l’eau liquide : c’est pourquoi les glaçons et les icebergs flottent.
:::
"""),
 ("Le gaz d’un briquet, comprimé dans le réservoir : liquéfaction.\n:::\n",
  r"""
::: exemple Le cycle de l’eau
L’eau des océans s’évapore sous l’effet du rayonnement solaire (vaporisation). En altitude, la vapeur se refroidit et forme les gouttelettes des nuages (liquéfaction) ; dans les nuages très froids, elle peut former directement des cristaux de glace (condensation). La pluie gèle parfois en grêle (solidification), et la neige fond au printemps (fusion). Toutes ces étapes sont des transformations physiques de la même espèce, l’eau.
:::
"""),
 ("mais la masse reste égale à $1{,}0$ kg.\n:::\n",
  r"""
::: attention Fondre ou se dissoudre ?
On dit souvent que le sucre « fond » dans le café : c’est un abus de langage. Le sucre se **dissout** dans l’eau, il ne passe pas à l’état liquide ; une fusion du sucre demanderait une température de plus de $180$ °C. La dissolution n’est pas un changement d’état.
:::
"""),
 ("« Endothermique » ne veut pas dire « qui chauffe » : un glaçon qui fond reçoit de l’énergie, et c’est son entourage qui se refroidit.\n:::\n",
  r"""
::: remarque Le réfrigérateur
Dans un réfrigérateur, un fluide circule dans un circuit fermé. Il se vaporise dans les tuyaux situés à l’intérieur, ce qui prélève de l’énergie aux aliments ; il se liquéfie dans la grille située à l’arrière de l’appareil, ce qui cède de l’énergie à la pièce. C’est pourquoi l’arrière d’un réfrigérateur est tiède.
:::
"""),
 ("On peut ensuite convertir le résultat en kilojoules : $3{,}0 \\times 10^{4}$ J $= 30$ kJ.\n:::\n",
  r"""
::: methode Calculer une masse ou une énergie massique
- Si l’on connaît $Q$ et $L$, la masse qui change d’état vaut $m = \dfrac{Q}{L}$.
- Si l’on connaît $Q$ et $m$ (par exemple grâce à une mesure), on retrouve l’énergie massique : $L = \dfrac{Q}{m}$.
:::

::: exemple Quelle masse d’eau vaporisée ?
Une plaque de cuisson fournit $1{,}13 \times 10^{5}$ J à de l’eau qui bout. La masse d’eau vaporisée vaut :
$$m = \dfrac{1{,}13 \times 10^{5}}{2{,}26 \times 10^{6}} = 5{,}0 \times 10^{-2}\ \text{kg}$$
soit $50$ g d’eau.
:::

::: exemple Mesurer l’énergie massique de fusion
Au laboratoire, on mesure qu’il faut $3{,}3 \times 10^{4}$ J pour faire fondre $0{,}10$ kg de glace. On en déduit :
$$L_{\text{fus}} = \dfrac{3{,}3 \times 10^{4}}{0{,}10} = 3{,}3 \times 10^{5}\ \text{J/kg}$$
en accord avec la valeur des tables.
:::
"""),
 ("on retrouve $L_{\\text{fus}} = 3{,}34 \\times 10^{5}$ J/kg.\n:::\n",
  r"""
::: exemple La durée d’un palier
Si l’on chauffe avec une puissance constante $P$, la durée d’un palier vaut $t = \dfrac{Q}{P}$. Avec un réchaud de $1{,}0$ kW, la fusion de $1{,}0$ kg de glace dure environ $\dfrac{3{,}34 \times 10^{5}}{1{,}0 \times 10^{3}} = 3{,}3 \times 10^{2}$ s, soit un peu plus de $5$ minutes ; son ébullition complète dure près de $38$ minutes.
:::
"""),
]
for a, b in AJOUTS:
    assert t.count(a) == 1, a[:70]
    t = t.replace(a, a + b)
p.write_text(t, encoding="utf-8")
print(len(t))
