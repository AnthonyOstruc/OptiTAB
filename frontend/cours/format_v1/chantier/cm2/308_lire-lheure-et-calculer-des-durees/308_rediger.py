# -*- coding: utf-8 -*-
"""Rédaction originale CM2, heures et durées jusqu'aux secondes, sans production."""
from pathlib import Path
import re,json
D=Path(__file__).resolve().parent
def save(n,s):
 s=re.sub(r'(\$[^$\n]+\$|\d) +(h|min|s|j)\b',lambda m:m[1]+'\u00a0'+m[2],s.strip()+'\n');(D/n).write_text(s,encoding='utf8')
save('cours_309.txt',r'''
Titre: Lire l’heure et calculer des durées

<!-- optitab:1 -->
::: objectifs
- Lire les heures, les minutes et les secondes sur une horloge ou un affichage numérique.
- Placer correctement les trois aiguilles.
- Utiliser les relations entre jour, heure, minute et seconde.
- Comparer des durées et trouver une durée, un début ou une fin par étapes.
:::

## I. Une heure indique un instant

Le spectacle commence **à 10 h 10** et dure **25 min**. L'heure de début repère un **instant** ; les 25 minutes indiquent une **durée**, le temps écoulé pendant le spectacle.

::: methode Lire les trois aiguilles
La **petite aiguille** indique les heures. La **grande aiguille** indique les minutes : un tour vaut 60 minutes, donc chaque nombre du cadran représente un paquet de cinq minutes. La **trotteuse**, longue et fine, indique les secondes : son tour vaut 60 secondes.
:::

[IMAGE_1]

::: exemple Sur l'horloge
La petite aiguille est un peu après 10. La grande est un peu après le 2, soit 10 minutes ; la trotteuse est sur le 6, soit 30 secondes. On lit **10 h 10 min 30 s**, ou **10:10:30** sur un affichage numérique.
:::

::: attention
La petite aiguille avance pendant que les minutes passent : à 10 h 30, elle est à mi-chemin entre 10 et 11. Pour placer les aiguilles, ne pas laisser l'aiguille des heures exactement sur 10 jusqu'à 10 h 59.
:::

::: retenir Matin, après-midi et minuit
Un même cadran peut indiquer 8 h du matin ou 20 h le soir : le contexte précise l'instant. Après midi, ajouter 12 aux heures du cadran. À minuit commence un nouveau jour : 0 h 00 le lendemain correspond à 24 h 00 à la fin du jour précédent.
:::

## II. Les unités ne changent pas par paquets de cent

| Relation | Comment l'utiliser |
|---|---|
| 1 jour = 24 h | Deux jours contiennent deux fois 24 heures. |
| 1 h = 60 min | Une heure contient soixante minutes. |
| 1 min = 60 s | Une minute contient soixante secondes. |

[IMAGE_2]

::: exemple Convertir et regrouper
Dans une heure : $60\times60=3\,600$ s. Pour 2 min 15 s, les deux minutes donnent $2\times60=120$ s ; on ajoute 15 s : $120+15=135$ s.

Dans 185 s, on reconnaît trois paquets de 60 : $3\times60=180$, puis $185-180=5$. Donc **185 s = 3 min 5 s**.
:::

::: attention
Une virgule ne sépare pas les heures des minutes : **1,5 h = 1 h 30 min**, car une demi-heure vaut 30 minutes. Ce n'est pas 1 h 50 min.
:::

[IMAGE_3]

## III. Comparer des durées

::: methode
Choisir une unité commune, convertir, puis comparer les nombres. La durée la plus courte n'a pas forcément l'écriture la plus courte.
:::

::: exemple
1 min 30 s vaut $60+30=90$ s. C'est moins que 95 s : l'écart est $95-90=5$ s.
:::

## IV. Calculer le temps écoulé

::: methode Avancer entre deux instants
Partir du début et avancer jusqu'à la fin. Utiliser des instants faciles : minute entière, heure entière, minuit. Noter chaque petit saut, puis additionner les durées. La frise est orientée dans le sens du temps ; un schéma par étapes n'est pas forcément à l'échelle.
:::

[IMAGE_4]

::: exemple De 8 h 35 à 10 h 05
De 8 h 35 à 9 h : 25 min. De 9 h à 10 h : 1 h. De 10 h à 10 h 05 : 5 min. Les minutes donnent $25+5=30$ min : la durée totale est **1 h 30 min**.
:::

::: retenir
Avec des secondes, on peut commencer par atteindre la minute suivante, puis l'heure suivante. On calcule par étapes et avec le sens des unités ; aucune soustraction posée particulière n'est nécessaire.
:::

## V. Trouver une fin ou un début

::: methode
Pour trouver une **fin**, avancer depuis le début de la durée indiquée. Pour retrouver un **début**, reculer depuis la fin. Vérifier ensuite en avançant : le début suivi de toute la durée doit redonner la fin.
:::

[IMAGE_5]

::: exemple
Début à 9 h 50, durée 25 min : 10 min mènent à 10 h ; il reste $25-10=15$ min. La fin est à **10 h 15**.

Fin à 14 h 10, durée 35 min : reculer de 10 min jusqu'à 14 h, puis de 25 min. Le début était à **13 h 35**.
:::

## VI. Franchir minuit ou additionner des durées

::: methode Passer par minuit
Noter le changement de jour. Aller du départ jusqu'à minuit, puis de minuit à l'arrivée. Additionner les deux parties : on ne soustrait pas simplement les numéros des heures affichées.
:::

[IMAGE_6]

::: exemple
De 23 h 40 à 0 h 15 le lendemain : 20 min jusqu'à minuit, puis 15 min. Total : $20+15=35$ min.
:::

::: methode Réunir plusieurs durées
Additionner les heures, les minutes et les secondes en gardant leurs unités. Chaque paquet de 60 secondes devient une minute ; chaque paquet de 60 minutes devient une heure. On peut aussi tout convertir en secondes, puis regrouper.
:::

[IMAGE_7]

::: exemple
3 min 45 s et 2 min 30 s donnent d'abord 5 min et 75 s. Les 75 secondes font 1 min 15 s : la durée totale est **6 min 15 s**.
:::

::: retenir
**Repérer les instants → choisir les étapes → garder les unités → vérifier.** Une durée est positive. Si l'arrivée est après minuit, préciser le jour ; si l'on cherche le départ, penser à reculer.
:::
''')
save('fiche_247.txt',r'''
Titre: Lire l’heure et calculer des durées

<!-- optitab:1 -->
::: retenir Lire et placer les aiguilles
Petite aiguille : heures. Grande : minutes. Trotteuse : secondes. Les minutes et les secondes se comptent par cinq aux nombres du cadran. La petite aiguille avance entre deux heures.

Le contexte distingue matin et après-midi : 8 h le soir s'écrit 20 h. À minuit, le nouveau jour commence à 0 h.
:::

::: retenir Les relations
1 jour = **24 h**. 1 h = **60 min**. 1 min = **60 s**. Donc 1 h = **3 600 s**.

1,5 h = **1 h 30 min**, et non 1 h 50 min.
:::

::: methode Calculer par étapes
- **Comparer** : convertir dans la même unité.
- **Durée écoulée** : avancer du début à la fin en passant par des instants faciles.
- **Fin** : avancer de la durée depuis le début.
- **Début** : reculer de la durée depuis la fin, puis contrôler en avançant.
- **Minuit** : séparer avant et après minuit, préciser le jour.
- **Plusieurs durées** : regrouper 60 s en 1 min et 60 min en 1 h.
:::

::: attention
Un horaire repère un instant ; une durée mesure du temps écoulé. Une heure ne contient pas cent minutes. Dessiner une frise orientée aide à choisir le bon sens.
:::
''')
EX=[]
def ex(i,title,diff,st,qs,w,sol):
 s=f'=== {title}\nId: {i}\nDifficulté: {diff}\n\nÉnoncé:\n<!-- optitab:1 -->\n{st.strip()}\n\nÉtapes:\n<!-- optitab:1 -->\n'
 for k,(h,m,steps,r) in enumerate(qs,1):
  s+=f'\n## Question {k} : {h}\n\n::: methode\n{m}\n:::\n'
  for sh,t in steps:s+=f'\n::: etape {sh}\n{t}\n:::\n'
  s+=f'\n::: resultat\n{r}\n:::\n'
 s+=f'\n::: attention Erreur fréquente\n{w}\n:::\n\nSolution:\n<!-- optitab:1 -->\n{sol}\n';EX.append(s)

