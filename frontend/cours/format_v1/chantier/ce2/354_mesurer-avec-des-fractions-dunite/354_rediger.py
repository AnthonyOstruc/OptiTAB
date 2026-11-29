"""Rédaction initiale unique ; ne pas relancer après la relecture."""
from pathlib import Path
D=Path(__file__).resolve().parent
def write(n,t):(D/n).write_text(t.strip()+'\n',encoding='utf-8')
write('cours_355.txt',r'''Titre: Mesurer avec des fractions d’unité

<!-- optitab:1 -->
::: objectifs
- Fabriquer une règle en quarts ou en dixièmes d’une unité.
- Mesurer une longueur quand les unités entières ne suffisent pas.
- Tracer une longueur donnée en utilisant des fractions égales.
- Encadrer une longueur qui ne s’arrête pas sur une graduation.
:::

## I. Choisir une bande unité

On veut mesurer un ruban avec une petite bande. On appelle $u$ la longueur de cette bande : c’est notre unité. On la reporte bout à bout, sans trou ni chevauchement. Le ruban dépasse une unité ; une unité entière ne suffit donc pas pour donner sa mesure exacte.

[IMAGE_1]

::: methode Partager l’unité
On plie la bande en deux, puis encore en deux, en superposant bien les extrémités. On déplie : les quatre parts ont la même longueur. Chaque part mesure $\dfrac{1}{4}u$.
:::

[IMAGE_2]

::: retenir Compter les intervalles
Entre 0 et 1 unité, quatre petits intervalles donnent des quarts. Il y a cinq traits, en comptant les deux extrémités. Les traits séparent les parts ; ce sont les intervalles que l’on compte.
:::

## II. Lire une mesure

On place le début du ruban au zéro de la règle. On suit les unités entières, puis les quarts de l’unité suivante.

[IMAGE_3]

::: exemple Une unité et deux quarts
Le ruban couvre une unité entière, puis deux quarts. Sa longueur est $1u+\dfrac{2}{4}u$. Comme $\dfrac{2}{4}=\dfrac{1}{2}$, on peut aussi dire « une unité et demie ».
:::

::: attention Le dessin à l’écran
Une image peut être agrandie ou réduite. On lit ses graduations ; on ne mesure pas l’écran avec une règle en centimètres. Pour tracer sur papier, on construit d’abord l’unité demandée.
:::

## III. Construire et utiliser des dixièmes

Sur du papier quadrillé, on choisit une unité longue de dix petits carreaux identiques. On marque le début 0 et la fin 1 unité. Chaque intervalle d’un carreau représente un dixième d’unité.

[IMAGE_4]

::: methode Tracer une moitié sur cette règle
Une moitié couvre cinq dixièmes : $\dfrac{1}{2}=\dfrac{5}{10}$. On place le crayon au zéro, puis on trace jusqu’à la cinquième petite graduation.
:::

Pour tracer $2u+\dfrac{1}{5}u$, on utilise $\dfrac{1}{5}=\dfrac{2}{10}$. On reporte deux unités, puis encore deux dixièmes de la même unité.

[IMAGE_5]

::: retenir Garder la même unité
On peut partager l’unité plus finement, mais on ne change pas sa longueur. Les quarts et les dixièmes sont des parts de l’unité choisie.
:::

## IV. Encadrer au lieu d’inventer une mesure

Une longueur peut se terminer entre deux graduations. On donne alors les deux mesures qui l’encadrent.

[IMAGE_6]

::: exemple Entre quatre et cinq dixièmes
La bande dépasse quatre dixièmes et n’atteint pas cinq dixièmes. Sa longueur est strictement comprise entre $\dfrac{4}{10}u$ et $\dfrac{5}{10}u$. Avec cette seule lecture, on ne donne pas une mesure exacte.
:::

::: attention Partir du zéro
Le bord d’une règle n’est pas toujours le zéro. Pour mesurer ou tracer, on aligne une extrémité avec le trait zéro, puis on garde la même unité jusqu’au bout.
:::

::: retenir Pour réussir
Choisir l’unité. La partager en parts égales. Partir de zéro. Compter les unités puis les parts. Donner une mesure exacte si la fin tombe sur un trait ; sinon, encadrer.
:::
''')
write('fiche_293.txt',r'''Titre: Mesurer avec des fractions d’unité

<!-- optitab:1 -->
::: methode Préparer sa règle
L’unité $u$ est une longueur choisie. Pour obtenir des quarts, plier la bande unité en deux, puis encore en deux. Pour des dixièmes, utiliser dix intervalles égaux d’un quadrillage.
:::

[IMAGE_1]

::: methode Mesurer ou tracer
1. Placer le début au zéro.
2. Reporter les unités entières sans trou ni chevauchement.
3. Compter les parts de l’unité suivante.
4. Écrire la longueur avec son unité.
:::

::: exemple Utiliser une fraction égale
Sur une règle en dixièmes, une moitié se place au cinquième dixième : $\dfrac{1}{2}=\dfrac{5}{10}$.
:::

::: retenir Si la longueur dépasse une unité
On garde des unités entières et une fraction d’unité, par exemple $2u+\dfrac{1}{4}u$. On ne change pas la longueur de l’unité en cours de route.
:::

::: attention Vérifier
Compter les intervalles, pas les traits. Commencer au zéro, pas au bord. Si la fin est entre deux traits, donner un encadrement. Les dessins à l’écran ne sont pas des gabarits à mesurer en centimètres.
:::
''')
EX=[]
def ex(i,title,statement,questions,steps,error,difficulty='medium'):
 t=f'=== {title}\nId: {i}\nDifficulté: {difficulty}\n\nÉnoncé:\n<!-- optitab:1 -->\n{statement}\n\n[IMAGE_1]\n\n'
 t+='\n'.join(f'{j}. {q}' for j,q in enumerate(questions,1))+'\n\nÉtapes:\n<!-- optitab:1 -->\n'
 for j,(h,m,r,result,s) in enumerate(steps,1):
  t+=f'\n## Question {j} : {h}\n\n::: methode\n{m}\n:::\n\n::: etape Raisonnement\n{r}\n:::\n\n::: resultat\n{result}\n:::\n'
 t+=f'\n::: attention Erreur fréquente\n{error}\n:::\n\nSolution:\n<!-- optitab:1 -->\n'
 t+='\n'.join(f'{j}. {s[4]}' for j,s in enumerate(steps,1))+'\n\n===\n';EX.append(t)

