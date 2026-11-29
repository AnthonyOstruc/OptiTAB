# -*- coding: utf-8 -*-
from pathlib import Path
import json,re
D=Path(__file__).resolve().parent
def write(n,s):
 s=re.sub(r'(?<=\$) (?=(?:mm|cm|dm|dam|hm|km|m|mg|cg|dg|dag|hg|kg|g|t|mL|cL|dL|daL|hL|L)\b)','\u00a0',s)
 (D/n).write_text(s.strip()+'\n',encoding='utf8')
write('etat.json',json.dumps({'statut':'en_cours','agent':'CM2 B','maj':'2026-11-10'},ensure_ascii=False))
write('cours_302.txt',r'''
Titre: Longueurs, masses, contenances et périmètres

<!-- optitab:1 -->
::: objectifs
- Choisir une unité, estimer et contrôler une mesure.
- Expliquer une conversion par les relations entre unités.
- Lire une règle graduée et comparer des mesures.
- Calculer un contour et résoudre des problèmes de mesures.
:::

## I. Estimer avant de mesurer

Pour préparer une sortie, on vérifie la distance à parcourir, la masse des sacs et la contenance des gourdes. Ce sont trois grandeurs différentes.

::: definition
Une **longueur** mesure une distance. Une **masse** se mesure avec une balance. Une **contenance** indique la quantité qu'un récipient peut contenir.
:::

| Grandeur | Repère utile | Instrument possible |
|---|---|---|
| Longueur | une règle d'écolier : environ $30$ cm | règle, mètre ruban |
| Masse | un paquet de farine : souvent $1$ kg | balance |
| Contenance | une grande bouteille d'eau : souvent $1{,}5$ L | verre doseur |

::: methode Choisir et vérifier
1. Identifier la grandeur : distance, masse ou contenance.
2. Choisir une unité qui donne un nombre commode : cm pour un crayon, km pour un trajet entre villes.
3. Prévoir une valeur plausible, puis mesurer ou calculer.
4. Comparer au repère : une gourde de $750$ L serait invraisemblable ; $750$ mL est plausible.
:::

## II. Les unités et leurs relations

::: propriete Les unités de longueur
Du plus petit au plus grand : millimètre (mm), centimètre (cm), décimètre (dm), mètre (m), décamètre (dam), hectomètre (hm), kilomètre (km).

Entre deux unités voisines de cette liste, la plus grande vaut dix fois la plus petite : $1$ cm $=10$ mm ; $1$ dm $=10$ cm ; $1$ m $=10$ dm ; $1$ dam $=10$ m ; $1$ hm $=10$ dam ; $1$ km $=10$ hm.

Ainsi $1$ m $=100$ cm $=1\,000$ mm et $1$ km $=1\,000$ m.
:::

::: propriete Les unités de masse
Milligramme (mg), centigramme (cg), décigramme (dg), gramme (g), décagramme (dag), hectogramme (hg), kilogramme (kg) : chaque unité vaut dix fois la précédente.

Par exemple $1$ g $=10$ dg $=100$ cg $=1\,000$ mg ; $1$ kg $=10$ hg $=100$ dag $=1\,000$ g.

Une tonne (t) vaut $1\,000$ kg. Une tonne ne vaut pas dix kilogrammes.
:::

::: propriete Les unités de contenance
Millilitre (mL), centilitre (cL), décilitre (dL), litre (L), décalitre (daL), hectolitre (hL) : chaque unité vaut dix fois la précédente.

$1$ L $=10$ dL $=100$ cL $=1\,000$ mL ; $1$ daL $=10$ L et $1$ hL $=100$ L.
:::

::: methode Convertir sans changer la grandeur
Écrire la relation entre les unités, puis compter les petites unités ou les regrouper en grandes unités. On explique le calcul ; on n'utilise pas un tableau pour déplacer des chiffres.

Le nombre change, mais la longueur, la masse ou la contenance reste la même.
:::

::: exemple Trois conversions expliquées
- $2{,}4$ m : chaque mètre contient $100$ cm ; $2{,}4\times100=240$. Donc $2{,}4$ m $=240$ cm.
- $1\,250$ g : $1\,000$ g font $1$ kg, les $250$ g restants font un quart de kilogramme. Donc $1\,250$ g $=1{,}25$ kg.
- $3{,}5$ hL : chaque hectolitre contient $100$ L ; $3{,}5\times100=350$. Donc $3{,}5$ hL $=350$ L.
:::

::: exemple Comparer dans la même unité
Un sac de $2$ kg et $80$ g a une masse de $2\,000+80=2\,080$ g. Il est moins lourd qu'un sac de $2{,}1$ kg, car ce dernier pèse $2\,100$ g et $2\,080<2\,100$.
:::

## III. Lire une règle et calculer des mesures

[IMAGE_1]

::: methode Lire les graduations
Repérer l'unité et la valeur d'un petit intervalle. Lire les deux extrémités. Si l'objet ne commence pas au zéro, soustraire la lecture du début à celle de la fin.

Sur la règle dessinée, chaque petit intervalle vaut $1$ mm. Le segment va de $12$ mm à $57$ mm : $57-12=45$ mm, soit $4{,}5$ cm. Le nombre $57$ indique une position, pas la longueur du segment.
:::

::: exemple Découper un cordon
On retire $65$ cm d'un cordon de $1{,}8$ m. On choisit les centimètres : $1{,}8$ m $=180$ cm, car $1$ m $=100$ cm.

$$180-65=115$$

Il reste $115$ cm, soit $1{,}15$ m. Contrôle : $115+65=180$ cm.
:::

::: attention Avant tout calcul
On ne réunit pas directement $1{,}8$ m et $65$ cm en calculant $1{,}8-65$. On choisit d'abord une unité commune. On ne mesure pas la taille de l'image sur l'écran : on lit les graduations et les cotes indiquées.
:::

## IV. Le périmètre : suivre tout le contour

::: definition
Le **périmètre** d'une figure est la longueur de son contour. Pour un polygone, on additionne chaque côté du bord extérieur une seule fois. Un trait intérieur ne fait pas partie de ce contour.
:::

[IMAGE_2]

::: exemple Rectangle et carré
Le rectangle mesure $6$ cm sur $4$ cm. Son contour comporte deux côtés de chaque longueur :

$$6+4+6+4=20$$

Son périmètre vaut $20$ cm. On peut regrouper les côtés, mais il faut toujours comprendre lesquels on compte.

Un carré de côté $3$ cm a quatre côtés égaux : $3+3+3+3=12$ cm. Multiplier le côté par quatre est un raccourci qui vient du contour.
:::

[IMAGE_3]

::: exemple Un contour avec un creux
Sur la figure en L, on suit aussi les deux côtés du creux : $7+2+4+3+3+5=24$ cm. Le trait pointillé est intérieur : on ne l'ajoute pas.
:::

::: attention Contour et surface
Une clôture suit le bord du terrain : on cherche une longueur, en m. Couvrir le sol concerne la surface, une autre grandeur. Si une ouverture reste sans clôture, sa longueur est retirée au périmètre.
:::

## V. Résoudre et contrôler

::: methode
1. Repérer les données, la grandeur cherchée et les unités.
2. Estimer ce qui serait plausible.
3. Convertir dans une unité commune en donnant la relation utilisée.
4. Organiser les étapes : réunir, retirer, partager ou suivre un contour.
5. Vérifier le résultat et conclure avec l'unité. Pour un achat par rouleaux entiers, vérifier que la longueur achetée suffit.
:::

::: retenir
- Une conversion conserve la grandeur.
- Les relations entre unités expliquent les calculs.
- Une position sur une règle n'est pas une longueur.
- Le périmètre est la longueur de tout le bord extérieur.
- Un résultat doit être plausible et accompagné de son unité.
:::
''')
write('fiche_240.txt',r'''
Titre: Longueurs, masses, contenances et périmètres

<!-- optitab:1 -->
::: retenir Choisir et convertir
Longueur : règle ou mètre ; masse : balance ; contenance : récipient gradué. Estimer avec un repère : règle $30$ cm, farine $1$ kg, bouteille $1{,}5$ L.

Longueurs : mm, cm, dm, m, dam, hm, km. Masses : mg, cg, dg, g, dag, hg, kg. Contenances : mL, cL, dL, L, daL, hL. Dans chacune de ces listes, une unité vaut dix fois la précédente.

$1$ km $=1\,000$ m ; $1$ m $=100$ cm ; $1$ kg $=1\,000$ g ; $1$ t $=1\,000$ kg ; $1$ L $=1\,000$ mL ; $1$ hL $=100$ L.
:::

::: methode Expliquer puis calculer
- Conversion : $2{,}4$ m $=240$ cm, car chaque mètre contient $100$ cm.
- Comparaison ou calcul : choisir une unité commune.
- Règle décalée : lecture de fin moins lecture du début.
- Périmètre : additionner tous les côtés du contour une fois. Rectangle : deux longueurs et deux largeurs ; carré : quatre côtés égaux.
:::

::: attention Contrôler
La grandeur ne change pas quand l'unité change. Ne pas compter les traits intérieurs dans le contour. Pour une clôture, retirer les ouvertures ; pour un achat en lots entiers, acheter assez. Terminer par une unité et vérifier la vraisemblance.
:::
''')
EX=[]
def q(i,title,method,steps,result):
 return f'## Question {i} : {title}\n\n::: methode\n{method}\n:::\n\n'+'\n\n'.join(f'::: etape {h}\n{s}\n:::' for h,s in steps)+f'\n\n::: resultat\n{result}\n:::'
