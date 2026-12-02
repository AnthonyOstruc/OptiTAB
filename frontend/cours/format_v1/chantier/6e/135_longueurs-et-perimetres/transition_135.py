# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 135 (6e, 01/12) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). La 6e avait déjà 10 exercices : aucun retrait.
# verif_135_origine recalcule TOUTE relation du texte AVEC ses unités (au moins 225), n'accepte comme fausses que
# les erreurs citées de Léa, d'Hugo et de la fiche (jamais une égalité fausse dans une erreur fréquente : la dire en
# mots), interdit π, « tableau de conversion » et certains exemples des exercices dans le cours et la fiche.
SAUVEGARDE = "avant_transition_20261130"

ENONCE = {3378: "tr3378_enonce", 3381: "tr3381_enonce", 3384: "tr3384_enonce"}

ETAPES = {}

ETAPES[3377] = r"""
## Question 1 : La longueur $AB$

::: methode
Le segment commence au $0$ : on lit la graduation de l'autre extrémité.
:::

::: etape
$A$ en face de $0$, $B$ en face de $5$ : $AB = 5 - 0 = 5$.
:::

::: resultat
$AB = 5$ cm.
:::

::: attention Erreur fréquente
Commencer à compter à partir de la graduation $1$.
:::

## Question 2 : La longueur $CD$

::: methode
Le segment ne commence pas au $0$ : différence des deux graduations.
:::

::: etape
$C$ en face de $1$, $D$ en face de $7{,}5$ : $CD = 7{,}5 - 1 = 6{,}5$.
:::

[IMAGE_2]

::: resultat
a) $C$ : $1$ ; $D$ : $7{,}5$. b) $CD = 6{,}5$ cm.
:::

::: attention Erreur fréquente
Oublier de retirer la graduation de départ.
:::

## Question 3 : La longueur $EF$

::: methode
Lire en millimètres, puis convertir : $1$ cm $= 10$ mm.
:::

::: etape
$E$ en face de $20$ mm, $F$ en face de $47$ mm : $47 - 20 = 27$, donc $EF = 27$ mm $= 2{,}7$ cm.
:::

::: resultat
$EF = 27$ mm, soit $2{,}7$ cm.
:::

::: attention Erreur fréquente
Écrire $27$ cm en oubliant que l'on a compté des millimètres.
:::

## Question 4 : L'erreur de Lina

::: methode
Le segment commence à $1$, pas à $0$.
:::

::: etape
Il faut retirer le centimètre situé avant $C$ : $7{,}5 - 1 = 6{,}5$.
:::

[IMAGE:tr3377_q4_corrige]

::: resultat
Lina a lu la graduation de $D$ au lieu de faire la différence : $CD = 6{,}5$ cm.
:::

::: attention Erreur fréquente
Lire une seule graduation quand le segment ne part pas du $0$.
:::

## Question 5 : Le périmètre du triangle

::: methode
Additionner les trois côtés, tous en centimètres.
:::

::: etape
$5 + 6{,}5 + 2{,}7 = 14{,}2$ ; contrôle en millimètres : $50 + 65 + 27 = 142$ mm $= 14{,}2$ cm.
:::

[IMAGE:tr3377_q5_corrige]

::: resultat
Le périmètre du triangle est $14{,}2$ cm.
:::

::: attention Erreur fréquente
Additionner $27$ (des millimètres) avec des centimètres.
:::

::: retenir
Segment qui ne part pas du $0$ : différence des deux graduations.
:::
"""

