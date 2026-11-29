"""Rédaction initiale unique ; ne jamais rejouer après finition."""
from pathlib import Path
D=Path(__file__).resolve().parent
def write(n,t):(D/n).write_text(t.strip()+'\n',encoding='utf-8')
write('cours_371.txt',r'''Titre: Lire et écrire jusqu’à 1 000

<!-- optitab:1 -->
::: objectifs
- Compter une collection organisée en centaines, dizaines et unités.
- Lire et écrire les nombres jusqu’à 1 000.
- Comprendre la place de chaque chiffre, même quand une colonne est vide.
- Passer d’une collection à un nombre, puis d’un nombre à une collection.
:::

## I. Des groupes pour compter plus facilement

La classe range des cubes. Pour éviter de tout recompter un par un, on prépare des barres de dix cubes et des plaques de cent cubes.

::: definition Les unités de numération
Un petit cube représente une unité. Une barre contient dix unités : c’est une dizaine. Une plaque contient cent unités : c’est une centaine.
:::

[IMAGE_1]

::: exemple Compter le matériel
On voit 3 plaques, 6 barres et 8 cubes isolés. Les plaques donnent 300 unités, les barres 60 unités et les petits cubes 8 unités.
$$368=300+60+8.$$
On lit « trois-cent-soixante-huit ».
:::

::: methode Construire une collection
Pour représenter un nombre, préparer les centaines, puis les dizaines et enfin les unités isolées. Pour vérifier, recompter chaque sorte de matériel.
:::

## II. Dix dizaines forment une centaine

::: propriete Des quantités égales
10 unités valent 1 dizaine. 10 dizaines valent 1 centaine. Une centaine vaut donc 100 unités.
:::

[IMAGE_2]

On peut remplacer dix barres de dix par une plaque de cent. Aucun cube n’a été ajouté ou enlevé : seule la façon de ranger change. On peut faire l’échange dans l’autre sens.

## III. Chaque chiffre a sa place

Pour les nombres de trois chiffres, on écrit de gauche à droite les centaines, les dizaines puis les unités.

| Centaines | Dizaines | Unités |
|---|---|---|
| 3 | 6 | 8 |

::: exemple Chiffre et quantité
Dans 368, le chiffre 3 représente 3 centaines, donc 300 unités. Le chiffre 6 représente 6 dizaines, donc 60 unités. Le chiffre 8 représente 8 unités.
:::

::: methode Écrire un nombre en chiffres
1. Repérer les centaines.
2. Repérer les dizaines.
3. Repérer les unités.
4. Écrire un chiffre dans chaque colonne. S’il n’y a rien dans une colonne entre deux chiffres, écrire 0.
:::

## IV. Le zéro garde une place

[IMAGE_3]

::: exemple Deux nombres différents
304 contient 3 centaines, aucune dizaine isolée et 4 unités. On écrit un zéro au rang des dizaines. On lit « trois-cent-quatre ».

430 contient 4 centaines, 3 dizaines et aucune unité isolée. Le zéro est au rang des unités. On lit « quatre-cent-trente ».
:::

::: attention Ne pas supprimer le zéro
304 et 34 sont différents. Dans 304, le 3 vaut 300 ; dans 34, il vaut 30. Le zéro ne représente aucune dizaine isolée, mais sa place est nécessaire.
:::

## V. Lire et écrire les mots du nombre

::: methode Lire de gauche à droite
Lire d’abord les centaines, puis les dizaines et les unités qui restent. Par exemple, 247 se lit « deux-cent-quarante-sept ». On ne prononce pas un mot « zéro » pour chaque colonne vide : 502 se lit « cinq-cent-deux ».
:::

[IMAGE_4]

Les nombres de 70 à 99 demandent de l’attention. Pour lire 73, on entend soixante et treize : « soixante-treize ». Pour 81, on lit « quatre-vingt-un ». Pour 95, on lit « quatre-vingt-quinze ».

::: retenir Écrire en lettres
Dans ce chapitre, on utilise les traits d’union de l’orthographe recommandée : deux-cent-quarante-sept. Cent prend un s quand il est multiplié et termine le nombre : deux-cents, mais deux-cent-un. Quatre-vingts prend un s pour 80 ; on écrit quatre-vingt-un pour 81. Mille ne prend jamais de s.
:::

On peut utiliser une petite banque de mots pour vérifier son écriture : cent, vingt, trente, quarante, cinquante, soixante, mille.

## VI. Aller jusqu’à mille

[IMAGE_5]

::: propriete Mille unités
10 centaines forment 1 000 unités. On écrit 1 000 et on lit « mille ». On écrit un espace entre le 1 et les trois zéros.
:::

Pour ce nombre, on ajoute la colonne des milliers à gauche du tableau : 1 millier, 0 centaine isolée, 0 dizaine isolée et 0 unité isolée.

::: attention La limite étudiée
Dans ce chapitre, on travaille avec les nombres de 0 à 1 000, mille compris. Pour écrire mille, il faut quatre chiffres : 1 puis trois zéros.
:::

## VII. Passer d’un nombre au suivant

Quand on compte de un en un, on ajoute une unité à chaque fois. Après 499 vient 500 : on change de centaine.

[IMAGE_6]

::: exemple Un passage important
Après 999 vient 1 000. Les neuf centaines, neuf dizaines et neuf unités, avec une unité de plus, permettent de former dix centaines : mille unités.
:::

::: methode Compter de cent en cent
Ajouter une centaine à chaque pas. Par exemple : 140, 240, 340, 440. Les dizaines et les unités isolées restent les mêmes tant qu’on reste dans les nombres étudiés.
:::

::: retenir Pour réussir
Je reconnais les plaques, les barres et les unités. Je respecte les colonnes, y compris les zéros. Je relie le nombre écrit à la quantité qu’il représente. Je relis les mots, puis je vérifie mon écriture en chiffres.
:::''')
write('fiche_309.txt',r'''Titre: Lire et écrire jusqu’à 1 000

<!-- optitab:1 -->
::: retenir Les groupements
10 unités forment 1 dizaine. 10 dizaines forment 1 centaine. 1 centaine vaut 100 unités. 10 centaines forment 1 000 unités.
:::

[IMAGE_1]

::: methode Lire et écrire
Lire les centaines puis ce qui reste. Écrire les chiffres dans l’ordre : centaines, dizaines, unités. Dans 368, le 6 représente 60 unités. Pour 1 000, on ajoute la colonne des milliers : on lit « mille ».
:::

::: attention Garder les colonnes vides
304 : 3 centaines, 0 dizaine et 4 unités. 430 : 4 centaines, 3 dizaines et 0 unité. Le zéro est nécessaire pour garder la bonne place des chiffres.
:::

::: retenir Les mots à surveiller
73 : soixante-treize. 81 : quatre-vingt-un. 95 : quatre-vingt-quinze. Deux-cents, mais deux-cent-un. Quatre-vingts, mais quatre-vingt-un. Mille ne prend pas de s.
:::

::: methode Continuer une suite
De un en un : ajouter une unité. De cent en cent : ajouter une centaine. Après 999 vient 1 000.
:::''')
EX=[]
def add(i,title,intro,questions,answers,error,short,diff='medium',image_after=1,extra=None):
 t=f'=== {title}\nId: {i}\nDifficulté: {diff}\n\nÉnoncé:\n<!-- optitab:1 -->\n{intro}\n\n[IMAGE_1]\n\n'
 t+='\n'.join(f'{j}. {q}' for j,q in enumerate(questions,1))
 t+='\n\nÉtapes:\n<!-- optitab:1 -->\n'
 for j,(heading,method,reason,result) in enumerate(answers,1):
  t+=f'\n## Question {j} : {heading}\n\n::: methode\n{method}\n:::\n\n::: etape Raisonnement\n{reason}\n'
  if j==image_after:t+='\n[IMAGE_2]\n'
  if extra==j:t+='\n[IMAGE_3]\n'
  t+=f':::\n\n::: resultat\n{result}\n:::\n'
 t+=f'\n::: attention Erreur fréquente\n{error}\n:::\n\nSolution:\n<!-- optitab:1 -->\n'+'\n'.join(f'{j}. {s}' for j,s in enumerate(short,1))+'\n\n===\n'
 EX.append(t)