ex(4201,'Découverte - Lire les trois aiguilles','easy',r'''
Cette horloge est observée le matin. La petite aiguille est épaisse ; la grande est plus longue ; la trotteuse est la longue aiguille fine orange.

[IMAGE_1]

1. Lire les heures et les minutes en expliquant le rôle des deux aiguilles bleues.
2. Lire les secondes et écrire l'heure complète, puis son affichage numérique.
3. Le soir, les trois aiguilles reprennent exactement les mêmes positions. Quelle heure écrit-on sur vingt-quatre heures ?
''',[
('Commencer par les heures puis les minutes','La petite aiguille avance entre deux nombres ; la grande compte les minutes.',[('Deux lectures','La petite aiguille est entre 8 et 9 : il est passé 8 h. La grande est juste après le 4 : les quatre paquets de cinq donnent 20 minutes. Elle a légèrement avancé pendant les secondes.')],
'Il est 8 h 20 min, avec quelques secondes déjà écoulées.'),
('Ajouter la trotteuse','Un nombre du cadran représente cinq secondes pour cette aiguille.',[('Lire et écrire',r'La trotteuse est sur le 3 : $3\times5=15$ s. Il est donc 8 h 20 min 15 s. L’affichage numérique est **08:20:15**.\n\n[IMAGE_2]'.replace(r'\n','\n'))],
'8 h 20 min 15 s ; 08:20:15.'),
('Utiliser le contexte du soir','Les heures après midi s’écrivent en ajoutant douze aux heures du cadran.',[('Passer sur vingt-quatre heures',r'$8+12=20$. Le soir, les mêmes positions correspondent à **20 h 20 min 15 s**, soit **20:20:15**.')],
'Le soir : 20 h 20 min 15 s.')],
'L’aiguille des heures ne reste pas exactement sur le 8 pendant les vingt minutes qui suivent.',
'1. 8 h 20 min.\n2. 15 s ; 08:20:15.\n3. Le soir : 20:20:15.')

