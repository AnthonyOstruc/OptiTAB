# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 148 (6e, 01/12) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). La 6e avait déjà 10 exercices : aucun retrait.
# verif_148_origine : lectures, totaux, parts, angles et proportions recalculés depuis DONNEES ; ni « brevet »
# ni moyenne calculée dans les exercices.
SAUVEGARDE = "avant_transition_20261130"

ENONCE = {3815: "tr3815_enonce", 3819: "tr3819_enonce", 3821: "tr3821_enonce"}

ETAPES = {}

ETAPES[3804] = r"""
## Question 1 : La graduation et les moineaux

::: methode
Lire les nombres de l'axe pour trouver le pas, puis suivre le haut de la barre.
:::

::: etape
$0$, $5$, $10$, $15$… : le pas est $5$. La barre des moineaux arrive à $35$.
:::

[IMAGE_2]

::: resultat
De $5$ en $5$ ; $35$ moineaux.
:::

::: attention Erreur fréquente
Compter les traits au lieu de lire les nombres : on trouverait $7$.
:::

## Question 2 : La plus et la moins observée

::: methode
Barre la plus haute : la plus grande valeur ; la plus basse : la plus petite.
:::

::: etape
Moineau $35$, mésange $20$, merle $15$, pigeon $25$, rouge-gorge $10$.
:::

::: resultat
Le moineau ($35$) ; le rouge-gorge ($10$).
:::

::: attention Erreur fréquente
Lire le pigeon à $20$ : sa barre est sur la graduation non écrite, $25$.
:::

## Question 3 : Comparer deux barres

::: methode
« De plus » : une soustraction. « Fois plus » : une multiplication.
:::

::: etape
$35 - 15 = 20$. Puis $10 \times 2 = 20$.
:::

[IMAGE:tr3804_q3_corrige]

::: resultat
$20$ moineaux de plus que de merles ; $2$ fois plus de mésanges que de rouges-gorges.
:::

::: attention Erreur fréquente
Répondre « $10$ de plus » à la question « combien de fois plus ».
:::

## Question 4 : Le total

::: methode
Additionner les cinq barres.
:::

::: etape
$35 + 20 + 15 + 25 + 10 = 105$ ; contrôle : $50 + 55 = 105$.
:::

::: resultat
$105$ oiseaux.
:::

::: attention Erreur fréquente
Oublier une barre : il faut $5$ termes, un par barre.
:::

## Question 5 : Le tiers des oiseaux ?

::: methode
Calculer le tiers du total, puis comparer.
:::

::: etape
$105 \div 3 = 35$.
:::

[IMAGE:tr3804_q5_corrige]

::: resultat
Oui : $35$ est le tiers de $105$.
:::

::: attention Erreur fréquente
Comparer $35$ au tiers de $100$ au lieu du vrai total.
:::

::: retenir
D'abord le titre, les axes et le **pas**, ensuite les valeurs.
:::
"""

