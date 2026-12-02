# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 293 (CM2, 01/12) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). Le CM2 avait déjà 10 exercices : aucun retrait.
# verif_293_origine : décompositions et encadrements en fractions exactes, toutes les égalités des textes, figures
# (droites, mesures, bandes), une méthode et un résultat par question, dix « À retenir ».
SAUVEGARDE = "avant_transition_20261130"

ENONCE = {3893: "tr3893_enonce", 3895: "tr3895_enonce"}

ETAPES = {}

ETAPES[3885] = r"""
## Question 1 : Lire la bande A

::: methode
Compter les parts égales de l'unité, puis les parts colorées.
:::

::: etape
$8$ parts égales, $5$ colorées.
:::

[IMAGE_2]

::: resultat
$\dfrac58$ : le dénominateur $8$ partage l'unité, le numérateur $5$ compte les parts prises.
:::

::: attention À vérifier
Les parts sont bien égales : sinon, on ne peut pas lire de fraction.
:::

## Question 2 : Lire et écrire

::: methode
Le numérateur, puis le nom des parts.
:::

::: etape
$\dfrac34$ : trois parts d'une unité partagée en quatre.
:::

::: resultat
« Trois quarts » ; « sept douzièmes » ; $\dfrac56$.
:::

::: attention Erreur fréquente
Lire $\dfrac34$ « trois quatrièmes » : on dit « trois quarts ».
:::

## Question 3 : Colorier la bande B

::: methode
Six parts égales : en colorier cinq.
:::

::: etape
Il reste une seule case blanche.
:::

[IMAGE_3]

::: resultat
Cinq cases sur six sont coloriées.
:::

::: attention Erreur fréquente
Partager B en cinq parts : le dénominateur $6$ donne six parts.
:::

## Question 4 : La partie blanche

::: methode
Compter les parts blanches de A.
:::

::: etape
$8-5=3$ parts blanches.
:::

[IMAGE_4]

::: resultat
$\dfrac38$ ; et $\dfrac58+\dfrac38=1$.
:::

::: attention Erreur fréquente
Écrire $\dfrac35$ : on compare les blanches à toute l'unité, pas aux colorées.
:::

::: retenir
Le dénominateur partage l'unité ; le numérateur compte les parts prises.
:::
"""

ETAPES[3886] = r"""
## Question 1 : Compter tous les quarts

::: methode
Compter les parts colorées de toutes les bandes.
:::

::: etape
$4+4+3=11$ quarts.
:::

::: resultat
$\dfrac{11}{4}>1$.
:::

::: attention Erreur fréquente
Écrire $\dfrac{11}{12}$ en comptant toutes les cases comme une seule unité.
:::

## Question 2 : Former des unités

::: methode
Quatre quarts font une unité.
:::

::: etape
$11=2\times4+3$.
:::

[IMAGE_2]

::: resultat
$\dfrac{11}{4}=2+\dfrac34$.
:::

::: attention Erreur fréquente
Écrire $2+\dfrac34$ sous la forme $\dfrac{2}{3}$ : les quarts restants gardent le dénominateur $4$.
:::

## Question 3 : Dessiner sept quarts

::: methode
$7=1\times4+3$ : une bande pleine, puis trois quarts.
:::

::: etape
Deux bandes partagées en quarts ; colorier $4$ puis $3$ parts.
:::

[IMAGE_3]

::: resultat
Une bande pleine et trois quarts de la suivante.
:::

::: attention Erreur fréquente
Partager la bande en sept : le dénominateur reste $4$.
:::

## Question 4 : Compléter jusqu'à trois unités

::: methode
Trois unités font $12$ quarts.
:::

::: etape
$12-11=1$.
:::

[IMAGE_4]

::: resultat
Un quart : $\dfrac{11}{4}+\dfrac14=3$.
:::

::: attention Erreur fréquente
Répondre $\dfrac34$ : il ne manque qu'une seule case.
:::

::: retenir
Au-delà d'une unité, on prend une autre bande identique, partagée pareil.
:::
"""

