# -*- coding: utf-8 -*-
"""Manuel et exercices originaux CM2, rédaction directe, aucune base de données."""
from pathlib import Path
import re,json
D=Path(__file__).resolve().parent
def save(name,s):
 s=s.strip()+'\n'
 s=re.sub(r'(\$[^$\n]+\$|\d) +(cm|mm|m)\b',lambda m:m[1]+'\u00a0'+m[2],s)
 (D/name).write_text(s,encoding='utf8')
save('cours_305.txt',r'''
Titre: Polygones et figures usuelles

<!-- optitab:1 -->
::: objectifs
- Décrire une figure avec les mots et les codes de géométrie.
- Reconnaître les polygones, triangles et quadrilatères usuels.
- Utiliser le parallélisme, la perpendicularité et les égalités de longueurs ou d'angles.
- Distinguer cercle et disque grâce à la distance au centre.
- Choisir la règle, l'équerre ou le compas pour construire et contrôler.
:::

## I. Décrire ce que l'on dessine

Pour décrire une fenêtre, un panneau ou un motif, « cela ressemble à un rectangle » ne suffit pas. On cherche des propriétés que l'on peut expliquer et vérifier.

::: definition Les mots de départ
Un **point** repère une position ; on le nomme par une lettre majuscule. Un **segment** a deux extrémités. Une **droite** se prolonge dans les deux directions ; une **demi-droite** a une origine et se prolonge dans une direction.

Le **milieu d'un segment** est le point du segment situé à la même distance de ses deux extrémités.
:::

::: exemple Les symboles accompagnent les mots
On écrit « le segment $[AB]$ », « la droite $(AB)$ », « la demi-droite $[AB)$ d'origine A ». L'écriture $AB=4$ cm indique la **longueur** du segment. Les mots précisent toujours l'objet dont on parle.
:::

::: definition Les polygones
Un polygone est une figure fermée dont le contour est formé de segments, sans croisement. Ces segments sont les **côtés** ; leurs extrémités communes sont les **sommets**.

Triangle : $3$ côtés ; quadrilatère : $4$ ; pentagone : $5$ ; hexagone : $6$. Un polygone a autant de sommets que de côtés. Un creux ne l'empêche pas d'être un polygone.
:::

[IMAGE_1]

::: attention
Un tracé ouvert et un cercle ne sont pas des polygones : le premier n'est pas fermé, le second a un contour courbe. Tourner un polygone ne change ni sa famille ni son nombre de côtés.
:::

## II. Des relations que l'on contrôle

::: definition
Deux droites **perpendiculaires** se coupent en formant des angles droits. Le symbole $\perp$ signifie « est perpendiculaire à ».

Deux droites **parallèles** gardent la même direction et ne se rencontrent pas. L'écriture $(d)//(e)$ signifie « la droite d est parallèle à la droite e ».
:::

[IMAGE_2]

::: methode Choisir l'outil
- **Équerre** : contrôler un angle droit ou la perpendicularité de deux droites.
- **Règle et équerre** : tracer ou contrôler des parallèles en faisant glisser l'équerre le long d'une règle maintenue fixe.
- **Règle graduée** : mesurer une longueur.
- **Compas** : reporter ou comparer des longueurs, tracer un cercle.
:::

::: retenir Lire les codes
Un petit carré indique un angle droit. Des petits traits identiques sur des segments indiquent des longueurs égales ; des arcs portant le même code indiquent des angles égaux. Un trait et deux traits sont des codes différents. Sans donnée ni code, l'apparence seule ne constitue pas une preuve.
:::

## III. Les triangles et leurs propriétés

[IMAGE_3]

::: definition
- Un triangle **rectangle** possède un angle droit.
- Un triangle **isocèle** possède au moins deux côtés de même longueur.
- Un triangle **équilatéral** possède trois côtés de même longueur.
:::

::: propriete
Dans un triangle isocèle, les deux angles situés à la base sont égaux. Dans un triangle équilatéral, les trois angles sont égaux.

Un triangle équilatéral est aussi isocèle, puisqu'il possède au moins deux côtés égaux. Un autre triangle peut être à la fois rectangle et isocèle : les propriétés se cumulent.
:::

## IV. Les quadrilatères usuels

::: definition Trois familles
- **Rectangle** : quadrilatère avec quatre angles droits.
- **Losange** : quadrilatère avec quatre côtés de même longueur.
- **Carré** : quadrilatère qui possède quatre côtés égaux et quatre angles droits.

Un carré est donc à la fois un rectangle et un losange.
:::

[IMAGE_4]

::: propriete
Dans le rectangle, le losange et le carré, les côtés opposés sont parallèles deux à deux. Les côtés opposés du rectangle ont aussi la même longueur. Dans un losange, les angles opposés sont égaux.

Pour un rectangle qui n'est pas carré, les grands côtés correspondent à la **longueur** et les petits à la **largeur**. Une **diagonale** joint deux sommets opposés : un quadrilatère possède deux diagonales.
:::

::: definition Les trapèzes
On appelle ici **trapèze** un quadrilatère qui possède au moins une paire de côtés opposés parallèles. Ces deux côtés sont ses **bases**. Un **trapèze rectangle** possède en plus deux angles droits.

Dans les trapèzes dessinés ici, une seule paire de côtés est parallèle. Les bases ne sont pas nécessairement de même longueur.
:::

[IMAGE_5]

::: attention Définition et propriété
Une définition permet d'identifier une famille. Une propriété donne une information, mais peut être insuffisante pour identifier cette famille : des côtés opposés de même longueur ne garantissent pas quatre angles droits. Il faut contrôler toutes les conditions de la définition.
:::

## V. Le cercle, le disque et la distance au centre

::: definition
Le **cercle de centre O et de rayon 3 cm** est l'ensemble des points situés **exactement à 3 cm de O**. C'est son contour.

Le **disque** de même centre et de même rayon contient les points situés **à 3 cm de O ou plus près** : l'intérieur et le contour.
:::

[IMAGE_6]

::: retenir Les mots du cercle
- Le **rayon** est une distance du centre à un point du cercle. On appelle aussi rayon le segment correspondant.
- Un **diamètre** est un segment qui joint deux points du cercle en passant par son centre ; sa longueur vaut deux rayons.
- Une **corde** joint deux points du cercle. Un diamètre est donc une corde particulière.
- Un **arc de cercle** est une partie du contour : il est courbe, contrairement à une corde.
:::

[IMAGE_7]

::: exemple Appartenir ou non
Pour un cercle de rayon $3$ cm : un point à $2$ cm du centre est dans le disque mais pas sur le cercle ; un point à $3$ cm appartient aux deux ; un point à $4$ cm n'appartient à aucun des deux.

Le symbole $\in$ signifie « appartient à » ; $\notin$ signifie « n'appartient pas à ». On les utilise dans une phrase où l'ensemble concerné est précisé.
:::

## VI. Construire puis justifier

::: methode
1. Lire les données et tracer un croquis pour repérer les conditions.
2. Choisir les instruments : équerre pour les angles droits, compas pour une même distance, règle pour les traits.
3. Construire en gardant les étapes utiles, par exemple les arcs de compas.
4. Ajouter les codes des propriétés vérifiées et justifier avec une définition.
:::

::: exemple Un triangle isocèle au compas
Tracer une base. Avec une même ouverture de compas, tracer deux arcs centrés aux extrémités. Choisir une intersection et la joindre aux deux extrémités : les deux côtés ainsi obtenus ont la même longueur, celle du rayon utilisé.
:::

::: retenir
Je décris une figure avec ses données et ses codes. Je justifie son nom par une définition. Je contrôle avec les instruments, sans me fier uniquement à l'allure. Une même figure peut appartenir à plusieurs familles.
:::
''')
save('fiche_243.txt',r'''
Titre: Polygones et figures usuelles

<!-- optitab:1 -->
::: retenir Identifier par une définition
Polygone : contour fermé en segments. Triangle $3$ côtés ; quadrilatère $4$ ; pentagone $5$ ; hexagone $6$.

Rectangle : quatre angles droits. Losange : quatre côtés égaux. Carré : les deux. Trapèze : deux côtés opposés parallèles ; trapèze rectangle : en plus deux angles droits.

Triangle rectangle : un angle droit ; isocèle : au moins deux côtés égaux ; équilatéral : trois côtés égaux. Un carré est aussi rectangle et losange ; un équilatéral est aussi isocèle.
:::

::: methode Contrôler
Équerre : angles droits. Règle et équerre : parallèles. Règle graduée ou compas : longueurs. Petit carré = angle droit ; mêmes traits = longueurs égales ; mêmes arcs codés = angles égaux.

Les angles à la base d'un isocèle sont égaux. Un équilatéral a trois angles égaux. Les côtés opposés des rectangles, losanges et carrés sont parallèles.
:::

::: retenir Cercle et disque
Cercle : points exactement à la distance du rayon du centre. Disque : ces points et tous ceux plus proches.

Diamètre : corde passant par le centre ; longueur = deux rayons. Corde : segment joignant deux points du cercle. Arc : partie courbe du contour.
:::

::: attention
Une propriété isolée ne remplace pas toute la définition. Un dessin tourné reste la même figure. Les mots accompagnent les symboles : segment, droite, demi-droite. Toujours préciser si l'on parle du contour ou de la surface.
:::
''')