ETAPES[3807] = r"""
## Question 1 : La part des platanes

::: methode
Comparer le secteur aux repères : demi-disque, quart de disque.
:::

::: etape
Le secteur des platanes est limité par un diamètre : c'est un demi-disque.
:::

[IMAGE_2]

::: resultat
La moitié des arbres.
:::

::: attention Erreur fréquente
Juger « à l'œil » sans repère sûr.
:::

## Question 2 : Le nombre de platanes

::: methode
Prendre la moitié de l'effectif total.
:::

::: etape
$80 \div 2 = 40$.
:::

::: resultat
$40$ platanes.
:::

::: attention Erreur fréquente
Prendre la moitié d'un autre nombre que le total, $80$.
:::

## Question 3 : Les chênes

::: methode
Un angle droit au centre : un quart de disque.
:::

::: etape
$80 \div 4 = 20$.
:::

::: resultat
Le quart : $20$ chênes.
:::

::: attention Erreur fréquente
Confondre le quart ($80 \div 4$) et le tiers ($80 \div 3$).
:::

## Question 4 : Les tilleuls

::: methode
Calculer le reste, puis le partager en deux secteurs égaux.
:::

::: etape
$80 - 40 - 20 = 20$, puis $20 \div 2 = 10$.
:::

[IMAGE:tr3807_q4_corrige]

::: resultat
$10$ tilleuls (et $10$ autres arbres).
:::

::: attention Erreur fréquente
Croire que chaque couleur vaut un quart parce qu'il y a quatre couleurs.
:::

## Question 5 : L'angle du secteur des tilleuls

::: methode
$10$ sur $80$, c'est un huitième ; le disque entier fait $360^\circ$.
:::

::: etape
$80 \div 10 = 8$, puis $360 \div 8 = 45$.
:::

[IMAGE:tr3807_q5_corrige]

::: resultat
$45^\circ$.
:::

::: attention Erreur fréquente
Prendre l'effectif ($10$) pour l'angle : $10^\circ$.
:::

::: retenir
Moitié $= 180^\circ$ ; quart $= 90^\circ$ ; huitième $= 45^\circ$.
:::
"""

ETAPES[3806] = r"""
## Question 1 : Les mois les plus chauds

::: methode
Chercher les points les plus hauts, puis lire l'axe gradué de $5$ en $5$.
:::

::: etape
Juillet et août sont un peu au-dessus de $20$.
:::

::: resultat
Juillet et août : $21$ °C.
:::

::: attention Erreur fréquente
Lire $20$ : le point est un peu au-dessus de la graduation.
:::

## Question 2 : Les plus froids et l'écart

::: methode
Chercher les points les plus bas, puis une différence.
:::

::: etape
Janvier et décembre : $5$ °C. $21 - 5 = 16$.
:::

[IMAGE:tr3806_q2_corrige]

::: resultat
Janvier et décembre ; écart de $16$ °C.
:::

::: attention Erreur fréquente
Additionner les deux températures au lieu de les soustraire.
:::

## Question 3 : Plus de $15$ °C

::: methode
Une ligne horizontale à $15$ °C ; garder les points au-dessus.
:::

::: etape
Mai $16$, juin $19$, juillet $21$, août $21$, septembre $17$.
:::

[IMAGE_2]

::: resultat
$5$ mois, de mai à septembre.
:::

::: attention Erreur fréquente
Garder octobre ($13$ °C), « à peu près » à $15$.
:::

## Question 4 : La plus forte hausse

::: methode
Calculer la hausse entre chaque mois et le suivant.
:::

::: etape
$1$ ; $3$ ; $3$ ; $4$ ; $3$ ; $2$ de janvier à juillet.
:::

[IMAGE:tr3806_q4_corrige]

::: resultat
Entre avril et mai : $+4$ °C.
:::

::: attention Erreur fréquente
Prendre le point le plus haut (juillet) pour la plus forte hausse.
:::

## Question 5 : La plus forte baisse

::: methode
Calculer la baisse entre chaque mois et le suivant, à partir d'août.
:::

::: etape
$4$ ; $4$ ; $5$ ; $3$ d'août à décembre.
:::

[IMAGE:tr3806_q5_corrige]

::: resultat
Entre octobre et novembre : $-5$ °C.
:::

::: attention Erreur fréquente
Chercher le point le plus bas au lieu du segment qui descend le plus.
:::

::: retenir
La valeur se lit sur la **hauteur** d'un point ; la hausse se voit à la **pente**.
:::
"""

