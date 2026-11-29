"""Rédaction initiale unique. Les fichiers finaux relus font foi."""
from pathlib import Path
D=Path(__file__).resolve().parent
def write(n,t):(D/n).write_text(t.strip()+'\n',encoding='utf-8')
write('cours_362.txt',r'''Titre: Poser les calculs en euros

<!-- optitab:1 -->
::: objectifs
- Poser une addition ou une soustraction de montants en euros.
- Aligner les euros, les centimes et les virgules.
- Expliquer une retenue ou un échange avec la monnaie.
- Vérifier le résultat en centimes ou avec l’opération inverse.
:::

## I. Préparer les montants

Deux achats coûtent 12,75 € et 4,60 €. Pour trouver le total, on peut poser une addition. On place les euros sous les euros et les centimes sous les centimes.

[IMAGE_1]

::: methode Aligner les mêmes valeurs
Les virgules doivent être l’une sous l’autre. On écrit les deux chiffres des centimes. Par exemple, 8 € peuvent s’écrire 8,00 € ; 68 c s’écrivent 0,68 €.
:::

## II. Additionner et comprendre la retenue

On calcule de droite à gauche. Dans notre addition, cinq centimes et zéro centime donnent cinq centimes. Sept dizaines de centimes et six dizaines de centimes donnent treize dizaines de centimes.

[IMAGE_2]

::: etape Échanger pour continuer
Treize dizaines de centimes font 130 c. On garde trois dizaines de centimes et on échange les cent autres contre 1 €. Cette retenue rejoint les euros.
Pour les euros à l’unité, on calcule $2+4+1=7$. Il reste la dizaine d’euros du premier montant.
:::

::: resultat
Le total est de 17,35 €.
:::

::: methode Vérifier en centimes
12,75 € représentent 1 275 c et 4,60 € représentent 460 c.
$$1275+460=1735.$$
On retrouve 1 735 c, soit 17,35 €.
:::

## III. Ajouter des montants écrits différemment

Pour réunir 143 €, 3,67 € et 54 c, on prépare trois écritures en euros : 143,00 €, 3,67 € et 0,54 €. On les place dans les mêmes colonnes.

[IMAGE_3]

::: attention Garder l’unité
68 c ne se placent pas comme 68 €. Il faut d’abord écrire 0,68 €. Un montant sans centimes garde deux zéros après la virgule pour poser le calcul.
:::

## IV. Soustraire avec des échanges

Un achat coûte 3,65 €. On dispose de 10 €. Pour chercher ce qui reste, on pose $10,00-3,65$ en gardant les virgules alignées.

[IMAGE_4]

::: methode Décomposer sans changer la valeur
On peut échanger les 10 € pour obtenir neuf euros, neuf dizaines de centimes et dix centimes. Cette décomposition vaut toujours 10 € :
$$900+90+10=1000.$$
Dans le calcul complété, les nombres verts au-dessus indiquent ce qui reste dans les colonnes après ces échanges.
:::

[IMAGE_5]

::: etape Retirer colonne par colonne
Dans les centimes, $10-5=5$. Dans les dizaines de centimes, $9-6=3$. Dans les euros à l’unité, $9-3=6$.
:::

::: resultat
Il reste 6,35 €.
:::

## V. Vérifier le sens et le résultat

Le reste doit être inférieur aux 10 € du départ. On peut retrouver le montant de départ en ajoutant le reste au prix.

[IMAGE_6]

::: methode Utiliser l’opération inverse
En centimes, on vérifie :
$$635+365=1000.$$
Le prix de 3,65 € et le reste de 6,35 € redonnent bien les 10 € de départ.
:::

::: retenir Pour réussir
Choisir l’opération qui correspond à la question. Écrire tous les montants en euros, avec deux chiffres de centimes. Aligner les virgules. Calculer de droite à gauche en gardant les retenues et les échanges. Donner l’unité du résultat puis vérifier.
:::
''')
write('fiche_300.txt',r'''Titre: Poser les calculs en euros

<!-- optitab:1 -->
::: methode Préparer
Écrire 8 € sous la forme 8,00 € et 68 c sous la forme 0,68 €. Aligner les virgules : euros sous les euros, centimes sous les centimes.
:::

[IMAGE_1]

::: methode Additionner
Calculer de droite à gauche. Dix centimes forment une dizaine de centimes ; cent centimes forment un euro. Reporter chaque retenue dans la colonne suivante.
:::

::: methode Soustraire
Si une colonne ne permet pas de retirer la quantité demandée, échanger une unité de la colonne de gauche contre dix unités de la colonne considérée. On ne change pas la valeur totale.
:::

::: retenir Vérifier
Exprimer les montants en centimes pour contrôler. Pour une soustraction, ajouter le résultat au montant retiré : on doit retrouver le montant de départ.
:::

::: attention
Une virgule alignée aide à garder les bonnes valeurs. Ne pas oublier les retenues. Ne pas confondre 68 c et 68 €. Écrire le symbole € dans la réponse.
:::
''')
EX=[]
def ex(i,title,statement,questions,steps,error,difficulty='medium',image_step=2):
 t=f'=== {title}\nId: {i}\nDifficulté: {difficulty}\n\nÉnoncé:\n<!-- optitab:1 -->\n{statement}\n\n[IMAGE_1]\n\n'
 t+='\n'.join(f'{j}. {q}' for j,q in enumerate(questions,1))+'\n\nÉtapes:\n<!-- optitab:1 -->\n'
 for j,(heading,method,reason,result,short) in enumerate(steps,1):
  t+=f'\n## Question {j} : {heading}\n\n::: methode\n{method}\n:::\n\n::: etape Raisonnement\n{reason}'
  if j==image_step:t+='\n\n[IMAGE_2]'
  t+=f'\n:::\n\n::: resultat\n{result}\n:::\n'
 t+=f'\n::: attention Erreur fréquente\n{error}\n:::\n\nSolution:\n<!-- optitab:1 -->\n'
 t+='\n'.join(f'{j}. {s[4]}' for j,s in enumerate(steps,1))+'\n\n===\n';EX.append(t)