add(4957,'Découverte - Compter des plaques et des barres',
 'Une plaque représente 100 cubes, une barre 10 cubes et un petit cube une unité. Observe le matériel.',
 ['Compte les plaques, les barres et les cubes isolés.','Écris le nombre total en chiffres.','Écris ce nombre en lettres.','Dans ce nombre, quelle quantité le chiffre 3 représente-t-il ?','Ajoute une barre de dix au matériel. Dessine le nouveau matériel, puis écris le nombre obtenu.'],
 [('Compter chaque sorte','Ne pas mélanger les plaques, les barres et les unités.','On trouve 3 plaques, 2 barres et 5 petits cubes.','3 centaines, 2 dizaines et 5 unités.'),
 ('Réunir les quantités','Chaque sorte de matériel a sa valeur.','Les plaques donnent 300 cubes et les barres 20 cubes. Avec les 5 unités, on obtient 325 cubes.','Le nombre est 325.'),
 ('Lire le nombre','Lire les centaines puis ce qui reste.','325 contient trois centaines, puis vingt-cinq unités. On relie les mots par des traits d’union.','Trois-cent-vingt-cinq.'),
 ('Donner la valeur du chiffre','Regarder sa colonne.','Le 3 est dans la colonne des centaines. Trois centaines représentent 300 cubes.','Le chiffre 3 représente 300 unités.'),
 ('Ajouter une dizaine','Garder les plaques et les cubes, puis ajouter une barre.','Le matériel contient maintenant 3 plaques, 3 barres et 5 cubes. Les quantités sont 300, 30 et 5.','Le nouveau nombre est 335.')],
 'Une barre vaut dix unités : ajouter une barre ne revient pas à ajouter un seul cube.',
 ['3 plaques, 2 barres, 5 cubes.','325.','Trois-cent-vingt-cinq.','300 unités.','335 : 3 plaques, 3 barres et 5 cubes.'],'easy',extra=5)
