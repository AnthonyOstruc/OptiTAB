# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 277 (01/12) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). La 5e avait déjà 10 exercices : aucun retrait.
# Corrigés réécrits courts (ETAPES). verif_277_origine recalcule chaque volume, aire et conversion à part ;
# interdits : « brevet », Pythagore, racine, « pyramide » (hors cours).
SAUVEGARDE = "avant_transition_20261130"

ETAPES = {}

ETAPES[3050] = r"""
## Question 1 : Nommer les solides

::: methode
On regarde la forme des faces.
:::

::: etape
Six carrés : cube ; six rectangles : pavé droit ; deux disques : cylindre ; deux polygones superposables et des rectangles : prisme droit.
:::

[IMAGE_3]

::: resultat
1 : cube ; 2 : prisme droit ; 3 : cylindre de révolution ; 4 : pavé droit ; 5 : prisme droit.
:::

::: attention Erreur fréquente
Appeler « cylindre » un prisme : un cylindre a des bases en forme de disques.
:::

## Question 2 : Les prismes droits

::: methode
Prisme droit : deux bases polygonales superposables et parallèles, faces latérales rectangulaires.
:::

::: etape
Le cube et le pavé droit sont des prismes droits particuliers ; le cylindre n'a pas de bases polygonales.
:::

::: resultat
Les solides 1, 2, 4 et 5.
:::

::: attention Erreur fréquente
Oublier le cube et le pavé droit.
:::

## Question 3 : Les bases du solide 5

::: methode
On cherche les deux faces superposables et parallèles.
:::

::: etape
Le solide est couché : ses faces avant et arrière ont la forme d'une maison.
:::

::: resultat
Ses faces avant et arrière, des pentagones.
:::

::: attention Erreur fréquente
Prendre la face du dessous, qui est un rectangle.
:::

## Question 4 : Bases et faces latérales du prisme

::: methode
Bases : les deux triangles parallèles ; faces latérales : les autres faces.
:::

::: etape
Les triangles $ABC$ et $DEF$ sont reliés par trois rectangles.
:::

[IMAGE_4]

::: resultat
Bases $ABC$ et $DEF$ ; faces latérales $ABED$, $BCFE$, $ACFD$ : des rectangles.
:::

::: attention Erreur fréquente
Prendre une face latérale comme base.
:::

## Question 5 : Faces, arêtes et sommets

::: methode
Base à $n$ côtés : $n + 2$ faces, $3 \times n$ arêtes, $2 \times n$ sommets.
:::

::: etape
$n = 3$ : $3 + 2 = 5$ ; $3 \times 3 = 9$ ; $2 \times 3 = 6$.
:::

::: resultat
$5$ faces, $9$ arêtes, $6$ sommets.
:::

::: attention Erreur fréquente
Oublier les arêtes en pointillés en comptant sur le dessin.
:::

## Question 6 : Les arêtes en pointillés

::: methode
En perspective cavalière, les arêtes cachées sont en pointillés.
:::

::: etape
$C$ est à l'arrière : les arêtes qui partent de $C$ sont derrière les faces visibles.
:::

::: resultat
$[AC]$, $[BC]$ et $[CF]$, car elles sont cachées.
:::

::: attention Erreur fréquente
Croire que les pointillés montrent des arêtes plus courtes.
:::

## Question 7 : Arêtes de même longueur, faces parallèles

::: methode
Les arêtes latérales ont toutes pour longueur la hauteur du prisme.
:::

::: etape
Arêtes latérales : $[AD]$, $[BE]$, $[CF]$ ; les bases $ABC$ et $DEF$ sont parallèles.
:::

[IMAGE:tr3050_q7]

::: resultat
$[BE]$ et $[CF]$ ; la face $DEF$.
:::

::: attention Erreur fréquente
Citer $[DE]$ : c'est un côté d'une base.
:::

::: retenir
Prisme droit : deux bases superposables et parallèles, arêtes latérales toutes de même longueur.
:::
"""

