# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 272 (01/12) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). La 5e avait déjà 10 exercices : aucun retrait.
# Corrigés réécrits courts (ETAPES). verif_272_origine exige des passages exacts dans les corrigés (fonction dans()) :
# ils sont repris mot pour mot ci-dessous ; un seul « ::: resultat » par question.
SAUVEGARDE = "avant_transition_20261130"

ETAPES = {}

ETAPES[2940] = r"""
## Question 1 : Les deux grandeurs

::: methode
On lit le nom et l'unité de chaque axe : la grandeur de départ est à l'horizontale.
:::

::: etape
Axe horizontal : temps (min) ; axe vertical : volume d'eau (L).
:::

::: resultat
Le volume d'eau (en L) en fonction du temps (en min).
:::

::: attention Erreur fréquente
Inverser les deux grandeurs.
:::

## Question 2 : La valeur d'une graduation

::: methode
On divise l'écart entre deux nombres écrits par le nombre de carreaux qui les séparent.
:::

::: etape
De $0$ à $2$ min : $1$ carreau ; de $0$ à $5$ L : $1$ carreau.
:::

::: resultat
$2$ min sur l'axe horizontal ; $5$ L sur l'axe vertical.
:::

::: attention Erreur fréquente
Croire qu'un carreau vaut toujours $1$.
:::

## Question 3 : Lire deux volumes

::: methode
De l'axe horizontal on monte jusqu'à la droite, puis on lit sur l'axe vertical.
:::

::: etape
$4$ min $\to$ $10$ L ; $10$ min $\to$ $25$ L.
:::

[IMAGE_2]

::: resultat
$10$ L au bout de $4$ min ; $25$ L au bout de $10$ min.
:::

::: attention Erreur fréquente
Lire sur le mauvais axe.
:::

## Question 4 : Quand la cuve contient-elle $15$ L ?

::: methode
On part de $15$ sur l'axe vertical, on va jusqu'à la droite, puis on descend.
:::

::: etape
$15$ L $\to$ $6$ min.
:::

::: resultat
Au bout de $6$ min.
:::

::: attention Erreur fréquente
Répondre $15$ min en lisant le $15$ sur l'axe horizontal.
:::

## Question 5 : Du graphique au tableau

::: methode
Pour chaque temps, on lit le volume sur le graphique.
:::

::: etape
Un point tous les $2$ min, en montant de $5$ L à chaque fois.
:::

[IMAGE:tr2940_q5]

| Temps (min) | $0$ | $2$ | $4$ | $6$ | $8$ | $12$ |
|---|---|---|---|---|---|---|
| Volume (L) | $0$ | $5$ | $10$ | $15$ | $20$ | $30$ |

::: resultat
$0$ ; $5$ ; $10$ ; $15$ ; $20$ ; $30$.
:::

::: attention Erreur fréquente
Oublier que $12$ min ne suit pas $8$ min : on saute $10$ min.
:::

## Question 6 : Proportionnalité

::: methode
Graphique : droite qui passe par l'origine ? Tableau : quotients volume $\div$ temps égaux ?
:::

::: etape
$5 \div 2 = 2{,}5$ ; $10 \div 4 = 2{,}5$ ; $30 \div 12 = 2{,}5$.
:::

[IMAGE:tr2940_q6]

::: resultat
Oui : droite passant par l'origine ; tous les quotients volume ÷ temps valent $2{,}5$.
:::

::: attention Erreur fréquente
Se contenter d'une droite sans vérifier qu'elle passe par l'origine.
:::

::: retenir
Lire un graphique : nom, unité et graduation de chaque axe, puis lecture dans le bon sens.
:::
"""