ETAPES[3889] = r"""
## Question 1 : Trouver le pas

::: methode
Compter les intervalles entre $0$ et $1$.
:::

::: etape
Quatre intervalles égaux dans une unité.
:::

::: resultat
Quatre intervalles ; un pas vaut $\dfrac14$.
:::

::: attention Erreur fréquente
Compter les cinq traits au lieu des quatre intervalles.
:::

## Question 2 : Lire A

::: methode
Compter les pas depuis $0$.
:::

::: etape
$A$ est au cinquième pas : un pas après $1$.
:::

[IMAGE:tr3889_q2_corrige]

::: resultat
$\dfrac54=1+\dfrac14$.
:::

::: attention Erreur fréquente
Lire $\dfrac15$ : on compte des quarts, pas des cinquièmes.
:::

## Question 3 : Placer B et C

::: methode
Neuf pas depuis $0$ ; trois pas après $2$.
:::

::: etape
$2+\dfrac34=\dfrac{11}{4}$ : onzième pas.
:::

[IMAGE_2]

::: resultat
$B$ au neuvième pas, $C$ au onzième.
:::

::: attention Erreur fréquente
Placer $C$ au troisième pas depuis $0$ : il faut partir de $2$.
:::

## Question 4 : Autour de $2$

::: methode
Un pas avant $2$ ; $2$ unités font $8$ quarts.
:::

::: etape
$\dfrac84-\dfrac14=\dfrac74$.
:::

[IMAGE_3]

::: resultat
$\dfrac74$ ; $2=\dfrac84$.
:::

::: attention Erreur fréquente
Écrire $\dfrac24$ pour $2$ : deux unités font huit quarts.
:::

::: retenir
Le pas d'une graduation vient des intervalles d'une unité.
:::
"""

ETAPES[3892] = r"""
## Question 1 : Examiner les parts de A

::: methode
Vérifier que les parts sont égales.
:::

::: etape
Les morceaux de A n'ont pas la même longueur.
:::

::: resultat
Non : trois morceaux sur cinq ne font pas $\dfrac35$ si les morceaux sont inégaux.
:::

::: attention Erreur fréquente
Compter les morceaux sans regarder leur taille.
:::

## Question 2 : Lire le partage régulier

::: methode
B est partagée en parts égales : on peut compter.
:::

::: etape
$12$ parts égales, $7$ colorées.
:::

[IMAGE_2]

::: resultat
$\dfrac7{12}$ de B.
:::

::: attention Erreur fréquente
Écrire $\dfrac{7}{5}$ en comparant les parts colorées aux blanches.
:::

## Question 3 : Changer d'unité

::: methode
La même longueur, mesurée avec deux unités.
:::

::: etape
Une moitié de $u$ ; or $v$ vaut deux $u$, donc c'est un quart de $v$.
:::

[IMAGE_3]

::: resultat
$\dfrac12\,u=\dfrac14\,v$.
:::

::: attention Erreur fréquente
Garder $\dfrac12$ pour les deux unités : la mesure dépend de l'unité.
:::

## Question 4 : La partie blanche de B

::: methode
Ce qui manque pour faire l'unité.
:::

::: etape
$12-7=5$ parts blanches.
:::

[IMAGE_4]

::: resultat
$\dfrac5{12}$ ; $\dfrac7{12}+\dfrac5{12}=1$.
:::

::: attention Erreur fréquente
Écrire $\dfrac57$ : on compare à toute la bande.
:::

::: retenir
Pas de fraction sans parts égales, ni sans unité précisée.
:::
"""