ETAPES[3054] = r"""
## Question 1 : Le nombre de cubes de chaque pile

::: methode
Vue de dessus : on écrit dans chaque case le nombre de cubes de la pile.
:::

::: etape
Chaque pile va jusqu'au sol : on compte aussi les cubes cachés dessous.
:::

[IMAGE_3]

::: resultat
Fond : $3$, $2$, $2$ ; devant : $1$, $2$, $1$.
:::

::: attention Erreur fréquente
Oublier les cubes cachés sous les cubes visibles.
:::

## Question 2 : Le nombre total de cubes et le volume

::: methode
On additionne les nombres de la vue de dessus ; un cube vaut $1$ cm³.
:::

::: etape
$3 + 2 + 2 + 1 + 2 + 1 = 11$.
:::

::: resultat
$11$ cubes ; $11$ cm³.
:::

::: attention Erreur fréquente
Compter seulement les cubes visibles sur le dessin.
:::

## Question 3 : La vue de face et la vue de droite

::: methode
Chaque colonne montre sa pile la plus haute.
:::

::: etape
De face : $3$, $2$, $2$ ; de droite : $2$ (devant) puis $3$ (fond).
:::

::: resultat
Vue de face : $3$, $2$, $2$ carrés ; vue de droite : $2$, $3$ carrés.
:::

::: attention Erreur fréquente
Dessiner seulement les piles de devant.
:::

## Question 4 : Un cube de plus

::: methode
La vue de face ne montre que la pile la plus haute de chaque colonne.
:::

::: etape
À gauche : $2$ cubes devant, $3$ au fond : on voit toujours $3$ carrés.
:::

[IMAGE:tr3054_q4]

::: resultat
La vue de face ne change pas ; le volume devient $12$ cm³.
:::

::: attention Erreur fréquente
Croire qu'un cube ajouté se voit sur toutes les vues.
:::

## Question 5 : Le pavé droit

::: methode
Cubes d'une couche $\times$ nombre de couches.
:::

::: etape
$5 \times 2 = 10$ cubes par couche ; $10 \times 3 = 30$.
:::

[IMAGE_4]

::: resultat
a) $10$ cubes par couche, $3$ couches. b) $30$ cm³ $= 5 \times 2 \times 3$.
:::

::: attention Erreur fréquente
Additionner $5 + 2 + 3$ au lieu de multiplier.
:::

::: retenir
Le volume d'un empilement est son nombre de cubes de $1$ cm³.
:::
"""

ETAPES[3047] = r"""
## Question 1 : Six carrés, mais pas n'importe comment

::: methode
Un cube a $6$ faces carrées.
:::

::: etape
Il faut $6$ carrés, mais au pliage deux carrés peuvent arriver au même endroit.
:::

::: resultat
Un cube a $6$ faces ; six carrés ne suffisent pas, la disposition compte.
:::

::: attention Erreur fréquente
Croire que tout assemblage de six carrés se plie en cube.
:::

## Question 2 : Les patrons de cube

::: methode
On choisit un carré comme fond et on replie les autres en pensée.
:::

::: etape
A et C se ferment sans chevauchement.
:::

[IMAGE_3]

::: resultat
A et C.
:::

::: attention Erreur fréquente
Juger à l'œil sans replier.
:::

## Question 3 : Les assemblages qui ne conviennent pas

::: methode
Deux carrés à la même place, ou un bloc de $2 \times 2$ : pas un patron.
:::

::: etape
B : les deux carrés des bouts se replient tous deux sur le dessus. D : bloc de $2 \times 2$ carrés.
:::

::: resultat
B : deux carrés se superposent sur le dessus ; D : bloc de $2 \times 2$ carrés.
:::

::: attention Erreur fréquente
Oublier qu'à un sommet du cube, seules trois faces se rejoignent.
:::

## Question 4 : Les faces opposées dans le patron A

::: methode
Sur une ligne, deux carrés séparés par un seul carré deviennent des faces opposées.
:::

::: etape
$2$ et $4$ sont séparés par $3$ ; $5$ et $6$ sont séparés par $2$.
:::

[IMAGE:tr3047_q4]

::: resultat
Face $4$ ; face $6$.
:::

::: attention Erreur fréquente
Répondre la face $3$ : elle touche la face $2$.
:::

## Question 5 : Les longueurs du patron du pavé

::: methode
Les bords qui se rejoignent au pliage ont la même longueur.
:::

::: etape
Autour du fond de $5$ cm sur $3$ cm, les faces ont pour hauteur $2$ cm.
:::

[IMAGE_4]

::: resultat
$a = 2$ cm, $b = 3$ cm, $c = 5$ cm.
:::

::: attention Erreur fréquente
Mélanger la hauteur et la largeur du pavé.
:::

::: retenir
Patron : six faces sans chevauchement ; deux bords collés ont la même longueur.
:::
"""