ex(4797,'Découverte - Lire les unités puis les quarts',
'Le segment bleu commence au zéro. La règle est graduée avec la bande unité montrée au-dessus.',
['Combien de petits intervalles partagent une unité ? Nommer une petite part.', 'Lire la longueur du segment en unités entières et en fraction d’unité.', 'Entre quels nombres entiers d’unités cette longueur se trouve-t-elle ? Justifier.'],[
('Reconnaître les quarts','Regarder seulement la portion entre 0 et 1 unité.',r'On compte quatre intervalles égaux. Chacun représente $\dfrac{1}{4}u$. On ne compte pas les cinq traits comme cinq parts.',r'Une petite part est un quart d’unité.',r'Quatre intervalles ; $\dfrac{1}{4}u$.'),
('Mesurer le segment','Suivre le segment depuis zéro.',r'On atteint une unité entière, puis encore trois petits intervalles. Ce sont trois quarts de l’unité suivante.'+'\n\n[IMAGE_2]',r'La longueur est $1u+\dfrac{3}{4}u$.',r'$1u+\dfrac{3}{4}u$.'),
('Contrôler la mesure','Comparer l’extrémité aux repères des unités entières.','Le segment dépasse le repère 1, mais il s’arrête avant le repère 2.',r'La longueur est strictement comprise entre $1u$ et $2u$.',r'$1u<\text{longueur}<2u$.')
], 'La fraction porte sur une seule unité, pas sur toute la longueur de la règle.', 'easy')

ex(4798,'Entraînement - Fabriquer une règle par pliage',
'Sur une feuille, construis une bande unité de 4 cm de long. Le schéma montre la bande avant le pliage ; il n’est pas à mesurer sur l’écran.',
['Décrire les pliages permettant d’obtenir des quarts, puis les réaliser.', 'Déplier et écrire les mesures aux traits, de zéro à une unité.', 'Avec cette règle, tracer sur papier un segment de trois quarts d’unité et vérifier sa longueur en centimètres.'],[
('Former quatre parts égales','Superposer exactement les extrémités à chaque pliage.','On plie en deux pour former deux moitiés. On plie encore en deux. Une fois la bande dépliée, on obtient quatre parts égales.', 'Deux pliages successifs en deux donnent quatre quarts.', 'Plier en deux, puis encore en deux.'),
('Graduer la bande','Compter les intervalles depuis l’extrémité choisie comme zéro.',r'Les traits portent, dans l’ordre : $0$, $\dfrac{1}{4}u$, $\dfrac{2}{4}u$, $\dfrac{3}{4}u$, puis $1u$. Les quatre quarts forment l’unité.'+'\n\n[IMAGE_2]', 'La règle comporte quatre intervalles de même longueur.',r'$0$ ; $\dfrac{1}{4}u$ ; $\dfrac{2}{4}u$ ; $\dfrac{3}{4}u$ ; $1u$.'),
('Tracer puis vérifier','Partir de zéro et s’arrêter au troisième quart.', 'L’unité mesure 4 cm. Quatre parts égales donnent des parts de 1 cm. Trois de ces parts mesurent 3 cm.',r'Le segment de $\dfrac{3}{4}u$ mesure 3 cm.',r'Tracer depuis zéro jusqu’au troisième quart : 3 cm.')
], 'Des pliages approximatifs donnent des parts inégales : les extrémités doivent se superposer.')

