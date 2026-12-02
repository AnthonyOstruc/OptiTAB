# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 302 (CM2, 01/12) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). Le CM2 avait déjà 10 exercices : aucun retrait.
# verif_302_origine : égalités des textes (au moins 45), conversions d'aires, pavages recomptés, une méthode et un
# résultat par question, correspondance des images.
SAUVEGARDE = "avant_transition_20261130"

ENONCE = {4076: "tr4076_enonce"}

ETAPES = {}

ETAPES[4078] = r"""
## Question 1 : Placer une surface sur l'autre

::: methode
Tourner A, puis la poser sur B.
:::

::: etape
A tournée tient dans B et laisse une bande libre.
:::

[IMAGE_2]

::: resultat
B a la plus grande aire.
:::

::: attention Erreur fréquente
Comparer les longueurs des côtés au lieu des surfaces.
:::

## Question 2 : Conserver la surface

::: methode
Tourner ne change pas la surface couverte.
:::

::: etape
A tournée couvre toujours $6$ carreaux ; étirer A ajouterait de la surface.
:::

[IMAGE:tr4078_q2_corrige]

::: resultat
Tourner conserve l'aire ; étirer la changerait.
:::

::: attention Erreur fréquente
Croire qu'une surface tournée change d'aire.
:::

## Question 3 : Découper A

::: methode
Réunir tous les morceaux, sans trou ni chevauchement.
:::

::: etape
Les deux morceaux font toujours $4+2=6$ carreaux.
:::

[IMAGE:tr4078_q3_corrige]

::: resultat
Non : l'aire de A ne change pas.
:::

::: attention Erreur fréquente
Penser qu'une forme différente a forcément une aire différente.
:::

## Question 4 : Avec des carreaux

::: methode
Comparer les nombres de carreaux identiques.
:::

::: etape
$8-6=2$.
:::

[IMAGE_3]

::: resultat
B dépasse A de $2$ carreaux.
:::

::: attention Erreur fréquente
Additionner $8+6$ au lieu de chercher l'écart.
:::

::: retenir
Déplacer, tourner, découper puis réunir conserve l'aire.
:::
"""

ETAPES[4085] = r"""
## Question 1 : Réassembler les morceaux

::: methode
Déplacer la pièce orange, sans trou ni chevauchement.
:::

::: etape
La pièce va à droite de la bande du bas.
:::

[IMAGE_2]

::: resultat
On obtient exactement le rectangle B.
:::

::: attention Erreur fréquente
Laisser un trou ou faire chevaucher la pièce.
:::

## Question 2 : Comparer sans calcul

::: methode
Les mêmes morceaux forment A et B.
:::

::: etape
Le réassemblage suffit : aucune mesure n'est nécessaire.
:::

::: resultat
A et B ont la même aire.
:::

::: attention Erreur fréquente
Croire qu'il faut mesurer les côtés pour conclure.
:::

## Question 3 : L'aire de A

::: methode
Additionner les aires des deux morceaux.
:::

::: etape
$4\times1=4$ ; $2\times1=2$ ; $4+2=6$.
:::

[IMAGE:tr4085_q3_corrige]

::: resultat
$6$ cm².
:::

::: attention Erreur fréquente
Écrire $6$ cm au lieu de $6$ cm².
:::

## Question 4 : Les périmètres

::: methode
Suivre chaque contour.
:::

::: etape
A : $4+1+2+1+2+2=12$ ; B : $6+1+6+1=14$.
:::

[IMAGE_3]

::: resultat
A : $12$ cm ; B : $14$ cm.
:::

::: attention Erreur fréquente
Croire que la même aire donne le même périmètre.
:::

::: retenir
Même aire ne veut pas dire même périmètre.
:::
"""

