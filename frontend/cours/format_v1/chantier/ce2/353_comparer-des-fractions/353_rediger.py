"""Rédaction initiale unique ; les fichiers finaux relus font ensuite foi."""
from pathlib import Path
D=Path(__file__).resolve().parent
def write(name,t):(D/name).write_text(t.strip()+'\n',encoding='utf-8')
write('cours_354.txt',r'''Titre: Comparer des fractions

<!-- optitab:1 -->
::: objectifs
- Comparer des fractions avec des parts de même taille.
- Comparer un même nombre de parts de tailles différentes.
- Recouper des parts pour utiliser un dénominateur commun simple.
- Ranger des fractions et vérifier le résultat sur un dessin ou une graduation.
:::

## I. Garder la même unité

Pour comparer des quantités représentées par des bandes, on choisit des bandes entières de même longueur. Les parts d’une même bande doivent être égales.

On colorie deux septièmes d’une bande et cinq septièmes d’une bande identique. Quelle portion est la plus longue ?

[IMAGE_1]

::: methode Même dénominateur
Les septièmes ont la même taille. Cinq de ces parts représentent plus que deux. Donc $\dfrac{2}{7}<\dfrac{5}{7}$. À dénominateur égal, on compare les nombres de parts prises, c’est-à-dire les numérateurs.
:::

[IMAGE_2]

::: retenir Lire le signe
$<$ se lit « est plus petit que » ; $>$ se lit « est plus grand que ». Le côté ouvert du signe est tourné vers le plus grand nombre. $=$ indique deux écritures du même nombre.
:::

## II. Même numérateur, parts différentes

On compare trois cinquièmes et trois dixièmes de la même unité.

::: methode Regarder la taille d’une part
Une unité partagée en dix donne des parts plus petites qu’une unité identique partagée en cinq. Prendre trois dixièmes donne donc moins que prendre trois cinquièmes : $\dfrac{3}{10}<\dfrac{3}{5}$.
:::

[IMAGE_3]

::: attention Ne pas inverser le raisonnement
Le nombre 10 ne signifie pas que les dixièmes sont plus grands. Il indique davantage de parts dans la même unité : chaque part est plus petite.
:::

## III. Fabriquer des parts de même taille

On veut comparer $\dfrac{1}{3}$ et $\dfrac{5}{6}$. Les tiers et les sixièmes n’ont pas la même taille.

::: methode Recouper les tiers
Chaque tiers peut être partagé en deux sixièmes. Ainsi $\dfrac{1}{3}=\dfrac{2}{6}$. On compare ensuite deux sixièmes et cinq sixièmes : $\dfrac{2}{6}<\dfrac{5}{6}$. Donc $\dfrac{1}{3}<\dfrac{5}{6}$.
:::

[IMAGE_4]

::: retenir
Lorsque l’un des dénominateurs permet un partage plus fin de l’autre, on peut recouper les parts. On garde la quantité prise, on la réécrit avec les nouvelles parts, puis on compare.
:::

## IV. Lire et ranger sur une graduation

Une règle graduée utilise la même unité entre 0 et 1. Un point plus à droite représente un nombre plus grand.

[IMAGE_5]

::: exemple Vérifier l’ordre
Deux septièmes se placent avant cinq septièmes en partant de 0. Cela confirme $\dfrac{2}{7}<\dfrac{5}{7}$. Pour ranger plusieurs fractions, on peut les placer sur la même règle ou les écrire avec des parts de même taille.
:::

::: attention Une égalité reste possible
Deux fractions peuvent avoir des écritures différentes et être égales. Si leurs points se superposent ou si leurs portions coïncident pour la même unité, on écrit $=$.
:::

::: retenir Choisir sa méthode
Même dénominateur : comparer les parts prises. Même numérateur : comparer la taille des parts. Sinon, recouper lorsque le partage le permet. Toujours vérifier avec le sens des fractions, pas avec un seul nombre isolé.
:::
''')
write('fiche_292.txt',r'''Titre: Comparer des fractions

<!-- optitab:1 -->
::: methode Choisir une comparaison
Même dénominateur : les parts ont la même taille, on compare les numérateurs. Même numérateur : on regarde la taille des parts ; des parts plus petites donnent une quantité plus petite si l’on en prend le même nombre.
:::

[IMAGE_1]

::: methode Recouper si nécessaire
Un tiers devient deux sixièmes : $\dfrac{1}{3}=\dfrac{2}{6}$. On peut alors comparer avec une autre fraction en sixièmes. Le coloriage ou la longueur représentée ne doit pas changer.
:::

::: retenir Lire et vérifier
$<$ : plus petit ; $>$ : plus grand ; $=$ : égal. Sur une graduation de même unité, les nombres augmentent vers la droite. Des fractions égales se placent au même endroit.
:::

::: attention
Ne pas comparer les seuls numérateurs lorsque les parts n’ont pas la même taille. Un grand dénominateur indique davantage de petites parts dans la même unité.
:::
''')
EX=[]
def ex(i,title,statement,questions,steps,error,difficulty='medium'):
 t=f'=== {title}\nId: {i}\nDifficulté: {difficulty}\n\nÉnoncé:\n<!-- optitab:1 -->\n{statement}\n\n[IMAGE_1]\n\n'
 t+='\n'.join(f'{j}. {q}' for j,q in enumerate(questions,1))+'\n\nÉtapes:\n<!-- optitab:1 -->\n'
 for j,(heading,method,reason,result,short) in enumerate(steps,1):
  t+=f'\n## Question {j} : {heading}\n\n::: methode\n{method}\n:::\n\n::: etape Raisonnement\n{reason}\n:::\n\n::: resultat\n{result}\n:::\n'
 t+=f'\n::: attention Erreur fréquente\n{error}\n:::\n\nSolution:\n<!-- optitab:1 -->\n'
 t+='\n'.join(f'{j}. {s[4]}' for j,s in enumerate(steps,1))+'\n\n===\n';EX.append(t)

