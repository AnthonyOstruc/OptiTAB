"""Rédaction initiale : ne pas relancer après la relecture des fichiers finaux."""
from pathlib import Path
import re
D=Path(__file__).resolve().parent
def write(n,t):
 t=re.sub(r'(?<=\d) (?=\d{3}(?!\d))','\u00a0',t)
 t=re.sub(r'(?<=\d) €','\u00a0€',t)
 (D/n).write_text(t.strip()+'\n',encoding='utf-8')
write('cours_348.txt',r'''Titre: Résoudre un problème en une étape

<!-- optitab:1 -->
::: objectifs
- Comprendre l’histoire et la question avant de choisir une opération.
- Chercher le tout, une partie, le départ ou l’écart dans un problème additif.
- Placer la quantité inconnue dans un schéma en barres.
- Calculer, puis répondre avec l’unité et vérifier le sens du résultat.
:::

## I. Organiser sa recherche

Un problème en une étape demande un seul calcul pour répondre à la question de l’histoire. On organise pourtant sa recherche en plusieurs moments : comprendre, représenter, calculer et répondre. Une vérification ne crée pas une nouvelle étape dans l’histoire.

[IMAGE_1]

::: methode Comprendre avant de calculer
Raconter la situation avec ses mots. Dire ce que comptent les nombres et nommer ce qui est cherché. Faire un schéma si cela aide : une barre pour une quantité, des morceaux pour ses parties, deux barres pour comparer. Placer un point d’interrogation sur l’inconnu, puis choisir le calcul.
:::

## II. Chercher le tout ou une partie

Une bibliothèque contient 1 250 livres : 480 documentaires et des romans. Combien y a-t-il de romans ? Le total est connu, mais une partie manque.

[IMAGE_2]

::: methode Trouver la partie manquante
Le tout se compose des documentaires et des romans. Pour trouver les romans, retirer les documentaires du total : 1 250 − 480 = 770. Par exemple, retirer 400 donne 850, puis retirer 80 donne 770.
:::

[IMAGE_3]

::: resultat
Il y a 770 romans. Vérification : 480 + 770 = 1 250 livres.
:::

::: retenir Choisir selon la quantité inconnue
Pour chercher un tout, réunir ses parties par une addition. Pour chercher une partie, enlever l’autre partie du tout par une soustraction. Les mots « tout » et « partie » servent à comprendre les relations, pas à réciter une opération sans lire la question.
:::

## III. Retrouver une quantité de départ

Après avoir donné 275 cartes, Sami en possède encore 1 038. On cherche combien il en avait avant le don.

::: exemple Reconstituer ce qu’il avait
Les cartes de départ sont celles qui ont été données et celles qui restent. Il faut les réunir : 1 038 + 275 = 1 313 cartes. On peut ajouter 200, puis 75 : 1 038 + 200 = 1 238 ; 1 238 + 75 = 1 313.
:::

[IMAGE_4]

::: attention Un don ne signifie pas toujours soustraire
L’histoire contient un retrait, mais la question demande le départ. On le retrouve ici par une addition. Vérification : 1 313 − 275 = 1 038 cartes après le don.
:::

## IV. Comparer deux quantités

Lina a 650 images, soit 80 images de plus que Noé. Pour chercher la quantité de Noé, on représente une barre plus courte que celle de Lina.

[IMAGE_5]

::: exemple Retirer l’écart pour trouver la petite quantité
650 − 80 = 570 : Noé possède 570 images. Vérification : 570 + 80 = 650. Malgré les mots « de plus », on a fait une soustraction, car on cherchait la petite quantité.
:::

::: retenir Trois inconnues possibles dans une comparaison
- Chercher la grande quantité : ajouter l’écart à la petite.
- Chercher la petite quantité : retirer l’écart de la grande.
- Chercher l’écart : retirer la petite quantité de la grande.
Les mots « de moins » demandent eux aussi de repérer quelle quantité est la plus grande.
:::

## V. Calculer et contrôler

::: methode Donner une réponse à l’histoire
Choisir le calcul mental ou le calcul posé selon les nombres. Expliquer ce que donne le résultat, puis écrire une phrase avec l’unité : livres, cartes, places, euros… Vérifier en réunissant les parties, en rejouant l’action ou en contrôlant la comparaison.
:::

::: rappel Pour les prix
Un euro vaut 100 centimes. On peut calculer en centimes entiers, puis revenir aux euros et centimes.
:::

::: retenir
Lire la question, placer l’inconnu, choisir une opération qui raconte la relation entre les quantités. Le résultat doit être possible dans l’histoire : une partie ne dépasse pas le tout, un prix plus élevé n’est pas le plus petit. Les problèmes de groupes égaux et de partage suivent les mêmes moments de recherche, avec une multiplication ou une division adaptée.
:::
''')
write('fiche_286.txt',r'''Titre: Résoudre un problème en une étape

<!-- optitab:1 -->
::: methode Quatre moments
Comprendre l’histoire et la question. Représenter les quantités et placer ?. Choisir puis effectuer un calcul. Répondre avec l’unité et vérifier.
:::

[IMAGE_1]

::: exemple Tout connu, partie inconnue
Sur 1 250 livres, 480 sont des documentaires ; les autres sont des romans. Le calcul 1 250 − 480 = 770 donne les romans. Vérification : 480 + 770 = 1 250.
:::

::: retenir Selon l’inconnu
Un tout : réunir les parties. Une partie inconnue : retirer la partie connue du tout. Un départ : rejouer l’action à l’envers. Un écart : comparer les deux quantités. Pour retrouver une quantité dans une comparaison, dire d’abord si elle est plus grande ou plus petite.
:::

::: attention Les mots ne suffisent pas
« De plus », « de moins », « donné » ou « reste » ne décident pas seuls de l’opération. Relire la question et le schéma avant de répondre.
:::
''')
EX=[]
def exercise(oid,title,statement,questions,answers,error,level='medium'):
 assert len(questions)==len(answers)==3
 t=f'=== {title}\nId: {oid}\nDifficulté: {level}\n\nÉnoncé:\n<!-- optitab:1 -->\n{statement}\n\n'
 t+='\n'.join(f'{i}. {q}' for i,q in enumerate(questions,1))+'\n\nÉtapes:\n<!-- optitab:1 -->\n'
 for i,(h,m,r,v,short) in enumerate(answers,1):t+=f'\n## Question {i} : {h}\n\n::: methode\n{m}\n:::\n\n::: etape Raisonnement\n{r}\n:::\n\n::: resultat\n{v}\n:::\n'
 t+=f'\n::: attention Erreur fréquente\n{error}\n:::\n\nSolution:\n<!-- optitab:1 -->\n'+'\n'.join(f'{i}. {a[4]}' for i,a in enumerate(answers,1))+'\n\n===\n';EX.append(t)
