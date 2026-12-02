# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 299 (CM2, 01/12) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). Le CM2 avait déjà 10 exercices : aucun retrait.
# verif_299_origine : potences et poses recalculées, toutes les égalités des textes (fractions exactes), une méthode
# et un résultat par question, montants inséparables de €.
SAUVEGARDE = "avant_transition_20261130"

ENONCE = {4018: "tr4018_enonce", 4022: "tr4022_enonce"}

ETAPES = {}

ETAPES[4011] = r"""
## Question 1 : Le prix total

::: methode
Estimer, puis poser en alignant les virgules.
:::

::: etape
$13+9=22$. Puis $12{,}75+8{,}60=21{,}35$ : $7+6=13$ dixièmes, on écrit $3$, retenue $1$.
:::

[IMAGE_2]

::: resultat
Environ $22$ € ; exactement $21{,}35$ €.
:::

::: attention Erreur fréquente
Aligner $8{,}6$ à droite, sous les centièmes.
:::

## Question 2 : La monnaie rendue

::: methode
Écrire $30$ avec des centièmes, puis faire les échanges.
:::

::: etape
$30=30{,}00$ ; $30-21{,}35=8{,}65$.
:::

[IMAGE_3]

::: resultat
$8{,}65$ € rendus.
:::

::: attention Erreur fréquente
Oublier les échanges à travers les zéros.
:::

## Question 3 : Vérifier le paiement

::: methode
Le prix et la monnaie font la somme donnée.
:::

::: etape
$21{,}35+8{,}65=30$.
:::

::: resultat
On retrouve $30$ € : le calcul est juste.
:::

::: attention Erreur fréquente
Vérifier en refaisant la même soustraction.
:::

## Question 4 : Avec un stylo

::: methode
Ajouter le stylo, puis soustraire de $30$.
:::

::: etape
$21{,}35+1{,}65=23$ ; $30-23=7$.
:::

[IMAGE_4]

::: resultat
$23$ € dépensés ; $7$ € rendus.
:::

::: attention Erreur fréquente
Oublier les retenues et écrire un résultat à trois chiffres après la virgule.
:::

::: retenir
On aligne les virgules, on estime, et on vérifie par l'opération inverse.
:::
"""

ETAPES[4012] = r"""
## Question 1 : Estimer

::: methode
Remplacer par des nombres ronds.
:::

::: etape
$25\times12=300$.
:::

[IMAGE:tr4012_q1_corrige]

::: resultat
Environ $300$ cm.
:::

::: attention Erreur fréquente
Estimer avec $24\times10$ : l'estimation est trop éloignée.
:::

## Question 2 : Compter les dixièmes

::: methode
Compter en millimètres, dixièmes de centimètre.
:::

::: etape
$126\times24=3\,024$ mm, soit $302{,}4$ cm.
:::

[IMAGE_2]

::: resultat
$302{,}4$ cm.
:::

::: attention Erreur fréquente
Répondre $3\,024$ cm en oubliant de revenir aux centimètres.
:::

## Question 3 : Cent pièces puis trois pièces

::: methode
$103=100+3$.
:::

::: etape
$4{,}08\times100=408$ ; $4{,}08\times3=12{,}24$ ; $408+12{,}24=420{,}24$.
:::

::: resultat
$420{,}24$ cm.
:::

::: attention Erreur fréquente
Oublier les trois dernières pièces.
:::

## Question 4 : Dix et cent rubans

::: methode
Les chiffres avancent d'un ou de deux rangs.
:::

::: etape
$12{,}6\times10=126$ ; $12{,}6\times100=1\,260$.
:::

[IMAGE_3]

::: resultat
$126$ cm ; $1\,260$ cm.
:::

::: attention Erreur fréquente
Ajouter un zéro au bout de $12{,}6$ : la valeur ne change pas.
:::

::: retenir
On calcule dans une petite unité, puis on revient à l'unité de départ.
:::
"""

