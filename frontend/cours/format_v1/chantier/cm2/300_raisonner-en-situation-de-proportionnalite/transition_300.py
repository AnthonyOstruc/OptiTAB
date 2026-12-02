# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 300 (CM2, 01/12) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). Le CM2 avait déjà 10 exercices : aucun retrait.
# verif_300_origine : valeurs recalculées, une méthode et un résultat par question, aucun tableau ni vocabulaire de
# 6e (« coefficient », « produit en croix »), correspondance des images lue dans figures/correspondance.json.
SAUVEGARDE = "avant_transition_20261130"

ENONCE = {4032: "tr4032_enonce", 4039: "tr4039_enonce"}

ETAPES = {}

ETAPES[4032] = r"""
## Question 1 : Des carnets au même prix

::: methode
Nommer les deux grandeurs, puis la règle.
:::

::: etape
Nombre de carnets et prix total : chaque carnet coûte $2$ €.
:::

::: resultat
Oui : le prix total est proportionnel au nombre de carnets.
:::

::: attention Erreur fréquente
Répondre oui sans nommer les deux grandeurs.
:::

## Question 2 : L'âge et la taille

::: methode
Chercher un contre-exemple.
:::

::: etape
L'âge double, de $5$ à $10$ ans ; la taille passe de $1$ m à $1{,}40$ m, et non à $2$ m.
:::

[IMAGE:tr4032_q2_corrige]

::: resultat
Non : la taille n'est pas proportionnelle à l'âge.
:::

::: attention Erreur fréquente
Dire oui parce que les deux augmentent.
:::

## Question 3 : Une livraison avec frais fixes

::: methode
Tester deux quantités.
:::

::: etape
$1$ colis : $4+2=6$ € ; $2$ colis : $4+4=8$ €, et non $12$ €.
:::

[IMAGE:tr4032_q3_corrige]

::: resultat
Non, à cause des $4$ € fixes.
:::

::: attention Erreur fréquente
Oublier les frais fixes.
:::

## Question 4 : Les places de cinéma

::: methode
Le même prix pour chaque place.
:::

::: etape
$5\times8=40$.
:::

[IMAGE_1]

::: resultat
Oui ; $5$ places coûtent $40$ €.
:::

::: attention Erreur fréquente
Compter $8$ € une seule fois.
:::

::: retenir
Proportionnel : la même transformation sur les deux grandeurs. Un contre-exemple suffit pour dire non.
:::
"""

ETAPES[4033] = r"""
## Question 1 : Doubler les portions

::: methode
Doubler les deux grandeurs.
:::

::: etape
$4\times2=8$ personnes ; $180\times2=360$ g.
:::

[IMAGE:300_cours_tableau]

::: resultat
$360$ g.
:::

::: attention Erreur fréquente
Ajouter $4$ g parce qu'il y a $4$ personnes de plus.
:::

## Question 2 : Tripler les portions

::: methode
Tripler les deux grandeurs.
:::

::: etape
$180\times3=540$.
:::

[IMAGE:tr4033_q2_corrige]

::: resultat
$540$ g.
:::

::: attention Erreur fréquente
Ajouter $180$ g une seule fois.
:::

## Question 3 : Prendre la moitié

::: methode
Partager les deux grandeurs par $2$.
:::

::: etape
$180\div2=90$.
:::

[IMAGE_2]

::: resultat
$90$ g.
:::

::: attention Erreur fréquente
Partager seulement le nombre de personnes.
:::

## Question 4 : Combien de personnes ?

::: methode
Passer par une personne : $45$ g.
:::

::: etape
$180\div4=45$ ; $450\div45=10$.
:::

[IMAGE_3]

::: resultat
$10$ personnes.
:::

::: attention Erreur fréquente
S'arrêter à $450\div180$ sans finir le raisonnement.
:::

::: retenir
On multiplie ou on partage les deux grandeurs de la même façon.
:::
"""

