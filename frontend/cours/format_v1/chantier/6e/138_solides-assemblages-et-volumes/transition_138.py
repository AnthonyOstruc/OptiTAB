# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 138 (6e, 01/12) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). La 6e avait déjà 10 exercices : aucun retrait.
# verif_138_origine : chaînes de calcul relues (≥ 100), figures d'énoncé sans vert, exemples du cours absents des
# exercices (« $64$ », « 4 \times 4 \times 4 », « 5 \times 5 \times 5 »…), réponses des solutions inchangées.
SAUVEGARDE = "avant_transition_20261130"

ETAPES = {}

ETAPES[3545] = r"""
## Question 1 : Nommer les solides

::: methode
Regarder les faces : planes ou courbes, une base ou deux.
:::

::: etape
1 : une pointe sur une base carrée ; 2 : six rectangles ; 3 : deux disques ; 4 : deux triangles face à face ; 5 : un disque et une pointe ; 6 : six carrés ; 7 : aucune face plane.
:::

[IMAGE_2]

::: resultat
1 : pyramide ; 2 : pavé droit ; 3 : cylindre ; 4 : prisme droit ; 5 : cône ; 6 : cube ; 7 : boule.
:::

::: attention Erreur fréquente
Confondre le cône et la pyramide.
:::

## Question 2 : Faces planes ou surface courbe

::: methode
Chercher une surface qui n'est pas plane.
:::

::: etape
Le cylindre, le cône et la boule ont une surface courbe.
:::

::: resultat
Surface courbe : 3, 5 et 7 ; seulement des faces planes : 1, 2, 4 et 6.
:::

::: attention Erreur fréquente
Ranger le cylindre avec les solides à faces planes à cause de ses deux disques.
:::

## Question 3 : Compter les faces, les arêtes et les sommets

::: methode
Compter étage par étage, sans oublier ce qui est caché.
:::

::: etape
Cube et pavé : $4 + 4 + 4 = 12$ arêtes, $4 + 4 = 8$ sommets. Prisme : $2 + 3 = 5$ faces, $3 + 3 + 3 = 9$ arêtes, $3 + 3 = 6$ sommets. Pyramide : $1 + 4 = 5$ faces, $4 + 4 = 8$ arêtes, $4 + 1 = 5$ sommets.
:::

[IMAGE:e3545_q3_corrige]

::: resultat
Cube et pavé droit : $6$ faces, $12$ arêtes, $8$ sommets ; prisme : $5$, $9$, $6$ ; pyramide : $5$, $8$, $5$.
:::

::: attention Erreur fréquente
Oublier les arêtes et les sommets cachés.
:::

## Question 4 : Nature des faces

::: methode
Regarder les bases, puis les faces latérales.
:::

::: etape
Prisme : $2$ bases et $3$ faces latérales ; pyramide : $1$ base et $4$ faces latérales.
:::

::: resultat
Prisme : $2$ triangles et $3$ rectangles ; pyramide : $1$ carré et $4$ triangles.
:::

::: attention Erreur fréquente
Croire que toutes les faces d'un prisme sont des rectangles.
:::

## Question 5 : Les arêtes en pointillés

::: methode
En perspective cavalière, les arêtes cachées sont en pointillés.
:::

::: etape
Les $3$ arêtes qui partent du sommet du fond, en bas à gauche, sont derrière le solide.
:::

[IMAGE:e3545_q5_corrige]

::: resultat
$3$ arêtes en pointillés : elles sont cachées.
:::

::: attention Erreur fréquente
Les compter comme des arêtes en moins.
:::

::: retenir
Un pavé droit a $6$ faces, $12$ arêtes et $8$ sommets.
:::
"""

