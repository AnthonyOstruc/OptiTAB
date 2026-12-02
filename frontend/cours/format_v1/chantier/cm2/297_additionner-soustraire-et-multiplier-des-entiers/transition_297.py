# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 297 (CM2, 01/12) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). Le CM2 avait déjà 10 exercices : aucun retrait.
# verif_297_origine : toutes les égalités des textes (y compris énoncés), opérations posées, figures, une méthode et
# un résultat par question, dix « À retenir », montants inséparables de €.
SAUVEGARDE = "avant_transition_20261130"

ENONCE = {3979: "tr3979_enonce", 3988: "tr3988_enonce"}

ETAPES = {}

ETAPES[3969] = r"""
## Question 1 : Prévoir le total

::: methode
Arrondir chaque nombre, puis ajouter.
:::

::: etape
$38\,500+7\,900=46\,400$.
:::

[IMAGE:tr3969_q1_corrige]

::: resultat
Environ $46\,400$ affiches.
:::

::: attention Erreur fréquente
Arrondir un seul des deux nombres.
:::

## Question 2 : Additionner et échanger

::: methode
Aligner les rangs ; chaque retenue vaut dix.
:::

::: etape
Unités : $6+9=15$, on écrit $5$, retenue $1$. Dizaines : $7+5+1=13$, on écrit $3$, retenue $1$.
:::

[IMAGE_2]

::: resultat
$46\,335$ affiches.
:::

::: attention Erreur fréquente
Oublier d'ajouter la retenue dans la colonne suivante.
:::

## Question 3 : Contrôler la somme

::: methode
Une soustraction défait l'addition.
:::

::: etape
$46\,335-7\,859=38\,476$ ; et $46\,335$ est proche de $46\,400$.
:::

::: resultat
Le total est cohérent : $46\,335-7\,859=38\,476$.
:::

::: attention Erreur fréquente
Exiger que l'estimation soit égale au résultat exact.
:::

## Question 4 : Le total des deux jours

::: methode
Ajouter la production du lendemain.
:::

::: etape
$46\,335+9\,665=56\,000$.
:::

[IMAGE_3]

::: resultat
$56\,000$ affiches.
:::

::: attention Erreur fréquente
Ajouter $9\,665$ à la seule production du matin.
:::

::: retenir
Estimer, poser en alignant les rangs, vérifier par l'opération inverse.
:::
"""

ETAPES[3970] = r"""
## Question 1 : Préparer les échanges

::: methode
Quand un chiffre est trop petit, échanger avec le rang de gauche.
:::

::: etape
$70\,200$ devient $6$ dizaines de mille, $9$ milliers, $11$ centaines, $10$ dizaines et $0$ unité.
:::

::: resultat
Les échanges gardent la même quantité, $70\,200$.
:::

::: attention À vérifier
Un zéro ne peut rien donner : on va chercher l'échange plus à gauche.
:::

## Question 2 : Retirer dans chaque rang

::: methode
Retirer rang par rang.
:::

::: etape
Dizaines : $10-6=4$ ; centaines : $11-4=7$ ; milliers : $9-2=7$ ; dizaines de mille : $6$.
:::

[IMAGE_2]

::: resultat
$67\,740$ étiquettes.
:::

::: attention Erreur fréquente
Retirer le petit chiffre du grand dans chaque colonne, sans échange.
:::

## Question 3 : Reconstituer le stock initial

::: methode
Ajouter le reste et ce qui a été utilisé.
:::

::: etape
$67\,740+2\,460=70\,200$.
:::

[IMAGE:tr3970_q3_corrige]

::: resultat
On retrouve le stock de départ : la soustraction est juste.
:::

::: attention Erreur fréquente
Vérifier en refaisant la même soustraction.
:::

## Question 4 : Une livraison

::: methode
Ajouter la livraison au stock restant.
:::

::: etape
$67\,740+2\,260=70\,000$.
:::

[IMAGE_3]

::: resultat
$70\,000$ étiquettes.
:::

::: attention Erreur fréquente
Ajouter la livraison au stock initial $70\,200$.
:::

::: retenir
Un échange garde la même quantité ; on vérifie par une addition.
:::
"""