EX=[]
def ex(eid,title,diff,statement,qs,warning,solution):
 s=f'=== {title}\nId: {eid}\nDifficulté: {diff}\n\nÉnoncé:\n<!-- optitab:1 -->\n{statement.strip()}\n\nÉtapes:\n<!-- optitab:1 -->\n'
 for i,(h,m,steps,r) in enumerate(qs,1):
  s+=f'\n## Question {i} : {h}\n\n::: methode\n{m}\n:::\n'
  for sh,t in steps:s+=f'\n::: etape {sh}\n{t}\n:::\n'
  s+=f'\n::: resultat\n{r}\n:::\n'
 s+=f'\n::: attention Erreur fréquente\n{warning}\n:::\n\nSolution:\n<!-- optitab:1 -->\n{solution.strip()}\n'
 EX.append(s)

ex(4116,'Découverte - Compter les côtés et les sommets','easy',r'''
Observer les six tracés. Les contours des polygones ne se croisent pas.

[IMAGE_1]

1. Lesquels sont des polygones ? Justifier pourquoi les deux autres ne le sont pas.
2. Compter les côtés et les sommets de chaque polygone, puis donner son nom.
3. Le creux de C ou la rotation d'une figure changent-ils le nombre de côtés ? Expliquer.
''',[
('Reconnaître un contour fermé en segments','On contrôle la fermeture et la nature de chaque morceau du bord.',[
('Faire le tri','A, B, C et D sont fermés et composés uniquement de segments. E est ouvert ; F est un cercle, dont le bord est courbe.')],
'Polygones : A, B, C, D. E et F ne sont pas des polygones.'),
('Compter en suivant le bord','On choisit un départ et on suit le contour une seule fois.',[
('Quatre comptages','A possède trois côtés et trois sommets : triangle. B en possède quatre : quadrilatère. C en possède cinq : pentagone. D en possède six : hexagone.\n\n[IMAGE_2]')],
'A triangle ; B quadrilatère ; C pentagone ; D hexagone.'),
('Garder les propriétés du contour','On compte les segments, pas les directions apparentes de la figure.',[
('Creux et orientation','Le creux de C appartient bien à son contour ; ses deux côtés sont comptés comme les autres. Tourner un tracé ne crée et ne supprime aucun segment.')],
'Non : un creux ou une rotation ne change pas le nombre de côtés.')],
'Un polygone n’a pas besoin d’être régulier, ni de ressembler à un modèle posé horizontalement.',
'1. A, B, C, D ; E ouvert, F courbe.\n2. Trois, quatre, cinq et six côtés, autant de sommets.\n3. Le creux et la rotation ne changent pas ce comptage.')

