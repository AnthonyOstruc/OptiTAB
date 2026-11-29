# -*- coding: utf-8 -*-
"""Manuel et exercices originaux de symétrie CM2, rédaction locale."""
from pathlib import Path
import re,json
D=Path(__file__).resolve().parent
def save(n,s):
 s=re.sub(r'(\$[^$\n]+\$|\d) +(cm²|cm)\b',lambda m:m[1]+'\u00a0'+m[2],s.strip()+'\n');(D/n).write_text(s,encoding='utf8')
save('cours_307.txt',r'''
Titre: La symétrie axiale

<!-- optitab:1 -->
::: objectifs
- Comprendre la symétrie par pliage et superposition.
- Construire sur quadrillage avec un axe vertical, horizontal ou diagonal.
- Contrôler les points, les figures et leurs axes de symétrie.
:::

## I. Le pliage donne la règle

Plie une feuille le long d'une droite et marque un point à travers les deux épaisseurs. Quand tu déplies, les deux marques sont l'une en face de l'autre : elles se superposent si tu replies exactement au même endroit.

::: definition
Deux points sont **symétriques par rapport à une droite** lorsqu'ils se superposent par pliage le long de cette droite. Elle s'appelle l'**axe de symétrie**. On nomme souvent A' le symétrique de A ; A' se lit « A prime ».
:::

::: methode Axe vertical
Depuis A, aller jusqu'à l'axe en suivant une ligne horizontale du quadrillage. Compter les intervalles, puis reporter le même nombre de l'autre côté sur la **même ligne**. Placer A'. Le segment qui joint A à A' coupe l'axe à angle droit et l'axe le partage en deux parties égales.
:::

[IMAGE_1]

::: retenir
Un point situé sur l'axe ne bouge pas : son symétrique est lui-même. Un point extérieur change de côté et reste à la même distance de l'axe.
:::

## II. Un axe horizontal

::: methode
Cette fois, suivre une **colonne** du quadrillage jusqu'à l'axe. Compter les intervalles, puis descendre ou monter d'autant de l'autre côté. Le point image reste sur la même colonne. Pour une figure, procéder sommet par sommet, puis relier dans le même ordre.
:::

[IMAGE_2]

::: attention
Faire glisser le dessin vers le bas ne suffit pas. Le pliage retourne la figure : ce qui était tout en haut se retrouve tout en bas. Les points les plus proches de l'axe restent les plus proches.
:::

## III. Quand l'axe suit une diagonale

L'axe peut suivre les diagonales des carreaux, de coin en coin. Il n'est alors ni vertical ni horizontal. La règle du pliage reste la même.

::: methode Diagonale qui monte vers la droite
Choisir un point O du quadrillage situé sur l'axe. Repérer les déplacements horizontaux et verticaux de O jusqu'à A. Par le pliage, **droite devient haut**, **haut devient droite**, **gauche devient bas** et **bas devient gauche**. Reporter ces déplacements échangés depuis le même O.
:::

::: exemple
Depuis O, A est trois intervalles à droite et un vers le haut. Pour A', on fait trois vers le haut et un à droite. Les deux points sont bien de part et d'autre de la diagonale. Un point de la diagonale, comme M, reste en place.
:::

[IMAGE_3]

::: methode Diagonale qui descend vers la droite
Choisir encore un point O sur l'axe. Cette fois, le pliage transforme **droite en bas**, **bas en droite**, **gauche en haut** et **haut en gauche**. Par exemple, deux intervalles à gauche et un vers le bas deviennent deux vers le haut et un à droite. Contrôler au calque ou par pliage.
:::

[IMAGE_4]

::: attention
Ne pas recopier la méthode d'un axe vertical pour un axe diagonal : les deux points ne sont généralement ni sur la même ligne ni sur la même colonne. Choisir le bon échange de directions, puis contrôler le pliage.
:::

## IV. Construire une figure entière

::: methode
1. Nommer ses sommets et construire l'image de chacun.
2. Relier les points images dans le même ordre que les points de départ.
3. Reproduire les traits ou couleurs utiles.
4. Vérifier par pliage, avec du papier calque ou par superposition.
:::

[IMAGE_5]

::: propriete
La symétrie conserve les **longueurs**, les **angles** et les **aires**. La figure est retournée, mais elle garde sa taille et sa forme. Un segment de trois intervalles a une image de trois intervalles. L'image d'un carré est un carré de même côté.
:::

::: exemple Retrouver la figure de départ
Si l'on connaît seulement A', on peut refaire le pliage dans l'autre sens pour retrouver A. Construire le symétrique d'un symétrique, avec le **même axe**, redonne le point de départ.
:::

## V. Chercher les axes d'une figure

::: definition
Une droite est un axe de symétrie d'une figure si le pliage suivant cette droite superpose exactement la figure à elle-même. On contrôle tout le contour, pas seulement deux sommets.
:::

[IMAGE_6]

::: retenir Les figures usuelles
Un carré a quatre axes : ses deux diagonales et deux droites passant par les milieux des côtés opposés. Un rectangle **non carré** en a deux ; ses diagonales ne sont pas des axes. Un triangle équilatéral en a trois. Un cercle en a une infinité : toute droite passant par son centre est un axe.
:::

::: attention
Avoir deux côtés de même longueur ne suffit pas à prouver que le pliage fonctionne partout. Un dessin qui semble équilibré doit être contrôlé par superposition.
:::
''')
save('fiche_245.txt',r'''
Titre: La symétrie axiale

<!-- optitab:1 -->
::: retenir Le test
Le pliage le long de l'axe doit superposer les points ou les figures. A' se lit « A prime ». Un point sur l'axe reste en place.
:::

::: methode Sur quadrillage
- Axe **vertical** : même ligne, même nombre d'intervalles de chaque côté.
- Axe **horizontal** : même colonne, même nombre d'intervalles de chaque côté.
- Diagonale **montante** : depuis un point de l'axe, échanger droite/haut et gauche/bas.
- Diagonale **descendante** : échanger droite/bas et gauche/haut.

Construire chaque sommet, relier dans le même ordre, puis contrôler au calque ou par pliage.
:::

::: propriete
La taille et la forme sont conservées : mêmes longueurs, mêmes angles, même aire. Refaire la symétrie avec le même axe permet de revenir au départ.
:::

::: retenir Axes usuels
Carré : **4**. Rectangle non carré : **2**. Triangle équilatéral : **3**. Cercle : une infinité de droites passant par son centre.
:::

::: attention
Une copie simplement décalée n'est pas forcément le symétrique. Les diagonales d'un rectangle non carré ne sont pas ses axes.
:::
''')
EX=[]
def ex(i,title,diff,st,qs,w,sol):
 s=f'=== {title}\nId: {i}\nDifficulté: {diff}\n\nÉnoncé:\n<!-- optitab:1 -->\n{st.strip()}\n\nÉtapes:\n<!-- optitab:1 -->\n'
 for k,(h,m,steps,r) in enumerate(qs,1):
  s+=f'\n## Question {k} : {h}\n\n::: methode\n{m}\n:::\n'
  for sh,t in steps:s+=f'\n::: etape {sh}\n{t}\n:::\n'
  s+=f'\n::: resultat\n{r}\n:::\n'
 s+=f'\n::: attention Erreur fréquente\n{w}\n:::\n\nSolution:\n<!-- optitab:1 -->\n{sol}\n';EX.append(s)