ex(4200,'Découverte - Des jours jusqu’aux secondes','easy',r'''
On utilise les unités jour, heure, minute et seconde. Compléter la chaîne puis expliquer les conversions.

[IMAGE_1]

1. Combien d'heures dans un jour, de minutes dans une heure et de secondes dans une minute ?
2. Une expérience dure deux jours et trois heures. Combien cela fait-il d'heures ?
3. Un enregistrement dure 1 h 25 min. Donner sa durée en minutes, puis en secondes.
''',[
('Connaître les trois relations','Les changements d’unité ne se font pas tous avec le même nombre.',[('Compléter','Un jour contient 24 heures ; une heure 60 minutes ; une minute 60 secondes.\n\n[IMAGE_2]')],
'1 jour = 24 h ; 1 h = 60 min ; 1 min = 60 s.'),
('Séparer les jours et les heures','Chaque jour fournit un paquet de vingt-quatre heures.',[('Convertir puis ajouter',r'$2\times24=48$ h ; puis $48+3=51$ h.')],
'Deux jours et trois heures font 51 h.'),
('Passer par les minutes','Une heure devient soixante minutes ; chaque minute devient soixante secondes.',[('En minutes',r'$60+25=85$ min.'),('En secondes',r'$85\times60=5\,100$ s.')],
'1 h 25 min = 85 min = 5 100 s.')],
'Ne pas utiliser cent minutes pour une heure : le paquet vaut soixante.',
'1. 24 ; 60 ; 60.\n2. 51 h.\n3. 85 min, soit 5 100 s.')

