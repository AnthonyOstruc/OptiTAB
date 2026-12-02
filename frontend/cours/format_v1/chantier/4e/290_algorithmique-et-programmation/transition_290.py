# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 290 (30/11) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). Consigne du 30/11 : 10 exercices au plus, qui couvrent tout.
SAUVEGARDE = "avant_transition_20261130"

_D = "10 exercices max (consigne du 30/11) : "
RETIRES = {
    3713: _D + "lire un script de tracé (carré), repris par 3725 et 3732",
    3715: _D + "boucle qui additionne, comme 3718 et 3729 (compteur, accumulation)",
    3717: _D + "coordonnées et Pythagore, repris par 3724 (question 4)",
    3719: _D + "orientation et déplacements, repris par 3720, 3724 et 3725",
    3721: _D + "étoile : angle total, comme 3720 (question 4)",
    3722: _D + "boucles imbriquées : carrés, comme 3732 (bloc dans une boucle)",
    3723: _D + "programmes équivalents, repris par 3714 et 3733 (démonstration)",
    3726: _D + "messages entre lutins, repris par 3733 (question 6)",
    3728: _D + "spirale : variable dans une boucle, comme 3732",
    3730: _D + "programme de calcul (conversion), comme 3714",
    3731: _D + "robot et Pythagore, comme 3724",
}

