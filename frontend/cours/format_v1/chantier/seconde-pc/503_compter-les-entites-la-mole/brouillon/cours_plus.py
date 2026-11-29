import pathlib
p = pathlib.Path(__file__).resolve().parent.parent / "cours_505.txt"
t = p.read_text(encoding="utf-8")
AJOUTS = [
 # ---- I
 ("on ne peut pas additionner les mantisses $3{,}34$ et $2{,}66$ directement.\n:::\n".replace("on ne", "On ne"),
  r"""
::: exemple La molécule d’ammoniac $\text{NH}_3$
Avec $m_{\text{N}} = 2{,}33 \times 10^{-26}$ kg :
$$m = 2{,}33 \times 10^{-26} + 3 \times 1{,}67 \times 10^{-27}$$
$$m = 2{,}83 \times 10^{-26}\ \text{kg}$$
:::

::: exemple Une grosse molécule : le glucose $\text{C}_6\text{H}_{12}\text{O}_6$
Avec $m_{\text{C}} = 1{,}99 \times 10^{-26}$ kg :
- carbone : $6 \times 1{,}99 \times 10^{-26} = 1{,}194 \times 10^{-25}$ kg ;
- hydrogène : $12 \times 1{,}67 \times 10^{-27} = 2{,}00 \times 10^{-26}$ kg ;
- oxygène : $6 \times 2{,}66 \times 10^{-26} = 1{,}596 \times 10^{-25}$ kg.
La somme vaut $m = 2{,}99 \times 10^{-25}$ kg : une molécule de glucose est dix fois plus lourde qu’une molécule d’eau.
:::

::: remarque Ordres de grandeur
La masse d’un atome va d’environ $10^{-27}$ kg (hydrogène) à quelques $10^{-25}$ kg (atomes les plus lourds). Les petites molécules ont une masse de l’ordre de $10^{-26}$ kg. Un résultat très éloigné de ces valeurs signale une erreur de calcul.
:::
"""),
 # ---- II
 ("Pour manipuler de tels nombres plus commodément, on les regroupe en paquets.\n:::\n",
  r"""
::: exemple Les atomes d’un gramme de carbone
Masse de l’échantillon : $1{,}0$ g $= 1{,}0 \times 10^{-3}$ kg.
$$N = \dfrac{1{,}0 \times 10^{-3}}{1{,}99 \times 10^{-26}}$$
$$N = 5{,}0 \times 10^{22}\ \text{atomes}$$
Même un gramme de matière contient des dizaines de milliers de milliards de milliards d’atomes.
:::
"""),
 # ---- III
 ("qui contient $2$ mol d’atomes d’oxygène.\n:::\n",
  r"""
::: exemple Du nombre d’entités à la quantité de matière
Un échantillon contient $1{,}5 \times 10^{24}$ molécules de glucose :
$$n = \dfrac{1{,}5 \times 10^{24}}{6{,}02 \times 10^{23}} = 2{,}5\ \text{mol}$$
Inversement, $0{,}20$ mol d’atomes de fer représentent $N = 0{,}20 \times 6{,}02 \times 10^{23} = 1{,}2 \times 10^{23}$ atomes.
:::

::: propriete Atomes contenus dans les molécules
Si une molécule contient $k$ atomes d’une sorte, une mole de ces molécules contient $k$ moles de ces atomes. Par exemple, $1$ mol de glucose $\text{C}_6\text{H}_{12}\text{O}_6$ contient $6$ mol d’atomes de carbone, $12$ mol d’atomes d’hydrogène et $6$ mol d’atomes d’oxygène.
:::

::: remarque Un peu d’histoire
Le nom de la constante rend hommage au savant italien Amedeo Avogadro (1776–1856), qui a supposé que des volumes égaux de gaz contiennent le même nombre de molécules. La mole est l’une des sept unités de base du Système international ; depuis $2019$, elle est définie par la valeur exacte de $N_A$.
:::
"""),
 # ---- IV
 ("On se tromperait d’un facteur $1\\,000$.\n:::\n".replace("On se", "on se"),
  r"""
::: exemple Neuf grammes de glucose
Une molécule de glucose a une masse $m_{\text{entité}} = 2{,}99 \times 10^{-25}$ kg ; l’échantillon a une masse $m = 9{,}0$ g $= 9{,}0 \times 10^{-3}$ kg.
$$N = \dfrac{9{,}0 \times 10^{-3}}{2{,}99 \times 10^{-25}} = 3{,}0 \times 10^{22}$$
$$n = \dfrac{3{,}0 \times 10^{22}}{6{,}02 \times 10^{23}} = 5{,}0 \times 10^{-2}\ \text{mol}$$
:::

::: methode Contrôler un résultat
1. **Vérifier** l’unité : $N$ est sans unité, $n$ s’exprime en mol.
2. **Vérifier** l’ordre de grandeur : quelques grammes d’une espèce courante correspondent en général à une quantité comprise entre $0{,}01$ et $1$ mol environ.
3. **Vérifier** le sens : plus les entités sont lourdes, moins il y en a dans une masse donnée.
:::
"""),
 # ---- V
 ("à l’échelle des atomes, c’est une petite quantité, de l’ordre de quelques grammes.\n:::\n",
  r"""
::: definition Masse d’une mole : quelques valeurs
| Espèce | Entité | Masse d’une mole |
|---|---|---|
| hydrogène | atome H | $1{,}0$ g |
| carbone | atome C | $12{,}0$ g |
| eau | molécule $\text{H}_2\text{O}$ | $18{,}0$ g |
| soufre | atome S | $32{,}0$ g |
| glucose | molécule $\text{C}_6\text{H}_{12}\text{O}_6$ | $180$ g |
:::

::: attention Une mole n’a pas une masse fixe
Une mole est un nombre d’entités, pas une masse : une mole de glucose pèse quinze fois plus qu’une mole de carbone, mais les deux contiennent le même nombre d’entités.
:::

::: remarque À quoi sert de compter en moles ?
Lors d’une transformation chimique, les entités réagissent dans des proportions précises en nombre : par exemple, une molécule de méthane réagit avec deux molécules de dioxygène. Raisonner en moles permet de mélanger les réactifs dans les bonnes proportions, ce que l’on étudiera dans le chapitre sur les transformations chimiques.
:::
"""),
]
for a, b in AJOUTS:
    assert t.count(a) == 1, a[:70]
    t = t.replace(a, a + b)
p.write_text(t, encoding="utf-8")
print(len(t))
