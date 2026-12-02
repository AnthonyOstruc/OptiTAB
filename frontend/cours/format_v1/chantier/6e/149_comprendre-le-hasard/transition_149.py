# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 149 (6e, 01/12) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). La 6e avait déjà 10 exercices : aucun retrait.
# verif_149_origine : probabilités, fréquences et compositions recalculées (fractions exactes) depuis DONNEES.
SAUVEGARDE = "avant_transition_20261130"

ENONCE = {3588: "tr3588_enonce", 3590: "tr3590_enonce", 3596: "tr3596_enonce", 3594: "tr3594_enonce",
          3597: "tr3597_enonce", 3602: "tr3602_enonce"}

ETAPES = {}

ETAPES[3588] = r"""
## Question 1 : Les issues

::: methode
Les issues sont tous les résultats possibles.
:::

::: etape
Le dé peut tomber sur chacune de ses six faces.
:::

::: resultat
$1$, $2$, $3$, $4$, $5$, $6$, toutes de même chance (dé équilibré).
:::

::: attention Erreur fréquente
Oublier de vérifier que le dé est équilibré.
:::

## Question 2 : Impossible et certain

::: methode
Impossible : aucune issue. Certain : toutes les issues.
:::

::: etape
Aucune face ne porte $7$ ; toutes les faces sont entre $1$ et $6$.
:::

[IMAGE:tr3588_q2_corrige]

::: resultat
A est impossible ($0$) ; E est certain ($1$).
:::

::: attention Erreur fréquente
Dire « très peu probable » pour A : il est impossible.
:::

## Question 3 : Les probabilités de B, C et D

::: methode
Favorables sur total, avec $6$ issues.
:::

::: etape
B : $6$. C : $2$, $4$, $6$. D : $2$, $3$, $4$, $5$, $6$.
:::

[IMAGE:tr3588_q3_corrige]

::: resultat
$P(B) = \dfrac{1}{6}$ ; $P(C) = \dfrac{1}{2}$ ; $P(D) = \dfrac{5}{6}$.
:::

::: attention Erreur fréquente
Compter $1$ dans « supérieur à $1$ ».
:::

## Question 4 : L'échelle

::: methode
Se repérer avec le milieu $\dfrac{1}{2}$.
:::

::: etape
$\dfrac{1}{6}$ près de $0$, $\dfrac{5}{6}$ près de $1$.
:::

[IMAGE_1]

::: resultat
De $0$ à $1$ : A, B, C, D, E.
:::

::: attention Erreur fréquente
Placer $\dfrac{1}{6}$ à droite du milieu.
:::

## Question 5 : Le contraire de « obtenir $1$ »

::: methode
Le contraire est réalisé quand l'évènement ne l'est pas.
:::

::: etape
Ne pas obtenir $1$ : $2$, $3$, $4$, $5$ ou $6$, c'est D.
:::

[IMAGE:tr3588_q5_corrige]

::: resultat
D, et $\dfrac{1}{6} + \dfrac{5}{6} = 1$.
:::

::: attention Erreur fréquente
Prendre « obtenir $6$ » pour le contraire de « obtenir $1$ ».
:::

::: retenir
Une probabilité est entre $0$ et $1$ ; un évènement et son contraire font $1$.
:::
"""

