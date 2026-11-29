from pathlib import Path
import json
D=Path(__file__).resolve().parent
def doc(n,t):(D/n).write_text(t.strip()+'\n',encoding='utf8')
doc('etat.json',json.dumps({'statut':'en_cours','agent':'Codex directement — sans sous-agent','maj':'2026-11-14'},ensure_ascii=False))
doc('cours_335.txt',r'''
Titre: Échanger et décomposer les nombres

<!-- optitab:1 -->
::: objectifs
- Échanger des groupes sans changer la quantité.
- Compter une collection contenant plus de neuf groupes d'un rang.
- Écrire plusieurs décompositions d'un même nombre.
- Distinguer un chiffre et le nombre de groupes entiers.
:::

## I. Dix groupes deviennent un groupe plus grand

Pour ranger des cubes, on peut remplacer dix petits cubes par une barre, dix barres par une plaque et dix plaques par un gros cube. On range autrement **la même quantité**.

[IMAGE_1]

::: propriete Les échanges de numération
- 10 unités = 1 dizaine ; 10 dizaines = 1 centaine.
- 10 centaines = 1 millier.
- 1 centaine = 100 unités ; 1 millier = 100 dizaines = 1 000 unités.
Un échange peut aussi se faire dans l'autre sens : on ouvre un groupe pour obtenir dix groupes du rang inférieur.
:::

## II. Regrouper une collection

Une boîte contient **2 milliers, 14 centaines, 3 dizaines et 17 unités**. Les nombres de groupes peuvent dépasser neuf tant que les échanges ne sont pas faits.

::: methode Commencer par les petits groupes
1. Échanger 10 des 17 unités contre 1 dizaine : il reste 7 unités et on a maintenant 4 dizaines.
2. Les 4 dizaines sont déjà moins de dix : on les garde.
3. Échanger 10 des 14 centaines contre 1 millier : il reste 4 centaines et on a maintenant 3 milliers.
La quantité est **3 447**.
:::

[IMAGE_2]

::: exemple Vérifier avec les valeurs
$$2\,000+1\,400+30+17=3\,447$$
Après les échanges :
$$3\,000+400+40+7=3\,447$$
Les écritures sont différentes, mais le total reste le même.
:::

::: attention Des groupes ne sont pas des chiffres à coller
Écrire 2, 14, 3 et 17 l'un à la suite de l'autre ne donne pas le nombre d'objets. Il faut d'abord faire les échanges. Dans l'écriture usuelle, chaque rang contient un seul chiffre.
:::

## III. Décomposer de plusieurs façons

::: definition Une décomposition
Décomposer un nombre, c'est l'écrire comme une somme de quantités. On peut utiliser les groupes de mille, de cent, de dix et les unités.
:::

Pour **3 447**, la décomposition selon les chiffres est :
$$3\,447=3\,000+400+40+7$$
On peut aussi préciser le nombre de groupes par une multiplication :
$$3\,447=(3\times1\,000)+(4\times100)$$
$$\phantom{3\,447}{}+(4\times10)+7$$
Les deux lignes forment une seule somme. Pour lire cette écriture : trois groupes de mille, quatre groupes de cent, quatre groupes de dix et sept unités.

[IMAGE_3]

::: methode Ouvrir ou réunir des groupes
Les 3 milliers valent 30 centaines. Avec les 4 centaines déjà présentes, cela fait **34 centaines et 47 unités**. On peut encore ouvrir les centaines : **344 dizaines et 7 unités**. Pour contrôler, multiplier le nombre de groupes par leur valeur puis ajouter le reste.
:::

Pour construire une collection, on peut préparer le matériel selon l'une de ces décompositions : les quantités finales seront identiques.

## IV. Chiffre des centaines et nombre de centaines

Dans **4 735**, le chiffre des centaines est **7**. Il représente 700 unités dans la décomposition selon les chiffres.

Mais les 4 milliers contiennent eux aussi des centaines : 40 centaines. Avec les 7 centaines, on peut former **47 centaines entières**, avec 35 unités restantes.

[IMAGE_4]

::: methode Faire tous les groupes complets
$$4\,735=47\times100+35$$
Il reste 35 unités : elles ne suffisent pas pour former une centaine supplémentaire.

Pour les dizaines :
$$4\,735=473\times10+5$$
Il y a 473 dizaines entières et 5 unités restantes.
:::

::: attention Le rang et le total des groupes
« Chiffre des centaines » : regarder une seule place, ici 7. « Nombre de centaines entières » : compter toutes les centaines possibles, y compris celles contenues dans les milliers, ici 47.
:::

## V. Acheter des lots complets

Une école a besoin de **1 465 étiquettes**, vendues uniquement par lots de 100. Elle cherche le plus petit nombre de lots suffisant.

[IMAGE_5]

::: exemple Un lot supplémentaire si nécessaire
14 lots donnent 1 400 étiquettes : il en manque 65. Il faut donc acheter 15 lots, qui donnent 1 500 étiquettes. Après utilisation des 1 465 étiquettes, il en restera 35.
$$1\,465=14\times100+65$$
Les 14 centaines complètes ne suffisent pas à couvrir le reste. En revanche, pour un besoin de 1 400 étiquettes, 14 lots suffiraient exactement.
:::

::: retenir Les échanges gardent la quantité
Regrouper par dix, écrire les valeurs, puis vérifier le total. Un même nombre possède plusieurs décompositions. Pour compter les groupes entiers, utiliser aussi les groupes contenus dans les rangs supérieurs et garder le reste.
:::
''')
doc('fiche_273.txt',r'''
Titre: Échanger et décomposer les nombres

<!-- optitab:1 -->
::: retenir Les échanges
10 unités = 1 dizaine ; 10 dizaines = 1 centaine ; 10 centaines = 1 millier. Un échange change le rangement, mais conserve la quantité. On peut ouvrir un groupe dans l'autre sens.
:::

[IMAGE_1]

::: methode Plusieurs écritures
Pour 3 447 : 3 milliers, 4 centaines, 4 dizaines et 7 unités ; ou 34 centaines et 47 unités ; ou 344 dizaines et 7 unités. Multiplier chaque nombre de groupes par sa valeur, puis ajouter le reste pour vérifier.
:::

::: attention Chiffre et nombre de groupes
Dans 4 735, le chiffre des centaines est 7. Le nombre de centaines entières est 47 : les milliers contiennent aussi des centaines. Il reste 35 unités, moins qu'une centaine.
:::

::: methode Lots de cent
Pour un besoin de 1 465 objets : 14 lots donnent 1 400, ce qui ne suffit pas ; 15 lots donnent 1 500. Si le besoin est exactement 1 400, garder 14 lots.
:::
''')
EX=[]
def ex(i,t,d,con,qs,steps,sol,error):
 assert len(qs)==len(steps)==len(sol)==3
 e=f'=== {t}\nId: {i}\nDifficulté: {d}\n\nÉnoncé: <!-- optitab:1 -->\n{con}\n\n[IMAGE_1]\n\n'
 e+='\n'.join(f'{j}. {q}' for j,q in enumerate(qs,1))+'\n\nÉtapes:\n<!-- optitab:1 -->\n'
 for j,(title,method,reason,result) in enumerate(steps,1):
  e+=f'\n## Question {j} : {title}\n\n::: methode\n{method}\n:::\n\n::: etape Raisonnement\n{reason}\n:::\n\n::: resultat\n{result}\n:::\n'
 e+=f'\n::: attention Erreur fréquente\n{error}\n:::\n\nSolution:\n<!-- optitab:1 -->\n'+'\n'.join(f'{j}. {s}' for j,s in enumerate(sol,1))+'\n\n===\n'
 EX.append(e)
