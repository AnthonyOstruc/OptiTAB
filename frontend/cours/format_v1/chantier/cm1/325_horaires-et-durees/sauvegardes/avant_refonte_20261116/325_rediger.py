from pathlib import Path
import re
D=Path(__file__).resolve().parent
def doc(n,s):
 s=re.sub(r'(\d+) h(?: (\d+))?',lambda m:m.group(1)+'\u00a0h'+('\u00a0'+m.group(2) if m.group(2) else ''),s)
 s=re.sub(r'(?<=\d) (?=min\b)','\u00a0',s)
 (D/n).write_text(s.strip()+'\n',encoding='utf8')
doc('cours_326.txt',r'''
Titre: Horaires et durées

<!-- optitab:1 -->
::: objectifs
- Lire et représenter une heure sur un cadran ou un affichage digital.
- Utiliser les relations entre jours, heures et minutes.
- Comparer des durées et trouver une durée, un départ ou une arrivée.
- Résoudre des problèmes en une ou deux étapes et contrôler les horaires.
:::

## I. Un instant ou un temps écoulé ?

Un atelier commence à 10 h 25 et dure 50 min. Son début est un **horaire** : un instant repéré dans la journée. Les 50 min sont une **durée** : le temps pendant lequel l'atelier se déroule.

::: propriete Les relations à connaître
1 jour = 24 h ; 1 h = 60 min.

Une demi-heure = 30 min ; un quart d'heure = 15 min ; trois quarts d'heure = 45 min.
:::

On regroupe les minutes par 60. Une heure ne contient pas cent minutes.

## II. Lire et placer les aiguilles

[IMAGE_1]

::: methode Deux aiguilles qui avancent
La **grande aiguille** indique les minutes. Les 60 petites graduations correspondent aux 60 minutes de l'heure ; d'un nombre du cadran au suivant, il y a 5 min. La **petite aiguille** indique les heures et avance progressivement entre deux nombres.

Sur l'horloge, la grande aiguille pointe vers 7 : cela indique 35 min. La petite est entre 6 et 7 : il est 6 h 35 le matin.
:::

Le même cadran peut aussi indiquer 18 h 35 le soir. Un contexte est nécessaire pour choisir. Un affichage digital « 06:35 » représente 6 h 35 ; « 18:35 » représente 18 h 35.

[IMAGE_2]

::: exemple Placer 14 h 40
14 h correspond au 2 du cadran. La grande aiguille se place sur 8, car $8\times5=40$ min. La petite est entre 2 et 3, déjà plus proche de 3 que de 2. La laisser exactement sur 2 serait inexact : elle avance pendant les 40 min.
:::

## III. Convertir et comparer des durées

::: methode Former des groupes de 60 minutes
2 h 10 min représente deux heures de 60 min et encore 10 min : $60+60+10=130$ min. Inversement, $145=60+60+25$ : 145 min représente 2 h 25 min.
:::

[IMAGE_3]

Un jour et 3 h représentent $24+3=27$ h. Pour comparer deux durées, choisir une unité commune : 1 h 20 min vaut $60+20=80$ min ; 90 min est donc plus long de $90-80=10$ min.

::: attention Horaire et durée ne se confondent pas
14 h 40 est un instant. Une durée de 40 min n'est pas 14 h 40. L'écriture « 2 h 10 min » signifie deux heures et dix minutes ; les minutes se regroupent par 60.
:::

## IV. Trouver le temps écoulé

Dans une même heure, de 13 h 08 à 13 h 43, il s'écoule $43-8=35$ min. Sur un trajet plus long, avancer par étapes en passant par des heures rondes.

[IMAGE_4]

::: methode De 7 h 45 à 9 h 20
De 7 h 45 à 8 h, il s'écoule 15 min. De 8 h à 9 h : 1 h. De 9 h à 9 h 20 : 20 min. Total : $15+60+20=95$ min, soit 1 h 35 min.

Vérification : à partir de 7 h 45, avancer de 1 h puis de 35 min conduit bien à 9 h 20.
:::

La frise suit le temps de gauche à droite. Un horaire y est un point ; la durée correspond au trajet entre deux points. Les schémas de paliers sans échelle seront annoncés comme tels.

## V. Trouver une arrivée ou un départ

[IMAGE_5]

::: methode Avancer pour une arrivée
L'atelier commence à 10 h 25 et dure 50 min. Il faut 35 min pour atteindre 11 h ; il reste $50-35=15$ min. L'atelier finit à 11 h 15.
:::

::: methode Reculer pour un départ
Pour arriver à 13 h 05 après un trajet de 40 min, reculer d'abord de 5 min jusqu'à 13 h. Il reste 35 min à retirer : départ à 12 h 25. Contrôle : 12 h 25 plus 40 min donne bien 13 h 05.
:::

Une marge pour arriver en avance se retire avant de chercher le départ. On peut représenter ces deux étapes sur une frise.

## VI. Lire un planning et franchir minuit

::: exemple Des départs réguliers
Quatre départs à 6 h 15, 6 h 35, 6 h 55 et 7 h 15 sont séparés par trois intervalles de 20 min. Du premier au dernier : $3\times20=60$ min. Compter les horaires n'est pas compter les intervalles.
:::

[IMAGE_6]

::: exemple Le jour suivant
Une émission fictive commence à 23 h 45 et dure 25 min. Après 15 min, il est minuit : 00 h 00 au début du lendemain. Il reste 10 min ; l'émission se termine à 00 h 10 le lendemain. On peut écrire aussi « 0 h 10 ».
:::

::: retenir
Chercher d'abord ce qui est demandé : durée ou horaire. Avancer pour une arrivée, reculer pour un départ, utiliser 60 min pour 1 h et 24 h pour 1 jour. Vérifier le sens et l'unité de la réponse. Les paliers mentaux et les frises suffisent : aucune technique de calcul posé particulière n'est à apprendre.
:::
''')
doc('fiche_264.txt',r'''
Titre: Horaires et durées

<!-- optitab:1 -->
::: propriete Repères
1 jour = 24 h ; 1 h = 60 min.

Un quart d'heure = 15 min ; une demi-heure = 30 min ; trois quarts d'heure = 45 min.
:::

::: methode Lire le cadran
Grande aiguille : minutes ; petite aiguille : heures. Les deux avancent. Entre deux nombres voisins du cadran, la grande aiguille avance de 5 min. Le contexte distingue matin et après-midi ou soir.
:::

[IMAGE_1]

::: methode Calculer avec des paliers
Pour convertir, grouper les minutes par 60 : 2 h 10 min vaut $60+60+10=130$ min. Pour une durée, avancer du début jusqu'à la fin. Pour une arrivée, ajouter la durée ; pour un départ, la retirer. Une frise aide à franchir les heures rondes et minuit.
:::

::: attention Vérifier
Un horaire est un instant ; une durée est un temps écoulé. Les minutes ne s'échangent pas par cent. La petite aiguille ne reste pas bloquée sur le nombre de l'heure. Quatre horaires successifs délimitent trois intervalles.
:::
''')
EX=[]
def ex(id,title,diff,s,qs,answers,error):
 steps=[]
 for i,(t,m,ss,r) in enumerate(qs,1):
  steps += [f'## Question {i} : {t}','','::: methode',m,':::','']
  for h,v in ss:steps += ['::: etape '+h,v,':::','']
  steps += ['::: resultat',r,':::','']
 EX.append(f'=== {title}\nId: {id}\nDifficulté: {diff}\n\nÉnoncé:\n<!-- optitab:1 -->\n'+s.strip()+'\n\nÉtapes:\n<!-- optitab:1 -->\n'+'\n'.join(steps)+'\n::: attention Erreur fréquente\n'+error+'\n:::\n\nSolution:\n<!-- optitab:1 -->\n'+'\n'.join(f'{i}. {a}' for i,a in enumerate(answers,1)))

