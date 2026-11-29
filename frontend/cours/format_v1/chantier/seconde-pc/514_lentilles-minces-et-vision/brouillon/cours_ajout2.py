import pathlib

p = pathlib.Path(__file__).resolve().parent.parent / "cours_516.txt"
s = p.read_text(encoding="utf-8")


def apres(ancre, ajout):
    global s
    assert s.count(ancre) == 1, ancre
    assert ajout.strip()[:40] not in s, ajout[:40]
    s = s.replace(ancre, ancre + ajout)


apres("""Le cristallin de l’œil utilise cette propriété : il se bombe pour voir de près.
:::
""", """
::: remarque Le retour inverse de la lumière
La lumière peut parcourir le même trajet dans les deux sens. Un rayon parallèle à l’axe ressort par F$'$ ; inversement, un rayon qui arrive en passant par F ressort parallèle à l’axe. Les deux foyers jouent des rôles symétriques, d’où leurs positions symétriques par rapport à O.
:::
""")

apres("""Elle est toujours **renversée** par rapport à l’objet.
:::
""", """
::: remarque Pourquoi l’image est-elle renversée ?
Le rayon issu du haut de l’objet traverse O sans être dévié : il continue en descendant et atteint l’écran sous l’axe. Le haut de l’objet donne donc le bas de l’image, et sa gauche donne la droite : l’image est renversée dans les deux sens. C’est pourquoi on place les diapositives tête en bas dans un projecteur.
:::
""")

apres("""Le grandissement n’a pas d’unité.
:::
""", """
::: attention Le signe des distances
$\\overline{OA}$ est négatif quand l’objet est avant la lentille. Oublier ce signe donne un grandissement positif, donc une image droite, ce qui est impossible pour une image réelle donnée par une seule lentille.
:::
""")

p.write_text(s, encoding="utf-8")
print("ok", len(s))