ETAPES[2938] = r"""
## Question 1 : Lire deux températures

::: methode
De l'heure (axe horizontal), on monte jusqu'à la courbe, puis on lit la température.
:::

::: etape
$10$ h $\to$ $9$ °C ; $18$ h $\to$ $12$ °C.
:::

[IMAGE:tr2938_q1]

::: resultat
$9$ °C à $10$ h et $12$ °C à $18$ h.
:::

::: attention Erreur fréquente
Lire une graduation verticale comme valant $1$ °C : elle vaut $2$ °C.
:::

## Question 2 : Quand faisait-il $9$ °C ?

::: methode
On part de $9$ sur l'axe vertical : la courbe peut être atteinte plusieurs fois.
:::

::: etape
La ligne $9$ °C coupe la courbe deux fois : à $10$ h et à $20$ h.
:::

[IMAGE_2]

::: resultat
À $10$ h et à $20$ h.
:::

::: attention Erreur fréquente
Ne donner qu'une seule heure.
:::

## Question 3 : Maximum et minimum

::: methode
Le point le plus haut donne le maximum ; le plus bas, le minimum.
:::

::: etape
Plus haut : $(14\ ;\ 16)$ ; plus bas : $(6\ ;\ 3)$.
:::

::: resultat
Maximum : $16$ °C à $14$ h ; minimum : $3$ °C à $6$ h.
:::

::: attention Erreur fréquente
Confondre la température et l'heure.
:::

## Question 4 : Les variations

::: methode
De gauche à droite : la courbe monte, la température augmente ; elle descend, la température diminue.
:::

::: etape
Descend de $0$ h à $6$ h, monte jusqu'à $14$ h, puis descend.
:::

[IMAGE:tr2938_q4]

::: resultat
Augmentation de $6$ h à $14$ h ; diminution de $0$ h à $6$ h et de $14$ h à $24$ h.
:::

::: attention Erreur fréquente
Lire la courbe de droite à gauche.
:::

## Question 5 : L'écart de température

::: methode
Maximum moins minimum.
:::

::: etape
$16 - 3 = 13$.
:::

[IMAGE:tr2938_q5]

::: resultat
$16 - 3 = 13$ °C.
:::

::: attention Erreur fréquente
Soustraire les heures au lieu des températures.
:::

## Question 6 : Une lecture entre deux relevés

::: methode
Entre deux relevés, le segment n'est qu'une approximation.
:::

::: etape
Relevés à $10$ h et à $12$ h seulement.
:::

::: resultat
Aucun relevé n'a été fait à $11$ h : le segment ne donne qu'une estimation.
:::

::: attention Erreur fréquente
Croire qu'une valeur lue entre deux points est exacte.
:::

::: retenir
Monte : augmente ; descend : diminue ; « quand ? » peut avoir plusieurs réponses.
:::
"""

ETAPES[2937] = r"""
## Question 1 : La grandeur de départ

::: methode
On cherche ce qui fait changer le prix.
:::

::: etape
Le prix change avec le nombre d'activités.
:::

::: resultat
Du nombre d'activités : on exprime $P$ en fonction de $n$.
:::

::: attention Erreur fréquente
Répondre « en fonction du prix ».
:::

## Question 2 : La formule

::: methode
Partie fixe ($3$ €), plus $2$ € par activité.
:::

::: etape
$3 + 2 \times n$.
:::

[IMAGE:tr2937_q2]

::: resultat
$P = 3 + 2n$.
:::

::: attention Erreur fréquente
Écrire $P = 5n$ en ajoutant $3$ et $2$.
:::

## Question 3 : Le tableau de valeurs

::: methode
On remplace $n$ par chaque valeur, multiplication d'abord.
:::

::: etape
$n = 4$ : $3 + 2 \times 4 = 11$.
:::

::: resultat
$3$ ; $5$ ; $7$ ; $9$ ; $11$ ; $13$ ; $15$.
:::

::: attention Erreur fréquente
Calculer $(3 + 2) \times 4 = 20$.
:::

## Question 4 : Placer les points

::: methode
Chaque point : (nombre d'activités ; prix).
:::

::: etape
De $(0\ ;\ 3)$ à $(6\ ;\ 15)$ : on monte de $2$ à chaque activité.
:::

[IMAGE_2]

::: resultat
Points $(0\ ;\ 3)$, $(1\ ;\ 5)$, $(2\ ;\ 7)$, $(3\ ;\ 9)$, $(4\ ;\ 11)$, $(5\ ;\ 13)$, $(6\ ;\ 15)$.
:::

::: attention Erreur fréquente
Inverser les coordonnées : $(3\ ;\ 0)$ au lieu de $(0\ ;\ 3)$.
:::

## Question 5 : Relier ou non ?

::: methode
On ne relie que si toutes les valeurs intermédiaires ont un sens.
:::

::: etape
$2{,}5$ activités n'a pas de sens.
:::

::: resultat
Non : le nombre d'activités est un nombre entier.
:::

::: attention Erreur fréquente
Relier des points par habitude.
:::

## Question 6 : Le budget de Sami

::: methode
On cherche le plus grand $n$ dont le prix ne dépasse pas $12$ €.
:::

::: etape
$4$ activités : $11$ € ; $5$ activités : $13$ €, trop cher ; $12 - 11 = 1$.
:::

[IMAGE:tr2937_q6]

::: resultat
$4$ activités ($11$ €) ; il reste $1$ €.
:::

::: attention Erreur fréquente
Diviser $12$ par $2$ en oubliant l'entrée.
:::

::: retenir
Points isolés quand la grandeur de départ ne prend que des valeurs entières.
:::
"""

