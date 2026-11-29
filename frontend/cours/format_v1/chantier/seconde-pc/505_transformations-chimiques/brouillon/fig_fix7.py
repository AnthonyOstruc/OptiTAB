import pathlib
p = pathlib.Path(__file__).resolve().parent.parent / "figures" / "figures.py"
t = p.read_text(encoding="utf-8")
R = [
 ("R6 = [0.32 * min(v, V6_STOECH) / 5 for v in V6]     # rayon du ballon (cm) : proportionnel au gaz formé",
  "R6 = [0.62 * (min(v, V6_STOECH) / V6_STOECH) ** (1 / 3) for v in V6]   # volume du ballon proportionnel au gaz formé : rayon en racine cubique"),
 ("        x = 2.0 * i\n        s += f\"\\fill[otNavy!10]",
  "        x = 2.4 * i\n        s += f\"\\fill[otNavy!10]"),
 ("            s += f\"\\node[legV,anchor=north] at ({x:.2f},-0.55) {{{lim}}};\n\"",
  "            s += f\"\\node[legV,anchor=base] at ({x:.2f},-0.95) {{{lim}}};\n\""),
 ("T7 = [(\"A\", \"acide chlorhydrique\\\\+ soude\", 20, 27), (\"B\", \"bicarbonate\\\\+ acide citrique\", 20, 13),\n      (\"C\", \"zinc + sulfate\\\\de cuivre\", 20, 26)]",
  "T7 = [(\"A\", \"acide\\\\chlorhydrique\\\\+ soude\", 20, 27), (\"B\", \"bicarbonate\\\\+ acide\\\\citrique\", 20, 13),\n      (\"C\", \"zinc +\\\\sulfate\\\\de cuivre\", 20, 26)]"),
 ("anchor=north] at ({x:.2f},-1.0) {{{'exothermique'",
  "anchor=north] at ({x:.2f},-1.5) {{{'exothermique'"),
]
for a, b in R:
    n = t.count(a)
    if n != 1:
        print("PROBLÈME", n, a[:70])
        continue
    t = t.replace(a, b)
p.write_text(t, encoding="utf-8")
print("fini")