ETAPES[3045] = r"""
## Question 1 : Unités de volume

::: methode
Entre deux unités de volume voisines : $\times 1\,000$ ou $\div 1\,000$.
:::

::: etape
$3 \times 1\,000 = 3\,000$ ; $4\,500 \div 1\,000 = 4{,}5$ ; $2{,}5 \times 1\,000 = 2\,500$ ; $750 \div 1\,000 = 0{,}75$.
:::

[IMAGE:tr3045_q1]

::: resultat
a) $3\,000$ cm³ ; b) $4{,}5$ dm³ ; c) $2\,500$ dm³ ; d) $0{,}75$ cm³.
:::

::: attention Erreur fréquente
Multiplier par $10$ ou par $100$, comme pour les longueurs ou les aires.
:::

## Question 2 : Contenances

::: methode
$1$ L $= 100$ cL $= 1\,000$ mL ; $1$ cL $= 10$ mL.
:::

::: etape
$1{,}5 \times 100 = 150$ ; $33 \times 10 = 330$ ; $250 \div 1\,000 = 0{,}25$.
:::

::: resultat
a) $150$ cL ; b) $330$ mL ; c) $0{,}25$ L.
:::

::: attention Erreur fréquente
Diviser au lieu de multiplier vers une unité plus petite.
:::

## Question 3 : Du volume à la contenance

::: methode
$1$ dm³ $= 1$ L ; $1$ cm³ $= 1$ mL ; $1$ m³ $= 1\,000$ L.
:::

::: etape
$330 \div 10 = 33$ ; $1{,}2 \times 1\,000 = 1\,200$.
:::

::: resultat
a) $2$ L ; b) $330$ mL $= 33$ cL ; c) $1\,200$ L.
:::

::: attention Erreur fréquente
Croire qu'un mètre cube vaut un litre.
:::

## Question 4 : La brique de jus

::: methode
Pavé droit : $L \times \ell \times h$, puis $1\,000$ cm³ $= 1$ L.
:::

::: etape
$9 \times 6 = 54$ ; $54 \times 20 = 1\,080$.
:::

[IMAGE_2]

::: resultat
$1\,080$ cm³ $= 1{,}08$ L : oui, elle peut contenir $1$ L.
:::

::: attention Erreur fréquente
Additionner les trois dimensions.
:::

## Question 5 : Ranger des quantités

::: methode
On convertit tout dans la même unité, le mL.
:::

::: etape
$0{,}4 \times 1\,000 = 400$ ; $42 \times 10 = 420$ ; $0{,}000\,5$ m³ $= 0{,}5$ L $= 500$ mL.
:::

[IMAGE:tr3045_q5]

::: resultat
$380$ cm³ $< 0{,}4$ L $< 42$ cL $< 0{,}000\,5$ m³.
:::

::: attention Erreur fréquente
Comparer les nombres sans les unités : $0{,}000\,5$ semble le plus petit.
:::

::: retenir
Volumes : $\times 1\,000$ d'une unité à la suivante ; $1$ dm³ $= 1$ L et $1$ cm³ $= 1$ mL.
:::
"""