ETAPES[2946] = r"""
## Question 1 : La formule

::: methode
Aire d'un carré : côté $\times$ côté.
:::

::: etape
$c \times c$.
:::

::: resultat
$A = c \times c = c^2$.
:::

::: attention Erreur fréquente
Écrire $A = 4c$ : c'est le périmètre.
:::

## Question 2 : Le tableau de valeurs

::: methode
On calcule $c \times c$ pour chaque côté.
:::

::: etape
$3 \times 3 = 9$ ; $5 \times 5 = 25$. Formule : $A = c^2$.
:::

[IMAGE:tr2946_q2]

::: resultat
$0$ ; $1$ ; $4$ ; $9$ ; $16$ ; $25$.
:::

::: attention Erreur fréquente
Calculer $2 \times c$.
:::

## Question 3 : Construire le graphique

::: methode
On relie si le côté peut prendre toutes les valeurs.
:::

::: etape
Un côté peut mesurer $2{,}5$ cm : on relie par une courbe.
:::

::: resultat
Le côté peut prendre toutes les valeurs : on relie les points par une courbe.
:::

::: attention Erreur fréquente
Relier par des segments droits : la courbe est arrondie.
:::

## Question 4 : L'aire pour un côté de $2{,}5$ cm

::: methode
On lit sur la courbe, puis on calcule pour vérifier.
:::

::: etape
Lecture : environ $6$ ; valeur exacte : $6{,}25$.
:::

[IMAGE_2]

::: resultat
Environ $6$ cm² ; calcul : $2{,}5 \times 2{,}5 = 6{,}25$ cm².
:::

::: attention Erreur fréquente
Calculer $2{,}5 \times 2 = 5$.
:::

## Question 5 : Le côté pour une aire de $20$ cm²

::: methode
On part de $20$ sur l'axe vertical, puis on descend sur l'axe horizontal.
:::

::: etape
Lecture : environ $4{,}5$ ; contrôle : $4{,}5 \times 4{,}5 = 20{,}25$.
:::

::: resultat
Environ $4{,}5$ cm.
:::

::: attention Erreur fréquente
Diviser $20$ par $2$.
:::

## Question 6 : Proportionnalité ?

::: methode
Graphique : droite par l'origine ? Tableau : quotients égaux ?
:::

::: etape
La courbe n'est pas une droite ; $1 \div 1 = 1$ mais $4 \div 2 = 2$.
:::

[IMAGE:tr2946_q6]

::: resultat
Non : le graphique n'est pas une droite, et $1 \div 1 \neq 4 \div 2$.
:::

::: attention Erreur fréquente
Croire qu'une grandeur qui augmente avec l'autre lui est proportionnelle.
:::

::: retenir
Une courbe qui n'est pas une droite ne représente jamais une proportionnalité.
:::
"""

