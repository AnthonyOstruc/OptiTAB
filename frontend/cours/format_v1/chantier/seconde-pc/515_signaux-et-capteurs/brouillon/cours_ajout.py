import pathlib

p = pathlib.Path(__file__).resolve().parent.parent / "cours_517.txt"
s = p.read_text(encoding="utf-8")


def apres(ancre, ajout):
    global s
    assert s.count(ancre) == 1, ancre
    assert ajout.strip()[:40] not in s, ajout[:40]
    s = s.replace(ancre, ancre + ajout)


apres("""Inversement, $0{,}06$ A $= 60$ mA.
:::
""", """
::: remarque Quelques ordres de grandeur
- Tensions : une pile ronde fournit $1{,}5$ V, une pile plate $4{,}5$ V, une batterie de voiture $12$ V, une prise de courant $230$ V.
- Intensités : environ $20$ mA dans une diode électroluminescente, quelques centaines de milliampères dans une lampe de poche, une dizaine d’ampères dans un radiateur électrique.
:::
""")

apres("""et l’intensité principale est la somme des intensités des branches.
:::
""", """
::: attention Le signe dans la loi des mailles
Le signe d’une tension dépend du sens de parcours choisi, pas du dipôle. Si l’on parcourt la maille dans l’autre sens, tous les signes changent, mais on obtient la même tension : $-U_G + U_1 + U_L = 0$ donne encore $U_L = 3{,}5$ V.
:::
""")

apres("""ce qui se lit aussi sur la droite.
:::
""", """
::: remarque Le conducteur ohmique chauffe
Un conducteur ohmique traversé par un courant convertit l’énergie électrique reçue en énergie thermique : c’est l’**effet Joule**, utilisé dans les radiateurs, les grille-pain ou les bouilloires. Si l’intensité devient trop grande, il peut chauffer au point d’être détruit.
:::
""")

apres("""contrôlés par un thermomètre de référence).
2. Mesurer sa résistance à chaque fois, avec un ohmmètre ou avec $R = \\dfrac{U}{I}$.
3. Tracer la **courbe d’étalonnage** : la résistance en fonction de la grandeur mesurée.
4. Pour une mesure, relever la résistance du capteur, puis lire la valeur de la grandeur sur la courbe.
:::
""", """
::: remarque D’autres capteurs
Tous les capteurs ne sont pas résistifs : certains fournissent directement une **tension**, comme le capteur de pression des pneus d’une voiture, le capteur à effet Hall d’une boussole de téléphone ou un thermocouple de four. Le principe reste le même : une courbe d’étalonnage relie la grandeur électrique à la grandeur physique.
:::
""")

p.write_text(s, encoding="utf-8")
print("ok", len(s))