ex(4617,'Découverte - Regrouper une collection mélangée','easy',
 'La collection contient 3 milliers, 12 centaines, 4 dizaines et 16 unités. Les colonnes du dessin donnent les groupes disponibles avant échange.',
 ['Échanger les unités et les centaines pour écrire le nombre total. Expliquer chaque échange.','Écrire la décomposition selon les chiffres puis une écriture avec des multiplications.','Combien de dizaines entières peut-on former ? Combien d’unités restent ?'],
 [('Échanger sans ajouter d’objets','Commencer par les unités, puis remonter les rangs.',
 '16 unités donnent 1 dizaine et 6 unités. Avec les 4 dizaines, cela fait 5 dizaines. Les 12 centaines donnent 1 millier et 2 centaines ; avec les 3 milliers, cela fait 4 milliers.\n\n[IMAGE_2]',
 '4 milliers, 2 centaines, 5 dizaines et 6 unités : 4 256.'),
 ('Écrire les valeurs','Chaque chiffre multiplie la valeur de son rang.',r'$$4\,256=4\,000+200+50+6$$'+'\n\n'+r'On peut écrire $(4\times1\,000)+(2\times100)+(5\times10)+6$.','4 256 = 4 000 + 200 + 50 + 6.'),
 ('Former toutes les dizaines','Ouvrir les milliers et les centaines en dizaines.',r'4 milliers donnent 400 dizaines et 2 centaines donnent 20 dizaines. Avec les 5 dizaines, on obtient 425 dizaines. Les 6 unités restent : $4\,256=425\times10+6$.','425 dizaines entières et 6 unités.')],
 ['4 256.','4 000 + 200 + 50 + 6 ; (4 × 1 000) + (2 × 100) + (5 × 10) + 6.','425 dizaines et 6 unités.'],
 'Les 16 unités ne restent pas comme deux chiffres dans la colonne des unités : dix d’entre elles deviennent une dizaine.')