ETAPES[2949] = r"""
## Question 1 : Lire deux distances

::: methode
Du temps (axe horizontal), on monte jusqu'à la courbe, puis on lit la distance.
:::

::: etape
$10$ min $\to$ $3$ km ; $50$ min $\to$ $10$ km.
:::

[IMAGE_2]

::: resultat
$3$ km au bout de $10$ min ; $10$ km au bout de $50$ min.
:::

::: attention Erreur fréquente
Lire une graduation horizontale comme $1$ min.
:::

## Question 2 : Quand a-t-elle parcouru $9$ km ?

::: methode
On part de $9$ sur l'axe vertical.
:::

::: etape
$9$ km $\to$ $45$ min.
:::

::: resultat
Au bout de $45$ min.
:::

::: attention Erreur fréquente
Lire $9$ sur l'axe horizontal.
:::

## Question 3 : La pause

::: methode
Pendant une pause, la distance ne change pas : la courbe est horizontale.
:::

::: etape
Horizontale de $20$ à $30$ min : $30 - 20 = 10$.
:::

::: resultat
Entre $20$ et $30$ min, soit $10$ min : le graphique est horizontal.
:::

::: attention Erreur fréquente
Chercher la pause là où la courbe descend.
:::

## Question 4 : Le bilan de la sortie

::: methode
Dernier point de la courbe.
:::

::: etape
Dernier point : $(60\ ;\ 12)$.
:::

::: resultat
$12$ km en $60$ min ($1$ h).
:::

::: attention Erreur fréquente
Retirer la pause du temps de sortie : elle en fait partie.
:::

## Question 5 : Avant et après la pause

::: methode
Distance à la pause, puis total moins cette distance.
:::

::: etape
Pause à $6$ km ; $12 - 6 = 6$.
:::

[IMAGE:tr2949_q5]

::: resultat
$6$ km avant la pause ; $12 - 6 = 6$ km après.
:::

::: attention Erreur fréquente
Lire la distance après la pause à la fin : $12$ km est le total.
:::

## Question 6 : Avant ou après, qui roule le plus vite ?

::: methode
On compare les distances parcourues en $10$ minutes.
:::

::: etape
Avant : $6$ km en $20$ min, $6 \div 2 = 3$ km en $10$ min. Après : $6$ km en $30$ min, $6 \div 3 = 2$ km en $10$ min.
:::

[IMAGE:tr2949_q6]

::: resultat
Avant la pause : $3$ km en $10$ min, contre $2$ km en $10$ min après.
:::

::: attention Erreur fréquente
Comparer $6$ km et $6$ km sans tenir compte des durées.
:::

::: retenir
Courbe horizontale : la grandeur ne change pas ; plus elle monte vite, plus on va vite.
:::
"""

ETAPES[2944] = r"""
## Question 1 : La formule du périmètre

::: methode
Périmètre : somme des quatre côtés.
:::

::: etape
Deux longueurs $L$ et deux largeurs $3$.
:::

[IMAGE:tr2944_q1]

::: resultat
$P = L + 3 + L + 3 = 2L + 6$.
:::

::: attention Erreur fréquente
Écrire $L + 3$ : c'est la moitié du périmètre.
:::

## Question 2 : La formule de la cellule B2

::: methode
A2 remplace $L$ ; une formule commence par $=$ ; $\times$ s'écrit `*`.
:::

::: etape
$2L + 6$ devient `=2*A2+6`.
:::

::: resultat
`=2*A2+6`.
:::

::: attention Erreur fréquente
Oublier le `*` : `=2A2+6` est refusé.
:::

## Question 3 : La recopie vers le bas

::: methode
En recopiant, le numéro de ligne augmente de $1$.
:::

::: etape
B5 : `=2*A5+6` ; A5 contient $6$ ; $2 \times 6 + 6 = 18$.
:::

[IMAGE:tr2944_q3]

::: resultat
`=2*A5+6`, qui affiche $18$.
:::

::: attention Erreur fréquente
Garder A2 dans toutes les cellules.
:::

## Question 4 : La colonne B

::: methode
On calcule $2L + 6$ pour $L$ de $3$ à $8$.
:::

::: etape
$2 \times 3 + 6 = 12$ ; $2 \times 8 + 6 = 22$.
:::

[IMAGE_2]

::: resultat
$12$ ; $14$ ; $16$ ; $18$ ; $20$ ; $22$.
:::

::: attention Erreur fréquente
Ajouter $6$ avant de multiplier.
:::

## Question 5 : Un périmètre de $20$ cm

::: methode
On cherche $20$ dans la colonne B, ou sur le graphique.
:::

::: etape
$2 \times 7 + 6 = 20$.
:::

[IMAGE:tr2944_q5]

::: resultat
$L = 7$ cm.
:::

::: attention Erreur fréquente
Diviser $20$ par $2$ sans retirer les $6$ cm.
:::

## Question 6 : Proportionnalité ?

::: methode
Quotients périmètre $\div$ longueur égaux ? Droite par l'origine ?
:::

::: etape
$12 \div 3 = 4$ mais $14 \div 4 = 3{,}5$.
:::

[IMAGE_3]

::: resultat
Non : $12 \div 3 \neq 14 \div 4$ ; la droite ne passe pas par l'origine.
:::

::: attention Erreur fréquente
Conclure « proportionnel » parce que les points sont alignés.
:::

::: retenir
Points alignés ne suffit pas : la droite doit passer par l'origine.
:::
"""