ex(4158,'Découverte - Des points face à un axe vertical','easy',r'''
Reproduire le quadrillage et l'axe orange. Un intervalle est l'espace entre deux lignes voisines. A' désignera le symétrique de A et se lit « A prime ».

[IMAGE_1]

1. Construire A', symétrique de A. Sur quelle ligne et à quelle distance de l'axe le placer ?
2. Construire B', puis comparer les distances de B et B' à l'axe.
3. Où se trouve le symétrique du point M ? Vérifier par pliage.
''',[
('Rester sur la même ligne','Un axe vertical associe deux points sur une ligne horizontale.',[('Placer A prime','A est deux intervalles à gauche de l’axe. Sur sa ligne, on compte deux intervalles à droite de l’axe pour placer A’.')],
'A’ est sur la ligne de A, deux intervalles à droite de l’axe.'),
('Reporter la même distance','On compte depuis l’axe, pas depuis le bord de la feuille.',[('Placer B prime','B est trois intervalles à gauche de l’axe. On place B’ sur la même ligne, trois intervalles à droite. Les deux distances à l’axe sont donc égales.\n\n[IMAGE_2]')],
'B et B’ sont chacun à trois intervalles de l’axe.'),
('Traiter un point de l’axe','Le pliage ne déplace pas les points de la ligne de pli.',[('Observer M','M est sur l’axe : il reste exactement sur lui-même quand on plie. Son symétrique se confond donc avec M.')],
'Le symétrique de M est M lui-même.')],
'Ne pas placer tous les points à la même distance de l’axe : chacun garde sa propre distance.',
'1. A’ deux intervalles à droite, même ligne.\n2. B’ trois intervalles à droite, même ligne.\n3. M reste en place.')