ETAPES[4035] = r"""
## Question 1 : Assembler trois mètres et cinq mètres

::: methode
Réunir deux morceaux connus.
:::

::: etape
$3+5=8$ m ; $6+10=16$ €.
:::

[IMAGE:tr4035_q1_corrige]

::: resultat
$16$ €.
:::

::: attention Erreur fréquente
Multiplier $6$ € par $8$.
:::

## Question 2 : Composer treize mètres

::: methode
$13=3+5+5$.
:::

::: etape
$6+10+10=26$.
:::

[IMAGE_2]

::: resultat
$26$ €.
:::

::: attention Erreur fréquente
Oublier un des morceaux de $5$ m.
:::

## Question 3 : Le prix d'un mètre

::: methode
Partager les $3$ m en $3$.
:::

::: etape
$6\div3=2$.
:::

[IMAGE:tr4035_q3_corrige]

::: resultat
$2$ € le mètre.
:::

::: attention Erreur fréquente
Répondre $3$ € en lisant la longueur.
:::

## Question 4 : Une longueur pour $30$ euros

::: methode
Combien de fois $2$ € dans $30$ € ?
:::

::: etape
$30\div2=15$.
:::

[IMAGE_3]

::: resultat
$15$ m.
:::

::: attention Erreur fréquente
Diviser $30$ par $3$.
:::

::: retenir
Au même prix au mètre, on peut assembler ou partager des morceaux.
:::
"""

ETAPES[4036] = r"""
## Question 1 : Partager le lot en trois

::: methode
Passer par une seule plaque.
:::

::: etape
$21\div3=7$.
:::

[IMAGE:300_cours_unite]

::: resultat
$7$ mm ; une plaque se répète facilement.
:::

::: attention Erreur fréquente
Diviser $21$ par $5$.
:::

## Question 2 : Réunir cinq plaques

::: methode
Répéter cinq fois une plaque.
:::

::: etape
$7\times5=35$ ; contrôle : $7\times3=21$.
:::

[IMAGE_2]

::: resultat
$35$ mm.
:::

::: attention Erreur fréquente
Ajouter $2$ mm parce qu'il y a deux plaques de plus.
:::

## Question 3 : Dix plaques

::: methode
Répéter dix fois une plaque.
:::

::: etape
$7\times10=70$.
:::

[IMAGE:tr4036_q3_corrige]

::: resultat
$70$ mm.
:::

::: attention Erreur fréquente
Calculer $21\times10$ : ce serait trente plaques.
:::

## Question 4 : Une pile de $56$ mm

::: methode
Combien de fois $7$ mm dans $56$ mm ?
:::

::: etape
$56\div7=8$.
:::

[IMAGE_3]

::: resultat
$8$ plaques.
:::

::: attention Erreur fréquente
Diviser $56$ par $3$.
:::

::: retenir
Passer par une plaque, puis répéter.
:::
"""

ETAPES[4039] = r"""
## Question 1 : Examiner le doublement

::: methode
Tester le doublement.
:::

::: etape
$3\times2=6$ cahiers et $6\times2=12$ €.
:::

::: resultat
Compatible pour ces deux lots ; cela ne prouve rien pour les autres.
:::

::: attention Erreur fréquente
Conclure sur tous les tarifs après un seul test.
:::

## Question 2 : Tester le troisième lot

::: methode
Tester aussi le lot de neuf.
:::

::: etape
$3\times3=9$ cahiers, donc $6\times3=18$ € attendus ; or le lot coûte $17$ €.
:::

::: resultat
Non : le tarif affiché n'est pas proportionnel.
:::

::: attention Erreur fréquente
Ignorer le troisième lot.
:::

## Question 3 : Douze cahiers

::: methode
$12=3\times4$.
:::

::: etape
$6\times4=24$.
:::

[IMAGE:tr4039_q3_corrige]

::: resultat
$24$ €.
:::

::: attention Erreur fréquente
Partir du lot de neuf à $17$ €.
:::

## Question 4 : Le lot le plus avantageux

::: methode
Comparer à $2$ € par cahier.
:::

::: etape
Lot de neuf : $17$ € au lieu de $18$ €, soit $1$ € de moins.
:::

[IMAGE_1]

::: resultat
Le lot de $9$ cahiers.
:::

::: attention Erreur fréquente
Choisir le lot le moins cher sans regarder le nombre de cahiers.
:::

::: retenir
Un test réussi ne suffit pas ; un contre-exemple suffit.
:::
"""

