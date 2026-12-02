# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 285 (6e, 01/12) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). La 6e avait déjà 10 exercices : aucun retrait.
# verif_285_origine : pourcentages, proportions, remises et répartitions recalculés en fractions exactes.
SAUVEGARDE = "avant_transition_20261130"

ENONCE = {3315: "tr3315_enonce", 3320: "tr3320_enonce", 3317: "tr3317_enonce", 3314: "tr3314_enonce",
          3322: "tr3322_enonce", 3327: "tr3327_enonce", 3321: "tr3321_enonce", 3333: "tr3333_enonce",
          3323: "tr3323_enonce", 3324: "tr3324_enonce"}

ETAPES = {}

ETAPES[3315] = r"""
## Question 1 : Les associations

::: methode
$t\,\% = \dfrac{t}{100}$, puis simplifier.
:::

::: etape
$\dfrac{50}{100} = \dfrac{1}{2}$ ; $\dfrac{25}{100} = \dfrac{1}{4}$ ; $\dfrac{10}{100} = \dfrac{1}{10}$ ; $\dfrac{75}{100} = \dfrac{3}{4}$.
:::

::: resultat
$50\,\% = \dfrac{1}{2} = 0{,}5$ ; $25\,\% = \dfrac{1}{4} = 0{,}25$ ; $10\,\% = 0{,}1$ ; $75\,\% = 0{,}75$.
:::

::: attention Erreur fréquente
Écrire $25\,\% = 0{,}025$.
:::

## Question 2 : La grille de $100$ cases

::: methode
$t\,\%$ : $t$ cases sur $100$.
:::

::: etape
$50$, $25$ et $10$ cases.
:::

[IMAGE_1]

::: resultat
$50$, $25$ et $10$ cases.
:::

::: attention Erreur fréquente
Colorier $5$ cases pour $50\,\%$.
:::

## Question 3 : $\dfrac{2}{5}$ et $\dfrac{3}{20}$

::: methode
Chercher le dénominateur $100$.
:::

::: etape
$\times 20$ : $\dfrac{40}{100}$. $\times 5$ : $\dfrac{15}{100}$.
:::

[IMAGE:tr3315_q3_corrige]

::: resultat
$40\,\%$ ; $15\,\%$.
:::

::: attention Erreur fréquente
Écrire $\dfrac{2}{5} = 2\,\%$.
:::

## Question 4 : $0{,}08$ et $0{,}6$

::: methode
Multiplier par $100$.
:::

::: etape
$0{,}08 = \dfrac{8}{100}$ ; $0{,}6 = \dfrac{60}{100}$.
:::

[IMAGE:tr3315_q4_corrige]

::: resultat
$8\,\%$ ; $60\,\%$.
:::

::: attention Erreur fréquente
Écrire $0{,}6 = 6\,\%$.
:::

## Question 5 : Ranger

::: methode
Tout écrire en pourcentages.
:::

::: etape
$25\,\%$ ; $30\,\%$ ; $20\,\%$ ; $50\,\%$.
:::

[IMAGE_2]

::: resultat
$0{,}2 < \dfrac{1}{4} < 30\,\% < \dfrac{1}{2}$.
:::

::: attention Erreur fréquente
Comparer les écritures sans les convertir.
:::

::: retenir
$10\,\%$, $25\,\%$, $50\,\%$, $75\,\%$ : $\dfrac{1}{10}$, $\dfrac{1}{4}$, $\dfrac{1}{2}$, $\dfrac{3}{4}$.
:::
"""

