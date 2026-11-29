from pathlib import Path
import re,json
D=Path(__file__).resolve().parent
def write(name,t):
 t=re.sub(r'(?<=\d) (?=\d{3}(?!\d))','\u00a0',t)
 (D/name).write_text(t.strip()+'\n',encoding='utf8')
def table(left,right):
 out=['| Nombre | Double | Nombre | Double |','|---|---|---|---|']
 for a,b in zip(left,right):out.append(f'| {a:,} | {2*a:,} | {b:,} | {2*b:,} |'.replace(',',' '))
 return '\n'.join(out)
basic=table(range(1,11),range(11,21))
large=table([25,30,35,40,45,50,60,75],[100,150,200,250,300,400,500,600])
write('cours_341.txt',r'''Titre: Doubles, moitiés et repères de 60

<!-- optitab:1 -->
::: objectifs
- Comprendre le double et la moitié avec deux parts égales.
- Mémoriser les doubles et les moitiés du programme de CE2.
- Retrouver les multiples de 25 jusqu’à 100 et les six paires de facteurs de 60.
- Vérifier une moitié en la doublant.
:::

## I. Doubler, c’est prendre deux fois la même quantité

Une première pochette contient 12 cartes. Une deuxième pochette contient aussi 12 cartes. Ensemble, les deux pochettes donnent le double de 12.

[IMAGE_1]

::: definition Double et moitié
Le double de 12 est 24 : 12 + 12 = 24 et 2 × 12 = 24. Inversement, quand on partage 24 cartes en **deux parts égales**, chaque part contient 12 cartes : 12 est la moitié de 24.
:::

::: attention Deux parts ne suffisent pas : elles doivent être égales
Partager 24 en 10 et 14 donne bien deux parts, mais aucune n’est la moitié. Deux moitiés d’un même total ont exactement la même quantité.
:::

## II. Retrouver un double ou une moitié

::: exemple Doubler toutes les parties
Pour doubler 45, séparer 40 et 5. Le double de 40 est 80 ; le double de 5 est 10. On réunit : 80 + 10 = 90. Donc 2 × 45 = 90. Il faut doubler les dizaines **et** les unités.
:::

::: exemple Partager chaque partie en deux
Pour trouver la moitié de 70, partager 40 puis 30. La moitié de 40 est 20 ; celle de 30 est 15. On réunit les parts reçues : 20 + 15 = 35. La moitié de 70 est donc 35 ; vérification : 35 + 35 = 70.
:::

[IMAGE_2]

::: exemple Partager aussi les grandes quantités
600 = 400 + 200. La moitié de 400 est 200, celle de 200 est 100. Donc la moitié de 600 est 200 + 100 = 300. Pour vérifier : 300 + 300 = 600.
:::

[IMAGE_3]

## III. Les faits à mémoriser dans les deux sens

Dans chaque paire de colonnes, lire de gauche à droite pour le **double**, et de droite à gauche pour la **moitié**. Exemple : la ligne 12 puis 24 signifie « double de 12 : 24 » et « moitié de 24 : 12 ».

### Les petits doubles et les moitiés des nombres pairs jusqu’à 40

TABLE_BASIC

### Les autres repères du CE2

Le double de 20, déjà présent plus haut, fait aussi partie des repères de dizaines.

TABLE_LARGE

::: methode Mémoriser progressivement
Retrouver d’abord un fait avec les parts égales. Cacher ensuite une colonne et chercher le nombre manquant. Reprendre les faits à plusieurs moments, dans un ordre varié. Le but est de les rappeler rapidement ; on peut d’abord noter une étape sur l’ardoise.
:::

## IV. Les multiples de 25 jusqu’à 100

Quatre parts de 25 forment 100. Une part de plus ajoute toujours 25.

[IMAGE_4]

::: retenir Quatre repères liés
1 × 25 = 25 ; 2 × 25 = 50 ; 3 × 25 = 75 ; 4 × 25 = 100. Ainsi, le double de 25 est 50 et la moitié de 50 est 25. La moitié de 100 est 50, soit deux parts de 25.
:::

## V. Les produits qui donnent 60

60 objets peuvent être organisés en groupes égaux. Par exemple, cinq rangées de douze objets contiennent 60 objets.

[IMAGE_5]

::: retenir Six paires à connaître
1 × 60 = 60 ; 2 × 30 = 60 ; 3 × 20 = 60 ; 4 × 15 = 60 ; 5 × 12 = 60 ; 6 × 10 = 60. On peut échanger l’ordre des facteurs : par exemple, 12 × 5 = 60. Ce sont les mêmes six paires si on ne répète pas les deux ordres.
:::

::: methode Compléter une égalité
Dans 5 × … = 60, chercher le nombre qui forme cinq groupes égaux donnant 60 : c’est 12. Vérifier en retrouvant 5 × 12 = 60. Attention au total demandé : deux groupes de 15 donnent 30, quatre groupes de 15 donnent 60.
:::

::: retenir Vérifier avant d’automatiser
Pour vérifier une moitié, prendre son double : les deux parts doivent reconstituer le total. Pour vérifier un facteur de 60, refaire le produit. Après l’apprentissage, on peut s’entraîner à douze égalités en une minute et suivre ses progrès.
:::
'''.replace('TABLE_BASIC',basic).replace('TABLE_LARGE',large))
write('fiche_279.txt',r'''Titre: Doubles, moitiés et repères de 60

<!-- optitab:1 -->
::: retenir Deux parts égales
Le double de 35 est 70 : 35 + 35 = 70. La moitié de 70 est 35, car deux parts égales de 35 redonnent 70. Pour vérifier une moitié, la doubler.
:::

[IMAGE_1]

::: methode Calculer avec des parties simples
Doubler 45 : doubler 40 puis 5, donc 80 + 10 = 90.
Partager 600 en deux : partager 400 puis 200, donc 200 + 100 = 300 pour chaque part.
:::

::: retenir Les multiples de 25
25 ; 50 ; 75 ; 100, soit un, deux, trois et quatre groupes de 25.
:::

::: retenir Les six paires de 60
1 × 60 ; 2 × 30 ; 3 × 20 ; 4 × 15 ; 5 × 12 ; 6 × 10. Chaque produit vaut 60. Échanger les facteurs ne crée pas une nouvelle paire.
:::

::: attention La moitié doit reconstituer le total
Deux parts inégales ne sont pas deux moitiés. Ne pas oublier de partager une partie de la quantité : pour 500, la moitié de 400 ne suffit pas, il reste aussi 100 à partager.
:::
''')
E=[]
def ex(oid,title,enonce,qs,short,err):
 t=f'=== {title}\nId: {oid}\nDifficulté: '+('easy' if oid==4671 else 'medium')+'\n\nÉnoncé:\n<!-- optitab:1 -->\n'+enonce+'\n\nÉtapes:\n<!-- optitab:1 -->\n'
 for j,(head,method,steps,result) in enumerate(qs,1):t+=f'\n## Question {j} : {head}\n\n::: methode\n{method}\n:::\n\n::: etape Raisonnement\n{steps}\n:::\n\n::: resultat\n{result}\n:::\n'
 t+='\n::: attention Erreur fréquente\n'+err+'\n:::\n\nSolution:\n<!-- optitab:1 -->\n'+short+'\n\n===\n';E.append(t)
