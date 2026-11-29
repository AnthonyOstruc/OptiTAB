from pathlib import Path
import json,re
D=Path(__file__).resolve().parent
def doc(n,t):
 t=t.strip()+'\n'
 if n.endswith('.txt'):
  head,body=t.split('\n',1) if n.startswith(('cours_','fiche_')) else ('',t)
  body=re.sub(r'(?<=\d) (?=\d{3}(?!\d))','\u00a0',body)
  t=(head+'\n' if head else '')+body
 (D/n).write_text(t,encoding='utf8')
doc('etat.json',json.dumps({'statut':'en_cours','agent':'Codex directement — sans sous-agent','maj':'2026-11-14'},ensure_ascii=False))
doc('cours_337.txt',r'''
Titre: Additionner en colonnes

<!-- optitab:1 -->
::: objectifs
- Comprendre les mots terme et somme.
- Aligner les rangs, même avec des nombres de tailles différentes.
- Calculer une addition en expliquant les retenues.
- Additionner deux ou trois nombres et contrôler le résultat.
- Choisir le calcul mental quand il est simple.
:::

## I. Réunir des quantités et aligner les rangs

Une école possède 2 786 livres et en reçoit 1 457. Pour trouver le nouveau total, on additionne les deux quantités.

::: definition Termes et somme
Les nombres ajoutés sont les **termes** de l'addition. Le résultat est la **somme**. Dans 2 786 + 1 457, les termes sont 2 786 et 1 457.
:::

::: methode Une colonne pour chaque rang
Écrire les unités sous les unités, les dizaines sous les dizaines, les centaines sous les centaines et les milliers sous les milliers. Le signe + est à gauche et le trait du résultat sous les termes.

Par exemple, pour poser **2 368 + 47**, le 7 de 47 va sous le 8 des unités et le 4 sous le 6 des dizaines. Les places des milliers et des centaines du second terme restent vides.
:::

[IMAGE_1]

::: attention Aligner à droite
Il ne faut pas aligner les premiers chiffres à gauche. La valeur de chaque chiffre doit garder son rang.
:::

## II. Une retenue représente un échange

Quand une colonne donne dix unités de numération ou plus, on fait un échange vers la colonne suivante.

[IMAGE_2]

::: exemple Treize unités
13 unités forment **1 dizaine et 3 unités**. Dans la colonne des unités, on écrit 3. La dizaine obtenue devient une petite retenue 1 au-dessus de la colonne des dizaines. Ce 1 vaut une dizaine, pas une unité isolée.

De même, 14 dizaines donnent 1 centaine et 4 dizaines. Une retenue est ajoutée **une seule fois** au calcul de la colonne où elle arrive.
:::

## III. Calculer de droite à gauche

Reprenons **2 786 + 1 457**. On commence par les unités, car leurs échanges peuvent modifier les dizaines, puis les centaines et les milliers.

::: methode Chaque colonne avec sa retenue
1. Unités : $6+7=13$. Écrire 3 unités ; reporter 1 dizaine.
2. Dizaines : $8+5+1=14$. Écrire 4 dizaines ; reporter 1 centaine.
3. Centaines : $7+4+1=12$. Écrire 2 centaines ; reporter 1 millier.
4. Milliers : $2+1+1=4$. Écrire 4 milliers.
:::

[IMAGE_3]

::: resultat La somme
$$2\,786+1\,457=4\,243$$
Le total est de **4 243 livres**. Les petites retenues sont déjà comptées : on ne les ajoute pas une seconde fois au résultat.
:::

::: attention Garder les zéros nécessaires
Si une colonne donne exactement 10 ou 20, son chiffre au résultat est 0. La retenue part dans la colonne suivante ; le zéro garde la place de la colonne terminée.
:::

## IV. Additionner trois nombres

Les mêmes règles s'appliquent à trois termes. Pour **1 328 + 456 + 1 816**, aligner les unités des trois nombres.

::: exemple Une retenue peut valoir deux
- Unités : $8+6+6=20$. Écrire 0 unité et reporter **2 dizaines**.
- Dizaines : $2+5+1+2=10$. Écrire 0 dizaine et reporter 1 centaine.
- Centaines : $3+4+8+1=16$. Écrire 6 centaines et reporter 1 millier.
- Milliers : $1+1+1=3$. Le terme 456 n'a pas de millier.
:::

[IMAGE_4]

::: resultat
$$1\,328+456+1\,816=3\,600$$
Une retenue 2 signifie deux groupes du rang suivant : elle ne devient pas une retenue 1 par habitude.
:::

## V. Choisir et vérifier

::: methode Estimer, puis contrôler
Avant de poser **1 685 + 2 247**, remplacer les termes par des nombres proches faciles : 1 700 + 2 200 = 3 900. Le résultat exact doit rester proche de cette estimation.

Le calcul exact donne **3 932**. Un résultat de 393 ou de 8 932 serait incohérent. Pour vérifier, relire l'alignement et chaque colonne avec les retenues. On peut aussi décomposer un terme ou changer l'ordre des termes : la somme reste la même.
:::

[IMAGE_5]

::: exemple Quand le calcul mental suffit
7 999 + 1 = 8 000 : on passe simplement au nombre suivant. Poser une addition est utile quand le calcul n'est pas facile à garder en tête ; ce n'est pas nécessaire pour chaque addition.
:::

::: retenir La bonne habitude
Comprendre ce que l'on réunit, choisir la méthode, aligner les rangs, calculer depuis la droite et expliquer les échanges. Relire les retenues, garder les zéros et vérifier que la somme est plausible.
:::
''')
doc('fiche_275.txt',r'''
Titre: Additionner en colonnes

<!-- optitab:1 -->
::: retenir Les mots
Les nombres ajoutés sont les termes ; le résultat est la somme. On peut changer l'ordre des termes sans changer la somme.
:::

::: methode La pose
Aligner les unités sous les unités, puis les autres rangs. Commencer à droite. Pour chaque colonne : ajouter les chiffres et la retenue qui arrive ; écrire le chiffre du résultat et reporter les groupes de dix dans la colonne suivante.
:::

[IMAGE_1]

::: attention Les retenues et les zéros
13 unités : écrire 3 et reporter 1 dizaine. 20 unités : écrire 0 et reporter 2 dizaines. Ajouter chaque retenue une seule fois ; un zéro au résultat garde son rang.
:::

::: methode Contrôler
Estimer la somme avec des nombres proches. Relire l'alignement et les retenues ; vérifier par une autre décomposition si nécessaire. Utiliser le calcul mental quand il est simple, par exemple 7 999 + 1 = 8 000.
:::
''')
EX=[]
def ex(i,t,d,con,qs,steps,sol,error):
 assert len(qs)==len(steps)==len(sol)==3
 e=f'=== {t}\nId: {i}\nDifficulté: {d}\n\nÉnoncé:\n<!-- optitab:1 -->\n{con}\n\n[IMAGE_1]\n\n'
 e+='\n'.join(f'{j}. {q}' for j,q in enumerate(qs,1))+'\n\nÉtapes:\n<!-- optitab:1 -->\n'
 for j,(title,method,reason,result) in enumerate(steps,1):
  e+=f'\n## Question {j} : {title}\n\n::: methode\n{method}\n:::\n\n::: etape Raisonnement\n{reason}\n:::\n\n::: resultat\n{result}\n:::\n'
 e+=f'\n::: attention Erreur fréquente\n{error}\n:::\n\nSolution:\n<!-- optitab:1 -->\n'+'\n'.join(f'{j}. {s}' for j,s in enumerate(sol,1))+'\n\n===\n'
 EX.append(e)