ETAPES[3320] = r"""
## Question 1 : $10\,\%$ de $90$ et $50\,\%$ de $46$

::: methode
$10\,\%$ : $\div 10$ ; $50\,\%$ : la moitié.
:::

::: etape
$90 \div 10 = 9$ ; $46 \div 2 = 23$.
:::

[IMAGE:tr3320_q1_corrige]

::: resultat
$9$ ; $23$.
:::

::: attention Erreur fréquente
Retirer $10$ au lieu de diviser par $10$.
:::

## Question 2 : $25\,\%$ et $75\,\%$

::: methode
Le quart, puis trois quarts.
:::

::: etape
$60 \div 4 = 15$ ; $120 \div 4 \times 3 = 90$.
:::

[IMAGE_1]

::: resultat
$15$ ; $90$.
:::

::: attention Erreur fréquente
Calculer $75\,\%$ comme $120 - 75$.
:::

## Question 3 : $20\,\%$ et $30\,\%$

::: methode
$10\,\%$, puis multiplier.
:::

::: etape
$3{,}5 \times 2 = 7$ ; $7 \times 3 = 21$.
:::

::: resultat
$7$ ; $21$.
:::

::: attention Erreur fréquente
Diviser par $20$ pour $20\,\%$.
:::

## Question 4 : $1\,\%$ et $5\,\%$ de $500$

::: methode
$1\,\%$ : $\div 100$.
:::

::: etape
$500 \div 100 = 5$ ; $5 \times 5 = 25$.
:::

::: resultat
$5$ ; $25$.
:::

::: attention Erreur fréquente
Confondre $5\,\%$ et $50\,\%$.
:::

## Question 5 : $15\,\%$ de $600$ élèves

::: methode
$10\,\% + 5\,\%$.
:::

::: etape
$60 + 30 = 90$.
:::

[IMAGE_2]

::: resultat
$90$ élèves.
:::

::: attention Erreur fréquente
Prendre $15$ élèves.
:::

::: retenir
Passer par $10\,\%$, $1\,\%$ ou une fraction simple.
:::
"""

ETAPES[3317] = r"""
## Question 1 : $12$ sur $25$

::: methode
Partie sur tout, dénominateur $100$.
:::

::: etape
$\times 4$ : $\dfrac{48}{100}$.
:::

[IMAGE_1]

::: resultat
$48\,\%$.
:::

::: attention Erreur fréquente
Écrire $12\,\%$.
:::

## Question 2 : $9$ sur $20$

::: methode
Chaque question vaut $5\,\%$.
:::

::: etape
$\times 5$ : $\dfrac{45}{100}$.
:::

[IMAGE:tr3317_q2_corrige]

::: resultat
$45\,\%$.
:::

::: attention Erreur fréquente
Écrire $\dfrac{20}{9}$.
:::

## Question 3 : $3$ sur $4$

::: methode
Fraction connue.
:::

::: etape
$\dfrac{3}{4} = \dfrac{75}{100}$.
:::

::: resultat
$75\,\%$.
:::

::: attention Erreur fréquente
Écrire $34\,\%$.
:::

## Question 4 : $7$ sur $50$

::: methode
$\times 2$.
:::

::: etape
$\dfrac{14}{100}$.
:::

::: resultat
$14\,\%$.
:::

::: attention Erreur fréquente
Écrire $7\,\%$.
:::

## Question 5 : $18$ sur $30$

::: methode
Simplifier d'abord.
:::

::: etape
$\dfrac{18}{30} = \dfrac{3}{5} = \dfrac{60}{100}$.
:::

::: resultat
$60\,\%$.
:::

::: attention Erreur fréquente
Chercher à multiplier $30$ pour atteindre $100$.
:::

::: retenir
Proportion : partie sur tout, puis « sur $100$ ».
:::
"""

ETAPES[3314] = r"""
## Question 1 : Le total

::: methode
Additionner les effectifs.
:::

::: etape
$90 + 50 + 30 + 30$.
:::

::: resultat
$200$.
:::

::: attention Erreur fréquente
Oublier une ligne.
:::

## Question 2 : La voiture

::: methode
$\dfrac{90}{200}$, puis sur $100$.
:::

::: etape
$\div 2$ : $\dfrac{45}{100}$.
:::

[IMAGE:tr3314_q2_corrige]

::: resultat
$45\,\%$.
:::

::: attention Erreur fréquente
Répondre $90\,\%$.
:::

## Question 3 : Les autres

::: methode
Même méthode.
:::

::: etape
$\dfrac{50}{200} = \dfrac{25}{100}$ ; $\dfrac{30}{200} = \dfrac{15}{100}$.
:::

::: resultat
Bus $25\,\%$ ; vélo et marche $15\,\%$.
:::

::: attention Erreur fréquente
Diviser par $100$ au lieu de $200$.
:::

## Question 4 : La somme et la bande

::: methode
Les parts font $100\,\%$.
:::

::: etape
$45 + 25 + 15 + 15 = 100$.
:::

[IMAGE_1]

::: resultat
$100\,\%$ : la bande est complète.
:::

::: attention Erreur fréquente
Ne pas vérifier la somme.
:::

## Question 5 : Plus de la moitié ?

::: methode
Comparer la part « pas en voiture » à $50\,\%$.
:::

::: etape
$100 - 45 = 55$.
:::

[IMAGE:tr3314_q5_corrige]

::: resultat
Exact : $55\,\%$.
:::

::: attention Erreur fréquente
Regarder seulement le bus.
:::

::: retenir
Les pourcentages d'un même tout font $100\,\%$.
:::
"""