ETAPES[2954] = r"""
## Question 1 : Le prix pour $2$ heures

::: methode
A : $6$ € par heure ; B : $10$ € puis $4$ € par heure.
:::

::: etape
A : $2 \times 6 = 12$ ; B : $10 + 2 \times 4 = 18$.
:::

[IMAGE:tr2954_q1]

::: resultat
$12$ € avec la formule A et $18$ € avec la formule B.
:::

::: attention Erreur fréquente
Oublier les $10$ € d'inscription de la formule B.
:::

## Question 2 : Quelle droite pour quelle formule ?

::: methode
On regarde le prix pour $0$ heure.
:::

::: etape
$(d_2)$ part de $0$ € ; $(d_1)$ part de $10$ €.
:::

[IMAGE:tr2954_q2]

::: resultat
$(d_2)$ : formule A (passe par l'origine) ; $(d_1)$ : formule B (part de $10$ €).
:::

::: attention Erreur fréquente
Choisir la droite la plus haute pour la formule la plus chère.
:::

## Question 3 : Proportionnalité

::: methode
Droite qui passe par l'origine.
:::

::: etape
Seule $(d_2)$ passe par l'origine.
:::

::: resultat
Oui, la formule A : sa droite passe par l'origine.
:::

::: attention Erreur fréquente
Dire que B est proportionnelle parce que c'est une droite.
:::

## Question 4 : Le même prix

::: methode
On lit le point où les deux droites se coupent, puis on vérifie par le calcul.
:::

::: etape
Point $(5\ ;\ 30)$ ; $6 \times 5 = 30$ et $10 + 4 \times 5 = 30$.
:::

::: resultat
Pour $5$ h, au prix de $30$ €.
:::

::: attention Erreur fréquente
Lire seulement la durée et oublier le prix.
:::

## Question 5 : Un budget de $42$ €

::: methode
On part de $42$ sur l'axe vertical, jusqu'à chaque droite.
:::

::: etape
$7$ heures avec la formule A ; $8$ heures avec la formule B.
:::

[IMAGE_2]

::: resultat
$7$ h avec la formule A ; $8$ h avec la formule B.
:::

::: attention Erreur fréquente
Ne lire que l'une des deux droites.
:::

## Question 6 : Quelle formule choisir ?

::: methode
On compare les prix pour chaque durée.
:::

::: etape
$3$ h : A $18$ €, B $22$ €. $7$ h : A $42$ €, B $38$ €.
:::

[IMAGE:tr2954_q6]

::: resultat
$3$ h : formule A ; $7$ h : formule B. Moins de $5$ h : A ; plus de $5$ h : B.
:::

::: attention Erreur fréquente
Croire qu'une formule est toujours la moins chère.
:::

::: retenir
Le point commun de deux droites donne la valeur où les deux prix sont égaux.
:::
"""