ex(4206,'Découverte - Une virgule ne sépare pas les minutes','easy',r'''
Une activité est annoncée pour 1,5 h. Un élève pense que cela signifie 1 h 50 min. Le dessin représente une heure entière et une demi-heure.

[IMAGE_1]

1. Quelle durée représente 1,5 h, en heures et minutes ? Expliquer la demi-heure.
2. Comparer cette durée à 1 h 50 min. Quel est l'écart ?
3. Peut-on écrire « 1 h 30 min = 1,30 h » ? Donner la bonne écriture avec une virgule.
''',[
('Interpréter la partie décimale','0,5 est une moitié de l’unité, ici une heure.',[('Prendre la moitié d’une heure',r'Une heure vaut 60 min ; sa moitié vaut $60\div2=30$ min. Donc 1,5 h signifie une heure et une demi-heure.\n\n[IMAGE_2]'.replace(r'\n','\n'))],
'1,5 h = 1 h 30 min.'),
('Comparer des minutes après la même heure','Les deux durées contiennent déjà une heure entière.',[('Calculer l’écart',r'Il reste à comparer 30 min et 50 min. $50-30=20$ min : 1 h 50 min est plus long de 20 min.')],
'1 h 50 min dépasse 1,5 h de 20 min.'),
('Garder le sens de la virgule','Les chiffres après la virgule représentent une fraction d’heure.',[('Corriger','Non : les trente minutes sont une demi-heure, donc 0,5 h. On écrit 1 h 30 min = 1,5 h. L’écriture 1,30 h ne signifie pas une heure et trente minutes.')],
'La bonne écriture est 1,5 h, et non 1,30 h.')],
'Pour passer à une écriture en heures avec une virgule, il faut convertir la partie de l’heure ; on ne recopie pas les minutes après la virgule.',
'1. 1 h 30 min.\n2. Écart de 20 min.\n3. Non : 1 h 30 min = 1,5 h.')

ex(4208,'Entraînement - Placer les heures, minutes et secondes','medium',r'''
Reproduire le cadran et dessiner les trois aiguilles pour **13 h 15 min 30 s**. Utiliser une petite aiguille épaisse, une grande aiguille et une trotteuse longue et fine.

[IMAGE_1]

1. Où placer la grande aiguille ? Tenir compte des trente secondes après la quinzième minute.
2. Où placer la trotteuse ?
3. Où placer la petite aiguille ? Expliquer pourquoi elle ne doit pas être exactement sur le 1.
''',[
('Placer les minutes','Le 3 correspond à quinze minutes, puis l’aiguille continue d’avancer.',[('Un peu après le 3','À 15 min 30 s, la grande aiguille a dépassé le 3 de la moitié d’une graduation d’une minute. On la place donc légèrement après le 3 dans le sens de marche de l’horloge.')],
'Grande aiguille juste après le 3 : quinze minutes et demie.'),
('Compter les secondes par cinq','La trotteuse fait un tour en soixante secondes.',[('Six paquets de cinq',r'$6\times5=30$ s. La trotteuse pointe exactement sur le 6.')],
'Trotteuse sur le 6.'),
('Faire avancer aussi les heures','13 h correspond au 1 du cadran, mais plus d’un quart d’heure s’est écoulé.',[('Entre 1 et 2','La petite aiguille est entre 1 et 2, un peu après le quart du chemin entre ces deux nombres. Les minutes et secondes font avancer les trois aiguilles progressivement.\n\n[IMAGE_2]')],
'Petite aiguille entre 1 et 2, un peu après le quart du chemin.')],
'Ne pas confondre le numéro du cadran et les minutes : le 3 correspond à 15 min, pas à 3 min.',
'1. Grande juste après le 3.\n2. Trotteuse sur le 6.\n3. Petite entre 1 et 2, un peu après le quart du chemin.')