ETAPES[4042] = r"""
## Question 1 : Trouver un petit lot

::: methode
$160=40\times4$ : partager en $4$.
:::

::: etape
$24\div4=6$.
:::

[IMAGE:tr4042_q1_corrige]

::: resultat
$6$ mm.
:::

::: attention Erreur fréquente
Partager seulement le nombre de feuilles.
:::

## Question 2 : La méthode de Lina

::: methode
Cinq lots de $40$ feuilles.
:::

::: etape
$6\times5=30$.
:::

[IMAGE:tr4042_q2_corrige]

::: resultat
$30$ mm.
:::

::: attention Erreur fréquente
Calculer $24\times5$.
:::

## Question 3 : La méthode de Samir et le choix

::: methode
$200=160+40$.
:::

::: etape
$24+6=30$.
:::

[IMAGE_2]

::: resultat
$30$ mm : les deux chemins donnent le même résultat.
:::

::: attention Erreur fréquente
Croire qu'un seul des deux chemins est juste.
:::

## Question 4 : Vingt feuilles

::: methode
La moitié de $40$ feuilles.
:::

::: etape
$6\div2=3$.
:::

[IMAGE_3]

::: resultat
$3$ mm.
:::

::: attention Erreur fréquente
Retirer $20$ à l'épaisseur : on partage, on ne retire pas.
:::

::: retenir
Plusieurs chemins sont justes : on choisit le plus commode.
:::
"""

ETAPES[4048] = r"""
## Question 1 : Trouver le prix des carnets

::: methode
Passer par deux carnets.
:::

::: etape
$15\div3=5$ € pour $2$ carnets ; $5\times5=25$ € pour $10$ carnets.
:::

[IMAGE:tr4048_q1_corrige]

::: resultat
$25$ € pour $10$ carnets.
:::

::: attention Erreur fréquente
Mélanger les frais de livraison au prix des carnets.
:::

## Question 2 : Ajouter les frais et contrôler le budget

::: methode
Ajouter les frais fixes, puis comparer au budget.
:::

::: etape
$25+4=29$ ; $30-29=1$.
:::

[IMAGE_2]

::: resultat
$29$ € ; il reste $1$ €.
:::

::: attention Erreur fréquente
Multiplier les frais de livraison par $10$.
:::

## Question 3 : Distinguer les deux situations

::: methode
Tester le doublement.
:::

::: etape
Carnets seuls : $12{,}50$ € pour $5$, $25$ € pour $10$. Avec livraison : $16{,}50$ € pour $5$, mais $29$ € pour $10$, et non $33$ €.
:::

::: resultat
Carnets seuls : oui. Avec livraison : non.
:::

::: attention Erreur fréquente
Oublier que les frais fixes ne doublent pas.
:::

## Question 4 : Le maximum de carnets

::: methode
Retirer la livraison, puis compter les carnets.
:::

::: etape
$30-4=26$ ; $10$ carnets : $25$ € ; $11$ carnets : $27{,}50$ €, trop cher.
:::

[IMAGE_3]

::: resultat
$10$ carnets.
:::

::: attention Erreur fréquente
Oublier la livraison et annoncer $12$ carnets.
:::

::: retenir
Des frais fixes rendent le total non proportionnel.
:::
"""

