from pathlib import Path
D=Path(__file__).resolve().parent
def doc(n,s):(D/n).write_text(s.strip()+'\n',encoding='utf8')
doc('cours_325.txt',r'''
Titre: Aires et angles : comparer

<!-- optitab:1 -->
::: objectifs
- Comparer des surfaces par superposition, découpage ou pavage.
- Déterminer ou encadrer une aire avec un quadrillage.
- Utiliser le centimètre carré et distinguer aire et périmètre.
- Nommer, reconnaître et comparer des angles avec une équerre ou un gabarit.
:::

## I. Comparer ce que couvre une surface

Deux morceaux de papier peuvent avoir des formes différentes et couvrir autant de place. Pour les comparer, on peut poser l'un sur l'autre ou découper puis déplacer des morceaux.

::: definition L'aire
L'aire décrit l'étendue d'une surface : la place qu'elle couvre. Si une surface est entièrement recouverte par une autre qui dépasse, son aire est plus petite. Deux surfaces superposables ont la même aire.
:::

[IMAGE_1]

::: methode Découper et recoller
Un découpage conserve l'aire si on utilise tous les morceaux une seule fois, sans les étirer. Pour recouvrir une autre figure, ne laisser ni trou ni chevauchement. Une forme différente peut ainsi avoir la même aire.
:::

## II. Mesurer avec une unité de surface

::: methode Paver sans trou ni chevauchement
Choisir une même petite surface comme unité. Compter combien de ces unités recouvrent la figure. Sur un quadrillage, un carreau peut servir d'unité d'aire. Deux demi-carreaux forment un carreau entier.
:::

[IMAGE_2]

Dans cet exemple, cinq carreaux entiers et deux demi-carreaux font $5+1=6$ carreaux. Le nombre seul ne suffit pas : il faut dire quelle unité a été choisie.

::: definition Le centimètre carré
Le centimètre carré, noté $\mathrm{cm}^2$, est l'aire d'un carré de 1 cm de côté. Une figure recouverte par six carrés de cette taille a une aire de $6\ \mathrm{cm}^2$.
:::

Un centimètre mesure une longueur ; un centimètre carré mesure une aire. Sur téléphone, la taille affichée d'un carreau peut changer : on utilise l'unité annoncée, sans mesurer l'écran.

## III. Encadrer une aire et distinguer le contour

Lorsque la frontière est courbe, les portions de carreaux ne sont pas toujours des moitiés. On peut alors donner deux limites plutôt qu'une valeur exacte.

::: methode Encadrer sur un quadrillage
Compter les carreaux entièrement à l'intérieur : leur total est une limite inférieure. Compter ensuite tous les carreaux nécessaires pour recouvrir la surface, y compris ceux qu'elle ne remplit qu'en partie : leur total est une limite supérieure.
:::

[IMAGE_3]

Dans l'exemple, quatre carreaux sont entièrement à l'intérieur ; seize carreaux recouvrent toute la surface. Son aire est comprise entre 4 et 16 carreaux. Compter uniquement les carreaux complets ne donne pas l'aire exacte.

::: attention Aire et périmètre sont deux grandeurs
L'aire concerne l'intérieur, le périmètre la longueur du bord. Un rectangle de 4 cm sur 2 cm couvre huit carrés de $1\ \mathrm{cm}^2$ ; son contour mesure $4+2+4+2=12$ cm. Un carré de 3 cm de côté couvre neuf carrés de $1\ \mathrm{cm}^2$ et son contour mesure $3+3+3+3=12$ cm. Même périmètre, aires différentes.
:::

On compte les rangées ou on décompose le pavage pour expliquer une aire. On n'a pas de formule d'aire à apprendre par cœur dans ce chapitre.

## IV. Un angle : sommet, côtés et notation

::: definition Une ouverture
Un angle est une ouverture entre deux demi-droites de même origine. Cette origine est le **sommet** ; les demi-droites sont les **côtés** de l'angle. Dans ce chapitre, on regarde les ouvertures inférieures à un demi-tour.
:::

[IMAGE_4]

::: notation La lettre du sommet est au milieu
L'angle $\widehat{DEF}$ a pour sommet E et pour côtés les demi-droites [ED) et [EF). On peut aussi le nommer $\widehat{FED}$. S'il n'y a qu'un angle possible au sommet, la notation $\widehat{E}$ suffit. Une lettre minuscule peut aussi désigner l'ouverture, comme $\widehat{u}$ sur le dessin.
:::

Prolonger un côté ne change pas l'ouverture. Tourner le dessin ne change pas non plus l'angle.

## V. L'équerre comme repère

::: propriete Aigu, droit ou obtus
- Un angle **droit** correspond exactement au coin droit de l'équerre.
- Un angle **aigu** est moins ouvert que l'angle droit.
- Un angle **obtus** est plus ouvert que l'angle droit et moins ouvert qu'un demi-tour.
:::

[IMAGE_5]

::: methode Tester un angle
Poser le sommet de l'équerre sur le sommet de l'angle. Aligner un côté de l'équerre avec un côté de l'angle. Observer l'autre côté : avant le bord droit, l'angle est aigu ; sur ce bord, il est droit ; au-delà, il est obtus. On peut reconnaître à l'œil les cas très nets, puis vérifier avec l'équerre.
:::

## VI. Comparer avec un gabarit ou un calque

::: methode Superposer les ouvertures
Décalquer un angle sur papier transparent, en marquant son sommet et ses deux côtés. Poser le sommet sur celui de l'autre angle, puis aligner un côté. Si les deux autres côtés coïncident, les angles sont égaux. Sinon, repérer l'ouverture la plus grande. Un gabarit fabriqué en papier peut jouer le même rôle.
:::

[IMAGE_6]

Les deux angles de cet exemple se superposent : ils sont égaux, même si les traits qui les représentent ont des longueurs différentes.

::: attention Ce qui ne permet pas de comparer
La longueur des traits et l'orientation du dessin ne donnent pas la taille de l'angle. On compare l'ouverture. Ici, on travaille avec une équerre, un gabarit ou un calque, sans mesure en degrés ni rapporteur.
:::

::: retenir
Pour une aire, comparer ou compter des unités de surface. Pour un périmètre, suivre le contour. Pour un angle, repérer le sommet et comparer l'ouverture, en superposant si nécessaire.
:::
''')
doc('fiche_263.txt',r'''
Titre: Aires et angles : comparer

<!-- optitab:1 -->
::: methode Comparer et déterminer une aire
Superposer, découper et recoller sans trou ni chevauchement, ou paver avec la même unité. Deux demi-carreaux font un carreau. Le centimètre carré, noté $\mathrm{cm}^2$, est l'aire d'un carré de 1 cm de côté.

Pour une frontière courbe, encadrer : compter les carreaux entièrement à l'intérieur, puis tous ceux nécessaires pour recouvrir la surface.
:::

::: attention Contour et intérieur
Le périmètre est une longueur ; l'aire mesure une surface. Un même périmètre n'impose pas la même aire, et une même aire n'impose pas le même périmètre.
:::

::: notation Nommer un angle
Dans $\widehat{DEF}$, le sommet est E et les côtés sont [ED) et [EF). On peut écrire $\widehat{FED}$, ou $\widehat{E}$ sans ambiguïté. Une lettre minuscule, comme $\widehat{u}$, peut aussi désigner l'ouverture.
:::

[IMAGE_1]

::: methode Comparer des angles
Le coin droit de l'équerre sert de repère : aigu, moins ouvert ; droit, même ouverture ; obtus, plus ouvert. Avec un calque ou un gabarit, superposer les sommets et un côté avant de comparer l'autre côté.
:::

::: attention À retenir
Tourner un dessin ou prolonger ses côtés ne change pas l'angle. La longueur des traits ne mesure pas l'ouverture.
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

ex(4467,'Découverte - Déplacer des morceaux pour comparer','easy',r'''
Les trois surfaces R, L et S sont dessinées à la même échelle, sans unité de mesure. On peut les décalquer et découper les calques pour comparer leurs aires.

[IMAGE_1]

1. Découper dans R la bande verticale de droite délimitée par les pointillés, la tourner et la placer à droite de la partie basse du morceau restant. Quelle figure obtient-on ? Que peut-on conclure pour les aires de R et L ?
2. Comparer l'aire de R à celle de S par superposition. En déduire la comparaison des aires de L et S.
3. Quelles précautions faut-il prendre pour que le découpage et le déplacement conservent l'aire ?
''',[
('Transformer sans changer la quantité de papier','Découper puis déplacer les mêmes morceaux, sans les étirer.', [('Recomposer','La partie restante et la bande tournée recouvrent exactement L. Il ne manque rien et les morceaux ne se superposent pas.'+'\n\n[IMAGE_2]')],'R et L ont la même aire.'),
('Superposer avec un bord commun','Poser le calque de R sur S en alignant leurs bords gauches et leurs bases.', [('Comparer','R est entièrement dans S, qui dépasse à droite. L’aire de R est plus petite que celle de S. Comme L a la même aire que R, L a aussi une aire plus petite que S.')],'Aire de R = aire de L < aire de S.'),
('Conserver tous les morceaux','L’aire dépend de la surface utilisée, pas de la forme du contour.', [('Précautions','Utiliser chaque morceau une fois, sans étirement, sans trou et sans chevauchement pour recouvrir la figure d’arrivée.')],'Tous les morceaux, une seule fois, sans trou ni chevauchement.')],['Même aire pour R et L.','R et L ont une aire plus petite que S.','Utiliser tous les morceaux sans perte, trou ni chevauchement.'],'Une surface plus longue ou d’une autre forme n’a pas forcément une plus grande aire.')

ex(4468,'Découverte - Compter un pavage en centimètres carrés','easy',r'''
La surface grisée est pavée de carrés de 1 cm de côté. Un de ces carrés sert d'unité d'aire. La figure peut être réduite à l'écran : utiliser l'unité annoncée.

[IMAGE_1]

1. Compter les carreaux gris rangée par rangée, puis donner le nombre total.
2. Donner l'aire de la surface avec la bonne unité. Expliquer pourquoi cette unité n'est pas le centimètre.
3. On dispose à la place de petits triangles identiques valant chacun un demi-carreau. Combien en faudrait-il pour recouvrir la même surface sans trou ni chevauchement ?
''',[
('Organiser le comptage','Une rangée après l’autre évite les oublis.', [('Trois rangées',r'On compte 5 carreaux en bas, 5 au milieu et 3 en haut : $5+5+3=13$.'+'\n\n[IMAGE_2]')],'13 carreaux.'),
('Nommer l’unité de surface','Chaque carreau est un carré de 1 cm de côté.', [('Centimètres carrés',r'Un tel carré a une aire de $1\ \mathrm{cm}^2$. Treize de ces carrés donnent $13\ \mathrm{cm}^2$. Le cm mesure une longueur, pas une aire.')],r'$13\ \mathrm{cm}^2$.'),
('Changer l’unité de pavage','Deux demi-carreaux recouvrent un carreau entier.', [('Triangles',r'Il faut deux triangles par carreau : $13\times2=26$ triangles.')],'26 petits triangles.')],['13 carreaux.',r'$13\ \mathrm{cm}^2$.','26 triangles.'],'Compter le contour ne donne pas l’aire : ici, on compte les carrés qui couvrent l’intérieur.')

ex(4470,'Découverte - Nommer le sommet et les côtés d’un angle','easy',r'''
L'ouverture marquée par un arc est aussi désignée par la petite lettre a. Les traits indiquent les directions des côtés ; on peut les prolonger.

[IMAGE_1]

1. Quel est le sommet de l'angle ? Nommer ses côtés avec les demi-droites correspondantes.
2. Écrire deux noms de cet angle avec les lettres A, B et C. Donner aussi une notation avec le sommet seul et une avec la lettre minuscule.
3. On prolonge le trait passant par A, sans changer sa direction. L'angle devient-il plus grand ? Expliquer.
''',[
('Repérer l’origine commune','Le sommet est le point d’où partent les deux côtés.', [('Sommet et directions','Le sommet est B. Les côtés sont les demi-droites [BA) et [BC).')],'Sommet B ; côtés [BA) et [BC).'),
('Placer le sommet au milieu','Avec trois lettres, celle du sommet est au milieu sous le chapeau.', [('Quatre notations',r'On peut écrire $\widehat{ABC}$ ou $\widehat{CBA}$. Sans ambiguïté au sommet B, on peut écrire $\widehat{B}$. Le dessin nomme aussi l’ouverture $\widehat{a}$.'+'\n\n[IMAGE_2]')],r'$\widehat{ABC}$, $\widehat{CBA}$, $\widehat{B}$ ou $\widehat{a}$.'),
('Distinguer ouverture et longueur','Un côté de l’angle est une demi-droite ; le trait n’en montre qu’une partie.', [('Prolongement','Le trait devient plus long, mais sa direction ne change pas. Les deux côtés gardent la même ouverture.')],'Non ; l’angle ne change pas.')],['B ; [BA) et [BC).',r'$\widehat{ABC}$, $\widehat{CBA}$, $\widehat{B}$, $\widehat{a}$.','Non : prolonger un côté ne change pas l’ouverture.'],'Ne pas prendre A pour le sommet parce que son nom est écrit en premier : dans ABC, le sommet est B.')

ex(4472,'Entraînement - Réunir les demi-carreaux','medium',r'''
Chaque carreau du quadrillage a une aire de $1\ \mathrm{cm}^2$. La surface grisée comprend une partie basse et des pointes triangulaires au-dessus. Chaque pointe occupe exactement la moitié de son carreau.

[IMAGE_1]

1. Compter les carreaux entiers et les demi-carreaux gris.
2. Donner l'aire totale en réunissant les moitiés. Justifier l'écriture à virgule du résultat.
3. Quelle aire minimale faut-il ajouter pour atteindre $8\ \mathrm{cm}^2$ ? Proposer où ajouter cette petite surface sur le dessin.
''',[
('Séparer entiers et moitiés','Compter les deux rangées basses, puis les pointes.', [('Comptage','Les deux rangées basses font 6 carreaux entiers. Il y a 3 pointes, donc 3 demi-carreaux.')],'6 carreaux entiers et 3 demi-carreaux.'),
('Former des paires de moitiés','Deux demi-carreaux font un carreau entier.', [('Aire',r'Deux pointes font un carreau ; la troisième fait un demi-carreau. Total : $6+1+0{,}5=7{,}5\ \mathrm{cm}^2$.'+'\n\n[IMAGE_2]')],r'$7{,}5\ \mathrm{cm}^2$.'),
('Compléter à huit','Chercher la quantité manquante.', [('Ajout',r'$8-7{,}5=0{,}5\ \mathrm{cm}^2$. On peut ajouter l’autre moitié d’un des carreaux du haut pour le remplir.')],r'Un demi-carreau, soit $0{,}5\ \mathrm{cm}^2$.')],['6 entiers et 3 moitiés.',r'$7{,}5\ \mathrm{cm}^2$.',r'$0{,}5\ \mathrm{cm}^2$ à ajouter.'],'Trois moitiés ne valent pas trois carreaux : elles valent un carreau et demi.')

ex(4473,'Entraînement - Encadrer une aire à bord courbe','medium',r'''
Le disque est dessiné sur un quadrillage de six rangées et six colonnes. Chaque carreau a une aire de $1\ \mathrm{cm}^2$. On cherche un encadrement, sans calculer l'aire exacte du disque.

[IMAGE_1]

1. Compter les carreaux entièrement à l'intérieur du disque. Quelle limite cela donne-t-il pour son aire ?
2. Compter tous les carreaux que le disque occupe au moins en partie. Combien de carreaux entiers suffisent donc pour le recouvrir ?
3. Donner un encadrement de l'aire du disque en cm². Pourquoi le premier comptage seul ne donne-t-il pas l'aire exacte ?
''',[
('Chercher une limite inférieure','Les carreaux complets ne couvrent qu’une partie du disque.', [('Intérieur','Il y a 12 carreaux entièrement à l’intérieur. L’aire du disque est au moins égale à l’aire de ces 12 carreaux.')],r'Au moins $12\ \mathrm{cm}^2$.'),
('Recouvrir aussi les bords','Inclure les carreaux occupés en partie, sans les compter deux fois.', [('Recouvrement',r'Sur les 36 carreaux, seuls les quatre coins ne sont pas touchés : $36-4=32$ carreaux recouvrent le disque.'+'\n\n[IMAGE_2]')],'32 carreaux suffisent au recouvrement.'),
('Réunir les deux limites','L’aire est entre le pavage intérieur et le recouvrement extérieur.', [('Encadrement',r'L’aire est comprise entre $12\ \mathrm{cm}^2$ et $32\ \mathrm{cm}^2$. Des morceaux de carreaux restent le long du bord ; ils ne sont pas tous des demi-carreaux et ne sont pas comptés par la seule limite inférieure.')],r'Entre 12 et $32\ \mathrm{cm}^2$.')],[r'Au moins $12\ \mathrm{cm}^2$.','32 carreaux.',r'Entre 12 et $32\ \mathrm{cm}^2$ ; ce sont des limites.'],'Un bord courbe ne partage pas forcément un carreau en deux moitiés égales.')

ex(4475,'Entraînement - Comparer des ouvertures orientées autrement','medium',r'''
Trois angles sont repérés par les lettres minuscules x, y et z. Les dessins n'ont pas la même orientation et les traits n'ont pas tous la même longueur. On peut décalquer les angles ou fabriquer un gabarit pour les comparer.

[IMAGE_1]

1. Expliquer comment superposer correctement deux angles avec un calque ou un gabarit.
2. Ranger les trois angles du moins ouvert au plus ouvert. Justifier avec les ouvertures, pas avec les longueurs dessinées.
3. Classer chacun comme aigu, droit ou obtus en utilisant le coin droit de l'équerre. Que changerait une rotation du dessin ?
''',[
('Aligner avant de comparer','Placer sommet sur sommet, puis faire coïncider un côté.', [('Gabarit','Décalquer le sommet et les deux côtés. Tourner le gabarit jusqu’à aligner un côté avec celui de l’autre angle ; comparer les deux côtés restants.')],'Superposer les sommets et un côté, puis comparer l’ouverture.'),
('Comparer les trois ouvertures','Une rotation du calque permet de comparer les orientations différentes.', [('Ordre',r'L’ouverture de $\widehat{x}$ est plus petite que celle de $\widehat{z}$, elle-même plus petite que celle de $\widehat{y}$.'+'\n\n[IMAGE_2]')],r'$\widehat{x}<\widehat{z}<\widehat{y}$.'),
('Utiliser l’angle droit comme repère','Une équerre permet de confirmer le classement.', [('Trois angles',r'$\widehat{x}$ et $\widehat{z}$ sont aigus. $\widehat{y}$ est obtus. Aucun n’est droit. Une rotation conserve toutes les ouvertures.')],'x et z : aigus ; y : obtus. Une rotation ne change rien.')],['Superposer les sommets et un côté.',r'$\widehat{x}<\widehat{z}<\widehat{y}$.','x et z aigus ; y obtus ; rotations sans effet.'],'Un angle aux traits plus longs peut être moins ouvert qu’un autre : seule l’ouverture compte.')

ex(4480,'Problème - Contrôler les angles d’un panneau','hard',r'''
On doit repérer les angles d'un panneau ABCD. Le dessin est à décalquer pour utiliser un gabarit ; une équerre peut aussi être posée contre les côtés.

[IMAGE_1]

1. Repérer les angles droits et nommer leurs sommets. Expliquer comment l'équerre permet de vérifier.
2. Classer les deux autres angles comme aigus ou obtus. Justifier en les comparant au coin droit de l'équerre.
3. Les angles en A et D sont-ils égaux même si les traits dessinés autour d'eux n'ont pas les mêmes longueurs ? Expliquer avec un gabarit.
''',[
('Tester les sommets','Superposer le sommet et un bord de l’équerre à chaque angle.', [('Angles droits',r'Le coin droit s’ajuste exactement en A et en D : $\widehat{DAB}$ et $\widehat{CDA}$ sont droits.'+'\n\n[IMAGE_2]')],'Angles droits en A et D.'),
('Comparer les deux autres ouvertures','Regarder la position du second côté par rapport au bord droit.', [('B et C','En B, l’ouverture est plus petite qu’un angle droit : aigu. En C, elle est plus grande qu’un angle droit : obtus.')],'En B : aigu ; en C : obtus.'),
('Comparer des angles de même nature','Un gabarit d’angle droit convient dans les deux cas.', [('Égalité','Les angles de sommet A et D se superposent au même coin droit. Ils sont égaux ; les longueurs des traits ne changent pas l’ouverture.')],'Oui ; les deux angles sont droits et égaux.')],['A et D.','B aigu ; C obtus.','Oui ; même angle droit.'],'Ne pas utiliser la longueur d’un côté du panneau comme mesure de l’angle.')

ex(4476,'Problème - Une même aire et des contours différents','hard',r'''
Chaque carreau représente un carré de 1 cm de côté. Le rectangle R est une bande de six carreaux ; le rectangle T possède deux rangées de trois carreaux.

[IMAGE_1]

1. Comparer les aires de R et T et les donner en cm².
2. Calculer les deux périmètres en suivant les quatre côtés de chaque rectangle.
3. Sami affirme : « Une même aire donne toujours un même périmètre. » Son affirmation est-elle vraie ? Utiliser les deux figures pour justifier.
''',[
('Compter l’intérieur','Les carreaux ont la même unité d’aire.', [('Deux pavages',r'R couvre 6 carreaux. T couvre $3+3=6$ carreaux.'+'\n\n[IMAGE_2]')],r'Les deux aires valent $6\ \mathrm{cm}^2$.'),
('Suivre le contour entier','Un côté de carreau mesure 1 cm.', [('Deux contours',r'R : $6+1+6+1=14$ cm. T : $3+2+3+2=10$ cm.')],'R : 14 cm ; T : 10 cm.'),
('Construire un contre-exemple','Deux figures suffisent à réfuter une affirmation qui dit « toujours ».', [('Conclusion','R et T ont la même aire de 6 cm², mais des périmètres différents : 14 cm et 10 cm.')],'Non : même aire, mais pas le même périmètre.')],[r'$6\ \mathrm{cm}^2$ chacun.','14 cm ; 10 cm.','Sami a tort : ces deux rectangles forment un contre-exemple.'],'L’aire compte les carreaux à l’intérieur ; le périmètre compte des longueurs sur le bord.')

ex(4479,'Problème - Doubler un côté et observer le pavage','hard',r'''
Un petit carré contient deux carreaux sur chaque côté. Un grand carré contient quatre carreaux sur chaque côté. Les carreaux ont tous la même aire, utilisée comme unité.

[IMAGE_1]

1. Donner l'aire du petit carré en comptant les carreaux.
2. Donner l'aire du grand carré. Combien de copies du petit carré peut-on y placer sans trou ni chevauchement ?
3. Le côté a doublé. L'aire a-t-elle seulement doublé ? Justifier avec le dessin et les deux nombres trouvés.
''',[
('Compter les rangées','Deux rangées contiennent chacune deux carreaux.', [('Petit carré',r'$2+2=4$ carreaux.')],'4 carreaux.'),
('Paver le grand carré','Quatre rangées contiennent chacune quatre carreaux.', [('Grand carré',r'$4+4+4+4=16$ carreaux. On y place quatre copies du petit carré : deux en bas et deux en haut.'+'\n\n[IMAGE_2]')],'16 carreaux ; quatre copies du petit carré.'),
('Comparer les résultats','Utiliser les pavages plutôt qu’une formule à mémoriser.', [('Agrandissement',r'Le double de 4 serait 8, mais le grand carré contient 16 carreaux : $4\times4=16$. L’aire a été multipliée par quatre.')],'Non ; l’aire est multipliée par quatre.')],['4 carreaux.','16 carreaux ; 4 copies.','L’aire quadruple.'],'Doubler le nombre de carreaux sur chaque côté change à la fois les rangées et les colonnes.')

ex(4481,'Synthèse - Choisir une pièce avec deux conditions','hard',r'''
Chaque carreau des deux dessins a une aire de $1\ \mathrm{cm}^2$. Une pièce doit avoir une aire au plus égale à $5\ \mathrm{cm}^2$ et l'angle marqué doit être aigu. La pièce P est rectangulaire. La pièce Q est triangulaire ; ses moitiés de carreaux sont exactes.

[IMAGE_1]

1. Déterminer les aires de P et Q en comptant les carreaux entiers et les demi-carreaux.
2. Classer les angles marqués à l'aide d'une équerre ou d'un gabarit. Quelle pièce respecte les deux conditions ?
3. On prolonge les deux côtés de l'angle marqué de Q sans changer leurs directions. Faut-il changer son classement ? Expliquer précisément ce qui reste identique.
''',[
('Compter avec une même unité','Réunir les demi-carreaux deux par deux.', [('Deux aires',r'P contient 6 carreaux. Q contient 3 carreaux entiers et 3 demi-carreaux : $3+1+0{,}5=4{,}5$ carreaux.'+'\n\n[IMAGE_2]')],r'P : $6\ \mathrm{cm}^2$ ; Q : $4{,}5\ \mathrm{cm}^2$.'),
('Vérifier les deux conditions','Il faut une aire suffisamment petite et un angle aigu.', [('Choix',r'L’angle marqué de P est droit ; celui de Q est aigu. P a une aire trop grande. Q a une aire de $4{,}5\ \mathrm{cm}^2$, inférieure à $5\ \mathrm{cm}^2$, et l’angle demandé : Q convient.')],'Choisir Q.'),
('Distinguer les traits des directions','Prolonger n’ajoute aucune ouverture entre les demi-droites.', [('Angle conservé','Les deux directions et le sommet restent les mêmes. Seule la portion dessinée des côtés est plus longue : l’angle reste aigu.')],'Non ; l’angle de Q reste aigu.')],[r'P : $6\ \mathrm{cm}^2$ ; Q : $4{,}5\ \mathrm{cm}^2$.','Q.','L’angle reste aigu : même sommet et mêmes directions.'],'Vérifier les deux conditions : une bonne aire seule ne suffit pas, et prolonger un trait ne change pas l’angle.')
doc('exercices.txt','\n\n===\n\n'.join(EX)+'\n\n===')
doc('exercices_retires.txt','''4469 — Première variante d’agrandissement regroupée dans l’investigation complète 4479.
4471 — Première variante aire et contour fusionnée dans 4476 ; synthèse réécrite dans 4481.
4474 — Deuxième variante d’agrandissement regroupée dans 4479.
4477 — Troisième variante de pavage fusionnée dans 4468 et 4472.
4478 — Troisième surface en L fusionnée dans 4468 ; encadrement d’une aire courbe ajouté dans 4473.
''')