ETAPES[3971] = r"""
## Question 1 : Calculer les deux produits partiels

::: methode
$26=6+20$ : deux produits partiels.
:::

::: etape
$407\times6=2\,442$, avec la retenue de $7\times6=42$ ; $407\times20=8\,140$.
:::

[IMAGE_2]

::: resultat
$2\,442$ et $8\,140$.
:::

::: attention Erreur fréquente
Calculer $407\times2$ et oublier le zéro des dizaines.
:::

## Question 2 : Réunir les produits partiels

::: methode
Additionner les deux lignes.
:::

::: etape
$2\,442+8\,140=10\,582$.
:::

[IMAGE_3]

::: resultat
$407\times26=10\,582$.
:::

::: attention À vérifier
La deuxième ligne commence au rang des dizaines.
:::

## Question 3 : Changer de décomposition

::: methode
Décomposer l'autre facteur : $407=400+7$.
:::

::: etape
$400\times26=10\,400$ ; $7\times26=182$.
:::

[IMAGE:tr3971_q3_corrige]

::: resultat
$10\,400+182=10\,582$ : le même résultat.
:::

::: attention Erreur fréquente
Oublier le produit $7\times26$.
:::

## Question 4 : Un produit voisin

::: methode
$25$ fois, c'est une fois de moins que $26$ fois.
:::

::: etape
$10\,582-407=10\,175$.
:::

[IMAGE_4]

::: resultat
$407\times25=10\,175$.
:::

::: attention Erreur fréquente
Retirer $1$ au lieu de retirer $407$.
:::

::: retenir
Un produit posé : un produit partiel par chiffre, puis leur somme.
:::
"""

ETAPES[3979] = r"""
## Question 1 : Ajouter près d'une dizaine

::: methode
Compléter à la dizaine ronde.
:::

::: etape
$457+3=460$, puis $460+5=465$ ; et $457+19=476$.
:::

[IMAGE_1]

::: resultat
$465$ ; $476$.
:::

::: attention Erreur fréquente
Ajouter $19$ comme $20$ sans retirer $1$.
:::

## Question 2 : Retirer près d'un nombre rond

::: methode
Retirer un nombre rond, puis compenser.
:::

::: etape
$623-18=623-20+2=605$ ; $623-100+1=524$.
:::

[IMAGE:297_cours_compense]

::: resultat
$605$ ; $524$.
:::

::: attention À vérifier
On a retiré trop : on rend ce surplus en l'ajoutant.
:::

## Question 3 : Former des centaines

::: methode
Grouper les nombres qui font des centaines rondes.
:::

::: etape
$178+22=200$ ; $42+58=100$.
:::

[IMAGE:tr3979_q3_corrige]

::: resultat
$300$.
:::

::: attention Erreur fréquente
Calculer dans l'ordre sans voir les paires.
:::

## Question 4 : Mobiliser les tables et les doubles

::: methode
Les tables, les doubles et les moitiés.
:::

::: etape
$8+7=15$ ; $10=7+3$ ; $7\times6=42$ ; $9\times6=54$.
:::

[IMAGE_2]

::: resultat
$7$ ; $3$ ; $6$ ; $54$. Doubles : $150$ et $1\,200$. Moitiés : $60$ et $600$.
:::

::: attention Erreur fréquente
Confondre le double et la moitié.
:::

## Question 5 : Reconnaître des produits utiles

::: methode
La table de $25$ ; les paires de facteurs, dans l'ordre.
:::

::: etape
$25$, $50$, $75$, $100$ ; $60=1\times60=2\times30=3\times20=4\times15=5\times12=6\times10$.
:::

::: resultat
Multiples : $25$, $50$, $75$, $100$. Six paires de facteurs de $60$.
:::

::: attention Erreur fréquente
Oublier une paire en sautant $4$ ou $5$.
:::

::: retenir
De tête : nombres ronds, compensation et regroupements.
:::
"""