ETAPES[4045] = r"""
## Question 1 : Prévoir quinze portions

::: methode
Passer par $3$ personnes.
:::

::: etape
$240\div2=120$ g pour $3$ personnes ; $120\times5=600$ g.
:::

[IMAGE:tr4045_q1_corrige]

::: resultat
$600$ g.
:::

::: attention Erreur fréquente
Ajouter des grammes au lieu de multiplier.
:::

## Question 2 : Calculer le stock restant

::: methode
Le stock moins le repas.
:::

::: etape
$840-600=240$.
:::

::: resultat
$240$ g.
:::

::: attention Erreur fréquente
Retirer $240$ g au lieu de $600$ g.
:::

## Question 3 : Revenir aux personnes

::: methode
$240$ g, c'est la portion de $6$ personnes.
:::

::: etape
$6$ personnes de plus ; $15+6=21$.
:::

[IMAGE_2]

::: resultat
$6$ personnes de plus, $21$ en tout.
:::

::: attention Erreur fréquente
Oublier d'ajouter les $15$ premières personnes.
:::

## Question 4 : Trente personnes

::: methode
$30=6\times5$.
:::

::: etape
$240\times5=1\,200$ ; $1\,200>840$.
:::

[IMAGE_3]

::: resultat
$1\,200$ g : le stock ne suffit pas.
:::

::: attention Erreur fréquente
Oublier de comparer au stock.
:::

::: retenir
On passe par un petit groupe commode, puis on compare au stock.
:::
"""

ETAPES[4051] = r"""
## Question 1 : Avant la pause

::: methode
$6$ min, c'est deux fois $3$ min.
:::

::: etape
$12\times2=24$.
:::

[IMAGE:tr4051_q1_corrige]

::: resultat
$24$ L.
:::

::: attention Erreur fréquente
Ajouter $3$ L au lieu de doubler.
:::

## Question 2 : Après la pause et au total

::: methode
Le débit : $4$ L par minute.
:::

::: etape
$12\div3=4$ ; $4\times1{,}5=6$ ; $24+6=30$.
:::

[IMAGE_2]

::: resultat
$6$ L après la pause ; $30$ L en tout.
:::

::: attention Erreur fréquente
Compter la pause comme du temps d'écoulement.
:::

## Question 3 : Choisir la bonne durée

::: methode
Séparer le temps écoulé et le temps d'ouverture.
:::

::: etape
$6+2+1{,}5=9{,}5$ min écoulées ; $6+1{,}5=7{,}5$ min d'ouverture.
:::

::: resultat
Le volume est proportionnel au temps d'ouverture, pas au temps total.
:::

::: attention Erreur fréquente
Diviser $30$ L par $9{,}5$ min.
:::

## Question 4 : Remplir un bac

::: methode
$4$ L par minute.
:::

::: etape
$50\div4=12{,}5$.
:::

[IMAGE_3]

::: resultat
$12{,}5$ minutes d'ouverture.
:::

::: attention Erreur fréquente
Répondre $12$ minutes en gardant un reste.
:::

::: retenir
Le volume suit le temps d'ouverture, au même débit.
:::
"""

ETAPES[4052] = r"""
## Question 1 : Calculer le besoin exact

::: methode
$35=5\times7$.
:::

::: etape
$2\times7=14$.
:::

[IMAGE:tr4052_q1_corrige]

::: resultat
$14$ bouteilles.
:::

::: attention Erreur fréquente
Calculer $35\div2$.
:::

## Question 2 : Acheter des paquets entiers

::: methode
Paquets entiers : un paquet de plus s'il reste des bouteilles.
:::

::: etape
$14=6\times2+2$ : $3$ paquets, soit $18$ bouteilles ; $18-14=4$.
:::

::: resultat
$3$ paquets ; $4$ bouteilles resteront.
:::

::: attention Erreur fréquente
Acheter $2$ paquets : il manquerait $2$ bouteilles.
:::

## Question 3 : Vérifier le budget

::: methode
Prix des paquets, puis budget.
:::

::: etape
$3\times9=27$ ; $30-27=3$.
:::

[IMAGE_2]

::: resultat
Oui ; il reste $3$ €.
:::

::: attention Erreur fréquente
Payer les bouteilles une à une alors qu'on achète des paquets.
:::

## Question 4 : Distinguer besoin et achat

::: methode
Comparer le besoin et l'achat.
:::

::: etape
$5$ enfants : $2$ bouteilles, $1$ paquet. $10$ enfants : $4$ bouteilles, toujours $1$ paquet.
:::

[IMAGE_3]

::: resultat
Le nombre de paquets ne double pas : il n'est pas proportionnel au nombre d'enfants.
:::

::: attention Erreur fréquente
Confondre bouteilles nécessaires et paquets achetés.
:::

::: retenir
Le besoin est proportionnel ; l'achat par paquets entiers ne l'est pas.
:::
"""