ETAPES[2956] = r"""
## Question 1 : Associer situations et graphiques

::: methode
Distance qui baisse : on revient vers la maison ; palier : on est arrêté.
:::

::: etape
Retour à $0$ au milieu : c ; montée régulière : a ; descente : d ; palier : b.
:::

[IMAGE_3]

::: resultat
Graphique 1 : situation c ; graphique 2 : situation a ; graphique 3 : situation d ; graphique 4 : situation b.
:::

::: attention Erreur fréquente
Prendre une descente pour une descente de colline : c'est un retour vers la maison.
:::

## Question 2 : Le demi-tour

::: methode
Le demi-tour est le sommet de la première montée.
:::

::: etape
Sommet : $400$ m de sa maison, au bout de $4$ minutes.
:::

[IMAGE:tr2956_q2]

::: resultat
À $400$ m, au bout de $4$ min.
:::

::: attention Erreur fréquente
Lire $4$ m au lieu de $400$ m.
:::

## Question 3 : Le temps passé à la maison

::: methode
À la maison, la distance vaut $0$ : segment sur l'axe horizontal.
:::

::: etape
De $8$ à $10$ min : $2$ minutes.
:::

[IMAGE:tr2956_q3]

::: resultat
$2$ min (de $8$ à $10$ min).
:::

::: attention Erreur fréquente
Répondre $10$ min (l'heure de départ) au lieu de la durée.
:::

## Question 4 : L'arrivée au collège

::: methode
Dernier point du graphique.
:::

::: etape
$(22\ ;\ 1\,200)$ : au bout de $22$ minutes.
:::

::: resultat
$1\,200$ m ; arrivée au bout de $22$ min.
:::

::: attention Erreur fréquente
Confondre le temps et la distance.
:::

## Question 5 : À $200$ m de la maison

::: methode
On trace la ligne $200$ m : on compte toutes les rencontres.
:::

::: etape
Rencontres à $2$ min, à $6$ min et à $12$ min.
:::

[IMAGE_4]

::: resultat
À $2$ min, $6$ min et $12$ min.
:::

::: attention Erreur fréquente
Oublier le retour vers la maison (à $6$ min).
:::

## Question 6 : La distance totale parcourue

::: methode
On additionne chaque trajet, aller et retour compris.
:::

::: etape
$400$ m aller, $400$ m retour, puis $1\,200$ m.
:::

[IMAGE:tr2956_q6]

::: resultat
$400 + 400 + 1\,200 = 2\,000$ m.
:::

::: attention Erreur fréquente
Répondre $1\,200$ m, la distance entre la maison et le collège.
:::

::: retenir
« Distance à la maison » qui baisse : on se rapproche de la maison.
:::
"""

ETAPES[2945] = r"""
## Question 1 : Décrire la dépendance

::: methode
« [grandeur obtenue] en fonction de [grandeur de départ] ».
:::

::: etape
On part du temps ; la hauteur en dépend.
:::

::: resultat
La hauteur de la bougie (en cm) en fonction du temps (en h).
:::

::: attention Erreur fréquente
Écrire « le temps en fonction de la hauteur ».
:::

## Question 2 : Construire le graphique

::: methode
On place chaque point (temps ; hauteur) ; on relie si le temps varie sans interruption.
:::

::: etape
Le temps s'écoule de façon continue : on relie.
:::

::: resultat
Points $(0\ ;\ 15)$, $(1\ ;\ 13)$, $(2\ ;\ 11)$, $(3\ ;\ 9)$, $(4\ ;\ 7)$ ; on les relie car le temps s'écoule de façon continue.
:::

::: attention Erreur fréquente
Arrêter la droite au dernier point du tableau.
:::

## Question 3 : La hauteur au bout de $2$ h $30$ min

::: methode
$2$ h $30$ min $= 2{,}5$ h : on lit sur la droite.
:::

::: etape
$2{,}5$ h $\to$ $10$ cm.
:::

::: resultat
$10$ cm.
:::

::: attention Erreur fréquente
Placer $2$ h $30$ en $2{,}3$ h.
:::

## Question 4 : Deux lectures dans l'autre sens

::: methode
On part de l'axe vertical : $5$ cm, puis $0$ cm.
:::

::: etape
$5$ cm $\to$ $5$ h ; $0$ cm $\to$ $7{,}5$ h.
:::

[IMAGE_3]

::: resultat
$5$ cm au bout de $5$ h ; consumée au bout de $7{,}5$ h ($7$ h $30$ min).
:::

::: attention Erreur fréquente
Écrire $7{,}5$ h $= 7$ h $50$ min.
:::

## Question 5 : La formule

::: methode
Hauteur de départ moins $2$ cm par heure.
:::

::: etape
$h = 15 - 2 \times 3 = 15 - 6 = 9$.
:::

[IMAGE:tr2945_q5]

::: resultat
$15$ cm moins $2$ cm par heure : $h = 15 - 2t$ ; pour $t = 3$ : $h = 9$.
:::

::: attention Erreur fréquente
Calculer $(15 - 2) \times 3 = 39$.
:::

## Question 6 : Le tableur

::: methode
B10 correspond à A10, qui contient $8$.
:::

::: etape
$15 - 2 \times 8 = 15 - 16 = -1$.
:::

[IMAGE_4]

::: resultat
$-1$ : impossible, la bougie est consumée après $7{,}5$ h.
:::

::: attention Erreur fréquente
Accepter un résultat qui n'a pas de sens dans la situation.
:::

## Question 7 : Proportionnalité ?

::: methode
Droite par l'origine ? Quotients égaux ?
:::

::: etape
Au départ, $15$ cm et non $0$ ; $13 \div 1 = 13$ mais $11 \div 2 = 5{,}5$.
:::

[IMAGE:tr2945_q7]

::: resultat
Non : la droite ne passe pas par l'origine.
:::

::: attention Erreur fréquente
Conclure « proportionnelle » parce que la hauteur change régulièrement.
:::

::: retenir
Une formule donne toujours un nombre, mais il faut vérifier qu'il a un sens.
:::
"""