ex(4635,'Découverte - Aligner et nommer les termes','easy','On veut calculer 2 134 + 1 425. Le support conserve une colonne par rang.',
 ['Poser et calculer cette addition. Expliquer dans quel sens on calcule.','Nommer les deux termes et la somme. Y a-t-il une retenue ? Pourquoi ?','Si on augmente le premier terme de 10 sans changer le second, quelle devient la somme ? Répondre sans tout reposer.'],
 [('Additionner les mêmes rangs','Commencer par les unités, puis remonter vers les milliers.',
 'Unités : 4 + 5 = 9. Dizaines : 3 + 2 = 5. Centaines : 1 + 4 = 5. Milliers : 2 + 1 = 3. Chaque colonne reste en dessous de 10.\n\n[IMAGE_2]','2 134 + 1 425 = 3 559.'),
 ('Employer les mots du calcul','Les termes sont les nombres ajoutés ; la somme est le résultat.',
 'Les deux termes sont 2 134 et 1 425. La somme est 3 559. Aucune colonne n’atteint dix : aucun échange, donc aucune retenue.','Termes : 2 134 et 1 425 ; somme : 3 559 ; aucune retenue.'),
 ('Suivre une modification','Dix objets de plus dans une collection donnent dix objets de plus au total.',
 'Le premier terme devient 2 144. Comme on ajoute 10 de plus, la somme passe de 3 559 à 3 569. On ne modifie pas les unités.','Nouvelle somme : 3 569.')],
 ['3 559.','Termes : 2 134 et 1 425 ; somme : 3 559 ; aucune retenue.','3 569.'],
 'Le signe + se place à gauche de l’opération. Il ne remplace pas une colonne de chiffres.')