ETAPES[3055] = r"""
## Question 1 : Le pavé droit A

::: methode
$L \times \ell \times h$, ou $\mathcal{B} \times h$ avec $\mathcal{B} = L \times \ell$.
:::

::: etape
$6 \times 4 = 24$ ; $24 \times 2{,}5 = 60$.
:::

[IMAGE_2]

::: resultat
$V_A = 6 \times 4 \times 2{,}5 = 60$ cm³, des deux façons.
:::

::: attention Erreur fréquente
Oublier une des trois dimensions.
:::

## Question 2 : Le prisme B

::: methode
Les bases sont les triangles du dessous et du dessus ; aire d'un triangle : base $\times$ hauteur $\div 2$.
:::

::: etape
$\mathcal{B} = 5 \times 4 \div 2 = 10$ ; $V_B = 10 \times 9 = 90$.
:::

::: resultat
Bases : les triangles du dessous et du dessus ; $\mathcal{B} = 10$ cm², $V_B = 90$ cm³.
:::

::: attention Erreur fréquente
Oublier de diviser par $2$ l'aire du triangle.
:::

## Question 3 : Le prisme couché C

::: methode
Prisme couché : bases à l'avant et à l'arrière ; hauteur : longueur du prisme.
:::

::: etape
$\mathcal{B} = 6 \times 4 \div 2 = 12$ ; $V_C = 12 \times 10 = 120$.
:::

::: resultat
Bases : les triangles avant et arrière ; $h = 10$ cm ; $V_C = 120$ cm³.
:::

::: attention Erreur fréquente
Prendre $4$ cm, la hauteur du triangle, comme hauteur du prisme.
:::

## Question 4 : Comparer

::: methode
On compare les trois volumes, tous en cm³.
:::

::: etape
$60 < 90 < 120$.
:::

::: resultat
$V_A < V_B < V_C$.
:::

::: attention Erreur fréquente
Ranger d'après la taille du dessin.
:::

## Question 5 : Retrouver une hauteur

::: methode
$V = \mathcal{B} \times h$, donc $h = V \div \mathcal{B}$.
:::

::: etape
$105 \div 15 = 7$.
:::

[IMAGE:tr3055_q5]

::: resultat
$h = 7$ cm.
:::

::: attention Erreur fréquente
Multiplier $105$ par $15$.
:::

::: retenir
Volume d'un prisme droit : aire de la base $\times$ hauteur du prisme.
:::
"""

ETAPES[3051] = r"""
## Question 1 : Le cylindre 1

::: methode
$\mathcal{B} = \pi \times r^2$, puis $V = \mathcal{B} \times h$.
:::

::: etape
$\pi \times 3^2 = 9\pi$ ; $9\pi \times 10 = 90\pi$.
:::

[IMAGE_2]

::: resultat
$\mathcal{B} = 9\pi$ cm² ; $V_1 = 90\pi$ cm³ $\approx 282{,}7$ cm³.
:::

::: attention Erreur fréquente
Calculer $3 \times 2$ au lieu de $3^2$.
:::

## Question 2 : Le cylindre 2

::: methode
Rayon : diamètre $\div 2$.
:::

::: etape
$r = 8 \div 2 = 4$ ; $\pi \times 4^2 \times 5 = 80\pi$.
:::

[IMAGE:tr3051_q2]

::: resultat
$V_2 = 80\pi$ cm³ $\approx 251{,}3$ cm³.
:::

::: attention Erreur fréquente
Prendre $8$ cm comme rayon : on trouverait $320\pi$ cm³.
:::

## Question 3 : Le cylindre 3

::: methode
Même unité : $1{,}5$ dm $= 15$ cm ; puis $1$ cL $= 10$ cm³.
:::

::: etape
$\pi \times 2^2 \times 15 = 60\pi \approx 188{,}5$ ; $188{,}5 \div 10 \approx 18{,}8$.
:::

::: resultat
$V_3 = 60\pi$ cm³ $\approx 188{,}5$ cm³ ; environ $18{,}8$ cL.
:::

::: attention Erreur fréquente
Calculer avec $1{,}5$ sans convertir les dm en cm.
:::

## Question 4 : Ranger

::: methode
On compare les valeurs exactes : les nombres devant $\pi$.
:::

::: etape
$60\pi < 80\pi < 90\pi$.
:::

[IMAGE:tr3051_q4]

::: resultat
Cylindre 3, cylindre 2, cylindre 1.
:::

::: attention Erreur fréquente
Ranger selon la hauteur : le cylindre 3 est le plus haut, mais le plus petit.
:::

## Question 5 : L'affirmation de Tom

::: methode
Le volume dépend aussi du rayon, qui est au carré.
:::

::: etape
Moitié de $V_1$ : $90\pi \div 2 = 45\pi$ ; or $V_2 = 80\pi$.
:::

[IMAGE:tr3051_q5]

::: resultat
Non : $V_2 = 80\pi$ cm³, et non $45\pi$ cm³.
:::

::: attention Erreur fréquente
Ne regarder que la hauteur.
:::

::: retenir
Cylindre : $V = \pi \times r^2 \times h$, avec le rayon et non le diamètre.
:::
"""