ETAPES[3893] = r"""
## Question 1 : Décomposer deux fractions

::: methode
Faire des groupes complets du dénominateur.
:::

::: etape
$29=4\times6+5$ ; $59=4\times12+11$.
:::

[IMAGE:tr3893_q1_corrige]

::: resultat
$\dfrac{29}{6}=4+\dfrac56$ ; $\dfrac{59}{12}=4+\dfrac{11}{12}$.
:::

::: attention Erreur fréquente
Garder un reste trop grand : il doit être plus petit que le dénominateur.
:::

## Question 2 : Recomposer deux fractions

::: methode
Chaque unité devient des parts.
:::

::: etape
$3\times8+5=29$ ; $2\times15+7=37$.
:::

::: resultat
$3+\dfrac58=\dfrac{29}{8}$ ; $2+\dfrac7{15}=\dfrac{37}{15}$.
:::

::: attention Erreur fréquente
Calculer $3+5=8$ : chaque unité contient huit huitièmes.
:::

## Question 3 : Terminer le regroupement

::: methode
La fraction restante doit être inférieure à $1$.
:::

::: etape
$\dfrac66=1$ : encore une unité pleine.
:::

[IMAGE:tr3893_q3_corrige]

::: resultat
L'égalité est juste, mais inachevée : $\dfrac{18}{6}=3$.
:::

::: attention À vérifier
Une fraction égale à $1$ se regroupe encore : il ne reste aucune part.
:::

## Question 4 : Un entier en sixièmes

::: methode
Une unité, c'est six sixièmes.
:::

::: etape
$5\times6=30$, puis $30+1=31$.
:::

[IMAGE_1]

::: resultat
$5=\dfrac{30}{6}$ ; $5+\dfrac16=\dfrac{31}{6}$.
:::

::: attention Erreur fréquente
Écrire $\dfrac56$ pour $5$ : cinq unités font trente sixièmes.
:::

::: retenir
Décomposer : des groupes complets. Recomposer : chaque unité devient des parts.
:::
"""

ETAPES[3895] = r"""
## Question 1 : Encadrer des huitièmes

::: methode
Chercher les multiples de $8$ autour de $23$.
:::

::: etape
$16<23<24$, et $2=\dfrac{16}{8}$, $3=\dfrac{24}{8}$.
:::

[IMAGE:tr3895_q1_corrige]

::: resultat
$2<\dfrac{23}{8}<3$.
:::

::: attention Erreur fréquente
Donner des bornes non consécutives, comme $2$ et $4$.
:::

## Question 2 : Encadrer deux fractions

::: methode
Même méthode avec $30$ et $60$.
:::

::: etape
$90<119<120$ ; $60<61<120$.
:::

::: resultat
$3<\dfrac{119}{30}<4$ ; $1<\dfrac{61}{60}<2$.
:::

::: attention Erreur fréquente
Croire $\dfrac{61}{60}$ très grand : il dépasse $1$ d'un soixantième seulement.
:::

## Question 3 : Reconnaître une fraction entière

::: methode
Le numérateur est-il un multiple du dénominateur ?
:::

::: etape
$36=3\times12$ : la fraction vaut $3$ ; et $2$, $4$ ne sont pas consécutifs.
:::

[IMAGE:tr3895_q3_corrige]

::: resultat
$\dfrac{36}{12}=3$ ; par exemple $3\leq\dfrac{36}{12}<4$.
:::

::: attention À vérifier
Avec une fraction entière, on garde l'égalité : pas de « $<$ » strict avec $3$.
:::

## Question 4 : Ranger trois fractions

::: methode
Comparer les entiers des encadrements.
:::

::: etape
Entre $1$ et $2$, puis entre $2$ et $3$, puis entre $3$ et $4$.
:::

[IMAGE_1]

::: resultat
$\dfrac{61}{60}<\dfrac{23}{8}<\dfrac{119}{30}$.
:::

::: attention Erreur fréquente
Ranger selon les numérateurs : $61<119$ ne suffit pas.
:::

::: retenir
Deux entiers consécutifs encadrent une fraction ; une fraction entière garde l'égalité.
:::
"""