ex(4788,'Découverte - Prendre trois parts de tailles différentes',
r'Les deux bandes entières sont identiques. On colorie $\dfrac{3}{8}$ de la première et $\dfrac{3}{4}$ de la seconde.',
['Sur ces bandes, un huitième est-il plus petit ou plus grand qu’un quart ? Justifier.', 'Comparer les deux fractions coloriées avec le signe adapté.', 'Vérifier en représentant les trois quarts avec des huitièmes.'],[
('Comparer une seule part','Regarder le partage de la même unité.', 'Huit parts égales dans une unité donnent des parts plus petites que quatre parts dans cette même unité. Un huitième est donc plus petit qu’un quart.', 'Un huitième est plus petit qu’un quart.', r'$\dfrac{1}{8}<\dfrac{1}{4}$.'),
('Comparer trois parts','On prend trois parts dans chaque cas, mais leurs tailles diffèrent.',r'Trois petits huitièmes recouvrent moins de longueur que trois grands quarts. Donc $\dfrac{3}{8}<\dfrac{3}{4}$.',r'Trois huitièmes sont plus petits que trois quarts.',r'$\dfrac{3}{8}<\dfrac{3}{4}$.'),
('Utiliser des parts identiques','Couper chaque quart en deux huitièmes.',r'Les trois quarts donnent 3 × 2 = 6 huitièmes : $\dfrac{3}{4}=\dfrac{6}{8}$. Trois huitièmes sont moins que six huitièmes, ce qui confirme la comparaison.'+'\n\n[IMAGE_2]',r'La comparaison est vérifiée avec des huitièmes.',r'$\dfrac{3}{8}<\dfrac{6}{8}=\dfrac{3}{4}$.')
], 'Le même numérateur ne suffit pas à rendre les fractions égales : il faut aussi regarder la taille des parts.', 'easy')