ETAPES[3061] = r"""
## Question 1 : Bases et faces latérales

::: methode
Bases : les deux faces superposables et parallèles.
:::

::: etape
La boîte est couchée ; base à $3$ côtés : $3$ faces latérales.
:::

::: resultat
Les triangles avant et arrière ; $3$ faces latérales rectangulaires.
:::

::: attention Erreur fréquente
Prendre la face du dessous comme base.
:::

## Question 2 : Les longueurs du patron

::: methode
Chaque côté d'une base est collé à une face de même longueur ; les rectangles ont pour largeur la longueur de la boîte.
:::

::: etape
Rectangles de $6$, $8$ et $10$ cm, tous de $15$ cm.
:::

[IMAGE_3]

::: resultat
$a = 8$ cm, $b = 10$ cm, $c = 15$ cm.
:::

::: attention Erreur fréquente
Prendre $c = 10$ cm, le grand côté du triangle.
:::

## Question 3 : Aire d'une base, volume et contenance

::: methode
Triangle rectangle : $\mathcal{B} = 6 \times 8 \div 2$ ; puis $V = \mathcal{B} \times h$.
:::

::: etape
$\mathcal{B} = 24$ ; $24 \times 15 = 360$ ; $1$ cm³ $= 1$ mL.
:::

[IMAGE_4]

::: resultat
$\mathcal{B} = 24$ cm² ; $V = 360$ cm³ ; $360$ mL.
:::

::: attention Erreur fréquente
Prendre $10$ cm comme hauteur du triangle.
:::

## Question 4 : Une boîte de $0{,}6$ L

::: methode
$0{,}6$ L $= 600$ cm³, puis $h = V \div \mathcal{B}$.
:::

::: etape
$600 \div 24 = 25$.
:::

[IMAGE:tr3061_q4]

::: resultat
$25$ cm.
:::

::: attention Erreur fréquente
Diviser $0{,}6$ par $24$ sans convertir.
:::

## Question 5 : L'aire du carton

::: methode
Patron : deux triangles et trois rectangles.
:::

::: etape
$6 \times 25 = 150$ ; $8 \times 25 = 200$ ; $10 \times 25 = 250$ ; $2 \times 24 = 48$.
:::

[IMAGE:tr3061_q5]

::: resultat
$48 + 600 = 648$ cm².
:::

::: attention Erreur fréquente
Oublier les deux bases.
:::

::: retenir
Patron d'un prisme droit : deux bases et des rectangles dont la largeur est la hauteur du prisme.
:::
"""

ETAPES[3052] = r"""
## Question 1 : Le patron de la boîte

::: methode
Patron d'un cylindre : deux disques et un rectangle.
:::

::: etape
$r = 10 \div 2 = 5$ ; longueur du rectangle : $\pi \times 10 = 10\pi$.
:::

[IMAGE_2]

::: resultat
Deux disques de rayon $5$ cm et un rectangle de $11$ cm sur $10\pi \approx 31{,}4$ cm.
:::

::: attention Erreur fréquente
Donner au rectangle la longueur du diamètre, $10$ cm.
:::

## Question 2 : L'étiquette à plat

::: methode
L'étiquette déroulée est un rectangle ; sa longueur est le tour de la base.
:::

::: etape
$10\pi \approx 31{,}415\ldots$, arrondi au millimètre : $31{,}4$ cm.
:::

[IMAGE:tr3052_q2]

::: resultat
Un rectangle ; longueur $\approx 31{,}4$ cm.
:::

::: attention Erreur fréquente
Arrondir au centimètre au lieu du millimètre.
:::

## Question 3 : L'aire de l'étiquette

::: methode
Aire d'un rectangle : longueur $\times$ largeur.
:::

::: etape
$10\pi \times 11 = 110\pi \approx 345{,}6$.
:::

::: resultat
$110\pi \approx 346$ cm².
:::

::: attention Erreur fréquente
Arrondir trop tôt : on garde $10\pi$ jusqu'au bout.
:::

## Question 4 : Le volume de la boîte

::: methode
$V = \pi \times r^2 \times h$.
:::

::: etape
$\pi \times 5^2 = 25\pi$ ; $25\pi \times 11 = 275\pi \approx 863{,}9$.
:::

[IMAGE_3]

::: resultat
$V = 275\pi$ cm³ $\approx 864$ cm³.
:::

::: attention Erreur fréquente
Prendre le diamètre comme rayon : environ $3\,456$ cm³, plus de trois litres.
:::

## Question 5 : La contenance annoncée

::: methode
$1$ cm³ $= 1$ mL : on compare $864$ mL et $850$ mL.
:::

::: etape
$864 - 850 = 14$.
:::

[IMAGE:tr3052_q5]

::: resultat
Oui ; environ $14$ mL vides.
:::

::: attention Erreur fréquente
Croire que des cm³ et des mL ne se comparent pas.
:::

::: retenir
La surface latérale d'un cylindre se déroule en un rectangle de $h$ sur $\pi \times d$.
:::
"""