ETAPES[4074] = r"""
## Question 1 : Compter sans oublier de morceau

::: methode
Compter les carreaux entiers, puis les demi-carreaux.
:::

::: etape
$6$ carreaux entiers et $4$ demi-carreaux.
:::

::: resultat
Six entiers et quatre moitiés.
:::

::: attention Erreur fréquente
Compter un demi-carreau comme un carreau entier.
:::

## Question 2 : Mesurer avec l'unité donnée

::: methode
Deux demi-carreaux font un carreau.
:::

::: etape
$4\div2=2$ ; $6+2=8$.
:::

[IMAGE_2]

::: resultat
$8$ cm².
:::

::: attention Erreur fréquente
Écrire $10$ cm² en comptant toutes les cases.
:::

## Question 3 : Changer l'unité du quadrillage

::: methode
Chaque carreau vaut maintenant $4$ cm².
:::

::: etape
$8\times4=32$.
:::

[IMAGE:tr4074_q3_corrige]

::: resultat
$32$ cm².
:::

::: attention Erreur fréquente
Garder $8$ cm² sans tenir compte de la nouvelle unité.
:::

## Question 4 : La partie non colorée

::: methode
Rectangle moins surface colorée.
:::

::: etape
$4\times3=12$ ; $12-8=4$.
:::

[IMAGE_3]

::: resultat
$4$ cm².
:::

::: attention Erreur fréquente
Oublier de compter les demi-carreaux blancs.
:::

::: retenir
Deux demi-carreaux font un carreau ; l'unité doit être donnée.
:::
"""

ETAPES[4076] = r"""
## Question 1 : Choisir une unité commode

::: methode
Petite surface, petite unité ; grande surface, grande unité.
:::

::: etape
Un timbre : quelques cm² ; une dalle : quelques dm² ; une salle : des m².
:::

::: resultat
cm² ; dm² ; m².
:::

::: attention Erreur fréquente
Mesurer une salle en cm² : le nombre serait énorme.
:::

## Question 2 : Construire la relation

::: methode
Compter les rangées de petits carrés.
:::

::: etape
Dix rangées de dix petits carrés : $10\times10=100$.
:::

[IMAGE_1]

::: resultat
$100$ petits carrés : $1$ dm² $=100$ cm².
:::

::: attention Erreur fréquente
Répondre $10$ comme pour les longueurs.
:::

## Question 3 : Convertir avec le bon facteur

::: methode
Le facteur entre unités d'aire voisines est $100$.
:::

::: etape
$2{,}7\times100=270$ ; $650\div100=6{,}5$ ; $0{,}08\times10\,000=800$.
:::

[IMAGE:tr4076_q3_corrige]

::: resultat
$270$ cm² ; $6{,}5$ dm² ; $800$ cm².
:::

::: attention Erreur fréquente
Multiplier par $10$ au lieu de $100$.
:::

## Question 4 : L'aire d'une salle

::: methode
Longueur × largeur, puis conversion.
:::

::: etape
$6\times5=30$ ; $30\times100=3\,000$.
:::

[IMAGE_2]

::: resultat
$30$ m² ; $3\,000$ dm².
:::

::: attention Erreur fréquente
Calculer le périmètre au lieu de l'aire.
:::

::: retenir
Entre deux unités d'aire voisines, le facteur est $100$.
:::
"""