ETAPES[3589] = r"""
## Question 1 : Le nombre de billes

::: methode
Compter chaque couleur, puis additionner.
:::

::: etape
$3 + 2 + 5 = 10$.
:::

::: resultat
$10$ billes, toutes de même chance (identiques au toucher).
:::

::: attention Erreur fréquente
Oublier une couleur dans le total.
:::

## Question 2 : Une bille rouge

::: methode
Rouges sur total, puis les autres écritures.
:::

::: etape
$\dfrac{3}{10} = 0{,}3 = \dfrac{30}{100}$.
:::

[IMAGE:tr3589_q2_corrige]

::: resultat
$P(\text{rouge}) = 0{,}3 = 30\,\%$.
:::

::: attention Erreur fréquente
Écrire « $3$ sur $7$ » en comparant aux autres billes.
:::

## Question 3 : Bleue et verte

::: methode
Même méthode ; simplifier.
:::

::: etape
Bleue : $\dfrac{2}{10} = \dfrac{1}{5}$. Verte : $\dfrac{5}{10} = \dfrac{1}{2}$.
:::

::: resultat
$0{,}2 = 20\,\%$ ; $0{,}5 = 50\,\%$.
:::

::: attention Erreur fréquente
Diviser par un autre nombre que le total, $10$.
:::

## Question 4 : Noire, puis rouge ou bleue

::: methode
Compter les billes qui conviennent.
:::

::: etape
Aucune noire : $0$. Rouge ou bleue : $3 + 2 = 5$, soit $\dfrac{5}{10}$.
:::

::: resultat
$P(\text{noire}) = 0$ ; $P(\text{rouge ou bleue}) = \dfrac{1}{2}$.
:::

::: attention Erreur fréquente
Dire que la probabilité « n'existe pas » : elle vaut $0$.
:::

## Question 5 : La somme vaut $1$

::: methode
Une bille tirée est forcément rouge, bleue ou verte.
:::

::: etape
$0{,}3 + 0{,}2 + 0{,}5 = 1$.
:::

[IMAGE:tr3589_q5_corrige]

::: resultat
La somme vaut $1$, soit $100\,\%$.
:::

::: attention Erreur fréquente
Additionner les nombres de billes au lieu des probabilités.
:::

::: retenir
$\dfrac{1}{5} = 0{,}2 = 20\,\%$ : trois écritures d'un même nombre.
:::
"""

ETAPES[3590] = r"""
## Question 1 : Obtenir $5$

::: methode
Six issues de même chance ; compter celles qui conviennent.
:::

::: etape
Une seule face porte $5$.
:::

::: resultat
$P(5) = \dfrac{1}{6}$.
:::

::: attention Erreur fréquente
Écrire $\dfrac{1}{5}$ en lisant le numéro de la face.
:::

## Question 2 : Un multiple de $3$

::: methode
Les nombres de la table de $3$.
:::

::: etape
$3$ et $6$.
:::

::: resultat
$\dfrac{2}{6} = \dfrac{1}{3}$.
:::

::: attention Erreur fréquente
Compter $9$, qui n'est pas sur le dé.
:::

## Question 3 : Supérieur à $4$

::: methode
« Supérieur à $4$ » : strictement plus grand.
:::

::: etape
$5$ et $6$ ; le $4$ ne compte pas.
:::

[IMAGE:tr3590_q3_corrige]

::: resultat
$\dfrac{2}{6} = \dfrac{1}{3}$.
:::

::: attention Erreur fréquente
Compter le $4$.
:::

## Question 4 : Au moins $2$

::: methode
« Au moins $2$ » : $2$ ou plus ; ou le contraire de « obtenir $1$ ».
:::

::: etape
$1 - \dfrac{1}{6} = \dfrac{5}{6}$ ; contrôle : $2$, $3$, $4$, $5$, $6$.
:::

[IMAGE:tr3590_q4_corrige]

::: resultat
$\dfrac{5}{6}$.
:::

::: attention Erreur fréquente
Confondre avec « au plus $2$ » : $1$ et $2$.
:::

## Question 5 : Le classement

::: methode
Tout écrire sur $6$, puis comparer.
:::

::: etape
$\dfrac{1}{6}$ ; $\dfrac{2}{6}$ ; $\dfrac{2}{6}$ ; $\dfrac{5}{6}$.
:::

[IMAGE_1]

::: resultat
Obtenir $5$, puis à égalité multiple de $3$ et supérieur à $4$, puis au moins $2$.
:::

::: attention Erreur fréquente
Croire que des faces différentes donnent des probabilités différentes.
:::

::: retenir
Pour comparer, on écrit les probabilités avec le **même dénominateur**.
:::
"""

