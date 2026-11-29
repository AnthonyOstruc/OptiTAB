import pathlib

p = pathlib.Path(__file__).resolve().parent.parent / "cours_516.txt"
s = p.read_text(encoding="utf-8")


def apres(ancre, ajout):
    global s
    assert s.count(ancre) == 1, ancre
    assert ajout.strip()[:40] not in s, ajout[:40]
    s = s.replace(ancre, ancre + ajout)


apres("""- **Au Soleil** : elle concentre la lumière en une petite tache brillante.
:::
""", """
::: remarque Ne pas confondre avec une lentille divergente
Une lentille dont les bords sont **plus épais** que le centre est **divergente** : elle écarte les rayons parallèles au lieu de les concentrer, et un texte vu à travers elle paraît plus petit. On la représente par un segment dont les pointes de flèche sont tournées vers l’intérieur. Elle n’est pas étudiée en Seconde, mais il faut savoir la reconnaître.
:::
""")

apres("""Il ne faut jamais regarder le Soleil à travers une lentille, cela détruirait la rétine.
:::
""", """
::: methode Mesurer une distance focale en classe
1. Placer la lentille sur un banc d’optique et viser un objet très éloigné (un arbre, un immeuble vu par la fenêtre).
2. Déplacer l’écran derrière la lentille jusqu’à obtenir l’image la plus nette.
3. Mesurer la distance entre la lentille et l’écran : l’objet étant très loin, l’image se forme pratiquement au foyer image, et cette distance est égale à $f'$.
:::

::: exemple Comparer deux loupes
Une loupe A a une distance focale de $3{,}0$ cm, une loupe B de $25$ cm. Des rayons parallèles à l’axe convergent à $3{,}0$ cm derrière A, mais seulement à $25$ cm derrière B : A dévie beaucoup plus la lumière, elle est **plus convergente**. Ses faces sont d’ailleurs plus bombées que celles de B.
:::
""")

apres("""5. **Mesurer** OA$'$ et A$'$B$'$, puis les convertir avec l’échelle.
:::
""", """
::: methode Choisir une échelle
1. Repérer la plus grande distance à représenter, objet et image compris.
2. Choisir une échelle simple ($1$ cm pour $2$, $5$ ou $10$ cm) pour que tout tienne sur la feuille.
3. Écrire l’échelle à côté du schéma, puis convertir chaque mesure faite sur la feuille avant de conclure.
:::

::: exemple Lire une construction à l’échelle
Sur une construction à l’échelle $1$ cm pour $5$ cm, on mesure OA$'$ $= 4{,}4$ cm et A$'$B$'$ $= 1{,}3$ cm. En réalité, l’image se forme à $4{,}4 \\times 5 = 22$ cm de la lentille et mesure $1{,}3 \\times 5 = 6{,}5$ cm.
:::
""")

apres("""Une lentille cachée en partie forme donc toujours l’image entière, seulement moins lumineuse.
:::
""", """
::: remarque Image nette, image floue
Si l’écran n’est pas exactement en A$'$, les rayons issus de B ne s’y rejoignent pas encore, ou se sont déjà séparés : chaque point de l’objet donne une petite tache et l’image est **floue**. On déplace l’écran jusqu’à obtenir les contours les plus fins : c’est la **mise au point**.
:::
""")

apres("""Avec les positions : $\\overline{OA} = -15$ cm et $\\overline{OA'} = 30$ cm, donc $\\gamma = \\dfrac{30}{-15} = -2$ : les deux méthodes concordent.
:::
""", """
::: exemple Une image réduite
Un objet de $5{,}0$ cm est placé à $40$ cm d’une lentille de distance focale $10$ cm ; la construction donne une image à $13{,}3$ cm derrière la lentille. Alors
$$\\gamma = \\dfrac{13{,}3}{-40} \\approx -0{,}33$$
L’image est renversée et environ trois fois plus petite que l’objet : elle mesure $0{,}33 \\times 5{,}0 \\approx 1{,}7$ cm.
:::
""")

apres("""et l’image reste sur la rétine : c’est l’**accommodation**.
:::
""", """
::: remarque Quand l’œil n’accommode plus assez
Avec l’âge, le cristallin perd sa souplesse : il ne se bombe plus assez pour former sur la rétine l’image d’un texte proche, qui devient floue. C’est la **presbytie**. Des lunettes à verres convergents apportent la convergence qui manque à l’œil pour voir de près.
:::
""")

apres("""on déplace la lentille par rapport au capteur.
:::
""", """
| Rôle | Œil | Appareil photo |
|---|---|---|
| régler la lumière | iris | diaphragme |
| former l’image | cornée et cristallin | objectif |
| recevoir l’image | rétine | capteur |
| mise au point | le cristallin se bombe | l’objectif avance ou recule |
""")

p.write_text(s, encoding="utf-8")
print("ok", len(s))