ETAPES[3059] = r"""
## Question 1 : Volume et contenance de l'aquarium

::: methode
Pavé droit : $L \times \ell \times h$ ; $1$ L $= 1\,000$ cm³.
:::

::: etape
$60 \times 30 = 1\,800$ ; $1\,800 \times 40 = 72\,000$.
:::

::: resultat
$72\,000$ cm³, soit $72$ L.
:::

::: attention Erreur fréquente
Diviser par $100$ pour passer en litres.
:::

## Question 2 : La hauteur de l'eau

::: methode
$54$ L $= 54\,000$ cm³ ; hauteur : volume $\div$ aire du fond.
:::

::: etape
$54\,000 \div 1\,800 = 30$.
:::

[IMAGE_2]

::: resultat
$30$ cm.
:::

::: attention Erreur fréquente
Diviser par $60$ seulement : il faut l'aire du fond.
:::

## Question 3 : Le volume du décor

::: methode
$V = \pi \times r^2 \times h$, puis $1\,000$ cm³ $= 1$ L.
:::

::: etape
$\pi \times 5^2 \times 20 = 500\pi \approx 1\,570{,}8$ ; $1\,571 \div 1\,000 \approx 1{,}6$.
:::

::: resultat
$500\pi$ cm³ $\approx 1\,571$ cm³ $\approx 1{,}6$ L.
:::

::: attention Erreur fréquente
Oublier le carré du rayon.
:::

## Question 4 : La nouvelle hauteur de l'eau

::: methode
Le décor ($20$ cm) est sous l'eau ($30$ cm) : l'eau monte de son volume $\div 1\,800$.
:::

::: etape
$1\,570{,}8 \div 1\,800 \approx 0{,}87$ ; $30 + 0{,}87 \approx 30{,}9$.
:::

[IMAGE:tr3059_q4]

::: resultat
Oui ; environ $30{,}9$ cm.
:::

::: attention Erreur fréquente
Ajouter $20$ cm, la hauteur du décor.
:::

## Question 5 : L'eau que l'on peut encore ajouter

::: methode
Volume jusqu'à $36$ cm, moins l'eau et le décor.
:::

::: etape
$1\,800 \times 36 = 64\,800$ ; $54\,000 + 1\,570{,}8 = 55\,570{,}8$ ; $64\,800 - 55\,570{,}8 = 9\,229{,}2$.
:::

::: resultat
Environ $9{,}2$ L.
:::

::: attention Erreur fréquente
Oublier le volume du décor.
:::

::: retenir
Hauteur d'eau dans un pavé droit : volume $\div$ aire du fond.
:::
"""