ex(4159,'Découverte - Retourner un drapeau par pliage','easy',r'''
Le petit drapeau est au-dessus d'un axe horizontal orange. Son mât est [ST] et sa partie triangulaire a pour sommets T, U, V. Reproduire le dessin sur quadrillage.

[IMAGE_1]

1. Construire S' et T', images des extrémités du mât.
2. Construire U' et V', puis tracer le drapeau image.
3. Quel point image est le plus proche de l'axe ? Le haut du mât reste-t-il en haut après le pliage ?
''',[
('Suivre les colonnes','Chaque point garde sa colonne et change de côté de l’axe.',[('Le mât','S est un intervalle au-dessus de l’axe : S’ est un intervalle en dessous. T est trois intervalles au-dessus : T’ est trois en dessous. On relie S’ à T’.')],
'S’ est un intervalle sous l’axe ; T’ est trois sous l’axe, sur leurs colonnes respectives.'),
('Reproduire le triangle','On construit les sommets avant de les relier.',[('La partie triangulaire','U est trois intervalles au-dessus de l’axe : U’ est trois sous l’axe sur la colonne de U. V est deux au-dessus : V’ est deux en dessous sur sa colonne. Relier T’, U’, V’, puis revenir à T’.\n\n[IMAGE_2]')],
'Le triangle T’U’V’ et le mât S’T’ forment le drapeau retourné.'),
('Comparer les distances à l’axe','La proximité de l’axe est conservée.',[('Observer les positions','S’ est à un intervalle, V’ à deux, T’ et U’ à trois : S’ est le plus proche. T, qui était tout en haut du mât, devient T’, tout en bas.')],
'S’ est le plus proche ; le haut du mât devient le bas.')],
'Une simple descente du dessin ne reproduit pas le retournement du pliage.',
'1. S’ un intervalle sous l’axe ; T’ trois.\n2. U’ trois et V’ deux, sur les mêmes colonnes.\n3. S’ est le plus proche ; le mât est retourné.')