ETAPES[3322] = r"""
## Question 1 : Le plus de réussites

::: methode
Comparer les nombres de réussites.
:::

::: etape
$18$, $14$, $33$.
:::

[IMAGE:tr3322_q1_corrige]

::: resultat
Le club C.
:::

::: attention Erreur fréquente
Croire que c'est aussi le meilleur taux.
:::

## Question 2 : Le club A

::: methode
$\dfrac{18}{40}$ sur $100$.
:::

::: etape
$\times 2{,}5$ : $\dfrac{45}{100}$.
:::

::: resultat
$45\,\%$.
:::

::: attention Erreur fréquente
Diviser $40$ par $18$.
:::

## Question 3 : Les clubs B et C

::: methode
Simplifier ou chercher $100$.
:::

::: etape
$\dfrac{14}{28} = \dfrac{1}{2}$ ; $\dfrac{33}{60} = \dfrac{55}{100}$.
:::

[IMAGE:tr3322_q3_corrige]

::: resultat
$50\,\%$ ; $55\,\%$.
:::

::: attention Erreur fréquente
Écrire $33\,\%$ pour C.
:::

## Question 4 : Le classement

::: methode
Comparer les pourcentages.
:::

::: etape
$55 > 50 > 45$.
:::

[IMAGE_1]

::: resultat
C, puis B, puis A.
:::

::: attention Erreur fréquente
Classer selon les réussites.
:::

## Question 5 : Plus de la moitié

::: methode
Comparer à $50\,\%$.
:::

::: etape
B a exactement $50\,\%$.
:::

::: resultat
Seulement le club C.
:::

::: attention Erreur fréquente
Compter B : $50\,\%$ n'est pas « plus de ».
:::

::: retenir
Groupes de tailles différentes : comparer des pourcentages.
:::
"""

ETAPES[3327] = r"""
## Question 1 : La veste

::: methode
Calculer la remise, puis le prix.
:::

::: etape
$30\,\%$ de $80$ : $24$ ; $80 - 24 = 56$.
:::

[IMAGE:tr3327_q1_corrige]

::: resultat
Exact : $56$ €.
:::

::: attention Erreur fréquente
Payer $30\,\%$ du prix : $24$ €.
:::

## Question 2 : $15$ € sur $60$ €

::: methode
Remise sur prix, en pourcentage.
:::

::: etape
$\dfrac{15}{60} = \dfrac{1}{4}$.
:::

[IMAGE:tr3327_q2_corrige]

::: resultat
Exact : $25\,\%$.
:::

::: attention Erreur fréquente
Diviser $60$ par $15$ : $4\,\%$.
:::

## Question 3 : Le ballon

::: methode
$20\,\%$ de $45$ : $2 \times 4{,}5$.
:::

::: etape
Remise $9$ € ; $45 - 9 = 36$.
:::

[IMAGE_1]

::: resultat
Faux : on paie $36$ €.
:::

::: attention Erreur fréquente
Retirer $20$ € au lieu de $20\,\%$.
:::

## Question 4 : Le casque

::: methode
Remise $= 120 - 90$.
:::

::: etape
$\dfrac{30}{120} = \dfrac{1}{4}$.
:::

[IMAGE_2]

::: resultat
Faux : $25\,\%$ de remise.
:::

::: attention Erreur fréquente
Confondre $30$ € et $30\,\%$.
:::

## Question 5 : Le bon prix

::: methode
Reprendre la question 3.
:::

::: etape
$45 - 9 = 36$.
:::

::: resultat
« $36$ € ».
:::

::: attention Erreur fréquente
Écrire $25$ €.
:::

::: retenir
Remise de $t\,\%$ : on paie $(100 - t)\,\%$.
:::
"""