ETAPES[3378] = r"""
## Question 1 : Les unités en mètres

::: methode
Le préfixe dit combien de mètres vaut l'unité.
:::

::: etape
$1$ km $= 10$ hm $= 100$ dam $= 1\,000$ m ; $1$ m $= 10$ dm $= 100$ cm $= 1\,000$ mm.
:::

[IMAGE_1]

::: resultat
a) $1$ hm $= 100$ m ; b) $1$ dam $= 10$ m ; c) $1$ dm $= 0{,}1$ m ; d) $1$ cm $= 0{,}01$ m ; e) $1$ mm $= 0{,}001$ m.
:::

::: attention Erreur fréquente
Confondre « déca » (dix) et « déci » (un dixième).
:::

## Question 2 : Des unités voisines

::: methode
Entre deux unités voisines, le rapport est $10$.
:::

::: etape
$1$ m $= 10$ dm ; $1$ cm $= 10$ mm ; $1$ hm $= 10$ dam ; $1$ dm $= 0{,}1$ m.
:::

::: resultat
a) dm ; b) mm ; c) dam ; d) m.
:::

::: attention Erreur fréquente
Prendre l'unité plus grande au lieu de l'unité plus petite.
:::

## Question 3 : Choisir l'unité

::: methode
Chercher l'unité qui donne un nombre ni trop grand ni trop petit.
:::

::: etape
Un cahier : quelques millimètres d'épaisseur ; un crayon : une quinzaine de centimètres ; un immeuble de cinq étages : une quinzaine de mètres ; deux villes : des dizaines de kilomètres.
:::

[IMAGE:tr3378_q3_corrige]

::: resultat
a) mm ; b) cm ; c) m ; d) km.
:::

::: attention Erreur fréquente
Choisir le mètre pour tout.
:::

## Question 4 : Corriger les unités

::: methode
Comparer avec des longueurs de référence.
:::

::: etape
Une salle mesure quelques mètres ; un marathon, plus de $40$ km ; une règle, $30$ cm ; une coccinelle, quelques millimètres.
:::

[IMAGE:tr3378_q4_corrige]

::: resultat
a) $9$ m ; b) environ $42$ km ; c) phrase correcte ; d) $7$ mm.
:::

::: attention Erreur fréquente
Corriger aussi la phrase qui était juste (la règle).
:::

## Question 5 : Estimer la hauteur d'une porte

::: methode
Comparer à une longueur connue : la taille d'un adulte.
:::

::: etape
Une porte est un peu plus haute qu'un adulte ; $20$ cm, c'est la longueur d'une règle ; $20$ m, c'est un immeuble.
:::

[IMAGE:tr3378_q5_corrige]

::: resultat
La bonne estimation est $2$ m.
:::

::: attention Erreur fréquente
Choisir sans comparer à une longueur connue.
:::

::: retenir
Chaque unité vaut $10$ fois l'unité voisine plus petite.
:::
"""

ETAPES[3380] = r"""
## Question 1 : Le trajet de la fourmi

::: methode
Le contour suit les côtés, d'un sommet au suivant, jusqu'au départ.
:::

::: etape
De $A$ à $B$, puis $C$, $D$, $E$ et retour en $A$ ; la diagonale $[AC]$ traverse la figure.
:::

::: resultat
$[AB]$, $[BC]$, $[CD]$, $[DE]$ et $[EA]$ ; $[AC]$ n'en fait pas partie.
:::

::: attention Erreur fréquente
Compter la diagonale comme un côté.
:::

## Question 2 : La longueur du trajet

::: methode
Additionner les côtés du contour, un par un.
:::

::: etape
$5 + 3{,}5 = 8{,}5$ ; $8{,}5 + 4 = 12{,}5$ ; $12{,}5 + 3 = 15{,}5$ ; $15{,}5 + 4{,}5 = 20$.
:::

[IMAGE_2]

::: resultat
Le trajet mesure $20$ cm : c'est le périmètre du pentagone.
:::

::: attention Erreur fréquente
Oublier le dernier côté $[EA]$, qui ramène au départ.
:::

## Question 3 : L'erreur de Tom

::: methode
Repérer le nombre qui n'est pas un côté du contour.
:::

::: etape
$6$ cm, c'est la diagonale $AC$ : $20 + 6 = 26$.
:::

[IMAGE:tr3380_q3_corrige]

::: resultat
Tom a ajouté la diagonale : il trouve $26$ cm au lieu de $20$ cm.
:::

::: attention Erreur fréquente
Additionner toutes les longueurs écrites sur la figure.
:::

## Question 4 : Le périmètre du carré

::: methode
Un carré a quatre côtés de même longueur.
:::

::: etape
$5 + 5 + 5 + 5 = 20$ ; c'est aussi $4 \times 5 = 20$.
:::

[IMAGE:tr3380_q4_corrige]

::: resultat
Le carré a un périmètre de $20$ cm, le même que le pentagone.
:::

::: attention Erreur fréquente
Croire que deux figures différentes ont forcément des périmètres différents.
:::

## Question 5 : L'unité du périmètre

::: methode
Un périmètre est une longueur : il s'écrit en cm, en m…
:::

::: etape
cm² est une unité d'aire, pas de longueur.
:::

::: resultat
« Le périmètre du pentagone est $20$ cm. »
:::

::: attention Erreur fréquente
Écrire cm² pour un périmètre.
:::

::: retenir
Périmètre : longueur du contour, sans les diagonales.
:::
"""