ETAPES[4023] = r"""
## Question 1 : Partager quatorze unités et quatre-vingt-deux centièmes

::: methode
Partager rang par rang ; la virgule au passage des dixièmes.
:::

::: etape
$14$ unités : $2$, reste $2$ ; $28$ dixièmes : $4$, reste $4$ ; $42$ centièmes : $7$.
:::

[IMAGE_2]

::: resultat
$2{,}47$ ; contrôle : $2{,}47\times6=14{,}82$.
:::

::: attention Erreur fréquente
Oublier la virgule au quotient.
:::

## Question 2 : Continuer au centième

::: methode
Ajouter un zéro pour continuer.
:::

::: etape
$8{,}7=8{,}70$ ; contrôle : $1{,}45\times6=8{,}7$.
:::

[IMAGE_3]

::: resultat
$1{,}45$.
:::

::: attention Erreur fréquente
S'arrêter avec un reste : on écrit un zéro et on continue.
:::

## Question 3 : Un quotient plus petit que un

::: methode
Aucune unité à partager : le quotient commence par $0$.
:::

::: etape
$0$ unité : $0$ ; $8$ dixièmes : $1$, reste $1$ ; $14$ centièmes : $2$.
:::

[IMAGE_4]

::: resultat
$0{,}12$ ; contrôle : $0{,}12\times7=0{,}84$.
:::

::: attention À vérifier
Le quotient est plus petit que $1$ : il commence par $0$.
:::

## Question 4 : Une quatrième division

::: methode
Même méthode.
:::

::: etape
$9$ unités : $1$, reste $4$ ; $45$ dixièmes : $9$.
:::

[IMAGE_5]

::: resultat
$1{,}9$ ; contrôle : $1{,}9\times5=9{,}5$.
:::

::: attention Erreur fréquente
Écrire $1{,}09$.
:::

::: retenir
On continue jusqu'au reste nul et on contrôle par une multiplication.
:::
"""

ETAPES[4020] = r"""
## Question 1 : Multiplier

::: methode
Par $10$, $100$, $1\,000$ : un, deux, trois rangs vers la gauche.
:::

::: etape
$0{,}407\times10=4{,}07$ ; $0{,}407\times100=40{,}7$ ; $0{,}407\times1\,000=407$.
:::

[IMAGE_2]

::: resultat
$4{,}07$ ; $40{,}7$ ; $407$. Le $4$ passe aux unités, aux dizaines, aux centaines.
:::

::: attention Erreur fréquente
Ajouter des zéros à droite d'un nombre décimal.
:::

## Question 2 : Diviser

::: methode
Diviser : les chiffres reculent vers la droite.
:::

::: etape
$63\div10=6{,}3$ ; $63\div100=0{,}63$ ; $63\div1\,000=0{,}063$ ; $5{,}2\div100=0{,}052$.
:::

[IMAGE:cours_rangs_div]

::: resultat
$6{,}3$ ; $0{,}63$ ; $0{,}063$ ; $0{,}052$.
:::

::: attention Erreur fréquente
Oublier les zéros de position pour la division par $1\,000$.
:::

## Question 3 : Corriger le changement de valeur

::: methode
Suivre la valeur du chiffre $4$.
:::

::: etape
Le $4$ vaut $4$ centièmes ; multiplié par $100$, il vaut $4$ unités : $3{,}04\times100=304$.
:::

::: resultat
$304$ ; Noé n'a décalé les chiffres que d'un rang.
:::

::: attention Erreur fréquente
Décaler d'un rang au lieu de deux.
:::

## Question 4 : Retrouver le multiplicateur

::: methode
Compter les rangs.
:::

::: etape
De $2{,}5$ à $250$ : deux rangs ; de $47$ à $0{,}47$ : deux rangs.
:::

[IMAGE_3]

::: resultat
$100$ ; $100$.
:::

::: attention Erreur fréquente
Répondre $10$.
:::

::: retenir
Avec $10$, $100$, $1\,000$, ce sont les chiffres qui changent de rang.
:::
"""