ETAPES[4083] = r"""
## Question 1 : Trouver un minimum et un maximum

::: methode
Carreaux intérieurs : minimum ; carreaux qui recouvrent : maximum.
:::

::: etape
$5$ carreaux entièrement à l'intérieur ; $21$ carreaux pour tout recouvrir.
:::

[IMAGE_3]

::: resultat
L'aire est entre $5$ u et $21$ u.
:::

::: attention Erreur fréquente
Compter dans le minimum des carreaux coupés par le bord.
:::

## Question 2 : Affiner avec les demi-carreaux

::: methode
Ajouter les demi-carreaux entièrement intérieurs.
:::

::: etape
$16$ demi-carreaux font $16\div2=8$ unités.
:::

[IMAGE_2]

::: resultat
L'aire est entre $8$ u et $21$ u.
:::

::: attention Erreur fréquente
Compter un demi-carreau comme une unité entière.
:::

## Question 3 : Ne pas confondre intervalle et valeur exacte

::: methode
Un encadrement donne deux bornes, pas une valeur.
:::

::: etape
$14$ est entre $8$ et $21$, mais rien ne prouve que l'aire vaut $14$ u.
:::

[IMAGE:tr4083_q3_corrige]

::: resultat
Non : on sait seulement que l'aire est entre $8$ u et $21$ u.
:::

::: attention Erreur fréquente
Prendre une valeur au milieu comme résultat exact.
:::

## Question 4 : Des carreaux plus petits

::: methode
Des carreaux plus petits suivent mieux le bord.
:::

::: etape
Moins de surface perdue entre le minimum et le maximum.
:::

::: resultat
Oui : les deux bornes se rapprochent.
:::

::: attention Erreur fréquente
Croire qu'on obtiendrait alors l'aire exacte.
:::

::: retenir
Une surface courbe s'encadre par des carreaux intérieurs et des carreaux qui recouvrent.
:::
"""

ETAPES[4075] = r"""
## Question 1 : Mettre les côtés dans la même unité

::: methode
Convertir, puis compter les rangées.
:::

::: etape
$2$ dm $=20$ cm ; $7$ rangées de $20$ carrés : $20\times7=140$.
:::

::: resultat
$20$ cm sur $7$ cm ; $140$ cm².
:::

::: attention Erreur fréquente
Calculer $2\times7=14$ sans convertir.
:::

## Question 2 : Calculer l'aire du carré

::: methode
Côté × côté.
:::

::: etape
$9\times9=81$.
:::

[IMAGE_2]

::: resultat
$81$ cm².
:::

::: attention Erreur fréquente
Calculer $4\times9$, le périmètre.
:::

## Question 3 : Comparer dans la même unité

::: methode
Comparer les deux aires en cm².
:::

::: etape
$140-81=59$.
:::

::: resultat
Le rectangle, de $59$ cm².
:::

::: attention Erreur fréquente
Comparer les périmètres au lieu des aires.
:::

## Question 4 : Un carré de même aire

::: methode
Chercher un nombre qui, multiplié par lui-même, donne $140$.
:::

::: etape
$11\times11=121$ et $12\times12=144$ : $140$ est entre les deux.
:::

[IMAGE_3]

::: resultat
Non, aucun côté entier ne convient.
:::

::: attention Erreur fréquente
Répondre $140\div4=35$ cm : ce serait un périmètre.
:::

::: retenir
Aire d'un rectangle : longueur × largeur, dans la même unité.
:::
"""

ETAPES[4080] = r"""
## Question 1 : Trouver le nombre de rangées

::: methode
Combien de rangées de $9$ carrés pour $36$ carrés ?
:::

::: etape
$9\times4=36$.
:::

[IMAGE_2]

::: resultat
$4$ m de large.
:::

::: attention Erreur fréquente
Calculer $36-9=27$.
:::

## Question 2 : Contrôler puis suivre le contour

::: methode
Vérifier l'aire, puis faire le tour.
:::

::: etape
$9\times4=36$ ; $9+4+9+4=26$.
:::

::: resultat
$36$ m² vérifiés ; $26$ m de bordure.
:::

::: attention Erreur fréquente
Ne compter que deux côtés : $9+4=13$.
:::

## Question 3 : Un tapis carré

::: methode
Même aire, $6$ m de long.
:::

::: etape
$6\times6=36$ ; $6+6+6+6=24$.
:::

::: resultat
$6$ m de large ; $24$ m de bordure.
:::

::: attention Erreur fréquente
Garder la bordure de $26$ m du premier tapis.
:::

## Question 4 : Comparer les bordures

::: methode
Comparer les deux contours.
:::

::: etape
$24<26$.
:::

[IMAGE_3]

::: resultat
Le tapis carré demande le moins de bordure.
:::

::: attention Erreur fréquente
Croire que deux tapis de même aire ont la même bordure.
:::

::: retenir
Même aire, contours différents : le carré a le plus petit contour.
:::
"""