ex(4207,'Entraînement - Classer quatre durées','medium',r'''
Les quatre durées sont données sur les cartes. Il s'agit de durées, pas d'heures de la journée.

[IMAGE_1]

1. Convertir chaque durée en secondes.
2. Classer les quatre durées de la plus courte à la plus longue, en signalant l'égalité.
3. Quel est l'écart entre la durée la plus longue et D ? Donner la réponse en secondes puis en minutes.
''',[
('Utiliser une unité commune','Une heure vaut 3 600 secondes et une minute soixante.',[('Quatre conversions',r'A : $70\times60=4\,200$ s. B : $3\,600+12\times60=4\,320$ s. C : $3\,600+5\times60+30=3\,930$ s. D est déjà donnée : 4 200 s.')],
'A : 4 200 s ; B : 4 320 s ; C : 3 930 s ; D : 4 200 s.'),
('Comparer les nombres obtenus','Des écritures différentes peuvent désigner la même durée.',[('Ordonner',r'$3\,930<4\,200<4\,320$. C est la plus courte ; A et D sont égales ; B est la plus longue.\n\n[IMAGE_2]'.replace(r'\n','\n'))],
'C < A = D < B.'),
('Calculer une différence dans la même unité','La plus longue est B ; D vaut 4 200 secondes.',[('Soustraire et regrouper',r'$4\,320-4\,200=120$ s. Deux paquets de soixante secondes font deux minutes.')],
'Écart : 120 s, soit 2 min.')],
'La présence d’heures ou d’un grand nombre de secondes ne suffit pas pour décider : convertir avant de comparer.',
'1. A 4 200 s, B 4 320 s, C 3 930 s, D 4 200 s.\n2. C < A = D < B.\n3. 120 s, soit 2 min.')

ex(4209,'Entraînement - Mesurer un temps écoulé jusqu’à la seconde','medium',r'''
Une observation commence à **8 h 47 min 36 s** et se termine le même jour à **11 h 22 min 15 s**. Utiliser des instants intermédiaires faciles. Les frises par étapes ne sont pas à l'échelle.

[IMAGE_1]

1. Combien de temps faut-il pour atteindre 8 h 48 min, puis 9 h ?
2. Quelle durée reste-t-il de 9 h jusqu'à la fin ?
3. Donner la durée totale de l'observation, en heures, minutes et secondes.
''',[
('Atteindre la minute puis l’heure entières','On avance sans changer le sens du temps.',[('Deux petits sauts',r'De 8 h 47 min 36 s à 8 h 48 min : $60-36=24$ s. De 8 h 48 min à 9 h : $60-48=12$ min.')],
'Il faut 24 s puis 12 min, soit 12 min 24 s pour atteindre 9 h.'),
('Continuer depuis 9 h','Passer par une heure entière évite une soustraction difficile.',[('Deux autres sauts','De 9 h à 11 h : 2 h. De 11 h à 11 h 22 min 15 s : 22 min 15 s.\n\n[IMAGE_2]')],
'Depuis 9 h, il reste 2 h 22 min 15 s.'),
('Réunir les unités de même nature','Additionner les heures, les minutes et les secondes des sauts.',[('Trois regroupements',r'Heures : 2 h. Minutes : $12+22=34$ min. Secondes : $24+15=39$ s. Aucune de ces deux dernières sommes n’atteint soixante.')],
'L’observation dure 2 h 34 min 39 s.')],
'Ne pas soustraire les chiffres comme si les minutes et les secondes passaient à cent : elles passent à soixante.',
'1. 24 s puis 12 min.\n2. 2 h 22 min 15 s après 9 h.\n3. Total : 2 h 34 min 39 s.')