ETAPES[4018] = r"""
## Question 1 : Additionner des dixièmes

::: methode
Compter en dixièmes.
:::

::: etape
$27+37=64$ dixièmes ; $86+78=164$ dixièmes.
:::

[IMAGE:tr4018_q1_corrige]

::: resultat
$6{,}4$ ; $16{,}4$.
:::

::: attention Erreur fréquente
Écrire $5{,}14$ en collant les dixièmes.
:::

## Question 2 : Agir sans échange

::: methode
Repérer le rang qui change.
:::

::: etape
$0{,}03$ : $3$ centièmes ; $0{,}003$ : $3$ millièmes.
:::

::: resultat
$4{,}482$ ; $0{,}454$.
:::

::: attention Erreur fréquente
Ajouter les $3$ centièmes aux millièmes.
:::

## Question 3 : Échanger des millièmes

::: methode
Dix millièmes font un centième.
:::

::: etape
$7+7=14$ millièmes : on écrit $4$ et on échange $10$ millièmes contre un centième.
:::

[IMAGE:tr4018_q3_corrige]

::: resultat
$0{,}464$.
:::

::: attention Erreur fréquente
Écrire $0{,}4514$.
:::

## Question 4 : Ajouter ou retirer des unités

::: methode
Seules les unités changent.
:::

::: etape
$13+2=15$ ; $13-3=10$.
:::

[IMAGE_1]

::: resultat
$15{,}625$ ; $10{,}625$.
:::

::: attention Erreur fréquente
Ajouter $2$ aux millièmes.
:::

::: retenir
Chaque rang avec son rang ; dix d'un rang font un du rang à gauche.
:::
"""

ETAPES[4022] = r"""
## Question 1 : Choisir une petite unité

::: methode
Compter en centièmes ou en dixièmes.
:::

::: etape
$635$ centièmes doublés : $1\,270$ centièmes. $136$ dixièmes partagés en deux : $68$ dixièmes.
:::

[IMAGE:tr4022_q1_corrige]

::: resultat
$12{,}7$ ; $6{,}8$.
:::

::: attention Erreur fréquente
Doubler seulement la partie entière : $12{,}35$.
:::

## Question 2 : Les huit moitiés d'impairs

::: methode
Partager le nombre pair d'avant, puis ajouter $0{,}5$.
:::

::: etape
$13=12+1$ : $6+0{,}5=6{,}5$ ; contrôle : $6{,}5\times2=13$.
:::

::: resultat
$0{,}5$ ; $1{,}5$ ; $2{,}5$ ; $3{,}5$ ; $4{,}5$ ; $5{,}5$ ; $6{,}5$ ; $7{,}5$.
:::

::: attention Erreur fréquente
Donner $6$ pour la moitié de $13$.
:::

## Question 3 : Prendre deux ou trois fois la moitié

::: methode
Deux ou trois moitiés successives.
:::

::: etape
$140\div2=70$ ; $70\div2=35$. $260\div2=130$ ; $130\div2=65$ ; $65\div2=32{,}5$.
:::

[IMAGE_1]

::: resultat
$35$ ; $32{,}5$.
:::

::: attention À vérifier
La dernière moitié peut être décimale : $32{,}5$.
:::

## Question 4 : Multiplier par cinq

::: methode
Multiplier par $10$, puis prendre la moitié.
:::

::: etape
$3{,}6\times10=36$ ; $36\div2=18$.
:::

[IMAGE_2]

::: resultat
$18$.
:::

::: attention Erreur fréquente
Multiplier par $10$ et oublier la moitié.
:::

::: retenir
Doubles et moitiés : une petite unité, ou des moitiés successives.
:::
"""

