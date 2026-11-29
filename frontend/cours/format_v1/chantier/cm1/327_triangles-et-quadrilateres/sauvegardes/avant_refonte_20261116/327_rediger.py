from pathlib import Path
D=Path(__file__).resolve().parent
def doc(n,s):(D/n).write_text(s.strip()+'\n',encoding='utf8')
doc('cours_328.txt',r'''
Titre: Triangles et quadrilatères

<!-- optitab:1 -->
::: objectifs
- Reconnaître, décrire et coder les triangles et quadrilatères usuels.
- Utiliser leurs propriétés de côtés et d'angles.
- Reproduire sur papier quadrillé, pointé et uni.
- Construire avec les instruments et vérifier un assemblage.
:::

## I. Décrire le contour d'une figure

Pour expliquer la forme d'une pièce de mosaïque, dire « elle est penchée » ne suffit pas. Il faut décrire ses côtés et ses angles.

::: definition Polygone, côtés et sommets
Un **polygone** est une figure plane fermée dont le contour est formé de segments. Ces segments sont ses **côtés** ; leurs extrémités sont ses **sommets**. Deux côtés qui se rejoignent forment un angle au sommet commun.

Un **triangle** a trois côtés et trois sommets. Un **quadrilatère** en a quatre. Un cercle n'est pas un polygone : son contour est courbe.
:::

[IMAGE_1]

::: notation Nommer dans l'ordre
Pour nommer le quadrilatère ABCD, parcourir son contour dans l'ordre A, B, C, D. Ses côtés sont [AB], [BC], [CD] et [DA]. Ses **diagonales**, [AC] et [BD], joignent les sommets opposés. Une diagonale ne fait pas partie du contour.
:::

## II. Les triangles usuels

::: definition Trois propriétés à connaître
Un triangle **rectangle** possède un angle droit. Un triangle **isocèle** possède deux côtés de même longueur. Un triangle **équilatéral** possède trois côtés de même longueur.

Dans un triangle isocèle, le sommet où se rejoignent les côtés égaux est le **sommet principal** ; le côté opposé est la **base**.
:::

[IMAGE_2]

::: propriete Les angles aussi donnent des informations
Les deux angles à la base d'un triangle isocèle sont égaux. Les trois angles d'un triangle équilatéral sont égaux. On peut comparer ces ouvertures avec un gabarit, sans leur attribuer de mesure en degrés.

Un triangle peut être à la fois rectangle et isocèle : les deux propriétés sont compatibles. Un triangle équilatéral est aussi isocèle, puisqu'il possède bien deux côtés égaux.
:::

::: methode Construire un triangle
Pour un triangle rectangle, construire d'abord l'angle droit à l'équerre, puis reporter les longueurs sur ses côtés et joindre les extrémités.

Pour un triangle équilatéral de côté 3 cm : tracer [BC] de 3 cm ; tracer deux arcs de rayon 3 cm, de centres B et C ; choisir leur intersection A ; tracer [AB] et [AC]. Pour un triangle isocèle, le rayon commun des deux arcs est la longueur des côtés égaux, qui peut différer de la base.
:::

[IMAGE_3]

::: attention Les codes ne disent que ce qu'ils affirment
Deux traits identiques indiquent des côtés égaux ; un petit carré indique un angle droit. L'absence de code ne prouve pas que les côtés sont différents. Il faut alors des données ou un contrôle avec les instruments.
:::

## III. Rectangle, losange et carré

::: definition Trois quadrilatères usuels
Le **rectangle** a quatre angles droits. Ses côtés opposés sont de même longueur. On appelle usuellement **longueur** la dimension la plus grande et **largeur** la plus petite.

Le **losange** a quatre côtés de même longueur. Il n'a pas forcément d'angle droit.

Le **carré** a quatre angles droits et quatre côtés de même longueur. Il est donc à la fois un rectangle et un losange.
:::

[IMAGE_4]

::: propriete Côtés opposés et angles
Dans un rectangle, un losange ou un carré, les côtés opposés sont parallèles deux à deux. Les quatre angles d'un rectangle ou d'un carré sont égaux : ils sont droits. Dans un losange, les angles opposés sont égaux ; deux angles voisins ne sont pas forcément égaux.
:::

::: methode Reconnaître et justifier
1. Compter les côtés et repérer les sommets.
2. Lire les codes, puis mesurer les longueurs avec la règle graduée ou les comparer au compas.
3. Contrôler les angles avec l'équerre ; comparer les autres ouvertures avec un gabarit si nécessaire.
4. Relier les propriétés à une définition : « C'est un rectangle car ce quadrilatère a quatre angles droits. »
:::

::: exemple Réfuter une affirmation
Un quadrilatère possède quatre angles droits, mais deux côtés voisins mesurent 8 cm et 5 cm. C'est un rectangle, mais ce n'est pas un carré : ses quatre côtés n'ont pas la même longueur. Tourner la feuille ne change ni ses angles ni ses longueurs.
:::

## IV. Préparer, reproduire et construire

::: methode Trois supports
Sur **papier quadrillé**, repérer les sommets en comptant les intervalles, puis les joindre. Compter les carreaux, pas les traits. Une diagonale de carreau n'a pas la longueur de son côté.

Sur **papier pointé**, repérer les sommets par rapport aux lignes et colonnes de points. Compter les intervalles entre les points ; quatre intervalles utilisent cinq points alignés.

Sur **papier uni**, préparer un croquis à main levée, noter les données et les codes, puis utiliser règle graduée, équerre et compas. Le croquis explique ; la construction respecte les mesures. Contrôler toutes les contraintes à la fin.
:::

[IMAGE_5]

::: methode Construire un rectangle ou un carré
Pour un rectangle de 8 cm sur 2 cm, tracer [AB] de 8 cm. Construire les perpendiculaires à (AB) en A et B. Du même côté de (AB), placer D à 2 cm de A et C à 2 cm de B. Joindre D à C et contrôler les quatre angles droits et les côtés opposés.

Pour un carré, utiliser la même méthode avec quatre longueurs égales, même si le premier côté est incliné. Coder les angles droits et les égalités de longueurs demandées.
:::

::: exemple Une figure composée
Construire un carré de côté 8 cm, puis le cercle ayant l'un de ses côtés pour diamètre. Construire d'abord le carré ; placer le milieu du côté choisi ; il devient le centre du cercle. Le rayon est $8\div2=4$ cm. Le centre n'est pas un sommet du carré.
:::

[IMAGE_6]

::: retenir
Le nom d'une figure dépend de ses propriétés. Les instruments et les codes permettent de justifier. Préparer un croquis, construire dans l'ordre, puis contrôler côtés, angles et emplacement des points.
:::
''')
doc('fiche_266.txt',r'''
Titre: Triangles et quadrilatères

<!-- optitab:1 -->
::: definition Triangles
Trois côtés, trois sommets. **Rectangle** : un angle droit. **Isocèle** : deux côtés égaux et deux angles à la base égaux. **Équilatéral** : trois côtés égaux et trois angles égaux. Un triangle peut être rectangle et isocèle.
:::

::: definition Quadrilatères
Quatre côtés, quatre sommets. **Rectangle** : quatre angles droits. **Losange** : quatre côtés égaux. **Carré** : les deux propriétés ; il est aussi rectangle et losange. Leurs côtés opposés sont parallèles ; dans un rectangle, ils sont égaux. Dans un losange, les angles opposés sont égaux.
:::

[IMAGE_1]

::: notation Diagonales
Elles joignent deux sommets opposés. Dans ABCD nommé dans l'ordre du contour : [AC] et [BD]. Elles ne sont pas des côtés.
:::

::: methode Reproduire et construire
Préparer un croquis et ses codes. Sur quadrillage ou papier pointé, compter les **intervalles**. Sur papier uni, utiliser règle graduée, équerre et compas. Vérifier longueurs et angles. L'orientation de la feuille ne change pas la nature d'une figure.
:::

::: attention
Un dessin sans code ne prouve pas une inégalité. Quatre côtés égaux ne suffisent pas à garantir un carré : vérifier aussi les angles droits.
:::
''')
EX=[]
def ex(id,t,d,s,qs,ans,err):
 st=[]
 for j,(h,m,steps,res) in enumerate(qs,1):
  st += [f'## Question {j} : {h}','','::: methode',m,':::','']
  for sh,body in steps:st+=['::: etape '+sh,body,':::','']
  st+=['::: resultat',res,':::','']
 EX.append(f'=== {t}\nId: {id}\nDifficulté: {d}\n\nÉnoncé:\n<!-- optitab:1 -->\n'+s.strip()+'\n\nÉtapes:\n<!-- optitab:1 -->\n'+'\n'.join(st)+'\n::: attention Erreur fréquente\n'+err+'\n:::\n\nSolution:\n<!-- optitab:1 -->\n'+'\n'.join(f'{j}. {a}' for j,a in enumerate(ans,1)))