ETAPES[3381] = r"""
## Question 1 : Convertir en mètres

::: methode
Écrire la relation entre les unités, puis multiplier ou diviser.
:::

::: etape
a) $2{,}5 \times 1\,000 = 2\,500$, car $1$ km $= 1\,000$ m ; b) $4 \times 100 = 400$ ; c) $7 \times 10 = 70$ ; d) $35 \div 10 = 3{,}5$ ; e) $245 \div 100 = 2{,}45$ ; f) $8 \div 100 = 0{,}08$ ; g) $1\,500 \div 1\,000 = 1{,}5$.
:::

::: resultat
a) $2{,}5$ km $= 2\,500$ m ; b) $4$ hm $= 400$ m ; c) $7$ dam $= 70$ m ; d) $35$ dm $= 3{,}5$ m ; e) $245$ cm $= 2{,}45$ m ; f) $8$ cm $= 0{,}08$ m ; g) $1\,500$ mm $= 1{,}5$ m.
:::

::: attention Erreur fréquente
Diviser au lieu de multiplier : vers une unité plus petite, le nombre augmente.
:::

## Question 2 : Partir du mètre

::: methode
Même méthode, en partant du mètre.
:::

::: etape
a) $1{,}8 \times 100 = 180$ ; b) $0{,}6 \times 1\,000 = 600$ ; c) $4\,250 \div 1\,000 = 4{,}25$ ; d) $75 \div 10 = 7{,}5$.
:::

::: resultat
a) $1{,}8$ m $= 180$ cm ; b) $0{,}6$ m $= 600$ mm ; c) $4\,250$ m $= 4{,}25$ km ; d) $75$ m $= 7{,}5$ dam.
:::

::: attention Erreur fréquente
Pour passer des mètres aux millimètres, multiplier par $100$ au lieu de $1\,000$.
:::

## Question 3 : Unités voisines

::: methode
Entre deux unités voisines, on multiplie ou on divise par $10$.
:::

::: etape
$6 \times 10 = 60$ ; $47 \div 10 = 4{,}7$ ; $3{,}2 \times 10 = 32$ ; $9 \div 10 = 0{,}9$.
:::

[IMAGE_1]

::: resultat
a) $6$ cm $= 60$ mm ; b) $47$ mm $= 4{,}7$ cm ; c) $3{,}2$ dm $= 32$ cm ; d) $9$ cm $= 0{,}9$ dm.
:::

::: attention Erreur fréquente
Multiplier par $100$ entre deux unités voisines.
:::

## Question 4 : Une seule unité

::: methode
Convertir le petit morceau, puis l'ajouter.
:::

::: etape
$35$ cm $= 0{,}35$ m ; $50$ m $= 0{,}05$ km ; $3$ cm $= 30$ mm.
:::

[IMAGE:tr3381_q4_corrige]

::: resultat
a) $2$ m $35$ cm $= 2{,}35$ m ; b) $1$ km $50$ m $= 1\,050$ m $= 1{,}05$ km ; c) $3$ cm $4$ mm $= 34$ mm.
:::

::: attention Erreur fréquente
Écrire $0{,}5$ km pour $50$ m.
:::

## Question 5 : Les erreurs de Léa et d'Hugo

::: methode
Refaire la conversion avec la relation entre les unités.
:::

::: etape
$2{,}6 \times 100 = 260$, car $1$ m $= 100$ cm ; $50$ m $= 0{,}05$ km, donc $1 + 0{,}05 = 1{,}05$.
:::

[IMAGE:tr3381_q5_corrige]

::: resultat
$2{,}6$ m $= 260$ cm ; $1$ km $50$ m $= 1{,}05$ km.
:::

::: attention Erreur fréquente
Ajouter un zéro après la virgule (Léa) ou coller les mètres derrière la virgule (Hugo).
:::

::: retenir
Vers une unité plus petite, le nombre augmente.
:::
"""