ex(4123,'Découverte - Des droites qui se rencontrent ou non','easy',r'''
Les flèches indiquent que les droites se prolongent. On contrôle les relations avec la règle et l'équerre ; les longueurs des traits ne sont pas à mesurer sur l'écran.

[IMAGE_1]

1. Repérer les deux droites parallèles. Décrire un contrôle avec les instruments.
2. Quelles droites sont perpendiculaires à la droite f ? Comment poser l'équerre ?
3. Expliquer les phrases « la droite d est parallèle à e » et « la droite d est perpendiculaire à f ». Les symboles // et $\perp$ ont ces mêmes significations.
''',[
('Contrôler le parallélisme','La règle reste fixe pendant que l’équerre glisse.',[
('Comparer d et e','On aligne un bord de l’équerre sur d et l’autre contre une règle. En faisant glisser l’équerre le long de la règle, le bord vient s’aligner sur e sans tourner : d et e ont la même direction.\n\n[IMAGE_2]')],
'Les droites d et e sont parallèles.'),
('Contrôler les angles droits','On place le coin droit sur le point où deux droites se coupent.',[
('Tester les deux croisements','À l’intersection de d et f, les deux bords du coin droit s’alignent sur les droites. Le même contrôle fonctionne à l’intersection de e et f. On peut tourner l’équerre : l’inclinaison du dessin ne change pas les angles droits.')],
'd est perpendiculaire à f ; e est aussi perpendiculaire à f.'),
('Mettre les relations en mots','On distingue ne pas se rencontrer et se rencontrer à angle droit.',[
('Deux sens différents','d et e gardent la même direction et ne se rencontrent pas. d et f se coupent à angle droit. Les relations concernent les droites prolongées, pas seulement les traits visibles.')],
'Parallèles : même direction ; perpendiculaires : intersection à angle droit.')],
'Des traits courts qui ne se croisent pas dans l’image ne suffisent pas à prouver le parallélisme : les droites se prolongent.',
'1. d et e parallèles.\n2. d et e sont perpendiculaires à f.\n3. Même direction ; intersection à angle droit.')

