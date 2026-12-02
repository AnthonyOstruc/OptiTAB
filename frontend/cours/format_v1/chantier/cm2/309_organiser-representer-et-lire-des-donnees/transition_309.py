# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 309 (CM2, 01/12) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). Le CM2 avait déjà 10 exercices : aucun retrait.
# verif_309_origine : au moins 60 égalités extraites et recalculées (cours, fiche, exercices), graphiques recalculés,
# une méthode et un résultat par question, « À retenir » par exercice, correspondance des images.
# Pas de \frac dans les textes : le contrôle d'origine refuse « rac{ » (commande tronquée).
SAUVEGARDE = "avant_transition_20261130"

ENONCE = {}

ETAPES = {}

ETAPES[4226] = r"""
## Question 1 : Une collecte claire

::: methode
Une question précise, la même pour tous.
:::

::: etape
« Comment es-tu venu à l'école ce matin ? » ; une seule réponse par élève, chacune notée une fois.
:::

::: resultat
Question précise ; même question pour tous, une réponse par personne.
:::

::: attention Erreur fréquente
Demander « Comment viens-tu ? » : la réponse change selon les jours.
:::

## Question 2 : Compter chaque catégorie

::: methode
Un bâton par réponse, puis vérifier le total.
:::

::: etape
Pied $5$, vélo $4$, bus $3$ : $5+4+3=12$.
:::

[IMAGE_2]

::: resultat
$5$, $4$ et $3$ ; total $12$.
:::

::: attention Erreur fréquente
Oublier une réponse : le total ne fait plus $12$.
:::

## Question 3 : Plus de la moitié ?

::: methode
Comparer l'effectif à la moitié du total.
:::

::: etape
$12\div2=6$ ; pied : $5$, moins que $6$.
:::

[IMAGE:tr4226_q3_corrige]

::: resultat
Le pied ; non, pas plus de la moitié.
:::

::: attention Erreur fréquente
Confondre « le plus choisi » et « plus de la moitié ».
:::

## Question 4 : Mettre à jour

::: methode
Ajouter les nouvelles réponses à leur catégorie et au total.
:::

::: etape
Bus : $3+3=6$ ; total : $12+3=15$.
:::

[IMAGE_3]

::: resultat
Le bus, avec $6$ ; total $15$.
:::

::: attention Erreur fréquente
Garder le total de $12$.
:::

::: retenir À retenir
Effectifs : compter chaque catégorie, puis vérifier que leur somme donne le nombre de réponses.
:::
"""

ETAPES[4222] = r"""
## Question 1 : Lire une case

::: methode
Croiser la ligne et la colonne.
:::

::: etape
Ligne CM2 B, colonne Forêt : $15$.
:::

::: resultat
$15$ élèves.
:::

::: attention Erreur fréquente
Lire la ligne CM2 A.
:::

## Question 2 : Une colonne

::: methode
Additionner la colonne Musée.
:::

::: etape
$14+9=23$.
:::

[IMAGE:tr4222_q2_corrige]

::: resultat
$23$ élèves.
:::

::: attention Erreur fréquente
Additionner une ligne au lieu de la colonne.
:::

## Question 3 : Le total, deux fois

::: methode
Par lignes, puis par colonnes.
:::

::: etape
$14+10=24$ et $9+15=24$ : $24+24=48$. Colonnes : $23+25=48$.
:::

[IMAGE_2]

::: resultat
$48$ élèves, vérifiés deux fois.
:::

::: attention Erreur fréquente
Compter deux fois une case.
:::

## Question 4 : La moitié

::: methode
Comparer la forêt à la moitié de chaque classe.
:::

::: etape
$24\div2=12$ ; CM2 A : $10$ ; CM2 B : $15$.
:::

[IMAGE_3]

::: resultat
En CM2 B ($15$ sur $24$).
:::

::: attention Erreur fréquente
Comparer à la moitié des $48$ élèves.
:::

::: retenir À retenir
Une case croise une ligne et une colonne ; un total se vérifie par lignes et par colonnes.
:::
"""