ETAPES[3384] = r"""
## Question 1 : Tout en centimètres

::: methode
Convertir chaque saut avec la bonne relation entre unités.
:::

::: etape
$3{,}42$ m $= 342$ cm ; $3$ m $8$ cm $= 300$ cm $+ 8$ cm $= 308$ cm ; $3\,450$ mm $= 345$ cm ; $33{,}9$ dm $= 339$ cm.
:::

[IMAGE:tr3384_q1_corrige]

::: resultat
Inès $342$ cm ; Malo $335$ cm ; Sami $308$ cm ; Jade $345$ cm ; Noé $339$ cm.
:::

::: attention Erreur fréquente
Écrire $380$ cm pour $3$ m $8$ cm.
:::

## Question 2 : Ranger et donner le podium

::: methode
Tout dans la même unité, puis ranger les nombres.
:::

::: etape
$308 \lt 335 \lt 339 \lt 342 \lt 345$.
:::

[IMAGE_1]

::: resultat
Sami, Malo, Noé, Inès, Jade ; podium : Jade, Inès, Noé.
:::

::: attention Erreur fréquente
Ranger des nombres écrits dans des unités différentes.
:::

## Question 3 : L'écart

::: methode
Le plus long moins le plus court.
:::

::: etape
$345 - 308 = 37$ ; contrôle : $308 + 37 = 345$.
:::

::: resultat
L'écart est de $37$ cm.
:::

::: attention Erreur fréquente
Prendre deux sauts voisins dans le classement.
:::

## Question 4 : Le raisonnement de Sami

::: methode
$8$ cm, ce sont $8$ centièmes de mètre.
:::

::: etape
$3$ m $8$ cm $= 3{,}08$ m, et $3{,}08 \lt 3{,}8$.
:::

[IMAGE:tr3384_q4_corrige]

::: resultat
Non : son saut de $3{,}08$ m est le plus court des cinq.
:::

::: attention Erreur fréquente
Écrire $3{,}8$ m pour $3$ m $8$ cm.
:::

## Question 5 : Égaler le record

::: methode
Écrire le record en centimètres, puis faire la différence.
:::

::: etape
$4$ m $= 400$ cm ; $400 - 345 = 55$ ; contrôle : $345 + 55 = 400$.
:::

[IMAGE:tr3384_q5_corrige]

::: resultat
Jade doit allonger son saut de $55$ cm.
:::

::: attention Erreur fréquente
Calculer avec $4$ et $345$ sans convertir le record.
:::

::: retenir
Pour ranger des longueurs, on les écrit toutes dans la même unité.
:::
"""

ETAPES[3385] = r"""
## Question 1 : Le triangle $ABC$

::: methode
Deux côtés codés de la même façon ont la même longueur.
:::

::: etape
$5{,}5 + 5{,}5 + 4 = 15$, ou $2 \times 5{,}5 + 4 = 15$.
:::

[IMAGE_3]

::: resultat
Le périmètre du triangle $ABC$ est $15$ cm.
:::

::: attention Erreur fréquente
Oublier un des deux côtés égaux.
:::

## Question 2 : L'hexagone

::: methode
Six côtés égaux : on multiplie la longueur d'un côté par $6$.
:::

::: etape
$2{,}5 + 2{,}5 + 2{,}5 + 2{,}5 + 2{,}5 + 2{,}5 = 15$, soit $6 \times 2{,}5 = 15$.
:::

::: resultat
$15$ cm : le même périmètre que le triangle.
:::

::: attention Erreur fréquente
Multiplier par $5$ au lieu de $6$.
:::

## Question 3 : Le quadrilatère $EFGH$

::: methode
Tout convertir en centimètres d'abord.
:::

::: etape
$32$ mm $= 3{,}2$ cm ; $0{,}05$ m $= 5$ cm ; $4 + 3{,}2 + 5 + 3{,}8 = 16$.
:::

[IMAGE_4]

::: resultat
Le périmètre de $EFGH$ est $16$ cm.
:::

::: attention Erreur fréquente
Additionner $32$ et $0{,}05$ sans convertir.
:::

## Question 4 : Le côté manquant

::: methode
Périmètre moins la somme des côtés connus.
:::

::: etape
$5 + 4{,}5 + 6 + 3{,}8 = 19{,}3$ ; $24 - 19{,}3 = 4{,}7$ ; contrôle : $19{,}3 + 4{,}7 = 24$.
:::

[IMAGE:tr3385_q4_corrige]

::: resultat
Le cinquième côté mesure $4{,}7$ cm.
:::

::: attention Erreur fréquente
Diviser $24$ par $5$, comme si les côtés étaient égaux.
:::

## Question 5 : Le triangle aux trois côtés égaux

::: methode
Trois côtés égaux : on divise le périmètre par $3$.
:::

::: etape
$13{,}5 \div 3 = 4{,}5$ ; contrôle : $3 \times 4{,}5 = 13{,}5$.
:::

[IMAGE:tr3385_q5_corrige]

::: resultat
Chaque côté mesure $4{,}5$ cm.
:::

::: attention Erreur fréquente
Diviser par $2$ ou par $4$ au lieu de $3$.
:::

::: retenir
Côté manquant : le périmètre moins la somme des autres côtés.
:::
"""