ex(4117,'Découverte - Lire les codes des triangles','easy',r'''
Les petits carrés codent des angles droits. Les traits identiques sur des côtés codent des longueurs égales. Dans T2, la base a une longueur différente des deux autres côtés ; T1 n'a pas de côtés égaux.

[IMAGE_1]

1. Nommer les familles de T1, T2 et T3 en justifiant avec les codes.
2. Quels angles sont égaux dans T2 ? Et dans T3 ? Décrire leur position sur le dessin.
3. Un triangle équilatéral est-il aussi isocèle ? Un triangle peut-il être à la fois rectangle et isocèle ? Justifier.
''',[
('Relier les codes aux définitions','On cherche un angle droit ou des côtés égaux.',[
('Trois familles','T1 a un angle droit : il est rectangle. T2 a deux côtés égaux : il est isocèle. T3 a trois côtés égaux : il est équilatéral, et il possède aussi au moins deux côtés égaux.')],
'T1 rectangle ; T2 isocèle ; T3 équilatéral et aussi isocèle.'),
('Utiliser les propriétés des angles','Dans un isocèle, les angles situés à la base sont égaux.',[
('Coder les ouvertures','Dans T2, les deux angles aux extrémités de la base sont égaux. Dans T3, les trois angles sont égaux. Les arcs identiques du corrigé les repèrent.\n\n[IMAGE_2]')],
'T2 : deux angles à la base égaux. T3 : trois angles égaux.'),
('Cumuler des conditions compatibles','Une famille n’exclut pas automatiquement une autre famille.',[
('Deux exemples','Un équilatéral possède trois côtés égaux, donc au moins deux : il est isocèle. Un triangle qui a un angle droit et deux côtés égaux est rectangle et isocèle ; l’exemple supplémentaire du corrigé réunit ces deux conditions.')],
'Oui dans les deux cas ; les définitions permettent ces appartenances.')],
'Des codes différents ne doivent pas être lus comme une même égalité. Une figure peut porter plusieurs noms.',
'1. Rectangle ; isocèle ; équilatéral (aussi isocèle).\n2. Deux angles à la base de T2 ; les trois angles de T3.\n3. Oui ; oui, on peut cumuler ces propriétés.')