exercise(4734,'Découverte - Réunir deux collections de cahiers',
'''Une école possède 1 245 cahiers bleus et 876 cahiers rouges. Combien de cahiers possède-t-elle en tout ? Le schéma représente les deux collections.

[IMAGE_1]''',
['Dire ce que comptent les deux nombres et nommer la quantité cherchée.', 'Expliquer où se place le point d’interrogation et choisir une opération.', 'Calculer, répondre avec l’unité et vérifier que le total convient.'],[
('Comprendre les deux données','Chaque nombre désigne une partie du stock.', '1 245 compte les cahiers bleus et 876 les cahiers rouges. Les deux collections sont distinctes ; on cherche tous les cahiers réunis.', 'On cherche le total des cahiers.', '1 245 bleus et 876 rouges ; total à chercher.'),
('Représenter le tout inconnu','Le total comprend les deux parties connues.', 'Le point d’interrogation couvre la barre entière. On choisit l’addition 1 245 + 876, car les deux collections se réunissent.', 'Calcul à effectuer : 1 245 + 876.', 'Additionner les deux parties.'),
('Calculer puis contrôler','Ajouter les centaines, dizaines et unités de 876.', '1 245 + 800 = 2 045 ; 2 045 + 70 = 2 115 ; 2 115 + 6 = 2 121. Le total est plus grand que chacune des deux collections. Vérification : 2 121 − 876 = 1 245.\n\n[IMAGE_2]', 'L’école possède 2 121 cahiers.', '2 121 cahiers ; le total réunit les deux collections.')
], 'On ne soustrait pas pour trouver le tout de deux collections distinctes.', 'easy')
exercise(4735,'Entraînement - Retirer les enveloppes utilisées',
'''Un carton contient 2 500 enveloppes. On en prend 675. Combien d’enveloppes restent dans le carton ?

[IMAGE_1]''',
['Repérer le stock de départ, la quantité retirée et la quantité inconnue.', 'Noé veut additionner les deux nombres. Expliquer pourquoi ce calcul ne répond pas à la question.', 'Calculer la quantité restante et vérifier en reconstituant le stock de départ.'],[
('Lire le changement de stock','Le retrait sépare le départ en deux parties.', 'Au départ, il y a 2 500 enveloppes. Les 675 prises ne sont plus dans le carton. On cherche l’autre partie, celle qui reste.', 'Départ 2 500 ; retrait 675 ; reste inconnu.', 'On cherche ce qui reste après le retrait.'),
('Choisir une soustraction','Le stock diminue, sans nouvelle enveloppe ajoutée.', 'Additionner ferait augmenter les 2 500 enveloppes. Ici, on enlève 675 au stock de départ. Le calcul adapté est 2 500 − 675.', 'Soustraire 675 de 2 500.', 'L’addition ferait augmenter le stock ; il faut soustraire.'),
('Retirer par morceaux','Décomposer 675 en 600, 70 et 5.', '2 500 − 600 = 1 900 ; 1 900 − 70 = 1 830 ; 1 830 − 5 = 1 825. Vérification : 1 825 + 675 = 2 500.\n\n[IMAGE_2]', 'Il reste 1 825 enveloppes.', '1 825 enveloppes ; avec les 675 prises, on retrouve 2 500.')
], 'Le résultat compte les enveloppes encore présentes, pas celles qui ont été prises.')
exercise(4736,'Entraînement - Trouver la partie libre d’un ensemble',
'''Une salle possède 3 480 places. Parmi elles, 2 756 sont occupées. Combien de places sont libres ?

[IMAGE_1]''',
['Expliquer comment se partage l’ensemble des places et écrire le calcul à effectuer.', 'Calculer et donner une phrase de réponse.', 'Une réponse de 3 524 places libres serait-elle possible ? Expliquer sans refaire le calcul.'],[
('Identifier les deux parties','Chaque place est occupée ou libre.', 'Les 3 480 places forment le tout. Les 2 756 places occupées sont une partie ; les places libres sont l’autre. Il faut calculer 3 480 − 2 756.', 'Soustraire les places occupées du total.', '3 480 − 2 756.'),
('Retirer les places occupées','Décomposer le nombre à retirer si cela aide.', '3 480 − 2 000 = 1 480 ; 1 480 − 700 = 780 ; 780 − 50 = 730 ; 730 − 6 = 724. Vérification : 2 756 + 724 = 3 480.\n\n[IMAGE_2]', 'La salle possède 724 places libres.', '724 places libres.'),
('Contrôler la taille d’une partie','Une partie ne peut pas dépasser le tout.', '3 524 serait plus grand que les 3 480 places de la salle. On ne peut pas avoir davantage de places libres que de places au total. Cette réponse serait donc impossible.', '3 524 places libres est une réponse impossible.', 'Impossible : 3 524 dépasse le total 3 480.')
], 'Ne pas confondre la partie occupée avec la partie libre recherchée.')
exercise(4737,'Entraînement - Retrouver le stock avant une livraison',
'''Après une livraison de 475 feuilles, le stock d’une école est de 2 130 feuilles. Quel était le stock juste avant cette livraison ?

[IMAGE_1]''',
['Dire quels nombres décrivent la livraison et le stock après, puis préciser l’inconnu.', 'Choisir le calcul pour revenir au stock avant. Pourquoi le mot « livraison » ne suffit-il pas à choisir une addition ?', 'Calculer le stock initial et vérifier en rejouant la livraison.'],[
('Placer les quantités dans le temps','Avant et après ne désignent pas la même quantité.', 'Les 475 feuilles sont reçues lors de la livraison. Les 2 130 feuilles sont le stock après cet ajout. Le stock avant est inconnu.', 'Avant inconnu ; ajout 475 ; après 2 130.', 'On cherche le stock avant l’arrivée des 475 feuilles.'),
('Retirer ce qui a été ajouté','Le stock après réunit l’ancien stock et la livraison.', 'Pour revenir au stock d’avant, enlever les 475 feuilles reçues : 2 130 − 475. Une addition donnerait un stock encore plus grand que celui d’après, sans répondre à la question.', 'Calcul : 2 130 − 475.', 'Retirer la livraison du stock après.'),
('Calculer puis rejouer l’ajout','Vérifier avec l’action racontée.', '2 130 − 400 = 1 730 ; 1 730 − 70 = 1 660 ; 1 660 − 5 = 1 655. En ajoutant la livraison : 1 655 + 475 = 2 130.\n\n[IMAGE_2]', 'Le stock avant était de 1 655 feuilles.', '1 655 feuilles avant ; avec 475 de plus, on retrouve 2 130.')
], 'Le mot « livraison » décrit l’action ; la question demande de la rejouer à l’envers.')
exercise(4738,'Entraînement - Reconstituer la collection avant un don',
'''Lina a donné 268 billes. Il lui reste 457 billes. Combien de billes possédait-elle avant de donner les 268 billes ?

[IMAGE_1]''',
['La quantité de départ est-elle plus petite ou plus grande que 457 ? Justifier avec l’histoire.', 'Choisir le calcul et trouver la quantité de départ.', 'Vérifier le résultat en rejouant le don, puis rédiger la réponse.'],[
('Comprendre ce qui existait avant le don','Les billes données faisaient partie de la collection initiale.', 'Au départ, Lina avait les 457 billes qui restent et les 268 qu’elle a données. Le départ est donc plus grand que 457.', 'Le départ est plus grand que les 457 billes restantes.', 'Plus grand : il faut aussi compter les billes données.'),
('Réunir les deux parties du départ','Additionner ce qui reste et ce qui a été donné.', '457 + 268 : 457 + 200 = 657 ; 657 + 60 = 717 ; 717 + 8 = 725.\n\n[IMAGE_2]', 'Quantité initiale : 725 billes.', '457 + 268 = 725.'),
('Rejouer le retrait','Le départ moins le don doit redonner les billes restantes.', '725 − 268 = 457. On retrouve bien la quantité annoncée après le don.', 'Lina possédait 725 billes au départ.', '725 billes ; 725 − 268 = 457.')
], 'Le mot « donné » n’impose pas de soustraire les deux nombres : on cherche ici la quantité avant le don.')
exercise(4739,'Entraînement - Mesurer un écart entre deux collections',
'''L’école A possède 1 435 livres et l’école B en possède 1 680. Combien de livres de plus possède l’école B ?

[IMAGE_1]''',
['Sur le schéma, quelle partie représente l’écart demandé ?', 'Calculer cet écart et préciser son unité.', 'Vérifier en complétant la petite collection jusqu’à la grande.'],[
('Comparer sans réunir les collections','Les deux barres partent du même point.', 'La partie de la barre B qui dépasse la barre A représente les livres supplémentaires. On cherche la différence, pas le total des livres des deux écoles.', 'L’écart est la partie qui dépasse la petite barre.', 'Le dépassement de la barre B.'),
('Soustraire les deux quantités','Retirer la petite quantité de la grande.', '1 680 − 1 435 : 1 680 − 1 000 = 680 ; 680 − 400 = 280 ; 280 − 30 = 250 ; 250 − 5 = 245.\n\n[IMAGE_2]', 'L’école B possède 245 livres de plus.', '1 680 − 1 435 = 245 livres.'),
('Ajouter l’écart à la petite quantité','On doit retrouver la grande quantité.', '1 435 + 245 = 1 680. La différence de 245 livres est donc confirmée.', 'Écart vérifié : 245 livres.', '1 435 + 245 = 1 680.')
], 'Pour chercher un écart, ne pas additionner les deux collections : leur total répondrait à une autre question.')
exercise(4740,'Problème - Chercher la petite quantité malgré « de plus »',
'''Lina possède 1 250 images, soit 375 images de plus que Noé. Combien d’images possède Noé ?

[IMAGE_1]''',
['Qui possède la plus grande collection ? Expliquer le rôle des 375 images.', 'Choisir le calcul et trouver la quantité de Noé.', 'Contrôler le résultat avec la comparaison de l’énoncé.'],[
('Lire la comparaison dans le bon sens','La personne qui a « de plus » possède la grande quantité.', 'Lina possède davantage d’images que Noé. Les 375 images sont l’écart entre leurs collections. La quantité de Noé doit être plus petite que 1 250.', 'Lina a la grande collection ; 375 est l’écart.', 'Lina a le plus d’images ; Noé en a 375 de moins.'),
('Retirer l’écart de la grande quantité','Chercher la petite quantité, malgré les mots « de plus ».', '1 250 − 375 : 1 250 − 300 = 950 ; 950 − 70 = 880 ; 880 − 5 = 875.\n\n[IMAGE_2]', 'Noé possède 875 images.', '1 250 − 375 = 875 images.'),
('Retrouver la collection de Lina','Ajouter l’écart à la quantité de Noé.', '875 + 375 = 1 250. Lina possède bien 375 images de plus que Noé.', 'La comparaison confirme les 875 images de Noé.', '875 + 375 = 1 250.')
], 'Le mot « plus » ne suffit pas pour choisir une addition : la quantité de Noé est la plus petite.')
exercise(4741,'Problème - Retrouver le prix le plus élevé',
'''Une gourde A coûte 8,40 €, soit 1,25 € de moins qu’une gourde B. Quel est le prix de la gourde B ? Rappel : 1 € = 100 centimes.

[IMAGE_1]''',
['Quelle gourde coûte le plus cher ? Reformuler la comparaison avec « de plus ».', 'Calculer le prix de B en centimes entiers.', 'Donner le prix en euros et centimes, puis vérifier la comparaison.'],[
('Repérer le prix recherché','A coûte moins cher que B.', 'La gourde B coûte 1,25 € de plus que A. Son prix est donc supérieur à 8,40 €. On doit ajouter l’écart au prix connu.', 'B est plus chère ; ajouter l’écart de prix.', 'B coûte 1,25 € de plus que A.'),
('Calculer dans une seule unité','8,40 € valent 840 centimes ; 1,25 € valent 125 centimes.', '840 + 125 : 840 + 100 = 940 ; 940 + 20 = 960 ; 960 + 5 = 965 centimes.', 'Prix de B : 965 centimes.', '840 + 125 = 965 centimes.'),
('Revenir aux euros puis contrôler','Cent centimes représentent un euro.', '965 centimes représentent neuf euros et soixante-cinq centimes, soit 9,65 €. Vérification : 965 − 125 = 840 centimes. A coûte bien 1,25 € de moins que B.\n\n[IMAGE_2]', 'La gourde B coûte 9,65 €.', '9,65 € ; en retirant 1,25 €, on retrouve 8,40 €.')
], '« De moins » ne signifie pas forcément soustraire : on cherche ici le prix le plus élevé.')
exercise(4742,'Synthèse - Inventer une histoire qui correspond au calcul',
'''Inventer un problème dont la réponse se trouve par 95 − 18 et dont l’énoncé contient les mots « de plus ». Le schéma donne une grande quantité de 95 et un écart de 18 ; on cherche la petite quantité.

[IMAGE_1]''',
['Écrire une histoire avec des objets, les deux données et une question cohérente.', 'Résoudre votre problème en expliquant le calcul.', 'Vérifier que l’histoire convient au schéma et que les mots « de plus » n’ont pas fait choisir une opération au hasard.'],[
('Créer une comparaison qui cherche la petite quantité','Le possesseur de la grande quantité a dix-huit objets de plus.', 'Une histoire possible : « Lina a 95 cartes, soit 18 cartes de plus que Noé. Combien de cartes possède Noé ? » La question cherche bien la petite quantité.', 'Une histoire de comparaison avec petite quantité inconnue convient.', 'Exemple : Lina a 95 cartes, 18 de plus que Noé ; combien Noé en a-t-il ?'),
('Trouver la quantité inconnue','Retirer l’écart de la grande quantité.', '95 − 10 = 85 ; 85 − 8 = 77.\n\n[IMAGE_2]', 'Dans cet exemple, Noé possède 77 cartes.', '95 − 18 = 77 cartes.'),
('Contrôler les relations de l’histoire','La petite quantité et l’écart doivent redonner la grande.', '77 + 18 = 95. Lina possède bien 18 cartes de plus que Noé, et Noé a moins de 95 cartes. Le calcul est choisi grâce à la relation entre les quantités.', 'Histoire, schéma et calcul sont cohérents.', '77 + 18 = 95 ; le sens de la comparaison est respecté.')
], 'Plusieurs histoires sont possibles, mais elles doivent toutes garder le bon sens de la comparaison et la question sur la petite quantité.', 'hard')
write('exercices.txt','\n'.join(EX));write('exercices_retires.txt','')
print('347 : cours, fiche, neuf exercices et 27 questions rédigés.')
