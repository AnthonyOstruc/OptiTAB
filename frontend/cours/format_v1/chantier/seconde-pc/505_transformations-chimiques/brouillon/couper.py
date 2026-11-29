import pathlib
p = pathlib.Path(__file__).resolve().parent.parent / "exercices.txt"
t = p.read_text(encoding="utf-8")
R = [
 ("$\\mathrm{Mg(s) + 2\\,H^+(aq) \\rightarrow Mg^{2+}(aq) + H_2(g)}$.\n",
  "$$\\mathrm{Mg(s) + 2\\,H^+(aq) \\rightarrow Mg^{2+}(aq) + H_2(g)}$$\n"),
 ("$m = 1{,}20 \\times 10^{23} \\times 7{,}31 \\times 10^{-26} = 8{,}8 \\times 10^{-3}$ kg, soit $8{,}8$ g.",
  "$$m = 1{,}20 \\times 10^{23} \\times 7{,}31 \\times 10^{-26}$$\n$$m = 8{,}8 \\times 10^{-3}\\ \\text{kg}$$\nsoit $8{,}8$ g."),
 ("La réaction est : $\\mathrm{HCO_3^-(aq) + CH_3COOH(aq) \\rightarrow CO_2(g) + H_2O(l) + CH_3COO^-(aq)}$.",
  "La réaction est :\n$$\\mathrm{HCO_3^-(aq) + CH_3COOH(aq) \\rightarrow}$$\n$$\\mathrm{CO_2(g) + H_2O(l) + CH_3COO^-(aq)}$$\n"),
 ("$m = 2{,}41 \\times 10^{23} \\times 9{,}27 \\times 10^{-26} = 2{,}2 \\times 10^{-2}$ kg, soit $22$ g.",
  "$$m = 2{,}41 \\times 10^{23} \\times 9{,}27 \\times 10^{-26}$$\n$$m = 2{,}2 \\times 10^{-2}\\ \\text{kg}$$\nsoit $22$ g."),
 ("$m(\\mathrm{H_2}) = 2 \\times 1{,}67 \\times 10^{-27} = 3{,}34 \\times 10^{-27}$ kg.",
  "$m(\\mathrm{H_2}) = 2 \\times 1{,}67 \\times 10^{-27}$, soit $3{,}34 \\times 10^{-27}$ kg."),
 ("$(3{,}82 + 6{,}99) \\times 10^{-26} = 1{,}081 \\times 10^{-25}$ kg.",
  "$3{,}82 + 6{,}99 = 10{,}81$, soit $1{,}081 \\times 10^{-25}$ kg."),
 ("$N = \\dfrac{6{,}5 \\times 10^{-2}}{1{,}081 \\times 10^{-25}} = 6{,}0 \\times 10^{23}$.",
  "$$N = \\dfrac{6{,}5 \\times 10^{-2}}{1{,}081 \\times 10^{-25}}$$\n$$N = 6{,}0 \\times 10^{23}$$"),
]
for a, b in R:
    n = t.count(a)
    if n != 1:
        print("PROBLÈME", n, a[:60])
        continue
    t = t.replace(a, b)
p.write_text(t, encoding="utf-8")
print("fini")