ETAPES[2952] = r"""
## Question 1 : Départ et arrivée

::: methode
Premier et dernier points ; attention, l'axe vertical commence à $1\,100$ m.
:::

::: etape
$(0\ ;\ 1\,200)$ et $(10\ ;\ 1\,400)$.
:::

::: resultat
$1\,200$ m au départ ; $1\,400$ m à l'arrivée.
:::

::: attention Erreur fréquente
Compter les graduations à partir de $0$.
:::

## Question 2 : Le sommet

::: methode
Point le plus haut du profil.
:::

::: etape
$(5\ ;\ 1\,850)$.
:::

::: resultat
$1\,850$ m, à $5$ km du départ.
:::

::: attention Erreur fréquente
Inverser altitude et distance.
:::

## Question 3 : Les variations

::: methode
Monte : montée ; descend : descente ; horizontal : plat.
:::

::: etape
Monte jusqu'à $5$ km, descend jusqu'à $8$ km, plat jusqu'à $9$ km, puis descend.
:::

[IMAGE:tr2952_q3]

::: resultat
Montée de $0$ à $5$ km ; descente de $5$ à $8$ km et de $9$ à $10$ km ; plat de $8$ à $9$ km.
:::

::: attention Erreur fréquente
Oublier la dernière descente, de $9$ à $10$ km.
:::

## Question 4 : À $1\,600$ m d'altitude

::: methode
Ligne $1\,600$ m : on note chaque rencontre avec le profil.
:::

::: etape
Une fois en montant, une fois en descendant.
:::

[IMAGE_2]

::: resultat
À $3$ km et à $7$ km.
:::

::: attention Erreur fréquente
Ne donner qu'une distance.
:::

## Question 5 : La différence d'altitude

::: methode
Altitude du sommet moins altitude du départ.
:::

::: etape
$1\,850 - 1\,200 = 650$.
:::

[IMAGE:tr2952_q5]

::: resultat
$1\,850 - 1\,200 = 650$ m.
:::

::: attention Erreur fréquente
Prendre l'altitude d'arrivée au lieu de celle du départ.
:::

## Question 6 : La durée de marche

::: methode
$20$ min par kilomètre : $D = 20 \times d$.
:::

::: etape
$20 \times 3 = 60$ ; $20 \times 10 = 200$.
:::

[IMAGE:tr2952_q6]

::: resultat
a) $D = 20d$ ; b) $20$ ; $60$ ; $100$ ; $200$ ; c) oui, coefficient $20$.
:::

::: attention Erreur fréquente
Ajouter $20$ au lieu de multiplier par $20$.
:::

## Question 7 : L'heure d'arrivée

::: methode
Durée de marche ($10$ km) + pause, ajoutée à $9$ h.
:::

::: etape
$200 + 30 = 230$ min $= 3$ h $50$ min.
:::

[IMAGE:tr2952_q7]

::: resultat
$200 + 30 = 230$ min $= 3$ h $50$ min : arrivée à $12$ h $50$.
:::

::: attention Erreur fréquente
Écrire $230$ min $= 2$ h $30$ min.
:::

::: retenir
Sur un axe qui ne commence pas à $0$, on lit les graduations à partir de la première.
:::
"""