ex(4482,'Découverte - Lire un cadran et un affichage digital','easy',r'''
L'horloge indique un horaire du matin. Ses deux aiguilles ont des longueurs différentes.

[IMAGE_1]

1. Identifier l'aiguille des heures et celle des minutes. Lire l'horaire et expliquer le rôle du 5 sur le cadran.
2. Le soir, quel horaire peut correspondre exactement à cette même position des aiguilles ?
3. Écrire les deux horaires comme sur un affichage digital à 24 heures. « 25 min » désigne-t-il à lui seul cet horaire ou une durée ?
''',[
('Lire heures et minutes','La petite aiguille donne l’heure ; la grande donne les minutes.', [('Cadran',r'La petite est entre 9 et 10. La grande pointe vers 5 : $5\times5=25$ min. Il est 9 h 25.')],'9 h 25 le matin.'),
('Utiliser le contexte du soir','Le cadran recommence après douze heures.', [('Même position',r'$9+12=21$. Le même dessin peut indiquer 21 h 25.'+'\n\n[IMAGE_2]')],'21 h 25 le soir.'),
('Distinguer les écritures','Un affichage à 24 heures permet de distinguer matin et soir.', [('Digital','Le matin : 09:25 ; le soir : 21:25. La mention « 25 min » seule est une durée, pas un instant de la journée.')],'09:25 et 21:25 ; « 25 min » est une durée.')],['9 h 25.','21 h 25.','09:25 ; 21:25 ; 25 min est une durée.'],'Le 5 du cadran ne signifie pas cinq minutes : chaque nombre correspond à un groupe de cinq minutes pour la grande aiguille.')