REMPLACE = [
    # ---------------------------------------------------------------- 3714 : le tableau devient une image
    (3714, """::: etape Tableau d'exécution
| Bloc exécuté | x | y |
|---|---|---|
| mettre x à réponse | $4$ | — |
| mettre y à x ∗ 3 | $4$ | $4 \\times 3 = 12$ |
| mettre y à y − 5 | $4$ | $12 - 5 = 7$ |
:::""", """::: etape Tableau d'exécution
y vaut $4 \\times 3 = 12$, puis $12 - 5 = 7$.
:::"""),
    (3714, """« mettre y à y − 5 » remplace y par $y - 5$ ; « ajouter −5 à y » augmente y de $-5$, c'est-à-dire lui retire $5$ : les deux blocs font la même chose.""",
     """« ajouter −5 à y » retire $5$ à y, comme « mettre y à y − 5 »."""),
    (3714, """quel que soit le nombre choisi.
:::
""", """quel que soit le nombre choisi.
:::

::: retenir
« mettre » **remplace** la valeur d'une variable ; « ajouter » la **modifie**.
:::
"""),
    # ---------------------------------------------------------------- 3716
    (3716, """On teste la condition « réponse > 17 » : si elle est vraie, on exécute la partie « alors » ; sinon, la partie « sinon ». Une seule des deux branches est exécutée.""",
     """Si « réponse > 17 » est vraie, on exécute « alors » ; sinon, « sinon ». Une seule branche est exécutée."""),
    (3716, """Pour des nombres entiers, « être plus grand que $17$ » revient à « ne pas être plus petit que $18$ ». La condition « réponse < 18 » est vraie pour les mineurs ; sa négation « non (réponse < 18) » est vraie pour les majeurs.""",
     """« réponse < 18 » est vraie pour les mineurs ; sa négation « non (réponse < 18) » l'est pour les majeurs."""),
    (3716, """Dans « alors », on place « si réponse > 64 alors dire Tarif senior sinon dire Tu es majeur. ». On teste : $70$ donne « Tarif senior », $64$ donne « Tu es majeur. », $12$ donne « Tu es mineur. ».""",
     """On teste : $70$ donne « Tarif senior », $64$ « Tu es majeur. » et $12$ « Tu es mineur. »."""),
    # ---------------------------------------------------------------- 3718 : le tableau devient une image
    (3718, """::: etape Tableau
| Tour | n | étapes |
|---|---|---|
| départ | $1$ | $0$ |
| 1 | $2$ | $1$ |
| 2 | $4$ | $2$ |
| 3 | $8$ | $3$ |
| 4 | $16$ | $4$ |
| 5 | $32$ | $5$ |
| 6 | $64$ | $6$ |
| 7 | $128$ | $7$ |
:::

::: etape Arrêt
Avant le tour 7, $64 > 100$ est faux : on fait le tour. Avant un tour 8, $128 > 100$ est vrai : la boucle s'arrête.
:::""", """::: etape Tableau
n double à chaque tour ; étapes compte les tours. Avant un 8e tour, $128 > 100$ est vrai : la boucle s'arrête.
:::"""),
    (3718, """$128 \\to 256 \\to 512 \\to 1\\,024$ : ce sont les tours 8, 9 et 10. Comme $512 > 1\\,000$ est faux et $1\\,024 > 1\\,000$ est vrai, la boucle s'arrête après le tour 10.""",
     """$128 \\to 256 \\to 512 \\to 1\\,024$ (tours 8, 9 et 10) ; $512 > 1\\,000$ est faux, $1\\,024 > 1\\,000$ est vrai."""),
    # ---------------------------------------------------------------- 3720
    (3720, """Le lutin tourne de l'angle **extérieur** ($72^\\circ$) ; l'angle intérieur et l'angle extérieur forment un angle plat.
$$180^\\circ - 72^\\circ = 108^\\circ$$""", """$$180^\\circ - 72^\\circ = 108^\\circ$$"""),
    # ---------------------------------------------------------------- 3724
    (3724, """Chaque appui sur une touche déclenche le script correspondant : « ajouter 20 à x » déplace de $20$ vers la droite, « ajouter 20 à y » de $20$ vers le haut, « ajouter −20 à x » de $20$ vers la gauche.""",
     """Chaque touche déclenche son script : « ajouter 20 à x » déplace de $20$ vers la droite, « ajouter 20 à y » de $20$ vers le haut."""),
    (3724, """Il faut $60$ vers la droite, soit $3$ appuis sur la flèche droite, et $40$ vers le haut, soit $2$ appuis sur la flèche haut : $5$ touches au minimum (dans n'importe quel ordre). Le stylo trace alors $60 + 40 = 100$ pas.""",
     """$60$ à droite : $3$ appuis sur la flèche droite ; $40$ vers le haut : $2$ appuis sur la flèche haut, dans n'importe quel ordre."""),
    (3724, """Après la flèche droite, le segment de $(0\\ ;\\ 0)$ à $(20\\ ;\\ 0)$ est tracé. La touche espace **relève le stylo** : les déplacements suivants, vers $(20\\ ;\\ 20)$ puis $(40\\ ;\\ 20)$, ne sont pas tracés (pointillés gris).""",
     """La touche espace **relève le stylo** : les déplacements vers $(20\\ ;\\ 20)$ puis $(40\\ ;\\ 20)$ ne sont pas tracés (pointillés gris)."""),
    (3724, """un script ne démarre que lorsque **son** événement se produit.
:::
""", """un script ne démarre que lorsque **son** événement se produit.
:::

::: retenir
Un script démarre quand **son** événement se produit : clic sur le drapeau, appui sur une touche, message reçu.
:::
"""),
    # ---------------------------------------------------------------- 3725
    (3725, """Le lutin passe par $(100\\ ;\\ 0)$, puis par un troisième sommet, et revient en $(0\\ ;\\ 0)$ tourné vers la droite : la figure est fermée.""",
     """Le lutin revient en $(0\\ ;\\ 0)$, tourné vers la droite : la figure est fermée."""),
    # ---------------------------------------------------------------- 3727 : le tableau devient une image
    (3727, """::: etape Tableau d'exécution
| Proposition | essais | Message |
|---|---|---|
| $50$ | $1$ | Trop grand ! |
| $25$ | $2$ | Trop petit ! |
| $37$ | $3$ | aucun |
:::

::: etape Les tests
- $50 > 37$ : seul le second test est vrai, « Trop grand ! » ;
- $25 < 37$ : seul le premier test est vrai, « Trop petit ! » ;
- $37$ : ni $37 < 37$ ni $37 > 37$ ne sont vrais, aucun message.
:::""", """::: etape Les tests
$50 > 37$ : « Trop grand ! » ; $25 < 37$ : « Trop petit ! » ; pour $37$, aucun des deux tests n'est vrai.
:::"""),
    (3727, """- nombres possibles $1$ à $100$ : on propose $50$, « Trop petit ! » ;
- possibles $51$ à $100$ : on propose $75$, « Trop petit ! » ;
- possibles $76$ à $100$ : on propose $88$, « Trop grand ! » ;
- possibles $76$ à $87$ : on propose $81$, « Gagné ! ».""", """- de $1$ à $100$ : $50$, trop petit ;
- de $51$ à $100$ : $75$, trop petit ;
- de $76$ à $100$ : $88$, trop grand ;
- de $76$ à $87$ : $81$, gagné."""),
    (3727, """Après chaque proposition fausse, il reste au plus la moitié des nombres possibles :
$$100 \\to 50 \\to 25 \\to 12 \\to 6 \\to 3 \\to 1$$
Après $6$ propositions fausses, il ne reste plus qu'un nombre possible : la $7$e proposition est la bonne.""",
     """$$100 \\to 50 \\to 25 \\to 12 \\to 6 \\to 3 \\to 1$$
Après $6$ propositions fausses, il reste un seul nombre : la $7$e est la bonne."""),
    (3727, """Au maximum $7$ essais (le script, joué pour les $100$ nombres mystères possibles, le confirme).""",
     """Au maximum $7$ essais."""),
    # ---------------------------------------------------------------- 3729 : le tableau devient une image
    (3729, """::: etape Tableau d'exécution
| Tour | reste | pièces2 |
|---|---|---|
| départ | $7$ | $0$ |
| 1 | $5$ | $1$ |
| 2 | $3$ | $2$ |
| 3 | $1$ | $3$ |
:::

::: etape Fin
$1 < 2$ est vrai : la boucle s'arrête. pièces1 prend la valeur de reste, soit $1$.
:::""", """::: etape Tableau d'exécution
reste vaut $7$, $5$, $3$ puis $1$ : $1 < 2$ est vrai, la boucle s'arrête. pièces1 prend la valeur de reste, $1$.
:::"""),
    (3729, """On retire $2$ tant que reste vaut au moins $2$ : la boucle s'arrête dès que reste vaut $0$ ou $1$. On a retiré $2$ autant de fois que possible : pièces2 est le quotient et reste le reste de la division euclidienne de la somme par $2$.""",
     """La boucle s'arrête dès que reste vaut $0$ ou $1$ : c'est le reste de la division euclidienne de la somme par $2$."""),
    (3729, """Juste après « mettre reste à réponse », on ajoute une boucle du même modèle avec $5$ : « mettre billets5 à 0 », puis « répéter jusqu'à reste < 5 » contenant « ajouter −5 à reste » et « ajouter 1 à billets5 ». On ajoute aussi « dire billets5 ».""",
     """« mettre billets5 à 0 », puis « répéter jusqu'à reste < 5 » avec « ajouter −5 à reste » et « ajouter 1 à billets5 », et enfin « dire billets5 »."""),
    (3729, """il ne resterait jamais $5$ € à rendre, et aucun billet ne serait rendu.
:::
""", """il ne resterait jamais $5$ € à rendre, et aucun billet ne serait rendu.
:::

::: retenir
Pour rendre la monnaie, on rend d'abord la plus grande valeur possible, puis la suivante.
:::
"""),
    # ---------------------------------------------------------------- 3732 : le tableau devient une image
    (3732, """::: etape Tableau d'exécution
| Tour | Côté du carré tracé | longueur à la fin du tour |
|---|---|---|
| 1 | $20$ | $50$ |
| 2 | $50$ | $80$ |
| 3 | $80$ | $110$ |
| 4 | $110$ | $140$ |
:::""", """::: etape Tableau d'exécution
longueur vaut $20$ au départ, puis augmente de $30$ après chaque appel.
:::"""),
    (3732, """Le bloc « carré » ramène le lutin à son point de départ, dans la même orientation ($4 \\times 90^\\circ = 360^\\circ$). Entre deux appels, le lutin ne se déplace pas : tous les carrés partent du même coin $(0\\ ;\\ 0)$, et ils grandissent.""",
     """Le bloc « carré » ramène le lutin à son départ ($4 \\times 90^\\circ = 360^\\circ$) : tous les carrés partent du coin $(0\\ ;\\ 0)$, et ils grandissent."""),
    (3732, """- Dessin A : carrés tous de la même taille et séparés : faux.
- Dessin C : carrés séparés ; il faudrait déplacer le lutin entre deux carrés : faux.""",
     """A : carrés de même taille ; C : carrés séparés. Les deux sont faux."""),
    (3732, """Le plus grand carré part de $(-200\\ ;\\ -170)$ et s'étend de $200$ vers la droite et vers le haut :
- x va de $-200$ à $-200 + 200 = 0$, compris entre $-240$ et $240$ ;
- y va de $-170$ à $-170 + 200 = 30$, compris entre $-180$ et $180$.""",
     """Le plus grand carré, de côté $200$, part de $(-200\\ ;\\ -170)$ :
- x va de $-200$ à $0$, entre $-240$ et $240$ ;
- y va de $-170$ à $30$, entre $-180$ et $180$."""),
    (3732, """à chaque appel, côté reçoit la valeur que longueur a à ce moment-là.
:::
""", """à chaque appel, côté reçoit la valeur que longueur a à ce moment-là.
:::

::: retenir
Une figure tient sur la scène si x reste entre $-240$ et $240$, et y entre $-180$ et $180$.
:::
"""),
    # ---------------------------------------------------------------- 3733 : les tableaux deviennent des images
    (3733, """::: etape Tableau d'exécution
| Lutin et bloc | x | r |
|---|---|---|
| Chat : mettre x à réponse | $3$ | — |
| Chat : mettre r à x + 4 | $3$ | $7$ |
| Chien : mettre r à r ∗ x | $3$ | $7 \\times 3 = 21$ |
| Chien : mettre r à r − x ∗ x | $3$ | $21 - 9 = 12$ |
:::""", """::: etape Tableau d'exécution
r vaut $3 + 4 = 7$, puis $7 \\times 3 = 21$, puis $21 - 9 = 12$.
:::"""),
    (3733, """::: etape Tableau d'exécution
| Lutin et bloc | r |
|---|---|
| Chat : mettre r à x + 4 | $-5 + 4 = -1$ |
| Chien : mettre r à r ∗ x | $-1 \\times (-5) = 5$ |
| Chien : mettre r à r − x ∗ x | $5 - 25 = -20$ |
:::""", """::: etape Tableau d'exécution
r vaut $-5 + 4 = -1$, puis $-1 \\times (-5) = 5$, puis $5 - 25 = -20$.
:::"""),
    (3733, """- Chat : $r = 2{,}5 + 4 = 6{,}5$ ;
- Chien : $r = 6{,}5 \\times 2{,}5 = 16{,}25$ ;
- Chien : $r = 16{,}25 - 6{,}25 = 10$.

Et $4 \\times 2{,}5 = 10$ : la conjecture est vérifiée.""",
     """r vaut $6{,}5$, puis $6{,}5 \\times 2{,}5 = 16{,}25$, puis $16{,}25 - 6{,}25 = 10 = 4 \\times 2{,}5$."""),
    (3733, """Sans « et attendre », le Chat n'attend pas la fin du script du Chien : il peut exécuter « dire r » alors que r vaut encore $3 + 4 = 7$, avant les calculs du Chien.""",
     """Le Chat n'attend plus le Chien : il peut dire r quand r vaut encore $3 + 4 = 7$."""),
]