ex(4618,'Découverte - Un zéro et plusieurs décompositions','easy',
 'On veut construire une collection de 6 082 objets avec des groupes de mille, cent, dix et un.',
 ['Préparer ou dessiner les groupes selon les chiffres de 6 082. Écrire leur somme.','Remplacer tous les milliers par des centaines. Écrire une nouvelle décomposition.','Donner le nombre de centaines entières puis de dizaines entières, avec les unités restantes.'],
 [('Construire selon les rangs','Le zéro indique qu’aucune centaine isolée n’est à préparer.',
 'Préparer 6 milliers, aucune centaine, 8 dizaines et 2 unités. La somme est 6 000 + 80 + 2.\n\n[IMAGE_2]','6 082 = 6 000 + 80 + 2.'),
 ('Ouvrir les milliers','Un millier donne dix centaines.',
 'Les 6 milliers deviennent 60 centaines. On conserve les 8 dizaines et les 2 unités : on ne les échange pas en centaines supplémentaires.','60 centaines, 8 dizaines et 2 unités.'),
 ('Garder un reste plus petit qu’un groupe','Pour les centaines, rassembler 6 000 ; pour les dizaines, rassembler 6 080.',
 r'$6\,082=60\times100+82$ : 82 est inférieur à 100. Puis $6\,082=608\times10+2$ : 2 est inférieur à 10.',
 '60 centaines et 82 unités ; 608 dizaines et 2 unités.')],
 ['6 milliers, 0 centaine, 8 dizaines, 2 unités ; 6 000 + 80 + 2.','60 centaines + 8 dizaines + 2 unités.','60 centaines et 82 unités ; 608 dizaines et 2 unités.'],
 'Le zéro au rang des centaines ne signifie pas qu’il est impossible de former des centaines : les milliers en contiennent.')
ex(4619,'Entraînement - Changer la taille des groupes','medium',
 'On peut ouvrir les groupes ou les réunir. Compléter les deux chaînes en expliquant les échanges.',
 ['Écrire 4 700 en centaines, puis en dizaines.','Écrire 2 350 en dizaines, puis en centaines entières et unités restantes.','Recomposer 47 centaines en milliers et centaines isolées, puis 235 dizaines en centaines et dizaines isolées.'],
 [('Des centaines aux dizaines','Chaque centaine contient dix dizaines.',
 '4 700 = 47 × 100 : il y a 47 centaines. Chacune donne 10 dizaines, donc 470 dizaines.\n\n[IMAGE_2]','4 700 = 47 centaines = 470 dizaines.'),
 ('Un groupe entier et son reste','Chercher la quantité complète formée avec les groupes.',
 '2 350 = 235 × 10, donc 235 dizaines sans reste. Pour les centaines, 23 × 100 = 2 300 et il reste 50 unités.','235 dizaines ; 23 centaines et 50 unités.'),
 ('Revenir aux grands groupes','Réunir dix groupes de même sorte à la fois.',
 '47 centaines : 40 centaines deviennent 4 milliers, avec 7 centaines restantes. Dans 235 dizaines, 230 dizaines deviennent 23 centaines ; il reste 5 dizaines.',
 '4 milliers et 7 centaines ; 23 centaines et 5 dizaines.')],
 ['47 centaines ; 470 dizaines.','235 dizaines ; 23 centaines et 50 unités.','4 milliers et 7 centaines ; 23 centaines et 5 dizaines.'],
 '50 unités font 5 dizaines : ce ne sont pas 50 dizaines.')