ex(4799,'Entraînement - Tracer au-delà de deux unités',
r'Sur ta feuille, choisis une unité $u$ de 4 cm. Prépare une règle en quarts, prolongée jusqu’à trois unités. Il faut tracer un segment de longueur $2u+\dfrac{1}{4}u$. La règle ci-dessous sert de guide.',
['Décrire le trajet à suivre depuis zéro avant de tracer.', 'Tracer le segment sur papier et indiquer ses deux extrémités.', 'Vérifier sa longueur avec une règle en centimètres.'],[
('Préparer le tracé','Séparer les unités entières et la petite part.','On part de zéro. On avance de deux unités complètes, puis d’un seul quart de l’unité suivante.', 'Le point d’arrivée est le premier petit trait après 2 unités.', 'Deux unités, puis un quart.'),
('Tracer le segment','Placer le début au zéro, puis joindre le point d’arrivée.','On marque une extrémité au zéro et l’autre au premier quart après 2. On trace le segment à la règle.'+'\n\n[IMAGE_2]',r'Le segment mesure $2u+\dfrac{1}{4}u$.',r'$2u+\dfrac{1}{4}u$.'),
('Vérifier en centimètres','Utiliser la longueur de l’unité choisie.','Deux unités mesurent 2 × 4 = 8 cm. Un quart de cette unité mesure 1 cm. La longueur totale est 8 + 1 = 9 cm.', 'Le segment doit mesurer 9 cm.', '9 cm.')
], 'Le quart ajouté garde la même taille que les quarts des deux premières unités.')

ex(4800,'Entraînement - Fabriquer et utiliser des dixièmes',
'Sur du papier quadrillé, choisis comme unité la longueur de dix petits carreaux identiques, côte à côte. Les trois lignes du guide ont la même unité.',
['Construire la règle en dixièmes : indiquer le zéro, la fin de l’unité et la valeur d’un petit intervalle.', 'Sur une première ligne, tracer une demi-unité avec cette règle. Expliquer le choix du trait d’arrivée.', 'Sur une seconde ligne, tracer un cinquième d’unité avec la même règle. Justifier.'],[
('Graduer avec le quadrillage','Prendre dix intervalles égaux, pas dix traits.',r'On marque zéro au début et 1 unité à la fin des dix carreaux. Les séparations donnent dix intervalles de même longueur. Un intervalle mesure $\dfrac{1}{10}u$.',r'Chaque petit intervalle représente $\dfrac{1}{10}u$.',r'Dix intervalles de $\dfrac{1}{10}u$.'),
('Tracer la moitié','Partager les dix intervalles en deux groupes égaux.',r'Chaque groupe contient cinq intervalles. Une moitié vaut cinq dixièmes : $\dfrac{1}{2}=\dfrac{5}{10}$. On trace depuis zéro jusqu’au cinquième petit trait.',r'La demi-unité couvre cinq dixièmes.',r'Arrivée au cinquième dixième : $\dfrac{1}{2}=\dfrac{5}{10}$.'),
('Tracer le cinquième','Partager les dix intervalles en cinq groupes égaux.',r'Chaque groupe contient deux intervalles. Un cinquième vaut deux dixièmes : $\dfrac{1}{5}=\dfrac{2}{10}$. On trace depuis zéro jusqu’au deuxième petit trait.'+'\n\n[IMAGE_2]',r'Le cinquième d’unité couvre deux dixièmes.',r'Arrivée au deuxième dixième : $\dfrac{1}{5}=\dfrac{2}{10}$.')
], 'Une unité longue de dix carreaux comporte onze traits de séparation en comptant les deux extrémités.')