REMPLACE += [
    (3718, """## Question 3 : La valeur dite

::: resultat""", """## Question 3 : La valeur dite

::: etape
La dernière ligne donne n $= 128$ et étapes $= 7$.
:::

::: resultat"""),
    (3727, """Avant un nouveau tour, la condition « réponse = mystère » est vraie : la boucle s'arrête et le lutin dit « Gagné ! ».""",
     """« réponse = mystère » devient vraie : la boucle s'arrête."""),
    (3733, """Pour tout nombre $x$, le Chat dit $4x$ : la conjecture est démontrée. Le programme équivaut à un seul bloc « mettre r à 4 ∗ x » (en vert).""",
     """Le Chat dit $4x$ pour tout $x$ : la conjecture est démontrée. Le programme équivaut au bloc « mettre r à 4 ∗ x » (en vert)."""),
    (3725, r"""Avec le stylo baissé, le lutin trace $4$ segments de $100$ en tournant de $60^\circ$ à chaque fois : ce sont $4$ côtés consécutifs d'un hexagone régulier ($\dfrac{360}{6} = 60$). Il a tourné de $4 \times 60^\circ = 240^\circ$ seulement, moins qu'un tour.""",
     r"""Le lutin trace $4$ segments de $100$ en tournant de $60^\circ$ : $4$ côtés d'un hexagone régulier. Il n'a tourné que de $4 \times 60^\circ = 240^\circ$, moins qu'un tour."""),
]