ETAPES[3978] = r"""
## Question 1 : Regrouper les facteurs

::: methode
Choisir d'abord un produit facile.
:::

::: etape
$4\times25=100$, puis $100\times37=3\,700$.
:::

[IMAGE:tr3978_q1_corrige]

::: resultat
$3\,700$.
:::

::: attention Erreur fréquente
Commencer par $4\times37$ : le calcul est plus long.
:::

## Question 2 : Décomposer les répétitions

::: methode
$102=100+2$.
:::

::: etape
$18\times100=1\,800$ (cent répétitions) ; $18\times2=36$ (deux répétitions).
:::

[IMAGE_2]

::: resultat
$18\times102=1\,836$.
:::

::: attention Erreur fréquente
Oublier les deux répétitions et répondre $1\,800$.
:::

## Question 3 : Expliquer les rangs

::: methode
Multiplier les chiffres non nuls, puis écrire les zéros.
:::

::: etape
$7\times8=56$ et quatre zéros ; $6\times3=18$ et quatre zéros.
:::

::: resultat
$700\times800=560\,000$ ; $60\times3\,000=180\,000$.
:::

::: attention Erreur fréquente
N'écrire que deux zéros : $5\,600$.
:::

## Question 4 : Un produit astucieux

::: methode
$48=4\times12$.
:::

::: etape
$25\times4=100$, puis $100\times12=1\,200$.
:::

[IMAGE_3]

::: resultat
$25\times48=1\,200$.
:::

::: attention Erreur fréquente
Calculer $25\times4$ et oublier le facteur $12$.
:::

::: retenir
On change l'ordre ou on décompose pour obtenir des produits faciles.
:::
"""

ETAPES[3980] = r"""
## Question 1 : Calculer A

::: methode
Le groupe entre parenthèses d'abord.
:::

::: etape
$14+8=22$ ; $6\times22=132$.
:::

[IMAGE:tr3980_q1_corrige]

::: resultat
$A=132$.
:::

::: attention Erreur fréquente
Calculer $6\times14$ puis ajouter $8$ : on trouve $92$.
:::

## Question 2 : Calculer B

::: methode
Deux groupes, puis le produit.
:::

::: etape
$25+15=40$ ; $9-6=3$ ; $40\times3=120$.
:::

::: resultat
$B=120$.
:::

::: attention Erreur fréquente
Ignorer les groupes et calculer de gauche à droite.
:::

## Question 3 : Calculer C

::: methode
Du groupe le plus intérieur vers l'extérieur.
:::

::: etape
$12-5=7$ ; $3\times7=21$ ; $50-21=29$.
:::

[IMAGE_2]

::: resultat
$C=29$ ; le groupe intérieur est $(12-5)$.
:::

::: attention Erreur fréquente
Commencer par $50-3$.
:::

## Question 4 : Répéter le bon groupe

::: methode
Chaque enfant achète un carnet et un feutre.
:::

::: etape
$7+9=16$ ; $3\times16=48$.
:::

[IMAGE_3]

::: resultat
$3\times(7+9)=48$ €.
:::

::: attention Erreur fréquente
Choisir $(3\times7)+9$ : le feutre ne serait compté qu'une fois.
:::

::: retenir
Des parenthèses : un groupe que l'on calcule d'abord.
:::
"""

