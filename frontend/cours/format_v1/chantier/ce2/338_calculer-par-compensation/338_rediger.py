from pathlib import Path
import re,json
D=Path(__file__).resolve().parent
def write(name,t):
 t=re.sub(r'(?<=\d) (?=\d{3}(?!\d))','\u00a0',t)
 (D/name).write_text(t.strip()+'\n',encoding='utf8')
write('cours_339.txt',r'''Titre: Calculer par compensation

<!-- optitab:1 -->
::: objectifs
- Ajouter 8, 9, 18, 19, 28, 29, 38 ou 39 en passant par une dizaine entière.
- Retirer 9, 19, 29 ou 39 en passant par une dizaine entière.
- Expliquer et choisir le sens de la petite correction.
- Garder les étapes utiles sur l’ardoise, puis vérifier le résultat.
:::

## I. Comprendre le détour avec des objets

Il y a 24 jetons dans une boîte. On veut en ajouter 18. Un plateau peut contenir 20 jetons : on peut le remplir, puis reprendre les deux jetons ajoutés en trop.

[IMAGE_1]

::: definition Compenser
Compenser, c’est corriger un petit écart pour obtenir exactement le calcul demandé. Ajouter 18 revient à **ajouter 20, puis retirer 2** : on a d’abord ajouté deux jetons de trop.
:::

::: exemple Les deux étapes
24 + 20 = 44 ; 44 − 2 = 42. Donc 24 + 18 = 42.
On ne corrige pas deux fois : le retrait de 2 termine le détour.
:::

## II. Ajouter presque une dizaine entière

::: methode Ajouter 8, 18, 28 ou 38
Ajouter respectivement 10, 20, 30 ou 40. **Retirer ensuite 2**, car on a ajouté deux unités de trop. Les étapes peuvent rester écrites sur l’ardoise.
:::

::: exemple Ajouter 28
Pour calculer 248 + 28, on passe par +30 : 248 + 30 = 278, puis 278 − 2 = 276.
:::

[IMAGE_2]

::: methode Ajouter 9, 19, 29 ou 39
Ajouter respectivement 10, 20, 30 ou 40. **Retirer ensuite 1**, car on a ajouté une unité de trop.
:::

::: exemple Ajouter 19
1 326 + 20 = 1 346 ; 1 346 − 1 = 1 345. Donc 1 326 + 19 = 1 345.
:::

[IMAGE_3]

::: retenir Les deux familles d’ajouts
| Nombre ajouté | Détour | Correction |
|---|---|---|
| 8 ; 18 ; 28 ; 38 | +10 ; +20 ; +30 ; +40 | Retirer 2 |
| 9 ; 19 ; 29 ; 39 | +10 ; +20 ; +30 ; +40 | Retirer 1 |
:::

## III. Retirer presque une dizaine entière

::: methode Retirer 9, 19, 29 ou 39
Retirer respectivement 10, 20, 30 ou 40. **Ajouter ensuite 1** : on rend l’unité retirée en trop.
:::

::: exemple Retirer 29
Pour 1 506 − 29, on retire 30 : 1 506 − 30 = 1 476. On a retiré un objet de trop, donc on le rend : 1 476 + 1 = 1 477.
:::

[IMAGE_4]

::: resultat
1 506 − 29 = 1 477. Pour vérifier : 1 477 + 29 = 1 506.
:::

::: attention Le sens change selon le premier détour
**Ajouté trop ? Retirer le surplus. Retiré trop ? Rendre le surplus.** Pour retirer 29, faire −30 puis −1 retirerait 31, pas 29. La petite correction ne va pas toujours dans le même sens.
:::

## IV. Choisir une méthode et contrôler

::: exemple Un détour doit simplifier
Pour 620 + 20, ajouter directement deux dizaines : 640. Il n’y a rien à compenser. Pour 620 + 19, ajouter 20 puis retirer 1 : 640 − 1 = 639.
:::

::: methode Vérifier avec le sens de l’opération
Une somme avec un nombre positif est plus grande que le nombre de départ. Une quantité à laquelle on retire un nombre positif devient plus petite. Vérifier aussi le petit écart : ajouter 19 doit donner une unité de moins qu’ajouter 20 ; retirer 19 doit laisser une unité de plus que retirer 20.
:::

::: retenir Du dessin au calcul mental
Utiliser les objets ou le dessin pour comprendre. Écrire d’abord le nombre après le détour, puis le résultat après la correction. Quand la méthode devient facile, alléger les notes. Toujours expliquer ce qui a été ajouté ou retiré en trop.
:::
''')
write('fiche_277.txt',r'''Titre: Calculer par compensation

<!-- optitab:1 -->
::: retenir Un détour, puis une correction
| Je veux… | Je commence par… | Je corrige par… |
|---|---|---|
| Ajouter 8, 18, 28 ou 38 | Ajouter 10, 20, 30 ou 40 | Retirer 2 |
| Ajouter 9, 19, 29 ou 39 | Ajouter 10, 20, 30 ou 40 | Retirer 1 |
| Retirer 9, 19, 29 ou 39 | Retirer 10, 20, 30 ou 40 | Ajouter 1 |
:::

[IMAGE_1]

::: methode Les traces sur l’ardoise
248 + 28 : noter 278 après +30, puis 276 après −2.
1 506 − 29 : noter 1 476 après −30, puis 1 477 après +1.
:::

::: attention Ne pas corriger dans le mauvais sens
Ajouté trop : enlever le surplus. Retiré trop : rendre le surplus. Le dessin aide à choisir ; l’addition inverse permet de vérifier une soustraction. Pas besoin de détour pour ajouter ou retirer directement une dizaine entière.
:::
''')
E=[]
def ex(oid,title,enonce,qs,short,err):
 t=f'=== {title}\nId: {oid}\nDifficulté: '+('easy' if oid==4653 else 'medium')+'\n\nÉnoncé:\n<!-- optitab:1 -->\n'+enonce+'\n\nÉtapes:\n<!-- optitab:1 -->\n'
 for j,(head,method,steps,result) in enumerate(qs,1):t+=f'\n## Question {j} : {head}\n\n::: methode\n{method}\n:::\n\n::: etape Raisonnement\n{steps}\n:::\n\n::: resultat\n{result}\n:::\n'
 t+='\n::: attention Erreur fréquente\n'+err+'\n:::\n\nSolution:\n<!-- optitab:1 -->\n'+short+'\n\n===\n';E.append(t)