ETAPES[3041] = r"""
## Question 1 : L'emballage A

::: methode
Bases : les faces avant et arrière ; base à $3$ côtés.
:::

::: etape
$3 + 2 = 5$ ; $3 \times 3 = 9$ ; $2 \times 3 = 6$.
:::

::: resultat
Les triangles avant et arrière ; $5$ faces, $9$ arêtes, $6$ sommets.
:::

::: attention Erreur fréquente
Compter seulement les arêtes visibles.
:::

## Question 2 : Les patrons

::: methode
Prisme : deux bases et un rectangle par côté ; cylindre : deux disques et un rectangle de longueur $\pi \times d$.
:::

::: etape
A : rectangles de $25$ cm sur $6$, $5$ et $5$ cm. B : $\pi \times 5 \approx 15{,}7$.
:::

[IMAGE:tr3041_q2]

::: resultat
A : $2$ triangles ($6$ ; $5$ ; $5$ cm) et $3$ rectangles de $25$ cm sur $6$, $5$ et $5$ cm. B : $2$ disques de rayon $2{,}5$ cm et un rectangle de $15$ cm sur environ $15{,}7$ cm.
:::

::: attention Erreur fréquente
Donner $5$ cm, le diamètre, à la longueur du rectangle de B.
:::

## Question 3 : Le volume de A

::: methode
$V = \mathcal{B} \times h$, avec $\mathcal{B} = 6 \times 4 \div 2$.
:::

::: etape
$\mathcal{B} = 12$ ; $12 \times 25 = 300$.
:::

[IMAGE_2]

::: resultat
$V_A = 300$ cm³.
:::

::: attention Erreur fréquente
Prendre $5$ cm, un côté, comme hauteur du triangle.
:::

## Question 4 : Le volume de B

::: methode
$r = 5 \div 2 = 2{,}5$ ; $V = \pi \times r^2 \times h$.
:::

::: etape
$2{,}5^2 = 6{,}25$ ; $6{,}25 \times 15 = 93{,}75$ ; $93{,}75\pi \approx 294{,}5$.
:::

::: resultat
$V_B = 93{,}75\pi$ cm³ $\approx 294{,}5$ cm³.
:::

::: attention Erreur fréquente
Calculer $2{,}5 \times 2$ au lieu de $2{,}5^2$.
:::

## Question 5 : Le choix du chocolatier

::: methode
On compare les volumes, puis $10$ cm³ $= 1$ cL.
:::

::: etape
$300 > 294{,}5$ ; $300 \div 10 = 30$.
:::

::: resultat
L'emballage A : $30$ cL.
:::

::: attention Erreur fréquente
Choisir B parce qu'il paraît plus grand.
:::

::: retenir
Pour comparer deux contenances, on calcule les deux volumes dans la même unité.
:::
"""

ALT = {
    "tr3050_q7": "Prisme ABCDEF : arêtes AD, BE et CF en vert, codées égales ; face DEF parallèle à la face ABC.",
    "tr3054_q4": "Empilement avec un cube vert ajouté devant à gauche ; vue de face inchangée 3, 2, 2 ; volume 12 cm³.",
    "tr3047_q4": "Patron A en croix : faces 2 et 4, 5 et 6, 1 et 3 de même couleur, ce sont des faces opposées.",
    "tr3045_q1": "Unités m³, dm³, cm³, mm³ avec × 1 000 entre deux voisines, et les quatre conversions de la question.",
    "tr3045_q5": "Barres en mL : 380, 400, 420 et 500 mL, rangées dans l'ordre croissant.",
    "tr3055_q5": "Prisme droit de base 15 cm² et de hauteur 7 cm : 15 × h = 105, donc h = 7 cm.",
    "tr3051_q2": "Cylindre de diamètre 8 cm et de hauteur 5 cm ; base de rayon 4 cm et d'aire 16π cm².",
    "tr3051_q4": "Barres des volumes 60π, 80π et 90π cm³ des cylindres 3, 2 et 1.",
    "tr3051_q5": "Moitié du cylindre 1 (rayon 3 cm, 45π cm³) et cylindre 2 (rayon 4 cm, 80π cm³), même hauteur 5 cm.",
    "tr3061_q4": "Prisme couché de base 24 cm² et de longueur 25 cm : 24 × h = 600.",
    "tr3061_q5": "Patron de la boîte : rectangles de 150, 200 et 250 cm², deux triangles de 24 cm², total 648 cm².",
    "tr3052_q2": "Boîte cylindrique et étiquette déroulée : rectangle de 11 cm sur π × 10 ≈ 31,4 cm.",
    "tr3052_q5": "Droite graduée de 840 à 870 : 850 mL annoncés, 864 mL pour la boîte, 14 mL d'écart.",
    "tr3059_q4": "Aquarium vu de face : décor de 20 cm sous l'eau ; l'eau monte de 0,87 cm, à environ 30,9 cm.",
    "tr3041_q2": "Patron de A : trois rectangles de 25 cm et deux triangles ; patron de B : rectangle de 15 cm sur 15,7 cm et deux disques.",
    "cours_unites": "Unités de volume m³, dm³, cm³, mm³ : × 1 000 de l'une à la suivante ; 1 dm³ = 1 L et 1 cm³ = 1 mL.",
    "cours_deux_hauteurs": "Base triangulaire de côté 7 cm et de hauteur 4 cm, prisme de hauteur 10 cm : deux hauteurs différentes.",
    "c_patron_cylindre": "Cylindre de rayon r et de hauteur h, et son patron : deux disques de rayon r et un rectangle de h sur 2πr.",
}