ex(4789,'Entraînement - Comparer puis intercaler des parts identiques',
r'Comparer $\dfrac{5}{12}$ et $\dfrac{8}{12}$, puis $\dfrac{7}{10}$ et $\dfrac{3}{10}$. Dans chaque paire, les bandes représentent la même unité.',
['Comparer les deux fractions en douzièmes et expliquer le rôle du dénominateur commun.', 'Comparer les deux fractions en dixièmes.', 'Proposer une fraction en douzièmes strictement comprise entre les deux premières et vérifier son placement.'],[
('Comparer des douzièmes','Les parts ont toutes la même taille.',r'Cinq douzièmes représentent moins que huit douzièmes. Donc $\dfrac{5}{12}<\dfrac{8}{12}$. Le dénominateur commun garantit que l’on compte des parts de même taille.',r'Cinq douzièmes sont plus petits que huit douzièmes.',r'$\dfrac{5}{12}<\dfrac{8}{12}$.'),
('Comparer des dixièmes','Comparer les nombres de parts prises.',r'Sept dixièmes représentent plus que trois dixièmes : $\dfrac{7}{10}>\dfrac{3}{10}$.'+'\n\n[IMAGE_2]',r'Sept dixièmes sont plus grands que trois dixièmes.',r'$\dfrac{7}{10}>\dfrac{3}{10}$.'),
('Placer une fraction entre les deux','Garder le partage en douzièmes.',r'Six est strictement entre cinq et huit. Une réponse possible est $\dfrac{6}{12}$, avec $\dfrac{5}{12}<\dfrac{6}{12}<\dfrac{8}{12}$. Sept douzièmes conviennent aussi.',r'Par exemple : six douzièmes.',r'$\dfrac{6}{12}$ ou $\dfrac{7}{12}$.')
], 'Le signe doit suivre la comparaison des fractions, même si la plus grande est écrite en premier.')

ex(4790,'Entraînement - Comparer le même nombre de parts',
r'On compare $\dfrac{2}{3}$ et $\dfrac{2}{9}$, puis $\dfrac{5}{8}$ et $\dfrac{5}{12}$. Les unités représentées par les bandes sont identiques.',
['Comparer deux tiers et deux neuvièmes en regardant d’abord une seule part.', 'Comparer cinq huitièmes et cinq douzièmes avec la même méthode.', 'Vérifier la première comparaison en écrivant les deux tiers avec des neuvièmes.'],[
('Comparer les parts de l’unité','Trois parts et neuf parts ne donnent pas la même taille de morceau.',r'Un tiers est plus grand qu’un neuvième de la même unité. En prenant deux parts dans chaque cas, les deux tiers sont donc plus grands : $\dfrac{2}{3}>\dfrac{2}{9}$.',r'Deux tiers sont plus grands que deux neuvièmes.',r'$\dfrac{2}{3}>\dfrac{2}{9}$.'),
('Comparer cinq parts','Garder cinq parts mais regarder leur taille.',r'Une unité partagée en douze donne des parts plus petites qu’en huit. Cinq douzièmes sont donc moins que cinq huitièmes : $\dfrac{5}{8}>\dfrac{5}{12}$.',r'Cinq huitièmes sont plus grands que cinq douzièmes.',r'$\dfrac{5}{8}>\dfrac{5}{12}$.'),
('Recompter en neuvièmes','Couper chaque tiers en trois parts égales.',r'Deux tiers donnent 2 × 3 = 6 neuvièmes : $\dfrac{2}{3}=\dfrac{6}{9}$. Six neuvièmes sont plus grands que deux neuvièmes.'+'\n\n[IMAGE_2]',r'La première comparaison est confirmée.',r'$\dfrac{6}{9}>\dfrac{2}{9}$.')
], 'À numérateur égal, le plus grand dénominateur ne donne pas la plus grande fraction : les parts sont plus petites.')