ETAPES[3811] = r"""
## Question 1 : Lecture et total

::: methode
En bas : des nombres de livres. En hauteur : des élèves.
:::

::: etape
Barre « $2$ » : $9$. Total : $3 + 7 + 9 + 5 + 4 + 2 = 30$.
:::

::: resultat
$9$ élèves ; $30$ élèves ont répondu.
:::

::: attention Erreur fréquente
Lire l'axe horizontal comme un nombre d'élèves.
:::

## Question 2 : Au moins $2$ livres

::: methode
« Au moins $2$ » : $2$, $3$, $4$ ou $5$ livres.
:::

::: etape
$9 + 5 + 4 + 2 = 20$.
:::

[IMAGE_2]

::: resultat
$20$ élèves.
:::

::: attention Erreur fréquente
Oublier la barre « $2$ ».
:::

## Question 3 : Au plus $1$ livre

::: methode
« Au plus $1$ » : $0$ ou $1$ livre.
:::

::: etape
$3 + 7 = 10$ ; contrôle : $20 + 10 = 30$.
:::

::: resultat
$10$ élèves.
:::

::: attention Erreur fréquente
Oublier les $3$ élèves qui n'ont lu aucun livre.
:::

## Question 4 : Le nombre de livres

::: methode
On compte des **livres** : élèves $\times$ livres lus, barre par barre.
:::

::: etape
$0 + 7 + 18 + 15 + 16 + 10 = 66$.
:::

[IMAGE:tr3811_q4_corrige]

::: resultat
$66$ livres.
:::

::: attention Erreur fréquente
Additionner les hauteurs ($30$) : ce sont des élèves, pas des livres.
:::

## Question 5 : Les deux tiers ?

::: methode
Diviser par $3$, puis multiplier par $2$.
:::

::: etape
$30 \div 3 = 10$, puis $10 \times 2 = 20$.
:::

[IMAGE:tr3811_q5_corrige]

::: resultat
Oui : $20$ sur $30$, ce sont les deux tiers.
:::

::: attention Erreur fréquente
Multiplier par $2$ sans avoir divisé par $3$.
:::

::: retenir
Se demander toujours **ce que l'on compte** : des élèves ou des livres.
:::
"""

ETAPES[3818] = r"""
## Question 1 : Les surfaces en $1980$ et en $2020$

::: methode
Axe de $1$ en $1$ ; entre deux graduations, estimer au dixième.
:::

::: etape
$1980$ : un peu sous $8$. $2020$ : exactement $4$.
:::

::: resultat
$7{,}7$ et $4{,}0$ millions de km².
:::

::: attention Erreur fréquente
Arrondir $7{,}7$ à $8$ : l'énoncé donne les valeurs au dixième.
:::

## Question 2 : La diminution

::: methode
Une différence, dans la même unité.
:::

::: etape
$7{,}7 - 4{,}0 = 3{,}7$.
:::

[IMAGE:tr3818_q2_corrige]

::: resultat
$3{,}7$ millions de km² en $40$ ans.
:::

::: attention Erreur fréquente
Oublier l'unité : des **millions** de km².
:::

## Question 3 : À chaque décennie ?

::: methode
Comparer chaque barre à la précédente.
:::

::: etape
Baisse, puis hausse ($6{,}1 \to 6{,}3$), puis deux baisses.
:::

[IMAGE_2]

::: resultat
Non : légère hausse entre $1990$ et $2000$.
:::

::: attention Erreur fréquente
Dire « chaque année » : une seule valeur tous les dix ans.
:::

## Question 4 : Divisée par deux ?

::: methode
Comparer la moitié de $7{,}7$ et la valeur de $2020$.
:::

::: etape
$7{,}7 \div 2 = 3{,}85$, et $4{,}0 > 3{,}85$.
:::

[IMAGE:tr3818_q4_corrige]

::: resultat
Presque, mais pas tout à fait.
:::

::: attention Erreur fréquente
Comparer $4{,}0$ à $7{,}7$ sans calculer la moitié.
:::

## Question 5 : Conclusion et précaution

::: methode
Dire ce que montrent les données, sans plus.
:::

::: etape
Forte baisse en $40$ ans ; seulement $5$ valeurs, une par décennie.
:::

::: resultat
La banquise de septembre a perdu près de la moitié de sa surface ; à confirmer année par année.
:::

::: attention Erreur fréquente
Oublier de signaler la hausse entre $1990$ et $2000$.
:::

::: retenir
On décrit la **tendance** et on signale l'exception.
:::
"""