ETAPES[3387] = r"""
## Question 1 : Régler le compas

::: methode
L'écartement du compas doit être égal à la longueur $AB$.
:::

::: etape
Pointe en $A$, mine en $B$ ; on garde cet écartement et on pique en $O$.
:::

[IMAGE:tr3387_q1_corrige]

::: resultat
Lou place la pointe en $A$ et la mine en $B$, puis reporte cet écartement à partir de $O$.
:::

::: attention Erreur fréquente
Modifier l'écartement en déplaçant le compas.
:::

## Question 2 : Lire les graduations

::: methode
Lire la graduation en face de chaque point de la demi-droite.
:::

::: etape
Les points sont placés après $2{,}5$ cm, $4{,}5$ cm, $7{,}5$ cm et $9$ cm.
:::

[IMAGE_2]

::: resultat
$P$ : $2{,}5$ ; $Q$ : $4{,}5$ ; $R$ : $7{,}5$ ; $M$ : $9$.
:::

::: attention Erreur fréquente
Lire un point placé entre deux traits comme un nombre entier.
:::

## Question 3 : Les longueurs des côtés

::: methode
Chaque côté est la différence de deux graduations voisines.
:::

::: etape
$2{,}5 - 0 = 2{,}5$ ; $4{,}5 - 2{,}5 = 2$ ; $7{,}5 - 4{,}5 = 3$ ; $9 - 7{,}5 = 1{,}5$.
:::

::: resultat
$AB = 2{,}5$ cm ; $BC = 2$ cm ; $CD = 3$ cm ; $DA = 1{,}5$ cm.
:::

::: attention Erreur fréquente
Donner les graduations au lieu des longueurs.
:::

## Question 4 : Le périmètre

::: methode
$OM$ est la somme des quatre côtés mis bout à bout.
:::

::: etape
$OM = 9$ cm ; contrôle : $2{,}5 + 2 + 3 + 1{,}5 = 9$.
:::

::: resultat
Le périmètre de $ABCD$ est $9$ cm.
:::

::: attention Erreur fréquente
Oublier de reporter le dernier côté $[DA]$.
:::

## Question 5 : Comparer au compas

::: methode
Reporter la longueur $AB$ sur $[CD]$, à partir de $C$.
:::

::: etape
L'arc coupe $[CD]$ avant $D$ : la longueur $AB$ tient dans $CD$ ($2{,}5 \lt 3$).
:::

[IMAGE:tr3387_q5_corrige]

::: resultat
Le côté $[CD]$ est plus long que le côté $[AB]$.
:::

::: attention Erreur fréquente
Comparer « à l'œil », sans reporter la longueur.
:::

::: retenir
Le compas reporte une longueur sans la mesurer.
:::
"""