ex(4791,'Entraînement - Recompter les cinquièmes en dixièmes',
r'On veut comparer $\dfrac{2}{5}$ et $\dfrac{5}{10}$ sur des bandes représentant la même unité.',
['Expliquer comment obtenir des dixièmes à partir des cinquièmes.', 'Réécrire deux cinquièmes en dixièmes, puis comparer les deux fractions.', 'Vérifier sur les bandes quelle quantité atteint une moitié de l’unité.'],[
('Choisir un partage commun','Couper chaque cinquième en deux.', 'Les cinq parts deviennent 5 × 2 = 10 petites parts égales. Chaque cinquième correspond à deux dixièmes.', 'On utilise des dixièmes pour les deux fractions.', 'Partager chaque cinquième en deux.'),
('Comparer les nouvelles parts','Recompter aussi les parts prises.',r'Deux cinquièmes deviennent 2 × 2 = 4 dixièmes : $\dfrac{2}{5}=\dfrac{4}{10}$. Comme quatre dixièmes sont moins que cinq dixièmes, $\dfrac{2}{5}<\dfrac{5}{10}$.'+'\n\n[IMAGE_2]',r'Deux cinquièmes sont plus petits que cinq dixièmes.',r'$\dfrac{2}{5}=\dfrac{4}{10}<\dfrac{5}{10}$.'),
('Contrôler avec une moitié','La moitié de dix parts est cinq parts.',r'$\dfrac{5}{10}$ représente une moitié, car 2 × 5 = 10. La bande coloriée en quatre dixièmes s’arrête avant cette moitié.',r'Les cinq dixièmes atteignent la moitié ; les deux cinquièmes restent en dessous.',r'$\dfrac{5}{10}=\dfrac{1}{2}$.')
], 'Changer de partage sans recompter le numérateur modifierait la quantité coloriée.')

ex(4792,'Entraînement - Placer une fraction entre deux autres',
r'On veut situer $\dfrac{7}{12}$ par rapport à $\dfrac{1}{2}$ et à $\dfrac{2}{3}$. La règle graduée représente la même unité, partagée en douzièmes.',
[r'Écrire $\dfrac{1}{2}$ et $\dfrac{2}{3}$ avec des douzièmes.', 'Ranger les trois fractions dans l’ordre croissant.', 'Vérifier sur la graduation que sept douzièmes se trouvent strictement entre les deux autres fractions.'],[
('Choisir les mêmes parts','Partager chaque moitié en six et chaque tiers en quatre.',r'Une moitié donne six douzièmes : $\dfrac{1}{2}=\dfrac{6}{12}$. Deux tiers donnent 2 × 4 = 8 douzièmes : $\dfrac{2}{3}=\dfrac{8}{12}$.',r'Les repères sont six et huit douzièmes.',r'$\dfrac{1}{2}=\dfrac{6}{12}$ ; $\dfrac{2}{3}=\dfrac{8}{12}$.'),
('Ranger les trois quantités','Comparer six, sept et huit parts de même taille.',r'On a $\dfrac{6}{12}<\dfrac{7}{12}<\dfrac{8}{12}$. En reprenant les écritures de départ : $\dfrac{1}{2}<\dfrac{7}{12}<\dfrac{2}{3}$.',r'Sept douzièmes sont entre une moitié et deux tiers.',r'$\dfrac{1}{2}<\dfrac{7}{12}<\dfrac{2}{3}$.'),
('Contrôler les positions','Compter les intervalles depuis zéro.', 'Les trois positions sont la sixième, la septième et la huitième graduation en douzièmes. Le point de sept douzièmes est après celui de la moitié et avant celui de deux tiers.\n\n[IMAGE_2]',r'L’encadrement est confirmé par la graduation.',r'Positions 6, 7 et 8 sur le partage en douzièmes.')
], 'On ne peut pas ranger ces fractions en regardant seulement leurs numérateurs : il faut des parts de même taille.')