ETAPES[4223] = r"""
## Question 1 : Lire deux hauteurs

::: methode
Une graduation vaut $5$ : compter les graduations.
:::

::: etape
Mardi : $5\times5=25$. Jeudi : $7\times5=35$.
:::

[IMAGE:tr4223_q1_corrige]

::: resultat
Mardi $25$, jeudi $35$ prêts.
:::

::: attention Erreur fréquente
Compter $5$ et $7$ prêts.
:::

## Question 2 : Le total

::: methode
Additionner les quatre barres.
:::

::: etape
$15+25+20+35=95$.
:::

::: resultat
$95$ prêts.
:::

::: attention Erreur fréquente
Oublier un jour.
:::

## Question 3 : Comparer

::: methode
Chercher la plus haute barre, puis l'écart.
:::

::: etape
Jeudi $35$ ; lundi $15$ : $35-15=20$.
:::

[IMAGE_2]

::: resultat
Jeudi, $20$ prêts de plus que lundi.
:::

::: attention Erreur fréquente
Additionner au lieu de soustraire.
:::

## Question 4 : Une barre de plus

::: methode
Diviser par le pas, puis ajouter au total.
:::

::: etape
$30\div5=6$ graduations ; $95+30=125$.
:::

[IMAGE_3]

::: resultat
Jusqu'à $30$ ; total $125$ prêts.
:::

::: attention Erreur fréquente
Monter la barre jusqu'à la $30^e$ graduation.
:::

::: retenir À retenir
Lire un graphique : repérer le pas de la graduation avant de lire les hauteurs.
:::
"""

ETAPES[4230] = r"""
## Question 1 : Préparer le diagramme

::: methode
Titre, axes nommés, graduation suffisante.
:::

::: etape
« Animal préféré » ; animaux en bas, élèves à gauche ; jusqu'à $8$ au moins.
:::

::: resultat
Titre et axes nommés ; graduer jusqu'à $8$.
:::

::: attention Erreur fréquente
Oublier le nom des axes.
:::

## Question 2 : Les hauteurs

::: methode
Pas de $2$ : diviser chaque effectif par $2$.
:::

::: etape
$8\div2=4$ ; $6\div2=3$ ; $4\div2=2$ ; $2\div2=1$ intervalles.
:::

[IMAGE_2]

::: resultat
Chat $8$, chien $6$, lapin $4$, oiseau $2$.
:::

::: attention Erreur fréquente
Monter le chat à la $8^e$ graduation.
:::

## Question 3 : Vérifier

::: methode
Total, puis moitié.
:::

::: etape
$8+6+4+2=20$ ; $20\div2=10$ ; $8$ est moins que $10$.
:::

[IMAGE:tr4230_q3_corrige]

::: resultat
Total $20$ ; non, pas plus de la moitié.
:::

::: attention Erreur fréquente
Conclure « oui » parce que le chat est en tête.
:::

## Question 4 : Chat et oiseau

::: methode
Écart : soustraire ; rapport : diviser.
:::

::: etape
$8-2=6$ ; $8\div2=4$.
:::

[IMAGE_3]

::: resultat
$6$ de plus ; $4$ fois plus.
:::

::: attention Erreur fréquente
Confondre « $6$ de plus » et « $6$ fois plus ».
:::

::: retenir À retenir
Barres : même largeur, origine à $0$, hauteur selon le pas de la graduation.
:::
"""