ETAPES[3983] = r"""
## Question 1 : Remonter les prêts

::: methode
Remonter le temps : ajouter ce qui a été prêté.
:::

::: etape
$2\,840+875=3\,715$.
:::

::: resultat
$3\,715$ livres.
:::

::: attention Erreur fréquente
Retirer $875$ au lieu de l'ajouter.
:::

## Question 2 : Remonter la livraison

::: methode
Retirer la livraison.
:::

::: etape
$3\,715-1\,250=2\,465$.
:::

[IMAGE_2]

::: resultat
$2\,465$ livres.
:::

::: attention Erreur fréquente
Ajouter la livraison en remontant le récit.
:::

## Question 3 : Contrôler dans le sens du récit

::: methode
Refaire les deux actions dans l'ordre.
:::

::: etape
$2\,465+1\,250=3\,715$ ; $3\,715-875=2\,840$.
:::

::: resultat
On retrouve $2\,840$ livres : c'est juste.
:::

::: attention Erreur fréquente
Vérifier avec les calculs qui ont servi à remonter.
:::

## Question 4 : Plus de prêts

::: methode
$125$ livres prêtés en plus : $125$ de moins en rayon.
:::

::: etape
$2\,840-125=2\,715$.
:::

[IMAGE_3]

::: resultat
$2\,715$ livres.
:::

::: attention Erreur fréquente
Ajouter $125$.
:::

::: retenir
Pour remonter, opérations inverses, dans l'ordre inverse.
:::
"""

ETAPES[3984] = r"""
## Question 1 : Les photos de Léa

::: methode
« Trois fois autant » : multiplier par $3$.
:::

::: etape
$128\times3=384$.
:::

::: resultat
$384$ photos.
:::

::: attention Erreur fréquente
Ajouter $3$ au lieu de multiplier.
:::

## Question 2 : Les deux collections réunies

::: methode
Réunir les deux collections.
:::

::: etape
$128+384=512$, soit $4\times128=512$.
:::

[IMAGE_2]

::: resultat
$512$ photos.
:::

::: attention À vérifier
Sam a une part, Léa trois : quatre parts en tout.
:::

## Question 3 : L'écart et le sens des mots

::: methode
L'écart : une différence.
:::

::: etape
$384-128=256$.
:::

[IMAGE:tr3984_q3_corrige]

::: resultat
$256$ photos de plus. $128+3=131$ confond « trois fois autant » et « trois de plus ».
:::

::: attention Erreur fréquente
Répondre $3$ à cause du mot « trois ».
:::

## Question 4 : Les photos de Noé

::: methode
« $64$ de moins » : soustraire.
:::

::: etape
$384-64=320$, et $320>128$.
:::

[IMAGE_3]

::: resultat
$320$ photos : plus que Sam.
:::

::: attention Erreur fréquente
Retirer $64$ aux photos de Sam.
:::

::: retenir
« Fois autant » : un produit ; « de plus », « de moins » : une somme ou une différence.
:::
"""

ETAPES[3988] = r"""
## Question 1 : Limiter les possibilités

::: methode
Comparer le nombre de cahiers à $54$.
:::

::: etape
$5\times10=50$ et $6\times10=60$.
:::

::: resultat
Six lots A donneraient déjà $60$ cahiers, plus que $54$.
:::

::: attention Erreur fréquente
Oublier qu'on veut exactement $54$ cahiers.
:::

## Question 2 : Examiner tous les cas

::: methode
De $0$ à $5$ lots A ; le reste doit être dans la table de $6$.
:::

::: etape
Restes : $54$, $44$, $34$, $24$, $14$, $4$ ; seuls $54$ et $24$ sont dans la table de $6$.
:::

[IMAGE:tr3988_q2_corrige]

::: resultat
$9$ lots B seuls ; ou $3$ lots A et $4$ lots B.
:::

::: attention Erreur fréquente
S'arrêter à la première commande trouvée.
:::

## Question 3 : Choisir le coût minimal

::: methode
Calculer le coût de chaque commande.
:::

::: etape
$9\times12=108$ ; $3\times18+4\times12=54+48=102$.
:::

[IMAGE:tr3988_q3_corrige]

::: resultat
$102$ € avec $3$ lots A et $4$ lots B.
:::

::: attention À vérifier
La recherche est complète : on a testé tous les nombres de lots A.
:::

## Question 4 : Le prix d'un cahier

::: methode
Prix d'un cahier en centimes.
:::

::: etape
$1\,800\div10=180$ ; $1\,200\div6=200$.
:::

[IMAGE_1]

::: resultat
A : $180$ centimes ; B : $200$ centimes. Le lot A est plus avantageux.
:::

::: attention Erreur fréquente
Comparer les prix des lots sans tenir compte du nombre de cahiers.
:::

::: retenir
Une recherche organisée : tester tous les cas, dans l'ordre.
:::
"""