ETAPES[3815] = r"""
## Question 1 : Le plus d'inscrits

::: methode
Comparer directement les inscrits.
:::

::: etape
$12$, $15$ et $18$.
:::

::: resultat
La 6e C ($18$ inscrits).
:::

::: attention Erreur fréquente
Comparer les effectifs des classes au lieu des inscrits.
:::

## Question 2 : Les proportions

::: methode
« Inscrits sur effectif », puis diviser les deux nombres par un même nombre.
:::

::: etape
$12$ sur $24$ : $1$ sur $2$. $15$ sur $20$ : $3$ sur $4$. $18$ sur $27$ : $2$ sur $3$.
:::

[IMAGE:tr3815_q2_corrige]

::: resultat
La moitié, les trois quarts, les deux tiers.
:::

::: attention Erreur fréquente
Diviser un seul des deux nombres.
:::

## Question 3 : Le classement

::: methode
Écrire les trois proportions « sur $12$ ».
:::

::: etape
$6$ sur $12$ ; $9$ sur $12$ ; $8$ sur $12$.
:::

[IMAGE_1]

::: resultat
6e B, puis 6e C, puis 6e A.
:::

::: attention Erreur fréquente
Comparer seulement les premiers nombres ($3 > 2$).
:::

## Question 4 : L'affirmation de Hugo

::: methode
Groupes de tailles différentes : comparer les proportions.
:::

::: etape
6e C : les deux tiers. 6e B : les trois quarts, c'est plus.
:::

::: resultat
Hugo a tort : la 6e B a la plus grande part d'inscrits.
:::

::: attention Erreur fréquente
Croire que plus d'inscrits veut dire une plus grande part.
:::

## Question 5 : Avec $4$ nouveaux élèves

::: methode
Recalculer la 6e A, puis la comparer aux deux tiers.
:::

::: etape
$16$ inscrits sur $28$ ; $12$ non-inscrits, et $16 < 2 \times 12$.
:::

[IMAGE:tr3815_q5_corrige]

::: resultat
Non : la 6e A reste sous les deux tiers.
:::

::: attention Erreur fréquente
Ajouter $4$ aux inscrits sans l'ajouter à l'effectif.
:::

::: retenir
Pour comparer des groupes de tailles différentes, on compare des **proportions**.
:::
"""

ETAPES[3819] = r"""
## Question 1 : L'effectif total

::: methode
Additionner les effectifs.
:::

::: etape
$12 + 6 + 3 + 3 = 24$.
:::

::: resultat
$24$ élèves.
:::

::: attention Erreur fréquente
Oublier la case « autre ».
:::

## Question 2 : Les parts

::: methode
« Effectif sur $24$ », puis reconnaître une fraction simple.
:::

::: etape
$12$ sur $24$ ; $6$ sur $24$ ; $3$ sur $24$, deux fois.
:::

::: resultat
La moitié, le quart, un huitième, un huitième.
:::

::: attention Erreur fréquente
Prendre « $3$ sur $24$ » pour un tiers.
:::

## Question 3 : Les angles

::: methode
Chaque élève vaut $360 \div 24 = 15^\circ$.
:::

::: etape
$12 \times 15 = 180$ ; $6 \times 15 = 90$ ; $3 \times 15 = 45$.
:::

[IMAGE:tr3819_q3_corrige]

::: resultat
$180^\circ$, $90^\circ$, $45^\circ$, $45^\circ$.
:::

::: attention Erreur fréquente
Prendre l'effectif pour l'angle : $12^\circ$, $6^\circ$…
:::

## Question 4 : La construction

::: methode
Un cercle, un rayon, puis chaque angle au rapporteur, à la suite.
:::

::: etape
$180^\circ$ (chien), $90^\circ$ (chat), $45^\circ$ (poisson) ; le reste : $45^\circ$.
:::

[IMAGE_1]

::: resultat
Le diagramme, avec sa légende.
:::

::: attention Erreur fréquente
Oublier la légende.
:::

## Question 5 : La vérification

::: methode
La somme des angles fait $360^\circ$.
:::

::: etape
$180 + 90 + 45 + 45 = 360$.
:::

::: resultat
Le diagramme est complet.
:::

::: attention Erreur fréquente
Ne pas contrôler : un angle faux laisserait un trou dans le disque.
:::

::: retenir
Angle d'un secteur $=$ la même part de $360^\circ$ que la part de l'effectif.
:::
"""