def ex(eid,title,diff,eno,qs,att,sol):
 EX.append(f'=== {title}\nId: {eid}\nDifficulté: {diff}\n\nÉnoncé:\n<!-- optitab:1 -->\n{eno.strip()}\n\nÉtapes:\n<!-- optitab:1 -->\n'+'\n\n'.join(qs)+f'\n\n::: attention À vérifier\n{att}\n:::\n\nSolution:\n<!-- optitab:1 -->\n{sol.strip()}\n\n===')
ex(4053,'Découverte - Choisir des mesures plausibles','easy',r'''
1. Choisir la mesure plausible pour chaque situation et nommer la grandeur : un crayon ($18$ mm ou $18$ cm), une pomme ($150$ g ou $150$ kg), une gourde ($750$ mL ou $750$ L). Justifier avec un repère.
2. Choisir une unité adaptée : la distance entre deux villes, la masse d'un camion chargé, la contenance d'une citerne de plusieurs centaines de litres. Expliquer les choix.
3. Léa estime qu'un couloir mesure environ $8$ m. Sa mesure donne $7{,}8$ m. Est-ce cohérent ? Et si elle avait annoncé $78$ m ?
''',[
q(1,'Trois grandeurs','On compare chaque proposition à un objet connu.', [('Les repères',r'Un crayon est plus court qu’une règle de $30$ cm : $18$ cm est plausible. Une pomme est bien plus légère qu’un paquet de farine de $1$ kg : $150$ g est plausible. Une gourde contient moins qu’une bouteille de $1{,}5$ L : $750$ mL, soit trois quarts de litre, est plausible.')],r'Crayon : longueur, $18$ cm ; pomme : masse, $150$ g ; gourde : contenance, $750$ mL.'),
q(2,'Des unités adaptées','On choisit une unité qui évite un nombre inutilement grand.', [('Trois choix',r'Un trajet entre villes se décrit commodément en kilomètres. La masse d’un camion chargé se décrit en tonnes. Une citerne de plusieurs centaines de litres peut se décrire en hectolitres : $1$ hL $=100$ L.')],r'Kilomètre (km), tonne (t), hectolitre (hL).'),
q(3,'Vérifier une estimation','Une estimation donne une grandeur proche, sans être une mesure exacte.', [('Comparer',r'$7{,}8$ m est proche de $8$ m : l’écart est $0{,}2$ m. En revanche, $78$ m est presque dix fois plus long : il faut contrôler la lecture ou l’unité.')],r'$7{,}8$ m est cohérent ; $78$ m doit être vérifié.')],r'Choisir une mesure plausible demande de regarder le nombre ET l’unité.',r'1. $18$ cm ; $150$ g ; $750$ mL. 2. km ; t ; hL. 3. Oui pour $7{,}8$ m, non pour $78$ m.')
ex(4054,'Découverte - Lire une règle sans partir de zéro','easy',r'''
La règle dessinée est graduée en millimètres. Chaque petit intervalle vaut $1$ mm. Lire le dessin ; ne pas mesurer l'écran.

[IMAGE_1]

1. Lire les positions des deux extrémités du segment, puis calculer sa longueur.
2. Exprimer cette longueur en centimètres en expliquant la relation utilisée.
3. Un autre segment mesure $5{,}6$ cm. Lequel est le plus long et de combien de millimètres ?
''',[
q(1,'Des positions à une longueur','On retire la position du début à celle de la fin.', [('Lire puis soustraire',r'Le début est à $17$ mm ; la fin est à $69$ mm. $69-17=52$ mm.'),('La lecture expliquée',r'[IMAGE_2]')],r'Le segment mesure $52$ mm.'),
q(2,'Changer d’unité','Dix millimètres forment un centimètre.', [('Regrouper',r'$50$ mm font $5$ cm et $2$ mm font $0{,}2$ cm. Donc $52$ mm $=5{,}2$ cm.')],r'$5{,}2$ cm.'),
q(3,'Comparer les segments','On exprime les deux longueurs en millimètres.', [('Calculer l’écart',r'$5{,}6$ cm $=56$ mm, car $1$ cm $=10$ mm. $56>52$ et $56-52=4$ mm.')],r'Le second segment est plus long de $4$ mm.')],r'$69$ mm est la position de la fin, pas la longueur du segment : il commence à $17$ mm.',r'1. $17$ mm et $69$ mm ; longueur $52$ mm. 2. $5{,}2$ cm. 3. Second segment, $4$ mm de plus.')
ex(4058,'Découverte - Suivre tous les côtés du contour','easy',r'''
Les dessins portent les longueurs utiles ; ils ne sont pas à mesurer sur l'écran.

[IMAGE_1]

1. Calculer le périmètre du triangle dont les côtés mesurent $4$ cm, $5$ cm et $6$ cm.
2. Calculer le périmètre de la figure en L. Ses côtés, en suivant le bord, mesurent $8$ cm, $3$ cm, $5$ cm, $3$ cm, $3$ cm et $6$ cm.
3. Le trait pointillé de $3$ cm appartient-il au contour extérieur ? Expliquer pourquoi l'ajouter donnerait un résultat faux.
''',[
q(1,'Le triangle','On fait une fois le tour de ses trois côtés.', [('Additionner',r'$4+5+6=15$ cm.')],r'Le périmètre du triangle vaut $15$ cm.'),
q(2,'Le L','On suit les six côtés, y compris les deux côtés du creux.', [('Faire le tour',r'$8+3=11$, puis $11+5=16$, $16+3=19$, $19+3=22$ et $22+6=28$.'),('Les contours complétés',r'[IMAGE_2]')],r'Le périmètre du L vaut $28$ cm.'),
q(3,'Un trait intérieur','Seul le bord séparant la figure de l’extérieur compte.', [('Distinguer les traits',r'Le trait pointillé est à l’intérieur. Il ne fait pas partie du tour. L’ajouter donnerait $28+3=31$ cm et compterait une longueur qui ne borde pas l’extérieur.')],r'On ne compte pas le trait pointillé ; le périmètre reste $28$ cm.')],r'Un creux fait partie du contour ; un trait intérieur n’en fait pas partie.',r'1. $15$ cm. 2. $28$ cm. 3. Non ; $31$ cm serait faux.')
ex(4060,'Entraînement - Expliquer les relations de longueur','medium',r'''
Un parcours de randonnée comporte un premier tronçon de $1{,}2$ km, un deuxième de $3$ hm et un troisième de $8$ dam.

1. Convertir chaque tronçon en mètres en écrivant la relation utilisée. Calculer la longueur totale en mètres, puis en kilomètres.
2. Une sangle mesure $24$ dm. Exprimer sa longueur en mètres, puis en centimètres. Expliquer les regroupements.
3. Une vis mesure $35$ mm. Exprimer sa longueur en centimètres et comparer à $0{,}04$ m.
''',[
q(1,'Un parcours en trois parties','On choisit les mètres pour réunir les longueurs.', [('Relations et conversions',r'$1$ km $=1\,000$ m, donc $1{,}2$ km $=1\,200$ m. $1$ hm $=100$ m, donc $3$ hm $=300$ m. $1$ dam $=10$ m, donc $8$ dam $=80$ m.'),('Réunir',r'$1\,200+300+80=1\,580$ m. Les $580$ m représentent $0{,}58$ km, donc $1\,580$ m $=1{,}58$ km.')],r'Le parcours mesure $1\,580$ m, soit $1{,}58$ km.'),
q(2,'La sangle','On regroupe dix décimètres par mètre, ou dix centimètres par décimètre.', [('Deux unités',r'$24$ dm contiennent deux groupes de $10$ dm et $4$ dm : $2{,}4$ m. Comme $1$ dm $=10$ cm, $24\times10=240$ cm.')],r'$24$ dm $=2{,}4$ m $=240$ cm.'),
q(3,'La vis','On utilise une même petite unité pour comparer.', [('Convertir et comparer',r'$10$ mm font $1$ cm : $35$ mm $=3{,}5$ cm. $0{,}04$ m $=4$ cm, car $1$ m $=100$ cm. $3{,}5<4$.')],r'La vis mesure $3{,}5$ cm ; elle est plus courte que $0{,}04$ m.')],r'Les symboles dm et dam désignent deux unités différentes : $1$ dm vaut $0{,}1$ m ; $1$ dam vaut $10$ m.',r'1. $1\,200$ m ; $300$ m ; $80$ m ; total $1\,580$ m $=1{,}58$ km. 2. $2{,}4$ m ; $240$ cm. 3. $3{,}5$ cm, plus court.')
ex(4063,'Entraînement - Comparer des masses dans la même unité','medium',r'''
1. Trois sachets de graines ont pour masses $450$ mg, $6$ dg et $55$ cg. Convertir en milligrammes, en expliquant les relations, puis classer du plus léger au plus lourd.
2. Un panier contient $8$ hg de pommes et $25$ dag de poires. Quelle masse totale cela représente-t-il en grammes, puis en kilogrammes ?
3. Un chargement de $1{,}25$ t est-il plus lourd qu'un chargement de $1\,180$ kg ? De combien de kilogrammes ?
''',[
q(1,'Trois sachets','Les milligrammes permettent de comparer sans mélanger les unités.', [('Les relations',r'$1$ dg $=100$ mg, donc $6$ dg $=600$ mg. $1$ cg $=10$ mg, donc $55$ cg $=550$ mg.'),('Classer',r'$450<550<600$.')],r'$450$ mg, puis $55$ cg, puis $6$ dg.'),
q(2,'Le panier','On compte les grammes contenus dans chaque masse.', [('Réunir',r'$1$ hg $=100$ g et $1$ dag $=10$ g. Donc $8$ hg $=800$ g et $25$ dag $=250$ g. $800+250=1\,050$ g.'),('En kilogrammes',r'$1\,000$ g font $1$ kg ; $50$ g font $0{,}05$ kg.')],r'Le panier contient $1\,050$ g de fruits, soit $1{,}05$ kg.'),
q(3,'Les chargements','Une tonne contient mille kilogrammes.', [('Comparer',r'$1{,}25$ t $=1\,250$ kg. $1\,250>1\,180$ et $1\,250-1\,180=70$ kg.')],r'Le premier chargement est plus lourd de $70$ kg.')],r'Le plus grand nombre écrit ne désigne pas toujours la plus grande masse : on compare d’abord dans une même unité.',r'1. $450$ mg ; $550$ mg ; $600$ mg, donc $450$ mg $<55$ cg $<6$ dg. 2. $1\,050$ g $=1{,}05$ kg. 3. Oui, de $70$ kg.')
ex(4064,'Entraînement - Lire et comparer des contenances','medium',r'''
Un récipient gradué contient la quantité de liquide représentée ci-dessous. Chaque intervalle entre deux petites graduations vaut $1$ dL.

[IMAGE_1]

1. Lire la quantité en décilitres, puis l'exprimer en litres et en millilitres.
2. Une bouteille contient $65$ cL. Contient-elle plus ou moins que le récipient ? Calculer l'écart en millilitres.
3. Une réserve de $2$ hL et $3$ daL doit remplir une cuve de $250$ L. La réserve suffit-elle ? Justifier la conversion et donner le manque ou l'excédent.
''',[
q(1,'Le récipient gradué','On compte les intervalles à partir de zéro.', [('Lire et convertir',r'Le niveau est à $8$ dL. $10$ dL font $1$ L : $8$ dL $=0{,}8$ L. Chaque décilitre contient $100$ mL : $8$ dL $=800$ mL.'),('Le niveau repéré',r'[IMAGE_2]')],r'$8$ dL $=0{,}8$ L $=800$ mL.'),
q(2,'La bouteille','On compare les deux quantités en millilitres.', [('Calculer l’écart',r'$1$ cL $=10$ mL, donc $65$ cL $=650$ mL. $650<800$ et $800-650=150$ mL.')],r'La bouteille contient $150$ mL de moins.'),
q(3,'La réserve','On compte les litres contenus dans chaque groupe.', [('Convertir puis décider',r'$1$ hL $=100$ L, donc $2$ hL $=200$ L. $1$ daL $=10$ L, donc $3$ daL $=30$ L. $200+30=230$ L. $250-230=20$ L.')],r'La réserve ne suffit pas : il manque $20$ L.')],r'Un décilitre vaut dix centilitres et cent millilitres. Les nombres ne se comparent qu’après conversion.',r'1. $8$ dL ; $0{,}8$ L ; $800$ mL. 2. $150$ mL de moins. 3. $230$ L disponibles, manque $20$ L.')
ex(4069,'Problème - Couper puis partager un ruban','medium',r'''
Un atelier possède $3{,}6$ m de ruban. Il coupe d'abord $75$ cm pour un emballage. Tout le reste est partagé en cinq morceaux de même longueur.

[IMAGE_1]

1. Estimer si le reste mesure plus ou moins de $3$ m. Calculer ensuite sa longueur en centimètres.
2. Quelle est la longueur de chacun des cinq morceaux ? L'exprimer aussi en mètres.
3. Vérifier que les cinq morceaux et la première découpe reconstituent tout le ruban.
''',[
q(1,'La première découpe','On choisit une unité commune pour retirer la longueur coupée.', [('Estimer',r'Pour passer de $3{,}6$ m à $3$ m, il faudrait retirer $60$ cm. On retire $75$ cm, donc il restera moins de $3$ m.'),('Calculer',r'$3{,}6$ m $=360$ cm, car chaque mètre contient $100$ cm. $360-75=285$ cm.')],r'Il reste $285$ cm, soit moins de $3$ m.'),
q(2,'Cinq morceaux égaux','On partage uniquement la longueur restante.', [('Diviser',r'$285\div5=57$ cm. Comme $100$ cm font $1$ m, $57$ cm $=0{,}57$ m.'),('Le ruban partagé',r'[IMAGE_2]')],r'Chaque morceau mesure $57$ cm, soit $0{,}57$ m.'),
q(3,'Reconstituer le ruban','On réunit toutes les parties sans en oublier.', [('Contrôle',r'$57\times5=285$ cm ; $285+75=360$ cm, soit $3{,}6$ m.')],r'Les longueurs reconstituent bien tout le ruban.')],r'On ne partage pas les $360$ cm de départ : la première découpe a déjà retiré $75$ cm.',r'1. Moins de $3$ m ; $285$ cm. 2. $57$ cm $=0{,}57$ m. 3. $57\times5+75=360$ cm.')
ex(4070,'Problème - Peser les fruits et leur emballage','medium',r'''
Une caisse pleine de fruits a une masse de $4{,}8$ kg. La caisse vide pèse $650$ g. Un chariot peut porter au maximum $9$ kg. On souhaite y placer deux caisses pleines identiques.

[IMAGE_1]

1. Quelle est la masse des fruits seuls dans une caisse ? Répondre en grammes, puis en kilogrammes.
2. Peut-on transporter les deux caisses pleines en un seul voyage ? Calculer le dépassement éventuel en grammes.
3. On enlève $400$ g de fruits de chacune des deux caisses. Les deux caisses ainsi allégées peuvent-elles être transportées ensemble ? Donner la marge restante.
''',[
q(1,'Retirer l’emballage','La pesée de départ comprend les fruits et la caisse.', [('Une même unité',r'$4{,}8$ kg $=4\,800$ g. $4\,800-650=4\,150$ g.'),('Revenir aux kilogrammes',r'$4\,150$ g $=4{,}15$ kg, car $1$ kg $=1\,000$ g.')],r'Les fruits seuls pèsent $4\,150$ g, soit $4{,}15$ kg.'),
q(2,'Deux caisses pleines','Le chariot porte aussi les emballages.', [('Comparer à la limite',r'$4{,}8\times2=9{,}6$ kg. La limite est $9$ kg : $9{,}6-9=0{,}6$ kg, soit $600$ g.')],r'Non : les deux caisses dépassent la limite de $600$ g.'),
q(3,'Alléger les deux caisses','On retire quatre cents grammes à chaque caisse, donc huit cents grammes en tout.', [('Calculer puis contrôler',r'$400\times2=800$ g. $9\,600-800=8\,800$ g, soit $8{,}8$ kg. $9\,000-8\,800=200$ g.'),('Le bilan des masses',r'[IMAGE_2]')],r'Oui : masse totale $8{,}8$ kg ; marge $200$ g.')],r'La limite du chariot concerne tout ce qui est posé dessus : ne pas oublier la masse des caisses.',r'1. $4\,150$ g $=4{,}15$ kg. 2. Non, dépassement $600$ g. 3. Oui, marge $200$ g.')
ex(4071,'Problème - Préparer une réserve de boisson','medium',r'''
Pour une fête, on dispose de quatre bouteilles de $1{,}5$ L de jus. On réserve $80$ cL pour les adultes. Le reste est servi dans des verres remplis chacun avec $20$ cL. Il faut servir $25$ enfants, un verre chacun.

[IMAGE_1]

1. Calculer la quantité totale de jus en litres, puis en centilitres.
2. Quelle quantité reste-t-il pour les enfants après la réserve des adultes ?
3. Combien de verres pleins peut-on servir ? Les $25$ enfants seront-ils tous servis ? Donner la quantité restant après leurs $25$ verres.
''',[
q(1,'Quatre bouteilles','On répète la contenance d’une bouteille quatre fois.', [('Calculer et convertir',r'$1{,}5\times4=6$ L. Comme $1$ L $=100$ cL, $6$ L $=600$ cL.')],r'Il y a $6$ L, soit $600$ cL de jus.'),
q(2,'La réserve des adultes','On retire la quantité réservée dans la même unité.', [('Soustraire',r'$600-80=520$ cL, soit $5{,}2$ L.')],r'Il reste $520$ cL pour les enfants.'),
q(3,'Servir les enfants','On cherche combien de groupes de vingt centilitres sont disponibles.', [('Les verres possibles',r'$520\div20=26$ verres pleins. C’est assez pour $25$ enfants.'),('Après le service',r'$25\times20=500$ cL servis ; $520-500=20$ cL restent.'),('Le bilan des quantités',r'[IMAGE_2]')],r'On peut servir $26$ verres pleins ; les $25$ enfants sont servis et il reste $20$ cL.')],r'Les quatre bouteilles ne sont pas entièrement destinées aux enfants : il faut retirer la réserve des adultes avant de compter les verres.',r'1. $6$ L $=600$ cL. 2. $520$ cL. 3. $26$ verres possibles ; oui, reste $20$ cL.')
ex(4073,'Synthèse - Clôturer un jardin avec un portail','medium',r'''
Un jardin rectangulaire mesure $12{,}5$ m sur $8$ m. Un portail de $250$ cm reste sans clôture. La clôture est vendue en rouleaux entiers de $10$ m à $28$ € chacun. On dispose de $120$ €.

[IMAGE_1]

1. Donner une estimation du contour en remplaçant $12{,}5$ m par $13$ m, puis calculer le périmètre exact.
2. Quelle longueur de clôture faut-il poser ? Justifier la conversion du portail.
3. Combien de rouleaux faut-il acheter ? Prouver qu'un rouleau de moins ne suffirait pas. Quelle longueur restera inutilisée ?
4. Le budget suffit-il ? Calculer l'argent restant ou manquant.
''',[
q(1,'Faire tout le tour','Un rectangle possède deux côtés de chaque longueur.', [('Estimer puis calculer',r'$13+8+13+8=42$ m environ. Exactement : $12{,}5+8+12{,}5+8=41$ m.')],r'Le périmètre vaut $41$ m, proche des $42$ m prévus.'),
q(2,'Laisser le portail libre','On retire l’ouverture au contour entier.', [('Convertir le portail',r'$100$ cm font $1$ m. $250$ cm font donc $2{,}5$ m.'),('Retirer l’ouverture',r'$41-2{,}5=38{,}5$ m.'),('Le contour à clôturer',r'[IMAGE_2]')],r'Il faut poser $38{,}5$ m de clôture.'),
q(3,'Acheter assez de rouleaux','On achète des rouleaux entiers, pas une fraction de rouleau.', [('Comparer deux achats',r'$3\times10=30$ m : insuffisant. $4\times10=40$ m : suffisant.'),('Le reste',r'$40-38{,}5=1{,}5$ m inutilisé.')],r'Il faut $4$ rouleaux ; il restera $1{,}5$ m de clôture.'),
q(4,'Contrôler le budget','On paie les rouleaux entiers achetés.', [('Calculer',r'$4\times28=112$ €. $112<120$ et $120-112=8$ €.')],r'Le budget suffit ; il reste $8$ €.')],r'Le portail appartient au périmètre du jardin mais n’est pas recouvert de clôture. Le prix dépend des rouleaux achetés, pas seulement des mètres posés.',r'1. Environ $42$ m ; exactement $41$ m. 2. $38{,}5$ m. 3. $4$ rouleaux ; reste $1{,}5$ m. 4. Oui, coût $112$ €, reste $8$ €.')
write('exercices.txt','\n\n'.join(EX))
keep={4053,4054,4058,4060,4063,4064,4069,4070,4071,4073}
m=json.loads((D/'source_en_ligne/meta.json').read_text(encoding='utf8'))
reason={4059:'clôture reprise dans la synthèse 4073',4055:'ruban repris dans le problème 4069',4056:'pesée approfondie dans 4070',4057:'contenances traitées dans 4064 et 4071',4066:'variante de clôture regroupée dans 4073',4062:'variante de ruban regroupée dans 4069',4065:'contours variés réunis dans 4058',4061:'variante de règle décalée regroupée dans 4054',4067:'choix et estimation traités dans 4053',4072:'variante de triangle regroupée dans 4058',4068:'variante de lecture de règle regroupée dans 4054'}
write('exercices_retires.txt','\n'.join(f"{e['id']} # {e['titre']} — {reason[e['id']]}." for e in m['exercices'] if e['id'] not in keep))
print('301 : cours, fiche et dix exercices rédigés.')
