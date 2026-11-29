"""Rédaction initiale. Les fichiers finaux relus feront ensuite foi."""
from pathlib import Path
import re
D=Path(__file__).resolve().parent
def write(n,t):
 t=re.sub(r'(?<=\d) (?=\d{3}(?!\d))','\u00a0',t)
 t=re.sub(r'(?<=\d) (?=€|cm\b|g\b)','\u00a0',t)
 (D/n).write_text(t.strip()+'\n',encoding='utf-8')
write('cours_349.txt',r'''Titre: Organiser deux étapes additives

<!-- optitab:1 -->
::: objectifs
- Trouver quelle information manque pour répondre à la question finale.
- Organiser deux additions ou soustractions dans un ordre utile.
- Nommer le résultat intermédiaire avec son unité.
- Vérifier que la dernière réponse concerne bien la question posée.
:::

## I. Préparer deux étapes

Un premier calcul peut donner une information nécessaire au second. On appelle son résultat un **résultat intermédiaire** : il est utile, mais ce n’est pas encore la réponse à la question finale. On le garde sur l’ardoise avec ce qu’il compte.

[IMAGE_1]

::: methode Partir de la question
Dire ce que l’on cherche à la fin. Repérer la quantité qu’il faut connaître avant. Prévoir les deux étapes, calculer la première, puis utiliser ce résultat dans la seconde. Écrire une phrase de réponse après avoir relu la question.
:::

## II. Comparer puis chercher le total

Lina possède 138 cartes. Noé en possède 27 de plus. Combien de cartes ont-ils ensemble ? On connaît la quantité de Lina, mais pas encore celle de Noé.

[IMAGE_2]

::: methode Deux questions dans le bon ordre
1. Combien Noé a-t-il de cartes ? 138 + 27 = 165. Ce premier résultat compte les cartes de Noé seulement.
2. Combien les deux enfants ont-ils de cartes ensemble ? 138 + 165 = 303. Cette fois, on réunit les deux collections.
:::

[IMAGE_3]

::: resultat
Les deux enfants possèdent 303 cartes. Vérification : 303 − 138 = 165, ce qui redonne la quantité de Noé.
:::

::: attention Ne pas s’arrêter au premier résultat
165 n’est pas le total des deux collections. Ce nombre a un sens précis : les cartes de Noé. Répondre avec ce nombre oublierait les 138 cartes de Lina.
:::

## III. Respecter les changements successifs

Une réserve contient 680 feuilles. On en reçoit 145, puis on en utilise 218. Combien de feuilles restent ?

::: exemple Suivre l’histoire
Après la livraison : 680 + 145 = 825 feuilles. Le résultat 825 est le stock disponible avant l’utilisation.

Après l’utilisation : 825 − 218 = 607 feuilles. On peut retirer 200, puis 18 : 825 − 200 = 625 ; 625 − 18 = 607.
:::

[IMAGE_4]

::: resultat
Il reste 607 feuilles. Vérification de la deuxième action : 607 + 218 = 825 feuilles.
:::

## IV. Lire les comparaisons dans le bon sens

Mila possède 95 billes, soit 12 de plus que Noé. Combien en ont-ils ensemble ? La quantité de Noé est la plus petite : il faut d’abord la trouver, puis réunir les deux quantités.

::: exemple Le mot « plus » ne décide pas des deux calculs
Noé : 95 − 12 = 83 billes. Ensemble : 95 + 83 = 178 billes. Vérification : 83 + 12 = 95, puis 178 − 95 = 83.
:::

[IMAGE_5]

::: retenir Donner un nom à chaque nombre
Écrire « cartes de Noé », « stock après la livraison », « longueur retirée »… avec l’unité. Cela évite d’utiliser un résultat qui ne répond pas encore à la question finale ou de réunir deux fois la même quantité.
:::

## V. Choisir et vérifier son organisation

::: conseil Plusieurs chemins peuvent convenir
Pour deux morceaux retirés d’un ruban, on peut additionner leurs longueurs puis retirer leur somme, ou faire deux retraits successifs. Expliquer ce que donne chaque calcul et vérifier que le chemin choisi correspond à l’histoire.
:::

::: rappel Avec des prix ou des mesures
Garder la même unité dans un calcul. Pour les prix, on peut utiliser les centimes entiers, puis revenir aux euros et centimes. Pour les longueurs ou les masses, écrire l’unité après chaque résultat.
:::

::: retenir
Question finale → information manquante → premier calcul nommé → second calcul → réponse et contrôle. Deux étapes dans l’histoire peuvent demander plusieurs petits calculs mentaux ; ces calculs de détail ne changent pas ce que chaque étape cherche.
:::
''')
write('fiche_287.txt',r'''Titre: Organiser deux étapes additives

<!-- optitab:1 -->
::: methode Planifier avant de calculer
Que cherche-t-on à la fin ? Quelle information manque avant de répondre ? Calculer cette information, la nommer avec son unité, puis effectuer la seconde étape.
:::

[IMAGE_1]

::: exemple Comparer puis réunir
Lina a 138 cartes ; Noé en a 27 de plus. D’abord Noé : 138 + 27 = 165 cartes. Puis ensemble : 138 + 165 = 303 cartes. Le premier résultat ne compte qu’une des deux collections.
:::

::: attention Garder le sens
Un résultat intermédiaire n’est pas forcément la réponse finale. Écrire ce qu’il compte. « De plus » ou « de moins » ne choisit pas seul l’opération : lire qui possède la grande ou la petite quantité.
:::

::: retenir Vérifier
Respecter l’ordre des actions. Utiliser la même unité. Relire la question et contrôler avec une opération inverse, une décomposition ou le schéma.
:::
''')
EX=[]
def exercise(oid,title,statement,questions,answers,error,level='medium'):
 assert len(questions)==len(answers)==3
 t=f'=== {title}\nId: {oid}\nDifficulté: {level}\n\nÉnoncé:\n<!-- optitab:1 -->\n{statement}\n\n'
 t+='\n'.join(f'{i}. {q}' for i,q in enumerate(questions,1))+'\n\nÉtapes:\n<!-- optitab:1 -->\n'
 for i,(h,m,r,v,short) in enumerate(answers,1):t+=f'\n## Question {i} : {h}\n\n::: methode\n{m}\n:::\n\n::: etape Raisonnement\n{r}\n:::\n\n::: resultat\n{v}\n:::\n'
 t+=f'\n::: attention Erreur fréquente\n{error}\n:::\n\nSolution:\n<!-- optitab:1 -->\n'+'\n'.join(f'{i}. {a[4]}' for i,a in enumerate(answers,1))+'\n\n===\n';EX.append(t)