ex(4487,'Découverte - Placer les deux aiguilles','easy',r'''
Sur papier, reproduire ce cadran puis dessiner les aiguilles pour qu'il indique 17 h 50. Le cadran de l'énoncé ne contient pas encore d'aiguilles.

[IMAGE_1]

1. À quelle heure du cadran correspond 17 h ? Dans quelle partie de la journée est-on ?
2. Placer la grande aiguille et la petite, puis expliquer chacune des deux positions.
3. Noé place la petite aiguille exactement sur 5 et la grande sur 10. Pourquoi sa petite aiguille est-elle mal placée ? Corriger sa position.
''',[
('Passer de 24 heures au cadran','Après midi, retirer douze pour retrouver le nombre du cadran.', [('Heure',r'$17-12=5$ : c’est 5 h de l’après-midi.')],'Le 5 du cadran, l’après-midi.'),
('Faire avancer les deux aiguilles','La grande compte les minutes ; la petite avance aussi pendant l’heure.', [('Positions',r'La grande pointe vers 10, car $10\times5=50$ min. La petite est entre 5 et 6, proche de 6.'+'\n\n[IMAGE_2]')],'Grande sur 10 ; petite entre 5 et 6, proche de 6.'),
('Vérifier le déplacement progressif','À 17 h 50, cinquante minutes de l’heure sont déjà écoulées.', [('Correction','La petite aiguille a presque atteint 6. Elle n’est sur 5 qu’à 17 h exactement. Il faut l’avancer entre 5 et 6, près de 6.')],'Avancer la petite aiguille près de 6.')],['5 h de l’après-midi.','Grande sur 10 ; petite proche de 6.','La petite avance pendant les cinquante minutes.'],'Ne pas bloquer la petite aiguille sur le nombre de l’heure quand les minutes passent.')

ex(4483,'Découverte - Relier jours, heures et minutes','easy',r'''
On utilise les relations 1 h = 60 min et 1 jour = 24 h. La bande rappelle la durée totale de 185 min, sans donner sa décomposition.

[IMAGE_1]

1. Donner la durée d'un quart d'heure, d'une demi-heure et de trois quarts d'heure, en minutes.
2. Convertir 2 h 35 min en minutes et 185 min en heures et minutes. Vérifier les deux conversions.
3. Convertir 1 jour et 4 h en heures, puis 52 h en jours et heures.
''',[
('Partager une heure','Une heure contient soixante minutes.', [('Fractions usuelles',r'$60\div4=15$ min pour un quart ; $60\div2=30$ min pour une moitié ; $3\times15=45$ min pour trois quarts.')],'15 min ; 30 min ; 45 min.'),
('Former des heures de soixante minutes','Décomposer en groupes de 60.', [('Deux sens',r'2 h 35 min vaut $60+60+35=155$ min. Pour 185 min : $185=60+60+60+5$, soit 3 h 05 min. Contrôle : $3\times60+5=185$ min.'+'\n\n[IMAGE_2]')],'155 min ; 3 h 05 min.'),
('Former des jours de vingt-quatre heures','Un jour vaut vingt-quatre heures.', [('Jours et heures',r'1 jour et 4 h valent $24+4=28$ h. Pour 52 h, $52=24+24+4$ : 2 jours et 4 h.')],'28 h ; 2 jours et 4 h.')],['15 ; 30 ; 45 min.','155 min ; 3 h 05 min.','28 h ; 2 jours et 4 h.'],'Les minutes se regroupent par 60 ; les heures se regroupent par 24 pour former des jours.')

