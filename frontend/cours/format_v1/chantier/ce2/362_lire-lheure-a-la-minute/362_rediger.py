"""Rédaction initiale unique ; les fichiers finaux relus font foi."""
from pathlib import Path
D=Path(__file__).resolve().parent
def write(n,t):(D/n).write_text(t.strip()+'\n',encoding='utf-8')
write('cours_363.txt',r'''Titre: Lire l’heure à la minute

<!-- optitab:1 -->
::: objectifs
- Lire une heure sur un cadran à aiguilles et sur un affichage digital.
- Placer les aiguilles pour une heure donnée, à la minute près.
- Comprendre « et quart », « et demie » et « moins ».
- Distinguer le matin, l’après-midi, midi et minuit.
:::

## I. Deux aiguilles qui avancent

Une horloge possède une petite aiguille pour les heures et une grande pour les minutes. Elles tournent dans le même sens. La petite aiguille avance aussi pendant que les minutes passent.

[IMAGE_1]

::: methode Lire les heures
La petite aiguille est entre 8 et 9 : huit heures sont passées, mais il n’est pas encore neuf heures. La grande aiguille indique vingt minutes. Le matin, on lit 8 h 20.
:::

## II. Compter les minutes

Un tour de la grande aiguille correspond à une heure, soit soixante minutes.

::: propriete
$$1\text{ h}=60\text{ min}.$$
Entre deux nombres voisins du cadran, il y a cinq petites graduations de minutes. Chaque petite graduation correspond à une minute.
:::

Sur le 1, on lit 5 min ; sur le 2, 10 min ; sur le 3, 15 min. Pour dix-huit minutes, on avance encore de trois petites graduations après le 3.

[IMAGE_2]

::: attention Lire une valeur, pas seulement un nombre
La grande aiguille sur le 4 indique vingt minutes, pas quatre minutes. À l’heure entière, elle revient sur le 12 : zéro minute s’est écoulée depuis cette heure.
:::

## III. Lire à la minute près

On repère d’abord la dernière heure entière passée avec la petite aiguille. On lit ensuite les minutes avec la grande.

[IMAGE_3]

::: exemple Une heure de l’après-midi
La petite aiguille est entre 3 et 4. La grande atteint la deuxième petite graduation après le 8 : $8\times5=40$, puis $40+2=42$ minutes. L’après-midi, trois heures passées s’écrivent quinze heures.
On lit 15 h 42. Un affichage digital peut indiquer **15:42** : à gauche les heures, à droite les minutes.
:::

## IV. Placer les aiguilles

Pour représenter 6 h 18, on place la grande aiguille à la dix-huitième graduation depuis le 12, dans le sens des aiguilles d’une montre. La petite se place entre 6 et 7, encore plus près du 6.

[IMAGE_4]

::: methode Faire avancer les deux aiguilles
La petite aiguille n’attend pas la fin de l’heure pour bouger. À trente minutes, elle est à mi-chemin entre deux heures. À cinquante minutes, elle est déjà proche de l’heure suivante.
:::

On peut vérifier avec une horloge d’apprentissage : faire tourner la grande aiguille et observer le déplacement progressif de la petite.

## V. Dire l’heure autrement

Un quart d’heure vaut quinze minutes ; une demi-heure vaut trente minutes.

[IMAGE_5]

::: exemple Les mots de l’heure
7 h 15 : sept heures et quart. 9 h 30 : neuf heures et demie. 11 h 45 : midi moins le quart.
:::

::: methode Comprendre « moins »
On annonce l’heure qui va arriver, puis le nombre de minutes qui manquent. Neuf heures moins le quart signifie qu’il manque quinze minutes avant 9 h :
$$60-15=45.$$
Il est donc 8 h 45. Quatre heures moins vingt correspondent à 3 h 40, car $60-20=40$.
:::

## VI. Préciser le moment de la journée

Un cadran à douze nombres peut représenter deux moments différents d’une même journée. Le contexte est indispensable.

[IMAGE_6]

::: propriete Lire sur vingt-quatre heures
Trois heures quinze du matin s’écrivent 3 h 15. Trois heures quinze de l’après-midi s’écrivent 15 h 15.
Midi correspond à 12 h 00 et minuit à 0 h 00 : les aiguilles sont dans la même position, mais les moments sont différents.
:::

::: retenir Pour réussir
Distinguer petite et grande aiguilles. Repérer l’heure déjà passée. Compter les minutes par cinq puis par une. Ne pas laisser la petite aiguille immobile sur le dernier nombre. Préciser matin, après-midi ou soir quand le cadran ne suffit pas.
:::
''')
write('fiche_301.txt',r'''Titre: Lire l’heure à la minute

<!-- optitab:1 -->
::: propriete
$$1\text{ h}=60\text{ min}.$$
La petite aiguille indique les heures ; la grande indique les minutes. Chaque petite graduation vaut une minute. D’un nombre au suivant, on compte cinq minutes.
:::

[IMAGE_1]

::: methode Lire et placer
Repérer la dernière heure entière passée, puis compter les minutes. Pour 6 h 18, la grande aiguille va trois graduations après le 3 ; la petite avance entre 6 et 7.
:::

::: retenir Les mots utiles
Et quart : quinze minutes. Et demie : trente minutes. Moins le quart : quinze minutes avant l’heure annoncée. Ainsi, 11 h 45 se dit midi moins le quart.
:::

::: retenir Préciser le moment
3 h 15 et 15 h 15 ont la même position sur le cadran. Midi s’écrit 12 h 00 ; minuit, 0 h 00. Un affichage comme 15:42 donne les heures puis les minutes.
:::

::: attention
La petite aiguille avance tout au long de l’heure. Près de l’heure suivante ne signifie pas que cette heure est déjà passée.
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
ex(4869,'Découverte - Lire deux horloges du matin',
'Les horloges A et B indiquent deux heures du matin. Chaque cadran possède soixante graduations de minutes.',
['Lire l’heure complète sur A en expliquant les deux aiguilles.', 'Lire l’heure complète sur B.', 'Sur B, pourquoi ne faut-il pas laisser la petite aiguille exactement sur le 10 ?'],[
('Lire A','Lire la petite aiguille puis la grande.',r'La petite aiguille a dépassé 8 sans atteindre 9. La grande est sur le 4 : $4\times5=20$ minutes.','A indique 8 h 20.','8 h 20.'),
('Lire B','Compter les minutes par groupes de cinq.',r'La petite aiguille est entre 10 et 11. La grande est sur le 7 : $7\times5=35$ minutes.','B indique 10 h 35.','10 h 35.'),
('Comprendre le déplacement des heures','La petite aiguille avance progressivement.','Depuis dix heures, trente-cinq minutes sont passées. C’est plus qu’une demi-heure : la petite aiguille a dépassé la moitié du chemin entre 10 et 11.','Elle est entre 10 et 11, un peu après le milieu.','Elle avance pendant les minutes ; elle est après le milieu entre 10 et 11.')
], 'La grande aiguille sur le 7 ne signifie pas sept minutes.','easy')
ex(4870,'Entraînement - Lire à une minute près l’après-midi',
'Cette horloge est observée l’après-midi. On cherche son heure exacte, puis son écriture sur un affichage digital.',
['Lire les minutes en comptant à partir du nombre 8 du cadran.', 'Lire l’heure complète de l’après-midi.', 'Écrire cette heure comme sur un affichage digital et expliquer les deux groupes de chiffres.'],[
('Compter après quarante minutes','Le nombre 8 représente quarante minutes.',r'$8\times5=40$. La grande aiguille avance encore de deux petites graduations : $40+2=42$.','La grande aiguille indique 42 min.','42 min.'),
('Utiliser le contexte de la journée','La petite aiguille a dépassé 3, mais pas encore 4.','L’après-midi, trois heures s’écrivent quinze heures. Avec quarante-deux minutes, on obtient 15 h 42.','Il est 15 h 42.','15 h 42.'),
('Lire un affichage digital','Les deux-points séparent heures et minutes.','On écrit 15:42. Le groupe 15 indique les heures et le groupe 42 indique les minutes.','L’affichage est 15:42.','15:42 : quinze heures et quarante-deux minutes.')
], 'La petite aiguille est proche du 4, mais quatre heures ne sont pas encore passées.')
ex(4871,'Entraînement - Placer les aiguilles de treize heures vingt-cinq',
'Sur ton cahier, reproduire le cadran sans aiguilles pour représenter 13 h 25.',
['Sur quel nombre placer la grande aiguille ? Expliquer.', 'Placer la petite aiguille, puis dessiner les deux aiguilles.', 'La petite aiguille doit-elle être avant ou après le milieu entre 1 et 2 ? Justifier.'],[
('Placer les minutes','Compter cinq minutes par nombre.',r'$5\times5=25$. La grande aiguille se place donc sur le 5.','La grande aiguille pointe vers le 5.','Sur le 5.'),
('Placer les heures','Treize heures correspondent au 1 sur ce cadran.','La petite aiguille a dépassé 1 sans atteindre 2. On la dessine entre ces deux nombres ; elle est plus courte que l’aiguille des minutes.','Le cadran représente 13 h 25.','Petite aiguille entre 1 et 2 ; grande aiguille sur 5.'),
('Vérifier le déplacement','Comparer vingt-cinq minutes à la demi-heure.',r'$25<30$. La moitié de l’heure n’est pas encore écoulée.','La petite aiguille reste avant le milieu entre 1 et 2.','Avant le milieu, car 25 min sont moins que 30 min.')
], 'La petite aiguille ne reste pas exactement sur le 1 quand vingt-cinq minutes sont passées.')
ex(4872,'Entraînement - Placer une heure à dix-huit minutes',
'Sur ton cahier, reproduire le cadran sans aiguilles pour représenter 6 h 18 du matin.',
['Indiquer la petite graduation précise où placer la grande aiguille.', 'Placer la petite aiguille et dessiner l’heure demandée.', 'Expliquer pourquoi placer la petite aiguille sur le 6 exactement serait une erreur.'],[
('Repérer la dix-huitième graduation','Partir du repère de quinze minutes.',r'Le nombre 3 correspond à quinze minutes. Il faut encore $18-15=3$ minutes : on avance de trois petites graduations après le 3.','La grande aiguille pointe trois graduations après le 3.','Troisième petite graduation après le 3.'),
('Faire avancer la petite aiguille','Dix-huit minutes se sont déjà écoulées depuis six heures.','On place la petite aiguille entre 6 et 7. Elle est encore plus près du 6, car dix-huit minutes représentent moins d’une demi-heure.','Les deux aiguilles représentent 6 h 18.','Petite aiguille entre 6 et 7, plus près du 6.'),
('Éviter une aiguille immobile','La petite aiguille avance pendant toute l’heure.','Elle pointe exactement vers 6 à six heures entières. À 6 h 18, elle a déjà avancé vers 7.','Il faut la placer après le 6.','Sur 6 exactement conviendrait à 6 h 00, pas à 6 h 18.')
], 'On compte les petites graduations de minutes, pas seulement les nombres écrits sur le cadran.')
ex(4873,'Entraînement - Comprendre les heures avec le mot moins',
'On veut représenter deux heures du matin : A, neuf heures moins le quart ; B, quatre heures moins vingt. Les cadrans sont à compléter sur le cahier.',
['Écrire A en heures et minutes.', 'Écrire B en heures et minutes.', 'Placer les deux paires d’aiguilles et expliquer quelle heure entière est déjà passée dans chaque cas.'],[
('Chercher quinze minutes avant neuf heures','Moins le quart signifie quinze minutes avant l’heure annoncée.',r'Il est encore huit heures passées. Dans l’heure, $60-15=45$ minutes sont écoulées.','A correspond à 8 h 45.','8 h 45.'),
('Chercher vingt minutes avant quatre heures','Revenir dans l’heure qui précède.',r'Il est encore trois heures passées. On calcule $60-20=40$ minutes.','B correspond à 3 h 40.','3 h 40.'),
('Placer les aiguilles','Utiliser l’heure déjà passée, puis les minutes.','Pour A, la grande aiguille va sur le 9 ; la petite est entre 8 et 9, proche du 9. Pour B, la grande va sur le 8 ; la petite est entre 3 et 4, plus proche du 4.','A a dépassé huit heures ; B a dépassé trois heures.','A : grande sur 9, petite entre 8 et 9. B : grande sur 8, petite entre 3 et 4.')
], 'Le nombre annoncé avant moins est l’heure qui va arriver, pas celle qui vient de passer.',image_step=3)
ex(4874,'Entraînement - Préciser le moment de la journée',
'Le cadran A représente deux heures dix de l’après-midi. Le cadran B représente sept heures cinquante du soir. Le cadran C est à compléter pour midi ou minuit.',
['Écrire l’heure A dans la notation sur vingt-quatre heures.', 'Écrire de la même manière l’heure B.', 'Écrire midi et minuit dans cette notation, puis placer leurs aiguilles sur C. Pourquoi faut-il préciser le contexte ?'],[
('Écrire une heure de l’après-midi','Ajouter douze aux heures du cadran.',r'$2+12=14$. Les dix minutes ne changent pas.','A correspond à 14 h 10.','14 h 10.'),
('Écrire une heure du soir','Utiliser la même correspondance.',r'$7+12=19$. On conserve les cinquante minutes.','B correspond à 19 h 50.','19 h 50.'),
('Distinguer midi de minuit','Le cadran ne précise pas à lui seul le moment de la journée.','Midi s’écrit 12 h 00 et minuit 0 h 00. Dans les deux cas, les deux aiguilles pointent vers le 12. Le contexte permet de savoir de quel moment on parle.','Même position des aiguilles, mais deux moments différents.','Midi : 12 h 00 ; minuit : 0 h 00. Les deux aiguilles sont sur 12.')
], 'On ne rajoute pas douze aux minutes. Midi et minuit ne sont pas le même moment.',image_step=3)
ex(4875,'Problème - Lire l’horloge juste avant midi',
'Cette horloge est observée le matin, peu avant midi. La petite aiguille est très proche du 12.',
['Lire l’heure complète avec les deux aiguilles.', 'Dire cette heure en utilisant midi et le mot moins.', 'La petite aiguille doit-elle être sur 11, entre 11 et 12 ou exactement sur 12 ? Justifier.'],[
('Lire sans anticiper l’heure suivante','Repérer la dernière heure entière réellement passée.',r'La petite aiguille est encore entre 11 et 12. La grande est sur le 11 : $11\times5=55$ minutes.','Il est 11 h 55.','11 h 55.'),
('Compter ce qui manque avant midi','Compléter les minutes jusqu’à soixante.',r'$60-55=5$. Il manque cinq minutes avant midi.','On dit midi moins cinq.','Midi moins cinq.'),
('Placer la petite aiguille','Elle avance progressivement jusqu’à midi.','Elle a dépassé 11 et elle n’a pas encore atteint 12. Comme cinquante-cinq minutes sont déjà passées, elle est très proche du 12.','La petite aiguille est entre 11 et 12, tout près du 12.','Entre 11 et 12, très près du 12.')
], 'Une petite aiguille presque sur 12 ne suffit pas pour lire midi : il faut aussi regarder les minutes.')
ex(4876,'Entraînement - Dire l’heure avec quart et demie',
'Les trois cadrans du matin correspondent à A : 7 h 15 ; B : 9 h 30 ; C : 11 h 45. On veut dire ces heures autrement.',
['Dire l’heure A avec le mot quart.', 'Dire l’heure B avec le mot demie et expliquer la position de sa petite aiguille.', 'Dire l’heure C en utilisant midi et quart. Expliquer le lien avec les minutes.'],[
('Nommer quinze minutes','Un quart d’heure correspond à quinze minutes.','7 h 15 se dit sept heures et quart. La grande aiguille est sur le 3.','A : sept heures et quart.','Sept heures et quart.'),
('Nommer trente minutes','Une demi-heure correspond à trente minutes.','9 h 30 se dit neuf heures et demie. La petite aiguille est au milieu entre 9 et 10, car la moitié de l’heure s’est écoulée.','B : neuf heures et demie.','Neuf heures et demie ; petite aiguille au milieu entre 9 et 10.'),
('Annoncer le quart d’heure avant midi','Compléter les minutes jusqu’à soixante.',r'$60-45=15$. Il manque un quart d’heure avant midi. 11 h 45 se dit donc midi moins le quart.','C : midi moins le quart.','Midi moins le quart ; il manque 15 min.')
], 'Et quart signifie quinze minutes après l’heure ; moins le quart signifie quinze minutes avant l’heure annoncée.',image_step=3)
ex(4877,'Synthèse - Corriger une petite aiguille immobile',
'Lina veut dessiner 4 h 50 du matin. Sur son brouillon, elle place la grande aiguille sur le 10 et la petite exactement sur le 4. Son dessin est à vérifier.',
['La grande aiguille est-elle bien placée ? Justifier.', 'Expliquer l’erreur de la petite aiguille et indiquer sa bonne position.', 'Dessiner le cadran corrigé sur le cahier, puis écrire une règle pour éviter cette erreur.'],[
('Vérifier les minutes','Compter cinq minutes par nombre.',r'$10\times5=50$. La grande aiguille sur le 10 indique bien cinquante minutes.','La grande aiguille est correcte.','Oui ; le nombre 10 correspond à 50 min.'),
('Corriger les heures','Faire avancer la petite aiguille avec les minutes.','À 4 h 50, cinquante minutes se sont écoulées depuis quatre heures. La petite aiguille doit être entre 4 et 5, très près du 5. Elle ne peut pas rester exactement sur le 4.','On déplace la petite aiguille vers le 5 sans l’atteindre.','Entre 4 et 5, très près du 5.'),
('Retenir le mouvement progressif','Vérifier les deux aiguilles ensemble.','On garde la grande aiguille sur le 10 et on place correctement la petite. La petite aiguille avance continuellement : elle ne saute pas d’un nombre à l’autre seulement à l’heure entière.','Le cadran corrigé représente 4 h 50.','Grande sur 10 ; petite presque sur 5. La petite avance pendant les minutes.')
], 'On ne corrige pas une aiguille correcte : ici, seule la petite aiguille doit changer.','hard',image_step=3)
write('exercices.txt','\n'.join(EX))
write('exercices_retires.txt','')
print('362 : cours, fiche, neuf exercices et 27 questions.')