add(4958,'Découverte - Écrire les nombres entendus',
 'Écris les nombres dictés par ces trois étiquettes : cent-sept ; quatre-cent-soixante ; neuf-cent-deux. Les tableaux sont à compléter.',
 ['Écris cent-sept en chiffres et place ses chiffres dans le tableau.','Fais le même travail pour quatre-cent-soixante.','Fais le même travail pour neuf-cent-deux.','Explique le zéro dans le premier nombre.','Explique pourquoi le zéro n’est pas à la même place dans les deux derniers nombres.'],
 [('Écrire cent-sept','Chercher les centaines, les dizaines et les unités.','Cent-sept contient 1 centaine, aucune dizaine isolée et 7 unités. On écrit 1, 0 et 7 dans cet ordre.','Cent-sept s’écrit 107.'),
 ('Écrire quatre-cent-soixante','Repérer le groupe des dizaines.','Quatre cents donnent 4 centaines. Soixante donne 6 dizaines. Il ne reste aucune unité isolée.','Quatre-cent-soixante s’écrit 460.'),
 ('Écrire neuf-cent-deux','Garder la colonne des dizaines vide avec un zéro.','Neuf cents donnent 9 centaines ; deux donne 2 unités. Il n’y a aucune dizaine isolée entre les deux.','Neuf-cent-deux s’écrit 902.'),
 ('Comprendre le premier zéro','Revenir aux quantités.','Dans 107, le zéro est au rang des dizaines : on n’a aucune barre de dix isolée. Il garde le 1 au rang des centaines.','Le zéro garde la place des dizaines dans 107.'),
 ('Comparer les places vides','Chercher ce qui manque dans chaque collection.','Dans 460, on n’a aucune unité isolée : le zéro est à droite. Dans 902, on n’a aucune dizaine isolée : le zéro est au milieu.','460 : zéro des unités ; 902 : zéro des dizaines.')],
 'Écrire 17 à la place de 107 change la valeur du premier chiffre : une dizaine ne vaut pas une centaine.',
 ['107.','460.','902.','Aucune dizaine isolée.','460 : aucune unité ; 902 : aucune dizaine.'],'easy',image_after=3)
add(4959,'Découverte - Lire des nombres avec un zéro',
 'Lis les quatre cartes : 180 ; 508 ; 790 ; 1 000. Tu peux t’aider du tableau des rangs.',
 ['Écris en lettres le nombre de la carte A.','Écris en lettres le nombre de la carte B.','Écris en lettres le nombre de la carte C.','Écris en lettres le nombre de la carte D.','Dans les cartes B et C, quelle colonne le zéro garde-t-il ?'],
 [('Lire 180','Lire une centaine puis quatre-vingts.','180 contient une centaine et quatre-vingts unités. Vingt prend un s à la fin de quatre-vingts.','Cent-quatre-vingts.'),
 ('Lire 508','Ne pas prononcer le zéro comme un morceau du nom.','508 contient cinq centaines, aucune dizaine isolée et huit unités. On lit les centaines puis huit.','Cinq-cent-huit.'),
 ('Lire 790','Reconnaître quatre-vingt-dix.','790 contient sept centaines puis quatre-vingt-dix unités. On ne lit pas « sept-cent-neuf ».','Sept-cent-quatre-vingt-dix.'),
 ('Lire 1 000','Reconnaître le groupe des trois zéros.','1 000 correspond à dix centaines. Son nom est mille ; ce mot ne prend pas de s.','Mille.'),
 ('Repérer les zéros','Chercher la position du zéro, pas seulement sa présence.','Dans 508, le zéro occupe la colonne des dizaines. Dans 790, il occupe celle des unités.','508 : dizaines ; 790 : unités.')],
 '790 et 709 ne se lisent pas de la même façon : la place des chiffres change la quantité.',
 ['Cent-quatre-vingts.','Cinq-cent-huit.','Sept-cent-quatre-vingt-dix.','Mille.','508 : dizaines ; 790 : unités.'],'easy',image_after=4)