ex(4488,'Entraînement - Comparer et réunir des durées','medium',r'''
Trois séances durent A : 1 h 25 min ; B : 95 min ; C : 1 h 40 min. Les étiquettes ne représentent pas les durées à l'échelle.

[IMAGE_1]

1. Exprimer les trois durées en minutes et les ranger de la plus courte à la plus longue.
2. Quelle différence sépare la plus courte de la plus longue ? Vérifier en ajoutant cette différence à la plus courte.
3. Deux activités successives durent 55 min et 45 min. Donner la durée totale en minutes, puis en heures et minutes. Est-elle égale à la durée C ?
''',[
('Utiliser une unité commune','Convertir les heures en groupes de 60 min.', [('Trois durées',r'A : $60+25=85$ min ; B : 95 min ; C : $60+40=100$ min. Ainsi $85<95<100$.'+'\n\n[IMAGE_2]')],'A, puis B, puis C.'),
('Soustraire les durées en minutes','Retirer la plus petite de la plus grande.', [('Écart',r'$100-85=15$ min. Contrôle : $85+15=100$ min.')],'15 min.'),
('Regrouper une heure dans la somme','Une fois le total trouvé, extraire les 60 min d’une heure.', [('Deux activités',r'$55+45=100$ min. Comme $100=60+40$, la durée est 1 h 40 min : elle est égale à C.')],'100 min = 1 h 40 min, comme C.')],['85, 95, 100 min ; ordre A, B, C.','15 min.','100 min = 1 h 40 min ; oui.'],'Une heure et quarante minutes ne représentent pas 140 minutes.')

ex(4484,'Entraînement - Mesurer un trajet entre deux horloges','medium',r'''
Les deux horloges représentent le départ puis l'arrivée d'un trajet effectué le même matin. Lire les petites graduations des minutes.

[IMAGE_1]

1. Lire les deux horaires.
2. Calculer la durée du trajet en faisant étape aux heures rondes. Donner la réponse en heures et minutes, puis en minutes.
3. Une autre personne annonce 170 min pour ce trajet. Comparer à la durée trouvée et donner son erreur en minutes. Vérifier la durée correcte en avançant depuis le départ.
''',[
('Lire les aiguilles avec précision','La petite aiguille avance entre les heures ; la grande indique une graduation de minute.', [('Deux lectures','Départ : 8 h 52. Arrivée : 11 h 37.')],'8 h 52 ; 11 h 37.'),
('Passer par des heures rondes','Avancer jusqu’à 9 h, puis 11 h, puis l’arrivée.', [('Paliers',r'De 8 h 52 à 9 h : 8 min. De 9 h à 11 h : 2 h, soit 120 min. Puis 37 min. Total : $8+120+37=165$ min, soit 2 h 45 min.'+'\n\n[IMAGE_2]')],'2 h 45 min = 165 min.'),
('Comparer et contrôler','Une durée doit ramener du départ à l’arrivée.', [('Vérifications',r'$170-165=5$ min : la proposition est trop longue de 5 min. Depuis 8 h 52, avancer de 2 h conduit à 10 h 52 ; encore 8 min puis 37 min conduit à 11 h 37.')],'170 min dépasse la durée correcte de 5 min.')],['8 h 52 ; 11 h 37.','2 h 45 min = 165 min.','5 min de trop.'],'Ne pas soustraire les minutes isolément en oubliant les heures franchies. Les paliers évitent cette erreur.')