ex(4793,'Entraînement - Ranger les quarts dans les deux sens',
r'On donne les fractions $\dfrac{1}{4}$, $\dfrac{3}{4}$, $\dfrac{2}{4}$ et $\dfrac{4}{4}$. La règle représente une unité entre 0 et 1.',
['Placer les quatre fractions sur la règle et repérer celle qui représente l’unité entière.', 'Écrire les fractions dans l’ordre croissant.', 'Écrire l’ordre décroissant et expliquer ce qui change dans le sens de lecture.'],[
('Repérer les positions','Compter des intervalles de même taille depuis zéro.',r'Un quart se place à la première graduation, deux quarts à la deuxième, trois quarts à la troisième, quatre quarts à la quatrième. Toutes les parts sont alors prises : $\dfrac{4}{4}=1$.'+'\n\n[IMAGE_2]',r'Les quatre quarts représentent l’unité entière.',r'Positions 1, 2, 3, 4 ; $\dfrac{4}{4}=1$.'),
('Ranger du plus petit au plus grand','Lire les points de gauche à droite.',r'Les parts ont la même taille ; le nombre de parts augmente : $\dfrac{1}{4}<\dfrac{2}{4}<\dfrac{3}{4}<\dfrac{4}{4}$.',r'L’ordre croissant suit la lecture vers la droite.',r'$\dfrac{1}{4}<\dfrac{2}{4}<\dfrac{3}{4}<\dfrac{4}{4}$.'),
('Ranger du plus grand au plus petit','Parcourir les mêmes points dans l’autre sens.',r'On part de l’unité et on revient vers zéro : $\dfrac{4}{4}>\dfrac{3}{4}>\dfrac{2}{4}>\dfrac{1}{4}$. Les fractions ne changent pas ; seul l’ordre de lecture change.',r'L’ordre décroissant se lit de droite à gauche.',r'$\dfrac{4}{4}>\dfrac{3}{4}>\dfrac{2}{4}>\dfrac{1}{4}$.')
], 'L’ordre de la liste donnée n’est pas forcément l’ordre des nombres sur la graduation.')

ex(4794,'Problème - Reconnaître une égalité entre deux parts de gâteau',
r'Lina mange $\dfrac{2}{6}$ d’un gâteau. Sami mange $\dfrac{1}{3}$ d’un autre gâteau identique. On cherche qui en mange le plus.',
['Représenter le tiers de Sami avec des sixièmes.', 'Comparer les quantités mangées et répondre à la question de l’histoire.', 'Noé dit que Lina mange plus parce qu’elle prend deux morceaux et Sami un seul. Expliquer son erreur.'],[
('Changer la taille des parts','Couper chaque tiers en deux sixièmes.',r'Un tiers devient deux sixièmes : $\dfrac{1}{3}=\dfrac{2}{6}$. Les gâteaux entiers ont la même taille.',r'La part de Sami représente deux sixièmes.',r'$\dfrac{1}{3}=\dfrac{2}{6}$.'),
('Comparer avec le bon signe','Vérifier si les portions coïncident.',r'Lina mange deux sixièmes, et Sami mange aussi deux sixièmes d’un gâteau identique. Donc $\dfrac{2}{6}=\dfrac{1}{3}$.'+'\n\n[IMAGE_2]', 'Ils mangent la même quantité de gâteau.',r'Égalité : personne n’en mange plus.'),
('Regarder la taille des morceaux','Un tiers n’a pas la même taille qu’un sixième.', 'Les deux morceaux de Lina sont des sixièmes ; le morceau de Sami est un tiers, donc un morceau deux fois plus grand. Compter les morceaux sans regarder leur taille conduit à la mauvaise conclusion.', 'Noé oublie que les morceaux n’ont pas la même taille.', 'Deux sixièmes et un tiers donnent la même quantité.')
], 'Une comparaison peut donner une égalité même lorsque les numérateurs et les dénominateurs sont différents.')