ETAPES[3816] = r"""
## Question 1 : Les ventes

::: methode
Lire le titre de l'axe : des **milliers** de vélos.
:::

::: etape
$2023$ : $96$ ; $2024$ : $100$ (en milliers).
:::

::: resultat
$96\,000$ et $100\,000$ vélos.
:::

::: attention Erreur fréquente
Répondre « $96$ vélos ».
:::

## Question 2 : L'augmentation

::: methode
Une différence.
:::

::: etape
$100\,000 - 96\,000 = 4\,000$.
:::

::: resultat
$4\,000$ vélos de plus.
:::

::: attention Erreur fréquente
Soustraire $96$ et $100$ sans revenir aux milliers.
:::

## Question 3 : L'impression visuelle

::: methode
Compter les graduations de chaque barre depuis le bas du dessin.
:::

::: etape
$2023$ : de $94$ à $96$, $2$ graduations. $2024$ : $6$ graduations.
:::

[IMAGE:tr3816_q3_corrige]

::: resultat
$3$ fois plus haute ($6 = 3 \times 2$).
:::

::: attention Erreur fréquente
Croire que les ventes ont vraiment triplé.
:::

## Question 4 : Pourquoi c'est trompeur

::: methode
Une barre honnête part de $0$.
:::

::: etape
L'axe commence à $94$ : le bas des barres est coupé.
:::

[IMAGE:tr3816_q4_corrige]

::: resultat
Les barres ne sont plus proportionnelles aux ventes.
:::

::: attention Erreur fréquente
Se fier aux hauteurs sans lire les nombres de l'axe.
:::

## Question 5 : Le diagramme honnête

::: methode
Axe depuis $0$, gradué régulièrement.
:::

::: etape
De $0$ à $100$, de $20$ en $20$ : deux barres presque égales.
:::

[IMAGE_2]

::: resultat
« Légère hausse : de $96\,000$ à $100\,000$ vélos. »
:::

::: attention Erreur fréquente
Garder le mot « exploser » de la publicité.
:::

::: retenir
Avant de croire un graphique : l'axe part-il de $0$ ?
:::
"""

ETAPES[3820] = r"""
## Question 1 : Le mois le plus pluvieux

::: methode
Lire les douze barres et chercher la plus haute.
:::

::: etape
Octobre : $80$ mm, devant novembre ($75$).
:::

::: resultat
Vrai.
:::

::: attention Erreur fréquente
Confondre octobre et novembre, presque aussi hauts.
:::

## Question 2 : Quatre fois plus ?

::: methode
« Fois plus » : une multiplication.
:::

::: etape
Juillet $20$ mm ; $20 \times 4 = 80$.
:::

[IMAGE:tr3820_q2_corrige]

::: resultat
Vrai.
:::

::: attention Erreur fréquente
Juger à l'œil au lieu de calculer.
:::

## Question 3 : L'été, saison la plus sèche ?

::: methode
Additionner les trois mois de chaque saison.
:::

::: etape
Hiver $180$ ; printemps $155$ ; été $95$ ; automne $205$ (mm).
:::

[IMAGE:tr3820_q3_corrige]

::: resultat
Vrai : $95$ mm, le moins.
:::

::: attention Erreur fréquente
Ne regarder que juillet au lieu des trois mois.
:::

## Question 4 : Plus de $600$ mm ?

::: methode
Additionner les quatre saisons.
:::

::: etape
$180 + 155 + 95 + 205 = 635$.
:::

::: resultat
Vrai : $635$ mm.
:::

::: attention Erreur fréquente
Oublier un mois en additionnant les douze barres.
:::

## Question 5 : Moins de la moitié des mois ?

::: methode
« Au moins $50$ mm » : $50$ ou plus ; comparer à $6$, la moitié de $12$.
:::

::: etape
$8$ mois, et $8 > 6$.
:::

[IMAGE_2]

::: resultat
Faux : $8$ mois sur $12$.
:::

::: attention Erreur fréquente
Exclure les mois à $50$ mm exactement.
:::

::: retenir
Pour juger une affirmation : la **traduire en calcul**, puis comparer.
:::
"""