ex(4219,'Problème - Prévoir un départ avec une marge','hard',r'''
Une animation se termine à **17 h 10 min 20 s** et dure **1 h 35 min 45 s**. Il faut arriver dix minutes avant son début. Le trajet dure **20 min 40 s**. Toutes les heures concernent le même jour.

[IMAGE_1]

1. À quelle heure l'animation commence-t-elle ? Reculer par étapes puis contrôler en avançant.
2. À quelle heure faut-il arriver au plus tard pour respecter la marge ?
3. À quelle heure partir au plus tard pour effectuer le trajet et respecter cette marge ?
''',[
('Reculer depuis la fin','Retirer successivement l’heure, les minutes et les secondes de la durée.',[('Enlever 1 h et 35 min','De 17 h 10 min 20 s, on recule d’une heure : 16 h 10 min 20 s. On recule de 35 min : 15 h 35 min 20 s.'),('Enlever 45 s','On recule de 20 s jusqu’à 15 h 35 min, puis de 25 s jusqu’à 15 h 34 min 35 s.'),('Vérifier','En avançant de 1 h, puis de 35 min, puis de 45 s depuis 15 h 34 min 35 s, on retrouve 17 h 10 min 20 s.')],
'L’animation commence à 15 h 34 min 35 s.'),
('Prévoir dix minutes avant le début','La marge se place avant l’animation.',[('Reculer encore','15 h 34 min 35 s moins dix minutes donne 15 h 24 min 35 s.')],
'Arriver au plus tard à 15 h 24 min 35 s.'),
('Retirer le trajet depuis l’arrivée souhaitée','Il faut encore reculer, pas avancer.',[('Enlever le trajet','Reculer de 20 min mène à 15 h 04 min 35 s. Pour enlever encore 40 s, reculer de 35 s jusqu’à 15 h 04 min, puis de 5 s : 15 h 03 min 55 s.\n\n[IMAGE_2]')],
'Partir au plus tard à 15 h 03 min 55 s.')],
'La marge d’arrivée s’ajoute au temps à prévoir avant l’activité : elle ne doit pas être retirée du trajet.',
'1. Début à 15:34:35.\n2. Arrivée au plus tard à 15:24:35.\n3. Départ au plus tard à 15:03:55.')

ex(4217,'Problème - Un trajet qui franchit minuit','medium',r'''
Un car part **lundi à 23 h 35** et arrive **à 0 h 50, après le passage de minuit**. La frise indique le changement de jour ; elle est organisée par étapes.

[IMAGE_1]

1. Quel jour a lieu l'arrivée ? Que représente minuit entre ces deux jours ?
2. Calculer la durée du trajet en passant par minuit.
3. Si le trajet dure finalement vingt minutes de plus que prévu, quelle sera l'heure d'arrivée ? Et la durée totale ?
''',[
('Repérer le changement de jour','Minuit termine un jour et commence le suivant.',[('Lundi devient mardi','Le car part à la fin du lundi. Après minuit, on est mardi : l’arrivée à 0 h 50 a donc lieu mardi. Minuit est 0 h au début du mardi, ou 24 h à la fin du lundi.')],
'Arrivée mardi ; minuit est la frontière entre lundi et mardi.'),
('Séparer les deux parties du trajet','On additionne avant et après minuit.',[('Deux sauts',r'De 23 h 35 à minuit : $60-35=25$ min. De minuit à 0 h 50 : 50 min. Donc $25+50=75$ min, soit 1 h 15 min.\n\n[IMAGE_2]'.replace(r'\n','\n'))],
'Le trajet prévu dure 1 h 15 min.'),
('Ajouter les vingt minutes supplémentaires','L’arrivée et la durée avancent du même supplément.',[('Nouvel horaire et nouvelle durée','0 h 50 plus 10 min mène à 1 h ; les dix minutes restantes mènent à 1 h 10. La durée de 1 h 15 min augmente de 20 min : elle devient 1 h 35 min.')],
'Arrivée mardi à 1 h 10 ; durée totale 1 h 35 min.')],
'On ne fait pas 0 moins 23 : les heures appartiennent à deux jours différents.',
'1. Mardi ; changement de jour à minuit.\n2. 25 min + 50 min = 1 h 15 min.\n3. Mardi à 1 h 10 ; trajet de 1 h 35 min.')