ex(4160,'Découverte - Suivre une diagonale montante','easy',r'''
L'axe orange suit une diagonale qui monte vers la droite. O et M sont sur cet axe. Depuis O, A est trois intervalles à droite et un vers le haut.

[IMAGE_1]

1. Quels déplacements depuis O donnent A' après le pliage ?
2. Placer A' sur le quadrillage et vérifier par pliage ou au calque.
3. Où placer le symétrique de M ? Pourquoi O peut-il servir de repère avant et après le pliage ?
''',[
('Échanger les deux directions','Pour cette diagonale, droite devient haut et haut devient droite.',[('Transformer le trajet','Les trois intervalles à droite deviennent trois vers le haut. L’intervalle vers le haut devient un à droite.')],
'Depuis O : trois vers le haut et un à droite.'),
('Partir du même point de l’axe','O ne bouge pas pendant le pliage.',[('Placer et contrôler','Depuis O, on monte de trois intervalles, puis on va d’un intervalle à droite. Le point obtenu est A’. Le pliage suivant l’axe orange superpose A et A’.\n\n[IMAGE_2]')],
'A’ est un intervalle à droite et trois au-dessus de O.'),
('Reconnaître les points fixes','Tous les points de l’axe se superposent à eux-mêmes.',[('M et O','M et O sont sur la droite de pliage. M reste M et O reste O ; le même O sert donc de départ pour les deux trajets.')],
'M reste en place ; O reste aussi en place.')],
'Échanger les nombres sans tenir compte du sens de la diagonale peut donner un mauvais point.',
'1. Trois vers le haut, un à droite depuis O.\n2. Placer A’ et contrôler au pliage.\n3. M et O sont fixes car sur l’axe.')

ex(4161,'Entraînement - Un segment devant une diagonale descendante','medium',r'''
L'axe orange descend vers la droite. O est sur cet axe. Depuis O, A est deux intervalles à gauche et un vers le bas ; B est un intervalle vers le bas. Reproduire les points et le segment [AB].

[IMAGE_1]

1. Construire A' et B' : décrire les déplacements depuis O adaptés à cette diagonale.
2. Tracer le segment image. Combien d'intervalles mesure-t-il ? Comparer avec AB.
3. Le segment horizontal de départ reste-t-il horizontal ? La longueur a-t-elle changé ?
''',[
('Choisir les bons échanges','Pour la diagonale descendante, gauche devient haut et bas devient droite.',[('Deux extrémités','Pour A’ : deux vers le haut et un à droite depuis O. Pour B’ : un à droite depuis O. On place ces deux points.\n\n[IMAGE_2]')],
'A’ : un à droite et deux au-dessus de O ; B’ : un à droite de O.'),
('Relier les images','L’image d’un segment joint les images de ses extrémités.',[('Compter','On relie A’ à B’. Ils sont sur la même colonne et séparés par deux intervalles. A et B étaient séparés par deux intervalles sur leur ligne.')],
'A’B’ et AB mesurent chacun deux intervalles.'),
('Distinguer direction et longueur','Le pliage peut changer la direction, mais conserve les longueurs.',[('Comparer','[AB] est horizontal, tandis que [A’B’] est vertical. Les deux segments sont pourtant superposables au pliage et de même longueur.')],
'Le segment devient vertical ; sa longueur reste la même.')],
'Avec cette diagonale, « gauche » devient « haut » : ne pas appliquer les échanges de la diagonale montante.',
'1. A’ un à droite et deux au-dessus de O ; B’ un à droite.\n2. Deux intervalles.\n3. Segment vertical, même longueur.')