ETAPES[3821] = r"""
## Question 1 : Les totaux

::: methode
Additionner chaque colonne.
:::

::: etape
$18 + 12 + 8 + 6 + 4 = 48$ ; $12 + 9 + 4 + 5 + 2 = 32$.
:::

::: resultat
$48$ en $2024$, $32$ en $2025$.
:::

::: attention Erreur fréquente
Additionner une ligne (une espèce) au lieu d'une colonne.
:::

## Question 2 : Une baisse d'un tiers ?

::: methode
Calculer la baisse et le tiers de la valeur de départ.
:::

::: etape
$48 - 32 = 16$ et $48 \div 3 = 16$.
:::

[IMAGE:tr3821_q2_corrige]

::: resultat
Exact.
:::

::: attention Erreur fréquente
Prendre le tiers de $32$, la valeur d'arrivée.
:::

## Question 3 : Les espèces

::: methode
La baisse de chaque espèce ; puis chercher une moitié.
:::

::: etape
Baisses : $6$, $3$, $4$, $1$, $2$. Paon du jour : $8 \to 4$ ; citron : $4 \to 2$.
:::

[IMAGE:tr3821_q3_corrige]

::: resultat
La piéride ($-6$) ; paon du jour et citron divisés par deux.
:::

::: attention Erreur fréquente
Confondre « perdu le plus » et « diminué le plus en part ».
:::

## Question 4 : Le diagramme de $2025$

::: methode
Graduation régulière depuis $0$ ; une barre par espèce.
:::

::: etape
Hauteurs $12$, $9$, $4$, $5$ et $2$.
:::

[IMAGE_1]

::: resultat
La piéride reste la plus observée.
:::

::: attention Erreur fréquente
Tracer les valeurs de $2024$ au lieu de $2025$.
:::

## Question 5 : La part des piérides

::: methode
« Piérides sur total », puis simplifier.
:::

::: etape
$18$ sur $48$ et $12$ sur $32$ : $3$ sur $8$ les deux fois.
:::

[IMAGE:tr3821_q5_corrige]

::: resultat
Même part ; baisse d'un tiers à confirmer par d'autres comptages.
:::

::: attention Erreur fréquente
Conclure sur toute la région avec un seul jardin et deux années.
:::

::: retenir
Calculer, représenter, puis **conclure prudemment**.
:::
"""