ETAPES[4231] = r"""
## Question 1 : Placer les points

::: methode
Un point par couple semaine et hauteur.
:::

::: etape
A : ronds ; B : carrés ; relier chaque plante dans l'ordre des semaines.
:::

[IMAGE_2]

::: resultat
Deux séries placées, avec la légende.
:::

::: attention Erreur fréquente
Relier un point de A à un point de B.
:::

## Question 2 : Hauteur et croissance

::: methode
Comparer en semaine $3$, puis du début à la fin.
:::

::: etape
$14-12=2$ ; A : $18-6=12$ ; B : $16-8=8$.
:::

::: resultat
B de $2$ cm ; A a le plus grandi ($12$ cm).
:::

::: attention Erreur fréquente
Confondre la plus haute et celle qui a le plus grandi.
:::

## Question 3 : Les accroissements de B

::: methode
Calculer chaque écart d'une semaine à l'autre.
:::

::: etape
$8-8=0$ ; $14-8=6$ ; $16-14=2$.
:::

[IMAGE:tr4231_q3_corrige]

::: resultat
Entre les semaines $2$ et $3$ ; non, pas sans relevé.
:::

::: attention Erreur fréquente
Lire une hauteur sur le trait entre deux points.
:::

## Question 4 : Semaine par semaine

::: methode
Comparer A et B à chaque semaine.
:::

::: etape
Semaine $2$ : $10$ contre $8$ ; semaine $4$ : $18$ contre $16$.
:::

[IMAGE_3]

::: resultat
Deux semaines : la $2$ et la $4$.
:::

::: attention Erreur fréquente
Compter la semaine $1$ : là, B est plus haute.
:::

::: retenir À retenir
Un point associe une date et une mesure ; une courbe montre une évolution.
:::
"""

ETAPES[4232] = r"""
## Question 1 : Les parts

::: methode
Lire la légende et la taille de chaque secteur.
:::

::: etape
Marche : une moitié ; vélo : un quart ; bus et voiture : un huitième chacun.
:::

::: resultat
Moitié, quart, huitième, huitième : tout le disque.
:::

::: attention Erreur fréquente
Penser que le disque représente un seul élève.
:::

## Question 2 : Les effectifs

::: methode
Partager le total de $40$.
:::

::: etape
$40\div2=20$ ; $40\div4=10$ ; $40\div8=5$ ; $20+10+5+5=40$.
:::

[IMAGE_2]

::: resultat
$20$, $10$, $5$ et $5$ élèves.
:::

::: attention Erreur fréquente
Prendre le quart pour $4$ élèves.
:::

## Question 3 : Réunir deux parts

::: methode
Additionner les deux huitièmes.
:::

::: etape
$5+5=10$ ; ailleurs, sans le total, impossible.
:::

[IMAGE:tr4232_q3_corrige]

::: resultat
$10$ élèves ; il faut le total de l'autre école.
:::

::: attention Erreur fréquente
Croire que les mêmes parts donnent les mêmes effectifs.
:::

## Question 4 : Un autre total

::: methode
Mêmes parts, nouveau total.
:::

::: etape
$80\div2=40$ ; $80\div4=20$.
:::

[IMAGE_3]

::: resultat
$40$ à pied ; $20$ à vélo.
:::

::: attention Erreur fréquente
Garder $20$ et $10$.
:::

::: retenir À retenir
Un disque montre des parts ; il faut le total pour trouver les effectifs.
:::
"""

ETAPES[4236] = r"""
## Question 1 : Les cases manquantes

::: methode
Total de ligne moins la case connue.
:::

::: etape
Pains : $313-145=168$. Goûters : $184-96=88$.
:::

[IMAGE_2]

::: resultat
$168$ pains mardi ; $88$ goûters lundi.
:::

::: attention Erreur fréquente
Additionner le total et la case.
:::

## Question 2 : Pains et goûters

::: methode
Comparer les deux totaux de ligne.
:::

::: etape
$313-184=129$.
:::

::: resultat
$129$ pains de plus.
:::

::: attention Erreur fréquente
Comparer seulement le lundi.
:::

## Question 3 : Le mardi

::: methode
Additionner la colonne, puis vérifier autrement.
:::

::: etape
$168+96=264$ ; lundi $145+88=233$ ; $497-233=264$.
:::

[IMAGE:tr4236_q3_corrige]

::: resultat
$264$ produits, vérifiés.
:::

::: attention Erreur fréquente
Parler de personnes : on compte des produits.
:::

## Question 4 : Les deux jours

::: methode
Comparer les totaux des jours.
:::

::: etape
$264-233=31$.
:::

[IMAGE_3]

::: resultat
Mardi, $31$ produits de plus.
:::

::: attention Erreur fréquente
Répondre lundi parce qu'il y a plus de pains.
:::

::: retenir À retenir
Une case manquante se trouve à partir d'un total ; on vérifie par un second calcul.
:::
"""

