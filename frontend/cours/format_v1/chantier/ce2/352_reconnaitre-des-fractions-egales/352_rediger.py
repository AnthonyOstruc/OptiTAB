"""Rédaction initiale unique ; les fichiers finaux relus font ensuite foi."""
from pathlib import Path
D=Path(__file__).resolve().parent
def write(name,text):(D/name).write_text(text.strip()+'\n',encoding='utf-8')
write('cours_353.txt',r'''Titre: Reconnaître des fractions égales

<!-- optitab:1 -->
::: objectifs
- Lire une fraction avec des parts égales.
- Recouper ou regrouper des parts sans changer la quantité représentée.
- Reconnaître plusieurs écritures d’un même nombre.
- Vérifier l’unité utilisée dans les dessins.
:::

## I. Lire les parts d’une unité

Une bande entière représente notre unité. On la partage en trois parts égales et on en colorie deux : on a colorié $dfrac{2}{3}$ de la bande. Le nombre du bas, le **dénominateur**, indique en combien de parts égales l’unité est partagée. Le nombre du haut, le **numérateur**, indique combien de ces parts sont prises.

::: attention Des parts égales
Trois morceaux de tailles différentes ne sont pas trois tiers. On vérifie le partage avant de compter les morceaux.
:::

## II. Recouper sans changer la quantité

On garde deux bandes identiques. La première est coloriée aux deux tiers. On veut représenter la même quantité sur la seconde, partagée en sixièmes.

[IMAGE_1]

::: methode Couper chaque tiers en deux
Les trois tiers deviennent six petites parts égales. Les deux tiers coloriés deviennent quatre sixièmes coloriés. Le découpage change, mais la longueur coloriée reste la même.
:::

[IMAGE_2]

::: resultat Deux écritures d’un même nombre
$$
dfrac{2}{3}=dfrac{4}{6}
$$
Ces fractions sont égales. Elles représentent la même quantité de notre unité. On peut vérifier en superposant les bandes et en alignant leurs débuts.
:::

::: retenir
Des parts plus petites peuvent demander davantage de parts pour représenter la même quantité. Il faut lire ensemble le numérateur et le dénominateur.
:::

## III. Regrouper des parts

::: exemple Parcourir le chemin inverse
Sur une bande en sixièmes, quatre parts sont coloriées. Regrouper les parts deux par deux forme trois grands groupes égaux. Deux groupes sont coloriés : quatre sixièmes représentent donc aussi deux tiers.
:::

## IV. Reconnaître l’unité entière

Pour prendre toute une bande partagée en six parts égales, on prend les six parts.

[IMAGE_3]

::: resultat
$$
dfrac{6}{6}=1
$$
Le numérateur et le dénominateur sont ici égaux : toutes les parts de l’unité sont prises.
:::

## V. Retrouver la même graduation

Deux règles représentent la même unité de longueur. L’une est graduée en moitiés, l’autre en quarts. Une moitié et deux quarts se placent au même endroit.

[IMAGE_4]

::: retenir
Des fractions égales repèrent la même graduation lorsqu’on utilise la même unité : $dfrac{1}{2}=dfrac{2}{4}$.
:::

::: attention Même fraction, unités différentes
La moitié d’une grande bande et la moitié d’une petite bande portent toutes deux le nombre $dfrac{1}{2}$, mais les deux portions n’ont pas la même longueur. Pour comparer les longueurs coloriées, vérifier que les bandes entières représentent la même unité de même taille.
:::
''')
write('fiche_291.txt',r'''Titre: Reconnaître des fractions égales

<!-- optitab:1 -->
::: retenir Lire une fraction
Le dénominateur compte les parts égales de l’unité ; le numérateur compte les parts prises. Les parts doivent être égales.
:::

[IMAGE_1]

::: methode Vérifier une égalité
Utiliser des bandes de même taille. Recouper chaque part de la même façon, ou regrouper les petites parts en groupes égaux. La quantité coloriée doit rester la même : $dfrac{2}{3}=dfrac{4}{6}$.
:::

::: retenir
Toutes les parts prises donnent l’unité : $dfrac{6}{6}=1$. Sur deux règles de même unité, des fractions égales se placent à la même graduation.
:::

::: attention
Ne pas comparer seulement les numérateurs. Ne pas confondre l’égalité des nombres et la taille réelle de portions prises sur des bandes entières de tailles différentes.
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

ex(4779,'Découverte - Lire la même portion de deux bandes',
'Les deux bandes entières ont la même longueur. La première est partagée en deux parts égales ; la seconde en dix parts égales. Les portions bleues sont données.',
['Écrire la fraction coloriée de chaque bande en comptant les parts.', 'Expliquer comment le partage en dixièmes peut être obtenu à partir du partage en moitiés.', 'Les fractions coloriées sont-elles égales ? Justifier avec les bandes.'],[
('Lire les deux coloriages','Compter les parts prises et toutes les parts égales.',r'Première bande : une part coloriée sur deux, soit $dfrac{1}{2}$. Seconde bande : cinq parts coloriées sur dix, soit $dfrac{5}{10}$.',r'Les fractions sont $dfrac{1}{2}$ et $dfrac{5}{10}$.',r'$dfrac{1}{2}$ et $dfrac{5}{10}$.'),
('Recouper chaque moitié','Faire le même partage dans chacune des deux moitiés.', 'Chaque moitié peut être partagée en cinq petites parts égales. Les deux moitiés donnent alors 2 × 5 = 10 parts. La moitié coloriée contient cinq de ces parts.', 'Une moitié correspond à cinq dixièmes.', 'Couper chaque moitié en cinq parts égales.'),
('Comparer la quantité représentée','Aligner les débuts des deux bandes identiques.',r'Les portions bleues s’arrêtent au même endroit. Elles ont la même longueur pour la même unité. Donc $dfrac{1}{2}=dfrac{5}{10}$.'+'\n\n[IMAGE_2]',r'Les deux fractions sont égales.',r'$dfrac{1}{2}=dfrac{5}{10}$.')
], 'Cinq petites parts ne représentent pas forcément davantage qu’une grande part : il faut regarder leur taille.', 'easy')

ex(4780,'Entraînement - Plier puis colorier une moitié',
'On garde la même bande entière à chaque pliage. On la plie en deux, encore en deux, puis une troisième fois en deux. Les dessins montrent les partages obtenus après dépliage.',
['Expliquer pourquoi les pliages successifs donnent deux, puis quatre, puis huit parts égales.', 'Colorier une moitié de la bande en huitièmes et écrire la fraction correspondante.', 'Noé ne colorie que trois huitièmes. A-t-il colorié la moitié ? Justifier en comptant les parts nécessaires.'],[
('Suivre les plis','Chaque nouveau pli partage chaque part en deux.', 'Le premier pli donne deux parts égales. Le deuxième en donne 2 × 2 = 4. Le troisième en donne 4 × 2 = 8. On garde bien la même bande entière.', 'Le dernier partage comporte huit parts égales.', 'Deux, puis quatre, puis huit parts égales.'),
('Choisir la moitié des parts','Partager les huit parts en deux groupes égaux.',r'La moitié de huit parts est quatre parts : 2 × 4 = 8. Colorier quatre huitièmes donne une moitié, donc $dfrac{4}{8}=dfrac{1}{2}$.'+'\n\n[IMAGE_2]',r'Il faut colorier quatre parts sur huit.',r'$dfrac{4}{8}=dfrac{1}{2}$.'),
('Vérifier le coloriage proposé','Comparer le nombre de huitièmes au nombre attendu pour une moitié.', 'Une moitié demande quatre huitièmes. Noé n’en colorie que trois : il manque une part de cette taille. Son coloriage n’atteint donc pas la moitié.', 'Trois huitièmes ne représentent pas une moitié.', 'Non : il faut quatre huitièmes, pas trois.')
], 'Le nombre de plis n’est pas le nombre de parts après dépliage : chaque pli double les parts.')

ex(4781,'Entraînement - Compléter les numérateurs manquants',
r'Compléter les deux égalités avec les bandes identiques proposées : $dfrac{1}{4}=dfrac{?}{12}$ et $dfrac{2}{3}=dfrac{?}{9}$. Les bandes à compléter ne sont pas encore coloriées.',
['Combien de douzièmes correspondent à un quart ? Expliquer le découpage.', 'Combien de neuvièmes correspondent à deux tiers ? Expliquer le découpage.', 'Écrire les deux égalités complètes et vérifier que la quantité coloriée ne change pas.'],[
('Passer des quarts aux douzièmes','Partager chaque quart en trois parts égales.',r'Quatre quarts découpés chacun en trois donnent 4 × 3 = 12 petites parts. Le quart pris devient trois de ces parts. Le numérateur manquant est 3.',r'Un quart correspond à trois douzièmes.',r'$dfrac{1}{4}=dfrac{3}{12}$.'),
('Passer des tiers aux neuvièmes','Découper chaque tiers en trois parts égales.',r'Les trois tiers deviennent 3 × 3 = 9 parts. Les deux tiers pris deviennent 2 × 3 = 6 parts. Le numérateur manquant est 6.',r'Deux tiers correspondent à six neuvièmes.',r'$dfrac{2}{3}=dfrac{6}{9}$.'),
('Vérifier les deux représentations','Comparer les zones coloriées avec la même unité.',r'Les bandes de chaque paire ont le même début, la même longueur entière et la même longueur coloriée. On obtient $dfrac{1}{4}=dfrac{3}{12}$ et $dfrac{2}{3}=dfrac{6}{9}$.'+'\n\n[IMAGE_2]',r'Les deux égalités sont vérifiées.',r'Numérateurs : 3 puis 6 ; les quantités restent les mêmes.')
], 'Recouper toutes les parts change aussi le nombre de parts prises : on ne garde pas automatiquement le même numérateur.')

ex(4782,'Entraînement - Retrouver toutes les moitiés',
r'Les bandes entières sont identiques. On donne une bande de référence coloriée à $dfrac{1}{2}$, puis les fractions $dfrac{2}{4}$, $dfrac{2}{6}$, $dfrac{3}{6}$, $dfrac{4}{8}$ et $dfrac{5}{12}$.',
['Relever toutes les fractions de la liste qui représentent une moitié.', 'Expliquer pourquoi les autres fractions de la liste ne représentent pas une moitié, en comptant les parts qu’il faudrait.', 'Proposer une autre écriture de la moitié qui ne figure pas dans la liste, avec un dénominateur au plus égal à douze.'],[
('Comparer à la référence','Chercher la moitié du nombre de parts de chaque bande.',r'La moitié de quatre parts est deux ; la moitié de six est trois ; la moitié de huit est quatre. On retient donc $dfrac{2}{4}$, $dfrac{3}{6}$ et $dfrac{4}{8}$.'+'\n\n[IMAGE_2]',r'Trois fractions de la liste représentent la moitié.',r'$dfrac{2}{4}$, $dfrac{3}{6}$ et $dfrac{4}{8}$.'),
('Expliquer les deux refus','Compter les parts nécessaires pour atteindre une moitié.',r'En sixièmes, il faut trois parts pour une moitié : deux ne suffisent pas. En douzièmes, il faut six parts : cinq ne suffisent pas. Donc $dfrac{2}{6}$ et $dfrac{5}{12}$ ne conviennent pas.',r'Les deux autres fractions ne sont pas des moitiés.',r'Il faudrait 3 sixièmes et 6 douzièmes.'),
('Construire une autre écriture','Partager l’unité en douze parts égales.',r'Six parts sur douze forment une moitié, car 2 × 6 = 12. Une réponse possible est $dfrac{6}{12}=dfrac{1}{2}$.',r'Par exemple : six douzièmes.',r'$dfrac{6}{12}$ convient.')
], 'Une liste peut contenir plusieurs réponses justes : il faut vérifier chaque fraction, sans s’arrêter à la première.')

ex(4783,'Entraînement - Recouper aussi les parts restées blanches',
r'Une bande est coloriée aux $dfrac{2}{5}$. On représente la même bande avec dix parts égales, sans changer la longueur coloriée.',
['Combien de dixièmes faut-il colorier ? Expliquer comment chaque cinquième est recoupé.', 'Compter les parts restées blanches en cinquièmes, puis en dixièmes. Ces deux fractions sont-elles égales ?', 'Expliquer pourquoi garder seulement deux parts coloriées sur le nouveau partage ne conserve pas la quantité de départ.'],[
('Recouper chaque cinquième','Partager chaque part en deux.',r'Les cinq cinquièmes deviennent 5 × 2 = 10 petites parts. Les deux parts coloriées deviennent 2 × 2 = 4 petites parts. Donc $dfrac{2}{5}=dfrac{4}{10}$.'+'\n\n[IMAGE_2]',r'Il faut colorier quatre dixièmes.',r'$dfrac{2}{5}=dfrac{4}{10}$.'),
('Lire la partie blanche','Compter ce qui n’est pas colorié dans chaque partage.',r'Sur cinq parts, trois restent blanches. Sur dix parts, six restent blanches. Chaque cinquième blanc est lui aussi coupé en deux. Donc $dfrac{3}{5}=dfrac{6}{10}$.',r'Les deux fractions blanches sont égales.',r'$dfrac{3}{5}=dfrac{6}{10}$.'),
('Contrôler la taille des parts','Le nouveau numérateur compte des parts plus petites.',r'Deux dixièmes ne recouvrent que deux des quatre petites parts nécessaires. Il en faut quatre pour garder les deux cinquièmes de départ. Recouper change la taille et le nombre des parts prises.',r'Il faut changer le nombre de parts coloriées en même temps que le partage.',r'Garder deux parts sur dix ne conserve pas les deux cinquièmes.')
], 'Le nouveau partage concerne toute la bande, y compris les parts blanches.')

ex(4784,'Entraînement - Regrouper des petites parts égales',
r'Une bande comporte douze parts égales dont huit sont coloriées : $dfrac{8}{12}$. Les deux autres bandes ont la même longueur entière, mais des partages différents.',
['Regrouper les douzièmes par quatre. Combien de grands groupes obtient-on et combien sont coloriés ?', 'Écrire la fraction coloriée avec ce nouveau partage en trois groupes.', 'Regrouper maintenant les douzièmes par deux et écrire encore la même quantité avec six parts égales.'],[
('Former de grands groupes égaux','Faire des groupes de quatre parts sur toute la bande.', 'Douze parts forment trois groupes de quatre, car 3 × 4 = 12. Les huit parts coloriées forment deux groupes de quatre, car 2 × 4 = 8.', 'Trois groupes en tout, dont deux coloriés.', 'Trois groupes égaux ; deux sont coloriés.'),
('Lire des tiers','Compter les groupes entiers, pas les petites parts de départ.',r'Les trois grands groupes sont les trois tiers de la même unité. Deux sont coloriés : $dfrac{8}{12}=dfrac{2}{3}$.',r'La quantité coloriée représente deux tiers.',r'$dfrac{8}{12}=dfrac{2}{3}$.'),
('Former des groupes de deux','Recommencer avec des groupes plus petits.',r'Douze parts forment six groupes de deux : 6 × 2 = 12. Huit parts coloriées forment quatre groupes de deux : 4 × 2 = 8. Donc $dfrac{8}{12}=dfrac{4}{6}$. Les trois bandes gardent la même longueur coloriée.'+'\n\n[IMAGE_2]',r'Huit douzièmes, deux tiers et quatre sixièmes représentent la même quantité.',r'$dfrac{8}{12}=dfrac{2}{3}=dfrac{4}{6}$.')
], 'Un regroupement doit former des groupes égaux sur toute la bande, pas seulement sur la partie coloriée.')

ex(4785,'Problème - Distinguer fraction et taille réelle',
'Les deux bandes entières n’ont pas la même longueur : A est plus longue que B. Chacune est partagée en deux parts égales, et une part est coloriée. Noé dit : « Les deux portions coloriées ont forcément la même longueur. »',
['Écrire la fraction coloriée de chaque bande.', 'La phrase de Noé est-elle vraie ? Expliquer ce que montre le dessin.', 'Que faudrait-il vérifier sur les bandes entières pour que deux moitiés représentent aussi la même longueur ?'],[
('Lire une proportion de chaque bande','Compter les parts à l’intérieur de chaque unité choisie.',r'Dans A comme dans B, une part sur deux est coloriée. Chacune représente donc $dfrac{1}{2}$ de sa bande entière.',r'Les deux fractions sont des moitiés.',r'$dfrac{1}{2}$ de A et $dfrac{1}{2}$ de B.'),
('Comparer les longueurs réelles','Regarder la taille des bandes entières.', 'La bande A est plus longue. Sa moitié est aussi plus longue que la moitié de B. La phrase de Noé est fausse : le même nombre fractionnaire ne garantit pas la même longueur si les unités de départ sont différentes.\n\n[IMAGE_2]', 'Les portions coloriées n’ont pas la même longueur.', 'Non : la moitié de A est plus longue que celle de B.'),
('Préciser l’unité','Utiliser des bandes entières identiques pour comparer les portions.', 'Il faudrait que les bandes entières aient la même longueur et que chaque partage soit en deux parts égales. Dans ce cas, leurs moitiés auraient la même longueur.', 'Même fraction et mêmes unités de longueur donnent des portions de même longueur.', 'Vérifier que les bandes entières sont de même longueur.')
], 'Les nombres fractionnaires peuvent être égaux alors que les portions physiques prises sur des unités différentes ne sont pas de même taille.')

ex(4786,'Problème - Écrire l’unité avec plusieurs partages',
'Les trois bandes entières sont identiques. Elles sont partagées en cinq, neuf et douze parts égales. Dans chaque bande, toutes les parts sont coloriées.',
['Écrire la fraction coloriée de chaque bande.', 'Quel nombre chaque fraction représente-t-elle ? Justifier avec les parts prises.', 'Écrire aussi toute une bande partagée en huit parts égales. Quelle règle retrouve-t-on pour écrire l’unité ?'],[
('Lire toutes les parts','Le numérateur compte ici toutes les parts du dénominateur.',r'On prend cinq parts sur cinq, neuf sur neuf et douze sur douze : $dfrac{5}{5}$, $dfrac{9}{9}$ et $dfrac{12}{12}$.',r'Les fractions sont cinq cinquièmes, neuf neuvièmes et douze douzièmes.',r'$dfrac{5}{5}$, $dfrac{9}{9}$ et $dfrac{12}{12}$.'),
('Retrouver l’unité','Toutes les parts réunies redonnent la bande entière.',r'Chaque coloriage recouvre une unité entière. Donc $dfrac{5}{5}=1$, $dfrac{9}{9}=1$ et $dfrac{12}{12}=1$.'+'\n\n[IMAGE_2]',r'Ces trois fractions sont égales à 1.',r'$dfrac{5}{5}=dfrac{9}{9}=dfrac{12}{12}=1$.'),
('Changer encore de partage','Prendre toutes les parts, quelle que soit leur taille.',r'En huitièmes, toute la bande s’écrit $dfrac{8}{8}=1$. Pour représenter l’unité entière, le nombre de parts prises est égal au nombre de parts du partage.',r'Le numérateur et le dénominateur sont égaux pour l’unité entière.',r'$dfrac{8}{8}=1$.')
], 'Le nombre de morceaux peut changer sans que la bande entière change de taille.')

ex(4787,'Synthèse - Vérifier deux fractions sur une graduation',
r'Les deux règles graduées représentent la même unité de longueur, de 0 à 1. La première est en quarts, la seconde en huitièmes. Noé affirme que $dfrac{6}{8}$ est plus grand que $dfrac{3}{4}$ parce que 6 est plus grand que 3.',
[r'Placer A à $dfrac{3}{4}$ sur la première règle et B à $dfrac{6}{8}$ sur la seconde.', 'Les points repèrent-ils la même longueur depuis 0 ? En déduire si Noé a raison.', 'Expliquer l’égalité en recoupant les quarts en deux parts égales, sans comparer les numérateurs seuls.'],[
('Placer les deux points','Compter les intervalles depuis le même départ 0.', 'Pour A, parcourir trois quarts d’unité. Pour B, parcourir six huitièmes d’unité. Les deux règles utilisent exactement la même unité.\n\n[IMAGE_2]', 'A et B sont alignés sur la même position.', 'Troisième quart et sixième huitième : même position.'),
('Interpréter les positions','La même position depuis 0 correspond au même nombre.',r'Les points sont à la même distance de 0 pour la même unité. Donc $dfrac{3}{4}=dfrac{6}{8}$. Noé a tort : aucune de ces fractions n’est plus grande que l’autre.',r'Les deux fractions sont égales.',r'$dfrac{3}{4}=dfrac{6}{8}$ ; Noé a tort.'),
('Expliquer le nouveau partage','Recompter les petites parts sans changer la longueur.', 'Chaque quart devient deux huitièmes. Les quatre quarts donnent 4 × 2 = 8 huitièmes ; les trois quarts parcourus donnent 3 × 2 = 6 huitièmes. La longueur ne change pas, seul le partage change.',r'Trois grandes parts et six petites parts repèrent ici le même nombre.', 'Trois quarts deviennent six huitièmes du même intervalle unité.')
], 'On ne peut pas décider avec les seuls numérateurs quand les parts n’ont pas la même taille.', 'hard')

write('exercices.txt','\n'.join(EX));write('exercices_retires.txt','')
print('352 : un cours, une fiche, neuf exercices et 27 questions rédigés.')