ex(4620,'Entraînement - Un chiffre ou tous les groupes','medium',
 'Pour le nombre 7 462, Noé écrit : « 74 est le chiffre des centaines. » On cherche ce qu’il a confondu.',
 ['Donner le chiffre des centaines et sa valeur en unités.','Former le plus possible de centaines entières. Donner leur nombre et le reste, puis corriger Noé.','Former le plus possible de dizaines entières. Vérifier la quantité avec une multiplication et le reste.'],
 [('Repérer une seule place','Lire les milliers, centaines, dizaines et unités.',
 '7 462 s’écrit avec 7 milliers, 4 centaines, 6 dizaines et 2 unités. Le chiffre des centaines est 4 ; sa valeur est 4 × 100 = 400.','Chiffre : 4 ; valeur : 400 unités.'),
 ('Compter aussi les centaines des milliers','Les 7 milliers donnent 70 centaines.',
 'Avec les 4 centaines isolées, cela fait 74 centaines. Les 62 unités restantes ne forment pas une centaine.\n\n[IMAGE_2]',
 '74 centaines entières et 62 unités. Noé doit dire « nombre de centaines », pas « chiffre ».'),
 ('Passer aux dizaines','Les 74 centaines donnent 740 dizaines.',
 r'Avec les 6 dizaines déjà présentes, cela fait 746 dizaines ; il reste 2 unités. Vérification : $746\times10+2=7\,462$.','746 dizaines entières et 2 unités.')],
 ['Chiffre 4 ; valeur 400.','74 centaines et 62 unités ; 74 est un nombre de centaines.','746 dizaines et 2 unités ; 746 × 10 + 2 = 7 462.'],
 'Un chiffre est un seul signe de 0 à 9. Le nombre de groupes entiers peut dépasser neuf.')
ex(4621,'Entraînement - Ouvrir un millier','medium',
 'Lina dispose de 5 018 cubes. Elle veut plusieurs rangements qui contiennent exactement la même quantité.',
 ['Écrire la décomposition multiplicative selon les chiffres de 5 018. Quel rang porte un zéro ?','Échanger un des milliers contre des centaines. Décrire la nouvelle collection et vérifier son total.','Écrire une décomposition avec seulement des milliers et des unités, puis une autre avec seulement des dizaines entières et des unités.'],
 [('Associer chiffre et valeur','Le rang des centaines est conservé, même s’il est vide.',
 r'$5\,018=(5\times1\,000)+(1\times10)+8$. Le chiffre des centaines est 0 : on peut omettre le terme $0\times100$.','(5 × 1 000) + (1 × 10) + 8 ; zéro des centaines.'),
 ('Défaire un groupe de mille','Enlever un millier et ajouter dix centaines.',
 'Il reste 4 milliers. On obtient 10 centaines, avec la dizaine et les 8 unités déjà présentes. 4 000 + 1 000 + 10 + 8 = 5 018.\n\n[IMAGE_2]',
 '4 milliers, 10 centaines, 1 dizaine et 8 unités.'),
 ('Choisir une seule taille de groupes','Les 18 dernières unités peuvent rester ensemble, ou former une dizaine.',
 'Avec seulement des milliers : 5 milliers et 18 unités. Avec les dizaines : les 5 milliers donnent 500 dizaines, auxquelles s’ajoute 1 dizaine ; il reste 8 unités.',
 '5 milliers et 18 unités ; 501 dizaines et 8 unités.')],
 ['(5 × 1 000) + (1 × 10) + 8 ; zéro des centaines.','4 milliers + 10 centaines + 1 dizaine + 8 unités.','5 milliers et 18 unités ; 501 dizaines et 8 unités.'],
 'Ouvrir un millier ne permet pas de garder les cinq milliers : celui qu’on échange doit être retiré.')