ex(4172,'Entraînement - Construire et contrôler un triangle image','medium',r'''
Construire le symétrique du triangle ABC par rapport à l'axe vertical orange. Le dessin est à reproduire sur quadrillage.

[IMAGE_1]

1. Placer A', B', C' et donner pour chacun la distance à l'axe, en intervalles.
2. Relier les points dans le bon ordre. Si AB mesure trois intervalles, quelle est la longueur de A'B' ?
3. Le triangle a-t-il changé de taille ou d'angles ? Expliquer un contrôle avec du papier calque.
''',[
('Construire chaque sommet','Même ligne et même distance de l’autre côté.',[('Les trois placements','A est à quatre intervalles à gauche de l’axe, B à un et C à trois. On place leurs images à quatre, un et trois intervalles à droite, chacune sur la ligne du point de départ.\n\n[IMAGE_2]')],
'Distances à l’axe : A et A’, quatre ; B et B’, un ; C et C’, trois.'),
('Garder les correspondances','A’ se relie à B’, B’ à C’ et C’ à A’.',[('Le contour et la longueur','On trace les trois segments correspondants. La symétrie conserve les longueurs : si AB mesure trois intervalles, A’B’ mesure aussi trois intervalles.')],
'Triangle A’B’C’ ; A’B’ mesure trois intervalles.'),
('Contrôler la superposition','Le calque retourne la figure comme le pliage.',[('Tester tout le contour','On décalque ABC et l’axe. On retourne le calque en gardant l’axe superposé à lui-même. Les sommets et les côtés doivent coïncider avec A’B’C’. Les longueurs et les angles sont conservés.')],
'Même taille et mêmes angles ; le triangle est retourné et superposable.')],
'Ne pas relier A’ à un sommet d’origine : on relie les trois points images entre eux.',
'1. Quatre, un et trois intervalles à droite de l’axe.\n2. Relier A’, B’, C’ ; A’B’ vaut trois intervalles.\n3. Même taille et mêmes angles, à vérifier au calque.')

ex(4162,'Entraînement - Chercher tous les axes d’une figure','medium',r'''
Les figures sont un carré, un rectangle non carré, un triangle équilatéral et un cercle. Tracer leurs axes sur une reproduction des modèles ; vérifier par pliage ou au calque.

[IMAGE_1]

1. Donner et décrire tous les axes du carré et du rectangle non carré.
2. Faire de même pour le triangle équilatéral et le cercle.
3. Une diagonale du rectangle non carré est-elle un axe ? Expliquer pourquoi il faut vérifier tout le contour.
''',[
('Tester les pliages possibles','Un axe doit superposer toute la figure à elle-même.',[('Carré et rectangle','Le carré admet ses deux diagonales et les deux droites passant par les milieux des côtés opposés : quatre axes. Le rectangle non carré admet seulement les deux droites passant par les milieux des côtés opposés : deux axes.')],
'Carré : quatre axes ; rectangle non carré : deux.'),
('Chercher les autres pliages','Les sommets ou le centre donnent des repères.',[('Triangle et cercle','Dans le triangle équilatéral, chaque droite reliant un sommet au milieu du côté opposé est un axe : trois axes. Dans le cercle, toute droite passant par le centre est un axe : on peut en tracer autant que l’on veut.\n\n[IMAGE_2]')],
'Triangle équilatéral : trois ; cercle : une infinité de droites passant par le centre.'),
('Ne pas confondre diagonale et axe','Le pliage doit faire coïncider les côtés, pas seulement garder deux sommets.',[('Le rectangle non carré','Le pliage suivant une diagonale garde ses extrémités, mais ne superpose pas les deux autres sommets ni les côtés de longueurs différentes. La diagonale n’est donc pas un axe.')],
'Non : les deux parties du rectangle non carré ne se superposent pas par ce pliage.')],
'Le carré est un rectangle particulier : préciser « non carré » quand on annonce seulement deux axes.',
'1. Carré quatre, rectangle non carré deux.\n2. Triangle équilatéral trois, cercle une infinité.\n3. Non : le pliage ne superpose pas tout le rectangle.')

