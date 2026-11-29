import pathlib
p = pathlib.Path(__file__).resolve().parent.parent / "cours_504.txt"
t = p.read_text(encoding="utf-8")
AJOUTS = [
 ("Il devient l’ion $\\text{O}^{2-}$.\n:::\n",
  r"""
::: attention Un ion reste le même élément
En perdant ou en gagnant des électrons, un atome ne change pas de noyau : il garde son numéro atomique $Z$. L’ion $\text{Mg}^{2+}$ a la configuration électronique du néon, mais ce n’est pas du néon : il possède toujours $12$ protons.
:::
"""),
 ("Charge : $(11 - 10) \\times e = +e$.\n:::\n",
  r"""
::: remarque Des ions dans la vie courante
Les ions sont partout : l’étiquette d’une eau minérale indique sa teneur en ions calcium $\text{Ca}^{2+}$, magnésium $\text{Mg}^{2+}$ ou sulfate $\text{SO}_4^{2-}$ ; le sel de cuisine est formé d’ions sodium et chlorure ; nos nerfs transmettent les messages grâce à des ions sodium et potassium.
:::
"""),
 ("une triple liaison $\\text{N}\\equiv\\text{N}$, plus un doublet non liant sur chaque atome.\n:::\n",
  r"""
::: exemple Une molécule à deux carbones : l’éthane $\text{C}_2\text{H}_6$
Chaque atome de carbone doit former $4$ liaisons : une avec l’autre carbone et trois avec des atomes d’hydrogène. Le schéma de Lewis compte donc $1 + 3 + 3 = 7$ doublets liants et aucun doublet non liant. Autour de chaque carbone : $4$ doublets, soit $8$ électrons ; autour de chaque hydrogène : $2$ électrons.
:::
"""),
 ("Pour séparer ses trois atomes, il faut $2 \\times 4{,}8 = 9{,}6$ eV.\n:::\n",
  r"""
::: attention Rompre une liaison demande de l’énergie
Il faut toujours **fournir** de l’énergie pour rompre une liaison ; former une liaison en **libère**. Une molécule ne se casse donc pas spontanément : il faut la chauffer, l’éclairer avec une lumière assez énergétique ou la faire réagir.
:::
"""),
]
for a, b in AJOUTS:
    assert t.count(a) == 1, a[:60]
    t = t.replace(a, a + b)
p.write_text(t, encoding="utf-8")
print(len(t))
