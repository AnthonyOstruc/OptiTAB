"""Rédaction initiale unique ; les fichiers finaux relus font foi."""
from pathlib import Path
D=Path(__file__).resolve().parent
def write(n,t):(D/n).write_text(t.strip()+'\n',encoding='utf-8')
write('cours_365.txt',r'''Titre: Décrire les figures et leurs angles

<!-- optitab:1 -->
::: objectifs
- Décrire un polygone avec ses côtés, ses sommets et ses angles.
- Reconnaître les angles droits, aigus et obtus.
- Justifier le nom d’un carré, d’un rectangle, d’un losange ou d’un triangle rectangle.
- Utiliser les mots diagonale, cercle, disque, centre, rayon et diamètre.
:::

## I. Observer les côtés et les sommets

Un polygone est une figure fermée dont le contour est formé de segments. Chaque segment du contour est un côté. Les points où deux côtés se rejoignent sont les sommets.

[IMAGE_1]

::: retenir Compter en suivant le contour
Un triangle possède trois côtés et trois sommets. Un quadrilatère en possède quatre. Un pentagone en possède cinq et un hexagone six. Pour ne pas compter deux fois le même sommet, on choisit un départ et on fait un seul tour.
:::

On nomme les points avec des lettres. Le côté reliant A à B est le segment [AB]. On peut suivre les lettres des sommets dans l’ordre du contour.

## II. Décrire l’ouverture d’un angle

À un sommet, deux côtés forment un angle. On compare son ouverture au coin droit d’un gabarit ou d’une équerre.

[IMAGE_2]

::: definition Trois types d’angles
Un angle droit correspond au coin droit de l’équerre. Un angle aigu est plus petit qu’un angle droit. Un angle obtus est plus grand qu’un angle droit.
:::

::: methode Vérifier avec l’équerre
Placer le coin droit de l’équerre sur le sommet. Aligner un bord de ce coin sur un côté de l’angle. Si l’autre bord suit exactement l’autre côté, l’angle est droit. On le code avec un petit carré.
:::

::: attention Comparer l’ouverture
La longueur des traits et l’orientation du dessin ne changent pas le type de l’angle. On n’a pas besoin de mesurer en degrés dans ce chapitre.
:::

## III. Reconnaître les quadrilatères

Pour reconnaître une figure, on s’appuie sur ses propriétés. Des traits de même codage indiquent des segments de même longueur.

[IMAGE_3]

::: definition Rectangle
Un rectangle possède quatre angles droits. Ses côtés opposés ont la même longueur. On appelle longueur le grand côté et largeur le petit côté lorsqu’ils sont différents.
:::

::: definition Losange
Un losange possède quatre côtés de même longueur. Il n’a pas forcément des angles droits.
:::

::: definition Carré
Un carré possède quatre côtés de même longueur et quatre angles droits. Il appartient donc à la famille des rectangles et à celle des losanges.
:::

::: methode Confirmer les propriétés
Utiliser la règle pour comparer les longueurs, et l’équerre pour vérifier les angles droits. Un petit carré code un angle droit. Des marques identiques sur des côtés indiquent des longueurs égales.
:::

## IV. Reconnaître un triangle rectangle

Tous les triangles ont trois côtés et trois sommets. Un triangle rectangle possède un angle droit.

[IMAGE_4]

::: exemple Le triangle ABC
Le coin droit est au sommet A : on dit que le triangle ABC est rectangle en A. Le petit carré indique cet angle droit. Les segments [AB] et [AC] sont les côtés de cet angle.
:::

## V. Relier des sommets opposés

Dans un quadrilatère, une diagonale relie deux sommets qui ne sont pas voisins sur le contour.

[IMAGE_5]

::: retenir Deux diagonales
Dans le rectangle ABCD, les diagonales sont [AC] et [BD]. Le segment [AB] est un côté, car A et B sont voisins sur le contour.
:::

## VI. Cercle, disque, rayon et diamètre

Le cercle est le contour rond. Le disque comprend ce contour et toute sa surface intérieure.

[IMAGE_6]

::: definition Les mots du cercle
O est le centre. Un rayon est un segment reliant le centre à un point du cercle, comme [OA]. Un diamètre est un segment qui relie deux points du cercle en passant par le centre, comme [AB].
:::

::: attention Décrire plutôt que deviner
Tourner une figure ne change ni ses longueurs ni ses angles. Un carré tourné reste un carré. Quatre côtés ne suffisent pas pour reconnaître un rectangle : il faut vérifier ses angles droits.
:::

::: retenir Pour réussir
Compter les côtés et les sommets. Vérifier les angles et les longueurs utiles. Lire les codages. Nommer la figure en expliquant ses propriétés. Ne pas confondre côté et diagonale, ni cercle et disque.
:::
''')
write('fiche_303.txt',r'''Titre: Décrire les figures et leurs angles

<!-- optitab:1 -->
::: retenir Polygones et angles
Un polygone est fermé et formé de segments. Triangle : trois côtés ; quadrilatère : quatre ; pentagone : cinq ; hexagone : six. Il y a autant de sommets que de côtés.
Angle droit : coin droit de l’équerre. Aigu : plus petit. Obtus : plus grand.
:::

[IMAGE_1]

::: retenir Les propriétés
Rectangle : quatre angles droits et côtés opposés de même longueur. Losange : quatre côtés de même longueur. Carré : quatre côtés de même longueur et quatre angles droits ; c’est aussi un rectangle et un losange.
Triangle rectangle : un angle droit.
:::

::: methode Contrôler
Comparer les longueurs avec la règle et vérifier les angles droits avec l’équerre. Petit carré : angle droit. Marques identiques sur des côtés : mêmes longueurs.
:::

::: retenir Les mots utiles
Une diagonale d’un quadrilatère relie deux sommets opposés. Le cercle est le contour ; le disque comprend aussi l’intérieur. Un rayon relie le centre au cercle ; un diamètre relie deux points du cercle en passant par le centre.
:::

::: attention
La position du dessin ne décide pas du nom de la figure. Tourner un carré ne supprime pas ses angles droits.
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
ex(4887,'Découverte - Reconnaître trois quadrilatères',
'Observer les figures A, B et C. Pour contrôler une ouverture, on peut superposer le coin d’une équerre ; pour comparer les côtés, on peut utiliser une bande de papier.',
['Nommer A et indiquer les deux propriétés à vérifier pour confirmer son nom.', 'Nommer B et décrire ses angles et ses côtés opposés.', 'Nommer C et préciser ce qu’il faut vérifier sur ses quatre côtés.'],[
('Reconnaître A','Ne pas se fier à la position du dessin.','A possède quatre côtés de même longueur et quatre angles droits. Même tourné, c’est un carré.','A est un carré.','Carré : quatre côtés égaux et quatre angles droits.'),
('Reconnaître B','Contrôler les quatre angles avec l’équerre.','B possède quatre angles droits. Ses côtés opposés sont de même longueur ; les deux longueurs de côtés sont différentes.','B est un rectangle qui n’est pas un carré.','Rectangle : quatre angles droits, côtés opposés égaux.'),
('Reconnaître C','Comparer les quatre longueurs.','Les quatre côtés de C ont la même longueur. Ses angles ne sont pas droits : c’est un losange qui n’est pas un carré.','C est un losange.','Losange : quatre côtés de même longueur.')
], 'Un carré tourné garde ses angles droits ; sa position ne change pas ses propriétés.', 'easy',image_step=3)
ex(4888,'Entraînement - Compter les côtés et les sommets',
'Deux polygones sont nommés P et H. Suivre chaque contour pour ne rien oublier.',
['Compter les côtés et les sommets de P, puis nommer ce polygone.', 'Faire le même travail pour H.', 'Expliquer pourquoi chaque figure possède autant de sommets que de côtés, puis dire ce que signifie quadrilatère.'],[
('Faire le tour de P','Choisir un sommet de départ puis suivre le contour.','On rencontre cinq côtés et cinq sommets. Un polygone à cinq côtés est un pentagone.','P est un pentagone : cinq côtés et cinq sommets.','Pentagone ; cinq côtés et cinq sommets.'),
('Faire le tour de H','Compter une seule fois chaque côté et chaque sommet.','On rencontre six côtés et six sommets. Un polygone à six côtés est un hexagone.','H est un hexagone : six côtés et six sommets.','Hexagone ; six côtés et six sommets.'),
('Relier côtés et sommets','Observer un tour complet d’un contour fermé.','Chaque côté mène au sommet suivant. Après un tour, on a rencontré autant de côtés que de sommets. Un quadrilatère est un polygone qui possède quatre côtés et quatre sommets.','Quadrilatère signifie quatre côtés ; il a aussi quatre sommets.','Chaque côté mène au sommet suivant ; quadrilatère : quatre côtés et quatre sommets.')
], 'On ne compte pas une seconde fois le sommet de départ quand on termine le tour.')
ex(4889,'Entraînement - Comparer trois ouvertures d’angles',
'Les angles A, B et C sont dessinés dans des positions différentes. Comparer chaque ouverture au coin droit d’une équerre.',
['L’angle A est-il aigu, droit ou obtus ? Justifier.', 'Vérifier l’angle B et nommer le code que l’on peut y placer.', 'Nommer l’angle C et expliquer pourquoi la longueur des traits ne décide pas du type d’angle.'],[
('Comparer A à un angle droit','Observer l’ouverture et utiliser un gabarit si nécessaire.','L’ouverture de A est plus petite que le coin droit de l’équerre.','A est un angle aigu.','Angle aigu.'),
('Vérifier B','Placer le coin droit de l’équerre sur le sommet.','Les deux bords du coin droit suivent les deux côtés de l’angle B. On peut marquer un petit carré au sommet.','B est un angle droit.','Angle droit ; code du petit carré.'),
('Comparer C à un angle droit','Comparer les ouvertures, pas les longueurs des traits.','C s’ouvre davantage que le coin droit de l’équerre : c’est un angle obtus. Allonger un trait sans le faire tourner ne change pas l’ouverture.','C est un angle obtus.','Angle obtus ; le type dépend de l’ouverture.')
], 'Un angle droit peut être tourné ; ses côtés ne sont pas obligatoirement horizontaux et verticaux.',image_step=3)
ex(4890,'Entraînement - Construire et décrire un triangle rectangle',
'Le segment [AB] est donné. Sur ton cahier, le reproduire avec AB de 4 cm, puis construire un triangle ABC rectangle en A avec AC de 3 cm. Les longueurs sont à reporter sur le papier ; ne pas mesurer l’écran.',
['Quel outil permet de tracer l’angle droit en A ? Expliquer son placement.', 'Construire le point C à la distance demandée et terminer le triangle.', 'Coder l’angle droit puis nommer les trois côtés et les trois sommets.'],[
('Placer l’angle droit','Utiliser le coin droit de l’équerre.','On pose le coin droit sur A et un bord le long de [AB]. L’autre bord donne la direction du côté [AC].','L’équerre permet de tracer la direction de [AC].','Équerre : coin droit en A, un bord sur [AB].'),
('Placer C et fermer le triangle','Reporter trois centimètres sur la bonne direction.','Avec la règle, on place C à 3 cm de A sur la direction tracée. On trace [AC], puis on relie C à B.','Le triangle ABC est rectangle en A.','AC mesure 3 cm ; on relie C à B.'),
('Nommer les éléments','Lire le contour et repérer le sommet de l’angle droit.','On marque le petit carré en A. Les trois côtés sont [AB], [BC] et [CA]. Les sommets sont A, B et C.','Le triangle possède trois côtés, trois sommets et l’angle droit en A.','Côtés : [AB], [BC], [CA] ; sommets : A, B, C ; angle droit : A.')
], 'Le coin droit de l’équerre doit être sur A ; on ne place pas l’angle droit au hasard.')
ex(4891,'Entraînement - Expliquer les familles d’un carré',
'La figure représentée est un carré. On veut expliquer pourquoi elle peut appartenir à plusieurs familles de quadrilatères.',
['Rappeler les propriétés de ses côtés et de ses angles.', 'Expliquer pourquoi ce carré est aussi un rectangle.', 'Expliquer pourquoi il est aussi un losange.'],[
('Décrire le carré','Utiliser les propriétés qui définissent un carré.','Le carré possède quatre côtés de même longueur et quatre angles droits.','Ses quatre côtés sont égaux et ses quatre angles sont droits.','Quatre côtés égaux et quatre angles droits.'),
('Vérifier la propriété du rectangle','Un rectangle possède quatre angles droits.','Le carré possède bien quatre angles droits. Il vérifie donc la propriété des rectangles.','Tout carré est aussi un rectangle.','Il a quatre angles droits.'),
('Vérifier la propriété du losange','Un losange possède quatre côtés de même longueur.','Le carré possède bien quatre côtés de même longueur. Il vérifie donc la propriété des losanges.','Tout carré est aussi un losange.','Il a quatre côtés de même longueur.')
], 'Les familles ne sont pas forcément séparées : une figure peut vérifier plusieurs propriétés.',image_step=3)
ex(4892,'Entraînement - Tracer les diagonales d’un quadrilatère',
'Les sommets A, B, C et D du rectangle sont nommés dans l’ordre du contour. Sur ton cahier, reproduire un rectangle portant ces lettres.',
['Quels couples de sommets sont opposés, sans être voisins sur le contour ?', 'Tracer les deux diagonales et les nommer.', 'Le segment [AB] est-il une diagonale ? Justifier.'],[
('Repérer les sommets opposés','Suivre le contour pour distinguer voisins et opposés.','A a pour voisins B et D ; son sommet opposé est C. De même, B et D sont opposés.','Les couples sont A avec C, puis B avec D.','A et C ; B et D.'),
('Relier les deux couples','Une diagonale joint deux sommets opposés.','On trace [AC], puis [BD]. Les deux diagonales se croisent à l’intérieur du rectangle.','Les diagonales sont [AC] et [BD].','[AC] et [BD].'),
('Distinguer côté et diagonale','Regarder si les sommets sont voisins.','A et B sont voisins sur le contour. Le segment [AB] appartient au contour : c’est un côté.','[AB] n’est pas une diagonale.','Non ; [AB] est un côté.')
], 'Une diagonale ne longe pas le contour : elle relie deux sommets opposés.')
ex(4893,'Problème - Vérifier si les longueurs suffisent',
'Un quadrilatère ABCD possède les côtés suivants dans l’ordre du contour : AB de 6 cm, BC de 4 cm, CD de 6 cm et DA de 4 cm. Les segments de l’énoncé montrent seulement ces longueurs, sans assembler le quadrilatère.',
['Que peut-on dire des longueurs des côtés opposés ?', 'Est-ce suffisant pour affirmer que le quadrilatère est un rectangle ? Quelle vérification manque ?', 'Expliquer comment deux figures de mêmes longueurs de côtés peuvent donner des réponses différentes, en observant les exemples du corrigé après ta recherche.'],[
('Comparer les côtés opposés','Associer les côtés qui ne se touchent pas.','[AB] et [CD] mesurent tous deux 6 cm. [BC] et [DA] mesurent tous deux 4 cm.','Les côtés opposés ont la même longueur.','AB et CD : 6 cm ; BC et DA : 4 cm.'),
('Chercher la propriété manquante','Un rectangle doit avoir quatre angles droits.','Les longueurs seules ne donnent pas les ouvertures des angles. Il faut aussi contrôler les quatre angles avec une équerre.','Non : les quatre angles droits ne sont pas garantis.','Non ; il faut vérifier les quatre angles droits.'),
('Comprendre un contre-exemple','Comparer des figures ayant les mêmes longueurs.','Le premier exemple a des côtés de 6 cm et 4 cm, avec quatre angles droits : c’est un rectangle. Le second garde ces mêmes longueurs mais possède un angle aigu : ce n’est pas un rectangle.','Les mêmes longueurs ne suffisent pas ; les angles comptent aussi.','Un exemple est rectangle ; l’autre a un angle non droit, malgré les mêmes longueurs.')
], 'Des côtés opposés égaux ne remplacent pas la vérification des angles droits.',image_step=3)
ex(4894,'Entraînement - Distinguer cercle et disque',
'La figure 1 montre un contour rond de centre O et un segment [OA]. La figure 2 montre une surface ronde colorée avec son contour.',
['Laquelle représente un cercle et laquelle représente un disque ? Expliquer.', 'Dans la figure 1, nommer le centre et expliquer pourquoi [OA] est un rayon.', 'Sur ton cahier, reproduire la figure 1, placer B à l’opposé de A en passant par O, puis tracer et nommer le diamètre obtenu.'],[
('Distinguer contour et surface','Regarder si l’intérieur fait partie de la figure.','La figure 1 montre le contour : c’est un cercle. La figure 2 comprend le contour et tout l’intérieur : c’est un disque.','Figure 1 : cercle ; figure 2 : disque.','1 : cercle ; 2 : disque.'),
('Décrire le rayon','Un rayon relie le centre à un point du cercle.','O est le centre. A est sur le cercle. Le segment [OA] relie donc le centre à un point du cercle.','O est le centre et [OA] est un rayon.','Centre : O ; rayon : [OA].'),
('Passer par le centre','Prolonger l’alignement de A et O jusqu’au cercle.','On place B sur le cercle, de l’autre côté de O par rapport à A. Le segment [AB] relie deux points du cercle et passe par son centre.','[AB] est un diamètre.','Diamètre : [AB], passant par O.')
], 'Un segment joignant deux points du cercle n’est un diamètre que s’il passe par le centre.',image_step=3)
ex(4895,'Synthèse - Vérifier les propriétés d’un carré tourné',
'Noé affirme : « Quand on tourne un carré, il devient un losange sans angle droit. » On observe le carré tourné et on veut vérifier son affirmation.',
['Que faut-il contrôler pour vérifier les quatre côtés du carré ?', 'Que faut-il vérifier avec une équerre aux quatre sommets ?', 'Répondre à Noé et préciser les familles auxquelles appartient encore la figure.'],[
('Vérifier les longueurs','Comparer les quatre côtés sans tenir compte de leur direction.','On peut comparer les côtés avec une règle ou une bande de papier. Tourner la figure ne change aucune longueur : les quatre côtés restent de même longueur.','Les quatre côtés restent égaux.','Les quatre côtés ont toujours la même longueur.'),
('Vérifier les angles','Poser le coin droit de l’équerre sur chaque sommet.','Les quatre angles correspondent toujours au coin droit de l’équerre. On peut aussi tourner la feuille pour retrouver une position familière : les angles ne changent pas.','Les quatre angles restent droits.','Les quatre angles sont toujours droits.'),
('Justifier le nom de la figure','Réunir les propriétés vérifiées.','La figure garde quatre côtés égaux et quatre angles droits : elle reste un carré. C’est donc aussi un rectangle et un losange. Noé a tort lorsqu’il dit que les angles droits ont disparu.','Le carré tourné reste un carré, un rectangle et un losange.','Noé a tort ; carré, donc aussi rectangle et losange.')
], 'Un losange peut avoir des angles droits : c’est alors un carré. La position du dessin ne change pas ses propriétés.','hard',image_step=3)
write('exercices.txt','\n'.join(EX))
write('exercices_retires.txt','')
print('364 : cours, fiche, neuf exercices et 27 questions.')