ETAPES[3989] = r"""
## Question 1 : Compter les voyageurs

::: methode
Les élèves, puis toutes les personnes.
:::

::: etape
$3\times24=72$ ; $72+6=78$ ; $80-78=2$.
:::

[IMAGE:tr3989_q1_corrige]

::: resultat
$72$ élèves ; $78$ personnes ; $2$ places libres.
:::

::: attention Erreur fréquente
Oublier les adultes.
:::

## Question 2 : Le prix des activités

::: methode
Le prix par élève, puis pour tous.
:::

::: etape
$4+3=7$ ; $72\times7=504$.
:::

::: resultat
$504$ €.
:::

::: attention À vérifier
Les adultes ne paient pas les activités : on multiplie par $72$, pas par $78$.
:::

## Question 3 : Réunir les dépenses puis calculer le reste

::: methode
Réunir les dépenses, puis soustraire du budget.
:::

::: etape
$420+72\times(4+3)=420+504=924$ ; $1\,000-924=76$.
:::

[IMAGE_2]

::: resultat
$924$ € ; il reste $76$ €.
:::

::: attention Erreur fréquente
Oublier le transport.
:::

## Question 4 : Examiner la proposition

::: methode
Repérer ce qui est répété.
:::

::: etape
$(420+72)\times(4+3)$ répète aussi le transport $7$ fois.
:::

[IMAGE_3]

::: resultat
Le transport, $420$ €, serait compté sept fois.
:::

::: attention Erreur fréquente
Mettre des parenthèses sans réfléchir au sens.
:::

::: retenir
Les parenthèses suivent le sens de la situation.
:::
"""

ALT = {
    "cours_zeros": "5 000 − 1 236 posée : après échanges, 4 milliers, 9 centaines, 9 dizaines, 10 unités ; résultat 3 764.",
    "cours_parentheses": "5 × (12 + 8) : 12 + 8 = 20 puis 100 ; 5 × 12 + 8 : 60 puis 68.",
    "cours_fois10": "34, 340, 3 400, 34 000 : à chaque multiplication par 10, les chiffres avancent d'un rang.",
    "cours_fois5": "48 × 5 : 48 × 10 = 480, puis la moitié, 240.",
    "297_cours_compense": "623 − 99 : on retire 100, puis on rend 1.",
    "tr3979_enonce": "Graduation de 450 à 480, le point 457 et les dizaines rondes.",
    "tr3988_enonce": "Lot A : 10 cahiers à 18 € ; lot B : 6 cahiers à 12 € ; objectif 54 cahiers.",
    "tr3969_q1_corrige": "Saut de 38 500 à 46 400 : estimation 38 500 + 7 900.",
    "tr3970_q3_corrige": "Addition posée 67 740 + 2 460 = 70 200, retenues en vert.",
    "tr3971_q3_corrige": "407 × 26 = 400 × 26 + 7 × 26 = 10 400 + 182 = 10 582.",
    "tr3979_q3_corrige": "178 + 22 = 200 et 42 + 58 = 100 : total 300.",
    "tr3978_q1_corrige": "4 × 25 = 100, puis 100 × 37 = 3 700.",
    "tr3980_q1_corrige": "A = 6 × (14 + 8) = 6 × 22 = 132.",
    "tr3984_q3_corrige": "Sam une part de 128, Léa trois parts : deux parts de plus, 256.",
    "tr3988_q2_corrige": "Tableau de 0 à 5 lots A : restes 54, 44, 34, 24, 14, 4 ; possibles 9 lots B, ou 3 A et 4 B.",
    "tr3988_q3_corrige": "9 lots B : 108 € ; 3 lots A et 4 lots B : 102 €, la moins chère.",
    "tr3989_q1_corrige": "72 élèves, 78 personnes, 2 places libres sur 80.",
}