ex(4671,'Découverte - Construire puis calculer des doubles',r'''Une pochette contient 18 cartes. On veut préparer une deuxième pochette avec exactement autant de cartes.

[IMAGE_1]

1. Combien y aura-t-il de cartes en tout ? Écrire l’addition et la multiplication.
2. Calculer aussi les doubles de 35, de 60 et de 75 en expliquant les étapes utiles.
3. On sait que le double de 35 est 70. Si les deux quantités de 35 deviennent chacune 36, quel est le nouveau total ? Expliquer la différence.''',[
('Prendre deux fois dix-huit','Le double réunit deux collections identiques.','18 + 18 = 36 ; donc 2 × 18 = 36. La deuxième collection contient elle aussi dix-huit cartes.\n\n[IMAGE_2]','36 cartes en tout.'),
('Doubler les parties','Pour les nombres moins faciles, doubler toutes les parties puis réunir.','Pour 35 : 30 + 30 = 60 et 5 + 5 = 10 ; 60 + 10 = 70.\nPour 60 : 60 + 60 = 120.\nPour 75 : 50 + 50 = 100 et 25 + 25 = 50 ; 100 + 50 = 150.','Doubles : 70 ; 120 ; 150.'),
('Augmenter les deux parts','Chaque quantité augmente d’une carte : cela fait deux cartes de plus au total.','70 + 2 = 72 ; donc 36 + 36 = 72. Le double augmente de 2 lorsque chacune des deux parts augmente de 1.','Le double de 36 est 72, soit 2 de plus.')],
'1. 36 cartes ; 18 + 18 = 36 ; 2 × 18 = 36.\n2. 70 ; 120 ; 150.\n3. 72 : chacune des deux parts augmente de 1.',
'Doubler un nombre ne signifie pas lui ajouter 2 : cela signifie prendre deux fois ce nombre.')
ex(4672,'Entraînement - Partager en deux parts égales',r'''Partager 36 jetons en deux parts égales, puis chercher les moitiés de 90, 120 et 150.

[IMAGE_1]

1. Donner la moitié de 36 et vérifier avec deux parts égales.
2. Trouver les moitiés de 90, 120 et 150 en partageant des parties simples.
3. Pour 150, un partage en 60 et 90 donne-t-il deux moitiés ? Expliquer et donner le bon partage.''',[
('Partager les jetons','Chercher deux quantités identiques qui redonnent 36.','18 + 18 = 36. Chacune des deux collections contient dix-huit jetons.\n\n[IMAGE_2]','La moitié de 36 est 18.'),
('Partager chaque partie','Choisir des morceaux qu’on sait couper en deux exactement.','90 = 80 + 10 : moitiés 40 et 5 ; 40 + 5 = 45.\n120 = 100 + 20 : moitiés 50 et 10 ; 50 + 10 = 60.\n150 = 100 + 50 : moitiés 50 et 25 ; 50 + 25 = 75.','Moitiés : 45 ; 60 ; 75.'),
('Vérifier aussi l’égalité des parts','Une somme correcte ne suffit pas si les parts sont différentes.','60 + 90 = 150, mais 60 et 90 ne sont pas égaux : ce ne sont pas deux moitiés. Le bon partage est 75 + 75 = 150.','Non ; deux moitiés de 75 chacune.')],
'1. 18 ; 18 + 18 = 36.\n2. 45 ; 60 ; 75.\n3. Non, parts inégales ; il faut 75 et 75.',
'La moitié peut se terminer par 5 : la moitié de 90 est 45, celle de 150 est 75. Elle n’est pas toujours une dizaine entière.')
ex(4673,'Entraînement - Relier les grands doubles et les moitiés',r'''On travaille sur des centaines et des parts égales.

[IMAGE_1]

1. Donner les doubles de 150, 250, 400 et 600.
2. Utiliser ces résultats pour donner les moitiés de 300, 500, 800 et 1 200.
3. Pour doubler 250, Noé double 200 mais garde seulement 50 une fois : il obtient 450. Expliquer l’oubli et corriger.''',[
('Réunir deux grandes quantités','Additionner deux quantités égales.','150 + 150 = 300 ; 250 + 250 = 500 ; 400 + 400 = 800 ; 600 + 600 = 1 200.\n\n[IMAGE_2]','Doubles : 300 ; 500 ; 800 ; 1 200.'),
('Lire les mêmes faits dans l’autre sens','Le nombre pris deux fois est la moitié du total.','2 × 150 = 300, donc moitié de 300 : 150.\n2 × 250 = 500, donc moitié de 500 : 250.\n2 × 400 = 800, donc moitié de 800 : 400.\n2 × 600 = 1 200, donc moitié de 1 200 : 600.','Moitiés : 150 ; 250 ; 400 ; 600.'),
('Doubler aussi les cinquante','250 contient 200 et 50 ; les deux parties doivent être prises deux fois.','Le double de 200 est 400 et le double de 50 est 100. Le bon total est 400 + 100 = 500. Noé a oublié un des deux groupes de 50 ; 450 est trop petit de 50.','Double de 250 : 500 ; oubli de 50.')],
'1. 300 ; 500 ; 800 ; 1 200.\n2. 150 ; 250 ; 400 ; 600.\n3. Doubler aussi 50 : 400 + 100 = 500.',
'Les zéros ne remplacent pas le raisonnement. Vérifier que les deux quantités égales reconstituent bien le total.')
ex(4674,'Entraînement - Construire les repères de vingt-cinq',r'''Chaque case du dessin représente un groupe de 25 jetons.

[IMAGE_1]

1. Compléter la suite 25 ; 50 ; … ; 100 et écrire les quatre produits correspondants par 25.
2. Combien de groupes de 25 faut-il pour obtenir 75 ? Et pour obtenir 100 ? Justifier.
3. Quelle est la moitié de 100 ? Pourquoi n’est-ce pas 25, même si 25 est une part du dessin ?''',[
('Ajouter toujours vingt-cinq','Un groupe supplémentaire ajoute 25.','25 + 25 = 50 ; 50 + 25 = 75 ; 75 + 25 = 100. Donc 1 × 25 = 25 ; 2 × 25 = 50 ; 3 × 25 = 75 ; 4 × 25 = 100.\n\n[IMAGE_2]','Suite : 25 ; 50 ; 75 ; 100.'),
('Retrouver le nombre de groupes','Lire les produits dans l’autre sens.','3 × 25 = 75 : il faut trois groupes. 4 × 25 = 100 : il faut quatre groupes.','Trois groupes pour 75 ; quatre groupes pour 100.'),
('Prendre deux parts égales du total','La moitié de 100 doit donner 100 quand on la prend deux fois.','50 + 50 = 100. Mais 25 + 25 = 50 : deux parts de 25 ne suffisent pas à reconstituer 100. Dans le dessin, chaque moitié de 100 contient deux cases de 25.','La moitié de 100 est 50, pas 25.')],
'1. 75 ; produits 1 × 25 = 25, 2 × 25 = 50, 3 × 25 = 75, 4 × 25 = 100.\n2. Trois ; quatre.\n3. 50, car 50 + 50 = 100.',
'Une part n’est pas forcément une moitié : vérifier le nombre de parts égales nécessaires pour former le total.')
ex(4675,'Entraînement - Retrouver les groupes qui forment soixante',r'''On veut former 60 avec des groupes égaux. Le dessin prépare quatre groupes de même taille.

[IMAGE_1]

1. Compléter 2 × … = 60 ; 3 × … = 60 ; 4 × … = 60 ; 5 × … = 60 ; 6 × … = 60.
2. Vérifier le repère 4 × 15 = 60 en réunissant d’abord les groupes deux par deux.
3. Sept groupes de neuf donnent-ils aussi 60 ? Vérifier et comparer les quantités.''',[
('Retrouver les repères de soixante','Chaque facteur manquant est la taille d’un groupe.','2 × 30 = 60 ; 3 × 20 = 60 ; 4 × 15 = 60 ; 5 × 12 = 60 ; 6 × 10 = 60.','Facteurs : 30 ; 20 ; 15 ; 12 ; 10.'),
('Réunir deux groupes puis encore deux','Deux groupes de quinze donnent trente ; les deux autres donnent aussi trente.','15 + 15 = 30 ; les quatre groupes donnent 30 + 30 = 60.\n\n[IMAGE_2]','Quatre groupes de 15 donnent 60.'),
('Contrôler un autre produit','Utiliser la table de neuf et comparer au total demandé.','7 × 9 = 63 ; 63 − 60 = 3. Il y a trois objets de trop : ce produit ne donne pas 60.','Non : 63, soit 3 de trop.')],
'1. 30 ; 20 ; 15 ; 12 ; 10.\n2. 30 + 30 = 60.\n3. Non, 7 × 9 = 63, trois de trop.',
'Le facteur manquant est une quantité par groupe, pas le nombre total 60 déjà donné.')
ex(4676,'Entraînement - Organiser tous les repères de soixante',r'''On cherche les paires de nombres entiers positifs dont le produit vaut 60. Les deux ordres d’une même paire ne seront écrits qu’une fois.

[IMAGE_1]

1. Écrire les six paires, en commençant par le plus petit facteur.
2. Faut-il ajouter 10 × 6 comme une septième paire ? Expliquer et vérifier qu’aucune paire nouvelle ne commence par 7 ou par deux facteurs au moins égaux à 8.
3. Après l’apprentissage, compléter ces douze égalités en une minute, série A puis série B. Compter ses bonnes réponses pour suivre ses progrès.

| Série A | Série B |
|---|---|
| 2 × 16 = … | 3 × 25 = … |
| 2 × 45 = … | 4 × 25 = … |
| 2 × 150 = … | 3 × … = 60 |
| 2 × … = 70 | 5 × … = 60 |
| 2 × … = 1 000 | 60 = 6 × … |
| 2 × … = 1 200 | 150 = 2 × … |''',[
('Classer les six paires','Tester les petits facteurs dans l’ordre et garder les produits égaux à 60.','1 × 60 = 60 ; 2 × 30 = 60 ; 3 × 20 = 60 ; 4 × 15 = 60 ; 5 × 12 = 60 ; 6 × 10 = 60.\n\n[IMAGE_2]','Paires : 1 et 60 ; 2 et 30 ; 3 et 20 ; 4 et 15 ; 5 et 12 ; 6 et 10.'),
('Éviter les doublons et les oublis','Une paire de facteurs ne change pas quand on échange les deux nombres.','10 × 6 répète la paire 6 et 10 : pas de septième paire. Pour 7, 7 × 8 = 56 et 7 × 9 = 63 : 60 est entre les deux, donc aucun facteur entier ne convient. Si les deux facteurs valent au moins 8, leur produit vaut au moins 8 × 8 = 64 : c’est déjà trop. Les six paires sont toutes trouvées.','Pas de nouvelle paire ; les six paires sont complètes.'),
('Vérifier le défi dans les deux sens','Remplacer chaque trou par un nombre puis vérifier l’égalité.','Série A : 2 × 16 = 32 ; 2 × 45 = 90 ; 2 × 150 = 300 ; 2 × 35 = 70 ; 2 × 500 = 1 000 ; 2 × 600 = 1 200.\nSérie B : 3 × 25 = 75 ; 4 × 25 = 100 ; 3 × 20 = 60 ; 5 × 12 = 60 ; 60 = 6 × 10 ; 150 = 2 × 75. Une bonne réponse par égalité ; reprendre les hésitations sans chronomètre.','Dans l’ordre : 32 ; 90 ; 300 ; 35 ; 500 ; 600 ; 75 ; 100 ; 20 ; 12 ; 10 ; 75. Score sur 12.')],
'1. 1 et 60 ; 2 et 30 ; 3 et 20 ; 4 et 15 ; 5 et 12 ; 6 et 10.\n2. Non ; 10 × 6 répète 6 × 10, 7 ne convient pas et 8 × 8 dépasse 60.\n3. 32 ; 90 ; 300 ; 35 ; 500 ; 600 ; 75 ; 100 ; 20 ; 12 ; 10 ; 75.',
'Ne pas compter deux fois une paire en échangeant les facteurs. Pour le défi, répondre par un facteur si le trou est dans la multiplication.')
ex(4677,'Problème - Réunir deux collectes égales',r'''Deux classes collectent chacune 75 piles usagées. L’objectif commun est de réunir 200 piles.

[IMAGE_1]

1. Écrire l’opération donnant le total des deux classes et expliquer pourquoi il s’agit d’un double.
2. Calculer ce total en séparant chaque collecte en 50 et 25.
3. L’objectif de 200 piles est-il atteint ? Sinon, combien manque-t-il ?''',[
('Reconnaître deux quantités égales','Les deux classes apportent exactement la même quantité.','Le total est 75 + 75, soit 2 × 75. On réunit deux parts égales de 75.','Opération : 75 + 75 ou 2 × 75.'),
('Réunir les deux morceaux de chaque collecte','Doubler 50 et doubler 25, puis réunir.','50 + 50 = 100 ; 25 + 25 = 50 ; 100 + 50 = 150.\n\n[IMAGE_2]','Les deux classes ont collecté 150 piles.'),
('Comparer le total à l’objectif','Chercher le complément de 150 pour atteindre 200.','150 est plus petit que 200. Il manque 200 − 150 = 50 ; vérification : 150 + 50 = 200.','Objectif non atteint : il manque 50 piles.')],
'1. 75 + 75 ou 2 × 75.\n2. 150 piles.\n3. Non ; il manque 50 piles.',
'75 est la collecte d’une classe, pas le total des deux classes. Dire de quelle quantité on parle avant de répondre.')
ex(4678,'Problème - Partager des feuilles équitablement',r'''On partage 800 feuilles entre deux classes. Les deux classes doivent recevoir autant de feuilles.

[IMAGE_1]

1. Combien chaque classe reçoit-elle ? Vérifier en réunissant les deux parts.
2. Avant le partage, on ajoute finalement 400 feuilles aux 800. Quel est le nouveau total et combien chaque classe reçoit-elle alors ?
3. Comparer la nouvelle part à la première. Vérifier que les deux augmentations réunies correspondent aux 400 feuilles ajoutées.''',[
('Partager huit cents en deux','Chercher deux parts égales dont la somme est 800.','400 + 400 = 800. Chaque classe reçoit donc la moitié de 800, soit 400 feuilles.\n\n[IMAGE_2]','400 feuilles par classe.'),
('Partager le nouveau total','Réunir les feuilles avant de chercher les deux parts égales.','800 + 400 = 1 200. Puis 600 + 600 = 1 200 : la moitié de 1 200 est 600.\n\n[IMAGE_3]','Nouveau total : 1 200 feuilles ; 600 par classe.'),
('Contrôler l’augmentation de chaque part','Comparer les deux parts d’une même classe, puis réunir les deux gains.','600 − 400 = 200 feuilles de plus par classe. Les deux gains donnent 200 + 200 = 400, exactement le lot ajouté.','Chaque classe gagne 200 feuilles ; les gains réunis font 400.')],
'1. 400 feuilles.\n2. 1 200 au total, 600 par classe.\n3. 200 de plus chacune ; 200 + 200 = 400.',
'Le lot ajouté de 400 est partagé entre les deux classes. On ne donne pas 400 de plus à chacune.')
ex(4679,'Synthèse - Vérifier qu’aucune partie n’a été oubliée',r'''Pour trouver la moitié de 500, Noé sépare 400 et 100. Il partage les 400 en deux, obtient 200 et annonce : « La moitié de 500 est 200. »

[IMAGE_1]

1. Vérifier sa réponse en doublant 200. Pourquoi ne convient-elle pas ?
2. Partager aussi la partie oubliée et donner la vraie moitié de 500.
3. Parmi les partages 150 = 50 + 100 ; 500 = 250 + 250 ; 1 200 = 600 + 600, lesquels montrent deux moitiés ? Justifier avec les deux conditions nécessaires.''',[
('Tester le total reconstitué','Deux moitiés doivent redonner tout le total.','200 + 200 = 400, pas 500. Le nombre 200 est la moitié de 400 ; il ne tient pas compte des 100 restants.','La réponse 200 est fausse pour 500.'),
('Partager les cent restants','Partager chaque partie, puis réunir ce que reçoit une même part.','La moitié de 400 est 200 ; la moitié de 100 est 50. Chaque part reçoit 200 + 50 = 250. Vérification : 250 + 250 = 500.\n\n[IMAGE_2]','La moitié de 500 est 250.'),
('Vérifier somme et égalité','Il faut à la fois reconstituer le total et avoir deux parts égales.','50 + 100 = 150, mais 50 et 100 sont différents : pas deux moitiés. 250 + 250 = 500 et 600 + 600 = 1 200 : dans ces deux cas, les parts sont égales et reconstituent le bon total.','Deux moitiés dans les partages de 500 et de 1 200, pas dans celui de 150.')],
'1. 200 + 200 = 400, pas 500.\n2. 250 ; 250 + 250 = 500.\n3. Oui pour 500 et 1 200 ; non pour 150, parts inégales.',
'Partager seulement une partie donne la moitié de cette partie, pas celle du total. Vérifier les deux parts égales et leur somme.')
write('exercices.txt','\n'.join(E));write('exercices_retires.txt','')
write('etat.json',json.dumps({'statut':'en_cours','agent':'Codex directement — sans sous-agent','maj':'2026-11-14'},ensure_ascii=False))