ETAPES[4026] = r"""
## Question 1 : Cinq bobines

::: methode
Multiplier par $10$, puis prendre la moitié.
:::

::: etape
$6{,}8\times10=68$ ; $68\div2=34$.
:::

[IMAGE:tr4026_q1_corrige]

::: resultat
$34$ m de fil.
:::

::: attention Erreur fréquente
Additionner les bobines en oubliant une.
:::

## Question 2 : Cinquante attaches

::: methode
Multiplier par $100$, puis prendre la moitié.
:::

::: etape
$1{,}24\times100=124$ ; $124\div2=62$.
:::

[IMAGE:tr4026_q2_corrige]

::: resultat
$62$ €.
:::

::: attention Erreur fréquente
Calculer $1{,}24\times5$ au lieu de $1{,}24\times50$.
:::

## Question 3 : Décider avec deux contraintes

::: methode
Comparer chaque besoin.
:::

::: etape
$34-33=1$ m en plus ; $62-60=2$ € qui manquent.
:::

[IMAGE_2]

::: resultat
Le fil suffit, avec $1$ m de plus ; le budget manque de $2$ €.
:::

::: attention Erreur fréquente
Conclure à partir d'une seule contrainte.
:::

## Question 4 : Le nombre maximum d'attaches

::: methode
Combien de fois $1{,}24$ € dans $60$ € ?
:::

::: etape
$1{,}24\times48=59{,}52$ ; $1{,}24\times49=60{,}76$.
:::

[IMAGE_3]

::: resultat
$48$ attaches.
:::

::: attention Erreur fréquente
Arrondir à $49$ : on dépasserait $60$ €.
:::

::: retenir
Deux contraintes : on vérifie chacune.
:::
"""

ETAPES[4025] = r"""
## Question 1 : Après la livraison

::: methode
Aligner les virgules.
:::

::: etape
$3{,}75+2{,}60=6{,}35$.
:::

[IMAGE:tr4025_q1_corrige]

::: resultat
$6{,}35$ kg.
:::

::: attention Erreur fréquente
Placer $2{,}6$ sous les centièmes.
:::

## Question 2 : Après le premier semis

::: methode
Retirer le semis.
:::

::: etape
$6{,}35-1{,}85=4{,}5$.
:::

::: resultat
$4{,}5$ kg.
:::

::: attention Erreur fréquente
Retirer le semis du stock initial $3{,}75$ kg.
:::

## Question 3 : Préparer le prochain semis

::: methode
Comparer au besoin, puis compléter.
:::

::: etape
$4{,}5<4{,}8$ ; $4{,}8-4{,}5=0{,}3$ ; contrôle : $4{,}5+0{,}3=4{,}8$.
:::

[IMAGE_2]

::: resultat
Non : il faut ajouter $0{,}3$ kg.
:::

::: attention À vérifier
Le complément se vérifie par une addition.
:::

## Question 4 : Après le prochain semis

::: methode
Ajouter la livraison, puis retirer le semis.
:::

::: etape
$4{,}5+1{,}5=6$ ; $6-4{,}8=1{,}2$.
:::

[IMAGE_3]

::: resultat
$1{,}2$ kg.
:::

::: attention Erreur fréquente
Ajouter seulement le complément de $0{,}3$ kg.
:::

::: retenir
Un stock qui change : on suit chaque étape et on vérifie.
:::
"""

ETAPES[4029] = r"""
## Question 1 : Partager le rouleau

::: methode
Diviser par $6$ ; la virgule au passage des dixièmes.
:::

::: etape
$64{,}8\div6=10{,}8$ ; contrôle : $10{,}8\times6=64{,}8$.
:::

[IMAGE_2]

::: resultat
$10{,}8$ m.
:::

::: attention Erreur fréquente
Oublier le zéro des unités : $1{,}8$.
:::

## Question 2 : Retirer une chute

::: methode
Retirer la chute, virgules alignées.
:::

::: etape
$10{,}80-1{,}25=9{,}55$.
:::

::: resultat
$9{,}55$ m.
:::

::: attention Erreur fréquente
Aligner $1{,}25$ sous $10{,}8$ sans compléter par un zéro.
:::

## Question 3 : Contrôler l'ensemble du rouleau

::: methode
Six longueurs utiles et six chutes.
:::

::: etape
$9{,}55\times6=57{,}3$ ; $1{,}25\times6=7{,}5$ ; $57{,}3+7{,}5=64{,}8$.
:::

[IMAGE_3]

[IMAGE_4]

::: resultat
$57{,}3$ m utiles ; $7{,}5$ m de chutes ; $64{,}8$ m au total.
:::

::: attention Erreur fréquente
Ne compter qu'une seule chute.
:::

## Question 4 : Huit morceaux

::: methode
Diviser par $8$.
:::

::: etape
$64{,}8\div8=8{,}1$.
:::

[IMAGE_5]

::: resultat
$8{,}1$ m.
:::

::: attention Erreur fréquente
Écrire $8{,}01$.
:::

::: retenir
Partager, retirer, puis vérifier en réunissant tout.
:::
"""