ETAPES[4238] = r"""
## Question 1 : Croiser les deux documents

::: methode
Chercher le même mois dans les deux graphiques.
:::

::: etape
Juillet : la plus haute température et la plus faible pluie.
:::

::: resultat
Juillet : $24$ °C et $20$ mm.
:::

::: attention Erreur fréquente
Oublier les unités.
:::

## Question 2 : Les écarts

::: methode
Comparer des mesures de même nature.
:::

::: etape
$24-16=8$ °C ; $50-20=30$ mm.
:::

[IMAGE_3]

[IMAGE_4]

::: resultat
$8$ °C et $30$ mm d'écart.
:::

::: attention Erreur fréquente
Soustraire des degrés et des millimètres.
:::

## Question 3 : Le seuil du jardin

::: methode
Additionner juillet et août, comparer à $80$.
:::

::: etape
$20+40=60$ ; $80-60=20$.
:::

[IMAGE:tr4238_q3_corrige]

::: resultat
$60$ mm : seuil non atteint, il manque $20$ mm.
:::

::: attention Erreur fréquente
Prendre seulement le mois d'août.
:::

## Question 4 : De mai à août

::: methode
Additionner les quatre barres.
:::

::: etape
$50+30+20+40=140$.
:::

[IMAGE_5]

::: resultat
$140$ mm.
:::

::: attention Erreur fréquente
Additionner aussi les températures.
:::

::: retenir À retenir
Croiser deux graphiques : même mois, et chaque mesure avec son unité.
:::
"""

ETAPES[4241] = r"""
## Question 1 : Les vraies valeurs

::: methode
Lire les graduations, pas les hauteurs dessinées.
:::

::: etape
A $60$, B $70$ : $70-60=10$.
:::

::: resultat
$60$ et $70$ ; écart de $10$.
:::

::: attention Erreur fréquente
Lire $10$ et $20$, les hauteurs au-dessus de $50$.
:::

## Question 2 : Le tronquage

::: methode
Regarder ce que l'axe cache sous $50$.
:::

::: etape
$60-50=10$ et $70-50=20$ : seules ces parties sont dessinées.
:::

[IMAGE:tr4241_q2_corrige]

::: resultat
Seules les parties au-dessus de $50$ doublent ; pas les ventes.
:::

::: attention Erreur fréquente
Croire Samir sans lire l'axe.
:::

## Question 3 : Un diagramme honnête

::: methode
Origine à $0$, pas de $10$.
:::

::: etape
Barres à $60$ et $70$ ; le double de $60$ : $2\times60=120$.
:::

[IMAGE_2]

::: resultat
Origine $0$ ; un vrai double serait $120$.
:::

::: attention Erreur fréquente
Garder l'origine à $50$.
:::

## Question 4 : Les graduations

::: methode
Diviser par le pas de $10$.
:::

::: etape
$60\div10=6$ ; $70\div10=7$.
:::

[IMAGE_3]

::: resultat
A : $6^e$ graduation ; B : $7^e$.
:::

::: attention Erreur fréquente
Compter la graduation $0$.
:::

::: retenir À retenir
Un axe qui ne part pas de $0$ trompe sur les hauteurs : on lit toujours les valeurs.
:::
"""