add(4960,'Entraînement - Écrire les mots des nombres',
 'Les cartes donnent les nombres 215, 381 et 600. Écris les mots avec des traits d’union.',
 ['Écris 215 en lettres.','Écris 381 en lettres.','Écris 600 en lettres.','Explique pourquoi cent prend un s dans le troisième nombre, mais pas dans le premier.','Comment écrit-on 80 puis 83 en lettres ? Explique le changement de vingt.'],
 [('Écrire 215','Séparer les centaines et la fin du nombre.','Deux centaines donnent deux-cent, puis quinze complète le nombre. Cent est suivi d’un autre nombre : on ne lui ajoute pas de s.','Deux-cent-quinze.'),
 ('Écrire 381','Lire trois centaines puis quatre-vingt-un.','On écrit trois-cent-quatre-vingt-un. Cent et vingt sont suivis d’autres mots : ils ne prennent pas de s ici.','Trois-cent-quatre-vingt-un.'),
 ('Écrire 600','Le nombre se termine par les centaines.','600 contient six centaines et aucune autre quantité isolée. Cent est multiplié et termine le nombre : on ajoute un s.','Six-cents.'),
 ('Expliquer la différence','Regarder si un autre nombre suit cent.','Dans six-cents, cent termine le nombre. Dans deux-cent-quinze, quinze vient après cent.','Six-cents prend un s ; deux-cent-quinze n’en prend pas.'),
 ('Écrire quatre-vingts et sa suite','Regarder si vingt termine le nombre.','80 s’écrit quatre-vingts, avec un s. Dans 83, trois vient après vingt : on écrit quatre-vingt-trois sans s à vingt.','80 : quatre-vingts ; 83 : quatre-vingt-trois.')],
 'Les traits d’union relient les mots, mais ils ne remplacent pas les règles du s de cent et de vingt.',
 ['Deux-cent-quinze.','Trois-cent-quatre-vingt-un.','Six-cents.','Cent termine 600, mais pas 215.','Quatre-vingts ; quatre-vingt-trois.'],image_after=3)
add(4961,'Entraînement - Franchir une centaine',
 'Les bandes avancent de un en un. Les cases vides sont à compléter ; compte une unité à chaque pas.',
 ['Complète : 397 ; 398 ; … ; … ; 401.','Complète : 598 ; … ; 600 ; … ; 602.','Quel nombre vient juste après 799 ?','Quel nombre vient juste avant 1 000 ?','Explique ce qui change dans l’écriture quand on passe de 599 au nombre suivant.'],
 [('Passer de 398 à la suite','Ajouter une unité par case.','Après 398 vient 399. Après 399 vient 400. On continue ensuite avec 401.','Les deux nombres sont 399 et 400.'),
 ('Compléter autour de 600','S’appuyer sur les cases déjà remplies.','Entre 598 et 600, on écrit 599. Après 600, on écrit 601, puis on retrouve 602.','Les nombres manquants sont 599 et 601.'),
 ('Trouver le suivant de 799','Franchir la fin d’une centaine.','Après 799, une unité de plus permet de former la huitième centaine.','Le nombre suivant est 800.'),
 ('Trouver celui qui précède mille','Réciter la fin de la suite.','La suite se termine par 997, 998, 999 puis 1 000.','Juste avant 1 000, on trouve 999.'),
 ('Expliquer le passage','Relier les chiffres aux groupements.','Avec une unité de plus, les unités isolées forment une dizaine. Les dizaines forment alors une nouvelle centaine. On obtient six centaines, sans dizaine ni unité isolée : 600.','Après 599 vient 600 ; les dizaines et unités isolées deviennent zéro.')],
 'Après un nombre qui se termine par 99, on ne garde pas les mêmes centaines : une nouvelle centaine est formée.',
 ['399 ; 400.','599 ; 601.','800.','999.','599 puis 600 : une nouvelle centaine.'],image_after=2)