ETAPES[3591] = r"""
## Question 1 : Rouge

::: methode
$8$ secteurs de même taille : compter les secteurs rouges.
:::

::: etape
$1$, $3$ et $6$ sont rouges.
:::

[IMAGE:tr3591_q1_corrige]

::: resultat
$P(\text{rouge}) = \dfrac{3}{8} = 0{,}375$.
:::

::: attention Erreur fréquente
Compter les couleurs : « une chance sur trois ».
:::

## Question 2 : Jaune

::: methode
Compter, puis écrire en pourcentage.
:::

::: etape
$4$ et $8$ : $\dfrac{2}{8} = \dfrac{1}{4} = 0{,}25$.
:::

::: resultat
$P(\text{jaune}) = 25\,\%$.
:::

::: attention Erreur fréquente
Écrire $2\,\%$ au lieu de $25\,\%$.
:::

## Question 3 : Un numéro pair

::: methode
Compter les numéros pairs, quelle que soit la couleur.
:::

::: etape
$2$, $4$, $6$, $8$.
:::

::: resultat
$\dfrac{4}{8} = \dfrac{1}{2}$.
:::

::: attention Erreur fréquente
Ne compter que les pairs d'une couleur.
:::

## Question 4 : Rouge et pair

::: methode
« Et » : les deux conditions à la fois.
:::

::: etape
Parmi $1$, $3$, $6$, seul $6$ est pair.
:::

[IMAGE_2]

::: resultat
$\dfrac{1}{8}$.
:::

::: attention Erreur fréquente
Additionner rouges et pairs ($3 + 4$).
:::

## Question 5 : Ne pas obtenir bleu

::: methode
Passer par le contraire, « obtenir bleu ».
:::

::: etape
Bleus : $2$, $5$, $7$. $1 - \dfrac{3}{8} = \dfrac{5}{8}$.
:::

[IMAGE:tr3591_q5_corrige]

::: resultat
$\dfrac{5}{8} = 0{,}625$.
:::

::: attention Erreur fréquente
Oublier de soustraire à $1$ et répondre $\dfrac{3}{8}$.
:::

::: retenir
« Et » : les deux conditions. « Ne pas » : $1 - P$.
:::
"""

ETAPES[3599] = r"""
## Question 1 : L'erreur de Léo

::: methode
« Favorables sur total » exige des issues de même chance.
:::

::: etape
Le jaune occupe deux fois plus de place que le rouge ou le bleu.
:::

::: resultat
Léo a tort : les secteurs n'ont pas la même taille.
:::

::: attention Erreur fréquente
Compter les couleurs au lieu de regarder leur place.
:::

## Question 2 : Les trois probabilités

::: methode
Découper la roue en quatre quarts égaux.
:::

::: etape
Jaune : $2$ quarts ; rouge : $1$ ; bleu : $1$.
:::

[IMAGE_2]

::: resultat
Jaune $\dfrac{1}{2}$ ; rouge $\dfrac{1}{4}$ ; bleu $\dfrac{1}{4}$.
:::

::: attention Erreur fréquente
Répondre $\dfrac{1}{3}$ pour chaque couleur.
:::

## Question 3 : Ne pas obtenir jaune

::: methode
L'évènement contraire.
:::

::: etape
$1 - \dfrac{1}{2} = \dfrac{1}{2}$ ; ou $\dfrac{1}{4} + \dfrac{1}{4}$.
:::

::: resultat
$\dfrac{1}{2}$.
:::

::: attention Erreur fréquente
Ne compter que le rouge.
:::

## Question 4 : Sur $40$ tours

::: methode
Sur beaucoup d'essais, la fréquence se rapproche de la probabilité.
:::

::: etape
$40 \div 2 = 20$.
:::

[IMAGE:tr3599_q4_corrige]

::: resultat
Environ $20$ fois jaune, pas forcément exactement.
:::

::: attention Erreur fréquente
Annoncer « exactement $20$ ».
:::

## Question 5 : Une roue équitable

::: methode
Chaque couleur doit occuper le tiers du disque.
:::

::: etape
$360 \div 3 = 120$.
:::

[IMAGE:tr3599_q5_corrige]

::: resultat
Trois secteurs de $120^\circ$.
:::

::: attention Erreur fréquente
Garder des secteurs inégaux en changeant seulement les couleurs.
:::

::: retenir
Pour une roue, la probabilité d'une couleur est la **part du disque** qu'elle occupe.
:::
"""