ex(4177,'Problème - La copie qui a seulement glissé','medium',r'''
À gauche de l'axe vertical, le triangle bleu est la figure de départ. Le triangle en pointillés à droite est une proposition de symétrique. R est le sommet proposé pour l'image du point P.

[IMAGE_1]

1. P et R sont-ils à la même distance de l'axe ? La proposition peut-elle être correcte ?
2. Placer le véritable point P', image de P.
3. Corriger le triangle entier et expliquer ce qui distingue le retournement d'une simple copie déplacée.
''',[
('Comparer les distances','Un point et son image doivent être aussi éloignés de l’axe.',[('Le mauvais sommet','P est un intervalle à gauche de l’axe ; R est trois intervalles à droite. Les distances sont différentes : R ne peut pas être l’image de P.')],
'Non : un intervalle pour P, trois pour R ; la proposition est fausse.'),
('Construire le bon point','P’ reste sur la ligne de P et change de côté.',[('Réparer le placement','Sur la ligne de P, on compte un intervalle à droite de l’axe et on place P’.')],
'P’ est un intervalle à droite de l’axe, sur la ligne de P.'),
('Retourner toute la figure','Chaque sommet doit respecter la règle, pas seulement la pointe.',[('Reprendre les trois sommets','Les deux autres sommets d’origine sont trois intervalles à gauche de l’axe : leurs images se placent trois à droite, chacune sur sa ligne. On les relie à P’. La pointe tournée vers la droite à gauche de l’axe se tourne vers la gauche à droite de l’axe.\n\n[IMAGE_2]')],
'Le triangle corrigé est retourné ; une copie simplement glissée garde sa direction et ne convient pas ici.')],
'Deux triangles de même taille ne sont pas forcément symétriques par rapport à l’axe donné.',
'1. P à un intervalle, R à trois : faux.\n2. P’ un intervalle à droite.\n3. Placer les autres sommets à trois intervalles à droite et relier : la pointe est retournée.')

ex(4175,'Problème - Retrouver une figure de départ','hard',r'''
On ne connaît que la figure A'B'C'D', située sous l'axe horizontal orange. Retrouver ABCD, dont elle est le symétrique. Les apostrophes indiquent les points images.

[IMAGE_1]

1. Retrouver A et B en expliquant les distances à l'axe.
2. Retrouver C et D, puis tracer la figure ABCD.
3. Pourquoi la même construction permet-elle d'aller de la figure de départ à son image et de revenir à la figure de départ ?
''',[
('Repartir des points connus','Le pliage fonctionne dans les deux sens.',[('A et B','A’ et B’ sont trois intervalles sous l’axe. On place A et B trois intervalles au-dessus, sur leurs colonnes respectives.')],
'A et B sont trois intervalles au-dessus de l’axe, sur les colonnes de A’ et B’.'),
('Compléter le contour','Appliquer la même règle aux deux autres sommets.',[('C et D','C’ et D’ sont un intervalle sous l’axe. On place C et D un intervalle au-dessus, sur leurs colonnes. Relier A, B, C, D puis A.\n\n[IMAGE_2]')],
'C et D un intervalle au-dessus ; le quadrilatère ABCD est reconstruit.'),
('Comprendre le retour','Replier au même endroit superpose les mêmes marques.',[('Aller et retour','La distance à l’axe reste la même. Le premier passage change de côté ; le second, avec le même axe, change encore de côté et revient sur le point initial. On peut le vérifier au calque.')],
'Avec le même axe, le symétrique du symétrique est le point de départ.')],
'Le signe prime fait partie du nom du point : il n’oblige pas à construire seulement dans un sens.',
'1. A et B trois intervalles au-dessus.\n2. C et D un intervalle au-dessus ; relier dans l’ordre.\n3. Deux passages avec le même axe ramènent au départ.')