ETAPES[3321] = r"""
## Question 1 : Le jardin

::: methode
$35\,\% = 3 \times 10\,\% + 5\,\%$.
:::

::: etape
$10\,\%$ : $60$ ; $180 + 30 = 210$.
:::

[IMAGE:tr3321_q1_corrige]

::: resultat
$210$ m².
:::

::: attention Erreur fréquente
Oublier l'unité m².
:::

## Question 2 : Les demi-pensionnaires

::: methode
$10\,\%$ de $30$, puis $\times 4$.
:::

::: etape
$3 \times 4 = 12$.
:::

[IMAGE:tr3321_q2_corrige]

::: resultat
$12$ élèves.
:::

::: attention Erreur fréquente
Répondre $40$ élèves.
:::

## Question 3 : Le sucre

::: methode
$10\,\% + 2 \times 1\,\%$.
:::

::: etape
$25 + 2 \times 2{,}5 = 30$.
:::

::: resultat
$30$ g.
:::

::: attention Erreur fréquente
Répondre $12$ g.
:::

## Question 4 : La montée raide

::: methode
$5\,\%$ : moitié de $10\,\%$.
:::

::: etape
$1{,}8 \div 2 = 0{,}9$.
:::

::: resultat
$0{,}9$ km.
:::

::: attention Erreur fréquente
Écrire $9$ km.
:::

## Question 5 : La plus grande part

::: methode
Regarder les unités et les touts.
:::

::: etape
m², élèves, g, km : on ne compare pas.
:::

::: resultat
Impossible ; un grand pourcentage d'un petit tout peut être petit.
:::

::: attention Erreur fréquente
Comparer des nombres d'unités différentes.
:::

::: retenir
Toujours se demander : **pourcentage de quoi ?**
:::
"""

ETAPES[3333] = r"""
## Question 1 : L'épargne

::: methode
$100\,\%$ moins les autres postes.
:::

::: etape
$35 + 20 + 15 + 10 = 80$.
:::

[IMAGE:tr3333_q1_corrige]

::: resultat
$20\,\%$.
:::

::: attention Erreur fréquente
Oublier un poste.
:::

## Question 2 : Les montants

::: methode
$1\,\% = 20$ €.
:::

::: etape
$700$ ; $400$ ; $300$ ; $200$ ; $400$.
:::

[IMAGE_1]

::: resultat
Logement $700$ €, alimentation $400$ €, transport $300$ €, loisirs $200$ €, épargne $400$ €.
:::

::: attention Erreur fréquente
Diviser par $100$ sans multiplier.
:::

## Question 3 : La vérification

::: methode
Additionner.
:::

::: etape
$700 + 400 + 300 + 200 + 400$.
:::

::: resultat
$2\,000$ €.
:::

::: attention Erreur fréquente
Oublier l'épargne.
:::

## Question 4 : Le téléviseur

::: methode
On paie $85\,\%$.
:::

::: etape
Remise $60$ € ; $400 - 60 = 340$.
:::

[IMAGE_2]

::: resultat
$340$ €.
:::

::: attention Erreur fréquente
Payer $15\,\%$ : $60$ €.
:::

## Question 5 : Le budget loisirs

::: methode
$200$ € par mois.
:::

::: etape
$200 < 340 < 400$.
:::

[IMAGE:tr3333_q5_corrige]

::: resultat
Non avec un mois ; oui avec deux.
:::

::: attention Erreur fréquente
Comparer avec tout le budget.
:::

::: retenir
Les postes d'un budget font $100\,\%$.
:::
"""