ex(4118,'Entraînement - Un quadrilatère peut avoir plusieurs noms','medium',r'''
Les figures sont codées. A a quatre angles droits et deux longueurs de côtés différentes. B a quatre côtés égaux et ses angles ne sont pas droits. C a quatre côtés égaux et quatre angles droits.

[IMAGE_1]

1. Donner le nom le plus précis de A, B et C en citant une définition.
2. Pourquoi C est-il aussi un rectangle et un losange ? Est-ce vrai pour A et B ?
3. Quelles propriétés de côtés opposés sont communes à ces trois figures ? Quels angles sont égaux dans le losange B ?
''',[
('Utiliser toutes les conditions','On identifie les angles droits et les égalités de côtés.',[
('Nommer précisément','A est un rectangle : quatre angles droits, mais pas quatre côtés égaux. B est un losange : quatre côtés égaux, sans angles droits. C réunit les deux conditions : c’est un carré.\n\n[IMAGE_2]')],
'A rectangle non carré ; B losange non carré ; C carré.'),
('Comparer les définitions','Le carré satisfait toutes les conditions des deux autres familles.',[
('Les inclusions','C a quatre angles droits : il est rectangle. C a quatre côtés égaux : il est losange. A n’est pas losange car ses côtés ne sont pas tous égaux ; B n’est pas rectangle car ses angles ne sont pas droits.')],
'C est rectangle et losange. A n’est pas losange ; B n’est pas rectangle.'),
('Lire les propriétés','On considère les côtés ou les angles opposés.',[
('Ce qui est commun','Dans les trois figures, les côtés opposés sont parallèles et ont la même longueur. Dans le losange B, les angles opposés sont égaux ; les deux angles aigus sont égaux et les deux angles obtus sont égaux.')],
'Côtés opposés parallèles et égaux ; dans B, angles opposés égaux.')],
'Tourner un carré ne le transforme pas en « losange non carré » : il conserve aussi ses quatre angles droits.',
'1. Rectangle ; losange ; carré.\n2. C réunit les deux définitions ; A et B ne les réunissent pas.\n3. Côtés opposés parallèles et égaux ; angles opposés de B égaux.')

ex(4119,'Entraînement - Reconnaître deux trapèzes','medium',r'''
Dans chaque figure, les bases indiquées sont parallèles. ABCD a deux angles droits, en A et D. EFGH n'a pas d'angle droit. Dans chaque cas, l'autre paire de côtés opposés n'est pas parallèle.

[IMAGE_1]

1. Nommer les bases parallèles de chaque figure et expliquer pourquoi ce sont des trapèzes.
2. Quel trapèze est rectangle ? Justifier sans se fier à son orientation.
3. ABCD est-il un rectangle ? Les deux bases d'un trapèze doivent-elles être de même longueur ?
''',[
('Repérer les côtés opposés parallèles','On suit les sommets dans l’ordre du contour.',[
('Deux paires de bases',r'Pour ABCD, les bases sont les segments $[AB]$ et $[DC]$. Pour EFGH, ce sont les segments $[EF]$ et $[HG]$. Chaque quadrilatère possède une paire de côtés opposés parallèles : ce sont des trapèzes.')],
r'Bases : $[AB]$ et $[DC]$ ; $[EF]$ et $[HG]$.'),
('Utiliser les deux angles droits','Un trapèze rectangle possède deux angles droits.',[
('Identifier ABCD','ABCD possède les angles droits en A et D : c’est un trapèze rectangle. EFGH n’a pas d’angle droit, donc ce n’est pas un trapèze rectangle.\n\n[IMAGE_2]')],
'ABCD est un trapèze rectangle ; EFGH ne l’est pas.'),
('Ne pas confondre les familles','Un rectangle doit avoir quatre angles droits.',[
('Comparer les conditions','ABCD n’en a que deux, et ses bases mesurent $6$ cm et $4$ cm : il n’est pas rectangle. Ces deux longueurs différentes montrent aussi que les bases d’un trapèze ne sont pas forcément égales.')],
'ABCD n’est pas rectangle. Les bases d’un trapèze peuvent avoir des longueurs différentes.')],
'Le mot « rectangle » dans « trapèze rectangle » indique deux angles droits ; il n’affirme pas que la figure entière est un rectangle.',
r'''1. Bases AB/DC et EF/HG.
2. ABCD, grâce aux deux angles droits.
3. Non ; les bases d’un trapèze ne sont pas nécessairement égales.''')

