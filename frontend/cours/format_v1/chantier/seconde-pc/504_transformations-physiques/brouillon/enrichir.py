import pathlib
p = pathlib.Path(__file__).resolve().parent.parent / "exercices.txt"
t = p.read_text(encoding="utf-8")
A = [
 ("::: etape Arrondi\nLa masse a deux chiffres significatifs : $Q = 8{,}4 \\times 10^{3}$ J.\n:::\n",
  "\n::: etape Ordre de grandeur\nUn glaçon pèse environ $40$ fois moins qu’un kilogramme : il faut environ $40$ fois moins que $3{,}34 \\times 10^{5}$ J.\n:::\n"),
 ("::: etape Valeur\n$t = 5{,}7 \\times 10^{2}$ s, soit environ $9{,}4$ minutes.\n:::\n",
  "\n::: etape Vraisemblance\nUne bouilloire met environ deux minutes pour porter l’eau à ébullition ; la vaporiser entièrement prend bien plus longtemps, car $L_{\\text{vap}}$ est très grande.\n:::\n"),
 ("::: etape Valeur\n$P = 2{,}0 \\times 10^{2}$ W.\n:::\n",
  "\n::: etape Comparaison\nAu repos, le corps humain libère environ $100$ W : pendant l’effort, la transpiration évacue à elle seule deux fois plus.\n:::\n"),
 ("::: etape Conversion\n$835$ s, soit environ $14$ minutes.\n:::\n",
  "\n::: etape Remarque\nEn réalité, il faut aussi refroidir l’eau jusqu’à $0$ °C avant qu’elle commence à geler : la durée totale est plus longue.\n:::\n"),
]
for a, b in A:
    assert t.count(a) == 1, a[:60]
    t = t.replace(a, a + b)
p.write_text(t, encoding="utf-8")
print("ok")