ETAPES[3891] = r"""
## Question 1 : Choisir la petite longueur

::: methode
Compter les petits intervalles de $u$.
:::

::: etape
L'unité $u$ contient six petits intervalles égaux.
:::

::: resultat
Six intervalles ; un intervalle vaut $\dfrac16\,u$.
:::

::: attention Erreur fréquente
Compter les sept traits.
:::

## Question 2 : Mesurer AB

::: methode
Reporter $u$, puis compter les sixièmes restants.
:::

::: etape
Une unité et deux sixièmes : $6+2=8$ sixièmes.
:::

[IMAGE_2]

::: resultat
$AB=\dfrac86\,u=\left(1+\dfrac26\right)u$.
:::

::: attention Erreur fréquente
Mesurer en centimètres : on mesure avec $u$.
:::

## Question 3 : Mesurer CD

::: methode
Même méthode.
:::

::: etape
Deux unités et un sixième : $12+1=13$ sixièmes.
:::

[IMAGE_3]

::: resultat
$CD=\dfrac{13}{6}\,u=\left(2+\dfrac16\right)u$ ; deux reports complets.
:::

::: attention À vérifier
Les reports se suivent sans trou ni chevauchement.
:::

## Question 4 : Compléter jusqu'à trois unités

::: methode
Trois unités font $18$ sixièmes.
:::

::: etape
$18-13=5$ sixièmes.
:::

[IMAGE_4]

::: resultat
$\dfrac56\,u$.
:::

::: attention Erreur fréquente
Répondre $\dfrac16\,u$ : on complète jusqu'à $3\,u$, pas jusqu'à l'unité suivante seulement.
:::

::: retenir
Mesurer : reporter l'unité, puis compter les parts du morceau restant.
:::
"""

ETAPES[3899] = r"""
## Question 1 : Traduire le projet

::: methode
Dénominateur : parts de l'unité ; numérateur : parts prises.
:::

::: etape
$24$ carreaux égaux ; $17$ à colorier.
:::

::: resultat
$\dfrac{17}{24}$.
:::

::: attention Erreur fréquente
Écrire $\dfrac{24}{17}$ en inversant les rôles.
:::

## Question 2 : Réaliser le coloriage

::: methode
Colorier $17$ carreaux, compter les blancs.
:::

::: etape
$24-17=7$.
:::

[IMAGE_2]

::: resultat
$17$ carreaux colorés, $7$ blancs.
:::

::: attention Erreur fréquente
Colorier $17$ rangées au lieu de $17$ carreaux.
:::

## Question 3 : Dépasser une mosaïque

::: methode
Comparer à $1$.
:::

::: etape
$\dfrac{25}{24}>1$ : il faut $25$ carreaux, une mosaïque n'en a que $24$.
:::

[IMAGE_3]

::: resultat
Non : il faut une mosaïque pleine et un carreau d'une deuxième.
:::

::: attention À vérifier
La deuxième mosaïque doit être identique à la première.
:::

## Question 4 : La partie blanche

::: methode
Les blancs sur tous les carreaux.
:::

::: etape
$7$ carreaux blancs sur $24$.
:::

[IMAGE_4]

::: resultat
$\dfrac7{24}$ ; $\dfrac{17}{24}+\dfrac7{24}=1$.
:::

::: attention Erreur fréquente
Écrire $\dfrac7{17}$ : on compare à toute la mosaïque.
:::

::: retenir
Plus de parts que l'unité n'en contient : il faut une autre unité identique.
:::
"""

ETAPES[3903] = r"""
## Question 1 : Trouver l'écart entre deux balises

::: methode
Compter les intervalles entre $2$ et $3$.
:::

::: etape
Huit intervalles égaux dans $1$ km.
:::

[IMAGE:tr3903_q1_corrige]

::: resultat
$\dfrac18$ km.
:::

::: attention Erreur fréquente
Compter les neuf traits.
:::

## Question 2 : Lire la distance de P

::: methode
Partir de $2$ et compter les pas.
:::

::: etape
Trois pas après $2$ : $2\times8+3=19$ huitièmes.
:::

::: resultat
$2+\dfrac38=\dfrac{19}{8}$ km.
:::

::: attention Erreur fréquente
Répondre $\dfrac38$ km en oubliant les $2$ km du début.
:::

## Question 3 : Placer la fontaine

::: methode
Sept pas après $2$.
:::

::: etape
$2+\dfrac78=\dfrac{23}{8}$ ; Léa compte depuis $0$, qui n'est pas sur la figure.
:::

[IMAGE_2]

::: resultat
$F$ au septième pas après $2$ : $\dfrac{23}{8}$ km.
:::

::: attention Erreur fréquente
Placer $F$ au septième pas du premier trait comme si c'était $0$.
:::

## Question 4 : De P à F

::: methode
Compter les pas entre $P$ et $F$.
:::

::: etape
$\dfrac{23}{8}-\dfrac{19}{8}=\dfrac48$.
:::

[IMAGE_3]

::: resultat
$\dfrac48$ km, soit un demi-kilomètre.
:::

::: attention Erreur fréquente
Soustraire aussi les dénominateurs : on garde des huitièmes.
:::

::: retenir
Sur une portion, on compte les pas à partir de l'entier écrit.
:::
"""