ex(4120,'Entraînement - Sur le cercle ou dans le disque ?','medium',r'''
On considère le cercle de centre O et de rayon $3$ cm, ainsi que le disque de même centre et de même rayon. Les distances données sont exactes ; il n'est pas nécessaire de mesurer le dessin.

| Point | Distance au centre O |
|---|---|
| M | $2$ cm |
| N | $3$ cm |
| P | $4$ cm |

[IMAGE_1]

1. Parmi M, N et P, quels points appartiennent au cercle ? Justifier avec la distance au centre.
2. Lesquels appartiennent au disque ? Le centre O appartient-il au cercle et au disque ?
3. Le symbole $\in$ signifie « appartient à » et $\notin$ « n'appartient pas à ». Compléter en mots les trois phrases, puis indiquer le symbole qui correspond à chaque réponse : M ... au cercle ; N ... au disque ; P ... au disque.
''',[
('Chercher la distance exacte du rayon','Un point du cercle doit être exactement à trois centimètres du centre.',[
('Tester les trois distances',r'$OM=2$ cm est plus petit que $3$ cm ; M n’est pas sur le cercle. $ON=3$ cm : N est sur le cercle. $OP=4$ cm est plus grand : P n’est pas sur le cercle.')],
'Seul N appartient au cercle.'),
('Inclure l’intérieur et le contour','Dans le disque, les points sont à trois centimètres du centre ou plus près.',[
('M, N, P et O',r'M est à $2$ cm et N à $3$ cm : les deux sont dans le disque. P est à $4$ cm : il est à l’extérieur. O est à distance nulle de lui-même, donc dans le disque, mais pas sur le cercle de rayon $3$ cm.\n\n[IMAGE_2]'.replace(r'\n','\n'))],
'M, N et O appartiennent au disque ; P non. O n’appartient pas au cercle.'),
('Lire les symboles dans une phrase','On précise toujours l’ensemble dont on parle.',[
('Compléter',r'M n’appartient pas au cercle : le symbole associé est $\notin$. N appartient au disque : le symbole est $\in$. P n’appartient pas au disque : le symbole est $\notin$.')],
r'M : n’appartient pas ($\notin$) au cercle ; N : appartient ($\in$) au disque ; P : n’appartient pas ($\notin$) au disque.')],
'Un point situé sur le cercle appartient aussi au disque : le contour est compris dans le disque.',
'1. N seul.\n2. M, N et O dans le disque ; O pas sur le cercle.\n3. N’appartient pas ; appartient ; n’appartient pas.')

ex(4129,'Problème - Les segments et l’arc d’un cercle','medium',r'''
Le cercle a pour centre O et pour rayon $4$ cm. A, B, C et D sont sur le cercle. Le segment [AB] passe par O. L'arc orange est la partie du contour entre A et C située en haut à gauche.

[IMAGE_1]

1. Nommer un rayon, un diamètre et une corde qui n'est pas ce diamètre. Justifier chaque nom.
2. Quelle est la longueur du diamètre [AB] ? Expliquer les deux rayons qui le composent.
3. La corde [AC] et l'arc orange sont-ils le même objet ? Quelle distance sépare C de O ?
''',[
('Partir des définitions','On regarde les extrémités et le passage éventuel par le centre.',[
('Trois segments',r'Le segment $[OD]$ joint le centre à un point du cercle : c’est un rayon. Le segment $[AB]$ joint deux points du cercle et passe par O : c’est un diamètre. Le segment $[AC]$ joint deux points du cercle sans passer par O : c’est une corde qui n’est pas un diamètre.\n\n[IMAGE_2]'.replace(r'\n','\n'))],
r'Rayon : $[OD]$ ; diamètre : $[AB]$ ; autre corde : $[AC]$.'),
('Réunir deux rayons','O est entre A et B, et les deux distances au centre valent le rayon.',[
('Additionner',r'$AO=4$ cm et $OB=4$ cm. Donc $AB=4+4=8$ cm.')],
r'Le diamètre $[AB]$ mesure $8$ cm.'),
('Distinguer un segment et une courbe','Une corde est droite ; un arc suit le contour du cercle.',[
('Deux chemins différents',r'Le segment $[AC]$ traverse l’intérieur du disque, tandis que l’arc orange suit le bord courbe entre A et C. C est sur le cercle : sa distance au centre est donc $OC=4$ cm, comme pour tous les points du cercle.')],
r'Ce sont deux objets différents. La distance $OC$ vaut $4$ cm.')],
'Un diamètre est toujours une corde, mais une corde ne passe pas forcément par le centre. Le rayon n’est pas la moitié d’une corde quelconque.',
r'''1. Rayon OD ; diamètre AB ; corde AC.
2. $8$ cm. 3. Segment et arc différents ; $OC=4$ cm.''')