ex(4622,'Entraînement - Défaire des groupes à un millier rond','medium',
 'Une collection vaut 8 000 unités. On veut retirer une seule dizaine, sans poser de soustraction.',
 ['Exprimer 8 000 en milliers, en centaines puis en dizaines.','Ouvrir un millier, puis une centaine. Donner les groupes disponibles avant de retirer la dizaine.','Retirer une dizaine, puis écrire le nombre obtenu et vérifier en lui ajoutant 10.'],
 [('Changer d’unité de numération','Un millier contient dix centaines ou cent dizaines.',
 '8 milliers donnent 80 centaines. Chaque centaine donne 10 dizaines, donc 800 dizaines.','8 milliers = 80 centaines = 800 dizaines.'),
 ('Obtenir les dizaines nécessaires','Ouvrir seulement les groupes utiles.',
 '8 milliers deviennent 7 milliers et 10 centaines. Une de ces centaines devient 10 dizaines : on a 7 milliers, 9 centaines, 10 dizaines et 0 unité.\n\n[IMAGE_2]',
 'Avant retrait : 7 milliers, 9 centaines et 10 dizaines.'),
 ('Retirer, puis contrôler','Enlever une des dix dizaines.',
 'Il reste 7 milliers, 9 centaines et 9 dizaines, soit 7 990. Vérification : 7 990 + 10 = 8 000. Le dernier zéro garde le rang des unités.',
 '7 990 unités.')],
 ['8 milliers ; 80 centaines ; 800 dizaines.','7 milliers, 9 centaines, 10 dizaines, 0 unité.','7 990 ; 7 990 + 10 = 8 000.'],
 'Retirer une dizaine enlève 10 unités, pas une seule unité. Les échanges faits avant le retrait ne changent pas le total.')
ex(4623,'Problème - Acheter assez de feuilles','medium',
 'L’école a besoin de 1 260 feuilles. Elles sont vendues uniquement en lots de 100. On cherche le plus petit nombre de lots suffisant.',
 ['Combien de feuilles donnent 12 lots ? Combien manque-t-il pour le besoin de l’école ?','Choisir le nombre de lots à acheter. Combien de feuilles resteront après l’utilisation des 1 260 feuilles ?','Si le besoin avait été exactement de 1 300 feuilles, faudrait-il ajouter un lot de plus ? Justifier.'],
 [('Tester les centaines complètes','Multiplier le nombre de lots par 100.',
 '12 lots donnent 12 × 100 = 1 200 feuilles. Pour atteindre 1 260, il manque 60 feuilles : 1 200 + 60 = 1 260.','1 200 feuilles ; il manque 60 feuilles.'),
 ('Prendre le lot qui couvre le reste','On ne peut pas acheter une partie de lot.',
 'Il faut 13 lots : 13 × 100 = 1 300 feuilles. Comme 12 lots ne suffisent pas, 13 est le minimum. Après utilisation, il reste 1 300 − 1 260 = 40 feuilles.\n\n[IMAGE_2]',
 '13 lots ; 40 feuilles restantes.'),
 ('Vérifier le cas exact','Un lot supplémentaire n’est utile que s’il manque des feuilles.',
 'Pour 1 300 feuilles, les 13 lots donnent exactement la quantité souhaitée. Un quatorzième lot serait inutile.','13 lots suffisent exactement ; aucun lot de plus.')],
 ['1 200 feuilles ; manque 60.','13 lots ; reste 40 feuilles.','Non : 13 lots donnent exactement 1 300 feuilles.'],
 'Le nombre de centaines entières du besoin est 12, mais acheter 12 lots laisserait 60 feuilles manquantes.')