ex(4512,'Découverte - Lire les propriétés des triangles','easy',r'''
Les trois triangles sont codés ; les codes de longueur d'un triangle se lisent seulement dans ce triangle.

[IMAGE_1]

1. Nommer le triangle 1 grâce à son angle, le triangle 2 grâce à ses côtés, puis le triangle 3 de la façon la plus précise possible. Justifier.
2. Dans quels triangles peut-on affirmer une égalité de deux ou trois angles ? Expliquer comment comparer ces ouvertures avec un gabarit.
3. Un autre triangle n'a aucun code. Peut-on affirmer qu'il n'est ni rectangle ni isocèle ? Quels instruments permettraient de vérifier ?
''',[
('Relier les codes aux définitions','Lire chaque triangle séparément.',[('Trois noms','Le 1 a un angle droit : il est rectangle. Le 2 possède deux côtés codés égaux : il est isocèle. Le 3 possède trois côtés codés égaux : il est équilatéral.')],'1 rectangle ; 2 isocèle ; 3 équilatéral.'),
('Comparer les angles','Utiliser les propriétés des triangles et un gabarit.',[('Angles égaux','Dans le 2, les angles à la base, aux extrémités du côté non codé, sont égaux. Dans le 3, les trois angles sont égaux. Décalquer une ouverture, puis superposer son sommet et un côté avec ceux de l’autre angle : l’autre côté doit aussi coïncider. Les données du 1 ne permettent pas d’affirmer deux angles égaux.\n\n[IMAGE_2]')],'Deux angles égaux dans le 2 ; trois dans le 3.'),
('Distinguer absence de code et preuve','Un code absent ne donne pas une propriété contraire.',[('Contrôle','On manque d’informations. Vérifier chaque angle à l’équerre et comparer les côtés au compas ou à la règle graduée. Un triangle rectangle peut aussi être isocèle.')],'Non ; équerre et compas ou règle graduée.')],['1 rectangle ; 2 isocèle ; 3 équilatéral.','Deux angles à la base égaux dans le 2 ; trois angles égaux dans le 3.','Non ; contrôler angles et longueurs.'],'Ne pas attribuer la même longueur à des côtés de triangles différents parce que leurs codes se ressemblent.')
ex(4515,'Découverte - Classer sans se fier à l’orientation','easy',r'''
Les données et les codes décrivent les figures : 1 a quatre angles droits et des côtés de 6 cm et 3 cm ; 2 a quatre côtés égaux et aucun angle droit ; 3 a quatre côtés égaux et quatre angles droits.

[IMAGE_1]

1. Donner le nom le plus précis de chacune et justifier. La figure 3 est-elle aussi un rectangle et un losange ?
2. Pour chacune, quelles relations connaît-on entre les côtés opposés ? Quelles égalités d'angles connaît-on ?
3. Dans la figure 1 nommée ABCD dans l'ordre, citer les côtés, les diagonales, la longueur et la largeur. Pourquoi n'est-ce pas un carré ?
''',[
('Utiliser les définitions','Examiner à la fois côtés et angles.',[('Classement','1 : rectangle non carré, car quatre angles sont droits mais 6 cm et 3 cm sont différents. 2 : losange non carré, car quatre côtés sont égaux mais aucun angle n’est droit. 3 : carré ; ses quatre angles droits en font aussi un rectangle et ses quatre côtés égaux un losange.')],'1 rectangle ; 2 losange ; 3 carré, aussi rectangle et losange.'),
('Énoncer les propriétés utiles','Distinguer angles voisins et angles opposés.',[('Relations','Dans les trois figures, les côtés opposés sont parallèles et de même longueur. Dans le losange et le carré, les quatre côtés sont égaux. Les quatre angles du rectangle et du carré sont droits donc égaux. Dans le losange 2, les angles opposés sont égaux deux à deux.\n\n[IMAGE_2]')],'Côtés opposés parallèles et égaux ; angles droits dans 1 et 3, angles opposés égaux dans 2.'),
('Parcourir le contour','Une diagonale relie des sommets opposés.',[('Vocabulaire','Côtés : [AB], [BC], [CD], [DA]. Diagonales : [AC] et [BD]. Longueur 6 cm ; largeur 3 cm. Un carré aurait quatre côtés égaux ; ici deux dimensions sont différentes.')],'Quatre côtés ; diagonales [AC] et [BD] ; longueur 6 cm, largeur 3 cm ; pas un carré.')],['Rectangle non carré ; losange non carré ; carré, aussi rectangle et losange.','Côtés opposés parallèles et égaux ; propriétés des angles selon la figure.','[AB], [BC], [CD], [DA] ; [AC] et [BD] ; 6 cm et 3 cm.'],'Un carré tourné reste un carré. « Posé sur une pointe » n’est pas une définition du losange.')
ex(4513,'Découverte - Coder puis comparer des angles','easy',r'''
Sur papier uni, on veut un triangle MNP avec MN = MP = 5 cm et NP = 6 cm. Le croquis ne donne pas encore les codes.

[IMAGE_1]

1. Faire un croquis à main levée et ajouter les codes de longueur. Donner le sommet principal et la base. Pourquoi ne pas coder les trois côtés égaux ?
2. Construire ce triangle avec une règle et un compas. Expliquer comment placer M et quels arcs laisser visibles.
3. Comparer les angles en N et P avec un gabarit sur la construction. Quelle propriété confirme-t-on ? Calculer le périmètre.
''',[
('Traduire les données','Un même code signifie une même longueur.',[('Croquis','Coder [MN] et [MP] avec le même trait. M est le sommet principal ; [NP] est la base. NP mesure 6 cm, alors que les autres côtés mesurent 5 cm : ne pas lui ajouter le même code.')],'Triangle isocèle en M ; base [NP] ; MN = MP.'),
('Reporter deux fois la même distance','Le compas impose les deux côtés de 5 cm.',[('Construction','Tracer [NP] de 6 cm. Régler le compas à 5 cm et tracer un arc de centre N puis un arc de centre P, du même côté de (NP). Leur intersection donne M. Tracer [MN] et [MP], laisser les arcs et coder les deux côtés égaux.\n\n[IMAGE_2]')],'Deux arcs de rayon 5 cm ; triangle isocèle construit.'),
('Vérifier et additionner le contour','Le gabarit compare les ouvertures, la règle mesure les côtés.',[('Angles','Décalquer l’angle en N ; le superposer à l’angle en P en alignant sommet et un côté. L’autre côté coïncide : les deux angles à la base sont égaux.'),('Périmètre',r'Le contour a trois côtés : $5+5+6=16$ cm.')],'Angles en N et P égaux ; périmètre 16 cm.')],['Codes sur [MN] et [MP] ; sommet M ; base [NP].','Base 6 cm ; deux arcs de rayon 5 cm.','Angles à la base égaux ; 16 cm.'],'Comparer les ouvertures des angles, sans tenir compte de la longueur des traits qui les dessinent.')
ex(4514,'Entraînement - Organiser une construction au compas','medium',r'''
On veut construire un triangle équilatéral ABC de côté 5 cm. Voici quatre actions : a) joindre A à B et C ; b) tracer [BC] de 5 cm ; c) tracer deux arcs de centres B et C avec l'ouverture réglée ; d) ouvrir le compas à 5 cm.

[IMAGE_1]

1. Remettre les quatre actions dans l'ordre et expliquer pourquoi la première est nécessaire.
2. Exécuter le programme. Nommer A l'intersection choisie au-dessus de la base ; laisser les arcs et coder les égalités.
3. Justifier les trois longueurs et les trois angles égaux. Un compas ouvert à 4 cm donnerait-il le triangle demandé ?
''',[
('Respecter les dépendances','Une action utilise des points ou un réglage déjà préparés.',[('Ordre','Il faut d’abord [BC] et ses extrémités, puis régler le compas ; les arcs placent A avant les derniers côtés. L’ordre est b, d, c, a.')],'b, d, c, a.'),
('Construire le troisième sommet','A doit être à 5 cm de B et de C.',[('Tracé','Tracer [BC] de 5 cm. Avec la même ouverture de 5 cm, tracer les deux arcs au-dessus de [BC]. Leur intersection est A. Joindre A à B et C et mettre le même code sur les trois côtés.\n\n[IMAGE_2]')],'Triangle ABC équilatéral de côté 5 cm.'),
('Contrôler les contraintes','Chaque arc fixe une distance à son centre.',[('Justification','BC vaut 5 cm par le premier tracé. AB et AC valent 5 cm grâce aux arcs. Les trois côtés sont donc égaux : le triangle est équilatéral et ses trois angles sont égaux. Avec un rayon de 4 cm, AB et AC vaudraient 4 cm mais BC resterait à 5 cm : ce serait un triangle isocèle, pas le triangle demandé.')],'Trois côtés de 5 cm et trois angles égaux ; rayon 4 cm incorrect.')],['b, d, c, a.','Base et deux arcs de 5 cm, puis les côtés et codes.','Équilatéral ; 4 cm ne convient pas.'],'Ne pas changer l’ouverture entre les deux arcs, ni choisir leur intersection avant d’avoir tracé les arcs.')
ex(4517,'Entraînement - Construire un angle avant les côtés','medium',r'''
Construire sur papier uni un triangle RST rectangle en R, avec RS = 8 cm et RT = 6 cm. Le croquis prépare les données, sans être un dessin à mesurer sur l'écran.

[IMAGE_1]

1. Faire un croquis codé puis construire l'angle droit en R. Expliquer le placement de l'équerre.
2. Placer S et T à leurs distances, fermer le triangle et contrôler. Quels côtés sont perpendiculaires ?
3. Mesurer [ST] sur la construction, au millimètre près. Le triangle est-il aussi isocèle ? Justifier sans conclure seulement sur l'apparence.
''',[
('Commencer par la contrainte d’angle','L’équerre impose l’angle droit en R.',[('Préparation','Dessiner un croquis, indiquer 8 cm et 6 cm et coder l’angle en R. Tracer une demi-droite d’origine R. Poser le sommet de l’angle droit de l’équerre en R et un bord sur cette demi-droite ; tracer le second bord.')],'Deux directions perpendiculaires d’origine R.'),
('Reporter puis joindre','Les deux longueurs partent du sommet R.',[('Tracé','Placer S à 8 cm de R sur le premier côté et T à 6 cm sur le second. Tracer [ST]. Vérifier RS et RT avec la règle graduée et l’angle en R avec l’équerre. Les droites (RS) et (RT) sont perpendiculaires.\n\n[IMAGE_2]')],'RS = 8 cm, RT = 6 cm et angle droit en R.'),
('Mesurer sans introduire de formule','La réponse vient ici de la règle sur la construction.',[('Lecture','Sur une construction soignée, ST mesure environ 10 cm, soit 100 mm. Les côtés mesurent donc environ 8 cm, 6 cm et 10 cm : ils sont différents. Le triangle est rectangle et non isocèle.')],'ST environ 10 cm ; triangle non isocèle.')],['Angle droit en R à l’équerre.','Reporter 8 cm et 6 cm depuis R ; joindre S et T.','ST environ 10 cm ; non isocèle.'],'Ne pas placer les deux longueurs bout à bout : elles partent toutes les deux de R.')
ex(4519,'Entraînement - Construire et nommer un rectangle','medium',r'''
On veut un rectangle ABCD de longueur 7 cm et de largeur 3 cm, avec les sommets dans l'ordre du contour.

[IMAGE_1]

1. Préparer un croquis avec les longueurs et codes, puis construire le rectangle sur papier uni. Décrire les tracés à l'équerre.
2. Coder les angles et les égalités de longueur. Quelles paires de côtés sont parallèles ? Pourquoi le quatrième angle doit-il être contrôlé ?
3. Tracer les deux diagonales et les nommer. Un élève trace [AB] et [CD] comme « diagonales » : expliquer son erreur. Calculer le périmètre sans compter les diagonales.
''',[
('Préparer les quatre sommets','Construire les deux largeurs du même côté du premier segment.',[('Construction','Tracer [AB] de 7 cm. Construire en A et B des perpendiculaires à (AB). Sur ces droites, du même côté de (AB), placer D à 3 cm de A et C à 3 cm de B. Joindre C à D. Vérifier CD et les quatre angles.')],'Rectangle de 7 cm sur 3 cm.'),
('Contrôler avant de coder','Un code affirme une propriété vérifiée.',[('Propriétés','Coder quatre angles droits. Coder AB = CD = 7 cm et AD = BC = 3 cm avec deux codes distincts. Les droites (AB) et (CD) sont parallèles, ainsi que (AD) et (BC). Contrôler le dernier angle révèle une éventuelle imprécision de construction.')],'Quatre angles droits ; côtés opposés égaux et parallèles.'),
('Distinguer contour et intérieur','Une diagonale joint deux sommets opposés.',[('Segments','Tracer [AC] et [BD]. [AB] et [CD] sont des côtés : leurs extrémités sont voisines sur le contour.\n\n[IMAGE_2]'),('Tour',r'Le périmètre vaut $7+3+7+3=20$ cm. Les diagonales ne font pas partie du contour.')],'Diagonales [AC] et [BD] ; périmètre 20 cm.')],['Construire AB, puis les deux perpendiculaires et les deux largeurs de 3 cm.','Angles droits ; côtés opposés égaux et parallèles.','[AC] et [BD] ; 20 cm.'],'Placer les sommets dans l’ordre évite de confondre côté et diagonale.')
ex(4520,'Problème - Un carré incliné et son cercle','hard',r'''
Sur papier uni, tracer un segment [KL] de 6 cm incliné comme le croquis. Construire un carré KLMN d'un côté de ce segment, puis le cercle de diamètre [KL].

[IMAGE_1]

1. Construire le carré avec les instruments, sans prendre le bord de la feuille comme direction. Expliquer comment placer N et M.
2. Placer le centre O du cercle et le construire. Donner le rayon et justifier pourquoi le centre n'est pas K.
3. Coder le carré. Est-il encore un rectangle et un losange ? Le cercle entier est-il contenu dans le carré ? Expliquer avec les deux côtés de (KL).
''',[
('Prendre le segment comme repère','L’équerre suit le côté donné, quelle que soit son orientation.',[('Carré','Construire en K et L les perpendiculaires à (KL). Du même côté, placer N à 6 cm de K et M à 6 cm de L. Joindre M à N. Vérifier les quatre côtés de 6 cm et les quatre angles droits.')],'Carré KLMN de côté 6 cm.'),
('Utiliser le milieu du diamètre','Les extrémités du diamètre sont sur le cercle.',[('Cercle',r'Placer O au milieu de [KL] : $6\div2=3$ cm, donc OK = OL = 3 cm. Piquer en O et ouvrir jusqu’à K. Piquer en K ne conviendrait pas : K est sur le cercle, pas au centre.'+'\n\n[IMAGE_2]')],'Centre O, milieu de [KL] ; rayon 3 cm.'),
('Conserver les propriétés','Tourner un carré conserve ses longueurs et ses angles.',[('Nature et position','Coder les quatre côtés égaux et les quatre angles droits. Le carré est aussi un rectangle et un losange. Le cercle s’étend des deux côtés de (KL), tandis que le carré est d’un seul côté : une moitié du cercle est à l’extérieur.')],'Oui, rectangle et losange ; cercle non entièrement contenu.')],['Perpendiculaires en K et L, reports de 6 cm du même côté.','Centre au milieu de [KL] ; rayon 3 cm.','Carré aussi rectangle et losange ; une moitié du cercle est extérieure.'],'Le centre d’un cercle donné par son diamètre est le milieu de ce diamètre, pas une extrémité.')
ex(4521,'Problème - Fermer un losange au compas','hard',r'''
Deux côtés [AB] et [AD] de 5 cm sont déjà préparés, comme le croquis. L'angle en A n'est pas droit. On veut compléter le losange ABCD ; C doit être de l'autre côté de (BD) que A.

[IMAGE_1]

1. Avec un compas ouvert à 5 cm, expliquer puis construire le sommet C. Parmi les deux intersections des cercles, laquelle faut-il écarter ?
2. Fermer et coder le losange. Donner les égalités de côtés, les paires de côtés parallèles et les paires d'angles opposés égaux.
3. Est-ce un carré ? Justifier avec les données. Comment vérifier l'égalité des angles en B et D sans rapporteur ?
''',[
('Imposer les deux côtés manquants','C doit être à 5 cm de B et de D.',[('Arcs','Tracer un arc de centre B et un arc de centre D, de rayon 5 cm, de l’autre côté de (BD) que A. Leur intersection donne C. Les cercles complets passent aussi par A : écarter cette intersection, déjà utilisée.')],'C est la seconde intersection, différente de A.'),
('Coder les quatre côtés','Le compas reporte une même longueur.',[('Propriétés','Tracer [BC] et [CD] et coder AB = BC = CD = DA = 5 cm. Les côtés opposés sont parallèles : (AB) avec (CD), et (AD) avec (BC). Les angles opposés sont égaux : en A et C, puis en B et D.\n\n[IMAGE_2]')],'Quatre côtés de 5 cm ; côtés opposés parallèles ; angles opposés égaux.'),
('Chercher une propriété manquante','Un carré doit aussi avoir quatre angles droits.',[('Vérification','L’angle en A n’est pas droit : ce losange n’est pas un carré. Décalquer l’angle en B sur un gabarit et le superposer à l’angle en D en faisant coïncider sommet et côtés ; retourner le calque si nécessaire.')],'Pas un carré ; comparer les angles B et D avec un gabarit.')],['Seconde intersection des cercles de rayon 5 cm ; écarter A.','AB = BC = CD = DA ; côtés opposés parallèles, angles opposés égaux.','Non ; angle A non droit ; gabarit pour B et D.'],'Reprendre A comme sommet C donnerait une figure écrasée, pas un quadrilatère à quatre sommets distincts.')
ex(4524,'Problème - Reproduire sur trois supports','hard',r'''
Le modèle 1 est un rectangle ABCD avec sa diagonale [AC] sur quadrillage. Le modèle 2 est un triangle EFG sur papier pointé. Les points sont régulièrement espacés dans les deux directions. L'écran sert de modèle de repérage, pas de règle graduée.

[IMAGE_1]

1. Reproduire le modèle 1 à main levée sur un quadrillage, puis avec la règle. Décrire les déplacements de A à B, de B à C et de A à C en comptant les intervalles.
2. Reproduire le modèle 2 sur du papier pointé. Donner EF et EG en intervalles. Quel angle est droit ? Combien de points alignés faut-il pour quatre intervalles ?
3. Refaire les deux figures sur papier uni en prenant maintenant 1 intervalle pour 1 cm. Donner les dimensions et les instruments nécessaires, puis ajouter les codes utiles.
''',[
('Compter les carreaux','Un intervalle est l’espace entre deux lignes voisines.',[('Rectangle','De A à B : cinq intervalles vers la droite. De B à C : trois vers le haut. De A à C : cinq vers la droite et trois vers le haut. Placer D à la verticale de A et à l’horizontale de C. Joindre les quatre sommets et tracer [AC].')],'Rectangle de 5 intervalles sur 3, avec [AC].'),
('Compter entre les points','Le nombre d’espaces diffère du nombre de points.',[('Triangle','EF correspond à quatre intervalles horizontaux ; EG à trois verticaux. L’angle en E est droit. Quatre intervalles nécessitent cinq points alignés, puisque chaque espace est entre deux points voisins.\n\n[IMAGE_2]')],'EF : 4 intervalles ; EG : 3 ; angle droit en E ; 5 points.'),
('Adapter les outils au papier uni','Sans réseau, les instruments imposent longueurs et angles.',[('Reconstruction','Construire un rectangle de 5 cm sur 3 cm à la règle graduée et à l’équerre, puis [AC]. Construire un angle droit en E ; placer F à 4 cm de E et G à 3 cm de E, puis joindre F à G. Le compas peut reporter les longueurs. Coder les quatre angles droits du rectangle, ses côtés opposés égaux et l’angle droit du triangle.')],'Rectangle 5 cm sur 3 cm ; triangle rectangle de côtés EF = 4 cm et EG = 3 cm.')],['5 vers la droite ; 3 vers le haut ; diagonale : 5 et 3.','4 et 3 intervalles ; droit en E ; 5 points.','Règle graduée et équerre, compas pour reporter ; 5 × 3 cm et côtés 4 et 3 cm.'],'Ne pas compter les lignes ou les points à la place des intervalles. Une diagonale de carreau ne mesure pas un côté de carreau.')
ex(4522,'Synthèse - Construire un assemblage et son contour','hard',r'''
Construire sur papier uni un carré ABCD de côté 4 cm. Sur [AB], à l'extérieur du carré, construire un triangle équilatéral ABE. Le croquis initial montre uniquement le carré.

[IMAGE_1]

1. Préparer un croquis de l'ensemble avec les mesures et codes, puis construire le carré. Quels contrôles effectuer avant le triangle ?
2. Construire E au compas en gardant les arcs. Expliquer comment choisir entre les deux intersections et donner AE et BE.
3. Coder les propriétés de l'ensemble. Le contour extérieur est-il encore un quadrilatère ? Nommer ce contour dans l'ordre et calculer son périmètre sans compter le côté partagé.
''',[
('Préparer la figure qui sert d’appui','Le triangle utilise un côté du carré.',[('Carré','Faire le croquis avec le triangle à l’extérieur et les côtés de 4 cm. Construire [AB] de 4 cm, puis les perpendiculaires en A et B, du même côté. Reporter AD = BC = 4 cm et joindre D à C. Vérifier quatre côtés égaux et quatre angles droits.')],'Carré ABCD de côté 4 cm vérifié.'),
('Choisir l’intersection extérieure','Les deux distances EA et EB doivent valoir 4 cm.',[('Triangle','Tracer les arcs de centres A et B, de rayon 4 cm. Choisir leur intersection située de l’autre côté de (AB) que le carré : c’est E. Relier E à A et B et laisser les arcs. Chaque arc impose une longueur : AE = BE = AB = 4 cm.\n\n[IMAGE_2]')],'E extérieur au carré ; AE = BE = 4 cm.'),
('Suivre seulement la frontière extérieure','Le côté partagé est à l’intérieur de l’assemblage.',[('Codes et contour','Coder les quatre angles droits du carré et les égalités des six segments AB, BC, CD, DA, AE, BE, tous de 4 cm. Le contour se parcourt A, E, B, C, D, puis A : il comporte cinq côtés, c’est un pentagone, pas un quadrilatère.'),('Périmètre',r'Les cinq côtés extérieurs mesurent 4 cm : $4+4+4+4+4=20$ cm. [AB] est partagé à l’intérieur ; ne pas l’ajouter.')],'Contour A-E-B-C-D-A ; cinq côtés ; périmètre 20 cm.')],['Carré de côté 4 cm ; contrôler angles et longueurs.','Deux arcs de 4 cm ; choisir E hors du carré ; AE = BE = 4 cm.','Contour A-E-B-C-D-A : pentagone, périmètre 20 cm.'],'Additionner les périmètres des deux figures compterait deux fois le côté [AB], qui n’appartient pas au contour extérieur.')
doc('exercices.txt','\n\n===\n\n'.join(EX)+'\n\n===')
doc('exercices_retires.txt','''4516 — Reconnaissance du losange et réfutation du carré intégrées dans 4515 et 4521.
4518 — Construction du triangle isocèle intégrée dans 4513 avec codes, gabarit et vérification.
4523 — Ordre d’un programme de construction travaillé dans 4514 et réinvesti dans 4522.
4525 — Comparaison de périmètres déjà couverte dans 322 et 324 ; contour d’assemblage traité dans 4522.
4526 — Vocabulaire et tracé des diagonales intégrés dans 4519 ; propriétés supplémentaires non nécessaires à cette notion au CM1.
''')