ex(4801,'Entraînement - Passer des cinquièmes aux dixièmes',
r'On dispose d’une règle en dixièmes. Sur du papier quadrillé, choisis une unité longue de dix carreaux et prolonge-la jusqu’à deux unités. Trace un segment de longueur $1u+\dfrac{3}{5}u$.',
['Exprimer les trois cinquièmes avec des dixièmes et expliquer le partage.', 'Décrire puis réaliser le tracé depuis zéro.', 'Vérifier que le segment dépasse une unité sans atteindre deux unités.'],[
('Changer la taille des parts','Partager chaque cinquième en deux dixièmes.',r'Trois cinquièmes donnent 3 × 2 = 6 dixièmes. Donc $\dfrac{3}{5}=\dfrac{6}{10}$. La longueur de la portion ne change pas.',r'On ajoute six dixièmes à l’unité entière.',r'$\dfrac{3}{5}=\dfrac{6}{10}$.'),
('Tracer avec la bonne règle','Garder le zéro comme point de départ.','On trace une unité complète, puis on poursuit de six petits intervalles de l’unité suivante. On marque la fin et on trace le segment.'+'\n\n[IMAGE_2]',r'Le segment mesure $1u+\dfrac{6}{10}u$, soit $1u+\dfrac{3}{5}u$.',r'Une unité, puis six dixièmes.'),
('Contrôler la position','Regarder la fin par rapport aux deux repères entiers.','La portion ajoutée est plus petite qu’une unité entière. La fin est donc après le repère 1 et avant le repère 2.',r'La longueur est strictement comprise entre $1u$ et $2u$.',r'$1u<\text{longueur}<2u$.')
], 'Sur une règle en dixièmes, trois cinquièmes ne se placent pas au troisième dixième.')

ex(4802,'Entraînement - Retrouver une longueur en huitièmes',
r'Les deux règles ont exactement la même unité. La première est en quarts ; la seconde en huitièmes. On veut représenter $\dfrac{3}{4}u$ sur chacune.',
['Expliquer comment obtenir des huitièmes à partir des quarts.', 'Sur une feuille, reproduire les deux règles avec la même unité, puis tracer la longueur demandée sur chacune.', 'Expliquer pourquoi les deux segments ont la même longueur.'],[
('Recouper les quarts','Partager chaque quart en deux parts égales.','Les quatre quarts deviennent huit parts égales. Un quart correspond alors à deux huitièmes.', 'On coupe chaque quart en deux huitièmes.', 'Deux huitièmes par quart.'),
('Placer les deux fins','Compter les parts depuis zéro.',r'Sur la première règle, on s’arrête au troisième quart. Sur la seconde, trois groupes de deux huitièmes donnent 3 × 2 = 6 huitièmes : on s’arrête au sixième petit trait.'+'\n\n[IMAGE_2]',r'Le troisième quart et le sixième huitième sont alignés.',r'Arrivée à $\dfrac{3}{4}u$ et à $\dfrac{6}{8}u$.'),
('Justifier l’égalité','Vérifier l’unité et les extrémités.',r'Les règles ont la même unité et les deux segments commencent au zéro. Leurs fins sont alignées : $\dfrac{3}{4}=\dfrac{6}{8}$. Les deux longueurs sont égales.',r'Les deux segments représentent la même longueur.',r'$\dfrac{3}{4}=\dfrac{6}{8}$.')
], 'Changer la graduation ne doit pas changer la longueur de l’unité.')