ex(4653,'Découverte - Comprendre les jetons ajoutés en trop',r'''Une boîte contient 37 jetons. On ajoute 18 jetons. Pour simplifier, on imagine un plateau plein de 20 jetons, puis on reprend le surplus.

[IMAGE_1]

1. Combien de jetons faut-il reprendre sur le plateau de 20 pour n’en ajouter que 18 ? Expliquer.
2. Calculer le total après l’ajout de 20, puis le vrai total après la correction.
3. Si on ajoutait 19 jetons au lieu de 18, quel serait le total ? Expliquer sans recommencer toute la recherche.''',[
('Trouver le surplus','Comparer le plateau plein et la quantité voulue.','20 − 18 = 2. Les deux jetons en trop doivent être repris ; ils ne restent pas dans la boîte.','Ajouter 18 : ajouter 20, puis retirer 2.'),
('Faire les deux actions','Écrire le nombre après chaque action.','37 + 20 = 57, puis 57 − 2 = 55.\n\n[IMAGE_2]','37 + 18 = 55 jetons.'),
('Modifier la quantité ajoutée','Un jeton ajouté de plus donne un jeton de plus dans la boîte.','19 dépasse 18 de 1. Le total augmente donc de 1 : 55 + 1 = 56. On peut aussi faire 37 + 20 = 57, puis 57 − 1 = 56.','37 + 19 = 56 jetons.')],
'1. Reprendre 2 jetons.\n2. 57 puis 55 jetons.\n3. 56 jetons, un de plus.',
'Le plateau de 20 est une aide. Le laisser entier ajouterait 20 jetons au lieu des 18 demandés.')
ex(4654,'Entraînement - Associer les ajouts qui se terminent par huit',r'''Trois calculs : 1 475 + 8 ; 3 206 + 28 ; 4 582 + 38.

[IMAGE_1]

1. Associer chaque calcul à +10, +30 ou +40. Quelle correction commune faut-il effectuer ?
2. Calculer les trois sommes en notant les deux étapes.
3. Pour le deuxième calcul, un élève ajoute 30 puis encore 2. Pourquoi a-t-il ajouté trop ? Quelle différence cela fait-il avec la bonne réponse ?''',[
('Reconnaître la famille de huit','Comparer 8, 28 et 38 aux dizaines entières suivantes.','8 est 2 de moins que 10 ; 28 est 2 de moins que 30 ; 38 est 2 de moins que 40. On retire donc 2 après chacun des trois détours.','+10 puis −2 ; +30 puis −2 ; +40 puis −2.'),
('Garder deux résultats intermédiaires','Ajouter les dizaines, puis enlever les deux unités en trop.','1 475 + 10 = 1 485 ; 1 485 − 2 = 1 483.\n3 206 + 30 = 3 236 ; 3 236 − 2 = 3 234.\n4 582 + 40 = 4 622 ; 4 622 − 2 = 4 620.\n\n[IMAGE_2]','Sommes : 1 483 ; 3 234 ; 4 620.'),
('Comprendre la mauvaise correction','Comparer ce qui a vraiment été ajouté.','Ajouter 30 puis 2, c’est ajouter 32 au lieu de 28 : 32 − 28 = 4 de trop. Le mauvais calcul donnerait 3 236 + 2 = 3 238, soit 4 de plus que 3 234.','La mauvaise réponse serait trop grande de 4.')],
'1. +10, +30 et +40, puis −2.\n2. 1 483 ; 3 234 ; 4 620.\n3. Il ajoute 32 au lieu de 28 : 4 de trop.',
'Après un ajout trop grand, ajouter encore agrandit l’erreur : il faut retirer le surplus.')
ex(4655,'Entraînement - Compléter la famille de neuf',r'''Calculer 2 368 + 9 ; 5 407 + 19 ; 2 478 + 29 ; 6 291 + 39.

[IMAGE_1]

1. Pour chaque ajout, choisir la dizaine entière et la petite correction.
2. Calculer les quatre sommes avec les étapes utiles.
3. On sait que 9 960 + 40 = 10 000. En déduire 9 960 + 39, sans dépasser 10 000 dans les étapes.''',[
('Préparer quatre détours','Chaque nombre se termine par 9 et manque de 1 pour atteindre la dizaine suivante.','Pour 9 : +10 puis −1. Pour 19 : +20 puis −1. Pour 29 : +30 puis −1. Pour 39 : +40 puis −1.','Les quatre corrections sont −1.'),
('Calculer puis corriger','Retirer une seule unité après chaque ajout de dizaines.','2 368 + 10 = 2 378 ; 2 378 − 1 = 2 377.\n5 407 + 20 = 5 427 ; 5 427 − 1 = 5 426.\n2 478 + 30 = 2 508 ; 2 508 − 1 = 2 507.\n6 291 + 40 = 6 331 ; 6 331 − 1 = 6 330.\n\n[IMAGE_2]','2 377 ; 5 426 ; 2 507 ; 6 330.'),
('Utiliser la borne de dix-mille','Ajouter 39 donne une unité de moins qu’ajouter 40.','9 960 + 40 = 10 000 ; 10 000 − 1 = 9 999. Aucun nombre intermédiaire ne dépasse 10 000.','9 960 + 39 = 9 999.')],
'1. +10, +20, +30, +40 puis −1.\n2. 2 377 ; 5 426 ; 2 507 ; 6 330.\n3. 9 999.',
'Ne pas confondre les familles : pour un ajout terminé par 9, on retire 1, pas 2.')
ex(4656,'Entraînement - Rendre l’unité retirée en trop',r'''Calculer 1 504 − 9 ; 3 207 − 19 ; 6 432 − 29 ; 4 001 − 39.

[IMAGE_1]

1. Choisir les retraits de dizaines entières. Faut-il ensuite ajouter ou retirer 1 ? Pourquoi ?
2. Calculer les quatre différences avec les étapes utiles.
3. Vérifier la dernière différence par une addition.''',[
('Retirer puis rendre','Retirer la dizaine suivante enlève une unité de trop.','Pour retirer 9, 19, 29 et 39, on retire 10, 20, 30 et 40. Dans chaque cas, on a retiré 1 de trop : il faut le rendre, donc ajouter 1.','−10, −20, −30, −40 puis +1.'),
('Faire attention au sens','La deuxième action est un petit ajout.','1 504 − 10 = 1 494 ; 1 494 + 1 = 1 495.\n3 207 − 20 = 3 187 ; 3 187 + 1 = 3 188.\n6 432 − 30 = 6 402 ; 6 402 + 1 = 6 403.\n4 001 − 40 = 3 961 ; 3 961 + 1 = 3 962.\n\n[IMAGE_2]','1 495 ; 3 188 ; 6 403 ; 3 962.'),
('Retrouver le premier terme','Ajouter le nombre retiré à la différence.','3 962 + 39 : 3 962 + 40 = 4 002 ; 4 002 − 1 = 4 001. On retrouve bien le nombre de départ.','3 962 + 39 = 4 001 : contrôle correct.')],
'1. Retirer 10, 20, 30, 40, puis ajouter 1.\n2. 1 495 ; 3 188 ; 6 403 ; 3 962.\n3. 3 962 + 39 = 4 001.',
'Retirer 30 puis retirer 1 enlève 31. Pour enlever 29, retirer 30 puis rendre 1.')
ex(4657,'Entraînement - Choisir une méthode adaptée',r'''Trois opérations : A : 4 100 − 39 ; B : 2 798 + 18 ; C : 3 400 + 20.

[IMAGE_1]

1. Pour A et B, choisir le détour et le sens de la correction.
2. Calculer A et B, puis dire si le résultat est plus petit ou plus grand que le nombre de départ.
3. Pour C, une correction est-elle utile ? Calculer et justifier.''',[
('Distinguer ajout et retrait','Identifier d’abord l’opération demandée.','A est un retrait de 39 : −40 puis +1. B est un ajout de 18 : +20 puis −2. On corrige selon ce qui a été retiré ou ajouté en trop.','A : −40 puis +1. B : +20 puis −2.'),
('Contrôler les deux sens','Calculer le détour, puis la correction.','A : 4 100 − 40 = 4 060 ; 4 060 + 1 = 4 061, plus petit que 4 100.\nB : 2 798 + 20 = 2 818 ; 2 818 − 2 = 2 816, plus grand que 2 798.\n\n[IMAGE_2]','A = 4 061 ; B = 2 816.'),
('Éviter un détour inutile','Ajouter 20 est déjà un ajout de dizaines entières.','3 400 + 20 = 3 420 : on ajoute directement deux dizaines. Aucun surplus n’a été ajouté, donc aucune correction n’est nécessaire.','C = 3 420, sans compensation.')],
'1. A : −40 puis +1 ; B : +20 puis −2.\n2. 4 061, plus petit ; 2 816, plus grand.\n3. 3 420 ; pas de correction.',
'La compensation sert à simplifier un calcul. Ne pas inventer une correction lorsque la quantité demandée a déjà été exactement ajoutée.')
ex(4658,'Entraînement - Retrouver la quantité manquante',r'''Compléter 2 871 + … = 2 900 et 6 400 − … = 6 371. Le schéma aide à comparer les quantités à une trentaine.

[IMAGE_1]

1. Trouver ce qu’il faut ajouter à 2 871 pour atteindre 2 900, en passant par un ajout de 30.
2. Trouver ce qu’il faut retirer à 6 400 pour arriver à 6 371, en passant par un retrait de 30.
3. Les deux nombres manquants sont-ils égaux ? Pourquoi les corrections vont-elles dans des sens opposés ?''',[
('Corriger un ajout de trente','Observer de combien le détour dépasse la cible.','2 871 + 30 = 2 901. Pour atteindre 2 900, on retire 1 : 2 901 − 1 = 2 900. On a donc ajouté 29.\n\n[IMAGE_2]','2 871 + 29 = 2 900.'),
('Corriger un retrait de trente','Observer de combien le détour passe sous la cible.','6 400 − 30 = 6 370. Pour atteindre 6 371, on rend 1 : 6 370 + 1 = 6 371. On a donc retiré 29.\n\n[IMAGE_3]','6 400 − 29 = 6 371.'),
('Expliquer les deux corrections','La quantité 29 vaut 30 moins 1, mais les opérations de départ diffèrent.','Oui, les deux nombres manquants valent 29. L’ajout de 30 est trop grand : on retire 1. Le retrait de 30 est trop grand : on rend 1.','Même quantité 29 ; corrections −1 pour l’ajout et +1 pour le retrait.')],
'1. 29.\n2. 29.\n3. Oui ; retirer le surplus ajouté, rendre le surplus retiré.',
'Les pointillés représentent la quantité ajoutée ou retirée, pas le résultat intermédiaire du détour.')
ex(4659,'Problème - Recevoir de nouveaux livres',r'''Une médiathèque possède 3 487 livres et en reçoit 38. On peut imaginer une livraison de quatre paquets de dix, puis reprendre les livres en trop.

[IMAGE_1]

1. Écrire l’opération qui donne le nouveau nombre de livres et expliquer son sens.
2. Utiliser un détour par 40 pour calculer le nouveau total.
3. Vérifier en ajoutant cette fois 30 puis 8.''',[
('Réunir le stock et la livraison','Une livraison s’ajoute aux livres déjà présents.','Le nouveau total se calcule par 3 487 + 38. Il doit être plus grand que 3 487, car aucun livre ne quitte la médiathèque.','Opération : 3 487 + 38.'),
('Ajouter quatre dizaines puis corriger','Quatre paquets de dix contiennent deux livres de trop.','3 487 + 40 = 3 527 ; 3 527 − 2 = 3 525.\n\n[IMAGE_2]','La médiathèque a maintenant 3 525 livres.'),
('Vérifier par une décomposition','Partager les 38 livres reçus en 30 et 8.','3 487 + 30 = 3 517 ; 3 517 + 8 = 3 525. On retrouve le même total par un autre chemin.','Total confirmé : 3 525 livres.')],
'1. 3 487 + 38.\n2. 3 525 livres.\n3. 3 517 puis 3 525 livres.',
'Les 40 livres du détour ne sont pas la vraie livraison. Reprendre les deux livres en trop avant d’annoncer le total.')
ex(4660,'Problème - Diminuer un stock',r'''Une réserve contient 2 604 feuilles. Une classe utilise 19 feuilles.

[IMAGE_1]

1. Écrire l’opération qui donne le nombre de feuilles restantes et expliquer pourquoi on retire.
2. Calculer en retirant d’abord 20 feuilles, puis en corrigeant.
3. Si la classe avait utilisé 20 feuilles au lieu de 19, combien resterait-il ? Comparer les deux stocks.''',[
('Retirer les feuilles utilisées','Les feuilles utilisées ne sont plus dans la réserve.','On calcule 2 604 − 19. Le résultat doit être plus petit que le stock de départ.','Opération : 2 604 − 19.'),
('Rendre la feuille retirée en trop','Retirer 20 enlève une feuille de trop.','2 604 − 20 = 2 584 ; 2 584 + 1 = 2 585.\n\n[IMAGE_2]','Il reste 2 585 feuilles.'),
('Comparer deux retraits proches','Une feuille utilisée de plus laisse une feuille de moins.','Avec 20 feuilles utilisées, il reste 2 604 − 20 = 2 584 feuilles. C’est une feuille de moins que 2 585 ; cela confirme le sens de la correction précédente.','2 584 feuilles si on utilise 20 ; une de moins.')],
'1. 2 604 − 19.\n2. 2 585 feuilles.\n3. 2 584 feuilles, une de moins.',
'Le petit ajout de 1 corrige seulement le détour de calcul. Il ne représente pas une nouvelle livraison de feuilles.')
ex(4661,'Synthèse - Réparer une correction dans le mauvais sens',r'''Pour calculer 1 450 − 29, Noé propose de retirer 30, puis de retirer encore 1. Le dessin montre sa proposition ; les nombres intermédiaires sont à chercher.

[IMAGE_1]

1. Calculer le résultat obtenu par Noé. Quelle quantité a-t-il réellement retirée ?
2. Corriger sa deuxième action et calculer 1 450 − 29.
3. Comparer les deux résultats, puis vérifier la bonne différence par une addition.''',[
('Analyser la proposition','Deux retraits s’ajoutent : on a retiré 30 puis encore 1.','1 450 − 30 = 1 420 ; 1 420 − 1 = 1 419. Noé a retiré 31 au lieu de 29 : sa réponse est trop petite.','Proposition de Noé : 1 419 ; retrait réel de 31.'),
('Rendre au lieu de retirer encore','Le premier retrait de 30 a déjà enlevé une unité de trop.','Il faut ajouter 1 : 1 450 − 30 = 1 420 ; 1 420 + 1 = 1 421.\n\n[IMAGE_2]','1 450 − 29 = 1 421.'),
('Mesurer l’erreur puis vérifier','Comparer les résultats et retrouver le premier terme.','1 421 − 1 419 = 2 : la mauvaise réponse était trop petite de 2. Vérification : 1 421 + 30 = 1 451 ; 1 451 − 1 = 1 450, donc 1 421 + 29 = 1 450.','Erreur de 2 ; bonne différence confirmée : 1 421.')],
'1. 1 419 ; il a retiré 31.\n2. Ajouter 1 après −30 : 1 421.\n3. Écart de 2 ; 1 421 + 29 = 1 450.',
'Remplacer +1 par −1 ne crée pas un écart de 1 entre les réponses : on se place d’un côté puis de l’autre du même nombre intermédiaire, donc l’écart vaut 2.')
write('exercices.txt','\n'.join(E))
write('exercices_retires.txt','')
write('etat.json',json.dumps({'statut':'en_cours','agent':'Codex directement — sans sous-agent','maj':'2026-11-14'},ensure_ascii=False))
