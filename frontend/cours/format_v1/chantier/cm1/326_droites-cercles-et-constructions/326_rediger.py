from pathlib import Path
D=Path(__file__).resolve().parent
def doc(n,s):(D/n).write_text(s.strip()+'\n',encoding='utf8')
doc('cours_327.txt',r'''
Titre: Droites, cercles et constructions

<!-- optitab:1 -->
::: objectifs
- Nommer les objets géométriques et lire leurs codes.
- Placer un milieu, reconnaître et construire perpendiculaires et parallèles.
- Distinguer cercle et disque, rayon, diamètre, corde et arc.
- Suivre un programme de construction et contrôler chaque contrainte.
:::

## I. Des mots précis et des instruments adaptés

Pour décrire un dessin à une autre personne, il faut préciser les points, les directions et les limites des objets.

::: definition Point, segment, droite et demi-droite
Un **point** indique une position ; une petite croix ou un petit point le repère, avec une lettre majuscule.

Le **segment [AB]** joint A et B et s'arrête à ces deux extrémités. Sa longueur se note AB, sans crochets.

La **droite (AB)** passe par A et B et se prolonge sans fin des deux côtés. La **demi-droite [AB)** commence en A, passe par B et continue au-delà de B.
:::

[IMAGE_1]

::: methode Le bon instrument
La règle trace droit ; la règle graduée mesure. L'équerre contrôle et construit les angles droits. Le compas reporte une longueur sans changer son ouverture et trace des cercles. Un outil ne remplace pas tous les autres.
:::

## II. Milieu et codes d'une figure

::: definition Le milieu d'un segment
Le milieu appartient au segment et partage sa longueur en deux parties égales. Ces deux conditions sont nécessaires : être à égale distance des extrémités sans être sur le segment ne suffit pas.
:::

[IMAGE_2]

Pour un segment de 8 cm, le milieu est à $8\div2=4$ cm de chaque extrémité. On le place avec une règle graduée, puis on contrôle les deux longueurs.

::: propriete Les codes donnent des informations
Deux petits traits identiques sur deux segments indiquent des longueurs égales. Un petit carré indique un angle droit. Des codes différents ne permettent pas d'affirmer une égalité. Un croquis peut être approximatif : lire les données et les codes avant de conclure.
:::

## III. Se couper, être perpendiculaires ou parallèles

::: definition Deux droites
Deux droites **sécantes** se coupent. Si elles se coupent en formant un angle droit, elles sont **perpendiculaires** : elles forment alors quatre angles droits. Deux droites distinctes **parallèles** ne se coupent jamais, même prolongées.
:::

[IMAGE_3]

Deux droites qui se coupent ne sont pas forcément perpendiculaires. Ne pas voir de croisement dans la partie dessinée ne prouve pas qu'elles sont parallèles : le point de rencontre peut être plus loin.

::: propriete Une même perpendiculaire
Deux droites distinctes perpendiculaires à une même droite sont parallèles. Les codes d'angle droit permettent d'utiliser cette propriété sans s'appuyer seulement sur l'apparence.
:::

## IV. Construire avec l'équerre

::: methode Une perpendiculaire passant par un point
1. Poser un côté de l'angle droit de l'équerre sur la droite donnée.
2. Faire glisser l'équerre sans la tourner, pour que l'autre côté passe par le point.
3. Tracer le long de cet autre côté, puis prolonger à la règle si nécessaire.
4. Contrôler le passage par le point et l'angle droit, puis coder cet angle.
:::

[IMAGE_4]

La méthode convient aussi quand le point est déjà sur la droite : le sommet de l'équerre doit alors être sur ce point.

::: methode Une parallèle passant par un point extérieur
Poser un bord de l'équerre sur la droite et une règle contre un autre bord. Maintenir la règle immobile : elle sert de rail. Faire glisser l'équerre le long de la règle jusqu'au point, puis tracer avec le bord qui a conservé sa direction.

Une autre méthode consiste à tracer une perpendiculaire auxiliaire, puis une perpendiculaire à celle-ci passant par le point : les deux droites obtenues perpendiculaires à la même auxiliaire sont parallèles.
:::

[IMAGE_5]

::: attention Contrôler ce qu'on a vraiment construit
Une droite qui passe par le bon point n'est pas forcément bien orientée. Une droite bien orientée qui ne passe pas par le point ne convient pas non plus.
:::

## V. Cercle, disque et distances

::: definition Exactement une distance, ou au plus cette distance
Le **cercle** de centre K et de rayon 2 cm est l'ensemble des points situés exactement à 2 cm de K. Le **disque** comprend les points du cercle et tout l'intérieur : les points situés à 2 cm au plus de K. Le centre appartient au disque, mais pas au cercle.
:::

[IMAGE_6]

::: propriete Le vocabulaire du cercle
Un **rayon** joint le centre à un point du cercle. Un **diamètre** est une corde qui passe par le centre : il mesure deux rayons. Une **corde** joint deux points du cercle, sans être obligée de passer par le centre. Un **arc** est une portion du cercle, donc un morceau du bord courbe.
:::

Avec un rayon de 2 cm, un diamètre mesure $2\times2=4$ cm. Avec un diamètre de 10 cm, le rayon mesure $10\div2=5$ cm. Pour tracer un cercle, l'ouverture du compas est le rayon.

::: methode Tracer un cercle de centre donné passant par un point
Piquer la pointe sèche au centre. Ouvrir le compas jusqu'au point demandé, puis tracer sans changer l'ouverture. Chaque point du cercle est à cette même distance du centre.
:::

## VI. Suivre un programme, sur papier ou avec un logiciel

::: exemple Une construction organisée
Tracer un rectangle ABCD de 5 cm sur 3 cm. Placer le milieu M de [AB] : 5 cm font 50 mm, dont la moitié est 25 mm, soit $2{,}5$ cm. Tracer ensuite le cercle de centre A passant par M. Son rayon est donc $2{,}5$ cm.
:::

[IMAGE_7]

::: methode Préparer puis vérifier
Lire toutes les consignes. Faire un croquis, puis construire dans l'ordre : placer un point avant de l'utiliser comme centre, par exemple. À la fin, vérifier longueurs, passage par les points, angles droits et égalités demandées. Ajouter les codes utiles.
:::

Dans un logiciel de géométrie dynamique, des outils comme **Point**, **Segment**, **Milieu** et **Cercle de centre donné passant par un point** réalisent les mêmes objets. Créer un milieu avec l'outil Milieu conserve sa propriété quand on déplace une extrémité. Placer un point seulement « à peu près au milieu » ne garantit pas cette propriété.

::: retenir
Un milieu est sur le segment et partage deux longueurs égales. Les perpendiculaires forment des angles droits ; les parallèles distinctes ne se coupent pas. Le cercle est le bord ; le disque inclut le bord et l'intérieur. Une construction réussie respecte toutes les données et tous les codes.
:::
''')
doc('fiche_265.txt',r'''
Titre: Droites, cercles et constructions

<!-- optitab:1 -->
::: notation Objets et codes
[AB] : segment ; (AB) : droite ; [AB) : demi-droite d'origine A. AB est une longueur. Le milieu appartient au segment et partage deux parties égales. Traits identiques : longueurs égales ; petit carré : angle droit.
:::

::: propriete Droites
Sécantes : elles se coupent. Perpendiculaires : elles se coupent à angle droit et forment quatre angles droits. Parallèles distinctes : elles ne se coupent pas. Deux droites distinctes perpendiculaires à une même droite sont parallèles.
:::

[IMAGE_1]

::: definition Cercle et disque
Le cercle rassemble les points à une distance donnée du centre. Le disque inclut aussi les points intérieurs. Rayon : centre vers cercle ; diamètre : deux points du cercle en passant par le centre, longueur de deux rayons ; corde : deux points du cercle ; arc : portion du bord courbe.
:::

::: methode Construire et contrôler
Choisir règle graduée, équerre ou compas selon la contrainte. Suivre les étapes dans l'ordre, puis vérifier les longueurs, le passage par les points et les angles. Le compas prend l'ouverture du rayon. Dans un logiciel, utiliser les outils géométriques adaptés pour conserver les propriétés.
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

ex(4497,'Découverte - Choisir les notations et lire les codes','easy',r'''
Les trois premiers objets portent des points repérés. Les flèches indiquent les prolongements. Le dernier croquis comporte des codes géométriques.

[IMAGE_1]

1. Nommer avec les bonnes notations le premier objet, limité par A et B, le deuxième passant par C et D sans limite, et le troisième partant de E en passant par F.
2. Associer chaque tâche à un instrument : mesurer AB, contrôler un angle droit, reporter une longueur sans changer sa valeur.
3. Que disent les deux traits identiques et le petit carré du triangle RST ? Peut-on donner les longueurs exactes de ses côtés avec ces seuls codes ?
''',[
('Repérer les limites','Les crochets repèrent une extrémité ; les parenthèses laissent se prolonger.', [('Trois noms','Premier : le segment [AB]. Deuxième : la droite (CD). Troisième : la demi-droite [EF).')],'[AB] ; (CD) ; [EF).'),
('Choisir le bon outil','L’instrument dépend de la propriété à obtenir.', [('Trois tâches','Mesurer AB : règle graduée. Contrôler l’angle droit : équerre. Reporter une longueur : compas, sans changer son ouverture.')],'Règle graduée ; équerre ; compas.'),
('Lire sans inventer','Les codes affirment des propriétés, pas des valeurs absentes.', [('Deux informations',r'Les traits identiques affirment $RS=RT$. Le carré indique un angle droit en R. Aucune valeur n’est donnée : on ne connaît pas les longueurs exactes.'+'\n\n[IMAGE_2]')],'RS = RT ; angle droit en R ; pas de longueurs exactes.')],['[AB] ; (CD) ; [EF).','Règle graduée ; équerre ; compas.','RS = RT ; angle droit en R ; valeurs inconnues.'],'Ne pas confondre le segment [AB], objet géométrique, et sa longueur AB.')

ex(4498,'Découverte - Construire un milieu et le contrôler','easy',r'''
Sur papier, tracer [AB] de $6{,}4$ cm. Le point P du croquis vérifie AP = BP = 4 cm ; il n'est pas sur [AB]. Le croquis n'est pas un étalon de mesure à l'écran.

[IMAGE_1]

1. Placer le milieu M de [AB] avec une règle graduée et donner AM et MB. On peut convertir en millimètres pour partager.
2. P est-il aussi un milieu de [AB] puisque AP = BP ? Expliquer avec les deux conditions d'un milieu.
3. Dans un logiciel de géométrie dynamique, créer A et B, le segment [AB], puis M avec l'outil Milieu. Déplacer B : où M doit-il rester ? Pourquoi l'outil est-il préférable à un point placé seulement à l'œil ?
''',[
('Partager une longueur en deux parties égales','Le milieu doit rester sur le segment.', [('Mesure',r'$6{,}4$ cm font 64 mm. $64\div2=32$ mm, soit $3{,}2$ cm. Placer M à 3,2 cm de A sur [AB], puis vérifier MB et coder les deux moitiés.'+'\n\n[IMAGE_2]')],r'AM = MB = $3{,}2$ cm.'),
('Vérifier les deux conditions','Égalité des distances et appartenance au segment sont nécessaires.', [('Le point P','P est à égale distance de A et B, mais il est hors du segment. Il ne peut donc pas en être le milieu.')],'Non ; P n’appartient pas à [AB].'),
('Construire une propriété qui se conserve','Utiliser l’outil Milieu sur les deux extrémités du segment.', [('Déplacement','M reste sur [AB], à égale distance de A et B, lorsque B bouge. Un point placé librement à l’œil ne conserve pas nécessairement ces deux propriétés.')],'M reste le milieu du segment déplacé.')],[r'AM = MB = $3{,}2$ cm.','Non : P est hors du segment.','M reste sur le segment, à égale distance des extrémités.'],'Être à égale distance de deux points ne suffit pas pour être le milieu du segment qui les joint.')

ex(4501,'Découverte - Reconnaître rayon, diamètre, corde et arc','easy',r'''
Sur le cercle de centre O, OA mesure $2{,}5$ cm. B et C sont alignés avec O ; D et E sont deux autres points du cercle. Le petit arc de D à E est renforcé sur le bord.

[IMAGE_1]

1. Nommer un rayon, un diamètre, une corde qui ne passe pas par O et l'arc renforcé. Expliquer les différences entre segment droit et bord courbe.
2. Donner BC. Pour un autre cercle dont le diamètre mesure $7{,}6$ cm, donner le rayon en raisonnant en millimètres si nécessaire.
3. Sur papier, construire le cercle de centre O et de rayon $2{,}5$ cm. Quelle ouverture du compas faut-il utiliser ? Pourquoi ne faut-il pas prendre 5 cm ?
''',[
('Lire les extrémités et le centre','Un rayon joint le centre au bord ; un diamètre passe par le centre.', [('Vocabulaire','[OA] est un rayon. [BC] est un diamètre. [DE] est une corde qui ne passe pas par O. Le petit arc DE est la portion courbe renforcée, et non le segment [DE].'+'\n\n[IMAGE_2]')],'Rayon [OA] ; diamètre [BC] ; corde [DE] ; petit arc DE.'),
('Doubler ou partager une longueur','Un diamètre contient deux rayons.', [('Longueurs',r'$2{,}5\times2=5$ cm, donc BC = 5 cm. Pour le second cercle, 7,6 cm font 76 mm ; $76\div2=38$ mm, soit un rayon de $3{,}8$ cm.')],r'BC = 5 cm ; autre rayon : $3{,}8$ cm.'),
('Régler le compas sur le rayon','Piquer en O et garder la même ouverture pendant tout le tracé.', [('Construction','Ouvrir le compas à 2,5 cm. Prendre 5 cm utiliserait le diamètre comme rayon et donnerait un cercle trop grand.')],r'Ouverture : $2{,}5$ cm.')],['[OA] ; [BC] ; [DE] ; petit arc DE.',r'5 cm ; $3{,}8$ cm.',r'$2{,}5$ cm.'],'Une corde et un arc ont les mêmes extrémités possibles, mais la corde est droite et l’arc suit le cercle.')

ex(4499,'Entraînement - Distinguer sécantes et perpendiculaires','medium',r'''
Deux paires de droites sont représentées. Dans la paire 1, un angle droit est codé ; la paire 2 se coupe nettement sans former d'angle droit.

[IMAGE_1]

1. Quelles paires sont sécantes ? Donner le sens de ce mot.
2. Quelle paire est perpendiculaire ? Justifier avec le code ou vérifier à l'équerre sur un calque du dessin.
3. Combien d'angles droits forment deux droites perpendiculaires ? Le résultat change-t-il quand on tourne le calque ?
''',[
('Chercher un point de rencontre','Deux droites sécantes ont un point commun.', [('Deux paires','Les deux paires sont sécantes : leurs droites se coupent.')],'Paires 1 et 2 sécantes.'),
('Contrôler l’angle droit','Une intersection seule ne suffit pas.', [('Perpendicularité','La paire 1 est perpendiculaire : le petit carré code l’angle droit. La paire 2 est sécante mais pas perpendiculaire.')],'Seule la paire 1 est perpendiculaire.'),
('Observer les quatre ouvertures','Chaque côté se prolonge de l’autre côté du point de rencontre.', [('Quatre angles','La paire 1 forme quatre angles droits. Tourner le dessin conserve leurs ouvertures.'+'\n\n[IMAGE_2]')],'Quatre angles droits, quelle que soit l’orientation.')],['Les deux paires.','Paire 1.','Quatre ; une rotation ne change rien.'],'Des droites sécantes ne sont pas forcément perpendiculaires.')

ex(4502,'Entraînement - Tracer deux perpendiculaires','medium',r'''
Sur papier, reproduire une droite (d), un point A extérieur à (d) et un point B sur (d), comme dans le croquis. Les positions n'ont pas de mesures imposées.

[IMAGE_1]

1. Construire la perpendiculaire à (d) passant par A. Décrire le placement de l'équerre.
2. Construire la perpendiculaire à (d) passant par B. Que faut-il changer dans le placement de l'équerre ? Ajouter les codes utiles.
3. Comment contrôler chaque tracé ? Donner deux contraintes qu'une droite correcte doit respecter.
''',[
('Passer par un point extérieur','Un côté de l’équerre reste aligné sur la droite donnée.', [('Construction par A','Faire glisser l’équerre le long de (d) jusqu’à ce que son autre côté passe par A. Tracer le long de ce côté et prolonger à la règle.')],'Une droite passant par A et perpendiculaire à (d).'),
('Passer par un point de la droite','Le sommet de l’angle droit doit être placé en B.', [('Construction par B','Aligner un côté de l’équerre sur (d), avec le sommet en B. Tracer le long de l’autre côté ; coder l’angle droit. Coder aussi le croisement de la première perpendiculaire avec (d).'+'\n\n[IMAGE_2]')],'Une droite passant par B et perpendiculaire à (d).'),
('Vérifier les deux contraintes','Une seule contrainte réussie ne suffit pas.', [('Contrôle','Chaque droite doit passer exactement par le point demandé et former un angle droit avec (d). Utiliser l’équerre pour le second contrôle.')],'Passage par le point ; angle droit avec (d).')],['Tracer avec un bord de l’équerre sur (d), l’autre passant par A.','Placer le sommet de l’équerre en B.','Vérifier le point et l’angle droit.'],'Une droite qui passe par A mais ne forme pas d’angle droit ne répond pas à la première consigne.')

ex(4503,'Entraînement - Construire une parallèle par un point','medium',r'''
Sur papier, tracer une droite (d) et placer un point P extérieur à cette droite, comme sur le croquis. Construire une droite passant par P et parallèle à (d).

[IMAGE_1]

1. Expliquer et exécuter une construction avec une équerre qui glisse contre une règle fixe.
2. Expliquer une autre construction avec une droite auxiliaire perpendiculaire à (d), puis une seconde perpendiculaire à cette auxiliaire passant par P.
3. Pourquoi la seconde construction donne-t-elle une parallèle ? Que doit-on encore vérifier pour répondre à toute la consigne ?
''',[
('Garder une direction en glissant','La règle sert de rail et doit rester immobile.', [('Équerre et règle','Placer un bord de l’équerre sur (d) et la règle contre un autre bord. Maintenir la règle, faire glisser l’équerre jusqu’à P et tracer avec le bord qui a conservé la direction de (d).')],'Une parallèle à (d) passant par P.'),
('Utiliser deux angles droits','Construire d’abord la perpendiculaire auxiliaire.', [('Deux constructions','Tracer (f) perpendiculaire à (d). Tracer ensuite par P la perpendiculaire à (f). Ajouter les deux codes d’angle droit.'+'\n\n[IMAGE_2]')],'La droite par P et (d) sont perpendiculaires à la même auxiliaire.'),
('Justifier puis contrôler le point','Deux droites distinctes perpendiculaires à une même droite sont parallèles.', [('Contrôle','La propriété garantit le parallélisme avec (d). Vérifier aussi que la droite construite passe exactement par P.')],'Parallélisme justifié et passage par P contrôlé.')],['Faire coulisser l’équerre contre une règle fixe.','Construire deux perpendiculaires à la même auxiliaire.','Propriété des perpendiculaires communes ; vérifier P.'],'Si la règle bouge ou si l’équerre tourne pendant le glissement, la direction peut changer.')

ex(4506,'Problème - Distinguer une limite et toute une zone','hard',r'''
Sur un plan fictif, O représente un point d'eau. On connaît OP = $2{,}5$ cm, OQ = 3 cm et OR = 4 cm. Une zone autorisée regroupe tous les points situés à 3 cm au plus de O. Le croquis sert à repérer les points ; ne pas mesurer l'écran.

[IMAGE_1]

1. Parmi P, Q et R, quels points sont exactement à 3 cm de O ? Quel objet géométrique rassemble tous les points exactement à cette distance ?
2. Parmi O, P, Q et R, quels points appartiennent à la zone autorisée ? Quel nom porte cette zone ?
3. Sur papier, tracer et colorier cette zone avec un compas. Faut-il inclure le bord ? Expliquer pourquoi colorier seulement le bord ne suffit pas.
''',[
('Chercher une distance exacte','Appartenir au cercle signifie être exactement au rayon demandé.', [('Le bord','Q est exactement à 3 cm de O ; P est plus proche et R plus loin. L’ensemble des points exactement à 3 cm est le cercle de centre O et de rayon 3 cm.')],'Q ; le cercle de centre O et de rayon 3 cm.'),
('Autoriser aussi les distances plus petites','« Au plus 3 cm » inclut 3 cm et les distances inférieures.', [('La zone','O, P et Q appartiennent à la zone ; R est trop loin. La zone est le disque de centre O et de rayon 3 cm.'+'\n\n[IMAGE_2]')],'O, P, Q ; le disque.'),
('Remplir le disque','Le compas trace son bord ; le coloriage représente l’intérieur.', [('Tracé','Ouvrir le compas à 3 cm, tracer le cercle de centre O puis colorier l’intérieur en conservant le bord. Le bord est inclus car les points à exactement 3 cm sont autorisés.')],'Inclure le bord et tout l’intérieur.')],['Q ; cercle.','O, P, Q ; disque.','Colorier l’intérieur et inclure le bord.'],'Le cercle ne comprend pas le centre ; le disque le comprend.')

ex(4508,'Problème - Chercher des points sur deux cercles','hard',r'''
Sur papier, tracer [AB] de 4 cm. Construire un cercle de centre A et un cercle de centre B, tous deux de rayon 3 cm. Le croquis initial ne donne que les centres.

[IMAGE_1]

1. Construire les deux cercles au compas. Combien ont-ils de points communs sur cette construction ? Les nommer C et D.
2. Donner AC, BC, AD et BD sans mesurer les segments. Justifier avec la définition du cercle.
3. Un point E est sur le cercle de centre A, mais BE mesure $2{,}5$ cm. E est-il commun aux deux cercles ? Expliquer.
''',[
('Garder une même ouverture de compas','Le rayon de chaque cercle est 3 cm.', [('Construction','Tracer chaque cercle en piquant sur son centre. Les deux cercles se coupent en deux points : C et D.'+'\n\n[IMAGE_2]')],'Deux points communs, C et D.'),
('Utiliser l’appartenance aux deux cercles','Chaque point d’un cercle est à la distance du rayon de son centre.', [('Quatre distances','C et D sont chacun sur les deux cercles. AC = BC = AD = BD = 3 cm.')],'Les quatre distances valent 3 cm.'),
('Vérifier les deux appartenances','Être sur un seul cercle ne suffit pas.', [('Le point E','E est bien à 3 cm de A. Mais BE vaut 2,5 cm et non 3 cm : E est à l’intérieur du disque de centre B, pas sur son cercle.')],'Non ; E n’appartient pas au cercle de centre B.')],['Deux : C et D.','AC = BC = AD = BD = 3 cm.','Non : BE ne vaut pas 3 cm.'],'Une intersection de deux cercles doit respecter les deux distances simultanément.')

ex(4500,'Problème - Justifier au-delà de l’apparence','hard',r'''
Dans le premier croquis, (d) et (e) sont distinctes et toutes deux perpendiculaires à (f), comme l'indiquent les codes. Dans le second, les pointillés prolongent deux droites (h) et (k) jusqu'à S, hors du petit cadre représentant la partie visible d'une feuille.

[IMAGE_1]

1. Que peut-on affirmer pour (d) et (e) ? Justifier avec les codes et une propriété du cours.
2. (h) et (k) sont-elles parallèles ? Pourquoi l'absence de croisement dans le petit cadre ne suffit-elle pas à conclure ?
3. Les relations de ces droites changent-elles si on tourne les croquis ? Expliquer ce qui permet de contrôler les affirmations.
''',[
('Utiliser une même perpendiculaire','Les deux petits carrés donnent deux angles droits.', [('Premier croquis','(d) et (e) sont deux droites distinctes perpendiculaires à la même droite (f). Elles sont donc parallèles.'+'\n\n[IMAGE_2]')],'(d) et (e) sont parallèles.'),
('Imaginer les prolongements','Une droite continue au-delà de la partie dessinée.', [('Second croquis','(h) et (k) se rencontrent en S : elles sont sécantes et ne sont pas parallèles. Le cadre cache simplement leur point de rencontre.')],'Non ; elles se coupent en S.'),
('Conserver les propriétés en tournant','Une rotation du papier ne change ni les directions relatives ni les angles.', [('Vérification','Les codes et la propriété des perpendiculaires communes justifient le premier résultat. Le point de rencontre justifie le second. Un changement d’orientation ne change pas ces faits.')],'Non ; codes, instruments et prolongements permettent de contrôler.')],['Parallèles.','Non ; sécantes en S, hors du cadre.','Une rotation ne change pas les relations.'],'Deux traits qui ne se croisent pas dans un petit cadre ne représentent pas nécessairement des droites parallèles.')

ex(4507,'Synthèse - Suivre un programme de construction','hard',r'''
Sur papier, exécuter le programme suivant. Le croquis prépare le rectangle, mais ne donne ni le milieu ni le cercle.

- Tracer un rectangle ABCD tel que AB = 6 cm et BC = 4 cm.
- Placer le milieu M de [AB].
- Tracer le cercle de centre A passant par M.

[IMAGE_1]

1. Construire le rectangle à la règle graduée et à l'équerre, puis coder ses angles droits et ses côtés opposés égaux.
2. Placer M, donner AM et construire le cercle demandé. Expliquer comment régler le compas.
3. Quel est le diamètre du cercle ? Un élève prend 6 cm comme ouverture du compas : pourquoi son cercle ne passe-t-il pas par M ? Donner les contrôles finaux.
''',[
('Construire les premiers objets avant les suivants','Les quatre angles du rectangle sont droits et ses côtés opposés sont égaux.', [('Rectangle','Tracer [AB] de 6 cm. Construire en A et B des perpendiculaires à (AB), du même côté. Placer D et C à 4 cm de A et B, puis relier D et C. Contrôler les quatre angles droits et coder les égalités.')],'Rectangle de 6 cm sur 4 cm, codé.'),
('Utiliser le milieu pour fixer le rayon','Le cercle doit passer par M et avoir A pour centre.', [('Milieu et cercle',r'$6\div2=3$ cm : AM = MB = 3 cm. Placer M sur [AB]. Piquer en A, ouvrir jusqu’à M, donc à 3 cm, puis tracer le cercle.'+'\n\n[IMAGE_2]')],'AM = MB = 3 cm ; rayon du cercle 3 cm.'),
('Contrôler le sens de l’ouverture','L’ouverture du compas est le rayon, pas le diamètre.', [('Diamètre et erreur',r'$3\times2=6$ cm : c’est le diamètre. Avec une ouverture de 6 cm, les points tracés sont à 6 cm de A, alors que AM vaut 3 cm : M n’est pas sur ce cercle. Vérifier AB = 6 cm, BC = 4 cm, les angles droits, M sur [AB], AM = MB et le passage du cercle par M.')],'Diamètre : 6 cm ; ouverture correcte : 3 cm.')],['Rectangle 6 cm sur 4 cm, avec les codes.','AM = MB = 3 cm ; cercle de rayon 3 cm.','Diamètre 6 cm ; ne pas l’utiliser comme rayon.'],'Construire le cercle avant de placer son point de passage peut conduire à choisir une mauvaise ouverture.')
doc('exercices.txt','\n\n===\n\n'.join(EX)+'\n\n===')
doc('exercices_retires.txt','''4504 — Calculs de rayons et diamètres intégrés dans 4501 et dans la synthèse 4507.
4505 — Lecture des codes intégrée dans 4497, puis réinvestie dans 4499 et 4500.
4509 — Reproduction sur quadrillage réservée aux constructions de figures du chapitre 327 ; programme composé conservé dans 4507.
4510 — Propriété des perpendiculaires communes intégrée dans 4503 et 4500.
4511 — Ancien problème du quartier sous-déterminé pour la localisation d’une fontaine ; remplacé par les contraintes explicites de deux cercles dans 4508.
''')