ALT = {
    "tr2940_q5": "Droite de la cuve : points (0 ; 0), (2 ; 5), (4 ; 10), (6 ; 15), (8 ; 20), (12 ; 30).",
    "tr2940_q6": "Droite qui passe par l'origine : 5 ÷ 2 = 30 ÷ 12 = 2,5.",
    "tr2938_q1": "Lectures : 10 h donne 9 °C, 18 h donne 12 °C.",
    "tr2938_q4": "Courbe des températures : diminue de 0 h à 6 h, augmente jusqu'à 14 h, diminue ensuite.",
    "tr2938_q5": "Maximum 16 °C et minimum 3 °C : écart 16 − 3 = 13 °C.",
    "tr2937_q2": "Barre : entrée 3 € puis 2 € par activité ; pour 3 activités, 9 €.",
    "tr2937_q6": "Barre du budget de 12 € : 3 € + 4 activités à 2 € = 11 €, il reste 1 €.",
    "tr2946_q2": "Carrés de côté 1, 2, 3, 4 : aires 1, 4, 9, 16.",
    "tr2946_q6": "Courbe de l'aire du carré et droite par (1 ; 1) : la courbe n'est pas une droite.",
    "tr2949_q5": "Graphique du vélo : 6 km avant la pause, 6 km après.",
    "tr2949_q6": "Barres de 10 min : 3 km par case avant la pause, 2 km après.",
    "tr2944_q1": "Rectangle de côtés L et 3 : P = L + 3 + L + 3 = 2L + 6.",
    "tr2944_q3": "Cellules B2 à B5 : la formule recopiée devient =2*A5+6 et affiche 18.",
    "tr2944_q5": "Droite du périmètre : 20 cm pour L = 7 cm.",
    "tr2954_q1": "Barres pour 2 h : formule A 12 €, formule B 18 €.",
    "tr2954_q2": "Deux droites : (d2) part de l'origine (formule A), (d1) part de 10 € (formule B).",
    "tr2954_q6": "Ligne à 5 h : avant, A moins chère ; après, B moins chère.",
    "tr2956_q2": "Trajet de Tom : demi-tour à 400 m au bout de 4 min.",
    "tr2956_q3": "Trajet de Tom : à la maison de 8 à 10 min.",
    "tr2956_q6": "Barres : 400 m + 400 m + 1 200 m = 2 000 m.",
    "tr2945_q5": "Barre de 15 cm : 3 × 2 cm brûlés en 3 h, il reste 9 cm.",
    "tr2945_q7": "Droite de la bougie : elle part de 15 cm, pas de l'origine.",
    "tr2952_q3": "Profil : montée jusqu'à 5 km, descente, plat de 8 à 9 km, descente.",
    "tr2952_q5": "Profil : du départ (1 200 m) au sommet (1 850 m), 650 m de dénivelé.",
    "tr2952_q6": "Tableau : 1, 3, 5, 10 km donnent 20, 60, 100, 200 min (× 20).",
    "tr2952_q7": "Frise : 100 min de marche, 30 min de pause, 100 min de marche ; départ 9 h, arrivée 12 h 50.",
    "cours_lire": "Ascenseur : on part de 10 s, on monte jusqu'à la courbe, on lit 15 m.",
    "cours_chercher": "Ascenseur : la ligne 45 m coupe la courbe à 45 s et à 80 s.",
    "cours_variations": "Ascenseur : monte, reste constant, remonte, maximum 60 m, puis descend.",
    "cours_relier": "Deux graphiques : nombre d'activités en points isolés ; masse en droite reliée.",
    "cours_tableur_erreur": "=12+3A2 est refusé ; =12+3*A2 est correcte.",
    "cours_ascenseur": "Graphique de la hauteur de l'ascenseur en fonction du temps.",
}