add(4962,'Entraînement - Compter de cent en cent',
 'Sur ces bandes, on ajoute une centaine à chaque pas. Toutes les valeurs restent inférieures ou égales à mille.',
 ['Complète : 250 ; 350 ; … ; … ; … .','Pars de 125 et écris les quatre nombres suivants en ajoutant 100 à chaque fois.','Dans cette deuxième suite, quels chiffres restent les mêmes ?','Compte de 100 en 100, de 0 jusqu’à 1 000 compris.','Explique la différence entre ajouter une unité et ajouter une centaine.'],
 [('Continuer la première bande','Ajouter 100 à chaque pas.','Après 350, on trouve 450, puis 550 et 650. Les cinquante unités restantes ne changent pas.','450 ; 550 ; 650.'),
 ('Avancer depuis 125','Ajouter une plaque de cent à chaque étape.','125 devient 225, puis 325, puis 425 et enfin 525.','225 ; 325 ; 425 ; 525.'),
 ('Observer les rangs','Regarder les dizaines et les unités.','Tous ces nombres se terminent par 25. Le chiffre des dizaines reste 2 ; celui des unités reste 5.','Les dizaines et les unités restent les mêmes.'),
 ('Atteindre mille','Partir de zéro et ajouter cent à chaque fois.','On récite 0, 100, 200, 300, 400, 500, 600, 700, 800, 900 puis 1 000. Dix centaines donnent mille.','La suite se termine par 900 puis 1 000.'),
 ('Distinguer les deux pas','Nommer le matériel ajouté.','Ajouter une unité revient à ajouter un petit cube. Ajouter une centaine revient à ajouter une plaque de cent cubes. Ce ne sont pas les mêmes pas.','Une unité : un cube ; une centaine : cent cubes.')],
 'Compter de cent en cent ne signifie pas ajouter un au nombre écrit : une centaine vaut cent unités.',
 ['450 ; 550 ; 650.','225 ; 325 ; 425 ; 525.','Les chiffres 2 des dizaines et 5 des unités.','0 ; 100 ; 200 ; 300 ; 400 ; 500 ; 600 ; 700 ; 800 ; 900 ; 1 000.','On ajoute un cube ou une plaque de cent cubes.'],image_after=2)
add(4963,'Problème - Préparer le stock de cubes',
 'Le stock A contient 4 boîtes de 100 cubes, 2 boîtes de 10 et 7 cubes isolés. Le stock B contient 4 boîtes de 100, 7 boîtes de 10 et 2 cubes isolés.',
 ['Combien de cubes contient le stock A ?','Écris ce nombre en lettres.','Combien de cubes contient le stock B ?','Dans le nombre du stock A, quelle quantité le chiffre 2 représente-t-il ?','Prépare sur ton cahier le dessin d’un stock de trois-cent-deux cubes avec le moins de boîtes possible, en utilisant ces boîtes de 100 et de 10.'],
 [('Compter le stock A','Réunir centaines, dizaines et unités.','Les quatre grandes boîtes donnent 400 cubes ; les deux boîtes de dix donnent 20 cubes. Avec les 7 cubes isolés, on obtient 427 cubes.','Stock A : 427 cubes.'),
 ('Écrire le nom du nombre','Lire les centaines puis les deux derniers chiffres.','427 se lit quatre-cent, puis vingt-sept.','Quatre-cent-vingt-sept.'),
 ('Compter le stock B','Garder la valeur de chaque sorte de boîte.','Le stock B contient 400 cubes dans les grandes boîtes, 70 dans les boîtes de dix et 2 cubes isolés.','Stock B : 472 cubes.'),
 ('Expliquer le chiffre 2','Repérer sa place dans 427.','Le 2 occupe le rang des dizaines. Il représente deux boîtes de dix, soit 20 cubes.','Le chiffre 2 représente 20 unités.'),
 ('Construire le stock demandé','Utiliser les plus grandes boîtes avant les petites.','Trois-cent-deux demande 3 boîtes de 100 et 2 cubes isolés. Aucune boîte de dix n’est nécessaire. Trois boîtes de 100 donnent 300 cubes ; les deux cubes donnent les unités restantes.','3 boîtes de 100 et 2 cubes isolés : 302 cubes.')],
 '427 et 472 utilisent les mêmes chiffres, mais les dizaines et les unités n’ont pas la même place.',
 ['427 cubes.','Quatre-cent-vingt-sept.','472 cubes.','20 unités.','3 boîtes de 100 et 2 cubes : 302.'],image_after=3,extra=5)