ETAPES[4077] = r"""
## Question 1 : Retirer une surface absente

::: methode
Grand rectangle moins le coin.
:::

::: etape
$8\times6=48$ ; $3\times2=6$ ; $48-6=42$.
:::

[IMAGE:tr4077_q1_corrige]

::: resultat
$42$ m².
:::

::: attention Erreur fréquente
Ajouter le coin au lieu de le retirer.
:::

## Question 2 : Partager sans recouvrement

::: methode
Deux rectangles horizontaux.
:::

::: etape
$8\times4=32$ ; $5\times2=10$ ; $32+10=42$.
:::

[IMAGE_2]

::: resultat
$8$ m sur $4$ m et $5$ m sur $2$ m ; $42$ m².
:::

::: attention Erreur fréquente
Compter deux fois une même partie du sol.
:::

## Question 3 : Vérifier le découpage

::: methode
Comparer les deux résultats.
:::

::: etape
$48-6=42$ et $32+10=42$.
:::

::: resultat
Même aire : le coin ne fait pas partie du sol.
:::

::: attention Erreur fréquente
Ajouter le coin absent.
:::

## Question 4 : Le périmètre de la pièce

::: methode
Suivre tout le bord du L.
:::

::: etape
$8+4+3+2+5+6=28$.
:::

[IMAGE_3]

::: resultat
$28$ m.
:::

::: attention Erreur fréquente
Oublier les deux petits côtés du coin.
:::

::: retenir
Une figure composée : retirer la partie absente, ou additionner des morceaux sans chevauchement.
:::
"""

ETAPES[4092] = r"""
## Question 1 : Comparer les surfaces

::: methode
Longueur × largeur ; côté × côté.
:::

::: etape
A : $8\times1=8$ ; B : $3\times3=9$.
:::

::: resultat
A : $8$ cm² ; B : $9$ cm².
:::

::: attention Erreur fréquente
Croire que A, plus long, a forcément plus d'aire.
:::

## Question 2 : Comparer les contours

::: methode
Faire le tour de chaque figure.
:::

::: etape
A : $8+1+8+1=18$ ; B : $3+3+3+3=12$.
:::

[IMAGE_2]

::: resultat
A : $18$ cm ; B : $12$ cm.
:::

::: attention Erreur fréquente
Écrire des cm² pour un périmètre.
:::

## Question 3 : Réfuter une règle par un exemple

::: methode
Un contre-exemple suffit.
:::

::: etape
B a la plus grande aire mais le plus petit périmètre.
:::

::: resultat
Faux : B est un contre-exemple.
:::

::: attention Erreur fréquente
Croire qu'un seul exemple ne suffit pas pour dire non.
:::

## Question 4 : Même aire, plus grand contour

::: methode
Chercher un rectangle de $9$ cm² très allongé.
:::

::: etape
$9\times1=9$ ; $9+1+9+1=20$, et $20>12$.
:::

[IMAGE_3]

::: resultat
$9$ cm sur $1$ cm, de périmètre $20$ cm.
:::

::: attention Erreur fréquente
Proposer $3$ cm sur $3$ cm : c'est le carré B lui-même.
:::

::: retenir
L'aire et le périmètre ne varient pas forcément dans le même sens.
:::
"""