ex(4132,'Problème - Une propriété ne suffit pas','medium',r'''
Dans le quadrilatère ABCD, les côtés opposés ont la même longueur : AB et CD portent le même code ; AD et BC portent un autre code. L'angle en B est obtus. Sami affirme : « Les côtés opposés sont égaux, donc c'est un rectangle. »

[IMAGE_1]

1. Ce quadrilatère est-il un rectangle ? Expliquer pourquoi il constitue un contre-exemple à l'affirmation de Sami.
2. Quelle condition de la définition du rectangle Sami doit-il contrôler ? Quel instrument convient ? Proposer une phrase correcte pour identifier un rectangle.
''',[
('Chercher une condition obligatoire','Un rectangle doit avoir quatre angles droits.',[
('Utiliser l’angle en B','L’angle B est obtus, donc il n’est pas droit. Cette figure ne peut pas être un rectangle. Pourtant ses côtés opposés sont égaux : cette propriété est donc insuffisante pour reconnaître un rectangle.\n\n[IMAGE_2]')],
'Non : l’angle B n’est pas droit. Des côtés opposés égaux ne suffisent pas.'),
('Revenir à toute la définition','On contrôle les angles droits avec l’équerre.',[
('Réparer le raisonnement','Sami doit vérifier les quatre angles du quadrilatère, sommet par sommet. Une phrase correcte est : « Ce quadrilatère est un rectangle parce que ses quatre angles sont droits. » Une égalité de côtés seule ne remplace pas ce contrôle.')],
'Contrôler les quatre angles droits avec l’équerre, puis citer la définition du rectangle.')],
'Une propriété vraie pour tous les rectangles n’est pas toujours une condition suffisante pour prouver qu’une figure est un rectangle.',
'1. Non, B obtus ; la figure est un contre-exemple.\n2. Vérifier les quatre angles droits à l’équerre et utiliser cette définition.')

ex(4135,'Problème - Construire un isocèle avec le compas','medium',r'''
Sur une feuille, tracer le segment [AB] de longueur $4$ cm. Construire un triangle ABC dont les côtés AC et BC mesurent chacun $5$ cm. Garder les arcs de construction.

[IMAGE_1]

1. Expliquer les centres et l'ouverture des deux arcs de compas nécessaires.
2. Choisir leur intersection située au-dessus de la base, tracer le triangle et justifier sa nature.
3. En traçant les deux cercles complets, on trouve une autre intersection sous la base. Donnerait-elle aussi un triangle qui respecte les longueurs ? Comment le contrôler ?
''',[
('Conserver deux distances imposées','Le point C doit être à cinq centimètres de A et de B.',[
('Deux centres, un même rayon',r'On règle le compas sur $5$ cm avec la règle graduée. Sans changer cette ouverture, on trace un arc de centre A, puis un arc de centre B. Tout point commun aux deux arcs est à $5$ cm de chacun des centres.')],
r'Deux arcs de rayon $5$ cm, l’un centré en A et l’autre en B.'),
('Joindre puis vérifier','On choisit une intersection et on trace les deux côtés manquants.',[
('Le tracé',r'On nomme C l’intersection du haut. Avec la règle, on trace les segments $[AC]$ et $[BC]$. Les arcs garantissent $AC=BC=5$ cm ; la base reste $AB=4$ cm.\n\n[IMAGE_2]'.replace(r'\n','\n')),
('La famille','Le triangle possède deux côtés de même longueur. Il est donc isocèle de sommet principal C ; les angles aux extrémités de la base sont égaux.')],
r'Triangle isocèle en C, avec $AC=BC=5$ cm et $AB=4$ cm.'),
('Contrôler l’autre choix','Toute intersection des deux arcs respecte les deux distances.',[
('Sous la base',r'On peut nommer K l’intersection du bas. Elle appartient aussi aux deux cercles de rayon $5$ cm. Les deux côtés issus de K mesurent donc encore $5$ cm ; la base mesure toujours $4$ cm. On contrôle avec le compas ou la règle graduée.\n\n[IMAGE_3]'.replace(r'\n','\n'))],
'Oui : l’autre intersection donne aussi un triangle respectant les longueurs.')],
'Ne pas ouvrir le compas à quatre centimètres pour les arcs : quatre est la longueur de la base ; les deux côtés demandés mesurent cinq.',
r'''1. Centres A et B, rayon $5$ cm.
2. Joindre l’intersection du haut à A et B ; triangle isocèle en C.
3. Oui, l’autre intersection respecte les mêmes distances.''')