ex(4214,'Problème - Deux activités et un temps disponible','hard',r'''
Un atelier comprend deux activités de **25 min 40 s** et **18 min 35 s**, sans pause entre elles. Le temps disponible est de **50 min**. L'atelier commence à **9 h 12 min 50 s**.

[IMAGE_1]

1. Quelle est la durée totale des deux activités ? Regrouper les secondes si nécessaire.
2. Combien de temps restera-t-il sur les cinquante minutes disponibles ?
3. À quelle heure les deux activités seront-elles terminées, sans pause ?
''',[
('Réunir les minutes et les secondes','Soixante secondes s’échangent contre une minute.',[('Additionner',r'Minutes : $25+18=43$ min. Secondes : $40+35=75$ s. Les 75 s font 1 min 15 s ; on obtient donc 44 min 15 s.')],
'Les deux activités durent 44 min 15 s.'),
('Compléter jusqu’à cinquante minutes','Avancer depuis la durée utilisée jusqu’à la durée disponible.',[('Trouver le complément','De 44 min 15 s à 45 min : il reste 45 s. De 45 min à 50 min : 5 min. Le complément vaut donc 5 min 45 s.\n\n[IMAGE_2]')],
'Il restera 5 min 45 s.'),
('Avancer depuis le début de l’atelier','Ajouter toute la durée, y compris les secondes.',[('Trouver l’heure de fin','9 h 12 min 50 s plus 44 min donne 9 h 56 min 50 s. On ajoute 15 s : 10 s mènent à 9 h 57 min, puis 5 s à 9 h 57 min 05 s.')],
'Les activités se terminent à 9 h 57 min 05 s.')],
'Ne pas laisser 75 secondes comme si elles étaient moins d’une minute : les regrouper en 1 min 15 s.',
'1. 44 min 15 s.\n2. 5 min 45 s.\n3. Fin à 09:57:05.')

ex(4218,'Synthèse - Organiser une sortie de classe','hard',r'''
Les horaires suivants sont ceux d'une sortie fictive. Le car part à **8 h 45** et roule **1 h 35 min**. La visite dure **1 h 20 min**, puis le repas **40 min**. Le car du retour part à **12 h 35** ; le trajet retour dure aussi **1 h 35 min**.

[IMAGE_1]

1. À quelle heure la classe arrive-t-elle sur place ? À quelle heure finit la visite ?
2. À quelle heure finit le repas ? Combien de temps faut-il attendre avant le départ du retour ?
3. À quelle heure la classe rentre-t-elle ? Quelle est la durée totale de la sortie, du départ au retour ?
''',[
('Avancer dans l’ordre des activités','Le début de chaque activité est la fin de la précédente.',[('Arrivée','8 h 45 plus 1 h mène à 9 h 45 ; ajouter 35 min mène à 10 h 20.'),('Fin de la visite','10 h 20 plus 1 h 20 min donne 11 h 40.')],
'Arrivée à 10 h 20 ; fin de visite à 11 h 40.'),
('Placer le repas puis l’attente','Le car du retour a un horaire fixé.',[('Finir le repas','11 h 40 plus 20 min mène à midi ; les vingt minutes restantes mènent à 12 h 20.'),('Attendre le car','De 12 h 20 à 12 h 35, l’attente dure 15 min.')],
'Repas terminé à 12 h 20 ; attente de 15 min.'),
('Terminer puis vérifier toute la sortie','Le temps total inclut les trajets, les activités et l’attente.',[('Retour','12 h 35 plus 1 h donne 13 h 35 ; ajouter 35 min mène à 14 h 10.'),('Durée totale','De 8 h 45 à 9 h : 15 min ; de 9 h à 14 h : 5 h ; de 14 h à 14 h 10 : 10 min. Au total, 5 h 25 min.\n\n[IMAGE_2]')],
'Retour à 14 h 10 ; sortie de 5 h 25 min.')],
'L’attente fait partie de la durée totale de la sortie, même si ce n’est ni une visite ni un trajet.',
'1. Arrivée 10 h 20 ; visite finie 11 h 40.\n2. Repas fini 12 h 20 ; attente 15 min.\n3. Retour 14 h 10 ; durée totale 5 h 25 min.')
save('exercices.txt','\n===\n\n'.join(EX))
kept={4201,4200,4206,4208,4207,4209,4219,4217,4214,4218}
meta=json.loads((D/'source_en_ligne/meta.json').read_text(encoding='utf8'))
save('exercices_retires.txt','\n'.join(f"{e['id']} # Variante remplacée par une tâche distincte de lecture, placement, conversion, comparaison ou problème de durée parmi les dix exercices retenus." for e in meta['exercices'] if e['id'] not in kept))
print('308 : cours, fiche, dix exercices et trente questions rédigés localement.')