ex(4636,'Entraînement - Suivre trois échanges successifs','medium','On calcule 3 678 + 2 547. Les petites retenues devront être placées au-dessus des colonnes qui les reçoivent.',
 ['Estimer la somme avec 3 700 et 2 500. À quelle quantité le résultat devrait-il être proche ?','Poser et calculer l’addition en expliquant les échanges dans les unités, dizaines et centaines.','La somme changerait-elle si l’on écrivait 2 547 + 3 678 ? Justifier sans recommencer tout le calcul.'],
 [('Chercher un ordre de grandeur','Utiliser des nombres proches, faciles à additionner.',
 '3 678 est proche de 3 700 et 2 547 de 2 500. On calcule 3 700 + 2 500 = 6 200. Il s’agit d’une estimation, pas encore du résultat exact.','Environ 6 200.'),
 ('Reporter chaque groupe obtenu','Chaque retenue est ajoutée à la colonne suivante.',
 'Unités : 8 + 7 = 15, écrire 5 et reporter 1 dizaine. Dizaines : 7 + 4 + 1 = 12, écrire 2 et reporter 1 centaine. Centaines : 6 + 5 + 1 = 12, écrire 2 et reporter 1 millier. Milliers : 3 + 2 + 1 = 6.\n\n[IMAGE_2]',
 '3 678 + 2 547 = 6 225, proche de 6 200.'),
 ('Changer l’ordre des termes','Réunir les mêmes deux quantités dans l’autre sens ne change pas le total.',
 '2 547 + 3 678 réunit les mêmes objets que 3 678 + 2 547. Seul l’ordre des termes change ; la somme reste 6 225.','La somme reste 6 225.')],
 ['Environ 6 200.','6 225 ; retenues 1 dans les dizaines, centaines et milliers.','Non ; la somme reste 6 225.'],
 'Ne pas oublier d’ajouter la retenue déjà reçue avant de chercher la retenue suivante.')
ex(4637,'Entraînement - Garder les rangs malgré les zéros','medium','On additionne 4 006 et 875. Ces deux termes n’ont pas le même nombre de chiffres.',
 ['Poser correctement l’addition. Sous quels chiffres de 4 006 placer le 5, le 7 et le 8 de 875 ?','Calculer en expliquant le rôle de la retenue au rang des dizaines.','Vérifier que la somme est entre 4 800 et 4 900 en encadrant 875 entre 800 et 900.'],
 [('Aligner par les unités','Le rang d’un chiffre compte plus que la longueur du nombre.',
 'Le 5 des unités va sous le 6. Le 7 des dizaines va sous le zéro des dizaines et le 8 des centaines sous le zéro des centaines. Il n’y a pas de chiffre sous le 4 des milliers.','5 sous 6 ; 7 sous le zéro des dizaines ; 8 sous le zéro des centaines.'),
 ('Compter la retenue à sa place','Le zéro ne supprime pas la colonne des dizaines.',
 'Unités : 6 + 5 = 11, écrire 1 et reporter 1 dizaine. Dizaines : 0 + 7 + 1 = 8, sans nouvelle retenue. Centaines : 0 + 8 = 8. Milliers : 4.\n\n[IMAGE_2]',
 '4 006 + 875 = 4 881.'),
 ('Utiliser des bornes simples','Ajouter 4 006 aux deux bornes du second terme.',
 'Comme 800 < 875 < 900, on a 4 806 < 4 881 < 4 906. Pour préciser, 4 881 dépasse 4 800 de 81 et reste inférieur à 4 900 de 19.',
 '4 800 < 4 881 < 4 900.')],
 ['5 sous 6 ; 7 sous le zéro des dizaines ; 8 sous le zéro des centaines.','4 881.','4 800 < 4 881 < 4 900.'],
 'La retenue des unités arrive dans les dizaines, même si le premier terme a un zéro à ce rang.')