ETAPES[3546] = r"""
## Question 1 : Le nombre de piles

::: methode
Compter les cases de la vue de dessus.
:::

::: etape
$3$ piles devant et $3$ derrière : $3 + 3 = 6$.
:::

::: resultat
Il y a $6$ piles.
:::

::: attention Erreur fréquente
Compter les cubes au lieu des piles.
:::

## Question 2 : La vue de dessus codée

::: methode
Écrire sur chaque case la hauteur de sa pile, l'avant en bas.
:::

::: etape
Arrière : $2$, $3$, $3$ ; avant : $1$, $1$, $2$.
:::

[IMAGE_2]

::: resultat
Arrière : $2$, $3$, $3$ ; avant : $1$, $1$, $2$.
:::

::: attention Erreur fréquente
Mettre la rangée avant en haut du dessin.
:::

## Question 3 : Le nombre de cubes

::: methode
Additionner les piles, puis vérifier étage par étage.
:::

::: etape
$2 + 3 + 3 + 1 + 1 + 2 = 12$ ; par étages : $6 + 4 + 2 = 12$.
:::

[IMAGE:e3546_q3_corrige]

::: resultat
Léo a utilisé $12$ cubes.
:::

::: attention Erreur fréquente
Oublier les cubes cachés sous le haut des piles.
:::

## Question 4 : Le volume

::: methode
Cubes de $1$ cm d'arête : le volume est le nombre de cubes.
:::

::: etape
$12$ cubes de $1$ cm³ : $12 \times 1 = 12$.
:::

::: resultat
Le volume est $12$ cm³.
:::

::: attention Erreur fréquente
Écrire $12$ cm ou $12$ cm².
:::

## Question 5 : Compléter en pavé droit

::: methode
Cubes du pavé moins cubes déjà posés.
:::

::: etape
$3 \times 2 \times 3 = 18$ ; $18 - 12 = 6$.
:::

[IMAGE_3]

::: resultat
Léo doit ajouter $6$ cubes.
:::

::: attention Erreur fréquente
Calculer $3 \times 3 \times 3$ : le pavé n'a que $2$ rangées.
:::

::: retenir
Compter par piles ou par étages : on doit trouver le même nombre.
:::
"""

ETAPES[3547] = r"""
## Question 1 : Le volume de chaque assemblage

::: methode
Compter tous les cubes, cachés compris.
:::

::: etape
A : $6$ cubes ; B : $2 \times 2 \times 2 = 8$ cubes ; C : $8$ cubes.
:::

[IMAGE_2]

::: resultat
A : $6$ cm³ ; B : $8$ cm³ ; C : $8$ cm³.
:::

::: attention Erreur fréquente
Ne compter que les cubes visibles.
:::

## Question 2 : Ranger les volumes

::: methode
Ranger les nombres de cubes.
:::

::: etape
$6 \lt 8$ et $8 = 8$.
:::

[IMAGE:e3547_q2_corrige]

::: resultat
A, puis B et C à égalité.
:::

::: attention Erreur fréquente
Ranger selon la hauteur des assemblages.
:::

## Question 3 : L'affirmation de Tom

::: methode
Comparer les volumes, pas les hauteurs.
:::

::: etape
A est le plus haut, mais il n'a que $6$ cubes, contre $2 \times 2 \times 2 = 8$ pour B.
:::

::: resultat
Non : A est le plus haut mais a le plus petit volume.
:::

::: attention Erreur fréquente
Confondre « plus haut » et « plus grand volume ».
:::

## Question 4 : B et C

::: methode
Même nombre de cubes : même volume.
:::

::: etape
B et C ont chacun $8$ cubes ; B est un cube, C ne l'est pas.
:::

::: resultat
Même volume ($8$ cm³), mais formes différentes.
:::

::: attention Erreur fréquente
Croire que deux solides de même volume ont la même forme.
:::

## Question 5 : L'erreur d'Inès

::: methode
Volume d'un cube : arête fois arête fois arête, en cm³.
:::

::: etape
$2 \times 2 \times 2 = 8$.
:::

[IMAGE:e3547_q5_corrige]

::: resultat
$2$ cm est une longueur ; le volume de B est $8$ cm³.
:::

::: attention Erreur fréquente
Confondre une longueur (cm) et un volume (cm³).
:::

::: retenir
Le volume compte tous les cubes, même ceux qu'on ne voit pas.
:::
"""