ex(4795,'Problème - Comparer le colorié puis le blanc',
r'Deux bandes entières sont identiques. La première est coloriée aux $\dfrac{3}{5}$ ; la seconde aux $\dfrac{7}{10}$.',
['Réécrire le premier coloriage avec des dixièmes.', 'Quelle bande est la plus coloriée ? Justifier avec des parts de même taille.', 'Quelle bande garde la plus grande partie blanche ? Compter les parts blanches en dixièmes et comparer.'],[
('Recouper la première bande','Chaque cinquième devient deux dixièmes.',r'Trois cinquièmes deviennent 3 × 2 = 6 dixièmes. Donc $\dfrac{3}{5}=\dfrac{6}{10}$.',r'Le premier coloriage représente six dixièmes.',r'$\dfrac{3}{5}=\dfrac{6}{10}$.'),
('Comparer les coloriages','Comparer six et sept parts de même taille.',r'Six dixièmes sont moins que sept dixièmes : $\dfrac{3}{5}<\dfrac{7}{10}$. La seconde bande est la plus coloriée.'+'\n\n[IMAGE_2]', 'La seconde bande est la plus coloriée.',r'$\dfrac{6}{10}<\dfrac{7}{10}$.'),
('Comparer les parties blanches','Compter les parts non coloriées sur les mêmes unités.',r'La première bande garde quatre dixièmes blancs ; la seconde en garde trois. Donc $\dfrac{4}{10}>\dfrac{3}{10}$. La première garde davantage de blanc, ce qui est cohérent avec son plus petit coloriage.', 'La première bande garde la plus grande partie blanche.',r'$\dfrac{4}{10}>\dfrac{3}{10}$.')
], 'La bande la plus coloriée n’est pas celle qui garde le plus de blanc.')

ex(4796,'Synthèse - Corriger un raisonnement sur les dénominateurs',
r'Noé affirme que quatre douzièmes sont plus grands que quatre sixièmes, parce que 12 est plus grand que 6. Les bandes représentent la même unité.',
['Expliquer ce que les nombres 12 et 6 disent de la taille d’une part.', 'Réécrire quatre sixièmes avec des douzièmes.', 'Comparer les fractions et rédiger une correction complète du raisonnement de Noé.'],[
('Lire les dénominateurs','Plus de parts dans la même unité signifie des parts plus petites.', 'Un douzième est plus petit qu’un sixième. Prendre quatre de ces petites parts ne donne donc pas davantage que prendre quatre sixièmes.', 'Noé confond le nombre de parts et leur taille.', 'Les douzièmes sont plus petits que les sixièmes.'),
('Vérifier par un nouveau partage','Couper chaque sixième en deux.',r'Quatre sixièmes donnent 4 × 2 = 8 douzièmes : $\dfrac{4}{6}=\dfrac{8}{12}$.',r'Quatre sixièmes représentent huit douzièmes.',r'$\dfrac{4}{6}=\dfrac{8}{12}$.'),
('Rédiger la comparaison juste','Comparer les parts identiques puis expliquer les deux lectures.',r'Quatre douzièmes sont moins que huit douzièmes. Donc $\dfrac{4}{12}<\dfrac{4}{6}$. On le voit aussi parce que l’on prend quatre parts dans chaque cas et que les douzièmes sont plus petits que les sixièmes.'+'\n\n[IMAGE_2]',r'Noé a tort : quatre douzièmes sont plus petits que quatre sixièmes.',r'$\dfrac{4}{12}<\dfrac{8}{12}=\dfrac{4}{6}$.')
], 'Un grand dénominateur ne donne pas automatiquement une grande fraction ; il indique d’abord la taille des parts.', 'hard')

write('exercices.txt','\n'.join(EX));write('exercices_retires.txt','')
print('353 : un cours, une fiche, neuf exercices et 27 questions rédigés.')