ex(4803,'Problème - Encadrer une bande entre deux traits',
'Une bande bleue est placée au-dessus d’une règle en dixièmes d’unité. Son début est aligné avec le zéro. Sa fin ne tombe pas sur un trait. On lit les graduations du schéma.',
['Repérer les deux petites graduations qui entourent la fin de la bande.', 'Donner un encadrement de sa longueur en fractions d’unité.', 'Noé donne exactement sept dixièmes d’unité. Expliquer pourquoi sa réponse ne convient pas.'],[
('Trouver les deux voisins','Compter les intervalles à partir de zéro.',r'La fin dépasse la septième petite graduation et reste avant la huitième. Ces traits représentent $\dfrac{7}{10}u$ et $\dfrac{8}{10}u$.',r'Les deux voisins sont sept dixièmes et huit dixièmes d’unité.',r'$\dfrac{7}{10}u$ et $\dfrac{8}{10}u$.'),
('Exprimer l’encadrement','Dire ce qui est dépassé et ce qui n’est pas atteint.',r'La bande est plus longue que sept dixièmes, mais plus courte que huit dixièmes.'+'\n\n[IMAGE_2]',r'$\dfrac{7}{10}u<\text{longueur}<\dfrac{8}{10}u$.',r'$\dfrac{7}{10}u<\text{longueur}<\dfrac{8}{10}u$.'),
('Distinguer encadrement et mesure exacte','Vérifier si l’extrémité tombe sur le trait.',r'La bande dépasse le trait de sept dixièmes. Sa longueur n’est donc pas exactement $\dfrac{7}{10}u$. Cette règle permet ici d’encadrer la longueur, sans lui attribuer une mesure exacte.', 'On donne un encadrement ; on ne choisit pas le trait le plus proche.', 'Sept dixièmes est une borne, pas la mesure exacte.')
], 'Arrondir au trait voisin et écrire une égalité donnerait une mesure inexacte.')

ex(4804,'Problème - Retrouver une unité à partir d’un quart',
r'Une petite bande représente $\dfrac{1}{4}u$. Sur ta feuille, construis cette petite bande avec une longueur de 2 cm. On cherche à retrouver l’unité entière.',
['Combien de petites bandes faut-il reporter ? Expliquer puis reconstruire l’unité sur papier.', 'Avec les mêmes petites bandes, construire une demi-unité. Expliquer.', 'Donner la longueur de l’unité entière et celle de la demi-unité en centimètres.'],[
('Retrouver le tout','Reconstituer les quatre quarts de la même unité.',r'Un quart est une part quand l’unité est partagée en quatre parts égales. Il faut donc reporter quatre fois la petite bande, bout à bout, sans trou ni chevauchement.', 'Quatre petites bandes reconstituent une unité.', 'Quatre reports.'),
('Reconstituer la moitié','Prendre la moitié des quatre bandes.',r'La moitié de quatre bandes est deux bandes. Deux quarts forment une moitié : $\dfrac{2}{4}=\dfrac{1}{2}$.'+'\n\n[IMAGE_2]', 'Deux petites bandes forment une demi-unité.', 'Deux reports.'),
('Vérifier en centimètres','Utiliser les 2 cm de chaque petite bande.','L’unité entière mesure 4 × 2 = 8 cm. La demi-unité mesure 2 × 2 = 4 cm. Deux demi-unités redonnent bien 8 cm.', 'L’unité mesure 8 cm et la demi-unité 4 cm.', '8 cm ; 4 cm.')
], 'La petite bande n’est pas l’unité entière : elle en représente seulement un quart.')

ex(4805,'Synthèse - Corriger un tracé commencé au bord',
r'Noé doit tracer $\dfrac{3}{4}u$. L’unité vaut 4 cm sur sa feuille. Il commence au bord de la règle, avant le zéro, puis s’arrête au troisième quart. Le schéma montre son essai.',
['Repérer l’erreur de départ et expliquer son effet sur la longueur tracée.', 'Décrire le bon tracé, puis le réaliser sur papier.', 'Vérifier le bon segment en centimètres et rappeler les deux contrôles essentiels.'],[
('Diagnostiquer l’erreur','Comparer le début du segment et le trait zéro.','Le début est avant zéro. Le segment contient donc un petit morceau supplémentaire avant les trois quarts demandés. Il est trop long.', 'Il faut commencer au trait zéro, pas au bord.', 'Départ avant zéro : segment trop long.'),
('Refaire le tracé','Aligner le début avec le zéro.','On place une extrémité au trait zéro, puis l’autre au troisième quart de l’unité. On joint ces deux points à la règle.'+'\n\n[IMAGE_2]',r'Le nouveau segment mesure $\dfrac{3}{4}u$.',r'Du zéro au troisième quart.'),
('Contrôler le résultat','Vérifier le départ et la taille de l’unité.','L’unité de 4 cm donne quatre quarts de 1 cm chacun. Trois quarts mesurent donc 3 cm. On vérifie que le début est au zéro et que l’unité choisie a bien la bonne longueur.', 'Le bon segment mesure 3 cm.', '3 cm ; départ au zéro et unité correcte.')
], 'Le bord matériel de la règle peut dépasser le trait zéro.', 'hard')

write('exercices.txt','\n'.join(EX))
write('exercices_retires.txt','')
print('354 : cours, fiche, 9 exercices, 27 questions rédigés.')