ex(4638,'Entraînement - Une retenue de deux dizaines','medium','Calculer 1 485 + 276 + 2 039. Il faut additionner trois chiffres dans certaines colonnes.',
 ['Poser et calculer la somme des trois termes.','Expliquer pourquoi la retenue issue des unités vaut 2. Que se passerait-il si l’on ne reportait que 1 ?','Vérifier la somme en réunissant d’abord 1 485 et 2 039, puis en ajoutant 276.'],
 [('Additionner trois termes','Aligner les trois colonnes d’unités.',
 'Unités : 5 + 6 + 9 = 20, écrire 0 et reporter 2 dizaines. Dizaines : 8 + 7 + 3 + 2 = 20, écrire 0 et reporter 2 centaines. Centaines : 4 + 2 + 0 + 2 = 8. Milliers : 1 + 2 = 3.\n\n[IMAGE_2]',
 '1 485 + 276 + 2 039 = 3 800.'),
 ('Donner sa valeur à la retenue','20 unités forment deux dizaines entières.',
 'Les deux dizaines doivent être reportées. En n’en reportant qu’une, on perdrait une dizaine, soit 10 unités, et on obtiendrait 3 790 au lieu de 3 800.',
 'Retenue 2 ; une retenue 1 ferait perdre 10 unités.'),
 ('Regrouper autrement pour vérifier','L’ordre du regroupement ne change pas la quantité totale.',
 '1 485 + 2 039 = 3 524. Ensuite, 3 524 + 276 = 3 800. On retrouve la même somme.','3 524 + 276 = 3 800.')],
 ['3 800.','20 unités = 2 dizaines ; reporter seulement 1 ferait perdre 10 unités.','1 485 + 2 039 = 3 524 ; 3 524 + 276 = 3 800.'],
 'Avec trois termes, ne pas supposer que toutes les retenues valent 1. Compter réellement les groupes de dix.')
ex(4639,'Entraînement - Garder les zéros et atteindre dix-mille','medium','On calcule 6 579 + 2 421, puis on ajoute 1 000 à la somme obtenue.',
 ['Poser et calculer 6 579 + 2 421.','Expliquer pourquoi les unités, les dizaines et les centaines du résultat sont des zéros.','Ajouter 1 000 au résultat. Écrire le nouveau nombre et nommer le rang du chiffre 1.'],
 [('Faire les échanges successifs','Écrire le chiffre restant après chaque groupe de dix.',
 'Unités : 9 + 1 = 10, écrire 0 et reporter 1 dizaine. Dizaines : 7 + 2 + 1 = 10, écrire 0 et reporter 1 centaine. Centaines : 5 + 4 + 1 = 10, écrire 0 et reporter 1 millier. Milliers : 6 + 2 + 1 = 9.\n\n[IMAGE_2]',
 '6 579 + 2 421 = 9 000.'),
 ('Conserver les colonnes terminées','Un échange complet peut laisser zéro groupe isolé.',
 'Les 10 unités deviennent une dizaine : il reste 0 unité. Les 10 dizaines deviennent une centaine : il reste 0 dizaine. Les 10 centaines deviennent un millier : il reste 0 centaine.',
 'Les trois zéros gardent les rangs unités, dizaines et centaines.'),
 ('Former dix milliers','Dix milliers forment une dizaine de milliers.',
 '9 000 + 1 000 = 10 000. Il faut une colonne de plus à gauche : DM, pour dizaines de milliers. Le 1 représente 10 000 unités.\n\n[IMAGE_3]',
 '10 000 ; le 1 est au rang des dizaines de milliers.')],
 ['9 000.','Les échanges ne laissent aucune unité, dizaine ou centaine isolée.','10 000 ; dizaine de milliers.'],
 'Ne pas supprimer les zéros du résultat : 9 n’est pas la même quantité que 9 000.')