exercise(4743,'Découverte - Trouver une collection avant le total',
'''Lina possède 146 images. Noé en possède 28 de plus. Combien d’images ont-ils ensemble ? Les deux points d’interrogation correspondent à deux quantités différentes.

[IMAGE_1]''',
['Quelle quantité faut-il trouver avant le total ? Expliquer pourquoi on ne peut pas additionner simplement 146 et 28 pour répondre à la question finale.', 'Calculer cette première quantité et dire ce qu’elle compte.', 'Calculer le total des images et vérifier son sens.'],[
('Repérer l’information manquante','Pour réunir deux collections, il faut connaître chacune.', 'On connaît les 146 images de Lina. Les 28 images représentent seulement l’écart avec Noé. Il faut trouver la collection entière de Noé avant de calculer le total.', 'Première quantité à trouver : les images de Noé.', 'Trouver d’abord les images de Noé ; 28 est seulement l’écart.'),
('Calculer la grande collection','Noé possède les images de Lina et 28 images supplémentaires.', '146 + 20 = 166 ; 166 + 8 = 174. Ce résultat compte les images de Noé, pas celles des deux enfants.', 'Noé possède 174 images.', '146 + 28 = 174 images de Noé.'),
('Réunir les deux collections','Ajouter Lina et Noé, chacun une seule fois.', '146 + 174 : 146 + 100 = 246 ; 246 + 70 = 316 ; 316 + 4 = 320. Vérification : 320 − 146 = 174.\n\n[IMAGE_2]', 'Ils possèdent 320 images ensemble.', '146 + 174 = 320 images.')
], 'Le premier résultat compte une seule collection. Le total doit encore inclure l’autre collection.', 'easy')
exercise(4744,'Entraînement - Retrouver la petite collection avant de réunir',
'''Mila possède 215 cartes, soit 47 cartes de plus que Sami. Combien de cartes ont-ils en tout ?

[IMAGE_1]''',
['Qui possède la plus petite collection ? Prévoir les deux calculs sans encore les effectuer.', 'Calculer la quantité intermédiaire et la nommer.', 'Calculer le total et vérifier en retirant la collection connue.'],[
('Lire la comparaison','Mila possède la grande quantité ; Sami la petite.', 'Chercher d’abord Sami en retirant l’écart de 47 à 215. Réunir ensuite les cartes de Mila et celles de Sami. Le premier calcul est une soustraction, malgré « de plus ».', 'D’abord Sami, puis le total.', '215 − 47 pour Sami, puis réunir les deux collections.'),
('Calculer les cartes de Sami','Retirer 40, puis 7.', '215 − 40 = 175 ; 175 − 7 = 168. La quantité intermédiaire est donc 168 cartes de Sami.', 'Sami possède 168 cartes.', '215 − 47 = 168 cartes de Sami.'),
('Réunir Mila et Sami','Ne pas confondre l’écart et la collection entière.', '215 + 168 : 215 + 100 = 315 ; 315 + 60 = 375 ; 375 + 8 = 383. Vérification : 383 − 215 = 168.\n\n[IMAGE_2]', 'Ils possèdent 383 cartes en tout.', '215 + 168 = 383 cartes.')
], 'Ajouter 47 à 215 chercherait une quantité encore plus grande que Mila, alors que Sami en a moins.')
exercise(4745,'Entraînement - Nommer le stock entre deux actions',
'''Une réserve contient 2 450 feuilles. On en reçoit 875, puis on en utilise 1 268. Combien de feuilles restent après ces deux actions ?

[IMAGE_1]''',
['Quel stock faut-il connaître avant de retirer les feuilles utilisées ? Prévoir l’ordre des deux actions.', 'Calculer ce stock intermédiaire avec son unité.', 'Calculer le stock final et contrôler la deuxième action.'],[
('Suivre la livraison puis l’utilisation','Les feuilles utilisées sont prises dans le stock après livraison.', 'Il faut d’abord ajouter les 875 feuilles reçues aux 2 450 présentes. On retirera ensuite les 1 268 feuilles utilisées.', 'Livraison d’abord, utilisation ensuite.', 'Ajouter 875, puis retirer 1 268.'),
('Calculer le stock disponible','Ce résultat décrit le moment entre les deux actions.', '2 450 + 800 = 3 250 ; 3 250 + 75 = 3 325. Il y a donc 3 325 feuilles après la livraison, avant l’utilisation.', 'Stock intermédiaire : 3 325 feuilles.', '2 450 + 875 = 3 325 feuilles après livraison.'),
('Calculer ce qui reste','Enlever les feuilles utilisées du stock disponible.', '3 325 − 1 000 = 2 325 ; 2 325 − 200 = 2 125 ; 2 125 − 60 = 2 065 ; 2 065 − 8 = 2 057. Vérification : 2 057 + 1 268 = 3 325.\n\n[IMAGE_2]', 'Il reste 2 057 feuilles.', '3 325 − 1 268 = 2 057 feuilles.')
], 'Le stock après livraison n’est pas encore le stock final : les feuilles utilisées doivent être retirées.')
exercise(4746,'Entraînement - Compter les voyageurs après deux mouvements',
'''Un train transporte 438 passagers. À une gare, 125 passagers descendent, puis 87 autres montent. Combien de passagers sont dans le train après l’arrêt ?

[IMAGE_1]''',
['Le calcul 438 − 125 suffit-il pour la réponse finale ? Dire quelle action il reste à traiter.', 'Calculer le nombre de passagers après les descentes seulement.', 'Calculer le nombre après les montées, puis vérifier.'],[
('Repérer ce que le premier calcul oublie','La question concerne la fin de l’arrêt.', '438 − 125 donne seulement le nombre après les descentes. Les 87 nouveaux passagers doivent encore monter : le premier résultat n’est donc pas final.', 'Il faut encore ajouter les 87 passagers qui montent.', 'Non : il reste les montées à traiter.'),
('Traiter les descentes','Retirer les passagers qui quittent le train.', '438 − 100 = 338 ; 338 − 20 = 318 ; 318 − 5 = 313. Il reste 313 passagers avant les montées.', 'Après les descentes : 313 passagers.', '438 − 125 = 313 passagers.'),
('Traiter les montées','Ajouter les nouveaux passagers au résultat intermédiaire.', '313 + 80 = 393 ; 393 + 7 = 400. Vérification : 400 − 87 = 313.\n\n[IMAGE_2]', 'Le train transporte 400 passagers après l’arrêt.', '313 + 87 = 400 passagers.')
], 'Ne pas donner les 313 passagers du milieu de l’arrêt comme réponse à la fin de l’arrêt.')
exercise(4747,'Entraînement - Réunir les morceaux avant de les retirer',
'''Un ruban mesure 850 cm. On en coupe un morceau de 175 cm, puis un autre de 248 cm. Quelle longueur de ruban reste-t-il ?

[IMAGE_1]''',
['Proposer un plan en deux calculs : que peut-on réunir avant de chercher le reste ?', 'Calculer cette longueur intermédiaire et la nommer.', 'Calculer la longueur restante et vérifier avec tous les morceaux.'],[
('Organiser les retraits','Les deux morceaux coupés forment ensemble toute la longueur retirée.', 'On peut d’abord additionner 175 et 248 pour connaître la longueur retirée. On retirera ensuite cette somme de 850. Deux retraits successifs seraient aussi possibles.', 'Plan : longueur retirée, puis longueur restante.', 'Additionner les deux morceaux, puis retirer leur somme.'),
('Trouver le total des deux morceaux','Cette première réponse ne compte pas le ruban restant.', '175 + 200 = 375 ; 375 + 40 = 415 ; 415 + 8 = 423. Les deux morceaux retirés mesurent ensemble 423 cm.', 'Longueur retirée : 423 cm.', '175 + 248 = 423 cm retirés.'),
('Retrouver la partie conservée','Retirer la longueur coupée de la longueur de départ.', '850 − 400 = 450 ; 450 − 20 = 430 ; 430 − 3 = 427. Vérification : 175 + 248 + 427 = 850.\n\n[IMAGE_2]', 'Il reste 427 cm de ruban.', '850 − 423 = 427 cm.')
], '423 cm est la longueur retirée, pas la longueur restante demandée.')
exercise(4748,'Problème - Repérer les romans encore à ranger',
'''Une bibliothèque reçoit 178 livres : des romans et 35 documentaires. On range déjà 75 romans sur les étagères. Combien de romans restent à ranger ?

[IMAGE_1]''',
['Quelle quantité faut-il connaître avant de retirer les romans déjà rangés ? Expliquer pourquoi 178 ne représente pas seulement les romans.', 'Calculer la quantité intermédiaire avec ce qu’elle compte.', 'Calculer les romans encore à ranger et vérifier la répartition des 178 livres.'],[
('Distinguer les romans du total des livres','Les documentaires ne sont pas des romans.', 'Les 178 livres comprennent les romans et les 35 documentaires. Il faut d’abord chercher combien de romans ont été reçus, avant d’en retirer les 75 déjà rangés.', 'Chercher d’abord tous les romans reçus.', '178 est le total des livres ; retirer les 35 documentaires pour les romans.'),
('Trouver la partie des romans','Retirer l’autre partie du tout.', '178 − 30 = 148 ; 148 − 5 = 143. La bibliothèque a reçu 143 romans.', 'Romans reçus : 143.', '178 − 35 = 143 romans.'),
('Retirer ceux qui sont déjà rangés','Le second retrait porte seulement sur les romans.', '143 − 70 = 73 ; 73 − 5 = 68. Vérification : 35 documentaires, 75 romans rangés et 68 romans non rangés redonnent 35 + 75 + 68 = 178 livres.\n\n[IMAGE_2]', 'Il reste 68 romans à ranger.', '143 − 75 = 68 romans.')
], 'Retirer seulement 75 de 178 compterait encore les documentaires dans les romans à ranger.')
exercise(4749,'Problème - Comparer trois masses dans le bon ordre',
'''Le sachet A pèse 40 g. Le sachet B pèse 15 g de plus que A. Le sachet C pèse 90 g. De combien de grammes C est-il plus lourd que B ?

[IMAGE_1]''',
['Pourquoi faut-il connaître la masse de B avant de comparer B et C ?', 'Calculer la masse intermédiaire recherchée.', 'Calculer l’écart entre C et B, puis le vérifier.'],[
('Repérer les deux sachets à comparer','La question porte sur B et C, pas sur A et C.', 'On connaît la masse de C, mais pas directement celle de B. La masse de A et l’écart de 15 g permettent de trouver B. Il faudra ensuite comparer cette masse à 90 g.', 'Trouver B d’abord, puis l’écart avec C.', 'On doit connaître la masse de B avant la comparaison finale.'),
('Chercher la masse de B','B est plus lourd que A de 15 g.', '40 + 15 = 55. Le résultat intermédiaire compte des grammes du sachet B.', 'B pèse 55 g.', '40 + 15 = 55 g pour B.'),
('Comparer les bonnes masses','Retirer la masse de B de celle de C.', '90 − 55 : 90 − 50 = 40 ; 40 − 5 = 35. Vérification : 55 + 35 = 90.\n\n[IMAGE_2]', 'C est plus lourd que B de 35 g.', '90 − 55 = 35 g d’écart.')
], '90 − 40 comparerait C avec A. Ce n’est pas l’écart demandé entre C et B.')
exercise(4750,'Problème - Réunir deux sommes différentes',
'''Lina possède 12,50 €. Sami possède 3,25 € de moins qu’elle. Quelle somme possèdent-ils ensemble ? On peut calculer en centimes : 1 € = 100 centimes.

[IMAGE_1]''',
['Qui possède la plus petite somme ? Prévoir les deux étapes avec leurs unités.', 'Calculer la somme de Sami en centimes, puis en euros et centimes.', 'Calculer la somme des deux enfants et vérifier.'],[
('Distinguer une somme et un écart','Sami possède moins que Lina.', 'Les 3,25 € sont l’écart, pas la somme de Sami. On cherchera d’abord Sami en retirant cet écart à Lina, puis on additionnera les deux sommes entières. 12,50 € valent 1 250 centimes et 3,25 € valent 325 centimes.', 'D’abord Sami, puis les deux enfants ensemble.', 'Sami a la petite somme ; soustraire l’écart, puis réunir les sommes.'),
('Trouver ce que Sami possède','Employer une seule unité pour soustraire.', '1 250 − 300 = 950 ; 950 − 20 = 930 ; 930 − 5 = 925 centimes. Cela représente 9 € et 25 centimes, soit 9,25 €.', 'Sami possède 925 centimes, soit 9,25 €.', '1 250 − 325 = 925 centimes, soit 9,25 €.'),
('Réunir Lina et Sami','Additionner leurs sommes, pas la somme de Lina et l’écart.', '1 250 + 900 = 2 150 ; 2 150 + 25 = 2 175 centimes. Cela représente 21,75 €. Vérification : 2 175 − 1 250 = 925 centimes, la somme de Sami.\n\n[IMAGE_2]', 'Ils possèdent 21,75 € ensemble.', '1 250 + 925 = 2 175 centimes, soit 21,75 €.')
], 'L’écart de 3,25 € n’est pas une troisième somme d’argent à ajouter au total.')
exercise(4751,'Synthèse - Ne pas confondre le milieu et la fin du problème',
'''Noé possède 128 cartes. Sami en possède 35 de plus. On cherche combien ils en ont ensemble. Éva calcule 128 + 35 = 163 et s’arrête : « La réponse est 163 cartes. »

[IMAGE_1]''',
['Son calcul est-il juste ? Dire précisément ce que compte 163.', 'Terminer la résolution et rédiger la vraie réponse à la question finale.', 'Vérifier le total et expliquer comment éviter cette erreur en écrivant les résultats.'],[
('Interpréter le premier résultat','Un calcul juste peut répondre seulement à une question intermédiaire.', '128 + 35 = 163 est juste. Mais il donne les cartes de Sami seulement, puisqu’il en a 35 de plus que Noé. Il ne réunit pas encore les deux enfants.', '163 compte les cartes de Sami, pas le total.', 'Calcul juste ; 163 cartes de Sami seulement.'),
('Effectuer la deuxième étape','Réunir les 128 cartes de Noé et les cartes de Sami.', '128 + 163 : 128 + 100 = 228 ; 228 + 60 = 288 ; 288 + 3 = 291.\n\n[IMAGE_2]', 'Les deux enfants possèdent 291 cartes ensemble.', '128 + 163 = 291 cartes en tout.'),
('Contrôler et nommer les résultats','Le sens du nombre doit accompagner son unité.', '291 − 128 = 163 : on retrouve les cartes de Sami. Pour éviter l’erreur, écrire « 163 cartes de Sami », puis « 291 cartes des deux enfants ensemble ». Relire la question finale avant de répondre.', 'Un nombre, son unité et ce qu’il compte à chaque étape.', '291 − 128 = 163 ; nommer la quantité intermédiaire et le total.')
], 'Ajouter seulement l’écart à une collection ne donne que l’autre collection, pas encore leur total.', 'hard')
write('exercices.txt','\n'.join(EX));write('exercices_retires.txt','')
print('348 : cours, fiche, neuf exercices et 27 questions rédigés.')