ETAPES[3550] = r"""
## Question 1 : La vue de dessus

::: methode
Dessiner les cases occupées, l'avant en bas.
:::

::: etape
Arrière : $3$ cases ; avant : $2$ cases, à gauche et à droite.
:::

[IMAGE_2]

::: resultat
Arrière : $3$ carrés ; avant : $2$ carrés (gauche et droite).
:::

::: attention Erreur fréquente
Dessiner l'avant en haut.
:::

## Question 2 : La vue de face

::: methode
Pour chaque colonne, la pile la plus haute.
:::

::: etape
Gauche : $3$ ; milieu : $1$ ; droite : $2$ ; en tout $3 + 1 + 2 = 6$ carrés.
:::

::: resultat
Colonnes de $3$, $1$ et $2$ carrés.
:::

::: attention Erreur fréquente
Additionner les piles d'une même colonne.
:::

## Question 3 : Les vues de droite et de gauche

::: methode
Rangée par rangée ; vue de droite : l'avant à gauche du dessin.
:::

::: etape
Rangée avant : $2$ ; rangée arrière : $3$ ; en tout $2 + 3 = 5$ carrés.
:::

::: resultat
Droite : $2$ puis $3$ carrés ; gauche : $3$ puis $2$ carrés.
:::

::: attention Erreur fréquente
Oublier de retourner la vue de gauche.
:::

## Question 4 : Le nombre de cubes

::: methode
Additionner les piles de la vue de dessus codée.
:::

::: etape
$3 + 1 + 2 + 2 + 1 = 9$.
:::

[IMAGE:e3550_q4_corrige]

::: resultat
L'assemblage contient $9$ cubes.
:::

::: attention Erreur fréquente
Compter une case vide comme une pile.
:::

## Question 5 : La vue de face suffit-elle ?

::: methode
La vue de face cache les piles de derrière.
:::

::: etape
Vue de face : $3 + 1 + 2 = 6$ carrés ; $9 - 6 = 3$ cubes cachés.
:::

[IMAGE:e3550_q5_corrige]

::: resultat
Non : $6$ carrés pour $9$ cubes.
:::

::: attention Erreur fréquente
Ne compter que ce que l'on voit.
:::

::: retenir
Vue de face : la pile la plus haute de chaque colonne.
:::
"""

ETAPES[3562] = r"""
## Question 1 : Le bon assemblage

::: methode
Comparer chaque vue, une par une.
:::

::: etape
A : vue de dessus différente ; C : vue de droite différente ; B : les trois vues correspondent.
:::

[IMAGE_3]

::: resultat
C'est l'assemblage B.
:::

::: attention Erreur fréquente
Ne vérifier qu'une seule vue.
:::

## Question 2 : Le nombre de cubes

::: methode
Additionner les piles de B.
:::

::: etape
$1 + 3 + 2 + 1 + 1 + 1 = 9$.
:::

[IMAGE:e3562_q2_corrige]

::: resultat
$9$ cubes, soit $9$ cm³.
:::

::: attention Erreur fréquente
Oublier un cube caché derrière.
:::

## Question 3 : Avec deux vues seulement

::: methode
Chercher les hauteurs possibles des piles cachées.
:::

::: etape
Au plus : $1 + 1 + 3 + 3 + 2 + 2 = 12$ ; au moins : $1 + 1 + 3 + 1 + 2 + 1 = 9$.
:::

[IMAGE_4]

::: resultat
De $9$ à $12$ cubes.
:::

::: attention Erreur fréquente
Croire que deux vues suffisent toujours à connaître l'assemblage.
:::

::: retenir
Plusieurs assemblages peuvent avoir les mêmes vues.
:::
"""

ETAPES[3552] = r"""
## Question 1 : Une couche

::: methode
Nombre de rangées fois nombre de cubes par rangée.
:::

::: etape
$5$ cubes par rangée et $3$ rangées : $5 \times 3 = 15$ ; contrôle : $3 \times 5 = 15$.
:::

[IMAGE_2]

::: resultat
$15$ cubes par couche.
:::

::: attention Erreur fréquente
Additionner $5$ et $3$.
:::

## Question 2 : Le pavé entier

::: methode
Nombre de couches fois cubes par couche.
:::

::: etape
$4$ couches : $15 \times 4 = 60$ ; contrôle : $60 \div 4 = 15$.
:::

::: resultat
$60$ cubes, soit $60$ cm³.
:::

::: attention Erreur fréquente
Oublier les couches cachées sous la première.
:::

## Question 3 : Un seul produit

::: methode
$V = L \times \ell \times h$.
:::

::: etape
$5 \times 3 \times 4 = 15 \times 4 = 60$.
:::

::: resultat
Le produit donne bien $60$ cm³.
:::

::: attention Erreur fréquente
Additionner les trois dimensions.
:::

## Question 4 : Le cube de $3$ cm d'arête

::: methode
Cube : arête fois arête fois arête.
:::

::: etape
$3 \times 3 \times 3 = 9 \times 3 = 27$.
:::

[IMAGE_3]

::: resultat
Son volume est $27$ cm³.
:::

::: attention Erreur fréquente
S'arrêter à $3 \times 3 = 9$ : ce n'est qu'une couche.
:::

## Question 5 : Comparer deux boîtes

::: methode
Calculer les deux volumes, puis comparer.
:::

::: etape
A : $4 \times 3 \times 9 = 108$ ; B : $6 \times 5 \times 4 = 120$ ; $108 \lt 120$.
:::

[IMAGE:e3552_q5_corrige]

::: resultat
B a le plus grand volume : la boîte la plus haute (A) n'est pas la plus grande.
:::

::: attention Erreur fréquente
Choisir la boîte la plus haute sans calculer.
:::

::: retenir
Volume d'un pavé droit : longueur fois largeur fois hauteur.
:::
"""