ex(4640,'Entraînement - Choisir une méthode adaptée','medium','Trois calculs sont proposés : 7 998 + 2 ; 4 800 + 700 ; 3 256 + 1 847. Le support en colonnes peut être utilisé si nécessaire.',
 ['Quels calculs sont faciles mentalement ? Les calculer et expliquer la méthode.','Choisir une méthode pour 3 256 + 1 847 et donner le résultat avec les étapes utiles.','Vérifier le troisième résultat avec l’estimation 3 300 + 1 800. Cette estimation donne-t-elle la somme exacte ?'],
 [('Privilégier les calculs simples','Chercher un passage à un nombre rond ou additionner les centaines.',
 '7 998 + 2 = 8 000 : deux unités complètent le millier. 4 800 + 700 = 5 500 : 48 centaines et 7 centaines font 55 centaines.',
 'Mentalement : 8 000 et 5 500.'),
 ('Garder une trace des retenues','Pour le troisième calcul, une addition posée permet de suivre chaque colonne.',
 'Unités : 6 + 7 = 13, écrire 3, reporter 1 dizaine. Dizaines : 5 + 4 + 1 = 10, écrire 0, reporter 1 centaine. Centaines : 2 + 8 + 1 = 11, écrire 1, reporter 1 millier. Milliers : 3 + 1 + 1 = 5.\n\n[IMAGE_2]',
 '3 256 + 1 847 = 5 103.'),
 ('Distinguer estimation et calcul exact','Les nombres proches donnent un repère, pas une preuve de tous les chiffres.',
 '3 300 + 1 800 = 5 100. C’est proche de 5 103 : le résultat paraît cohérent. Mais 5 100 n’est pas la somme exacte des termes de départ.',
 'Estimation : 5 100 ; somme exacte : 5 103.')],
 ['7 998 + 2 = 8 000 ; 4 800 + 700 = 5 500, mentalement.','5 103.','5 100 est une estimation, pas la somme exacte.'],
 'Une estimation sert à repérer un résultat incohérent. Elle ne remplace pas le calcul exact demandé.')
ex(4641,'Problème - Réunir deux bibliothèques','medium','Deux écoles possèdent respectivement 1 785 et 2 468 livres. Elles réunissent leurs bibliothèques. Elles reçoivent ensuite un don de 747 livres.',
 ['Quelle opération donne le nombre de livres réunis avant le don ? Expliquer ce que représentent les termes.','Calculer ce premier total en posant l’opération.','Un bibliothécaire annonce exactement 5 000 livres après le don. Vérifier son annonce par une addition.'],
 [('Réunir les deux collections','Le total compte les livres de la première école et ceux de la seconde.',
 'On calcule 1 785 + 2 468. Les termes sont les nombres de livres de chaque école. On ne cherche pas leur différence, car on veut tout réunir.',
 'Addition à effectuer : 1 785 + 2 468.'),
 ('Calculer le premier total','Reporter les échanges de droite à gauche.',
 'Unités : 5 + 8 = 13, écrire 3, reporter 1. Dizaines : 8 + 6 + 1 = 15, écrire 5, reporter 1. Centaines : 7 + 4 + 1 = 12, écrire 2, reporter 1. Milliers : 1 + 2 + 1 = 4.\n\n[IMAGE_2]',
 'Les deux bibliothèques réunissent 4 253 livres.'),
 ('Ajouter le don au total','Les 747 livres arrivent après la réunion.',
 '4 253 + 747 : unités 3 + 7 = 10 ; dizaines 5 + 4 + 1 = 10 ; centaines 2 + 7 + 1 = 10 ; milliers 4 + 1 = 5. Les trois petits rangs donnent des zéros.\n\n[IMAGE_3]',
 '4 253 + 747 = 5 000 livres : l’annonce est correcte.')],
 ['1 785 + 2 468 : réunir les deux collections.','4 253 livres.','4 253 + 747 = 5 000 livres ; annonce correcte.'],
 'Le don de 747 livres n’appartient à aucun des deux termes du premier calcul : l’ajouter une seule fois, après la réunion.')