ex(4489,'Entraînement - Calculer deux étapes d’un voyage','medium',r'''
Sur des horaires fictifs, un train part à 7 h 46. Il atteint une première gare après 1 h 28 min, puis une seconde gare 48 min plus tard. Le trajet se déroule le même matin.

[IMAGE_1]

1. À quelle heure arrive-t-il à la première gare ?
2. À quelle heure arrive-t-il à la seconde gare ?
3. Donner la durée totale du voyage en heures et minutes, puis en minutes. Vérifier depuis l'horaire de départ.
''',[
('Ajouter la première durée','Avancer d’abord de l’heure entière, puis des minutes.', [('Première gare','7 h 46 plus 1 h donne 8 h 46. Il reste 28 min : 14 min jusqu’à 9 h, puis 14 min. Arrivée : 9 h 14.')],'9 h 14.'),
('Repartir de l’arrivée intermédiaire','Ajouter les 48 min au premier horaire d’arrivée.', [('Seconde gare','De 9 h 14 à 10 h, il faut 46 min. Il reste 2 min : arrivée à 10 h 02.'+'\n\n[IMAGE_2]')],'10 h 02.'),
('Réunir les durées et contrôler','Le voyage comprend les deux étapes successives.', [('Total',r'1 h 28 min vaut 88 min. $88+48=136$ min, soit 2 h 16 min. Depuis 7 h 46 : 2 h conduisent à 9 h 46, puis 14 min à 10 h et 2 min à 10 h 02.')],'2 h 16 min = 136 min.')],['9 h 14.','10 h 02.','2 h 16 min = 136 min.'],'La seconde étape commence à la première arrivée, et non à l’horaire du départ initial.')

ex(4494,'Problème - Prévoir un départ avec une marge','hard',r'''
Un rendez-vous fictif est fixé à 9 h 10. Le trajet dure 37 min et on veut arriver 10 min en avance. La frise représente le trajet et la marge avant le rendez-vous.

[IMAGE_1]

1. À quelle heure faut-il être arrivé pour respecter la marge ?
2. À quelle heure faut-il partir ? Contrôler en avançant de la durée du trajet.
3. Une personne part à 8 h 35 pour le même trajet. À quelle heure arrive-t-elle ? Est-elle à l'heure au rendez-vous et respecte-t-elle la marge ?
''',[
('Retirer la marge à l’horaire fixé','Arriver en avance signifie viser un horaire antérieur au rendez-vous.', [('Arrivée souhaitée','9 h 10 moins 10 min donne 9 h 00.')],'9 h 00.'),
('Reculer de la durée du trajet','Depuis 9 h, retirer 37 min.', [('Départ et contrôle','Il faut partir à 8 h 23. De 8 h 23 à 9 h : 37 min ; puis il reste 10 min avant le rendez-vous.'+'\n\n[IMAGE_2]')],'8 h 23.'),
('Vérifier une autre proposition','Ajouter les 37 min à l’heure de départ proposée.', [('Arrivée réelle','De 8 h 35 à 9 h : 25 min. Il reste 12 min : arrivée à 9 h 12, après 9 h 10. La personne est en retard ; elle ne respecte pas non plus la marge.')],'9 h 12 ; ni ponctualité ni marge respectées.')],['9 h 00.','8 h 23.','9 h 12 ; en retard.'],'La marge se retire à l’arrivée souhaitée ; elle ne raccourcit pas le trajet.')

ex(4495,'Problème - Sortir du cinéma et prendre un bus','hard',r'''
Un programme fictif annonce un film à 14 h 50, d'une durée de 1 h 45 min. Il faut ensuite 15 min de marche pour rejoindre l'arrêt. Un bus quitte l'arrêt à 16 h 45. On ne prévoit aucune attente entre la fin du film et le départ à pied.

[IMAGE_1]

1. À quelle heure le film finit-il ?
2. À quelle heure arrive-t-on à l'arrêt après la marche ?
3. Peut-on prendre le bus de 16 h 45 ? Justifier en comparant les horaires, sans modifier la durée de marche.
''',[
('Ajouter la durée du film','Ajouter l’heure puis les minutes en franchissant l’heure ronde.', [('Fin','14 h 50 plus 1 h donne 15 h 50. Dans les 45 min restantes, 10 min conduisent à 16 h et 35 min à 16 h 35.')],'16 h 35.'),
('Ajouter le trajet à pied','La marche commence à la fin du film.', [('Arrêt','16 h 35 plus 15 min donne 16 h 50.'+'\n\n[IMAGE_2]')],'16 h 50.'),
('Comparer les instants','Pour prendre le bus, il faut être à l’arrêt avant son départ.', [('Décision','16 h 50 est après 16 h 45. Le bus est déjà parti : on ne peut pas le prendre avec ces horaires.')],'Non ; arrivée à 16 h 50, après le départ de 16 h 45.')],['16 h 35.','16 h 50.','Non.'],'Ne pas oublier la marche : la fin du film n’est pas l’arrivée à l’arrêt.')