ETAPES[3390] = r"""
## Question 1 : Convertir en mètres

::: methode
$1$ dm $= 0{,}1$ m et $1$ dam $= 10$ m.
:::

::: etape
$120 \div 10 = 12$ ; $2{,}5 \times 10 = 25$.
:::

::: resultat
$CD = 120$ dm $= 12$ m ; $DE = 2{,}5$ dam $= 25$ m.
:::

::: attention Erreur fréquente
Multiplier $120$ par $10$ au lieu de diviser.
:::

## Question 2 : Le périmètre du terrain

::: methode
Additionner les cinq côtés, tous en mètres.
:::

::: etape
$32 + 18{,}5 + 12 + 25 + 14{,}5 = 102$.
:::

[IMAGE_2]

::: resultat
Le périmètre du terrain est $102$ m.
:::

::: attention Erreur fréquente
Additionner $120$ et $2{,}5$ sans les convertir.
:::

## Question 3 : La longueur de grillage

::: methode
On retire du périmètre la largeur du portail.
:::

::: etape
$102 - 3{,}5 = 98{,}5$.
:::

[IMAGE:tr3390_q3_corrige]

::: resultat
Il faut poser $98{,}5$ m de grillage.
:::

::: attention Erreur fréquente
Oublier le portail, ou le retirer deux fois.
:::

## Question 4 : Le prix de $98{,}5$ m

::: methode
Prix d'un mètre multiplié par le nombre de mètres.
:::

::: etape
$98{,}5 \times 3{,}8 = 374{,}3$ ; ordre de grandeur : $100 \times 3{,}8 = 380$.
:::

::: resultat
$98{,}5$ m de grillage coûteraient $374{,}30$ €.
:::

::: attention Erreur fréquente
Oublier les centimes : on écrit $374{,}30$ €.
:::

## Question 5 : Acheter des mètres entiers

::: methode
Prendre le nombre entier juste au-dessus de $98{,}5$.
:::

::: etape
$98 \lt 98{,}5 \lt 99$ ; $99 \times 3{,}8 = 376{,}2$ ; $99 - 98{,}5 = 0{,}5$.
:::

[IMAGE:tr3390_q5_corrige]

::: resultat
Il achète $99$ m et paie $376{,}20$ € ; il lui restera $0{,}5$ m.
:::

::: attention Erreur fréquente
Arrondir à $98$ m : il manquerait du grillage.
:::

::: retenir
On retire du périmètre ce qui n'est pas clôturé.
:::
"""

ETAPES[3391] = r"""
## Question 1 : Les étapes en mètres

::: methode
$1$ km $= 1\,000$ m.
:::

::: etape
$2{,}4 \times 1\,000 = 2\,400$ ; $3{,}15 \times 1\,000 = 3\,150$ ; $1{,}7 \times 1\,000 = 1\,700$.
:::

::: resultat
$VM = 2{,}4$ km $= 2\,400$ m ; $ML = 1\,800$ m ; $LC = 3{,}15$ km $= 3\,150$ m ; $CF = 950$ m ; $FV = 1{,}7$ km $= 1\,700$ m.
:::

::: attention Erreur fréquente
Écrire $315$ m pour $3{,}15$ km.
:::

## Question 2 : Ranger les étapes

::: methode
Comparer les longueurs, toutes en mètres.
:::

::: etape
$950 \lt 1\,700 \lt 1\,800 \lt 2\,400 \lt 3\,150$.
:::

[IMAGE:tr3391_q2_corrige]

::: resultat
$CF$, $FV$, $ML$, $VM$, $LC$.
:::

::: attention Erreur fréquente
Comparer $2{,}4$ et $1\,800$ sans convertir.
:::

## Question 3 : La longueur du circuit

::: methode
Additionner les cinq étapes en mètres, puis convertir.
:::

::: etape
$2\,400 + 1\,800 + 3\,150 + 950 + 1\,700 = 10\,000$ ; $10\,000$ m $= 10$ km.
:::

[IMAGE_2]

::: resultat
Le circuit mesure $10\,000$ m, soit $10$ km : le panneau est exact.
:::

::: attention Erreur fréquente
Additionner des kilomètres et des mètres.
:::

## Question 4 : Le raccourci

::: methode
Comparer le détour par $C$ avec le raccourci $LF$.
:::

::: etape
$3\,150 + 950 = 4\,100$ ; $2{,}6$ km $= 2\,600$ m ; $4\,100 - 2\,600 = 1\,500$ ; $10\,000 - 1\,500 = 8\,500$.
:::

::: resultat
On économise $1\,500$ m ; la randonnée mesure alors $8\,500$ m, soit $8{,}5$ km.
:::

::: attention Erreur fréquente
Ajouter le raccourci sans retirer le détour.
:::

## Question 5 : Le nombre de pas

::: methode
Même unité : $1$ m $= 100$ cm, donc $1$ m fait $2$ pas de $50$ cm.
:::

::: etape
$8\,500$ m $= 850\,000$ cm ; $850\,000 \div 50 = 17\,000$.
:::

[IMAGE:tr3391_q5_corrige]

::: resultat
Lucas fait $17\,000$ pas.
:::

::: attention Erreur fréquente
Diviser $8\,500$ par $50$ en mélangeant mètres et centimètres.
:::

::: retenir
Pour additionner des longueurs, on les écrit toutes dans la même unité.
:::
"""

