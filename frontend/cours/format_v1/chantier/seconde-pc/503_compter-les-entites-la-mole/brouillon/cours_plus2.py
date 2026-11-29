import pathlib
p = pathlib.Path(__file__).resolve().parent.parent / "cours_505.txt"
t = p.read_text(encoding="utf-8")
AJOUTS = [
 ("Même un gramme de matière contient des dizaines de milliers de milliards de milliards d’atomes.\n:::\n",
  r"""
::: methode Calculer un nombre d’entités
1. **Calculer** la masse d’une entité à partir de sa formule.
2. **Convertir** la masse de l’échantillon dans la même unité (kg).
3. **Diviser** la masse de l’échantillon par celle d’une entité, et donner le résultat en écriture scientifique.
:::

::: exemple Le sel de régime
Le chlorure de potassium $\text{KCl}$ remplace parfois le sel de cuisine. Avec $m_{\text{K}} = 6{,}49 \times 10^{-26}$ kg et $m_{\text{Cl}} = 5{,}89 \times 10^{-26}$ kg, un ensemble $\text{KCl}$ (un ion $\text{K}^{+}$ et un ion $\text{Cl}^{-}$) a une masse de $1{,}238 \times 10^{-25}$ kg. Un gramme de ce sel contient donc :
$$N = \dfrac{1{,}0 \times 10^{-3}}{1{,}238 \times 10^{-25}} = 8{,}1 \times 10^{21}$$
ensembles $\text{KCl}$, soit $8{,}1 \times 10^{21}$ ions potassium et autant d’ions chlorure.
:::
"""),
 ("Un litre d’eau contient $55{,}5$ moles de molécules d’eau.\n:::\n",
  r"""
::: exemple Une goutte d’eau
Une goutte d’eau a une masse d’environ $0{,}050$ g, soit $5{,}0 \times 10^{-5}$ kg. Elle contient $N = \dfrac{5{,}0 \times 10^{-5}}{2{,}99 \times 10^{-26}} = 1{,}7 \times 10^{21}$ molécules, soit $n = 2{,}8 \times 10^{-3}$ mol : quelques millièmes de mole seulement.
:::
"""),
 ("3. **Vérifier** le sens : plus les entités sont lourdes, moins il y en a dans une masse donnée.\n:::\n",
  r"""
::: attention Les arrondis en cours de calcul
Dans un calcul en plusieurs étapes, on garde un chiffre de plus dans les résultats intermédiaires (ou on les laisse en mémoire dans la calculatrice) et l’on n’arrondit qu’à la fin, au nombre de chiffres significatifs des données.
:::
"""),
 ("doubler la masse double le nombre d’atomes.\n:::\n",
  r"""
::: remarque Adapter le programme
Pour un autre corps pur formé d’atomes, il suffit de changer `m_atome` : avec `m_atome = 9.27e-26` (fer), les mêmes masses donnent environ $0{,}2$, $0{,}4$ et $0{,}6$ mol. Pour calculer à l’inverse une masse, on écrirait `m = n * NA * m_atome`.
:::
"""),
]
for a, b in AJOUTS:
    assert t.count(a) == 1, a[:70]
    t = t.replace(a, a + b)
p.write_text(t, encoding="utf-8")
print(len(t))