ex(4860,'Découverte - Poser une première addition de prix',
'Deux articles coûtent 4,56 € et 15,30 €. On cherche le prix total.',
['Recopier l’addition en plaçant les virgules l’une sous l’autre.', 'Effectuer l’addition en expliquant les colonnes des centimes.', 'Vérifier le résultat en centimes.'],[
('Préparer les colonnes','Placer les mêmes valeurs l’une sous l’autre.','On place 4,56 € au-dessus de 15,30 €. Les unités d’euro sont alignées, ainsi que les dizaines de centimes et les centimes.','L’addition est correctement posée.','Virgules alignées : 4,56 € et 15,30 €.'),
('Calculer de droite à gauche','Commencer par les centimes.',r'Centimes : $6+0=6$. Dizaines de centimes : $5+3=8$. Euros à l’unité : $4+5=9$. Dizaines d’euros : il reste 1.','Le prix total est de 19,86 €.','19,86 €.'),
('Contrôler en centimes','Échanger chaque euro contre cent centimes.',r'4,56 € donnent 456 c ; 15,30 € donnent 1 530 c. On calcule $456+1530=1986$, soit 19,86 €.','La vérification confirme le total.','456 + 1 530 = 1 986 c.')
], 'Le résultat garde deux chiffres de centimes et l’unité €.', 'easy')
ex(4861,'Entraînement - Ajouter un montant en euros entiers',
'On réunit 43,45 € et 68 €. Il faut préparer les deux montants avant de les additionner.',
['Écrire 68 € avec deux chiffres de centimes et poser l’addition.', 'Effectuer l’addition en expliquant la retenue.', 'Vérifier avec les montants en centimes.'],[
('Compléter le montant entier','Les centimes absents s’écrivent avec deux zéros.','On écrit 68,00 €. On aligne 43,45 € et 68,00 € sur leurs virgules.','Le second montant s’écrit 68,00 €.','68,00 €.'),
('Garder la retenue des euros','Additionner de droite à gauche.',r'Les centimes donnent 45 c. Pour les euros à l’unité, $3+8=11$ : on écrit 1 et on retient une dizaine d’euros. Pour les dizaines d’euros, $4+6+1=11$ : on écrit 1 et on garde une centaine d’euros.','Le total est de 111,45 €.','111,45 €.'),
('Contrôler la somme','Exprimer tous les montants en centimes.',r'43,45 € valent 4 345 c ; 68 € valent 6 800 c. On vérifie $4345+6800=11145$.','Les 11 145 c correspondent bien à 111,45 €.','4 345 + 6 800 = 11 145 c.')
], 'Les 68 euros se placent dans les colonnes des euros, pas dans celles des centimes.')
ex(4862,'Entraînement - Ajouter des centimes à un prix',
'Un prix de 7,85 € augmente de 68 c. On cherche le nouveau montant.',
['Écrire les 68 c en euros pour poser l’addition.', 'Effectuer le calcul en expliquant les deux retenues.', 'Vérifier le montant obtenu en centimes.'],[
('Garder la valeur des centimes','Préparer une écriture en euros.','Soixante-huit centimes s’écrivent 0,68 €. On pose donc 7,85 € et 0,68 € avec les virgules alignées.','On ajoute 0,68 €.','0,68 €.'),
('Effectuer les échanges','Commencer par les centimes et reporter chaque retenue.',r'Centimes : $5+8=13$, on écrit 3 et on retient une dizaine de centimes. Dizaines de centimes : $8+6+1=15$, on écrit 5 et on retient 1 €. Euros : $7+0+1=8$.','Le nouveau montant est de 8,53 €.','8,53 €.'),
('Contrôler le calcul','Compter directement les centimes.',r'7,85 € valent 785 c. On ajoute les 68 c : $785+68=853$. Cela donne 8,53 €.','La vérification confirme le résultat.','785 + 68 = 853 c.')
], 'La retenue change de colonne, mais elle garde sa valeur : dix centimes ou cent centimes selon l’échange.')
ex(4863,'Entraînement - Réunir trois sommes écrites différemment',
'Trois sommes sont de 143 €, 3,67 € et 54 c. On veut les réunir.',
['Préparer les trois écritures en euros et poser l’addition.', 'Calculer la somme totale.', 'Vérifier en centimes.'],[
('Préparer les unités','Écrire les trois montants en euros.','143 € s’écrivent 143,00 € ; 3,67 € garde son écriture ; 54 c s’écrivent 0,54 €. On aligne les trois virgules.','Les trois lignes sont 143,00 €, 3,67 € et 0,54 €.','143,00 € ; 3,67 € ; 0,54 €.'),
('Ajouter les trois lignes','Reporter les retenues dans la colonne suivante.',r'Centimes : $0+7+4=11$, on écrit 1 et on retient une dizaine de centimes. Dizaines de centimes : $0+6+5+1=12$, on écrit 2 et on retient 1 €. Euros à l’unité : $3+3+0+1=7$. Les dizaines et centaines d’euros restent 4 et 1.','La somme est de 147,21 €.','147,21 €.'),
('Vérifier les trois montants','Passer aux centimes.',r'On réunit 14 300 c, 367 c et 54 c. On calcule $14300+367+54=14721$, soit 147,21 €.','Les deux calculs concordent.','14 300 + 367 + 54 = 14 721 c.')
], 'Un montant en centimes est converti avant d’être placé dans l’addition en euros.')
ex(4864,'Entraînement - Calculer une différence de prix',
'Un article coûte 74,56 € et un autre 15,30 €. On cherche de combien le premier est plus cher.',
['Choisir l’opération et la poser.', 'Calculer la différence en expliquant l’échange dans les euros.', 'Vérifier le résultat par une addition.'],[
('Chercher un écart','Retirer le plus petit prix du plus grand.','On pose 74,56 € moins 15,30 €, avec les virgules alignées. Le résultat doit être inférieur à 74,56 €.','Il faut effectuer une soustraction.','74,56 € moins 15,30 €.'),
('Échanger une dizaine d’euros','Calculer les centimes puis les euros.',r'Centimes : $6-0=6$. Dizaines de centimes : $5-3=2$. Dans les euros, on ne peut pas retirer 5 de 4. On échange une dizaine d’euros : il reste six dizaines et quatorze euros à l’unité. Puis $14-5=9$ et $6-1=5$.','La différence est de 59,26 €.','59,26 €.'),
('Retrouver le grand prix','Ajouter la différence au petit prix.',r'En centimes, on vérifie $5926+1530=7456$. On retrouve 74,56 €.','La différence est correcte.','59,26 € et 15,30 € redonnent 74,56 €.')
], 'L’échange prend une dizaine d’euros : les sept dizaines deviennent six, pendant que les quatre euros à l’unité deviennent quatorze.')
ex(4865,'Entraînement - Échanger un euro pour retirer des centimes',
'On calcule 74,36 € moins 12,50 €. Les deux montants ont été écrits avec deux chiffres de centimes.',
['Expliquer pourquoi un échange est nécessaire dans les centimes.', 'Poser et effectuer la soustraction.', 'Vérifier en ajoutant le résultat au montant retiré.'],[
('Repérer la difficulté','Comparer les dizaines de centimes à retirer.','Dans 36 c, on ne peut pas retirer 50 c. On échange un euro contre 100 c : les 74 € deviennent 73 €, et les centimes disponibles deviennent 136 c.','On échange 1 € contre 100 c.','Il faut retirer 50 c de 136 c après l’échange.'),
('Retirer dans chaque colonne','Utiliser la décomposition après échange.',r'Centimes : $6-0=6$. Dizaines de centimes : $13-5=8$. Euros à l’unité : $3-2=1$. Dizaines d’euros : $7-1=6$.','Le résultat est de 61,86 €.','61,86 €.'),
('Contrôler avec l’addition','Retrouver le montant du départ.',r'En centimes : $6186+1250=7436$. Cela correspond à 74,36 €.','L’addition confirme la soustraction.','61,86 € et 12,50 € redonnent 74,36 €.')
], 'Après l’échange, on doit aussi diminuer les euros disponibles ; on ne peut pas garder 74 euros et ajouter 100 c.')
ex(4866,'Problème - Contrôler un ticket de caisse',
'Une classe achète un jeu à 18,75 € et un album à 9,85 €. Le ticket affiche un total de 27,60 €. On veut contrôler ce ticket.',
['Choisir l’opération permettant de contrôler le total et la poser.', 'Calculer le vrai total. Le ticket est-il correct ?', 'Expliquer quelle retenue oubliée peut produire le total imprimé, puis calculer l’écart.'],[
('Réunir les deux achats','Le total se trouve avec une addition.','On pose 18,75 € plus 9,85 €, avec les virgules alignées.','L’opération de contrôle est une addition.','18,75 € plus 9,85 €.'),
('Calculer le total exact','Reporter toutes les retenues.',r'Centimes : $5+5=10$, on écrit 0 et on retient une dizaine de centimes. Dizaines de centimes : $7+8+1=16$, on écrit 6 et on retient 1 €. Euros : $8+9+1=18$, puis la dizaine retenue rejoint la dizaine déjà présente.','Le vrai total est de 28,60 €. Le ticket est faux.','28,60 € ; le ticket est faux.'),
('Retrouver l’erreur','Observer la retenue qui passe des centimes aux euros.',r'Les 75 c et 85 c donnent 160 c, soit 1 € et 60 c. Oublier cet euro retenu peut donner 27,60 € au lieu de 28,60 €. En centimes, l’écart vaut $2860-2760=100$, soit 1 €.','Le ticket a oublié un euro dans le total.','Oubli possible : 1 € retenu ; écart de 1 €.')
], 'Une retenue représente une vraie quantité : elle ne peut pas disparaître.')
ex(4867,'Problème - Payer deux objets avec vingt euros',
'On achète un objet à 12,45 € et un autre à 6,80 €. On paie avec un billet de 20 €.',
['Calculer le prix total en posant l’addition.', 'Calculer la monnaie à rendre en posant une soustraction.', 'Vérifier le paiement en centimes.'],[
('Réunir les prix','Additionner les deux achats.',r'Centimes : $5+0=5$. Dizaines de centimes : $4+8=12$, on écrit 2 et on retient 1 €. Euros à l’unité : $2+6+1=9$. Il reste la dizaine d’euros. Le total est donc de 19,25 €.','Les achats coûtent 19,25 €.','19,25 €.'),
('Chercher ce qui revient','Retirer le total du montant versé.',r'On pose 20,00 € moins 19,25 €. Après échanges, on dispose d’une dizaine d’euros, de neuf euros à l’unité, de neuf dizaines de centimes et de dix centimes. On retire : $10-5=5$, $9-2=7$, $9-9=0$ et $1-1=0$.','Il faut rendre 0,75 €, soit 75 c.','0,75 €, soit 75 c.'),
('Retrouver le billet','Réunir le prix et la monnaie rendue.',r'En centimes, les achats font $1245+680=1925$. Puis $1925+75=2000$. On retrouve les 20 € du billet.','Le paiement est vérifié.','1 925 + 75 = 2 000 c.')
], 'La soustraction utilise le prix total des deux objets ; retirer un seul prix ne donne pas la monnaie finale.')
ex(4868,'Synthèse - Réparer un mauvais alignement',
'Noé veut ajouter 68 c à 43,45 €. Sur son brouillon, il place 68,00 dans la deuxième ligne de l’addition en euros. Son calcul est à vérifier.',
['Expliquer l’erreur et écrire correctement le second montant en euros.', 'Réparer l’addition posée et calculer le bon total.', 'Vérifier en centimes et expliquer comment éviter cette erreur.'],[
('Lire l’unité avant de placer','Distinguer centimes et euros.','68,00 € représentent soixante-huit euros. Noé devait ajouter soixante-huit centimes, soit 0,68 €.','Le second montant doit être 0,68 €.','68 c s’écrivent 0,68 €.'),
('Aligner les bonnes valeurs','Placer 0,68 sous 43,45, virgules alignées.',r'Centimes : $5+8=13$, on écrit 3 et on retient une dizaine de centimes. Dizaines de centimes : $4+6+1=11$, on écrit 1 et on retient 1 €. Euros à l’unité : $3+0+1=4$. On garde les quatre dizaines d’euros.','Le total correct est de 44,13 €.','44,13 €.'),
('Contrôler les unités','Compter les centimes sans changer leur valeur.',r'43,45 € valent 4 345 c. On vérifie $4345+68=4413$, soit 44,13 €. Avant de poser un calcul en euros, on prépare chaque montant dans cette unité.','L’unité et les virgules doivent être vérifiées ensemble.','4 345 + 68 = 4 413 c ; convertir avant de poser.')
], 'Aligner des chiffres ne suffit pas si le montant a été écrit dans la mauvaise unité.','hard')
write('exercices.txt','\n'.join(EX))
write('exercices_retires.txt','')
print('361 : cours, fiche, neuf exercices et 27 questions.')