ex(4642,'Problème - Vérifier l’objectif d’une collecte','medium','Une école récolte 2 768 bouchons lundi, 1 957 mardi et 875 mercredi. Son objectif est de réunir au moins 5 500 bouchons.',
 ['Estimer le total avec 2 800, 2 000 et 900. Est-ce déjà une preuve que l’objectif est atteint ?','Poser l’addition des trois quantités exactes et calculer le total.','L’objectif de 5 500 bouchons est-il atteint ? De combien le total le dépasse-t-il ou lui manque-t-il ?'],
 [('Utiliser une estimation comme repère','Additionner les nombres proches indiqués.',
 '2 800 + 2 000 + 900 = 5 700. Cette estimation laisse penser que le total est proche de l’objectif ou le dépasse. Pour être certain, il faut le calcul exact : une estimation seule ne suffit pas.',
 'Environ 5 700 ; il reste à calculer exactement.'),
 ('Additionner les trois jours','Ne pas ajouter le nombre de l’objectif aux quantités récoltées.',
 'Unités : 8 + 7 + 5 = 20, écrire 0, reporter 2. Dizaines : 6 + 5 + 7 + 2 = 20, écrire 0, reporter 2. Centaines : 7 + 9 + 8 + 2 = 26, écrire 6, reporter 2. Milliers : 2 + 1 + 2 = 5.\n\n[IMAGE_2]',
 '2 768 + 1 957 + 875 = 5 600 bouchons.'),
 ('Comparer avec la quantité visée','Chercher l’écart entre 5 500 et le total exact.',
 '5 600 est supérieur à 5 500. De 5 500 à 5 600, on ajoute 100 : l’objectif est dépassé de 100 bouchons.',
 'Objectif atteint, dépassé de 100 bouchons.')],
 ['Environ 5 700 ; pas encore une preuve.','5 600 bouchons.','Oui, dépassé de 100 bouchons.'],
 '5 500 est l’objectif à comparer au total, pas une quantité récoltée à ajouter.')
ex(4643,'Synthèse - Réparer la pose de Noé','medium','Pour calculer 3 486 + 57, Noé place le 5 sous le 3 des milliers et le 7 sous le 4 des centaines. Son brouillon est représenté ci-dessous.',
 ['Expliquer pourquoi la pose est fausse et indiquer la place correcte du 5 et du 7.','Reposer correctement l’addition, calculer et expliquer les retenues.','Vérifier par un autre chemin : ajouter 50, puis 7 à 3 486.'],
 [('Réparer l’alignement','Le nombre 57 contient cinq dizaines et sept unités.',
 'Le 5 doit être sous le 8 des dizaines et le 7 sous le 6 des unités. La pose de Noé faisait représenter 5 700 au lieu de 57.',
 '5 sous 8 ; 7 sous 6. Les milliers et centaines de la deuxième ligne restent vides.'),
 ('Calculer après avoir corrigé','L’alignement est réparé avant tout calcul.',
 'Unités : 6 + 7 = 13, écrire 3, reporter 1 dizaine. Dizaines : 8 + 5 + 1 = 14, écrire 4, reporter 1 centaine. Centaines : 4 + 1 = 5. Milliers : 3.\n\n[IMAGE_2]',
 '3 486 + 57 = 3 543.'),
 ('Décomposer le second terme','57 vaut 50 + 7.',
 '3 486 + 50 = 3 536. Puis 3 536 + 7 = 3 543. Le contrôle retrouve le résultat posé.',
 '3 536 + 7 = 3 543, résultat confirmé.')],
 ['Le 5 est une dizaine : sous le 8 ; le 7 est une unité : sous le 6.','3 543.','3 486 + 50 = 3 536 ; 3 536 + 7 = 3 543.'],
 'Une addition peut être bien calculée sur une mauvaise pose : ce serait quand même un autre calcul que celui demandé.')
doc('exercices.txt','\n'.join(EX))
doc('exercices_retires.txt','')