ETAPES[3559] = r"""
## Question 1 : Combien de cubes dans chaque direction ?

::: methode
Diviser chaque dimension par l'arête d'un cube, $2$ cm.
:::

::: etape
$8 \div 2 = 4$ ; $6 \div 2 = 3$ ; $4 \div 2 = 2$.
:::

[IMAGE_2]

::: resultat
$4$, $3$ et $2$ cubes.
:::

::: attention Erreur fréquente
Oublier que les cubes mesurent $2$ cm, et non $1$ cm.
:::

## Question 2 : Le nombre de cubes de bois

::: methode
Produit des trois nombres.
:::

::: etape
$4 \times 3 = 12$ cubes par couche, $12 \times 2 = 24$ ; soit $4 \times 3 \times 2 = 24$.
:::

::: resultat
Il faut $24$ cubes de bois.
:::

::: attention Erreur fréquente
Additionner $4 + 3 + 2$.
:::

## Question 3 : Le volume de la boîte

::: methode
Volume d'un cube de bois, puis multiplier par le nombre de cubes.
:::

::: etape
$2 \times 2 \times 2 = 8$ ; $24 \times 8 = 192$.
:::

[IMAGE:e3559_q3_corrige]

::: resultat
Un cube de bois : $8$ cm³ ; la boîte : $192$ cm³.
:::

::: attention Erreur fréquente
Prendre $2$ cm³ pour le volume d'un cube de $2$ cm.
:::

## Question 4 : Vérification avec des cubes de $1$ cm

::: methode
$V = L \times \ell \times h$, en cm.
:::

::: etape
$8 \times 6 \times 4 = 48 \times 4 = 192$.
:::

::: resultat
On retrouve $192$ cm³.
:::

::: attention Erreur fréquente
Oublier une des trois dimensions.
:::

## Question 5 : L'affirmation d'Hugo

::: methode
Comparer $192$ cubes et $24$ cubes.
:::

::: etape
$192 \div 24 = 8$.
:::

[IMAGE_3]

::: resultat
Non : il faudrait $8$ fois plus de cubes.
:::

::: attention Erreur fréquente
Croire qu'une arête deux fois plus petite donne deux fois plus de cubes.
:::

## Question 6 : Des cubes de $3$ cm d'arête

::: methode
Chaque dimension doit être un multiple de $3$.
:::

::: etape
$8 = 3 \times 2 + 2$ : il reste $2$ cm le long de la longueur.
:::

[IMAGE:e3559_q6_corrige]

::: resultat
Non : $8$ cm n'est pas un multiple de $3$ cm.
:::

::: attention Erreur fréquente
Ne regarder qu'une dimension : $6$ est un multiple de $3$, mais pas $8$ ni $4$.
:::

::: retenir
Pour remplir exactement une boîte, l'arête doit « tomber juste » dans les trois directions.
:::
"""

ETAPES[3560] = r"""
## Question 1 : Compter par rangées

::: methode
Une rangée : $4 + 3 + 2 + 1$ cubes ; puis deux rangées.
:::

::: etape
$4 + 3 + 2 + 1 = 10$ ; $2 \times 10 = 20$.
:::

[IMAGE_2]

::: resultat
$10$ cubes par rangée ; $20$ cubes en tout.
:::

::: attention Erreur fréquente
Oublier la deuxième rangée.
:::

## Question 2 : Compter par étages

::: methode
Compter chaque étage, du bas vers le haut.
:::

::: etape
$8 + 6 + 4 + 2 = 20$.
:::

[IMAGE:e3560_q2_corrige]

::: resultat
On retrouve $20$ cubes.
:::

::: attention Erreur fréquente
Oublier les cubes du bas, cachés sous les marches.
:::

## Question 3 : Le volume

::: methode
Volume : nombre de cubes de $1$ cm³.
:::

::: etape
$20$ cubes de $1$ cm³ : $20 \times 1 = 20$.
:::

::: resultat
Le volume est $20$ cm³.
:::

::: attention Erreur fréquente
Écrire l'unité cm² au lieu de cm³.
:::

## Question 4 : Compléter en pavé droit

::: methode
Pavé complet moins escalier.
:::

::: etape
$4 \times 2 \times 4 = 32$ ; $32 - 20 = 12$ ; contrôle : $20 + 12 = 32$.
:::

::: resultat
Il faut ajouter $12$ cubes.
:::

::: attention Erreur fréquente
Oublier la profondeur de $2$ cubes.
:::

## Question 5 : Un escalier de $6$ marches

::: methode
Une rangée de $6$ marches, puis deux rangées.
:::

::: etape
$6 + 5 + 4 + 3 + 2 + 1 = 21$ ; $2 \times 21 = 42$ ; $42 - 40 = 2$.
:::

[IMAGE:e3560_q5_corrige]

::: resultat
Non : il faut $42$ cubes, il en manque $2$.
:::

::: attention Erreur fréquente
Compter une seule rangée ($21$ cubes).
:::

::: retenir
Compter par rangées ou par étages donne le même total.
:::
"""