ETAPES[3596] = r"""
## Question 1 : Les trois probabilités

::: methode
Rouges sur total, pour chaque sac.
:::

::: etape
Totaux : $5$, $8$, $10$.
:::

::: resultat
$P_A = \dfrac{3}{5}$ ; $P_B = \dfrac{5}{8}$ ; $P_C = \dfrac{6}{10} = \dfrac{3}{5}$.
:::

::: attention Erreur fréquente
Diviser par les bleues : « $3$ sur $2$ ».
:::

## Question 2 : En nombres décimaux

::: methode
Diviser le numérateur par le dénominateur.
:::

::: etape
$3 \div 5 = 0{,}6$ ; $5 \div 8 = 0{,}625$ ; $6 \div 10 = 0{,}6$.
:::

::: resultat
$0{,}6$ ; $0{,}625$ ; $0{,}6$.
:::

::: attention Erreur fréquente
Arrondir $0{,}625$ à $0{,}6$ : on ne voit plus la différence.
:::

## Question 3 : Le meilleur sac

::: methode
Comparer les nombres décimaux.
:::

::: etape
$0{,}625 > 0{,}6$.
:::

[IMAGE_1]

::: resultat
Le sac B.
:::

::: attention Erreur fréquente
Choisir C parce qu'il a le plus de rouges.
:::

## Question 4 : Deux fois plus de rouges

::: methode
C'est la proportion qui compte.
:::

::: etape
$\dfrac{6}{10} = \dfrac{3}{5}$ : deux fois plus de rouges, mais deux fois plus de billes.
:::

[IMAGE:tr3596_q4_corrige]

::: resultat
Non : A et C donnent la même chance, $0{,}6$.
:::

::: attention Erreur fréquente
Regarder le nombre de rouges sans le total.
:::

## Question 5 : Une rouge de plus dans le sac A

::: methode
Recalculer, puis comparer.
:::

::: etape
$\dfrac{4}{6} = \dfrac{2}{3} \approx 0{,}67$, et $0{,}67 > 0{,}625$.
:::

[IMAGE:tr3596_q5_corrige]

::: resultat
Oui : le sac A devient le meilleur.
:::

::: attention Erreur fréquente
Garder $5$ billes au total : on en a ajouté une.
:::

::: retenir
Doubler favorables et total ne change pas la probabilité.
:::
"""

ETAPES[3594] = r"""
## Question 1 : Un multiple de $5$

::: methode
$20$ cartes de même chance ; lister les favorables.
:::

::: etape
$5$, $10$, $15$, $20$.
:::

[IMAGE:tr3594_q1_corrige]

::: resultat
$\dfrac{4}{20} = \dfrac{1}{5} = 0{,}2 = 20\,\%$.
:::

::: attention Erreur fréquente
Oublier $20$, le dernier multiple.
:::

## Question 2 : Un nombre pair

::: methode
Un nombre sur deux est pair.
:::

::: etape
$2$, $4$, …, $20$ : $10$ cartes.
:::

::: resultat
$\dfrac{1}{2} = 0{,}5 = 50\,\%$.
:::

::: attention Erreur fréquente
Laisser $\dfrac{10}{20}$ sans reconnaître une chance sur deux.
:::

## Question 3 : Un multiple de $3$

::: methode
La table de $3$ jusqu'à $20$.
:::

::: etape
$3$, $6$, $9$, $12$, $15$, $18$.
:::

[IMAGE_1]

::: resultat
$\dfrac{6}{20} = \dfrac{3}{10} = 0{,}3 = 30\,\%$.
:::

::: attention Erreur fréquente
Ajouter $21$, qui n'est pas dans le paquet.
:::

## Question 4 : Un nombre à deux chiffres

::: methode
De $10$ à $20$, bornes comprises.
:::

::: etape
$20 - 10 + 1 = 11$ cartes.
:::

[IMAGE:tr3594_q4_corrige]

::: resultat
$\dfrac{11}{20} = 0{,}55 = 55\,\%$.
:::

::: attention Erreur fréquente
Compter seulement $10$ cartes en oubliant une borne.
:::

## Question 5 : Multiple de $3$ et de $5$

::: methode
« Et » : dans les deux listes.
:::

::: etape
Seul $15$ est dans les deux.
:::

::: resultat
$\dfrac{1}{20} = 0{,}05 = 5\,\%$.
:::

::: attention Erreur fréquente
Additionner les deux listes : c'est « ou », pas « et ».
:::

::: retenir
$\dfrac{a}{20}$ en pourcentage : multiplier haut et bas par $5$.
:::
"""