Q = {
    # 3714 — programme de calcul
    (3714, 1): dict(img="tr3714_q1", a="Retirer $5$ à x au lieu de y : le bloc agit sur y, qui vaut déjà $12$."),
    (3714, 2): dict(m="On refait les mêmes calculs avec le nouveau nombre.",
                    a="Écrire $-2 \\times 3 = 6$ : un négatif fois un positif donne un négatif."),
    (3714, 3): dict(a="Écrire $3(x - 5)$ : on multiplie d'abord par $3$, puis on retire $5$."),
    (3714, 4): dict(m="On résout l'équation $3x - 5 = 10$, puis on vérifie.",
                    a="Diviser $10$ par $3$ sans avoir d'abord ajouté $5$."),
    (3714, 5): dict(m="On compare l'effet des deux blocs sur y."),
    # 3716 — si … alors … sinon
    (3716, 1): dict(a="Exécuter les deux branches : le lutin ne dit qu'**un** des deux messages."),
    (3716, 2): dict(m="On teste la valeur frontière : réponse vaut $17$.", img="tr3716_q2"),
    (3716, 3): dict(m="« non » rend vraie une condition fausse, et inversement.",
                    a="Écrire « réponse < 18 » sans « non » : les messages seraient inversés."),
    (3716, 4): dict(a="Placer le test senior dans « sinon » : il ne verrait que les mineurs."),
    # 3718 — répéter jusqu'à
    (3718, 1): dict(a="Tester la condition après le tour : elle est testée **avant** chaque tour."),
    (3718, 2): dict(m="On note n et étapes à la fin de chaque tour.", img="tr3718_q2",
                    a="Oublier la ligne « départ » : étapes vaut $0$ avant le premier tour."),
    (3718, 3): dict(m="On lit la dernière ligne du tableau."),
    (3718, 4): dict(m="On continue à doubler n jusqu'à dépasser $1\\,000$.",
                    a="Répondre $1\\,000$ : n ne prend que des puissances de $2$."),
    (3718, 5): dict(m="On regarde si la condition peut devenir vraie.",
                    a="Croire que la boucle finit par s'arrêter : sans ce bloc, n ne change jamais."),
    # 3720 — bloc personnalisé polygone
    (3720, 1): dict(a="Prendre $80$ pour l'angle : $80$ est le côté, l'angle vaut $\\dfrac{360}{5}$."),
    (3720, 2): dict(m="On remplace n par $6$, puis par $8$, dans $\\dfrac{360}{n}$.",
                    a="Diviser $360$ par la longueur du côté au lieu du nombre de côtés."),
    (3720, 3): dict(m="Longueur tracée = nombre de côtés × longueur d'un côté.",
                    a="Oublier le dernier côté : c'est lui qui referme la figure."),
    (3720, 4): dict(m="On additionne les $n$ rotations de $\\dfrac{360}{n}$ degrés.", img="tr3720_q4",
                    a="Additionner les angles intérieurs : le lutin tourne des angles **extérieurs**."),
    (3720, 5): dict(m="Mêmes calculs avec n $= 36$ et côté $= 10$.",
                    a="Croire à un vrai cercle : ce sont $36$ petits segments."),
    (3720, 6): dict(m="Angle intérieur et angle extérieur forment un angle plat."),
    # 3724 — événements clavier
    (3724, 1): dict(m="On cherche le script qui démarre avec le drapeau.",
                    a="Oublier que le stylo est baissé : les déplacements suivants seront tracés."),
    (3724, 2): dict(a="Repartir de $(0\\ ;\\ 0)$ à chaque appui : on part de la position précédente."),
    (3724, 3): dict(m="On relie les positions successives et on additionne les longueurs.",
                    a="Mesurer du départ à l'arrivée : on additionne **tous** les segments."),
    (3724, 4): dict(m="On sépare l'horizontal et le vertical, puis on applique Pythagore.",
                    a="Répondre $60 + 40 = 100$ : à vol d'oiseau, c'est l'hypoténuse, plus courte."),
    (3724, 5): dict(m="On copie un script de flèche, puis on change la touche et le nombre.",
                    a="Écrire « ajouter −20 à x » : descendre change y, pas x."),
    (3724, 6): dict(m="On suit chaque appui en notant si le stylo est baissé."),
    # 3725 — déboguer
    (3725, 1): dict(m="On cherche le bloc qui fait tracer le lutin."),
    (3725, 2): dict(m="On exécute la boucle telle qu'elle est écrite.",
                    a="Croire qu'elle trace un triangle : le script fait ce qui est **écrit**."),
    (3725, 3): dict(a="Répéter $4$ fois pour revenir au départ : le 3e côté referme déjà le triangle."),
    (3725, 4): dict(a="Tourner de $60^\\circ$, l'angle intérieur : on obtient un morceau d'hexagone."),
    (3725, 5): dict(m="On réunit les trois corrections, puis on teste.",
                    a="Placer « effacer tout » après le tracé : il effacerait le triangle."),
    # 3727 — nombre mystère
    (3727, 1): dict(m="On regarde où la variable change dans le script.",
                    a="Croire qu'essais contient le nombre mystère : c'est un **compteur**."),
    (3727, 2): dict(m="On note essais et le message à chaque proposition.", img="tr3727_q2",
                    a="Dire « Gagné ! » dans la boucle : il est dit **après** la boucle."),
    (3727, 3): dict(img="tr3727_q3", a="Proposer $51$ après $50$ : on propose le **milieu** des nombres restants."),
    (3727, 4): dict(m="À chaque proposition fausse, on garde au plus la moitié des nombres."),
    (3727, 5): dict(m="On cherche la plus petite puissance de $2$ au moins égale à $100$.", img="tr3727_q5",
                    a="Répondre $6$ : $2^6 = 64$ nombres ne suffisent pas pour $100$."),
    (3727, 6): dict(m="Même raisonnement avec $1\\,000$.",
                    a="Multiplier $7$ par $10$ : il suffit de $3$ essais de plus."),
    # 3729 — rendre la monnaie
    (3729, 1): dict(img="tr3729_q1", a="Faire un tour de plus avec reste $= 1$ : $1 < 2$ est vrai, la boucle s'arrête."),
    (3729, 2): dict(m="On refait l'exécution en testant la condition dès le départ.",
                    a="Faire un tour avec $1$ € : la condition est testée **avant** le premier tour."),
    (3729, 3): dict(m="On compte les soustractions de $2$ jusqu'à reste $< 2$.",
                    a="Compter $8$ tours en comptant la valeur de départ $15$."),
    (3729, 4): dict(m="On cherche les valeurs de reste quand la boucle s'arrête.",
                    a="Croire que pièces1 peut valoir $2$ : avec $2$, la boucle fait un tour de plus."),
    (3729, 5): dict(m="On rend d'abord le plus de billets possible, puis les pièces.", img="tr3729_q5",
                    a="Commencer par les pièces de $2$ € : aucun billet ne serait rendu."),
    (3729, 6): dict(m="On recopie la boucle des pièces de $2$ €, avec $5$."),
    # 3732 — carrés emboîtés
    (3732, 1): dict(img="tr3732_q1", a="Donner $50$ au premier carré : longueur n'augmente qu'**après** l'appel."),
    (3732, 2): dict(m="On cherche où est le lutin au début de chaque carré.",
                    a="Choisir C : le lutin ne bouge pas entre deux carrés."),
    (3732, 3): dict(m="On additionne les côtés, puis on multiplie par $4$.",
                    a="Oublier le facteur $4$ : chaque carré a $4$ côtés."),
    (3732, 4): dict(m="On part du premier côté et on ajoute $30$ par carré.",
                    a="Écrire $20 + 30n$ : le premier carré n'a reçu **aucun** ajout."),
    (3732, 5): dict(m="On calcule le 7e côté, puis on le compare à $180$.",
                    a="Comparer $200$ à $240$ : le carré monte, c'est y qui compte."),
    (3732, 6): dict(m="On cherche les coordonnées extrêmes du plus grand carré."),
    # 3733 — deux lutins
    (3733, 1): dict(img="tr3733_q1", a="Calculer $(21 - 3) \\times 3$ : la multiplication passe avant la soustraction."),
    (3733, 2): dict(m="Même exécution, avec x $= -5$.", img="tr3733_q2",
                    a="Écrire $x \\ast x = -25$ : $(-5) \\times (-5) = 25$."),
    (3733, 3): dict(m="On compare chaque résultat au nombre choisi.",
                    a="Proposer $x + 9$ : la règle doit marcher pour $3$ **et** pour $-5$."),
    (3733, 5): dict(m="On résout l'équation $4x = 30$.",
                    a="Calculer $30 \\times 4$ au lieu de $30 \\div 4$."),
    (3733, 6): dict(m="On regarde si le Chat attend la fin du script du Chien.",
                    a="Croire que l'ordre des scripts suffit : sans « et attendre », ils avancent ensemble."),
}