add(4964,'Problème - Réunir dix centaines',
 'Chaque plaque contient 100 cubes. Observe les plaques rassemblées sur le dessin.',
 ['Combien de plaques vois-tu ?','Combien d’unités représentent-elles en tout ?','Écris le nombre total en lettres.','Si on remplace toutes les plaques par des barres de dix, combien de barres faut-il ?','Lina dit que les plaques ne représentent que 100 cubes parce qu’elle voit « dix ». Explique son erreur.'],
 [('Compter les plaques','Compter chaque rangée séparément.','Il y a cinq plaques sur la première rangée et cinq sur la deuxième.','On voit 10 plaques.'),
 ('Trouver la quantité totale','Une plaque vaut cent unités.','Les dix plaques représentent dix centaines. Dix centaines forment mille unités.','La collection représente 1 000 unités.'),
 ('Nommer le nombre','Relier l’écriture 1 000 au mot connu.','1 000 s’écrit mille en lettres. Mille ne prend pas de s.','Mille.'),
 ('Échanger les plaques','Une plaque de cent vaut dix barres de dix.','Chacune des dix plaques demande dix barres. On obtient dix groupes de dix barres, donc cent barres.','Il faut 100 barres de dix.'),
 ('Repérer ce que l’on compte','Distinguer dix plaques et dix cubes.','Lina a bien compté dix plaques, mais chaque plaque vaut cent cubes. Dix cubes feraient dix unités ; dix plaques font dix centaines.','Les dix plaques représentent 1 000 cubes, et non 100.')],
 'Toujours préciser l’unité de ce que l’on compte : une plaque et un cube ne valent pas la même quantité.',
 ['10 plaques.','1 000 unités.','Mille.','100 barres de dix.','Lina oublie que chaque plaque vaut 100 cubes.'],image_after=2)
add(4965,'Synthèse - Réparer une écriture qui oublie le zéro',
 'Noé doit écrire quatre-cent-cinq. Il écrit 45. Aide-le en utilisant le tableau des rangs et du matériel.',
 ['Quelle quantité le premier mot « quatre-cent » demande-t-il de préparer ?','Corrige le nombre écrit par Noé.','Explique la place du zéro dans le nombre correct.','Dessine le matériel qui représente le nombre correct.','Donne à Noé une courte méthode pour ne plus oublier une colonne vide.'],
 [('Repérer les centaines','Relire le début du nom du nombre.','Quatre-cent demande quatre centaines, soit quatre plaques de cent. Cela représente 400 unités.','Il faut préparer quatre centaines.'),
 ('Replacer les chiffres','Utiliser les colonnes centaines, dizaines et unités.','On place 4 dans les centaines, 0 dans les dizaines et 5 dans les unités. Dans 45, le 4 ne vaudrait que quatre dizaines.','Le nombre correct est 405.'),
 ('Comprendre le zéro','Nommer le rang qui ne contient rien.','On n’a aucune dizaine isolée. Le zéro garde cette colonne et permet au 4 de rester au rang des centaines.','Le zéro garde la place des dizaines.'),
 ('Représenter la quantité','Choisir chaque sorte de matériel.','On prépare quatre plaques de cent et cinq cubes isolés. On ne prend aucune barre de dix.','4 plaques et 5 cubes, sans barre de dix.'),
 ('Construire une méthode','Écrire les rangs avant les chiffres.','On prépare trois colonnes : centaines, dizaines, unités. On remplit chaque colonne et on écrit zéro s’il n’y a rien à cette place. On relit ensuite le nombre.','Préparer les colonnes, remplir les rangs vides avec zéro, puis relire.')],
 'Supprimer un zéro placé entre deux chiffres rapproche les chiffres et change leur valeur.',
 ['Quatre centaines, donc 400 unités.','405.','Aucune dizaine isolée.','4 plaques de cent et 5 cubes.','Préparer les colonnes, écrire les zéros nécessaires et relire.'],'hard',image_after=4)
write('exercices.txt','\n'.join(EX));write('exercices_retires.txt','')