ETAPES[3597] = r"""
## Question 1 : La probabilité

::: methode
Deux issues de même chance : pile et face.
:::

::: etape
$\dfrac{1}{2} = 0{,}5$.
:::

::: resultat
$P(\text{pile}) = 0{,}5$.
:::

::: attention Erreur fréquente
Croire qu'on aura exactement $5$ « pile » sur $10$.
:::

## Question 2 : Les fréquences

::: methode
« Pile » sur nombre de lancers.
:::

::: etape
$\dfrac{7}{10}$ ; $\dfrac{29}{50}$ ; $\dfrac{46}{100}$ ; $\dfrac{253}{500}$ ; $\dfrac{497}{1\,000}$.
:::

::: resultat
$0{,}7$ ; $0{,}58$ ; $0{,}46$ ; $0{,}506$ ; $0{,}497$.
:::

::: attention Erreur fréquente
Diviser par le nombre de « face ».
:::

## Question 3 : La pièce est-elle truquée ?

::: methode
Tenir compte du nombre d'essais.
:::

::: etape
$0{,}7$ est loin de $0{,}5$, mais sur $10$ lancers seulement.
:::

[IMAGE:tr3597_q3_corrige]

::: resultat
Non : sur si peu de lancers, l'écart est normal.
:::

::: attention Erreur fréquente
Conclure dès les premiers lancers.
:::

## Question 4 : Le graphique

::: methode
Un point par étape, et la ligne de hauteur $0{,}5$.
:::

::: etape
Les premiers points sont loin de $0{,}5$, les derniers presque dessus.
:::

[IMAGE_1]

::: resultat
Les fréquences varient, puis se stabilisent autour de $0{,}5$.
:::

::: attention Erreur fréquente
Croire les étapes régulièrement espacées : on lit les nombres.
:::

## Question 5 : La conclusion

::: methode
Sur beaucoup d'essais, fréquence et probabilité se rapprochent.
:::

::: etape
$0{,}5 - 0{,}497 = 0{,}003$.
:::

[IMAGE:tr3597_q5_corrige]

::: resultat
La pièce semble équilibrée.
:::

::: attention Erreur fréquente
Exiger exactement $500$ « pile » sur $1\,000$.
:::

::: retenir
Plus on répète, plus la **fréquence** se rapproche de la **probabilité**.
:::
"""