ETAPES[4031] = r"""
## Question 1 : Estimer les achats

::: methode
Arrondir les prix.
:::

::: etape
$6\times3{,}5=21$ ; $4\times9=36$ ; $21+36=57$.
:::

::: resultat
Environ $57$ €.
:::

::: attention Erreur fréquente
Estimer avec un seul article de chaque sorte.
:::

## Question 2 : Calculer les prix exacts

::: methode
Multiplier dans une petite unité, le centime.
:::

::: etape
$345\times6=2\,070$ centimes ; $875\times4=3\,500$ centimes.
:::

[IMAGE:tr4031_q2_corrige]

::: resultat
$20{,}70$ € ; $35$ €.
:::

::: attention À vérifier
On revient en euros : $2\,070$ centimes font $20{,}70$ €.
:::

## Question 3 : Réunir les achats

::: methode
Additionner, puis comparer à l'estimation.
:::

::: etape
$20{,}70+35=55{,}70$, proche de $57$.
:::

::: resultat
$55{,}70$ €.
:::

::: attention Erreur fréquente
Oublier les kits.
:::

## Question 4 : La monnaie rendue

::: methode
La monnaie : payé moins dépensé.
:::

::: etape
$60-55{,}70=4{,}30$ ; contrôle : $55{,}70+4{,}30=60$.
:::

[IMAGE_2]

::: resultat
$4{,}30$ €.
:::

::: attention Erreur fréquente
Oublier l'échange et trouver $5{,}30$ €.
:::

::: retenir
Estimer, calculer exactement, puis vérifier la monnaie.
:::
"""

ALT = {
    "cours_estimer": "12,75 + 8,6 : estimation 13 + 9 = 22, résultat exact 21,35.",
    "cours_rangs_div": "63 divisé par 10, 100, 1 000 dans le tableau : 6,3 ; 0,63 ; 0,063.",
    "cours_fois5": "2,4 × 10 = 24, puis la moitié : 12.",
    "cours_mul_dixiemes": "12,6 cm = 126 mm ; 126 × 24 = 3 024 mm = 302,4 cm.",
    "299_cours_rangs": "Tableau de numération : 3,04 multiplié par 100 donne 304.",
    "299_cours_moities": "140 divisé par 4 : la moitié de la moitié, 35.",
    "tr4018_enonce": "Tableau de numération avec 2,7 ; 8,6 ; 4,452 ; 0,457 et 13,625.",
    "tr4022_enonce": "140, puis deux moitiés successives à trouver.",
    "tr4012_q1_corrige": "Estimation : 25 rubans de 12 cm, 300 cm.",
    "tr4018_q1_corrige": "Graduation : de 2,7, un saut de 3 jusqu'à 5,7, puis 0,7 jusqu'à 6,4.",
    "tr4018_q3_corrige": "0,457 + 0,007 dans le tableau : 14 millièmes, un centième échangé, 0,464.",
    "tr4022_q1_corrige": "Double de 6,35 : 1 270 centièmes = 12,7 ; moitié de 13,6 : 68 dixièmes = 6,8.",
    "tr4026_q1_corrige": "6,8 × 10 = 68, puis la moitié : 34 m de fil.",
    "tr4026_q2_corrige": "1,24 × 100 = 124, puis la moitié : 62 €.",
    "tr4031_q2_corrige": "6 × 3,45 = 20,70 € ; 4 × 8,75 = 35 € ; total 55,70 €.",
    "tr4025_q1_corrige": "Addition posée 3,75 + 2,60 = 6,35 avec une retenue.",
}