ETAPES[4093] = r"""
## Question 1 : Choisir les unités d'aire

::: methode
L'aire de la terrasse en m², celle d'une dalle en cm², puis en m².
:::

::: etape
$4\times3=12$ ; $50\times50=2\,500$ ; $2\,500$ cm² $=0{,}25$ m².
:::

[IMAGE:tr4093_q1_corrige]

::: resultat
$12$ m² ; une dalle : $2\,500$ cm², soit $0{,}25$ m².
:::

::: attention Erreur fréquente
Écrire $0{,}5$ m² pour une dalle de $50$ cm de côté.
:::

## Question 2 : Vérifier que les dalles s'ajustent

::: methode
Combien de dalles de $50$ cm sur chaque côté ?
:::

::: etape
$400\div50=8$ ; $300\div50=6$ ; $8\times6=48$ ; contrôle : $12\div0{,}25=48$.
:::

[IMAGE_2]

::: resultat
$8$ par $6$, soit $48$ dalles.
:::

::: attention Erreur fréquente
Diviser $12$ par $0{,}5$.
:::

## Question 3 : Acheter des boîtes entières

::: methode
Des boîtes entières de $5$ dalles.
:::

::: etape
$9\times5=45$, trop peu ; $10\times5=50$ ; $50-48=2$.
:::

[IMAGE:tr4093_q3_corrige]

::: resultat
$10$ boîtes ; $2$ dalles restent.
:::

::: attention Erreur fréquente
Acheter $9$ boîtes : il manquerait $3$ dalles.
:::

## Question 4 : Contrôler le budget

::: methode
Prix des boîtes, puis budget.
:::

::: etape
$10\times18=180$.
:::

[IMAGE_3]

::: resultat
$180$ euros : le budget est exactement suffisant.
:::

::: attention Erreur fréquente
Compter $48$ dalles à l'unité alors qu'on achète des boîtes.
:::

::: retenir
Même unité pour comparer, et des boîtes entières pour acheter.
:::
"""

ALT = {
    "cours_superposer": "A posée sur B : une bande de B reste libre, B a la plus grande aire.",
    "cours_decouper": "Un parallélogramme : on déplace un triangle et on obtient un rectangle de même aire.",
    "cours_demi": "Triangle sur quadrillage : 3 carreaux entiers et 3 demi-carreaux, 4,5 unités.",
    "cours_L": "Pièce en L : 8 × 6 − 3 × 2 = 42 ou 8 × 4 + 5 × 2 = 42 mètres carrés.",
    "cours_conversion": "Trois carrés de 1 dm² et 20 cm² : 3,2 dm² = 320 cm².",
    "cours_unite4": "Cinq carreaux de 4 cm² chacun : 20 cm².",
    "cours_m2": "Un mètre carré : 10 rangées de 10 décimètres carrés, 100 dm².",
    "302_cours_unites": "Un décimètre carré partagé en 100 carrés de 1 cm².",
    "tr4076_enonce": "Un timbre, une dalle et le sol d'une salle : cm², dm² ou m² ?",
    "tr4078_q2_corrige": "A et A tournée : toujours 6 carreaux, même aire.",
    "tr4078_q3_corrige": "A découpée en deux morceaux puis réassemblée : 6 carreaux avant et après.",
    "tr4085_q3_corrige": "Bande de 4 cm² et pièce de 2 cm² : aire de A, 6 cm².",
    "tr4074_q3_corrige": "Un carreau de 4 cm² ; 8 carreaux font 32 cm².",
    "tr4076_q3_corrige": "Deux carrés de 1 dm² et 70 cm² : 2,7 dm² = 270 cm².",
    "tr4083_q3_corrige": "Graduation : l'aire est entre 8 et 21 unités ; 14 n'est pas prouvé.",
    "tr4077_q1_corrige": "Rectangle de 8 sur 6 avec le coin de 3 sur 2 retiré : 48 − 6 = 42 m².",
    "tr4093_q1_corrige": "Un mètre carré contient 4 dalles de 50 cm : 0,25 m² chacune ; terrasse 12 m².",
    "tr4093_q3_corrige": "Dix boîtes de 5 dalles : 50 dalles, 2 restent ; 9 boîtes ne suffisent pas.",
}