ETAPES[3396] = r"""
## Question 1 : Les côtés en mètres

::: methode
Une relation par unité : $1$ hm $= 100$ m ; $1$ dam $= 10$ m ; $1$ km $= 1\,000$ m ; $1$ dm $= 0{,}1$ m.
:::

::: etape
$1{,}2 \times 100 = 120$ ; $8 \times 10 = 80$ ; $0{,}11 \times 1\,000 = 110$ ; $750 \div 10 = 75$.
:::

::: resultat
$AB = 1{,}2$ hm $= 120$ m ; $CD = 8$ dam $= 80$ m ; $DE = 0{,}11$ km $= 110$ m ; $EF = 750$ dm $= 75$ m.
:::

::: attention Erreur fréquente
Écrire $11$ m pour $0{,}11$ km.
:::

## Question 2 : Ranger les côtés

::: methode
Comparer les longueurs en mètres.
:::

::: etape
$75 \lt 80 \lt 95 \lt 110 \lt 120$.
:::

[IMAGE:tr3396_q2_corrige]

::: resultat
$EF$, $CD$, $BC$, $DE$, $AB$.
:::

::: attention Erreur fréquente
Classer $750$ dm comme le plus long côté.
:::

## Question 3 : Le côté $[FA]$

::: methode
Un tour moins la somme des cinq côtés connus.
:::

::: etape
$120 + 95 + 80 + 110 + 75 = 480$ ; $550 - 480 = 70$ ; contrôle : $480 + 70 = 550$.
:::

[IMAGE_2]

::: resultat
$FA = 70$ m.
:::

::: attention Erreur fréquente
Oublier un côté dans la somme.
:::

## Question 4 : Le nombre de tours

::: methode
Ajouter des tours entiers jusqu'à atteindre $2\,000$ m.
:::

::: etape
$3 \times 550 = 1\,650$ et $1\,650 \lt 2\,000$ ; $4 \times 550 = 2\,200$ et $2\,200 \ge 2\,000$ ; $2\,200$ m $= 2{,}2$ km.
:::

[IMAGE:tr3396_q4_corrige]

::: resultat
a) Non : $3$ tours font $1\,650$ m. b) $4$ tours au minimum, soit $2{,}2$ km.
:::

::: attention Erreur fréquente
Répondre « $3{,}6$ tours » : on court des tours entiers.
:::

## Question 5 : Le ravitaillement

::: methode
Le milieu de $[DE]$ est à la moitié de $DE$.
:::

::: etape
$110 \div 2 = 55$ ; contrôle : $55 + 55 = 110$ ; $120 + 95 + 80 + 55 = 350$.
:::

::: resultat
a) À $55$ m de $D$. b) $350$ m.
:::

::: attention Erreur fréquente
Ajouter tout le côté $[DE]$, soit $110$ m.
:::

::: retenir
Toutes les longueurs dans la même unité avant de calculer.
:::
"""