ETAPES[3323] = r"""
## Question 1 : Les deux classes

::: methode
Partie sur tout, sur $100$.
:::

::: etape
$\dfrac{15}{20} = \dfrac{75}{100}$ ; $\dfrac{18}{30} = \dfrac{60}{100}$.
:::

[IMAGE:tr3323_q1_corrige]

::: resultat
6e A : $75\,\%$ ; 6e B : $60\,\%$.
:::

::: attention Erreur fréquente
Écrire $15\,\%$ et $18\,\%$.
:::

## Question 2 : Part ou nombre

::: methode
Comparer d'abord les parts, puis les nombres.
:::

::: etape
$75 > 60$ ; mais $18 > 15$.
:::

::: resultat
Part : 6e A. Nombre : 6e B.
:::

::: attention Erreur fréquente
Confondre « plus de lecteurs » et « plus grande part ».
:::

## Question 3 : Réunies

::: methode
Réunir les lecteurs et les élèves.
:::

::: etape
$\dfrac{33}{50} = \dfrac{66}{100}$.
:::

[IMAGE_1]

::: resultat
$66\,\%$.
:::

::: attention Erreur fréquente
Additionner les pourcentages.
:::

## Question 4 : La méthode de Hugo

::: methode
Calculer sa valeur et comparer.
:::

::: etape
$(75 + 60) \div 2 = 67{,}5$.
:::

[IMAGE:tr3323_q4_corrige]

::: resultat
$67{,}5\,\%$, différent de $66\,\%$.
:::

::: attention Erreur fréquente
Croire que la valeur de Hugo est juste.
:::

## Question 5 : Pourquoi

::: methode
Regarder les effectifs.
:::

::: etape
$20$ et $30$ élèves : la 6e B pèse plus.
:::

::: resultat
Les classes n'ont pas le même effectif.
:::

::: attention Erreur fréquente
Penser que chaque classe compte autant.
:::

::: retenir
Le pourcentage d'un ensemble se calcule avec les nombres réunis.
:::
"""

ETAPES[3324] = r"""
## Question 1 : Les ordures

::: methode
$100\,\%$ moins les trois autres.
:::

::: etape
$100 - 35 - 20 - 15$.
:::

::: resultat
$30\,\%$.
:::

::: attention Erreur fréquente
Oublier le verre.
:::

## Question 2 : Les masses

::: methode
$1\,\% = 4$ kg.
:::

::: etape
$140$ ; $80$ ; $60$ ; $120$.
:::

[IMAGE:tr3324_q2_corrige]

::: resultat
Papier $140$ kg, plastique $80$ kg, verre $60$ kg, ordures $120$ kg.
:::

::: attention Erreur fréquente
Écrire $35$ kg de papier.
:::

## Question 3 : La bande et le recyclable

::: methode
Additionner les parts recyclables.
:::

::: etape
$35 + 20 + 15 = 70$.
:::

[IMAGE_1]

::: resultat
$70\,\%$ recyclables.
:::

::: attention Erreur fréquente
Compter les ordures comme recyclables.
:::

## Question 4 : Novembre

::: methode
Part du papier en novembre.
:::

::: etape
$\dfrac{160}{500} = \dfrac{32}{100}$.
:::

[IMAGE_2]

::: resultat
Diminué : $32\,\%$ contre $35\,\%$.
:::

::: attention Erreur fréquente
Comparer $160$ kg et $140$ kg.
:::

## Question 5 : Moins d'ordures

::: methode
$25\,\%$ de $120$ : un quart.
:::

::: etape
$120 - 30 = 90$.
:::

[IMAGE:tr3324_q5_corrige]

::: resultat
$90$ kg.
:::

::: attention Erreur fréquente
Retirer $25$ kg.
:::

::: retenir
Comparer des parts, pas des masses, quand les totaux changent.
:::
"""

