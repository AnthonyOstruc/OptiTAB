import pathlib
p = pathlib.Path(__file__).resolve().parent.parent / "cours_506.txt"
t = p.read_text(encoding="utf-8")
AJOUTS = [
 ("avec une masse dix fois plus grande, il faut dix fois plus d’énergie.\n:::\n",
  r"""
::: remarque Adapter le programme
Pour une autre espèce, il suffit de changer les énergies massiques : avec `L_vap = 8.4e5`, le programme donne l’énergie nécessaire pour vaporiser de l’éthanol. Pour obtenir les résultats en kilojoules, on peut diviser `Q_fus` et `Q_vap` par $1\,000$ avant de les afficher.
:::
"""),
 ("ce qui maintient leur température vers $0$ °C.\n:::\n",
  r"""
::: methode Reconnaître un échange d’énergie
1. **Nommer** le changement d’état.
2. **Se demander** si les entités s’éloignent (fusion, vaporisation, sublimation) ou se rapprochent (transformations inverses).
3. **Conclure** : entités qui s’éloignent, énergie reçue (endothermique) ; entités qui se rapprochent, énergie cédée (exothermique).
:::
"""),
]
for a, b in AJOUTS:
    assert t.count(a) == 1, a[:70]
    t = t.replace(a, a + b)
p.write_text(t, encoding="utf-8")
print(len(t))