ETAPES[3561] = r"""
## Question 1 : Le grand cube plein

::: methode
$3$ cubes dans chaque direction.
:::

::: etape
$3 \times 3 = 9$ par couche, $9 \times 3 = 27$.
:::

::: resultat
$27$ petits cubes ; volume $27$ cm³.
:::

::: attention Erreur fréquente
S'arrêter à $3 \times 3$, une seule couche.
:::

## Question 2 : Le premier tunnel

::: methode
Le tunnel traverse le grand cube de l'avant vers l'arrière.
:::

::: etape
$3$ cubes alignés, au centre : il en reste $27 - 3 = 24$.
:::

[IMAGE_2]

::: resultat
On retire $3$ cubes.
:::

::: attention Erreur fréquente
Ne retirer que le cube du centre.
:::

## Question 3 : Le deuxième tunnel

::: methode
Ne pas compter deux fois le cube central.
:::

::: etape
$3 - 1 = 2$ : le cube du centre est déjà retiré.
:::

[IMAGE:e3561_q3_corrige]

::: resultat
On retire $2$ cubes de plus.
:::

::: attention Erreur fréquente
Retirer encore $3$ cubes.
:::

## Question 4 : Le troisième tunnel

::: methode
Même raisonnement, de haut en bas.
:::

::: etape
$3 - 1 = 2$.
:::

::: resultat
On retire $2$ cubes de plus.
:::

::: attention Erreur fréquente
Oublier que le centre est déjà vide.
:::

## Question 5 : Le volume du solide percé

::: methode
Cubes restants, puis vérification par étages.
:::

::: etape
$3 + 2 + 2 = 7$ ; $27 - 7 = 20$ ; par étages : $8 + 4 + 8 = 20$.
:::

[IMAGE:e3561_q5_corrige]

::: resultat
Le volume du solide percé est $20$ cm³.
:::

::: attention Erreur fréquente
Retirer $9$ cubes ($3$ par tunnel) en comptant le centre trois fois.
:::

::: retenir
Un cube commun à deux tunnels ne se retire qu'une fois.
:::
"""