ex(4624,'Problème - Préparer deux commandes identiques','medium',
 'Une réserve contient 26 centaines et 48 unités de perles. On veut préparer exactement 2 648 perles avec des boîtes de mille, de cent, de dix et des perles isolées.',
 ['Vérifier la quantité de la réserve en regroupant les centaines et les unités.','Proposer deux préparations différentes de 2 648 perles : la première avec les chiffres habituels, la seconde avec une boîte de mille de moins. Vérifier les deux.','La réserve reçoit 2 centaines de plus. Quelle quantité contient-elle ? Donner le nouveau nombre de centaines entières et le reste.'],
 [('Organiser la réserve','Réunir les centaines par dix et les unités par dix.',
 '26 centaines = 2 milliers et 6 centaines. Les 48 unités font 4 dizaines et 8 unités. Cela donne 2 648 perles.\n\n[IMAGE_2]',
 '2 648 perles : 2 milliers, 6 centaines, 4 dizaines et 8 unités.'),
 ('Préparer la même quantité autrement','Ouvrir une des deux boîtes de mille.',
 'Première préparation : 2 milliers, 6 centaines, 4 dizaines, 8 unités, soit 2 000 + 600 + 40 + 8 = 2 648. Deuxième : 1 millier, 16 centaines, 4 dizaines, 8 unités, soit 1 000 + 1 600 + 40 + 8 = 2 648.',
 '2 M, 6 C, 4 D, 8 U ; ou 1 M, 16 C, 4 D, 8 U.'),
 ('Ajouter des centaines','Les 2 centaines reçues valent 200 unités.',
 '2 648 + 200 = 2 848. On peut alors former 28 centaines entières, avec 48 unités restantes : 2 848 = 28 × 100 + 48.',
 '2 848 perles ; 28 centaines et 48 unités.')],
 ['2 648 perles.','2 M + 6 C + 4 D + 8 U ; ou 1 M + 16 C + 4 D + 8 U.','2 848 ; 28 centaines et 48 unités.'],
 'Deux commandes identiques en quantité peuvent avoir des nombres de boîtes différents : c’est la valeur totale qui doit rester égale.')
ex(4625,'Synthèse - Réparer les décompositions de Noé','medium',
 'Pour 3 405 objets, Noé dit : « Il y a seulement 4 centaines en tout. Si j’utilise 33 centaines, il reste 5 unités. » Ses deux phrases doivent être examinées.',
 ['Expliquer ce que représente le chiffre 4 et donner le vrai nombre de centaines entières, avec le reste.','Réparer la décomposition avec 33 centaines. Combien d’unités faut-il garder ? Vérifier la somme.','Construire ou dessiner une collection de 3 405 objets avec 33 centaines, des dizaines et au plus 9 unités isolées. Écrire aussi le nombre de dizaines entières de 3 405.'],
 [('Distinguer une place de tous les groupes','Compter aussi les centaines contenues dans les trois milliers.',
 'Le chiffre 4 représente 400 unités. Les 3 milliers contiennent 30 centaines ; avec les 4 centaines isolées, on obtient 34 centaines entières et 5 unités.',
 'Chiffre des centaines : 4, valeur 400 ; 34 centaines entières et 5 unités.'),
 ('Retrouver les objets manquants','33 centaines valent 3 300 objets.',
 'Pour atteindre 3 405, il faut encore 105 unités : 3 300 + 105 = 3 405. Noé a oublié une centaine en ne gardant que 5 unités.\n\n[IMAGE_2]',
 '33 centaines et 105 unités.'),
 ('Ranger le reste autrement','105 unités peuvent former dix dizaines et cinq unités.',
 'Préparer 33 centaines, 10 dizaines et 5 unités. Leur valeur est 3 300 + 100 + 5 = 3 405. Pour toutes les dizaines : les 33 centaines donnent 330 dizaines, avec les 10 autres cela fait 340 dizaines et 5 unités.',
 '33 centaines, 10 dizaines, 5 unités ; 340 dizaines entières et 5 unités.')],
 ['4 vaut 400 ; 34 centaines et 5 unités.','33 centaines + 105 unités ; 3 300 + 105 = 3 405.','33 centaines + 10 dizaines + 5 unités ; 340 dizaines et 5 unités.'],
 'Quand on enlève une centaine à une décomposition, il faut ajouter sa valeur de 100 unités au reste pour garder le total.')
doc('exercices.txt','\n'.join(EX))
doc('exercices_retires.txt','')