ETAPES[3602] = r"""
## Question 1 : Au premier lancer

::: methode
Six faces de même chance ; compter celles de chaque joueur.
:::

::: etape
Lina : $1$, $2$. Tom : $4$, $5$, $6$.
:::

[IMAGE_1]

::: resultat
Lina $\dfrac{2}{6} = \dfrac{1}{3}$ ; Tom $\dfrac{3}{6} = \dfrac{1}{2}$.
:::

::: attention Erreur fréquente
Oublier que le $3$ ne fait gagner personne.
:::

## Question 2 : Équitable ?

::: methode
Équitable : même probabilité pour chacun.
:::

::: etape
$3$ faces pour Tom contre $2$ pour Lina, à chaque lancer.
:::

::: resultat
Non : le jeu avantage Tom.
:::

::: attention Erreur fréquente
Croire que la relance rétablit l'équilibre.
:::

## Question 3 : Une règle équitable

::: methode
Le même nombre de faces pour chacun, sans face commune.
:::

::: etape
Lina : $1$, $2$, $3$. Tom : $4$, $5$, $6$.
:::

[IMAGE:tr3602_q3_corrige]

::: resultat
$\dfrac{1}{2}$ chacun : équitable.
:::

::: attention Erreur fréquente
Donner une même face aux deux joueurs.
:::

## Question 4 : Après quatre défaites

::: methode
Le dé ne se souvient pas des lancers précédents.
:::

::: etape
Tom a toujours $3$ faces sur $6$.
:::

[IMAGE:tr3602_q4_corrige]

::: resultat
Non : toujours $\dfrac{1}{2}$.
:::

::: attention Erreur fréquente
Croire que la chance va « tourner ».
:::

## Question 5 : Sur $60$ parties

::: methode
La fréquence se rapproche de $\dfrac{1}{2}$.
:::

::: etape
$60 \div 2 = 30$.
:::

::: resultat
Environ $30$ victoires de Lina.
:::

::: attention Erreur fréquente
Promettre exactement $30$.
:::

::: retenir
Le hasard n'a **pas de mémoire**.
:::
"""

ETAPES[3600] = r"""
## Question 1 : La probabilité de gagner

::: methode
$20$ billes de même chance ; compter les dorées.
:::

::: etape
$4$ dorées sur $4 + 16 = 20$.
:::

[IMAGE:tr3600_q1_corrige]

::: resultat
$\dfrac{1}{5} = 0{,}2 = 20\,\%$.
:::

::: attention Erreur fréquente
Écrire « $4$ sur $16$ » en oubliant les dorées dans le total.
:::

## Question 2 : La probabilité de perdre

::: methode
Perdre est le contraire de gagner.
:::

::: etape
$1 - \dfrac{1}{5} = \dfrac{4}{5}$ ; ou $\dfrac{16}{20}$.
:::

::: resultat
$0{,}8 = 80\,\%$.
:::

::: attention Erreur fréquente
Penser que gagner et perdre ont chacun une chance sur deux.
:::

## Question 3 : Prévision et observation

::: methode
Prévision : probabilité $\times$ tirages. Fréquence : gagnants sur tirages.
:::

::: etape
$200 \div 5 = 40$ ; $\dfrac{43}{200} = 0{,}215$.
:::

[IMAGE:tr3600_q3_corrige]

::: resultat
Environ $40$ prévus, $43$ observés : très proche.
:::

::: attention Erreur fréquente
Crier au truquage parce qu'on n'a pas exactement $40$.
:::

## Question 4 : Une chance sur quatre

::: methode
Le total doit valoir $4$ fois les dorées.
:::

::: etape
$4 \times 4 = 16$ billes, donc $12$ grises : on en retire $16 - 12 = 4$.
:::

[IMAGE_2]

::: resultat
Retirer $4$ billes grises : $\dfrac{4}{16} = \dfrac{1}{4}$.
:::

::: attention Erreur fréquente
Retirer des billes dorées.
:::

## Question 5 : Une bille dorée de plus

::: methode
Recalculer, puis comparer à $0{,}2$ et $0{,}25$.
:::

::: etape
$\dfrac{5}{21} \approx 0{,}24$.
:::

[IMAGE:tr3600_q5_corrige]

::: resultat
Elle augmente, sans atteindre $0{,}25$.
:::

::: attention Erreur fréquente
Garder $20$ billes au total après l'ajout.
:::

::: retenir
On change une probabilité par les favorables **ou** par le total, et on recalcule.
:::
"""

