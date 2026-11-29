import pathlib
p = pathlib.Path(__file__).resolve().parent.parent / "figures" / "figures.py"
t = p.read_text(encoding="utf-8")
R = [
 ('    s += "\\\\node[legN,anchor=south] at (axis cs:205,2) {fusion};\\n"\n    s += "\\\\node[legN,anchor=north] at (axis cs:205,-3) {$334$ kJ};\\n"',
  '    s += "\\\\node[legN,anchor=north west] at (axis cs:300,-4) {fusion : $334$ kJ};\\n"'),
 ('    s += "\\\\node[legG,anchor=west] at (axis cs:620,40) {eau liquide};\\n"', '    s += "\\\\node[legG,anchor=west] at (axis cs:720,40) {eau liquide};\\n"'),
 ('    s += "\\\\node[legG,anchor=west] at (axis cs:60,-18) {glace};\\n"\n', ''),
 # situations : cadres plus larges
 ("        x, y = 3.4 * (k % 2), -2.3 * (k // 2)\n        s += f\"\\\\filldraw[fill=otNavy!4,draw=otNavy!50,line width=0.6pt,rounded corners=4pt] ({x - 1.5:.2f},{y - 0.95:.2f}) rectangle ({x + 1.5:.2f},{y + 0.95:.2f});\\n\"",
  "        x, y = 3.9 * (k % 2), -2.3 * (k // 2)\n        s += f\"\\\\filldraw[fill=otNavy!4,draw=otNavy!50,line width=0.6pt,rounded corners=4pt] ({x - 1.8:.2f},{y - 0.95:.2f}) rectangle ({x + 1.8:.2f},{y + 0.95:.2f});\\n\""),
]
for a, b in R:
    n = t.count(a)
    if n != 1:
        print("PROBLÈME", n, a[:70])
    t = t.replace(a, b)
p.write_text(t, encoding="utf-8")
print("fini")
