"""Rédaction initiale unique ; les fichiers finaux relus font foi."""
from pathlib import Path
D=Path(__file__).resolve().parent
def write(n,t):(D/n).write_text(t.strip()+'\n',encoding='utf-8')
write('cours_364.txt',r'''Titre: Calculer et comparer des durées

<!-- optitab:1 -->
::: objectifs
- Distinguer un instant et une durée.
- Échanger des heures contre des minutes.
- Calculer une durée, une heure d’arrivée ou une heure de départ.
- Comparer des durées et résoudre un problème en une ou deux étapes.
:::

## I. Un instant et un temps écoulé

8 h 45 indique un instant de la journée. Une durée indique le temps qui s’écoule entre deux instants, par exemple la durée d’une sortie.

::: propriete
$$1\text{ h}=60\text{ min}.$$
Une heure ne vaut pas cent minutes. Les situations de ce chapitre se déroulent dans une même journée.
:::

[IMAGE_1]

::: methode Échanger puis regrouper
Pour exprimer 2 h 20 min en minutes, on compte deux groupes de soixante, puis vingt minutes :
$$2\times60+20=140.$$
Dans l’autre sens, on forme des groupes de soixante minutes.
:::

## II. Trouver la durée entre deux instants

Une sortie commence à 8 h 45 et se termine à 10 h 10. On peut passer par les heures entières pour calculer les durées plus facilement.

[IMAGE_2]

::: methode Lire une frise orientée
Dans les frises de ce chapitre, le temps avance du haut vers le bas, dans le sens de la grande flèche. Les instants sont écrits à droite. Les bonds de gauche montrent les durées entre les instants.
:::

On compte 15 min jusqu’à 9 h, puis 60 min jusqu’à 10 h, puis 10 min jusqu’à 10 h 10.

[IMAGE_3]

::: resultat
$$15+60+10=85.$$
La sortie dure 85 min, soit 1 h 25 min.
:::

## III. Trouver l’heure d’arrivée

Une activité commence à 14 h 35 et dure 50 min. On avance dans le temps : il faut ajouter la durée au départ.

[IMAGE_4]

::: etape Passer par quinze heures
De 14 h 35 à 15 h, on compte $60-35=25$ minutes. Il reste $50-25=25$ minutes à ajouter après 15 h. L’activité se termine à 15 h 25.
:::

## IV. Retrouver l’heure de départ

Une sortie se termine à 11 h 10 et dure 1 h 25 min. Pour retrouver son départ, on remonte la frise.

[IMAGE_5]

::: methode Revenir en arrière puis vérifier
On retire d’abord une heure : de 11 h 10, on revient à 10 h 10. On retire encore 25 min : dix minutes pour revenir à 10 h, puis quinze minutes pour arriver à 9 h 45.
La sortie a commencé à 9 h 45. Pour vérifier, on ajoute 1 h 25 min : on retrouve 11 h 10.
:::

## V. Comparer et réunir des durées

Pour comparer deux durées, on les exprime dans la même unité. Par exemple, 1 h 20 min correspondent à 80 min.

[IMAGE_6]

::: exemple Comparer des valeurs
$$60+20=80.$$
$$80>75.$$
1 h 20 min est donc plus long que 75 min.
:::

Pour deux activités successives, on peut calculer chaque arrivée ou réunir leurs durées avant d’avancer sur la frise.

::: attention Éviter les pièges
Changer de nombre d’heures sur une horloge ne signifie pas qu’une heure entière s’est écoulée. De 8 h 50 à 9 h 10, on ne peut pas compter simplement une heure. Il faut chercher les minutes écoulées.
:::

::: retenir Pour réussir
Identifier le départ, l’arrivée et la durée. Utiliser soixante minutes pour une heure. Avancer pour chercher une arrivée ; revenir pour chercher un départ. Pour une durée, réunir les bonds entre les instants. Comparer dans la même unité et vérifier avec le trajet inverse.
:::
''')
write('fiche_302.txt',r'''Titre: Calculer et comparer des durées

<!-- optitab:1 -->
::: propriete
$$1\text{ h}=60\text{ min}.$$
Un instant indique quand un événement a lieu. Une durée indique combien de temps il dure.
:::

[IMAGE_1]

::: methode Choisir la recherche
Durée : compter les bonds entre le départ et l’arrivée. Arrivée : ajouter la durée au départ. Départ : retirer la durée de l’arrivée.
:::

::: methode Utiliser une frise
Repérer son sens. Ici, le temps avance du haut vers le bas. Passer par une heure entière aide à compter les minutes. Pour retrouver un départ, on remonte les bonds.
:::

::: retenir Comparer et vérifier
Exprimer les durées dans la même unité. Réunir les durées de deux activités successives. Vérifier qu’en ajoutant la durée au départ, on retrouve l’arrivée.
:::

::: attention
Une heure vaut soixante minutes. Changer d’heure sur le cadran ne signifie pas qu’une heure entière s’est écoulée.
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
ex(4878,'Découverte - Échanger les heures et les minutes',
'On veut exprimer deux durées autrement : A, 2 h 15 min ; B, 95 min.',
['Exprimer A uniquement en minutes.', 'Exprimer B en heures et minutes.', 'Noé écrit que 2 h 15 min valent 215 min. Expliquer l’erreur et vérifier les deux bonnes conversions.'],[
('Échanger deux heures','Compter soixante minutes par heure.',r'$2\times60=120$, puis $120+15=135$.','A vaut 135 min.','135 min.'),
('Former une heure','Retirer un groupe de soixante minutes.',r'$95-60=35$. Il y a une heure et trente-cinq minutes.','B vaut 1 h 35 min.','1 h 35 min.'),
('Vérifier les groupes de soixante','Une heure ne vaut pas cent minutes.',r'Noé a utilisé cent minutes par heure. On vérifie au contraire $60+60+15=135$ et $60+35=95$.','Les deux conversions utilisent bien soixante minutes pour une heure.','2 h 15 min : 135 min ; 1 h 35 min : 95 min.')
], 'On ne colle pas les nombres d’heures et de minutes pour obtenir une durée en minutes.','easy')
ex(4879,'Entraînement - Comparer des durées et deux intervalles',
'On compare des durées données, puis deux intervalles : A, de 8 h 30 à 8 h 50 ; B, de 15 h 40 à 16 h 05. Les frises se lisent dans le sens des flèches.',
['Comparer 2 h à 130 min.', 'Comparer 1 h 45 min à 100 min.', 'Calculer les durées des intervalles A et B, puis indiquer lequel dure le plus longtemps.'],[
('Comparer dans une même unité','Échanger les heures contre des minutes.',r'$2\times60=120$. Comme $120<130$, deux heures sont moins longues que cent trente minutes.','2 h est inférieur à 130 min.','2 h est inférieur à 130 min.'),
('Réunir heures et minutes','Ajouter les quarante-cinq minutes à une heure.',r'$60+45=105$. Comme $105>100$, une heure quarante-cinq est plus longue que cent minutes.','1 h 45 min est supérieur à 100 min.','1 h 45 min est supérieur à 100 min.'),
('Comparer deux temps écoulés','Compter les bonds de chaque frise.',r'A dure $50-30=20$ minutes. Pour B, on compte $60-40=20$ minutes jusqu’à 16 h, puis 5 minutes : $20+5=25$. Comme $25>20$, B dure plus longtemps.','A dure 20 min ; B dure 25 min. B est le plus long.','A : 20 min ; B : 25 min ; B dure le plus longtemps.')
], 'On compare les temps écoulés, pas les heures de départ ou d’arrivée prises seules.',image_step=3)
ex(4880,'Entraînement - Passer par une heure entière',
'Une activité commence à 9 h 20 et se termine à 10 h 05. On passe par 10 h pour trouver sa durée.',
['Calculer le temps écoulé de 9 h 20 à 10 h.', 'Calculer le temps écoulé de 10 h à 10 h 05.', 'Réunir les deux durées et vérifier en repartant de 9 h 20.'],[
('Atteindre dix heures','Compléter les minutes jusqu’à soixante.',r'$60-20=40$.','Le premier bond dure 40 min.','40 min.'),
('Ajouter les dernières minutes','Compter après l’heure entière.','De 10 h à 10 h 05, il s’écoule cinq minutes.','Le second bond dure 5 min.','5 min.'),
('Réunir et contrôler','Additionner les deux bonds.',r'$40+5=45$. En partant de 9 h 20, quarante minutes amènent à 10 h, puis cinq minutes à 10 h 05.','L’activité dure 45 min.','45 min.')
], '10 h 05 est un instant ; 45 min est la durée de l’activité.',image_step=3)
ex(4881,'Entraînement - Mesurer une durée de plus d’une heure',
'Une séance commence à 13 h 48 et se termine à 15 h 12. La frise fait apparaître les heures entières de 14 h et de 15 h.',
['Calculer la durée du premier bond jusqu’à 14 h.', 'Calculer toute la durée de la séance en réunissant les trois bonds.', 'Vérifier en exprimant les deux instants en minutes depuis minuit.'],[
('Compléter jusqu’à quatorze heures','Chercher le complément de quarante-huit à soixante.',r'$60-48=12$.','Le premier bond dure 12 min.','12 min.'),
('Réunir trois durées','Garder l’heure entière située au milieu.',r'De 14 h à 15 h, il s’écoule 60 min. De 15 h à 15 h 12, il s’écoule 12 min. On réunit $12+60+12=84$ minutes. Comme $84=60+24$, cela donne 1 h 24 min.','La séance dure 1 h 24 min.','84 min, soit 1 h 24 min.'),
('Contrôler avec une origine commune','Compter les minutes depuis le début de la journée.',r'$13\times60+48=828$ et $15\times60+12=912$. La différence est $912-828=84$ minutes.','La vérification retrouve 84 min.','912 − 828 = 84 min.')
], 'Le nombre d’heures affiché a augmenté de deux, mais la durée n’est pas deux heures entières.')
ex(4882,'Entraînement - Chercher l’heure de fin d’un film',
'Un film commence à 14 h 35 et dure 1 h 40 min. On cherche son heure de fin dans la même journée.',
['À quelle heure arrive-t-on après la première heure du film ?', 'Ajouter les quarante minutes restantes pour trouver la fin.', 'Vérifier en minutes depuis minuit et donner la durée totale du film en minutes.'],[
('Avancer d’une heure','Garder les mêmes minutes en ajoutant une heure.','Une heure après 14 h 35, il est 15 h 35.','Le premier instant intermédiaire est 15 h 35.','15 h 35.'),
('Ajouter les dernières minutes','Passer par seize heures.',r'De 15 h 35 à 16 h, il manque $60-35=25$ minutes. Il reste $40-25=15$ minutes. On arrive à 16 h 15.','Le film se termine à 16 h 15.','16 h 15.'),
('Contrôler la somme','Exprimer le départ et la durée en minutes.',r'La durée vaut $60+40=100$ minutes. Le départ vaut $14\times60+35=875$ minutes depuis minuit. On ajoute $875+100=975$. Or $16\times60+15=975$.','Les deux démarches donnent 16 h 15.','100 min ; 875 + 100 = 975 min depuis minuit.')
], 'Ajouter quarante minutes à trente-cinq minutes fait dépasser une heure : on ne peut pas écrire 15 h 75.')
ex(4883,'Entraînement - Retrouver le départ d’une sortie',
'Une sortie dure 1 h 25 min et se termine à 11 h 10. On remonte les bonds pour retrouver son départ.',
['Retirer d’abord une heure à l’heure d’arrivée.', 'Retirer les vingt-cinq minutes restantes pour trouver le départ.', 'Vérifier en avançant du départ jusqu’à l’arrivée.'],[
('Revenir d’une heure','Retirer une heure en conservant les minutes.','Une heure avant 11 h 10, il est 10 h 10.','L’instant intermédiaire est 10 h 10.','10 h 10.'),
('Revenir encore de vingt-cinq minutes','Passer par dix heures.',r'On retire dix minutes pour revenir à 10 h. Il reste $25-10=15$ minutes à retirer. Quinze minutes avant 10 h, il est 9 h 45.','La sortie a commencé à 9 h 45.','9 h 45.'),
('Contrôler dans l’autre sens','Ajouter la durée au départ trouvé.',r'De 9 h 45, une heure amène à 10 h 45 ; vingt-cinq minutes de plus amènent à 11 h 10. En minutes, $585+85=670$.','On retrouve bien l’arrivée prévue.','9 h 45, puis 1 h 25 min : 11 h 10.')
], 'Pour chercher le départ, on retire la durée de l’arrivée ; on ne l’ajoute pas.')
ex(4884,'Problème - Suivre deux trajets successifs',
'Un train part à 7 h 18. Il roule d’abord 1 h 30 min, puis encore 42 min. Il n’y a pas de pause entre les deux trajets.',
['Calculer l’heure à la fin du premier trajet.', 'Calculer l’heure d’arrivée après le second trajet.', 'Calculer la durée totale et vérifier l’arrivée avec cette durée.'],[
('Ajouter la première durée','Avancer d’une heure puis de trente minutes.','Une heure après 7 h 18, il est 8 h 18. Trente minutes après, il est 8 h 48.','Le premier trajet se termine à 8 h 48.','8 h 48.'),
('Continuer depuis l’instant intermédiaire','Ajouter quarante-deux minutes à 8 h 48.',r'Il faut $60-48=12$ minutes pour arriver à 9 h. Il reste $42-12=30$ minutes. Le train arrive à 9 h 30.','L’arrivée est à 9 h 30.','9 h 30.'),
('Vérifier avec la durée réunie','Ajouter les deux temps de trajet.',r'$60+30+42=132$ minutes, soit 2 h 12 min, car $132=120+12$. En minutes depuis minuit, le départ vaut 438 et $438+132=570$. Cela correspond à 9 h 30.','Les deux trajets durent 2 h 12 min au total.','132 min, soit 2 h 12 min ; arrivée vérifiée à 9 h 30.')
], 'Le second trajet commence à la fin du premier, pas à l’heure de départ du train.')
ex(4885,'Problème - Réunir les durées avant de chercher la fin',
'Une visite dure 45 min, puis une marche dure 25 min. On commence la visite à 10 h 20 et on enchaîne directement avec la marche.',
['Calculer la durée totale des deux activités et la regrouper en heures et minutes.', 'En déduire l’heure de fin des deux activités.', 'Vérifier en retirant d’abord la marche, puis la visite, depuis la fin trouvée.'],[
('Réunir les temps successifs','Additionner avant de chercher l’arrivée.',r'$45+25=70$ minutes. Comme $70=60+10$, cela donne 1 h 10 min.','Les deux activités durent 1 h 10 min.','70 min, soit 1 h 10 min.'),
('Avancer depuis le départ','Ajouter une heure puis dix minutes.','Une heure après 10 h 20, il est 11 h 20. Dix minutes de plus amènent à 11 h 30.','Les deux activités se terminent à 11 h 30.','11 h 30.'),
('Revenir dans l’ordre inverse','Retirer les durées de la dernière activité à la première.','De 11 h 30, on retire 25 min : il est 11 h 05, à la fin de la visite. On retire encore 45 min : on retrouve 10 h 20.','Le retour confirme l’heure de départ.','11 h 30 moins 25 min : 11 h 05 ; puis moins 45 min : 10 h 20.')
], 'Il n’y a pas de pause à ajouter : seules les deux durées indiquées sont à réunir.')
ex(4886,'Synthèse - Vérifier une affirmation sur le changement d’heure',
'Noé affirme : « De 8 h 50 à 9 h 10, il s’écoule 60 minutes, parce que l’on passe de huit heures à neuf heures. » On veut vérifier son affirmation avec une frise.',
['Calculer le temps écoulé de 8 h 50 à 9 h.', 'Calculer le temps écoulé de 9 h à 9 h 10, puis la durée totale.', 'Répondre à Noé et vérifier la bonne durée en avançant depuis le départ.'],[
('Atteindre neuf heures','Compléter cinquante minutes jusqu’à soixante.',r'$60-50=10$ minutes.','Le premier bond dure 10 min.','10 min.'),
('Réunir les deux petits bonds','Ajouter les minutes après neuf heures.',r'De 9 h à 9 h 10, il s’écoule dix minutes. Le total vaut $10+10=20$ minutes.','La durée totale est de 20 min.','10 min de plus ; total : 20 min.'),
('Corriger l’affirmation','Distinguer l’heure affichée du temps réellement passé.','Noé a tort : changer de nombre d’heures sur le cadran ne signifie pas qu’une heure entière s’est écoulée. Depuis 8 h 50, dix minutes amènent à 9 h et encore dix minutes à 9 h 10.','La bonne durée est de 20 min, pas de 60 min.','Noé a tort ; 20 min permettent de retrouver 9 h 10.')
], 'Pour vérifier une durée, suivre les minutes écoulées et retrouver l’arrivée.','hard')
write('exercices.txt','\n'.join(EX))
write('exercices_retires.txt','')
print('363 : cours, fiche, neuf exercices et 27 questions.')