ALT = {
    "cours_pas": "Barre dont le haut est à mi-chemin entre 10 et 15 sur un axe gradué de 5 en 5 : environ 12,5.",
    "cours_plus_fois": "Fraise 40 et orange 10 : 40 − 10 = 30 de plus ; quatre barres de 10 empilées font 40, 4 fois plus.",
    "cours_reperes_disque": "Trois disques : un demi-disque, la moitié, 180° ; un quart, 90° ; un huitième, 45°.",
    "cours_lire_courbe": "Masse d'un chiot selon l'âge : à 3 mois on lit 6 kg ; 10 kg est atteint à 5 mois.",
    "tr3815_enonce": "Élèves inscrits à l'AS : 6e A 12 sur 24, 6e B 15 sur 20, 6e C 18 sur 27.",
    "tr3819_enonce": "Un cercle et un rayon ; légende : chien 12, chat 6, poisson 3, autre 3 ; le disque entier représente les 24 élèves.",
    "tr3821_enonce": "Un papillon ; comptage au même endroit, pendant la même durée, en 2024 et en 2025.",
    "tr3804_q3_corrige": "Moineau 35 et merle 15 : 20 de plus ; deux barres de 10 empilées font la mésange, 20 : 2 fois plus.",
    "tr3804_q5_corrige": "Bande des 105 oiseaux en trois tiers de 35 : les moineaux remplissent exactement un tiers.",
    "tr3807_q4_corrige": "Bande des 80 arbres : platanes 40, chênes 20, tilleuls 10, autres 10.",
    "tr3807_q5_corrige": "Disque partagé en huit secteurs égaux : le secteur des tilleuls, un huitième, mesure 45°.",
    "tr3806_q2_corrige": "Échelle des températures : 21 °C en juillet et août, 5 °C en janvier et décembre ; écart de 16 °C.",
    "tr3806_q4_corrige": "Hausse d'un mois au suivant, de janvier à juillet : 1, 3, 3, 4, 3, 2 °C ; la plus forte, 4 °C, d'avril à mai.",
    "tr3806_q5_corrige": "Baisse d'un mois au suivant, d'août à décembre : 4, 4, 5, 3 °C ; la plus forte, 5 °C, d'octobre à novembre.",
    "tr3811_q4_corrige": "Livres lus par chaque groupe : 3 × 0, 7 × 1, 9 × 2, 5 × 3, 4 × 4, 2 × 5 ; en tout 66 livres.",
    "tr3811_q5_corrige": "Bande des 30 élèves en trois tiers : les 20 élèves qui ont lu au moins 2 livres en remplissent deux.",
    "tr3818_q2_corrige": "Banquise : 7,7 en 1980 et 4,0 en 2020 ; l'écart est de 3,7 millions de km².",
    "tr3818_q4_corrige": "La moitié de 7,7, soit 3,85, tracée en pointillés : la barre de 2020, 4,0, la dépasse un peu.",
    "tr3815_q2_corrige": "Élèves en groupes égaux : 6e A, 1 groupe inscrit sur 2 ; 6e B, 3 sur 4 ; 6e C, 2 sur 3.",
    "tr3815_q5_corrige": "Deux bandes de même longueur avec la ligne des deux tiers : 6e A, 16 sur 28, reste avant ; 6e C, 18 sur 27, l'atteint.",
    "tr3819_q3_corrige": "Disque partagé en 24 secteurs de 15°, un par élève : le chien en couvre 12, soit 180°.",
    "tr3816_q3_corrige": "Axe qui commence à 94 : la barre de 2023 fait 2 graduations, celle de 2024 en fait 6, trois fois plus.",
    "tr3816_q4_corrige": "Les barres complètes depuis 0 : la partie de 0 à 94, en gris, était coupée ; seul le petit haut rouge était dessiné.",
    "tr3820_q2_corrige": "Quatre barres de 20 mm empilées, juillet, font la barre d'octobre, 80 mm.",
    "tr3820_q3_corrige": "Pluie par saison : hiver 180, printemps 155, été 95, automne 205 mm ; l'été est la plus sèche.",
    "tr3821_q2_corrige": "Bande de 2024, 48, en trois tiers de 16 ; en 2025, 32, il manque un tiers.",
    "tr3821_q3_corrige": "Comptages 2024 et 2025 par espèce : paon du jour 8 puis 4 et citron 4 puis 2, divisés par deux, en vert.",
    "tr3821_q5_corrige": "Deux bandes de 8 parts : 3 parts de piérides chaque année, 18 sur 48 et 12 sur 32.",
}