ALT = {
    "cours_favorables": "Les 8 billes du sac en ligne : les 3 rouges sont entourées ; 3 sur 8.",
    "cours_ecritures": "Carré de 100 cases dont un quart, 25 cases, est colorié : 1/4 = 25/100 = 0,25 = 25 %.",
    "cours_contraire": "Les 8 billes : 3 rouges (3/8) et 5 qui ne sont pas rouges (5/8) ; 3/8 + 5/8 = 1.",
    "cours_memoire": "Cinq pièces tombées sur pile, puis un lancer inconnu : face a toujours une chance sur deux.",
    "tr3588_enonce": "Les six faces d'un dé équilibré, numérotées de 1 à 6.",
    "tr3590_enonce": "Un dé en perspective : le 1 devant, le 2 dessus, le 3 sur le côté.",
    "tr3596_enonce": "Sac A : 3 rouges et 2 bleues ; sac B : 5 rouges et 3 bleues ; sac C : 6 rouges et 4 bleues.",
    "tr3594_enonce": "Vingt cartes numérotées de 1 à 20.",
    "tr3597_enonce": "Une pièce : côté pile et côté face.",
    "tr3602_enonce": "Règle du jeu : Lina gagne avec 1 ou 2, Tom avec 4, 5 ou 6 ; avec 3, on relance.",
    "tr3588_q2_corrige": "Obtenir 7 : aucune face, impossible ; obtenir entre 1 et 6 : les six faces, certain.",
    "tr3588_q3_corrige": "Faces favorables en vert : B, le 6 (1/6) ; C, 2, 4, 6 (1/2) ; D, de 2 à 6 (5/6).",
    "tr3588_q5_corrige": "Le 1 en orange, les faces 2 à 6 en vert : 1/6 + 5/6 = 1.",
    "tr3589_q2_corrige": "Les 10 billes : les 3 rouges entourées ; 3/10 = 0,3 = 30 %.",
    "tr3589_q5_corrige": "Bande de 100 % : rouge 30 %, bleue 20 %, verte 50 % ; 0,3 + 0,2 + 0,5 = 1.",
    "tr3590_q3_corrige": "Faces 5 et 6 en vert, le 4 en orange non compté : 2/6 = 1/3.",
    "tr3590_q4_corrige": "Au moins 2 : faces 2 à 6, 5/6 ; au plus 2 : faces 1 et 2, 2/6.",
    "tr3591_q1_corrige": "Les 8 secteurs en ligne, les rouges 1, 3 et 6 encadrés en vert : 3/8.",
    "tr3591_q5_corrige": "Les secteurs bleus 2, 5 et 7 en pointillés ; les 5 autres encadrés : 5/8.",
    "tr3599_q4_corrige": "Les 40 tours partagés en deux moitiés : environ 20 fois jaune, environ 20 fois rouge ou bleu.",
    "tr3599_q5_corrige": "Roue équitable : trois secteurs de 120°, jaune, rouge et bleu.",
    "tr3596_q4_corrige": "Deux bandes de même longueur : sac A, 3 rouges sur 5 ; sac C, 6 rouges sur 10 ; même part, 0,6.",
    "tr3596_q5_corrige": "Sur une droite graduée : A et C à 0,6, B à 0,625, le sac A avec une rouge de plus vers 0,67.",
    "tr3594_q1_corrige": "Cartes de 1 à 20 : 5, 10, 15 et 20 en vert ; 4/20 = 1/5 = 20 %.",
    "tr3594_q4_corrige": "Cartes de 1 à 20 : les 11 cartes de 10 à 20 en vert ; 11/20 = 55 %.",
    "tr3597_q3_corrige": "Dix lancers : 7 pile et 3 face ; 0,7.",
    "tr3597_q5_corrige": "Bande de 1 000 lancers : 497 pile et 503 face ; la moitié, 500, est tout près.",
    "tr3602_q3_corrige": "Faces 1, 2, 3 pour Lina et 4, 5, 6 pour Tom : 3/6 chacun.",
    "tr3602_q4_corrige": "Quatre résultats perdants pour Tom, puis un lancer inconnu : toujours 3 faces sur 6.",
    "tr3600_q1_corrige": "Les 20 billes en 4 groupes de 5, une dorée par groupe : 1/5 = 20 %.",
    "tr3600_q3_corrige": "Gagnants sur 200 tirages : 40 prévus, 43 observés.",
    "tr3600_q5_corrige": "Sur une droite graduée de 0,15 à 0,3 : avant 0,2 ; après 5/21, vers 0,24 ; une chance sur quatre à 0,25.",
}