ETAPES[4240] = r"""
## Question 1 : Ce qui reste

::: methode
Départ moins empruntés, par catégorie.
:::

::: etape
$12-8=4$ ; $18-10=8$ ; $10-6=4$ ; $4+8+4=16$.
:::

::: resultat
$4$ BD, $8$ romans, $4$ documents ; total $16$.
:::

::: attention Erreur fréquente
Additionner départ et emprunts.
:::

## Question 2 : Les barres

::: methode
Pas de $2$, origine à $0$.
:::

::: etape
$4\div2=2$ ; $8\div2=4$ ; $4\div2=2$ intervalles.
:::

[IMAGE_2]

::: resultat
Barres à $4$, $8$ et $4$, titre et axes nommés.
:::

::: attention Erreur fréquente
Tracer les livres de départ.
:::

## Question 3 : La demande

::: methode
Vérifier catégorie par catégorie.
:::

::: etape
Romans : $8$ pour $6$, ça va. BD : $4$ pour $5$ : $5-4=1$ manque.
:::

[IMAGE:tr4240_q3_corrige]

::: resultat
Non : il manque $1$ BD, même si $6+5=11$ est moins que $16$.
:::

::: attention Erreur fréquente
Comparer seulement les totaux.
:::

## Question 4 : Les emprunts

::: methode
Additionner, puis vérifier par différence.
:::

::: etape
$8+10+6=24$ ; $12+18+10=40$ ; $40-16=24$.
:::

[IMAGE_3]

::: resultat
$24$ livres empruntés, vérifiés.
:::

::: attention Erreur fréquente
Confondre empruntés et restants.
:::

::: retenir À retenir
Un problème de données se vérifie catégorie par catégorie, puis par les totaux.
:::
"""

ALT = {
    "cours_enquete": "Compter avec des bâtons : pied 5, vélo 4, bus 3, total 12.",
    "cours_graduation": "Barre entre les graduations 20 et 30 : elle vaut 25, une graduation vaut 5.",
    "cours_moitie": "16 réponses dont 6 à pied : la moitié est 8, 6 est moins que la moitié.",
    "cours_axe_tronque": "Barres de 45 et 50 : avec un axe qui part de 40, l'une paraît deux fois plus haute ; depuis 0, elles sont proches.",
    "cours_quel_graphique": "Barres pour comparer des catégories, courbe pour une évolution, disque pour les parts d'un tout.",
    "cours_ecart": "Barres de lundi 15 et jeudi 35 : écart de 20.",
    "tr4226_q3_corrige": "12 réponses, 5 à pied : la moitié est 6, le pied n'a pas la moitié.",
    "tr4222_q2_corrige": "Colonne Musée surlignée : 14 + 9 = 23 élèves.",
    "tr4223_q1_corrige": "Barres des prêts : mardi 25 et jeudi 35, lus sur l'axe gradué de 5 en 5.",
    "tr4230_q3_corrige": "20 élèves, 8 pour le chat : la moitié est 10, le chat ne l'atteint pas.",
    "tr4231_q3_corrige": "Croissance de la plante B : 0, puis 6, puis 2 cm ; le plus entre les semaines 2 et 3.",
    "tr4232_q3_corrige": "Disque : bus et voiture, deux huitièmes, soit un quart, 10 élèves.",
    "tr4236_q3_corrige": "Bande de 497 produits : lundi 233 et mardi 264.",
    "tr4241_q2_corrige": "Barres de 60 et 70 depuis 0 : sous 50, la partie cachée ; au-dessus, 10 et 20.",
    "tr4240_q3_corrige": "Livres disponibles et demande : 4 BD pour 5 demandées, 8 romans pour 6.",
    "tr4238_q3_corrige": "Pluie de juillet 20 et août 40 : 60 mm, il manque 20 mm pour le seuil de 80.",
}