ex(4491,'Problème - Lire des départs régulièrement espacés','hard',r'''
Dans un planning fictif, un bus part toutes les 20 min, de 7 h 10 à 8 h 30 inclus. Les deux horaires extrêmes sont bien des départs.

[IMAGE_1]

1. Écrire tous les horaires de départ, dans l'ordre.
2. Combien compte-t-on de départs et d'intervalles entre le premier et le dernier ? Quelle durée sépare ces deux départs ?
3. On arrive à l'arrêt à 7 h 42. Quel est le prochain départ ? Combien de minutes faut-il attendre ?
''',[
('Ajouter vingt minutes à chaque fois','Continuer jusqu’au dernier départ inclus.', [('Planning','7 h 10 ; 7 h 30 ; 7 h 50 ; 8 h 10 ; 8 h 30.'+'\n\n[IMAGE_2]')],'7 h 10 ; 7 h 30 ; 7 h 50 ; 8 h 10 ; 8 h 30.'),
('Distinguer points et intervalles','Cinq horaires délimitent quatre espaces de temps.', [('Nombre et durée',r'Il y a 5 départs et 4 intervalles. La durée totale est $4\times20=80$ min, soit 1 h 20 min.')],'5 départs ; 4 intervalles ; 80 min.'),
('Chercher le premier horaire après l’arrivée','Le départ de 7 h 30 est passé ; celui de 7 h 50 est le suivant.', [('Attente',r'De 7 h 42 à 7 h 50 : $50-42=8$ min.')],'Prochain départ à 7 h 50 ; attente de 8 min.')],['7 h 10 ; 7 h 30 ; 7 h 50 ; 8 h 10 ; 8 h 30.','5 départs ; 4 intervalles ; 80 min.','7 h 50 ; 8 min.'],'Compter cinq départs ne donne pas cinq intervalles : le premier départ ne consomme pas vingt minutes d’attente.')

ex(4496,'Synthèse - Comprendre un horaire après minuit','hard',r'''
Sur une grille fictive, un documentaire enregistré commence à 23 h 40 et dure 35 min. La frise marque minuit entre le début et la fin. On utilise l'affichage habituel de 00 h 00 à 23 h 59.

[IMAGE_1]

1. Combien de minutes s'écoulent du début jusqu'à minuit ? Quel changement de jour se produit à minuit ?
2. À quelle heure le documentaire se termine-t-il ? Préciser le jour par rapport au début et vérifier la durée totale.
3. Ana propose d'écrire la fin « vingt-trois heures soixante-quinze ». Expliquer l'erreur et rappeler l'écriture correcte.
''',[
('Compléter jusqu’à l’heure ronde','Minuit termine la journée et commence la suivante.', [('Passage',r'$60-40=20$ min conduisent à 00 h 00, au début du lendemain.')],'20 min ; on passe au lendemain.'),
('Utiliser les minutes restantes','Retirer les minutes déjà écoulées avant minuit.', [('Fin et contrôle',r'Il reste $35-20=15$ min après minuit. Fin : 00 h 15 le lendemain. Contrôle : $20+15=35$ min.'+'\n\n[IMAGE_2]')],'00 h 15 le lendemain.'),
('Échanger soixante minutes contre une heure','Les minutes d’un horaire habituel vont de 00 à 59.', [('Correction','Soixante-quinze minutes font une heure et quinze minutes. Après 23 h vient minuit et un nouveau jour : il faut écrire 00 h 15 le lendemain.')],'00 h 15 le lendemain, et non un horaire avec 75 minutes.')],['20 min ; lendemain à minuit.','00 h 15 le lendemain.','Les minutes se regroupent par 60 ; fin à 00 h 15.'],'Préciser « le lendemain » quand le calcul franchit minuit ; 00 h 15 n’est pas plus tôt dans le même jour.')
doc('exercices.txt','\n\n===\n\n'.join(EX)+'\n\n===')
doc('exercices_retires.txt','''4485 — Première variante de cinéma fusionnée dans le problème complet 4495.
4486 — Première variante de planning regroupée dans 4491 ; passage à minuit ajouté dans 4496.
4490 — Deuxième variante de cinéma fusionnée dans 4495.
4492 — Troisième cadran regroupé dans la lecture 4482, le placement 4487 et les deux horloges de 4484.
4493 — Troisième série de conversions regroupée dans 4483 et 4488.
''')