ex(4136,'Synthèse - Un rectangle, ses diagonales et un cercle','hard',r'''
Sur une feuille, on veut construire un rectangle ABCD tel que $AB=6$ cm et $AD=4$ cm, puis un cercle associé à sa base. Les sommets A, B, C, D suivent le bord dans cet ordre.

[IMAGE_1]

1. Décrire puis réaliser la construction du rectangle avec la règle graduée et l'équerre. Ajouter les codes des angles droits.
2. Tracer les deux diagonales du rectangle. Placer M, milieu du segment [AB]. Quelles sont les longueurs AM et MB ?
3. Tracer le cercle de centre M passant par A. Quel rayon choisir ? Ce cercle passe-t-il aussi par B ? Justifier.
4. Le centre M appartient-il à ce cercle ? Et au disque de même centre et de même rayon ? Expliquer.
''',[
('Construire les quatre angles droits','On utilise l’équerre et une même largeur sur deux perpendiculaires à la base.',[
('Les étapes',r'On trace le segment $[AB]$ de $6$ cm. En A et en B, on trace les perpendiculaires à la droite $(AB)$, du même côté. On place D à $4$ cm de A et C à $4$ cm de B. On joint C à D, puis on contrôle les quatre angles droits et les côtés opposés. On ajoute les petits carrés de codage.')],
r'Rectangle de longueur $6$ cm et de largeur $4$ cm, quatre angles droits contrôlés.'),
('Joindre les sommets opposés et partager la base','Une diagonale relie deux sommets non voisins ; le milieu partage un segment en deux longueurs égales.',[
('Les deux diagonales',r'Les diagonales sont les segments $[AC]$ et $[BD]$.'),
('Le milieu de la base',r'$6\div2=3$ cm. On place M sur le segment $[AB]$ à $3$ cm de A ; il reste aussi $6-3=3$ cm jusqu’à B.')],
r'Diagonales $[AC]$ et $[BD]$ ; $AM=MB=3$ cm.'),
('Garder la distance au centre','Le rayon est la distance de M au point A par lequel le cercle doit passer.',[
('Tracer et contrôler',r'On pique le compas en M et on l’ouvre jusqu’à A, soit $3$ cm. On trace le cercle. Comme $MB=3$ cm aussi, B appartient au même cercle.\n\n[IMAGE_2]'.replace(r'\n','\n'))],
r'Rayon $3$ cm ; le cercle passe par A et par B.'),
('Distinguer centre, contour et disque','Le centre est à distance nulle de lui-même.',[
('Deux appartenances différentes',r'M n’est pas à $3$ cm de lui-même : il n’appartient pas au cercle. Il est plus proche que le rayon, donc il appartient au disque. Le disque contient tout l’intérieur et le contour.')],
'M n’appartient pas au cercle ; M appartient au disque.')],
'Le centre du cercle est le milieu de la base, pas l’intersection des diagonales du rectangle : on respecte le point M demandé.',
r'''1. Rectangle $6$ cm sur $4$ cm, quatre angles droits.
2. Diagonales AC et BD ; $AM=MB=3$ cm.
3. Rayon $3$ cm ; B est aussi sur le cercle.
4. M dans le disque, pas sur le cercle.''')

save('exercices.txt','\n===\n\n'.join(EX))
kept={4116,4123,4117,4118,4119,4120,4129,4132,4135,4136}
meta=json.loads((D/'source_en_ligne/meta.json').read_text(encoding='utf8'))
save('exercices_retires.txt','\n'.join(f"{e['id']} # {e['titre']} — variante remplacée par une tâche distincte dans les dix exercices conservés." for e in meta['exercices'] if e['id'] not in kept))
print('304 : cours, fiche, dix exercices et trente questions rédigés localement.')