ETAPES[3565] = r"""
## Question 1 : Le solide et ses faces

::: methode
Un pavé droit ; l'aquarium n'a pas de couvercle.
:::

::: etape
$6$ faces ; $4 + 4 + 4 = 12$ arêtes ; $4 + 4 = 8$ sommets ; $6 - 1 = 5$ plaques.
:::

::: resultat
Un pavé droit ; il faut $5$ plaques de verre.
:::

::: attention Erreur fréquente
Compter $6$ plaques alors qu'il n'y a pas de couvercle.
:::

## Question 2 : La vue de dessus

::: methode
Vu de dessus, on voit le fond de l'aquarium.
:::

::: etape
Longueur $50$ cm, largeur $30$ cm.
:::

[IMAGE:e3565_q2_corrige]

::: resultat
Un rectangle de $50$ cm sur $30$ cm.
:::

::: attention Erreur fréquente
Donner la hauteur ($40$ cm) parmi les dimensions.
:::

## Question 3 : Le nombre de cubes de $10$ cm

::: methode
Nombre de cubes de $10$ cm dans chaque direction.
:::

::: etape
$50 \div 10 = 5$ ; $30 \div 10 = 3$ ; $40 \div 10 = 4$ ; $5 \times 3 \times 4 = 60$.
:::

[IMAGE_2]

::: resultat
On pourrait ranger $60$ cubes.
:::

::: attention Erreur fréquente
Ne diviser qu'une dimension par $10$.
:::

## Question 4 : La contenance

::: methode
Un cube de $10$ cm d'arête contient $1$ L.
:::

::: etape
$60 \times 1 = 60$.
:::

::: resultat
L'aquarium contient $60$ L.
:::

::: attention Erreur fréquente
Écrire $60$ cm³ : chaque cube vaut $1$ L, soit $1\,000$ cm³.
:::

## Question 5 : L'eau jusqu'à $30$ cm

::: methode
Eau jusqu'à $30$ cm : $3$ couches de cubes.
:::

::: etape
$30 \div 10 = 3$ ; $5 \times 3 \times 3 = 45$.
:::

[IMAGE:e3565_q5_corrige]

::: resultat
On a versé $45$ L d'eau.
:::

::: attention Erreur fréquente
Prendre la hauteur de l'aquarium ($40$ cm) au lieu de celle de l'eau.
:::

## Question 6 : Le nombre de seaux

::: methode
Combien de fois $5$ L dans $45$ L ?
:::

::: etape
$45 \div 5 = 9$ ; contrôle : $9 \times 5 = 45$.
:::

[IMAGE:e3565_q6_corrige]

::: resultat
On a versé $9$ seaux.
:::

::: attention Erreur fréquente
Multiplier $45$ par $5$ au lieu de diviser.
:::

::: retenir
Un cube de $10$ cm d'arête a une contenance de $1$ L.
:::
"""

ALT = {
    "c_faces_aretes": "Cube : la face avant en orange, l'arête du bas en trait épais, un sommet marqué d'un point.",
    "c_etages": "Les trois étages de l'assemblage vus de dessus : 6, puis 3, puis 1 cube ; 6 + 3 + 1 = 10 cubes.",
    "e3545_q3_corrige": "Pavé droit avec ses 8 sommets marqués : 6 faces, 12 arêtes, 8 sommets.",
    "e3545_q5_corrige": "Pavé droit : les 3 arêtes cachées, en pointillés orange.",
    "e3546_q3_corrige": "Les trois étages de l'assemblage de Léo : 6, 4 et 2 cubes ; 6 + 4 + 2 = 12.",
    "e3547_q2_corrige": "Barres des volumes : A 6 cm³, B 8 cm³, C 8 cm³.",
    "e3547_q5_corrige": "Cube de 2 cm d'arête formé de 2 × 2 × 2 = 8 cubes de 1 cm³.",
    "e3550_q4_corrige": "Vue de dessus codée : arrière 3, 1, 2 ; avant 2, vide, 1 ; 9 cubes.",
    "e3550_q5_corrige": "Vue de face de 6 carrés pour un assemblage de 9 cubes : 3 sont cachés derrière.",
    "e3562_q2_corrige": "Vue de dessus codée de l'assemblage B : 1, 3, 2 derrière et 1, 1, 1 devant ; 9 cubes.",
    "e3552_q5_corrige": "Deux pavés à la même échelle : A, 4 × 3 × 9 = 108 cm³, plus haut ; B, 6 × 5 × 4 = 120 cm³, plus grand volume.",
    "e3559_q3_corrige": "Un cube de bois de 2 cm d'arête contient 8 cubes de 1 cm³ ; la boîte : 24 × 8 = 192 cm³.",
    "e3559_q6_corrige": "Longueur de 8 cm : 3 cm + 3 cm, il reste 2 cm.",
    "e3560_q2_corrige": "Les quatre étages de l'escalier : 8, 6, 4 et 2 cubes ; 20 cubes.",
    "e3560_q5_corrige": "Profil d'un escalier de 6 marches : 21 cubes par rangée, 42 en tout, il en manque 2.",
    "e3561_q3_corrige": "Étage du milieu vu de dessus : le premier tunnel en vert (3 cubes), le deuxième en orange (2 de plus).",
    "e3561_q5_corrige": "Les trois étages du cube percé : 8, 4 et 8 cubes restants ; 20 cm³.",
    "e3565_q2_corrige": "Vue de dessus de l'aquarium : un rectangle de 50 cm sur 30 cm.",
    "e3565_q5_corrige": "Aquarium vu de face, quadrillé tous les 10 cm, rempli d'eau jusqu'à 30 cm : 5 × 3 × 3 = 45 L.",
    "e3565_q6_corrige": "Barre de 45 L partagée en 9 seaux de 5 L.",
}