ALT = {
    "cours_non_prop": "1 colis 6 €, 2 colis 8 € et non 12 € : les 4 € fixes empêchent la proportionnalité.",
    "cours_age": "2 ans 85 cm, 4 ans 100 cm et non 170 cm : l'âge et la taille ne sont pas proportionnels.",
    "cours_ajouter": "2 kg à 7 € et 3 kg à 10,50 € bout à bout : 5 kg à 17,50 €.",
    "cours_barres": "Barres de 8, 16, 24, 32 € pour 1, 2, 3, 4 places.",
    "cours_debit": "3 min 12 L, 1 min 4 L, 5 min 20 L.",
    "cours_moitie": "10 croissants 7 €, la moitié : 5 croissants 3,50 €.",
    "cours_dix": "1 kg 2,50 €, fois dix : 10 kg 25 €.",
    "300_cours_tableau": "4 personnes 180 g ; fois deux : 8 personnes 360 g ; divisé par deux : 2 personnes 90 g.",
    "300_cours_unite": "3 plaques 21 mm, 1 plaque 7 mm, 5 plaques 35 mm.",
    "300_cours_besoin": "4 enfants 2 bouteilles ; fois cinq : 20 enfants 10 bouteilles.",
    "tr4032_enonce": "Quatre situations : carnets à 2 €, taille et âge, livraison 4 € plus 2 € par colis, cinéma 8 € la place.",
    "tr4039_enonce": "Trois lots de cahiers : 3 pour 6 €, 6 pour 12 €, 9 pour 17 €.",
    "tr4032_q2_corrige": "5 ans 1 m, 10 ans 1,40 m et non 2 m : pas proportionnel.",
    "tr4032_q3_corrige": "1 colis 6 €, 2 colis 8 € et non 12 € : pas proportionnel.",
    "tr4033_q2_corrige": "4 personnes 180 g, fois trois : 12 personnes 540 g.",
    "tr4035_q1_corrige": "3 m à 6 € et 5 m à 10 € bout à bout : 8 m à 16 €.",
    "tr4035_q3_corrige": "3 m 6 €, divisé par trois : 1 m 2 €.",
    "tr4036_q3_corrige": "1 plaque 7 mm, fois dix : 10 plaques 70 mm.",
    "tr4039_q3_corrige": "3 cahiers 6 €, fois quatre : 12 cahiers 24 €.",
    "tr4042_q1_corrige": "160 feuilles 24 mm, divisé par quatre : 40 feuilles 6 mm.",
    "tr4042_q2_corrige": "40 feuilles 6 mm, fois cinq : 200 feuilles 30 mm.",
    "tr4048_q1_corrige": "6 carnets 15 €, 2 carnets 5 €, 10 carnets 25 €.",
    "tr4045_q1_corrige": "6 personnes 240 g, 3 personnes 120 g, 15 personnes 600 g.",
    "tr4051_q1_corrige": "3 min 12 L, fois deux : 6 min 24 L.",
    "tr4052_q1_corrige": "5 enfants 2 bouteilles, fois sept : 35 enfants 14 bouteilles.",
}