ex(4174,'Problème - Compléter un logo de cases','hard',r'''
Quatre cases bleues forment un motif d'un seul côté de l'axe diagonal montant. Chaque case représente un carré de 1 cm de côté. Reproduire puis compléter le logo pour que l'axe orange soit un axe de symétrie.

[IMAGE_1]

1. Construire les quatre cases images. Expliquer comment contrôler leur position.
2. Combien de cases colorées le logo complet contient-il ? Pourquoi aucune n'est comptée deux fois ?
3. Quelle est l'aire de la partie ajoutée, puis celle du logo complet ?
''',[
('Refléter chaque case','Une case entière se superpose à une case entière par ce pliage.',[('Reporter le motif','On construit les images des sommets des quatre cases, en échangeant droite et haut depuis un point de l’axe. On colorie les cases correspondantes de l’autre côté. On contrôle au calque : chaque case bleue doit couvrir exactement une case ajoutée.\n\n[IMAGE_2]')],
'Quatre cases images sont ajoutées de l’autre côté de la diagonale.'),
('Compter sans chevauchement','Les deux groupes sont de part et d’autre de l’axe.',[('Réunir les groupes',r'Les quatre cases de départ ne coupent pas l’axe ; leurs quatre images occupent d’autres cases. Donc $4+4=8$ cases différentes.')],
'Huit cases colorées, sans case commune aux deux groupes.'),
('Utiliser l’aire d’une case','Une case d’un centimètre de côté a une aire d’un centimètre carré.',[('Calculer',r'Partie ajoutée : $4\times1=4$ cm². Logo complet : $8\times1=8$ cm². Les deux parties ont la même aire, comme le prévoit la symétrie.')],
'Partie ajoutée : 4 cm² ; logo complet : 8 cm².')],
'On ne compte pas les traits du quadrillage : l’aire se calcule en comptant les cases entières coloriées.',
'1. Ajouter les quatre cases symétriques.\n2. Huit cases différentes.\n3. Ajout : 4 cm² ; total : 8 cm².')

ex(4178,'Synthèse - Un motif et deux lignes de pliage','hard',r'''
Trois cases bleues sont dans la partie en haut à droite. L'axe vertical et l'axe horizontal orange séparent le quadrillage en quatre parties. On veut compléter le motif pour que chacune des deux droites soit un axe de symétrie.

[IMAGE_1]

1. Ajouter le symétrique des trois cases par rapport à l'axe vertical.
2. Prendre maintenant les six cases du haut et construire leur symétrique par rapport à l'axe horizontal.
3. Combien de cases sont colorées à la fin ? Décrire les deux contrôles par pliage nécessaires.
''',[
('Compléter d’abord le haut','Le premier pliage échange droite et gauche.',[('Trois cases supplémentaires','On reporte chaque case bleue de l’autre côté de l’axe vertical, à la même distance. Trois cases apparaissent en haut à gauche ; on a maintenant trois cases dans chacune des deux parties du haut.')],
'Six cases sont colorées dans le haut : trois à droite et trois à gauche.'),
('Refléter tout ce qui est au-dessus','Le deuxième pliage échange le haut et le bas.',[('Six nouvelles cases','On construit sous l’axe horizontal les images des six cases du haut. On obtient trois cases en bas à droite et trois en bas à gauche. Aucune case de départ ne coupe les axes.\n\n[IMAGE_2]')],
'Les quatre parties contiennent chacune trois cases colorées.'),
('Compter puis contrôler chaque axe','Les quatre groupes occupent des cases distinctes.',[('Compter',r'$3+3+3+3=12$ cases colorées.'),('Vérifier','En pliant selon l’axe vertical, les cases de droite couvrent celles de gauche, en haut comme en bas. En pliant selon l’axe horizontal, les cases du haut couvrent celles du bas, à droite comme à gauche. Les deux contrôles sont nécessaires.')],
'Douze cases ; vérifier séparément le pliage vertical et le pliage horizontal.')],
'Au deuxième pliage, il faut refléter les six cases du haut, pas seulement les trois cases bleues d’origine.',
'1. Ajouter trois cases en haut à gauche.\n2. Ajouter les six images en bas.\n3. Douze cases ; contrôler les deux lignes de pliage.')
save('exercices.txt','\n===\n\n'.join(EX))
kept={4158,4159,4160,4161,4172,4162,4177,4175,4174,4178}
meta=json.loads((D/'source_en_ligne/meta.json').read_text(encoding='utf8'))
save('exercices_retires.txt','\n'.join(f"{e['id']} # Variante remplacée par une tâche distincte de pliage, construction, contrôle, reconstruction ou pavage parmi les dix exercices retenus." for e in meta['exercices'] if e['id'] not in kept))
print('306 : cours, fiche, dix exercices et trente questions rédigés localement.')
