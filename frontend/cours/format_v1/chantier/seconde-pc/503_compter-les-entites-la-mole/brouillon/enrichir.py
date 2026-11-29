import pathlib
p = pathlib.Path(__file__).resolve().parent.parent / "exercices.txt"
t = p.read_text(encoding="utf-8")
A = [
 ("::: etape Valeur\n$1{,}99 + 5{,}32 = 7{,}31$, donc $m = 7{,}31 \\times 10^{-26}$ kg.\n:::\n",
  "\n::: etape Ordre de grandeur\nLe résultat est bien de l’ordre de $10^{-26}$ kg, comme pour les autres petites molécules.\n:::\n"),
 ("::: etape Écriture scientifique\n$N = 1{,}2 \\times 10^{24}$, avec deux chiffres significatifs comme la donnée $2{,}0$ mol.\n:::\n",
  "\n::: etape Vérification\nDeux moles, ce sont deux paquets de $6{,}02 \\times 10^{23}$ : le résultat est bien le double de $N_A$.\n:::\n"),
 ("::: etape Valeur\n$N = 6{,}0 \\times 10^{22}$ atomes, avec deux chiffres significatifs.\n:::\n",
  "\n::: etape Ordre de grandeur\nQuelques grammes de matière contiennent de l’ordre de $10^{22}$ atomes : le résultat est vraisemblable.\n:::\n"),
 ("::: etape Valeur\n$N = 1{,}0 \\times 10^{22}$ molécules.\n:::\n",
  "\n::: etape Interprétation\nUne molécule de saccharose contient $45$ atomes : elle est lourde, ce qui explique un nombre de molécules plus faible que le nombre d’atomes d’un métal de même masse.\n:::\n"),
 ("::: etape Arrondi\n$N = 1{,}5 \\times 10^{23}$ atomes (deux chiffres significatifs, comme $0{,}25$).\n:::\n",
  "\n::: etape Vérification\nUn quart de mole contient un quart de $6{,}02 \\times 10^{23}$ atomes, soit environ $1{,}5 \\times 10^{23}$ : c’est cohérent.\n:::\n"),
 ("::: etape Quantité de matière\n$n = \\dfrac{1{,}08 \\times 10^{23}}{6{,}02 \\times 10^{23}} = 0{,}179$ mol.\n:::\n",
  "\n::: etape Ordre de grandeur\nUne mole de fer a une masse de $55{,}8$ g : dix grammes en représentent bien moins d’un cinquième.\n:::\n"),
 ("::: etape Valeur\n$N = 3{,}8 \\times 10^{25}$ molécules.\n:::\n",
  "\n::: etape Ordre de grandeur\nDeux kilogrammes, c’est beaucoup de matière : $N$ est bien plus grand que $N_A$, la bouteille contient de nombreuses moles.\n:::\n"),
 ("::: etape Valeur\n$N = 6{,}2 \\times 10^{22}$ ensembles $\\text{NaCl}$.\n:::\n",
  "\n::: etape Ions\nChaque ensemble contient un ion $\\text{Na}^{+}$ et un ion $\\text{Cl}^{-}$ : il y a $6{,}2 \\times 10^{22}$ ions de chaque sorte.\n:::\n"),
 ("::: etape Sens\nC’est la somme des masses des atomes de la molécule.\n:::\n",
  "\n::: etape Vérification\nAvec $9$ atomes, dont $6$ atomes d’hydrogène très légers, on attend quelques $10^{-26}$ kg : c’est bien le cas.\n:::\n"),
 ("::: etape Valeur\n$N = 1{,}99 \\times 10^{21}$ molécules.\n:::\n",
  "\n::: etape Comparaison\nUn morceau de sucre de $5{,}7$ g contient environ $1{,}0 \\times 10^{22}$ molécules : le comprimé, onze fois moins lourd et formé de molécules plus légères, en contient environ cinq fois moins.\n:::\n"),
 ("::: etape Valeur\n$N = 9{,}2 \\times 10^{21}$ atomes.\n:::\n",
  "\n::: etape Ordre de grandeur\nLes atomes d’or sont lourds : quelques grammes n’en contiennent « que » de l’ordre de $10^{22}$.\n:::\n"),
 ("::: etape Valeur\n$N = 6{,}01 \\times 10^{22}$ ensembles.\n:::\n",
  "\n::: etape Ions\nLe bâton contient donc $6{,}01 \\times 10^{22}$ ions calcium et autant d’ions carbonate.\n:::\n"),
]
for a, b in A:
    assert t.count(a) == 1, (t.count(a), a[:60])
    t = t.replace(a, a + b)
p.write_text(t, encoding="utf-8")
print("ok", len(A))