ETAPES[3901] = r"""
## Question 1 : Regrouper les vingt-trois morceaux

::: methode
Six sixièmes font une unité.
:::

::: etape
$23=3\times6+5$.
:::

[IMAGE_2]

::: resultat
$\dfrac{23}{6}\,u=\left(3+\dfrac56\right)u$ ; trois bandes entières.
:::

::: attention À vérifier
Il reste $5$ morceaux, moins que les $6$ d'une bande : le regroupement est fini.
:::

## Question 2 : Encadrer la longueur en unités

::: methode
Partir de la décomposition.
:::

::: etape
$3+\dfrac56$ est entre $3$ et $4$.
:::

::: resultat
$3<\dfrac{23}{6}<4$.
:::

::: attention Erreur fréquente
Écrire $3\leq\dfrac{23}{6}$ : la fraction n'est pas un entier, l'inégalité est stricte.
:::

## Question 3 : Placer deux nombres

::: methode
Compter les sixièmes à partir de $3$.
:::

::: etape
$L$ : cinq pas après $3$. $M$ : un pas après $4$, et $4\times6+1=25$.
:::

[IMAGE_3]

::: resultat
$L$ juste avant $4$ ; $M$ juste après $4$ : $\dfrac{25}{6}$.
:::

::: attention Erreur fréquente
Compter les pas depuis le premier trait comme si c'était $0$.
:::

## Question 4 : La longueur de Malo

::: methode
$24$ est-il un multiple de $6$ ?
:::

::: etape
$24=4\times6$.
:::

[IMAGE_4]

::: resultat
Oui : $\dfrac{24}{6}=4$, soit $4\,u$.
:::

::: attention Erreur fréquente
Croire qu'une fraction n'est jamais un entier.
:::

::: retenir
Partie, mesure ou nombre : la même fraction, avec la même unité.
:::
"""

ALT = {
    "cours_parts": "Bandes en huitièmes : 3/8 plus court que 5/8 ; bandes en tiers et en sixièmes : 1/6 plus court que 1/3.",
    "cours_vie": "Une pizza en 8 parts, 3 colorées : 3/8 ; une tablette de 12 carrés, 5 colorés : 5/12.",
    "293_cours_mesure": "Segment AB mesuré avec une unité de longueur partagée en quarts : 7/4 u.",
    "tr3893_enonce": "Quatre bandes-unités vides : partagées en sixièmes, douzièmes, huitièmes et quinzièmes.",
    "tr3895_enonce": "Les fractions 23/8, 119/30 et 61/60, et une demi-droite graduée de 0 à 5.",
    "tr3889_q2_corrige": "Cinq quarts : une bande pleine et un quart de la suivante ; 5/4 = 1 + 1/4.",
    "tr3893_q1_corrige": "Vingt-neuf sixièmes : quatre bandes pleines et cinq sixièmes ; 29/6 = 4 + 5/6.",
    "tr3893_q3_corrige": "Dix-huit sixièmes : trois bandes pleines ; 18/6 = 3.",
    "tr3895_q1_corrige": "Demi-droite de 2 à 3 en huitièmes : 23/8 au septième pas ; 2 < 23/8 < 3.",
    "tr3895_q3_corrige": "Demi-droite de 2 à 4 en douzièmes : 36/12 tombe sur 3 ; 3 ≤ 36/12 < 4.",
    "tr3903_q1_corrige": "Le kilomètre de 2 à 3 partagé en 8 intervalles : un intervalle vaut 1/8 km.",
}