ALT = {
    "cours_ligne_case": "Grille de 100 cases : une ligne coloriée vaut 10 %, une case seule 1 %.",
    "cours_remise": "Bande de 60 € en 10 parts de 6 € : remise de 30 %, 18 € ; on paie 70 %, 42 €.",
    "cours_decomposer": "Bande de 240 en 10 parts de 24 : 3 parts et une demi-part, 35 %, font 72 + 12 = 84.",
    "cours_piege_moyenne": "Club de 40 avec 50 % de filles, club de 10 avec 90 % ; ensemble 29 sur 50, soit 58 %, et non 70 %.",
    "cours_bande_10cm": "Bande de 10 cm graduée de 0 à 100 % : 35 % occupe 3,5 cm.",
    "tr3315_enonce": "Une grille de 100 cases vierge ; une case vaut 1 %.",
    "tr3320_enonce": "Un collège de 600 élèves ; 15 % viennent à pied.",
    "tr3317_enonce": "Une classe de 25 élèves, dont 12 font partie du club de sport.",
    "tr3314_enonce": "Effectifs des 200 habitants : voiture 90, bus 50, vélo 30, à pied 30.",
    "tr3322_enonce": "Club A : 18 réussites sur 40 ; club B : 14 sur 28 ; club C : 33 sur 60.",
    "tr3327_enonce": "Quatre étiquettes : veste 80 € remise 30 % ; article 60 € remise 15 € ; ballon 45 € remise 20 % ; casque 120 € vendu 90 €.",
    "tr3321_enonce": "Terrain 600 m², jardin 35 % ; classe de 30, demi-pension 40 % ; jus de 250 g, sucre 12 % ; randonnée 18 km, montée 5 %.",
    "tr3333_enonce": "Budget de 2 000 € : logement 35 %, alimentation 20 %, transport 15 %, loisirs 10 %, épargne inconnue.",
    "tr3323_enonce": "6e A : 15 lecteurs sur 20 élèves ; 6e B : 18 sur 30.",
    "tr3324_enonce": "Quatre poubelles : papier 35 %, plastique 20 %, verre 15 %, ordures inconnues ; 400 kg en octobre.",
    "tr3315_q3_corrige": "Grilles de 100 cases : 2/5 = 40 cases, 40 % ; 3/20 = 15 cases, 15 %.",
    "tr3315_q4_corrige": "Grilles de 100 cases : 0,08 = 8 cases, 8 % ; 0,6 = 60 cases, 60 %.",
    "tr3320_q1_corrige": "90 en 10 parts : 10 % vaut 9 ; 46 en deux moitiés : 50 % vaut 23.",
    "tr3317_q2_corrige": "20 questions de 5 % chacune : 9 réussies font 45 %.",
    "tr3314_q2_corrige": "Bande de 100 % : la voiture en occupe 45 %, car 90/200 = 45/100.",
    "tr3314_q5_corrige": "Bande de 100 % : voiture 45 %, autres 55 %, au-delà de la ligne de la moitié.",
    "tr3322_q1_corrige": "Réussites : club A 18, club B 14, club C 33 ; C en a le plus.",
    "tr3322_q3_corrige": "Club B : 14/28 = 50 % ; club C : 33/60 = 55 %.",
    "tr3327_q1_corrige": "Veste à 80 € en 10 parts de 8 € : remise 24 €, on paie 56 €.",
    "tr3327_q2_corrige": "60 € en 4 quarts de 15 € : 15 € de remise, c'est 25 %.",
    "tr3321_q1_corrige": "Terrain de 600 m² en 10 parts de 60 m² : 35 %, 3 parts et demie, 210 m².",
    "tr3321_q2_corrige": "30 élèves dessinés, 12 en couleur : 40 % de 30.",
    "tr3333_q1_corrige": "Bande du budget : 35, 20, 15, 10 et l'épargne 20 %.",
    "tr3333_q5_corrige": "Loisirs : 200 € pour un mois, 400 € pour deux ; le téléviseur à 340 € entre les deux.",
    "tr3323_q1_corrige": "6e A : 15/20 = 75 % ; 6e B : 18/30 = 60 %.",
    "tr3323_q4_corrige": "Classes réunies : 33/50 = 66 % ; valeur de Hugo : 67,5 %.",
    "tr3324_q2_corrige": "Bande des 400 kg : papier 140, plastique 80, verre 60, ordures 120 kg.",
    "tr3324_q5_corrige": "Ordures : 120 kg en 4 quarts de 30 kg ; moins 25 %, objectif 90 kg.",
}