ALT = {
    "cours_reperes": "Repères : 1 mm, l'épaisseur d'une carte bancaire ; 1 cm, la largeur de l'ongle du petit doigt ; 1 m, un grand pas ; 1 km, un quart d'heure de marche.",
    "cours_convertir": "4,2 km multipliés par 1 000 donnent 4 200 m ; 58 cm divisés par 100 donnent 0,58 m.",
    "cours_m_cm": "Droite graduée de 3 m à 4 m : 3 m 6 cm = 3,06 m est tout près de 3 m ; 3,6 m, c'est 3 m 60 cm.",
    "cours_comparer": "Deux barres : 1,2 m = 120 cm et 98 cm ; 120 cm dépasse de 22 cm.",
    "cours_triangle_equi": "Triangle aux trois côtés codés de 3,2 cm : P = 3 × 3,2 = 9,6 cm.",
    "tr3378_enonce": "Les unités km, hm, dam, m, dm, cm, mm et leurs préfixes kilo, hecto, déca, déci, centi, milli.",
    "tr3381_enonce": "Léa écrit 2,6 m = 2,60 cm ; Hugo écrit 1 km 50 m = 1,50 km.",
    "tr3384_enonce": "Piste de saut en longueur : élan, planche, bac de sable ; la longueur du saut se mesure de la planche à la marque.",
    "tr3377_q4_corrige": "Règle : le segment CD va de 1 à 7,5 ; il ne faut pas compter le centimètre avant C : 7,5 − 1 = 6,5 cm.",
    "tr3377_q5_corrige": "Triangle de côtés 5 cm, 6,5 cm et 2,7 cm : P = 5 + 6,5 + 2,7 = 14,2 cm.",
    "tr3378_q3_corrige": "Épaisseur d'un cahier en mm, longueur d'un crayon en cm, hauteur d'un immeuble en m, distance entre deux villes en km.",
    "tr3378_q4_corrige": "Corrections : salle de 9 m, marathon de 42 km, règle de 30 cm (juste), coccinelle de 7 mm.",
    "tr3378_q5_corrige": "Une porte mesure environ 2 m de haut ; 20 cm est bien trop petit, 20 m bien trop grand.",
    "tr3380_q3_corrige": "Barre : les cinq côtés font 20 cm ; Tom a ajouté la diagonale AC de 6 cm, d'où 26 cm.",
    "tr3380_q4_corrige": "Carré de 5 cm de côté : 5 + 5 + 5 + 5 = 20 cm, le même périmètre que le pentagone.",
    "tr3381_q4_corrige": "Barre de 2 m et 35 cm : 35 cm = 0,35 m, donc 2 m 35 cm = 2,35 m.",
    "tr3381_q5_corrige": "2,6 m × 100 = 260 cm ; 1 km 50 m = 1 050 m, puis ÷ 1 000 : 1,05 km.",
    "tr3384_q1_corrige": "Conversions en cm : 3,42 m = 342 cm, 335 cm, 3 m 8 cm = 308 cm, 3 450 mm = 345 cm, 33,9 dm = 339 cm.",
    "tr3384_q4_corrige": "Droite graduée de 3 m à 4 m : 3,08 m (Sami) est tout près de 3 m, 3,8 m serait 3 m 80 cm.",
    "tr3384_q5_corrige": "Barre de 400 cm : 345 cm pour Jade et 55 cm à gagner.",
    "tr3385_q4_corrige": "Barre de 24 cm : 5 + 4,5 + 6 + 3,8 = 19,3 cm, le cinquième côté mesure 4,7 cm.",
    "tr3385_q5_corrige": "Triangle aux trois côtés égaux : 13,5 ÷ 3 = 4,5 cm par côté.",
    "tr3387_q1_corrige": "Compas posé sur le segment AB : pointe en A, mine en B ; l'écartement est la longueur AB.",
    "tr3387_q5_corrige": "Arc de rayon AB centré en C : il coupe [CD] avant D, donc CD est plus long que AB.",
    "tr3390_q3_corrige": "Barre du périmètre de 102 m : portail de 3,5 m et 98,5 m de grillage.",
    "tr3390_q5_corrige": "Droite graduée de 98 à 100 : besoin de 98,5 m, achat de 99 m ; 99 × 3,80 = 376,20 €.",
    "tr3391_q2_corrige": "Étapes rangées : CF 950 m, FV 1 700 m, ML 1 800 m, VM 2 400 m, LC 3 150 m.",
    "tr3391_q5_corrige": "Un mètre fait deux pas de 50 cm ; 8 500 m font 8 500 × 2 = 17 000 pas.",
    "tr3396_q2_corrige": "Côtés rangés : EF 75 m, CD 80 m, BC 95 m, DE 110 m, AB 120 m.",
    "tr3396_q4_corrige": "Droite graduée par tours de 550 m : 3 tours font 1 650 m, moins de 2 000 m ; 4 tours font 2 200 m.",
}