ALT = {
    "tr3714_q1": "Tableau d'exécution avec 4 : x vaut 4, y vaut 12 puis 7 ; le lutin dit 7.",
    "tr3716_q2": "Droite graduée des âges de 14 à 20 : 17 est encore du côté « mineur », 18 du côté « majeur ».",
    "tr3718_q2": "Tableau d'exécution : n double de 1 à 128 en 7 tours ; 128 > 100 arrête la boucle.",
    "tr3720_q4": "Pentagone régulier avec ses cinq angles extérieurs de 72 degrés : 5 × 72 = 360, un tour complet.",
    "tr3727_q2": "Tableau de la partie : 50 trop grand, 25 trop petit, 37 gagné ; essais vaut 3.",
    "tr3727_q3": "Dichotomie sur la droite de 1 à 100 : intervalles restants et propositions 50, 75, 88 puis 81.",
    "tr3727_q5": "Barres des puissances de 2 de 2 à 128 : 64 reste sous la ligne 100, 128 la dépasse.",
    "tr3729_q1": "Tableau d'exécution avec 7 € : reste 7, 5, 3, 1 ; 3 pièces de 2 € et 1 pièce de 1 €.",
    "tr3729_q5": "Trois billets de 5 €, une pièce de 2 € et une pièce de 1 € : 18 € en tout.",
    "tr3732_q1": "Tableau des appels : côtés 20, 50, 80, 110 ; longueur vaut 140 à la fin.",
    "tr3733_q1": "Tableau d'exécution des deux lutins avec 3 : r vaut 7, 21 puis 12.",
    "tr3733_q2": "Tableau d'exécution des deux lutins avec −5 : r vaut −1, 5 puis −20.",
}
